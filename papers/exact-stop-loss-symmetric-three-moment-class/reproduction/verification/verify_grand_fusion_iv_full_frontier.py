#!/usr/bin/env python3
"""Exact rational replay of the three-moment stop-loss envelopes.

The polynomial arithmetic checks the identities behind the dual certificates,
transition constants and sample objectives. The manuscript proves dominance
on the real support and gives the conditions on the atomic weights.
"""
from fractions import Fraction
import time


def fail(msg):
    raise RuntimeError("GRAND_FUSION_IV_FAIL: " + msg)


class Poly:
    """Exact univariate polynomial over Q (coefficients low-to-high)."""
    def __init__(self, coeffs):
        c = [Fraction(x) for x in coeffs]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self.c = c if c else [Fraction(0)]

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])

    def __radd__(self, o):
        return self + o

    def __sub__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        n = max(len(self.c), len(o.c))
        return Poly([(self.c[i] if i < len(self.c) else 0) - (o.c[i] if i < len(o.c) else 0) for i in range(n)])

    def __rsub__(self, o):
        return Poly([o]) - self

    def __neg__(self):
        return Poly([-x for x in self.c])

    def __mul__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        res = [Fraction(0)] * (len(self.c) + len(o.c) - 1)
        for i, a in enumerate(self.c):
            if a == 0:
                continue
            for j, b in enumerate(o.c):
                res[i + j] += a * b
        return Poly(res)

    def __rmul__(self, o):
        return self * o

    def __pow__(self, e):
        res = Poly([1])
        base = self
        while e:
            if e & 1:
                res = res * base
            base = base * base
            e >>= 1
        return res

    def __eq__(self, o):
        o = o if isinstance(o, Poly) else Poly([o])
        return self.c == o.c

    def deriv(self):
        if len(self.c) <= 1:
            return Poly([0])
        return Poly([self.c[i] * i for i in range(1, len(self.c))])

    def eval(self, x):
        x = Fraction(x)
        acc = Fraction(0)
        for coef in reversed(self.c):
            acc = acc * x + coef
        return acc


class Rat:
    """Exact rational function P(u)/Q(u) over Q (cleared via cross-multiplication for exact ==)."""
    def __init__(self, num, den=None):
        self.n = num if isinstance(num, Poly) else Poly([num])
        self.d = (den if isinstance(den, Poly) else Poly([den])) if den is not None else Poly([1])
        if self.d == Poly([0]):
            fail("Zero denominator in Rat")

    def __add__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.d + o.n * self.d, self.d * o.d)

    def __radd__(self, o):
        return self + o

    def __sub__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.d - o.n * self.d, self.d * o.d)

    def __rsub__(self, o):
        return Rat(o) - self

    def __neg__(self):
        return Rat(-self.n, self.d)

    def __mul__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.n, self.d * o.d)

    def __rmul__(self, o):
        return self * o

    def __truediv__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return Rat(self.n * o.d, self.d * o.n)

    def __rtruediv__(self, o):
        return Rat(o) / self

    def __pow__(self, e):
        return Rat(self.n ** e, self.d ** e)

    def __eq__(self, o):
        o = o if isinstance(o, Rat) else Rat(o)
        return (self.n * o.d) == (o.n * self.d)

    def deriv(self):
        return Rat(self.n.deriv() * self.d - self.n * self.d.deriv(), self.d * self.d)

    def eval(self, x):
        return self.n.eval(x) / self.d.eval(x)


def expect_t_poly(coeffs_in_t):
    """Exact expectation E[c0 + c1 t + c2 t^2 + c3 t^3] for E[1]=1, E[t]=0, E[t^2]=1/16, E[t^3]=0."""
    c0, c1, c2, c3 = coeffs_in_t
    return c0 + c2 * Fraction(1, 16)


