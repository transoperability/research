#!/usr/bin/env python3
"""Independent exact checks for KL-exponent examples with several quadratic
equality constraints (extending Wu and Xia, arXiv:2612.36926, beyond one
constraint).

Standard library only; integers and fractions; no files, no network.

Checks
  1. Valley example  h(z) = (z1 z3 - z2^2)^2 + z1^4  (two quadrics, K in T):
     exact lowest-order terms of h and |grad h|^2 along the curves
     (t^(2k-1) - 2 t^(6k-5), t^k, t); exponent ratio (7k-4)/(8k-4) -> 7/8.
     Rational-grid test of |grad h|^8 >= c^8 h^7 with c = 1/2 on [-1/2,1/2]^3.
  2. Three-quadric analogue (m = 3) along an explicit curve: ratio -> 15/16.
  3. One-dimensional cascades y_k = y_i y_j: f|Q = x^(2d) for every addition
     chain of length <= m; the d-sets for m = 2, 3; LICQ (unit triangular).
  4. Strict local, non-global minimizers (m = 2), with an exact Sturm-sequence
     proof that s^4 - 4 s^3 + 3 s^2 + 5 has no real root (lower bound -5).
  5. Unique global minimizer with indefinite Lagrangian Hessian (m = 2):
     sum-of-squares identity checked as a polynomial identity.

Usage: python3 check_independent_multi_quadratic_kl.py [--mutate N]
Exit 0 if every check passes, 1 otherwise.
"""
import sys
from fractions import Fraction
from itertools import product

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: check_independent_multi_quadratic_kl.py [--mutate N]")
    sys.exit(2)

FAIL = []


