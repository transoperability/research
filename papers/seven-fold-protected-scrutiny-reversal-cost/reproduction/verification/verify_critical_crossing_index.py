"""Exact-rational re-analysis of the critical crossing index M(lambda*) = 16
and the persistence window (lambda*, lambda_15^x] for protected-scrutiny blocks.

Pure Python 3.9+ standard library only: zero float literals/calls, zero '/'
division operators, zero assert statements, zero file writes.
"""
import ast
import inspect
import sys
from fractions import Fraction


def req(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + msg)


def qdiv(a, b):
    req(b != 0, "division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def qpow(x, n):
    return Fraction(x.numerator ** n, x.denominator ** n)


def ast_hygiene_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    n_float = 0
    n_div = 0
    n_assert = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
            n_float += 1
        elif isinstance(node, ast.Name) and node.id == "fl" + "oat":
            n_float += 1
        elif isinstance(node, ast.Div):
            n_div += 1
        elif isinstance(node, ast.Assert):
            n_assert += 1
    req(n_float == 0 and n_div == 0 and n_assert == 0, "AST hygiene failed")
    return (n_float, n_div, n_assert)


def f_poly(m, s):
    return qpow(s, m - 1) * (s - Fraction(1))


def Q_val(m, s):
    num = Fraction(4 ** m) * (qpow(s, m) + Fraction(1))
    den = Fraction(2) * qpow(s + Fraction(1), 2 * m)
    return qdiv(num, den)


def cubic_P(s):
    return Fraction(3) * qpow(s, 3) - Fraction(5) * qpow(s, 2) + s - Fraction(7)


def bisect_root_interval(m, tlo, thi, steps):
    """Bracket s with f_poly(m, s) in [tlo, thi] (f strictly increasing on (1, inf))."""
    half = Fraction(1, 2)
    # Lower bracket for f(m, s) = tlo
    lo1 = Fraction(1)
    hi1 = Fraction(2)
    while f_poly(m, hi1) < tlo:
        hi1 = hi1 * Fraction(2)
    for _ in range(steps):
        mid = (lo1 + hi1) * half
        if f_poly(m, mid) < tlo:
            lo1 = mid
        else:
            hi1 = mid
    # Upper bracket for f(m, s) = thi
    lo2 = lo1
    hi2 = hi1
    while f_poly(m, hi2) < thi:
        hi2 = hi2 * Fraction(2)
    for _ in range(steps):
        mid = (lo2 + hi2) * half
        if f_poly(m, mid) < thi:
            lo2 = mid
        else:
            hi2 = mid
    req(f_poly(m, lo1) <= tlo and f_poly(m, hi2) >= thi, "root bracket invalid")
    return lo1, hi2


def Q_interval(m, tlo, thi, steps):
    slo, shi = bisect_root_interval(m, tlo, thi, steps)
    # Q is strictly decreasing in s > 1
    qlo = Q_val(m, shi)
    qhi = Q_val(m, slo)
    req(qlo <= qhi, "Q interval order error")
    return qlo, qhi


def star_bracket(steps):
    half = Fraction(1, 2)
    lo = Fraction(2)
    hi = Fraction(21, 10)
    req(cubic_P(lo) < 0 and cubic_P(hi) > 0, "cubic bracket sign error")
    for _ in range(steps):
        mid = (lo + hi) * half
        if cubic_P(mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def main():
    hyg = ast_hygiene_audit()
    print("AST_HYGIENE_PASS float=0 div=0 assert=0")

    # 1. Exact algebraic identity 4(s^2+1)(s^2-s+2)-(s+1)^4 = (s-1)(3s^3-5s^2+s-7)
    for k in range(1, 10):
        s = Fraction(k, 3)
        lhs = Fraction(4) * (s * s + Fraction(1)) * (s * s - s + Fraction(2)) - qpow(s + Fraction(1), 4)
        rhs = (s - Fraction(1)) * cubic_P(s)
        req(lhs == rhs, "Q2-Q1 polynomial identity failed")
    print("CRITICAL_IDENTITY_PASS degree_4_exact=9/9")

    # 2. Certified critical bracket at lambda* itself
    sa, sb = star_bracket(80)
    lam_lo = sa * (sa - Fraction(1)) * Fraction(1, 2)
    lam_hi = sb * (sb - Fraction(1)) * Fraction(1, 2)
    req(lam_lo > Fraction(1086132355220406, 10 ** 15), "lam_lo too small")
    req(lam_hi < Fraction(1086132355220407, 10 ** 15), "lam_hi too large")
    tlo = Fraction(2) * lam_lo
    thi = Fraction(2) * lam_hi

    q2a, q2b = Q_interval(2, tlo, thi, 80)
    q1a = qdiv(Fraction(1), Fraction(1) + lam_hi)
    q1b = qdiv(Fraction(1), Fraction(1) + lam_lo)
    req(q1a <= q2b and q2a <= q1b, "Q1 and Q2 brackets do not overlap at lambda*")

    for m in range(3, 16):
        qma, qmb = Q_interval(m, tlo, thi, 80)
        req(qmb < q2a, "Q^(m)(lambda*) not strictly below Q^(2)(lambda*) for m=" + str(m))
    for m in range(16, 21):
        qma, qmb = Q_interval(m, tlo, thi, 80)
        req(qma > q2b, "Q^(m)(lambda*) not strictly above Q^(2)(lambda*) for m=" + str(m))
    print("CRITICAL_POINT_M16_PASS lam_star_in=(1.086132355220406,1.086132355220407) M(lam*)=16")

    # 3. Exact brackets for lambda_15^x and lambda_14^x
    l15_lo = Fraction(10874170478, 10 ** 10)
    l15_hi = Fraction(10874170479, 10 ** 10)
    q15a_lo, q15b_lo = Q_interval(15, Fraction(2) * l15_lo, Fraction(2) * l15_lo, 90)
    q2a_lo, q2b_lo = Q_interval(2, Fraction(2) * l15_lo, Fraction(2) * l15_lo, 90)
    req(q15b_lo < q2a_lo, "lambda_15 lower bound failed")
    q15a_hi, q15b_hi = Q_interval(15, Fraction(2) * l15_hi, Fraction(2) * l15_hi, 90)
    q2a_hi, q2b_hi = Q_interval(2, Fraction(2) * l15_hi, Fraction(2) * l15_hi, 90)
    req(q15a_hi > q2b_hi, "lambda_15 upper bound failed")

    l14_lo = Fraction(10897920856, 10 ** 10)
    l14_hi = Fraction(10897920858, 10 ** 10)
    q14a_lo, q14b_lo = Q_interval(14, Fraction(2) * l14_lo, Fraction(2) * l14_lo, 90)
    q2a_14l, q2b_14l = Q_interval(2, Fraction(2) * l14_lo, Fraction(2) * l14_lo, 90)
    req(q14b_lo < q2a_14l, "lambda_14 lower bound failed")
    q14a_hi, q14b_hi = Q_interval(14, Fraction(2) * l14_hi, Fraction(2) * l14_hi, 90)
    q2a_14h, q2b_14h = Q_interval(2, Fraction(2) * l14_hi, Fraction(2) * l14_hi, 90)
    req(q14a_hi > q2b_14h, "lambda_14 upper bound failed")
    print("CROSSING_BRACKETS_PASS lam15_in=(1.0874170478,1.0874170479) lam14_in=(1.0897920856,1.0897920858)")

    # 4. Uniform interval subdivision certification: M(lambda) = 16 on [1.086132, 1.087417]
    start = Fraction(1086132, 10 ** 6)
    end = Fraction(1087417, 10 ** 6)
    req(start < lam_lo and end < l15_lo, "subdivision endpoints invalid")
    stack = [(start, end, 0)]
    certified_bins = 0
    half = Fraction(1, 2)
    while stack:
        a, b, depth = stack.pop()
        req(depth <= 20, "adaptive subdivision exceeded max depth")
        ta = Fraction(2) * a
        tb = Fraction(2) * b
        steps = 64 if depth < 10 else 80
        q2_l, q2_h = Q_interval(2, ta, tb, steps)
        q16_l, q16_h = Q_interval(16, ta, tb, steps)
        ok = q16_l > q2_h
        if ok:
            # Check m = 15 first (tightest near right endpoint), then 3..14
            for m in (15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3):
                qm_l, qm_h = Q_interval(m, ta, tb, steps)
                if not (qm_h < q2_l):
                    ok = False
                    break
        if ok:
            certified_bins += 1
        else:
            mid = (a + b) * half
            stack.append((mid, b, depth + 1))
            stack.append((a, mid, depth + 1))
    print("UNIFORM_PERSISTENCE_WINDOW_PASS interval=[1.086132,1.087417] bins=" + str(certified_bins) + " M=16")

    # 5. Negative controls:
    # (a) At lambda*, Q^(15) > Q^(2) must be rejected
    q15a_star, q15b_star = Q_interval(15, tlo, thi, 80)
    req(not (q15a_star > q2b), "negative control 1 failed: Q15 > Q2 at lambda*")
    # (b) At 1.0874170479 > lambda_15^x, M=16 must be rejected because Q^(15) > Q^(2)
    req(not (q15b_hi < q2a_hi), "negative control 2 failed: Q15 < Q2 above lambda_15^x")
    print("NEGATIVE_CONTROLS_PASS count=2/2")
    print("CRITICAL_CROSSING_VERIFY_STATUS=PASS")


if __name__ == "__main__":
    main()
