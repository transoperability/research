#!/usr/bin/env python3
"""Independent checks: connected tricyclic graphs with exactly three distinct
distance eigenvalues (Hayat-Khan, arXiv:2612.32925v1, Problem 5.1, p. 14).

Inputs taken from the paper (pp. 6-8): a connected graph with three distinct
distance eigenvalues that is not a star has at most one leaf (Cor. 3.3), the
support of a leaf has degree >= 3 (Lemma 3.4), and no cycle is attached at a
single vertex (Lemma 3.6).  Hence such a tricyclic graph is a subdivided
skeleton (connected multigraph, min degree >= 3, e = v + 2) plus at most one
pendant vertex, and a loop of the skeleton must carry the pendant vertex.

Part A  Tests the combinatorial core of the path-length bound on random graphs
        (no spectral hypothesis): for a path x0..xL (L >= 5) whose inner
        vertices have degree 2 and with L + (outside x0-xL distance) >= 10,
        D2 = e(x0) - 2e(x1) + e(x2), D5 = e(x3) - 2e(x4) + e(x5) satisfy
          D2.D5 = D2.(D D5) = (D D2).(D D5) = 0,
          (D D2)_{x3} = (D D2)_{x4} = (D D5)_{x0} = (D D5)_{x1} = 0,
          (D^2 D2)_{x4} - (D^2 D2)_{x3} >= 2,  (D^2 D5)_{x1} - (D^2 D5)_{x0} <= -2.
        With D^2 - sD + pI = a a^T (three eigenvalues) this forbids such paths,
        so every inner-degree-2 path has L <= 4 or L + d_out <= 9.
Part B  Enumerates skeletons (expect 15, of which 8 have at most one loop) and
        searches every subdivision allowed by Part A's bound (orders <= 48),
        with and without one pendant vertex, up to skeleton symmetry.
Part C  Same, without the bound of Part A and without Lemma 3.6: all 15
        skeletons, every subdivision with at most N_C core vertices, pendant
        vertex anywhere or none (uses only Cor. 3.3 and Lemma 3.4).
Spectral test: Krylov rank of (v, Dv, D^2v, D^3v) mod a prime; rank 4 proves
>= 4 distinct eigenvalues (the minimal polynomial is monic over Z).  Graphs
passing are settled exactly over Q.
Usage: python3 check_independent_tricyclic_distance.py [--mutate 1|2|3|4] [--quick]
"""
import sys
import random
from fractions import Fraction
from itertools import permutations, product

args = sys.argv[1:]
MUT = 0
QUICK = False
i = 0
while i < len(args):
    if args[i] == "--mutate" and i + 1 < len(args) and args[i + 1] in ("1", "2", "3", "4"):
        MUT = int(args[i + 1]); i += 2
    elif args[i] == "--quick":
        QUICK = True; i += 1
    else:
        print("usage: [--mutate 1|2|3|4] [--quick]"); sys.exit(2)
if QUICK and MUT in (2, 3):
    sys.stderr.write("error: --mutate 2 and --mutate 3 act on Part B, which --quick skips; run without --quick\n")
    sys.exit(2)
FAIL = []


def need(c, m):
    if not c:
        FAIL.append(m)


def apsp(n, adj):
    D = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = [s]
        for u in q:
            for w in adj[u]:
                if d[w] < 0:
                    d[w] = d[u] + 1
                    q.append(w)
        D.append(d)
    return D


def matvec(D, v):
    return [sum(a * b for a, b in zip(row, v)) for row in D]


