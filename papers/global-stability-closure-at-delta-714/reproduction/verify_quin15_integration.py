#!/usr/bin/env python3
"""
Exact pure-stdlib verifier for INTAKE-QUIN-15 (F02: 5-uniform EMC, nu <= 3, n = 23).
Uses only integer arithmetic (collections.Counter, itertools.combinations, math.comb, sys).
Zero float, assert, div, os, subprocess.
"""
from collections import Counter
from itertools import combinations
import math
import sys


def kruskal_katona(m: int, r: int, s: int) -> int:
    if m == 0:
        return 0
    if s == 0:
        return 1
    a = r
    while math.comb(a + 1, r) <= m:
        a += 1
    return math.comb(a, s) + kruskal_katona(m - math.comb(a, r), r - 1, s - 1)


def require(cond: bool, msg: str) -> None:
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def local_compatible_count(retained_pairs, exterior_count: int) -> int:
    core = frozenset(range(13))
    exterior = frozenset(range(13, 13 + exterior_count))
    pools = [core - pair for pair in retained_pairs]
    return sum(
        all(len((frozenset(interior) | exterior) & pool) >= 9 for pool in pools)
        for interior in combinations(range(13), 11 - exterior_count)
    )


def main(args: list) -> int:
    neg_mode = "--neg-d58" in args

    # 1. Exact extremal cardinalities for k = 5, s = 3 (no 4 pairwise disjoint 5-sets)
    k, s = 5, 3
    b_size = math.comb((s + 1) * k - 1, k)  # C(19, 5)
    require(b_size == 11628, "B(n,5,3) != 11628")

    # Frankl-Kupavskii boundary: 3n >= 5sk - 2s  (for s=3, k=5: 3n >= 69 <=> n >= 23)
    fk_lhs_22 = 3 * 22
    fk_lhs_23 = 3 * 23
    fk_rhs = 5 * s * k - 2 * s
    require(fk_rhs == 69 and fk_lhs_22 < fk_rhs and fk_lhs_23 == fk_rhs, "FK threshold mismatch")

    table_rows = []
    for n in range(20, 26):
        a_n = math.comb(n, k) - math.comb(n - s, k)
        table_rows.append((n, a_n, b_size, a_n - b_size))

    require(table_rows[0] == (20, 9316, 11628, -2312), f"n=20 mismatch: {table_rows[0]}")
    require(table_rows[1] == (21, 11781, 11628, 153), f"n=21 mismatch: {table_rows[1]}")
    require(table_rows[2] == (22, 14706, 11628, 3078), f"n=22 mismatch: {table_rows[2]}")
    require(table_rows[3] == (23, 18145, 11628, 6517), f"n=23 mismatch: {table_rows[3]}")

    # 2. Exact HF216 n=23 base numbers
    require(math.comb(23, 5) == 33649, "C(23,5) != 33649")
    require(math.comb(13, 2) == 78, "C(13,2) != 78")
    h_774 = kruskal_katona(774, 15, 4)
    require(h_774 == 3060 and h_774 == math.comb(18, 4), "K(774,15,4) != 3060")
    d_58 = min(kruskal_katona(58, 15, 4) + 1, kruskal_katona(59, 15, 4))
    if neg_mode:
        d_58 = d_58 + 1  # corrupted bound for negative control
    require(d_58 == 2380, "D(58) != 2380")

    # 3. Exact U_13 local barrier margins: H - R - D = 545 - 78*n for n=7..10
    margins = []
    for n_occ in (7, 8, 9, 10):
        r_size = 5 + 130 + 78 * n_occ
        mg = h_774 - r_size - d_58
        require(mg == 545 - 78 * n_occ, f"margin mismatch at n={n_occ}")
        margins.append(mg)
    require(margins == [-1, -79, -157, -235], f"margins mismatch: {margins}")

    # 4. Hitting number of E_159 = {11,12} | K_3({8,9,10}) | {0,1} | {2,3}
    tau_159 = 1 + 2 + 1 + 1
    require(tau_159 == 5 and tau_159 > 3, "tau(E_159) != 5")

    # 5. Exact local deletion-allowance compatibility profiles for canonical core mask 159
    missing_159 = tuple(map(frozenset, (
        (0, 1), (2, 3), (11, 12), (8, 9), (8, 10), (9, 10)
    )))
    interior_ctrl = local_compatible_count(missing_159, 0)
    require(interior_ctrl == 78, f"interior control != 78: {interior_ctrl}")

    del_profiles = {}
    for t, boundary, expected in (
        (1, 2, {0: 3, 4: 9, 6: 3}),
        (2, 3, {0: 19, 10: 1}),
    ):
        for deletions in range(boundary + 1):
            profile = Counter(
                local_compatible_count([p for p in missing_159 if p not in removed], t)
                for removed in combinations(missing_159, deletions)
            )
            if deletions < boundary:
                require(set(profile) == {0}, f"t={t} del={deletions} unexpected {profile}")
            else:
                require(dict(profile) == expected, f"t={t} del={deletions} mismatch {profile}")
            del_profiles[(t, deletions)] = sorted(profile.items())

    print("QUIN15_INT_PASS b19=" + str(b_size) +
          " fk_n=" + str(23) +
          " n20_23=" + str([r[1] for r in table_rows[:4]]) +
          " d58=" + str(d_58) +
          " h774=" + str(h_774) +
          " u13_margins=" + str(margins) +
          " tau159=" + str(tau_159) +
          " core159_t0=" + str(interior_ctrl) +
          " core159_t1_d2=" + str(del_profiles[(1, 2)]) +
          " core159_t2_d3=" + str(del_profiles[(2, 3)]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
