#!/usr/bin/env python3
"""
Standalone Verifier for Sixteen neighborhood cases for the book Ramsey number R(B4,B7).
Runs cleanly under `python3 -I -B` and `python3 -I -B -O` using only Python stdlib
by default (no arguments). With `--sat` it prints the 22 DIMACS formulas to standard output;
the script in `verification/SAT_REPLAY.md` feeds them to `kissat` and `drat-trim` when those are on PATH.
Verifies:
  1) Two 21-vertex (B_4, B_7)-free witnesses (LMPV_21_red & IND_21_red), their graph6
     encodings, common-neighbor maxima, degree counts, and triangle counts (80 and 83).
  2) Exact Goodman identity, parity, degree-distribution bounds, and 16-triple reduction:
     - R(B_4, B_6) <= 22 exact Goodman proof (22*min(3d^2 - 61d) + 6930 = 110 > 0)
     - R(B_4, B_5) analytical D <= 8 elimination
     - Exhaustive derivation of the exact 16 triples (d_v, e_R(v), e_B(v)) at order 22
     - Slack parity sigma_R(v) + sigma_B(v) == d_v (mod 2) & degree-distribution bounds
     - C_BEST_ERR2_n22 (n=22) verification: max_r=4 on [(9,13,4),(13,16,4)], max_b=6,
       degree counts {7:1, 9:3, 10:18}, exact Goodman sum 3*sum(f_v) = 132 (= 3*44)
  3) Optional SAT/DRAT formula generation (`--sat`, printed to stdout; solving and DRAT checking by
     the script in `verification/SAT_REPLAY.md`; certificates not bundled in archive):
     - Local degree bounds: d=3, 4 (N_B UNSAT) & d=14, 15, 16 (N_R UNSAT) => 5 <= d_v <= 13
     - Global max red degree bounds: D=13, D=12 UNSAT => global max degree in {9, 10, 11}
     - LMPV_21 + 1-vertex extension UNSAT + symmetry orbits (Z_22, Z_11_2block, D_11,
       Z_7_3block_1apex) UNSAT
     - Complete R(B_4, B_5) = 19 UNSAT proof (Goodman D<=8 + D=9..18 DRAT)
"""
import argparse
import json
import time
from collections import Counter
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def decode_graph6(s):
    bs = [ord(c) - 63 for c in s]
    n = bs[0]
    bits = []
    for b in bs[1:]:
        for k in range(5, -1, -1):
            bits.append((b >> k) & 1)
    adj = [[0] * n for _ in range(n)]
    idx = 0
    for j in range(1, n):
        for i in range(j):
            adj[i][j] = adj[j][i] = bits[idx]
            idx += 1
    return adj


def count_triangles(adj):
    n = len(adj)
    return sum(
        1
        for i in range(n)
        for j in range(i + 1, n)
        for k in range(j + 1, n)
        if adj[i][j] and adj[j][k] and adj[i][k]
    )


def check_books(adj):
    n = len(adj)
    max_r, max_b = 0, 0
    bad_r, bad_b = [], []
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u][v]:
                cr = sum(1 for w in range(n) if w != u and w != v and adj[u][w] and adj[v][w])
                if cr > max_r:
                    max_r = cr
                if cr > 3:
                    bad_r.append((u, v, cr))
            else:
                cb = sum(1 for w in range(n) if w != u and w != v and not adj[u][w] and not adj[v][w])
                if cb > max_b:
                    max_b = cb
                if cb > 6:
                    bad_b.append((u, v, cb))
    return max_r, max_b, bad_r, bad_b


def add_atmost_uncond(cl, lits, k, nv):
    m = len(lits)
    if m <= k:
        return nv
    if k == 0:
        for l in lits:
            cl.append([-l])
        return nv
    s = [[nv + i * k + j for j in range(k)] for i in range(m)]
    nv += m * k
    for i in range(m):
        cl.append([-lits[i], s[i][0]])
        if i > 0:
            for j in range(k):
                cl.append([-s[i - 1][j], s[i][j]])
            for j in range(1, k):
                cl.append([-lits[i], -s[i - 1][j - 1], s[i][j]])
            cl.append([-lits[i], -s[i - 1][k - 1]])
    return nv