# ---------------- Part A ----------------
THRESH = 8 if MUT == 1 else 10   # mutation 1 weakens the hypothesis L + d_out >= 10
rng = random.Random(20261224)
tested = 0
viol = 0
trials = 300 if QUICK else 1500
for t in range(trials):
    m = rng.randint(2, 9)
    # random connected base graph on m vertices
    adj = [set() for _ in range(m)]
    for v in range(1, m):
        u = rng.randrange(v)
        adj[u].add(v); adj[v].add(u)
    for _ in range(rng.randint(0, m)):
        a, b = rng.randrange(m), rng.randrange(m)
        if a != b:
            adj[a].add(b); adj[b].add(a)
    bridge = rng.random() < 0.25
    L = rng.randint(5, 14)
    a = rng.randrange(m)
    if bridge:
        # path from a to a new hanging block (a triangle) -> outside distance infinite
        n = m + (L - 1) + 3
        nb = [set(x) for x in adj] + [set() for _ in range(n - m)]
        path = [a] + list(range(m, m + L - 1)) + [m + L - 1]
        tri = [m + L - 1, m + L, m + L + 1]
        for x, y in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[0], tri[2])):
            nb[x].add(y); nb[y].add(x)
    else:
        b = rng.randrange(m)
        if b == a:
            continue
        n = m + (L - 1)
        nb = [set(x) for x in adj] + [set() for _ in range(L - 1)]
        path = [a] + list(range(m, m + L - 1)) + [b]
    for x, y in zip(path, path[1:]):
        nb[x].add(y); nb[y].add(x)
    if L == 1 or any(len(nb[x]) != 2 for x in path[1:-1]):
        continue
    adjl = [sorted(s) for s in nb]
    D = apsp(n, adjl)
    if bridge:
        dout = None
    else:
        # distance from a to b avoiding inner path vertices
        inner = set(path[1:-1])
        d = {a: 0}; q = [a]
        for u in q:
            for w in adjl[u]:
                if w not in inner and w not in d:
                    d[w] = d[u] + 1; q.append(w)
        dout = d.get(path[-1])
    g1 = None if dout is None else L + dout
    if g1 is not None and g1 < THRESH:
        continue
    tested += 1
    x = path
    e = lambda k: [1 if j == k else 0 for j in range(n)]
    D2 = [p - 2 * q + r for p, q, r in zip(e(x[0]), e(x[1]), e(x[2]))]
    D5 = [p - 2 * q + r for p, q, r in zip(e(x[3]), e(x[4]), e(x[5]))]
    A2 = matvec(D, D2); A5 = matvec(D, D5)
    B2 = matvec(D, A2); B5 = matvec(D, A5)
    ok = (sum(p * q for p, q in zip(D2, D5)) == 0 and sum(p * q for p, q in zip(D2, A5)) == 0
          and sum(p * q for p, q in zip(A2, A5)) == 0
          and A2[x[3]] == 0 and A2[x[4]] == 0 and A5[x[0]] == 0 and A5[x[1]] == 0
          and B2[x[4]] - B2[x[3]] >= 2 and B5[x[1]] - B5[x[0]] <= -2)
    if not ok:
        viol += 1
need(tested >= trials // 3, "A too few cases %d" % tested)
need(viol == 0, "A violations %d" % viol)
print("A: %d random paths with L >= 5, L + d_out >= %d (incl. bridges): %d violations" % (tested, THRESH, viol))

# ---------------- skeletons ----------------
def skeletons():
    out = []
    seen = set()
    for v in range(1, 5):
        e = v + 2
        pairs = [(a, b) for a in range(v) for b in range(a, v)]

        def rec(k, start, cur):
            if k == e:
                deg = [0] * v
                for a, b in cur:
                    deg[a] += 1; deg[b] += 1
                if min(deg) < 3:
                    return
                # connected
                comp = {0}; st = [0]
                while st:
                    u = st.pop()
                    for a, b in cur:
                        for p, q in ((a, b), (b, a)):
                            if p == u and q not in comp:
                                comp.add(q); st.append(q)
                if len(comp) != v:
                    return
                key = min(tuple(sorted(tuple(sorted((pi[a], pi[b]))) for a, b in cur))
                          for pi in permutations(range(v)))
                if key not in seen:
                    seen.add(key)
                    out.append((v, list(key)))
                return
            for j in range(start, len(pairs)):
                cur.append(pairs[j]); rec(k + 1, j, cur); cur.pop()
        rec(0, 0, [])
    return out


SK = skeletons()
nloops = [sum(1 for a, b in E if a == b) for v, E in SK]
need(len(SK) == 15, "skeleton count %d" % len(SK))
need(sum(1 for l in nloops if l <= 1) == 8, "skeletons with <=1 loop %d" % sum(1 for l in nloops if l <= 1))
print("B: skeletons: %d total, %d with at most one loop" % (len(SK), sum(1 for l in nloops if l <= 1)))


def edge_group(v, E):
    """Edge permutations induced by skeleton automorphisms (as index maps)."""
    G = set()
    for pi in permutations(range(v)):
        img = [tuple(sorted((pi[a], pi[b]))) for a, b in E]
        if sorted(img) != sorted(tuple(sorted(x)) for x in E):
            continue
        # match each edge i to edges j with E[j] == img[i], all bijections
        slots = {}
        for j, x in enumerate(E):
            slots.setdefault(tuple(sorted(x)), []).append(j)
        classes = {}
        for i2, x in enumerate(img):
            classes.setdefault(x, []).append(i2)
        keys = list(classes)
        choices = [list(permutations(slots[k])) for k in keys]
        for ch in product(*choices):
            s = [0] * len(E)
            for k, tgt in zip(keys, ch):
                for src, dst in zip(classes[k], tgt):
                    s[src] = dst
            G.add(tuple(s))
    return list(G)


def build(v, E, Ls):
    n = v
    adj = [[] for _ in range(v)]
    inner = []
    for (a, b), ln in zip(E, Ls):
        prev = a
        ins = []
        for _ in range(ln - 1):
            adj.append([]); u = n; n += 1
            adj[prev].append(u); adj[u].append(prev); ins.append(u); prev = u
        adj[prev].append(b); adj[b].append(prev)
        inner.append(ins)
    return n, adj, inner


P = 1000000007
KV = [(i * 7919 + 104729) % P for i in range(64)]


def krylov_rank(D, n):
    vs = [KV[:n]]
    for _ in range(3):
        vs.append([x % P for x in matvec(D, vs[-1])])
    rows = [list(r) for r in vs]
    rank = 0
    col = 0
    for col in range(n):
        piv = None
        for r in range(rank, 4):
            if rows[r][col]:
                piv = r; break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], P - 2, P)
        rows[rank] = [x * inv % P for x in rows[rank]]
        for r in range(4):
            if r != rank and rows[r][col]:
                f = rows[r][col]
                rows[r] = [(x - f * y) % P for x, y in zip(rows[r], rows[rank])]
        rank += 1
        if rank == 4:
            return 4
    return rank


