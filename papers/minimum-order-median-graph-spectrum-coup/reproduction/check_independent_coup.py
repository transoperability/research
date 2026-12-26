#!/usr/bin/env python3
"""Independent checker: coup-stable nodes (Jackson-Safi-Sonin, arXiv:2612.10120v1).

Model (paper Section 2, PDF p. 9-10): connected unweighted network on n nodes,
P(j, i) = {k : d(k, j) < d(k, i)}; j defeats i iff 2|P(j, i)| > n;
CS(g) = nodes defeated by nobody.

Sections
  A  H9 = 6-cycle with one pendant at each of three alternating cycle nodes: CS = empty.
  B  every connected graph on n <= 8 nodes has CS non-empty
     (n <= 6: all labelled graphs; n = 7, 8: Proposition 1 gives max degree <= 3,
      then all labelled graphs with N(0) = {1, 2, 3} and max degree 3).
  C  median graphs by convex expansion (Mulder 1978), exact canonical forms:
     C1 from K1 up to 10 nodes, counts checked against OEIS A292623;
     C2 from Q3 up to 14 nodes: CS empty occurs at 13 (2 graphs) and never at <= 12 or 14.
  D  Q3 with pendant leaves: counts of CS-empty weight vectors, n = 8..17;
     the paper's 13-node example (Online Appendix, PDF p. 54) is one of them.
  E  threshold 1 - (floor(d/2)+1)/(2d) equals 1/2 + floor((d-1)/2)/(2d)
     (Fritsch-Wattenhofer 2022, Lemma 5.8); brute-force bound check d = 3, 4;
     tightness constructions d = 3..10.

Usage: python3 -I -B check_independent_coup.py [--mutate K]   (K = 1..5 must fail, rc = 1)
Only math, fractions, itertools and sys are used.
"""
import sys
import math
import itertools
from fractions import Fraction

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: check_independent_coup.py [--mutate K]")
    sys.exit(2)

RESULTS = []


def record(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))


def apsp(n, adj):
    D = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = [s]
        h = 0
        while h < len(q):
            u = q[h]
            h += 1
            for v in adj[u]:
                if d[v] < 0:
                    d[v] = d[u] + 1
                    q.append(v)
        if min(d) < 0:
            return None
        D.append(d)
    return D


def defeats(n, D, j, i):
    votes = 0
    for k in range(n):
        if D[k][j] < D[k][i]:
            votes += 1
    if MUT == 5:
        return 2 * votes >= n
    return 2 * votes > n


def cs_set(n, D):
    out = []
    for i in range(n):
        beaten = False
        for j in range(n):
            if j != i and defeats(n, D, j, i):
                beaten = True
                break
        if not beaten:
            out.append(i)
    return out


def adj_from_edges(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


# ---------------------------------------------------------------- A
h9_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 6), (2, 7), (4, 8)]
if MUT == 1:
    h9_edges = h9_edges + [(0, 3)]
D9 = apsp(9, adj_from_edges(9, h9_edges))
cs9 = cs_set(9, D9)
record("A1 CS(H9) is empty", cs9 == [], "CS=" + str(cs9))
p30 = [k for k in range(9) if D9[k][3] < D9[k][0]]
record("A2 P(3,0) = {2,3,4,7,8}", p30 == [2, 3, 4, 7, 8], str(p30))

# ---------------------------------------------------------------- B
def any_cs_empty_all_labelled(n):
    pairs = list(itertools.combinations(range(n), 2))
    found = 0
    connected = 0
    for mask in range(1 << len(pairs)):
        edges = [pairs[k] for k in range(len(pairs)) if mask >> k & 1]
        D = apsp(n, adj_from_edges(n, edges))
        if D is None:
            continue
        connected += 1
        if cs_set(n, D) == []:
            found += 1
    return connected, found


OEIS_CONNECTED = {1: 1, 2: 1, 3: 4, 4: 38, 5: 728, 6: 26704}  # A001187
for n in range(1, 7):
    c, f = any_cs_empty_all_labelled(n)
    record("B1 n=%d all labelled graphs" % n, c == OEIS_CONNECTED[n] and f == 0,
           "connected=%d CS_empty=%d" % (c, f))


