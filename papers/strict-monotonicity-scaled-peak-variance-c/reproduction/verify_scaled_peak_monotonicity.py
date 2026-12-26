"""Exact rational verifier for monotonicity of c(m) = m*theta_m*^2 and
non-monotonicity of d_1(m) = (m+1)*theta_m*^2.

Uses only Python standard library modules (fractions.Fraction and sys),
zero floating-point arithmetic, and zero assert statements.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    """Exact critical polynomial f_m(theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1."""
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_bracket(m, width=Fraction(1, 10000)):
    """Exact rational bracket (a, b) with f_m(a) < 0 < f_m(b) and b - a <= width."""
    a = Fraction(1, 1000)
    b = Fraction(999, 1000)
    while b - a > width:
        mid = (a + b) / 2
        if f_m(m, mid) < 0:
            a = mid
        else:
            b = mid
    return a, b


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("SCALED_PEAK_MONOTONICITY_VERIFICATION")

    # 1. Exact m=2 anchor: f_2(1/2) == 0, c(2) = 1/2
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact rational brackets for all integers n = 2..57
    #    Use tighter width 10^-8 at n = 35, 36 to separate d_1(35) < d_1(36).
    brackets = {2: (Fraction(1, 2), Fraction(1, 2))}
    for n in range(3, 58):
        w = Fraction(1, 10**8) if n in (35, 36) else Fraction(1, 10**6)
        a, b = bisect_bracket(n, w)
        if not (f_m(n, a) < 0 and f_m(n, b) > 0 and n * b * b < 1):
            errors += 1
        brackets[n] = (a, b)

    # 3. Strict chain c(2) < c(3) < c(4) < c(5) < c(7) < c(9) < c(15) < c(17) < c(25) < c(35) < c(51) < 1
    chain_ms = (2, 3, 4, 5, 7, 9, 15, 17, 25, 35, 51)
    chain_ok = 0
    for i in range(len(chain_ms) - 1):
        m1, m2 = chain_ms[i], chain_ms[i + 1]
        c1_hi = m1 * brackets[m1][1] * brackets[m1][1]
        c2_lo = m2 * brackets[m2][0] * brackets[m2][0]
        if negative and m1 == 3 and m2 == 4:
            c2_lo = c1_hi - Fraction(1, 1000)
        if c1_hi < c2_lo:
            chain_ok += 1
        else:
            errors += 1
    lines.append(f"C_MONOTONE_CHAIN_CHECKS={chain_ok}/{len(chain_ms) - 1}")

    # 4. Exact algebraic identity for the reduced polynomial:
    #    (2m + 1 + m*theta)*(1 - theta) - (m + 1) == m - (m+1)*theta - m*theta^2
    poly_ok = 0
    for m in (3, 4, 5, 9):
        for th in (Fraction(1, 10), Fraction(1, 4), Fraction(2, 5)):
            lhs = (2 * m + 1 + m * th) * (1 - th) - (m + 1)
            rhs = m - (m + 1) * th - m * th * th
            if lhs == rhs:
                poly_ok += 1
            else:
                errors += 1
    lines.append(f"REDUCED_POLY_ID_CHECKS={poly_ok}/12")

    # 5. Exact check of theta_n^* < 1/2 for n = 3..57 and m = 4 analytic margin
    half_ok = sum(1 for n in range(3, 58) if brackets[n][1] < Fraction(1, 2))
    m4_margin = Fraction(4) - 1 - 2 - Fraction(1, 2)
    if half_ok == 55 and m4_margin == Fraction(1, 2) and m4_margin > 0:
        lines.append("THETA_LE_HALF_3_57=55/55")
        lines.append("M4_ANALYTIC_MARGIN=PASS VAL=1/2")
    else:
        errors += 1
        lines.append(f"THETA_LE_HALF_3_57={half_ok}/55")
        lines.append("M4_ANALYTIC_MARGIN=FAIL")

    # 6. Exact crossing checks for Theorem 3(a):
    #    F(15, 1/4) == 4193777/4294967296 > 0  => d_1(15) < 1
    #    F(16, 2427/10000) < 0, 17*(2427/10000)^2 > 1 => d_1(16) > 1
    #    F(16, 0.24276) > 0, F(17, 0.23622) < 0, 17*0.24276^2 < 18*0.23622^2 => d_1(16) < d_1(17)
    f15_q = f_m(15, Fraction(1, 4))
    c_15 = f15_q == Fraction(4193777, 4294967296) and f15_q > 0
    c_16 = f_m(16, Fraction(2427, 10000)) < 0 and 17 * Fraction(2427, 10000) ** 2 > 1
    c_16_17 = (
        f_m(16, Fraction(24276, 100000)) > 0
        and f_m(17, Fraction(23622, 100000)) < 0
        and 17 * Fraction(24276, 100000) ** 2 < 18 * Fraction(23622, 100000) ** 2
    )
    c_2_8 = all(
        (1 + Fraction(1, a)) * (a + 1) * brackets[a + 1][1] ** 2 < Fraction(966, 1000)
        for a in range(2, 8)
    )
    if c_15 and c_16 and c_16_17 and c_2_8:
        lines.append("D1_CROSSING_15_16_17=PASS")
    else:
        errors += 1
        lines.append("D1_CROSSING_15_16_17=FAIL")

    # 7. Exact peak and tail checks for Theorem 3(b):
    #    d_1(35) > 1.017 via F(35, 0.1681) < 0, 36*0.1681^2 > 1.017
    #    d_1(36) > 59/58 via F(36, 0.165814) < 0, 37*0.165814^2 > 59/58 (beats all n >= 58)
    #    d_1(n) < d_1(36) for all 2 <= n <= 57, n != 36
    #    d_1(n) < d_1(35) for all odd 3 <= n <= 57, n != 35
    #    d_1(15) < 1 < d_1(17) and d_1(35) > d_1(51)
    c_35_gt = f_m(35, Fraction(1681, 10000)) < 0 and 36 * Fraction(1681, 10000) ** 2 > Fraction(1017, 1000)
    c_36_tail = f_m(36, Fraction(165814, 1000000)) < 0 and 37 * Fraction(165814, 1000000) ** 2 > Fraction(59, 58)
    d1_36_lo = 37 * brackets[36][0] ** 2
    d1_35_lo = 36 * brackets[35][0] ** 2
    c_max_36 = all((n + 1) * brackets[n][1] ** 2 < d1_36_lo for n in range(2, 58) if n != 36)
    c_odd_35 = all((n + 1) * brackets[n][1] ** 2 < d1_35_lo for n in range(3, 58, 2) if n != 35)
    d1_15_hi = 16 * brackets[15][1] * brackets[15][1]
    d1_17_lo = 18 * brackets[17][0] * brackets[17][0]
    d1_51_hi = 52 * brackets[51][1] * brackets[51][1]
    c_witness = d1_15_hi < 1 and d1_17_lo > 1 and d1_35_lo > d1_51_hi
    if c_35_gt and c_36_tail and c_max_36 and c_odd_35 and c_witness:
        lines.append("D1_PEAK_36_ODD_35_TAIL_58=PASS")
        lines.append("D1_NON_MONOTONE_WITNESS=PASS")
    else:
        errors += 1
        lines.append("D1_PEAK_36_ODD_35_TAIL_58=FAIL")
        lines.append("D1_NON_MONOTONE_WITNESS=FAIL")

    # 8. Check exact d_1(3) upper/lower against rational bracket around (92 - 32*sqrt(7))/9
    #    Note: 2645/1000 < sqrt(7) < 2646/1000 since 2.645^2=6.996025 < 7 < 7.001316=2.646^2
    s7_lo, s7_hi = Fraction(2645, 1000), Fraction(2646, 1000)
    d1_3_lo_exact = (Fraction(92) - 32 * s7_hi) / 9
    d1_3_hi_exact = (Fraction(92) - 32 * s7_lo) / 9
    d1_3_a = 4 * brackets[3][0] * brackets[3][0]
    d1_3_b = 4 * brackets[3][1] * brackets[3][1]
    if s7_lo * s7_lo < 7 < s7_hi * s7_hi and d1_3_lo_exact <= d1_3_b and d1_3_a <= d1_3_hi_exact:
        lines.append("D1_3_RADICAL_CHECK=PASS")
    else:
        errors += 1
        lines.append("D1_3_RADICAL_CHECK=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines) + "\n"


def main():
    neg = "--negative" in sys.argv[1:]
    errors, out = run_verification(negative=neg)
    sys.stdout.write(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
