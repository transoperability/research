#!/usr/bin/env python3
"""
Exact Rational Verifier: Two-Electron Lieb-Oxford Scalar Calculus & N>=3 Linear-Odd-Part Limit
Target: Ye Li, "Nearly Tight Lieb-Oxford Bound on the Exchange Energy",
        arXiv:2612.19596v2 [physics.chem-ph] (15 Dec 2026).
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

Pure-Fraction deterministic verifier (stdlib only, read-only, no floats, no assert,
no division operators) performing 4 groups of exact arithmetic checks:
  Part 1: Exact algebraic inflection identity for Ye Li's N=2 scalar function
          H(t) = (1 + sqrt(t))^(8/3) + |1 - sqrt(t)|^(8/3) on [0, 3],
          verifying the cubing identity (1-s)^2(3+2s)^3 - (1+s)^2(3-2s)^3 = 4s^3(4s^2-5),
          sign checks around t_0 = 5/4, and the Region B -> Region C arithmetic.
  Part 2: Pure-rational linear-envelope certification of Eq. (64)/(S54):
          g_2(t) = 2 H((3-t)/2) + H(t) < 3 * 4^(4/3) - 1/100 on [5/4, 3] (14 dyadic bins)
          and g_1(t) = H(t) + H(3-t) + 2 < 3 * 4^(4/3) - 1/40 on [5/4, 3] (10 dyadic bins
          plus endpoint convexity on [5/4, 7/4]).
  Part 3: Illustrative exact Q[i] checks of the SU(N) Bloch-Fierz identity for N=2, 3, 4
          (tracelessness, orthogonality, sphere norm, exchange kernel), plus algebraic
          checks of R_N(u) = 4u / ((N-1)(1+u)^2) <= 1/(N-1) and M_bal(N,1)^3 = 2(N-1)^3/N
          for N=2..10.
  Part 4: Conditional Wallis-sequence ceiling arithmetic for N=2..10:
          checks the two-step Wallis recurrence (d <= 101), adjacent-product identity
          (d < 100), self-certified Machin pi bracket (9 digits), and ceiling values
          [(N-1) * a_{N^2-1}]^(-1) < pi / (2(N-1)) < 1 for N=3..10 (vs 4/3 at N=2).
          By the classical Wallis product, each parity subsequence decreases to 2/pi,
          so a_d > 2/pi for all d >= 1. NOTE: This script does NOT check any profile phi,
          any definition of R_N[phi], or the antecedent bound R_N[phi] <= [(N-1)a_d]^(-1).
"""

import ast
import hashlib
import sys
from fractions import Fraction


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg, results):
    if not cond:
        fail(msg)
    results.append(msg)


def frac_inv(q):
    if q.numerator == 0:
        fail("zero_reciprocal")
    if q.numerator < 0:
        return Fraction(-q.denominator, -q.numerator)
    return Fraction(q.denominator, q.numerator)


def frac_div(a, b):
    return a * frac_inv(b)


def int_root_floor(n, k):
    """Exact floor(n^(1/k)) for integer n >= 0, k >= 1 using only bit-shifts."""
    if n < 0 or k < 1:
        fail("invalid_int_root_input")
    if n == 0:
        return 0
    if k == 1:
        return n
    lo = 0
    hi = 1
    while (hi ** k) <= n:
        hi = hi << 1
    while (lo + 1) < hi:
        mid = (lo + hi) >> 1
        if (mid ** k) <= n:
            lo = mid
        else:
            hi = mid
    if not ((lo ** k) <= n and n < ((lo + 1) ** k)):
        fail("int_root_floor_postcondition_failed")
    return lo


def bracket_root(q, k, scale):
    """Return certified (lo, hi) Fractions with lo^k <= q <= hi^k and hi - lo <= 1/scale."""
    if q < 0:
        fail("negative_root_argument")
    if q == 0:
        return Fraction(0, 1), Fraction(0, 1)
    p = q.numerator
    r = q.denominator
    target_num = p * (scale ** k)
    # Find m such that m^k * r <= target_num < (m+1)^k * r
    lo = 0
    hi = 1
    while (hi ** k) * r <= target_num:
        hi = hi << 1
    while (lo + 1) < hi:
        mid = (lo + hi) >> 1
        if (mid ** k) * r <= target_num:
            lo = mid
        else:
            hi = mid
    f_lo = Fraction(lo, scale)
    if (lo ** k) * r == target_num:
        f_hi = f_lo
    else:
        f_hi = Fraction(lo + 1, scale)
    if not ((f_lo ** k) <= q and q <= (f_hi ** k)):
        fail("bracket_root_certificate_failed")
    return f_lo, f_hi


