#!/usr/bin/env python3
"""Independent exact checker: two-trap booby trap game on metric trees.

Model (Rostami, arXiv:2612.38048v1, Sec. 2.1 and Sec. 6.2): the defender hides two traps at
two distinct points of a metric tree; the attacker picks a connected set S and earns nu(S)
if S contains neither trap. V2 = value, Vpart2 = best guarantee of a single-partition strategy.

What this file checks (exact rational arithmetic only; no files, no network):
  A. Attack certificates.  Every attack below uses finitely many connected sets built from the
     open cells of a subdivision of the tree.  For such an attack every point of the tree is
     equivalent to one "location" (an internal vertex, a subdivision node, a leaf, or the
     interior of one cell), so the exact minimum over ALL pairs of distinct trap points is a
     minimum over pairs of locations (and over two points in the same cell).  The minimum is
     computed exactly; it is a rigorous lower bound on V2.
  B. Defense checks.  Claimed continuous defenses are evaluated exactly on rational grids of
     connected sets (a necessary check, not a proof), plus the one-dimensional reduction that
     the proofs use.
  C. Partition values on equal stars (closed-form bound), Theorem-3 constants.
Usage: python3 -I check_two_trap_independent.py      (exit code 0 iff all checks pass)
"""
import itertools
import sys
from fractions import Fraction as F

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))


# ----------------------------------------------------------------------------- tree machinery
class Tree:
    """Metric tree. edges: list of (u, v, length, density); cuts[e]: sorted interior cut points
    measured from u.  Elements: ('v', x) vertices, ('n', e, i) interior subdivision nodes,
    ('c', e, i) open cells.  Cell i of edge e spans (cut[i-1], cut[i]) with cut[-1]=0, cut[n]=len."""

    def __init__(self, edges, cuts=None):
        self.edges = edges
        self.cuts = cuts or [[] for _ in edges]
        self.bounds = []
        for e, (u, v, L, d) in enumerate(edges):
            pts = [F(0)] + [F(c) for c in self.cuts[e]] + [F(L)]
            assert all(pts[i] < pts[i + 1] for i in range(len(pts) - 1))
            self.bounds.append(pts)
        vs = set()
        for (u, v, L, d) in edges:
            vs.add(u); vs.add(v)
        self.vertices = sorted(vs)
        self.locs = [('v', x) for x in self.vertices]
        for e in range(len(edges)):
            nc = len(self.bounds[e]) - 1
            self.locs += [('n', e, i) for i in range(1, nc)]
            self.locs += [('c', e, i) for i in range(nc)]
        self.index = {l: k for k, l in enumerate(self.locs)}

    def ncell(self, e):
        return len(self.bounds[e]) - 1

    def cell_reward(self, e, i):
        u, v, L, d = self.edges[e]
        return (self.bounds[e][i + 1] - self.bounds[e][i]) * F(d)

    def run(self, e, i, j):
        """open cells i..j of edge e (and the nodes between them)."""
        els = [('c', e, k) for k in range(i, j + 1)] + [('n', e, k) for k in range(i + 1, j + 1)]
        return els

    def stub(self, e, from_u, c):
        """the first c open cells of edge e counted from endpoint u (from_u) or v."""
        n = self.ncell(e)
        if c == 0:
            return []
        return self.run(e, 0, c - 1) if from_u else self.run(e, n - c, n - 1)

    def full_edge(self, e):
        return self.run(e, 0, self.ncell(e) - 1)

    def make_set(self, elements):
        els = set(elements)
        rew = sum((self.cell_reward(x[1], x[2]) for x in els if x[0] == 'c'), F(0))
        return rew, frozenset(self.index[x] for x in els)

    def rooted(self, U, stubs):
        """U: connected set of vertices; all edges inside U are full; stubs: {edge: cells} for
        boundary edges (counted from the endpoint lying in U)."""
        U = set(U)
        els = [('v', x) for x in U]
        for e, (u, v, L, d) in enumerate(self.edges):
            if u in U and v in U:
                els += self.full_edge(e)
            elif e in stubs:
                assert (u in U) != (v in U)
                els += self.stub(e, u in U, stubs[e])
        return self.make_set(els)


