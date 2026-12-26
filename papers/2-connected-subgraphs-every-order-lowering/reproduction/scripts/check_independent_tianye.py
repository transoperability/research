"""Independent checker: 2-connected subgraphs of every order under a minimum-degree condition.

Reproduces the finite claims that survive review:
  A  10-vertex configuration: the vertex-by-vertex procedure in the proof of
     Tian-Ye Lemma 2.1 (arXiv:2612.39670v1, p.3) breaks its own invariant
     ("y2 is the last vertex added") under both readings of the text, and the
     output is not 2-connected.  The graph has minimum degree 2, so it does
     NOT satisfy the hypothesis of Lemma 2.1; the lemma's statement is not
     refuted.  A grouped order of insertion repairs the procedure.
  B  The integer inequalities used for delta >= 2 sqrt(n) + 8, for every
     valid (n, d) with 18 <= n <= NMAX; the recursion-depth claim
     ceil(n/r) <= sqrt(n) fails for large d with the stated r, and holds with
     r = d - 2 - floor((n-1)/d).
  C  Kashima's family (Ozeki-Ueoro, arXiv:2608.17478v2, p.1): for t = 2, 3 the
     order 3t-1 is missing (exhaustive) and every other order 4..n is present.
  D  Instance test of the inductive step (Case 1 and Case 2) on a graph that
     meets the threshold, with an independent shortest disjoint-paths routine.
Modules: sys, math, itertools, fractions only.  Exit code 0 iff all pass.
Usage: python3 -I -B check_independent_tianye.py [--mutate K]   (K = 1..5)
"""
import sys
import math
import itertools
from fractions import Fraction

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3", "4", "5"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stderr.write("usage: check_independent_tianye.py [--mutate 1..5]\n")
    sys.exit(2)

RESULTS = []


def record(name, ok, detail):
    RESULTS.append((name, ok))
    sys.stdout.write("%-34s %s  %s\n" % (name, "PASS" if ok else "FAIL", detail))


def masks(n, adj):
    return [sum(1 << w for w in adj[v]) for v in range(n)]


def connected_mask(am, sub):
    if sub == 0:
        return True
    low = sub & (-sub)
    seen = low
    front = low
    while front:
        nxt = 0
        f = front
        while f:
            b = f & (-f)
            f ^= b
            nxt |= am[b.bit_length() - 1]
        nxt &= sub & ~seen
        seen |= nxt
        front = nxt
    return seen == sub


def two_connected(am, vertices):
    sub = 0
    for v in vertices:
        sub |= 1 << v
    if len(vertices) < 3 or bin(sub).count("1") != len(vertices):
        return False
    for v in vertices:
        if (am[v] & sub).bit_count() < 2:
            return False
    if not connected_mask(am, sub):
        return False
    for v in vertices:
        if not connected_mask(am, sub & ~(1 << v)):
            return False
    return True


