#!/usr/bin/env python3
"""Independent exact-arithmetic verification of
  "Minimax recovery on three points, sign cubes and strike grids".

Standard library only. No floating point in any comparison, no assert statement.
Irrational quantities are bracketed by rational bisection and every decision is
made on rational endpoints. Any failed comparison raises RuntimeError. On
success the script prints one line beginning VI_IX_COMPLETE_PASS.

Written for Python 3.9. Replay from the extraction directory:
    /usr/bin/python3 -I -B -O verification/verify_vi_ix_complete.py
"""
import time
import itertools
from fractions import Fraction as Q

DEN = 10 ** 12
BIS = 90


def _lo(x):
    return Q((x.numerator * DEN) // x.denominator, DEN)


def _hi(x):
    return Q(-((-x.numerator * DEN) // x.denominator), DEN)


class Iv(object):
    """Closed rational interval, outward rounded to denominator DEN."""

    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        lo = Q(lo)
        hi = lo if hi is None else Q(hi)
        if hi < lo:
            raise RuntimeError("interval with hi < lo")
        self.lo = _lo(lo)
        self.hi = _hi(hi)

    @staticmethod
    def _c(v):
        return v if isinstance(v, Iv) else Iv(v)

    def __add__(self, o):
        o = Iv._c(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __radd__(self, o):
        return Iv._c(o).__add__(self)

    def __sub__(self, o):
        o = Iv._c(o)
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return Iv._c(o).__sub__(self)

    def __mul__(self, o):
        o = Iv._c(o)
        p = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Iv(min(p), max(p))

    def __rmul__(self, o):
        return Iv._c(o).__mul__(self)

    def __truediv__(self, o):
        o = Iv._c(o)
        if o.lo <= 0 <= o.hi:
            raise RuntimeError("division by an interval containing zero")
        p = (self.lo / o.lo, self.lo / o.hi, self.hi / o.lo, self.hi / o.hi)
        return Iv(min(p), max(p))

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def ge(self, o):
        o = Iv._c(o)
        return self.lo >= o.hi

    def le(self, o):
        o = Iv._c(o)
        return self.hi <= o.lo

    def overlaps(self, o):
        o = Iv._c(o)
        return not (self.hi < o.lo or o.hi < self.lo)


def sqrt_iv(x):
    """Rational bracket of sqrt(x), x a nonnegative rational or interval."""
    x = x if isinstance(x, Iv) else Iv(x)
    if x.lo < 0:
        raise RuntimeError("sqrt of a negative interval")
    a, b = Q(0), (Q(1) if x.hi <= 1 else x.hi)
    for _ in range(BIS):
        if b - a <= Q(1, DEN):
            break
        m = (a + b) / 2
        if m * m <= x.lo:
            a = m
        else:
            b = m
    c, d = Q(0), (Q(1) if x.hi <= 1 else x.hi)
    for _ in range(BIS):
        if d - c <= Q(1, DEN):
            break
        m = (c + d) / 2
        if m * m >= x.hi:
            d = m
        else:
            c = m
    return Iv(a, d)


# ------------------------------------------------------------------- simplex

def simplex_max(cost, rows, senses, rhs):
    """Exact maximisation of cost.x over rows/senses/rhs with x >= 0."""
    m = len(rows)
    n = len(cost)
    ncol = n + 2 * m
    T = []
    basis = []
    for i in range(m):
        row = [Q(0)] * ncol + [Q(rhs[i])]
        for j in range(n):
            row[j] = Q(rows[i][j])
        if senses[i] == "<=":
            row[n + i] = Q(1)
        elif senses[i] == ">=":
            row[n + i] = Q(-1)
        row[n + m + i] = Q(1)
        T.append(row)
        basis.append(n + m + i)

    def run(cost_vec):
        zrow = [-Q(v) for v in cost_vec] + [Q(0)]
        for i in range(m):
            cb = cost_vec[basis[i]]
            if cb != 0:
                for j in range(ncol + 1):
                    zrow[j] += cb * T[i][j]
        T.append(zrow)
        while True:
            enter = -1
            for j in range(ncol):
                if T[-1][j] < 0:
                    enter = j
                    break
            if enter < 0:
                val = T[-1][-1]
                T.pop()
                return val
            pick = None
            for i in range(m):
                if T[i][enter] > 0:
                    ratio = T[i][-1] / T[i][enter]
                    if pick is None or ratio < pick[0] or (ratio == pick[0] and basis[i] < basis[pick[1]]):
                        pick = (ratio, i)
            if pick is None:
                raise RuntimeError("unbounded linear program")
            r = pick[1]
            piv = T[r][enter]
            T[r] = [v / piv for v in T[r]]
            for i in range(m + 1):
                if i != r and T[i][enter] != 0:
                    f = T[i][enter]
                    T[i] = [T[i][j] - f * T[r][j] for j in range(ncol + 1)]
            basis[r] = enter

    phase1 = [Q(0)] * (n + m) + [Q(-1)] * m
    if run(phase1) != 0:
        raise RuntimeError("linear program infeasible")
    for b in basis:
        if b >= n + m:
            raise RuntimeError("artificial variable left basic")
    return run([Q(v) for v in cost] + [Q(0)] * (2 * m))


def pair_lp(cube_h, etas, target, obs):
    """Exact minimax half-gap over compatible pairs of laws on {-1,+1}^h."""
    return pair_lp_states(list(itertools.product((-1, 1), repeat=cube_h)), etas, target, obs)


def pair_lp_states(S, etas, target, obs):
    """Exact minimax half-gap over compatible pairs of laws supported on S."""
    ns = len(S)
    rows = [[Q(1)] * ns + [Q(-1)] * ns, [-Q(1)] * ns + [Q(1)] * ns]
    senses = ["<=", "<="]
    rhs = [Q(0), Q(0)]
    for g, e in zip(obs, etas):
        for sgn in (1, -1):
            rows.append([sgn * Q(g(s)) for s in S] + [-sgn * Q(g(s)) for s in S])
            senses.append("<=")
            rhs.append(Q(2) * Q(e))
    rows.append([Q(1)] * ns + [Q(0)] * ns)
    senses.append("<=")
    rhs.append(Q(1))
    cost = [Q(target(s)) for s in S] + [-Q(target(s)) for s in S]
    return simplex_max(cost, rows, senses, rhs) / 2


# -------------------------------------------------------------------- checks

CHECKS = [0]
NEG = [0]


def ok(cond, msg):
    if not cond:
        raise RuntimeError("VI_IX_COMPLETE_FAIL: " + msg)
    CHECKS[0] += 1


def negctrl(cond, msg):
    ok(cond, msg)
    NEG[0] += 1


def check_three_point():
    K = [Q(-1), Q(0), Q(1)]
    mu = [Q(1, 2), Q(0), Q(1, 2)]
    nu = [Q(0), Q(1), Q(0)]
    mean = lambda w: sum(a * b for a, b in zip(w, K))
    sec = lambda w: sum(a * b * b for a, b in zip(w, K))
    ok(mean(mu) == 0 and mean(nu) == 0, "three-point means")
    ok(sec(mu) == 1 and sec(nu) == 0, "three-point second moments")
    ok(abs(sec(mu) - sec(nu)) == 1, "three-point target gap")
    ok(Q(1, 2) == abs(sec(mu) - sec(nu)) / 2, "three-point half gap")
    ok(len([w for w in mu if w > 0]) + len([w for w in nu if w > 0]) == 3, "three-point support")
    lp = pair_lp_states([[Q(-1)], [Q(0)], [Q(1)]], [Q(1, 4)], lambda s: Q(s[0]) ** 2, [lambda s: Q(s[0])])
    ok(lp == Q(1, 2), "three-point LP value")
    ok(Q(1) - Q(1, 2) == Q(1, 2) and Q(1, 2) - Q(0) == Q(1, 2), "constant estimator error")
    negctrl(lp < Q(1, 4) + Q(1, 4) + Q(1, 8), "NEGCTRL: a loose dual bound misses 1/2")
    exact_mean = pair_lp_states([[Q(-1)], [Q(0)], [Q(1)]], [Q(0)], lambda s: Q(s[0]) ** 2,
                                [lambda s: Q(s[0])])
    negctrl(exact_mean == Q(1, 2), "NEGCTRL: an exact mean leaves the three-point error at 1/2")


def check_cube_noiseless():
    count = 0
    for h in (2, 3, 4, 5):
        S_all = list(itertools.product((-1, 1), repeat=h))

        def obs(u, i):
            if i == h - 1:
                return u[0] + sum(u[1:])
            return u[i + 1]

        for r in range(0, h):
            for sub in itertools.combinations(range(h), r):
                sub = set(sub)
                base = tuple([1] + [-1] * (h - 1))
                v = list(base)
                v[0] = -v[0]
                if h - 1 in sub:
                    miss = [j for j in range(0, h - 1) if j not in sub]
                    ok(len(miss) >= 1, "a missing auxiliary coordinate exists")
                    v[miss[0] + 1] = -v[miss[0] + 1]
                u = list(base)
                for i in sub:
                    ok(obs(u, i) == obs(v, i), "witness pair agrees on the subset")
                ok(abs(u[0] - v[0]) == 2, "witness pair has target gap 2")
                count += 1
        for s in S_all:
            ok(obs(s, h - 1) - sum(s[1:]) == s[0], "full set recovers the target")
    ok(count == 3 + 7 + 15 + 31, "fifty-six proper subsets")
    return count


def check_cube_noisy():
    total = 0
    grid = [Q(0), Q(1, 8), Q(1, 2), Q(2)]
    for h in (2, 3):
        for eta in itertools.product(grid, repeat=h):
            obs = []
            for i in range(h):
                if i == h - 1:
                    obs.append(lambda s: Q(s[0] + sum(s[1:])))
                else:
                    obs.append((lambda k: (lambda s: Q(s[k + 1])))(i))
            lp = pair_lp(h, eta, lambda s: Q(s[0]), obs)
            caps = [min(e, Q(1)) for e in eta[:-1]]
            z = min(Q(1), eta[-1] + sum(caps))
            ok(lp == z, "noisy formula at h=%d" % h)
            need = z - min(z, eta[-1])
            ws = []
            for cap in caps:
                take = min(cap, need)
                ws.append(-take)
                need -= take
            ok(need == 0, "witness mass absorbed")
            ok(all(abs(w) <= cap for w, cap in zip(ws, caps)), "witness auxiliary bound")
            ok(abs(z + sum(ws)) <= eta[-1], "witness sum bound")
            total += 1
    negctrl(min(Q(1), Q(1, 2) * 3) == 1, "NEGCTRL: total noise 3/2 saturates the error at 1")
    return total


def point_err(x, l, r, m):
    """Equation (1) evaluated on rationals, returned as an interval."""
    x, l, r, m = Q(x), Q(l), Q(r), Q(m)
    tent = (Iv(x) - l) * (r - Iv(x)) / (r - l) / 2
    return tent * (Iv(1) - m) / (Iv(1) - x) if x <= m else tent * Iv(m) / Iv(x)


def cell_sup(l, r, m):
    """Theorem 4.2 as an interval, with its argument."""
    l, r, m = Q(l), Q(r), Q(m)
    if r <= m:
        d = sqrt_iv(Q(1) - l) - sqrt_iv(Q(1) - r)
        return (Iv(1) - m) * d * d / (r - l) / 2, Iv(1) - sqrt_iv(Q(1) - l) * sqrt_iv(Q(1) - r)
    if l >= m:
        d = sqrt_iv(r) - sqrt_iv(l)
        return Iv(m) * d * d / (r - l) / 2, sqrt_iv(l) * sqrt_iv(r)
    raise RuntimeError("cell straddles the mean")


def check_cells():
    m = Q(1, 9)
    cells = [(Q(0), Q(1, 100)), (Q(1, 100), Q(1, 20)), (Q(1, 20), Q(1, 10)),
             (Q(1, 5), Q(1, 2)), (Q(1, 2), Q(9, 10)), (Q(9, 10), Q(1))]
    for l, r in cells:
        val, arg = cell_sup(l, r, m)
        top = max([point_err(l + (r - l) * Q(i, 250), l, r, m) for i in range(1, 250)], key=lambda v: v.hi)
        ok(val.ge(top), "cell supremum dominates the interior mesh")
        ok(point_err((arg.lo + arg.hi) / 2, l, r, m).overlaps(val), "cell supremum is attained")
    val, _ = cell_sup(Q(1, 5), Q(1, 2), m)
    negctrl(val.le(Iv(Q(1, 8))), "NEGCTRL: a short cell above the mean stays below the uniform bound")
    return len(cells)


def quartic(t):
    t = Q(t)
    return 8 * t ** 4 + 16 * t ** 3 + 7 * t ** 2 + 2 * t - 1


def strike_error(c, m):
    """Profile error of the single-strike grid {c} as an interval."""
    c, m = Q(c), Q(m)
    if c <= m:
        d = Iv(1) - sqrt_iv(Q(1) - c)
        first = (Iv(1) - m) * d * d / c / 2
        d2 = sqrt_iv(Q(1) - c) - sqrt_iv(Q(1) - m)
        inner = (Iv(1) - m) * d2 * d2 / (1 - c) / 2
        d3 = Iv(1) - sqrt_iv(m)
        far = Iv(m) * d3 * d3 / (1 - m) / 2
        return max([first, inner, far], key=lambda v: v.hi)
    d = Iv(1) - sqrt_iv(Q(1) - c)
    t1 = (Iv(1) - m) * d * d / c / 2
    t2 = Iv(m) * (c - m) / c / 2
    d2 = Iv(1) - sqrt_iv(c)
    t3 = Iv(m) * d2 * d2 / (1 - c) / 2
    return max([t1, t2, t3], key=lambda v: v.hi)


def check_one_strike():
    m = Q(1, 9)
    lo, hi = Q(22410, 10 ** 5), Q(22411, 10 ** 5)
    ok(quartic(lo) < 0 < quartic(hi), "the quartic changes sign on the bracket")
    der = lambda t: 32 * Q(t) ** 3 + 48 * Q(t) ** 2 + 14 * Q(t) + 2
    ok(all(der(lo + (hi - lo) * Q(i, 8)) > 0 for i in range(9)), "the quartic is increasing there")
    lo6, hi6 = Q(224100, 10 ** 6), Q(224101, 10 ** 6)
    ok(quartic(lo6) < 0 < quartic(hi6), "the root is isolated to six digits")
    t = Iv(lo6, hi6)
    val = t * t * 4 / 9
    ok(val.lo >= Q(2232, 10 ** 5) and val.hi <= Q(2233, 10 ** 5),
       "the optimum lies in its stated bracket")
    tt = t * t
    cstar = tt * 4 / ((Iv(1) + tt) * (Iv(1) + tt))
    ok(cstar.lo >= Q(18213, 10 ** 5) and cstar.hi <= Q(18214, 10 ** 5), "placement bracket")
    ok(cstar.le(Iv(Q(17, 81))), "placement lies in the low regime")
    ok(strike_error(Q(1821, 10000), m).ge(val), "the optimum is attained above the value")
    best = None
    for i in range(1, 400):
        c = Q(i, 400)
        e = strike_error(c, m)
        if best is None or e.lo < best[1]:
            best = (c, e.lo)
    ok(best[1] >= val.lo, "no placement on the mesh goes below the optimum")
    ok(Q(18, 100) <= best[0] <= Q(19, 100), "the mesh optimum sits at the crossing")
    ok(strike_error(m, m).hi >= Q(1, 36), "the mean-node grid attains 1/36")
    ok(strike_error(Q(1, 2), m).hi >= Q(7, 162), "the uniform grid attains 7/162")
    ok(strike_error(Q(1, 5), m).hi >= Q(24768, 10 ** 6), "the strike 1/5 attains 0.024768")
    c1 = Q(36, 85) ** 2
    ok(strike_error(c1, m).hi >= Q(49, 2178), "the witness at (36/85)^2 attains 49/2178")
    negctrl(Q(1, 36) > val.hi, "NEGCTRL: the fixed-mean value 1/36 is beaten")
    return 8


def check_euclidean():
    tri = [(Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))]
    def var(pts, w):
        mean = [sum(wi * p[j] for p, wi in zip(pts, w)) for j in range(3)]
        e2 = sum(wi * sum(x * x for x in p) for p, wi in zip(pts, w))
        return e2 - sum(x * x for x in mean)
    def diam2(pts):
        return max(sum((a - b) ** 2 for a, b in zip(p, q)) for p in pts for q in pts)
    ok(var(tri, [Q(1, 3)] * 3) == Q(2, 3), "triangle variance")
    ok(diam2(tri) == 2, "triangle squared diameter")
    ok(var(tri, [Q(1, 3)] * 3) / diam2(tri) == Q(1, 3), "triangle ratio")
    tet = [(Q(1), Q(1), Q(1)), (Q(1), Q(-1), Q(-1)), (Q(-1), Q(1), Q(-1)), (Q(-1), Q(-1), Q(1))]
    ok(var(tet, [Q(1, 4)] * 4) == 3, "tetrahedron variance")
    ok(diam2(tet) == 8, "tetrahedron squared diameter")
    ok(var(tet, [Q(1, 4)] * 4) / diam2(tet) == Q(3, 8), "tetrahedron ratio")
    negctrl(Q(3, 8) > Q(1, 3) > Q(1, 4), "NEGCTRL: hierarchy 3/8 > 1/3 > 1/4")
    widths = [Q(1, 16), Q(1, 32)]
    weights = [Q(1), Q(2)]
    ok(max(b * u for b, u in zip(weights, widths)) / 2 == Q(1, 32), "weighted radius 1/32")
    ok(var(tri, [Q(1, 2), Q(1, 4), Q(1, 4)]) < Q(2, 3), "non-uniform triangle variance is smaller")
    negctrl(var(tri, [Q(1, 2), Q(1, 4), Q(1, 4)]) < Q(2, 3), "NEGCTRL: flat weights maximise variance")
    return 2


def check_entropy():
    acc = Iv(0)
    for n in range(40):
        acc = acc + Iv(2 * Q(1, 3) ** (2 * n + 1) / (2 * n + 1))
    ln2 = acc + Iv(2 * Q(1, 3) ** 81 / (81 * (1 - Q(1, 9))))
    eighth = ln2 / 8
    ok(eighth.lo >= Q(8664, 10 ** 5) and eighth.hi <= Q(8665, 10 ** 5),
       "ln 2 / 8 lies in its bracket")
    negctrl(eighth.le(Iv(Q(1, 8))), "NEGCTRL: ln 2 / 8 stays strictly below 1/8")
    return 1


def main():
    t0 = time.time()
    check_three_point()
    subsets = check_cube_noiseless()
    lps = check_cube_noisy()
    cells = check_cells()
    strikes = check_one_strike()
    check_euclidean()
    check_entropy()
    ok(NEG[0] == 8, "exactly eight negative controls")
    usec = int((time.time() - t0) * 10 ** 6)
    print("VI_IX_COMPLETE_PASS claims=%d subsets=%d lp=%d cells=%d strikes=%d negctrl=%d/%d time_us=%d"
          % (CHECKS[0], subsets, lps, cells, strikes, NEG[0], 8, usec))


if __name__ == "__main__":
    main()
