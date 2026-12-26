"""Independent exact check: eternal vertex cover of small Halin graphs.

Game (Babu-Ghosal-Simoes, arXiv:2612.38653v1, p.2): each round the attacker
picks an edge uv; every guard stays or moves to a neighbour, at least one guard
crosses uv, and the new guard positions must form a vertex cover.
Model S: at most one guard per vertex.  Model M: several guards may share a
vertex (footnote 1 of the same paper).  evc is computed as the least k for
which the greatest family of size-k configurations closed under every edge
attack is nonempty (full game, no strategy restriction).

Run with no arguments.  Optional: --mutate N (N = 1..6) must exit with rc=1.
Imports: fractions, itertools, sys only.
"""
import sys
from fractions import Fraction
from itertools import combinations, combinations_with_replacement

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: check_independent_halin_evc.py [--mutate N]")
    sys.exit(2)

FAILS = []


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAILS.append(name)


class Graph:
    def __init__(self, n, edges):
        es = set()
        for a, b in edges:
            if a == b:
                raise ValueError("loop")
            es.add((min(a, b), max(a, b)))
        self.n = n
        self.edges = sorted(es)
        self.adj = [0] * n
        for a, b in self.edges:
            self.adj[a] |= 1 << b
            self.adj[b] |= 1 << a
        if MUT == 5:
            self.reach = list(self.adj)          # mutation: guards may not stay
        else:
            self.reach = [self.adj[v] | (1 << v) for v in range(n)]

    def is_vc(self, mask):
        for a, b in self.edges:
            if not ((mask >> a) & 1) and not ((mask >> b) & 1):
                return False
        return True


def min_vc(g):
    for k in range(g.n + 1):
        found = []
        for comb in combinations(range(g.n), k):
            m = 0
            for v in comb:
                m |= 1 << v
            if g.is_vc(m):
                found.append(m)
        if found:
            return k, found
    return None


def configurations(g, k, multi):
    out = []
    gen = combinations_with_replacement(range(g.n), k) if multi else combinations(range(g.n), k)
    for comb in gen:
        m = 0
        for v in comb:
            m |= 1 << v
        if g.is_vc(m):
            c = [0] * g.n
            for v in comb:
                c[v] += 1
            out.append(tuple(c))
    return out


def can_move(g, a, b):
    """One synchronous step: is there an assignment of the guards of a onto b?"""
    src = [v for v in range(g.n) for _ in range(a[v])]
    dst = [v for v in range(g.n) for _ in range(b[v])]
    if len(src) != len(dst):
        return False
    owner = [-1] * len(dst)

    def augment(i, seen):
        r = g.reach[src[i]]
        for j in range(len(dst)):
            if not seen[j] and (r >> dst[j]) & 1:
                seen[j] = True
                if owner[j] < 0 or augment(owner[j], seen):
                    owner[j] = i
                    return True
        return False

    for i in range(len(src)):
        if not augment(i, [False] * len(dst)):
            return False
    return True


def answers(g, c, d, u, v):
    for x, y in ((u, v), (v, u)):
        if c[x] >= 1 and d[y] >= 1:
            a = list(c)
            b = list(d)
            a[x] -= 1
            b[y] -= 1
            if can_move(g, a, b):
                return True
    return False


def survivors(g, k, multi):
    U = configurations(g, k, multi)
    n = g.n
    sums = []
    for c in U:
        sums.append(tuple(sum(c[z] for z in range(n) if (g.reach[w] >> z) & 1) for w in range(n)))
    cand = []
    for i in range(len(U)):
        row = []
        for j in range(len(U)):
            ok = True
            for w in range(n):
                if U[j][w] > sums[i][w] or U[i][w] > sums[j][w]:
                    ok = False
                    break
            if ok:
                row.append(j)
        cand.append(row)
    alive = [True] * len(U)
    changed = True
    while changed:
        changed = False
        for i in range(len(U)):
            if not alive[i]:
                continue
            for (u, v) in g.edges:
                hit = False
                for j in cand[i]:
                    if alive[j] and answers(g, U[i], U[j], u, v):
                        hit = True
                        break
                if not hit:
                    alive[i] = False
                    changed = True
                    break
    return sum(alive)


def evc(g, multi, start):
    k = start
    while survivors(g, k, multi) == 0:
        k += 1
    return k


