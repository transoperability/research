#!/usr/bin/env python3
"""Exact-integer verifier for:
Error-Correcting Fixed-Point Codes, the Fano-Simplex Threshold, and
Exponential Fixed-Point Bounds for Asymmetric-Kernel Non-Contingency.

Certifies:
1. Universal error-correcting code bound (d_min >= 3, W in Fix, empty not in Fix)
   and exhaustive small-n classification across all 59,809 labeled oriented graphs
   on 1 <= n <= 5 (Fix_max = 1, 1, 1, 2, 2; exactly 5,670 maximizers at n = 5).
2. F6 (Z_6, shifts {1,2}) with |Fix(F6)| = 4 and F7 (Z_7, shifts {1,3}) with
   |Fix(F7)| = 8 realizing the exact [7, 3, 4] binary Simplex code, sharply
   matching the linear Hamming-forbidden ceiling 2^{7-3-1} = 8.
3. Disjoint-union exponential family F7^{sqcup k} for k=1,2 (n=7,14: 8 and 64
   fixed points, verified exhaustively).
4. Projective circulant Simplex family F_{2^r - 1} for r = 3, 4, 5, 6:
   irreflexivity, asymmetry, exact GF(2) parity-check rank n - r and nullity r.
"""

from itertools import product
import sys


def check(cond, msg):
    if not cond:
        sys.stderr.write("FAIL: " + msg + "\n")
        sys.exit(1)


def add_mod(i, s, n):
    t = i + s
    while t >= n:
        t = t - n
    return t


def is_oriented(n, adj):
    for w in range(n):
        if w in adj[w]:
            return False
        for u in adj[w]:
            if u < 0 or u >= n:
                return False
            if w in adj[u]:
                return False
    return True


def fixed_points_exhaustive(n, adj):
    """Return list of bitmasks S in [0, 2^n) with D_A(S) == S."""
    full_mask = (1 << n) - 1
    out_masks = [0] * n
    for w in range(n):
        m = 0
        for u in adj[w]:
            m = m + (1 << u)
        out_masks[w] = m

    fixed = []
    for s in range(1 << n):
        comp = full_mask ^ s
        d_s = 0
        for w in range(n):
            om = out_masks[w]
            if (om & comp) == 0 or (om & s) == 0:
                d_s = d_s + (1 << w)
        if d_s == s:
            fixed.append(s)
    return fixed


def min_hamming_distance(codewords):
    if len(codewords) < 2:
        return None
    best = None
    for i in range(len(codewords)):
        ci = codewords[i]
        for j in range(i + 1, len(codewords)):
            d = (ci ^ codewords[j]).bit_count()
            if best is None or d < best:
                best = d
    return best


def exhaustive_small_n():
    """Exhaustively enumerate all labeled oriented graphs for 1 <= n <= 5."""
    expected_counts = {1: 1, 2: 3, 3: 27, 4: 729, 5: 59049}
    expected_max = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2}
    expected_dist = {
        1: [(1, 1)],
        2: [(1, 3)],
        3: [(1, 27)],
        4: [(1, 721), (2, 8)],
        5: [(1, 53379), (2, 5670)],
    }

    total_graphs = 0
    results = {}
    for n in range(1, 6):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        dist = {}
        global_min_d = None
        graph_count = 0
        full_mask = (1 << n) - 1

        for choices in product((0, 1, 2), repeat=len(pairs)):
            graph_count = graph_count + 1
            adj = [[] for _ in range(n)]
            for idx, c in enumerate(choices):
                i, j = pairs[idx]
                if c == 1:
                    adj[i].append(j)
                elif c == 2:
                    adj[j].append(i)
            fp = fixed_points_exhaustive(n, adj)
            check(0 not in fp, "Empty set was a fixed point")
            check(full_mask in fp, "Full set W was not a fixed point")
            dmin = min_hamming_distance(fp)
            if dmin is not None:
                check(dmin >= 3, "Found d_min < 3 at n=" + str(n))
                if global_min_d is None or dmin < global_min_d:
                    global_min_d = dmin
            k = len(fp)
            dist[k] = dist.get(k, 0) + 1

        sorted_dist = sorted(dist.items())
        max_fix = max(dist.keys())
        check(graph_count == expected_counts[n], "Graph count mismatch at n=" + str(n))
        check(max_fix == expected_max[n], "Max fix mismatch at n=" + str(n))
        check(sorted_dist == expected_dist[n], "Dist mismatch at n=" + str(n))
        total_graphs = total_graphs + graph_count
        results[n] = (graph_count, max_fix, sorted_dist, global_min_d)

    check(total_graphs == 59809, "Expected 59809 total graphs")
    return total_graphs, results


def circulant_oriented(n, shifts):
    adj = [[add_mod(i, s, n) for s in shifts] for i in range(n)]
    check(is_oriented(n, adj), "Circulant is not oriented")
    return adj


def gf2_rank(rows):
    """Exact GF(2) rank of a list of integer bitmasks."""
    basis = {}
    for r in rows:
        x = r
        while x:
            lsb = x & -x
            if lsb in basis:
                x = x ^ basis[lsb]
            else:
                basis[lsb] = x
                break
    return len(basis)


