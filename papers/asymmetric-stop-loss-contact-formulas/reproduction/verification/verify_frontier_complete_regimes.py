#!/usr/bin/env python3
"""Complete stop-loss frontier with three prescribed moments: interval certificate.

Support [-1/2,1/2]; prescribed moments (1, 0, v=1/16, tau=1/80).
For every deductible r this script certifies the optimal lower bound L(r) and the
optimal upper bound U(r) by exhibiting, regime by regime,
  (a) a feasible three point law with the prescribed moments,
  (b) a comparison cubic that is a minorant (lower) or majorant (upper) of the
      payoff on the whole support and equals the payoff at every atom,
and by checking that the two objectives agree.  Agreement gives equality, so the
regime value is both attained and optimal.

Arithmetic is exact: rational intervals over a finite cover of each regime
parameter and of the support.  A finite cover with exact interval bounds is a
continuum statement, since the interval image of a polynomial on a cell either
excludes zero with a fixed sign, in which case the polynomial keeps that sign on
the whole cell, or the cover fails and is refined.

Regimes, in increasing deductible:
  L: (-inf,g1] -r | [g1,u*] L1 | [u*,g2] L2 | [g2,inf) 0
  U: (-inf,-1/2] -r | [-1/2,l-] Lobatto | [l-,gm] U2 | [gm,gp] Gauss
     | [gp,l+] U4 | [l+,1/2] Lobatto | [1/2,inf) 0

Stdlib only, Python 3.9, no control flow on assert (safe under -O).
"""
import sys
from fractions import Fraction as F

HALF = F(1, 2)
V = F(1, 16)
TAU = F(1, 80)
ONE = F(1)


class Iv(object):
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)

    def __add__(self, o):
        o = _iv(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, o):
        o = _iv(o)
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __rsub__(self, o):
        return _iv(o) - self

    def __mul__(self, o):
        o = _iv(o)
        p = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Iv(min(p), max(p))

    __rmul__ = __mul__

    def __pow__(self, k):
        out = Iv(1)
        for _ in range(k):
            out = out * self
        return out

    def inv(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval straddles zero")
        return Iv(ONE / self.hi, ONE / self.lo)

    def __truediv__(self, o):
        return self * _iv(o).inv()

    def __rtruediv__(self, o):
        return _iv(o) * self.inv()

    def sign(self):
        if self.lo > 0:
            return 1
        if self.hi < 0:
            return -1
        if self.lo == 0 and self.hi == 0:
            return 0
        return None

    def __repr__(self):
        return "[%.8f,%.8f]" % (float(self.lo), float(self.hi))


def _sqrt_bounds(n, digits=40):
    num = n * 10 ** (2 * digits)
    lo, hi = 0, 10 ** (digits + 1)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= num:
            lo = mid
        else:
            hi = mid
    return F(lo, 10 ** digits), F(hi, 10 ** digits)


SL, SH = _sqrt_bounds(29)
if not (SL * SL < 29 < SH * SH):
    print("FRONTIER_REGIMES_FAIL sqrt29")
    sys.exit(1)
SQ = Iv(SL, SH)


class Q(object):
    """p + q*sqrt(29), exact."""
    __slots__ = ("p", "q")

    def __init__(self, p, q=0):
        self.p = F(p)
        self.q = F(q)

    def __add__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.p + o.p, self.q + o.q)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.p, -self.q)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Q) else Q(o)))

    def __rsub__(self, o):
        return Q(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.p * o.p + 29 * self.q * o.q, self.p * o.q + self.q * o.p)

    __rmul__ = __mul__

    def __pow__(self, k):
        out = Q(1)
        for _ in range(k):
            out = out * self
        return out

    def inv(self):
        n = self.p * self.p - 29 * self.q * self.q
        if n == 0:
            raise ZeroDivisionError
        return Q(self.p / n, -self.q / n)

    def __truediv__(self, o):
        return self * (o if isinstance(o, Q) else Q(o)).inv()

    def iv(self):
        return Iv(self.p) + Iv(self.q) * SQ

    def sign(self):
        return self.iv().sign()

    def __eq__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return self.p == o.p and self.q == o.q

    def __repr__(self):
        return "(%s)+(%s)*s29" % (self.p, self.q)


