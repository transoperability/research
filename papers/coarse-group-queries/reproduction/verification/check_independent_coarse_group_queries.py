#!/usr/bin/env python3
"""Independent finite checks for coarse random-query questions on group tables.

Context: P. Balister, F. Illingworth, A. Scott, Y. Tamitegama, "Reconstructing
Groups", arXiv:2612.23357v1, Section 6, Problem 25 (PDF p. 23).

Part A  square roots: max over g != 1 of #{h : h^2 = g} / |G| <= 3/4 on a
        suite of groups, equality exactly for Q8 x C2^k; <= 1/2 for abelian.
        (Known in general: Hart and McVeagh, Int. J. Group Theory 9 (2020),
        Cor. 3.8 and Thm. 3.11.)
Part B  greedy injective embedding of random linear 3-uniform Berge forests
        into every group of the suite of order n with 24m + 8 < n (16m + 8 < n
        for connected ones); exact probability that m = 2 uniform queries do
        not form a simple linear Berge forest, against 3m/n + 9m^2/(n(n-6m)).
Part C  non-commuting probability >= 3/8 for non-abelian groups (Gustafson
        1973), equality cases.
Part D  maximum table agreement over all bijections between non-isomorphic
        groups of order 8 (3/4 for 2-groups: Drapal 2000), direct-product
        lift to C4 x C2 x Ck versus D8 x Ck, and the 2-edge output-star
        injective embedding counts for the five groups of order 8.
Part E  arithmetic of the two-phase query bound (constants 24, 997/6000,
        173/900, ln(100/81) > 21/100, 16 - 80*21/100 < 0).

Exit 0 if all pass, 1 otherwise. --mutate N (1..4) injects a known error.
Imports: math, fractions, itertools, sys only.
"""
import math
import sys
from fractions import Fraction as Fr
from itertools import permutations


def parse(argv):
    if not argv:
        return 0
    if len(argv) == 2 and argv[0] == "--mutate" and argv[1] in ("1", "2", "3", "4"):
        return int(argv[1])
    sys.stdout.write("bad arguments\n")
    sys.exit(2)


MUT = parse(sys.argv[1:])
FAILS = []


def check(name, ok, info=""):
    sys.stdout.write(("PASS " if ok else "FAIL ") + name + ((" " + info) if info else "") + "\n")
    if not ok:
        FAILS.append(name)


# ---------------- groups as (elements, mul) -> table ----------------
def table(elems, mul):
    idx = {e: i for i, e in enumerate(elems)}
    t = [[idx[mul(a, b)] for b in elems] for a in elems]
    return t


def cyclic(n):
    return table(list(range(n)), lambda a, b: (a + b) % n)


def metacyclic(m, r):
    # C_m semidirect C_2, b a b^-1 = a^r, b^2 = 1
    el = [(i, e) for e in (0, 1) for i in range(m)]
    return table(el, lambda x, y: ((x[0] + (r ** x[1]) * y[0]) % m, (x[1] + y[1]) % 2))


def dicyclic(k):
    # order 4k: a^(2k) = 1, b^2 = a^k, b a b^-1 = a^-1
    m = 2 * k
    el = [(i, e) for e in (0, 1) for i in range(m)]

    def mul(x, y):
        i, e = x
        j, f = y
        if e == 0:
            return ((i + j) % m, f)
        if f == 0:
            return ((i - j) % m, 1)
        return ((i - j + k) % m, 0)
    return table(el, mul)


def c4_semi_c4():
    el = [(i, j) for i in range(4) for j in range(4)]
    return table(el, lambda x, y: ((x[0] + (-1) ** x[1] * y[0]) % 4, (x[1] + y[1]) % 4))


def perm_group(deg, only_even):
    el = []
    for p in permutations(range(deg)):
        inv = sum(1 for i in range(deg) for j in range(i + 1, deg) if p[i] > p[j])
        if not only_even or inv % 2 == 0:
            el.append(p)
    return table(el, lambda a, b: tuple(a[b[i]] for i in range(deg)))


