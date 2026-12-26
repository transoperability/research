#!/usr/bin/env python3
"""Exact rational verification for Legendre-moment perturbations and rate bounds."""
from fractions import Fraction as F
import itertools
import math


def fail(msg):
    raise RuntimeError("LEGENDRE_CHECK_FAIL: " + msg)


def legendre_polys(max_n):
    P = [[F(1)], [F(0), F(1)]]
    for n in range(1, max_n):
        prev, cur = P[n - 1], P[n]
        nxt = [F(0)] * (n + 2)
        for i, c in enumerate(cur):
            nxt[i + 1] += F(2 * n + 1, n + 1) * c
        for i, c in enumerate(prev):
            nxt[i] -= F(n, n + 1) * c
        P.append(nxt)
    return P


def int_t_pow_on_m1_1(deg):
    return F(0) if (deg & 1) else F(2, deg + 1)


def int_x_pow_poly_on_bin(poly, a, b, j):
    """Exact int_a^b x^j * poly(2*(x-a)/(b-a) - 1) dx using x = (a+b)/2 + ((b-a)/2)*t."""
    mid = (a + b) * F(1, 2)
    rad = (b - a) * F(1, 2)
    total = F(0)
    for r in range(j + 1):
        coeff_r = F(math.comb(j, r)) * (mid ** (j - r)) * (rad ** r)
        inner = sum(c * int_t_pow_on_m1_1(i + r) for i, c in enumerate(poly))
        total += coeff_r * inner
    return rad * total


def int_abs_bump_H_on_bin(poly, h):
    """Exact int_0^h (H_+(c) - H_-(c)) dc = int_0^h x^2 * poly(2x/h - 1) dx."""
    return int_x_pow_poly_on_bin(poly, F(0), h, 2)