# ---------------------------------------------------------------- Part A
def part_a():
    # u=0, v0=1, y1=2, y2=3, y3=4, y4=5, x1=6, x2=7, x3=8, x4=9
    edges = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (1, 6), (1, 7), (1, 8), (1, 9),
             (6, 2), (6, 3), (7, 4), (8, 3), (9, 5)]
    n = 10
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    am = masks(n, adj)
    u, v0, y1, y2 = 0, 1, 2, 3
    N = set(adj[u])
    xs = [7, 8, 9]          # x2, x3, x4 in this order; x1 = 6
    delta = min(len(a) for a in adj)
    # hypothesis of Lemma 2.1: delta >= c sqrt(n) with c >= sqrt(3), i.e. delta^2 >= 3n
    record("A0_witness_outside_hypothesis", delta == 2 and delta * delta < 3 * n,
           "delta=%d, 3n=%d: Lemma 2.1 does not apply; statement not refuted" % (delta, 3 * n))

    def tian_ye(reprocess):
        H = [u, v0, 6, y1]
        order = []           # insertion history (y2 last-vertex invariant)
        broke = False
        queue = list(xs)
        i = 0
        while i < len(queue):
            x = queue[i]
            if y1 in adj[x]:
                H.append(x); order.append(x); i += 1; continue
            xp = [w for w in adj[x] if w in N and w not in (v0, y1)][0]
            if xp in H:
                H.append(x); order.append(x); i += 1; continue
            if y2 not in H:
                H.append(y2); order.append(y2)
                if not reprocess:
                    i += 1
                continue
            if order[-1] != y2:
                broke = True
            H.remove(y2)
            order.append(("del", y2))
            H += [x, xp]; order += [x, xp]
            i += 1
        return H, broke

    for tag, rep in (("literal", False), ("reprocess", True)):
        H, broke = tian_ye(rep)
        ok2 = two_connected(am, H)
        record("A1_TY_procedure_%s" % tag, broke and not ok2,
               "H=%s invariant_broken=%s 2conn=%s" % (sorted(H), broke, ok2))

    # grouped repair: direct (neighbour already in H), then pairs via y* emission, then y*-dependent
    def grouped(target):
        H = [u, v0, 6, y1]
        if MUT == 1:
            Hl, _ = tian_ye(True)
            return Hl if len(Hl) == target else None
        if len(H) == target:
            return H
        ystar = y2
        T = [7, 8, 9]
        direct, pair, ydep = [], [], []
        for x in T:
            nb = [w for w in adj[x] if w in N and w != v0]
            if any(w in H for w in nb):
                direct.append(x)
            elif any(w != ystar for w in nb):
                pair.append((x, [w for w in nb if w != ystar][0]))
            else:
                ydep.append(x)
        for x in direct:
            H = H + [x]
            if len(H) == target:
                return H
        for x, xp in pair:
            if xp in H:
                H = H + [x]
            else:
                if len(H) + 1 == target:
                    return H + [ystar]
                H = H + [x, xp]
            if len(H) == target:
                return H
        H = H + [ystar]
        if len(H) == target:
            return H
        for x in ydep:
            H = H + [x]
            if len(H) == target:
                return H
        return None

    allok = True
    got = []
    for ell in range(4, 11):
        H = grouped(ell)
        ok = H is not None and len(set(H)) == ell and two_connected(am, H)
        allok = allok and ok
        got.append(ell if ok else -ell)
    record("A2_grouped_repair_orders_4_10", allok, "orders %s" % got)


# ---------------------------------------------------------------- Part B
def dmin(n, c):
    k = math.isqrt(4 * n)
    if k * k < 4 * n:
        k += 1
    return k + c


