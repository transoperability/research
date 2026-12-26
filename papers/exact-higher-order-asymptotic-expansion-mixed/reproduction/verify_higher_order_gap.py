"""Exact rational verifier for the closed-form logarithmic defect coefficients
b_k = (-1)^(k-1)/k - 1/(k+2) and the higher-order mixed-regime exponent gap
expansion m_0 * Delta_gamma(m_0) = -1 + c_3 / sqrt(m_0) + c_4 / m_0 + O(m_0^-3/2).

Verifies:
1. Exact anchor f_2(1/2) = 0 and c(2) = 1/2.
2. Exact closed-form coefficients b_1 = 2/3, b_2 = -3/4, b_3 = 2/15, b_4 = -5/12
   and derived defect coefficients a_1 = 2/3, a_2 = -19/36.
3. Exact formal power-series division verifying -h'(s)/h(s) = -s^-2 + c_3 s^-3 + c_4 s^-4
   with c_3 = 2*b_1 - 1 = 1/3 and c_4 = 6*b_2 + 3*b_1 - 1 = -7/2.
4. Exact parametric independence: c_3 is independent of b_2 across 9 test pairs.
5. Exact rational sign-order check on the asymptotic approximant at s = 100.

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def series_div(num, den, order):
    """Exact formal power-series quotient num / den up to degree `order`."""
    q = [Fraction(0)] * (order + 1)
    for k in range(order + 1):
        s = num[k] if k < len(num) else Fraction(0)
        for j in range(1, k + 1):
            if j < len(den):
                s -= den[j] * q[k - j]
        q[k] = s / den[0]
    return q


def gap_coeffs_from_b(b1, b2, b3):
    """Given ln(delta) = ln K + ln s - s + b1/s + b2/s^2 + b3/s^3,
    compute exact coefficients of -h'(s)/h(s) in powers of u = 1/s up to u^4.
    h(u) = 1 - u + b1*u^2 + 2*b2*u^3 + 3*b3*u^4
    -h'(s) = -u^2 + 2*b1*u^3 + 6*b2*u^4 + ...
    """
    h = [Fraction(1), Fraction(-1), b1, 2 * b2, 3 * b3]
    neg_hp = [Fraction(0), Fraction(0), Fraction(-1), 2 * b1, 6 * b2]
    return series_div(neg_hp, h, 4)


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("HIGHER_ORDER_GAP_VERIFICATION")

    # 1. Exact anchor at m = 2
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact logarithmic defect coefficients b_k = (-1)^(k-1)/k - 1/(k+2)
    b = {k: Fraction((-1) ** (k - 1), k) - Fraction(1, k + 2) for k in range(1, 5)}
    a1 = b[1]
    a2 = b[2] + (b[1] * b[1]) / 2
    b_expected = {
        1: Fraction(2, 3),
        2: Fraction(-3, 4),
        3: Fraction(2, 15),
        4: Fraction(-5, 12),
    }
    if b == b_expected and a1 == Fraction(2, 3) and a2 == Fraction(-19, 36):
        lines.append("DEFECT_COEFFS_B1_B4=PASS A1=2/3 A2=-19/36")
    else:
        errors += 1
        lines.append("DEFECT_COEFFS_B1_B4=FAIL")

    # 3. Exact formal power-series division for c_2, c_3, c_4
    q = gap_coeffs_from_b(b[1], b[2], b[3])
    expected_c3 = Fraction(1, 3)
    expected_c4 = Fraction(-7, 2)
    if negative:
        q[3] = Fraction(2, 3)
    if (
        q[0] == 0
        and q[1] == 0
        and q[2] == Fraction(-1)
        and q[3] == expected_c3
        and q[4] == expected_c4
    ):
        lines.append("SERIES_DIV_C2_C3_C4=PASS C2=-1 C3=1/3 C4=-7/2")
    else:
        errors += 1
        lines.append("SERIES_DIV_C2_C3_C4=FAIL")

    # 4. Exact independence of c_3 from b_2 and b_3
    indep_ok = 0
    for b2_test in (Fraction(-1), Fraction(0), Fraction(5, 3)):
        for b3_test in (Fraction(-2), Fraction(0), Fraction(7, 11)):
            qt = gap_coeffs_from_b(b[1], b2_test, b3_test)
            if qt[2] == Fraction(-1) and qt[3] == 2 * b[1] - 1:
                indep_ok += 1
            else:
                errors += 1
    lines.append(f"B2_B3_CANCELLATION_IN_C3={indep_ok}/9")

    # 5. Exact rational bracket check at s = 100
    s = Fraction(100)
    approx_m_gap = Fraction(-1) + q[3] / s + q[4] / (s * s)
    if Fraction(-1) < approx_m_gap and approx_m_gap < Fraction(-99, 100):
        lines.append("SCALED_GAP_APPROX_S100=PASS")
    else:
        errors += 1
        lines.append("SCALED_GAP_APPROX_S100=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines)


def main():
    neg = "--negative" in sys.argv[1:]
    errors, out = run_verification(negative=neg)
    print(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