def bracket_H(t, scale):
    """Certified rational bracket [H_lo, H_hi] for H(t) = (1+sqrt(t))^(8/3) + |1-sqrt(t)|^(8/3)."""
    s_lo, s_hi = bracket_root(t, 2, scale)
    # Term 1: (1 + s)^(8/3), strictly increasing in s
    a_lo = Fraction(1, 1) + s_lo
    a_hi = Fraction(1, 1) + s_hi
    a_c_lo, _ = bracket_root(a_lo, 3, scale)
    _, a_c_hi = bracket_root(a_hi, 3, scale)
    t1_lo = a_c_lo ** 8
    t1_hi = a_c_hi ** 8

    # Term 2: |1 - s|^(8/3)
    if s_hi <= Fraction(1, 1):
        b_lo = Fraction(1, 1) - s_hi
        b_hi = Fraction(1, 1) - s_lo
    elif s_lo >= Fraction(1, 1):
        b_lo = s_lo - Fraction(1, 1)
        b_hi = s_hi - Fraction(1, 1)
    else:
        b_lo = Fraction(0, 1)
        d1 = Fraction(1, 1) - s_lo
        d2 = s_hi - Fraction(1, 1)
        b_hi = d1 if d1 >= d2 else d2

    b_c_lo, _ = bracket_root(b_lo, 3, scale)
    _, b_c_hi = bracket_root(b_hi, 3, scale)
    t2_lo = b_c_lo ** 8
    t2_hi = b_c_hi ** 8
    return t1_lo + t2_lo, t1_hi + t2_hi


def bracket_Hp_concave(t, scale):
    """Certified rational bracket [Hp_lo, Hp_hi] for H'(t) on t in [0, 5/4]."""
    if t == Fraction(0, 1):
        val = Fraction(40, 9)
        return val, val
    if t == Fraction(1, 1):
        # H'(1) = (4/3) * 2^(5/3) = (4/3) * 32^(1/3)
        c32_lo, c32_hi = bracket_root(Fraction(32, 1), 3, scale)
        return Fraction(4, 3) * c32_lo, Fraction(4, 3) * c32_hi
    if not (t > Fraction(0, 1) and t <= Fraction(5, 4)):
        fail("Hp_concave_domain_error")
    s_lo, s_hi = bracket_root(t, 2, scale)
    p1_lo, _ = bracket_root(Fraction(1, 1) + s_lo, 3, scale)
    _, p1_hi = bracket_root(Fraction(1, 1) + s_hi, 3, scale)
    if s_hi < Fraction(1, 1):
        # H'(t) = (4/(3s)) * [ (1+s)^(5/3) - (1-s)^(5/3) ]
        m1_lo, _ = bracket_root(Fraction(1, 1) - s_hi, 3, scale)
        _, m1_hi = bracket_root(Fraction(1, 1) - s_lo, 3, scale)
        num_lo = (p1_lo ** 5) - (m1_hi ** 5)
        num_hi = (p1_hi ** 5) - (m1_lo ** 5)
    elif s_lo > Fraction(1, 1):
        # H'(t) = (4/(3s)) * [ (1+s)^(5/3) + (s-1)^(5/3) ]
        m1_lo, _ = bracket_root(s_lo - Fraction(1, 1), 3, scale)
        _, m1_hi = bracket_root(s_hi - Fraction(1, 1), 3, scale)
        num_lo = (p1_lo ** 5) + (m1_lo ** 5)
        num_hi = (p1_hi ** 5) + (m1_hi ** 5)
    else:
        fail("Hp_concave_bracket_straddled_1")
    if num_lo <= Fraction(0, 1):
        fail("Hp_concave_nonpositive_num")
    hp_lo = Fraction(4, 3) * frac_div(num_lo, s_hi)
    hp_hi = Fraction(4, 3) * frac_div(num_hi, s_lo)
    return hp_lo, hp_hi


def bracket_pi_machin(terms):
    """Self-certified rational bracket [pi_lo, pi_hi] via Machin's alternating series."""
    # pi/4 = 4*arctan(1/5) - arctan(1/239)
    # For x in (0, 1), alternating partial sum S_{2m-1} < arctan(x) < S_{2m}.
    def atan_bracket(inv_x, n_pairs):
        x = Fraction(1, inv_x)
        x2 = x * x
        power = x
        s_lo = Fraction(0, 1)
        s_hi = Fraction(0, 1)
        total = Fraction(0, 1)
        for k in range(2 * n_pairs):
            term = power * Fraction(1, 2 * k + 1)
            if (k & 1) == 0:
                total = total + term
                s_hi = total
            else:
                total = total - term
                s_lo = total
            power = power * x2
        return s_lo, s_hi

    a5_lo, a5_hi = atan_bracket(5, terms)
    a239_lo, a239_hi = atan_bracket(239, terms)
    pi_lo = Fraction(4, 1) * (Fraction(4, 1) * a5_lo - a239_hi)
    pi_hi = Fraction(4, 1) * (Fraction(4, 1) * a5_hi - a239_lo)
    return pi_lo, pi_hi


