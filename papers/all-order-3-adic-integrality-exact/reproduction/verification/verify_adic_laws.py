#!/usr/bin/env python3
"""
Exact rational verifier for:
  "All-Order 3-Adic Integrality, Exact 2-Adic Coupling, Mod-8 Periodicity,
   and a 3-Adic Kummer Law for the Odd-Cycle Luce-Mixture Laurent Tower"

Certifies to order N = 40 (0 <= k <= 39):
  (1) Ramified 3-adic Hensel integrality: r(3*sigma) in r_0 + sqrt(6)*sigma*Z_3[sqrt(6)][[sigma]],
      verifying v_pi(3^k * r_k) >= 1 and v_3(r_k^(a)) >= -k+1, v_3(r_k^(b)) >= -k;
  (2) Exact binary-carry coupling of c_k^(b) from r_k^(a) and r_k^(b);
  (3) All 8 exact 2-adic valuation laws (r_a, r_b, c_a, c_b, a_a, a_b, q_a, q_b);
  (4) Both exact mod-8 period-4 congruence laws for 16^k*c_k^(b)/(4*C(2k,k))
      and 16^k*r_k^(a)/(2*C(2k,k));
  (5) Exact 3-adic Kummer law v_3(r_k^(b)) = -k + v_3(C(2*floor(k/3), floor(k/3))),
      the single extra cancellation in c_16^(b) (-13 vs -14), and v_3 >= 0 for r_k^(a), c_k^(a).

Zero floating-point operations, zero assertions, zero filesystem writes.
Standard library only: fractions, math, sys. Python 3.9+.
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


def s2(k):
    return bin(k).count("1")


def mod8(fr):
    return (fr.numerator * pow(fr.denominator, -1, 8)) % 8


def run_verification(neg_mode=None):
    N = 40
    checks = 0

    def ok(cond, msg):
        nonlocal checks
        if not cond:
            print("FAIL:", msg)
            sys.exit(1)
        checks += 1

    # Base constants and unit derivative checks
    r0 = Q6(2, 1)
    ok(r0.norm() == Fraction(-2), "N(r_0) == -2")
    dF = Q6(128) * r0 * r0 * r0 * r0 * Q6(0, 1)
    ok(dF == Q6(61440, 25088), "128*r_0^4*sqrt(6) == 61440 + 25088*sqrt(6)")
    ok(dF.norm() == Fraction(-(2 ** 19) * 3), "N(dF) == -2^19 * 3")
    inv_dF = dF.inv()
    ok(inv_dF == Q6(Fraction(-5, 128), Fraction(49, 3072)), "inv_dF exact")

    # Compute exact Laurent tower r(t) via P(r, t) = 0 to order N = 40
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

    # Cross-check F(r(t), a(t), b(t), t) == 0 mod t^N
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

    # Exact valuations and new laws for 1 <= k <= N-1
    extra_cb_diff = []
    for k in range(1, N):
        sk = s2(k)
        # 1. All 8 exact 2-adic valuation laws
        ok(vp(r[k].a, 2) == -(4 * k - sk - 1), f"v2(r_{k}^(a))")
        ok(vp(r[k].b, 2) == -(3 * k - sk), f"v2(r_{k}^(b))")
        ok(vp(c[k].b, 2) == -(4 * k - sk - 2), f"v2(c_{k}^(b))")
        if k == 1:
            ok(vp(c[k].a, 2) == 1, "v2(c_1^(a)) == 1")
        else:
            exp_ca = -(k - sk)
            if neg_mode == "neg3" and k == 12:
                exp_ca += 1
            ok(vp(c[k].a, 2) == exp_ca, f"v2(c_{k}^(a))")
        ok(vp(a[k].a, 2) == -(3 * k - sk - 2), f"v2(a_{k}^(a))")
        ok(vp(a[k].b, 2) == -(4 * k - sk - 1), f"v2(a_{k}^(b))")
        ok(vp(q[k].a, 2) == -(4 * k - sk - 2), f"v2(q_{k}^(a))")
        ok(vp(q[k].b, 2) == -(2 * k - sk), f"v2(q_{k}^(b))")

        # 2. Both exact mod-8 period-4 congruence laws
        cb_binom = math.comb(2 * k, k)
        cb_s = (Fraction(16) ** k) * c[k].b / (4 * cb_binom)
        exp_cb_mod8 = (2 * k + 1) % 8
        if neg_mode == "neg1" and k == 7:
            exp_cb_mod8 = (exp_cb_mod8 + 2) % 8
        ok(mod8(cb_s) == exp_cb_mod8, f"mod8 c_{k}^(b)")

        ra_s = (Fraction(16) ** k) * r[k].a / (2 * cb_binom)
        exp_ra_mod8 = 5 if (((k - 1) // 2) % 2 == 0) else 1
        ok(mod8(ra_s) == exp_ra_mod8, f"mod8 r_{k}^(a)")

        # 3. 3-adic Kummer law & non-negative rational denominators
        v3_ra = vp(r[k].a, 3)
        v3_ca = vp(c[k].a, 3)
        v3_rb = vp(r[k].b, 3)
        v3_cb = vp(c[k].b, 3)
        ok(v3_ra is None or v3_ra >= 0, f"v3(r_{k}^(a)) >= 0")
        ok(v3_ca is None or v3_ca >= 0, f"v3(c_{k}^(a)) >= 0")
        m = k // 3
        v3_kummer = -k + vp(Fraction(math.comb(2 * m, m)), 3)
        if neg_mode == "neg2" and k == 15:
            v3_kummer -= 1
        ok(v3_rb == v3_kummer, f"v3(r_{k}^(b)) Kummer law")
        ok(v3_cb >= -k, f"v3(c_{k}^(b)) >= -k")
        if v3_cb != v3_rb:
            extra_cb_diff.append((k, v3_cb, v3_rb))

        # 4. Ramified 3-adic Hensel check: v_pi(3^k * r_k) >= 1
        vpi_ra = 2 * (k + v3_ra) if v3_ra is not None else 999
        vpi_rb = 2 * (k + v3_rb) + 1 if v3_rb is not None else 999
        ok(min(vpi_ra, vpi_rb) >= 1, f"v_pi(3^{k}*r_{k}) >= 1")

    ok(extra_cb_diff == [(16, -13, -14)], "single extra c_k^(b) 3-adic cancellation at k=16")

    # Summary statistics for reproducibility
    def fmt_q(fr):
        return f"{fr.numerator}/{fr.denominator}"

    print("ADIC_LAWS_STATUS=PASS")
    print(f"ORDER_N={N}")
    print(f"TOTAL_EXACT_CHECKS={checks}")
    print("TWO_ADIC_LAWS_VERIFIED=8/8")
    print("MOD8_LAWS_VERIFIED=2/2")
    print("KUMMER_3ADIC_RB=39/39")
    print(f"EXTRA_CB_VS_RB_DIFF={extra_cb_diff}")
    print(f"V3_R39_B={vp(r[39].b, 3)}")
    print(f"V2_R39_A={vp(r[39].a, 2)}")
    print(f"V2_R39_B={vp(r[39].b, 2)}")
    print(f"V2_C39_A={vp(c[39].a, 2)}")
    print(f"V2_C39_B={vp(c[39].b, 2)}")
    print(f"V2_A39_A={vp(a[39].a, 2)}")
    print(f"V2_A39_B={vp(a[39].b, 2)}")
    print(f"V2_Q39_A={vp(q[39].a, 2)}")
    print(f"V2_Q39_B={vp(q[39].b, 2)}")


def main():
    neg_mode = None
    if len(sys.argv) == 3 and sys.argv[1] == "--negative-control":
        neg_mode = sys.argv[2]
        if neg_mode not in ("neg1", "neg2", "neg3"):
            print("Unknown negative control:", neg_mode)
            sys.exit(2)
    elif len(sys.argv) != 1:
        print("Usage: verify_adic_laws.py [--negative-control neg1|neg2|neg3]")
        sys.exit(2)
    run_verification(neg_mode)


if __name__ == "__main__":
    main()
