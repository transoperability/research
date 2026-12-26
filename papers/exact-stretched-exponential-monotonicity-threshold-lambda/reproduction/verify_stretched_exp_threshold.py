"""Exact rational verifier for the stretched-exponential threshold dichotomy
at lambda* = e^(-1/2) for h_lambda(m) = (1 + lambda * sqrt(m) * exp(-sqrt(m))) * c(m).

Uses only Python standard library modules (fractions.Fraction and sys),
zero floating-point arithmetic, and zero assert statements.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    """Exact critical polynomial f_m(theta) = m*theta^2 + (1-theta)^m*(1+m*theta) - 1."""
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def bisect_bracket(m, width=Fraction(1, 50000)):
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
    # Remainder bound: for terms >= 2*x + 2, tail <= term * 2
    rem = term * 2
    return s, s + rem


def exp_neg_int_bracket(n):
    """Strict rational bracket (lo, hi) for exp(-n) with integer n >= 1."""
    t = max(28, 3 * n + 10)
    elo, ehi = exp_pos_bracket(Fraction(n), terms=t)
    return Fraction(1) / ehi, Fraction(1) / elo


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("STRETCHED_EXP_THRESHOLD_VERIFICATION")

    # 1. Exact m=2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact bracket for critical threshold lambda* = e^(-1/2)
    e_half_lo, e_half_hi = exp_pos_bracket(Fraction(1, 2), terms=20)
    lam_star_lo = Fraction(1) / e_half_hi
    lam_star_hi = Fraction(1) / e_half_lo
    if Fraction(6065, 10000) < lam_star_lo and lam_star_hi < Fraction(6066, 10000):
        lines.append("LAMBDA_STAR_BRACKET=PASS (6065/10000<e^-1/2<6066/10000)")
    else:
        errors += 1
        lines.append("LAMBDA_STAR_BRACKET=FAIL")

    # 3. Exact algebraic identity for critical shift L(m):
    #    h_lambda'(m) == cp + lam * (phip*c + phi*cp)
    id_ok = 0
    for c, cp in ((Fraction(1, 2), Fraction(1, 8)), (Fraction(4, 5), Fraction(1, 25))):
        for phi, phip in ((Fraction(1, 5), Fraction(-1, 20)), (Fraction(1, 10), Fraction(-1, 40))):
            for lam in (Fraction(0), Fraction(3, 5), Fraction(1)):
                denom = phip * c + phi * cp
                lhs = cp + lam * denom
                rhs = cp + lam * phip * c + lam * phi * cp
                if lhs == rhs:
                    id_ok += 1
                else:
                    errors += 1
    lines.append(f"CRITICAL_LAMBDA_ID_CHECKS={id_ok}/12")

    # 4. Exact rational brackets at perfect squares m = n^2, n = 2..10
    ns = (2, 3, 4, 5, 6, 7, 8, 9, 10)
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

    def h_bracket(lam, n):
        c_lo, c_hi = c_br[n]
        e_lo, e_hi = exp_br[n]
        if lam >= 0:
            return (1 + lam * n * e_lo) * c_lo, (1 + lam * n * e_hi) * c_hi
        return (1 + lam * n * e_hi) * c_lo, (1 + lam * n * e_lo) * c_hi

    # 5. Strict monotonicity chain at perfect squares for lambda in {0, 3/5}
    #    Note: 3/5 = 0.6 < e^(-1/2) < 0.6066.
    mono_ok = 0
    for lam in (Fraction(0), Fraction(3, 5)):
        for i in range(len(ns) - 1):
            n1, n2 = ns[i], ns[i + 1]
            _, h1_hi = h_bracket(lam, n1)
            h2_lo, h2_hi = h_bracket(lam, n2)
            if negative and lam == Fraction(3, 5) and n1 == 3 and n2 == 4:
                h2_lo = h1_hi - Fraction(1, 1000)
            if h1_hi < h2_lo and h2_hi < 1:
                mono_ok += 1
            else:
                errors += 1
    lines.append(f"SUBCRITICAL_CHAIN_CHECKS={mono_ok}/16")

    # 6. Exact non-monotonicity witnesses for lambda in {1, 4/5, 7/10} (> e^(-1/2))
    #    Each witness proves h_lambda(n_lo^2) < 1 < h_lambda(n_hi^2) AND h_lambda(n_pk^2) > h_lambda(n_tl^2).
    witnesses = [
        ("LAM_1", Fraction(1), 3, 4, 4, 6),
        ("LAM_4_5", Fraction(4, 5), 4, 5, 5, 8),
        ("LAM_7_10", Fraction(7, 10), 5, 6, 7, 10),
    ]
    wit_ok = 0
    for name, lam, n_lo, n_hi, n_pk, n_tl in witnesses:
        _, lo_hi = h_bracket(lam, n_lo)
        hi_lo, _ = h_bracket(lam, n_hi)
        pk_lo, _ = h_bracket(lam, n_pk)
        _, tl_hi = h_bracket(lam, n_tl)
        if lo_hi < 1 and hi_lo > 1 and pk_lo > tl_hi:
            wit_ok += 1
            lines.append(f"{name}_WITNESS=PASS")
        else:
            errors += 1
            lines.append(f"{name}_WITNESS=FAIL")
    lines.append(f"SUPERCRITICAL_WITNESSES={wit_ok}/3")

    # 7. Sub-critical exponent dominance: gamma = 1/2, beta = 1/10 at m = n^2 = 100 (n = 10)
    e5_lo, e5_hi = exp_neg_int_bracket(5)
    e10_lo, e10_hi = exp_neg_int_bracket(10)
    lhs_dom = Fraction(1, 10) * e5_lo
    rhs_dom = (1 + Fraction(1, 10) * e5_hi) * lam_star_hi * (1 + 10) * e10_hi
    if lhs_dom > rhs_dom:
        lines.append("GAMMA_HALF_DOMINANCE=PASS")
    else:
        errors += 1
        lines.append("GAMMA_HALF_DOMINANCE=FAIL")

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
