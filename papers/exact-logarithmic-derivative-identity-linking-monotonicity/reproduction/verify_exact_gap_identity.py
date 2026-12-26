"""Exact rational verifier for the universal finite-m_0 logarithmic-derivative
identity:
    gamma_mono(m_0) - gamma_over(m_0) == -2*sqrt(m_0) * gamma_over'(m_0) / gamma_over(m_0)
                                      == -d/ds ln gamma_over(s^2)   (s = sqrt(m_0)).

Verifies:
1. Exact anchor f_2(1/2) = 0 and c(2) = 1/2.
2. Exact algebraic identity check across 12 arbitrary rational tuples
   (m, c, cp, cpp) with 0 < c < 1 and cp > 0:
   (2*cp/c - cpp/cp - 1/(2*m)) - cp/(c*(1-c)) == -(1/(2*m) + cpp/cp - cp/c + cp/(1-c)).
3. Exact partial-fraction identity 1/(c*(1-c)) == 1/c + 1/(1-c) at 10 nodes.
4. Algebraic consistency of the identity at perfect squares m_0 in {25, 36, 64, 100}
   using the midpoint of a 10^-12 bisection bracket for theta_*(m) and an 18-term
   series for ln(1 - theta) (no interval error propagation is performed).
5. Midpoint ordering gamma_over(25) > gamma_over(36) < gamma_over(64) < gamma_over(100)
   with Delta_gamma(25) > 0 > Delta_gamma(36).
6. Certified lower bound gamma_over(2) = sqrt(2)*(16*ln(2) - 10) > 1 using
   a positive-term rational truncation for ln(2) = 2*sum_{k=0}^{N-1} (1/3)^(2k+1)/(2k+1)
   and sqrt(2) > 7/5 (since (7/5)^2 = 49/25 < 2).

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


def ln1mt_series(t, terms=18):
    y = t / (2 - t)
    s = Fraction(0)
    p = y
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= y * y
    return -2 * s


def ln2_lower(terms=12):
    # ln(2) = 2 * sum_{k=0}^{inf} (1/3)^(2k+1) / (2k+1); all terms strictly positive.
    return -ln1mt_series(Fraction(1, 2), terms=terms)


def eval_at_square(n):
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
    dln_go = Fraction(1, 2 * m) + cpp / cp - cp / c + cp / one_m_c
    rhs = -2 * s * dln_go
    return go, gm, gm - go, rhs


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("EXACT_GAP_IDENTITY_VERIFICATION")

    # 1. Exact m = 2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact algebraic identity over 12 arbitrary rational tuples (m, c, cp, cpp)
    id_ok = 0
    samples = [
        (Fraction(2), Fraction(1, 2), Fraction(1, 7), Fraction(-1, 16)),
        (Fraction(5), Fraction(3, 5), Fraction(1, 11), Fraction(-1, 30)),
        (Fraction(10), Fraction(4, 5), Fraction(1, 25), Fraction(-1, 90)),
        (Fraction(34), Fraction(19, 20), Fraction(1, 200), Fraction(-1, 1000)),
        (Fraction(100), Fraction(99, 100), Fraction(1, 5000), Fraction(-1, 50000)),
        (Fraction(3, 2), Fraction(2, 5), Fraction(3, 10), Fraction(1, 50)),
        (Fraction(7, 3), Fraction(5, 8), Fraction(2, 13), Fraction(-3, 40)),
        (Fraction(12), Fraction(7, 8), Fraction(1, 40), Fraction(-1, 200)),
        (Fraction(25), Fraction(15, 16), Fraction(1, 120), Fraction(-1, 800)),
        (Fraction(49), Fraction(97, 100), Fraction(1, 800), Fraction(-1, 7000)),
        (Fraction(64), Fraction(98, 100), Fraction(1, 1500), Fraction(-1, 15000)),
        (Fraction(200), Fraction(999, 1000), Fraction(1, 40000), Fraction(-1, 500000)),
    ]
    for m, c, cp, cpp in samples:
        lhs = (2 * cp / c - cpp / cp - 1 / (2 * m)) - cp / (c * (1 - c))
        rhs = -(1 / (2 * m) + cpp / cp - cp / c + cp / (1 - c))
        if negative and m == Fraction(2):
            rhs += Fraction(1, 100)
        if lhs == rhs:
            id_ok += 1
        else:
            errors += 1
    lines.append(f"EXACT_DIFFERENTIAL_IDENTITY={id_ok}/12")

    # 3. Exact partial fraction check 1/(c*(1-c)) == 1/c + 1/(1-c)
    pf_ok = 0
    for k in range(1, 11):
        c = Fraction(k, 11)
        if 1 / (c * (1 - c)) == 1 / c + 1 / (1 - c):
            pf_ok += 1
        else:
            errors += 1
    lines.append(f"PARTIAL_FRACTION_CHECKS={pf_ok}/10")

    # 4. Exact rational evaluation at perfect squares n in {5, 6, 8, 10}
    res = {n * n: eval_at_square(n) for n in (5, 6, 8, 10)}
    exact_match = sum(1 for k in res if res[k][2] == res[k][3])
    if exact_match == 4:
        lines.append("IDENTITY_AT_SQUARES=4/4")
    else:
        errors += 1
        lines.append("IDENTITY_AT_SQUARES=FAIL")

    # 5. Sign reversal & minimum witness: go(25) > go(36) < go(64) < go(100)
    if (
        res[25][2] > 0
        and res[36][2] < 0
        and res[25][0] > res[36][0]
        and res[36][0] < res[64][0]
        and res[64][0] < res[100][0]
    ):
        lines.append("GO_MINIMUM_BRACKET_25_36_64=PASS")
    else:
        errors += 1
        lines.append("GO_MINIMUM_BRACKET_25_36_64=FAIL")

    # 6. Certified lower bound gamma_over(2) = sqrt(2)*(16*ln(2) - 10) > 1
    ln2_lo = ln2_lower(terms=12)
    sqrt2_lo = Fraction(7, 5)
    go2_lo = sqrt2_lo * (16 * ln2_lo - 10)
    if sqrt2_lo * sqrt2_lo < 2 and 16 * ln2_lo - 10 > 0 and go2_lo > 1:
        lines.append("GAMMA_OVER_2_GT_1=PASS")
    else:
        errors += 1
        lines.append("GAMMA_OVER_2_GT_1=FAIL")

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
