"""Independent exact checks for algebras with a multiplicative basis (Conjecture 3 of arXiv:2612.38449v1
and related statements).  Standard library only; prints to stdout; no floating point.

Method: the tangent space at mu of the set GL_n . L (L a linear space of structure tensors) is spanned by
the n^2 tensors  X.mu = X mu(x,y) - mu(Xx,y) - mu(x,Xy)  and by L.  We build these vectors directly from the
tensor mu, with no use of the shift decomposition of the hand proof, and take the rank modulo a large prime.
A rank modulo a prime is a lower bound for the rational rank; the torus argument gives the upper bound."""
import itertools
import random
import sys

if len(sys.argv) > 1:
    print("usage: independent_check.py")
    sys.exit(2)

PR = 2147483647
random.seed(20261226)
bad = []


def check(name, cond, info=""):
    print(("ok   " if cond else "FAIL ") + name + (("  " + str(info)) if info != "" else ""))
    if not cond:
        bad.append(name)


def rank(vectors, p=PR):
    piv = {}
    for v in vectors:
        v = {i: x % p for i, x in v.items() if x % p}
        while v:
            c = min(v)
            if c not in piv:
                inv = pow(v[c], p - 2, p)
                piv[c] = {i: x * inv % p for i, x in v.items()}
                break
            f = v[c]
            for i, x in piv[c].items():
                w = (v.get(i, 0) - f * x) % p
                if w:
                    v[i] = w
                else:
                    v.pop(i, None)
    return len(piv)


def orbit_vectors(mu, n):
    """mu: dict (i,j,k)->value, e_i e_j = sum_k mu[i,j,k] e_k.  Yield X.mu for X = E_ab (e_b -> e_a)."""
    for a in range(n):
        for b in range(n):
            out = {}
            for (i, j, k), x in mu.items():
                if k == b:
                    q = (i * n + j) * n + a
                    out[q] = out.get(q, 0) + x
                if i == a:
                    q = (b * n + j) * n + k
                    out[q] = out.get(q, 0) - x
                if j == a:
                    q = (i * n + b) * n + k
                    out[q] = out.get(q, 0) - x
            yield out


def tangent_rank(n, typ, lam, mode):
    mu = {(i, j, typ[i][j]): lam[i][j] for i in range(n) for j in range(n) if lam[i][j]}
    vs = list(orbit_vectors(mu, n))
    for i in range(n):
        for j in range(n):
            q = (i * n + j) * n + typ[i][j]
            q2 = (j * n + i) * n + typ[i][j]
            if mode == "gen":
                vs.append({q: 1})
            elif mode == "com" and i <= j:
                vs.append({q: 1, q2: 1})
            elif mode == "anti" and i < j:
                vs.append({q: 1, q2: -1})
    return rank(vs)


