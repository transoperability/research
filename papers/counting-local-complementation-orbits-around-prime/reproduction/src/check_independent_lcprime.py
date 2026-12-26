# Independent checker (standard library only: itertools, sys).
# Objects are rebuilt from their definitions; no code is shared with the other verifiers.
#  A. unlabeled connected distance-hereditary graphs: LC orbits versus coloured trees
#  B. labelled orbits = (tree, parity vector); minimum edge number by tree DP versus full orbit
#  C. one-junction star trees versus the published closed forms (three-case minima)
#  D. counting law for split trees whose prime bags are leaves of the tree:
#        N = prod_{occupied v} prod k_i * prod_{junction v} (prod k_i + prod q_i)
#     (k,q) = (3,3),(2,1),(1,1),(1,0) for marker group order 1,2,3,6; checked by full orbits
#  E. parity bit of a junction without prime neighbours is constant on orbits
# usage: python3 -I -B check_independent_lcprime.py [--mutate 1..6]
import itertools
import sys

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
BAD = []


def check(name, ok, info=""):
    print(("ok   " if ok else "FAIL ") + name + ("  " + str(info) if info != "" else ""), flush=True)
    if not ok:
        BAD.append(name)


# ---------- graphs as tuples of bit masks ----------
def lc(g, v):
    nb = g[v]
    return tuple(a ^ (nb & ~(1 << u)) if nb >> u & 1 else a for u, a in enumerate(g))


def orbit(g, verts):
    seen = {g}
    todo = [g]
    for h in todo:
        for v in verts:
            k = lc(h, v)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return seen


def nedges(g):
    return sum(bin(a).count("1") for a in g) // 2


def from_edges(n, es):
    a = [0] * n
    for u, v in es:
        a[u] |= 1 << v
        a[v] |= 1 << u
    return tuple(a)


def certificate(g):
    """canonical form: smallest code over the leaves of individualisation-refinement"""
    n = len(g)
    best = []

    def refine(c):
        while True:
            sig = [(c[v], tuple(sorted(c[u] for u in range(n) if g[v] >> u & 1))) for v in range(n)]
            order = {s: i for i, s in enumerate(sorted(set(sig)))}
            d = [order[s] for s in sig]
            if len(order) == len(set(c)):
                return d
            c = d

    def go(c):
        c = refine(c)
        cells = {}
        for v in range(n):
            cells.setdefault(c[v], []).append(v)
        big = [k for k in sorted(cells) if len(cells[k]) > 1]
        if not big:
            code = tuple(sorted((max(c[u], c[v]), min(c[u], c[v])) for u in range(n) for v in range(u) if g[u] >> v & 1))
            if not best or code < best[0]:
                best[:] = [code]
            return
        for v in cells[big[0]]:
            d = [2 * x + 1 for x in c]
            d[v] -= 1
            go(d)

    go([0] * n)
    return best[0]


# ---------- split trees ----------
# node = (reals, nbrs); configuration of a degenerate node: 'c' or its star centre,
# elements are ('v', x) for a graph vertex and ('m', w) for the marker toward node w.
def elements(T, u):
    return [("v", x) for x in T[u][0]] + [("m", w) for w in T[u][1]]


def adjacent(q, a, b):
    if q == "c":
        return True
    if q[0] == "P":
        return frozenset((a, b)) in q[1]
    return a == q or b == q


def build(T, conf, n):
    def reach(w, u):  # graph vertices behind the marker of w's neighbour u, seen from u
        r = []
        for e in elements(T, w):
            if e != ("m", u) and adjacent(conf[w], e, ("m", u)):
                r += [e[1]] if e[0] == "v" else reach(e[1], w)
        return r
    a = [0] * n
    for u in range(len(T)):
        el = elements(T, u)
        rs = [[e[1]] if e[0] == "v" else reach(e[1], u) for e in el]
        for i, j in itertools.combinations(range(len(el)), 2):
            if adjacent(conf[u], el[i], el[j]):
                for x in rs[i]:
                    for y in rs[j]:
                        a[x] |= 1 << y
                        a[y] |= 1 << x
    return tuple(a)


def role(q, w):
    if q == "c":
        return "c"
    return "sc" if q == ("m", w) else "ss"


FORBID = {("c", "c"), ("sc", "ss"), ("ss", "sc")}
if MUT == 1:
    FORBID = {("c", "c"), ("sc", "sc"), ("ss", "sc"), ("sc", "ss")}


def bit(rt, rb):  # rt: neighbour toward b, rb: b toward neighbour
    return int(rt == "ss" or (rb == "sc" and rt == "c" and MUT != 2))