def prop1_check(n):
    # Proposition 1: a node of degree >= n/2 is never defeated (checked on all
    # labelled connected graphs for n <= 6 as a sanity test of the reduction).
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = [pairs[k] for k in range(len(pairs)) if mask >> k & 1]
        adj = adj_from_edges(n, edges)
        D = apsp(n, adj)
        if D is None:
            continue
        cs = cs_set(n, D)
        for v in range(n):
            if 2 * len(adj[v]) >= n and v not in cs:
                return False
    return True


record("B2 Proposition 1 holds on all connected graphs n<=6",
       all(prop1_check(n) for n in range(2, 7)))


def delta3_search(n):
    # Graphs with max degree exactly 3: relabel a degree-3 node as 0 with N(0)={1,2,3}.
    rest = list(itertools.combinations(range(1, n), 2))
    deg = [0] * n
    deg[0] = 3
    for v in (1, 2, 3):
        deg[v] = 1
    chosen = []
    stats = [0, 0, 0]  # leaves, connected, cs_empty

    def rec(k):
        if k == len(rest):
            stats[0] += 1
            edges = [(0, 1), (0, 2), (0, 3)] + chosen
            D = apsp(n, adj_from_edges(n, edges))
            if D is None:
                return
            stats[1] += 1
            if cs_set(n, D) == []:
                stats[2] += 1
            return
        rec(k + 1)
        u, v = rest[k]
        if deg[u] < 3 and deg[v] < 3:
            deg[u] += 1
            deg[v] += 1
            chosen.append((u, v))
            rec(k + 1)
            chosen.pop()
            deg[u] -= 1
            deg[v] -= 1

    rec(0)
    return stats


for n in (7, 8):
    # max degree <= 2: connected graph is a path or a cycle
    path = [(k, k + 1) for k in range(n - 1)]
    cyc = path + [(n - 1, 0)]
    ok_pc = (cs_set(n, apsp(n, adj_from_edges(n, path))) != [] and
             cs_set(n, apsp(n, adj_from_edges(n, cyc))) != [])
    st = delta3_search(n)
    record("B3 n=%d (Prop 1 => max deg <= 3)" % n, ok_pc and st[2] == 0,
           "path/cycle ok=%s leaves=%d connected=%d CS_empty=%d" % (ok_pc, st[0], st[1], st[2]))

# ---------------------------------------------------------------- C
def refine(n, adj, col):
    while True:
        sig = [(col[v], tuple(sorted(col[u] for u in adj[v]))) for v in range(n)]
        keys = sorted(set(sig))
        new = [keys.index(s) for s in sig]
        if len(keys) == len(set(col)):
            return new
        col = new


def canon(n, adj):
    best = [None]

    def rec(col):
        col = refine(n, adj, col)
        if len(set(col)) == n:
            cert = tuple(sorted((min(col[u], col[v]), max(col[u], col[v]))
                                for u in range(n) for v in adj[u] if u < v))
            if best[0] is None or cert < best[0]:
                best[0] = cert
            return
        cnt = {}
        for c in col:
            cnt[c] = cnt.get(c, 0) + 1
        target = min(c for c in cnt if cnt[c] > 1)
        for v in range(n):
            if col[v] == target:
                nc = [2 * c for c in col]
                nc[v] = 2 * target - 1
                rec(nc)

    rec([0] * n)
    return best[0]