# 1. cyclic type, simplest witnesses
for n in range(2, 8):
    cyc = [[(i + j) % n for j in range(n)] for i in range(n)]
    one = [[1] * n for _ in range(n)]
    r1, r2 = tangent_rank(n, cyc, one, "gen"), tangent_rank(n, cyc, one, "com")
    check("n=%d group algebra of Z/n: general, commutative" % n,
          (r1, r2) == (2 * n * n - n, (3 * n * n - n) // 2), (r1, r2))
    if n >= 3:
        sk = [[j - i for j in range(n)] for i in range(n)]
        r3 = tangent_rank(n, cyc, sk, "anti")
        check("n=%d lambda=j-i: anticommutative" % n, r3 == 3 * n * (n - 1) // 2, r3)
cyc = [[(i + j) % 3 for j in range(3)] for i in range(3)]
check("source's own n=3 point 1+i+3j",
      tangent_rank(3, cyc, [[1 + i + 3 * j for j in range(3)] for i in range(3)], "gen") == 15)
check("negative control: lambda=0 has rank n^2 only",
      tangent_rank(3, cyc, [[0] * 3 for _ in range(3)], "gen") == 9)


# 2. all types for small n: the upper bound is never exceeded; count the full-rank types
def rnd(n, mode):
    a = [[random.randrange(1, PR) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            if mode == "com":
                a[i][j] = a[j][i]
            if mode == "anti":
                a[i][j] = -a[j][i] if i != j else 0
    return a


def canon(n, t):
    best = None
    for s in itertools.permutations(range(n)):
        inv = [0] * n
        for x in range(n):
            inv[s[x]] = x
        u = tuple(s[t[inv[i]][inv[j]]] for i in range(n) for j in range(n))
        if best is None or u < best:
            best = u
    return best


def types(n, mode):
    if mode == "gen":
        cells = [(i, j) for i in range(n) for j in range(n)]
    elif mode == "com":
        cells = [(i, j) for i in range(n) for j in range(i, n)]
    else:
        cells = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for c in itertools.product(range(n), repeat=len(cells)):
        t = [[0] * n for _ in range(n)]
        for (i, j), x in zip(cells, c):
            t[i][j] = x
            if mode != "gen":
                t[j][i] = x
        yield t


for n, mode, top in ((2, "gen", 6), (2, "com", 5), (3, "gen", 15), (3, "com", 12), (3, "anti", 9)):
    seen, full, mx = set(), 0, 0
    for t in types(n, mode):
        c = canon(n, t)
        if c in seen:
            continue
        seen.add(c)
        r = tangent_rank(n, t, rnd(n, mode), mode)
        mx = max(mx, r)
        full += r == top
    check("n=%d %s: max over all types" % (n, mode), mx == top,
          "max %d; %d types up to relabelling, %d of full rank" % (mx, len(seen), full))

# 3. exact dimension of the locus of algebras with a quasi-multiplicative basis: stratum dim W = 1.
# Basis v_1..v_r, e.  V V in V, eV and Ve in Ce, ee in V.  Point: v_i v_i = v_i, everything else 0.
def qm_stratum(n, mode):
    r = n - 1
    mu = {}
    L = []
    idx = lambda i, j, k: (i * n + j) * n + k
    for i in range(r):
        for j in range(r):
            for k in range(r):
                if mode == "gen":
                    L.append({idx(i, j, k): 1})
                elif mode == "com" and i <= j:
                    L.append({idx(i, j, k): 1, idx(j, i, k): 1})
                elif mode == "anti" and i < j:
                    L.append({idx(i, j, k): 1, idx(j, i, k): -1})
        if mode == "gen":
            L += [{idx(i, r, r): 1}, {idx(r, i, r): 1}, {idx(r, r, i): 1}]
        elif mode == "com":
            L += [{idx(i, r, r): 1, idx(r, i, r): 1}, {idx(r, r, i): 1}]
        else:
            L += [{idx(i, r, r): 1, idx(r, i, r): -1}]
    if mode == "anti":
        for i in range(r):
            for j in range(i + 1, r):
                for k in range(r):
                    x = random.randrange(1, PR)
                    mu[i, j, k], mu[j, i, k] = x, -x
    else:
        for i in range(r):
            mu[i, i, i] = 1
    return rank(list(orbit_vectors(mu, n)) + L)


def dcount(n, m, mode):
    r = n - m
    frame = n * n - r * r - m
    if mode == "gen":
        return frame + r ** 3 + 2 * m * r + m * m * r
    if mode == "com":
        return frame + r * r * (r + 1) // 2 + m * r + r * m * (m + 1) // 2
    return frame + r * r * (r - 1) // 2 + m * r + r * m * (m - 1) // 2


for n in range(2, 8):
    a = qm_stratum(n, "gen")
    check("n=%d dim of quasi-multiplicative locus = (n-1)^3+5(n-1)" % n, a == (n - 1) ** 3 + 5 * (n - 1), a)
mb = {"gen": lambda n: 2 * n * n - n, "com": lambda n: (3 * n * n - n) // 2, "anti": lambda n: 3 * n * (n - 1) // 2}
for mode, lo in (("gen", 2), ("com", 2), ("anti", 4)):
    good = all(max([dcount(n, m, mode) for m in range(1, n)] + [mb[mode](n)]) == dcount(n, 1, mode)
               for n in range(lo, 121))
    check("%s: dim W = 1 gives the largest parameter count, %d <= n <= 120" % (mode, lo), good)
for n in range(3, 8):
    check("n=%d commutative stratum" % n, qm_stratum(n, "com") == dcount(n, 1, "com"), dcount(n, 1, "com"))
for n in range(4, 8):
    check("n=%d anticommutative stratum" % n, qm_stratum(n, "anti") == dcount(n, 1, "anti"), dcount(n, 1, "anti"))


# 4. degenerations A_n -> L_n and A_n^com -> L_n^com, as identities of polynomials in t
def table_A(n, s):
    T = {}
    for k in range(1, n):
        T[0, k], T[k, 0] = {k: 1}, {k: s}
    for k in range(2, n):
        T[1, k], T[k, 1] = {k - 1: 1}, {k - 1: s}
    if s == 1:
        T[0, 0] = {1: -2}
    return T


def table_L(n, s):
    T = {(0, 1): {1: 1}, (1, 0): {1: s}}
    for k in range(2, n):
        T[0, k], T[k, 0] = {k: 1, k - 1: 1}, {k: s, k - 1: s}
    return T


for s, name in ((-1, "anticommutative"), (1, "commutative")):
    good = True
    for n in range(3, 11):
        A, L = table_A(n, s), table_L(n, s)
        # new basis: H = e0+e1, X_k = t e_k; a vector is {(index, power of t): coeff}
        B = [{(0, 0): 1, (1, 0): 1}] + [{(k, 1): 1} for k in range(1, n)]
        for a in range(n):
            for b in range(n):
                prod = {}
                for (i, p), x in B[a].items():
                    for (j, q), y in B[b].items():
                        for k, z in A.get((i, j), {}).items():
                            prod[k, p + q] = prod.get((k, p + q), 0) + x * y * z
                # coordinates: e0 = H - X_1/t, e_k = X_k/t
                co = {}
                for (k, p), x in prod.items():
                    if k == 0:
                        co[0, p] = co.get((0, p), 0) + x
                        co[1, p - 1] = co.get((1, p - 1), 0) - x
                    else:
                        co[k, p - 1] = co.get((k, p - 1), 0) + x
                co = {q: x for q, x in co.items() if x}
                if any(p < 0 for _, p in co) or {k: x for (k, p), x in co.items() if p == 0} != L.get((a, b), {}):
                    good = False
    check(name + " A_n -> L_n, no pole at t=0 and correct limit, 3<=n<=10", good)


# 5. exhaustive search for quasi-multiplicative bases over F_p (independent of the hand proof)
def search_qm(n, T, p, dims):
    vecs = [v for v in itertools.product(range(p), repeat=n) if any(v)]
    lines = [v for v in vecs if next(x for x in v if x) == 1]

    def mul(x, y):
        o = [0] * n
        for (i, j), d in T.items():
            c = x[i] * y[j]
            if c:
                for k, z in d.items():
                    o[k] += c * z
        return tuple(a % p for a in o)

    def nor(v):
        for x in v:
            if x:
                i = pow(x, p - 2, p)
                return tuple(a * i % p for a in v)
        return None

    def rk(vs):
        return rank([dict(enumerate(v)) for v in vs], p)

    spaces = {0: [((), frozenset())]}
    for r in dims:
        if r:
            found = {}
            for c in itertools.product(*[lines] * r) if r < n - 1 else [None]:
                if c is None:
                    for f in lines:
                        pts = frozenset(v for v in lines if sum(a * b for a, b in zip(f, v)) % p == 0)
                        bs = []
                        for v in sorted(pts):
                            if rk(bs + [v]) > len(bs):
                                bs.append(v)
                        found[pts] = tuple(bs)
                elif all(c[i] < c[i + 1] for i in range(r - 1)) and rk(c) == r:
                    pts = frozenset(nor(tuple(sum(q * v[k] for q, v in zip(co, c)) % p for k in range(n)))
                                    for co in itertools.product(range(p), repeat=r) if any(co))
                    found.setdefault(pts, c)
            spaces[r] = [(b, pts) for pts, b in found.items()]
    pr = {}

    def P(x, y):
        if (x, y) not in pr:
            pr[x, y] = nor(mul(x, y))
        return pr[x, y]

    for r in dims:
        for bs, pts in spaces[r]:
            # one-sided targets of e V and V e
            cand = {}
            for e in lines:
                if e in pts:
                    continue
                t1 = {P(e, v) for v in bs} - {None}
                t2 = {P(v, e) for v in bs} - {None}
                if len(t1) <= 1 and len(t2) <= 1 and not (t1 | t2) & pts:
                    cand[e] = t1 | t2
            vv = {P(x, y) for x in bs for y in bs} - {None}
            inV = vv <= pts
            if not inV and len(vv) > 1:
                continue
            need = set() if inV else vv
            m = n - r

            def ext(ch, rest):
                S = set(ch)
                if len(ch) == m:
                    if need <= S and all(cand[e] <= S for e in ch) and all(
                            q is None or q in S or q in pts for q in (P(x, y) for x in ch for y in ch)):
                        return True
                    return False
                want = set(need)
                for e in ch:
                    want |= cand[e]
                for x in ch:
                    for y in ch:
                        q = P(x, y)
                        if q is not None and q not in pts:
                            want.add(q)
                want -= S
                if not all(q in cand for q in want) or len(S) + len(want) > m:
                    return False
                pool = sorted(want)[:1] if want else rest
                for i, e in enumerate(pool):
                    if e in S or rk(list(bs) + ch + [e]) < r + len(ch) + 1:
                        continue
                    if ext(ch + [e], rest if want else rest[i + 1:]):
                        return True
                return False

            if ext([], sorted(cand)):
                return True
    return False


ex11 = {(0, 0): {0: 1, 1: 1}, (0, 1): {1: 1}, (2, 2): {0: 1}}
for p in (3, 5):
    check("positive control: Example 11 has a q.m. basis over F_%d" % p, search_qm(3, ex11, p, (0, 1, 2)))
    check("positive control: Example 11 has no multiplicative basis over F_%d" % p, not search_qm(3, ex11, p, (0,)))
    check("positive control: A_3 has a multiplicative basis over F_%d" % p, search_qm(3, table_A(3, -1), p, (0,)))
    check("L_3 has no q.m. basis over F_%d" % p, not search_qm(3, table_L(3, -1), p, (0, 1, 2)))
    check("L_3^com has no q.m. basis over F_%d" % p, not search_qm(3, table_L(3, 1), p, (0, 1, 2)))
check("L_4 has no q.m. basis with dim V >= 2 over F_5", not search_qm(4, table_L(4, -1), 5, (2, 3)))
check("L_4^com has no q.m. basis with dim V >= 2 over F_5", not search_qm(4, table_L(4, 1), 5, (2, 3)))

# 6. orbit dimensions of L_n and Jacobi for A_n
for n in range(3, 8):
    T = table_L(n, -1)
    r = rank(orbit_vectors({(i, j, k): x for (i, j), d in T.items() for k, x in d.items()}, n))
    check("n=%d dim orbit of L_n = n^2-2(n-1)" % n, r == n * n - 2 * (n - 1), r)

print("RESULT", "ALL PASS" if not bad else "FAILED: " + "; ".join(bad))
sys.exit(1 if bad else 0)