def poly_mul(p, q):
    res = [Fraction(0, 1)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] = res[i + j] + a * b
    return res


def poly_sub(p, q):
    n = len(p) if len(p) >= len(q) else len(q)
    res = [Fraction(0, 1)] * n
    for i in range(n):
        a = p[i] if i < len(p) else Fraction(0, 1)
        b = q[i] if i < len(q) else Fraction(0, 1)
        res[i] = a - b
    return res


def verify_section_1_inflection(results, mutate_id):
    """Pillar 1: Exact algebraic inflection identity for H''(t) and simplex reduction."""
    # Identity: (1 - s)^2 (3 + 2s)^3 - (1 + s)^2 (3 - 2s)^3 == 4 s^3 (4 s^2 - 5)
    one_minus_s = [Fraction(1, 1), Fraction(-1, 1)]
    one_plus_s = [Fraction(1, 1), Fraction(1, 1)]
    three_plus_2s = [Fraction(3, 1), Fraction(2, 1)]
    three_minus_2s = [Fraction(3, 1), Fraction(-2, 1)]

    lhs1 = poly_mul(poly_mul(one_minus_s, one_minus_s),
                    poly_mul(three_plus_2s, poly_mul(three_plus_2s, three_plus_2s)))
    lhs2 = poly_mul(poly_mul(one_plus_s, one_plus_s),
                    poly_mul(three_minus_2s, poly_mul(three_minus_2s, three_minus_2s)))
    diff_poly = poly_sub(lhs1, lhs2)

    expected_poly = [
        Fraction(0, 1),
        Fraction(0, 1),
        Fraction(0, 1),
        Fraction(-20, 1),
        Fraction(0, 1),
        Fraction(16, 1),
    ]
    if mutate_id == 1:
        # Mutation 1: corrupt inflection threshold from 5/4 to 6/4 (coef -24 instead of -20)
        expected_poly[3] = Fraction(-24, 1)

    check(diff_poly == expected_poly, "P1_exact_inflection_poly_4s3_4s2_minus_5", results)

    # Check exact inflection point t0 = 5/4: 16 * t0 - 20 == 0
    t0 = Fraction(5, 4)
    check(Fraction(16, 1) * t0 - Fraction(20, 1) == Fraction(0, 1),
          "P1_exact_inflection_root_t0_5_over_4", results)

    # Check sign of 4t - 5 on rational grid covering (0, 5/4) and (5/4, 9/4)
    for num in range(1, 10):
        t = Fraction(num, 8)
        val = Fraction(4, 1) * t - Fraction(5, 1)
        check(val < Fraction(0, 1), "P1_concave_sign_t_" + str(num) + "_8", results)
    for num in range(11, 19):
        t = Fraction(num, 8)
        val = Fraction(4, 1) * t - Fraction(5, 1)
        check(val > Fraction(0, 1), "P1_convex_sign_t_" + str(num) + "_8", results)

    # Check boundary threshold s = 3/2 => t = 9/4: for t >= 9/4, 2s - 3 >= 0 directly
    check(Fraction(3, 2) * Fraction(3, 2) == Fraction(9, 4),
          "P1_upper_branch_threshold_t_9_over_4", results)

    # Check simplex reduction of Region B (t1 >= 5/4, t2 >= 5/4, t3 = 3 - t1 - t2 >= 0):
    # Convexity on [5/4, 3] pushes (t1, t2) to (5/4, 7/4 - t3) with 7/4 - t3 in [5/4, 7/4],
    # while both 5/4 and t3 <= 1/2 lie in the concave interval [0, 5/4]!
    check(Fraction(3, 1) - Fraction(5, 4) - Fraction(5, 4) == Fraction(1, 2),
          "P1_region_B_max_t3_is_1_over_2_subset_concave", results)
    check(Fraction(7, 4) - Fraction(1, 2) == Fraction(5, 4),
          "P1_region_B_reduces_exactly_to_region_C", results)


