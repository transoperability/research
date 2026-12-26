#!/usr/bin/env python3
"""Independent exact checks for random elements of colored rook monoids, the
symplectic Renner monoid and the hyperoctahedral group (context: Diaconis and
Lindroth, arXiv:2612.29719v1, open problem on p. 6).

A  Colored rook monoid R_n^(m) (partial monomial n x n matrices with entries in
   the m-th roots of unity), enumerated for n <= 4, m = 2, 3: rank counts
   C(n,r)^2 r! m^r; tail P(N >= j) = m^j n! |R_{n-j}| / ((n-j)! |R_n|) for the
   number N of vertices on cycles; cycle counts equal across monodromy classes.
B  Mean recurrence mu_n = m n^2 / (2mn + 1 - m - m mu_{n-1}) and the variance
   identity, exactly (n <= 60, m = 1..5); square-root brackets for m = 2 and
   m = 4, exactly for n <= 300; numerical O(1) terms of mean and variance at
   n = 200000 (high-precision decimals; numerical evidence only).
C  Symplectic Renner monoid (Koo-Li, arXiv:2610.05396, Definition 2.6), from
   the definition for n <= 4: order sum 4^r C(n,r)^2 r! + 2^n n!, no ranks in
   (n, 2n), units = 2^n n! and commute with theta; tail of the number of cycle
   vertices on the singular part = 2^j (n)_j |R_{n-j}^(4)| / |R_n^(4)|.
D  Hyperoctahedral group: Coxeter length by breadth-first search on the
   generators equals inv - (sum of negative entries); length generating
   function prod [2k]_q, mean r^2/2, variance r(4r^2+6r-1)/36 (r <= 5).
Usage: python3 check_independent_renner_rank.py [--mutate 1|2|3|4]
"""
import sys
from fractions import Fraction as Fr
from decimal import Decimal as Dc, getcontext
from itertools import permutations, combinations, product
from math import comb, factorial

args = sys.argv[1:]
MUT = 0
if args:
    if len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3", "4"):
        MUT = int(args[1])
    else:
        print("usage: [--mutate 1|2|3|4]")
        sys.exit(2)
FAIL = []


def need(c, msg):
    if not c:
        FAIL.append(msg)


def colored_total(n, m):
    return sum(comb(n, r) ** 2 * factorial(r) * m ** r for r in range(n + 1))


def partial_injections(n):
    """All injective partial maps on range(n) as dicts."""
    for r in range(n + 1):
        for dom in combinations(range(n), r):
            for img in permutations(range(n), r):
                yield dict(zip(dom, img))


def cycle_vertices(f):
    """Vertices of the functional digraph of f lying on cycles."""
    on = set()
    for s in f:
        x, seen = s, []
        while x in f and x not in seen:
            seen.append(x)
            x = f[x]
        if x == s:
            on.update(seen)
    return on


# ---------------- A ----------------
for m in (2, 3):
    for n in range(1, 5):
        tot = colored_total(n, m)
        rank_ct = [0] * (n + 1)
        ncount = [0] * (n + 1)
        mono = {}
        elems = 0
        for f in partial_injections(n):
            for cols in product(range(m), repeat=len(f)):
                elems += 1
                col = dict(zip(sorted(f), cols))
                rank_ct[len(f)] += 1
                cyc = cycle_vertices(f)
                ncount[len(cyc)] += 1
                # cycles and their monodromy (sum of colours mod m)
                done = set()
                for s in sorted(cyc):
                    if s in done:
                        continue
                    x, g, L = s, 0, 0
                    while True:
                        done.add(x); g = (g + col[x]) % m; L += 1; x = f[x]
                        if x == s:
                            break
                    mono[(L, g)] = mono.get((L, g), 0) + 1
        need(elems == tot, "A total m=%d n=%d" % (m, n))
        need(rank_ct == [comb(n, r) ** 2 * factorial(r) * m ** r for r in range(n + 1)], "A ranks")
        for j in range(n + 1):
            lhs = Fr(sum(ncount[j:]), tot)
            rhs = Fr(m ** j * factorial(n) * colored_total(n - j, m), factorial(n - j) * tot)
            need(lhs == rhs, "A tail m=%d n=%d j=%d" % (m, n, j))
        for L in range(1, n + 1):
            vals = [mono.get((L, g), 0) for g in range(m)]
            need(len(set(vals)) == 1, "A monodromy symmetry m=%d n=%d L=%d" % (m, n, L))