def direct(t1, t2):
    n1, n2 = len(t1), len(t2)
    return [[t1[a // n2][b // n2] * n2 + t2[a % n2][b % n2] for b in range(n1 * n2)] for a in range(n1 * n2)]


def identity(t):
    for e in range(len(t)):
        if all(t[e][x] == x for x in range(len(t))):
            return e
    raise ValueError("no identity")


def is_group(t):
    n = len(t)
    e = identity(t)
    for a in range(n):
        if sorted(t[a]) != list(range(n)):
            return False
    for a in range(n):
        for b in range(n):
            ab = t[a][b]
            for c in range(n):
                if t[ab][c] != t[a][t[b][c]]:
                    return False
    return e is not None


def abelian(t):
    n = len(t)
    return all(t[a][b] == t[b][a] for a in range(n) for b in range(n))


C2 = cyclic(2)


def c2pow(k):
    t = [[0]]
    for _ in range(k):
        t = direct(t, C2)
    return t


Q8 = dicyclic(2)
D8 = metacyclic(4, 3)
suite = {
    "C8": cyclic(8), "C4xC2": direct(cyclic(4), C2), "C2^3": c2pow(3), "D8": D8, "Q8": Q8,
    "C12": cyclic(12), "D12": metacyclic(6, 5), "Dic12": dicyclic(3), "A4": perm_group(4, True),
    "C16": cyclic(16), "C4xC4": direct(cyclic(4), cyclic(4)), "C2^4": c2pow(4), "D16": metacyclic(8, 7),
    "Q16": dicyclic(4), "SD16": metacyclic(8, 3), "M16": metacyclic(8, 5), "C4:C4": c4_semi_c4(),
    "Q8xC2": direct(Q8, C2), "D8xC2": direct(D8, C2), "C4xC2xC2": direct(direct(cyclic(4), C2), C2),
    "S3": metacyclic(3, 2), "S4": perm_group(4, False), "Q24": dicyclic(6), "Q8xC2^2": direct(Q8, c2pow(2)),
    "Q8xC3": direct(Q8, cyclic(3)), "D8xC3": direct(D8, cyclic(3)), "Q8xC2^3": direct(Q8, c2pow(3)),
    "D8xC2^3": direct(D8, c2pow(3)), "C4xC2^4": direct(cyclic(4), c2pow(4)), "C64": cyclic(64),
    "D64": metacyclic(32, 31), "Q64": dicyclic(16), "S4xC2": direct(perm_group(4, False), C2),
    "Q8xC6": direct(Q8, cyclic(6)), "Dic12xC4": direct(dicyclic(3), cyclic(4)),
}
small = {k: v for k, v in suite.items() if len(v) <= 24}
check("A0 group axioms on the suite", all(is_group(t) for t in small.values()), "groups=" + str(len(suite)))

# ---------------- Part A ----------------
def rho2(t):
    n = len(t)
    e = identity(t)
    cnt = [0] * n
    for h in range(n):
        cnt[t[h][h]] += 1
    return Fr(max(cnt[g] for g in range(n) if g != e), n)


okA = True
info = []
bound = Fr(3, 4) if MUT != 1 else Fr(2, 3)
for name, t in suite.items():
    r = rho2(t)
    is_q8e = name in ("Q8", "Q8xC2", "Q8xC2^2", "Q8xC2^3")
    if r > bound or (r == Fr(3, 4)) != is_q8e:
        okA = False
    if abelian(t) and r > Fr(1, 2):
        okA = False
    if name in ("Q8", "Q16", "Q24", "C4xC2", "D8"):
        info.append(name + "=" + str(r))
check("A1 square-root proportion <= 3/4, equality only Q8 x C2^k; abelian <= 1/2", okA, " ".join(info))

# ---------------- Part B ----------------
class Rng:
    def __init__(self, s):
        self.s = s

    def next(self, k):
        self.s = (6364136223846793005 * self.s + 1442695040888963407) % (1 << 64)
        return (self.s >> 33) % k


def random_forest(m, nv_cap, rng, connected):
    # build a linear Berge forest edge by edge: new edge meets the current
    # vertex set in at most one vertex (and in exactly one if connected)
    edges = []
    nv = 0
    for i in range(m):
        if connected and i > 0:
            attach = True
        else:
            attach = nv > 0 and rng.next(2) == 1
        if attach:
            v = rng.next(nv)
            pos = rng.next(3)
            new = [nv, nv + 1]
            nv += 2
            tri = new[:]
            tri.insert(pos, v)
        else:
            tri = [nv, nv + 1, nv + 2]
            nv += 3
        edges.append(tuple(tri))
    return nv, edges


def embed(nv, edges, t):
    n = len(t)
    e = identity(t)
    inv = [0] * n
    for a in range(n):
        for b in range(n):
            if t[a][b] == e:
                inv[a] = b
    phi = {}
    used = {e}
    for (a, b, c) in edges:
        placed = [v for v in (a, b, c) if v in phi]
        ok = False
        if not placed:
            for x in range(n):
                if x in used:
                    continue
                for y in range(n):
                    if y in used or y == x:
                        continue
                    z = t[x][y]
                    if z in used or z in (x, y):
                        continue
                    phi[a], phi[b], phi[c] = x, y, z
                    ok = True
                    break
                if ok:
                    break
        else:
            v = placed[0]
            g = phi[v]
            for w in range(n):
                if v == a:
                    x, y = g, w
                    z = t[x][y]
                elif v == b:
                    x, y = w, g
                    z = t[x][y]
                else:
                    x, z = w, g
                    y = t[inv[x]][z]
                vals = {a: x, b: y, c: z}
                new = [vals[u] for u in (a, b, c) if u != v]
                if any(q in used for q in new) or len(set((x, y, z))) < 3:
                    continue
                phi[a], phi[b], phi[c] = x, y, z
                ok = True
                break
        if not ok:
            return False
        used.update(phi[u] for u in (a, b, c))
    vals = list(phi.values())
    return len(set(vals)) == len(vals) and all(t[phi[a]][phi[b]] == phi[c] for (a, b, c) in edges)


big = {k: v for k, v in suite.items() if len(v) >= 48}
okB1 = True
tries = 0
rng = Rng(12345)
for name, t in big.items():
    n = len(t)
    for connected, coef in ((False, 24), (True, 16)):
        m = (n - 9) // coef
        for _ in range(6):
            nv, edges = random_forest(m, n, rng, connected)
            tries += 1
            if not embed(nv, edges, t):
                okB1 = False
check("B1 greedy injective embedding of linear Berge forests (24m+8<n, connected 16m+8<n)", okB1,
      "groups=" + ",".join(big) + " forests=" + str(tries))


def simple_linear_forest(qs, n):
    parent = list(range(n + len(qs)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for idx, (i, j, k) in enumerate(qs):
        if len({i, j, k}) < 3:
            return False
        node = n + idx
        for v in (i, j, k):
            a, b = find(v), find(node)
            if a == b:
                return False
            parent[a] = b
    return True


okB2 = True
infoB = []
for name in ("C16", "Q8xC2", "D16", "C2^4", "SD16", "C4:C4"):
    t = suite[name]
    n = len(t)
    m = 2
    pairs = [(i, j, t[i][j]) for i in range(n) for j in range(n)]
    bad = 0
    for q1 in pairs:
        for q2 in pairs:
            if not simple_linear_forest([q1, q2], n):
                bad += 1
    p = Fr(bad, n ** 4)
    bnd = Fr(3 * m, n) + Fr(9 * m * m, n * (n - 6 * m))
    if p > bnd:
        okB2 = False
    infoB.append("%s:%.4f<=%.4f" % (name, float(p), float(bnd)))
check("B2 exact P(2 queries not a simple linear Berge forest) <= 3m/n + 9m^2/(n(n-6m))", okB2, " ".join(infoB))

# ---------------- Part C ----------------
okC = True
eqC = []
gbound = Fr(3, 8) if MUT != 3 else Fr(2, 5)
for name, t in suite.items():
    if abelian(t):
        continue
    n = len(t)
    pnc = Fr(sum(1 for a in range(n) for b in range(n) if t[a][b] != t[b][a]), n * n)
    if pnc < gbound:
        okC = False
    if pnc == Fr(3, 8):
        eqC.append(name)
check("C1 non-commuting probability >= 3/8 (Gustafson)", okC, "equality: " + ",".join(eqC))

# ---------------- Part D ----------------
order8 = ["C8", "C4xC2", "C2^3", "D8", "Q8"]


def max_agreement(t1, t2):
    n = len(t1)
    best = 0
    arg = None
    for p in permutations(range(n)):
        s = 0
        for a in range(n):
            pa = p[a]
            row1 = t1[a]
            row2 = t2[pa]
            for b in range(n):
                if p[row1[b]] == row2[p[b]]:
                    s += 1
        if s > best:
            best, arg = s, p
    return best, arg


okD1 = True
agree = {}
for i in range(5):
    for j in range(i + 1, 5):
        a, p = max_agreement(suite[order8[i]], suite[order8[j]])
        agree[(order8[i], order8[j])] = (a, p)
        if a > 48:
            okD1 = False
best_cd = agree[("C4xC2", "D8")][0]
if MUT == 4:
    okD1 = okD1 and best_cd >= 50
check("D1 max agreement over all bijections, non-isomorphic order 8, <= 48/64 (Drapal 2000)", okD1,
      " ".join("%s-%s:%d" % (k[0], k[1], v[0]) for k, v in agree.items()))

p8 = agree[("C4xC2", "D8")][1]
okD2 = best_cd == 48
for k in (2, 3):
    A = direct(suite["C4xC2"], cyclic(k))
    H = direct(D8, cyclic(k))
    n = 8 * k
    f = [p8[x // k] * k + (x % k) for x in range(n)]
    s = sum(1 for a in range(n) for b in range(n) if f[A[a][b]] == H[f[a]][f[b]])
    if s * 4 != 3 * n * n:
        okD2 = False
check("D2 C4 x C2 x Ck vs D8 x Ck: lifted bijection agrees on exactly 3/4 n^2 (k = 2, 3)", okD2)


def star2(t):
    n = len(t)
    tot = 0
    for c in range(n):
        pr = [(a, b) for a in range(n) for b in range(n) if t[a][b] == c and len({a, b, c}) == 3]
        for (a1, b1) in pr:
            for (a2, b2) in pr:
                if len({a1, b1, a2, b2, c}) == 5:
                    tot += 1
    return tot


vals = [star2(suite[g]) for g in order8]
okD3 = vals == [144, 152, 168, 128, 144]
sep = len(set(vals)) == 5
if MUT == 2:
    okD3 = okD3 and sep
check("D3 2-edge output-star counts C8,C4xC2,C2^3,D8,Q8 = 144,152,168,128,144", okD3,
      "all five distinct: " + str(sep))

# ---------------- Part E ----------------
okE = (Fr(16) * 3 / 2 == 24
       and (1 - math.exp(-6)) / 6 > 997 / 6000
       and Fr(3, 4) * 24 * Fr(997, 6000) == Fr(2991, 1000)
       and Fr(2, 9) - Fr(3, 100) == Fr(173, 900) > Fr(19, 100)
       and -math.log(Fr(81, 100)) > 0.21
       and Fr(19, 100) + Fr(19, 100) ** 2 / 2 + Fr(19, 100) ** 3 / 3 == Fr(631009, 3000000)
       and 16 - 80 * Fr(21, 100) < 0)
check("E1 two-phase constants", okE, "s0 <= n needs ln n >= 256 (n >= e^256)")

sys.stdout.write("RESULT " + ("ALL PASS" if not FAILS else "FAILED: " + ",".join(FAILS)) + "\n")
sys.exit(0 if not FAILS else 1)
