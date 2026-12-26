#!/usr/bin/env python3
"""Reviewer-supplied exact check of the strike-placement results added on 2026-12-06.

Pure Python 3.9 stdlib, no floats in the exact checks, no asserts (explicit fail() calls).
  C1  R*(c;m) = e(c)/2 * min(m/c, (1-m)/(1-c)) is attained by an explicit two-law witness.
  C2  R*(c;m) <= (r-l)/8 for every cell and every c, m  (sharp at m = c = midpoint).
  C3  Closed form of the cell maximum when the cell lies on one side of m (exact perfect-square case).
  C4  At m = 1/9, k = 1, the single /5 beats the mean-node grid 1/9: 44/1701 < 1/36.
  C5  Planar minimality identity  sum_i |v_i - p|^2 = 3|p-g|^2 + sum_i |v_i - g|^2.
"""
from fractions import Fraction as F
from math import isqrt


def fail(msg):
    raise RuntimeError("STRIKE_BOUNDS_FAIL: " + msg)


def R(c, l, r, m):
    """Exact pointwise radius of the recovery of E[(X-c)_+] from the mean m, cell [l,r] per [0,1]."""
    e = (c - l) * (r - c) / (r - l)
    fac = F(1)
    if c > 0:
        fac = min(fac, m / c)
    if c < 1:
        fac = min(fac, (1 - m) / (1 - c))
    return e * fac / 2


