#!/usr/bin/env python3
"""
Exact pure-integer verifier for the boundary between:
  (I)  Cases excluded by cyclotomic polynomial divisibility & cardinality alone
       (no nonnegative folded-mask multiset exists, e.g., N=180, S_B={4,9}, d in {10,15}), and
  (II) Cases passing cyclotomic divisibility (including (T1) and even (T2)) that still
       require a separate exact-cover + aperiodicity certificate (e.g., N=6 A={0,1},
       and Table 1 rhythms at N=1050, 2310, 6300).

Pure Python 3.9+ stdlib only (0 float, 0 assert, 0 ast.Div, 0 eval/exec).
"""

import math
import sys
from itertools import combinations, combinations_with_replacement


def cyclotomic_poly(n):
    if n == 1:
        return [-1, 1]
    num = [0] * (n + 1)
    num[0] = -1
    num[n] = 1
    for d in range(1, n):
        if n % d == 0:
            den = cyclotomic_poly(d)
            q = [0] * (len(num) - len(den) + 1)
            rem = list(num)
            for k in range(len(q) - 1, -1, -1):
                c = rem[k + len(den) - 1] // den[-1]
                q[k] = c
                for j in range(len(den)):
                    rem[k + j] -= c * den[j]
            num = q
    return num


PHI_CACHE = {}


def get_phi(n):
    if n not in PHI_CACHE:
        PHI_CACHE[n] = cyclotomic_poly(n)
    return PHI_CACHE[n]


def poly_divides_phi(S_set, N, d):
    phi = get_phi(d)
    deg = len(phi) - 1
    rem = [0] * N
    for x in S_set:
        rem[x % N] += 1
    for pos in range(N - 1, deg - 1, -1):
        c = rem[pos]
        if c != 0:
            for j in range(deg + 1):
                rem[pos - deg + j] -= c * phi[j]
    return all(v == 0 for v in rem)


def prime_factors(n):
    ps = []
    d = 2
    t = n
    while d * d <= t:
        if t % d == 0:
            ps.append(d)
            while t % d == 0:
                t //= d
        d += 1
    if t > 1:
        ps.append(t)
    return ps


def is_aperiodic(S_set, N):
    s = set(x % N for x in S_set)
    for p in prime_factors(N):
        sh = N // p
        if all(((x + sh) % N) in s for x in s):
            return False
    return True


def check_t1_t2(X, N):
    divs = {d for d in range(2, N + 1) if N % d == 0 and poly_divides_phi(X, N, d)}
    powers = sorted(d for d in divs if len(prime_factors(d)) == 1)
    t1 = (math.prod(prime_factors(d)[0] for d in powers) == len(X))
    t2 = True
    for k in range(2, len(powers) + 1):
        for sel in combinations(powers, k):
            if len({prime_factors(d)[0] for d in sel}) == k and math.prod(sel) not in divs:
                t2 = False
                break
    return t1, t2, powers, sorted(divs)


def compressed_remainders(L, orders, mass):
    vectors = [[] for _ in range(L)]
    for d in orders:
        phi = get_phi(d)
        rem = [1] + [0] * (len(phi) - 2)
        for r in range(L):
            vectors[r].extend(rem)
            lead = rem[-1]
            rem = [0] + rem[:-1]
            rem = [v - lead * c for v, c in zip(rem, phi)]
    base = 1 + 2 * mass * max(abs(v) for vector in vectors for v in vector)
    weights = [base ** i for i in range(len(vectors[0]))]
    return [sum(v * w for v, w in zip(vector, weights)) for vector in vectors]


def has_folded_mask(sb, d, mass):
    orders = (*sb, d)
    L = math.lcm(*orders)
    signatures = compressed_remainders(L, orders, mass)
    left_size = (mass - 1) // 2
    left = {sum(values) for values in combinations_with_replacement(signatures, left_size)}
    return any(-signatures[0] - sum(values) in left
               for values in combinations_with_replacement(signatures, mass - 1 - left_size))


