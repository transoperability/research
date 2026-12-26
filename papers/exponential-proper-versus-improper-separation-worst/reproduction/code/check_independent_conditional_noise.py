#!/usr/bin/env python3
"""Independent checks for the conditional-p noise results on sorting from counterexamples.

Usage: python3 -I -B check_independent_conditional_noise.py [--mutate 1|2|3]

Without --mutate every check must pass (exit 0). Each --mutate k swaps one claim
for a false variant; the run must then fail (exit 1).
  1: acyclicity threshold weakened from > 1-1/x to >= 1-1/x
  2: width x replaced by x-1 in the strong-majority threshold
  3: unrestricted drift threshold enlarged by 1% (p = 1.01 * alpha^2/(8n+4alpha))

Checks (exact rationals unless noted):
  A. Lemma (width-x strong majority): for small posets of width x and many
     distributions on their linear extensions, the digraph u->v iff
     Pr[u before v] > 1-1/x is acyclic, contains P, and every linear extension
     of it gives each oriented pair support >= 1/x.
  B. Sharpness: uniform weight on the x rotations of an x-cycle gives support
     exactly 1-1/x on every cycle edge (weak threshold has a cycle).
  C. KL-optimal multiplier identities and D(p||1/x) > 0, near p -> 0, p -> 1/x.
  D. Lower-bound gadget on ordinal sums of r-cycles: the returned smallest
     violated cycle edge of block j is untruthful iff s_j = u_j; the target
     itself matches every block; every linear order violates some cycle edge.
  E. Chernoff tail Pr[Bin(m,1/r) > pm] <= exp(-m D(p||1/r)) (float logs,
     exact tail), incl. p just above 1/r.
  F. Unrestricted drift: alpha = -ln(1-(1-1/e)/e) > 1/4 and
     alpha/2 - p(1+2n/alpha) >= alpha/4 exactly at p = alpha^2/(8n+4alpha).
  G. D(p||p/2) >= p(ln 2 - 1/2) on a grid of p in (0, 1/2).
  H. Monte Carlo (fixed LCG seed) of the KL-tuned strong-majority learner
     against a conditional-p oracle that lies whenever allowed: mean query
     count below 1 + ln L / D(p||1/x).
"""
import sys
import math
from fractions import Fraction as F
from itertools import permutations, combinations

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stderr.write("usage: python3 -I -B check_independent_conditional_noise.py [--mutate 1|2|3]\n")
    sys.exit(2)

FAILS = []
COUNT = [0]


def check(cond, msg):
    COUNT[0] += 1
    if not cond:
        FAILS.append(msg)


def lin_ext(n, rel):
    return [p for p in permutations(range(n))
            if all(p.index(a) < p.index(b) for a, b in rel)]


def width(n, rel):
    clos = set(rel)
    changed = True
    while changed:
        changed = False
        for a, b in list(clos):
            for c, d in list(clos):
                if b == c and (a, d) not in clos:
                    clos.add((a, d))
                    changed = True
    best = 1
    for k in range(2, n + 1):
        for S in combinations(range(n), k):
            if all((a, b) not in clos and (b, a) not in clos
                   for a, b in combinations(S, 2)):
                best = k
    return best


def support(exts, w, n):
    tot = sum(w)
    pos = [[0] * n for _ in exts]
    for e, p in enumerate(exts):
        for i, v in enumerate(p):
            pos[e][v] = i
    sup = {}
    for u in range(n):
        for v in range(n):
            if u != v:
                s = sum(w[e] for e in range(len(exts)) if pos[e][u] < pos[e][v])
                sup[(u, v)] = F(s, tot)
    return sup


def has_cycle(n, edges):
    indeg = [0] * n
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        indeg[v] += 1
    stack = [i for i in range(n) if indeg[i] == 0]
    seen = 0
    order = []
    while stack:
        u = stack.pop()
        order.append(u)
        seen += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                stack.append(v)
    return seen < n, order


class LCG:
    def __init__(self, s):
        self.s = s

    def nxt(self):
        self.s = (6364136223846793005 * self.s + 1442695040888963407) % (1 << 64)
        return self.s >> 11

    def unif(self):
        return self.nxt() / float(1 << 53)


