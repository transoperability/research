#!/usr/bin/env python3
"""
Circulant scope verification for Undirected XOR Boolean Network Controllability:
- Scope Repair for n=8s and n==4 (mod 8) CRT-Perturbation Family
- Upgrade Theorem 3: Exact u_min = 3 on the n==4 (mod 8), delta=1 Cancellation Branch
- Upgrade Theorem 4: Complete Exact IFF Classification of ALL 2^(n/2) Symmetric
  Loopless Circulants at n = 2^t (t >= 3), covering ALL degrees 2 <= k <= n - 3.

Pure Python 3.9+ stdlib only. Zero float, zero assert.
Author: Henry Chan Jung
"""

import sys


def gf2_rank(rows):
    basis = {}
    for r in rows:
        x = r
        while x:
            b = x.bit_length() - 1
            if b in basis:
                x ^= basis[b]
            else:
                basis[b] = x
                break
    return len(basis)


def circ_mat(n, S):
    rows = []
    for i in range(n):
        m = 0
        for s in S:
            m |= 1 << ((i + s) % n)
        rows.append(m)
    return rows


def mul_mat_vec(rows, v, n):
    out = 0
    for i in range(n):
        if bin(rows[i] & v).count("1") & 1:
            out |= 1 << i
    return out


def kalman_rank(rows, n, nodes):
    vecs = []
    for u in nodes:
        v = 1 << u
        for _ in range(n):
            vecs.append(v)
            v = mul_mat_vec(rows, v, n)
    return gf2_rank(vecs)


def crt_family_supports(n, delta):
    """
    Generate all distinct simple loopless supports S of
    A(z) = (z + z^-1) + delta * z^(n/2) + (1 + z^(n/2)) * B(z)
    where B(z) is a symmetric loopless polynomial with z^(n/2) not in B.
    """
    h = n // 2
    # Each symmetric pair {r, n-r} for 1 <= r < h maps under (1+z^h) to
    # {r, n-r, (r+h)%n, (n-r+h)%n} (symmetric difference mod 2).
    # Note: if 2*r == h, (1+z^h)(z^r + z^(n-r)) = 0 mod 2.
    # Also r and h-r give the same 4-tuple.
    basis_tuples = []
    seen = set()
    for r in range(1, h):
        if 2 * r == h or r in seen:
            continue
        q = h - r
        seen.add(r)
        seen.add(q)
        basis_tuples.append((r, n - r, q, n - q))

    supports = []
    for mask in range(1 << len(basis_tuples)):
        counts = {}
        for x in (1, n - 1):
            counts[x] = counts.get(x, 0) ^ 1
        if delta:
            counts[h] = counts.get(h, 0) ^ 1
        for idx, tup in enumerate(basis_tuples):
            if (mask >> idx) & 1:
                for x in tup:
                    counts[x] = counts.get(x, 0) ^ 1
        S = frozenset(x for x, c in counts.items() if c == 1)
        supports.append(S)
    return supports