def configs(T, primes):
    """all compatible configurations; primes: node -> list of admissible prime quotients"""
    ch = [primes[u] if u in primes else ["c"] + elements(T, u) for u in range(len(T))]

    def go(u, conf):
        if u == len(T):
            yield list(conf)
            return
        for q in ch[u]:
            ok = True
            if u not in primes:
                for w in T[u][1]:
                    if w < u and w not in primes and (role(q, w), role(conf[w], u)) in FORBID:
                        ok = False
                        break
            if ok:
                conf.append(q)
                yield from go(u + 1, conf)
                conf.pop()
    yield from go(0, [])


def parity(T, conf, b):
    return sum(bit(role(conf[t], b), role(conf[b], t)) for t in T[b][1]) % 2


# ---------- coloured trees ----------
def rooted(s, memo={}):
    """canonical rooted subtrees (one edge upward) carrying s graph vertices"""
    if s not in memo:
        out = []
        for ell in range(s + 1):
            for kids in forests(s - ell, s - 1):
                if ell + len(kids) + 1 >= 3:
                    out += [((ell, nu), kids) for nu in ((0, 1) if ell == 0 else (0,))]
        memo[s] = out
    return memo[s]


def forests(s, largest):
    if s == 0:
        yield ()
        return
    for t in range(min(s, largest), 1, -1):
        for k in range(1, s // t + 1):
            for grp in itertools.combinations_with_replacement(sorted(rooted(t)), k):
                for rest in forests(s - k * t, t - 1):
                    yield tuple(sorted(grp + rest))


def canon_tree(cols, adj):
    def enc(u, p):
        return (cols[u], tuple(sorted(enc(w, u) for w in adj[u] if w != p)))
    return min(enc(r, -1) for r in range(len(cols)))


def coloured_trees(n):
    seen = {}
    for ell in range(n + 1):
        for kids in forests(n - ell, n - 1):
            if ell + len(kids) < 3:
                continue
            for nu in ((0, 1) if ell == 0 else (0,)):
                cols, adj = [], []

                def unpack(t):
                    i = len(cols)
                    cols.append(t[0])
                    adj.append([])
                    for c in t[1]:
                        j = unpack(c)
                        adj[i].append(j)
                        adj[j].append(i)
                    return i
                unpack(((ell, nu), kids))
                seen.setdefault(canon_tree(cols, adj), (cols, adj))
    return list(seen.values())


def label(cols, adj):
    T, x = [], 0
    for (ell, _), nb in zip(cols, adj):
        T.append((tuple(range(x, x + ell)), tuple(nb)))
        x += ell
    return T


# ---------- minimum edges by dynamic programming ----------
def min_edges(cols, adj, root=0):
    def comb(items, nb, u, pairwise):
        """items: per child, the role of u toward it; returns {(parity, r_total): edges}"""
        tab = {(0, 0): 0}
        for w, ru in items:
            new = {}
            for (rw, pw, r), e in sub(w, u).items():
                if (ru, rw) in FORBID:
                    continue
                if cols[w][0] == 0 and (pw + bit(ru, rw)) % 2 != cols[w][1]:
                    continue
                b = bit(rw, ru)
                for (p, s), f in tab.items():
                    key = ((p + b) % 2, s + r)
                    val = e + f + (s * r if pairwise else 0)
                    if val < new.get(key, 10 ** 9):
                        new[key] = val
            tab = new
        return tab

    memo = {}

    def sub(u, p):
        if (u, p) in memo:
            return memo[u, p]
        ell = cols[u][0]
        kids = [w for w in adj[u] if w != p]
        out = {}

        def put(role_up, par, r, e):
            if e < out.get((role_up, par, r), 10 ** 9):
                out[role_up, par, r] = e
        for (par, s), e in comb([(w, "c") for w in kids], adj, u, True).items():
            put("c", par, ell + s, e + ell * (ell - 1) // 2 + (ell * s if MUT != 3 else 0))
        if p >= 0:
            for (par, s), e in comb([(w, "ss") for w in kids], adj, u, False).items():
                put("sc", par, ell + s, e)
        if ell:
            for (par, s), e in comb([(w, "ss") for w in kids], adj, u, False).items():
                put("ss", par, 1, e + ell - 1 + s)
        for k in kids:
            others = comb([(w, "ss") for w in kids if w != k], adj, u, False)
            for (pk, rk), ek in comb([(k, "sc")], adj, u, False).items():
                for (par, s), e in others.items():
                    put("ss", (par + pk) % 2, rk, e + ek + rk * (ell + s))
        memo[u, p] = out
        return out
    return min(e for (_, par, _), e in sub(root, -1).items() if cols[root][0] or par == cols[root][1])


# ---------- marker group of a prime graph ----------
S3 = list(itertools.permutations((1, 2, 3)))  # linear maps of F_2^2 with X=1, Z=2, Y=3


def marker_group(g):
    """maps at the last vertex that extend to a local symmetry of the isotropic space of g"""
    n = len(g)
    gens = [tuple((1 if u == v else 0) | (g[v] >> u & 1) << 1 for u in range(n)) for v in range(n)]
    space = {(0,) * n}
    for w in gens:
        space |= {tuple(a ^ b for a, b in zip(w, s)) for s in space}
    pre = [{s[:k] for s in space} for k in range(n + 1)]
    found = set()

    def go(k, imgs, last):
        if any(i not in pre[k] for i in imgs):
            return
        if k == n:
            found.add(last)
            return
        for h in S3:
            go(k + 1, [i + ((h[w[k] - 1] if w[k] else 0),) for i, w in zip(imgs, gens)], h)
    go(0, [()] * n, None)
    return found


def f2rank(rows):
    rows, r = [x for x in rows if x], 0
    while rows:
        p = rows.pop()
        r += 1
        rows = [y for y in ((x ^ p) if x & (p & -p) else x for x in rows) if y]
    return r


def is_prime(g):
    n = len(g)
    return all(f2rank([g[v] & ~m for v in range(n) if m >> v & 1]) >= 2
               for m in range(1, 1 << n) if 2 <= bin(m).count("1") <= n - 2)


def quotients(g, reals, w):
    """LC orbit of g as prime quotient graphs; last vertex is the marker toward node w"""
    names = [("v", x) for x in reals] + [("m", w)]
    out = []
    for h in orbit(g, range(len(g))):
        out.append(("P", frozenset(frozenset((names[i], names[j])) for i in range(len(g)) for j in range(i) if h[i] >> j & 1)))
    return out


KQ = {1: (3, 3), 2: (2, 1), 3: (1, 1), 6: (1, 0)}
if MUT == 4:
    KQ[2] = (2, 2)  # would give 2k orbits
if MUT == 5:
    KQ[6] = (1, 1)

C5 = from_edges(5, [(i, (i + 1) % 5) for i in range(5)])
W5 = from_edges(6, [(i, (i + 1) % 5) for i in range(5)] + [(i, 5) for i in range(5)])
P7 = (50, 69, 34, 48, 73, 13, 18)
Q3 = from_edges(8, [(i, 4 + j) for i in range(4) for j in range(4) if i != j])


def prime_case(name, skeleton, prim):
    """skeleton: list of (number of graph vertices, neighbours); prim: node -> graph"""
    T, x = [], 0
    for ell, nb in skeleton:
        T.append((tuple(range(x, x + ell)), tuple(nb)))
        x += ell
    primes = {u: quotients(g, T[u][0], T[u][1][0]) for u, g in prim.items()}
    pred = 1
    for u, (re, nb) in enumerate(T):
        if u in prim:
            continue
        k = q = 1
        for w in nb:
            if w in prim:
                a, b = KQ[len(marker_group(prim[w]))]
                k, q = k * a, q * b
        pred *= k if re else k + q
    allg = {}
    iso = [b for b in range(len(T)) if not T[b][0] and not any(w in prim for w in T[b][1])]
    cnt = 0
    for conf in configs(T, primes):
        allg[build(T, conf, x)] = tuple(parity(T, conf, b) for b in iso)
        cnt += 1
    distinct = len(allg) == cnt
    sizes, constant, closed = [], True, True
    left = dict(allg)
    while left:
        o = orbit(next(iter(left)), range(x))
        closed = closed and all(h in left for h in o)
        constant = constant and len({allg[h] for h in o if h in allg}) == 1
        sizes.append(len(o))
        for h in o:
            left.pop(h, None)
    check("D " + name, distinct and closed and len(sizes) == pred,
          "n=%d graphs=%d orbits=%d law=%d sizes=%d..%d" % (x, cnt, len(sizes), pred, min(sizes), max(sizes)))
    if iso:
        check("E " + name + ": parity bits constant on orbits", constant)


def main():
    # A
    want = {3: (2, 1), 4: (6, 2), 5: (18, 3), 6: (73, 8), 7: (308, 15)}
    layer = [(2, 1)]
    for n in range(3, 8):
        nxt = {}
        for g in layer:
            for u in range(n - 1):
                for nb in (1 << u, g[u], g[u] | 1 << u):
                    h = tuple(a | (nb >> i & 1) << (n - 1) for i, a in enumerate(g)) + (nb,)
                    nxt.setdefault(certificate(h), h)
        idx = {c: i for i, c in enumerate(nxt)}
        up = list(range(len(idx)))

        def find(i):
            while up[i] != i:
                i = up[i]
            return i
        mins = {}
        for c, g in nxt.items():
            for v in range(n):
                up[find(idx[c])] = find(idx[certificate(lc(g, v))])
        for c, g in nxt.items():
            r = find(idx[c])
            mins[r] = min(mins.get(r, 99), nedges(g))
        ct = coloured_trees(n)
        dp = sorted(min_edges(c, a) for c, a in ct)
        check("A n=%d graphs, orbits, coloured trees, minima" % n,
              (len(nxt), len(mins)) == want[n] and len(ct) == len(mins) and dp == sorted(mins.values()),
              (len(nxt), len(mins), len(ct)))
        layer = list(nxt.values())
    check("A coloured trees n=8..10", [len(coloured_trees(n)) for n in (8, 9, 10)] == [42, 104, 304])
    # B
    for n in range(3, 9):
        ok, orbs = True, 0
        for cols, adj in coloured_trees(n):
            T = label(cols, adj)
            js = [u for u in range(len(T)) if not T[u][0]]
            tgt = tuple(cols[b][1] for b in js)
            cls = {build(T, c, n) for c in configs(T, {}) if tuple(parity(T, c, b) for b in js) == tgt}
            if not cls:
                ok = False
                continue
            o = orbit(next(iter(cls)), range(n))
            m = min(nedges(g) for g in o)
            ok = ok and o == cls and all(min_edges(cols, adj, r) == m for r in range(len(T)))
            ok = ok and (m == n - 1) == (not js)
            orbs += 1
        check("B n=%d labelled orbit = (tree, parities); DP minimum exact for every root" % n, ok, orbs)
    # C
    ok = True
    for d in (3, 4, 5, 6):
        for sz in itertools.combinations_with_replacement(range(2, 6), d):
            z, base = sz[0], sum(sz) - d
            clique = base + d * (d - 1) // 2
            star = base - (z - 1) + z * (d - 1)
            facing = star + z * (z - 1) // 2
            for nu in (0, 1):
                f = min(clique, facing) if nu == d % 2 else star
                if MUT == 6:
                    f = clique if nu == d % 2 else star
                cols = [(0, nu)] + [(s, 0) for s in sz]
                adj = [list(range(1, d + 1))] + [[0]] * d
                ok = ok and min_edges(cols, adj) == f
    check("C one-junction minima equal the published three-case formulas", ok)
    # D, E
    orders = [len(marker_group(g)) for g in (C5, W5, P7, Q3)]
    check("D prime graphs, marker group orders", all(map(is_prime, (C5, W5, P7, Q3))) and orders == [1, 3, 2, 6], orders)
    J = (0, (1, 2, 3))
    L = (2, (0,))
    for name, g in (("C5", C5), ("W5", W5), ("P7", P7), ("Q3", Q3)):
        prime_case(name + "-b-(L,L)", [J, (len(g) - 1, (0,)), L, L], {1: g})
        prime_case(name + "-occupied(2)", [(2, (1,)), (len(g) - 1, (0,))], {1: g})
    prime_case("C5-b-(L,L,L)", [(0, (1, 2, 3, 4)), (4, (0,)), L, L, L], {1: C5})
    prime_case("C5-occ-b-(L,L)", [J, (1, (0, 4)), L, L, (4, (1,))], {4: C5})
    prime_case("C5-occ-C5", [(1, (1, 2)), (4, (0,)), (4, (0,))], {1: C5, 2: C5})
    prime_case("(C5,L)-b-b'-(L,L)", [(0, (1, 2, 3)), (0, (0, 4, 5)), (4, (0,)), L, (2, (1,)), (2, (1,))], {2: C5})
    prime_case("(C5,C5)-b-L", [J, (4, (0,)), (4, (0,)), L], {1: C5, 2: C5})
    prime_case("(C5,W5)-b-L", [J, (4, (0,)), (5, (0,)), L], {1: C5, 2: W5})
    prime_case("(C5,P7)-b-L", [J, (4, (0,)), (6, (0,)), L], {1: C5, 2: P7})
    prime_case("(W5,Q3)-b-L", [J, (5, (0,)), (7, (0,)), L], {1: W5, 2: Q3})
    print("RESULT", "PASS" if not BAD else "FAIL %d" % len(BAD))
    sys.exit(1 if BAD else 0)


main()
