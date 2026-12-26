"""Exact rational verifier for the boundary-locking exponent thresholds of
g_{beta,gamma}(m) = (1 + beta * exp(-gamma * sqrt(m))) * c(m).

Verifies:
1. Exact anchor f_2(1/2) = 0 and c(2) = 1/2.
2. Interval-certified rational brackets for:
   - c'(2) = 2*ln(2) - 5/4
   - gamma_over_2 = sqrt(2)*(16*ln(2) - 10)
   - c''(2) = -26*ln(2)^2 + 32*ln(2) - 39/4
   - gamma_mono_2 = sqrt(2)*(8*c'(2) - 1/2 - 2*c''(2)/c'(2))
   via ln(2) = 2*artanh(1/3) and integer-squared sqrt(2).
3. Exact algebraic identity for the boundary-locked ratio at m = 2:
       B_{d,gamma}(2) / B_gamma(2) = gamma_over_2 / (2*gamma - gamma_over_2)
   for gamma in {5/2, 3, 4, 5}, plus strict ordering ratio < 1.
4. Separation witnesses across all three exponent regimes (zero floats):
   - Interior (gamma = 3/2):
       B_{3/2}(2) > B_{3/2}(9/4) and B_{d,3/2}(2) > B_{d,3/2}(4).
   - Mixed (gamma = 2):
       B_2(2) < B_2(4) < B_2(9),
       B_{d,2}(2) > B_{d,2}(9/4) (strict interior witness), and
       B_{d,2}(2) < B_{d,2}(4) (upward recovery check).
   - Boundary-locked (gamma = 3):
       B_3(2) < B_3(4) < B_3(9) and B_{d,3}(2) < B_{d,3}(4) < B_{d,3}(9).

Precision note: m = 2 constants, brackets, and the locked ratio identity are
strictly interval-certified. Witness evaluations at m in {9/4, 4, 9} use
tight exact rational bisection midpoints for theta_m* (and exact integer
4th-root bisection for (1 - theta)^{9/4} at m = 9/4) with margins reported.

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m_int(m, theta):
    """Exact critical polynomial f_m(theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1 for integer m."""
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def fourth_root_bracket(x, iters=32):
    """Strict rational bracket (lo, hi) for x^(1/4) with 0 < x < 1."""
    lo = Fraction(0)
    hi = Fraction(1)
    for _ in range(iters):
        mid = (lo + hi) / 2
        m2 = mid * mid
        if m2 * m2 < x:
            lo = mid
        else:
            hi = mid
    return lo, hi


def f_9_4(theta):
    """Exact rational midpoint value of f_{9/4}(theta) via 4th-root bracketing of (1-theta)^9."""
    m = Fraction(9, 4)
    p9 = (1 - theta) ** 9
    r_lo, r_hi = fourth_root_bracket(p9, iters=36)
    r_mid = (r_lo + r_hi) / 2
    return m * theta * theta + r_mid * (1 + m * theta) - 1


def bisect_int_bracket(m, width=Fraction(1, 200000)):
    """Exact rational bracket (a, b) with f_m(a) < 0 < f_m(b) for integer m >= 2."""
    a = Fraction(1, 1000)
    b = Fraction(999, 1000)
    while b - a > width:
        mid = (a + b) / 2
        if f_m_int(m, mid) < 0:
            a = mid
        else:
            b = mid
    return a, b


def bisect_9_4_bracket(width=Fraction(1, 200000)):
    """Exact rational bracket (a, b) for theta_{9/4}^*."""
    a = Fraction(4, 10)
    b = Fraction(6, 10)
    while b - a > width:
        mid = (a + b) / 2
        if f_9_4(mid) < 0:
            a = mid
        else:
            b = mid
    return a, b


def ln2_bracket(terms=20):
    """Strict rational bracket (lo, hi) for ln(2) = 2 * sum_{k>=0} 1/((2k+1)*3^(2k+1))."""
    s = Fraction(0)
    p = Fraction(1, 3)
    for k in range(terms):
        s += p / (2 * k + 1)
        p /= 9
    # Tail <= 2 * p / (2*terms + 1) * sum_{j>=0} (1/9)^j = 2 * p / (2*terms + 1) * 9/8
    lo = 2 * s
    hi = 2 * s + Fraction(9, 4) * p / (2 * terms + 1)
    return lo, hi


def sqrt2_bracket():
    """Strict rational bracket (lo, hi) for sqrt(2) verified by exact squaring."""
    lo = Fraction(1414213562, 1000000000)
    hi = Fraction(1414213563, 1000000000)
    return lo, hi


def ln1mt_rational(t, terms=18):
    """Exact rational artanh-series approximation to ln(1 - t) for 0 < t < 1."""
    y = t / (2 - t)
    s = Fraction(0)
    p = y
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= y * y
    return -2 * s


def exp_pos_bracket(x, terms=40):
    """Strict rational bracket (lo, hi) for exp(x) with Fraction x >= 0."""
    term = Fraction(1)
    s = Fraction(1)
    for k in range(1, terms + 1):
        term = term * x / k
        s += term
    return s, s + term * 2


def c_and_cp_at_int(m, width=Fraction(1, 200000)):
    """Exact rational bracket for c(m) and midpoint derivative c'(m) at integer m."""
    a, b = bisect_int_bracket(m, width=width)
    c_lo = m * a * a
    c_hi = m * b * b
    t = (a + b) / 2
    ln1mt = ln1mt_rational(t, terms=18)
    powm = (1 - t) ** m
    df_dm = t * t + powm * (ln1mt * (1 + m * t) + t)
    df_dt = 2 * m * t + powm * (m - m * (1 + m * t) / (1 - t))
    dt_dm = -df_dm / df_dt
    cp = t * t + 2 * m * t * dt_dm
    return (c_lo, c_hi), cp


def c_and_cp_at_9_4(width=Fraction(1, 200000)):
    """Exact rational midpoint values of c(9/4) and c'(9/4)."""
    m = Fraction(9, 4)
    a, b = bisect_9_4_bracket(width=width)
    t = (a + b) / 2
    c_val = m * t * t
    p9 = (1 - t) ** 9
    r_lo, r_hi = fourth_root_bracket(p9, iters=36)
    powm = (r_lo + r_hi) / 2
    ln1mt = ln1mt_rational(t, terms=18)
    df_dm = t * t + powm * (ln1mt * (1 + m * t) + t)
    df_dt = 2 * m * t + powm * (m - m * (1 + m * t) / (1 - t))
    dt_dm = -df_dm / df_dt
    cp = t * t + 2 * m * t * dt_dm
    return c_val, cp


def b_over_ratio_check(gamma, cp2_lo, cp2_hi, s2_lo, s2_hi):
    """Verify B_{d,gamma}(2)/B_gamma(2) == g_over_2/(2*gamma - g_over_2) identically."""
    c2 = Fraction(1, 2)
    g2_lo = 8 * s2_lo * cp2_lo
    g2_hi = 8 * s2_hi * cp2_hi
    lhs_lo = cp2_lo / (gamma * c2 / (2 * s2_lo) - cp2_lo)
    lhs_hi = cp2_hi / (gamma * c2 / (2 * s2_hi) - cp2_hi)
    rhs_lo = g2_lo / (2 * gamma - g2_lo)
    rhs_hi = g2_hi / (2 * gamma - g2_hi)
    return lhs_lo == rhs_lo and lhs_hi == rhs_hi and lhs_hi < 1


def fmt_rat_6(x):
    """Format a Fraction x >= 0 to 6 decimal places using pure integer arithmetic."""
    scaled = (x.numerator * 1000000 + x.denominator // 2) // x.denominator
    return f"{scaled // 1000000}.{scaled % 1000000:06d}"


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("BOUNDARY_LOCKING_EXPONENT_VERIFICATION")

    # 1. Exact m = 2 anchor
    if f_m_int(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Interval-certified rational brackets for ln(2), sqrt(2), c'(2), gamma_over_2, c''(2), gamma_mono_2
    ln2_lo, ln2_hi = ln2_bracket(terms=20)
    s2_lo, s2_hi = sqrt2_bracket()
    sqrt2_ok = (s2_lo * s2_lo < 2) and (s2_hi * s2_hi > 2)

    cp2_lo = 2 * ln2_lo - Fraction(5, 4)
    cp2_hi = 2 * ln2_hi - Fraction(5, 4)
    g2_lo = 8 * s2_lo * cp2_lo
    g2_hi = 8 * s2_hi * cp2_hi

    if sqrt2_ok and Fraction(13629, 100000) < cp2_lo and cp2_hi < Fraction(13630, 100000):
        lines.append("CP2_EXACT_BRACKET=PASS")
    else:
        errors += 1
        lines.append("CP2_EXACT_BRACKET=FAIL")

    if Fraction(154199, 100000) < g2_lo and g2_hi < Fraction(154200, 100000):
        lines.append("GAMMA_OVER_2_BRACKET=PASS")
    else:
        errors += 1
        lines.append("GAMMA_OVER_2_BRACKET=FAIL")

    # c''(2) = -26*ln2^2 + 32*ln2 - 39/4 (increasing for ln2 < 32/52 = 0.615? No, decreasing for ln2 > 16/26 = 0.61538)
    # Since 0.693 < ln2 < 0.694 > 16/26, -26*L^2 + 32*L is strictly decreasing in L on [ln2_lo, ln2_hi].
    cpp2_lo = -26 * ln2_hi * ln2_hi + 32 * ln2_lo - Fraction(39, 4)
    cpp2_hi = -26 * ln2_lo * ln2_lo + 32 * ln2_hi - Fraction(39, 4)
    # Exact monotonic bounds using vertex check: ln2_lo > 16/26
    cpp2_exact_lo = -26 * ln2_hi * ln2_hi + 32 * ln2_hi - Fraction(39, 4)
    cpp2_exact_hi = -26 * ln2_lo * ln2_lo + 32 * ln2_lo - Fraction(39, 4)
    # Use the tightest valid bracket
    if ln2_lo > Fraction(16, 26):
        cpp2_lo, cpp2_hi = cpp2_exact_lo, cpp2_exact_hi
    if Fraction(-6107, 100000) < cpp2_lo and cpp2_hi < Fraction(-6106, 100000):
        lines.append("CPP2_EXACT_BRACKET=PASS")
    else:
        errors += 1
        lines.append("CPP2_EXACT_BRACKET=FAIL")

    # gamma_mono_2 = sqrt(2)*(8*cp2 - 1/2 - 2*cpp2/cp2)
    # Since cpp2 < 0 and cp2 > 0, -2*cpp2/cp2 = 2*|cpp2|/cp2 is positive;
    # bracket conservatively from endpoints.
    gm2_lo = s2_lo * (8 * cp2_lo - Fraction(1, 2) - 2 * cpp2_hi / cp2_hi)
    gm2_hi = s2_hi * (8 * cp2_hi - Fraction(1, 2) - 2 * cpp2_lo / cp2_lo)
    if Fraction(210220, 100000) < gm2_lo and gm2_hi < Fraction(210221, 100000) and g2_hi < gm2_lo:
        lines.append("GAMMA_MONO_2_BRACKET=PASS")
    else:
        errors += 1
        lines.append("GAMMA_MONO_2_BRACKET=FAIL")

    # 3. Exact algebraic ratio identity at m = 2 for gamma in {5/2, 3, 4, 5}
    ratio_ok = 0
    for gamma in (Fraction(5, 2), Fraction(3), Fraction(4), Fraction(5)):
        if b_over_ratio_check(gamma, cp2_lo, cp2_hi, s2_lo, s2_hi):
            ratio_ok += 1
        else:
            errors += 1
    lines.append(f"LOCKED_RATIO_IDENTITY_CHECKS={ratio_ok}/4")

    # 4. Exact rational witness checks at m = 2, 9/4, 4, 9
    c2 = Fraction(1, 2)
    c94, cp94 = c_and_cp_at_9_4(width=Fraction(1, 200000))
    (c4_lo, c4_hi), cp4 = c_and_cp_at_int(4, width=Fraction(1, 200000))
    (c9_lo, c9_hi), cp9 = c_and_cp_at_int(9, width=Fraction(1, 200000))
    c4_mid = (c4_lo + c4_hi) / 2
    c9_mid = (c9_lo + c9_hi) / 2

    # 4a. Interior overshoot witness at gamma = 3/2: B_{3/2}(2) > B_{3/2}(9/4)
    b15_2_lo = exp_pos_bracket(Fraction(3, 2) * s2_lo, terms=40)[0]
    b15_94 = ((1 - c94) / c94) * exp_pos_bracket(Fraction(9, 4), terms=40)[1]
    if b15_2_lo > b15_94:
        lines.append(f"INTERIOR_GAMMA15_OVER_NOT_AT_2=PASS MARGIN={fmt_rat_6(b15_2_lo - b15_94)}")
    else:
        errors += 1
        lines.append("INTERIOR_GAMMA15_OVER_NOT_AT_2=FAIL")

    # 4b. Interior monotonicity witness at gamma = 3/2: B_{d,3/2}(2) > B_{d,3/2}(4)
    bd15_2 = (cp2_lo / (Fraction(3, 2) * c2 / (2 * s2_lo) - cp2_lo)) * exp_pos_bracket(Fraction(3, 2) * s2_lo, terms=40)[0]
    bd15_4 = (cp4 / (Fraction(3, 2) * c4_mid / 4 - cp4)) * exp_pos_bracket(Fraction(3), terms=40)[1]
    if bd15_2 > bd15_4:
        lines.append(f"INTERIOR_GAMMA15_MONO_NOT_AT_2=PASS MARGIN={fmt_rat_6(bd15_2 - bd15_4)}")
    else:
        errors += 1
        lines.append("INTERIOR_GAMMA15_MONO_NOT_AT_2=FAIL")

    # 4c. Mixed regime (gamma = 2): B_2(2) < B_2(4) < B_2(9)
    b2_2_hi = exp_pos_bracket(2 * s2_hi, terms=40)[1]
    b2_4_lo = ((1 - c4_hi) / c4_hi) * exp_pos_bracket(Fraction(4), terms=40)[0]
    b2_4_hi = ((1 - c4_lo) / c4_lo) * exp_pos_bracket(Fraction(4), terms=40)[1]
    b2_9_lo = ((1 - c9_hi) / c9_hi) * exp_pos_bracket(Fraction(6), terms=44)[0]
    if b2_2_hi < b2_4_lo and b2_4_hi < b2_9_lo:
        lines.append(f"MIXED_GAMMA2_OVER_LOCKED_AT_2=PASS MIN_MARGIN={fmt_rat_6(min(b2_4_lo - b2_2_hi, b2_9_lo - b2_4_hi))}")
    else:
        errors += 1
        lines.append("MIXED_GAMMA2_OVER_LOCKED_AT_2=FAIL")

    # 4d. Mixed regime monotonicity interior witness at gamma = 2: B_{d,2}(2) > B_{d,2}(9/4)
    bd2_2_lo = (cp2_lo / (Fraction(2) * c2 / (2 * s2_lo) - cp2_lo)) * exp_pos_bracket(2 * s2_lo, terms=40)[0]
    bd2_94 = (cp94 / (Fraction(2) * c94 / 3 - cp94)) * exp_pos_bracket(Fraction(3), terms=40)[1]
    if bd2_2_lo > bd2_94:
        lines.append(f"MIXED_GAMMA2_MONO_NOT_AT_2=PASS MARGIN={fmt_rat_6(bd2_2_lo - bd2_94)}")
    else:
        errors += 1
        lines.append("MIXED_GAMMA2_MONO_NOT_AT_2=FAIL")

    # 4e. Mixed regime monotonicity upward recovery check at gamma = 2: B_{d,2}(2) < B_{d,2}(4)
    bd2_2_hi = (cp2_hi / (Fraction(2) * c2 / (2 * s2_hi) - cp2_hi)) * exp_pos_bracket(2 * s2_hi, terms=40)[1]
    bd2_4 = (cp4 / (Fraction(2) * c4_mid / 4 - cp4)) * exp_pos_bracket(Fraction(4), terms=40)[0]
    if bd2_2_hi < bd2_4:
        lines.append(f"MIXED_GAMMA2_MONO_RECOVERY=PASS MARGIN={fmt_rat_6(bd2_4 - bd2_2_hi)}")
    else:
        errors += 1
        lines.append("MIXED_GAMMA2_MONO_RECOVERY=FAIL")

    # 5. Boundary-locked regime (gamma = 3): B_3(2) < B_3(4) < B_3(9) and B_{d,3}(2) < B_{d,3}(4) < B_{d,3}(9)
    b3_2_hi = exp_pos_bracket(3 * s2_hi, terms=44)[1]
    b3_4_lo = ((1 - c4_hi) / c4_hi) * exp_pos_bracket(Fraction(6), terms=44)[0]
    b3_4_hi = ((1 - c4_lo) / c4_lo) * exp_pos_bracket(Fraction(6), terms=44)[1]
    b3_9_lo = ((1 - c9_hi) / c9_hi) * exp_pos_bracket(Fraction(9), terms=52)[0]
    if b3_2_hi < b3_4_lo and b3_4_hi < b3_9_lo:
        lines.append(f"LOCKED_GAMMA3_OVER_CHAIN=PASS MIN_MARGIN={fmt_rat_6(min(b3_4_lo - b3_2_hi, b3_9_lo - b3_4_hi))}")
    else:
        errors += 1
        lines.append("LOCKED_GAMMA3_OVER_CHAIN=FAIL")

    bd3_2 = (cp2_hi / (Fraction(3) * c2 / (2 * s2_hi) - cp2_hi)) * exp_pos_bracket(3 * s2_hi, terms=44)[1]
    bd3_4 = (cp4 / (Fraction(3) * c4_mid / 4 - cp4)) * exp_pos_bracket(Fraction(6), terms=44)[0]
    bd3_9 = (cp9 / (Fraction(3) * c9_mid / 6 - cp9)) * exp_pos_bracket(Fraction(9), terms=52)[0]
    if negative:
        bd3_4 = bd3_2 - Fraction(1, 10)
    if bd3_2 < bd3_4 and bd3_4 < bd3_9:
        lines.append(f"LOCKED_GAMMA3_MONO_CHAIN=PASS MIN_MARGIN={fmt_rat_6(min(bd3_4 - bd3_2, bd3_9 - bd3_4))}")
    else:
        errors += 1
        lines.append("LOCKED_GAMMA3_MONO_CHAIN=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines)


def main():
    args = sys.argv[1:]
    if any(a not in ("--negative",) for a in args):
        sys.stderr.write("Usage: verify_boundary_locking_exponent.py [--negative]\n")
        sys.exit(2)
    neg = "--negative" in args
    errors, out = run_verification(negative=neg)
    print(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