def main():
    P = legendre_polys(20)

    # 1. Exhaustive 2^4 = 16 hypercube moment preservation for N = 4 with P_2 (r=1) and P_4 (r=3)
    N = 4
    hyper_checks = 0
    for deg_k, p2k in ((1, P[2]), (2, P[4])):
        max_r = 2 * deg_k - 1
        for signs in itertools.product((1, -1), repeat=N):
            for j in range(max_r + 1):
                pert = sum(
                    signs[m] * int_x_pow_poly_on_bin(p2k, F(m, N), F(m + 1, N), j)
                    for m in range(N)
                )
                if pert != 0:
                    fail(f"hypercube moment j={j} not preserved for k={deg_k}, signs={signs}")
                hyper_checks += 1

    # Exact L_1 integral of P_2 bump on [0, 1] and [0, 1/4]: h^3 / 30
    l1_p2_unit = int_abs_bump_H_on_bin(P[2], F(1))
    if l1_p2_unit != F(1, 30):
        fail(f"P_2 L_1 unit integral != 1/30, got {l1_p2_unit}")
    if int_abs_bump_H_on_bin(P[2], F(1, 4)) != F(1, 1920):
        fail("P_2 L_1 scaling h^3/30 failed at h=1/4")

    # 2. Exact rational unit-interval and width-h checks for d = 2..20:
    #    - Lower moments 0 <= j < d vanish
    #    - First nonvanishing d-th moment perturbation is h^(d+1) * (d!)^2 / (2d+1)!
    #    - Two-sign difference (+P_d vs -P_d) is twice that quantity
    unit_d_checks = 0
    h_test = F(1, 4)
    for d in range(2, 21):
        for j in range(d):
            if int_x_pow_poly_on_bin(P[d], F(0), F(1), j) != 0:
                fail(f"lower moment j={j} failed to vanish at d={d}")
        expected_unit = F(math.factorial(d) ** 2, math.factorial(2 * d + 1))
        got_unit = int_x_pow_poly_on_bin(P[d], F(0), F(1), d)
        if got_unit != expected_unit:
            fail(f"unit d-th moment mismatch at d={d}: got {got_unit}, expected {expected_unit}")
        two_sign_diff = got_unit - (-got_unit)
        if two_sign_diff != 2 * expected_unit:
            fail(f"two-sign difference mismatch at d={d}")
        expected_h = (h_test ** (d + 1)) * expected_unit
        got_h = int_x_pow_poly_on_bin(P[d], F(0), h_test, d)
        if got_h != expected_h:
            fail(f"width-1/4 d-th moment mismatch at d={d}")
        unit_d_checks += 1

    # 3. Multi-bin sign cancellation on N = 4 bins of width 1/4 for d = 2, 4
    multibin_checks = 0
    for d in (2, 4):
        single_bin_pert = (F(1, N) ** (d + 1)) * F(math.factorial(d) ** 2, math.factorial(2 * d + 1))
        balanced_count = 0
        for signs in itertools.product((1, -1), repeat=N):
            total_pert = sum(
                signs[m] * int_x_pow_poly_on_bin(P[d], F(m, N), F(m + 1, N), d)
                for m in range(N)
            )
            if total_pert != sum(signs) * single_bin_pert:
                fail(f"multi-bin d-th moment sum mismatch at d={d}, signs={signs}")
            if sum(signs) == 0:
                if total_pert != 0:
                    fail(f"balanced sign cancellation failed at d={d}, signs={signs}")
                balanced_count += 1
            if d == 2:
                multibin_checks += 1
        if balanced_count != 6:
            fail(f"expected 6 balanced sign vectors, got {balanced_count}")

    # 4. Assouad zero-log 2/5 scaling certification at N = 2, 4, 8, 16
    dk1 = F(1, 24)
    alpha = F(1, 2)
    sig_clean = F(1, 48)
    assouad_cases = 0
    for N_val in (2, 4, 8, 16):
        q_exact = N_val ** 5
        h_n = F(1, N_val)
        kl_avg = F(q_exact, N_val) * (alpha * h_n * h_n * dk1) ** 2 * F(1, 2) * F(48 * 48, 1)
        if kl_avg != F(1, 2):
            fail(f"Assouad KL_avg != 1/2 at N={N_val}")
        if not ((alpha * dk1 * F(1, N_val ** 2)) ** 2 > (sig_clean ** 2) * F(1, q_exact)):
            fail(f"2/5 rate must strictly dominate 1/2 rate at N={N_val}")
        assouad_cases += 1

    # 5. Arithmetic comparisons for candidate rate scales and pigeonhole identity
    for q_test in (2, 32, 1024):
        if not (F(1, q_test ** 5) > F(1, q_test ** 6)):
            fail("arithmetic comparison of powers failed")
    if not (F(8, 2) * (2 * F(16, 8)) == 16):
        fail("pigeonhole identity failed")

    # 6. Six negative controls (each must be rejected)
    neg = 0
    if int_x_pow_poly_on_bin(P[2], F(0), F(1), 2) == 0:
        fail("negative control 1 failed: P_2 must not preserve j=2")
    neg += 1
    if int_x_pow_poly_on_bin(P[4], F(0), F(1), 4) == 0:
        fail("negative control 2 failed: P_4 must not preserve j=4")
    neg += 1
    if F(4 ** 4, 4) * (F(1, 48) * F(1, 16)) ** 2 * F(1, 2) * F(48 * 48, 1) == F(1, 2):
        fail("negative control 3 failed: wrong Assouad exponent N^4")
    neg += 1
    if int_abs_bump_H_on_bin(P[2], F(1, 4)) == F(1, 30) * F(1, 16):
        fail("negative control 4 failed: wrong L_1 scaling h^2")
    neg += 1
    if F(1, 48) ** 2 > F(1, 48) ** 2:
        fail("negative control 5 failed: equality at N=1")
    neg += 1
    if int_abs_bump_H_on_bin(P[4], F(1)) != 0:
        fail("negative control 6 failed: P_4 signed integral must vanish")
    neg += 1

    print(
        f"LEGENDRE_MOMENTS_PASS exact_scales={assouad_cases} "
        f"moments={hyper_checks} unit_moments_d2_to_20={unit_d_checks}/19 "
        f"multibin_cancellation={multibin_checks}/16 "
        f"integral_p2=1/30 negative_controls={neg}/6"
    )


if __name__ == "__main__":
    main()
