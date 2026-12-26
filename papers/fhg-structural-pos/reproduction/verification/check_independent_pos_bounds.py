#!/usr/bin/env python3
"""Independent exact check: price of stability (PoS) of simple symmetric fractional hedonic
games, constructions and bounds built on Hanaka, Ikeyama and Ono, arXiv:2612.33066v2
(Theorem 3.1 p.9, Theorem 3.2 p.10-12, Theorem 4.2 p.13-14, Lemmas 2.6-2.7 p.7).

Standard library only; exact integers / Fractions; no files, no network.
Utility U(v,C) = |N(v) & C| / |C|;  sw(C) = 2|E(C)|/|C|;  Nash stable = no vertex gains by
moving to another coalition or to a new singleton.

  A  clique-gate family G(m,r): triangle H={z,x,y}; m disjoint K_r joined to H; independent A
     joined to H; independent B joined to z only.  Exhaustive Nash check over all set
     partitions for (m,r) = (1,2), (1,3), (1,4); cograph test (no induced P4); exact treedepth,
     twin cover and cluster deletion number at (1,2); forcing inequalities and the bound
     PoS > 9n/217 for the r = 7 family n = 56q (q = 1..300); r = 2 family PoS > (n+2)/58.
  B  2-tree family on Hanaka's skeleton with |X| = 6k+8, |Y| = 3k+4, |Z| = 27k+44: 2-tree
     test, every stability inequality of the proof of Theorem 3.2 for even k = 4..400,
     forest tests behind the welfare cap, maximum of the cap over the 15 hub partitions,
     and the feedback vertex number (also on Hanaka's own graph).
  C  all connected graphs on n <= 5 vertices and seeded random graphs on 7-8 vertices: exact
     PoS by enumerating all partitions; check PoS <= tau*(G) (fractional vertex cover, exact
     via half-integral optimum) and PoS <= (d + sqrt(d^2 + 8d(n-1)))/2 with d = nd(G).

Usage: check_independent_pos_bounds.py [--mutate N]   (N = 1..5 must fail with rc 1)
"""
import sys
import random
from fractions import Fraction
from itertools import combinations, product

MUT = 0


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def pc(x):
    return bin(x).count("1")


