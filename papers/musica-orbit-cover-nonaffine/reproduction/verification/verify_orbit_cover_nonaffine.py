#!/usr/bin/env python3
"""
Pure stdlib verification script for MUSICA_ORBIT_COVER_NONAFFINE (arXiv:2604.02373v2).
Zero asserts, zero floats, pure integer arithmetic.
"""

from collections import Counter
from itertools import combinations
import math
import sys


def canonical_affine(A, n):
    A_set = set(A)
    best = None
    for u in range(1, n):
        if math.gcd(u, n) != 1:
            continue
        uA = [(u * a) % n for a in A_set]
        for s in uA:
            shifted = tuple(sorted((x - s) % n for x in uA))
            if best is None or shifted < best:
                best = shifted
    return best


def facets_of(A, n):
    return [frozenset((x - a) % n for a in A) for x in range(n)]


def nerve_signature(A, n):
    facets = facets_of(A, n)
    pair_cnt = [sum(1 for f in facets if 0 in f and v in f) for v in range(1, n)]
    f0 = [f for f in facets if 0 in f]
    triples = Counter()
    for i in range(1, n):
        for j in range(i + 1, n):
            triples[sum(1 for f in f0 if i in f and j in f)] += 1
    return (tuple(sorted(pair_cnt)), tuple(sorted(triples.items())))


def find_nerve_iso(A1, A2, n):
    F1 = facets_of(A1, n)
    F2_list = facets_of(A2, n)
    F2 = set(F2_list)
    if len(set(F1)) != n or len(F2) != n:
        return None
    P1 = [[sum(1 for f in F1 if u in f and v in f) for v in range(n)] for u in range(n)]
    P2 = [[sum(1 for f in F2_list if u in f and v in f) for v in range(n)] for u in range(n)]
    used = [False] * n
    pi = [-1] * n
    pi[0] = 0
    used[0] = True
    facets1_by_max = [[] for _ in range(n)]
    for f in F1:
        facets1_by_max[max(f)].append(f)

    def bt(idx):
        if idx == n:
            return list(pi)
        p1_row = P1[idx]
        for y in range(1, n):
            if used[y]:
                continue
            p2_row = P2[y]
            mismatch = False
            for prev in range(idx):
                if p1_row[prev] != p2_row[pi[prev]]:
                    mismatch = True
                    break
            if mismatch:
                continue
            pi[idx] = y
            used[y] = True
            ok = True
            for f in facets1_by_max[idx]:
                if frozenset(pi[v] for v in f) not in F2:
                    ok = False
                    break
            if ok:
                res = bt(idx + 1)
                if res is not None:
                    return res
            used[y] = False
            pi[idx] = -1
        return None

    return bt(1)


def verify_facet_map(A1, A2, n, pi):
    if len(pi) != n or sorted(pi) != list(range(n)):
        return False
    F1 = facets_of(A1, n)
    F2 = set(facets_of(A2, n))
    if len(set(F1)) != n or len(F2) != n:
        return False
    img = {frozenset(pi[v] for v in f) for f in F1}
    return img == F2


def is_affine_equiv(A1, A2, n):
    s2 = set(a % n for a in A2)
    for u in range(1, n):
        if math.gcd(u, n) != 1:
            continue
        uA1 = [(u * a) % n for a in A1]
        for v in range(n):
            if set((x + v) % n for x in uA1) == s2:
                return True
    return False


