#!/usr/bin/env python3
"""
Exact pure-Python verifier for:
  Complete Principal-Minor Characterization and Universal Signed-Cycle
  Extinction for Stone's Conjecture at All Orders m >= 4.

Zero floating-point operations, zero assert statements, Python 3.9+ stdlib only.
"""

import itertools
import sys


def check(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def det_bareiss(mat):
    """Exact fraction-free integer determinant via Bareiss algorithm."""
    n = len(mat)
    a = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = -1
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    pivot = i
                    break
            if pivot == -1:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                a[i][j] = num // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def make_cycle_matrix(signs):
    m = len(signs)
    b = [[0] * m for _ in range(m)]
    for i in range(m):
        b[i][(i + 1) % m] = signs[i]
    return b


def make_m_and_m_alpha(signs, c, r, d=1):
    m = len(signs)
    mat = [[0] * (m + 1) for _ in range(m + 1)]
    piv = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m):
        mat[i][(i + 1) % m] = signs[i]
        mat[i][m] = c[i]
        mat[m][i] = r[i]
        piv[(i + 1) % m][i] = signs[i]
        piv[i][m] = -signs[(i - 1) % m] * c[(i - 1) % m]
        piv[m][i] = signs[i] * r[(i + 1) % m]
    mat[m][m] = d
    piv[m][m] = d - sum(signs[i] * r[(i + 1) % m] * c[i] for i in range(m))
    return mat, piv


def all_minors_lt_m_nonneg(signs, c, r):
    m = len(signs)
    mat, piv = make_m_and_m_alpha(signs, c, r)
    for k_sz in range(1, m - 1):
        for comb in itertools.combinations(range(m), k_sz):
            idxs = list(comb) + [m]
            sub_m = [[mat[i][j] for j in idxs] for i in idxs]
            if det_bareiss(sub_m) < 0:
                return False
            sub_p = [[piv[i][j] for j in idxs] for i in idxs]
            if det_bareiss(sub_p) < 0:
                return False
    return True


def two_rule_criterion(signs, c, r):
    m = len(signs)
    for i in range(m):
        if r[i] != 0:
            allowed = {i, (i - 1) % m, (i - 2) % m}
            for u in range(m):
                if u not in allowed and c[u] != 0:
                    return False
    for u in range(m):
        if -c[u] * r[u] < 0:
            return False
        if signs[u] * signs[(u + 1) % m] * c[u] * r[(u + 2) % m] < 0:
            return False
    return True


def row_survives_criterion(signs, r):
    m = len(signs)
    supp = [i for i in range(m) if r[i] != 0]
    for u in range(m):
        arc = {u, (u + 1) % m, (u + 2) % m}
        if all(i in arc for i in supp):
            sigma_u = signs[u] * signs[(u + 1) % m]
            if sigma_u * r[u] * r[(u + 2) % m] <= 0:
                return True
    return False


def is_contiguous_arc(m, subset):
    s = set(subset)
    k = len(s)
    if k == 0 or k == m:
        return True
    for start in range(m):
        if all((start + t) % m in s for t in range(k)):
            return True
    return False