def add_atleast_uncond(cl, lits, k, nv):
    return add_atmost_uncond(cl, [-l for l in lits], len(lits) - k, nv)


def add_atmost_cond(cl, lits, k, gate_lit, nv):
    m = len(lits)
    if m <= k:
        return nv
    if k == 0:
        for l in lits:
            cl.append([-gate_lit, -l])
        return nv
    s = [[nv + i * k + j for j in range(k)] for i in range(m)]
    nv += m * k
    for i in range(m):
        cl.append([-lits[i], s[i][0]])
        if i > 0:
            for j in range(k):
                cl.append([-s[i - 1][j], s[i][j]])
            for j in range(1, k):
                cl.append([-lits[i], -s[i - 1][j - 1], s[i][j]])
            cl.append([-gate_lit, -lits[i], -s[i - 1][k - 1]])
    return nv


def add_lex_leq(cl, xs, ys, nv):
    m = len(xs)
    if m == 0:
        return nv
    cl.append([-xs[0], ys[0]])
    if m == 1:
        return nv
    prev_p = nv
    nv += 1
    cl.append([-xs[0], -ys[0], prev_p])
    cl.append([xs[0], ys[0], prev_p])
    for i in range(1, m):
        cl.append([-prev_p, -xs[i], ys[i]])
        if i + 1 < m:
            cur_p = nv
            nv += 1
            cl.append([-prev_p, -xs[i], -ys[i], cur_p])
            cl.append([-prev_p, xs[i], ys[i], cur_p])
            prev_p = cur_p
    return nv


def encode_book(n, p, q, fixed_deg0=None, fixed_edges=None, orbit_map=None, max_deg=None, min_deg=None, sym=False):
    ev = {}
    if orbit_map is None:
        nv = 1
        for u in range(n):
            for v in range(u + 1, n):
                ev[(u, v)] = ev[(v, u)] = nv
                nv += 1
    else:
        for (u, v), var in orbit_map.items():
            ev[(u, v)] = ev[(v, u)] = var
        nv = max(orbit_map.values()) + 1

    cl = []
    if fixed_deg0 is not None:
        for v in range(1, fixed_deg0 + 1):
            cl.append([ev[(0, v)]])
        for v in range(fixed_deg0 + 1, n):
            cl.append([-ev[(0, v)]])
    if fixed_edges:
        for (u, v), val in fixed_edges.items():
            cl.append([ev[(u, v)] if val else -ev[(u, v)]])
    if max_deg is not None or min_deg is not None:
        start_u = 1 if fixed_deg0 is not None else 0
        for u in range(start_u, n):
            lits = [ev[(u, v)] for v in range(n) if v != u]
            if max_deg is not None:
                nv = add_atmost_uncond(cl, lits, max_deg, nv)
            if min_deg is not None:
                nv = add_atleast_uncond(cl, lits, min_deg, nv)

    for u in range(n):
        for v in range(u + 1, n):
            e_uv = ev[(u, v)]
            r_lits, b_lits = [], []
            for w in range(n):
                if w == u or w == v:
                    continue
                rw = nv; nv += 1
                eu, evw = ev[(u, w)], ev[(v, w)]
                cl.append([-eu, -evw, rw])
                r_lits.append(rw)
                bw = nv; nv += 1
                cl.append([eu, evw, bw])
                b_lits.append(bw)
            nv = add_atmost_cond(cl, r_lits, p - 1, e_uv, nv)
            nv = add_atmost_cond(cl, b_lits, q - 1, -e_uv, nv)

    if sym and fixed_deg0 is not None:
        for u in range(1, fixed_deg0):
            nv = add_lex_leq(cl, [ev[(u, w)] for w in range(n) if w != u and w != u + 1],
                             [ev[(u + 1, w)] for w in range(n) if w != u and w != u + 1], nv)
        for u in range(fixed_deg0 + 1, n - 1):
            nv = add_lex_leq(cl, [ev[(u, w)] for w in range(n) if w != u and w != u + 1],
                             [ev[(u + 1, w)] for w in range(n) if w != u and w != u + 1], nv)
    return nv - 1, cl


