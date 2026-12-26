"""Exact checks for "Engel weight-zero ideals and Lyubich train algebras".

Python standard library only. All arithmetic is over the rationals or modulo a
prime. A baric algebra is stored by e*e = e + d0, the matrix E of L_e on N and
the commutative product of N. Any failed check raises AssertionError, so the
exit code is then nonzero.
"""
from fractions import Fraction as Q
from itertools import product as cart
import random

HALF = Q(1, 2)


# ---------- polynomials in several variables: dict exponent tuple -> coefficient
def _check(cond, msg="verification check failed"):
    if not cond:
        raise AssertionError(msg)

def padd(a, b, s=1):
    r = dict(a)
    for m, c in b.items():
        v = r.get(m, 0) + s * c
        if v:
            r[m] = v
        else:
            r.pop(m, None)
    return r


def pmul(a, b):
    r = {}
    for m, c in a.items():
        for k, d in b.items():
            t = tuple(i + j for i, j in zip(m, k))
            v = r.get(t, 0) + c * d
            if v:
                r[t] = v
            else:
                r.pop(t, None)
    return r


def pscale(a, s):
    return {m: c * s for m, c in a.items()} if s else {}


def pdeg(a):
    return max((sum(m) for m in a), default=-1)


class Baric:
    """names: basis of N; d0, E, prod given sparsely by names."""

    def __init__(self, names, d0, E, prod):
        self.names, self.n = names, len(names)
        ix = {s: i for i, s in enumerate(names)}
        n = self.n
        self.d0 = [Q(0)] * n
        for s, c in d0.items():
            self.d0[ix[s]] = Q(c)
        # columns: E[i][j] = coefficient of basis i in e * basis j
        self.E = [[Q(0)] * n for _ in range(n)]
        for s, im in E.items():
            for t, c in im.items():
                self.E[ix[t]][ix[s]] = Q(c)
        self.T = [[[Q(0)] * n for _ in range(n)] for _ in range(n)]
        for (s, t), im in prod.items():
            for w, c in im.items():
                self.T[ix[s]][ix[t]][ix[w]] = Q(c)
                self.T[ix[t]][ix[s]][ix[w]] = Q(c)

    def mul(self, u, v):
        n = self.n
        return [sum((self.T[i][j][k] * u[i] * v[j] for i in range(n) if u[i]
                     for j in range(n) if v[j]), Q(0)) for k in range(n)]

    def Lam(self, u):
        n = self.n
        return [[sum((self.T[i][j][k] * u[i] for i in range(n)), Q(0))
                 for j in range(n)] for k in range(n)]

    def M(self, u):
        L = self.Lam(u)
        return [[self.E[i][j] + L[i][j] for j in range(self.n)] for i in range(self.n)]

    def Phi(self, u):
        Eu, uu = mv(self.E, u), self.mul(u, u)
        return [self.d0[i] + 2 * Eu[i] + uu[i] for i in range(self.n)]

    def d(self, u):
        return [a - b for a, b in zip(self.Phi(u), u)]

    def Phi_sym(self, y):
        n, z = self.n, tuple([0] * self.n)
        out = []
        for k in range(n):
            r = {z: self.d0[k]} if self.d0[k] else {}
            for j in range(n):
                if self.E[k][j]:
                    r = padd(r, pscale(y[j], 2 * self.E[k][j]))
            for i in range(n):
                for j in range(i, n):
                    c = self.T[i][j][k]
                    if c:
                        r = padd(r, pscale(pmul(y[i], y[j]), c if i == j else 2 * c))
            out.append(r)
        return out

    def iterates(self, count):
        n = self.n
        y = [{tuple(int(i == j) for j in range(n)): Q(1)} for i in range(n)]
        out = [y]
        for _ in range(count):
            y = self.Phi_sym(y)
            out.append(y)
        return out


# ---------- linear algebra
def mv(A, v):
    return [sum((a * x for a, x in zip(r, v) if a and x), Q(0)) for r in A]