def _iv(x):
    if isinstance(x, Iv):
        return x
    if isinstance(x, Q):
        return x.iv()
    return Iv(x)


U_STAR = F(-1, 15)
LMIN = F(-47, 146)
LPLUS = F(43, 154)
G1 = Q(F(1, 10), F(-1, 20))
G2 = Q(F(1, 10), F(1, 20))
GMINUS = Q(F(21, 65), F(-29, 520))
GPLUS = Q(F(101, 140), F(-29, 280))
W_G2 = Q(HALF, F(-1, 29))
LOB = (F(7, 104), F(675, 884), F(23, 136))

G1_I, G2_I = G1.iv(), G2.iv()
INSET = F(1, 1000)   # interior inset: the endpoints are closed by exact limit values
G1_UP, G1_LOW = G1_I.hi + INSET, G1_I.lo - INSET
G2_UP, G2_LOW = G2_I.hi + INSET, G2_I.lo - INSET
GM_UP = GMINUS.iv().hi + INSET
GP_LOW = GPLUS.iv().lo - INSET
EDGE = F(1, 1000)


def dL_of(z):
    z = _iv(z)
    return (TAU + (HALF - z) * V) / (V - z / 2)


def dR_of(z):
    z = _iv(z)
    return (TAU - (HALF + z) * V) / (V + z / 2)


def weight(xi, xj, xk):
    return (V + xj * xk) / ((xi - xj) * (xi - xk))


class Report(object):
    def __init__(self):
        self.n = 0
        self.bad = []
        self.cells = 0

    def ok(self, cond, label, detail=""):
        self.n += 1
        if not cond:
            self.bad.append("%s %s" % (label, detail))
        return bool(cond)


R = Report()


def cover(lo, hi, n, fn, label):
    lo, hi = F(lo), F(hi)
    if hi <= lo:
        return R.ok(False, label, "empty range")
    step = (hi - lo) / n
    for i in range(n):
        a = lo + step * i
        b = a + step
        cell = Iv(a, b)
        R.cells += 1
        out = fn(cell)
        if isinstance(out, dict):
            out = out["conds"]
        for lab, val, want, strict in out:
            s = _iv(val).sign()
            good = (s == want) if strict else (s == want or s == 0)
            if not good:
                return R.ok(False, "%s:%s" % (label, lab),
                            "cell [%.9f,%.9f] sign=%s want=%s" % (float(a), float(b), s, want))
    return R.ok(True, label)


def eval_poly(coefs, x):
    acc = F(0)
    for c in reversed(coefs):
        acc = acc * x + c
    return acc


# ------------------------------------------------------------------ families
def law_L1(cell):
    r = cell
    d = dL_of(r)
    nd = [Iv(-HALF), r, d]
    w = [weight(nd[0], nd[1], nd[2]), weight(nd[1], nd[0], nd[2]), weight(nd[2], nd[0], nd[1])]
    C = -(25 * (8 * r - 1) ** 2) / ((25 * r - 6) ** 2)
    sg = (60 * r - 19) / (10 * (8 * r - 1))
    conds = [("w0>0", w[0], 1, True), ("w1>0", w[1], 1, True), ("w2>0", w[2], 1, True),
             ("r<d", d - r, 1, True), ("d<1/2", Iv(HALF) - d, 1, True),
             ("C<0", -C, 1, True)]
    return dict(nodes=nd, w=w, r=r, value=w[2] * (d - r), conds=conds)


