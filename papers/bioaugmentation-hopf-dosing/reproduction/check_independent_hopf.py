"""Independent exact checker: oscillation onset in a bioaugmentation model.

Model: dimensionless system (2.5a)-(2.5e) of arXiv:2612.12998v1, Table 3 values,
both toxicity couplings multiplied by a common factor kappa, constant dose u.
Everything is rational arithmetic; the Lyapunov part uses outward-rounded
rational intervals.  Usage: check_independent_hopf.py [--mutate 1..7]
"""
import math
import sys
from fractions import Fraction as Fr
from itertools import combinations

MUT = 0
if len(sys.argv) > 1:
    if len(sys.argv) != 3 or sys.argv[1] != "--mutate" or sys.argv[2] not in list("1234567"):
        print("usage: [--mutate 1..7]")
        sys.exit(2)
    MUT = int(sys.argv[2])

BAD = []


def check(name, ok, note=""):
    print(("ok   " if ok else "FAIL ") + name + (" | " + note if note else ""))
    if not ok:
        BAD.append(name)


# ---------- polynomials (low degree first) ----------
def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b, c=1):
    n = max(len(a), len(b))
    return trim([(a[k] if k < len(a) else 0) + c * (b[k] if k < len(b) else 0) for k in range(n)])


def pmul(a, b):
    if not a or not b:
        return []
    o = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i + j] += x * y
    return trim(o)


def pdivmod(a, b):
    a = trim(a)
    q = [Fr(0)] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b):
        c = a[-1] / b[-1]
        k = len(a) - len(b)
        q[k] = c
        a = trim([a[i] - (c * b[i - k] if i >= k else 0) for i in range(len(a) - 1)])
    return trim(q), a


def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, pdivmod(a, b)[1]
        if b:
            b = [x / b[-1] for x in b]
    return [x / a[-1] for x in a]


def pval(a, x):
    r = Fr(0)
    for c in reversed(a):
        r = r * x + c
    return r


def pder(a):
    return trim([k * a[k] for k in range(1, len(a))])


def roots_in(a, lo, hi):
    """Number of distinct real roots in (lo, hi]; Sturm sequence."""
    a = pdivmod(a, pgcd(a, pder(a)))[0] if len(a) > 1 else a
    seq = [a, pder(a)]
    while seq[-1]:
        r = pdivmod(seq[-2], seq[-1])[1]
        m = abs(r[-1]) if r else 1
        seq.append([-x / m for x in r])
    seq.pop()

    def var(x):
        s = [v for v in (pval(q, x) for q in seq) if v != 0]
        return sum(1 for k in range(len(s) - 1) if s[k] * s[k + 1] < 0)
    return var(lo) - var(hi)


class RF:
    """Reduced rational function in one variable."""

    def __init__(self, n, d=(Fr(1),)):
        n, d = trim(n), trim(d)
        g = pgcd(n, d) if n else d
        n, d = pdivmod(n, g)[0], pdivmod(d, g)[0]
        self.n, self.d = [x / d[-1] for x in n], [x / d[-1] for x in d]

    def __add__(self, o):
        o = rf(o)
        return RF(padd(pmul(self.n, o.d), pmul(o.n, self.d)), pmul(self.d, o.d))
    __radd__ = __add__

    def __neg__(self):
        return RF([-x for x in self.n], self.d)

    def __sub__(self, o):
        return self + (-rf(o))

    def __rsub__(self, o):
        return rf(o) - self

    def __mul__(self, o):
        o = rf(o)
        return RF(pmul(self.n, o.n), pmul(self.d, o.d))
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = rf(o)
        return RF(pmul(self.n, o.d), pmul(self.d, o.n))

    def __rtruediv__(self, o):
        return rf(o) / self

    def at(self, x):
        return pval(self.n, x) / pval(self.d, x)

    def der(self):
        return RF(padd(pmul(pder(self.n), self.d), pmul(self.n, pder(self.d)), -1), pmul(self.d, self.d))


def rf(o):
    return o if isinstance(o, RF) else RF([Fr(o)])


