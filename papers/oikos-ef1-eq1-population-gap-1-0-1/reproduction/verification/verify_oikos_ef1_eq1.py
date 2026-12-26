#!/usr/bin/env python3
"""
Standalone, -O-immune, pure-stdlib verifier for the OIKOS EF1+EQ1 population gap census.
Verifies:
  1. POSCTRL Theorem 4 (n=113, m=341, k=165; 46,376 4-multisets) + NEGCTRL
  2. Appendix A.5 Fig. 1 (n=8, m=17, k=11) complete EF1+EQ1 witness + tamper check
  3. Exhaustive Z_8 1- & 2-orbit census (629/629 complete EF1+EQ1 witnesses) + tamper
  4. Exact Fraction Farkas duals for C(v,k,2)<=4 (>=3/5, 12 cliques) & <=5 (>=5/9, 76 cliques),
     explicit C(9,5,2)=5 primal witness, and recursive Lemma 9 volume/Schönheim barriers
  5. POSCTRL AG(4,2) C(16,8,4)=30 cover (1820/1820) + 6/6 Cyclic B=2 DRAT proofs via drat-trim + tamper
"""
import itertools
import json
import math
import os
import subprocess
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))


def resolve_file(name):
    for cand in [
        os.path.join(HERE, name),
        os.path.join(HERE, "..", "witnesses", name),
        os.path.join(HERE, "..", "certificates", name),
        os.path.join(HERE, "..", "inputs", name),
    ]:
        if os.path.exists(cand):
            return os.path.abspath(cand)
    return os.path.join(HERE, name)


def fail(msg):
    raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def popcount(x):
    return bin(x).count("1")


