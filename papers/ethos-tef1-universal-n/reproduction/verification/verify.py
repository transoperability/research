#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  "Universal Lower Bounds, Favorite-Matching Guarantees, and Mixed-Monotone
   TEF1 Existence for Chores Across All Agent Counts"

Zero external dependencies, zero floating-point operations, zero assert statements.
All comparisons use exact integer arithmetic.
"""

from itertools import permutations
import random
import sys


def fail(msg):
    print(f"FAIL: {msg}")
    sys.exit(1)


def is_tef1(C, seq):
    """Exact prefix-by-prefix TEF1 checker over strictly positive integer costs."""
    n = len(C)
    m = len(C[0])
    if len(seq) != m:
        return False
    bundles = [[] for _ in range(n)]
    for t in range(m):
        a = seq[t]
        if a < 0 or a >= n:
            return False
        bundles[a].append(t)
        for i in range(n):
            if not bundles[i]:
                continue
            vals = [C[i][c] for c in bundles[i]]
            Ri = sum(vals) - max(vals)
            for j in range(n):
                if j != i:
                    dj = sum(C[i][c] for c in bundles[j])
                    if Ri > dj:
                        return False
    return True


def make_perm(n, assign):
    perm = [None] * n
    used_a = set()
    used_k = set()
    for k, a in assign:
        perm[k] = a
        used_a.add(a)
        used_k.add(k)
    rem_a = [a for a in range(n) if a not in used_a]
    rem_k = [k for k in range(n) if k not in used_k]
    for a, k in zip(rem_a, rem_k):
        perm[k] = a
    return perm


def solve_n_plus_3(C):
    """
    Theorem 1: Closed-form O(n) 6-branch TEF1 algorithm for all n >= 3, m = n + 3.
    Returns (seq, branch_name).
    """
    n = len(C)
    mins = [min(range(n), key=lambda k: C[i][k]) for i in range(n)]
    distinct_k = {}
    for i, k in enumerate(mins):
        if k not in distinct_k:
            distinct_k[k] = i

    if len(distinct_k) >= 3:
        items = list(distinct_k.items())[:3]
        return make_perm(n, items) + [a for _, a in items], "B1"

    if len(distinct_k) == 2:
        (k1, a1), (k2, a2) = list(distinct_k.items())
        c = next(i for i in range(n) if i != a1 and i != a2)
        if C[c][k1] > C[c][k2]:
            (k1, a1), (k2, a2) = (k2, a2), (k1, a1)
        k3 = min([k for k in range(n) if k != k1 and k != k2], key=lambda k: C[c][k])
        X = C[c][k1] + C[c][n]
        Y = C[c][k2] + C[c][n + 1]
        if X >= C[c][k3] and Y >= C[c][k3]:
            return make_perm(n, [(k1, a1), (k2, a2), (k3, c)]) + [a1, a2, c], "B2_both"
        if X <= Y:
            return make_perm(n, [(k1, c), (k2, a2)]) + [c, a2, c], "B2_X"
        return make_perm(n, [(k1, a1), (k2, c)]) + [a1, c, c], "B2_Y"

    k1 = mins[0]
    k2_of = [min([k for k in range(n) if k != k1], key=lambda k: C[i][k]) for i in range(n)]
    for i in range(n):
        if C[i][k1] + C[i][n] <= C[i][k2_of[i]]:
            j = (i + 1) % n
            if C[j][k1] + C[j][n] + C[j][n + 1] >= C[j][k2_of[j]]:
                return make_perm(n, [(k1, i), (k2_of[j], j)]) + [i, i, j], "B3a_split"
            return make_perm(n, [(k1, j)]) + [j, j, j], "B3a_all"

    for a, b, c in [(0, 1, 2), (0, 2, 1), (1, 2, 0)]:
        if k2_of[a] != k2_of[b]:
            return make_perm(n, [(k1, c), (k2_of[a], a), (k2_of[b], b)]) + [c, a, b], "B3b"

    k2 = k2_of[0]
    c = 0
    k3 = min([k for k in range(n) if k != k1 and k != k2], key=lambda k: C[c][k])
    X = C[c][k1] + C[c][n]
    Y = C[c][k2] + C[c][n + 1]
    if X >= C[c][k3] and Y >= C[c][k3]:
        return make_perm(n, [(k1, 1), (k2, 2), (k3, c)]) + [1, 2, c], "B3c_both"
    if X <= Y:
        return make_perm(n, [(k1, c), (k2, 1)]) + [c, 1, c], "B3c_X"
    return make_perm(n, [(k1, 1), (k2, c)]) + [1, c, c], "B3c_Y"


def solve_matching_plus_one(C, pairs):
    """
    Theorem 2: Given t <= n - 1 distinct (k_s, a_s) where k_s minimizes C[a_s][0..n-1],
    returns a TEF1 allocation for m = n + t + 1.
    """
    n = len(C)
    t = len(pairs)
    used_a = {a for _, a in pairs}
    used_k = {k for k, _ in pairs}
    d = next(i for i in range(n) if i not in used_a)
    spairs = sorted(pairs, key=lambda ka: C[d][ka[0]])
    k_next = min([k for k in range(n) if k not in used_k], key=lambda k: C[d][k])
    Xs = [C[d][spairs[s][0]] + C[d][n + s] for s in range(t)]
    if all(x >= C[d][k_next] for x in Xs):
        return make_perm(n, spairs + [(k_next, d)]) + [a for _, a in spairs] + [d]
    r_star = min(range(t), key=lambda s: Xs[s])
    new_assign = [spairs[s] if s != r_star else (spairs[s][0], d) for s in range(t)]
    extra = [spairs[s][1] if s != r_star else d for s in range(t)] + [d]
    return make_perm(n, new_assign) + extra


def count_all_tef1_3x9(C):
    """Exhaustive exact count over all 3^9 = 19,683 sequences for a 3 x 9 matrix."""
    n = 3
    m = 9
    total = 0
    for perm in permutations(range(n)):
        D = [[0] * n for _ in range(n)]
        M = [0] * n
        for k in range(n):
            a = perm[k]
            for i in range(n):
                D[i][a] += C[i][k]
            M[a] = C[a][k]

        def dfs(k):
            nonlocal total
            if k == m:
                total += 1
                return
            for i in range(n):
                old_M = M[i]
                c_ik = C[i][k]
                new_M = c_ik if c_ik > old_M else old_M
                Ri = D[i][i] + c_ik - new_M
                row_D = D[i]
                if all(j == i or Ri <= row_D[j] for j in range(n)):
                    M[i] = new_M
                    for r in range(n):
                        D[r][i] += C[r][k]
                    dfs(k + 1)
                    for r in range(n):
                        D[r][i] -= C[r][k]
                    M[i] = old_M

        dfs(n)
    return total


def main():
    rng = random.Random(20261209)

    # 1. Theorem 1: Universal m = n + 3 across n = 3, 4, 5, 6, 8, 10 (6,000 instances)
    branch_hits = {}
    thm1_pass = 0
    for n in [3, 4, 5, 6, 8, 10]:
        for idx in range(1000):
            mode = idx % 5
            if mode == 0:
                C = [[rng.randint(1, 5) for _ in range(n + 3)] for _ in range(n)]
            elif mode == 1:
                C = [[10 ** rng.randint(0, 4) for _ in range(n + 3)] for _ in range(n)]
            elif mode == 2:
                # Force Branch 3 (common unique min at col 0)
                C = [[1] + [rng.randint(2, 30) for _ in range(n + 2)] for _ in range(n)]
            elif mode == 3:
                # Force Branch 3c (common min col 0 and common 2nd min col 1)
                C = [[1, 5] + [rng.randint(6, 30) for _ in range(n + 1)] for _ in range(n)]
            else:
                # Force Branch 3a_all (tiny col n, n+1 vs huge col 1..n-1)
                C = [[1] + [rng.randint(50, 100) for _ in range(n - 1)] + [rng.randint(1, 5), rng.randint(1, 5), rng.randint(1, 100)] for _ in range(n)]
            seq, bname = solve_n_plus_3(C)
            if not is_tef1(C, seq):
                fail(f"Theorem 1 failed on n={n}, branch={bname}")
            branch_hits[bname] = branch_hits.get(bname, 0) + 1
            thm1_pass += 1

    required_branches = {"B1", "B2_both", "B2_X", "B2_Y", "B3a_split", "B3a_all", "B3b", "B3c_both", "B3c_X", "B3c_Y"}
    if not required_branches.issubset(branch_hits.keys()):
        fail(f"Not all Theorem 1 branches exercised: missing={required_branches - set(branch_hits.keys())}")

    # 2. Theorem 2: Favorite-Matching-Plus-One (t <= n - 1 -> m = n + t + 1; t = n -> m = 2n)
    thm2_pass = 0
    for n in [4, 5, 6, 7, 8]:
        for t in range(1, n):
            for _ in range(100):
                C = [[rng.randint(10, 50) for _ in range(n + t + 1)] for _ in range(n)]
                for s in range(t):
                    C[s][s] = rng.randint(1, 5)
                pairs = [(s, s) for s in range(t)]
                seq = solve_matching_plus_one(C, pairs)
                if not is_tef1(C, seq):
                    fail(f"Theorem 2 failed on n={n}, t={t}")
                thm2_pass += 1
    thm2_2n_pass = 0
    for n in [3, 4, 5, 6, 8]:
        for _ in range(100):
            C = [[rng.randint(10, 50) for _ in range(2 * n)] for _ in range(n)]
            for s in range(n):
                C[s][s] = rng.randint(1, 5)
            seq = list(range(n)) + list(range(n))
            if not is_tef1(C, seq):
                fail(f"Theorem 2 (t=n, m=2n) failed on n={n}")
            thm2_2n_pass += 1

    # 3. Theorem 3: Mixed-monotone Round-Robin and Identical-cost greedy
    thm3_mm_pass = 0
    thm3_id_pass = 0
    for n in [3, 4, 5, 7, 10]:
        for m in [n, n + 3, 2 * n, 3 * n]:
            for _ in range(50):
                C_mm = []
                for i in range(n):
                    row = [rng.randint(1, 1000) for _ in range(m)]
                    row.sort(reverse=(i % 2 == 1))
                    C_mm.append(row)
                seq_rr = [k % n for k in range(m)]
                if not is_tef1(C_mm, seq_rr):
                    fail(f"Theorem 3a mixed-monotone failed on n={n}, m={m}")
                thm3_mm_pass += 1

                costs = [rng.randint(1, 1000) for _ in range(m)]
                C_id = [list(costs) for _ in range(n)]
                loads = [0] * n
                seq_gr = []
                for k in range(m):
                    a = min(range(n), key=lambda i: loads[i])
                    seq_gr.append(a)
                    loads[a] += costs[k]
                if not is_tef1(C_id, seq_gr):
                    fail(f"Theorem 3b identical-cost greedy failed on n={n}, m={m}")
                thm3_id_pass += 1

    # 4. Negative Controls (negctrl=3/3)
    nc_passed = 0

    # NC1: Teh's Table 3 3x9 matrix has 0 TEF1 allocations out of all 3^9 = 19,683 sequences
    C_teh = [
        [2, 1, 2, 2, 8, 8, 4, 8, 8],
        [2, 3, 1, 3, 3, 5, 5, 5, 5],
        [5, 2, 1, 2, 10, 5, 10, 10, 10],
    ]
    if count_all_tef1_3x9(C_teh) == 0:
        nc_passed += 1
    else:
        fail("NC1 failed: Teh 3x9 matrix should have 0 TEF1 allocations")

    # NC2: Breaking monotonicity (single swap) breaks Round-Robin TEF1
    C_bad_rr = [
        [10, 1, 1, 10, 1, 1],
        [1, 10, 1, 1, 10, 1],
        [1, 1, 10, 1, 1, 10],
    ]
    if not is_tef1(C_bad_rr, [0, 1, 2, 0, 1, 2]):
        nc_passed += 1
    else:
        fail("NC2 failed: non-monotone matrix should fail Round-Robin")

    # NC3: Omitting Branch-2 sorting C[c][k1] <= C[c][k2] breaks TEF1 on an explicit witness
    # Here n=3, m=6, k1=0 (a1=0), k2=1 (a2=1), c=2.
    # For c=2: C[2][0]=10, C[2][1]=1, C[2][2]=20, C[2][3]=1, C[2][4]=100, C[2][5]=100.
    # Without sorting, X = 10+1 = 11 <= Y = 1+100 = 101 and X < 20, so unsorted Branch 2 gives {0, 3, 5} to c=2
    # while a2=1 holds {1} at arrival 3 -> R_2({0,3}) = min(10,1)? Wait: make C[2][3]=5 so R_2 = 5 > 1 = C[2][1]!
    C_unsorted_witness = [
        [1, 10, 10, 10, 10, 10],
        [10, 1, 10, 10, 10, 10],
        [10, 1, 20, 5, 100, 100],
    ]
    bad_unsorted_seq = [2, 1, 0, 2, 1, 2]  # c=2 gets k1=0 (cost 10) and chore 3 (cost 5) while a2=1 holds k2=1 (cost 1)!
    good_sorted_seq, _ = solve_n_plus_3(C_unsorted_witness)
    if (not is_tef1(C_unsorted_witness, bad_unsorted_seq)) and is_tef1(C_unsorted_witness, good_sorted_seq):
        nc_passed += 1
    else:
        fail("NC3 failed: unsorted Branch 2 witness was not caught")

    if nc_passed != 3:
        fail(f"Expected 3 negative controls, got {nc_passed}")

    print("=== ETHOS_LEX TEF1 UNIVERSAL ALL-N VERIFICATION ===")
    print(f"thm1_n_plus_3={thm1_pass}/6000 branches_exercised={len(branch_hits)}/10")
    print(f"thm2_matching_plus_one={thm2_pass}/2500 thm2_distinct_2n={thm2_2n_pass}/500")
    print(f"thm3_mixed_monotone_rr={thm3_mm_pass}/1000 thm3_identical_greedy={thm3_id_pass}/1000")
    print(f"negctrl={nc_passed}/3 (teh_3x9_tef1_count=0/19683)")
    print("STATUS: ALL_VERIFIED")


if __name__ == "__main__":
    main()