def sign_on(f, lo, hi):
    """Constant sign of f on the open interval (lo, hi), else 0."""
    for q in (f.n, f.d):
        inner = roots_in(q, lo, hi) - (1 if pval(q, hi) == 0 else 0) if len(q) > 1 else 0
        if inner:
            return 0
    v = f.at((lo + hi) / 2)
    return 1 if v > 0 else -1


# ---------- model ----------
phi, gb, mb, pP, pC = Fr(1, 20), Fr(1, 10), Fr(2, 5), Fr(1, 50), Fr(1, 10)
bP, bC, eta = Fr(1, 2), Fr(3, 2), Fr(6, 5)
if MUT == 1:
    pC = Fr(11, 100)
A = gb + mb + phi


def field(s, i, r, p, c, k, u):
    b = k * (bP * p + bC * c)
    return [s * (1 - s - i - r) - b * s - phi * s - u * s, b * s - A * i,
            gb * i + u * s - phi * r, i - eta * (s + r) * p - pP * p, i - pC * c]


def jac(s, i, r, p, c, k, u):
    b = k * (bP * p + bC * c)
    kbps, kbcs = k * bP * s, k * bC * s
    up = eta * p
    z = 0 * s
    j = [[1 - 2 * s - i - r - b - phi - u, -s, -s, -kbps, -kbcs],
         [b, z - A, z, kbps, kbcs],
         [z + u, z + gb, z - phi, z, z],
         [-up, z + 1, -up, -(eta * (s + r)) - pP, z],
         [z, z + 1, z, z, z - pC]]
    if MUT == 2:
        j[3][2] = z
    return j


def det(m):
    if len(m) == 1:
        return m[0][0]
    t = None
    for c in range(len(m)):
        if isinstance(m[0][c], RF) and not m[0][c].n:
            continue
        x = m[0][c] * det([row[:c] + row[c + 1:] for row in m[1:]])
        x = -x if c % 2 else x
        t = x if t is None else t + x
    return 0 * m[0][0] if t is None else t


def charpoly(m):
    """a1..a5 of det(x-M), as signed sums of principal minors."""
    out = []
    for k in range(1, 6):
        t = 0 * m[0][0]
        for idx in combinations(range(5), k):
            t = t + det([[m[a][b] for b in idx] for a in idx])
        out.append(-t if k % 2 else t)
    return out


def hurwitz(a):
    a1, a2, a3, a4, a5 = a
    z = 0 * a1
    m = [[a1, a3, a5, z], [z + 1, a2, a4, z], [z, a1, a3, a5], [z, z + 1, a2, a4]]
    if MUT == 3:
        m[1][2] = -a4
    return [det([row[:k] for row in m[:k]]) for k in (2, 3, 4)]


# ---------- intervals ----------
SC = 1 << 260


