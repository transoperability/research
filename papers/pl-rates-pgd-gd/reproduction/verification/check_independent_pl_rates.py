#!/usr/bin/env python3
"""Independent exact check of one-step rates for (proximal) gradient descent
under a Polyak-Lojasiewicz inequality (Cortild-Ketels, arXiv:2612.26582v1).

Standard library only, exact rationals. Normalisation L = 1, so s = gamma*L = gamma.

Checks
  1  Formulas: large-step proximal rate (two regimes), switch equation, continuity,
     recovery of ((1+m)/(1+m+mu))^2 at s = 1, quoted sample values, right derivative
     at s = 1 (dual numbers).
  2  Comparison with Kong-Jiang-He (arXiv:2411.11628v2): Theorem 1 (L-smooth f,
     p.6) and Theorem 3 (convex f, p.8). The second regime coincides with their
     second cases; the first regime is compared with their first cases.
  3  Lower-bound sanity: rate >= max(A(s)^2, (s-1)^2) on a grid.
  4  Two-sided smooth/weakly-convex interpolation inequality (the dual
     cocoercivity lemma) on random C^{1,1} piecewise-quadratic functions.
  5  One gradient step on random non-convex one-dimensional PL functions
     (piecewise quadratic, PL verified exactly piece by piece): the step ratio never
     exceeds max((1-s mu)^2,(s-1)^2) nor the paper's Theorem 3.1 rate.
  6  Middle-regime refinement: grid maximum over u of the refined bound is below
     1 - s mu (3 - s - mu) and above the lower bound max((1-s mu)^2,(s-1)^2).
  7  Proximal steps on quadratic composites f = a x^2/2, h = b x^2/2 stay below the
     large-step rate.

--mutate k (k = 1..4) perturbs one formula; the run must then fail (rc 1).
"""
import sys
import random
from fractions import Fraction as Q

MUT = 0


def A(s, m, mu):
    return (1 + s * m) / (1 + s * (m + mu))


def rate_pgd(s, m, mu):
    """Large-step proximal rate for s in [1, 2), L = 1, 0 <= m <= 1."""
    a = 1 / s
    D = m + 2 * a - 1
    C = (1 - a) * (a + m)
    if a * D >= C:
        r = ((a * D - C) * A(s, m, mu) + C) / (a * (D + mu))
        if MUT == 1:
            r = ((a * D - C) * A(s, m, mu) + C) / (a * (D + mu / 2))
        return r
    num = (s - 1) ** 2
    if MUT == 2:
        num = (s - 1) ** 2 * Q(9, 10)
    return num / (num + s * mu * (2 - s))


def kong_L_smooth(s, mu):
    """Kong-Jiang-He Theorem 1, f in F_{-L,L}; split at sqrt(3)."""
    if s * s <= 3:
        return (s + 1) ** 2 / ((s + 1) ** 2 + s * s * mu + 2 * s * mu)
    return (s - 1) ** 2 / ((s - 1) ** 2 - s * s * mu + 2 * s * mu)


def kong_convex(s, mu):
    """Kong-Jiang-He Theorem 3, f in F_{0,L}; split at 3/2."""
    if s <= Q(3, 2):
        return 1 / (2 * s * mu + 1)
    return (s - 1) ** 2 / ((s - 1) ** 2 - s * s * mu + 2 * s * mu)


def paper_gd(s, mu):
    """Cortild-Ketels Theorem 3.1, L = 1."""
    if s <= 1:
        return (1 - s * mu) ** 2
    if s <= 2 - mu:
        return 1 - s * mu * (3 - s - mu)
    return (1 - s) ** 2


def lb_gd(s, mu):
    r = max((1 - s * mu) ** 2, (s - 1) ** 2)
    if MUT == 3:
        r = r * Q(99, 100)
    return r