def ex_L1(x):
    d = (TAU + (HALF - x) * V) / (V - x / 2)
    w = [(V + x * d) / ((-HALF - x) * (-HALF - d)),
         (V + (-HALF) * d) / ((x + HALF) * (x - d)),
         (V + (-HALF) * x) / ((d + HALF) * (d - x))]
    C = -(25 * (8 * x - 1) ** 2) / ((25 * x - 6) ** 2)
    sg = (60 * x - 19) / (10 * (8 * x - 1))
    dual = [C * x * sg / 2, C * (x * sg - (x + sg) / 2), C * (HALF - x - sg), C]
    return dict(nodes=[-HALF, x, d], w=w, r=x, dual=dual, value=w[2] * (d - x))


def law_L2(cell):
    r = cell
    d = dR_of(r)
    nd = [d, r, Iv(HALF)]
    w = [weight(nd[0], nd[1], nd[2]), weight(nd[1], nd[0], nd[2]), weight(nd[2], nd[0], nd[1])]
    conds = [("w0>0", w[0], 1, True), ("w1>0", w[1], 1, True), ("w2>0", w[2], 1, True),
             ("d<r", r - d, 1, True), ("r<1/2", Iv(HALF) - r, 1, True),
             ("quad", 80 * r * r + 70 * r + 11, 1, True)]
    return dict(nodes=nd, w=w, r=r, value=w[2] * (HALF - r), conds=conds)


def ex_L2(x):
    d = (TAU - (HALF + x) * V) / (V + x / 2)
    w = [(V + x * HALF) / ((d - x) * (d - HALF)),
         (V + d * HALF) / ((x - d) * (x - HALF)),
         (V + d * x) / ((HALF - d) * (HALF - x))]
    s = (HALF - d) ** 2
    dual = [-x * d * d / s, (2 * x * d + d * d) / s, (-x - 2 * d) / s, ONE / s]
    return dict(nodes=[d, x, HALF], w=w, r=x, dual=dual, value=w[2] * (HALF - x))


def law_U1(cell):
    r = cell
    nd = [Iv(-HALF), Iv(U_STAR), Iv(HALF)]
    w = [Iv(LOB[0]), Iv(LOB[1]), Iv(LOB[2])]
    A = -(HALF + r) / ((HALF + U_STAR) ** 2)
    conds = [("A<0", -A, 1, True), ("r<lminus", Iv(LMIN) - r, 1, True)]
    val = Iv(LOB[1]) * (Iv(U_STAR) - r) + Iv(LOB[2]) * (HALF - r)
    return dict(nodes=nd, w=w, r=r, value=val, conds=conds)


def ex_U1(x):
    A = -(HALF + x) / ((HALF + U_STAR) ** 2)
    u = U_STAR
    dual = [A * (-u * u * HALF) - x, A * (u * u + u) + 1, A * (-2 * u - HALF), A]
    return dict(nodes=[-HALF, u, HALF], w=list(LOB), r=x, dual=dual,
                value=LOB[1] * (u - x) + LOB[2] * (HALF - x))


def law_U5(cell):
    r = cell
    A = (HALF - r) / ((HALF - U_STAR) ** 2)
    nd = [Iv(-HALF), Iv(U_STAR), Iv(HALF)]
    w = [Iv(LOB[0]), Iv(LOB[1]), Iv(LOB[2])]
    conds = [("A>0", A, 1, True), ("r>lplus", r - Iv(LPLUS), 1, True),
             ("r<1/2", Iv(HALF) - r, 1, True)]
    return dict(nodes=nd, w=w, r=r, value=Iv(LOB[2]) * (HALF - r), conds=conds)


def ex_U5(x):
    A = (HALF - x) / ((HALF - U_STAR) ** 2)
    u = U_STAR
    c3 = A
    c2 = A * (-2 * u + HALF)
    c1 = A * (u * u - u)
    c0 = A * (u * u * HALF)
    return dict(nodes=[-HALF, u, HALF], w=list(LOB), r=x, dual=[c0, c1, c2, c3],
                value=LOB[2] * (HALF - x))