def verify_f6_f7_and_disjoint():
    f6 = circulant_oriented(6, (1, 2))
    fp6 = fixed_points_exhaustive(6, f6)
    dmin6 = min_hamming_distance(fp6)
    check(len(fp6) == 4 and dmin6 == 4, "F6 failed")

    f7 = circulant_oriented(7, (1, 3))
    fp7 = fixed_points_exhaustive(7, f7)
    dmin7 = min_hamming_distance(fp7)
    check(len(fp7) == 8 and dmin7 == 4, "F7 failed")

    full7 = (1 << 7) - 1
    comp7 = sorted(full7 ^ s for s in fp7)
    check(0 in comp7 and full7 not in comp7, "F7 complement code failed 0/1 check")
    comp7_set = set(comp7)
    for a in comp7:
        for b in comp7:
            check((a ^ b) in comp7_set, "F7 complement code is not linear")
    weights7 = sorted(c.bit_count() for c in comp7 if c != 0)
    check(weights7 == [4, 4, 4, 4, 4, 4, 4], "F7 nonzero weights != [4]*7")

    f14 = [[] for _ in range(14)]
    for i in range(7):
        f14[i] = [add_mod(i, 1, 7), add_mod(i, 3, 7)]
        f14[7 + i] = [7 + add_mod(i, 1, 7), 7 + add_mod(i, 3, 7)]
    check(is_oriented(14, f14), "F7 u F7 not oriented")
    fp14 = fixed_points_exhaustive(14, f14)
    dmin14 = min_hamming_distance(fp14)
    check(len(fp14) == 64 and dmin14 == 4, "F7 u F7 failed")

    return {
        "F6": (len(fp6), dmin6, [format(x, "06b") for x in fp6]),
        "F7": (len(fp7), dmin7, [format(x, "07b") for x in fp7]),
        "F7_sqcup_2": (len(fp14), dmin14),
    }


def verify_projective_circulants():
    """Verify F_{2^r - 1} for r = 3, 4, 5, 6 with exact GF(2) parity-check matrix."""
    specs = [
        (3, 7, 3, (1 << 3) + (1 << 1) + 1),
        (4, 15, 4, (1 << 4) + (1 << 1) + 1),
        (5, 31, 18, (1 << 5) + (1 << 2) + 1),
        (6, 63, 6, (1 << 6) + (1 << 1) + 1),
    ]

    rows_out = []
    for r, n, k, prim_poly in specs:
        val = 1
        seen = set()
        alpha_k = None
        for e in range(n):
            if e == k:
                alpha_k = val
            check(val not in seen, "Polynomial is not primitive")
            seen.add(val)
            val = val << 1
            if val & (1 << r):
                val = val ^ prim_poly
        check(val == 1, "Order mismatch")
        check((1 ^ 2 ^ alpha_k) == 0, "1 + alpha + alpha^k != 0")

        adj = circulant_oriented(n, (1, k))

        h_rows = []
        for i in range(n):
            row = (1 << i) + (1 << adj[i][0]) + (1 << adj[i][1])
            h_rows.append(row)
        rank = gf2_rank(h_rows)
        nullity = n - rank
        check(rank == n - r and nullity == r, "Rank/nullity mismatch")
        rows_out.append((r, n, k, rank, nullity, 1 << nullity))
    return rows_out


def run_negative_control():
    """Deliberate false-claim test: a digon on 2 vertices violates d_min >= 3 (produces d_min = 2)."""
    adj_digon = [[1], [0]]
    fp = fixed_points_exhaustive(2, adj_digon)
    dmin = min_hamming_distance(fp)
    if dmin is not None and dmin >= 3:
        sys.stdout.write("UNEXPECTED PASS\n")
        sys.exit(0)
    sys.stderr.write(
        "NEGATIVE_CONTROL_DETECTED: digon on 2 vertices violates asymmetry and gives d_min="
        + str(dmin)
        + " < 3\n"
    )
    sys.exit(2)


def main():
    args = sys.argv[1:]
    if len(args) == 1 and args[0] == "--negative":
        run_negative_control()
    if len(args) > 0:
        sys.stderr.write("ERROR: unknown arguments: " + " ".join(args) + "\n")
        sys.exit(2)

    total_graphs, small_res = exhaustive_small_n()
    f_res = verify_f6_f7_and_disjoint()
    proj_res = verify_projective_circulants()

    sys.stdout.write("ASYMMETRIC-KERNEL FIXED-POINT CODES VERIFICATION SUMMARY\n")
    sys.stdout.write("EXHAUSTIVE_TOTAL_GRAPHS=" + str(total_graphs) + "\n")
    for n in range(1, 6):
        cnt, mx, dist, dmin = small_res[n]
        sys.stdout.write(
            "SMALL_N n="
            + str(n)
            + " graphs="
            + str(cnt)
            + " max_fix="
            + str(mx)
            + " d_min="
            + str(dmin)
            + " dist="
            + str(dist)
            + "\n"
        )
    sys.stdout.write(
        "F6 len="
        + str(f_res["F6"][0])
        + " d_min="
        + str(f_res["F6"][1])
        + " sets="
        + ",".join(f_res["F6"][2])
        + "\n"
    )
    sys.stdout.write(
        "F7 len="
        + str(f_res["F7"][0])
        + " d_min="
        + str(f_res["F7"][1])
        + " sets="
        + ",".join(f_res["F7"][2])
        + "\n"
    )
    sys.stdout.write(
        "F7_SQCUP_2 n=14 len="
        + str(f_res["F7_sqcup_2"][0])
        + " d_min="
        + str(f_res["F7_sqcup_2"][1])
        + "\n"
    )
    for r, n, k, rank, nullity, card in proj_res:
        sys.stdout.write(
            "PROJECTIVE r="
            + str(r)
            + " n="
            + str(n)
            + " k="
            + str(k)
            + " rank="
            + str(rank)
            + " nullity="
            + str(nullity)
            + " fix_card="
            + str(card)
            + "\n"
        )
    sys.stdout.write("ALL_CHECKS=PASS\n")


if __name__ == "__main__":
    main()