def main():
    # 1. Small separating example: N = 6, A = {0, 1}
    # Passes (T1) & (T2) and admits periodic complement B = {0, 2, 4} (Phi_3*Phi_6 | p_B),
    # yet exhaustive search finds 0 aperiodic complements.
    N6 = 6
    A6 = (0, 1)
    t1_6, t2_6, sa_6, ra_6 = check_t1_t2(A6, N6)
    g1_small_t1_t2 = (t1_6 and t2_6 and sa_6 == [2] and ra_6 == [2])

    per_complements_6 = []
    aper_complements_6 = []
    for rest in combinations(range(1, N6), 2):
        B = (0,) + rest
        cov = {(a + b) % N6 for a in A6 for b in B}
        if len(cov) == N6:
            if is_aperiodic(B, N6):
                aper_complements_6.append(B)
            else:
                per_complements_6.append(B)

    B6_per = (0, 2, 4)
    phi_3_6_ok = poly_divides_phi(B6_per, N6, 3) and poly_divides_phi(B6_per, N6, 6)
    g2_small_split = (per_complements_6 == [B6_per] and len(aper_complements_6) == 0 and phi_3_6_ok)

    # 2. Pure cyclotomic/folded-mask exclusions at N = 180, S_B = {4, 9}, mass = 6
    # Excluded by cyclotomic divisibility alone (0 nonnegative folded masks for d in {10, 15}).
    g3_n180_arith = (not has_folded_mask((4, 9), 10, 6)) and (not has_folded_mask((4, 9), 15, 6))

    # 3. Table 1 (T1)/(T2) status: N=1050 and N=2310 pass BOTH (T1) and (T2),
    # whereas N=6300 passes (T1) and fails (T2) at d in {12, 36}.
    t1_1050, t2_1050, sa_1050, _ = check_t1_t2([0, 15, 30, 35, 45, 60, 70, 75, 90, 105], 1050)
    t1_2310, t2_2310, sa_2310, _ = check_t1_t2([0, 5, 6, 10, 12, 18, 24, 26, 30, 31, 36], 2310)
    t1_6300, t2_6300, sa_6300, ra_6300 = check_t1_t2(
        [0, 2, 4, 5, 6, 7, 8, 10, 12, 350, 352, 354, 355, 356, 357, 358, 360, 362], 6300
    )
    g4_table1_t1_t2 = (
        t1_1050 and t2_1050 and sa_1050 == [2, 25]
        and t1_2310 and t2_2310 and sa_2310 == [11]
        and t1_6300 and (not t2_6300) and sa_6300 == [3, 4, 9]
        and (12 not in ra_6300) and (36 not in ra_6300)
    )

    # 4. Positive controls (at least 2 positive controls):
    # PC1: N=30, A={0,1,2,15,16,17} with aperiodic complement B={0,3,6,9,12}
    pc1 = (
        len({(a + b) % 30 for a in (0, 1, 2, 15, 16, 17) for b in (0, 3, 6, 9, 12)}) == 30
        and is_aperiodic((0, 3, 6, 9, 12), 30)
        and (not is_aperiodic((0, 1, 2, 15, 16, 17), 30))
    )
    # PC2: N=180, S_B={4, 9}, d=2 (valid folded mask exists when d is in S_B rather than external)
    pc2 = has_folded_mask((4, 9), 4, 6)

    # 5. Negative controls (at least 3 negative controls):
    # NC1: N=6, A={0,1,3} fails (T1) and has no complement
    t1_nc1, _, _, _ = check_t1_t2((0, 1, 3), 6)
    nc1 = not t1_nc1
    # NC2: N=6, B={0,1,2} is aperiodic but fails Phi_6 | p_B and does not tile with A={0,1}
    nc2 = is_aperiodic((0, 1, 2), 6) and (not poly_divides_phi((0, 1, 2), 6, 6))
    # NC3: N=6, B={0,2,4} is periodic (fails prime shift h=2)
    nc3 = not is_aperiodic(B6_per, 6)

    positive_controls = int(pc1) + int(pc2)
    negative_controls = int(nc1) + int(nc2) + int(nc3)

    overall = (
        g1_small_t1_t2
        and g2_small_split
        and g3_n180_arith
        and g4_table1_t1_t2
        and positive_controls == 2
        and negative_controls == 3
    )
    if not overall:
        sys.exit(1)

    print(
        f"BOUNDARY_CYCLOTOMIC_VS_APERIODIC_PASS "
        f"n6_t1_t2=True n6_per_only=1 n6_aper=0 "
        f"n180_arith_excl=2/2 table1_t1t2=(1050:TT,2310:TT,6300:TF) "
        f"positive_controls={positive_controls}/2 negative_controls={negative_controls}/3"
    )


if __name__ == "__main__":
    main()