def mm(A, B):
    c = list(zip(*B))
    return [[sum((a * b for a, b in zip(r, k) if a and b), Q(0)) for k in c] for r in A]


def charpoly(A):
    """Faddeev-LeVerrier, coefficients from the leading one down."""
    n = len(A)
    c, M = [Q(1)], [[Q(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        M = [[x + (c[-1] if i == j else 0) for j, x in enumerate(r)] for i, r in enumerate(M)]
        M = mm(A, M)
        c.append(-sum(M[i][i] for i in range(n)) / k)
    return c


def polymul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def from_roots(rs):
    p = [Q(1)]
    for r in rs:
        p = polymul(p, [Q(1), -Q(r)])
    return p


def low(p):
    return p[::-1]


def apply_shift(coeffs_low, its):
    """sum_k p_k Phi^k as a list of polynomials."""
    n = len(its[0])
    out = [dict() for _ in range(n)]
    for k, c in enumerate(coeffs_low):
        if c:
            out = [padd(o, pscale(f, c)) for o, f in zip(out, its[k])]
    return out


def is_zero(vec):
    return not any(vec)


def independent(its):
    """are the given iterates linearly independent?"""
    rows = []
    for v in its:
        row = {(i, m): c for i, f in enumerate(v) for m, c in f.items()}
        for piv, r in rows:
            if piv in row:
                s = row[piv] / r[piv]
                for k, c in r.items():
                    x = row.get(k, 0) - s * c
                    if x:
                        row[k] = x
                    else:
                        row.pop(k, None)
        if not row:
            return False
        rows.append((next(iter(row)), row))
    return True


def check_min_poly(A, roots):
    """the minimal vanishing polynomial of Phi is prod (T - r)."""
    p = low(from_roots(roots))
    its = A.iterates(len(roots))
    _check(is_zero(apply_shift(p, its)), "polynomial does not vanish")
    _check(independent(its[:len(roots)]), "polynomial is not minimal")
    return its


# ---------- the algebras
def H(n, rho):
    c = ["c%d" % i for i in range(1, n + 1)]
    return Baric(c, {}, {"c1": {"c1": Q(rho) / 2}},
                 {(c[i], c[i]): {c[i + 1]: 1} for i in range(n - 1)})


def G(n):
    c = ["c%d" % i for i in range(1, n + 1)]
    return Baric(c, {}, {s: {s: HALF} for s in c},
                 {(c[i], c[i]): {c[i + 1]: 1} for i in range(n - 1)})


SUTTLES_N = {("n", "q"): {"p": 1}, ("n", "r"): {"q": -1}}


def A5(eps):
    return Baric(list("npqr"), {"n": 1},
                 {"n": {"n": eps, "p": 1}, "p": {"q": 1}, "q": {"r": 1}}, SUTTLES_N)


def B5():
    return Baric(list("npqr"), {"n": 1},
                 {"n": {"n": HALF, "p": 1}, "p": {"p": HALF, "q": 1},
                  "q": {"q": HALF, "r": 1}, "r": {"r": HALF}}, SUTTLES_N)


def B6prime():
    names = list("yvpqr")
    return Baric(names, {}, {s: {s: HALF} for s in names},
                 {("y", "y"): {"v": 1}, ("y", "v"): {"p": 1}, ("y", "q"): {"p": 1},
                  ("y", "r"): {"q": -1}, ("v", "p"): {"q": 1}, ("v", "q"): {"r": 1}})


def E6():
    return Baric(["n", "m", "z", "p", "w"], {},
                 {"n": {"n": 1}, "m": {"m": Q(1, 4)}, "z": {"z": Q(3, 2)},
                  "p": {"p": HALF}, "w": {"w": HALF}},
                 {("n", "m"): {"z": 1}, ("p", "p"): {"w": 1}})


def random_baric(rng, n):
    names = ["b%d" % i for i in range(n)]
    r = lambda: {s: rng.randint(-2, 2) for s in names}
    return Baric(names, r(), {s: r() for s in names},
                 {(names[i], names[j]): r() for i in range(n) for j in range(i, n)})


def random_genetic(rng, n, eigen):
    c = ["c%d" % i for i in range(1, n + 1)]
    tail = lambda i: {c[k]: rng.randint(-2, 2) for k in range(i, n)}
    E = {}
    for i in range(n):
        im = tail(i + 1)
        im[c[i]] = rng.choice(eigen)
        E[c[i]] = im
    return Baric(c, tail(0), E,
                 {(c[i], c[j]): tail(j + 1) for i in range(n) for j in range(i, n)})


# ---------- Section 1: the spectral theorem
def QM(q, M, v):
    """q(M) v, q given from the constant term up."""
    out, w = [Q(0)] * len(v), v
    for c in q:
        out = [a + c * b for a, b in zip(out, w)]
        w = mv(M, w)
    return out


def check_derivative_identity(rng):
    """In EVERY baric algebra, with F(x) = q(M_x) d(x), the derivative of F is
    q(M)(2M-1)v + sum_k q_k sum_{i+j=k-1} M^i Lambda_{M^j d} v.
    F has degree <= deg q + 2 in t, so the coefficient of t is read off by
    exact interpolation."""
    for _ in range(12):
        n = rng.randint(2, 4)
        A = random_baric(rng, n)
        q = [Q(rng.randint(-2, 2)) for _ in range(3)] + [Q(1)]
        u = [Q(rng.randint(-2, 2)) for _ in range(n)]
        v = [Q(rng.randint(-2, 2)) for _ in range(n)]
        pts = [Q(t) for t in range(-3, 4)]
        vals = []
        for t in pts:
            x = [a + t * b for a, b in zip(u, v)]
            vals.append(QM(q, A.M(x), A.d(x)))
        deriv = [Q(0)] * n
        for a, ta in enumerate(pts):       # derivative at 0 of Lagrange basis
            others = [t for b, t in enumerate(pts) if b != a]
            den = Q(1)
            for t in others:
                den *= ta - t
            num = Q(0)
            for skip in range(len(others)):
                pr = Q(1)
                for b, t in enumerate(others):
                    if b != skip:
                        pr *= -t
                num += pr
            deriv = [x + num / den * y for x, y in zip(deriv, vals[a])]
        M, d = A.M(u), A.d(u)
        Mv = mv(M, v)
        rhs = QM(q, M, [2 * a - b for a, b in zip(Mv, v)])
        pw = [d]
        for _ in range(3):
            pw.append(mv(M, pw[-1]))
        for k in range(1, 4):
            for i in range(k):
                w = A.mul(pw[k - 1 - i], v)
                for _ in range(i):
                    w = mv(M, w)
                rhs = [a + q[k] * b for a, b in zip(rhs, w)]
        _check(rhs == deriv)


def check_lyubich(A, qroots, spectrum, rng):
    """train identity, Engel property, and constancy of char poly of M_x."""
    n = A.n
    q = low(from_roots(qroots))
    want = from_roots(spectrum)
    for _ in range(25):
        u = [Q(rng.randint(-4, 4)) for _ in range(n)]
        _check(is_zero(QM(q, A.M(u), A.d(u))), "train identity")
        _check(charpoly(A.Lam(u)) == [1] + [0] * n, "Engel")
        _check(charpoly(A.M(u)) == want, "characteristic polynomial")


def check_covector(rng):
    """phi M = mu phi  implies  phi Lambda_w = -(2mu-1) q(mu) phi, w = q[mu,M]d,
    whenever the derivative of q(M_x)d(x) vanishes at x. Tested in its
    unconditional form: phi F'(x) = (2mu-1)q(mu) phi + phi Lambda_w on random
    algebras with a prescribed left eigenvector (last row of M_x)."""
    for _ in range(20):
        n = rng.randint(2, 5)
        A = random_baric(rng, n)
        u = [Q(rng.randint(-2, 2)) for _ in range(n)]
        mu = Q(rng.randint(-3, 3))
        L = A.Lam(u)
        for j in range(n):                 # force phi = last coordinate
            A.E[n - 1][j] = (mu if j == n - 1 else Q(0)) - L[n - 1][j]
        M, d = A.M(u), A.d(u)
        q = [Q(rng.randint(-2, 2)) for _ in range(3)] + [Q(1)]
        pw = [d]
        for _ in range(3):
            pw.append(mv(M, pw[-1]))
        w = [Q(0)] * n
        for k in range(1, 4):
            for i in range(k):
                w = [a + q[k] * mu ** i * b for a, b in zip(w, pw[k - 1 - i])]
        qmu = sum(c * mu ** i for i, c in enumerate(q))
        for j in range(n):
            v = [Q(int(i == j)) for i in range(n)]
            Mv = mv(M, v)
            val = QM(q, M, [2 * a - b for a, b in zip(Mv, v)])
            for k in range(1, 4):
                for i in range(k):
                    t = A.mul(pw[k - 1 - i], v)
                    for _ in range(i):
                        t = mv(M, t)
                    val = [a + q[k] * b for a, b in zip(val, t)]
            _check(val[-1] == (2 * mu - 1) * qmu * v[-1] + A.mul(w, v)[-1])


def rank4_examples(rng):
    """X(X-1)(X-1/2)^2 with J = E - 1/2 of types (2),(3),(3,2),(3,3),...
    N = V + W with V V in W, W N = 0. The degree-two relation is then
    J^2(uv) + J(Ju v + u Jv) + (J^2u)v + u(J^2v) = 0, linear in the product;
    a random solution is taken and all four relations are checked on it."""
    done = 0
    for vt, wt in [((2,), (2,)), ((3,), (1,)), ((3, 2), (2, 1)), ((3, 3), (3,)),
                   ((3, 3), (3, 2)), ((2, 2), (3,)), ((3, 2, 1), (3, 3))]:
        a, b = sum(vt), sum(wt)
        def nil(tp):
            m = sum(tp)
            J = [[Q(0)] * m for _ in range(m)]
            s = 0
            for t in tp:
                for i in range(t - 1):
                    J[s + i + 1][s + i] = Q(1)
                s += t
            return J
        JV, JW = nil(vt), nil(wt)
        JV2, JW2 = mm(JV, JV), mm(JW, JW)
        pairs = [(i, j) for i in range(a) for j in range(i, a)]
        var = {(i, j, k): t for t, (i, j, k) in
               enumerate((i, j, k) for i, j in pairs for k in range(b))}
        idx = lambda i, j, k: var[(min(i, j), max(i, j), k)]
        rows = []
        for i, j in pairs:
            for k in range(b):
                r = {}
                def put(key, c):
                    if c:
                        r[key] = r.get(key, 0) + c
                for l in range(b):
                    put(idx(i, j, l), JW2[k][l])
                for s in range(a):
                    put(idx(s, j, k), JV2[s][i])
                    put(idx(i, s, k), JV2[s][j])
                    for l in range(b):
                        put(idx(s, j, l), JW[k][l] * JV[s][i])
                        put(idx(i, s, l), JW[k][l] * JV[s][j])
                rows.append({x: c for x, c in r.items() if c})
        piv = {}
        for r in rows:
            for p in list(r):
                if p in piv and p in r:
                    s = r[p]
                    for x, c in piv[p].items():
                        y = r.get(x, 0) - s * c
                        if y:
                            r[x] = y
                        else:
                            r.pop(x, None)
            while any(x in piv for x in r):
                p = next(x for x in r if x in piv)
                s = r[p]
                for x, c in piv[p].items():
                    y = r.get(x, 0) - s * c
                    if y:
                        r[x] = y
                    else:
                        r.pop(x, None)
            if r:
                p = next(iter(r))
                s = r[p]
                r = {x: c / s for x, c in r.items()}
                for o in piv:
                    if p in piv[o]:
                        t = piv[o][p]
                        for x, c in r.items():
                            y = piv[o].get(x, 0) - t * c
                            if y:
                                piv[o][x] = y
                            else:
                                piv[o].pop(x, None)
                piv[p] = r
        val = {x: Q(rng.randint(-3, 3)) for x in range(len(var)) if x not in piv}
        for p, r in piv.items():
            val[p] = -sum((c * val[x] for x, c in r.items() if x != p), Q(0))
        names = ["v%d" % i for i in range(a)] + ["w%d" % i for i in range(b)]
        A = Baric(names, {}, {}, {})
        for i in range(a + b):
            A.E[i][i] = HALF
        for i in range(a):
            for j in range(a):
                A.E[i][j] += JV[i][j]
                for k in range(b):
                    A.T[i][j][a + k] = val[idx(i, j, k)]
        for i in range(b):
            for j in range(b):
                A.E[a + i][a + j] += JW[i][j]
        nz = any(val.values())
        check_lyubich(A, [HALF, HALF], [HALF] * (a + b), rng)
        done += nz
    _check(done >= 5)
    return done


# ---------- Section 2: idempotents at a multiple root 1
def solve_mod(p1, c1):
    """polynomial congruent to 1 mod (T-1)^m and 0 mod c1 (lists, low first)."""
    m = p1
    # expand c1 at T = 1, invert as a power series to order m
    sh = [Q(0)] * m
    pw = [Q(1)]
    for c in c1:
        for i, x in enumerate(pw[:m]):
            sh[i] += c * x
        pw = polymul(pw, [Q(1), Q(1)])      # powers of (1+s), symmetric lists
    inv = [Q(0)] * m
    inv[0] = 1 / sh[0]
    for i in range(1, m):
        inv[i] = -sum(sh[j] * inv[i - j] for j in range(1, i + 1)) / sh[0]
    v, pw = [Q(0)], [Q(1)]
    for c in inv:
        L = max(len(v), len(pw))
        v = [(v[i] if i < len(v) else 0) + c * (pw[i] if i < len(pw) else 0) for i in range(L)]
        pw = polymul(pw, [Q(-1), Q(1)])
    return polymul(v, c1)


def drift(A, m, c1roots):
    """symbolic coordinates of c_0 - e, c_1, ..., c_{m-1}."""
    P = solve_mod(m, low(from_roots(c1roots)))
    out = []
    for _ in range(m):
        out.append(P)
        P = polymul(P, [Q(-1), Q(1)])
    its = A.iterates(max(len(p) for p in out) - 1)
    return [apply_shift(p, its) for p in out], its


def compose(A, y):
    return A.Phi_sym(y)


def vsub(a, b):
    return [padd(x, y, -1) for x, y in zip(a, b)]


def check_E6():
    A = E6()
    check_min_poly(A, [1, 1, 2, HALF, 3])
    (c0, c1), its = drift(A, 2, [2, HALF, 3])
    N = A.n
    mon = lambda **k: tuple(k.get(s, 0) for s in A.names)
    _check(c0 == [{}, {}, {mon(n=1, m=1): Q(-1)}, {mon(p=1): Q(1)}, {mon(w=1): Q(1)}])
    _check(c1 == [{}, {}, {}, {}, {mon(p=2): Q(1)}])
    # c0^2 - c0 = c1 - P0, with P0 = 2 n m z
    defect = vsub(c0, compose(A, c0))
    P0 = [padd(x, y) for x, y in zip(defect, c1)]
    _check(P0 == [{}, {}, {mon(n=1, m=1): Q(2)}, {}, {}])
    # resonant pair (2, 1/2): P0 recomputed from the components of the orbit
    comps = {}
    for lam in (Q(2), HALF):
        roots = [r for r in (1, 1, 2, HALF, 3) if r != lam]
        p = low(from_roots(roots))
        s = sum(c * lam ** i for i, c in enumerate(p))
        comps[lam] = apply_shift([c / s for c in p], its)
    tot = [dict() for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                c = A.T[i][j][k]
                if c:
                    tot[k] = padd(tot[k], pscale(pmul(comps[Q(2)][i], comps[HALF][j]), 2 * c))
    _check(tot == P0)


def check_no_resonance(rng):
    """Random genetic algebras with E = 1/2 + strictly triangular: only root 1.
    Then c0^2 = c0 + c1 and the orbit c0 + k c1 + ... satisfies s_{k+1}=s_k^2.
    Also c_1 = 0 at a point forces c_j = 0 for all j >= 1."""
    hits = 0
    for trial in range(12):
        n = rng.randint(2, 3)
        A = random_genetic(rng, n, [HALF])
        if trial % 2:                      # e itself idempotent
            A.d0 = [Q(0)] * n
        m = next(m for m in range(1, 9)
                 if is_zero(apply_shift(low(from_roots([1] * m)), A.iterates(m))))
        cs, _ = drift(A, m, [])
        c0, c1 = cs[0], (cs[1] if m > 1 else [dict() for _ in range(n)])
        _check(vsub(compose(A, c0), c0) == c1)
        for u in cart(range(-2, 3), repeat=n):
            ev = lambda f: sum((c * prod(Q(x) ** e for x, e in zip(u, mo))
                                for mo, c in f.items()), Q(0))
            if all(ev(f) == 0 for f in c1):
                hits += 1
                for c in cs[1:]:
                    _check(all(ev(f) == 0 for f in c))
                pt = [ev(f) for f in c0]
                _check(A.Phi(pt) == pt)
    _check(hits > 0)
    return hits


def prod(xs):
    r = Q(1)
    for x in xs:
        r *= x
    return r


def check_B5():
    A = B5()
    g = [Q(1), Q(-3), Q(7), Q(-1)]
    c1 = polymul(g, g)
    C = low(polymul(from_roots([1, 1, 1]), c1))
    its = A.iterates(9)
    _check(is_zero(apply_shift(C, its)) and independent(its[:9]))
    P = solve_mod(3, low(c1))
    c = [P, polymul(P, [Q(-1), Q(1)])]
    c.append(polymul(c[1], [Q(-1), Q(1)]))
    its = A.iterates(max(map(len, c)) - 1)
    s0, s1, s2 = (apply_shift(p, its) for p in c)
    _check(vsub(compose(A, s0), s0) == s1)  # no resonance
    zero = tuple([0] * 4)
    _check(s1[0] == {zero: Q(1)})  # c_1 never vanishes
    _check(max(pdeg(f) for y in its for f in y) == 3)
    # (c_2)^2 = 0
    sq = [dict() for _ in range(4)]
    for i in range(4):
        for j in range(4):
            for k in range(4):
                if A.T[i][j][k]:
                    sq[k] = padd(sq[k], pscale(pmul(s2[i], s2[j]), A.T[i][j][k]))
    _check(is_zero(sq))


# ---------- Section 3: degrees of iterates
def free_truncated(cl):
    """free commutative algebra on one generator modulo products of > cl factors"""
    by = {1: ["x"]}
    prodt = {}
    order = ["x"]
    deg = {"x": 1}
    for d in range(2, cl + 1):
        by[d] = []
        for a in order:
            for b in order:
                if deg[a] + deg[b] == d and order.index(a) <= order.index(b):
                    nm = "(" + a + b + ")"
                    by[d].append(nm)
                    prodt[(a, b)] = {nm: 1}
        for nm in by[d]:
            deg[nm] = d
        order += by[d]
    return order, prodt


def check_degrees(rng):
    for n in range(1, 6):
        A = H(n, 2)
        its = A.iterates(n + 1)
        _check(max(pdeg(f) for y in its for f in y) == 2 ** (n - 1))
        if n <= 4:
            check_min_poly(A, [0] * (n - 1) + [Q(2) ** (2 ** i) for i in range(n)])
    for n in range(1, 5):
        A = G(n)
        its = check_min_poly(A, [1] * 2 ** (n - 1))
        _check(max(pdeg(f) for y in its for f in y) == 2 ** (n - 1))
    for _ in range(10):
        n = rng.randint(1, 4)
        A = random_genetic(rng, n, [0, HALF, 1, 2])
        _check(max(pdeg(f) for y in A.iterates(5) for f in y) <= 2 ** (n - 1))
    # Phi(u) = u^2 on truncated free algebras: minimal polynomial T^m, d = 2^(m-1)
    for m in (2, 3):
        names, pr = free_truncated(2 ** (m - 1))
        A = Baric(names, {}, {}, pr)
        its = check_min_poly(A, [0] * m)
        _check(max(pdeg(f) for y in its for f in y) == 2 ** (m - 1))
    # a five-dimensional algebra with p = (T-1)^3 and d = 4 = 2^(3-1)
    names = ["x1", "x2", "x3", "x4"]
    A = Baric(names, {}, {t: {t: HALF} for t in names},
              {("x1", "x1"): {"x2": 1}, ("x1", "x2"): {"x3": 1},
               ("x1", "x3"): {"x4": 1}, ("x2", "x2"): {"x4": -2}})
    its = check_min_poly(A, [1, 1, 1])
    _check(max(pdeg(f) for y in its for f in y) == 4)


def check_right_nil_trace(rng):
    """derivative of u -> u^5 is 2L^4 + L^2 L_{u^2} + L L_{u^3} + L_{u^4}, L = L_u."""
    for _ in range(5):
        n = 3
        A = random_baric(rng, n)
        u = [Q(rng.randint(-2, 2)) for _ in range(n)]
        v = [Q(rng.randint(-2, 2)) for _ in range(n)]
        # dual numbers: (a, b) stands for a + b t with t^2 = 0
        a, b = u, v
        pw = [u]
        for _ in range(4):
            a, b = A.mul(u, a), [x + y for x, y in zip(A.mul(v, a), A.mul(u, b))]
            pw.append(a)
        L = A.Lam(u)
        L2 = mm(L, L)
        t = [2 * x for x in mv(mm(L2, L2), v)]
        for part in (mv(L2, A.mul(pw[1], v)), mv(L, A.mul(pw[2], v)), A.mul(pw[3], v)):
            t = [x + y for x, y in zip(t, part)]
        _check(t == b)


# ---------- negative controls: each of these must be rejected
def must_fail(fn, *a):
    try:
        fn(*a)
    except AssertionError:
        return
    raise AssertionError("a negative control was accepted")


def main():
    rng = random.Random(20261226)
    check_derivative_identity(rng)
    check_covector(rng)
    print("derivative identity and left eigenvector identity: ok")
    check_lyubich(A5(Q(3)), [0, 0, 0, 3], [0, 0, 0, 3], rng)
    check_lyubich(A5(HALF), [0, 0, 0, HALF], [0, 0, 0, HALF], rng)
    check_lyubich(B5(), [HALF] * 4, [HALF] * 4, rng)
    check_lyubich(B6prime(), [HALF] * 4, [HALF] * 5, rng)
    check_lyubich(H(4, 2), [0] * 3 + [1], [0] * 3 + [1], rng)
    check_lyubich(G(4), [HALF] * 3, [HALF] * 4, rng)
    print("constant characteristic polynomial on known examples: ok")
    print("rank 4 algebras with nilpotent part of types up to (3,3):", rank4_examples(rng), "nontrivial, ok")
    check_E6()
    check_B5()
    print("idempotent criterion on E6 and B5: ok;", check_no_resonance(rng), "idempotents from random algebras: ok")
    check_degrees(rng)
    check_right_nil_trace(rng)
    print("degree bounds and sharp families: ok")
    must_fail(check_lyubich, random_baric(rng, 3), [HALF, HALF], [HALF] * 3, rng)
    must_fail(check_lyubich, B5(), [HALF] * 3, [HALF] * 4, rng)
    must_fail(check_min_poly, G(3), [1, 1, 1])
    must_fail(check_min_poly, H(2, 2), [0, 2, 4, 5])
    print("negative controls rejected: ok")


main()