def exact_distinct(D, n):
    """Degree of the minimal polynomial over Q (rank of I, D, D^2, ... flattened)."""
    mats = [[[1 if i == j else 0 for j in range(n)] for i in range(n)]]
    basis = []
    for k in range(n + 1):
        vec = [Fraction(x) for row in mats[-1] for x in row]
        for b, pc in basis:
            f = vec[pc]
            if f:
                vec = [x - f * y for x, y in zip(vec, b)]
        pc = next((j for j, x in enumerate(vec) if x), None)
        if pc is None:
            return k
        vec = [x / vec[pc] for x in vec]
        basis.append((vec, pc))
        M = mats[-1]
        mats.append([[sum(M[i][t] * D[t][j] for t in range(n)) for j in range(n)] for i in range(n)])
    return n


def with_leaf(D, n, w):
    eta = [D[w][k] + 1 for k in range(n)]
    D2 = [D[i] + [eta[i]] for i in range(n)]
    D2.append(eta + [0])
    return D2


def describe(n, D):
    nb = [set(j for j in range(n) if D[i][j] == 1) for i in range(n)]
    if n == 4 and all(len(x) == 3 for x in nb):
        return "K4"
    if n == 6:
        big = [i for i in range(n) if len(nb[i]) == 4]
        rest = set(range(n)) - set(big)
        if len(big) == 2 and nb[big[0]] == rest == nb[big[1]] and all(len(nb[r]) == 2 for r in rest):
            return "K2,4"
    return "other n=%d degrees=%s" % (n, sorted(len(x) for x in nb))