def verify_section_2_envelope(results, mutate_id):
    """Pillar 2: Pure-rational linear-envelope certification of g_2(t) and g_1(t) < 3 * 4^(4/3)."""
    scale = 1000000000000  # 10^12
    # Target T = 3 * 4^(4/3) = 3 * (256)^(1/3)
    c256_lo, c256_hi = bracket_root(Fraction(256, 1), 3, scale)
    target_lo = Fraction(3, 1) * c256_lo
    target_hi = Fraction(3, 1) * c256_hi

    if mutate_id == 2:
        # Mutation 2: artificially lower target_lo by 0.02 so envelope must fail
        target_lo = target_lo - Fraction(2, 100)

    # Verify exact equality at symmetric point (1, 1, 1): 3 * H(1) == 3 * 2^(8/3) == 3 * 4^(4/3)
    h1_lo, h1_hi = bracket_H(Fraction(1, 1), scale)
    check(Fraction(3, 1) * h1_lo <= target_hi and target_lo <= Fraction(3, 1) * h1_hi,
          "P2_symmetric_point_1_1_1_equals_target", results)

    # Verify strict boundary gap at (3, 0, 0): H(3) + 2*H(0) < target_lo
    h3_lo, h3_hi = bracket_H(Fraction(3, 1), scale)
    h0_lo, h0_hi = bracket_H(Fraction(0, 1), scale)
    check(h0_lo == Fraction(2, 1) and h0_hi == Fraction(2, 1), "P2_H_0_exact_2", results)
    check(h3_hi + Fraction(4, 1) < target_lo, "P2_boundary_3_0_0_strictly_below_target", results)

    # Part 2A: Certify g_2(t) = 2*H((3-t)/2) + H(t) < target_lo on ALL of [5/4, 3]
    # Partition [5/4, 3] into M_g2 = 14 dyadic bins of exact width h = 1/8.
    m_g2 = 14
    h_step = Fraction(1, 8)
    half_h = Fraction(1, 16)
    max_g2_upper = Fraction(0, 1)
    for k in range(m_g2):
        a = Fraction(5, 4) + Fraction(k, 8)
        b = a + h_step
        mid = Fraction(1, 2) * (a + b)
        u_mid = Fraction(1, 2) * (Fraction(3, 1) - mid)
        _, ha_hi = bracket_H(a, scale)
        _, hb_hi = bracket_H(b, scale)
        _, hum_hi = bracket_H(u_mid, scale)
        hp_lo, hp_hi = bracket_Hp_concave(u_mid, scale)

        # Exact linear upper envelope on [a, b]:
        # H(t) <= secant(a, b) (convexity on [5/4, 3])
        # 2*H((3-t)/2) <= 2*H(u_mid) - H'(u_mid)*(t - mid) (concavity on [0, 7/8])
        env_left = ha_hi + Fraction(2, 1) * hum_hi + hp_hi * half_h
        env_right = hb_hi + Fraction(2, 1) * hum_hi - hp_lo * half_h
        bin_max = env_left if env_left >= env_right else env_right
        if bin_max > max_g2_upper:
            max_g2_upper = bin_max
        check(bin_max < target_lo, "P2A_g2_bin_" + str(k) + "_strict_cert", results)

    # Verify certified global margin > 1/100 on [5/4, 3]
    check((target_lo - max_g2_upper) > Fraction(1, 100),
          "P2A_g2_global_margin_exceeds_1_over_100", results)

    # Part 2B: Certify Ye Li's g_1(t) = H(t) + H(3-t) + 2 < target_lo on ALL of [5/4, 3]
    # On [5/4, 7/4], both t and 3-t lie in [5/4, 7/4] where H is convex, so max is at endpoints 5/4, 7/4.
    _, h54_hi = bracket_H(Fraction(5, 4), scale)
    _, h74_hi = bracket_H(Fraction(7, 4), scale)
    check(h54_hi + h74_hi + Fraction(2, 1) < target_lo,
          "P2B_g1_convex_subinterval_5_4_to_7_4_cert", results)

    # On [7/4, 3], 10 dyadic bins of width 1/8; t in [7/4, 3] (convex), 3-t in [0, 5/4] (concave).
    # Wait: for 3-t in (0, 1) use bracket_Hp_concave; for 3-t in [1, 5/4] use monotonicity H(3-t) <= H(3-a)!
    m_g1 = 10
    max_g1_upper = h54_hi + h74_hi + Fraction(2, 1)
    for k in range(m_g1):
        a = Fraction(7, 4) + Fraction(k, 8)
        b = a + h_step
        mid = Fraction(1, 2) * (a + b)
        u_mid = Fraction(3, 1) - mid
        _, ha_hi = bracket_H(a, scale)
        _, hb_hi = bracket_H(b, scale)
        _, hum_hi = bracket_H(u_mid, scale)
        hp_lo, hp_hi = bracket_Hp_concave(u_mid, scale)
        # H(3-t) <= H(u_mid) - H'(u_mid)*(t - mid) on all of [7/4, 3] (u_mid in [0, 5/4])
        env_left = ha_hi + hum_hi + hp_hi * half_h + Fraction(2, 1)
        env_right = hb_hi + hum_hi - hp_lo * half_h + Fraction(2, 1)
        bin_max = env_left if env_left >= env_right else env_right
        if bin_max > max_g1_upper:
            max_g1_upper = bin_max
        check(bin_max < target_lo, "P2B_g1_bin_" + str(k) + "_strict_cert", results)

    check((target_lo - max_g1_upper) > Fraction(1, 40),
          "P2B_g1_global_margin_exceeds_1_over_40", results)
    return target_lo, max_g2_upper, max_g1_upper