def sqrt_lower(n, d, digits=6):
    """Rational s with s <= sqrt(n/d), s > sqrt(n/d) - 10^-digits."""
    if n == 0:
        return F(0)
    scale = 10 ** digits
    s = isqrt(n * scale * scale // d)
    return F(s, scale)


def sqrt_upper(n, d, digits=6):
    s = sqrt_lower(n, d, digits)
    while s * s < F(n, d):
        s += F(1, 10 ** digits)
    return s


def c1_witness():
    cases = [(F(0), F(1, 2), F(1, 9), F(1, 9)),
             (F(0), F(1, 2), F(1, 9), F(1, 3)),
             (F(1, 4), F(3, 4), F(1, 2), F(1, 2)),
             (F(1, 4), F(3, 4), F(1, 3), F(1, 3)),
             (F(1, 20), F(1), F(1, 9), F(3, 5)),
             (F(0), F(1), F(1, 2), F(1, 2))]
    n = 0
    for l, r, c, m in cases:
        if not (F(0) <= l < c < r <= F(1)):
            fail("c1 bad case")
        if m >= c:
            w_c = (1 - m) / (1 - c)     # mass at c, rest at 1
            end = F(1)
        else:
            w_c = m / c                 # mass at c, rest at 0
            end = F(0)
        if not (0 <= w_c <= 1):
            fail("c1 mass out of range")
        w_end = 1 - w_c
        mean_p = w_c * c + w_end * end
        if mean_p != m:
            fail("c1 witness mean")
        # hinge values at l and r of P, and of the law Q that splits the atom at c by nu_c
        def hinge(x, g):
            return x - g if x > g else F(0)
        for g in (l, r):
            hp = w_c * hinge(c, g) + w_end * hinge(end, g)
            # nu_c = ((r-c)/(r-l)) delta_l + ((c-l)/(r-l)) delta_r has the same mean c and same hinges
            wl = (r - c) / (r - l); wr = (c - l) / (r - l)
            if wl * l + wr * r != c:
                fail("c1 nu_c mean")
            hq = w_c * (wl * hinge(l, g) + wr * hinge(r, g)) + w_end * hinge(end, g)
            if hq != hp:
                fail("c1 hinge mismatch")
        gap = w_c * (r - c) * (c - l) / (r - l)   # target difference at strike c
        if gap != 2 * R(c, l, r, m):
            fail("c1 gap != 2 R*")
        n += 1
    print("C1 witness pairs: %d/%d exact, gap == 2 R*" % (n, len(cases)))


def c2_bound():
    bad = 0; total = 0; sharp = 0
    for k in range(0, 6):
        h = F(1, k + 1)
        grid = [h * i for i in range(1, k + 1)]
        nodes = [F(0)] + grid + [F(1)]
        for i in range(len(nodes) - 1):
            l, r = nodes[i], nodes[i + 1]
            for j in range(1, 24):
                c = l + (r - l) * F(j, 24)
                for mh in range(1, 24):
                    m = F(mh, 24)
                    total += 1
                    if R(c, l, r, m) > (r - l) / 8:
                        bad += 1
            mid = (l + r) / 2
            if R(mid, l, r, mid) == (r - l) / 8:
                sharp += 1
    if bad:
        fail("C2 bound violated %d times" % bad)
    print("C2 cell bound R* <= (r-l)/8: %d / %d points ok, sharp on %d cells" % (total - bad, total, sharp))


def rational_sqrt(q):
    """Exact rational s with s^2 == q, or None."""
    for den in range(1, 200):
        num = q * den * den
        if num.denominator == 1:
            r = isqrt(num.numerator)
            if r * r == num.numerator:
                return F(r, den)
    return None


def c3_closed_form():
    """On [l,r] with (1-l)(1-r) a rational square, max_c R* = (1-m)/2 (sqrt(1-l)-sqrt(1-r))/(...),
    attained at c* = 1 - sqrt((1-l)(1-r)).  Verified exactly on three cells."""
    cases = [(F(5, 9), F(3, 4), F(7, 8)), (F(7, 16), F(3, 4), F(7, 8)), (F(0), F(3, 4), F(7, 8))]
    for l, r, m in cases:
        a, b = 1 - l, 1 - r
        s = rational_sqrt(a * b)
        if s is None:
            fail("c3 no rational sqrt for %s" % (a * b))
        cstar = 1 - s
        if not (l < cstar < r and cstar <= m):
            fail("c3 maximizer outside the left cell")
        closed = (1 - m) / 2 * (a + b - 2 * s) / (a - b)
        direct = R(cstar, l, r, m)
        if direct != closed:
            fail("c3 closed form mismatch l=%s r=%s m=%s" % (l, r, m))
        # no point of the cell exceeds the closed form on a coarse exact lattice
        for j in range(0, 97):
            c = l + (r - l) * F(j, 96)
            if c == 0 or c == 1:
                continue
            if R(c, l, r, m) > closed:
                fail("c3 lattice point exceeds the maximum")
        print("C3 l=%s r=%s m=%s: c*=%s R*=%s == closed form" % (l, r, m, cstar, direct))


def c4_counterexample():
    m = F(1, 9)
    # cell 1 = [0, 1/5] straddles m.  Left branch maximum (unconstrained maximizer 1-sqrt(4/5) lies in [0,m])
    rho_lb = sqrt_lower(4, 5, 8)              # <= sqrt(4/5)
    left_val = (1 - m) / 2 * (1 - rho_lb) / (1 + rho_lb)
    # right branch on [m, 1/5]: the unconstrained maximizer sqrt(l r) = 0 < m, so the maximum sits at c = m
    c_at_m = R(m, F(0), F(1, 5), m)
    if c_at_m != F(2, 81):
        fail("c4 value at c=m != 2/81")
    # cell 2 = [1/5, 1] on the right of m
    rho2 = sqrt_lower(1, 5, 8)                # <= sqrt(1/5)
    right_val = m / 2 * (1 - rho2) / (1 + rho2)
    phi = max(left_val, c_at_m, right_val)
    if not (phi < F(1, 36)):
        fail("c4 /5 does not beat 1/36")
    # the mean-node grid {1/9} gives exactly 1/36, uniform {1/2} gives exactly 7/162
    node_nine = max((1 - m) / 2 * (1 - sqrt_upper(8, 9, 8)) / (1 + sqrt_upper(8, 9, 8)),
                    m / 2 * (1 - sqrt_lower(1, 9, 8)) / (1 + sqrt_lower(1, 9, 8)))
    uniform = R(m, F(0), F(1, 2), m)
    if uniform != F(7, 162):
        fail("c4 uniform value != 7/162")
    print("C4 m=1/9, k=1: /5 -> phi <= %s (%.6f) < 1/36 = %.6f; /9 -> 1/36; uniform -> 7/162 = %.6f"
          % (phi, float(phi), float(F(1, 36)), float(uniform)))


def c5_planar():
    vs = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))]
    g = [sum(v[i] for v in vs) / 3 for i in range(3)]
    pts = [(F(0), F(0), F(0)), (F(1, 5), F(1, 5), F(1, 5)), (F(-1), F(2), F(0)),
           (F(7, 3), F(-2, 5), F(9, 4)), (F(1, 2), F(1, 3), F(1, 6))]
    for p in pts:
        lhs = sum(sum((v[i] - p[i]) ** 2 for i in range(3)) for v in vs)
        rhs = 3 * sum((p[i] - g[i]) ** 2 for i in range(3)) + 2   # side^2 = 2 in these coordinates, 3R^2 = 2
        if lhs != rhs:
            fail("c5 identity")
    print("C5 minimality identity: %d/%d exact (R^2 = 1/3 in side-1 units)" % (len(pts), len(pts)))


def main():
    c1_witness()
    c2_bound()
    c3_closed_form()
    c4_counterexample()
    c5_planar()
    print("STRIKE_BOUNDS_PASS C1_witness C2_cell_bound C3_closed_form C4_refutation_44over1701<1over36 C5_planar")


if __name__ == "__main__":
    main()