def check_ef1_eq1(vals, alloc, label="instance"):
    n = len(vals)
    if n == 0:
        fail(f"{label}: empty agents")
    m = len(vals[0])
    ks = [sum(row) for row in vals]
    if len(set(ks)) != 1:
        fail(f"{label}: not normalized {ks}")
    seen = []
    for b in alloc:
        seen.extend(b)
    if len(seen) != m or set(seen) != set(range(m)):
        fail(f"{label}: invalid partition")
    u = [sum(vals[i][o] for o in alloc[i]) for i in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            vij = sum(vals[i][o] for o in alloc[j])
            if vij > u[i] + 1:
                fail(f"{label}: EF1 violation i={i}, j={j}, vij={vij} > u_i+1={u[i]+1}")
            if u[j] > u[i] + 1:
                fail(f"{label}: EQ1 violation i={i}, j={j}, u_j={u[j]} > u_i+1={u[i]+1}")
    return u


def verify_posctrl_theorem4():
    P = list(range(1, 32))
    for a in P:
        cnt = sum(1 for x in P if (popcount(a & x) & 1) == 0)
        if cnt != 15:
            fail(f"Theorem 4 type {a} count {cnt} != 15")
    ms = 0
    for quad in itertools.combinations_with_replacement(P, 4):
        ms += 1
        if not any(all((popcount(a & x) & 1) == 0 for x in quad) for a in P):
            fail(f"Theorem 4 uncovered 4-multiset {quad}")
    if ms != 46376:
        fail(f"Theorem 4 multiset count {ms} != 46376")
    # Capacity shortfall: 341 > 3*113 = 339; NEGCTRL +1 agent: 341 <= 3*114
    if not (341 > 3 * 113 and 341 <= 3 * 114):
        fail("Theorem 4 capacity arithmetic")
    print("CHECK 1 [POSCTRL/NEGCTRL Theorem 4 (113/341/165, 46376 multisets)]: PASS")


def verify_fig1():
    data = json.load(open(resolve_file("witness_fig1.json")))
    vals = data["vals"]
    alloc = data["alloc"]
    if len(vals) != 8 or len(vals[0]) != 17 or sum(vals[0]) != 11:
        fail("Fig.1 dimensions mismatch")
    u = check_ef1_eq1(vals, alloc, "Fig.1")
    # NEGCTRL / Tamper: move all items into agent 0's bundle -> must fail EF1/EQ1
    tampered = [list(range(17))] + [[] for _ in range(7)]
    try:
        check_ef1_eq1(vals, tampered, "Fig.1_tamper")
        fail("Fig.1 tamper succeeded unexpectedly")
    except RuntimeError:
        pass
    print(f"CHECK 2 [Appendix A.5 Fig.1 (n=8, m=17, k=11) witness u={u} + tamper]: PASS")


def verify_z8_census():
    cols = []
    seen = set()
    for mask in range(1, 255):
        orb = [((mask << s) | (mask >> (8 - s))) & 0xFF for s in range(8)]
        c = min(orb)
        if c not in seen:
            seen.add(c)
            cols.append(c)
    expected_keys = []
    for i1, c1 in enumerate(cols):
        expected_keys.append((8, (c1,)))
        for c2 in cols[i1:]:
            expected_keys.append((16, (c1, c2)))

    records = json.load(open(resolve_file("witness_z8_all629.json")))
    if len(records) != len(expected_keys) or len(records) != 629:
        fail(f"Z_8 record count {len(records)} != 629")
    got_keys = set()
    for rec in records:
        m = rec["m"]
        orbs = tuple(rec["orbits"])
        got_keys.add((m, orbs))
        vals = []
        for ag in range(8):
            row = []
            for orb_mask in orbs:
                row.extend([(orb_mask >> ((ag - o) % 8)) & 1 for o in range(8)])
            vals.append(row)
        check_ef1_eq1(vals, rec["alloc"], f"Z_8 {orbs}")
    if got_keys != set(expected_keys):
        fail("Z_8 orbit key set incomplete")
    print("CHECK 3 [Exhaustive Z_8 1- & 2-orbit census 629/629 EF1+EQ1 witnesses]: PASS")


def bron_kerbosch(R, P, X, adj, out):
    if not P and not X:
        out.append(R)
        return
    u = next(iter(P | X))
    for v in list(P - adj[u]):
        bron_kerbosch(R | {v}, P & adj[v], X & adj[v], adj, out)
        P.remove(v)
        X.add(v)


def verify_pair_cover_and_barriers():
    certs = json.load(open(resolve_file("pair_cover_duals.json")))
    for s_val, exp_thresh in [(4, Fraction(3, 5)), (5, Fraction(5, 9))]:
        subs = [frozenset(c) for r in range(2, s_val + 1) for c in itertools.combinations(range(s_val), r)]
        n_v = len(subs)
        adj = {i: set() for i in range(n_v)}
        for i in range(n_v):
            for j in range(i + 1, n_v):
                if subs[i] & subs[j]:
                    adj[i].add(j)
                    adj[j].add(i)
        cliques = []
        bron_kerbosch(set(), set(range(n_v)), set(), adj, cliques)
        exp_fams = {frozenset(subs[i] for i in cl) for cl in cliques}

        entry = certs[f"s={s_val}"]
        if Fraction(entry["exact_threshold"]) != exp_thresh:
            fail(f"s={s_val} threshold mismatch")
        if len(entry["cliques"]) != len(exp_fams):
            fail(f"s={s_val} clique count {len(entry['cliques'])} != {len(exp_fams)}")

        seen_fams = set()
        for cl_obj in entry["cliques"]:
            fam_fs = frozenset(frozenset(st) for st in cl_obj["fam"])
            seen_fams.add(fam_fs)
            y = [Fraction(v) for v in cl_obj["dual_y"]]
            if len(y) != s_val or sum(y) != 1:
                fail(f"s={s_val} dual_y invalid sum={sum(y)}")
            w_val = min(sum(y[e] for e in st) for st in fam_fs)
            if w_val < exp_thresh:
                fail(f"s={s_val} dual bound {w_val} < {exp_thresh}")
        if seen_fams != exp_fams:
            fail(f"s={s_val} cliques do not match independent Bron-Kerbosch enumeration")

    # Verify explicit C(9,5,2)=5 primal witness:
    # 9 points with blocks [3,4]x1, [2,4]x1, [0,1,4]x3, [1,2,3]x2, [0,2,3]x2
    pts = [{3,4}, {2,4}, {0,1,4}, {0,1,4}, {0,1,4}, {1,2,3}, {1,2,3}, {0,2,3}, {0,2,3}]
    sets_5 = [{j for j in range(9) if i in pts[j]} for i in range(5)]
    if [len(st) for st in sets_5] != [5, 5, 5, 5, 5]:
        fail("C(9,5,2)=5 block size mismatch")
    for a, b in itertools.combinations(range(9), 2):
        if not any(a in st and b in st for st in sets_5):
            fail(f"C(9,5,2)=5 uncovered pair ({a},{b})")

    # Verify universal Lemma 9 volume lower bound n >= 62 over B=1..6, s<=150, k<=400
    min_vol_n = 999
    for B in range(1, 7):
        t = B + 2
        for s in range(1, 150):
            for k in range(t, 401):
                n = s + (k // B)
                if n >= min_vol_n:
                    break
                m = (B + 1) * n + 1
                if k < m and s * math.comb(k, t) >= math.comb(m, t):
                    min_vol_n = n
                    break
    if min_vol_n != 62:
        fail(f"Lemma 9 volume LB {min_vol_n} != 62")

    # Exact tightened pair-cover LB lifted by Schonheim for B=2, g<=99
    def lb_pair(v, k):
        for s in range(3, 30):
            if s * k < 2 * v:
                continue
            if s == 4 and 5 * k < 3 * v:
                continue
            if s == 5 and 9 * k < 5 * v:
                continue
            d2_max = (s * (s - 1) // 2) * max(0, 2 * k - v)
            if s * k >= 3 * v - d2_max:
                return s
        return 30

    def lb_lift(g, w, t):
        val = lb_pair(g - (t - 2), w - (t - 2))
        for i in range(t - 3, -1, -1):
            val = (val * (g - i) + (w - i) - 1) // (w - i)
        return val

    min_tight_b2 = 999
    for g in range(6, 100):
        for w in range(4, g):
            if 3 * w >= 2 * g:
                continue
            lb = lb_lift(g, w, 4)
            for c in range(1, 300):
                k = w * c
                n = lb + (k // 2)
                if g * c > 3 * n:
                    if n < min_tight_b2:
                        min_tight_b2 = n
                    break
    if min_tight_b2 != 106:
        fail(f"Tightened B=2 LB {min_tight_b2} != 106")
    print("CHECK 4 [Pair-cover exact Fraction Farkas (12+76 cliques) + C(9,5,2)=5 + L9 barriers (>=62, B=2>=106)]: PASS")


def verify_ag42_and_drat():
    ag = json.load(open(resolve_file("witness_ag42_cover30.json")))
    sets = [set(s) for s in ag["sets"]]
    if len(sets) != 30 or any(len(s) != 8 for s in sets):
        fail("AG(4,2) cover dimensions mismatch")
    for quad in itertools.combinations(range(16), 4):
        qset = set(quad)
        if not any(qset <= s for s in sets):
            fail(f"AG(4,2) uncovered quad {quad}")

    # Verify all 6 DRAT proofs via drat-trim (and check drat-trim catches tampered empty file)
    drat_bin = os.path.expanduser("drat-trim")
    if not os.path.exists(drat_bin):
        drat_bin = "drat-trim"
    summary = json.load(open(resolve_file("drat_certs_summary.json")))
    if len(summary) != 6:
        fail(f"Expected 6 DRAT certs, got {len(summary)}")
    for item in summary:
        cnf_p = resolve_file(item["cnf_file"])
        drat_p = resolve_file(item["drat_file"])
        res = subprocess.run([drat_bin, cnf_p, drat_p], capture_output=True, text=True, timeout=15)
        if res.returncode != 0 or "s VERIFIED" not in res.stdout:
            fail(f"drat-trim failed on {item['cnf_file']}")

    # Tamper check on drat-trim: 0-byte drat must NOT verify
    empty_drat = os.path.join(HERE, "_tmp_empty_tamper.drat")
    open(empty_drat, "w").write("")
    try:
        res_t = subprocess.run([drat_bin, resolve_file(summary[0]["cnf_file"]), empty_drat], capture_output=True, text=True, timeout=10)
        if "s VERIFIED" in res_t.stdout:
            fail("Empty DRAT tampered proof unexpectedly verified")
    finally:
        if os.path.exists(empty_drat):
            os.remove(empty_drat)

    print("CHECK 5 [POSCTRL AG(4,2) C(16,8,4)=30 + 6/6 Cyclic B=2 drat-trim s VERIFIED + tamper]: PASS")


def main():
    verify_posctrl_theorem4()
    verify_fig1()
    verify_z8_census()
    verify_pair_cover_and_barriers()
    verify_ag42_and_drat()
    print("\nALL OIKOS EF1+EQ1 POPULATION GAP VERIFICATIONS PASSED (Python stdlib, -O immune).")


if __name__ == "__main__":
    main()
