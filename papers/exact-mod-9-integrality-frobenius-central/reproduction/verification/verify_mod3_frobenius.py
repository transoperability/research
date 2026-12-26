#!/usr/bin/env python3
"""
Exact rational and modular verifier for:
  "Exact Mod-9 Integrality and a Frobenius Central-Binomial Congruence
   for the Odd-Cycle Luce-Mixture Laurent Tower"

Certifies unconditionally (via exact polynomial arithmetic in (Z/9Z)[pi][y,z,s])
and to order N = 40 (0 <= k <= 39) in Q(sqrt(6))[[t]]/(t^40):
  (1) Exact mod-9 identity F(2 + pi*y + 3*z, a, b, 3*s) ==
        3*(1 - s - y^2) + 3*pi*y*(y^2 - (1 - s) - z)  (mod 9),
      where pi = sqrt(6), pi^2 = 6 = -3 (mod 9);
  (2) Exact Frobenius power-series identity in F_3[[s]] mod s^40:
        ((1 + s + s^2) * sum_m C(2m, m) s^{3m})^2 == 1 - s  (mod 3, s^40);
  (3) Exact Laurent tower F(r(t), a(t), b(t), t) == 0 mod t^40;
  (4) Mod-9 vanishing: 3^k * r_k^(a) == 0 (mod 9) for 1 <= k <= 39,
      3 * c_1^(a) == 3 (mod 9), and 3^k * c_k^(a) == 0 (mod 9) for 2 <= k <= 39;
  (5) Mod-3 central-binomial block-constancy law for 0 <= k <= 39:
        3^k * r_k^(b) == 3^k * c_k^(b) == 3^k * q_k^(b) == -3^k * a_k^(b)
                      == C(2*floor(k/3), floor(k/3))  (mod 3);
  (6) Exact 3-adic valuation check v_3(r_k^(b)) = -k on all base-3 {0,1}-digit
      blocks floor(k/3), and full Kummer law across 0 <= k <= 39.

Zero floating-point operations, zero assertions, zero filesystem writes.
Standard library only: fractions, math, sys. Python 3.9+.
"""

from fractions import Fraction
import math
import sys


class Z9PiPoly:
    """Exact polynomial in (y, z, s) over (Z/9Z)[pi]/(pi^2 - 6)."""

    __slots__ = ("a", "b")

    def __init__(self, a=None, b=None):
        self.a = {k: v % 9 for k, v in (a or {}).items() if v % 9 != 0}
        self.b = {k: v % 9 for k, v in (b or {}).items() if v % 9 != 0}

    @staticmethod
    def _add_d(d1, d2, sgn=1):
        res = dict(d1)
        for k, v in d2.items():
            nv = (res.get(k, 0) + sgn * v) % 9
            if nv == 0:
                res.pop(k, None)
            else:
                res[k] = nv
        return res

    @staticmethod
    def _mul_d(d1, d2):
        res = {}
        for (i1, z1, j1), v1 in d1.items():
            for (i2, z2, j2), v2 in d2.items():
                k = (i1 + i2, z1 + z2, j1 + j2)
                nv = (res.get(k, 0) + v1 * v2) % 9
                if nv == 0:
                    res.pop(k, None)
                else:
                    res[k] = nv
        return res

    def __add__(self, o):
        return Z9PiPoly(self._add_d(self.a, o.a, 1), self._add_d(self.b, o.b, 1))

    def __sub__(self, o):
        return Z9PiPoly(self._add_d(self.a, o.a, -1), self._add_d(self.b, o.b, -1))

    def __mul__(self, o):
        aa = self._add_d(
            self._mul_d(self.a, o.a),
            {k: (6 * v) % 9 for k, v in self._mul_d(self.b, o.b).items()},
            1,
        )
        bb = self._add_d(self._mul_d(self.a, o.b), self._mul_d(self.b, o.a), 1)
        return Z9PiPoly(aa, bb)

    def is_zero(self):
        return len(self.a) == 0 and len(self.b) == 0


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


def mod_m(fr, m):
    return (fr.numerator * pow(fr.denominator, -1, m)) % m


def vp(fr, p):
    if fr == 0:
        return None
    n = abs(fr.numerator)
    d = fr.denominator
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    return e


def base3_no_two(m):
    if m == 0:
        return True
    while m > 0:
        if m % 3 == 2:
            return False
        m //= 3
    return True