# ---------- plane trees and Halin graphs ----------
def ordered_forests(total, memo):
    if total in memo:
        return memo[total]
    res = [()] if total == 0 else []
    for s in range(1, total + 1):
        for t in ordered_trees(s, memo):
            for rest in ordered_forests(total - s, memo):
                res.append((t,) + rest)
    memo[total] = res
    return res


def ordered_trees(size, memo):
    key = ("t", size)
    if key in memo:
        return memo[key]
    if size == 1:
        res = [()]
    else:
        res = [f for f in ordered_forests(size - 1, memo) if len(f) >= 2]
    memo[key] = res
    return res


def rotation(root_children):
    rot = [[]]
    stack = [(0, root_children)]
    while stack:
        v, ch = stack.pop()
        for c in ch:
            rot.append([])
            w = len(rot) - 1
            rot[v].append(w)
            rot[w].append(v)
        # children processed after all are attached, order kept
        kids = rot[v][-len(ch):] if ch else []
        for w, c in zip(kids, ch):
            stack.append((w, c))
    return rot


def walk(rot, r, f, mirror):
    out = []
    stack = []
    nb = rot[r][::-1] if mirror else rot[r]
    i = nb.index(f)
    out.append("[")
    seq = nb[i:] + nb[:i]
    stack.append(("close", "]"))
    for w in reversed(seq):
        stack.append(("visit", (w, r)))
    while stack:
        kind, x = stack.pop()
        if kind == "close":
            out.append(x)
            continue
        w, p = x
        nbw = rot[w][::-1] if mirror else rot[w]
        j = nbw.index(p)
        seqw = nbw[j + 1:] + nbw[:j]
        out.append("(")
        stack.append(("close", ")"))
        for z in reversed(seqw):
            stack.append(("visit", (z, w)))
    return "".join(out)


def canonical(rot):
    best = None
    for r in range(len(rot)):
        if len(rot[r]) >= 3:
            for f in rot[r]:
                for mirror in (False, True):
                    s = walk(rot, r, f, mirror)
                    if best is None or s < best:
                        best = s
    return best


def halin_graph(rot):
    n = len(rot)
    tree = [(v, w) for v in range(n) for w in rot[v] if v < w]
    leaves = []
    stack = [(0, None)]
    while stack:
        v, p = stack.pop()
        if len(rot[v]) == 1:
            leaves.append(v)
            continue
        nb = rot[v]
        if p is None:
            seq = nb
        else:
            j = nb.index(p)
            seq = nb[j + 1:] + nb[:j]
        for w in reversed(seq):
            stack.append((w, v))
    cyc = [(leaves[i], leaves[(i + 1) % len(leaves)]) for i in range(len(leaves))]
    t = sum(1 for v in range(n) if len(rot[v]) > 1)
    return n, tree + cyc, t, len(leaves), max(len(x) for x in rot)


def all_halin(nmax):
    memo = {}
    seen = {}
    for n in range(4, nmax + 1):
        for f in ordered_forests(n - 1, memo):
            if len(f) >= 3:
                rot = rotation(f)
                c = canonical(rot)
                if c not in seen:
                    seen[c] = rot
    return list(seen.values())


def same_graph(e1, e2):
    a = sorted((min(x, y), max(x, y)) for x, y in e1)
    b = sorted((min(x, y), max(x, y)) for x, y in e2)
    return a == b


