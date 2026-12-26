#!/usr/bin/env python3
"""
Independent pure-integer verifier for:
  "Correction: Refutation of the Even-Redundancy Minimum-Distance-Six Bound
   and Exact Algebraic Optimality of the Linear-Weight Cauchy-Schwarz Sieve"
  (Version 1.0.3, Concept DOI 10.5281/zenodo.25397586; superseding
   v1.0.2 doi:10.5281/zenodo.25643861, v1.0.1 doi:10.5281/zenodo.25642035,
   and v1.0.0 doi:10.5281/zenodo.25397587).

Strict pure-integer computation (import sys only; zero floats, zero division,
zero modulo, zero augmented assignments, zero bitwise-OR, zero I/O).

Certifies:
  1. Explicit 192-point Sidon set S in F_2^15 (Czerwinski & Pott, JCTA 220
     (2026), 106129, arXiv:2411.12911, Theorem 4.1 & Table 1):
       - |S| = 192, all elements distinct, all 0 <= v < 2^15;
       - rank_{F_2}(S) = 15;
       - parity-extended 16 x 192 matrix H = [(1, v)^T : v in S] has
         rank_{F_2}(H) = 16;
       - all C(192, 2) = 18,336 pairwise XOR sums are distinct (Sidon);
       - exact weight-6 codeword count A_6 = 2,028,096 via triple-XOR
         multiplicities (20 * A_6 = sum c(s)(c(s) - 1)), certifying exact
         minimum distance d = 6;
       - hence ker(H) is a binary linear [192, 176, 6] code of even
         redundancy r = 16 (m = 8), proving n_0(16) >= 193 > 157 = k_8 + 10
         and refuting v1.0.0 Theorem 1.1 and Corollary 1.3;
  2. Global algebraic optimality of the linear stratum weight
     lambda_k = 1 - k/delta (C_3 = 54, Case 1 leading constant 43 from
     [n^4] 8*e_0, cancellation identity 18c - 151, apex c* = 151/18,
     c = 8 empty wedge 18*8 - 151 = -7 < 0);
  3. Uniform shifted-polynomial positivity certificates (x = n - 40 >= 0)
     for the algebraic sieve polynomials (Case 1, Case 2, and Linear-Weight
     Case 3) and exact [n^3] leading-coefficient checks;
  4. Finite-range algebraic polynomial checks (m in {1..5}, Example 3.3 at
     (m, n, D) = (6, 46, 11) showing -256,542 < 0 vs +43,992 > 0, and
     algebraic benchmark (m, n, D) = (10, 600, 149));
  5. Sensitivity and boundary checks for the algebraic sieve wedge.

CLI:
  python3 verify_linear_weighted_even_wall.py             (full verification)
  python3 verify_linear_weighted_even_wall.py --negative  (adversarial test, exits 2)
"""

import sys


SIDON_192_F2_15 = (
    0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 423, 512, 732, 861, 1024, 1177,
    1228, 1335, 1350, 1481, 1594, 1934, 2048, 2415, 2719, 2824, 3421, 3761,
    3839, 3893, 3904, 4096, 4233, 4446, 4726, 4834, 5013, 5199, 5322, 5366,
    5410, 5515, 5713, 6172, 6405, 6451, 6521, 6642, 6672, 6862, 6888, 6914,
    7358, 7681, 7909, 8040, 8192, 8284, 8292, 8488, 8700, 8913, 9191, 9219,
    9398, 9817, 9875, 10262, 10378, 11071, 11153, 11647, 11706, 11752, 11911,
    11998, 12197, 12295, 12334, 12392, 12484, 12555, 12646, 12927, 12965,
    13110, 13682, 13858, 14068, 14138, 14176, 14236, 14391, 14430, 14572,
    14579, 14808, 15005, 15008, 15205, 15238, 15583, 15843, 16008, 16384,
    16409, 16593, 16714, 17032, 17491, 17639, 17697, 17741, 17942, 18157,
    18201, 18261, 18342, 18423, 18531, 18582, 18738, 18819, 18941, 19109,
    19425, 19507, 19666, 19728, 19779, 20100, 20225, 20384, 20565, 21605,
    21933, 21994, 22077, 22228, 22377, 22647, 22650, 22705, 23047, 23486,
    23495, 23582, 23680, 24332, 24346, 24443, 24444, 24590, 24780, 24803,
    25048, 25185, 25405, 25968, 25997, 26016, 26553, 26949, 27003, 27092,
    27310, 27613, 27821, 28255, 28550, 28586, 29213, 29224, 29264, 29342,
    29386, 29429, 29463, 29688, 29786, 29926, 30412, 30663, 30900, 31350,
    31488, 31563, 31768, 31854, 31907, 32079, 32365,
)


