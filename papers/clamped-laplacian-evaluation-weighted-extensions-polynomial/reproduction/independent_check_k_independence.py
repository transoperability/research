#!/usr/bin/env python3
"""Independent exact checker for the clamped-Laplacian / weighted / poly-time
refinements of the Caro-Yuster bound (arXiv:2612.41282v1).

Written from the paper's definitions only.  Exact rational arithmetic
(fractions.Fraction).  No file writes, no network, no os import.
Usage: python3 -I -B independent_check_k_independence.py [--n7]
"""
import sys
import random
from fractions import Fraction as Q
from itertools import combinations

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def adj_of(n, E):
    A = [[] for _ in range(n)]
    for u, v in E:
        A[u].append(v)
        A[v].append(u)
    return A


def alpha_k(n, A, k):
    """exact alpha_k by brute force over all subsets (bitmask)."""
    nb = [sum(1 << u for u in A[v]) for v in range(n)]
    best = 0
    for S in range(1 << n):
        c = bin(S).count("1")
        if c <= best:
            continue
        ok = True
        for v in range(n):
            if S >> v & 1 and bin(nb[v] & S).count("1") > k:
                ok = False
                break
        if ok:
            best = c
    return best


def F(n, E, r, x):
    return sum(2 * xv - xv * xv for xv in x) - Q(2, r) * sum(x[u] * x[v] for u, v in E)


def grad(n, A, r, x):
    return [1 - x[v] - Q(1, r) * sum(x[u] for u in A[v]) for v in range(n)]


def step(n, A, r, p, x):
    g = grad(n, A, r, x)
    return [x[v] + min(max(p[v] * g[v], -x[v]), 1 - x[v]) for v in range(n)]


def psi(g):
    return g * g if abs(g) <= 1 else 2 * abs(g) - 1


def closed_form_T1(n, E, A, r, p):
    g = [Q(1, r) * sum(p[v] - p[u] for u in A[v]) for v in range(n)]
    d = [max(-p[v], p[v] * g[v]) for v in range(n)]
    base = sum(p) + Q(1, r) * sum((p[u] - p[v]) ** 2 for u, v in E)
    gam = sum(p[v] * psi(g[v]) for v in range(n)) + Q(1, r) * sum((d[u] - d[v]) ** 2 for u, v in E)
    return base, gam, g, d


def check_graph(n, E, k, T=6, ak=None):
    r = k + 1
    A = adj_of(n, E)
    p = [Q(r, len(A[v]) + r) for v in range(n)]
    base, gam, g, d = closed_form_T1(n, E, A, r, p)
    # identities: base == F(p); base+gam == F(p+delta); upper clamp safety
    check(base == F(n, E, r, p), "F(p) closed form %s k=%d" % (E, k))
    check(all(p[v] * g[v] <= 1 - p[v] for v in range(n)), "upper clamp %s" % E)
    x1 = [p[v] + d[v] for v in range(n)]
    check(x1 == step(n, A, r, p, p), "delta != clipped step %s" % E)
    check(base + gam == F(n, E, r, x1), "T1 closed form != F(p+delta) %s k=%d" % (E, k))
    if ak is None:
        ak = alpha_k(n, A, k)
    x = p
    vals = [F(n, E, r, x)]
    for _ in range(T):
        x = step(n, A, r, p, x)
        vals.append(F(n, E, r, x))
    check(all(vals[i + 1] >= vals[i] for i in range(T)), "non-monotone %s" % E)
    check(max(vals) <= ak, "BOUND EXCEEDS alpha_k: %s k=%d %s>%d" % (E, k, max(vals), ak))
    # strictness: gam>0 iff some component non-regular (iff some edge with p_u!=p_v)
    nonreg = any(p[u] != p[v] for u, v in E)
    check((gam > 0) == nonreg, "strictness claim fails %s k=%d" % (E, k))
    return ak, vals