def attack_guarantee(tree, attack):
    """attack: list of (prob, (reward, frozenset of loc ids)). Exact min over all trap pairs."""
    tot = F(0)
    nL = len(tree.locs)
    k1 = [F(0)] * nL
    k2 = {}
    for p, (r, s) in attack:
        w = p * r
        tot += w
        sl = sorted(s)
        for a in sl:
            k1[a] += w
        for i in range(len(sl)):
            for j in range(i + 1, len(sl)):
                key = (sl[i], sl[j])
                k2[key] = k2.get(key, F(0)) + w
    best = None
    arg = None
    for a in range(nL):
        # two points inside the same open cell (or a single location twice is not allowed for
        # vertices/nodes; for cells it is allowed): kills only what contains a
        if tree.locs[a][0] == 'c':
            v = tot - k1[a]
            if best is None or v < best:
                best, arg = v, (tree.locs[a], tree.locs[a])
        for b in range(a + 1, nL):
            v = tot - k1[a] - k1[b] + k2.get((a, b), F(0))
            if best is None or v < best:
                best, arg = v, (tree.locs[a], tree.locs[b])
    return best, arg


def star(m, cuts=None):
    return Tree([(0, i, 1, 1) for i in range(1, m + 1)], cuts)


def t32(eps, bridge_density, arm_cuts=None, bridge_cuts=None):
    """root 0, hubs 1,2,3, leaves 4..9; bridges 0-h (length eps), arms h-leaf (length 1).
    edge order: bridges e=0,1,2 ; arms e=3..8 with arms 3,4 at hub 1; 5,6 at hub 2; 7,8 at hub 3."""
    edges = [(0, h, eps, bridge_density) for h in (1, 2, 3)]
    leaf = 4
    for h in (1, 2, 3):
        for _ in range(2):
            edges.append((h, leaf, 1, 1)); leaf += 1
    cuts = (bridge_cuts or [[]] * 3) + (arm_cuts or [[]] * 6)
    return Tree(edges, cuts)


HUB_ARMS = {1: (3, 4), 2: (5, 6), 3: (7, 8)}

# ============================================================================ A. attacks
# A1. Rostami Prop. 7 attack on S6 (arm units): p=24/29 single open arm, 1-p pairs of arms + centre
T = star(6)
att = [(F(24, 29) / 6, T.make_set(T.full_edge(e))) for e in range(6)]
att += [(F(5, 29) / 15, T.rooted([0], {e: 1, f: 1})) for e, f in itertools.combinations(range(6), 2)]
g, arg = attack_guarantee(T, att)
check("A1 S6 Rostami Prop.7 attack guarantees 20/29 arm units (=10/87)", g == F(20, 29) and g / 6 == F(10, 87), f"{g}")


# A2/A3. hooked-arm attack on S_m with delta (PKG154 Thm 1(2))
def hooked(m, delta):
    T = star(m, [[delta]] * m)  # cell 0 = (0,delta), cell 1 = (delta,1)
    B = 1 + (m - 1) * delta
    p = (m - 2) * B / ((1 - delta) + (m - 2) * B)
    att = [(p / m, T.make_set(T.run(e, 1, 1))) for e in range(m)]
    for e in range(m):
        st = {f: 1 for f in range(m) if f != e}
        st[e] = 2
        att.append(((1 - p) / m, T.rooted([0], st)))
    g, arg = attack_guarantee(T, att)
    return g / m, arg


d = F(1, 20)
g4, _ = hooked(4, d)
check("A2 S4 hooked attack (delta=1/20) guarantees 1311/10400 > 1/8", g4 == F(1311, 10400) and g4 > F(1, 8), f"{g4}")
g5, _ = hooked(5, d)
check("A3 S5 hooked attack (delta=1/20) guarantees 1368/11375 > 3/25", g5 == F(1368, 11375) and g5 > F(3, 25), f"{g5}")
# best delta for the hooked family on S4 (exact scan) - shows the 1/20 choice is not optimal
best4 = max((hooked(4, F(i, 200))[0], i) for i in range(2, 30))
check("A2b S4 hooked family: best delta on grid 1/200 beats 1311/10400", best4[0] > F(1311, 10400), f"{best4[0]} at delta={best4[1]}/200 ({float(best4[0]):.6f})")