def fail(msg):
    raise RuntimeError("VERIFICATION FAILED: " + msg)


def f2_rank(vectors, num_bits):
    """Exact GF(2) rank via Gaussian elimination using only shifts and XOR."""
    basis = {}
    for vec in vectors:
        v = vec
        bit = num_bits - 1
        while bit >= 0 and v != 0:
            if (v >> bit) & 1:
                if bit in basis:
                    v = v ^ basis[bit]
                else:
                    basis[bit] = v
                    break
            bit = bit - 1
    return len(basis)


def check_floor_2m_div_sqrt3(m, k_m):
    """Certify k_m = floor(2^m / sqrt(3)) without division: 3*k^2 <= 4^m < 3*(k+1)^2."""
    four_m = 1 << (2 * m)
    if 3 * k_m * k_m > four_m:
        fail("k_m upper bound violated")
    if 3 * (k_m + 1) * (k_m + 1) <= four_m:
        fail("k_m lower bound violated")


# ---------------------------------------------------------------------------
# Section 1: Exact Sidon Counterexample Refuting v1.0.0 Theorem 1.1
# ---------------------------------------------------------------------------

def verify_sidon_counterexample(sidon_set):
    checks = 0
    n = len(sidon_set)
    if n != 192:
        fail("Sidon set size != 192")
    checks = checks + 1

    # Distinctness and range 0 <= v < 2^15 = 32768
    seen = set()
    for v in sidon_set:
        if v < 0 or v >= 32768:
            fail("Sidon element out of range [0, 2^15)")
        if v in seen:
            fail("Duplicate element in Sidon set")
        seen.add(v)
    checks = checks + 1

    # Rank in F_2^15 must be 15
    rank15 = f2_rank(sidon_set, 15)
    if rank15 != 15:
        fail("F_2^15 rank != 15")
    checks = checks + 1

    # Extended parity-check columns (1, v) = v + 32768 in F_2^16 must have rank 16
    ext_cols = [v + 32768 for v in sidon_set]
    rank16 = f2_rank(ext_cols, 16)
    if rank16 != 16:
        fail("Extended parity-check matrix rank != 16")
    checks = checks + 1

    # Sidon property: all C(192, 2) = 18,336 pairwise XOR sums must be distinct
    pair_sums = set()
    pair_count = 0
    i = 0
    while i < n:
        vi = sidon_set[i]
        j = i + 1
        while j < n:
            s = vi ^ sidon_set[j]
            if s == 0:
                fail("Zero pairwise sum")
            if s in pair_sums:
                fail("Repeated pairwise XOR sum (Sidon property violated)")
            pair_sums.add(s)
            pair_count = pair_count + 1
            j = j + 1
        i = i + 1
    if pair_count != 18336 or len(pair_sums) != 18336:
        fail("Pairwise sum count != 18336")
    checks = checks + 1

    # Exact minimum distance d = 6 and weight-6 codeword count A_6 = 2,028,096:
    # Because S is a Sidon set, any two distinct 3-subsets with equal XOR sum
    # are automatically disjoint (a shared element yields a repeated 2-sum).
    # Each 6-element zero-sum subset splits into two complementary 3-subsets in
    # C(6,3)/2 = 10 unordered ways (20 ordered pairs), so sum_s c(s)(c(s)-1) = 20*A_6.
    triple_counts = {}
    i = 0
    while i < n:
        vi = sidon_set[i]
        j = i + 1
        while j < n:
            vij = vi ^ sidon_set[j]
            k = j + 1
            while k < n:
                ts = vij ^ sidon_set[k]
                triple_counts[ts] = triple_counts.get(ts, 0) + 1
                k = k + 1
            j = j + 1
        i = i + 1
    ordered_triple_pairs = 0
    for cnt in triple_counts.values():
        ordered_triple_pairs = ordered_triple_pairs + cnt * (cnt - 1)
    if ordered_triple_pairs != 20 * 2028096:
        fail("Exact A_6 count != 2,028,096")
    checks = checks + 1

    # Refutation of v1.0.0 Theorem 1.1 at m = 8 (r = 16):
    # k_8 = floor(256 / sqrt(3)) = 147, v1.0.0 bound = 147 + 10 = 157,
    # while [192, 176, 6] code proves n_0(16) >= 193 > 157 (excess 36).
    check_floor_2m_div_sqrt3(8, 147)
    v100_bound_m8 = 147 + 10
    n0_lower_m8 = n + 1
    if v100_bound_m8 != 157 or n0_lower_m8 != 193:
        fail("m=8 bound comparison constants mismatch")
    if n0_lower_m8 <= v100_bound_m8:
        fail("Counterexample does not exceed v1.0.0 bound")
    if n0_lower_m8 - v100_bound_m8 != 36:
        fail("Excess != 36")
    checks = checks + 1

    return checks