def giants_bound(m, t, l):
    # 2612.38653v1: Lemma 7 (2 mvc - t - 1) and Proposition 4 (t + ceil(l/2))
    return min(2 * m - t - 1, t + (l + 1) // 2)


# ---------- 1. solver validated on the giants' own graphs ----------
def ham_family(k):
    # 2612.38653v1 Section 3.1, p.9: evc(G_k) = 3(k+1), mvc = 2(k+1)
    ids = {}

    def v(s):
        if s not in ids:
            ids[s] = len(ids)
        return ids[s]
    E = [(v("x"), v("y")), (v("y"), v("z")), (v("x"), v("z"))]
    for i in range(1, k + 1):
        U = ["a%d" % i, "b%d" % i, "c%d" % i, "d%d" % i]
        for p in range(4):
            for q in range(p + 1, 4):
                if not (p == 0 and q == 1):
                    E.append((v(U[p]), v(U[q])))
    for i in range(1, k):
        E += [(v("c%d" % i), v("a%d" % (i + 1))), (v("d%d" % i), v("b%d" % (i + 1)))]
    E += [(v("y"), v("a1")), (v("z"), v("b1")), (v("w"), v("c%d" % k)), (v("w"), v("d%d" % k))]
    return Graph(len(ids), E)


def halin_family(k):
    # 2612.38653v1 Section 4.2, p.15: mvc = 2k+1, evc = 2k+2
    E = []
    for i in range(k):
        a, b, c, d = 1 + 4 * i, 2 + 4 * i, 3 + 4 * i, 4 + 4 * i
        E += [(a, b), (b, c), (b, d), (c, d), (0, a), (0, d), (c, 1 + 4 * ((i + 1) % k))]
    return Graph(4 * k + 1, E)


for k in (1, 2):
    g = ham_family(k)
    m = min_vc(g)[0]
    check("giants Hamiltonian G_%d: mvc=%d evc_S=evc_M=%d" % (k, 2 * k + 2, 3 * k + 3),
          m == 2 * k + 2 and evc(g, False, m) == 3 * k + 3 and evc(g, True, m) == 3 * k + 3)
g = halin_family(4)
m = min_vc(g)[0]
check("giants Halin G_4 (Sec 4.2): mvc=9 evc_S=evc_M=10",
      m == 9 and evc(g, False, m) == 10 and evc(g, True, m) == 10)

# ---------- 2. the package's named graphs ----------
# each given as a rooted ordered tree (planar by construction); the cycle is
# the leaf order of that plane tree, then compared with the package edge list
NAMED = {
    # name: (root children as nested tuples, package edge list, claimed mvc, claimed evc)
    "H7": (((), (), ((), (), ())),
           [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (1, 6), (2, 3), (3, 4), (4, 5), (5, 6), (6, 2)], 4, 5),
    "H10": ((((), ()), ((), ()), ((), ())),
            [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8), (3, 9), (4, 5), (5, 6),
             (6, 7), (7, 8), (8, 9), (9, 4)], 6, 7),
    "H13": (((), (), ((), (), (), ((), ((), (), ())))),
            [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (1, 6), (1, 7), (1, 8), (2, 9), (3, 10), (3, 11),
             (3, 12), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 4)], 7, 9),
}
H13_PACKAGE = list(NAMED["H13"][1])
if MUT == 1:
    NAMED["H13"][1].remove((12, 4))
if MUT == 2:
    NAMED["H13"] = (NAMED["H13"][0], NAMED["H13"][1], 7, 8)


def relabel_match(rot_edges, n, target):
    """search a vertex bijection mapping the constructed graph onto target edges"""
    tg = Graph(n, target)
    sg = Graph(n, rot_edges)
    if len(tg.edges) != len(sg.edges):
        return False
    degs = [bin(x).count("1") for x in sg.adj]
    degt = [bin(x).count("1") for x in tg.adj]
    order = sorted(range(n), key=lambda v: -degs[v])
    perm = [-1] * n
    used = [False] * n

    def rec(i):
        if i == n:
            return True
        v = order[i]
        for w in range(n):
            if not used[w] and degt[w] == degs[v]:
                ok = True
                for j in range(i):
                    u = order[j]
                    if ((sg.adj[v] >> u) & 1) != ((tg.adj[w] >> perm[u]) & 1):
                        ok = False
                        break
                if ok:
                    perm[v] = w
                    used[w] = True
                    if rec(i + 1):
                        return True
                    used[w] = False
                    perm[v] = -1
        return False
    return rec(0)


h13d = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (1, 6), (3, 7), (3, 8), (3, 9), (2, 10), (1, 11), (0, 12),
        (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 4)]
for name, (tree, edges, cm, ce) in NAMED.items():
    rot = rotation(tree)
    n, he, t, l, dT = halin_graph(rot)
    g = Graph(n, edges)
    m, covers = min_vc(g)
    eS = evc(g, False, m)
    eM = evc(g, True, m)
    check("%s is the Halin graph of a plane tree (n=%d t=%d l=%d)" % (name, n, t, l), relabel_match(he, n, edges))
    check("%s: mvc=%d (unique=%s) evc_S=%d evc_M=%d, claimed mvc=%d evc=%d" % (
        name, m, len(covers) == 1, eS, eM, cm, ce), m == cm and eS == ce and eM == ce)
    check("%s: evc equals the giants' two-configuration bound min(2m-t-1, t+ceil(l/2))" % name,
          eS == giants_bound(m, t, l))
g = Graph(13, h13d)
m, covers = min_vc(g)
check("H13dbl: mvc=7 unique, evc_S=evc_M=9",
      m == 7 and len(covers) == 1 and evc(g, False, 7) == 9 and evc(g, True, 7) == 9)