# ---------------- A, B: strong-majority lemma and sharpness -------------
POSETS = [
    (4, [(0, 1), (2, 3)]),            # C2+C2, width 2
    (4, [(0, 1), (2, 3), (2, 1)]),    # N, width 2
    (5, [(0, 1), (1, 2), (3, 4)]),    # C3+C2, width 2
    (3, []),                          # A3, width 3
    (5, [(0, 1), (2, 3)]),            # C2+C2+C1, width 3
    (4, []),                          # A4, width 4
    (5, [(0, 2), (1, 2), (2, 3), (2, 4)]),  # bowtie, width 2
    (6, [(0, 3), (1, 3), (2, 3), (3, 4), (3, 5)]),  # width 3
]
rng = LCG(20261224)
for n, rel in POSETS:
    exts = lin_ext(n, rel)
    x = width(n, rel)
    xt = x - 1 if MUT == 2 else x
    thr = 1 - F(1, xt) if xt >= 1 else F(0)
    dists = []
    L = len(exts)
    if L <= 12:
        for k in range(1, L + 1):
            for S in combinations(range(L), k):
                w = [0] * L
                for i in S:
                    w[i] = 1
                dists.append(w)
    for _ in range(400):
        dists.append([rng.nxt() % 7 for _ in range(L)])
    # adversarial: rotations of an antichain cycle restricted to exts
    for w in dists:
        if sum(w) == 0:
            continue
        sup = support(exts, w, n)
        if MUT == 1:
            edges = [e for e, s in sup.items() if s >= thr]
        else:
            edges = [e for e, s in sup.items() if s > thr]
        cyc, order = has_cycle(n, edges)
        check(not cyc, "A cycle n=%d rel=%s w=%s" % (n, rel, w))
        if not cyc:
            check(all(e in edges for e in rel), "A P-edge missing")
            ok = all(sup[(order[i], order[j])] >= F(1, x)
                     for i in range(n) for j in range(i + 1, n))
            check(ok, "A support < 1/x")
            check(tuple(order) in set(exts), "A extension not proper")

for x in range(3, 8):
    rots = [tuple((s + i) % x for i in range(x)) for s in range(x)]
    sup = support(rots, [1] * x, x)
    check(all(sup[(i, (i + 1) % x)] == 1 - F(1, x) for i in range(x)),
          "B rotation support")
    weak = [e for e, s in sup.items() if s >= 1 - F(1, x)]
    check(has_cycle(x, weak)[0], "B weak threshold should have a cycle")

# ---------------- C: KL-optimal multiplier --------------------------------


def dkl(p, q):
    p = float(p)
    q = float(q)
    t = 0.0
    if p > 0:
        t += p * math.log(p / q)
    if p < 1:
        t += (1 - p) * math.log((1 - p) / (1 - q))
    return t


for x in range(2, 12):
    for p in [F(1, 10**6), F(1, 1000), F(1, 2 * x), F(1, x) - F(1, 10**4),
              F(1, x) - F(1, 10**7)]:
        if not (0 < p < F(1, x)):
            continue
        b = p * (x - 1) / (1 - p)
        check(0 < b < 1, "C beta in (0,1)")
        check((x - 1 + b) / x == (1 - F(1, x)) / (1 - p), "C shrink identity")
        check(1 / b == (1 - p) / (1 - F(1, x)) * (F(1, x) / p), "C 1/beta identity")
        lhs = math.log(x / float(x - 1 + b)) - float(p) * math.log(1 / float(b))
        check(abs(lhs - dkl(p, F(1, x))) < 1e-12, "C drift == KL")
        check(dkl(p, F(1, x)) > 0, "C KL > 0")
    bad = F(1, x) + F(1, 10**4)
    check(bad * (x - 1) / (1 - bad) >= 1, "C beta >= 1 above 1/x")

# ---------------- D: lower-bound gadget -----------------------------------
for r, m in [(3, 1), (4, 1), (3, 2), (5, 1)]:
    n = r * m
    blocks = [[j * r + s for s in range(r)] for j in range(m)]

    def s_of(pi, j):
        pos = {v: i for i, v in enumerate(pi)}
        B = blocks[j]
        for s in range(r):
            a, b = B[s], B[(s + 1) % r]
            if pos[a] > pos[b]:
                return s
        return None

    def target(u):
        out = []
        for j in range(m):
            B = blocks[j]
            k = (u[j] + 1) % r
            out += [B[(k + i) % r] for i in range(r)]
        return tuple(out)

    us = [()]
    for _ in range(m):
        us = [u + (k,) for u in us for k in range(r)]
    tg = {u: target(u) for u in us}
    for u in us:
        check(all(s_of(tg[u], j) == u[j] for j in range(m)), "D target self-match")
    for pi in permutations(range(n)):
        pos = {v: i for i, v in enumerate(pi)}
        for j in range(m):
            s = s_of(pi, j)
            check(s is not None, "D every order violates a cycle edge")
            a, b = blocks[j][s], blocks[j][(s + 1) % r]
            for u in us:
                tp = {v: i for i, v in enumerate(tg[u])}
                agree = (pos[a] < pos[b]) == (tp[a] < tp[b])
                check(agree == (s == u[j]), "D untruthful iff match")