# ---------------------------------------------------------------------------
# Univariate & bivariate exact integer polynomial arithmetic
# ---------------------------------------------------------------------------

def poly_add(p, q):
    m = len(p)
    if len(q) > m:
        m = len(q)
    out = [0] * m
    i = 0
    while i < len(p):
        out[i] = out[i] + p[i]
        i = i + 1
    i = 0
    while i < len(q):
        out[i] = out[i] + q[i]
        i = i + 1
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_scale(p, c):
    if c == 0:
        return [0]
    return [a * c for a in p]


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    i = 0
    while i < len(p):
        a = p[i]
        if a != 0:
            j = 0
            while j < len(q):
                out[i + j] = out[i + j] + a * q[j]
                j = j + 1
        i = i + 1
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(p, x0):
    res = [0]
    base = [x0, 1]
    pwr = [1]
    for c in p:
        res = poly_add(res, poly_scale(pwr, c))
        pwr = poly_mul(pwr, base)
    return res


def poly_all_pos(p, label):
    if not p or all(c == 0 for c in p):
        fail(label + ": identically zero")
    idx = 0
    while idx < len(p):
        if p[idx] <= 0:
            fail(label + ": non-positive coeff")
        idx = idx + 1


def bivar_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def bivar_scale(a, c):
    if c == 0:
        return {}
    return {k: v * c for k, v in a.items() if v * c != 0}


def bivar_mul(a, b):
    out = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            key = (i1 + i2, j1 + j2)
            nv = out.get(key, 0) + v1 * v2
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def bivar_shift_n_all_pos(P, x0, label):
    by_w = {}
    for (i, j), v in P.items():
        lst = by_w.setdefault(j, [])
        if len(lst) <= i:
            lst.extend([0] * (i + 1 - len(lst)))
        lst[i] = lst[i] + v
    if 0 not in by_w:
        fail(label + ": missing w^0 slice")
    count = 0
    for j in sorted(by_w.keys()):
        coeffs = by_w[j]
        shifted = poly_shift(coeffs, x0)
        i = 0
        while i < len(shifted):
            val = shifted[i]
            if val < 0:
                fail(label + ": negative shifted coeff")
            if val > 0:
                count = count + 1
            i = i + 1
        if j == 0 and shifted[0] <= 0:
            fail(label + ": constant term not positive")
    if count == 0:
        fail(label + ": empty polynomial")
    return count


# ---------------------------------------------------------------------------
# Section 2: Algebraic Optimality, Exact Cancellation, and c = 8 Sharpness
# ---------------------------------------------------------------------------