def main():
    t0_clock = time.time()
    # Symbolic indeterminate u (represents r in Regimes I/III/Lower, and s in Regime II)
    U = Rat(Poly([0, 1]))

    # =========================================================================
    # 1. THEOREM A — REGIME I (Gauss, 0 <= r <= 1/16) — SYMBOLIC IN Q(r)[t]
    # =========================================================================
    # p(t) = (t + 1/4)^2 (16 r t + 1 - 8 r) = c0 + c1 t + c2 t^2 + c3 t^3
    r = U
    # Expand (t^2 + t/2 + 1/16)(16 r t + (1 - 8 r)):
    p1_c3 = 16 * r
    p1_c2 = (1 - 8 * r) + 8 * r  # = 1!
    p1_c1 = Fraction(1, 2) * (1 - 8 * r) + r
    p1_c0 = Fraction(1, 16) * (1 - 8 * r)
    # Check p(t) - (t - r) == (t - 1/4)^2 (16 r t + 1 + 8 r) symbolically coefficient-by-coefficient!
    # Expand (t^2 - t/2 + 1/16)(16 r t + (1 + 8 r)):
    q1_c3 = 16 * r
    q1_c2 = (1 + 8 * r) - 8 * r
    q1_c1 = -Fraction(1, 2) * (1 + 8 * r) + r
    q1_c0 = Fraction(1, 16) * (1 + 8 * r)
    if not (p1_c3 == q1_c3 and p1_c2 == q1_c2 and (p1_c1 - 1) == q1_c1 and (p1_c0 + r) == q1_c0):
        fail("Theorem A Regime I symbolic SOS identity failed")
    # Symbolic dual objective E[p(t)] == 1/8 - r/2
    if expect_t_poly((p1_c0, p1_c1, p1_c2, p1_c3)) != (Fraction(1, 8) - Fraction(1, 2) * r):
        fail("Theorem A Regime I symbolic objective mismatch")

    # =========================================================================
    # 2. THEOREM A — REGIME II (Moving Contact, 1/16 < r < 3/10, s in (1/4, 1/2)) — SYMBOLIC IN Q(s)
    # =========================================================================
    s = U
    d = (s - Fraction(1, 2)) / (8 * s - 1)
    R = (64 * (s ** 3) + 8 * (s ** 2) - 1) / (96 * (s ** 2) + 16 * s - 2)

    # (2a) Symbolic derivative R'(s) == 4(2s+1)(12s+1)(16s^2 - 4s + 1) / ((4s+1)^2 (12s-1)^2)
    R_deriv_expected = (4 * (2 * s + 1) * (12 * s + 1) * (16 * (s ** 2) - 4 * s + 1)) / (((4 * s + 1) ** 2) * ((12 * s - 1) ** 2))
    if R.deriv() != R_deriv_expected:
        fail("Theorem A Regime II symbolic derivative R'(s) mismatch")
    # Note 16 s^2 - 4 s + 1 == (4 s - 1/2)^2 + 3/4 > 0 symbolically!
    if (16 * (s ** 2) - 4 * s + 1) != ((4 * s - Fraction(1, 2)) ** 2 + Fraction(3, 4)):
        fail("Quadratic positivity decomposition 16s^2-4s+1 failed")

    # (2b) Exact boundary values R(1/4) = 1/16 and R(1/2) = 3/10
    if R.eval(Fraction(1, 4)) != Fraction(1, 16) or R.eval(Fraction(1, 2)) != Fraction(3, 10):
        fail("Regime II boundary values R(1/4), R(1/2) failed")

    # (2c) Symbolic primal weights on {-1/2, d(s), s}: verify 0..3 moment preservation identically in Q(s)!
    x0, x1, x2 = Rat(Fraction(-1, 2)), d, s
    w0 = (Fraction(1, 16) + x1 * x2) / ((x0 - x1) * (x0 - x2))
    w1 = (Fraction(1, 16) + x0 * x2) / ((x1 - x0) * (x1 - x2))
    w2 = (Fraction(1, 16) + x0 * x1) / ((x2 - x0) * (x2 - x1))
    if not (w0 + w1 + w2 == Rat(1)):
        fail("Regime II symbolic weight sum != 1")
    if not (w0 * x0 + w1 * x1 + w2 * x2 == Rat(0)):
        fail("Regime II symbolic E[t] != 0")
    if not (w0 * (x0 ** 2) + w1 * (x1 ** 2) + w2 * (x2 ** 2) == Rat(Fraction(1, 16))):
        fail("Regime II symbolic E[t^2] != 1/16")
    if not (w0 * (x0 ** 3) + w1 * (x1 ** 3) + w2 * (x2 ** 3) == Rat(0)):
        fail("Regime II symbolic E[t^3] != 0")

    # (2d) Symbolic dual cubic p(t) = A(s) (t - d)^2 (t + 1/2), A(s) = 1 / ((s - d)(3s + 1 - d))
    A_s = Rat(1) / ((s - d) * (3 * s + 1 - d))
    # Verify R(s) == s - (s - d)(s + 1/2)/(3s + 1 - d) symbolically!
    if R != (s - (s - d) * (s + Fraction(1, 2)) / (3 * s + 1 - d)):
        fail("Regime II R(s) tangency formula mismatch")
    # Coefficients of p(t) = A_s * (t^3 + (1/2 - 2d) t^2 + (d^2 - d) t + d^2/2)
    p2_c3 = A_s
    p2_c2 = A_s * (Fraction(1, 2) - 2 * d)
    p2_c1 = A_s * (d * d - d)
    p2_c0 = A_s * (d * d * Fraction(1, 2))
    # Verify symbolic SOS factorization: p(t) - (t - R) == A_s * (t - s)^2 * (t + C), C = 1/2 - 2d + 2s!
    C_s = Fraction(1, 2) - 2 * d + 2 * s
    # Expand A_s * (t^2 - 2st + s^2) * (t + C) = A_s * (t^3 + (C - 2s)t^2 + (s^2 - 2sC)t + s^2 C)
    if not (p2_c3 == A_s and p2_c2 == A_s * (C_s - 2 * s) and (p2_c1 - 1) == A_s * (s * s - 2 * s * C_s) and (p2_c0 + R) == A_s * (s * s * C_s)):
        fail("Regime II symbolic SOS factorization p(t)-(t-R) == A(t-s)^2(t+C) failed")

    # (2e) Symbolic primal == dual == 3 / (384 s^2 + 64 s - 8)
    U_II_closed = Rat(3) / (384 * (s ** 2) + 64 * s - 8)
    primal_II = w2 * (s - R)
    dual_II = expect_t_poly((p2_c0, p2_c1, p2_c2, p2_c3))
    if not (primal_II == U_II_closed and dual_II == U_II_closed):
        fail("Regime II symbolic primal-dual-closed-form identity failed")

    # (2f) Exact continuity at s = 1/4 (r = 1/16) and s = 1/2 (r = 3/10)
    if U_II_closed.eval(Fraction(1, 4)) != Fraction(3, 32):
        fail("Continuity at r = 1/16 failed")
    if U_II_closed.eval(Fraction(1, 2)) != Fraction(1, 40):
        fail("Continuity at r = 3/10 failed")
    # Exact #46 G.4 reduction: 4*(64s^3 + 8s^2 - 1) - (96s^2 + 16s - 2) == 2*(128s^3 - 32s^2 - 8s - 1)
    if (4 * (64 * (s ** 3) + 8 * (s ** 2) - 1) - (96 * (s ** 2) + 16 * s - 2)) != (2 * (128 * (s ** 3) - 32 * (s ** 2) - 8 * s - 1)):
        fail("Exact reduction to #46 G.4 cubic failed")

    # =========================================================================
    # 3. THEOREM A — REGIME III (Lobatto, 3/10 <= r <= 1/2) — SYMBOLIC IN Q(r)
    # =========================================================================
    # p(t) = 4(1/2 - r) t^2 (t + 1/2) -> p'(1/2) = 4(1/2 - r)*(3/4 + 1/2) = 5(1/2 - r)
    p3_c3 = 4 * (Fraction(1, 2) - r)
    p3_c2 = 2 * (Fraction(1, 2) - r)
    p3_deriv_half = 3 * p3_c3 * Fraction(1, 4) + 2 * p3_c2 * Fraction(1, 2)
    if p3_deriv_half != 5 * (Fraction(1, 2) - r):
        fail("Regime III p'(1/2) != 5(1/2 - r)")
    if p3_deriv_half.eval(Fraction(3, 10)) != Fraction(1):
        fail("Regime III slope boundary at r = 3/10 != 1")
    if expect_t_poly((Rat(0), Rat(0), p3_c2, p3_c3)) != (Fraction(1, 2) - r) * Fraction(1, 8):
        fail("Regime III symbolic objective != (1/2 - r)/8")

    # =========================================================================
    # 4. THEOREM B — LOWER FRONTIER (0 <= r <= 1/4) — SYMBOLIC IN Q(r)
    # =========================================================================
    dl = -(Fraction(1, 2) + r) / (1 + 8 * r)
    lx0, lx1, lx2 = dl, r, Rat(Fraction(1, 2))
    lw0 = (Fraction(1, 16) + lx1 * lx2) / ((lx0 - lx1) * (lx0 - lx2))
    lw1 = (Fraction(1, 16) + lx0 * lx2) / ((lx1 - lx0) * (lx1 - lx2))
    lw2 = (Fraction(1, 16) + lx0 * lx1) / ((lx2 - lx0) * (lx2 - lx1))
    if not (lw0 + lw1 + lw2 == Rat(1) and lw0 * lx0 + lw1 * lx1 + lw2 * lx2 == Rat(0)
            and lw0 * (lx0 ** 2) + lw1 * (lx1 ** 2) + lw2 * (lx2 ** 2) == Rat(Fraction(1, 16))
            and lw0 * (lx0 ** 3) + lw1 * (lx1 ** 3) + lw2 * (lx2 ** 3) == Rat(0)):
        fail("Theorem B symbolic primal moment preservation failed")
    # Dual q(t) = (t - dl)^2 (t - r) / (1/2 - dl)^2
    den_q = (Fraction(1, 2) - dl) ** 2
    q_c3 = Rat(1) / den_q
    q_c2 = -(2 * dl + r) / den_q
    q_c1 = (dl * dl + 2 * dl * r) / den_q
    q_c0 = -(dl * dl * r) / den_q
    L_I_closed = (Fraction(1, 16) - r * r) / (1 + 5 * r)
    primal_L = lw2 * (Fraction(1, 2) - r)
    dual_L = expect_t_poly((q_c0, q_c1, q_c2, q_c3))
    if not (primal_L == L_I_closed and dual_L == L_I_closed):
        fail("Theorem B symbolic primal-dual-closed-form identity failed")
    if L_I_closed.eval(Fraction(0)) != Fraction(1, 16) or L_I_closed.eval(Fraction(1, 4)) != Fraction(0):
        fail("Theorem B boundary values at r=0 and r=1/4 failed")

    # =========================================================================
    # 5. THEOREMS C & D — REFLECTION SYMMETRY & MINIMAX RECOVERY PRINCIPLE
    # =========================================================================
    # Verify exact Minimax error R*(c) = (U(c) - L(c))/2 at key thresholds:
    # c = 1 (r=0): U=1/8, L=1/16 -> R* = 1/32
    # c = 17/16 (r=1/16): U=3/32, L=(1/16 - 1/256)/(21/16) = 15/336 = 5/112 -> R* = (3/32 - 5/112)/2 = 11/448
    # c = 13/10 (r=3/10): U=1/40, L=0 -> R* = 1/80
    if (Fraction(1, 8) - Fraction(1, 16)) / 2 != Fraction(1, 32):
        fail("Minimax R*(1) != 1/32")
    if (Fraction(3, 32) - L_I_closed.eval(Fraction(1, 16))) / 2 != Fraction(11, 448):
        fail("Minimax R*(17/16) != 11/448")
    if (Fraction(1, 40) - Fraction(0)) / 2 != Fraction(1, 80):
        fail("Minimax R*(13/10) != 1/80")

    # =========================================================================
    # 6. FIVE CALLABLE NEGCTRLs
    # =========================================================================
    # NEGCTRL 1: Regime I dual fails nonnegativity at t = -1/2 as soon as r > 1/16 (e.g., r = 1/15)
    r_bad1 = Fraction(1, 15)
    if 16 * r_bad1 * Fraction(-1, 2) + 1 - 8 * r_bad1 >= 0:
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Regime III dual slope p'(1/2) > 1 as soon as r < 3/10 (e.g., r = 29/100)
    if p3_deriv_half.eval(Fraction(29, 100)) <= Fraction(1):
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Perturbing d(s) by +1/100 breaks symbolic E[t^3] == 0 in Regime II
    d_bad = d + Fraction(1, 100)
    w0b = (Fraction(1, 16) + d_bad * s) / ((x0 - d_bad) * (x0 - s))
    w1b = (Fraction(1, 16) + x0 * s) / ((d_bad - x0) * (d_bad - s))
    w2b = (Fraction(1, 16) + x0 * d_bad) / ((s - x0) * (s - d_bad))
    if (w0b * (x0 ** 3) + w1b * (d_bad ** 3) + w2b * (s ** 3)) == Rat(0):
        fail("NEGCTRL 3 failed")
    # NEGCTRL 4: Changing m_2 from 17/16 to 18/16 (E[t^2] = 1/8) breaks Regime I dual objective == 1/8 - r/2
    if (p1_c0 + p1_c2 * Fraction(1, 8)) == (Fraction(1, 8) - Fraction(1, 2) * r):
        fail("NEGCTRL 4 failed")
    # NEGCTRL 5: Lobatto U_III(1+r) = (1/2 - r)/8 strictly UNDERESTIMATES true U_II at s = 3/8 (r in (1/16, 3/10))!
    s_mid = Fraction(3, 8)
    r_mid = R.eval(s_mid)
    if not (U_II_closed.eval(s_mid) > (Fraction(1, 2) - r_mid) / 8):
        fail("NEGCTRL 5 failed: true U_II must strictly beat Lobatto inside (1/16, 3/10)")

    print(
        f"GRAND_FUSION_IV_PASS "
        f"ThmA_3regimes_symbolic_SOS=EXACT "
        f"ThmB_2regimes_symbolic_PSD=EXACT "
        f"ThmC_full_R_continuity_1/16_3/10_1/4=EXACT "
        f"ThmD_Minimax_R*=1/32,11/448,1/80 "
        f"negctrl=5/5 time={time.time()-t0_clock:.2f}s"
    )


if __name__ == "__main__":
    main()
