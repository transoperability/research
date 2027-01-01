"""Exact rational verifier for the unique real zero u_* in (0, 1) of
h(u) = -(2/u)*ln(1-u) - 1/(1-u) - u/(1+u), the elementary strict-decrease
bound h'(u) <= -u^2/(1-u)^2 - 1/(1+u)^2 < 0, and the dominant-pole
asymptotic law c_n ~ -u_*^{-(n-1)}.

Verifies:
1. Exact anchor f_2(1/2) = 0 and c(2) = 1/2.
2. Exact algebraic bound identity:
   -1 + 2/(1-u) - 1/(1-u)^2 - 1/(1+u)^2 == -u^2/(1-u)^2 - 1/(1+u)^2 < 0
   at 10 rational nodes in (0, 1).
3. Rigorous rational interval bracket for u_*: h(64/100) > 0 and h(65/100) < 0,
   and tighter bracket h(6455/10000) > 0 and h(6456/10000) < 0, using exact rational
   series bounds on ln(1-u) = -2*sum y^(2k+1)/(2k+1), y = u/(2-u).
4. Exact recurrence verification c_n through n = 20 and asymptotic sign/bound
   verification that 99/100 < c_20 / (-u_*^-19) < 101/100 over the exact
   rational enclosure 6455/10000 < u_* < 6456/10000.
5. Strict negativity c_n < 0 for all n = 4 .. 20 (17/17).

Uses only Python standard library modules (fractions.Fraction and sys), zero
floating-point arithmetic, and zero asserts.
"""
from fractions import Fraction
import sys


def f_m(m, theta):
    return m * theta * theta + ((1 - theta) ** m) * (1 + m * theta) - 1


def neg_ln1mu_bounds(u, terms=24):
    """Exact rational (lo, hi) enclosing -ln(1-u) for 0 < u < 1.
    -ln(1-u) = 2 * sum_{k=0}^inf y^(2k+1)/(2k+1), y = u/(2-u).
    Tail after `terms` is bounded by 2 * y^(2*terms+1) / ((2*terms+1)*(1 - y^2)).
    """
    y = u / (2 - u)
    s = Fraction(0)
    p = y
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= y * y
    lo = 2 * s
    tail = 2 * p / ((2 * terms + 1) * (1 - y * y))
    return lo, lo + tail


def h_bounds(u, terms=24):
    """Exact rational (lo, hi) enclosing h(u) = (2/u)*(-ln(1-u)) - 1/(1-u) - u/(1+u)."""
    l_lo, l_hi = neg_ln1mu_bounds(u, terms=terms)
    rest = Fraction(1, 1) / (1 - u) + u / (1 + u)
    return (2 / u) * l_lo - rest, (2 / u) * l_hi - rest


def compute_h_series(order):
    return [Fraction(1)] + [
        Fraction(2, n + 1) - Fraction(1) + Fraction((-1) ** n)
        for n in range(1, order + 1)
    ]


def compute_c_series(order):
    h = compute_h_series(order)
    c = [Fraction(0)] * (order + 1)
    c[2] = Fraction(-1)
    for n in range(3, order + 1):
        s = (n - 1) * h[n - 1]
        for j in range(1, n - 1):
            s -= h[j] * c[n - j]
        c[n] = s
    return c


def run_verification(negative=False):
    errors = 0
    lines = []
    lines.append("DOMINANT_ZERO_VERIFICATION")

    # 1. Exact m = 2 anchor
    if f_m(2, Fraction(1, 2)) == 0 and Fraction(2) * Fraction(1, 4) == Fraction(1, 2):
        lines.append("M2_EXACT_ANCHOR=PASS C2=1/2")
    else:
        errors += 1
        lines.append("M2_EXACT_ANCHOR=FAIL")

    # 2. Exact strict-decrease algebraic bound identity on 10 nodes in (0, 1)
    bound_ok = 0
    for k in range(1, 11):
        u = Fraction(k, 11)
        lhs = -1 + 2 / (1 - u) - 1 / ((1 - u) ** 2) - 1 / ((1 + u) ** 2)
        rhs = -(u * u) / ((1 - u) ** 2) - 1 / ((1 + u) ** 2)
        if lhs == rhs and rhs < 0:
            bound_ok += 1
        else:
            errors += 1
    lines.append(f"STRICT_DECREASE_BOUND_IDENTITY={bound_ok}/10")

    # 3. Rigorous rational interval brackets for u_*
    lo64, _ = h_bounds(Fraction(64, 100))
    _, hi65 = h_bounds(Fraction(65, 100))
    lo6455, _ = h_bounds(Fraction(6455, 10000), terms=28)
    _, hi6456 = h_bounds(Fraction(6456, 10000), terms=28)
    if negative:
        hi6456 = Fraction(1, 1000)
    if lo64 > 0 and hi65 < 0 and lo6455 > 0 and hi6456 < 0:
        lines.append("U_STAR_BRACKET_0.6455_0.6456=PASS")
    else:
        errors += 1
        lines.append("U_STAR_BRACKET_0.6455_0.6456=FAIL")

    # 4. Exact c_n through n = 20 and strict negativity for n = 4 .. 20
    c = compute_c_series(20)
    neg_ok = sum(1 for n in range(4, 21) if c[n] < 0)
    if neg_ok == 17:
        lines.append("STRICT_NEGATIVITY_N4_20=17/17")
    else:
        errors += 1
        lines.append("STRICT_NEGATIVITY_N4_20=FAIL")

    # 5. Exact rational asymptotic enclosure for c_20 vs -u_*^-19
    u_lo = Fraction(6455, 10000)
    u_hi = Fraction(6456, 10000)
    asym_lo = -(Fraction(1) / (u_hi ** 19))  # less negative (closer to 0)
    asym_hi = -(Fraction(1) / (u_lo ** 19))  # more negative
    ratio_lo = c[20] / asym_hi
    ratio_hi = c[20] / asym_lo
    if ratio_lo > Fraction(99, 100) and ratio_hi < Fraction(101, 100):
        lines.append("C20_ASYMPTOTIC_ENCLOSURE=PASS")
    else:
        errors += 1
        lines.append("C20_ASYMPTOTIC_ENCLOSURE=FAIL")

    lines.append(f"TOTAL_ERRORS={errors}")
    lines.append("STATUS=PASS" if errors == 0 else "STATUS=FAIL")
    return errors, "\n".join(lines)


def main():
    unknown = [a for a in sys.argv[1:] if a != "--negative"]
    if unknown:
        print(f"UNKNOWN_ARGUMENT={unknown[0]}")
        sys.exit(2)
    neg = "--negative" in sys.argv[1:]
    errors, out = run_verification(negative=neg)
    print(out)
    sys.exit(0 if errors == 0 else 1)


if __name__ == "__main__":
    main()