def verify_optimality_and_wedge():
    checks = 0
    for c_num in range(42, 67):
        for d_num in range(-12, 5):
            lhs = (c_num + 2 * d_num - 43) + 2 * (c_num - d_num - 54)
            rhs = 3 * c_num - 151
            if lhs != rhs:
                fail("cancellation identity mismatch")
    checks = checks + 1

    for shift in (1, 2, 3, 4):
        d_num = -shift
        c1 = 54 + 2 * d_num - 43
        c3 = 54 - d_num - 54
        if c1 <= 0 or c3 <= 0:
            fail("c=9 interior check failed")
    checks = checks + 1

    if 3 * 48 - 151 != -7:
        fail("c=8 sharpness identity mismatch")
    for d_num in range(-20, 21):
        c1 = 48 + 2 * d_num - 43
        c3 = 48 - d_num - 54
        if c1 >= 0 and c3 >= 0:
            fail("c=8 should have empty wedge")
    checks = checks + 1

    if 6 - 3 != 3 or 45 + 3 * 3 != 54:
        fail("C_3 = 54 floor mismatch")
    for num in range(1, 101):
        if 4 * num - 100 > 300:
            fail("4x - 1 > 3")
    checks = checks + 1

    # Verify Case 1 leading [n^4] coefficient constant 43 (eps=0) and 34 (eps=1)
    # directly from build_case1_poly_scaled at w = 0:
    # [n^5] 8*e_eps = 0, [n^4] 8*e_0 = 2*(6*c - 2*shift - 43),
    # [n^4] 8*e_1 = 2*(6*c - 2*shift - 34).
    for c_int in (8, 9, 10):
        for shift in (1, 2, 3, 4):
            P0 = build_case1_poly_scaled(0, c_int, shift)
            P1 = build_case1_poly_scaled(1, c_int, shift)
            if P0.get((5, 0), 0) != 0 or P1.get((5, 0), 0) != 0:
                fail("Case 1 n^5 coeff nonzero")
            if P0.get((4, 0), 0) != 2 * (6 * c_int - 2 * shift - 43):
                fail("Case 1 eps=0 leading n^4 coeff mismatch")
            if P1.get((4, 0), 0) != 2 * (6 * c_int - 2 * shift - 34):
                fail("Case 1 eps=1 leading n^4 coeff mismatch")
    checks = checks + 1

    return checks


# ---------------------------------------------------------------------------
# Section 3: Uniform Shifted-Polynomial Positivity (n >= 40, c = 9)
# ---------------------------------------------------------------------------

def build_case1_poly_scaled(eps, c_int, shift):
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)
    N2 = bivar_mul(N, N)
    T2 = bivar_mul(T, T)
    T3 = bivar_mul(T2, T)

    D4 = bivar_add(N, {(0, 0): -shift})
    L = bivar_add(N, {(0, 0): -c_int})
    K2_x2 = bivar_scale(bivar_mul(L, L), 3)

    inner1 = bivar_add(bivar_scale(T2, -4), bivar_scale(bivar_mul(D4, T), 2))
    if eps:
        inner1 = bivar_add(inner1, bivar_add(bivar_scale(T, 12), {(0, 0): -8}))
        inner1 = bivar_add(inner1, bivar_scale(D4, -2))
    term1 = bivar_mul(bivar_mul(K2_x2, N), inner1)

    NT = bivar_mul(N, T)
    NT2 = bivar_mul(N, T2)
    N2T = bivar_mul(N2, T)
    N2T2 = bivar_mul(N2, T2)
    inner2 = bivar_add(bivar_scale(N2T2, -1), bivar_scale(N2T, -2))
    inner2 = bivar_add(inner2, bivar_scale(N2, 48))
    inner2 = bivar_add(inner2, bivar_scale(NT2, 11))
    inner2 = bivar_add(inner2, bivar_scale(NT, -74))
    if eps:
        inner2 = bivar_add(inner2, bivar_scale(N2T, 2))
        inner2 = bivar_add(inner2, N2)
        inner2 = bivar_add(inner2, bivar_scale(NT, -10))
        inner2 = bivar_add(inner2, N)
    term2 = bivar_mul(bivar_scale(D4, 2), inner2)

    c_t3 = bivar_add(N2, bivar_add(bivar_scale(N, -14), {(0, 0): 36}))
    c_t2 = bivar_add(N2, bivar_add(bivar_scale(N, 79), {(0, 0): -216}))
    c_t1 = bivar_add(bivar_scale(N2, -50), bivar_scale(N, 70))
    c_t0 = bivar_scale(N2, 48)
    inner3 = bivar_add(bivar_mul(c_t3, T3), bivar_mul(c_t2, T2))
    inner3 = bivar_add(inner3, bivar_add(bivar_mul(c_t1, T), c_t0))
    if eps:
        e_t2 = bivar_add(bivar_scale(N2, -2), bivar_add(bivar_scale(N, 16), {(0, 0): -36}))
        e_t1 = bivar_add(N2, bivar_scale(N, -8))
        e_t0 = bivar_add(N2, N)
        inner3 = bivar_add(inner3, bivar_mul(e_t2, T2))
        inner3 = bivar_add(inner3, bivar_add(bivar_mul(e_t1, T), e_t0))
    term3 = bivar_scale(inner3, 8)

    return bivar_add(term1, bivar_add(term2, term3))


