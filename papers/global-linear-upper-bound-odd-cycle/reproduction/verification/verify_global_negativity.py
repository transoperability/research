#!/usr/bin/env python3
"""
Exact rational verifier for:
  "Global Linear Upper Bound on the Odd-Cycle Luce-Mixture Trisecant Curve"

Proves W_*(v) < c_0 * v + c_1 for all v > 1, where
  c_0 = 10 + 4*sqrt(6),   c_1 = -2 - (7/6)*sqrt(6),
by certifying three exact regimes covering t = 1/v in (0, 1]:
  (1) Asymptotic regime t in (0, 1/128] (v >= 128) via tail negativity of
      artanh series terms n >= 3, exact Q(sqrt(6)) curvature alpha_2 < 0,
      and an explicit elementary cubic Taylor bound M * t^3;
  (2) Middle regime t in [1/128, 1/8] (8 <= v <= 128) via monotone adaptive
      dyadic exact rational interval arithmetic on the truncated series S_4(t)
      with tail terms n >= 5 dropped strictly below zero;
  (3) Compact regime t in [1/8, 1] (1 <= v <= 8) via adaptive dyadic exact
      rational interval arithmetic on the (1 - t)-cancelled nonsingular
      algebraic inequality H(sqrt(y_b(t)), t) < 0.

Zero floating-point operations, zero filesystem writes, and zero external
dependencies. Standard library only: fractions, math, sys. Python 3.9+.
"""

from fractions import Fraction
import math
import sys


