"""
Exact pure-Python verifier for:
  Exact Fixed-Cardinality OR-Signature Hamming Distance for Laminar Families
  (All j >= 3) and Sharp Counterexample Separation at j = 1, 2.

Contract:
  - Python 3.9+ standard library only
  - 0 float, 0 assert (safe under /usr/bin/python3 -I -B -O)
  - Exact integer Prüfer-tree enumeration and bitmask OR-signature arithmetic
  - 3 explicit negative controls (negctrl=3/3)
"""

from itertools import combinations, product
import sys


def prufer_to_rooted_laminar(seq, n):
    """
    Decode Prüfer sequence `seq` of length n - 2 into a tree on 0..n-1 rooted at 0.
    Return laminar list of upstream supports U(v) cap K for v in 1..n-1,
    where K = {1, ..., n - 1}.
    """
    deg = [1] * n
    for x in seq:
        deg[x] += 1
    adj = [[] for _ in range(n)]
    for x in seq:
        for leaf in range(n):
            if deg[leaf] == 1:
                adj[x].append(leaf)
                adj[leaf].append(x)
                deg[x] -= 1
                deg[leaf] -= 1
                break
    rem = [i for i in range(n) if deg[i] == 1]
    u, v = rem[0], rem[1]
    adj[u].append(v)
    adj[v].append(u)

    # Root at 0 via iterative DFS to compute upstream bitmasks over K = {1..n-1}
    parent = [-1] * n
    order = [0]
    stack = [0]
    while stack:
        curr = stack.pop()
        for nb in adj[curr]:
            if nb != parent[curr]:
                parent[nb] = curr
                order.append(nb)
                stack.append(nb)

    # Bit i represents candidate i + 1 (so K = {1..n-1} maps to bits 0..n-2)
    up_mask = [0] * n
    for node in reversed(order):
        if node > 0:
            up_mask[node] |= (1 << (node - 1))
        if parent[node] != -1:
            up_mask[parent[node]] |= up_mask[node]

    return [up_mask[v] for v in range(1, n)]


def min_or_hamming_fixed_j(tests_with_mult, k_size, j):
    """
    Exact minimum OR-signature Hamming distance over all distinct j-subsets
    of {0, ..., k_size - 1}.
    """
    subsets = []
    for comb in combinations(range(k_size), j):
        m = 0
        for bit in comb:
            m |= (1 << bit)
        subsets.append(m)

    best = None
    for a, b in combinations(subsets, 2):
        dist = 0
        for smask, mult in tests_with_mult:
            ha = 1 if (smask & a) else 0
            hb = 1 if (smask & b) else 0
            if ha != hb:
                dist += mult
        if best is None or dist < best:
            best = dist
    return best


def min_or_hamming_upto_s(tests_with_mult, k_size, s):
    """
    Exact minimum OR-signature Hamming distance over all distinct nonempty
    subsets of size <= s of {0, ..., k_size - 1}.
    """
    subsets = []
    for sz in range(1, s + 1):
        for comb in combinations(range(k_size), sz):
            m = 0
            for bit in comb:
                m |= (1 << bit)
            subsets.append(m)

    best = None
    for a, b in combinations(subsets, 2):
        dist = 0
        for smask, mult in tests_with_mult:
            ha = 1 if (smask & a) else 0
            hb = 1 if (smask & b) else 0
            if ha != hb:
                dist += mult
        if best is None or dist < best:
            best = dist
    return best


def private_counts(tests_with_mult, k_size):
    u = [0] * k_size
    for smask, mult in tests_with_mult:
        if smask > 0 and (smask & (smask - 1)) == 0:
            idx = smask.bit_length() - 1
            u[idx] += mult
    return u