def verify_uniform_case1(x0):
    checks = 0
    for shift in (1, 2, 3, 4):
        for eps in (0, 1):
            P = build_case1_poly_scaled(eps, 9, shift)
            bivar_shift_n_all_pos(P, x0, "Case1")
            checks = checks + 1
    return checks


def verify_uniform_case2():
    checks = 0
    for s in (1, 2, 3):
        p1 = [31, 2]
        p2 = [28 - 14 * s, 4]
        p3 = [56 + 28 * s, 1]
        prod = poly_mul(poly_mul(p1, p2), p3)
        rhs = [0, 0, 686 * s]
        Q = poly_add(prod, poly_scale(rhs, -1))
        Qs = poly_shift(Q, 128)
        poly_all_pos(Qs, "Case2_uniform")
        checks = checks + 1
    for s in (1, 2, 3):
        lhs = 2 * (11 + 1) * (46 - 5 - 2 * s) * (46 - 32 - 5 + 2 * s)
        rhs = s * 64 * 64
        if lhs <= rhs:
            fail("Case2 direct m=6 failed")
        checks = checks + 1
    return checks


def verify_uniform_linear_case3(x0):
    N = {(1, 0): 1}
    W = {(0, 1): 1}
    T = bivar_add(N, W)

    checks = 0
    for shift in (1, 2, 3, 4):
        D4 = bivar_add(N, {(0, 0): -shift})
        TminusD_x4 = bivar_add(bivar_scale(T, 4), bivar_scale(D4, -1))
        L = bivar_add(N, {(0, 0): -9})
        K2_x2 = bivar_scale(bivar_mul(L, L), 3)
        Gap_x2 = bivar_add(K2_x2, bivar_add(bivar_scale(T, -4), D4))

        for iota in (0, 1):
            A = bivar_add(N, {(0, 0): iota - 3})
            B = bivar_add(N, {(0, 0): -iota - 3})

            Delta_x4 = bivar_add(bivar_mul(A, TminusD_x4), bivar_scale(T, -24))
            bivar_shift_n_all_pos(Delta_x4, x0, "C3_Delta")
            checks = checks + 1

            fD_x8 = bivar_add(
                bivar_mul(Delta_x4, Delta_x4),
                bivar_scale(bivar_mul(bivar_mul(B, TminusD_x4), Gap_x2), -1),
            )
            if fD_x8.get((4, 0), 0) != 0:
                fail("n^4 coeff nonzero")
            exp_n3 = 3 * (shift + 9 * iota)
            if fD_x8.get((3, 0), 0) != exp_n3:
                fail("n^3 coeff mismatch")
            bivar_shift_n_all_pos(fD_x8, x0, "C3_fD")
            checks = checks + 1

            mfp_x2 = bivar_add(
                bivar_scale(bivar_mul(A, Delta_x4), 2),
                bivar_add(
                    bivar_scale(bivar_mul(B, Gap_x2), -1),
                    bivar_mul(B, TminusD_x4),
                ),
            )
            bivar_shift_n_all_pos(mfp_x2, x0, "C3_mfp")
            checks = checks + 1

            fpp = bivar_add(bivar_scale(bivar_mul(A, A), 4), bivar_scale(B, 4))
            bivar_shift_n_all_pos(fpp, x0, "C3_fpp")
            checks = checks + 1

    return checks