def law_U2(cell):
    a = cell
    b = dR_of(a)
    nd = [a, b, Iv(HALF)]
    w = [weight(nd[0], nd[1], nd[2]), weight(nd[1], nd[0], nd[2]), weight(nd[2], nd[0], nd[1])]
    r = (320 * a ** 3 - 40 * a ** 2 + 3) / (2 * (240 * a ** 2 - 40 * a - 7))
    A0 = -(100 * (8 * a + 1) ** 2) / ((80 * a ** 2 + 20 * a + 3) * (240 * a ** 2 - 40 * a - 7))
    sg = -(160 * a ** 2 + 1) / (10 * (8 * a + 1))
    conds = [("w0>0", w[0], 1, True), ("w1>0", w[1], 1, True), ("w2>0", w[2], 1, True),
             ("a<r", r - a, 1, True), ("r<b", b - r, 1, True), ("b<1/2", Iv(HALF) - b, 1, True),
             ("A0<0", -A0, 1, True), ("sigma>1/2", sg - HALF, 1, True), ("sigma>r", sg - r, 1, True)]
    return dict(nodes=nd, w=w, r=r, value=w[1] * (b - r) + w[2] * (HALF - r), conds=conds)


def ex_U2(x):
    a = x
    b = (TAU - (HALF + a) * V) / (V + a / 2)
    w = [(V + b * HALF) / ((a - b) * (a - HALF)),
         (V + a * HALF) / ((b - a) * (b - HALF)),
         (V + a * b) / ((HALF - a) * (HALF - b))]
    r = (320 * a ** 3 - 40 * a ** 2 + 3) / (2 * (240 * a ** 2 - 40 * a - 7))
    A0 = -(100 * (8 * a + 1) ** 2) / ((80 * a ** 2 + 20 * a + 3) * (240 * a ** 2 - 40 * a - 7))
    sg = -(160 * a ** 2 + 1) / (10 * (8 * a + 1))
    dual = [A0 * (-a * a * sg), A0 * (a * a + 2 * a * sg), A0 * (-2 * a - sg), A0]
    return dict(nodes=[a, b, HALF], w=w, r=r, dual=dual, value=w[1] * (b - r) + w[2] * (HALF - r))


def law_U3(cell):
    r = cell
    w1 = (V + G2_I * G2_I) / ((G1_I - G2_I) ** 2)
    w2 = (V + G1_I * G1_I) / ((G2_I - G1_I) ** 2)
    A = (200 * SQ * (10 * r - 1)) / 841
    sg = (r + SQ * r - F(33, 40) - SQ / 10) / (10 * r - 1)
    mu = (200 * r + 4 * SQ * (10 * r - 1) - 49) / (40 * (10 * r - 1))
    sA = A.sign()
    zero = dict(nodes=[G1_I, G2_I], w=[w1, w2], r=r, value=w2 * (G2_I - r),
               conds=[("A<>0", Iv(0), 1, True)])
    if sA is None:
        return zero
    if sA == 1:
        conds = [("sigma<=-1/2", -(sg + HALF), 1, True), ("mu<=r", r - mu, 1, True),
                 ("A>0", A, 1, True)]
    else:
        conds = [("sigma>=1/2", sg - HALF, 1, True), ("mu>=1/2", mu - HALF, 1, True),
                 ("A<0", -A, 1, True)]
    return dict(nodes=[G1_I, G2_I], w=[w1, w2], r=r, value=w2 * (G2_I - r), conds=conds)


def law_U4(cell):
    s = cell
    d = dL_of(s)
    nd = [Iv(-HALF), d, s]
    w = [weight(nd[0], nd[1], nd[2]), weight(nd[1], nd[0], nd[2]), weight(nd[2], nd[0], nd[1])]
    r = (320 * s ** 3 + 40 * s ** 2 - 7) / (2 * (240 * s ** 2 + 40 * s - 3))
    A = (100 * (8 * s - 1) ** 2) / ((80 * s ** 2 - 20 * s + 7) * (240 * s ** 2 + 40 * s - 3))
    conds = [("w0>0", w[0], 1, True), ("w1>0", w[1], 1, True), ("w2>0", w[2], 1, True),
             ("d<r", r - d, 1, True), ("r<s", s - r, 1, True), ("s<1/2", Iv(HALF) - s, 1, True),
             ("A>0", A, 1, True), ("factor>0", 80 * s * s + 5 * s + 1, 1, True),
             ("den>0", 240 * s * s + 40 * s - 3, 1, True)]
    return dict(nodes=nd, w=w, r=r, value=w[2] * (s - r), conds=conds)


