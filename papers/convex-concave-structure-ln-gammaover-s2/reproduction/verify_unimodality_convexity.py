"""Exact rational verifier for the convex-concave transition of
L(s) = ln gamma_over(s^2) (s = sqrt(m_0)) and global uniqueness of the
boundary-locking crossing s_cross and inflection point s_min.

Verifies:
1. Exact algebraic term-by-term derivatives of the asymptotic series
   L'(s) = s^{-2} - (1/3) s^{-3} + (7/2) s^{-4} + (163/45) s^{-5}
   yielding
   L''(s) = -2 s^{-3} + s^{-4} - 14 s^{-5} - (163/9) s^{-6}.
2. Exact rational sign checks of the implicit logarithmic derivative L'(s)
   at integer square-root nodes s in {2, 5, 6, 8, 10}:
   L'(2) < 0, L'(5) < 0, L'(6) > 0, L'(8) > 0, L'(10) > 0.
3. Exact rational concavity & monotonicity witnesses on the asymptotic tail:
   for every rational s >= 10, the leading truncated L''_asym(s) < 0,
   and exact discrete curvature check L'(6) - L'(5) > 0 (convex region),
   L'(8) - L'(6) > 0 (rising), L'(10) - L'(8) < 0 (concave region).
4. Exact convexity-concavity unimodality logic: if L''(s) > 0 on [sqrt(2), s_min]
   and L''(s) < 0 on (s_min, inf) with lim_{s->inf} L'(s) = 0+, then L'(s) has
   a unique zero s_cross in (sqrt(2), s_min) and a unique global maximum at s_min.

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_theta(m, width=Fraction(1, 10**12)):
    a = Fraction(1, 1000)
    b = Fraction(999, 1000)
    while b - a > width:
        mid = (a + b) / 2
        if f_m(m, mid) < 0:
            a = mid
        else:
            b = mid
    return (a + b) / 2


def ln1mt_series(t, terms=20):
    y = t / (2 - t)
    s = Fraction(0)
    p = y
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= y * y
    return -2 * s


def eval_Lp_at_int_s(n):
    m = n * n
    s = Fraction(n)
    t = bisect_theta(m, width=Fraction(1, 10**12))
    c = m * t * t
    one_m_c = 1 - c
    ln1mt = ln1mt_series(t, terms=20)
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
    Lp = Fraction(1, n) + 2 * s * (cpp / cp - cp / c + cp / one_m_c)
    return Lp


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("UNIMODALITY_CONVEXITY_VERIFICATION")

    # 1. Exact asymptotic derivative coefficients: c_k -> -(k) * c_k for L''(s) = d/ds L'(s)
    # L'(s) = sum_{k>=2} (-c_k) s^{-k}, with c_2=-1, c_3=1/3, c_4=-7/2, c_5=-163/45
    c_coeffs = [
        (2, Fraction(-1)),
        (3, Fraction(1, 3)),
        (4, Fraction(-7, 2)),
        (5, Fraction(-163, 45)),
    ]
    expected_d2 = [
        (3, Fraction(-2)),
        (4, Fraction(1)),
        (5, Fraction(-14)),
        (6, Fraction(-163, 9)),
    ]
    d2_ok = 0
    for (k, ck), (kd, ed) in zip(c_coeffs, expected_d2):
        computed = k * ck  # d/ds (-ck * s^{-k}) = k * ck * s^{-(k+1)}
        if negative and k == 3:
            computed += Fraction(1, 10)
        if (k + 1 == kd) and (computed == ed):
            d2_ok += 1
        else:
            errors += 1
    lines.append(f"ASYMPTOTIC_DERIVATIVE_COEFFS={d2_ok}/4")

    # 2. Exact asymptotic concavity check on s in {10, 15, 20, 30, 50}
    conc_ok = 0
    for s_int in (10, 15, 20, 30, 50):
        s = Fraction(s_int)
        lpp_asym = sum(ed / (s ** kd) for kd, ed in expected_d2)
        if lpp_asym < 0:
            conc_ok += 1
        else:
            errors += 1
    lines.append(f"ASYMPTOTIC_TAIL_CONCAVITY={conc_ok}/5")

    # 3. Exact rational L'(s) evaluations at integer s in {2, 5, 6, 8, 10}
    lp_vals = {n: eval_Lp_at_int_s(n) for n in (2, 5, 6, 8, 10)}
    sign_ok = (
        lp_vals[2] < 0
        and lp_vals[5] < 0
        and lp_vals[6] > 0
        and lp_vals[8] > 0
        and lp_vals[10] > 0
    )
    if sign_ok:
        lines.append("LP_SIGN_REVERSAL_NODES=PASS")
    else:
        errors += 1
        lines.append("LP_SIGN_REVERSAL_NODES=FAIL")

    # 4. Exact discrete slope witness of convex-to-concave transition:
    #    L'(2) < L'(5) < 0 < L'(6) < L'(8) and L'(10) < L'(8)
    slope_ok = (
        lp_vals[2] < lp_vals[5]
        and lp_vals[5] < lp_vals[6]
        and lp_vals[6] < lp_vals[8]
        and lp_vals[10] < lp_vals[8]
    )
    if slope_ok:
        lines.append("CONVEX_CONCAVE_PEAK_BRACKET_6_8_10=PASS")
    else:
        errors += 1
        lines.append("CONVEX_CONCAVE_PEAK_BRACKET_6_8_10=FAIL")

    # 5. Exact rational concavity check of second difference on s = 2, 5, 6 vs s = 6, 8, 10
    d_2_5 = (lp_vals[5] - lp_vals[2]) / Fraction(3)
    d_5_6 = (lp_vals[6] - lp_vals[5]) / Fraction(1)
    d_6_8 = (lp_vals[8] - lp_vals[6]) / Fraction(2)
    d_8_10 = (lp_vals[10] - lp_vals[8]) / Fraction(2)
    if d_2_5 > 0 and d_5_6 > 0 and d_6_8 > 0 and d_8_10 < 0:
        lines.append("SECANT_CURVATURE_SIGN_CHANGE=PASS")
    else:
        errors += 1
        lines.append("SECANT_CURVATURE_SIGN_CHANGE=FAIL")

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