def main():
    checks = 0
    fails = 0

    def record(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print(f"FAIL: {label}")

    # The one-point scale has only one nonempty defining set.
    small_hits = 0
    for n in range(2, 16):
        for k in range(1, n):
            if math.gcd(n, k) != 1:
                continue
            reps = {}
            for comb in combinations(range(1, n), k - 1):
                A = (0,) + comb
                c = canonical_affine(A, n)
                if c not in reps:
                    reps[c] = A
            by_inv = {}
            for c in reps:
                by_inv.setdefault(nerve_signature(c, n), []).append(c)
            for inv, cs in by_inv.items():
                if len(cs) < 2:
                    continue
                for i in range(len(cs)):
                    for j in range(i + 1, len(cs)):
                        if find_nerve_iso(cs[i], cs[j], n) is not None:
                            small_hits += 1
    record(small_hits == 0, f"minimality_n2_to_15 hits={small_hits}")

    # 2. Free non-primitive witness (n=8, k=4)
    A1_8 = (0, 1, 2, 5)
    A2_8 = (0, 1, 3, 4)
    pi_8 = [0, 1, 6, 7, 4, 5, 2, 3]
    record(
        math.gcd(8, 4) == 4
        and verify_facet_map(A1_8, A2_8, 8, pi_8)
        and not is_affine_equiv(A1_8, A2_8, 8),
        "n8_k4_free_counterexample",
    )

    # 3. Exhaustive n=16 primitive counts across k in {3, 5, 7, 9, 11, 13}
    n16_counts = {}
    for k in (3, 5, 7, 9, 11, 13):
        reps = {}
        for comb in combinations(range(1, 16), k - 1):
            A = (0,) + comb
            c = canonical_affine(A, 16)
            if c not in reps:
                reps[c] = A
        by_inv = {}
        for c in reps:
            by_inv.setdefault(nerve_signature(c, 16), []).append(c)
        cnt = 0
        for inv, cs in by_inv.items():
            if len(cs) < 2:
                continue
            for i in range(len(cs)):
                for j in range(i + 1, len(cs)):
                    pi = find_nerve_iso(cs[i], cs[j], 16)
                    if pi is not None:
                        cnt += 1
                        ok_pair = verify_facet_map(cs[i], cs[j], 16, pi) and not is_affine_equiv(cs[i], cs[j], 16)
                        record(ok_pair, f"n16_k{k}_pair_{cnt}")
        n16_counts[k] = cnt
    expected_n16 = {3: 0, 5: 2, 7: 5, 9: 5, 11: 2, 13: 0}
    record(n16_counts == expected_n16, f"n16_counts={n16_counts}")

    # 4. Infinite primitive k = 4t - 1 family for t = 2..12 (n = 16..96)
    for t in range(2, 13):
        n = 8 * t
        tau = 4 * t
        k = 4 * t - 1
        omitted = {2 * t + 1, 2 * t + 3, 6 * t + 1, 6 * t + 3}
        odds = [x for x in range(1, n, 2) if x not in omitted]
        B1 = [0, 2, 4] + odds
        B2 = [0, 4, tau + 2] + odds
        pi = [x if x % 4 < 2 else (x + tau) % n for x in range(n)]
        ok_fam = (
            len(B1) == k
            and len(B2) == k
            and math.gcd(n, k) == 1
            and verify_facet_map(B1, B2, n, pi)
            and not is_affine_equiv(B1, B2, n)
        )
        record(ok_fam, f"infinite_4tm1_t{t}")

    # 5. Fixed-k=5 infinite family for t = 2..15 (primitive whenever 5 does not divide t)
    for t in range(2, 16):
        n = 8 * t
        tau = 4 * t
        B1_5 = [0, 1, 2, 4, tau + 1]
        B2_5 = [0, 1, 4, tau + 1, tau + 2]
        pi = [x if x % 4 < 2 else (x + tau) % n for x in range(n)]
        ok5 = (
            len(B1_5) == 5
            and len(B2_5) == 5
            and (t % 5 == 0 or math.gcd(n, 5) == 1)
            and verify_facet_map(B1_5, B2_5, n, pi)
            and not is_affine_equiv(B1_5, B2_5, n)
        )
        record(ok5, f"infinite_k5_t{t}")

    # 6. Positive control: Theorem 4.1 (n=7, k=3) holds cleanly
    reps7 = {}
    for comb in combinations(range(1, 7), 2):
        A = (0,) + comb
        c = canonical_affine(A, 7)
        if c not in reps7:
            reps7[c] = A
    iso7 = find_nerve_iso((0, 1, 2), (0, 1, 3), 7)
    record(len(reps7) == 2 and iso7 is None, f"posctrl_theorem_4_1_n7_k3_orbits={len(reps7)}")

    # 7. Four negative controls
    # NC1: Non-isomorphic primitive covers (0,1,2,4,9) vs (0,1,2,3,4) in Z_16
    record(find_nerve_iso((0, 1, 2, 4, 9), (0, 1, 2, 3, 4), 16) is None, "negctrl_non_iso_n16")
    # NC2: Affine-equivalent primitive covers ARE detected as affine-equivalent
    record(is_affine_equiv((0, 1, 2, 4, 9), (0, 3, 6, 12, 11), 16), "negctrl_affine_match")
    # NC3: Broken map (non-bijection) rejected by verify_facet_map
    bad_pi = list(range(16))
    bad_pi[15] = 0
    record(not verify_facet_map((0, 1, 2, 4, 9), (0, 1, 3, 5, 8), 16, bad_pi), "negctrl_non_bij")
    # NC4: Non-free periodic set {0, 3} mod 6 has only 3 distinct translates < 6
    record(find_nerve_iso((0, 3), (0, 1), 6) is None, "negctrl_periodic_stab")

    odd_orders = []
    for m in (3, 5, 7, 9):
        n = m**3
        shared = {1 + m*m*i for i in range(m)}
        a, b = {0, m} | shared, {0, m+m*m} | shared
        pi = [(x + m*m*(x//m)) % n for x in range(n)]
        direct = all(((x-j) % n in a) == ((pi[x]-pi[j]) % n in b)
                     for x in range(n) for j in range(n))
        affine = any({(u*x+v) % n for x in a} == b
                     for u in range(n) if math.gcd(u, n) == 1 for v in b)
        record(math.gcd(n, m+2) == 1 and direct and not affine
               and verify_facet_map(a, b, n, pi), f"odd_cube_n{n}")
        odd_orders.append(n)

    print(
        f"VERIFIED_MUSICA_ORBIT_COVER checks={checks} fails={fails} "
        f"min_n=16 small_hits={small_hits} n16_k5={n16_counts[5]} n16_k7={n16_counts[7]} odd_cubes={len(odd_orders)}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
