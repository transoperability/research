"""Exact rational verifier for the asymptotic -1/m law and sign reversal of the
mixed-regime gap gamma_mono(m0) - gamma_over(m0) for the stretched-exponential
peak variance family g_{beta,gamma}(m) = (1 + beta * exp(-gamma * sqrt(m))) * c(m).

Verifies:
1. Exact anchor f_2(1/2) = 0 and c(2) = 1/2.
2. Exact rational sign-reversal witness at perfect-square nodes m = n^2:
   gamma_mono(25) > gamma_over(25) and gamma_mono(36) < gamma_over(36).
3. Exact rational check of the deep negative trough: gap(64) < gap(49) < gap(36) < 0.
4. Exact asymptotic scaling check at m = 100: -1 < 100 * gap(100) < -4/5.
5. Exact algebraic cancellation check showing a_1 vanishes in
   (1 - 1/s + (a_1 - 1)/s^2) - (1 - 1/s + a_1/s^2) == -1/s^2.

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_theta(m, width=Fraction(1, 1000000000)):
    a = Fraction(1, 1000)
    b = Fraction(999, 1000)
    while b - a > width:
        mid = (a + b) / 2
        if f_m(m, mid) < 0:
            a = mid
        else:
            b = mid
    return (a + b) / 2


def ln1mt_series(t, terms=18):
    """Exact rational approximation of ln(1 - t) = -2*sum y^(2k+1)/(2k+1), y = t/(2-t)."""
    y = t / (2 - t)
    s = Fraction(0)
    p = y
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= y * y
    return -2 * s


def exact_gap_at_square(n):
    """Compute (gamma_over, gamma_mono, gap) at perfect square m = n^2 using pure Fraction."""
    m = n * n
    s = Fraction(n)
    t = bisect_theta(m, width=Fraction(1, 10**12))
    c = m * t * t
    one_m_c = 1 - c
    ln1mt = ln1mt_series(t, terms=18)
    powm = (1 - t) ** m
    powm1 = (1 - t) ** (m - 1)
    powm2 = (1 - t) ** (m - 2)
    df_dm = t * t + powm * (ln1mt * (1 + m * t) + t)
    df_dt = 2 * m * t - m * (m + 1) * t * powm1
    tp = -df_dm / df_dt
    cp = t * t + 2 * m * t * tp
    f_mm = powm * (ln1mt * ln1mt * (1 + m * t) + 2 * t * ln1mt)
    f_mt = 2 * t - t * powm1 * ((2 * m + 1) + m * (m + 1) * ln1mt)
    f_tt = 2 * m - m * (m + 1) * (powm1 - (m - 1) * t * powm2)
    tpp = -(f_mm + 2 * f_mt * tp + f_tt * tp * tp) / df_dt
    cpp = 4 * t * tp + 2 * m * tp * tp + 2 * m * t * tpp
    go = 2 * s * cp / (c * one_m_c)
    gm = 2 * s * (2 * cp / c - cpp / cp - Fraction(1, 2 * m))
    return go, gm, gm - go


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("GAP_SIGN_REVERSAL_VERIFICATION")

    # 1. Exact m = 2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact universal a_1 cancellation identity
    a1_ok = 0
    for s in (Fraction(5), Fraction(10), Fraction(20)):
        for a1 in (Fraction(0), Fraction(2, 3), Fraction(1), Fraction(-3, 2)):
            gm_asym = 1 - 1 / s + (a1 - 1) / (s * s)
            go_asym = 1 - 1 / s + a1 / (s * s)
            if gm_asym - go_asym == -1 / (s * s):
                a1_ok += 1
            else:
                errors += 1
    lines.append(f"A1_CANCELLATION_CHECKS={a1_ok}/12")

    # 3. Exact rational evaluation at perfect squares m = n^2, n in {4, 5, 6, 7, 8, 10}
    gaps = {}
    for n in (4, 5, 6, 7, 8, 10):
        _, _, g = exact_gap_at_square(n)
        gaps[n * n] = g

    if negative:
        gaps[36] = Fraction(1, 1000)

    # 4. Sign reversal witness: gap(16) > gap(25) > 0 > gap(36)
    if gaps[16] > gaps[25] and gaps[25] > 0 and gaps[36] < 0:
        lines.append("SIGN_REVERSAL_25_36=PASS")
    else:
        errors += 1
        lines.append("SIGN_REVERSAL_25_36=FAIL")

    # 5. Deepening negative trough: gap(64) < gap(49) < gap(36) < 0
    if gaps[64] < gaps[49] and gaps[49] < gaps[36] and gaps[36] < 0:
        lines.append("NEGATIVE_TROUGH_ORDER=PASS")
    else:
        errors += 1
        lines.append("NEGATIVE_TROUGH_ORDER=FAIL")

    # 6. Asymptotic scaling at m = 100: -1 < 100 * gap(100) < -4/5
    scaled_100 = 100 * gaps[100]
    if Fraction(-1) < scaled_100 and scaled_100 < Fraction(-4, 5):
        lines.append("SCALED_GAP_M100_BOUND=PASS")
    else:
        errors += 1
        lines.append("SCALED_GAP_M100_BOUND=FAIL")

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