def main():
    fails = 0

    # ------------------------------------------------------------------
    # 1. Theorem 1: Exhaustive Prüfer-tree verification of fixed-card j >= 3
    #    - All 5^3 = 125 labelled trees on n = 5 (|K| = 4, j = 3)
    #    - All 6^4 = 1296 labelled trees on n = 6 (|K| = 5, j = 3 and j = 4)
    #    With nontrivial deterministic varying multiplicities m(S) = 1 + (popcount + idx) % 4
    # ------------------------------------------------------------------
    n5_j3_ok = 0
    for seq in product(range(5), repeat=3):
        supports = prufer_to_rooted_laminar(seq, 5)
        tests = [(sm, 1 + ((bin(sm).count("1") + idx) % 4)) for idx, sm in enumerate(supports)]
        u = private_counts(tests, 4)
        u_sorted = sorted(u)
        want = u_sorted[0] + u_sorted[1]
        got = min_or_hamming_fixed_j(tests, 4, 3)
        if got == want:
            n5_j3_ok += 1
        else:
            fails += 1

    n6_j3_ok = 0
    n6_j4_ok = 0
    for seq in product(range(6), repeat=4):
        supports = prufer_to_rooted_laminar(seq, 6)
        tests = [(sm, 1 + ((bin(sm).count("1") + idx) % 4)) for idx, sm in enumerate(supports)]
        u = private_counts(tests, 5)
        u_sorted = sorted(u)
        want = u_sorted[0] + u_sorted[1]
        if min_or_hamming_fixed_j(tests, 5, 3) == want:
            n6_j3_ok += 1
        else:
            fails += 1
        if min_or_hamming_fixed_j(tests, 5, 4) == want:
            n6_j4_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 2. Theorem 2: Exact sharpness family for j = 1, 2 (M = 1..10)
    #    Confirm gap = M at j = 1 and j = 2, and gap = 0 at j = 3 on same family!
    # ------------------------------------------------------------------
    sharp_ok = 0
    for M in range(1, 11):
        U = 10 * M
        # j = 1 family on K = {0, 1, 2}: u = (0, U, 0), shared {0, 1} mult M
        fam1 = [(0b010, U), (0b011, M)]
        d1 = min_or_hamming_fixed_j(fam1, 3, 1)
        # j = 2 family on K = {0, 1, 2, 3}: u = (0, U, 0, U), shared {0,1} mult M, {2,3} mult M
        fam2 = [(0b0010, U), (0b1000, U), (0b0011, M), (0b1100, M)]
        d2 = min_or_hamming_fixed_j(fam2, 4, 2)
        d3 = min_or_hamming_fixed_j(fam2, 4, 3)
        if d1 == M and d2 == M and d3 == 0:
            sharp_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 3. Theorem 3: Unknown cardinality 1 <= |A| <= s (s = 2, 3) on all 125 trees (n = 5)
    # ------------------------------------------------------------------
    n5_unk_ok = 0
    for seq in product(range(5), repeat=3):
        supports = prufer_to_rooted_laminar(seq, 5)
        tests = [(sm, 1 + ((bin(sm).count("1") + idx) % 4)) for idx, sm in enumerate(supports)]
        u = private_counts(tests, 4)
        want = min(u)
        if min_or_hamming_upto_s(tests, 4, 2) == want and min_or_hamming_upto_s(tests, 4, 3) == want:
            n5_unk_ok += 1
        else:
            fails += 1

    # ------------------------------------------------------------------
    # 4. Negative Controls (negctrl=3/3)
    # ------------------------------------------------------------------
    negctrl = 0

    # NC1: Non-laminar family on K = {0,1,2,3,4} at j = 3 breaks min(u_x + u_y)!
    # u = (0, 0, 10, 10, 10), non-laminar sets {0,2}, {0,3}, {0,4} each mult 5
    non_lam = [(1 << 2, 10), (1 << 3, 10), (1 << 4, 10), (0b00101, 5), (0b01001, 5), (0b10001, 5)]
    if min_or_hamming_fixed_j(non_lam, 5, 3) == 5:
        negctrl += 1
    else:
        fails += 1

    # NC2: j = 2 laminar counterexample with M = 10 gives min_d = 10 > 0
    fam2_nc = [(0b0010, 100), (0b1000, 100), (0b0011, 10), (0b1100, 10)]
    if min_or_hamming_fixed_j(fam2_nc, 4, 2) == 10:
        negctrl += 1
    else:
        fails += 1

    # NC3: j = 1 laminar counterexample with M = 10 gives min_d = 10 > 0
    fam1_nc = [(0b010, 100), (0b011, 10)]
    if min_or_hamming_fixed_j(fam1_nc, 3, 1) == 10:
        negctrl += 1
    else:
        fails += 1

    if fails != 0:
        print(f"LAMINAR_OR_DISTANCE_REPLAY_FAIL fails={fails}")
        sys.exit(1)

    print(
        "LAMINAR_OR_DISTANCE_REPLAY_PASS "
        f"n5_j3={n5_j3_ok}/125 "
        f"n6_j3={n6_j3_ok}/1296 "
        f"n6_j4={n6_j4_ok}/1296 "
        f"sharp_j12={sharp_ok}/10 "
        f"n5_unk_s23={n5_unk_ok}/125 "
        f"negctrl={negctrl}/3"
    )


if __name__ == "__main__":
    main()