def intervals(n, D):
    I = [[0] * n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            m = 0
            for x in range(n):
                if D[a][x] + D[x][b] == D[a][b]:
                    m |= 1 << x
            I[a][b] = m
    return I


def hull(S, n, I):
    while True:
        T = S
        bits = [i for i in range(n) if S >> i & 1]
        for a in range(len(bits)):
            for b in range(a + 1, len(bits)):
                T |= I[bits[a]][bits[b]]
        if T == S:
            return S
        S = T


def convex_sets(n, I):
    seen = set()
    stack = []
    for v in range(n):
        seen.add(1 << v)
        stack.append(1 << v)
    while stack:
        S = stack.pop()
        for v in range(n):
            if not S >> v & 1:
                T = hull(S | (1 << v), n, I)
                if T not in seen:
                    seen.add(T)
                    stack.append(T)
    return sorted(seen)


def is_median(n, I):
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                m = I[a][b] & I[b][c] & I[a][c]
                if m == 0 or (m & (m - 1)) != 0:
                    return False
    return True


def expand(n, adj, V1, V2):
    idx1 = {}
    idx2 = {}
    m = 0
    for v in range(n):
        if V1 >> v & 1:
            idx1[v] = m
            m += 1
        if V2 >> v & 1:
            idx2[v] = m
            m += 1
    nadj = [[] for _ in range(m)]
    for u in range(n):
        for v in adj[u]:
            if u < v:
                if u in idx1 and v in idx1:
                    nadj[idx1[u]].append(idx1[v])
                    nadj[idx1[v]].append(idx1[u])
                if u in idx2 and v in idx2:
                    nadj[idx2[u]].append(idx2[v])
                    nadj[idx2[v]].append(idx2[u])
    for v in range(n):
        if v in idx1 and v in idx2:
            nadj[idx1[v]].append(idx2[v])
            nadj[idx2[v]].append(idx1[v])
    return m, nadj


def has_q3(n, D):
    # an 8-set {a, three neighbours, ...}: test convex Q3 via antipodal pair at distance 3
    for a in range(n):
        for b in range(n):
            if D[a][b] == 3:
                I = [x for x in range(n) if D[a][x] + D[x][b] == 3]
                if len(I) == 8:
                    return True
    return False


def enumerate_median(seed_n, seed_adj, nmax, check_median_upto):
    levels = {seed_n: {canon(seed_n, seed_adj)}}
    summary = {}
    for n in range(seed_n, nmax + 1):
        graphs = sorted(levels.get(n, set()))
        empty = 0
        q3 = 0
        for cert in graphs:
            adj = [[] for _ in range(n)]
            for a, b in cert:
                adj[a].append(b)
                adj[b].append(a)
            D = apsp(n, adj)
            I = intervals(n, D)
            if n <= check_median_upto and not is_median(n, I):
                return None
            if cs_set(n, D) == []:
                empty += 1
            if has_q3(n, D):
                q3 += 1
            if n == nmax:
                continue
            full = (1 << n) - 1
            cvx = convex_sets(n, I)
            if MUT == 2 and n == seed_n + 3:
                cvx = cvx[:-1]
            edges = [(u, v) for u in range(n) for v in adj[u] if u < v]
            done = set()
            for V1 in cvx:
                comp = full & ~V1
                for V2 in cvx:
                    if (V2 & comp) != comp:
                        continue
                    C = V1 & V2
                    if C == 0:
                        continue
                    key = (min(V1, V2), max(V1, V2))
                    if key in done:
                        continue
                    if n + bin(C).count("1") > nmax:
                        continue
                    A = V1 & ~V2
                    B = V2 & ~V1
                    if any((A >> u & 1 and B >> v & 1) or (A >> v & 1 and B >> u & 1) for u, v in edges):
                        continue
                    done.add(key)
                    m2, nadj = expand(n, adj, V1, V2)
                    levels.setdefault(m2, set()).add(canon(m2, nadj))
        summary[n] = (len(graphs), empty, q3)
    return summary


OEIS_MEDIAN = [1, 1, 1, 3, 4, 11, 23, 69, 178, 567]  # A292623, n = 1..10
s1 = enumerate_median(1, [[]], 10, 10)
ok_c1 = s1 is not None and [s1[n][0] for n in range(1, 11)] == OEIS_MEDIAN and all(s1[n][1] == 0 for n in s1)
record("C1 median graphs n<=10 from K1 match OEIS A292623, all median, none CS-empty", ok_c1,
       "counts=" + (str([s1[n][0] for n in range(1, 11)]) if s1 else "None") +
       " with_Q3=" + (str([s1[n][2] for n in range(8, 11)]) if s1 else "None"))

Q3 = [[u ^ (1 << b) for b in range(3)] for u in range(8)]
s2 = enumerate_median(8, Q3, 14, 12)
if s2 is None:
    record("C2 Q3-seeded median graphs", False, "non-median graph produced")
else:
    counts = [s2[n][0] for n in range(8, 15)]
    empties = [s2[n][1] for n in range(8, 15)]
    ok_c2 = (s1 is not None and [s2[n][0] for n in (8, 9, 10)] == [s1[n][2] for n in (8, 9, 10)]
             and empties == [0, 0, 0, 0, 0, 2, 0])
    record("C2 median graphs containing Q3, n=8..14: CS-empty only at n=13", ok_c2,
           "counts=%s CS_empty=%s" % (counts, empties))

# ---------------------------------------------------------------- D
def pc(x):
    return bin(x).count("1")


def wvotes(w, y, x):
    return sum(w[z] for z in range(len(w)) if pc(z ^ y) < pc(z ^ x))


def w_cs_empty(w):
    n = sum(w)
    for x in range(len(w)):
        if not any(2 * wvotes(w, y, x) > n for y in range(len(w)) if y != x):
            return False
    return True


def compositions(n, k):
    for c in itertools.combinations(range(1, n), k - 1):
        b = (0,) + c + (n,)
        yield [b[t + 1] - b[t] for t in range(k)]


expected = [0, 0, 0, 0, 0, 8, 0, 56, 0, 232]
if MUT == 4:
    expected = [0, 0, 0, 0, 0, 9, 0, 56, 0, 232]
got = [sum(1 for w in compositions(n, 8) if w_cs_empty(w)) for n in range(8, 18)]
record("D1 Q3+pendants CS-empty counts n=8..17", got == expected, str(got))

paper_ex = [3, 1, 1, 2, 1, 2, 2, 1]  # pendants: two at 000, one each at 011, 101, 110
D13 = None
n13 = 13
edges13 = [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < u ^ (1 << b)]
nxt = 8
for x in range(8):
    for _ in range(paper_ex[x] - 1):
        edges13.append((x, nxt))
        nxt += 1
D13 = apsp(13, adj_from_edges(13, edges13))
v_0_7 = sum(1 for k in range(13) if D13[k][7] < D13[k][0])
record("D2 paper's 13-node median example: CS empty, 111 beats 000 by 7 votes",
       cs_set(13, D13) == [] and v_0_7 == 7 and w_cs_empty(paper_ex), "votes=%d" % v_0_7)

# ---------------------------------------------------------------- E
def tau_star(d):
    if MUT == 3:
        return 1 - Fraction(d // 2, 2 * d)
    return 1 - Fraction(d // 2 + 1, 2 * d)


ok_e1 = all(tau_star(d) == Fraction(1, 2) + Fraction((d - 1) // 2, 2 * d) for d in range(1, 61))
record("E1 tau*(d) equals Fritsch-Wattenhofer mat(t) for d=1..60", ok_e1)


def bound_bruteforce(d, wmax):
    N = 1 << d
    bad = 0
    for w in itertools.product(range(wmax + 1), repeat=N):
        n = sum(w)
        if n == 0:
            continue
        a = tau_star(d)
        side_ok = all(sum(w[z] for z in range(N) if not z >> s & 1) >= a * n for s in range(d))
        if side_ok and 2 * wvotes(w, N - 1, 0) > n:
            bad += 1
    return bad


record("E2 bound holds: d=3 weights 0..3, d=4 weights 0..1",
       bound_bruteforce(3, 3) == 0 and bound_bruteforce(4, 1) == 0)

ok_e3 = True
for d in range(3, 11):
    r = d // 2 + 1
    N = 1 << d
    M = math.comb(d, r)
    B = 1000
    a1 = sum(1 for x in range(1, N) if pc(x) < r)
    a2 = sum(1 for x in range(1, N) if pc(x) > r)
    w = [B if pc(x) == r else 1 for x in range(N)]
    w[0] = M * B + a2 - a1 - 1
    n = sum(w)
    sides = [sum(w[z] for z in range(N) if not z >> s & 1) for s in range(d)]
    ratio = Fraction(min(sides), n)
    a = tau_star(d)
    ok_e3 = ok_e3 and 2 * wvotes(w, N - 1, 0) > n and a - Fraction(1, 100) < ratio < a and min(sides) * 2 > n
record("E3 tightness constructions d=3..10 (B=1000)", ok_e3)

npass = sum(1 for _, ok in RESULTS if ok)
print("CHECKS_PASSED=%d/%d" % (npass, len(RESULTS)))
print("STATUS=" + ("PASS_ALL" if npass == len(RESULTS) else "FAIL"))
sys.exit(0 if npass == len(RESULTS) else 1)