check("H13 and H13dbl are not isomorphic", not relabel_match(H13_PACKAGE, 13, h13d))

# ---------- 3. exhaustive search over all Halin graphs with n <= 13 ----------
NMAX = 13
H = all_halin(NMAX)
count = {}
best = Fraction(0)
at_best = []
eq_models = True
under_giants = True
reach43 = False
cubic_max = Fraction(0)
for rot in H:
    n, E, t, l, dT = halin_graph(rot)
    count[n] = count.get(n, 0) + 1
    g = Graph(n, E)
    m = min_vc(g)[0]
    eS = evc(g, False, m)
    eM = evc(g, True, m)
    if eS != eM:
        eq_models = False
    if eS > giants_bound(m, t, l):
        under_giants = False
    if 3 * eS >= 4 * m:
        reach43 = True
    r = Fraction(eS, m)
    if dT == 3 and r > cubic_max:
        cubic_max = r
    if r > best:
        best, at_best = r, [n]
    elif r == best:
        at_best.append(n)
expect_counts = {4: 1, 5: 1, 6: 2, 7: 2, 8: 4, 9: 6, 10: 13, 11: 22, 12: 50, 13: 106}
if MUT == 6:
    expect_counts[13] = 105
check("Halin graphs up to n=13 by order: %s" % sorted(count.items()), count == expect_counts)
check("n<=13: evc_S = evc_M on every Halin graph", eq_models)
check("n<=13: every evc <= giants' min(2m-t-1, t+ceil(l/2)) (Theorem 7 route)", under_giants)
claimed_best = Fraction(5, 4) if MUT == 4 else Fraction(9, 7)
check("n<=13: max evc/mvc = %s, attained by %d graphs (orders %s)" % (best, len(at_best), at_best),
      best == claimed_best and at_best == [13, 13])
check("n<=13: ratio 4/3 never reached", not reach43)
check("n<=13: cubic Halin max ratio = %s (<= 6/5)" % cubic_max, cubic_max == Fraction(7, 6))

# ---------- 4. ladder G_k of the package (Definition 4.1) ----------
UNIT = [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5), (0, 6), (6, 7), (6, 8), (6, 9), (1, 10), (10, 11), (10, 12)]
UPATH = [(2, 4), (4, 5), (7, 8), (8, 9), (9, 11), (11, 12)]


def ladder(k):
    ids = {}

    def v(s):
        if s not in ids:
            ids[s] = len(ids)
        return ids[s]
    T = [(v("rL"), v("t0")), (v("rL"), v("b0"))]
    top, bot, prev = [v("t0")], [v("b0")], v("rL")
    blocks = []
    for i in range(1, k + 1):
        def u(j, i=i):
            return v("U%d_%d" % (i, j))
        T.append((prev, u(0)))
        T += [(u(a), u(b)) for a, b in UNIT]
        top += [u(2), u(4), u(5)]
        bot += [u(7), u(8), u(9), u(11), u(12)]
        prev = u(1)
        blocks.append([u(j) for j in range(13)])
    T += [(prev, v("rR")), (v("rR"), v("tR0")), (v("rR"), v("bR0"))]
    top.append(v("tR0"))
    bot.append(v("bR0"))
    L = top + bot[::-1]
    C = [(L[i], L[(i + 1) % len(L)]) for i in range(len(L))]
    return len(ids), T, C, blocks, [v("rL"), v("t0"), v("b0")]


def mvc_bb(g):
    best = [g.n]
    E = g.edges

    def rec(mask, size, i):
        if size >= best[0]:
            return
        while i < len(E) and ((mask >> E[i][0]) & 1 or (mask >> E[i][1]) & 1):
            i += 1
        if i == len(E):
            best[0] = size
            return
        a, b = E[i]
        rec(mask | (1 << a), size + 1, i + 1)
        rec(mask | (1 << b), size + 1, i + 1)
    rec(0, 0, 0)
    return best[0]


u13 = Graph(13, UNIT + UPATH)
m13, cov13 = min_vc(u13)
check("U13: mvc=7, %d minimum covers, all avoid left doors {0,2,7}" % len(cov13),
      m13 == 7 and len(cov13) == 4 and all(not (c >> 0) & 1 and not (c >> 2) & 1 and not (c >> 7) & 1 for c in cov13))
check("U13: cover {1,4,5,6,8,11,12} is minimum and contains right doors {1,5,12}",
      sum(1 << x for x in (1, 4, 5, 6, 8, 11, 12)) in cov13)