def search(skel_list, length_ok, leaf_ok, core_cap, loop_rule=True):
    hits = []
    count = 0
    for v, E in skel_list:
        loops = [i for i, (a, b) in enumerate(E) if a == b]
        G = edge_group(v, E)
        ne = len(E)
        ranges = []
        for i, (a, b) in enumerate(E):
            lo = 3 if a == b else 1
            ranges.append(range(lo, (9 if a == b else 8) + 1 if core_cap is None else core_cap + 1))
        for Ls in product(*ranges):
            if core_cap is not None and v + sum(l - 1 for l in Ls) > core_cap:
                continue
            # simple graph: parallel non-loop edges not both of length 1
            bad = False
            for i in range(ne):
                for j in range(i + 1, ne):
                    if E[i] == E[j] and E[i][0] != E[i][1] and Ls[i] == 1 and Ls[j] == 1:
                        bad = True
            if bad:
                continue
            if any(tuple(Ls[s.index(k)] for k in range(ne)) < Ls for s in G):
                continue
            # outside distance for each edge (skeleton weighted, edge removed)
            dout = []
            for i, (a, b) in enumerate(E):
                if a == b:
                    dout.append(0); continue
                dist = {a: 0}
                changed = True
                while changed:
                    changed = False
                    for j, (p, q) in enumerate(E):
                        if j == i:
                            continue
                        for x, y in ((p, q), (q, p)):
                            if x in dist and (y not in dist or dist[x] + Ls[j] < dist[y]):
                                dist[y] = dist[x] + Ls[j]; changed = True
                dout.append(dist.get(b))
            viol_e = [i for i, (a, b) in enumerate(E) if a != b and not thm_ok(Ls[i], dout[i])]
            if length_ok and (len(viol_e) > 1 or (viol_e and loops)):
                continue          # the single leaf can split at most one edge
            n, adj, inner = build(v, E, Ls)
            D = apsp(n, adj)
            # candidate leaf supports: None, branch vertices, inner vertices
            supports = [None] + list(range(n))
            for w in supports:
                # which edge (if any) does the leaf split, and where
                split = None
                for i, ins in enumerate(inner):
                    if w is not None and w in ins:
                        split = (i, ins.index(w) + 1)
                if loop_rule and loops and (w is None or split is None or split[0] not in loops):
                    continue    # a loop must carry the leaf (Lemma 3.6)
                if length_ok and viol_e and (split is None or split[0] != viol_e[0]):
                    continue
                if not leaf_ok(E, Ls, dout, split, length_ok):
                    continue
                count += 1
                if w is None:
                    M, m = D, n
                else:
                    M, m = with_leaf(D, n, w), n + 1
                if krylov_rank(M, m) <= 3:
                    k = exact_distinct(M, m)
                    if k <= 3:
                        hits.append((k, describe(m, M), m, sum(1 for r in M for x in r if x == 1) // 2))
    return count, hits


def thm_ok(L, d):
    return L <= 4 or (d is not None and L + d <= 9)


def leaf_ok_bound(E, Ls, dout, split, length_ok):
    if not length_ok:
        return True
    for i, (a, b) in enumerate(E):
        if split is not None and split[0] == i:
            L1 = split[1]; L2 = Ls[i] - L1
            g = Ls[i] + dout[i]
            if a == b:
                g = Ls[i]
                # both halves are paths from a to w; outside distance = other half
                if not (thm_ok(L1, L2) and thm_ok(L2, L1)):
                    return False
                continue
            if not (thm_ok(L1, L2 + dout[i] if dout[i] is not None else None)
                    and thm_ok(L2, L1 + dout[i] if dout[i] is not None else None)):
                return False
        else:
            if a == b:
                continue
            if not thm_ok(Ls[i], dout[i]):
                return False
    return True


low = [(v, E) for (v, E), l in zip(SK, nloops) if l <= 1]
if MUT == 2:
    low = [(v, E) for v, E in low if not (v == 2 and all(a != b for a, b in E))]   # drop the theta skeleton
if not QUICK:
    cnt, hits = search(low, True, leaf_ok_bound, None)
    hk = sorted((k, name, m, ed) for k, name, m, ed in hits)
    if MUT == 3:
        hk = hk + [(3, "other", 7, 9)]
    need(hk == [(2, "K4", 4, 6), (3, "K2,4", 6, 8)], "B hits %s" % hk)
    print("B: %d graphs tested (orders <= 48); graphs with <= 3 distinct eigenvalues: %s" % (cnt, hits))

# ---------------- Part C ----------------
NC = 9 if QUICK else 16
cnt, hits = search(SK, False, leaf_ok_bound, NC, loop_rule=False)
hk = sorted((k, name, m, ed) for k, name, m, ed in hits)
need(hk == [(2, "K4", 4, 6), (3, "K2,4", 6, 8)], "C hits %s" % hk)
print("C: all 15 skeletons, core <= %d vertices, no length bound, loops unrestricted: %d graphs; hits: %s" % (NC, cnt, hits))

# K_{2,4} identification and spectrum: D = 2(J - I) - A for diameter 2; minimal polynomial (x+2)(x^2-8x+4)
n = 6
A = [[1 if (i < 2) != (j < 2) else 0 for j in range(n)] for i in range(n)]
D = [[0 if i == j else (1 if A[i][j] else 2) for j in range(n)] for i in range(n)]
def mm(X, Y):
    return [[sum(X[i][t] * Y[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
D2 = mm(D, D); D3 = mm(D2, D)
# (D + 2I)(D^2 - 8D + 4I) = D^3 - 6D^2 - 12D + 8I
c12 = 11 if MUT == 4 else 12
Z = [[D3[i][j] - 6 * D2[i][j] - c12 * D[i][j] + (8 if i == j else 0) for j in range(n)] for i in range(n)]
need(all(x == 0 for r in Z for x in r) and exact_distinct(D, n) == 3, "K24 minimal polynomial")
print("K_{2,4}: (D+2I)(D^2-8D+4I) = 0, three distinct eigenvalues -2, 4 +- 2*sqrt(3)")

if FAIL:
    print("FAIL (%d): %s" % (len(FAIL), "; ".join(FAIL[:6])))
    sys.exit(1)
print("CHECKS PASS" + (" (quick mode: Part B skipped, Part C to 9)" if QUICK else ""))
sys.exit(0)