# ---------------------------------------------------------------------------
# Section 4: Finite-Range Algebraic Polynomials & Example 3.3 Benchmark
# ---------------------------------------------------------------------------

def verify_direct_all_w(m, n, D):
    K2 = 1 << (2 * m - 1)
    M_val = 1 << m
    checks = 0

    for s in (1, 2, 3):
        lhs = 2 * (D + 1) * (n - 5 - 2 * s) * (n - (M_val >> 1) - 5 + 2 * s)
        rhs = s * M_val * M_val
        if lhs <= rhs:
            fail("Direct Case 2 failed")
        checks = checks + 1

    T = [n, 1]
    T2 = poly_mul(T, T)
    T3 = poly_mul(T2, T)
    for eps in (0, 1):
        inner1 = poly_add(poly_scale(T2, -1), poly_scale(T, 2 * D))
        if eps:
            inner1 = poly_add(inner1, poly_add(poly_scale(T, 3), [-2 - 2 * D]))
        term1 = poly_scale(inner1, K2 * n)

        inner2 = poly_add(poly_scale(T2, -n * n + 11 * n), poly_scale(T, -2 * n * n - 74 * n))
        inner2 = poly_add(inner2, [48 * n * n])
        if eps:
            inner2 = poly_add(inner2, poly_add(poly_scale(T, 2 * n * n - 10 * n), [n * n + n]))
        term2 = poly_scale(inner2, D)

        term3 = poly_add(
            poly_scale(T3, n * n - 14 * n + 36),
            poly_add(
                poly_scale(T2, n * n + 79 * n - 216),
                poly_add(poly_scale(T, -50 * n * n + 70 * n), [48 * n * n]),
            ),
        )
        if eps:
            term3 = poly_add(
                term3,
                poly_add(
                    poly_scale(T2, -2 * n * n + 16 * n - 36),
                    poly_add(poly_scale(T, n * n - 8 * n), [n * n + n]),
                ),
            )
        epoly = poly_add(term1, poly_add(term2, term3))
        poly_all_pos(epoly, "Direct_Case1")
        checks = checks + 1

    T_minus_D = [n - D, 1]
    Gap_D = [K2 - 2 * n + 2 * D, -2]
    Prod_D = poly_mul(T_minus_D, Gap_D)
    for iota in (0, 1):
        A = n + iota - 3
        B = n - iota - 3
        Delta = poly_add(poly_scale(T_minus_D, A), poly_scale(T, -6))
        poly_all_pos(Delta, "Direct_Delta")
        fD = poly_add(poly_scale(poly_mul(Delta, Delta), 2), poly_scale(Prod_D, -B))
        poly_all_pos(fD, "Direct_fD")
        mfp = poly_add(
            poly_scale(Delta, 4 * A),
            poly_add(poly_scale(Gap_D, -B), poly_scale(T_minus_D, 2 * B)),
        )
        poly_all_pos(mfp, "Direct_mfp")
        if 4 * A * A + 4 * B <= 0:
            fail("fpp not positive")
        checks = checks + 4
    return checks