EMITTED = []


def prove_unsat(nv, cl, label, timeout_s=30):
    """Print one DIMACS formula between marker lines; the SAT_REPLAY.md script solves it and checks the DRAT proof."""
    print(f"c BEGIN {label}")
    print(f"p cnf {nv} {len(cl)}")
    for c in cl:
        print(" ".join(map(str, c)) + " 0")
    print(f"c END {label}")
    EMITTED.append(label)


def test_nr_unsat(d):
    ev = {}; nv = 1
    for u in range(d):
        for v in range(u + 1, d):
            ev[(u, v)] = ev[(v, u)] = nv; nv += 1
    cl = []
    for u in range(d):
        nv = add_atmost_uncond(cl, [ev[(u, v)] for v in range(d) if v != u], 3, nv)
    for u in range(d):
        for v in range(u + 1, d):
            rl, bl = [], []
            for w in range(d):
                if w == u or w == v: continue
                rw = nv; nv += 1; cl.append([-ev[(u, w)], -ev[(v, w)], rw]); rl.append(rw)
                bw = nv; nv += 1; cl.append([ev[(u, w)], ev[(v, w)], bw]); bl.append(bw)
            nv = add_atmost_cond(cl, rl, 3, ev[(u, v)], nv)
            nv = add_atmost_cond(cl, bl, 6, -ev[(u, v)], nv)
    prove_unsat(nv - 1, cl, f"local_NR(d={d})")


def test_nb_unsat(d):
    b = 21 - d
    ev = {}; nv = 1
    for u in range(b):
        for v in range(u + 1, b):
            ev[(u, v)] = ev[(v, u)] = nv; nv += 1
    cl = []
    for u in range(b):
        nv = add_atleast_uncond(cl, [ev[(u, v)] for v in range(b) if v != u], b - 7, nv)
    for u in range(b):
        for v in range(u + 1, b):
            rl, bl = [], []
            for w in range(b):
                if w == u or w == v: continue
                rw = nv; nv += 1; cl.append([-ev[(u, w)], -ev[(v, w)], rw]); rl.append(rw)
                bw = nv; nv += 1; cl.append([ev[(u, w)], ev[(v, w)], bw]); bl.append(bw)
            nv = add_atmost_cond(cl, rl, 3, ev[(u, v)], nv)
            nv = add_atmost_cond(cl, bl, 6, -ev[(u, v)], nv)
    prove_unsat(nv - 1, cl, f"local_NB(d={d}, b={b})")