# ---------------- E: Chernoff tail ----------------------------------------
for r in [3, 4, 5, 10]:
    for p in [F(1, r) + F(1, 1000), F(1, r) + F(1, 100), F(99, 200), F(1, 3) + F(1, 7)]:
        if not (F(1, r) < p < F(1, 2)):
            continue
        for m in [5, 20, 60, 200]:
            tail = sum(F(math.comb(m, k)) * F(1, r) ** k * F(r - 1, r) ** (m - k)
                       for k in range(m + 1) if k > p * m)
            if tail > 0:
                check(math.log(tail.numerator) - math.log(tail.denominator)
                      <= -m * dkl(p, F(1, r)) + 1e-9, "E Chernoff r=%d" % r)

# E2: exponent m*D(p||1/r) >= c p^2 n with r = ceil(2/p), m = n // r, p >= 4/sqrt(n)
worst = 9.0
for n in [16, 64, 100, 1000, 10**4, 10**6]:
    lo = 4 / math.sqrt(n)
    for k in range(400):
        p = lo + (0.499 - lo) * k / 400
        r = math.ceil(2 / p)
        m = n // r
        check(r <= n and m >= 1, "E2 block size")
        worst = min(worst, m * dkl(p, 1.0 / r) / (p * p * n))
check(worst > 0.09, "E2 exponent constant")
print("E2 min m*D/(p^2 n) = %.4f" % worst)

# ---------------- F: unrestricted drift -----------------------------------
e = math.e
rho = 1 - (1 - 1 / e) / e
alpha = -math.log(rho)
check(alpha > 0.25, "F alpha > 1/4")
check(abs(alpha - 0.26462) < 1e-4, "F alpha value")
a = F(1, 4)  # conservative rational alpha used for the exact check
for n in [2, 3, 10, 100, 10**4, 10**8]:
    pmax = a * a / (8 * n + 4 * a)
    if MUT == 3:
        pmax = pmax * F(101, 100)
    drift = a / 2 - pmax * (1 + 2 * n / a)
    check(drift >= a / 4, "F drift n=%d" % n)

# ---------------- G: D(p||p/2) bound --------------------------------------
for k in range(1, 500):
    p = k / 1000.0
    check(dkl(p, p / 2) >= p * (math.log(2) - 0.5) - 1e-15, "G p=%g" % p)

# ---------------- H: Monte Carlo upper bound ------------------------------


def simulate(n, rel, p, runs, seed):
    exts = lin_ext(n, rel)
    x = width(n, rel)
    L = len(exts)
    beta = p * (x - 1) / (1 - p)
    g = LCG(seed)
    total = 0
    for run in range(runs):
        tgt = exts[g.nxt() % L]
        tpos = {v: i for i, v in enumerate(tgt)}
        w = [1.0] * L
        q = 0
        while True:
            q += 1
            tot = sum(w)
            edges = []
            for u in range(n):
                for v in range(n):
                    if u != v:
                        s = sum(w[e] for e in range(L)
                                if exts[e].index(u) < exts[e].index(v))
                        if s > (1 - 1.0 / x) * tot * (1 + 1e-12):
                            edges.append((u, v))
            cyc, order = has_cycle(n, edges)
            if cyc:
                return None
            if tuple(order) == tgt:
                break
            qpos = {v: i for i, v in enumerate(order)}
            pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
            agree = [pr for pr in pairs
                     if (qpos[pr[0]] < qpos[pr[1]]) == (tpos[pr[0]] < tpos[pr[1]])]
            dis = [pr for pr in pairs if pr not in agree]
            if agree and g.unif() < p:
                # lie: pick the agreeing pair that hurts the target most
                i, j = agree[0]
            else:
                i, j = dis[g.nxt() % len(dis)]
            for e in range(L):
                pe = exts[e]
                if (pe.index(i) < pe.index(j)) == (qpos[i] < qpos[j]):
                    w[e] *= beta
            s = sum(w)
            w = [t / s for t in w]
        total += q
    return total / runs, 1 + math.log(L) / dkl(p, 1.0 / x)


for n, rel, p in [(4, [(0, 1), (2, 3)], 0.3), (4, [(0, 1), (2, 3)], 0.45),
                  (3, [], 0.2), (5, [(0, 1), (2, 3)], 0.25)]:
    res = simulate(n, rel, p, 300, 7)
    check(res is not None, "H cycle in learner")
    if res is not None:
        mean, bound = res
        print("H n=%d p=%.2f mean_Q=%.3f bound=%.3f" % (n, p, mean, bound))
        check(mean <= bound, "H mean above bound")

print("CHECKS=%d FAILS=%d" % (COUNT[0], len(FAILS)))
for f in FAILS[:5]:
    print("FAIL:", f)
sys.exit(1 if FAILS else 0)