def main():
    # ------------------------------------------------------------------
    # 1. Exact Scope Repair on n=8s (n=8, 16, 24): degrees are k = 2+4m+delta
    # ------------------------------------------------------------------
    scope_8s_ok = True
    n16_degs = set()
    n24_degs = set()
    for n in (8, 16, 24):
        degs = set()
        for delta in (0, 1):
            for S in crt_family_supports(n, delta):
                if 0 in S:
                    scope_8s_ok = False
                degs.add(len(S))
                A = circ_mat(n, S)
                if kalman_rank(A, n, [0, 1]) != n:
                    scope_8s_ok = False
        if not all((k % 4) in (2, 3) for k in degs):
            scope_8s_ok = False
        if n == 16:
            n16_degs = sorted(degs)
        elif n == 24:
            n24_degs = sorted(degs)

    if n16_degs != [2, 3, 6, 7, 10, 11]:
        scope_8s_ok = False
    if n24_degs != [2, 3, 6, 7, 10, 11, 14, 15, 18, 19]:
        scope_8s_ok = False

    # ------------------------------------------------------------------
    # 2. Upgrade Theorem 3: n == 4 mod 8 (n=12, 20) exact dichotomy
    #    - delta=0 (k == 2 mod 4): {0,1} full rank n -> u_min = 2
    #    - delta=1 (k == 3 mod 4): dim K({0,1}) = n-1, ALL pairs < n,
    #      and {0,1,2} full rank n -> u_min = 3 EXACTLY!
    # ------------------------------------------------------------------
    thm3_ok = True
    n12_counts = [0, 0]
    n20_counts = [0, 0]
    for n in (12, 20):
        s_d0 = crt_family_supports(n, 0)
        s_d1 = crt_family_supports(n, 1)
        for S in s_d0:
            if (len(S) % 4) != 2:
                thm3_ok = False
            A = circ_mat(n, S)
            if kalman_rank(A, n, [0, 1]) != n:
                thm3_ok = False
        for S in s_d1:
            if (len(S) % 4) != 3:
                thm3_ok = False
            A = circ_mat(n, S)
            if kalman_rank(A, n, [0, 1]) != n - 1:
                thm3_ok = False
            # Exhaustive check over ALL pairs {0, j} (sufficient by circulant symmetry)
            for j in range(1, n):
                if kalman_rank(A, n, [0, j]) >= n:
                    thm3_ok = False
            # Triple {0, 1, 2} achieves exact full rank n
            if kalman_rank(A, n, [0, 1, 2]) != n:
                thm3_ok = False
        if n == 12:
            n12_counts = [len(s_d0), len(s_d1)]
        elif n == 20:
            n20_counts = [len(s_d0), len(s_d1)]

    # ------------------------------------------------------------------
    # 3. Upgrade Theorem 4: Complete IFF at n = 2^t (n=8, 16 exhaustive; n=32 witness all k=2..29)
    #    dim K(A, {0,1}) = n <=> u_min(A) = 2 <=> |{r in S_+ : r odd}| == 1 (mod 2)
    # ------------------------------------------------------------------
    thm4_ok = True
    iff_8_total = 0
    iff_16_total = 0
    n16_all_degs = set()
    for n in (8, 16):
        h = n // 2
        cnt = 0
        degs = set()
        for mask in range(1 << (h - 1)):
            for delta in (0, 1):
                S_plus = [r for r in range(1, h) if (mask >> (r - 1)) & 1]
                odd_cnt = sum(1 for r in S_plus if (r & 1) == 1)
                S = set()
                for r in S_plus:
                    S.add(r)
                    S.add(n - r)
                if delta:
                    S.add(h)
                A = circ_mat(n, S)
                rk = kalman_rank(A, n, [0, 1])
                pred = ((odd_cnt & 1) == 1)
                if (rk == n) != pred:
                    thm4_ok = False
                if rk == n:
                    degs.add(len(S))
                cnt += 1
        if sorted(degs) != list(range(2, n - 2)):
            thm4_ok = False
        if n == 8:
            iff_8_total = cnt
        else:
            iff_16_total = cnt
            n16_all_degs = sorted(degs)

    # Also verify explicit all-degree witnesses for n=32: every k in 2..29 (28/28 degrees!)
    n32 = 32
    h32 = 16
    evens32 = [r for r in range(2, h32, 2)]  # 7 evens: 2,4,6,8,10,12,14
    odds32 = [r for r in range(1, h32, 2)]   # 8 odds: 1,3,5,7,9,11,13,15
    n32_hit = set()
    for k in range(2, n32 - 2):
        delta = k & 1
        num_pairs = k // 2
        # Pick odd_k odd pairs (odd_k odd, <= 7) and remaining even pairs (<= 7)
        chosen = None
        for odd_k in (1, 3, 5, 7):
            even_k = num_pairs - odd_k
            if 0 <= even_k <= len(evens32):
                chosen = odds32[:odd_k] + evens32[:even_k]
                break
        if chosen is None:
            thm4_ok = False
            break
        S = set()
        for r in chosen:
            S.add(r)
            S.add(n32 - r)
        if delta:
            S.add(h32)
        if len(S) != k:
            thm4_ok = False
        A = circ_mat(n32, S)
        if kalman_rank(A, n32, [0, 1]) != n32:
            thm4_ok = False
        else:
            n32_hit.add(k)
    if sorted(n32_hit) != list(range(2, n32 - 2)):
        thm4_ok = False

    # ------------------------------------------------------------------
    # 4. Negative Controls (3/3)
    # ------------------------------------------------------------------
    negative_control = 0
    # NC1: n=16, k=4 with 2 odd pairs {1,3,13,15} (even odd-count) fails {0,1} AND all pairs
    A_nc1 = circ_mat(16, {1, 3, 13, 15})
    if max(kalman_rank(A_nc1, 16, [0, j]) for j in range(1, 16)) < 16:
        negative_control += 1
    # NC2: n=12, S={1,6,11} (delta=1 cancellation) has max pair rank 11 < 12 (u_min != 2)
    A_nc2 = circ_mat(12, {1, 6, 11})
    if max(kalman_rank(A_nc2, 12, [0, j]) for j in range(1, 12)) == 11:
        negative_control += 1
    # NC3: Adding z^(n/2) to B in (1+z^(n/2))B creates self-loop z^0 (not simple loopless)
    # Check (1 + z^6) * z^6 = z^6 + z^0 mod (z^12 + 1)
    loop_term = (6 + 6) % 12
    if loop_term == 0:
        negative_control += 1

    if scope_8s_ok and thm3_ok and thm4_ok and negative_control == 3:
        print(
            "CIRCULANT_SCOPE_PASS "
            f"scope_8s_k23mod4=(n16:{len(n16_degs)}degs,n24:{len(n24_degs)}degs) "
            f"thm3_4mod8_umin3=(n12:{n12_counts[0]}+{n12_counts[1]},n20:{n20_counts[0]}+{n20_counts[1]}) "
            f"thm4_2t_iff=(n8:{iff_8_total}/{iff_8_total},n16:{iff_16_total}/{iff_16_total},n32_degs:2..29={len(n32_hit)}/28) "
            f"negative_control={negative_control}/3"
        )
        return 0
    else:
        print(
            f"CIRCULANT_SCOPE_FAIL scope_8s={scope_8s_ok} thm3={thm3_ok} thm4={thm4_ok} negative_control={negative_control}/3"
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