class Dual:
    def __init__(self, a, b=0):
        self.a, self.b = Q(a), Q(b)

    def _c(self, o):
        return o if isinstance(o, Dual) else Dual(o)

    def __add__(self, o):
        o = self._c(o); return Dual(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __sub__(self, o):
        o = self._c(o); return Dual(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o); return Dual(self.a * o.a, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = self._c(o); return Dual(self.a / o.a, (self.b * o.a - self.a * o.b) / (o.a * o.a))

    def __rtruediv__(self, o):
        return self._c(o) / self


def regime1_dual(s, m, mu):
    a = 1 / s
    D = m + 2 * a - 1
    C = (1 - a) * (a + m)
    Ad = (1 + s * m) / (1 + s * (m + mu))
    return ((a * D - C) * Ad + C) / (a * (D + mu))


RESULTS = []


def check(name, ok, info=""):
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name + (" :: " + info if info else ""))


def grid():
    for mi in range(0, 5):
        m = Q(mi, 4)
        for ui in range(1, 10):
            mu = Q(ui, 10)
            for si in range(101, 200, 7):
                yield m, mu, Q(si, 100)


def part1():
    ok = True
    for m, mu, s in grid():
        q = m
        lhs = q * s * s + 2 * (1 - q) * s - 3
        a = 1 / s
        D = m + 2 * a - 1
        C = (1 - a) * (a + m)
        sign_eq = (a * D - C) * s * s  # equals -(q s^2 + 2(1-q)s - 3)
        if sign_eq != -lhs:
            ok = False
    check("1a switch equation q s^2 + 2(1-q) s - 3 = 0", ok)
    ok = True
    for mi in range(0, 5):
        m = Q(mi, 4)
        for ui in range(1, 10):
            mu = Q(ui, 10)
            r1 = rate_pgd(Q(1), m, mu)
            if r1 != A(Q(1), m, mu) ** 2:
                ok = False
    check("1b value at s=1 equals ((1+m)/(1+m+mu))^2", ok)
    samples = [((Q(0), Q(1, 2), Q(7, 5)), Q(88, 221)), ((Q(0), Q(1, 4), Q(3, 2)), Q(4, 7)),
               ((Q(0), Q(1, 2), Q(8, 5)), Q(9, 17)), ((Q(1, 2), Q(1, 2), Q(6, 5)), Q(152, 275))]
    ok = all(rate_pgd(s, m, mu) == v for (m, mu, s), v in samples)
    check("1c quoted samples 88/221, 4/7, 9/17, 152/275", ok)
    ok = True
    for mi in range(0, 5):
        m = Q(mi, 4)
        for ui in range(1, 10):
            mu = Q(ui, 10)
            d = regime1_dual(Dual(1, 1), m, mu).b
            claim = mu * (1 + m) * (mu - (2 - m)) / (1 + m + mu) ** 3
            if MUT == 4:
                claim = claim * 2
            if d != claim or not d < 0:
                ok = False
    check("1d right derivative at s=1 equals mu(1+m)(mu-(2-m))/(1+m+mu)^3 < 0", ok)


def part2():
    same = True
    for ui in range(1, 10):
        mu = Q(ui, 10)
        for si in range(151, 200, 3):
            s = Q(si, 100)
            if rate_pgd(s, Q(0), mu) != kong_convex(s, mu):
                same = False
        for si in range(174, 200, 3):
            s = Q(si, 100)
            if rate_pgd(s, Q(1), mu) != kong_L_smooth(s, mu):
                same = False
    check("2a second regime == Kong-Jiang-He Thm 3 (m=0, s>3/2) and Thm 1 (m=1, s>sqrt3)", same)
    below0 = below1 = eq0 = n0 = n1 = 0
    worst0 = Q(0)
    for ui in range(1, 10):
        mu = Q(ui, 10)
        for si in range(101, 151, 1):
            s = Q(si, 100)
            r, k = rate_pgd(s, Q(0), mu), kong_convex(s, mu)
            n0 += 1
            below0 += r < k
            eq0 += r == k
            worst0 = max(worst0, (k - r) / k)
        for si in range(101, 174, 1):  # 1.73^2 = 2.9929 < 3
            s = Q(si, 100)
            r, k = rate_pgd(s, Q(1), mu), kong_L_smooth(s, mu)
            n1 += 1
            below1 += r < k
    check("2b first regime vs Kong first cases (informational)", True,
          "m=0: %d/%d strictly below, %d equal, max rel gain %.4f; m=1: %d/%d strictly below"
          % (below0, n0, eq0, float(worst0), below1, n1))
    kong_at = [kong_convex(Q(7, 5), Q(1, 2)), kong_convex(Q(3, 2), Q(1, 4)),
               kong_convex(Q(8, 5), Q(1, 2)), kong_L_smooth(Q(6, 5), Q(1, 2))]
    check("2c Kong values at the four samples (5/12, 4/7, 9/17, 121/169)",
          kong_at == [Q(5, 12), Q(4, 7), Q(9, 17), Q(121, 169)],
          "quoted Kong values 50/71, 16/19, 25/33, 16/19 are Garrigos-type 1/(1+s mu(2-s)) forms")


def part3():
    ok = True
    for m, mu, s in grid():
        if rate_pgd(s, m, mu) < max(A(s, m, mu) ** 2, (s - 1) ** 2):
            ok = False
    check("3 large-step rate >= max(A^2,(s-1)^2)", ok)


def build(knots, curv):
    """C^{1,1} piecewise quadratic: curvature curv[i] on [knots[i], knots[i+1]), the last one
    extends to the right and curv[0] extends to the left; f = f' = 0 at knots[0]."""
    fv, gv = [Q(0)], [Q(0)]
    for i in range(len(knots) - 1):
        h = knots[i + 1] - knots[i]
        fv.append(fv[i] + gv[i] * h + curv[i] * h * h / 2)
        gv.append(gv[i] + curv[i] * h)

    def ev(x):
        i = 0
        for j in range(len(knots)):
            if knots[j] <= x:
                i = j
        h = x - knots[i]
        return fv[i] + gv[i] * h + curv[i] * h * h / 2, gv[i] + curv[i] * h
    return ev


def part4():
    rng = random.Random(20261223)
    ok = True
    tested = 0
    for trial in range(300):
        m = Q(rng.randint(0, 4), 4)
        knots = sorted(set(Q(rng.randint(-40, 40), 8) for _ in range(6)))
        curv = [Q(rng.randint(-int(4 * m), 4), 4) for _ in knots]
        ev = build(knots, curv)
        for _ in range(8):
            x = Q(rng.randint(-30, 30), 7)
            y = Q(rng.randint(-30, 30), 7)
            if x == y:
                continue
            fx, gx = ev(x)
            fy, gy = ev(y)
            for ai in range(51, 101, 7):
                a = Q(ai, 100)
                D = m + 2 * a - 1
                C = (1 - a) * (a + m)
                d = y - x
                R = fx - fy + gx * d + a * d * d / 2
                v = gy - gx - a * d
                if not 2 * D * R >= v * v - C * d * d:
                    ok = False
                tested += 1
    check("4 interpolation (dual cocoercivity) inequality on random C^{1,1} functions", ok,
          "%d instances" % tested)


def pl_ok(knots, curv, mu, fvals, gvals, last_curv_right, last_curv_left):
    """Exact PL check g'^2 - 2 mu f >= 0 on every piece (bounded pieces + two tails)."""
    for i in range(len(knots) - 1):
        a0, b0, c = gvals[i], fvals[i], curv[i]
        h_end = knots[i + 1] - knots[i]
        if not piece_ok(a0, b0, c, mu, Q(0), h_end):
            return False
    if not piece_ok(gvals[-1], fvals[-1], last_curv_right, mu, Q(0), None):
        return False
    if not piece_ok(-gvals[0], fvals[0], last_curv_left, mu, Q(0), None):
        return False
    return True


def piece_ok(g0, f0, c, mu, lo, hi):
    # q(h) = (g0 + c h)^2 - 2 mu (f0 + g0 h + c h^2/2), h in [lo, hi]
    A2 = c * c - mu * c
    B1 = 2 * g0 * c - 2 * mu * g0
    C0 = g0 * g0 - 2 * mu * f0
    pts = [lo]
    if hi is not None:
        pts.append(hi)
    else:
        if A2 < 0 or (A2 == 0 and B1 < 0):
            return False
    if A2 > 0:
        hv = -B1 / (2 * A2)
        if hv >= lo and (hi is None or hv <= hi):
            pts.append(hv)
    return all(A2 * h * h + B1 * h + C0 >= 0 for h in pts)


def part5():
    rng = random.Random(7)
    ok3a = ok31 = True
    funcs = 0
    steps = 0
    tight = Q(0)
    while funcs < 120:
        mu = Q(rng.randint(1, 9), 10)
        n = rng.randint(2, 5)
        right = sorted(set(Q(rng.randint(1, 40), 10) for _ in range(n)))
        left = sorted(set(-Q(rng.randint(1, 40), 10) for _ in range(n)))
        knots = left + [Q(0)] + right
        curv = [Q(rng.randint(-10, 10), 10) for _ in knots[:-1]]
        cr = Q(rng.randint(int(10 * mu) + 1, 10), 10)
        cl = Q(rng.randint(int(10 * mu) + 1, 10), 10)
        if cr < mu or cl < mu:
            continue
        # values at knots from f(0)=0, f'(0)=0
        i0 = knots.index(Q(0))
        fv = [Q(0)] * len(knots)
        gv = [Q(0)] * len(knots)
        for i in range(i0, len(knots) - 1):
            h = knots[i + 1] - knots[i]
            fv[i + 1] = fv[i] + gv[i] * h + curv[i] * h * h / 2
            gv[i + 1] = gv[i] + curv[i] * h
        for i in range(i0, 0, -1):
            h = knots[i] - knots[i - 1]
            c = curv[i - 1]
            gv[i - 1] = gv[i] - c * h
            fv[i - 1] = fv[i] - gv[i] * h + c * h * h / 2
        if min(fv) < 0:
            continue
        if not pl_ok(knots, curv, mu, fv, gv, cr, cl):
            continue
        funcs += 1

        def ev(x):
            if x >= knots[-1]:
                h = x - knots[-1]
                return fv[-1] + gv[-1] * h + cr * h * h / 2, gv[-1] + cr * h
            if x <= knots[0]:
                h = x - knots[0]
                return fv[0] + gv[0] * h + cl * h * h / 2, gv[0] + cl * h
            i = max(j for j in range(len(knots) - 1) if knots[j] <= x)
            h = x - knots[i]
            return fv[i] + gv[i] * h + curv[i] * h * h / 2, gv[i] + curv[i] * h

        for xi in range(-50, 51, 3):
            x = Q(xi, 10)
            fx, gx = ev(x)
            if fx == 0:
                continue
            for si in range(5, 200, 6):
                s = Q(si, 100)
                fy, _ = ev(x - s * gx)
                r = fy / fx
                steps += 1
                if r > lb_gd(s, mu):
                    ok3a = False
                if r > paper_gd(s, mu):
                    ok31 = False
                if lb_gd(s, mu) > 0:
                    tight = max(tight, r / lb_gd(s, mu))
    check("5a 1D GD ratio <= max((1-s mu)^2,(s-1)^2) on random non-convex PL functions", ok3a,
          "%d functions, %d steps, max ratio/bound %.4f" % (funcs, steps, float(tight)))
    check("5b 1D GD ratio <= Cortild-Ketels Thm 3.1 rate", ok31)


def refined(s, mu, u):
    # (1 - s mu) - (s u/2)(2 - mu - s) - (s-1) mu^2 (2-u)^2/(16 u), L = 1
    return (1 - s * mu) - s * u * (2 - mu - s) / 2 - (s - 1) * mu * mu * (2 - u) ** 2 / (16 * u)


def part6():
    below = above = True
    cnt = 0
    for ui in range(1, 10):
        mu = Q(ui, 10)
        for si in range(101, 200, 4):
            s = Q(si, 100)
            if not s < 2 - mu:
                continue
            us = [2 * mu + (2 - 2 * mu) * Q(k, 400) for k in range(401)]
            best = max(refined(s, mu, u) for u in us)
            ck = 1 - s * mu * (3 - s - mu)
            cnt += 1
            if not best < ck:
                below = False
            if best < lb_gd(s, mu):
                above = False
    check("6a refined middle bound (grid max over u) < Thm 3.1 rate", below, "%d points" % cnt)
    check("6b refined middle bound >= 1D lower bound", above)


def part7():
    ok = True
    for mi in range(0, 5):
        m = Q(mi, 4)
        for ui in range(1, 10):
            mu = Q(ui, 10)
            for si in range(100, 200, 9):
                s = Q(si, 100)
                for ai in range(-int(4 * m), 5):
                    a = Q(ai, 4)
                    for bi in range(0, 13):
                        b = Q(bi, 4)
                        c = a + b
                        if c < mu:
                            continue
                        x = Q(1)
                        xp = (x - s * a * x) / (1 + s * b)
                        r = (c * xp * xp) / (c * x * x)
                        if r > rate_pgd(s, m, mu):
                            ok = False
    check("7 quadratic composite proximal steps <= large-step rate", ok)


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    elif len(sys.argv) != 1:
        print("usage: check_independent_pl_rates.py [--mutate 1..4]")
        return 2
    part1(); part2(); part3(); part4(); part5(); part6(); part7()
    nfail = sum(1 for _, ok in RESULTS if not ok)
    print("SUMMARY %d/%d PASS" % (len(RESULTS) - nfail, len(RESULTS)))
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