def main():
    print("=== THEOREM 1: CONTIGUOUS MONOMIAL LAW, NON-CONTIGUOUS VANISHING & EXACT IFF ===")
    # Part A: Exact monomial & non-contiguous vanishing on dense prime vectors for m=4,5,6
    dense_tests = [
        (4, [1, 1, 1, 1], [2, -3, 5, -7], [11, -13, 17, -19]),
        (4, [1, -1, 1, -1], [2, -3, 5, -7], [11, -13, 17, -19]),
        (5, [1, 1, 1, 1, -1], [2, -3, 5, -7, 11], [13, -17, 19, -23, 29]),
        (6, [1, -1, 1, -1, 1, 1], [2, -3, 5, -7, 11, -13], [17, -19, 23, -29, 31, -37]),
    ]
    total_minor_formulas = 0
    total_noncontig_zeros = 0
    for m, signs, c, r in dense_tests:
        check(det_bareiss(make_cycle_matrix(signs)) == -1, f"det(B) != -1 for m={m}")
        mat, piv = make_m_and_m_alpha(signs, c, r, d=41)
        for k_sz in range(1, m):
            for comb in itertools.combinations(range(m), k_sz):
                idxs = list(comb) + [m]
                dm = det_bareiss([[mat[i][j] for j in idxs] for i in idxs])
                dp = det_bareiss([[piv[i][j] for j in idxs] for i in idxs])
                if not is_contiguous_arc(m, comb):
                    check(dm == 0 and dp == 0, f"Non-contiguous minor nonzero at m={m}, {comb}")
                    total_noncontig_zeros += 2
                else:
                    # Find unique start i of contiguous arc
                    starts = [i for i in range(m) if all((i + t) % m in comb for t in range(k_sz))]
                    check(len(starts) == 1, "Unique arc start")
                    st = starts[0]
                    # Check formula for M[A_{st, k_sz} U {k}]
                    prod_s = 1
                    for t in range(k_sz - 1):
                        prod_s *= signs[(st + t) % m]
                    exp_m = ((-1) ** k_sz) * prod_s * c[(st + k_sz - 1) % m] * r[st]
                    # Reorder submatrix in arc order st, st+1, ..., st+k_sz-1, m (even/odd perm doesn't change principal minor!)
                    check(dm == exp_m, f"M formula mismatch at m={m}, st={st}, p={k_sz}: {dm} != {exp_m}")
                    # Check formula for M^alpha[A_{st, k_sz} U {k}]
                    prod_p = 1
                    for t in range(-1, k_sz):
                        prod_p *= signs[(st + t) % m]
                    exp_p = ((-1) ** (k_sz + 1)) * prod_p * c[(st - 1) % m] * r[(st + k_sz) % m]
                    check(dp == exp_p, f"Ma formula mismatch at m={m}, st={st}, q={k_sz}: {dp} != {exp_p}")
                    total_minor_formulas += 2
    print(f"  Dense prime-vector exact checks: contiguous_formulas={total_minor_formulas}/{total_minor_formulas}, noncontig_zeros={total_noncontig_zeros}/{total_noncontig_zeros}")

    # Part B: Exhaustive IFF verification across all 4-cycles (all 4 classes) and all 5-cycles (all 4 classes)
    cycle_classes_4_5 = [
        ("m4_allpos", [1, 1, 1, 1]),
        ("m4_alt", [1, -1, 1, -1]),
        ("m4_adj", [1, 1, -1, -1]),
        ("m4_allneg", [-1, -1, -1, -1]),
        ("m5_allneg", [-1, -1, -1, -1, -1]),
        ("m5_4pos1neg", [1, 1, 1, 1, -1]),
        ("m5_2pos3neg_adj", [1, 1, -1, -1, -1]),
        ("m5_2pos3neg_gap", [1, -1, 1, -1, -1]),
    ]
    total_pairs_iff = 0
    for name, signs in cycle_classes_4_5:
        m = len(signs)
        check(det_bareiss(make_cycle_matrix(signs)) == -1, f"{name}: det != -1")
        mismatches = 0
        surv_ter = 0
        surv_neg = 0
        for r in itertools.product([-1, 0, 1], repeat=m):
            if all(x == 0 for x in r):
                continue
            any_min = False
            for c in itertools.product([-1, 0, 1], repeat=m):
                if all(x == 0 for x in c):
                    continue
                ok_f = two_rule_criterion(signs, c, r)
                ok_m = all_minors_lt_m_nonneg(signs, c, r)
                total_pairs_iff += 1
                if ok_f != ok_m:
                    mismatches += 1
                if ok_m:
                    any_min = True
            check(any_min == row_survives_criterion(signs, r), f"{name}: row criterion mismatch")
            if any_min:
                surv_ter += 1
                if all(x <= 0 for x in r):
                    surv_neg += 1
        check(mismatches == 0, f"{name}: {mismatches} IFF mismatches")
        s_minus = sum(1 for u in range(m) if signs[u] * signs[(u + 1) % m] == -1)
        exp_ter = 44 if m == 4 else 12 * m
        exp_neg = (8 + (3 * s_minus) // 2) if m == 4 else (2 * m + 2 * s_minus)
        check(surv_ter == exp_ter, f"{name}: ternary {surv_ter} != {exp_ter}")
        check(surv_neg == exp_neg, f"{name}: neg-only {surv_neg} != {exp_neg}")
        print(f"  {name:16s} (m={m}, s-={s_minus}): IFF_mismatches=0, ternary={surv_ter}/{3**m-1}, neg_only={surv_neg}/{2**m-1}")

    print("\n=== THEOREMS 2 & 3: HIGHER-ORDER CENSUS (m=6, 7) ===")
    higher_cycles = [
        ("m6_allpos", [1, 1, 1, 1, 1, 1]),
        ("m6_alt4", [1, -1, 1, -1, 1, 1]),
        ("m6_adj2", [1, 1, -1, -1, 1, 1]),
        ("m7_allneg", [-1, -1, -1, -1, -1, -1, -1]),
        ("m7_6pos1neg", [1, 1, 1, 1, 1, 1, -1]),
        ("m7_alt6", [1, -1, 1, -1, 1, -1, 1]),
    ]
    for name, signs in higher_cycles:
        m = len(signs)
        check(det_bareiss(make_cycle_matrix(signs)) == -1, f"{name}: det != -1")
        s_minus = sum(1 for u in range(m) if signs[u] * signs[(u + 1) % m] == -1)
        surv_ter = 0
        surv_neg = 0
        for r in itertools.product([-1, 0, 1], repeat=m):
            if all(x == 0 for x in r):
                continue
            if row_survives_criterion(signs, r):
                surv_ter += 1
                if all(x <= 0 for x in r):
                    surv_neg += 1
        check(surv_ter == 12 * m, f"{name}: ternary {surv_ter} != {12*m}")
        check(surv_neg == 2 * m + 2 * s_minus, f"{name}: neg_only {surv_neg} != {2*m+2*s_minus}")
        print(f"  {name:14s} (m={m}, s-={s_minus}): ternary={surv_ter}/{3**m-1}, neg_only={surv_neg}/{2**m-1}")

    print("\n=== NEGATIVE CONTROLS (3/3) ===")
    neg_pass = 0

    # NC1: det(B) = +1 (signs=[1,1,1,-1] at m=4) breaks Jacobi restriction!
    bad_signs = [1, 1, 1, -1]
    check(det_bareiss(make_cycle_matrix(bad_signs)) == 1, "NC1 det must be +1")
    c_nc1 = [0, 1, 0, 0]
    r_nc1 = [-1, 0, 0, 0]
    # Note c[1]*r[0] = -1 != 0 violates Jacobi, yet ALL minors < 4 of M and M^alpha are >= 0? Wait:
    # Let's check sign: M[{0,1,k}] = s_0 * c_1 * r_0 = 1 * 1 * (-1) = -1; flip c_1 = -1 -> +1!
    c_nc1 = [0, -1, 0, 0]
    check(all_minors_lt_m_nonneg(bad_signs, c_nc1, r_nc1), "NC1 must pass all <m minors when det(B)=+1")
    check(not two_rule_criterion(bad_signs, c_nc1, r_nc1), "NC1 violates Jacobi restriction")
    neg_pass += 1
    print("  NC1 PASS (det(B)=-1 necessity): det(B)=+1 allows c=(0,-1,0,0), r=(-1,0,0,0) passing all <4 minors despite c_1*r_0 != 0")

    # NC2: Alternating 4-cycle k_+=2_alt allows opposite pair N_k={0,2} with nonzero c=(1,0,1,0)
    alt_signs = [1, -1, 1, -1]
    c_nc2 = [1, 0, 1, 0]
    r_nc2 = [-1, 0, -1, 0]
    check(all_minors_lt_m_nonneg(alt_signs, c_nc2, r_nc2), "NC2 must pass all <4 minors on alternating 4-cycle")
    check(not all_minors_lt_m_nonneg([1, 1, 1, 1], c_nc2, r_nc2), "NC2 must fail on all-positive 4-cycle")
    neg_pass += 1
    print("  NC2 PASS (k_+=4 specificity): alternating 4-cycle (+-+-) allows N_k={0,2} with c=(1,0,1,0), whereas all-positive (++++) rejects it")

    # NC3: Non-contiguous 3-subset {0,1,3} at m=5 has det=0 identically on dense prime vectors
    m5_s = [1, 1, 1, 1, -1]
    mat5, piv5 = make_m_and_m_alpha(m5_s, [2, -3, 5, -7, 11], [13, -17, 19, -23, 29], d=41)
    idxs_nc3 = [0, 1, 3, 5]
    dm_nc3 = det_bareiss([[mat5[i][j] for j in idxs_nc3] for i in idxs_nc3])
    dp_nc3 = det_bareiss([[piv5[i][j] for j in idxs_nc3] for i in idxs_nc3])
    check(dm_nc3 == 0 and dp_nc3 == 0, "NC3 non-contiguous minor must vanish identically")
    neg_pass += 1
    print("  NC3 PASS (non-contiguous vanishing): m=5 subset {0,1,3,k} has det(M)=0 and det(M^alpha)=0 on dense prime vectors")

    check(neg_pass == 3, "Expected 3/3 negative controls")
    print(f"\nALL CHECKS PASSED: iff_pairs={total_pairs_iff}, contig_formulas={total_minor_formulas}, noncontig_zeros={total_noncontig_zeros}, cycles=14/14, negative_control={neg_pass}/3, floats=0, asserts=0")


if __name__ == "__main__":
    main()
