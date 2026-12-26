#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Exact Quadratic-Field Laurent Expansion and Parity Factorization of the
   Odd-Cycle Luce-Mixture Trisecant Curve"

Zero floating-point operations anywhere in this script.
Uses only Python standard library modules: fractions, math (isqrt only), sys.
"""

from fractions import Fraction
import math
import sys


def isqrt_floor(n):
    if n < 0:
        raise ValueError("negative argument to isqrt_floor")
    return math.isqrt(n)


def sqrt_interval(x, scale=10**24):
    """Return exact rational (lo, hi) with lo <= sqrt(x) <= hi for Fraction x >= 0."""
    p = x.numerator
    q = x.denominator
    s2 = scale * scale
    rad = p * q * s2
    k = isqrt_floor(rad)
    den = q * scale
    lo = Fraction(k, den)
    hi = lo if k * k == rad else Fraction(k + 1, den)
    return lo, hi


def R_interval(x_lo, x_hi, y_lo, y_hi, scale=10**24):
    """Exact rational enclosure of R(x, y) = (K(x,y) + x) / (K(x,y) - y) on [x_lo, x_hi] x [y_lo, y_hi].
    R is strictly decreasing in k = sqrt(xy(x+y-1)) > y, and for fixed k > y it is
    strictly increasing in x and y.
    """
    k_lo, _ = sqrt_interval(x_lo * y_lo * (x_lo + y_lo - 1), scale)
    _, k_hi = sqrt_interval(x_hi * y_hi * (x_hi + y_hi - 1), scale)
    if k_lo <= y_hi:
        raise ValueError("kernel lower bound must exceed y_hi")
    r_lo = (k_hi + x_lo) / (k_hi - y_lo)
    r_hi = (k_lo + x_hi) / (k_lo - y_hi)
    return r_lo, r_hi


def Phi_interval(W_lo, W_hi, v_exact, scale=10**24):
    """Exact rational enclosure of Phi(W, v) = R(W,W)^2 R(v,v) / (R(v,W) R(W,v))."""
    rww_lo, rww_hi = R_interval(W_lo, W_hi, W_lo, W_hi, scale)
    rvv_lo, rvv_hi = R_interval(v_exact, v_exact, v_exact, v_exact, scale)
    rvw_lo, rvw_hi = R_interval(v_exact, v_exact, W_lo, W_hi, scale)
    rwv_lo, rwv_hi = R_interval(W_lo, W_hi, v_exact, v_exact, scale)
    phi_lo = (rww_lo * rww_lo * rvv_lo) / (rvw_hi * rwv_hi)
    phi_hi = (rww_hi * rww_hi * rvv_hi) / (rvw_lo * rwv_lo)
    return phi_lo, phi_hi


class Q6:
    """Exact element a + b * sqrt(6) in Q(sqrt(6)) with Fraction coefficients."""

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

    def inv(self):
        d = self.a * self.a - 6 * self.b * self.b
        if d == 0:
            raise ZeroDivisionError("zero in Q6.inv")
        return Q6(self.a / d, -self.b / d)

    def __truediv__(self, other):
        o = other if isinstance(other, Q6) else Q6(other)
        return self * o.inv()

    def interval(self, scale=10**24):
        s6_lo, s6_hi = sqrt_interval(Fraction(6), scale)
        if self.b >= 0:
            return self.a + self.b * s6_lo, self.a + self.b * s6_hi
        return self.a + self.b * s6_hi, self.a + self.b * s6_lo

    def __repr__(self):
        if self.b == 0:
            return str(self.a)
        sign = "+" if self.b > 0 else "-"
        return f"({self.a} {sign} {abs(self.b)}*sqrt(6))"


def series_inv(f, N):
    g = [Q6(0)] * N
    g[0] = f[0].inv()
    for n in range(1, N):
        s = Q6(0)
        for k in range(1, n + 1):
            s = s + f[k] * g[n - k]
        g[n] = -s * g[0]
    return g


def series_mul(f, g, N):
    h = [Q6(0)] * N
    for i in range(N):
        for j in range(N - i):
            h[i + j] = h[i + j] + f[i] * g[j]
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


def series_pow_int(f, k, N):
    if k == 0:
        r = [Q6(0)] * N
        r[0] = Q6(1)
        return r
    if k < 0:
        return series_pow_int(series_inv(f, N), -k, N)
    res = [Q6(0)] * N
    res[0] = Q6(1)
    base = list(f)
    e = k
    while e > 0:
        if e & 1:
            res = series_mul(res, base, N)
        e >>= 1
        if e:
            base = series_mul(base, base, N)
    return res


def eval_G_series(r_ser, N, q0=Q6(4, 1)):
    """Evaluate G(r(t), t) = log Phi(r(t)^2/t, 1/t) / (sqrt(2*t)) modulo t^N in Q(sqrt(6))."""
    r2 = series_mul(r_ser, r_ser, N)
    two_r2_p2 = [Q6(2) * r2[i] for i in range(N)]
    two_r2_p2[0] = two_r2_p2[0] + Q6(2)
    q_ser = series_sqrt_with_root(two_r2_p2, q0, N)

    def shift_t(f):
        return [Q6(0)] + f[: N - 1]

    inv_r = series_inv(r_ser, N)
    inv_r2 = series_mul(inv_r, inv_r, N)
    inv_q = series_inv(q_ser, N)
    inv_q2 = series_mul(inv_q, inv_q, N)
    inv_qr = series_mul(inv_q, inv_r, N)

    def one_minus_pow(u, alpha_half):
        res = [Q6(0)] * N
        res[0] = Q6(1)
        term = [Q6(0)] * N
        term[0] = Q6(1)
        for n in range(1, N):
            term = series_mul(term, u, N)
            coef = Q6(1)
            for m in range(n):
                coef = coef * (alpha_half - Q6(m))
            fact = Q6(1)
            for m in range(1, n + 1):
                fact = fact * Q6(m)
            sgn = Q6(-1) if (n % 2 == 1) else Q6(1)
            c = coef * sgn / fact
            for i in range(N):
                res[i] = res[i] + c * term[i]
        return res

    u_AA = [Q6(Fraction(1, 2)) * x for x in shift_t(inv_r2)]
    u_11 = [Q6(0)] * N
    u_11[1] = Q6(Fraction(1, 2))
    u_1A = [Q6(2) * x for x in shift_t(inv_q2)]

    G = [Q6(0)] * N
    for j in range(N):
        m = 2 * j + 1
        alpha = Q6(Fraction(-m, 2))
        inv_m = Q6(Fraction(1, m))
        fac_AA = Q6(Fraction(2, 2**j))
        fac_11 = Q6(Fraction(1, 2**j))
        fac_1A = Q6(2 ** (j + 1))

        t1 = series_mul(
            [fac_AA * x for x in series_pow_int(inv_r, m, N)],
            one_minus_pow(u_AA, alpha),
            N,
        )
        t2 = [fac_11 * x for x in one_minus_pow(u_11, alpha)]
        r2m = series_pow_int(r2, m, N)
        r2m[0] = r2m[0] + Q6(1)
        t3 = series_mul(
            [fac_1A * x for x in series_mul(r2m, series_pow_int(inv_qr, m, N), N)],
            one_minus_pow(u_1A, alpha),
            N,
        )
        for i in range(N - j):
            G[i + j] = G[i + j] + inv_m * (t1[i] + t2[i] - t3[i])
    return G


def run_verification(neg_mode=None):
    total_checks = 0

    def check(cond, msg):
        nonlocal total_checks
        if not cond:
            sys.stderr.write("CHECK_FAILED: " + msg + "\n")
            sys.exit(1)
        total_checks += 1

    # 1. Leading algebraic identities and double denesting
    r0 = Q6(2, 1)
    q0 = Q6(4, 1)
    A0 = r0 * r0
    check(A0 == Q6(10, 4), "r0^2 == 10 + 4*sqrt(6)")
    check(r0 * r0 - Q6(4) * r0 - Q6(2) == Q6(0), "r0 satisfies r^2 - 4r - 2 = 0")
    check(q0 == r0 + Q6(2), "q0 == r0 + 2")
    check(q0 * q0 == Q6(2) * (A0 + Q6(1)), "q0^2 == 2*(A0 + 1)")
    # Derivative dG1/dr at (r0, q0)
    G1_prime = (q0 - Q6(2) * r0) / (r0 * q0)
    expected_G1p = Q6(Fraction(-9, 5), Fraction(7, 10))
    check(G1_prime == expected_G1p, "G1'(r0) exact value")
    check(G1_prime == Q6(0, -1) / (r0 * q0), "G1'(r0) == -sqrt(6)/(r0*q0)")
    check(G1_prime.interval()[1] < 0, "G1'(r0) < 0 strictly")

    # 2. Exact Q(sqrt(6)) recursion for r_0..r_4 and c_0..c_4
    N = 5
    r_ser = [Q6(0)] * N
    r_ser[0] = r0
    for k in range(1, N):
        g_cur = eval_G_series(r_ser, N)
        r_ser[k] = -g_cur[k] / G1_prime

    # Residual check
    g_res = eval_G_series(r_ser, N)
    for k in range(N):
        check(g_res[k] == Q6(0), f"G residual [{k}] == 0")

    W_ser = series_mul(r_ser, r_ser, N)
    expected_c = [
        Q6(10, 4),
        Q6(-2, Fraction(-7, 6)),
        Q6(Fraction(-1, 2), Fraction(23, 288)),
        Q6(Fraction(3, 2), Fraction(-4447, 6912)),
        Q6(Fraction(-61, 8), Fraction(2059147, 663552)),
    ]
    if neg_mode == "neg1":
        expected_c[1] = Q6(-2, Fraction(-7, 5))  # corrupted c_1
    for k in range(N):
        check(W_ser[k] == expected_c[k], f"c_{k} exact match in Q(sqrt(6))")

    # 3. Verify r_ser matches expected closed forms for r_0..r_4
    check(r_ser[0] == Q6(2, 1), "r_0")
    check(r_ser[1] == (expected_c[1] / (Q6(2) * r0)), "r_1 consistency")

    # 4. Sign checks on c_0..c_4
    check(expected_c[0].interval()[0] > 19, "c_0 > 19")
    check(expected_c[1].interval()[1] < Fraction(-485, 100), "c_1 < -4.85")
    check(expected_c[2].interval()[1] < Fraction(-30, 100), "c_2 < -0.30")
    check(expected_c[3].interval()[1] < Fraction(-7, 100), "c_3 < -0.07")
    check(expected_c[4].interval()[1] < Fraction(-2, 100), "c_4 < -0.02")

    # 5. Exact rational certification of W_*(v) < c_0*v + c_1 at v = 2, 10, 100, 1000
    # Since Phi(W, v) is strictly decreasing in W, Phi(W_hi, v) < 1 implies W_*(v) < W_hi.
    for v_int in [2, 10, 100, 1000]:
        v = Fraction(v_int)
        c0_lo, c0_hi = expected_c[0].interval()
        c1_lo, c1_hi = expected_c[1].interval()
        aff_lo = c0_lo * v + c1_lo
        aff_hi = c0_hi * v + c1_hi
        phi_lo, phi_hi = Phi_interval(aff_lo, aff_hi, v)
        if neg_mode == "neg2" and v_int == 100:
            check(phi_lo > 1, "deliberate negative test: false lower bound")
        check(phi_hi < 1, f"Phi(c0*v + c1, {v_int}) < 1 certifies W_*({v_int}) < c0*v + c1")

    # 6. Exact rational certification of Laurent partial sum bracketing at v = 100
    # At v = 100, W_4(100) = sum_{k=0}^4 c_k * 100^{1-k} should bracket W_*(100) within 1e-8.
    v100 = Fraction(100)
    w4_lo = Fraction(0)
    w4_hi = Fraction(0)
    for k in range(5):
        lo_k, hi_k = expected_c[k].interval()
        pow_v = v100 ** (1 - k)
        w4_lo += lo_k * pow_v
        w4_hi += hi_k * pow_v
    eps = Fraction(1, 10**8)
    _, phi_hi_plus = Phi_interval(w4_hi + eps, w4_hi + eps, v100)
    phi_lo_minus, _ = Phi_interval(w4_lo - eps, w4_lo - eps, v100)
    check(phi_lo_minus > 1 and phi_hi_plus < 1, "W_*(100) within 1e-8 of W_4(100)")
    if neg_mode == "neg3":
        check(phi_hi_plus > 1, "deliberate negative test: flipped bracket sign")

    print("TOTAL_EXACT_CHECKS=" + str(total_checks))
    print("C0=" + str(expected_c[0]))
    print("C1=" + str(expected_c[1]))
    print("C2=" + str(expected_c[2]))
    print("C3=" + str(expected_c[3]))
    print("C4=" + str(expected_c[4]))
    print("G1_PRIME=" + str(G1_prime))
    print("VERIFY_STATUS=PASS")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else None
    run_verification(mode)