for k in (1, 2, 3):
    n, T, C, blocks, cap = ladder(k)
    g = Graph(n, T + C)
    deg = [0] * n
    for a, b in T:
        deg[a] += 1
        deg[b] += 1
    t = sum(1 for d in deg if d > 1)
    ok_struct = (n == 13 * k + 6 and t == 5 * k + 2 and len(C) == 8 * k + 4 and len(g.edges) == 21 * k + 9
                 and all(d != 2 for d in deg) and max(bin(x).count("1") for x in g.adj) == 5)
    # prefix P_i is joined to the rest by exactly 3 edges
    cuts = []
    pre = set(cap)
    for blk in blocks:
        cuts.append(sum(1 for a, b in g.edges if (a in pre) != (b in pre)))
        pre |= set(blk)
    m = mvc_bb(g)
    want = 7 * k + 5 - (1 if MUT == 3 else 0)
    check("ladder G_%d: n,t,l,|E|,Delta=5 as stated; prefix cuts %s; mvc=%d (claim %d)" % (k, cuts, m, want),
          ok_struct and cuts == [3] * k and m == want)

# full game on G_2 (n=32): no closed family with 20 guards, either model
n, T, C, blocks, cap = ladder(2)
g2 = Graph(n, T + C)


def covers_of_size(g, k):
    found = set()
    E = g.edges

    def rec(mask, size, i):
        while i < len(E) and ((mask >> E[i][0]) & 1 or (mask >> E[i][1]) & 1):
            i += 1
        if i == len(E):
            found.add(mask)
            return
        if size >= k:
            return
        a, b = E[i]
        rec(mask | (1 << a), size + 1, i + 1)
        rec(mask | (1 << b), size + 1, i + 1)
    rec(0, 0, 0)
    full = set()
    for mask in found:
        free = [x for x in range(g.n) if not (mask >> x) & 1]
        need = k - bin(mask).count("1")
        for extra in combinations(free, need):
            mm = mask
            for x in extra:
                mm |= 1 << x
            full.add(mm)
    return full


def survivors_from(g, U):
    n = g.n
    sums = [tuple(sum(c[z] for z in range(n) if (g.reach[w] >> z) & 1) for w in range(n)) for c in U]
    cand = [[j for j in range(len(U)) if all(U[j][w] <= sums[i][w] and U[i][w] <= sums[j][w] for w in range(n))]
            for i in range(len(U))]
    alive = [True] * len(U)
    changed = True
    while changed:
        changed = False
        for i in range(len(U)):
            if alive[i] and not all(any(alive[j] and answers(g, U[i], U[j], a, b) for j in cand[i])
                                    for (a, b) in g.edges):
                alive[i] = False
                changed = True
    return sum(alive)


c19 = covers_of_size(g2, 19)
c20 = covers_of_size(g2, 20)
vec = lambda mask: tuple(1 if (mask >> x) & 1 else 0 for x in range(n))
US = [vec(x) for x in sorted(c20)]
UM = list(US)
for x in sorted(c19):
    for y in range(n):
        if (x >> y) & 1:
            c = list(vec(x))
            c[y] += 1
            UM.append(tuple(c))
sS = survivors_from(g2, US)
sM = survivors_from(g2, UM)
check("ladder G_2: 20 guards lose in both models (|U_S|=%d, |U_M|=%d), so evc >= 21 > 8k+4=20"
      % (len(US), len(UM)), sS == 0 and sM == 0 and len(c19) == 56)

# ---------- 5. algebra used for the corollaries (polynomial identities) ----------
ok = True
for t in range(1, 6):
    for l in range(t + 2, 2 * t + 6):
        for m in range(0, 12):
            for k in range(0, 16):
                lhs = (l + 2 * t - 2) * ((2 * m - t - 1) - k) + t * ((2 * t + l + 1) - 2 * k)
                rhs = 2 * (l + 2 * t - 2) * m - (l - t - 2) - (l + 4 * t - 2) * k
                id2 = (2 * m - t - 1 - k) + (2 * t + l + 1 - 2 * k) + (2 * m - t - l) == 4 * m - 3 * k
                if lhs != rhs or not id2:
                    ok = False
check("identities behind inequality (1) and the Delta_T<=4 corollary hold on a grid "
      "(degree <=2 per variable, grid of >=3 points each: identity proven)", ok)

print("SUMMARY failed=%d" % len(FAILS))
sys.exit(1 if FAILS else 0)