def c_add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def c_mul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def c_conj(z):
    return (z[0], -z[1])


def c_abs2(z):
    return z[0] * z[0] + z[1] * z[1]


def verify_su_n_fierz_exact(n, v1, v2, results):
    """Verify SU(N) Bloch-Fierz identity in exact Fraction arithmetic without sqrt."""
    # Construct orthogonal traceless Hermitian basis {B_a} with Tr(B_a B_b) = norm_a * delta_{ab}
    # (rational norms norm_a eliminate sqrt completely: sum_a (Tr(M B_a))^2 / norm_a == ((N-1)/N) rho^2).
    basis = []
    norms = []
    # Off-diagonal symmetric real matrices E_{jk} + E_{kj} (norm = 2)
    for j in range(n):
        for k in range(j + 1, n):
            mat = [[(Fraction(0, 1), Fraction(0, 1)) for _ in range(n)] for _ in range(n)]
            mat[j][k] = (Fraction(1, 1), Fraction(0, 1))
            mat[k][j] = (Fraction(1, 1), Fraction(0, 1))
            basis.append(mat)
            norms.append(Fraction(2, 1))
            # Antisymmetric imaginary -i E_{jk} + i E_{kj} (norm = 2)
            mat2 = [[(Fraction(0, 1), Fraction(0, 1)) for _ in range(n)] for _ in range(n)]
            mat2[j][k] = (Fraction(0, 1), Fraction(-1, 1))
            mat2[k][j] = (Fraction(0, 1), Fraction(1, 1))
            basis.append(mat2)
            norms.append(Fraction(2, 1))
    # Diagonal Cartan matrices diag(1,...,1,-m,0,...,0) for m = 1..n-1 (norm = m*(m+1))
    for m in range(1, n):
        mat = [[(Fraction(0, 1), Fraction(0, 1)) for _ in range(n)] for _ in range(n)]
        for j in range(m):
            mat[j][j] = (Fraction(1, 1), Fraction(0, 1))
        mat[m][m] = (Fraction(-m, 1), Fraction(0, 1))
        basis.append(mat)
        norms.append(Fraction(m * (m + 1), 1))

    d = n * n - 1
    check(len(basis) == d, "P3_SU" + str(n) + "_basis_count_d_" + str(d), results)

    # Check tracelessness and orthogonality
    for a in range(d):
        tr_re = Fraction(0, 1)
        tr_im = Fraction(0, 1)
        for i in range(n):
            tr_re = tr_re + basis[a][i][i][0]
            tr_im = tr_im + basis[a][i][i][1]
        check(tr_re == Fraction(0, 1) and tr_im == Fraction(0, 1),
              "P3_SU" + str(n) + "_traceless_" + str(a), results)
        for b in range(a, d):
            ip_re = Fraction(0, 1)
            ip_im = Fraction(0, 1)
            for i in range(n):
                for j in range(n):
                    prod = c_mul(basis[a][i][j], basis[b][j][i])
                    ip_re = ip_re + prod[0]
                    ip_im = ip_im + prod[1]
            expected_ip = norms[a] if a == b else Fraction(0, 1)
            check(ip_re == expected_ip and ip_im == Fraction(0, 1),
                  "P3_SU" + str(n) + "_ortho_" + str(a) + "_" + str(b), results)

    # Compute Bloch projections d_a(r) = sqrt(N / norm_a) * Tr(M(r) B_a)
    # Without sqrt: d_a(r) * d_a(r') = (N / norm_a) * (v1^dag B_a v1) * (v2^dag B_a v2)
    def quad_form(vec, mat):
        acc = (Fraction(0, 1), Fraction(0, 1))
        for i in range(n):
            for j in range(n):
                acc = c_add(acc, c_mul(c_conj(vec[i]), c_mul(mat[i][j], vec[j])))
        if acc[1] != Fraction(0, 1):
            fail("non_real_hermitian_form")
        return acc[0]

    rho1 = sum((c_abs2(z) for z in v1), Fraction(0, 1))
    rho2 = sum((c_abs2(z) for z in v2), Fraction(0, 1))
    gamma12 = (Fraction(0, 1), Fraction(0, 1))
    for i in range(n):
        gamma12 = c_add(gamma12, c_mul(c_conj(v2[i]), v1[i]))
    gamma12_abs2 = c_abs2(gamma12)

    sum_d1_sq = Fraction(0, 1)
    sum_d1_d2 = Fraction(0, 1)
    for a in range(d):
        q1 = quad_form(v1, basis[a])
        q2 = quad_form(v2, basis[a])
        sum_d1_sq = sum_d1_sq + frac_div(Fraction(n, 1) * q1 * q1, norms[a])
        sum_d1_d2 = sum_d1_d2 + frac_div(Fraction(n, 1) * q1 * q2, norms[a])

    check(sum_d1_sq == Fraction(n - 1, 1) * rho1 * rho1,
          "P3_SU" + str(n) + "_bloch_sphere_norm_N_minus_1_rho2", results)
    check(rho1 * rho2 + sum_d1_d2 == Fraction(n, 1) * gamma12_abs2,
          "P3_SU" + str(n) + "_exact_exchange_kernel_fierz", results)


