#!/usr/bin/env python3
"""
Exact rational verifier for the two-prime fractional-vs-integer gap
examples and the W15/W30 witnesses in Version 1.0.4.

Pure Python 3.9+ standard library (fractions.Fraction), read-only,
zero floating-point operations, zero assert statements, and zero raw
arithmetic division or modulo operators (uses divmod exclusively).
"""

from fractions import Fraction
import itertools


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


def mod_int(a, b):
    return divmod(a, b)[1]


def prime_factors(n):
    ps = []
    d = 2
    x = n
    while d * d <= x:
        q, r = divmod(x, d)
        if r == 0:
            ps.append(d)
            while r == 0:
                x = q
                q, r = divmod(x, d)
        d = d + (1 if d == 2 else 2)
    if x > 1:
        ps.append(x)
    return ps


def is_feasible(T, primes, d):
    if len(T) < d + 2:
        return False
    need = d + 1
    for p in primes:
        for r in range(p):
            outside = sum(1 for t in T if mod_int(t, p) != r)
            if outside < need:
                return False
    return True


def min_integer_cadence(W, primes, d):
    for m in range(d + 2, len(W) + 1):
        for sub in itertools.combinations(W, m):
            if is_feasible(sub, primes, d):
                return m
    return None


def verify_primal_dual(W, primes, d, x, dual_weights, expected_lp):
    require(len(x) == len(W), "primal vector length mismatch")
    require(all(Fraction(0) <= v <= Fraction(1) for v in x), "primal box violated")
    need = Fraction(d + 1)
    primal_obj = sum(x, Fraction(0))
    for p in primes:
        for r in range(p):
            outside = sum((x[i] for i, t in enumerate(W) if mod_int(t, p) != r), Fraction(0))
            require(outside >= need, "primal constraint violated")
    require(primal_obj == expected_lp, "primal objective mismatch")

    dual_obj = Fraction(0)
    for (p, r), y in dual_weights.items():
        require(y >= Fraction(0), "dual weight negative")
        dual_obj += need * y
    for t in W:
        lhs = sum(
            (y for (p, r), y in dual_weights.items() if mod_int(t, p) != r),
            Fraction(0),
        )
        require(lhs <= Fraction(1), "dual constraint violated")
    require(dual_obj == expected_lp, "dual objective mismatch")


def main():
    checks = 0

    # Two-prime periods with strict fractional gap m*_LP = 3/2 < 2 = m* (ceil holds)
    for L in (15, 21, 35):
        ps = prime_factors(L)
        require(len(ps) == 2, "expected two-prime modulus")
        W_small = [0, 1, 2]
        half = Fraction(1, 2)
        dual_mod3 = {(3, 0): half, (3, 1): half, (3, 2): half}
        verify_primal_dual(W_small, ps, 0, [half, half, half], dual_mod3, Fraction(3, 2))
        m_int = min_integer_cadence(W_small, ps, 0)
        require(m_int == 2, "expected m*=2 on {0,1,2}")
        checks += 1

    # Full grid Z_15 at d=0: x_t = 1/10, dual y_{3,r} = 1/2 -> m*_LP = 3/2, m* = 2
    W_z15 = list(range(15))
    tenth = Fraction(1, 10)
    half = Fraction(1, 2)
    dual_mod3 = {(3, 0): half, (3, 1): half, (3, 2): half}
    verify_primal_dual(W_z15, [3, 5], 0, [tenth] * 15, dual_mod3, Fraction(3, 2))
    require(is_feasible([0, 1], [3, 5], 0), "full grid {0,1} mod 15 should succeed")
    require(not is_feasible([0], [3, 5], 0), "singleton should fail")
    checks += 1

    # W_30 = {0, 16, 21, 25} mod 30 at d=0: m*_LP = 2, m* = 3 (strict rounded gap)
    W30 = [0, 16, 21, 25]
    dual_mod2 = {(2, 0): Fraction(1), (2, 1): Fraction(1)}
    verify_primal_dual(W30, [2, 3, 5], 0, [half] * 4, dual_mod2, Fraction(2))
    require(min_integer_cadence(W30, [2, 3, 5], 0) == 3, "expected m*=3 on W30")
    checks += 1

    # W_15 = {0, 6, 7, 13} mod 15 at d=1: missing 2 mod 3, m*_LP = m* = 4
    W15 = [0, 6, 7, 13]
    dual_w15 = {(3, 0): Fraction(1), (3, 1): Fraction(1)}
    verify_primal_dual(W15, [3, 5], 1, [Fraction(1)] * 4, dual_w15, Fraction(4))
    require(min_integer_cadence(W15, [3, 5], 1) == 4, "expected m*=4 on W15")
    checks += 1

    print("NYQUIST_REVISION_V3_PASS checks={} two_prime_lp_gap=3/2<2 w30_rounded_gap=2<3 w15_zero_gap=4/4".format(checks))


if __name__ == "__main__":
    main()
