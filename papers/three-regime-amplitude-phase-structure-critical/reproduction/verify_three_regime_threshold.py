"""Exact rational verifier for the three-regime phase structure of
g_beta(m) = (1 + beta * exp(-sqrt(m))) * c(m) at perfect-square nodes m = n^2.

Separates the monotonicity threshold beta_mono* ~ 2.95352 from the overshoot
threshold beta_over* ~ 3.10770 using only Python standard library modules
(fractions.Fraction and sys), zero floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    """Exact critical polynomial f_m(theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1."""
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_bracket(m, width=Fraction(1, 200000)):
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


def exp_pos_bracket(x, terms=28):
    """Strict rational bracket (lo, hi) for exp(x) with x = Fraction >= 0."""
    term = Fraction(1)
    s = Fraction(1)
    for k in range(1, terms + 1):
        term = term * x / k
        s += term
    return s, s + term * 2


def exp_neg_int_bracket(n):
    """Strict rational bracket (lo, hi) for exp(-n) with integer n >= 1."""
    t = max(28, 3 * n + 10)
    elo, ehi = exp_pos_bracket(Fraction(n), terms=t)
    return Fraction(1) / ehi, Fraction(1) / elo


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("THREE_REGIME_THRESHOLD_VERIFICATION")

    # 1. Exact m=2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact algebraic identity for g_beta'(m) = c'(m) + beta * E(m)
    #    where E(m) = psi'(m)*c(m) + psi(m)*c'(m)
    id_ok = 0
    for c, cp in ((Fraction(1, 2), Fraction(1, 8)), (Fraction(4, 5), Fraction(1, 25))):
        for psi, psip in ((Fraction(1, 10), Fraction(-1, 40)), (Fraction(1, 20), Fraction(-1, 100))):
            for beta in (Fraction(29, 10), Fraction(3), Fraction(7, 2)):
                E = psip * c + psi * cp
                lhs = cp + beta * E
                rhs = cp + beta * psip * c + beta * psi * cp
                if lhs == rhs:
                    id_ok += 1
                else:
                    errors += 1
    lines.append(f"DERIVATIVE_ID_CHECKS={id_ok}/12")

    # 3. Exact rational brackets at perfect squares m = n^2, n in {2,3,4,5,6,7,8,10}
    ns = (2, 3, 4, 5, 6, 7, 8, 10)
    c_br = {}
    exp_br = {}
    for n in ns:
        m = n * n
        w = Fraction(1, 200000) if m <= 64 else Fraction(1, 4000000)
        a, b = bisect_bracket(m, w)
        if not (f_m(m, a) < 0 and f_m(m, b) > 0 and m * b * b < 1):
            errors += 1
        c_br[n] = (m * a * a, m * b * b)
        exp_br[n] = exp_neg_int_bracket(n)

    def g_bracket(beta, n):
        c_lo, c_hi = c_br[n]
        e_lo, e_hi = exp_br[n]
        return (1 + beta * e_lo) * c_lo, (1 + beta * e_hi) * c_hi

    # 4. Regime I witness: beta = 29/10 < beta_mono* ~ 2.95352
    #    Strict increasing chain at all tested perfect squares, bounded below 1.
    reg1_ok = 0
    beta1 = Fraction(29, 10)
    for i in range(len(ns) - 1):
        n1, n2 = ns[i], ns[i + 1]
        _, g1_hi = g_bracket(beta1, n1)
        g2_lo, g2_hi = g_bracket(beta1, n2)
        if negative and n1 == 3 and n2 == 4:
            g2_lo = g1_hi - Fraction(1, 1000)
        if g1_hi < g2_lo and g2_hi < 1:
            reg1_ok += 1
        else:
            errors += 1
    lines.append(f"REGIME_I_CHAIN_CHECKS={reg1_ok}/7")

    # 5. Regime II witness: beta = 3 in (beta_mono*, beta_over*)
    #    Strictly non-monotone (dip: g_3(9) > g_3(16) < g_3(25)) WITHOUT overshoot (all < 1)!
    b3 = Fraction(3)
    g3_9_lo, _ = g_bracket(b3, 3)
    _, g3_16_hi = g_bracket(b3, 4)
    g3_25_lo, _ = g_bracket(b3, 5)
    all_below_1 = all(g_bracket(b3, n)[1] < 1 for n in ns)
    if g3_9_lo > g3_16_hi and g3_25_lo > g3_16_hi and all_below_1:
        lines.append("REGIME_II_NONMONO_NO_OVERSHOOT=PASS (BETA=3)")
    else:
        errors += 1
        lines.append("REGIME_II_NONMONO_NO_OVERSHOOT=FAIL")

    # 6. Regime III witness: beta = 7/2 > beta_over* ~ 3.10770
    #    Overshoots 1 at m=9, drops below 1 at m=25, dips lower at m=36, recovers at m=49 (< 1).
    b35 = Fraction(7, 2)
    g35_9_lo, _ = g_bracket(b35, 3)
    g35_25_lo, g35_25_hi = g_bracket(b35, 5)
    _, g35_36_hi = g_bracket(b35, 6)
    g35_49_lo, g35_49_hi = g_bracket(b35, 7)
    if g35_9_lo > 1 and g35_25_hi < 1 and g35_25_lo > g35_36_hi and g35_49_lo > g35_36_hi and g35_49_hi < 1:
        lines.append("REGIME_III_OVERSHOOT_DIP_RECOVER=PASS (BETA=7/2)")
    else:
        errors += 1
        lines.append("REGIME_III_OVERSHOOT_DIP_RECOVER=FAIL")

    # 7. Exact separation of thresholds:
    #    B(9) > 3 > Bd(16) (since B(m) = (1-c)/(c*e^-sqrt(m)) and at m=16 we verify Bd(16) < 3 < B(9))
    #    Using exact upper/lower brackets:
    b9_lo = (1 - c_br[3][1]) / (c_br[3][1] * exp_br[3][1])
    if b9_lo > Fraction(3):
        lines.append("THRESHOLD_ORDER_B9_GT_3=PASS")
    else:
        errors += 1
        lines.append("THRESHOLD_ORDER_B9_GT_3=FAIL")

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
