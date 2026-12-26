"""Check 1: the n >= 5 witness configuration of the package, recomputed from the
paper's definitions (zd_rand_core.py), on a grid of alpha (extremes included) and a,
for n = 5..8 with zero padding. Exact rationals throughout.

Configuration (a = 1): c = (-1, m, m, z, B), y1 = (-1, -1, z, z, B), y2 = (m, m, m, m, B),
padded with n-5 zeros. Needed: T(y1) < alpha, T(y2) < alpha < T(c) (so psi(c) < 1 and
y1, y2 waste wealth). Regime 1 (alpha < 1/2): m = 0, z = 11B/(4B+7), B slightly above
(1-alpha)/alpha. Regime 2 (alpha >= 1/2): B = u^2, z = u^2/2, m = -12u/(10+16u+6u^2+17u^3).
"""
import os
import sys
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zd_rand_core import T_bin, psi


def config(m, z, B, n):
    pad = [F(0)] * (n - 5)
    c = [F(-1), m, m, z, B] + pad
    y1 = [F(-1), F(-1), z, z, B] + pad
    y2 = [m, m, m, m, B] + pad
    return c, y1, y2


def ok(alpha, m, z, B, n=5, a=F(1)):
    c, y1, y2 = config(m, z, B, n)
    c = [a * x for x in c]; y1 = [a * x for x in y1]; y2 = [a * x for x in y2]
    t1, t2, tc = T_bin(y1, a), T_bin(y2, a), T_bin(c, a)
    return (t1 < alpha and t2 < alpha and alpha < tc), (t1, t2, tc), (c, y1, y2)


def regime1(alpha):
    B0 = (1 - alpha) / alpha
    for k in range(1, 60):
        B = B0 * (1 + F(1, 10 ** k))
        z = 11 * B / (4 * B + 7)
        if ok(alpha, F(0), z, B)[0]:
            return F(0), z, B
    return None


def r2(u):
    return -12 * u / (10 + 16 * u + 6 * u * u + 17 * u ** 3), u * u / 2, u * u


def regime2(alpha):
    def mx(u):
        m, z, B = r2(u)
        c, y1, y2 = config(m, z, B, 5)
        return max(T_bin(y1), T_bin(y2))
    lo, hi = F(1, 10 ** 8), F(11, 8)
    if not (mx(lo) >= alpha and mx(hi) < alpha):
        return None
    for _ in range(70):
        mid = (lo + hi) / 2
        mid = F(mid.numerator, mid.denominator)
        if mx(mid) >= alpha:
            lo = mid
        else:
            hi = mid
    # hi has max(T1,T2) < alpha; shrink toward lo until T(c) > alpha as well
    for k in range(0, 40):
        u = hi
        m, z, B = r2(u)
        if ok(alpha, m, z, B)[0]:
            return m, z, B
        hi = lo + (hi - lo) / 2
    return None


alphas = [F(1, 10 ** 6), F(1, 1000), F(1, 20), F(3, 10), F(141421, 1000000) * 2 / 3,
          F(4999, 10000), F(1, 2), F(5001, 10000), F(31416, 100000) * 2, F(7071, 10000),
          F(9, 10), F(99, 100), F(999, 1000), F(9999, 10000)]
a_vals = [F(1), F(1, 1000), F(1, 3), F(14142, 10000), F(7), F(10 ** 6)]

allpass = True
print("alpha | regime | B | z | m | T(y1) | T(y2) | T(c) | psi(c) | aW(y1)-1 | aW(y2)-1 | n=5..8 x 6 a-values")
for alpha in alphas:
    reg = 1 if alpha < F(1, 2) else 2
    w = regime1(alpha) if reg == 1 else regime2(alpha)
    if w is None:
        print(f"{float(alpha):.6g} | {reg} | NO WITNESS FOUND"); allpass = False; continue
    m, z, B = w
    good = True
    base = None
    for n in (5, 6, 7, 8):
        for a in a_vals:
            res, (t1, t2, tc), (c, y1, y2) = ok(alpha, m, z, B, n, a)
            pc, _ = psi(c, alpha, a)
            p1, aw1 = psi(y1, alpha, a)
            p2, aw2 = psi(y2, alpha, a)
            cond = res and pc < 1 and aw1 > 1 and aw2 > 1
            vals = (t1, t2, tc, pc, aw1 - 1, aw2 - 1)
            if base is None:
                base = vals
            elif vals != base:
                cond = False  # padding / scale invariance must be exact
            good = good and cond
    allpass = allpass and good
    t1, t2, tc, pc, w1, w2 = base
    print(f"{float(alpha):.6g} | {reg} | {float(B):.6g} | {float(z):.6g} | {float(m):.6g} | {float(t1):.6g} | "
          f"{float(t2):.6g} | {float(tc):.6g} | {float(pc):.6g} | {float(w1):.4g} | {float(w2):.4g} | "
          f"{'PASS (exact, invariant)' if good else 'FAIL'}")

# Canonical witnesses quoted in the package (T05, T09)
pc, _ = psi([-1, 0, 0, F(5, 2), F(39, 2)], F(1, 20))
_, aw1 = psi([-1, -1, F(5, 2), F(5, 2), F(39, 2)], F(1, 20))
_, aw2 = psi([0, 0, 0, 0, F(39, 2)], F(1, 20))
print("T05 alpha=1/20:", pc, aw1 - 1, aw2 - 1,
      pc == F(717209, 730080), aw1 - 1 == F(44043211, 740301120), aw2 - 1 == F(1, 40))
pc2, _ = psi([-1, F(-9, 50), F(-9, 50), F(9, 10), F(9, 5)], F(1, 2))
_, a1 = psi([-1, -1, F(9, 10), F(9, 10), F(9, 5)], F(1, 2))
_, a2 = psi([F(-9, 50)] * 4 + [F(9, 5)], F(1, 2))
eta2 = F(1, 300)
print("T09 alpha=1/2: psi(c)=%.6f W1=%.6f W2=%.6f  psi+eta<1: %s  6eta^2<=W1W2: %s" %
      (pc2, a1 - 1, a2 - 1, pc2 + eta2 < 1, 6 * eta2 ** 2 <= (a1 - 1) * (a2 - 1)))
print("ALL_GRID_PASS" if allpass else "GRID_FAILURES")