def run_verification(neg_mode=None):
    N = 40
    checks = 0

    def ok(cond, msg):
        nonlocal checks
        if not cond:
            print("FAIL:", msg)
            sys.exit(1)
        checks += 1

    # (1) Symbolic mod-9 polynomial identity in (Z/9Z)[pi][y, z, s]
    C = lambda c: Z9PiPoly({(0, 0, 0): c}, {})
    Y = Z9PiPoly({(1, 0, 0): 1}, {})
    Z = Z9PiPoly({(0, 1, 0): 1}, {})
    S = Z9PiPoly({(0, 0, 1): 1}, {})
    PI = Z9PiPoly({}, {(0, 0, 0): 1})

    r_sym = C(2) + PI * Y + C(3) * Z
    r2_sym = r_sym * r_sym
    a2_sym = C(4) * r2_sym - C(6) * S
    a_sym = C(2) * r_sym - C(3) * S * (C(1) + PI * Y)
    b_sym = C(2) + C(3) * S

    ok((a_sym * a_sym - a2_sym).is_zero(), "a^2 == 4*r^2 - 6*s (mod 9)")
    ok((b_sym * b_sym - (C(4) - C(6) * S)).is_zero(), "b^2 == 4 - 6*s (mod 9)")

    L1_sym = C(2) * r2_sym + C(2) - C(6) * S
    L2_sym = a2_sym * b_sym + C(6) * S * (C(2) * a_sym + b_sym)
    LHS_sym = L1_sym * L2_sym * L2_sym

    R1_sym = C(4) * r2_sym
    R2_sym = a2_sym + C(2) * a_sym * b_sym + C(6) * S
    RHS_sym = R1_sym * R2_sym * R2_sym

    F_sym = LHS_sym - RHS_sym
    z_sign = C(1) if neg_mode == "neg1" else C(-1)
    target_sym = C(3) * (C(1) - S - Y * Y) + C(3) * PI * Y * (Y * Y - (C(1) - S) + z_sign * Z)
    ok((F_sym - target_sym).is_zero(), "exact mod-9 identity for F(2+pi*y+3*z, a, b, 3*s)")

    # (2) Exact Frobenius power-series identity in F_3[[s]] mod s^40
    y_frob = [math.comb(2 * (k // 3), k // 3) % 3 for k in range(N)]
    y_frob_sq = [0] * N
    for i in range(N):
        for j in range(N - i):
            y_frob_sq[i + j] = (y_frob_sq[i + j] + y_frob[i] * y_frob[j]) % 3
    expected_sq = [1, 2] + [0] * (N - 2)
    ok(y_frob_sq == expected_sq, "y_frob(s)^2 == 1 - s in F_3[[s]]/(s^40)")

    # (3) Exact Laurent tower computation over Q(sqrt(6)) to order N = 40
    r0 = Q6(2, 1)
    inv_dP = Q6(Fraction(3, 16), Fraction(-1, 12))
    r = [Q6(0)] * N
    r[0] = r0
    b_poly = [Q6(4), Q6(-2)] + [Q6(0)] * (N - 2)
    b = ssqrt(b_poly, Q6(2), N)

    for k in range(1, N):
        m = k + 1
        rt = r[:k] + [Q6(0)]
        r2 = smul(rt, rt, m)
        a2 = [Q6(4) * x for x in r2]
        a2[1] = a2[1] - Q6(2)
        q2 = [Q6(2) * x for x in r2]
        q2[0] = q2[0] + Q6(2)
        q2[1] = q2[1] - Q6(2)
        a = ssqrt(a2, Q6(4, 2), m)
        q = ssqrt(q2, Q6(4, 1), m)
        ab = smul(a, b[:m], m)
        t1 = smul([Q6(2) * x for x in rt], [a2[i] + Q6(2) * ab[i] for i in range(m)], m)
        t2 = smul(q, smul(a2, b[:m], m), m)
        t3 = [Q6(2) * rt[i] - smul(q, [Q6(2) * a[j] + b[j] for j in range(m)], m)[i] for i in range(m)]
        Pk = t1[k] - t2[k] + Q6(2) * t3[k - 1]
        r[k] = -(Pk * inv_dP)

    c = smul(r, r, N)
    a2 = [Q6(4) * x for x in c]
    a2[1] = a2[1] - Q6(2)
    q2 = [Q6(2) * x for x in c]
    q2[0] = q2[0] + Q6(2)
    q2[1] = q2[1] - Q6(2)
    a = ssqrt(a2, Q6(4, 2), N)
    q = ssqrt(q2, Q6(4, 1), N)

    # Cross-check F(r(t), a(t), b(t), t) == 0 mod t^40
    L1 = [Q6(2) * x for x in c]
    L1[0] = L1[0] + Q6(2)
    L1[1] = L1[1] - Q6(2)
    a2b = smul(a2, b, N)
    two_a_p_b = [Q6(2) * a[i] + b[i] for i in range(N)]
    L2 = [a2b[i] + (Q6(2) * two_a_p_b[i - 1] if i >= 1 else Q6(0)) for i in range(N)]
    LHS = smul(L1, smul(L2, L2, N), N)
    R1 = [Q6(4) * x for x in c]
    ab = smul(a, b, N)
    R2 = [a2[i] + Q6(2) * ab[i] + (Q6(2) if i == 1 else Q6(0)) for i in range(N)]
    RHS = smul(R1, smul(R2, R2, N), N)
    ok(all(LHS[k] == RHS[k] for k in range(N)), "F(r, a, b, t) == 0 mod t^40")

    # (4) & (5) & (6) Exact mod-9, mod-3, and Kummer 3-adic checks
    nonzero_blocks = 0
    zero_blocks = 0
    for k in range(N):
        scale = 3 ** k
        m = k // 3
        exp_mod3 = math.comb(2 * m, m) % 3
        if neg_mode == "neg2" and k == 12:
            exp_mod3 = (exp_mod3 + 1) % 3

        # Mod-9 vanishing of rational parts
        if k == 0:
            ok(mod_m(scale * r[k].a, 9) == 2, "r_0^(a) == 2 (mod 9)")
            ok(mod_m(scale * c[k].a, 9) == 1, "c_0^(a) == 1 (mod 9)")
        elif k == 1:
            ok(mod_m(scale * r[k].a, 9) == 0, "3*r_1^(a) == 0 (mod 9)")
            exp_c1 = 0 if neg_mode == "neg3" else 3
            ok(mod_m(scale * c[k].a, 9) == exp_c1, "3*c_1^(a) == 3 (mod 9)")
        else:
            ok(mod_m(scale * r[k].a, 9) == 0, f"3^{k}*r_{k}^(a) == 0 (mod 9)")
            ok(mod_m(scale * c[k].a, 9) == 0, f"3^{k}*c_{k}^(a) == 0 (mod 9)")

        # Mod-3 Frobenius central-binomial law on all four sqrt(6) towers
        ok(mod_m(scale * r[k].b, 3) == exp_mod3, f"3^{k}*r_{k}^(b) mod 3")
        ok(mod_m(scale * c[k].b, 3) == exp_mod3, f"3^{k}*c_{k}^(b) mod 3")
        ok(mod_m(scale * q[k].b, 3) == exp_mod3, f"3^{k}*q_{k}^(b) mod 3")
        ok(mod_m(-scale * a[k].b, 3) == exp_mod3, f"-3^{k}*a_{k}^(b) mod 3")

        # Exact 3-adic valuation checks
        v3_rb = vp(r[k].b, 3)
        v3_kummer = -k + vp(Fraction(math.comb(2 * m, m)), 3)
        ok(v3_rb == v3_kummer, f"v3(r_{k}^(b)) Kummer")
        if base3_no_two(m):
            ok(v3_rb == -k, f"v3(r_{k}^(b)) == -k on digit-{{0,1}} block")
            nonzero_blocks += 1
        else:
            ok(v3_rb > -k, f"v3(r_{k}^(b)) > -k on digit-2 block")
            zero_blocks += 1

    print("MOD3_FROBENIUS_STATUS=PASS")
    print(f"ORDER_N={N}")
    print(f"TOTAL_EXACT_CHECKS={checks}")
    print("MOD9_SYMBOLIC_IDENTITY=VERIFIED")
    print("FROBENIUS_SQUARED_MOD3=VERIFIED")
    print("MOD9_R_A_VANISHING=39/39")
    print("MOD9_C_A_LAW=40/40")
    print("MOD3_BLOCK_CONSTANCY=40/40")
    print(f"NONZERO_DIGIT01_INDICES={nonzero_blocks}")
    print(f"ZERO_DIGIT2_INDICES={zero_blocks}")
    print(f"R1_A_VAL={r[1].a.numerator}/{r[1].a.denominator}")
    print(f"C1_A_VAL={c[1].a.numerator}/{c[1].a.denominator}")
    print(f"V3_R39_B={vp(r[39].b, 3)}")


def main():
    neg_mode = None
    if len(sys.argv) == 3 and sys.argv[1] == "--negative-control":
        neg_mode = sys.argv[2]
        if neg_mode not in ("neg1", "neg2", "neg3"):
            print("Unknown negative control:", neg_mode)
            sys.exit(2)
    elif len(sys.argv) != 1:
        print("Usage: verify_mod3_frobenius.py [--negative-control neg1|neg2|neg3]")
        sys.exit(2)
    run_verification(neg_mode)


if __name__ == "__main__":
    main()