print("A: colored rook monoids m=2,3, n<=4: rank counts, cycle-vertex tail, monodromy symmetry checked")

# ---------------- B ----------------
for m in range(1, 6):
    mu = Fr(0)
    for n in range(1, 61):
        mu = Fr(m * n * n) / ((2 * m * n + 1 - m) - m * mu)
        a = [comb(n, r) ** 2 * factorial(r) * m ** r for r in range(n + 1)]
        S = sum(a)
        E1 = Fr(sum(r * x for r, x in enumerate(a)), S)
        E2 = Fr(sum(r * r * x for r, x in enumerate(a)), S)
        need(mu == E1, "B mean m=%d n=%d" % (m, n))
        var = E2 - E1 * E1
        need(var == -(E1 - n - Fr(1, 2 * m)) ** 2 + Fr(n, m) + Fr(1, 4 * m * m), "B var m=%d n=%d" % (m, n))


def sq_le(x, y):
    """sqrt(x) <= y for rationals x >= 0."""
    return y >= 0 and x <= y * y


for m, c, lo_shift, hi_shift in ((2, Fr(1, 2), 1, 0), (4, Fr(3, 8), 1, Fr(-1, 2))):
    mu = Fr(0)
    for n in range(1, 301):
        mu = Fr(m * n * n) / ((2 * m * n + 1 - m) - m * mu)
        gap = n + c - mu        # bracket: sqrt((n+hi_shift)/m) <= gap <= sqrt((n+lo_shift)/m)
        need(sq_le(Fr(n + hi_shift, m), gap), "B upper bracket m=%d n=%d" % (m, n))
        need(gap * gap <= Fr(n + lo_shift, m), "B lower bracket m=%d n=%d" % (m, n))
print("B: mean recurrence and variance identity exact (m<=5, n<=60); brackets for m=2,4 exact for n<=300")

getcontext().prec = 50
NB = 200000
for m in (1, 2, 4):
    mu = Dc(0)
    for n in range(1, NB + 1):
        mu = Dc(m * n * n) / (Dc(2 * m * n + 1 - m) - m * mu)
    s = (Dc(NB) / m).sqrt()
    var = -(mu - NB - Dc(1) / (2 * m)) ** 2 + Dc(NB) / m + Dc(1) / (4 * m * m)
    mean_c = float(mu - NB + s)
    var_c = float(var - s / 2)
    claimed = (4 - m * m) / (16 * m * m)
    target = claimed if MUT == 2 else -1 / (2 * m)
    need(abs(mean_c - (m + 2) / (4 * m)) < 0.003, "B mean constant m=%d" % m)
    need(abs(var_c - target) < 0.003, "B variance constant m=%d: %.5f vs %.5f" % (m, var_c, target))
    print("B: m=%d n=%d: mean - (n - sqrt(n/m)) = %.5f [(m+2)/(4m) = %.5f]; var - sqrt(n/m)/2 = %.5f "
          "[-1/(2m) = %.5f; value (4-m^2)/(16m^2) = %.5f]" % (m, NB, mean_c, (m + 2) / (4 * m), var_c,
                                                           -1 / (2 * m), claimed))

# ---------------- C ----------------
def admissible(S, n):
    S = set(S)
    if len(S) == 2 * n:
        return True
    return all((2 * n - 1 - i) not in S for i in S)