# A4. 21-set attack on T_{3,2}: arm-reward (bridges reward 0) and pure-length (bridges reward eps)
def attack21(eps, dens):
    T = t32(eps, dens)
    att = []
    for e in range(3, 9):
        att.append((F(2, 3) / 6, T.make_set(T.full_edge(e))))
    for h in (1, 2, 3):
        a, b = HUB_ARMS[h]
        att.append((F(1, 9) / 3, T.rooted([h], {a: 1, b: 1})))
    for h, k in itertools.combinations((1, 2, 3), 2):
        for a in HUB_ARMS[h]:
            for b in HUB_ARMS[k]:
                att.append((F(2, 9) / 12, T.rooted([0, h, k], {a: 1, b: 1})))
    return attack_guarantee(T, att)


g, _ = attack21(F(1), F(0))
check("A4a arm-reward T(2,2,2): 21-set attack guarantees exactly 19/27 arm units", g == F(19, 27), f"{g}")
for eps in (F(1, 10), F(1, 100), F(1, 1000)):
    g, _ = attack21(eps, F(1))
    check(f"A4b pure-length T32(eps={eps}): 21-set attack >= 19/27 arm units", g >= F(19, 27), f"{g}")

# A5. S3: 4-piece partition with pieces of length 3/4 (centre piece = [0,1/4) on every arm)
T = star(3, [[F(1, 4)]] * 3)
att = [(F(1, 4), T.make_set(T.run(e, 1, 1))) for e in range(3)]
att.append((F(1, 4), T.rooted([0], {0: 1, 1: 1, 2: 1})))
g, _ = attack_guarantee(T, att)
check("A5 S3: 4-piece partition guarantees 3/8 arm units (=1/8)", g == F(3, 8) and g / 3 == F(1, 8), f"{g}")

# A6. Large stars: merging two arms with the centre (j = m-1) beats the uniform arm partition
for m in range(7, 12):
    T = star(m)
    probs = [F(1, 2 * m - 3)] + [F(2, 2 * m - 3)] * (m - 2)  # p_i proportional to 1/s_i
    att = [(probs[0], T.rooted([0], {0: 1, 1: 1}))] + [(probs[i - 1], T.make_set(T.full_edge(i))) for i in range(2, m)]
    s = sum(p for p, _ in att)
    g, _ = attack_guarantee(T, att)
    check(f"A6 S{m}: j=m-1 partition guarantees 2(m-3)/(m(2m-3)) > (m-2)/m^2", s == 1 and g / m == F(2 * (m - 3), m * (2 * m - 3)) and g / m > F(m - 2, m * m), f"{g / m}")