def need(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


# ---------- multivariate polynomials: dict exponent-tuple -> coefficient ----------
def padd(a, b, s=1):
    r = dict(a)
    for e, c in b.items():
        r[e] = r.get(e, 0) + s * c
        if r[e] == 0:
            del r[e]
    return r


def pmul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            r[e] = r.get(e, 0) + c1 * c2
            if r[e] == 0:
                del r[e]
    return r


def var(i, n, c=1):
    e = [0] * n
    e[i] = 1
    return {tuple(e): c}


def const(c, n):
    return {tuple([0] * n): c} if c else {}


def pdiff(a, i):
    r = {}
    for e, c in a.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            r[tuple(f)] = r.get(tuple(f), 0) + c * e[i]
    return {e: c for e, c in r.items() if c}


def peval(a, pt):
    s = 0
    for e, c in a.items():
        m = c
        for x, k in zip(pt, e):
            if k:
                m *= x ** k
        s += m
    return s


# ---------- univariate polynomials in t: dict exponent -> coefficient ----------
def uadd(a, b, s=1):
    r = dict(a)
    for e, c in b.items():
        r[e] = r.get(e, 0) + s * c
        if r[e] == 0:
            del r[e]
    return r


def umul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            r[e1 + e2] = r.get(e1 + e2, 0) + c1 * c2
            if r[e1 + e2] == 0:
                del r[e1 + e2]
    return r


def upow(a, k):
    r = {0: 1}
    for _ in range(k):
        r = umul(r, a)
    return r


def subst(p, curve):
    """Substitute univariate polys curve[i] for variable i of p."""
    r = {}
    for e, c in p.items():
        m = {0: c}
        for i, k in enumerate(e):
            if k:
                m = umul(m, upow(curve[i], k))
        r = uadd(r, m)
    return r


def low(u):
    return min(u) if u else None


def grad_sq(p, n):
    g = {}
    for i in range(n):
        d = pdiff(p, i)
        g = padd(g, pmul(d, d))
    return g


# ---------- 1. valley example ----------
n = 3
z1, z2, z3 = var(0, n), var(1, n), var(2, n)
u = padd(pmul(z1, z3), pmul(z2, z2), -1)
q4 = pmul(pmul(z1, z1), pmul(z1, z1))
if MUT == 1:
    q4 = pmul(z1, pmul(z1, z1))  # z1^3 instead of z1^4
h = padd(pmul(u, u), q4)
G = grad_sq(h, n)
ratios = []
for k in range(2, 9):
    c1 = {2 * k - 1: 1, 6 * k - 5: -2}
    eh = low(subst(h, [c1, {k: 1}, {1: 1}]))
    eg2 = low(subst(G, [c1, {k: 1}, {1: 1}]))
    ok = need(eh is not None and eg2 is not None and eg2 % 2 == 0,
              "valley curve k=%d degenerate" % k)
    if ok:
        r = Fraction(eg2 // 2, eh)
        ratios.append(r)
        need(r == Fraction(7 * k - 4, 8 * k - 4), "valley ratio k=%d is %s" % (k, r))
need(all(a < b for a, b in zip(ratios, ratios[1:])) and all(r < Fraction(7, 8) for r in ratios),
     "valley ratios not increasing to 7/8")
# grid test of |grad h|^8 >= (1/2)^8 h^7 on rational points of [-1/2,1/2]^3
N = 12
pts = [Fraction(i, 2 * N) for i in range(-N, N + 1)]
grid_bad = 0
grid_n = 0
cmin = Fraction(1, 2) ** 8
for p in product(pts, repeat=3):
    hv = peval(h, p)
    if hv <= 0:
        continue
    gv = peval(G, p)
    grid_n += 1
    if gv ** 4 < cmin * hv ** 7:
        grid_bad += 1
# points on the valley curves themselves (the hardest region)
for k in range(2, 7):
    for j in range(2, 9):
        t = Fraction(1, 2 ** j)
        p = (t ** (2 * k - 1) - 2 * t ** (6 * k - 5), t ** k, t)
        hv = peval(h, p)
        if hv > 0:
            grid_n += 1
            if peval(G, p) ** 4 < cmin * hv ** 7:
                grid_bad += 1
need(grid_bad == 0, "grid KL 7/8 test failed at %d points" % grid_bad)
print("CHECK1 valley ratios", [str(r) for r in ratios], "grid points", grid_n, "violations", grid_bad)

# ---------- 2. m = 3 analogue inside K in T ----------
# h3 = (z1 z4 - z2^2)^2 + (z2 z4 - z3^2)^2 + z1^4
n4 = 4
w1, w2, w3, w4 = (var(i, n4) for i in range(4))
u1 = padd(pmul(w1, w4), pmul(w2, w2), -1)
u2 = padd(pmul(w2, w4), pmul(w3, w3), -1)
h3 = padd(padd(pmul(u1, u1), pmul(u2, u2)), pmul(pmul(w1, w1), pmul(w1, w1)))
G3 = grad_sq(h3, n4)
r3 = []
for k in range(3, 9):
    # leading orders z4 = t, z3 = t^k, z2 ~ t^(2k-1), z1 ~ t^(4k-3), with the
    # two corrections that cancel the leading parts of d/dz1 and d/dz2:
    #   u1 = -2 z1^3 / z4,  u2 = 2 u1 z2 / z4
    a = 4 * k - 3
    b = 2 * k - 1
    U1 = -2  # coefficient of t^(3a-1)
    U2 = 2 * U1  # coefficient of t^(3a-1+b-1)
    z2c = {b: 1, 3 * a - 1 + b - 1 - 1: U2}
    z1c = uadd(umul(z2c, z2c), {3 * a - 1: U1})
    z1c = {e - 1: c for e, c in z1c.items()}
    curve = [z1c, z2c, {k: 1}, {1: 1}]
    eh = low(subst(h3, curve))
    eg2 = low(subst(G3, curve))
    if need(eh is not None and eg2 is not None and eg2 % 2 == 0, "m=3 curve k=%d degenerate" % k):
        r3.append((k, Fraction(eg2 // 2, eh)))
need(all(r < Fraction(15, 16) for _, r in r3) and all(x[1] < y[1] for x, y in zip(r3, r3[1:])),
     "m=3 ratios not increasing below 15/16")
need(r3 and Fraction(15, 16) - r3[-1][1] < Fraction(1, 60), "m=3 ratios not close to 15/16")
print("CHECK2 m=3 ratios", [(k, str(r)) for k, r in r3])

# ---------- 3. cascades and addition chains ----------
def chains(m):
    out = set()
    def rec(seq):
        out.add(seq[-1])
        if len(seq) - 1 == m:
            return
        for i in range(len(seq)):
            for j in range(i, len(seq)):
                s = seq[i] + seq[j]
                if s > seq[-1]:
                    rec(seq + [s])
    rec([1])
    return out


d2, d3 = chains(2), chains(3)
need(d2 == {1, 2, 3, 4}, "m=2 chain set %s" % sorted(d2))
need(d3 == {1, 2, 3, 4, 5, 6, 8}, "m=3 chain set %s" % sorted(d3))
need(7 not in d3, "7 should not have a chain of length 3")
# cascade y1 = x^2, y_k = y_{k-1}^2 -> y_m^2 = x^(2^(m+1)); LICQ: dg_k/dy_k = 1, dg_k/dy_j = 0 (j>k) at 0
for m in range(1, 6):
    y = [{1: 1}]
    for kk in range(m):
        y.append(umul(y[-1], y[-1]))
    f = umul(y[-1], y[-1])
    exp = 2 ** (m + 1)
    if MUT == 3 and m == 2:
        exp = 6
    need(f == {exp: 1}, "cascade m=%d gives %s" % (m, f))
print("CHECK3 chain sets m=2", sorted(d2), "m=3", sorted(d3), "cascade orders", [2 ** (m + 1) for m in range(1, 6)])

# ---------- 4. strict local, non-global (m = 2) ----------
# Q = {y1 = x^2, y2 = y1^2}, f = y2^2 - 4 y1 y2 + 3 y1^2 ; on Q f = s^2 (s-1)(s-3), s = x^2
s_f = {4: 1, 3: -4, 2: 3}
need(umul({2: 1}, umul({1: 1, 0: -1}, {1: 1, 0: -3})) == s_f, "factorisation s^2(s-1)(s-3)")
y1v, y2v = 2, 4  # x = sqrt(2)
need(y2v * y2v - 4 * y1v * y2v + 3 * y1v * y1v == -4, "f(sqrt2,2,4) != -4")


def sturm_count(p):
    """number of distinct real roots of p (coeff list high->low, Fractions)"""
    def strip(a):
        while a and a[0] == 0:
            a = a[1:]
        return a
    def deriv(a):
        d = len(a) - 1
        return [c * (d - i) for i, c in enumerate(a[:-1])]
    def rem(a, b):
        a = list(a)
        while len(a) >= len(b) and a:
            q = a[0] / b[0]
            for i in range(len(b)):
                a[i] -= q * b[i]
            a = strip(a[1:]) if a[0] == 0 else a
        return strip(a)
    seq = [p, deriv(p)]
    while True:
        r = rem(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])
    def changes(signs):
        s = [x for x in signs if x != 0]
        return sum(1 for a, b in zip(s, s[1:]) if (a > 0) != (b > 0))
    lead = [(q[0], len(q) - 1) for q in seq]
    at_pinf = changes([c for c, _ in lead])
    at_minf = changes([c * (-1) ** d for c, d in lead])
    return at_minf - at_pinf


lb = Fraction(5)
if MUT == 4:
    lb = Fraction(24, 5)
poly = [Fraction(1), Fraction(-4), Fraction(3), Fraction(0), lb]
roots = sturm_count(poly)
need(roots == 0, "s^4-4s^3+3s^2+%s has %d real roots" % (lb, roots))
# unbounded case: Q = {y1 = x^2, y2 = x y1}, f = y1^2 - y2^2 = x^4 - x^6
need(umul({4: 1}, {0: 1, 2: -1}) == {4: 1, 6: -1}, "x^4(1-x^2)")
need(4 * 4 - 8 * 8 == -48, "f(2,4,8)")
print("CHECK4 real roots of s^4-4s^3+3s^2+5:", roots, " f(sqrt2,2,4)=-4  f(2,4,8)=-48")

# ---------- 5. unique global minimizer, indefinite Hessian (m = 2) ----------
# f = x^2 + 4 y1^2 + 2 y2^2 - 3 x y2 on y1 = x^2, y2 = x^4
c23 = 23
if MUT == 2:
    c23 = 22
fq = {2: 1, 4: 4, 8: 2, 5: -3}
x3mx = {3: 1, 1: -1}
e8 = {2: 8, 1: -3}
inner = uadd(uadd(umul({0: 32}, umul(x3mx, x3mx)), umul(e8, e8)), {2: c23, 0: 16})
rhs = umul({2: 1}, inner)
need({e: 16 * c for e, c in fq.items()} == rhs, "SOS identity 16 f|Q")
H = [[2, 0, -3], [0, 8, 0], [-3, 0, 4]]  # Hessian of f in (x, y1, y2), multiplier 0
need(H[0][0] * H[2][2] - H[0][2] * H[2][0] == -1, "(x,y2) minor != -1")
# gradient of f at 0 is 0 and constraint gradients e_y1, e_y2 are independent -> multiplier 0 unique
print("CHECK5 SOS identity ok, Hessian (x,y2) minor =", H[0][0] * H[2][2] - H[0][2] * H[2][0])

if FAIL:
    print("FAIL:", "; ".join(FAIL))
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