def rmin(n, d):
    return 3 * ((n - 1 + d - 7) // (d - 6)) + 6


def part_b(nmax):
    c = 7 if MUT == 2 else 8
    pairs = 0
    fails = 0
    first_fail = None
    for n in range(18, nmax + 1):
        for d in range(max(dmin(n, c), 17), n):
            if (d - c) * (d - c) < 4 * n:
                continue
            pairs += 1
            r = rmin(n, d)
            ok = (r <= d - 2 - (n - 1) // d
                  and r <= d - (n - 5) // (d - 1)
                  and (3 * (n - 6)) // (d - 3) + 5 <= r
                  and (3 * (n - 5)) // (d - 1) + 2 <= d - 1
                  and (2 * (n - 1)) // d + 2 <= d)
            for L in (r, r + 1, r + 2, r + 3):
                ok = ok and (n - 6) + (L - 3) <= (d - 3) * ((L - 6) // 3)
            if not ok:
                fails += 1
                if first_fail is None:
                    first_fail = (n, d)
    record("B1_threshold_inequalities", fails == 0 and pairs > 0,
           "constant=%d, (n,d) pairs=%d, failures=%d first=%s" % (c, pairs, fails, first_fail))
    # (5) beyond r+3 follows since each +3 in L adds d-3 > 3 to the right side
    # recursion depth with the stated r vs with r_max
    bad_stated = None
    bad_max = 0
    for n in range(18, nmax + 1):
        for d in range(dmin(n, 8), n):
            r = rmin(n, d) if MUT == 5 else d - 2 - (n - 1) // d
            dep = -(-n // r)
            if dep * dep > n:
                bad_max += 1
            if bad_stated is None:
                r0 = rmin(n, d)
                dep0 = -(-n // r0)
                if dep0 * dep0 > n:
                    bad_stated = (n, d, r0, dep0)
    record("B2_depth_claim_fails_stated_r", bad_stated is not None,
           "first (n,d,r,ceil(n/r)) with ceil(n/r)^2>n: %s" % (bad_stated,))
    record("B3_depth_ok_with_r_max", bad_max == 0,
           "r=d-2-floor((n-1)/d): violations=%d" % bad_max)
    # gap arithmetic (exact rationals, interval bounds on square roots)
    s3lo, s3hi = Fraction(17320508, 10 ** 7), Fraction(17320509, 10 ** 7)
    s7lo, s7hi = Fraction(26457513, 10 ** 7), Fraction(26457514, 10 ** 7)
    lo = (1 + s7lo - 2) / (1 + s7hi - s3lo)
    hi = (1 + s7hi - 2) / (1 + s7lo - s3hi)
    record("B4_gap_fraction_86pct", Fraction(859, 1000) < lo and hi < Fraction(861, 1000),
           "share of (1+sqrt7-sqrt3) removed in [%.5f, %.5f]" % (float(lo), float(hi)))
    vac = max(n for n in range(4, 200) if dmin(n, 8) > n - 1)
    ln = [n for n in range(18, 400) if dmin(n, 8) >= -(-n // 4) + 2]
    record("B5_small_n_scope", vac == 17,
           "vacuous for n<=%d; hypothesis implies Liu-Ning ceil(n/4)+2 for %d values of n, largest %d"
           % (vac, len(ln), max(ln)))


# ---------------------------------------------------------------- Part C
def kashima(t):
    B = 3 * t - 2
    n = t * B
    adj = [set() for _ in range(n)]
    for i in range(t):
        o = i * B
        for a in range(B):
            for b in range(a + 1, B):
                adj[o + a].add(o + b)
                adj[o + b].add(o + a)
        if MUT != 3:
            adj[o].discard(o + 1)
            adj[o + 1].discard(o)
    for i in range(t):
        xi = i * B
        yj = ((i + 1) % t) * B + 1
        adj[xi].add(yj)
        adj[yj].add(xi)
    return n, [sorted(s) for s in adj]


def orders_present(n, am, ks):
    out = {}
    for k in ks:
        found = False
        for comb in itertools.combinations(range(n), k):
            if two_connected(am, list(comb)):
                found = True
                break
        out[k] = found
    return out


def part_c():
    for t in (2, 3):
        n, adj = kashima(t)
        am = masks(n, adj)
        d = min(len(a) for a in adj)
        miss = 3 * t - 1
        ident = (d + 2) * (d + 2) == 3 * n + 1 and two_connected(am, list(range(n)))
        absent = not orders_present(n, am, [miss])[miss]
        others = []
        if t == 2:
            pres = orders_present(n, am, [k for k in range(4, n + 1) if k != miss])
            others = [k for k, v in pres.items() if not v]
        else:
            # orders 4..B inside one block, B+2..n by cycle-and-grow
            pres = orders_present(n, am, [4, 5, 6, 7])
            others = [k for k, v in pres.items() if not v]
            B = 3 * t - 2
            S = []
            for i in range(t):
                o = i * B
                S += [o, o + 1, o + 2]
            got = set()
            if two_connected(am, S):
                got.add(len(S))
            rest = [v for v in range(n) if v not in S]
            for v in rest:
                S.append(v)
                if two_connected(am, S):
                    got.add(len(S))
            others += [k for k in range(3 * t, n + 1) if k not in got]
        record("C%d_kashima_t%d" % (t - 1, t), ident and absent and not others,
               "n=%d delta=%d (d+2)^2=3n+1:%s order %d absent:%s other orders missing:%s"
               % (n, d, ident, miss, absent, others))


# ---------------------------------------------------------------- Part D
def chain_graph(C, s, k):
    sizes = [2 * s] + [s] * k + [2 * s]
    blocks = []
    cur = C
    for sz in sizes:
        blocks.append(list(range(cur, cur + sz)))
        cur += sz
    n = cur
    adj = [set() for _ in range(n)]

    def e(a, b):
        adj[a].add(b)
        adj[b].add(a)
    for a, b in itertools.combinations(range(C), 2):
        e(a, b)
    for Bk in blocks:
        for a, b in itertools.combinations(Bk, 2):
            e(a, b)
    for i in range(len(blocks) - 1):
        for a in blocks[i]:
            for b in blocks[i + 1]:
                e(a, b)
    e(0, blocks[-1][0])
    e(1, blocks[-1][1])
    return n, [sorted(x) for x in adj]


def two_disjoint_paths(n, adj, X, Y):
    """Minimum total vertex count pair of disjoint X-Y paths, interiors avoiding X and Y.
    Successive shortest paths with potentials on the vertex-split network (O(V^2) Dijkstra)."""
    inX = set(X)
    inY = set(Y)
    S, T = 2 * n, 2 * n + 1
    V = 2 * n + 2
    head = [[] for _ in range(V)]
    to, cap, cost = [], [], []

    def arc(a, b, c):
        head[a].append(len(to)); to.append(b); cap.append(1); cost.append(c)
        head[b].append(len(to)); to.append(a); cap.append(0); cost.append(-c)
    for v in range(n):
        if v in inX:
            arc(S, 2 * v + 1, 1)
        elif v in inY:
            arc(2 * v, T, 1)
        else:
            arc(2 * v, 2 * v + 1, 1)
    for v in range(n):
        if v in inY:
            continue
        for w in adj[v]:
            if w in inX:
                continue
            arc(2 * v + 1, 2 * w, 0)
    pot = [0] * V
    INF = 1 << 60
    for _ in range(2):
        dist = [INF] * V
        prev = [-1] * V
        done = [False] * V
        dist[S] = 0
        while True:
            best = -1
            bd = INF
            for x in range(V):
                if not done[x] and dist[x] < bd:
                    bd = dist[x]
                    best = x
            if best < 0:
                break
            done[best] = True
            for ei in head[best]:
                if cap[ei] > 0:
                    y = to[ei]
                    nd = bd + cost[ei] + pot[best] - pot[y]
                    if nd < dist[y]:
                        dist[y] = nd
                        prev[y] = ei
        if dist[T] >= INF:
            return None
        for x in range(V):
            if dist[x] < INF:
                pot[x] += dist[x]
        y = T
        while y != S:
            ei = prev[y]
            cap[ei] -= 1
            cap[ei ^ 1] += 1
            y = to[ei ^ 1]
    nxt = {}
    starts = []
    for ei in head[S]:
        if cap[ei] == 0 and cost[ei] == 1:
            starts.append(to[ei] // 2)
    for v in range(n):
        for ei in head[2 * v + 1]:
            if ei % 2 == 0 and cap[ei] == 0 and to[ei] < 2 * n:
                nxt[v] = to[ei] // 2
    paths = []
    for s0 in starts:
        p = [s0]
        while p[-1] not in inY:
            p.append(nxt[p[-1]])
        paths.append(p)
    return paths


def seed(n, adj, inQ, u):
    N = [v for v in adj[u] if inQ[v]]
    inN = set(N)
    cnt = [0] * n
    for v in N:
        for x in adj[v]:
            if inQ[x] and x != u:
                cnt[x] += 1
    best = None
    for v in N:
        w = Fraction(0)
        for x in adj[v]:
            if inQ[x] and x != u and 1 <= cnt[x] <= 3:
                w += Fraction(1, cnt[x])
        if best is None or w < best[0]:
            best = (w, v)
    v0 = best[1]
    T = [x for x in adj[v0] if inQ[x] and x != u and cnt[x] >= 2]
    x1 = [x for x in T if cnt[x] >= 4][0]
    ys = [w for w in adj[x1] if w in inN and w != v0][:3]
    return u, v0, x1, ys, T, inN


def grow(adj, am, H0, T, inN, v0, ystar, target):
    H = list(H0)
    inH = set(H)
    if len(H) == target:
        return H
    direct, pair, ydep = [], [], []
    for x in T:
        if x in inH or x == ystar:
            continue
        nb = [w for w in adj[x] if w in inN and w != v0]
        if x in inN or any(w in inH for w in nb):
            direct.append(x)
        elif any(w != ystar for w in nb):
            pair.append((x, [w for w in nb if w != ystar][0]))
        else:
            ydep.append(x)
    for x in direct:
        H.append(x); inH.add(x)
        if len(H) == target:
            return H
    for x, xp in pair:
        if x in inH:
            continue
        if xp in inH:
            H.append(x); inH.add(x)
        else:
            if len(H) + 1 == target:
                return H + [ystar]
            H += [x, xp]; inH.add(x); inH.add(xp)
        if len(H) == target:
            return H
    H.append(ystar); inH.add(ystar)
    if len(H) == target:
        return H
    for x in ydep:
        if x not in inH:
            H.append(x); inH.add(x)
            if len(H) == target:
                return H
    return None


def inductive_step(n, adj, am, X, ell, d, r, upick):
    inX = [False] * n
    for v in X:
        inX[v] = True
    Xp = list(X)
    changed = True
    while changed and len(Xp) < ell:
        changed = False
        for v in range(n):
            if not inX[v] and sum(1 for w in adj[v] if inX[w]) >= 2:
                inX[v] = True; Xp.append(v); changed = True
                if len(Xp) == ell:
                    break
    if len(Xp) == ell:
        return "greedy", Xp
    inQ = [not inX[v] for v in range(n)]
    Qv = [v for v in range(n) if inQ[v]]
    u, v0, x1, ys, T, inN = seed(n, adj, inQ, upick(Qv))
    Y0 = [u, v0, x1] + ys
    P1, P2 = two_disjoint_paths(n, adj, X, Y0)
    L = len(P1) + len(P2)
    if L <= r - 1:
        ystar = [y for y in ys if y != P1[-1] and y != P2[-1]][0]
        H0 = list(dict.fromkeys([v for v in X + Y0 + P1 + P2 if v != ystar]))
        return "case1", grow(adj, am, H0, T, inN, v0, ystar, ell)
    p1, p2 = len(P1), len(P2)
    pos1 = {P1[j - 1]: j for j in range(3, p1 - 1, 3)}
    pos2 = {P2[k - 1]: k for k in range(3, p2 - 1, 3)}
    used = set(X) | set(Y0) | set(P1) | set(P2)
    for w in used - set(P1) - set(P2):
        if any(x in pos1 or x in pos2 for x in adj[w]):
            return "case2_thm1_part1_violated", None
    W = []
    for w in range(n):
        if w in used:
            continue
        a = [pos1[x] for x in adj[w] if x in pos1]
        b = [pos2[x] for x in adj[w] if x in pos2]
        if len(a) > 1 or len(b) > 1:
            return "case2_thm1_part1_violated", None
        if a and b:
            W.append((a[0], b[0], w))
    prs = sorted(set((j, k) for j, k, _ in W))
    for i in range(len(prs) - 1):
        if prs[i][1] > prs[i + 1][1]:
            return "case2_crossing", None
    if not prs:
        return "case2_W_empty", None
    a = [len(X) + j + k - 1 for j, k in prs]
    ts = [i for i in range(len(prs)) if a[i] <= ell]
    if not ts:
        return "case2_overshoot", None
    jt, kt = prs[ts[-1]]
    wt = [w for j, k, w in W if (j, k) == (jt, kt)][0]
    H = list(dict.fromkeys(X + P1[:jt] + P2[:kt] + [wt]))
    extra = [w for j, k, w in W if j <= jt and k <= kt and w != wt]
    need = ell - len(H)
    if need > len(extra):
        return "case2_short", None
    return "case2", H + extra[:need]


def part_d():
    C, s, k = (15, 5, 80) if MUT == 4 else (42, 14, 12)
    n, adj = chain_graph(C, s, k)
    am = masks(n, adj)
    d = min(len(a) for a in adj)
    thr = (d - 8) * (d - 8) >= 4 * n
    r = rmin(n, d)
    tally = {}
    allok = True
    picks = (("far", lambda q: q[0]), ("near", lambda q: q[-1]), ("mid", lambda q: q[len(q) // 2]))
    for name, pick in picks:
        for ell in range(C + 1, min(n, C + r) + 1):
            X = list(range(ell - r))
            if len(X) < 4:
                continue
            tag, H = inductive_step(n, adj, am, X, ell, d, r, pick)
            ok = H is not None and len(H) == ell and len(set(H)) == ell and two_connected(am, H)
            allok = allok and ok
            key = tag + ("" if ok else "_FAIL")
            tally[key] = tally.get(key, 0) + 1
    record("D1_inductive_step_instances", allok and thr and tally.get("case2", 0) > 0
           and tally.get("case1", 0) > 0,
           "n=%d d=%d threshold_met=%s r=%d outcomes=%s" % (n, d, thr, r, tally))


def main():
    part_a()
    part_b(2500)
    part_c()
    part_d()
    bad = [nm for nm, ok in RESULTS if not ok]
    sys.stdout.write("SUMMARY %d/%d %s\n" % (len(RESULTS) - len(bad), len(RESULTS),
                                             "ALL_PASS" if not bad else "FAILED " + ",".join(bad)))
    sys.exit(0 if not bad else 1)


if __name__ == "__main__":
    main()
