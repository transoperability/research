"""Exact rational verifier for the threshold dichotomy alpha* = 0 of the
shifted scaled peak variance family d_alpha(m) = (m + alpha) * (theta_m*)^2.

Uses only Python standard library modules (fractions.Fraction and sys),
zero floating-point arithmetic, and zero assert statements.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    """Exact critical polynomial f_m(theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1."""
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_bracket(m, width=Fraction(1, 20000)):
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
    lines.append("SHIFT_THRESHOLD_DICHOTOMY_VERIFICATION")

    # 1. Exact m=2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact algebraic identity for critical alpha:
    #    m^2 * ((1 + alpha/m)*cp - (alpha/m^2)*c) == m^2*cp - alpha*(c - m*cp)
    id_ok = 0
    for m in (2, 3, 5, 10):
        for c, cp in ((Fraction(1, 2), Fraction(1, 8)), (Fraction(4, 5), Fraction(1, 25))):
            for alpha in (Fraction(-1, 2), Fraction(0), Fraction(1, 10), Fraction(1)):
                lhs = m * m * ((1 + alpha / m) * cp - (alpha / (m * m)) * c)
                rhs = m * m * cp - alpha * (c - m * cp)
                if lhs == rhs:
                    id_ok += 1
                else:
                    errors += 1
    lines.append(f"CRITICAL_SHIFT_ID_CHECKS={id_ok}/32")

    # 3. Exact rational brackets for chain & witnesses
    needed_ms = (2, 3, 4, 5, 7, 9, 15, 17, 25, 29, 31, 35, 51, 55, 65, 69, 90, 110, 170)
    brackets = {}
    for m in needed_ms:
        if m == 2:
            brackets[2] = (Fraction(1, 2), Fraction(1, 2))
        else:
            w = Fraction(1, 20000) if m <= 55 else Fraction(1, 200000)
            a, b = bisect_bracket(m, w)
            if not (f_m(m, a) < 0 and f_m(m, b) > 0 and m * b * b < 1):
                errors += 1
            brackets[m] = (a, b)

    # 4. Strict monotonicity chain for alpha = 0 and alpha = -1/2
    chain_ms = (2, 3, 4, 5, 7, 9, 15, 17, 25, 35, 51)
    mono_ok = 0
    for alpha in (Fraction(0), Fraction(-1, 2)):
        for i in range(len(chain_ms) - 1):
            m1, m2 = chain_ms[i], chain_ms[i + 1]
            d1_hi = (m1 + alpha) * brackets[m1][1] * brackets[m1][1]
            d2_lo = (m2 + alpha) * brackets[m2][0] * brackets[m2][0]
            if negative and alpha == 0 and m1 == 3 and m2 == 4:
                d2_lo = d1_hi - Fraction(1, 1000)
            if d1_hi < d2_lo:
                mono_ok += 1
            else:
                errors += 1
    lines.append(f"NONPOSITIVE_SHIFT_CHAIN_CHECKS={mono_ok}/20")

    # 5. Exact non-monotonicity witnesses for alpha in {1, 1/2, 1/10}
    #    Each witness proves d_alpha(m_below) < 1 < d_alpha(m_above) AND d_alpha(m_peak) > d_alpha(m_tail).
    witnesses = [
        ("SHIFT_1", Fraction(1), 15, 17, 35, 51),
        ("SHIFT_HALF", Fraction(1, 2), 29, 31, 55, 90),
        ("SHIFT_TENTH", Fraction(1, 10), 65, 69, 110, 170),
    ]
    wit_ok = 0
    for name, alpha, m_lo, m_hi, m_pk, m_tl in witnesses:
        v_lo_hi = (m_lo + alpha) * brackets[m_lo][1] * brackets[m_lo][1]
        v_hi_lo = (m_hi + alpha) * brackets[m_hi][0] * brackets[m_hi][0]
        v_pk_lo = (m_pk + alpha) * brackets[m_pk][0] * brackets[m_pk][0]
        v_tl_hi = (m_tl + alpha) * brackets[m_tl][1] * brackets[m_tl][1]
        if v_lo_hi < 1 and v_hi_lo > 1 and v_pk_lo > v_tl_hi:
            wit_ok += 1
            lines.append(f"{name}_WITNESS=PASS")
        else:
            errors += 1
            lines.append(f"{name}_WITNESS=FAIL")
    lines.append(f"POSITIVE_SHIFT_WITNESSES={wit_ok}/3")

    # 6. Exact asymptotic dominance margin check at u = sqrt(m):
    #    alpha/m > (1 + alpha/m)*(1 + u)/exp_lb(u) using exact degree-6 Taylor lower bound.
    dom_ok = 0
    for name, alpha, u_int in (("DOM_A1", Fraction(1), 10), ("DOM_AHALF", Fraction(1, 2), 11)):
        m_val = Fraction(u_int * u_int)
        u = Fraction(u_int)
        exp_lb = 1 + u + u**2 / 2 + u**3 / 6 + u**4 / 24 + u**5 / 120 + u**6 / 720
        lhs = alpha / m_val
        rhs = (1 + alpha / m_val) * (1 + u) / exp_lb
        if lhs > rhs:
            dom_ok += 1
        else:
            errors += 1
    lines.append(f"ASYMPTOTIC_DOMINANCE_CHECKS={dom_ok}/2")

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
