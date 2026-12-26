#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Simplified Algebraic Factorization, 6-Smooth Denominators, and Exact
   2-Adic Valuation Laws for the Odd-Cycle Luce-Mixture Laurent Tower"

Zero floating-point operations, zero filesystem writes, and zero external
dependencies. Uses only Python standard library modules: fractions, math, sys.
Compatible with Python 3.9+.
"""

from fractions import Fraction
import math
import sys


class Q6:
    """Exact element a + b * sqrt(6) in Q(sqrt(6)) with Fraction coefficients."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __eq__(self, other):
        if isinstance(other, Q6):
            return self.a == other.a and self.b == other.b
        return self.a == Fraction(other) and self.b == 0

    def __add__(self, other):
        o = other if isinstance(other, Q6) else Q6(other)
        return Q6(self.a + o.a, self.b + o.b)

    def __sub__(self, other):
        o = other if isinstance(other, Q6) else Q6(other)
        return Q6(self.a - o.a, self.b - o.b)

    def __mul__(self, other):
        o = other if isinstance(other, Q6) else Q6(other)
        return Q6(self.a * o.a + 6 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __neg__(self):
        return Q6(-self.a, -self.b)

    def norm(self):
        return self.a * self.a - 6 * self.b * self.b

    def inv(self):
        d = self.norm()
        if d == 0:
            raise ZeroDivisionError("zero in Q6.inv")
        return Q6(self.a / d, -self.b / d)

    def __truediv__(self, other):
        o = other if isinstance(other, Q6) else Q6(other)
        return self * o.inv()

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        sign = "+" if self.b > 0 else "-"
        return f"({self.a} {sign} {abs(self.b)}*sqrt(6))"


def series_mul(f, g, N):
    h = [Q6(0)] * N
    for i in range(N):
        fi = f[i]
        if fi.a == 0 and fi.b == 0:
            continue
        for j in range(N - i):
            gj = g[j]
            if gj.a == 0 and gj.b == 0:
                continue
            h[i + j] = h[i + j] + fi * gj
    return h


def series_sqrt_with_root(f, root0, N):
    g = [Q6(0)] * N
    g[0] = root0
    inv2g0 = (Q6(2) * root0).inv()
    for n in range(1, N):
        s = Q6(0)
        for k in range(1, n):
            s = s + g[k] * g[n - k]
        g[n] = (f[n] - s) * inv2g0
    return g


def eval_P(r_ser, N):
    """Evaluate the cleared odd-parity polynomial P(r, t) modulo t^N.

    From ((a+u)^2(b+u)(2r-uq) - (a-u)^2(b-u)(2r+uq)) / (2u) = 0 with u^2 = 2t,
    a = sqrt(4r^2 - 2t), b = sqrt(4 - 2t), q = sqrt(2r^2 + 2 - 2t):
      P(r, t) = 2r(a^2 + 2ab) - q a^2 b + 2t (2r - q(2a + b)).
    """
    r2 = series_mul(r_ser, r_ser, N)
    a2 = [Q6(4) * x for x in r2]
    if N > 1:
        a2[1] = a2[1] - Q6(2)
    b2 = [Q6(0)] * N
    b2[0] = Q6(4)
    if N > 1:
        b2[1] = Q6(-2)
    q2 = [Q6(2) * x for x in r2]
    q2[0] = q2[0] + Q6(2)
    if N > 1:
        q2[1] = q2[1] - Q6(2)

    a = series_sqrt_with_root(a2, Q6(4, 2), N)
    b = series_sqrt_with_root(b2, Q6(2, 0), N)
    q = series_sqrt_with_root(q2, Q6(4, 1), N)

    ab = series_mul(a, b, N)
    a2b = series_mul(a2, b, N)
    two_r = [Q6(2) * x for x in r_ser]

    a2_p_2ab = [a2[i] + Q6(2) * ab[i] for i in range(N)]
    t0_left = series_mul(two_r, a2_p_2ab, N)
    t0_right = series_mul(q, a2b, N)
    T0 = [t0_left[i] - t0_right[i] for i in range(N)]

    two_a_p_b = [Q6(2) * a[i] + b[i] for i in range(N)]
    q_2a_b = series_mul(q, two_a_p_b, N)
    T1 = [two_r[i] - q_2a_b[i] for i in range(N)]

    P = list(T0)
    for i in range(N - 1):
        P[i + 1] = P[i + 1] + Q6(2) * T1[i]
    return P, a, b, q


def eval_F(r_ser, N):
    """Evaluate the q-eliminated polynomial F(r, a, b, t) modulo t^N.

    F(r, a, b, t) = (2r^2 + 2 - 2t)(a^2 b + 2t(2a + b))^2
                    - 4r^2(a^2 + 2ab + 2t)^2.
    """
    r2 = series_mul(r_ser, r_ser, N)
    a2 = [Q6(4) * x for x in r2]
    if N > 1:
        a2[1] = a2[1] - Q6(2)
    b2 = [Q6(0)] * N
    b2[0] = Q6(4)
    if N > 1:
        b2[1] = Q6(-2)
    q2 = [Q6(2) * x for x in r2]
    q2[0] = q2[0] + Q6(2)
    if N > 1:
        q2[1] = q2[1] - Q6(2)

    a = series_sqrt_with_root(a2, Q6(4, 2), N)
    b = series_sqrt_with_root(b2, Q6(2, 0), N)
    ab = series_mul(a, b, N)
    a2b = series_mul(a2, b, N)

    two_a_p_b = [Q6(2) * a[i] + b[i] for i in range(N)]
    L = list(a2b)
    for i in range(N - 1):
        L[i + 1] = L[i + 1] + Q6(2) * two_a_p_b[i]

    R = [a2[i] + Q6(2) * ab[i] for i in range(N)]
    if N > 1:
        R[1] = R[1] + Q6(2)

    L2 = series_mul(L, L, N)
    R2 = series_mul(R, R, N)
    q2L2 = series_mul(q2, L2, N)
    four_r2R2 = series_mul([Q6(4) * x for x in r2], R2, N)
    return [q2L2[i] - four_r2R2[i] for i in range(N)]


def v_p_int(n, p):
    if n == 0:
        raise ValueError("v_p(0) undefined")
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def v_p_frac(x, p):
    return v_p_int(x.numerator, p) - v_p_int(x.denominator, p)


def is_6_smooth(n):
    n = abs(n)
    if n == 0:
        return False
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n == 1


def popcount(k):
    return bin(k).count("1")


def run_verification(neg_mode=None):
    total_checks = 0

    def check(cond, msg):
        nonlocal total_checks
        if not cond:
            sys.stderr.write("CHECK_FAILED: " + msg + "\n")
            sys.exit(1)
        total_checks += 1

    # 1. Fundamental unit and algebraic constants in Q(sqrt(6))
    r0 = Q6(2, 1)
    q0 = Q6(4, 1)
    eps = Q6(5, 2)
    check(eps.norm() == 1, "fundamental unit N(5+2*sqrt(6)) == 1")
    check(r0.norm() == -2, "N(r0) == -2")
    check(r0.inv() == Q6(-1, Fraction(1, 2)), "r0^{-1} in Z[1/2, sqrt(6)]")
    check(r0 * r0 == Q6(2) * eps, "r0^2 == 2 * eps")
    check(q0.norm() == 10, "N(q0) == 10")
    check(q0 == r0 + Q6(2), "q0 == r0 + 2")

    # 2. Exact factorization check on P and q-eliminated polynomial F
    p0, _, _, _ = eval_P([r0, Q6(0)], 2)
    p1, _, _, _ = eval_P([r0, Q6(1)], 2)
    dP_dr = p1[1] - p0[1]
    expected_dP = Q6(Fraction(-144, 5), Fraction(-64, 5))
    expected_inv_dP = Q6(Fraction(3, 16), Fraction(-1, 12))
    check(p0[0] == Q6(0), "P(r0, 0) == 0")
    check(dP_dr == expected_dP, "dP/dr(r0, 0) == -144/5 - (64/5)*sqrt(6)")
    check(dP_dr.norm() == Fraction(-768, 5), "N(dP/dr) == -768/5")
    check(dP_dr.inv() == expected_inv_dP, "(dP/dr)^{-1} == 3/16 - (1/12)*sqrt(6)")

    f0 = eval_F([r0, Q6(0)], 2)
    f1 = eval_F([r0, Q6(1)], 2)
    dF_dr = f1[1] - f0[1]
    dF_formula = Q6(128) * r0 * r0 * r0 * r0 * Q6(0, 1)
    check(f0[0] == Q6(0), "F(r0, 0) == 0")
    check(dF_dr == dF_formula, "dF/dr(r0, 0) == 128 * r0^4 * sqrt(6)")
    check(dF_dr == Q6(61440, 25088), "dF/dr(r0, 0) == 61440 + 25088*sqrt(6)")
    check(dF_dr.norm() == -(2 ** 19) * 3, "N(dF/dr) == -2^19 * 3")
    check(
        dF_dr.inv() == Q6(Fraction(-5, 128), Fraction(49, 3072)),
        "(dF/dr)^{-1} == -5/128 + (49/3072)*sqrt(6)",
    )
    check(
        is_6_smooth(dF_dr.inv().a.denominator)
        and is_6_smooth(dF_dr.inv().b.denominator),
        "dF/dr is a unit in Z[1/6, sqrt(6)]",
    )

    # 3. Exact 30-term recursion (0 <= k <= 29) via P(r, t) = 0
    N = 30
    r_ser = [Q6(0)] * N
    r_ser[0] = r0
    for k in range(1, N):
        cur, _, _, _ = eval_P(r_ser[: k + 1], k + 1)
        r_ser[k] = -cur[k] * expected_inv_dP

    # Verify both P(r(t), t) == 0 and F(r(t), t) == 0 modulo t^30
    res_P, a_ser, b_ser, q_ser = eval_P(r_ser, N)
    res_F = eval_F(r_ser, N)
    for k in range(N):
        check(res_P[k] == Q6(0), f"P residual [{k}] == 0")
        check(res_F[k] == Q6(0), f"F residual [{k}] == 0")

    c_ser = series_mul(r_ser, r_ser, N)

    # 4. Cross-check c_0..c_4 against baseline SELF-W2-E01-LAURENT values
    expected_c0_4 = [
        Q6(10, 4),
        Q6(-2, Fraction(-7, 6)),
        Q6(Fraction(-1, 2), Fraction(23, 288)),
        Q6(Fraction(3, 2), Fraction(-4447, 6912)),
        Q6(Fraction(-61, 8), Fraction(2059147, 663552)),
    ]
    for k in range(5):
        check(c_ser[k] == expected_c0_4[k], f"c_{k} matches baseline")

    # 5. Check 6-smoothness of all denominators of r_k, c_k, a_k, b_k, q_k (0 <= k <= 29)
    if neg_mode == "neg1":
        # Deliberately inject a prime factor 5 into a denominator check
        check(is_6_smooth(5), "deliberate negative test: prime 5 claimed 6-smooth")

    for k in range(N):
        for label, val in [
            ("r", r_ser[k]),
            ("c", c_ser[k]),
            ("a", a_ser[k]),
            ("b", b_ser[k]),
            ("q", q_ser[k]),
        ]:
            check(
                is_6_smooth(val.a.denominator) and is_6_smooth(val.b.denominator),
                f"{label}_{k} denominator is 6-smooth",
            )
        check(r_ser[k].a.denominator % 3 != 0, f"3 does not divide den(r_{k}.a)")
        check(c_ser[k].a.denominator % 3 != 0, f"3 does not divide den(c_{k}.a)")
        check(
            v_p_int(r_ser[k].b.denominator, 3) <= k,
            f"-v_3(r_{k}.b) <= {k}",
        )
        check(
            v_p_int(c_ser[k].b.denominator, 3) <= k,
            f"-v_3(c_{k}.b) <= {k}",
        )

    # 6. Check exact 2-adic valuation laws for 1 <= k <= 29
    check(v_p_frac(c_ser[1].a, 2) == 1, "v_2(c_1.a) == +1")
    for k in range(1, N):
        s2 = popcount(k)
        va_r = v_p_frac(r_ser[k].a, 2)
        vb_r = v_p_frac(r_ser[k].b, 2)
        vb_c = v_p_frac(c_ser[k].b, 2)
        expected_var = -(4 * k - s2 - 1)
        if neg_mode == "neg2" and k == 10:
            expected_var += 1
        check(va_r == expected_var, f"v_2(r_{k}.a) == -(4k - s2(k) - 1)")
        check(vb_r == -(3 * k - s2), f"v_2(r_{k}.b) == -(3k - s2(k))")
        check(vb_c == -(4 * k - s2 - 2), f"v_2(c_{k}.b) == -(4k - s2(k) - 2)")
        if k >= 2:
            va_c = v_p_frac(c_ser[k].a, 2)
            expected_vac = -(k - s2)
            if neg_mode == "neg3" and k == 12:
                expected_vac -= 1
            check(va_c == expected_vac, f"v_2(c_{k}.a) == -v_2(k!)")

    # 7. Exact extra 3-adic cancellation count (indices where -v_3 < k)
    extra_r = [
        (k, v_p_int(r_ser[k].b.denominator, 3))
        for k in range(1, N)
        if v_p_int(r_ser[k].b.denominator, 3) < k
    ]
    extra_c = [
        (k, v_p_int(c_ser[k].b.denominator, 3))
        for k in range(1, N)
        if v_p_int(c_ser[k].b.denominator, 3) < k
    ]
    check(len(extra_r) == 15 and extra_r[0] == (6, 5) and extra_r[-1] == (26, 24), "extra 3-adic cancellations in r_k.b")
    check(len(extra_c) == 15 and extra_c[0] == (6, 5) and extra_c[-1] == (26, 24), "extra 3-adic cancellations in c_k.b")

    # Check specific milestone values
    check(
        r_ser[29].a.denominator == 2 ** (4 * 29 - popcount(29) - 1),
        "r_29.a denominator exact power of 2",
    )
    check(
        r_ser[29].b.denominator == (2 ** (3 * 29 - popcount(29))) * (3 ** 29),
        "r_29.b denominator exact 2^a * 3^b",
    )
    check(
        c_ser[29].a.denominator == 2 ** (29 - popcount(29)),
        "c_29.a denominator exact power of 2",
    )
    check(
        c_ser[29].b.denominator == (2 ** (4 * 29 - popcount(29) - 2)) * (3 ** 29),
        "c_29.b denominator exact 2^a * 3^b",
    )
    check(math.isqrt(25) == 5, "math.isqrt sanity check")

    print("N_TERMS=" + str(N))
    print("TOTAL_EXACT_CHECKS=" + str(total_checks))
    print("DP_DR=" + str(dP_dr))
    print("INV_DP_DR=" + str(expected_inv_dP))
    print("DF_DR=" + str(dF_dr))
    print("INV_DF_DR=" + str(dF_dr.inv()))
    print("V2_R29_A=" + str(v_p_frac(r_ser[29].a, 2)))
    print("V2_R29_B=" + str(v_p_frac(r_ser[29].b, 2)))
    print("V2_C29_A=" + str(v_p_frac(c_ser[29].a, 2)))
    print("V2_C29_B=" + str(v_p_frac(c_ser[29].b, 2)))
    print("EXTRA_V3_R_COUNT=" + str(len(extra_r)))
    print("EXTRA_V3_C_COUNT=" + str(len(extra_c)))
    print("VERIFY_STATUS=PASS")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else None
    run_verification(mode)