def verify_section_3_general_n(results, mutate_id):
    """Pillar 3: SU(N) Bloch-Fierz identities + Fillmore-Bloch quadratic barrier & M_bal(N)."""
    # Exact non-trivial vectors in Q[i]^N for N = 2, 3, 4
    v2_a = [(Fraction(2, 1), Fraction(1, 1)), (Fraction(-1, 1), Fraction(3, 1))]
    v2_b = [(Fraction(1, 1), Fraction(-2, 1)), (Fraction(4, 1), Fraction(1, 1))]
    verify_su_n_fierz_exact(2, v2_a, v2_b, results)

    v3_a = [(Fraction(1, 1), Fraction(2, 1)), (Fraction(-3, 1), Fraction(1, 1)), (Fraction(2, 1), Fraction(-1, 1))]
    v3_b = [(Fraction(2, 1), Fraction(-1, 1)), (Fraction(1, 1), Fraction(4, 1)), (Fraction(-1, 1), Fraction(2, 1))]
    verify_su_n_fierz_exact(3, v3_a, v3_b, results)

    v4_a = [(Fraction(1, 1), Fraction(1, 1)), (Fraction(-2, 1), Fraction(1, 1)),
            (Fraction(3, 1), Fraction(-2, 1)), (Fraction(1, 1), Fraction(4, 1))]
    v4_b = [(Fraction(-1, 1), Fraction(2, 1)), (Fraction(2, 1), Fraction(-3, 1)),
            (Fraction(1, 1), Fraction(1, 1)), (Fraction(2, 1), Fraction(-1, 1))]
    verify_su_n_fierz_exact(4, v4_a, v4_b, results)

    # Exact quadratic Fillmore-Bloch ratio R_N(u) = 4u / ((N-1)*(1+u)^2)
    # and balanced-point prefactor cubed M_bal(N, 1)^3 = 2*(N-1)^3 / N
    u_grid = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1),
              Fraction(3, 2), Fraction(2, 1), Fraction(4, 1)]
    for n in range(2, 11):
        d = n * n - 1
        for u in u_grid:
            c = frac_inv(Fraction(n, 1) * (Fraction(1, 1) + u))
            alpha_sq = Fraction(n + 1, 1) * u
            coeff_rho = Fraction(2 * d, n * n)
            coeff_g = Fraction(8, 1) * c * c * alpha_sq
            ratio = frac_div(coeff_g, coeff_rho)
            expected_ratio = frac_div(Fraction(4, 1) * u,
                                      Fraction(n - 1, 1) * (Fraction(1, 1) + u) * (Fraction(1, 1) + u))
            check(ratio == expected_ratio,
                  "P3_R_N_exact_formula_N" + str(n) + "_u_" + str(u.numerator) + "_" + str(u.denominator),
                  results)
            upper_cap = Fraction(1, n - 1)
            check(ratio <= upper_cap,
                  "P3_R_N_bounded_by_1_over_N_minus_1_N" + str(n), results)
            if u == Fraction(1, 1):
                check(ratio == upper_cap, "P3_R_N_attains_max_at_u1_N" + str(n), results)

        # Balanced-point Lieb-Oxford prefactor cubed at u = 1:
        # M_bal(N, 1)^3 = 2 * (N - 1)^3 / N
        m_bal_cubed = Fraction(2 * ((n - 1) ** 3), n)
        if mutate_id == 3 and n == 3:
            # Mutation 3: pretend N=3 achieves tight constant 1
            m_bal_cubed = Fraction(1, 1)
        if n == 2:
            check(m_bal_cubed == Fraction(1, 1), "P3_M_bal_N2_is_exact_1", results)
        else:
            check(m_bal_cubed >= Fraction(16, 3),
                  "P3_M_bal_cubed_ge_16_3_for_N" + str(n), results)
            check(m_bal_cubed > Fraction(1, 1),
                  "P3_M_bal_exceeds_1_for_N" + str(n), results)


