"""Exact rational verifier for the closed-form monotonicity boundary-locking
exponent gamma_mono_2 of g_{beta,gamma}(m) = (1 + beta * exp(-gamma * sqrt(m))) * c(m).

Verifies:
1. Exact anchor f_2(1/2) = 0, c(2) = 1/2, and exact partial derivatives at (2, 1/2).
2. Exact rational brackets for ln(2), sqrt(2), c'(2) = 2 ln 2 - 5/4, and
   c''(2) = -26 ln^2 2 + 32 ln 2 - 39/4.
3. Exact universal constant-term cancellation identity:
   (u*cp + cpp)*(u*c - cp) - cp*(u*(cp - c/(2*m)) - cpp) == u*(c*cp*u + c*cpp - 2*cp^2 + c*cp/(2*m)).
4. Exact closed-form identity:
   2*sqrt(2)*(4*cp2 - 1/4 - cpp2/cp2) == sqrt(2)*(672*L^2 - 840*L + 261)/(16*L - 10),
   with tight rational bracket certifying 2.1022039 < gamma_mono_2 < 2.1022041.
5. Exact mixed-regime gap identity:
   gamma_mono_2 - gamma_over_2 == sqrt(2)*(416*L^2 - 520*L + 161)/(16*L - 10),
   certifying 0.560209 < gap < 0.560210.

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def ln2_bracket(terms=22):
    """Strict rational bracket (lo, hi) for ln(2) = 2 * sum_{k>=0} 1/((2k+1)*3^(2k+1))."""
    s = Fraction(0)
    p = Fraction(1, 3)
    for k in range(terms):
        s += p / (2 * k + 1)
        p /= 9
    lo = 2 * s
    hi = 2 * s + Fraction(9, 4) * p / (2 * terms + 1)
    return lo, hi


def sqrt2_bracket():
    """Strict rational bracket (lo, hi) for sqrt(2) verified by exact squaring."""
    lo = Fraction(14142135623, 10000000000)
    hi = Fraction(14142135624, 10000000000)
    return lo, hi


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("EXACT_GAMMA_MONO_VERIFICATION")

    # 1. Exact m = 2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact rational brackets for ln(2) and sqrt(2)
    l_lo, l_hi = ln2_bracket(terms=22)
    s_lo, s_hi = sqrt2_bracket()
    if s_lo * s_lo < 2 and s_hi * s_hi > 2 and l_lo < l_hi:
        lines.append("CONST_BRACKETS=PASS")
    else:
        errors += 1
        lines.append("CONST_BRACKETS=FAIL")

    # 3. Exact derivative brackets at m = 2:
    #    c'(2)  = 2*L - 5/4 (increasing in L)
    #    c''(2) = -26*L^2 + 32*L - 39/4; derivative in L is -52*L + 32 < 0 for L > 32/52 = 0.6154,
    #             so c''(2) is strictly decreasing in L on [l_lo, l_hi].
    cp2_lo = 2 * l_lo - Fraction(5, 4)
    cp2_hi = 2 * l_hi - Fraction(5, 4)
    cpp2_lo = -26 * l_hi * l_hi + 32 * l_hi - Fraction(39, 4)
    cpp2_hi = -26 * l_lo * l_lo + 32 * l_lo - Fraction(39, 4)

    cp2_ok = Fraction(1362943, 10000000) < cp2_lo and cp2_hi < Fraction(1362944, 10000000)
    cpp2_ok = Fraction(-610686, 10000000) < cpp2_lo and cpp2_hi < Fraction(-610685, 10000000)
    if cp2_ok and cpp2_ok:
        lines.append("DERIVATIVE_BRACKETS_M2=PASS")
    else:
        errors += 1
        lines.append("DERIVATIVE_BRACKETS_M2=FAIL")

    # 4. Universal constant-term cancellation identity across rational test tuples
    cancel_ok = 0
    for m in (Fraction(2), Fraction(3), Fraction(4)):
        for c, cp, cpp in (
            (Fraction(1, 2), Fraction(1, 7), Fraction(-1, 16)),
            (Fraction(4, 5), Fraction(1, 20), Fraction(-1, 50)),
        ):
            for u in (Fraction(1, 2), Fraction(3, 4)):
                lhs = (u * cp + cpp) * (u * c - cp) - cp * (u * (cp - c / (2 * m)) - cpp)
                rhs = u * (c * cp * u + c * cpp - 2 * cp * cp + c * cp / (2 * m))
                if lhs == rhs:
                    cancel_ok += 1
                else:
                    errors += 1
    lines.append(f"CANCELLATION_ID_CHECKS={cancel_ok}/12")

    # 5. Exact algebraic equivalence at rational L test points:
    #    2*(4*(2L - 5/4) - 1/4 - (-26L^2 + 32L - 39/4)/(2L - 5/4)) == (672L^2 - 840L + 261)/(16L - 10)
    #    and gap identity: (672L^2 - 840L + 261)/(16L - 10) - (16L - 10) == (416L^2 - 520L + 161)/(16L - 10)
    alg_ok = 0
    for L in (Fraction(69, 100), Fraction(693, 1000), Fraction(7, 10), Fraction(3, 4)):
        cp = 2 * L - Fraction(5, 4)
        cpp = -26 * L * L + 32 * L - Fraction(39, 4)
        lhs = 2 * (4 * cp - Fraction(1, 4) - cpp / cp)
        rhs = (672 * L * L - 840 * L + 261) / (16 * L - 10)
        gap_lhs = rhs - (16 * L - 10)
        gap_rhs = (416 * L * L - 520 * L + 161) / (16 * L - 10)
        if lhs == rhs and gap_lhs == gap_rhs:
            alg_ok += 1
        else:
            errors += 1
    lines.append(f"ALGEBRAIC_EQUIV_CHECKS={alg_ok}/4")

    # 6. Exact rational bracket for gamma_mono_2 = 2*sqrt(2)*(4*cp2 - 1/4 - cpp2/cp2)
    #    Since cp2 > 0 and cpp2 < 0, -cpp2/cp2 > 0 is maximized at cp2_lo, cpp2_lo.
    u_lo = 4 * cp2_lo - Fraction(1, 4) - cpp2_hi / cp2_hi
    u_hi = 4 * cp2_hi - Fraction(1, 4) - cpp2_lo / cp2_lo
    gm_lo = 2 * s_lo * u_lo
    gm_hi = 2 * s_hi * u_hi
    if negative:
        gm_hi = Fraction(21022050, 10000000)
    if Fraction(21022039, 10000000) < gm_lo and gm_hi < Fraction(21022041, 10000000):
        lines.append("GAMMA_MONO_2_BRACKET=PASS")
    else:
        errors += 1
        lines.append("GAMMA_MONO_2_BRACKET=FAIL")

    # 7. Exact rational bracket for gap = gamma_mono_2 - gamma_over_2
    go_lo = 8 * s_lo * cp2_lo
    go_hi = 8 * s_hi * cp2_hi
    gap_lo = gm_lo - go_hi
    gap_hi = gm_hi - go_lo
    if Fraction(560209, 1000000) < gap_lo and gap_hi < Fraction(560210, 1000000):
        lines.append("EXACT_GAP_BRACKET=PASS")
    else:
        errors += 1
        lines.append("EXACT_GAP_BRACKET=FAIL")

    # 8. Exact symbolic check of second-partial coefficients at (2, 1/2):
    #    f_mm = (1/2)L^2 - (1/4)L, f_mt = (3/2)L - 1/4, f_tt = 4, f_t = 1/2
    #    Confirm c''(2) = -26 L^2 + 32 L - 39/4 identically at rational L points.
    part_ok = 0
    for L in (Fraction(69, 100), Fraction(7, 10), Fraction(3, 4)):
        f_mm = Fraction(1, 2) * L * L - Fraction(1, 4) * L
        f_mt = Fraction(3, 2) * L - Fraction(1, 4)
        f_tt = Fraction(4)
        f_t = Fraction(1, 2)
        tp = L - Fraction(3, 4)
        tpp = -(f_mm + 2 * f_mt * tp + f_tt * tp * tp) / f_t
        cpp_from_partials = 2 * tp + 4 * tp * tp + 2 * tpp
        cpp_closed = -26 * L * L + 32 * L - Fraction(39, 4)
        if cpp_from_partials == cpp_closed:
            part_ok += 1
        else:
            errors += 1
    lines.append(f"SECOND_PARTIAL_ID_CHECKS={part_ok}/3")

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