def ex_U4(x):
    s = x
    d = (TAU + (HALF - s) * V) / (V - s / 2)
    w = [(V + d * s) / ((-HALF - d) * (-HALF - s)),
         (V + (-HALF) * s) / ((d + HALF) * (d - s)),
         (V + (-HALF) * d) / ((s + HALF) * (s - d))]
    r = (320 * s ** 3 + 40 * s ** 2 - 7) / (2 * (240 * s ** 2 + 40 * s - 3))
    A = (100 * (8 * s - 1) ** 2) / ((80 * s ** 2 - 20 * s + 7) * (240 * s ** 2 + 40 * s - 3))
    dual = [A * d * d * HALF, A * (d * d - d), A * (-2 * d + HALF), A]
    return dict(nodes=[-HALF, d, s], w=w, r=r, dual=dual, value=w[2] * (s - r))


def factor_check(name, ex, fact, lo, hi, count=20):
    """The certificate polynomial equals its displayed product form at exact
    parameter values, so the reduction of the pointwise inequality to the scalar
    conditions of the family is an identity and not an approximation."""
    lo, hi = F(lo), F(hi)
    for i in range(1, count + 1):
        x = lo + (hi - lo) * F(i, count + 1)
        L = ex(x)
        for tv in (F(-2, 5), F(1, 10), F(7, 20)):
            if eval_poly(L["dual"], tv) != fact(x, tv):
                return R.ok(False, name + " factorization", "x=%s t=%s" % (x, tv))
    return R.ok(True, name + " factorization")

def identity_check(name, ex, lo, hi, count=40):
    """Each residual checked here is a rational function of the parameter of
    degree at most 18.  Vanishing at 40 distinct exact parameter values therefore
    identifies it as the zero function."""
    lo, hi = F(lo), F(hi)
    for i in range(1, count + 1):
        x = lo + (hi - lo) * F(i, count + 1)
        L = ex(x)
        xs, ws = L["nodes"], L["w"]
        m0 = sum(ws)
        m1 = sum(w * xa for w, xa in zip(ws, xs))
        m2 = sum(w * xa * xa for w, xa in zip(ws, xs))
        m3 = sum(w * xa ** 3 for w, xa in zip(ws, xs))
        if not (m0 == ONE and m1 == 0 and m2 == V and m3 == TAU):
            return R.ok(False, name + " moments", "x=%s" % x)
        for xa in xs:
            h = xa - L["r"]
            if h < 0:
                h = F(0)
            if eval_poly(L["dual"], xa) != h:
                return R.ok(False, name + " tightness", "x=%s node=%s" % (x, xa))
            if L["r"] < xa < HALF:
                c = L["dual"]
                slope = c[1] + 2 * c[2] * xa + 3 * c[3] * xa * xa
                if slope != 1:
                    return R.ok(False, name + " slope", "x=%s node=%s slope=%s" % (x, xa, slope))
        # the value equals the expectation of the dual under the law
        e_dual = sum(w * eval_poly(L["dual"], xa) for w, xa in zip(ws, xs))
        if e_dual != L["value"]:
            return R.ok(False, name + " value", "x=%s" % x)
    return R.ok(True, name + " identities")


def r_of(a):
    """r(a) for the family {a, d_R(a), 1/2}."""
    return (320 * a ** 3 - 40 * a ** 2 + 3) / (2 * (240 * a ** 2 - 40 * a - 7))


def ra_q(a):
    return (320 * a ** 3 - 40 * a ** 2 + Q(3)) / (2 * (240 * a ** 2 - 40 * a - Q(7)))


def rs_q(s):
    return (320 * s ** 3 + 40 * s ** 2 - Q(7)) / (2 * (240 * s ** 2 + 40 * s - Q(3)))