# ------------------------------------------------------------------ graphs as adjacency bitmasks
def edges_of(adj):
    n = len(adj)
    return [(u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1]


def add_edge(adj, u, v):
    adj[u] |= 1 << v
    adj[v] |= 1 << u


def induced_edges(adj, mask):
    return sum(pc(adj[v] & mask) for v in range(len(adj)) if mask >> v & 1) // 2


def partitions(n):
    """All set partitions of range(n) as lists of block bitmasks."""
    blocks = []

    def rec(v):
        if v == n:
            yield list(blocks)
            return
        for i in range(len(blocks)):
            blocks[i] |= 1 << v
            yield from rec(v + 1)
            blocks[i] &= ~(1 << v)
        blocks.append(1 << v)
        yield from rec(v + 1)
        blocks.pop()

    yield from rec(0)


def is_nash(adj, blocks):
    sizes = [pc(b) for b in blocks]
    for i, b in enumerate(blocks):
        s0 = sizes[i]
        m = b
        while m:
            v = (m & -m).bit_length() - 1
            m &= m - 1
            d0 = pc(adj[v] & b)
            # singleton deviation gives 0 <= d0/s0 always
            for j, c in enumerate(blocks):
                if j != i:
                    if pc(adj[v] & c) * s0 > d0 * (sizes[j] + 1):
                        return False
    return True


def welfare(adj, blocks):
    return sum(Fraction(2 * induced_edges(adj, b), pc(b)) for b in blocks)


def exact_pos(adj):
    best_opt = Fraction(0)
    best_ne = None
    n_ne = 0
    for bl in partitions(len(adj)):
        w = welfare(adj, bl)
        if w > best_opt:
            best_opt = w
        if is_nash(adj, bl):
            n_ne += 1
            if best_ne is None or w > best_ne:
                best_ne = w
    return best_opt, best_ne, n_ne


# ------------------------------------------------------------------ A: clique-gate family
def gate_graph(m, r, b=None):
    if b is None:
        b = (2 * r * m - 2 * r + 1) // (r - 1) + 1
    a = b + r * m - 1 - (1 if MUT == 1 else 0)
    n = 3 + r * m + a + b
    adj = [0] * n
    z, x, y = 0, 1, 2
    add_edge(adj, z, x)
    add_edge(adj, z, y)
    add_edge(adj, x, y)
    idx = 3
    for _ in range(m):
        cl = list(range(idx, idx + r))
        idx += r
        for u in cl:
            for h in (z, x, y):
                add_edge(adj, u, h)
        for u, v in combinations(cl, 2):
            add_edge(adj, u, v)
    for _ in range(a):
        for h in (z, x, y):
            add_edge(adj, idx, h)
        idx += 1
    for _ in range(b):
        add_edge(adj, idx, z)
        idx += 1
    return adj, a, b


def has_induced_p4(adj):
    n = len(adj)
    for S in combinations(range(n), 4):
        mask = sum(1 << v for v in S)
        degs = sorted(pc(adj[v] & mask) for v in S)
        if degs == [1, 1, 2, 2] and induced_edges(adj, mask) == 3:
            # 3 edges with degree sequence 1,1,2,2 on 4 vertices is exactly P4
            return True
    return False


def components(adj, mask):
    comps = []
    rest = mask
    while rest:
        v = (rest & -rest).bit_length() - 1
        comp = 1 << v
        frontier = comp
        while frontier:
            u = (frontier & -frontier).bit_length() - 1
            frontier &= frontier - 1
            new = adj[u] & mask & ~comp
            comp |= new
            frontier |= new
        comps.append(comp)
        rest &= ~comp
    return comps


def treedepth(adj):
    memo = {}

    def td(mask):
        if mask == 0:
            return 0
        if mask in memo:
            return memo[mask]
        cs = components(adj, mask)
        if len(cs) > 1:
            res = max(td(c) for c in cs)
        else:
            res = None
            m = mask
            while m:
                v = (m & -m).bit_length() - 1
                m &= m - 1
                t = 1 + td(mask & ~(1 << v))
                if res is None or t < res:
                    res = t
        memo[mask] = res
        return res

    return td((1 << len(adj)) - 1)


def closed(adj, v):
    return adj[v] | (1 << v)


def twin_cover_number(adj):
    n = len(adj)
    E = edges_of(adj)
    for k in range(n + 1):
        for S in combinations(range(n), k):
            s = set(S)
            if all(u in s or v in s or closed(adj, u) == closed(adj, v) for u, v in E):
                return k


def cluster_deletion_number(adj):
    n = len(adj)
    full = (1 << n) - 1
    for k in range(n + 1):
        for S in combinations(range(n), k):
            mask = full & ~sum(1 << v for v in S)
            ok = True
            for c in components(adj, mask):
                sz = pc(c)
                if induced_edges(adj, c) != sz * (sz - 1) // 2:
                    ok = False
                    break
            if ok:
                return k


def section_a():
    # exhaustive uniqueness of the Nash stable structure
    for (m, r) in ((1, 2), (1, 3), (1, 4)):
        adj, a, b = gate_graph(m, r)
        n = len(adj)
        cnt = 0
        grand_ok = False
        for bl in partitions(n):
            if is_nash(adj, bl):
                cnt += 1
                if len(bl) == 1:
                    grand_ok = True
        if cnt != 1 or not grand_ok:
            fail("unique Nash structure fails at (m,r)=(%d,%d): %d stable" % (m, r, cnt))
    # cograph, parameters at (1,2)
    adj12, _, _ = gate_graph(1, 2)
    for (m, r) in ((1, 2), (2, 2), (3, 7)):
        if has_induced_p4(gate_graph(m, r)[0]):
            fail("induced P4 at (%d,%d)" % (m, r))
    td12 = treedepth(adj12)
    tc12 = twin_cover_number(adj12)
    cvd12 = cluster_deletion_number(adj12)
    if td12 != 5 or tc12 != 3 or cvd12 != 3:
        fail("parameters at (1,2): td=%d tc=%d cvd=%d" % (td12, tc12, cvd12))
    # r = 7 family: m = 3q, b = 7q - 1, a = 28q - 2, n = 56q
    ratio = Fraction(10 if MUT == 2 else 9, 217)
    for q in range(1, 301):
        m, r, b = 3 * q, 7, 7 * q - 1
        a = b + r * m - 1
        n = 3 + r * m + a + b
        E = 3 + m * r * (r - 1) // 2 + 3 * r * m + 3 * a + b
        if n != 56 * q or E != 217 * q - 4:
            fail("r=7 family sizes q=%d" % q)
        if not (1 + b + r * m <= a + 2):          # claim 1 contradiction |Z| <= |X|
            fail("claim 1 q=%d" % q)
        if not ((r + 1) * (1 + b) > n - r):        # claim 2 deviation of x into a clique coalition
            fail("claim 2 q=%d" % q)
        sw_grand = Fraction(2 * E, n)
        opt_lb = m * (r - 1)                       # each K_r alone, the rest as singletons
        if not (opt_lb / sw_grand > ratio * n):
            fail("PoS > 9n/217 at q=%d" % q)
    adj = gate_graph(3, 7, 6)[0]
    if len(adj) != 56 or len(edges_of(adj)) != 213:
        fail("explicit q=1 graph")
    # r = 2 family: b = 4m-2, a = 6m-3, n = 12m-2
    for m in range(1, 301):
        adj_m = None
        b = 4 * m - 2
        a = b + 2 * m - 1
        n = 3 + 2 * m + a + b
        E = 3 + m + 6 * m + 3 * a + b
        if (a, n, E) != (6 * m - 3, 12 * m - 2, 29 * m - 8):
            fail("r=2 sizes m=%d" % m)
        if not (3 * (1 + b) > n - 2):
            fail("r=2 claim 2 m=%d" % m)
        if not (Fraction(m) / Fraction(2 * E, n) > Fraction(n + 2, 58)):
            fail("r=2 PoS bound m=%d" % m)
    print("A clique gate: unique Nash structure = grand coalition at (1,2),(1,3),(1,4) "
          "[all partitions]; P4-free at (1,2),(2,2),(3,7); at (1,2) td=%d tc=%d cvd=%d; "
          "r=7: PoS > 9n/217 for n=56q, q<=300; r=2: PoS > (n+2)/58, m<=300"
          % (td12, tc12, cvd12))


# ------------------------------------------------------------------ B: 2-tree family
def two_tree(k, t1, t2, t3):
    names = {}
    adj = []

    def new(label):
        names[label] = len(adj)
        adj.append(0)
        return names[label]

    a, c, s, b = new("a"), new("c"), new("s"), new("b")
    for u, v in ((a, c), (a, s), (c, s), (c, b), (s, b)):
        add_edge(adj, u, v)
    for i in range(t1):
        x = new("x%d" % i)
        add_edge(adj, x, a)
        add_edge(adj, x, c)
    for i in range(t2):
        y = new("y%d" % i)
        add_edge(adj, y, c)
        add_edge(adj, y, s)
    for i in range(t3):
        zz = new("z%d" % i)
        add_edge(adj, zz, s)
        add_edge(adj, zz, b)
    W = [new("w%d" % i) for i in range(1, k + 1)]
    for i, w in enumerate(W):
        add_edge(adj, w, a)
        if i + 1 < k:
            add_edge(adj, w, W[i + 1])
    add_edge(adj, W[-1], c)
    return adj, names


def is_forest(adj, mask):
    return all(induced_edges(adj, cc) == pc(cc) - 1 for cc in components(adj, mask))


def is_two_tree(adj):
    # repeatedly delete a degree-2 vertex whose two neighbours are adjacent, down to an edge
    n = len(adj)
    if len(edges_of(adj)) != 2 * n - 3:
        return False
    cur = list(adj)
    alive = (1 << n) - 1
    left = n
    while left > 2:
        found = False
        for v in range(n):
            if alive >> v & 1:
                nb = cur[v] & alive
                if pc(nb) == 2:
                    u1 = (nb & -nb).bit_length() - 1
                    u2 = (nb & ~(1 << u1)).bit_length() - 1
                    if cur[u1] >> u2 & 1:
                        alive &= ~(1 << v)
                        left -= 1
                        found = True
                        break
        if not found:
            return False
    return True


def set_partitions_of(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in set_partitions_of(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def section_b():
    for k in range(4, 401, 2):
        t1, t2 = 6 * k + 8, 3 * k + 4
        t3 = 27 * k + (42 if MUT == 3 else 44)
        n = 4 + t1 + t2 + t3 + k
        F = Fraction
        lo_ac, lo_sb = F(t1, 2), F(t3, 2)             # Lemma 2.7 sizes
        conds = [
            n == 37 * k + 60 or MUT == 3,
            F(3) / min(lo_ac, lo_sb) < F(1, k + 1),    # W partly inside the four coalitions
            F(t1 + 2) / lo_sb < F(2, 3),               # case 1
            F(t1 + t2 + 2) / lo_sb < F(2, 3),          # case 2
            t1 + t2 + 2 <= lo_sb - 2,                  # |C| <= |S| - 2 -> Y in C (Lemma 2.7)
            F(t1 + 1, t1 + t2 + 2) < F(2, 3),          # case 3
            (t1 + t2 + 2) % 2 == 0 and t1 + 1 > t2 + 1,  # case 4 parity and contradiction
        ]
        if not all(conds):
            fail("2-tree stability inequality fails at k=%d: %s" % (k, conds))
    k = 4
    adj, nm = two_tree(k, 6 * k + 8, 3 * k + 4, 27 * k + 44)
    n = len(adj)
    full = (1 << n) - 1
    if not is_two_tree(adj):
        fail("not a 2-tree")
    hubs = ["a", "c", "s", "b"]
    hub_bit = {h: 1 << nm[h] for h in hubs}

    def block_bound(block):
        mask = full
        for h in hubs:
            if h not in block:
                mask &= ~hub_bit[h]
        return (1 if MUT == 5 else 2) if is_forest(adj, mask) else 4

    caps = []
    for p in set_partitions_of(hubs):
        caps.append(sum(block_bound(bl) for bl in p))
    if len(caps) != 15 or max(caps) != 10:
        fail("hub-partition cap %s" % max(caps))
    forest_single = [h for h in hubs if block_bound([h]) == 2]
    # feedback vertex number of this graph and of Hanaka's own graph (|X|=|Y|=8k, |Z|=64k)
    res = []
    for g in (adj, two_tree(k, 8 * k, 8 * k, 64 * k)[0]):
        fv = None
        for size in range(0, 4):
            for S in combinations(range(min(len(g), 4)), size):  # hubs are vertices 0..3
                mask = ((1 << len(g)) - 1) & ~sum(1 << v for v in S)
                if is_forest(g, mask):
                    fv = size
                    break
            if fv is not None:
                break
        # lower bound: two vertex-disjoint cycles a-w1-w2-a and s-z0-b-z1-s
        a_, s_, b_ = 0, 2, 3
        w1, w2 = len(g) - k, len(g) - k + 1
        zs = [v for v in range(4, len(g)) if g[v] == (1 << s_) | (1 << b_)]
        cyc = (g[a_] >> w1 & 1 and g[w1] >> w2 & 1 and g[w2] >> a_ & 1 and len(zs) >= 2)
        if fv is None or fv < 2 or not cyc:
            fail("fvs search")
        res.append(fv)
    pos_lb = Fraction(k, 2) / 10
    if pos_lb != Fraction(n - 60, 740):
        fail("2-tree PoS bound arithmetic")
    print("B 2-tree: all stability inequalities hold for even k=4..400; k=4 graph is a 2-tree "
          "(n=%d); forest single-hub blocks %s; hub-partition cap max %d over 15; "
          "feedback vertex number %d (this graph), %d (original Theorem 3.2 graph), via {a,s}"
          % (n, forest_single, max(caps), res[0], res[1]))
    return res


# ------------------------------------------------------------------ C: bounds on small graphs
def tau_star(adj):
    n = len(adj)
    E = edges_of(adj)
    best = None
    for w in product((0, 1, 2), repeat=n):   # weights in halves
        if all(w[u] + w[v] >= 2 for u, v in E):
            s = sum(w)
            if best is None or s < best:
                best = s
    return Fraction(best, 2 * (2 if MUT == 4 else 1))


def nd(adj):
    n = len(adj)
    cls = []
    for v in range(n):
        for c in cls:
            u = c[0]
            if (adj[u] & ~(1 << v)) == (adj[v] & ~(1 << u)):
                c.append(v)
                break
        else:
            cls.append([v])
    return len(cls)


def within_nd_bound(P, d, n):
    # P <= (d + sqrt(d^2 + 8 d (n-1))) / 2   <=>   2P - d <= 0  or  (2P - d)^2 <= d^2 + 8d(n-1)
    t = 2 * P - d
    return t <= 0 or t * t <= d * d + 8 * d * (n - 1)


def connected(adj):
    return len(components(adj, (1 << len(adj)) - 1)) == 1


def section_c():
    tested = 0
    worst_tau = Fraction(0)
    worst_nd = 0.0
    graphs = []
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for bits in range(1, 1 << len(pairs)):
            adj = [0] * n
            for i, (u, v) in enumerate(pairs):
                if bits >> i & 1:
                    add_edge(adj, u, v)
            if connected(adj):
                graphs.append(adj)
    rng = random.Random(20261224)
    for n in (6, 7, 8):
        cnt = 0
        while cnt < {6: 150, 7: 60, 8: 25}[n]:
            adj = [0] * n
            pdens = rng.choice((0.3, 0.5, 0.7))
            for u, v in combinations(range(n), 2):
                if rng.random() < pdens:
                    add_edge(adj, u, v)
            if connected(adj):
                graphs.append(adj)
                cnt += 1
    seen = set()
    for adj in graphs:
        key = tuple(adj)
        if key in seen:
            continue
        seen.add(key)
        opt, ne, _ = exact_pos(adj)
        P = opt / ne
        ts = tau_star(adj)
        if P > ts:
            fail("PoS > tau* on graph %s" % (adj,))
        d = nd(adj)
        if not within_nd_bound(P, d, len(adj)):
            fail("nd bound fails on graph %s" % (adj,))
        worst_tau = max(worst_tau, P / ts)
        tested += 1
    print("C small graphs: %d connected graphs (all labelled on n<=5, seeded "
          "random n=6,7,8): PoS <= tau* and nd bound hold; max PoS/tau* = %s" % (tested, worst_tau))


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    elif len(sys.argv) != 1:
        fail("usage: [--mutate N]")
    if MUT in (0, 1, 2):
        section_a()
    if MUT in (0, 3, 5):
        section_b()
    if MUT in (0, 4):
        section_c()
    print("ALL CHECKS PASS" if MUT == 0 else "MUTATION NOT DETECTED")


if __name__ == "__main__":
    main()