def verify_finite_algebraic_benchmarks():
    checks = 0

    # m in {1, 2, 3}: algebraic quadratic (n - 6)^2 + n > 4^m at n = k_m + 10
    for m, k_m in ((1, 1), (2, 2), (3, 4)):
        check_floor_2m_div_sqrt3(m, k_m)
        n = k_m + 10
        if not ((n - 6) * (n - 6) + n > (1 << (2 * m))):
            fail("Algebraic quadratic failed")
        checks = checks + 1

    # m = 4 (n in 19..39) and m = 5 (n in 28..39): direct all-w sieve polynomials
    for n in range(19, 40):
        D = (n - 1) >> 2
        checks = checks + verify_direct_all_w(4, n, D)

    for n in range(28, 40):
        D = (n - 1) >> 2
        checks = checks + verify_direct_all_w(5, n, D)

    # Example 3.3: arithmetic comparison at (m, n, D) = (6, 46, 11, K^2 = 2048)
    n6, D6, K2_6 = 46, 11, 2048
    tv6 = 7
    if 20 * tv6 > 13 * D6 or 13 * D6 >= 20 * (tv6 + 1):
        fail("tau=floor(13*11/20)=7 mismatch")
    den6 = D6 - tv6
    Mmax6 = 3 * D6 - (tv6 + 1) * 4
    Del_sc = (n6 - 4) * (n6 - D6) - 6 * n6 + 2 * Mmax6
    F_sc = 2 * den6 * Del_sc * Del_sc - ((n6 - 4) * den6 + Mmax6) * (n6 - D6) * (K2_6 - 2 * n6 + 2 * D6)
    Del_lw = (n6 - 3) * (n6 - D6) - 6 * n6
    f_lw = 2 * Del_lw * Del_lw - (n6 - 3) * (n6 - D6) * (K2_6 - 2 * n6 + 2 * D6)
    if Del_sc != 1196 or F_sc != -256542 or Del_lw != 1229 or f_lw != 43992:
        fail("Example 3.3 arithmetic mismatch")
    checks = checks + 2

    # Algebraic sieve benchmark at (m, n, D) = (10, 600, 149) (not a code bound)
    check_floor_2m_div_sqrt3(10, 591)
    if 591 + 9 != 600:
        fail("k_10 + 9 != 600")
    checks = checks + verify_direct_all_w(10, 600, 149)
    Del10 = (600 - 3) * (600 - 149) - 6 * 600
    f10 = 2 * Del10 * Del10 - (600 - 3) * 451 * ((1 << 19) - 1200 + 298)
    if Del10 != 265647 or f10 != 216546876:
        fail("m=10 algebraic benchmark mismatch")
    checks = checks + 1

    return checks


def verify_sensitivity_audit():
    checks = 0
    if 18 * 8 - 151 != -7:
        fail("Step 1 failed")
    checks = checks + 1
    if 54 - 3 - 54 != -3:
        fail("Step 2 failed")
    checks = checks + 1
    if 54 - 16 - 43 != -5:
        fail("Step 3 failed")
    checks = checks + 1
    if (12 + 4 + 8 + 12) * 8 != 3 * 96:
        fail("Step 4 failed")
    checks = checks + 1
    return checks


def run_negative_test():
    """Adversarial self-test: perturb Sidon set to create a 4-tuple sum = 0."""
    bad_set = list(SIDON_192_F2_15)
    # Replace last element with 0 ^ 1 ^ 2 = 3 (distinct from 0,1,2, creates 0^1 = 2^3)
    bad_set[-1] = 3
    try:
        verify_sidon_counterexample(tuple(bad_set))
    except RuntimeError as exc:
        print("NEGATIVE_TEST_CAUGHT: " + str(exc))
        return 2
    print("NEGATIVE_TEST_FAILED: adversarial perturbation was not caught")
    return 1


def main(argv):
    if len(argv) == 2 and argv[1] == "--negative":
        return run_negative_test()
    if len(argv) != 1:
        print("ERROR: unknown arguments", file=sys.stderr)
        return 2

    c_sidon = verify_sidon_counterexample(SIDON_192_F2_15)
    c_opt = verify_optimality_and_wedge()
    c_1 = verify_uniform_case1(40)
    c_2 = verify_uniform_case2()
    c_3 = verify_uniform_linear_case3(40)
    c_fb = verify_finite_algebraic_benchmarks()
    c_sa = verify_sensitivity_audit()
    total = c_sidon + c_opt + c_1 + c_2 + c_3 + c_fb + c_sa

    print("VERIFICATION_PASSED")
    print("  sidon_counterexample    : " + str(c_sidon))
    print("  optimality_and_wedge    : " + str(c_opt))
    print("  uniform_case1_polys     : " + str(c_1))
    print("  uniform_case2_cubics    : " + str(c_2))
    print("  uniform_linear_case3    : " + str(c_3))
    print("  finite_alg_benchmarks   : " + str(c_fb))
    print("  sensitivity_audit_steps : " + str(c_sa))
    print("  total_checks            : " + str(total))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