# A7. Attacks found by an independent grid LP (exact rationals); certificates re-checked here.
CERTS = {'S5_GRID12': {'edges': [(0, 1, '1', '1'), (0, 2, '1', '1'), (0, 3, '1', '1'), (0, 4, '1', '1'), (0, 5, '1', '1')], 'ncell': [12, 12, 12, 12, 12], 'support': [('429/3805', ('run', 2, 0, 11)), ('429/3805', ('run', 4, 0, 11)), ('429/3805', ('run', 3, 0, 11)), ('429/3805', ('run', 1, 0, 11)), ('156/3805', ('run', 4, 1, 11)), ('156/3805', ('run', 1, 1, 11)), ('156/3805', ('run', 2, 1, 11)), ('156/3805', ('run', 0, 1, 11)), ('156/3805', ('run', 3, 1, 11)), ('429/3805', ('run', 0, 0, 11)), ('44/3805', ('U', (0,), ((0, True, 1), (1, True, 0), (2, True, 0), (3, True, 12), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 12), (2, True, 1), (3, True, 0), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 0), (2, True, 0), (3, True, 1), (4, True, 12)))), ('44/3805', ('U', (0,), ((0, True, 1), (1, True, 12), (2, True, 0), (3, True, 0), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 0), (2, True, 0), (3, True, 12), (4, True, 1)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 1), (2, True, 0), (3, True, 12), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 0), (2, True, 1), (3, True, 12), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 12), (1, True, 0), (2, True, 0), (3, True, 0), (4, True, 1)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 0), (2, True, 12), (3, True, 0), (4, True, 1)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 1), (2, True, 12), (3, True, 0), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 1), (1, True, 0), (2, True, 12), (3, True, 0), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 1), (2, True, 0), (3, True, 0), (4, True, 12)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 0), (2, True, 1), (3, True, 0), (4, True, 12)))), ('44/3805', ('U', (0,), ((0, True, 1), (1, True, 0), (2, True, 0), (3, True, 0), (4, True, 12)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 0), (2, True, 12), (3, True, 1), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 12), (2, True, 0), (3, True, 1), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 12), (1, True, 0), (2, True, 0), (3, True, 1), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 12), (1, True, 0), (2, True, 1), (3, True, 0), (4, True, 0)))), ('44/3805', ('U', (0,), ((0, True, 0), (1, True, 12), (2, True, 0), (3, True, 0), (4, True, 1)))), ('44/3805', ('U', (0,), ((0, True, 12), (1, True, 1), (2, True, 0), (3, True, 0), (4, True, 0))))]}, 'T32_EPS_1_100_GRID6': {'edges': [(0, 1, '1/100', '1'), (0, 2, '1/100', '1'), (0, 3, '1/100', '1'), (1, 4, '1', '1'), (1, 5, '1', '1'), (2, 6, '1', '1'), (2, 7, '1', '1'), (3, 8, '1', '1'), (3, 9, '1', '1')], 'ncell': [2, 2, 2, 6, 6, 6, 6, 6, 6], 'support': [('203/5463', ('U', (2,), ((1, False, 0), (5, True, 6), (6, True, 6)))), ('203/5463', ('U', (3,), ((2, False, 0), (7, True, 6), (8, True, 6)))), ('203/5463', ('U', (1,), ((0, False, 0), (3, True, 6), (4, True, 6)))), ('100/5463', ('U', (0, 1, 2), ((2, True, 2), (3, True, 0), (4, True, 6), (5, True, 0), (6, True, 6)))), ('100/5463', ('U', (0, 1, 2), ((2, True, 2), (3, True, 6), (4, True, 0), (5, True, 0), (6, True, 6)))), ('100/5463', ('U', (0, 1, 3), ((1, True, 2), (3, True, 6), (4, True, 0), (7, True, 6), (8, True, 0)))), ('203/1821', ('run', 5, 0, 5)), ('203/1821', ('run', 8, 0, 5)), ('203/1821', ('run', 7, 0, 5)), ('100/5463', ('U', (0, 1, 3), ((1, True, 2), (3, True, 0), (4, True, 6), (7, True, 6), (8, True, 0)))), ('100/5463', ('U', (0, 2, 3), ((0, True, 2), (5, True, 0), (6, True, 6), (7, True, 0), (8, True, 6)))), ('203/1821', ('run', 3, 0, 5)), ('100/5463', ('U', (0, 2, 3), ((0, True, 2), (5, True, 0), (6, True, 6), (7, True, 6), (8, True, 0)))), ('100/5463', ('U', (0, 1, 3), ((1, True, 2), (3, True, 0), (4, True, 6), (7, True, 0), (8, True, 6)))), ('203/1821', ('run', 6, 0, 5)), ('100/5463', ('U', (0, 1, 2), ((2, True, 2), (3, True, 0), (4, True, 6), (5, True, 6), (6, True, 0)))), ('100/5463', ('U', (0, 2, 3), ((0, True, 2), (5, True, 6), (6, True, 0), (7, True, 6), (8, True, 0)))), ('100/5463', ('U', (0, 1, 2), ((2, True, 2), (3, True, 6), (4, True, 0), (5, True, 6), (6, True, 0)))), ('203/1821', ('run', 4, 0, 5)), ('100/5463', ('U', (0, 1, 3), ((1, True, 2), (3, True, 6), (4, True, 0), (7, True, 0), (8, True, 6)))), ('100/5463', ('U', (0, 2, 3), ((0, True, 2), (5, True, 6), (6, True, 0), (7, True, 0), (8, True, 6))))]}}


def run_cert(c):
    edges = [(u, v, F(L), F(d)) for (u, v, L, d) in c['edges']]
    cuts = [[F(L) * k / n for k in range(1, n)] for (u, v, L, d), n in zip(edges, c['ncell'])]
    T = Tree(edges, cuts)
    att = []
    for p, desc in c['support']:
        if desc[0] == 'run':
            att.append((F(p), T.make_set(T.run(desc[1], desc[2], desc[3]))))
        else:
            att.append((F(p), T.rooted(desc[1], {e: cnt for (e, fu, cnt) in desc[2]})))
    assert sum(F(p) for p, _ in c['support']) == 1
    W = sum(L * d for (u, v, L, d) in edges)
    g, arg = attack_guarantee(T, att)
    return g, W