def all_graphs(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield [pairs[i] for i in range(len(pairs)) if mask >> i & 1]


def star(m):
    return m + 1, [(0, i) for i in range(1, m + 1)]


def poly_algorithm(n, E, k):
    """Theorem 3 on a connected graph: start at m(p+delta), m=17 n^6, round,
    ascend (each coordinate jumps to its best integer, ties -> smaller), return a."""
    r = k + 1
    A = adj_of(n, E)
    p = [Q(r, len(A[v]) + r) for v in range(n)]
    base, gam, g, d = closed_form_T1(n, E, A, r, p)
    m = 17 * n ** 6

    def H(a):  # r*H is an integer
        return sum(2 * m * av - av * av for av in a) - Q(2, r) * sum(a[u] * a[v] for u, v in E) + sum(a)

    y = [m * (p[v] + d[v]) for v in range(n)]
    a = list(y)
    for v in range(n):
        lo = a[v].numerator // a[v].denominator
        best = None
        for c in (lo, lo + 1):
            if 0 <= c <= m:
                b = a[:v] + [c] + a[v + 1:]
                if best is None or H(b) > H(best):
                    best = b
        a = best
    check(H(a) >= m * m * (base + gam) - Q(n, 4), "rounding loss > n/4")
    changed = True
    while changed:
        changed = False
        for v in range(n):
            s = sum(a[u] for u in A[v])
            # H in coordinate v: -t^2 + t*(2m+1 - 2s/r) + const ; best integer, ties smaller
            cen = Q(2 * m + 1, 2) - Q(s, r)
            cands = [max(0, min(m, c)) for c in (cen.numerator // cen.denominator, cen.numerator // cen.denominator + 1)]
            bv = None
            for c in sorted(set(cands)):
                val = -c * c + c * (Q(2 * m + 1) - Q(2 * s, r))
                if bv is None or val > bv[0]:
                    bv = (val, c)
            if bv[1] != a[v]:
                a[v] = bv[1]
                changed = True
    for v in range(n):  # lemma condition (2)
        if a[v] > 0:
            check(sum(a[u] for u in A[v]) < r * (m - a[v] + 1), "condition (2) fails")
    return Q(sum(a), m), base, gam, alpha_k(n, A, k)


def weighted_case(rng, n, E):
    A = adj_of(n, E)
    w = [Q(rng.randint(1, 9), rng.randint(1, 3)) for _ in range(n)]
    R = [Q(rng.randint(1, 6), rng.randint(1, 2)) for _ in range(n)]
    c = {e: Q(rng.randint(1, 5), rng.randint(1, 3)) for e in E}
    cc = {}
    for (u, v), val in c.items():
        cc[(u, v)] = cc[(v, u)] = val
    beta = {(u, v): cc[(u, v)] * max(w[u] / R[u], w[v] / R[v]) for u, v in E}
    bb = {}
    for (u, v), val in beta.items():
        bb[(u, v)] = bb[(v, u)] = val
    B = [sum(bb[(u, v)] for u in A[v]) for v in range(n)]
    p = [w[v] / (w[v] + B[v]) for v in range(n)]
    g = [sum(bb[(u, v)] * (p[v] - p[u]) for u in A[v]) / w[v] for v in range(n)]
    d = [max(-p[v], p[v] * g[v]) for v in range(n)]
    check(all(p[v] * g[v] <= 1 - p[v] for v in range(n)), "weighted upper clamp")
    bound = (sum(w[v] * w[v] / (w[v] + B[v]) for v in range(n))
             + sum(beta[e] * (p[e[0]] - p[e[1]]) ** 2 for e in E)
             + sum(w[v] * p[v] * psi(g[v]) for v in range(n))
             + sum(beta[e] * (d[e[0]] - d[e[1]]) ** 2 for e in E))
    x = [p[v] + d[v] for v in range(n)]
    Fw = sum(w[v] * (2 * x[v] - x[v] * x[v]) for v in range(n)) - 2 * sum(beta[(u, v)] * x[u] * x[v] for u, v in E)
    check(Fw == bound, "weighted closed form != F_w(p+delta)")
    best = Q(0)
    for S in range(1 << n):
        if all(sum(cc[(u, v)] for u in A[v] if S >> u & 1) < R[v] for v in range(n) if S >> v & 1):
            best = max(best, sum(w[v] for v in range(n) if S >> v & 1))
    check(bound <= best, "WEIGHTED BOUND EXCEEDS alpha_R: %s" % E)
    return bound, best


def main():
    rng = random.Random(20261225)
    # 1. symbolic-free exact random test of the increment identity
    for _ in range(300):
        n = rng.randint(2, 7)
        E = [e for e in combinations(range(n), 2) if rng.random() < 0.5]
        k = rng.randint(0, 3)
        r = k + 1
        A = adj_of(n, E)
        p = [Q(r, len(A[v]) + r) for v in range(n)]
        x = [Q(rng.randint(0, 12), 12) for _ in range(n)]
        dl = [Q(rng.randint(-12, 12), 24) for _ in range(n)]
        g = grad(n, A, r, x)
        lhs = F(n, E, r, [x[v] + dl[v] for v in range(n)]) - F(n, E, r, x)
        rhs = sum(2 * g[v] * dl[v] - dl[v] * dl[v] / p[v] for v in range(n)) + Q(1, r) * sum((dl[u] - dl[v]) ** 2 for u, v in E)
        check(lhs == rhs, "increment identity")
    sys.stdout.flush()
    print("increment identity: 300 exact random tests", flush=True)
    # 2. exhaustive labelled graphs n<=6, k=0,1,2
    cnt = 0
    for n in range(1, 7):
        for E in all_graphs(n):
            for k in (0, 1, 2):
                check_graph(n, E, k, T=4)
                cnt += 1
    print("exhaustive labelled graphs n<=6, k=0..2: %d cases" % cnt, flush=True)
    if "--n7" in sys.argv:
        cnt = 0
        for _ in range(3000):
            n = rng.choice((7, 8))
            E = [e for e in combinations(range(n), 2) if rng.random() < rng.choice((0.2, 0.4, 0.6))]
            for k in (0, 1, 2):
                check_graph(n, E, k, T=4)
                cnt += 1
        print("random graphs n=7,8: %d cases" % cnt)
    # 3. stars
    for m in range(1, 41):
        n, E = star(m)
        for k in (0, 1, 2):
            known = m + 1 if m <= k else m
            if m <= 12:
                check(alpha_k(n, adj_of(n, E), k) == known, "alpha_k star")
            ak, vals = check_graph(n, E, k, T=5, ak=known)
            if k == 0 and m >= 4:
                for t in range(6):  # F(x^t) = m(1-4^-(t+1)) + O(1), |O(1)| <= 1
                    check(abs(vals[t] - m * (1 - Q(1, 4 ** (t + 1)))) <= 1, "star t=%d m=%d" % (t, m))
    print("stars K_{1,m}, m<=40: |F(x^t) - m(1-4^-(t+1))| <= 1 for t=0..5, m>=4 (k=0)", flush=True)
    # 4. paths, cycles, random trees up to 12 vertices, k=0..2
    for n in range(2, 13):
        for E in ([(i, i + 1) for i in range(n - 1)], [(i, (i + 1) % n) for i in range(n)] if n >= 3 else []):
            for k in (0, 1, 2):
                check_graph(n, E, k, T=4)
        for _ in range(5):
            E = [(rng.randrange(i), i) for i in range(1, n)]
            for k in (0, 1, 2):
                check_graph(n, E, k, T=4)
    print("paths, cycles, random trees n<=12: ok", flush=True)
    # 5. weighted / heterogeneous / edge-weighted Theorem 2 vs brute force
    for _ in range(400):
        n = rng.randint(2, 7)
        E = [e for e in combinations(range(n), 2) if rng.random() < 0.5]
        weighted_case(rng, n, E)
    print("weighted Theorem 2: 400 random exact cases vs brute-force alpha_R", flush=True)
    # 6. Theorem 3 algorithm on small connected non-regular graphs
    tests = [(4, [(0, 1), (0, 2), (0, 3)]), (4, [(0, 1), (1, 2), (2, 3)]), (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2)]),
             (5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2)])]
    for n, E in tests:
        for k in (0, 1):
            val, base, gam, ak = poly_algorithm(n, E, k)
            check(val > base, "Theorem 3: sum a/m <= F(p) on %s k=%d" % (E, k))
            check(val <= ak, "Theorem 3 value above alpha_k")
    print("Theorem 3 ascent: sum(a)/m > F(p) on %d test graphs" % (2 * len(tests)), flush=True)
    if FAIL:
        print("FAIL (%d):" % len(FAIL))
        for f in FAIL[:20]:
            print("  ", f)
        sys.exit(1)
    print("STATUS=ALL_PASS", flush=True)


if __name__ == "__main__":
    main()