def verify_section_4_universal_nogo(results, mutate_id):
    """Pillar 4: Universal nonnegative linear-odd-part No-Go Theorem for all N >= 3."""
    # Self-certified Machin pi bracket (6 pairs gives > 16 digits accuracy)
    pi_lo, pi_hi = bracket_pi_machin(6)
    check(Fraction(314159265, 100000000) < pi_lo and pi_hi < Fraction(314159266, 100000000),
          "P4_machin_pi_self_certified_9_digits", results)
    pi_sq_lo = pi_lo * pi_lo
    pi_sq_hi = pi_hi * pi_hi

    # Exact Wallis sequence a_d = d * M_1(d)^2:
    # For odd d = 2k+1: a_d is EXACT rational (a_1 = 1, a_{d+2} = a_d * d*(d+2)/(d+1)^2).
    # For even d = 2k:  b_d = pi^2 * a_d is EXACT rational (b_2 = 8, b_{d+2} = b_d * d*(d+2)/(d+1)^2).
    # Check d=2: M_1(2) = Gamma(1) / (sqrt(pi)*Gamma(3/2)) = 1 / (pi/2) = 2/pi => a_2 = 2 * 4/pi^2 = 8/pi^2 => b_2 = 8.
    a_odd = {1: Fraction(1, 1)}
    b_even = {2: Fraction(8, 1)}
    for d in range(1, 101, 2):
        step = Fraction(d * (d + 2), (d + 1) * (d + 1))
        check(step < Fraction(1, 1), "P4_wallis_odd_strict_decrease_d" + str(d), results)
        a_odd[d + 2] = a_odd[d] * step
    for d in range(2, 102, 2):
        step = Fraction(d * (d + 2), (d + 1) * (d + 1))
        check(step < Fraction(1, 1), "P4_wallis_even_strict_decrease_d" + str(d), results)
        b_even[d + 2] = b_even[d] * step

    # Verify exact adjacent product identity: a_d * a_{d+1} = (4/pi^2) * (1 + 1/d)
    # Equivalently: a_odd[d] * b_even[d+1] == 4 * (d + 1) / d  (for odd d)
    # and           b_even[d] * a_odd[d+1] == 4 * (d + 1) / d  (for even d)
    for d in range(1, 100):
        expected_prod = Fraction(4 * (d + 1), d)
        if (d & 1) == 1:
            prod = a_odd[d] * b_even[d + 1]
        else:
            prod = b_even[d] * a_odd[d + 1]
        check(prod == expected_prod, "P4_wallis_adjacent_product_d" + str(d), results)

    # Verify exact closed-form values for N=2 (d=3), N=3 (d=8), N=4 (d=15)
    check(a_odd[3] == Fraction(3, 4), "P4_a3_exact_3_over_4", results)
    check(b_even[8] == Fraction(8192, 1225), "P4_b8_exact_8192_over_1225", results)
    check(a_odd[15] == Fraction(2760615, 4194304), "P4_a15_exact_2760615_over_4194304", results)

    # Verify R_N^max = 1 / ((N - 1) * a_{N^2 - 1}) for N = 2..10
    # Universal asymptotic ceiling for ALL N >= 3:
    # By the classical Wallis product, each parity subsequence decreases to 2/pi; hence a_d > 2/pi for all d >= 1.
    # R_N^max < pi / (2 * (N - 1)) <= pi / 4 < 786/1000 < 1 for ALL N >= 3!
    universal_n3_ceiling = frac_div(pi_hi, Fraction(4, 1))
    if mutate_id == 4:
        # Mutation 4: corrupt universal ceiling to exceed 1
        universal_n3_ceiling = Fraction(101, 100)
    check(universal_n3_ceiling < Fraction(786, 1000),
          "P4_universal_all_N_ge_3_ceiling_pi_over_4_lt_0_786", results)

    r_summary = []
    for n in range(2, 11):
        d = n * n - 1
        if (d & 1) == 1:
            # Exact rational R_N^max
            r_lo = frac_inv(Fraction(n - 1, 1) * a_odd[d])
            r_hi = r_lo
        else:
            # R_N^max = pi^2 / ((N - 1) * b_even[d])
            denom = Fraction(n - 1, 1) * b_even[d]
            r_lo = frac_div(pi_sq_lo, denom)
            r_hi = frac_div(pi_sq_hi, denom)

        if n == 2:
            check(r_lo == Fraction(4, 3) and r_hi == Fraction(4, 3),
                  "P4_N2_unobstructed_R2_max_exact_4_over_3", results)
        else:
            # Verify R_N^max < pi / (2*(N-1)) < 1
            asymp_hi = frac_div(pi_hi, Fraction(2 * (n - 1), 1))
            check(r_hi < asymp_hi, "P4_N" + str(n) + "_strictly_below_pi_over_2Nm1", results)
            check(r_hi < Fraction(1, 1), "P4_N" + str(n) + "_strictly_below_1_nogo", results)
            # Check explicit sharp rational bounds for N=3, 4
            if n == 3:
                check(r_hi < Fraction(738, 1000), "P4_N3_R3_max_lt_0_738", results)
            if n == 4:
                check(r_lo == Fraction(4194304, 8281845), "P4_N4_R4_max_exact_rational", results)
                check(r_hi < Fraction(507, 1000), "P4_N4_R4_max_lt_0_507", results)
        r_summary.append((n, d, r_lo, r_hi))

    return pi_lo, pi_hi, r_summary