g, W = run_cert(CERTS['S5_GRID12'])
check("A7a S5 grid-LP attack: exact guarantee 2288/19025 > 3/25 (normalized)", g / W == F(2288, 19025) and g / W > F(3, 25), f"{g / W}")
g, W = run_cert(CERTS['T32_EPS_1_100_GRID6'])
check("A7b pure-length T32(1/100) grid-LP attack: 3857/5463 arm units > 19/27", g == F(3857, 5463) and g > F(19, 27), f"{g} arm units, normalized {g / W}")

# ============================================================================ B. defenses
# B1. S6 compressed uniform defense (PKG154 Thm 1(1)): 4/29 (centre, Unif[0,L] on a uniform arm),
# 25/29 (two distinct arms, independent Unif[0,L]), L = 9/20.  Target 20/29 arm units.
L = F(9, 20)


def y(a, L):  # P(Unif[0,L] > a)
    return max(F(0), 1 - a / L)


grid = [F(i, 20) for i in range(21)]  # contains 9/20
best = F(0)
for a in itertools.combinations_with_replacement(grid, 6):
    s = sum(a)
    if s == 0:
        continue
    ys = [y(x, L) for x in a]
    e2 = sum(ys[i] * ys[j] for i in range(6) for j in range(i + 1, 6))
    val = s * F(25, 29) / 15 * e2
    if val > best:
        best, barg = val, a
# single-arm intervals [x, z]: one trap at most per arm, marginal 9/29 uniform on [0, L]
q = F(9, 29)
gi = [F(i, 200) for i in range(201)]
for i in range(201):
    for j in range(i, 201):
        x, z = gi[i], gi[j]
        hit = q * (min(z, L) - min(x, L)) / L
        val = (z - x) * (1 - hit)
        if val > best:
            best, barg = val, (x, z)
check("B1 S6 compressed-uniform defense: max over grid 1/20 (centre sets, 6 arms) and arm intervals = 20/29",
      best == F(20, 29), f"{best} at {tuple(str(t) for t in barg)}")
# 1-D reduction used in the proof: k arms full, the others equal a < L (Schur-concavity of e2)
ok = True
mx = F(0)
for k in range(0, 7):
    mp = 6 - k
    for i in range(0, 451):
        a = L * F(i, 450)
        val = (k + mp * a) * F(mp * (mp - 1), 2) * y(a, L) ** 2 * F(5, 87)
        mx = max(mx, val)
        if val > F(20, 29):
            ok = False
check("B1b S6 one-dimensional reduction <= 20/29 (k full arms, equal stubs)", ok and mx == F(20, 29), f"{mx}")

# B2. S3 antithetic defense: (U, 1-U), U~Unif[0,1], on an ordered pair of distinct arms.
best = F(0)
g48 = [F(i, 48) for i in range(49)]
for a in itertools.combinations_with_replacement(g48, 3):
    s = sum(a)
    pr = sum(max(F(0), 1 - a[i] - a[j]) for i, j in itertools.combinations(range(3), 2)) / 3
    best = max(best, s * pr)
for i in range(49):
    for j in range(i, 49):
        x, z = g48[i], g48[j]
        best = max(best, (z - x) * (1 - F(2, 3) * (z - x)))
check("B2 S3 antithetic defense: max over grid 1/48 = 3/8 arm units", best == F(3, 8), f"{best}")

# B3. arm-reward T(2,2,2) defense (PKG154 Thm 2(2b) with eps = 0): weights 1/18 (root, arm),
# 1/6 (hub i, arm at hub j != i), 7/9 (two arms at different hubs), arm traps Unif[0, 8/19] from hub.
L3 = F(8, 19)
pats = []
for arm in range(3, 9):
    pats.append((F(1, 18) / 6, ('v', 0), (arm,)))
for h in (1, 2, 3):
    for k in (1, 2, 3):
        if k != h:
            for arm in HUB_ARMS[k]:
                pats.append((F(1, 6) / 12, ('v', h), (arm,)))
for h, k in itertools.combinations((1, 2, 3), 2):
    for a in HUB_ARMS[h]:
        for b in HUB_ARMS[k]:
            pats.append((F(7, 9) / 12, None, (a, b)))
check("B3a T(2,2,2) defense probabilities sum to 1, arm marginal 8/27",
      sum(p for p, _, _ in pats) == 1 and sum(p for p, pt, arms in pats if 3 in arms) == F(8, 27), "")