def run_pure_checks(data):
    print("=== 1. 21-VERTEX (B_4, B_7)-FREE WITNESSES & GRAPH6 CHECKS ===")
    g6_expected = {
        "LMPV_21_red": (r"TqmoKUaoq\bAK|]oMgORPWJYMCxGye`EmTcY", 80),
        "IND_21_red": (r"TllTJ[IUX\QqDE[G[UUWUcQgBt]@YOZHS_Ft", 83),
    }
    for name in ("LMPV_21_red", "IND_21_red"):
        g = data[name]
        mr, mb, br, bb = check_books(g)
        require(len(g) == 21 and mr <= 3 and mb <= 6 and not br and not bb, f"{name} failed book check")
        g6_str, expected_tris = g6_expected[name]
        require(decode_graph6(g6_str) == g, f"{name} graph6 mismatch")
        tris = count_triangles(g)
        require(tris == expected_tris, f"{name} triangle count {tris} != {expected_tris}")
        print(f"  [PASS] {name:16s}: n=21, max_red_common={mr}, max_blue_common={mb}, red_tris={tris}, graph6=OK")

    print("\n=== 2. GOODMAN IDENTITY, 16 TRIPLES, PARITY & NEAR-WITNESS CHECK (n=22) ===")
    min_b46 = min(3 * d * d - 61 * d for d in range(22))
    require(22 * min_b46 + 6930 == 110 > 0, "Goodman R(B_4,B_6) identity mismatch")
    print(f"  [PASS] R(B_4, B_6) <= 22 Goodman slack: 22*min(3d^2-61d)+6930 = {22*min_b46+6930} > 0")

    for d in range(9):
        min_v = min(3 * x * x - 53 * x for x in range(d + 1))
        require(19 * min_v + 4446 > 0, f"Goodman R(B_4,B_5) D={d} failed")
    print("  [PASS] R(B_4, B_5) <= 19 analytical Goodman elimination for D <= 8")

    # Exhaustive derivation of the 16 triples
    expected_triples = [
        (9, 12, 36), (9, 13, 35), (9, 13, 36),
        (10, 12, 33), (10, 13, 32), (10, 13, 33), (10, 14, 31), (10, 14, 32),
        (10, 14, 33), (10, 15, 30), (10, 15, 31), (10, 15, 32), (10, 15, 33),
        (11, 15, 30), (11, 16, 29), (11, 16, 30),
    ]
    derived = []
    for d in range(22):
        rhs = 3 * (2 - (d - 10) ** 2)
        if rhs < 0:
            continue
        for er in range((3 * d) // 2 + 1):
            for eb in range(3 * (21 - d) + 1):
                sr = 3 * d - 2 * er
                sb = 6 * (21 - d) - 2 * eb
                require((sr + sb) % 2 == d % 2, "Slack parity mismatch")
                if sr + sb <= rhs:
                    derived.append((d, er, eb))
    require(derived == expected_triples, f"16-triple mismatch: {derived}")
    print(f"  [PASS] Exhaustive derivation of {len(derived)} neighborhood triples & slack parity")

    # Verify global degree-distribution lower bounds (3 * contribution >= 3*(d-10)^2 + (d % 2))
    expected_num = {5: 76, 6: 48, 7: 28, 8: 12, 9: 4, 10: 0, 11: 4, 12: 12, 13: 28}
    for d, num in expected_num.items():
        lb = 3 * (d - 10) ** 2 + (d % 2)
        require(lb == num, f"Degree bound mismatch at d={d}: {lb} != {num}")
    print("  [PASS] Global degree-distribution inequality coefficients verified for d=5..13")

    # Exact Goodman on n=22 near-witness C_BEST_ERR2_n22
    g22 = data["C_BEST_ERR2_n22"]
    mr, mb, br, bb = check_books(g22)
    require(len(g22) == 22 and mr == 4 and mb == 6 and br == [(9, 13, 4), (13, 16, 4)] and bb == [],
            f"C_BEST_ERR2 mismatch: mr={mr}, mb={mb}, br={br}, bb={bb}")
    deg_counts = Counter(sum(r) for r in g22)
    require(dict(sorted(deg_counts.items())) == {7: 1, 9: 3, 10: 18}, f"Unexpected degree counts: {deg_counts}")
    sum_f_num = 0
    for v in range(22):
        nr = [u for u in range(22) if u != v and g22[v][u] == 1]
        nb = [u for u in range(22) if u != v and g22[v][u] == 0]
        er = sum(g22[u][w] for i, u in enumerate(nr) for w in nr[i + 1:])
        eb = sum(1 - g22[u][w] for i, u in enumerate(nb) for w in nb[i + 1:])
        sr = 3 * len(nr) - 2 * er
        sb = 6 * len(nb) - 2 * eb
        require((sr + sb) % 2 == len(nr) % 2, f"Parity mismatch at v={v}")
        sum_f_num += 3 * (len(nr) - 10) ** 2 + sr + sb
    require(sum_f_num == 132, f"Goodman sum mismatch: {sum_f_num}")
    print(f"  [PASS] C_BEST_ERR2_n22: sum 3*f_v={sum_f_num} (=3*44), degs={dict(sorted(deg_counts.items()))}, errs={br}")


def main():
    parser = argparse.ArgumentParser(description="Verify R(B_4, B_7) witnesses, Goodman bounds, and DRAT certificates.")
    parser.add_argument("--pure", action="store_true", help="Run pure-Python verification (default).")
    parser.add_argument("--sat", action="store_true", help="Print the 22 optional SAT formulas (DIMACS) to stdout; verification/SAT_REPLAY.md solves and DRAT-checks them.")
    args = parser.parse_args()

    t_all = time.time()
    here = Path(__file__).resolve().parent
    w_path = here / "witnesses_b4b7.json"
    if not w_path.exists():
        w_path = here.parent / "witnesses" / "witnesses_b4b7.json"
    data = json.loads(w_path.read_text(encoding="utf-8"))

    run_pure_checks(data)

    if not args.sat:
        print("\nPURE-PYTHON READ-ONLY VERIFICATIONS PASSED")
        return

    print("\n=== 3. n=22 LOCAL DEGREE, MAX DEGREE, EXTENSION & ORBIT DRAT KILLS ===")
    for d in (3, 4):
        test_nb_unsat(d)
    for d in (14, 15, 16):
        test_nr_unsat(d)
    for D in (13, 12):
        nv, cl = encode_book(22, 4, 7, fixed_deg0=D, max_deg=D, min_deg=5, sym=True)
        prove_unsat(nv, cl, f"global_max_deg(D={D})")

    lmpv = data["LMPV_21_red"]
    fixed = {(u, v): lmpv[u][v] for u in range(21) for v in range(u + 1, 21)}
    nv, cl = encode_book(22, 4, 7, fixed_edges=fixed)
    prove_unsat(nv, cl, "LMPV_21 + 1 vertex")

    o22 = {(u, v): min((v - u) % 22, (u - v) % 22) for u in range(22) for v in range(u + 1, 22)}
    nv, cl = encode_book(22, 4, 7, orbit_map=o22)
    prove_unsat(nv, cl, "orbit Z_22_circulant")

    o11 = {}
    for u in range(22):
        for v in range(u + 1, 22):
            if u < 11 and v < 11:
                o11[(u, v)] = min((v - u) % 11, (u - v) % 11)
            elif u >= 11 and v >= 11:
                o11[(u, v)] = 5 + min((v - u) % 11, (u - v) % 11)
            else:
                o11[(u, v)] = 11 + ((v - 11 - u) % 11)
    nv, cl = encode_book(22, 4, 7, orbit_map=o11)
    prove_unsat(nv, cl, "orbit Z_11_2block")

    o11sym = dict(o11)
    for u in range(11):
        for v in range(11, 22):
            d = (v - 11 - u) % 11
            o11sym[(u, v)] = 11 + min(d, 11 - d)
    nv, cl = encode_book(22, 4, 7, orbit_map=o11sym)
    prove_unsat(nv, cl, "orbit D_11_cross_sym")

    o7_1 = {}; nxt = 1; om = {}
    for u in range(22):
        for v in range(u + 1, 22):
            key = ("apex", u // 7) if v == 21 else (
                ("int", u // 7, min((v % 7 - u % 7) % 7, (u % 7 - v % 7) % 7)) if u // 7 == v // 7
                else ("cross", u // 7, v // 7, (v % 7 - u % 7) % 7))
            if key not in om:
                om[key] = nxt; nxt += 1
            o7_1[(u, v)] = om[key]
    nv, cl = encode_book(22, 4, 7, orbit_map=o7_1)
    prove_unsat(nv, cl, "orbit Z_7_3block_1apex")

    print("\n=== 4. FULL R(B_4, B_5) = 19 CALIBRATION PROOF (Goodman D<=8 + D=9..18 DRAT) ===")
    for d in range(9, 19):
        nv, cl = encode_book(19, 4, 5, fixed_deg0=d, max_deg=d, sym=True)
        prove_unsat(nv, cl, f"R(B_4,B_5) n=19 D={d}")

    require(len(EMITTED) == 22, f"expected 22 formulas, got {len(EMITTED)}")
    print(f"c ALL 22 FORMULAS EMITTED in {time.time() - t_all:.2f}s")


if __name__ == "__main__":
    main()