class IV:
    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        self.lo = Fr(math.floor(lo * SC), SC)
        self.hi = Fr(math.ceil(hi * SC), SC)

    def __add__(self, o):
        o = iv(o)
        return IV(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__

    def __neg__(self):
        return IV(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-iv(o))

    def __rsub__(self, o):
        return iv(o) - self

    def __mul__(self, o):
        o = iv(o)
        v = [self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi]
        return IV(min(v), max(v))
    __rmul__ = __mul__

    def inv(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval contains zero")
        return IV(1 / self.hi, 1 / self.lo)

    def __truediv__(self, o):
        return self * iv(o).inv()

    def __rtruediv__(self, o):
        return iv(o) * self.inv()

    def sqrt(self):
        lo = Fr(math.isqrt(math.floor(self.lo * SC * SC)), SC)
        hi = Fr(math.isqrt(math.ceil(self.hi * SC * SC)) + 1, SC)
        return IV(lo, hi)

    def has0(self):
        return self.lo <= 0 <= self.hi


def iv(o):
    return o if isinstance(o, IV) else IV(Fr(o))


class CI:
    """Rectangular complex interval."""

    def __init__(self, re, im=0):
        self.re, self.im = iv(re), iv(im)

    def __add__(self, o):
        o = ci(o)
        return CI(self.re + o.re, self.im + o.im)
    __radd__ = __add__

    def __neg__(self):
        return CI(-self.re, -self.im)

    def __sub__(self, o):
        return self + (-ci(o))

    def __mul__(self, o):
        o = ci(o)
        return CI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = ci(o)
        n = o.re * o.re + o.im * o.im
        t = self * CI(o.re, -o.im)
        return CI(t.re / n, t.im / n)

    def conj(self):
        return CI(self.re, -self.im)


def ci(o):
    return o if isinstance(o, CI) else CI(o)


def solve(m, rhs):
    n = len(m)
    m = [[ci(x) for x in m[r]] + [ci(rhs[r])] for r in range(n)]

    def size(x):
        return min(abs(x.re.lo), abs(x.re.hi)) * (not x.re.has0()) + min(abs(x.im.lo), abs(x.im.hi)) * (not x.im.has0())
    for c in range(n):
        piv = max(range(c, n), key=lambda r: size(m[r][c]))
        m[c], m[piv] = m[piv], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                m[r] = [m[r][k] - f * m[c][k] if k > c else (CI(0) if k == c else m[r][k]) for k in range(n + 1)]
    return [m[r][n] / m[r][r] for r in range(n)]


def bilinear(x, y, k):
    s, i, r, p, c = x
    S, I, R, P, C = y
    g = -(s * (S + I + R)) - S * (s + i + r)
    f = (p * S + P * s) * (k * bP) + (c * S + C * s) * (k * bC)
    return [g - f, f, CI(0), -(((s + r) * P + (S + R) * p) * eta), CI(0)]


def dot(w, v):
    t = CI(0)
    for a, b in zip(w, v):
        t = t + a * b
    return t


def first_lyapunov(state, k, u, w2):
    """Enclosure of c1 = g21/2 (critical eigenvector with i-component 1)."""
    J = jac(*state, k, u)
    w = w2.sqrt()
    iw = CI(0, w)

    def shifted(z):
        return [[ci(J[a][b]) - (z if a == b else CI(0)) for b in range(5)] for a in range(5)]
    M = shifted(iw)
    keep = [0, 2, 3, 4]
    x = solve([[M[a][b] for b in keep] for a in keep], [-M[a][1] for a in keep])
    q = [x[0], CI(1), x[1], x[2], x[3]]
    y = solve([[M[b][a] for b in keep] for a in keep], [-M[1][a] for a in keep])
    l = [y[0], CI(1), y[1], y[2], y[3]]
    res = dot(M[1], q)
    resl = dot(l, [M[a][1] for a in range(5)])
    n = dot(l, q)
    l = [a / n for a in l]
    qb = [a.conj() for a in q]
    h11 = solve(J, [-a for a in bilinear(q, qb, k)])
    h20 = solve([[-a for a in row] for row in shifted(iw + iw)], bilinear(q, q, k))
    t = dot(l, bilinear(q, h11, k)) * 2 + dot(l, bilinear(qb, h20, k))
    if MUT == 4:
        t = dot(l, bilinear(q, h11, k)) * (-2) + dot(l, bilinear(qb, h20, k))
    ok = res.re.has0() and res.im.has0() and resl.re.has0() and resl.im.has0()
    return t.re / 2, ok


def bisect(poly, lo, hi, width):
    up = pval(poly, lo) > 0
    while hi - lo > width:
        m = (lo + hi) / 2
        if (pval(poly, m) > 0) == up:
            lo = m
        else:
            hi = m
    return lo, hi


def rf_iv(f, x):
    def h(q):
        t = IV(0)
        for c in reversed(q):
            t = t * x + c
        return t
    return h(f.n) / h(f.d)


def dec(x, n=12):
    return ("-" if x < 0 else "") + "%d.%0*d" % (abs(x) // 1, n, int(abs(x) % 1 * 10 ** n))


def crossing_data(tag, var_par, state, k, u, a, H, lo, hi, cubic_sign):
    """Local Hopf data at the simple root of H4 in (lo, hi)."""
    l, h = bisect(H[2].n, lo, hi, Fr(1, 10 ** 60))
    x = IV(l, h)
    ai = [rf_iv(f, x) for f in a]
    w2 = (ai[0] * ai[3] - ai[4]) / rf_iv(H[0], x)
    # x^5+... = (x^2+w2)(x^3 + a1 x^2 + (a2-w2) x + a5/w2) at the root of H4
    e1, e2, e3 = ai[0], ai[1] - w2, ai[4] / w2
    check(tag + ": other three eigenvalues in the open left half plane",
          w2.lo > 0 and e1.lo > 0 and e2.lo > 0 and e3.lo > 0 and (e1 * e2 - e3).lo > 0)
    w = w2.sqrt()
    # derivative of the critical root with respect to the physical parameter
    da = [rf_iv(f.der(), x) for f in a]
    nu = CI(0, w)
    pw = [CI(1)]
    for _ in range(5):
        pw.append(pw[-1] * nu)
    num = dot([ci(t) for t in da], [pw[4 - j] for j in range(5)])
    den = pw[4] * 5 + dot([ci(t) for t in ai[:4]], [pw[3 - j] * (4 - j) for j in range(4)])
    rate = (-(num / den)).re / rf_iv(var_par.der(), x)
    st = [rf_iv(rf(f), x) for f in state]
    c1, ok = first_lyapunov(st, rf_iv(rf(k), x), rf_iv(rf(u), x), w2)
    par = rf_iv(var_par, x)
    check(tag + ": eigenvector residuals enclose zero", ok)
    check(tag + ": transversal, d Re(nu)/d par has the expected sign", rate.lo * cubic_sign > 0 and rate.hi * cubic_sign > 0,
          "d Re(nu)/d par = " + dec(rate.lo))
    check(tag + ": first Lyapunov quantity negative (supercritical)", c1.hi < 0,
          "Re c1 = " + dec(c1.lo) + ", interval width < 1e-20: " + str(c1.hi - c1.lo < Fr(1, 10 ** 20)))
    print("     par = " + dec(par.lo) + ", freq^2 = " + dec(w2.lo) + ", freq = " + dec(w.lo))
    return l, h, par, w2, c1


def main():
    X = RF([Fr(0), Fr(1)])
    s0 = 1 - phi
    # ----- branch 1: no dose, parametrised by the exposure rate lambda -----
    L = X
    s = (s0 - L) / (1 + L * (phi + gb) / (A * phi))
    i = L * s / A
    r = gb * i / phi
    p = i / (eta * (s + r) + pP)
    c = i / pC
    k = L / (bP * p + bC * c)
    check("T: equilibrium equations vanish identically", all(not f.n for f in field(s, i, r, p, c, k, 0)))
    check("T: 1/kappa(0) = R0 = 17005/638", 1 / k.at(Fr(0)) == Fr(17005, 638))
    lo, hi = Fr(0), s0
    check("T: kappa strictly increasing in lambda on (0,19/20)", sign_on(k.der(), lo, hi) == 1)
    a = charpoly(jac(s, i, r, p, c, k, 0))
    H = hurwitz(a)
    if MUT == 5:
        a[1] = -a[1]
    check("T: a1..a5 and H2 positive on (0,19/20)", all(sign_on(f, lo, hi) == 1 for f in a + [H[0]]))
    n4 = roots_in(H[2].n, lo, hi)
    check("T: H4 has exactly one zero on (0,19/20]", n4 == 1 and len(H[2].n) == 20 and roots_in(H[2].d, lo, hi) == 0,
          "numerator degree %d, Sturm count %d" % (len(H[2].n) - 1, n4))
    b0, b1 = Fr(7058119203, 10 ** 10), Fr(7058119204, 10 ** 10)
    if MUT == 6:
        b0, b1 = b0 + Fr(1, 10 ** 10), b1 + Fr(1, 10 ** 10)
    check("T: bracket for lambda_H", H[2].at(b0) > 0 > H[2].at(b1))
    check("T: H3 positive on (0, lambda_H]", sign_on(H[1], lo, b1) == 1)
    check("T: kappa_H in (0.6379458222, 0.6379458226)",
          Fr(6379458222, 10 ** 10) < k.at(b0) < k.at(b1) < Fr(6379458226, 10 ** 10))
    v = [f.at(Fr(3, 4)) for f in a]
    h = hurwitz(v)
    row = [Fr(1), v[0], h[0] / v[0], h[1] / h[0], h[2] / h[1], v[4]]
    check("T: two unstable eigenvalues above kappa_H (Routh count at lambda=3/4)",
          sum(1 for j in range(5) if row[j] * row[j + 1] < 0) == 2)
    if n4 == 1 and not BAD:
        _, _, par, w2, c1 = crossing_data("T", k, [s, i, r, p, c], k, Fr(0), a, H, Fr(1, 100), Fr(94, 100), 1)
        check("T: Re c1 in (-2.7262, -2.7261)", Fr(-27262, 10 ** 4) < c1.lo and c1.hi < Fr(-27261, 10 ** 4))
        check("T: freq^2 in (0.0691396079, 0.0691396081)", Fr(691396079, 10 ** 10) < w2.lo and w2.hi < Fr(691396081, 10 ** 10))
    # ----- branch 2: kappa = 1, constant dose u, parametrised by s -----
    s = X
    q = (bP * s / (A - s * bC / pC) - pP) / eta          # q = s + rho
    i = (s0 * s - s * q - phi * q + phi * s) / (A - gb + s)
    if MUT == 7:
        i = (s0 * s - s * q - phi * q) / (A - gb + s)
    r = q - s
    u = s0 - A * i / s - i - q
    p = i / (eta * q + pP)
    c = i / pC
    check("D: equilibrium equations vanish identically", all(not f.n for f in field(s, i, r, p, c, Fr(1), u)))
    lo, hi = Fr(303, 10000), Fr(345, 10000)
    crit = bisect(i.n, lo, hi, Fr(1, 10 ** 30)) if roots_in(i.n, lo, hi) == 1 else (lo, hi)
    check("D: u strictly increasing in s; u=0 and i=0 each met once",
          sign_on(u.der(), lo, hi) == 1 and roots_in(u.n, lo, hi) == 1 and roots_in(i.n, lo, hi) == 1)
    check("D: u_crit bracket and zero of 31200u^2-47100u+16367",
          Fr(5423192948, 10 ** 10) < u.at(crit[0]) < u.at(crit[1]) < Fr(5423192949, 10 ** 10)
          and all(31200 * x * x - 47100 * x + 16367 > 0 for x in [Fr(5423192948, 10 ** 10)])
          and all(31200 * x * x - 47100 * x + 16367 < 0 for x in [Fr(5423192949, 10 ** 10)]))
    z = bisect(u.n, lo, hi, Fr(1, 10 ** 30))
    check("D: i, rho, p positive for u in [0,u_crit)", all(sign_on(f, z[0], crit[0]) == 1 for f in (i, r, p)))
    a = charpoly(jac(s, i, r, p, c, Fr(1), u))
    H = hurwitz(a)
    check("D: a1..a4 and H2 positive on (0.0303,0.0345)", all(sign_on(f, lo, hi) == 1 for f in a[:4] + [H[0]]))
    check("D: a5 vanishes only with i", not pdivmod(a[4].n, i.n)[1] and roots_in(a[4].n, lo, hi) == 1
          and a[4].at(lo) > 0)
    n4 = roots_in(H[2].n, lo, hi)
    check("D: H4 has exactly one zero on the dose branch", n4 == 1 and H[2].at(lo) < 0 < H[2].at(hi),
          "numerator degree %d, Sturm count %d" % (len(H[2].n) - 1, n4))
    if n4 == 1 and not BAD:
        l, h, par, w2, c1 = crossing_data("D", u, [s, i, r, p, c], Fr(1), u, a, H, lo, hi, -1)
        check("D: H3 positive from s_H up to u_crit", sign_on(H[1], l, hi) == 1)
        check("D: Re c1 in (-11.8970, -11.8969)", Fr(-118970, 10 ** 4) < c1.lo and c1.hi < Fr(-118969, 10 ** 4))
        check("D: u_H in (0.1982409085, 0.1982409086)", Fr(1982409085, 10 ** 10) < par.lo and par.hi < Fr(1982409086, 10 ** 10))
    print("RESULT " + ("PASS" if not BAD else "FAIL: " + "; ".join(BAD)))
    sys.exit(1 if BAD else 0)


main()