class Q6:
    """Exact element a + b * sqrt(6) in Q(sqrt(6))."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __eq__(self, other):
        o = other if isinstance(other, Q6) else Q6(other)
        return self.a == o.a and self.b == o.b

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


def sqrt_bounds(x, prec):
    """Return exact rational interval [lo, hi] with lo^2 <= x <= hi^2."""
    if x < 0:
        raise ValueError("negative argument to sqrt_bounds")
    if x == 0:
        return Fraction(0), Fraction(0)
    num = x.numerator * prec * prec
    den = x.denominator
    r_lo = math.isqrt(num // den)
    q_hi = (num + den - 1) // den
    r_hi = math.isqrt(q_hi)
    if r_hi * r_hi < q_hi:
        r_hi += 1
    return Fraction(r_lo, prec), Fraction(r_hi, prec)


def inv_pow_half_bounds(x, k, prec):
    """Exact rational enclosure [lo, hi] of x^(-(2k+1)/2) for x > 0."""
    s_lo, s_hi = sqrt_bounds(x, prec)
    xk = x ** k
    return Fraction(1, 1) / (xk * s_hi), Fraction(1, 1) / (xk * s_lo)


def inv_pow_half_hi(x_lo, k, prec):
    """Exact upper bound on x_lo^(-(2k+1)/2) for x_lo > 0."""
    s_lo, _ = sqrt_bounds(x_lo, prec)
    return Fraction(1, 1) / ((x_lo ** k) * s_lo)


def pos_pow_half_hi(x_hi, k, prec):
    """Exact upper bound on x_hi^((2k+1)/2) for x_hi >= 0."""
    _, s_hi = sqrt_bounds(x_hi, prec)
    return (x_hi ** k) * s_hi


def smul(f, g, N):
    h = [Q6(0)] * N
    for i in range(N):
        if f[i].a == 0 and f[i].b == 0:
            continue
        for j in range(N - i):
            if g[j].a == 0 and g[j].b == 0:
                continue
            h[i + j] = h[i + j] + f[i] * g[j]
    return h


def sinv(f, N):
    g = [Q6(0)] * N
    g[0] = f[0].inv()
    for n in range(1, N):
        s = Q6(0)
        for k in range(1, n + 1):
            s = s + f[k] * g[n - k]
        g[n] = -(s * g[0])
    return g


def ssqrt(f, r0, N):
    g = [Q6(0)] * N
    g[0] = r0
    inv2 = (Q6(2) * r0).inv()
    for n in range(1, N):
        s = Q6(0)
        for k in range(1, n):
            s = s + g[k] * g[n - k]
        g[n] = (f[n] - s) * inv2
    return g


def compute_exact_series(N=4):
    """Exact Q(sqrt(6)) Taylor series of g(y_b(t), t) modulo t^N."""
    c0 = Q6(10, 4)
    c1 = Q6(-2, Fraction(-7, 6))
    y = [c0, c1] + [Q6(0)] * (N - 2)
    A = [Q6(4) * y[i] for i in range(N)]
    A[1] = A[1] - Q6(2)
    B = [Q6(4), Q6(-2)] + [Q6(0)] * (N - 2)
    num_c = [Q6(2) * y[i] for i in range(N)]
    num_c[0] = num_c[0] + Q6(2)
    num_c[1] = num_c[1] - Q6(2)
    den_c = [Q6(4) * y[i] for i in range(N)]
    Cinv = smul(num_c, sinv(den_c, N), N)

    sqrtA = ssqrt(A, Q6(4, 2), N)
    sqrtB = ssqrt(B, Q6(2, 0), N)
    sqrtCinv = ssqrt(Cinv, Q6(4, 1) / Q6(4, 2), N)
    invA = sinv(A, N)
    invB = sinv(B, N)
    inv_sqrtA = sinv(sqrtA, N)
    inv_sqrtB = sinv(sqrtB, N)

    g = [Q6(0)] * N
    pA, pB, pC = inv_sqrtA, inv_sqrtB, sqrtCinv
    for n in range(N):
        coef = Fraction(2 ** n, 2 * n + 1)
        for k in range(n, N):
            g[k] = g[k] + Q6(coef) * (Q6(2) * pA[k - n] + pB[k - n] - pC[k - n])
        if n + 1 < N:
            pA = smul(pA, invA, N)
            pB = smul(pB, invB, N)
            pC = smul(pC, Cinv, N)
    return g


def certify_s4_interval(t_start, t_end, c0_iv, c1_iv, prec, max_depth=18):
    """
    Certify g(y_b(t), t) < 0 on [t_start, t_end] (subset of (0, 1/2]) using the
    monotone upper bound on the truncated series S_4(t).

    Because A(t) and B(t) strictly decrease and C(t) = 2 / (1 + (1-t)/y_b(t))
    strictly increases on [0, 1/2] (since c_0 + c_1 > 0), for every t in [lo, hi]
    we have f_n(t) <= f_n(hi). Whenever f_n(hi) < 0 for n >= 1, multiplying by
    lo^n <= t^n gives t^n f_n(t) <= lo^n f_n(hi). Tail terms n >= 5 are negative
    by the Tail Negativity Lemma.
    """
    c0_lo, c0_hi = c0_iv
    c1_lo, c1_hi = c1_iv
    if c0_lo + c1_lo <= 0:
        raise RuntimeError("Monotonicity requires c_0 + c_1 > 0")
    stack = [(t_start, t_end, 0)]
    count = 0
    max_ub = None
    while stack:
        lo, hi, depth = stack.pop()
        y_hi_lo = c0_lo + c1_lo * hi
        y_hi_hi = c0_hi + c1_hi * hi
        if y_hi_lo <= hi:
            raise RuntimeError("Domain violation y_b(hi) <= hi")
        A_lo = 4 * y_hi_lo - 2 * hi
        B_lo = 4 - 2 * hi
        # C(t) = 4y / (2y + 2 - 2t) = 2 / (1 + (1-t)/y) is increasing in y for t < 1
        C_hi = Fraction(4) * y_hi_hi / (2 * y_hi_hi + 2 - 2 * hi)

        # f_0(hi) upper bound
        _, a0_hi = inv_pow_half_bounds(A_lo, 0, prec)
        _, b0_hi = inv_pow_half_bounds(B_lo, 0, prec)
        c0_term_lo, _ = inv_pow_half_bounds(C_hi, 0, prec)
        ub = 2 * a0_hi + b0_hi - c0_term_lo

        # Terms n = 1..4
        s_a, s_b, s_c = a0_hi, b0_hi, c0_term_lo
        inv_A_lo = Fraction(1, 1) / A_lo
        inv_B_lo = Fraction(1, 1) / B_lo
        inv_C_hi = Fraction(1, 1) / C_hi
        lo_pow = Fraction(1, 1)
        for n in range(1, 5):
            s_a *= inv_A_lo
            s_b *= inv_B_lo
            s_c *= inv_C_hi
            fn_hi = 2 * s_a + s_b - s_c
            if fn_hi >= 0:
                raise RuntimeError(f"Expected f_{n}(hi) < 0 at hi={hi}")
            lo_pow *= lo
            ub += Fraction(2 ** n, 2 * n + 1) * lo_pow * fn_hi

        if ub < 0:
            count += 1
            if max_ub is None or ub > max_ub:
                max_ub = ub
        else:
            if depth >= max_depth:
                return False, count, ub
            mid = (lo + hi) / 2
            stack.append((mid, hi, depth + 1))
            stack.append((lo, mid, depth + 1))
    return True, count, max_ub


def certify_compact_interval(t_start, t_end, c0_iv, c1_iv, prec, max_depth=18):
    """Certify H(sqrt(y_b(t)), t) < 0 on [t_start, t_end] via exact dyadic intervals."""
    c0_lo, c0_hi = c0_iv
    c1_lo, c1_hi = c1_iv
    stack = [(t_start, t_end, 0)]
    count = 0
    max_ub = None
    while stack:
        lo, hi, depth = stack.pop()
        y_lo = c0_lo + c1_lo * hi
        y_hi = c0_hi + c1_hi * lo
        if y_lo - hi <= 0:
            raise RuntimeError("Domain violation y_lo <= hi")
        u_lo, _ = sqrt_bounds(2 * lo, prec)
        _, u_hi = sqrt_bounds(2 * hi, prec)
        _, a_hi = sqrt_bounds(4 * y_hi - 2 * lo, prec)
        _, b_hi = sqrt_bounds(4 - 2 * lo, prec)
        q_lo, _ = sqrt_bounds(2 * y_lo + 2 - 2 * hi, prec)
        w_lo, _ = sqrt_bounds(y_lo - hi, prec)
        r_lo, _ = sqrt_bounds(y_lo, prec)
        ub = (a_hi + u_hi) ** 2 * (b_hi + u_hi) - 4 * w_lo * (2 * r_lo + u_lo * q_lo)
        if ub < 0:
            count += 1
            if max_ub is None or ub > max_ub:
                max_ub = ub
        else:
            if depth >= max_depth:
                return False, count, ub
            mid = (lo + hi) / 2
            stack.append((mid, hi, depth + 1))
            stack.append((lo, mid, depth + 1))
    return True, count, max_ub


def run_verification(neg_mode=None):
    prec = 10 ** 22
    checks = 0

    def ok(cond, msg):
        nonlocal checks
        if not cond:
            print("FAIL:", msg)
            sys.exit(1)
        checks += 1

    # 0. Exact sqrt(6) enclosure and constants
    s6_lo, s6_hi = sqrt_bounds(Fraction(6), prec)
    ok(s6_lo * s6_lo <= 6 <= s6_hi * s6_hi, "sqrt(6) enclosure")
    c0_lo, c0_hi = Fraction(10) + 4 * s6_lo, Fraction(10) + 4 * s6_hi
    c1_lo, c1_hi = Fraction(-2) - Fraction(7, 6) * s6_hi, Fraction(-2) - Fraction(7, 6) * s6_lo
    if neg_mode == "neg1":
        # Perturb c1 downward by 1/2 (false tighter intercept y_b = c0 + (c1 - 1/2) t)
        c1_lo = c1_lo - Fraction(1, 2)
        c1_hi = c1_hi - Fraction(1, 2)

    # 1. Exact Q(sqrt(6)) Taylor expansion of g(y_b(t), t)
    g = compute_exact_series(4)
    ok(g[0] == Q6(0), "g[0] == 0")
    ok(g[1] == Q6(0), "g[1] == 0")
    alpha2_expected = Q6(Fraction(163, 240), Fraction(-1067, 3840))
    ok(g[2] == alpha2_expected, "g[2] == 163/240 - (1067/3840)*sqrt(6)")
    alpha3_expected = Q6(Fraction(-64319, 38400), Fraction(314917, 460800))
    ok(g[3] == alpha3_expected, "g[3] == -64319/38400 + (314917/460800)*sqrt(6)")
    alpha2_hi = Fraction(163, 240) - Fraction(1067, 3840) * s6_lo
    ok(alpha2_hi < Fraction(-145, 100000), "alpha2_hi < -0.00145")

    # 2. Tail negativity lemma: for all t in [0, 1/2], C < B < A and
    #    2*(C/A)^(3/2) + (C/B)^(3/2) < 1, implying f_n(t) < 0 for all n >= 1.
    t_half = Fraction(1, 2)
    y_half_lo = c0_lo + c1_lo * t_half
    y_half_hi = c0_hi + c1_hi * t_half
    A_half_lo = 4 * y_half_lo - 2 * t_half
    B_half_lo = 4 - 2 * t_half
    C_half_hi = Fraction(4) * y_half_hi / (2 * y_half_hi + 2 - 2 * t_half)
    ratio_CA_hi = C_half_hi / A_half_lo
    ratio_CB_hi = C_half_hi / B_half_lo
    ok(ratio_CA_hi < 1, "C/A < 1 on [0, 1/2]")
    ok(ratio_CB_hi < 1, "C/B < 1 on [0, 1/2]")
    tail_lhs_hi = 2 * pos_pow_half_hi(ratio_CA_hi, 1, prec) + pos_pow_half_hi(ratio_CB_hi, 1, prec)
    ok(tail_lhs_hi < 1, "2*(C/A)^(3/2) + (C/B)^(3/2) < 1 on [0, 1/2]")

    # 3. Exact K=2 cubic remainder bound on (0, t0] with t0 = 1/128
    t0 = Fraction(1, 128)
    A0_lo = 4 * c0_lo
    muA_hi = (2 - 4 * c1_lo) / A0_lo
    B0_lo = Fraction(4)
    muB_hi = Fraction(1, 2)
    D0_hi = (c0_hi + 1) / (2 * c0_lo)
    kappa_hi = (c0_hi + c1_hi) / (c0_lo * (c0_lo + 1))
    gamma_hi = (-c1_lo) / c0_lo

    # Complete Leibniz-rule bound for (1/6) |S_2^(3)(xi)| over all xi in [0, t0]:
    #   (1/6) d^3/dt^3 [h_0(t)]        = (1/6) h_0'''(t)
    #   (1/6) d^3/dt^3 [t h_1(t)]      = (1/2) h_1''(t) + (t/6) h_1'''(t)
    #   (1/6) d^3/dt^3 [t^2 h_2(t)]    = h_2'(t) + t h_2''(t) + (t^2/6) h_2'''(t)
    M = Fraction(0)
    for (base0_lo, mu_hi, mult) in [(A0_lo, muA_hi, Fraction(2)), (B0_lo, muB_hi, Fraction(1))]:
        one_m_z0 = 1 - mu_hi * t0
        ok(one_m_z0 > 0, "1 - z0 > 0")
        # n = 0 (p = 1/2): (1/6) h_0'''
        M += mult * inv_pow_half_hi(base0_lo, 0, prec) * Fraction(5, 16) * inv_pow_half_hi(one_m_z0, 3, prec) * (mu_hi ** 3)
        # n = 1 (p = 3/2): (2/3) * [(1/2) h_1'' + (t0/6) h_1''']
        M += mult * Fraction(2, 3) * inv_pow_half_hi(base0_lo, 1, prec) * (
            Fraction(15, 8) * inv_pow_half_hi(one_m_z0, 3, prec) * (mu_hi ** 2)
            + Fraction(35, 16) * t0 * inv_pow_half_hi(one_m_z0, 4, prec) * (mu_hi ** 3)
        )
        # n = 2 (p = 5/2): (4/5) * [h_2' + t0 h_2'' + (t0^2/6) h_2''']
        M += mult * Fraction(4, 5) * inv_pow_half_hi(base0_lo, 2, prec) * (
            Fraction(5, 2) * inv_pow_half_hi(one_m_z0, 3, prec) * mu_hi
            + Fraction(35, 4) * t0 * inv_pow_half_hi(one_m_z0, 4, prec) * (mu_hi ** 2)
            + Fraction(105, 16) * (t0 ** 2) * inv_pow_half_hi(one_m_z0, 5, prec) * (mu_hi ** 3)
        )

    # For C(t)^(-p) = D_0^p * w(t)^p with w(t) = 1 - kappa*t/(1 - gamma*t) in [1 - r0, 1]:
    # |w'| <= k1, |w''| <= k2, |w'''| <= k3 on [0, t0].
    one_m_g0 = 1 - gamma_hi * t0
    ok(one_m_g0 > 0, "1 - gamma*t0 > 0")
    r0 = kappa_hi * t0 / one_m_g0
    ok(0 < r0 < 1, "0 < r0 < 1")
    one_m_r0 = 1 - r0
    k1 = kappa_hi / (one_m_g0 ** 2)
    k2 = 2 * kappa_hi * gamma_hi / (one_m_g0 ** 3)
    k3 = 6 * kappa_hi * (gamma_hi ** 2) / (one_m_g0 ** 4)
    d0_s1 = pos_pow_half_hi(D0_hi, 0, prec)
    d0_s3 = pos_pow_half_hi(D0_hi, 1, prec)
    d0_s5 = pos_pow_half_hi(D0_hi, 2, prec)
    # n = 0 (p = 1/2): (1/6) |g_{1/2}'''|
    M += d0_s1 * (
        Fraction(1, 16) * inv_pow_half_hi(one_m_r0, 2, prec) * (k1 ** 3)
        + Fraction(1, 8) * inv_pow_half_hi(one_m_r0, 1, prec) * k1 * k2
        + Fraction(1, 12) * inv_pow_half_hi(one_m_r0, 0, prec) * k3
    )
    # n = 1 (p = 3/2): (2/3) * [(1/2) |g_{3/2}''| + (t0/6) |g_{3/2}'''|]
    g32_pp = Fraction(3, 4) * inv_pow_half_hi(one_m_r0, 0, prec) * (k1 ** 2) + Fraction(3, 2) * k2
    g32_ppp = (
        Fraction(3, 8) * inv_pow_half_hi(one_m_r0, 1, prec) * (k1 ** 3)
        + Fraction(9, 4) * inv_pow_half_hi(one_m_r0, 0, prec) * k1 * k2
        + Fraction(3, 2) * k3
    )
    M += Fraction(2, 3) * d0_s3 * (Fraction(1, 2) * g32_pp + (t0 / 6) * g32_ppp)
    # n = 2 (p = 5/2): (4/5) * [|g_{5/2}'| + t0 |g_{5/2}''| + (t0^2/6) |g_{5/2}'''|]
    g52_p = Fraction(5, 2) * k1
    g52_pp = Fraction(15, 4) * (k1 ** 2) + Fraction(5, 2) * k2
    g52_ppp = (
        Fraction(15, 8) * inv_pow_half_hi(one_m_r0, 0, prec) * (k1 ** 3)
        + Fraction(45, 4) * k1 * k2
        + Fraction(5, 2) * k3
    )
    M += Fraction(4, 5) * d0_s5 * (g52_p + t0 * g52_pp + (t0 ** 2 / 6) * g52_ppp)
    margin = -alpha2_hi - M * t0
    if neg_mode == "neg2":
        # Deliberately too-large t0 where K=2 bound fails
        t0_test = Fraction(1, 32)
        ok(-alpha2_hi - M * t0_test > 0, "negative control: t0=1/32 fails K=2 bound")
    ok(margin > 0, "Asymptotic margin alpha2 + M*t0 < 0 on (0, 1/128]")

    # 4. Endpoint W_0 root enclosure at t = 1 via H(sqrt(y), 1)
    def H_sign_at_t1(y_val):
        u_lo, u_hi = sqrt_bounds(Fraction(2), prec)
        a_lo, a_hi = sqrt_bounds(4 * y_val - 2, prec)
        b_lo, b_hi = sqrt_bounds(Fraction(2), prec)
        q_lo, q_hi = sqrt_bounds(2 * y_val, prec)
        w_lo, w_hi = sqrt_bounds(y_val - 1, prec)
        r_lo, r_hi = sqrt_bounds(y_val, prec)
        lb = (a_lo + u_lo) ** 2 * (b_lo + u_lo) - 4 * w_hi * (2 * r_hi + u_hi * q_hi)
        ub = (a_hi + u_hi) ** 2 * (b_hi + u_hi) - 4 * w_lo * (2 * r_lo + u_lo * q_lo)
        return lb, ub

    lb_low, _ = H_sign_at_t1(Fraction(145227, 10000))
    _, ub_high = H_sign_at_t1(Fraction(145228, 10000))
    ok(lb_low > 0 and ub_high < 0, "H(sqrt(W_0), 1) brackets W_0 in (14.5227, 14.5228)")

    # 5. Exact rational check of H(sqrt(y_b(t)), t) < 0 at t = 1 (v = 1)
    y1_lo = c0_lo + c1_lo
    y1_hi = c0_hi + c1_hi
    if neg_mode == "neg3":
        # Negative control: test invalid upper bound c0 + c1 - 1/2 (< W_0)
        y1_lo = y1_lo - Fraction(1, 2)
        y1_hi = y1_hi - Fraction(1, 2)
    _, ub_at_1 = H_sign_at_t1(y1_hi)
    ok(ub_at_1 < 0, "H(sqrt(y_b(1)), 1) < 0")

    # 6. Middle regime [1/128, 1/8] via monotone truncated series S_4(t)
    ok_mid, n_mid, ub_mid = certify_s4_interval(
        Fraction(1, 128), Fraction(1, 8), (c0_lo, c0_hi), (c1_lo, c1_hi), prec, max_depth=18
    )
    ok(ok_mid, "Monotone S_4 certification on [1/128, 1/8]")

    # 7. Compact regime [1/8, 1] via nonsingular algebraic inequality H < 0
    ok_c1, n_c1, ub_c1 = certify_compact_interval(
        Fraction(1, 8), Fraction(1, 4), (c0_lo, c0_hi), (c1_lo, c1_hi), prec, max_depth=18
    )
    ok(ok_c1, "Compact H certification on [1/8, 1/4]")
    ok_c2, n_c2, ub_c2 = certify_compact_interval(
        Fraction(1, 4), Fraction(1, 2), (c0_lo, c0_hi), (c1_lo, c1_hi), prec, max_depth=18
    )
    ok(ok_c2, "Compact H certification on [1/4, 1/2]")
    ok_c3, n_c3, ub_c3 = certify_compact_interval(
        Fraction(1, 2), Fraction(1, 1), (c0_lo, c0_hi), (c1_lo, c1_hi), prec, max_depth=18
    )
    ok(ok_c3, "Compact H certification on [1/2, 1]")

    # Format exact decimal approximations using integer arithmetic only
    def fmt_dec(fr, digits=8):
        neg = fr < 0
        val = -fr if neg else fr
        scale = 10 ** digits
        q = (val.numerator * scale) // val.denominator
        ip, fp = divmod(q, scale)
        return ("-" if neg else "") + f"{ip}.{fp:0{digits}d}"

    total_intervals = n_mid + n_c1 + n_c2 + n_c3
    print("GLOBAL_NEGATIVITY_STATUS=PASS")
    print(f"TOTAL_EXACT_CHECKS={checks}")
    print("ASYMPTOTIC_T0=1/128")
    print(f"ALPHA2_HI={fmt_dec(alpha2_hi, 10)}")
    print(f"M_CUBIC_BOUND={fmt_dec(M, 8)}")
    print(f"ASYMPTOTIC_MARGIN={fmt_dec(margin, 10)}")
    print(f"TAIL_RATIO_SUM_AT_HALF={fmt_dec(tail_lhs_hi, 8)}")
    print(f"S4_INTERVALS_1_128_TO_1_8={n_mid}")
    print(f"H_INTERVALS_1_8_TO_1_4={n_c1}")
    print(f"H_INTERVALS_1_4_TO_1_2={n_c2}")
    print(f"H_INTERVALS_1_2_TO_1={n_c3}")
    print(f"TOTAL_INTERVALS={total_intervals}")
    print(f"MAX_S4_UB_1_128_TO_1_8={fmt_dec(ub_mid, 10)}")
    print(f"MAX_H_UB_1_8_TO_1_4={fmt_dec(ub_c1, 10)}")
    print(f"MAX_H_UB_1_4_TO_1_2={fmt_dec(ub_c2, 10)}")
    print(f"MAX_H_UB_1_2_TO_1={fmt_dec(ub_c3, 10)}")
    print(f"UB_AT_T1={fmt_dec(ub_at_1, 8)}")


def main():
    neg_mode = None
    if len(sys.argv) == 3 and sys.argv[1] == "--negative-control":
        neg_mode = sys.argv[2]
        if neg_mode not in ("neg1", "neg2", "neg3"):
            print("Unknown negative control:", neg_mode)
            sys.exit(2)
    elif len(sys.argv) != 1:
        print("Usage: verify_global_negativity.py [--negative-control neg1|neg2|neg3]")
        sys.exit(2)
    run_verification(neg_mode)


if __name__ == "__main__":
    main()