for n in range(1, 5):
    N2 = 2 * n
    th = lambda i: N2 - 1 - i
    adm_proper = [set(c) for r in range(n + 1) for c in combinations(range(N2), r) if admissible(c, n)]
    rank_ct = [0] * (N2 + 1)
    units = 0
    commute = 0
    sing = 0
    ncyc = [0] * (n + 1)
    for f in partial_injections(N2):
        D = set(f)
        if not admissible(D, n):
            continue
        ok = True
        for I in adm_proper:
            if I <= D and not admissible({f[i] for i in I}, n):
                ok = False
                break
        if ok and len(D) == N2:
            ok = admissible(set(f.values()), n)
        if not ok:
            continue
        rank_ct[len(f)] += 1
        if len(f) == N2:
            units += 1
            commute += all(f[th(i)] == th(f[i]) for i in range(N2))
        else:
            sing += 1
            ncyc[len(cycle_vertices(f))] += 1
    order = sum(rank_ct)
    formula = sum(4 ** r * comb(n, r) ** 2 * factorial(r) for r in range(n + 1)) + 2 ** n * factorial(n)
    if MUT == 1:
        formula -= 2 ** n * factorial(n)
    need(order == formula, "C order n=%d: %d vs %d" % (n, order, formula))
    need(all(rank_ct[r] == 0 for r in range(n + 1, N2)), "C rank gap n=%d" % n)
    need(units == commute == 2 ** n * factorial(n), "C units n=%d" % n)
    need(sing == colored_total(n, 4), "C singular part n=%d" % n)
    base = 4 if MUT == 3 else 2
    for j in range(n + 1):
        lhs = Fr(sum(ncyc[j:]), sing)
        rhs = Fr(base ** j * (factorial(n) // factorial(n - j)) * colored_total(n - j, 4), colored_total(n, 4))
        need(lhs == rhs, "C tail n=%d j=%d" % (n, j))
    need(Fr(units, order) < Fr(1, 2 ** n), "C unit probability n=%d" % n)
    if n >= 2:
        an = 4 ** n * factorial(n)
        need(0 < an * rank_ct[N2] and rank_ct[n + 1] == 0, "C Newton n=%d" % n)
    print("C: n=%d: order %d = sum 4^r C(n,r)^2 r! + 2^n n!; ranks %s; units %d; tail of cycle vertices checked"
          % (n, order, rank_ct, units))

# limit of P(no cycle vertex) on the singular part, from the exact tail
for n in (50, 200):
    p0 = 1 - Fr(2 * n * colored_total(n - 1, 4), colored_total(n, 4))
    print("C: n=%d: P(no cycle) on singular part = %.6f" % (n, float(p0)))

# ---------------- D ----------------
def bfs_lengths(r):
    start = tuple(range(1, r + 1))
    dist = {start: 0}
    q = [start]
    for w in q:
        gens = [(-w[0],) + w[1:]] + [w[:i] + (w[i + 1], w[i]) + w[i + 2:] for i in range(r - 1)]
        for v in gens:
            if v not in dist:
                dist[v] = dist[w] + 1
                q.append(v)
    return dist


for r in range(1, 6):
    dist = bfs_lengths(r)
    need(len(dist) == 2 ** r * factorial(r), "D order r=%d" % r)
    for w, d in dist.items():
        inv = sum(1 for i in range(r) for j in range(i + 1, r) if w[i] > w[j])
        need(d == inv - sum(x for x in w if x < 0), "D length formula r=%d" % r)
    gf = [1]
    for k in range(1, r + 1):
        new = [0] * (len(gf) + 2 * k - 1)
        for i, c in enumerate(gf):
            for t in range(2 * k):
                new[i + t] += c
        gf = new
    counts = [0] * len(gf)
    for d in dist.values():
        counts[d] += 1
    need(counts == gf, "D generating function r=%d" % r)
    tot = len(dist)
    mean = Fr(sum(dist.values()), tot)
    var = Fr(sum(d * d for d in dist.values()), tot) - mean * mean
    vf = Fr(r * (4 * r * r + 6 * r + (1 if MUT == 4 else -1)), 36)
    need(mean == Fr(r * r, 2) and var == vf, "D moments r=%d" % r)
print("D: W(B_r), r<=5: BFS length = inv - sum(negatives); generating function prod [2k]_q; mean r^2/2; variance r(4r^2+6r-1)/36")

if FAIL:
    print("FAIL (%d): %s" % (len(FAIL), "; ".join(FAIL[:6])))
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
