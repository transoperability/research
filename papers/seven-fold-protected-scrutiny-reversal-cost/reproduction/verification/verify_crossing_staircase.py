"""Exact-rational scan of the near-critical crossing index M(lambda) = min{m >= 3 : Q^(m) > Q^(2)}
for lambda = lambda* + delta (delta = 1e-3..1e-8), lambda = 1.087, and downward staircase samples
M(1.0874)=16, M(1.0880)=15, M(5459/5000)=14, M(1.10)=11, M(1.20)=3.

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


def s_bracket(m, lam, steps):
    half = Fraction(1, 2)
    target = Fraction(2) * lam
    lo = Fraction(1)
    hi = Fraction(2)
    while f_poly(m, hi) < target:
        hi = hi * Fraction(2)
    for _ in range(steps):
        mid = (lo + hi) * half
        if f_poly(m, mid) < target:
            lo = mid
        else:
            hi = mid
    req(f_poly(m, lo) <= target and f_poly(m, hi) >= target, "s_bracket invalid")
    return lo, hi


def Q_bounds(m, lam, steps):
    lo, hi = s_bracket(m, lam, steps)
    return Q_val(m, hi), Q_val(m, lo)


def certified_M(lam, mmax, steps):
    q2lo, q2hi = Q_bounds(2, lam, steps)
    M = None
    for m in range(3, mmax + 1):
        lo, hi = Q_bounds(m, lam, steps)
        if lo > q2hi:
            if M is None:
                M = m
            break
        req(hi < q2lo, "inconclusive comparison at m=" + str(m))
    req(M is not None, "no crossing found up to mmax")
    return M


def main():
    ast_hygiene_audit()
    print("AST_HYGIENE_PASS float=0 div=0 assert=0")

    # Compute tight rational upper bound for lambda* (80-step bisection)
    half = Fraction(1, 2)
    lo, hi = Fraction(2), Fraction(21, 10)
    for _ in range(80):
        mid = (lo + hi) * half
        if cubic_P(mid) < 0:
            lo = mid
        else:
            hi = mid
    lam_star_mid = (lo + hi) * half
    lam_star = lam_star_mid * (lam_star_mid - Fraction(1)) * half

    # 1. Near-critical probes lambda* + delta (delta = 1e-3..1e-8) and 1.087
    deltas = [
        ("1e-3", Fraction(1, 10 ** 3)),
        ("1e-4", Fraction(1, 10 ** 4)),
        ("1e-5", Fraction(1, 10 ** 5)),
        ("1e-6", Fraction(1, 10 ** 6)),
        ("1e-8", Fraction(1, 10 ** 8)),
    ]
    for label, d in deltas:
        M = certified_M(lam_star + d, 20, 72)
        req(M == 16, "expected M=16 at lambda*+" + label)
    req(certified_M(Fraction(1087, 1000), 20, 72) == 16, "expected M=16 at 1.087")
    print("NEAR_CRITICAL_PROBES_PASS count=6/6 deltas=1e-3..1e-8_and_1.087 M=16")

    # 2. Certified downward staircase samples
    staircase = [
        ("1.0874", Fraction(10874, 10000), 16),
        ("1.0880", Fraction(10880, 10000), 15),
        ("1.0918", Fraction(5459, 5000), 14),
        ("1.10", Fraction(11, 10), 11),
        ("1.20", Fraction(6, 5), 3),
    ]
    for label, lam, expected in staircase:
        M = certified_M(lam, 20, 72)
        req(M == expected, "staircase mismatch at " + label)
    print("STAIRCASE_SAMPLES_PASS 1.0874->16 1.0880->15 1.0918->14 1.10->11 1.20->3")

    # 3. Sign of Q^(2) - Q^(1) across lambda* (below at 1.085, above at 1.087)
    q2lo_b, q2hi_b = Q_bounds(2, Fraction(1085, 1000), 72)
    q1_b = qdiv(Fraction(1), Fraction(1) + Fraction(1085, 1000))
    req(q2hi_b < q1_b, "expected Q2 < Q1 at 1.085")
    q2lo_a, q2hi_a = Q_bounds(2, Fraction(1087, 1000), 72)
    q1_a = qdiv(Fraction(1), Fraction(1) + Fraction(1087, 1000))
    req(q2lo_a > q1_a, "expected Q2 > Q1 at 1.087")
    print("Q2_Q1_SIGN_FLIP_PASS 1.085->neg 1.087->pos")

    # 4. Negative controls: reject M=15 at 1.0874 and reject M=16 at 1.0880
    req(certified_M(Fraction(10874, 10000), 20, 72) != 15, "negative control 1 failed")
    req(certified_M(Fraction(10880, 10000), 20, 72) != 16, "negative control 2 failed")
    print("NEGATIVE_CONTROLS_PASS count=2/2")
    print("CROSSING_STAIRCASE_VERIFY_STATUS=PASS")


if __name__ == "__main__":
    main()