gstep = [F(i, 38) for i in range(39)]  # contains 8/19 = 16/38
ys3 = {x: y(x, L3) for x in gstep}


def t222_val(root, hubs, st):
    surv = F(0)
    for p, pt, arms in pats:
        if pt is not None and ((pt[1] == 0 and root) or (pt[1] != 0 and pt[1] in hubs)):
            continue
        pp = p
        for a in arms:
            if a in st:
                pp *= ys3[st[a]]
        surv += pp
    return sum(st.values()) * surv


best = F(0)
pairs_h = list(itertools.combinations_with_replacement(gstep, 2))
for root, hubs in [(False, (1,)), (True, (1,)), (True, (1, 2))]:
    arms = [a for h in hubs for a in HUB_ARMS[h]]
    for combo in itertools.product(pairs_h, repeat=len(hubs)):
        st = {}
        for h, pr in zip(hubs, combo):
            st[HUB_ARMS[h][0]], st[HUB_ARMS[h][1]] = pr
        v = t222_val(root, hubs, st)
        if v > best:
            best, barg = v, (root, hubs, tuple(str(t) for t in combo))
# root + three hubs on the coarser grid 1/19 (still contains 8/19)
coarse = [F(i, 19) for i in range(20)]
for x in coarse:
    ys3.setdefault(x, y(x, L3))
pairs_c = list(itertools.combinations_with_replacement(coarse, 2))
for c1, c2, c3 in itertools.combinations_with_replacement(range(len(pairs_c)), 3):
    st = {}
    for h, idx in zip((1, 2, 3), (c1, c2, c3)):
        st[HUB_ARMS[h][0]], st[HUB_ARMS[h][1]] = pairs_c[idx]
    v = t222_val(True, (1, 2, 3), st)
    if v > best:
        best, barg = v, (True, (1, 2, 3), (c1, c2, c3))
# arm intervals
for i in range(39):
    for j in range(i, 39):
        x, z = gstep[i], gstep[j]
        hit = F(8, 27) * (min(z, L3) - min(x, L3)) / L3
        v = (z - x) * (1 - hit)
        if v > best:
            best, barg = v, ('interval', str(x), str(z))
check("B3b arm-reward T(2,2,2) defense: max over grids = 19/27 arm units", best == F(19, 27), f"{best} at {barg}")

# ============================================================================ C. partitions, constants


def star_vpart_bound(m):
    """upper bound on Vpart2(S_m) in arm units: for j <= m at most one part meets the centre,
    the other j-1 parts have length <= 1 (Rostami Prop.7 argument); for all j, Cauchy-Schwarz."""
    best = F(0)
    for j in range(3, 4 * m + 4):
        bound = F(m * (j - 2), j * j)
        if j <= m:
            bound = min(bound, F(j - 2) / (j - 1 + F(1, m - j + 1)))
        best = max(best, bound)
    return best


for m, want in [(3, F(1, 8)), (4, F(1, 8)), (5, F(3, 25)), (6, F(1, 9))]:
    check(f"C1 Vpart2(S{m}) upper bound = {want} (attained by A5 / arm partition)", star_vpart_bound(m) / m == want, f"{star_vpart_bound(m) / m}")

for k, want in [(2, F(19, 42)), (3, F(175, 552)), (4, F(2101, 8660))]:
    u = F(k ** k, (k + 1) ** (k + 1))
    b = (1 - k * u) / (k - (k * k - 1) * u)
    check(f"C2 Theorem-3 constant k={k}", b == want and b > F(1, k + 1), f"{b}")

# Theorem 1(3) ratio threshold: 2m(m-3)/((m-1)(2m-3)) > 29/30 first holds at m = 20 (not 21)
first = min(m for m in range(7, 100) if F(2 * m * (m - 3), (m - 1) * (2 * m - 3)) > F(29, 30))
check("C3 Thm 1(3): ratio bound exceeds 29/30 from m = 20 on (report says m >= 21)", first == 20, f"first m = {first}")

# ---------------------------------------------------------------------------- report
npass = sum(1 for _, ok, _ in RESULTS if ok)
for name, ok, det in RESULTS:
    print(("PASS " if ok else "FAIL ") + name + (("  [" + det + "]") if det else ""))
print(f"{npass}/{len(RESULTS)} checks passed")
sys.exit(0 if npass == len(RESULTS) else 1)