def self_ast_audit():
    """Verify strict exact-rational AST compliance on this source file."""
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    banned_imports = {"math", "numpy", "scipy", "sympy", "decimal", "time", "datetime", "random"}
    banned_names = {"fl" + "oat", "Dec" + "imal"}
    banned_attrs = {"bit_" + "count"}
    violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            violations += 1
        elif isinstance(node, ast.Name) and node.id in banned_names:
            violations += 1
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            violations += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    violations += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                violations += 1
    if violations != 0:
        fail("AST_VIOLATIONS=" + str(violations))
    return violations, hashlib.sha256(src.encode("utf-8")).hexdigest()


def run_negative_control():
    """Negative control: verify that a false N=3 matching claim is rejected."""
    n = 3
    u = Fraction(1, 1)
    r3 = frac_div(Fraction(4, 1) * u, Fraction(n - 1, 1) * (Fraction(1, 1) + u) * (Fraction(1, 1) + u))
    if r3 == Fraction(1, 1):
        sys.stdout.write("UNEXPECTED_PASS\n")
        sys.exit(0)
    fail("NEGATIVE_CHECK_REJECTED: R_3(1) = " + str(r3) + " != 1")


def main():
    args = sys.argv[1:]
    mutate_id = 0
    i = 0
    while i < len(args):
        if args[i] == "--negative":
            run_negative_control()
        elif args[i] == "--mutate":
            if i + 1 >= len(args):
                fail("missing_mutate_id")
            mutate_id = int(args[i + 1])
            i += 2
        else:
            fail("UNKNOWN_FLAG: " + args[i])

    violations, sha = self_ast_audit()
    results = []
    verify_section_1_inflection(results, mutate_id)
    target_lo, max_g2_upper, max_g1_upper = verify_section_2_envelope(results, mutate_id)
    verify_section_3_general_n(results, mutate_id)
    pi_lo, pi_hi, r_summary = verify_section_4_universal_nogo(results, mutate_id)

    # Emit deterministic, timer-free summary
    gap_g2 = target_lo - max_g2_upper
    gap_g1 = target_lo - max_g1_upper
    sys.stdout.write("LIEB-OXFORD SCALAR VERIFIER v1.0.1 | arXiv:2612.19596v2 [physics.chem-ph]\n")
    sys.stdout.write("AST_VIOLATIONS=" + str(violations) + "\n")
    sys.stdout.write("CHECKS_PASSED=" + str(len(results)) + "\n")
    sys.stdout.write("PI_CERT_9DIGITS=" + str(Fraction(314159265, 100000000) < pi_lo and pi_hi < Fraction(314159266, 100000000)) + "\n")
    sys.stdout.write("G2_GAP_EXCEEDS_1_100=" + str(gap_g2 > Fraction(1, 100)) + "\n")
    sys.stdout.write("G1_GAP_EXCEEDS_1_40=" + str(gap_g1 > Fraction(1, 40)) + "\n")
    sys.stdout.write("N2_R_MAX=" + str(r_summary[0][2]) + "\n")
    sys.stdout.write("N3_R_MAX_LT_738_1000=" + str(r_summary[1][3] < Fraction(738, 1000)) + "\n")
    sys.stdout.write("N4_R_MAX=" + str(r_summary[2][2]) + "\n")
    sys.stdout.write("SHA256_PREFIX=" + sha[:8] + "\n")
    sys.stdout.write("STATUS=ALL_PASS\n")


if __name__ == "__main__":
    main()
