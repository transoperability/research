"""Rational verifier for the convex-concave criterion of
L(s) = ln gamma_over(s^2) (s = sqrt(m_0)) and its numerical profile.

What this script checks (using only fractions.Fraction and sys; zero floats,
zero assert statements):
0. Exact symbolic m=2 left-endpoint identity in Q[ln 2]: verifies
   theta_*'(2), c'(2), theta_*''(2), c''(2) from f(m, theta) = 0, and proves
   c'(2) > 0, c''(2) < 0, and c'(2) + 4 c''(2) < 0 (hence L'(sqrt(2)) < 0)
   using the rational enclosure 6931/10000 < ln 2 < 6932/10000 and the
   quadratic vertex x = 5/8 < 6931/10000.
1. Exact algebraic term-by-term derivative mapping k * c_k from
   L'(s) = sum_{k>=2} (-c_k) s^{-k} to L''(s) = sum_{k>=2} k*c_k s^{-(k+1)}
   for k = 2, 3, 4, 5.
2. Exact rational negativity and 6-decimal values of the four-term truncated
   expansion L''_asym(s) at s in {10, 15, 20, 30, 50}.
3. Rational sign checks of L'(s) at integer nodes s in {2, 5, 6, 8, 10} with
   verified bisection brackets f_m(m, a) < 0 < f_m(m, b), bisection width
   10^{-12}, and 20-term atanh logarithm series whose exact tail bound is
   < 7e-26 at every node (smallest node margin |L'(6)| > 0.0014).
4. Exact ordering L'(2) < L'(5) < L'(6) < L'(8) and L'(10) < L'(8).
5. Discrete secant divided differences d_{2,5} > 0, d_{5,6} > 0, d_{6,8} > 0,
   and d_{8,10} < 0. By the Mean Value Theorem (assuming accurate node values),
   this witnesses the existence of both convex (L'' > 0) and concave (L'' < 0)
   points; it does NOT prove uniqueness of the sign change.

What this script does NOT certify:
- Theorem 1(ii) (a single sign change of L'' on [sqrt(2), inf)),
- global uniqueness of s_cross or s_min or global unimodality of gamma_over,
- interval certification of the 60-digit table values, or
- the remainder term O(s^{-7}) of the asymptotic expansion.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_theta(m, width=Fraction(1, 10**12)):
    a = Fraction(1, 1000)
    b = Fraction(999, 1000)
    fa = f_m(m, a)
    fb = f_m(m, b)
    if not (fa < 0 and fb > 0):
        return None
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


def ln1mt_tail_bound(t, terms=20):
    y = t / (2 - t)
    exp = 2 * terms + 1
    return 2 * (y ** exp) / (exp * (1 - y * y))


def _poly_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i, x in enumerate(a):
        res[i] += x
    for i, y in enumerate(b):
        res[i] += y
    return res


def _poly_mul(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def _poly_scale(c, a):
    return [c * x for x in a]


def _poly_eval(p, x):
    acc = Fraction(0)
    px = Fraction(1)
    for c in p:
        acc += c * px
        px *= x
    return acc


def check_m2_exact_anchor():
    # Exact symbolic derivation at m = 2, theta = 1/2 in Q[L], L = ln 2.
    m = 2
    t = Fraction(1, 2)
    neg_l = [Fraction(0), Fraction(-1)]
    fm = _poly_add([t * t], _poly_scale(Fraction(1, 4), _poly_add(_poly_scale(1 + m * t, neg_l), [t])))
    ft = Fraction(2 * m) * t - Fraction(m * (m + 1)) * t * Fraction(1, 2)
    fmm = _poly_scale(
        Fraction(1, 4),
        _poly_add(_poly_scale(1 + m * t, _poly_mul(neg_l, neg_l)), _poly_scale(2 * t, neg_l)),
    )
    fmt = _poly_add(
        [2 * t],
        _poly_scale(
            -t * Fraction(1, 2),
            _poly_add([Fraction(2 * m + 1)], _poly_scale(Fraction(m * (m + 1)), neg_l)),
        ),
    )
    ftt = Fraction(2 * m) - Fraction(m * (m + 1)) * (Fraction(1, 2) - Fraction(m - 1) * t)
    tp = _poly_scale(-Fraction(1) / ft, fm)
    cp = _poly_add([t * t], _poly_scale(Fraction(2 * m) * t, tp))
    num_tpp = _poly_add(_poly_add(fmm, _poly_scale(2, _poly_mul(fmt, tp))), _poly_scale(ftt, _poly_mul(tp, tp)))
    tpp = _poly_scale(-Fraction(1) / ft, num_tpp)
    cpp = _poly_add(
        _poly_add(_poly_scale(4 * t, tp), _poly_scale(Fraction(2 * m), _poly_mul(tp, tp))),
        _poly_scale(Fraction(2 * m) * t, tpp),
    )
    comb = _poly_add(cp, _poly_scale(4, cpp))

    expected_tp = [Fraction(-3, 4), Fraction(1)]
    expected_cp = [Fraction(-5, 4), Fraction(2)]
    expected_tpp = [Fraction(-21, 4), Fraction(18), Fraction(-15)]
    expected_cpp = [Fraction(-39, 4), Fraction(32), Fraction(-26)]
    expected_comb = [Fraction(-161, 4), Fraction(130), Fraction(-104)]

    coeffs_ok = (
        tp == expected_tp
        and cp == expected_cp
        and tpp == expected_tpp
        and cpp == expected_cpp
        and comb == expected_comb
    )
    # Rational bound 0.6931 < ln 2 < 0.6932; vertex of cpp is 8/13 < 0.6931,
    # vertex of comb = cp + 4*cpp is 5/8 < 0.6931, both downward-opening.
    l_lo = Fraction(6931, 10000)
    signs_ok = (
        _poly_eval(cp, l_lo) > 0
        and Fraction(8, 13) < l_lo
        and _poly_eval(cpp, l_lo) < 0
        and Fraction(5, 8) < l_lo
        and _poly_eval(comb, l_lo) < 0
    )
    return coeffs_ok and signs_ok


def eval_lp_at_int_s(n, terms=20):
    m = n * n
    s = Fraction(n)
    t = bisect_theta(m, width=Fraction(1, 10**12))
    if t is None:
        return None, None
    c = m * t * t
    one_m_c = 1 - c
    ln1mt = ln1mt_series(t, terms=terms)
    tail_bound = ln1mt_tail_bound(t, terms=terms)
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
    lp = Fraction(1, n) + 2 * s * (cpp / cp - cp / c + cp / one_m_c)
    return lp, tail_bound


def run_verification(negative=False, negative_sign=False):
    errors = 0
    lines = []
    lines.append("UNIMODALITY_CONVEXITY_VERIFICATION")

    # 0. Exact m=2 left-endpoint anchor in Q[ln 2]
    if check_m2_exact_anchor():
        lines.append("M2_EXACT_ANCHOR=PASS")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 1. Exact asymptotic derivative coefficients: c_k -> k * c_k for L''(s)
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
        computed = k * ck
        if negative and k == 3:
            computed += Fraction(1, 10)
        if (k + 1 == kd) and (computed == ed):
            d2_ok += 1
        else:
            errors += 1
    lines.append(f"ASYMPTOTIC_DERIVATIVE_COEFFS={d2_ok}/4")

    # 2. Exact asymptotic concavity and 6-decimal table values on s in {10, 15, 20, 30, 50}
    expected_scaled_6 = {
        10: Fraction(-2058111, 1000000),
        15: Fraction(-2000922, 1000000),
        20: Fraction(-1987264, 1000000),
        30: Fraction(-1982893, 1000000),
        50: Fraction(-1985745, 1000000),
    }
    conc_ok = 0
    for s_int in (10, 15, 20, 30, 50):
        s = Fraction(s_int)
        lpp_asym = sum(ed / (s ** kd) for kd, ed in expected_d2)
        scaled = lpp_asym * (s ** 3)
        if lpp_asym < 0 and abs(scaled - expected_scaled_6[s_int]) <= Fraction(5, 10**7):
            conc_ok += 1
        else:
            errors += 1
    lines.append(f"ASYMPTOTIC_TAIL_CONCAVITY={conc_ok}/5")

    # 3. Rational L'(s) evaluations at integer s in {2, 5, 6, 8, 10} with bounds
    lp_vals = {}
    max_tail = Fraction(0)
    bracket_ok = True
    for n in (2, 5, 6, 8, 10):
        lp, tail = eval_lp_at_int_s(n, terms=20)
        if lp is None:
            bracket_ok = False
            break
        lp_vals[n] = lp
        if tail > max_tail:
            max_tail = tail

    if negative_sign and 6 in lp_vals:
        lp_vals[6] = -lp_vals[6]

    bounds_ok = bracket_ok and (max_tail < Fraction(7, 10**26)) and (abs(lp_vals[6]) > Fraction(14, 10000))
    if bounds_ok:
        lines.append("NODE_ERROR_BOUNDS=PASS")
    else:
        errors += 1
        lines.append("NODE_ERROR_BOUNDS=FAIL")

    sign_ok = bracket_ok and (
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

    # 4. Discrete slope ordering: L'(2) < L'(5) < L'(6) < L'(8) and L'(10) < L'(8)
    slope_ok = bracket_ok and (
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

    # 5. Discrete secant divided differences (MVT existence witness, NOT uniqueness)
    if bracket_ok:
        d_2_5 = (lp_vals[5] - lp_vals[2]) / Fraction(3)
        d_5_6 = (lp_vals[6] - lp_vals[5]) / Fraction(1)
        d_6_8 = (lp_vals[8] - lp_vals[6]) / Fraction(2)
        d_8_10 = (lp_vals[10] - lp_vals[8]) / Fraction(2)
        secant_ok = d_2_5 > 0 and d_5_6 > 0 and d_6_8 > 0 and d_8_10 < 0
    else:
        secant_ok = False
    if secant_ok:
        lines.append("SECANT_CURVATURE_SIGN_CHANGE=PASS")
    else:
        errors += 1
        lines.append("SECANT_CURVATURE_SIGN_CHANGE=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines)


def main():
    args = sys.argv[1:]
    allowed = {"--negative", "--negative-sign"}
    unknown = [a for a in args if a not in allowed]
    if unknown:
        sys.stderr.write(f"Unknown argument(s): {' '.join(unknown)}\n")
        sys.exit(2)
    neg = "--negative" in args
    neg_sign = "--negative-sign" in args
    errors, out = run_verification(negative=neg, negative_sign=neg_sign)
    print(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