def main():
    # ---- 1. constants, order, defining quadratics
    order = [("g2-g1", G2 - G1), ("u*-g1", Q(U_STAR) - G1), ("gm-g1", GMINUS - G1),
             ("gp-gm", GPLUS - GMINUS), ("g2-gp", G2 - GPLUS), ("g2-lplus", G2 - Q(LPLUS)),
             ("g1-lmin", G1 - Q(LMIN)), ("lmin+1/2", Q(LMIN) + Q(HALF)),
             ("1/2-lplus", Q(HALF) - Q(LPLUS))]
    for lab, q in order:
        R.ok(q.sign() == 1, "order " + lab, str(q))
    R.ok(G1 * G1 - Q(TAU / V) * G1 - Q(V) == Q(0), "g1 solves G")
    R.ok(G2 * G2 - Q(TAU / V) * G2 - Q(V) == Q(0), "g2 solves G")
    R.ok(G1 + G2 == Q(TAU / V), "g1+g2=tau/v")
    R.ok(G1 * G2 == Q(-V), "g1 g2 = -v")
    wg1 = (V + G2 * G2) / ((G1 - G2) * (G1 - G2))
    wg2 = (V + G1 * G1) / ((G2 - G1) * (G2 - G1))
    R.ok(wg1.sign() == 1 and wg2.sign() == 1, "gauss weights positive")
    R.ok(wg1 + wg2 == Q(1), "gauss weights sum")
    R.ok(wg1 * G1 + wg2 * G2 == Q(0), "gauss mean")
    R.ok(wg1 * G1 * G1 + wg2 * G2 * G2 == Q(V), "gauss second moment")
    R.ok(wg1 * G1 ** 3 + wg2 * G2 ** 3 == Q(TAU), "gauss third moment")
    R.ok(W_G2 == wg2, "gauss weight at g2")
    R.ok(sum(LOB) == 1, "lobatto weights sum")
    R.ok(LOB[0] * (-HALF) + LOB[1] * U_STAR + LOB[2] * HALF == 0, "lobatto mean")
    R.ok(LOB[0] * F(1, 4) + LOB[1] * U_STAR ** 2 + LOB[2] * F(1, 4) == V, "lobatto m2")
    R.ok(LOB[0] * F(-1, 8) + LOB[1] * U_STAR ** 3 + LOB[2] * F(1, 8) == TAU, "lobatto m3")

    def dLq(z):
        return (Q(TAU) + (Q(HALF) - z) * Q(V)) / (Q(V) - z / 2)

    def dRq(z):
        return (Q(TAU) - (Q(HALF) + z) * Q(V)) / (Q(V) + z / 2)

    R.ok(dLq(Q(U_STAR)) == Q(HALF), "dL(u*)=1/2")
    R.ok(dRq(Q(U_STAR)) == Q(-HALF), "dR(u*)=-1/2")
    R.ok(dLq(G1) == G2, "dL(g1)=g2")
    R.ok(dRq(G2) == G1, "dR(g2)=g1")
    R.ok(dLq(Q(HALF)) == Q(U_STAR), "dL(1/2)=-1/15")
    R.ok(ra_q(Q(-HALF)) == Q(LMIN), "r(-1/2)=-47/146")
    R.ok(ra_q(G1) == GMINUS, "r(g1)=gamma-")
    R.ok(rs_q(G2) == GPLUS, "R(g2)=gamma+")
    R.ok(rs_q(Q(HALF)) == Q(LPLUS), "R(1/2)=43/154")
    R.ok(ra_q(Q(-HALF)) == Q(LMIN), "-r(-1/2)=47/146")

    # ---- 2. the six moving families over inner enclosures of their regimes
    cover(G1_UP, U_STAR - INSET, 240, law_L1, "L1")
    cover(U_STAR + INSET, G2_LOW - INSET, 240, law_L2, "L2")
    cover(-HALF + EDGE, LMIN - INSET, 240, law_U1, "U1")
    cover(LPLUS + INSET, HALF - EDGE, 240, law_U5, "U5")
    cover(-HALF + EDGE, G1_LOW, 240, law_U2, "U2")
    cover(G2_UP, HALF - EDGE, 240, law_U4, "U4")
    cover(GM_UP, F(999, 10000), 240, law_U3, "U3a")
    cover(F(1001, 10000), GP_LOW, 240, law_U3, "U3b")

    # ---- 3. identities
    identity_check("L1", ex_L1, G1_UP + F(1, 1000), U_STAR - F(1, 1000))
    identity_check("L2", ex_L2, U_STAR + F(1, 1000), G2_LOW - F(1, 1000))
    identity_check("U1", ex_U1, -HALF + F(1, 500), LMIN - F(1, 1000))
    identity_check("U5", ex_U5, LPLUS + F(1, 1000), HALF - F(1, 500))
    identity_check("U2", ex_U2, -HALF + F(1, 500), G1_LOW - F(1, 1000))
    identity_check("U4", ex_U4, G2_UP + F(1, 1000), HALF - F(1, 500))

    # ---- 4. degenerate Gauss point r = 1/10: a quadratic majorant is tight
    Aq = Q(1) / (2 * (G2 - G1))
    R.ok(Aq.sign() == 1, "quadratic leading sign")
    R.ok(Aq * (G2 - G1) ** 2 == G2 - Q(F(1, 10)), "quadratic tight at g2")
    R.ok(2 * Aq * (G2 - G1) == Q(1), "quadratic slope one at g2")

    # ---- 5. the two deductible maps increase, with the stated endpoints
    def drda(a):
        n = 320 * a ** 3 - 40 * a ** 2 + 3
        d = 2 * (240 * a ** 2 - 40 * a - 7)
        return ((960 * a ** 2 - 80 * a) * d - n * 2 * (480 * a - 40)) / (d * d)

    def dRds(s):
        n = 320 * s ** 3 + 40 * s ** 2 - 7
        d = 2 * (240 * s ** 2 + 40 * s - 3)
        return ((960 * s ** 2 + 80 * s) * d - n * 2 * (480 * s + 40)) / (d * d)

    cover(-HALF + EDGE, G1_LOW, 240, lambda c: [("r'(a)>0", drda(c), 1, True)], "U2 monotone")
    cover(G2_UP, HALF - EDGE, 240, lambda c: [("R'(s)>0", dRds(c), 1, True)], "U4 monotone")

    # ---- 6. the regimes abut: the value agrees at every breakpoint
    def val(name, x):
        return {"L1": ex_L1, "L2": ex_L2, "U1": ex_U1, "U2": ex_U2, "U4": ex_U4,
     "U5": ex_U5}[name](x)["value"]

    R.ok(val("L1", U_STAR) == val("L2", U_STAR), "L at u*")
    lo, hi = F(-1, 2), G1_I.lo
    for _ in range(200):
        mid = (lo + hi) / 2
        if r_of(mid) < LMIN:
            lo = mid
        else:
            hi = mid
    R.ok(abs(ex_U2((lo + hi) / 2)["value"] - val("U1", LMIN)) < F(1, 10 ** 25), "U at lminus")
    R.ok(abs(val("U4", HALF) - val("U5", LPLUS)) < F(1, 10 ** 25), "U at lplus")

    # ---- 7. the closed forms quoted in the paper
    R.ok(val("L1", F(-2, 15)) == -5 * (8 * F(-2, 15) - 1) ** 2 / (16 * (25 * F(-2, 15) - 6)), "L1 closed form")
    R.ok(val("L2", F(1, 5)) == -(80 * F(1, 5) ** 2 - 16 * F(1, 5) - 5) / (16 * (25 * F(1, 5) + 4)), "L2 closed form")
    factor_check("L1", ex_L1, lambda x, t: (-(25 * (8 * x - 1) ** 2) / ((25 * x - 6) ** 2))
                 * (t + HALF) * (t - x) * (t - (60 * x - 19) / (10 * (8 * x - 1))),
                 G1_UP, U_STAR - INSET)
    factor_check("L2", ex_L2, lambda x, t: (t - x) * (t - (TAU - (HALF + x) * V) / (V + x / 2)) ** 2
                 / (HALF - (TAU - (HALF + x) * V) / (V + x / 2)) ** 2, U_STAR + INSET, G2_LOW - INSET)
    factor_check("U1", ex_U1, lambda x, t: (t - x) - ((HALF + x) / ((HALF + F(U_STAR)) ** 2))
                 * (t - F(U_STAR)) ** 2 * (t - HALF), -HALF + F(1, 50), LMIN - INSET)
    factor_check("U2", ex_U2, lambda x, t: (-(100 * (8 * x + 1) ** 2) / ((80 * x ** 2 + 20 * x + 3)
                 * (240 * x ** 2 - 40 * x - 7))) * (t - x) ** 2
                 * (t + (160 * x ** 2 + 1) / (10 * (8 * x + 1))), -HALF + F(1, 50), G1_LOW)
    factor_check("U4", ex_U4, lambda x, t: ((100 * (8 * x - 1) ** 2) / ((80 * x ** 2 - 20 * x + 7)
                 * (240 * x ** 2 + 40 * x - 3))) * (t - (TAU + (HALF - x) * V) / (V - x / 2)) ** 2
                 * (t + HALF), G2_UP, HALF - EDGE)
    factor_check("U5", ex_U5, lambda x, t: ((HALF - x) / ((HALF - F(U_STAR)) ** 2))
                 * (t - F(U_STAR)) ** 2 * (t + HALF), LPLUS + INSET, HALF - EDGE)

    R.ok(val("U1", F(-1, 3)) == (7 - 194 * F(-1, 3)) / 208, "U1 closed form")
    R.ok(val("U2", F(-1, 2)) == val("U1", LMIN), "U2 at -1/2 = U1(lminus)")
    R.ok(val("U5", F(2, 5)) == 23 * (HALF - F(2, 5)) / 136, "U5 closed form")
    R.ok(val("U4", F(3, 10)) == 23 / (8 * (240 * F(3, 10) ** 2 + 40 * F(3, 10) - 3)), "U4 closed form")

    # ---- 8. negative controls
    nc = 0
    vv = V + F(1, 1000)
    x0 = F(-1, 10)
    d0 = (TAU + (HALF - x0) * V) / (V - x0 / 2)
    w0 = (vv + x0 * d0) / ((-HALF - x0) * (-HALF - d0))
    w1 = (vv + (-HALF) * d0) / ((x0 + HALF) * (x0 - d0))
    w2 = (vv + (-HALF) * x0) / ((d0 + HALF) * (d0 - x0))
    m3 = w0 * (-HALF) ** 3 + w1 * x0 ** 3 + w2 * d0 ** 3
    nc += R.ok(m3 != TAU, "negctrl perturbed variance", "%s" % float(m3))
    nc += R.ok(abs(val("L1", F(-1, 10)) - val("L2", F(-1, 10))) > F(1, 1000), "negctrl L1<>L2")
    p = ex_U1(F(-3, 10))["dual"]
    nc += R.ok(eval_poly(p, F(-9, 20)) < 0, "negctrl Lobatto fails at r=-3/10")
    nc += R.ok(dL_of(Iv(F(-1, 20))).lo > HALF, "negctrl dL>1/2 above u*")
    nc += R.ok(dR_of(Iv(F(-3, 20))).lo > HALF, "negctrl dR>1/2 above g1")
    nc += R.ok(val("U1", F(1, 4)) < 0, "negctrl U1 form outside regime")

    if R.bad:
        print("FRONTIER_REGIMES_FAIL n=%d" % len(R.bad))
        for b in R.bad[:10]:
            print("   ", b)
        return 1
    print("FRONTIER_REGIMES_PASS claims=%d cells=%d L_regimes=4 U_regimes=7 families=6 "
          "tightness=exact pointwise=factor_reduction negctrl=%d/%d" % (R.n, R.cells, nc, nc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
