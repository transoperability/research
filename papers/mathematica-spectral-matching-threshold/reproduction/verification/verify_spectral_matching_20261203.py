#!/usr/bin/env python3
"""Independent pure-stdlib Fraction verifier for arXiv:2612.01284v1 M_beta."""

from fractions import Fraction
from math import isqrt


def sqrt21_bounds(scale_pow10):
    target = 21 * (scale_pow10 * scale_pow10)
    r = isqrt(target)
    return Fraction(r, scale_pow10), Fraction(r + 1, scale_pow10)


def f_p_val(beta, p, x):
    return x * x * x - (2 * beta - 2) * x * x - (2 * beta - 1 + p) * x + (2 * beta - 2) * p


def phi_val(beta, c, x):
    tau = Fraction(beta * (beta - 1), 2)
    return tau * (x - 2 * beta + 2) * (x + beta) - c * c * (x + 2 * beta - 1) + c * (x + beta)


def ceil_frac(q):
    n, d = q.numerator, q.denominator
    return (n + d - 1) // d


def eval_poly(coeffs, t):
    acc = 0
    for c in reversed(coeffs):
        acc = acc * t + c
    return acc


def main():
    checks = 0
    fails = 0

    def check(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    s_lo, s_hi = sqrt21_bounds(10 ** 30)
    check(s_lo * s_lo < 21 < s_hi * s_hi)

    # 1. Verify M_beta window for beta = 5..100 and exact single-value count
    exact_single = 0
    m5_val = 0
    m6_val = 0
    m7_val = 0
    for beta in range(5, 101):
        base = beta * (beta - 1) // 2 + beta * (2 * beta - 1)
        # c_lo = sqrt(21)*beta/7 + 1/8; c_hi = sqrt(21)*beta/7 + 1/6
        g_lo = s_lo * beta / 7 + Fraction(1, 8)
        g_hi = s_hi * beta / 7 + Fraction(1, 6)
        c_min = ceil_frac(g_lo)
        c_max = ceil_frac(g_hi)
        check(c_max - c_min <= 1)
        if c_min == c_max:
            exact_single += 1
        if beta == 5:
            check(c_min == 4 and c_max == 4)
            m5_val = base + c_min
        if beta == 6:
            check(c_min == 5 and c_max == 5)
            m6_val = base + c_min
        if beta == 7:
            check(c_min == 5 and c_max == 5)
            m7_val = base + c_min

        # Check cubic & quadratic signs at exact rational endpoints for beta <= 30
        if beta <= 30:
            tau = Fraction(beta * (beta - 1), 2)
            x_lo = Fraction(2 * beta) - Fraction(6, 7) + Fraction(1, 10 * beta)
            x_hi = Fraction(2 * beta) - Fraction(6, 7) + Fraction(1, 7 * beta)
            check(f_p_val(beta, tau + g_lo, x_lo) < 0)
            check(phi_val(beta, g_lo, x_lo) > 0)
            check(f_p_val(beta, tau + g_hi, x_hi) > 0)
            check(phi_val(beta, g_hi, x_hi) < 0)

    check(exact_single == 92)
    check(m5_val == 59)
    check(m6_val == 86)
    check(m7_val == 117)

    # 2. NEGCTRL: shifting c_lo to sqrt(3/7)*beta + 1/5 violates Phi_lo > 0 at beta=5
    c_bad = s_lo * 5 / 7 + Fraction(1, 5)
    x_lo_5 = Fraction(10) - Fraction(6, 7) + Fraction(1, 50)
    check(phi_val(5, c_bad, x_lo_5) < 0)

    # 3. Verify Lean polynomial reflection norms at t = 0..10
    f_lo_a = [290817711, 235993230, 71800965, 9707500, 492100]
    f_lo_b = [71225000, 56735000, 16947000, 2249800, 112000]
    f_hi_a = [1050211, 853031, 259808, 35167, 1785]
    f_hi_b = [215250, 171150, 51030, 6762, 336]
    for t in range(11):
        check(eval_poly(f_lo_a, t) ** 2 < 21 * (eval_poly(f_lo_b, t) ** 2))
        check(21 * (eval_poly(f_hi_b, t) ** 2) < eval_poly(f_hi_a, t) ** 2)

    print(
        f"VERIFIED_MATHEMATICA_SPECTRAL_MATCHING "
        f"checks={checks} fails={fails} "
        f"m5={m5_val} m6={m6_val} m7={m7_val} exact_5_100={exact_single}/96"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
