#!/usr/bin/env python3
"""Independent exact check of longest paths in subdivided 18-vertex cores.

Reduction: every simple path of the subdivided graph is a simple path b0..bk of
the topological graph (18 core vertices, 3 arm tips; links = 26 chains + 3 arms)
traversing whole links, plus an optional partial piece (1..w-1 edges) into an
unused link at each end; two pieces in the same link e=(b0,bk) need p+q<=w-1.
Paths inside the interior of one chain have length <= w-2.  The total number
of nontrivial paths is counted from this description and compared with the
value printed in arXiv:2612.39454v1, Appendix C, as a test of the reduction.
Usage: python3 -I -B check_agarsky_arms.py [--mutate N]
"""
import sys
from itertools import combinations
from fractions import Fraction

NAMES = "ABCDEFGIJKLMNOPQRS"
EDGES = "AB AJ AP BK BO CD CL CP DN DR EI EL EO FI FJ FQ GI GM GQ JK LN MN OS PS QS RS".split()
W342 = [3, 16, 1, 16, 1, 4, 15, 1, 16, 1, 1, 1, 9, 17, 1, 1, 2, 1, 17, 1, 3, 1, 8, 27, 3, 9]
A342 = [47, 68, 59]
W342_LETTER = [3, 17, 1, 15, 1, 4, 15, 1, 16, 1, 1, 1, 9, 17, 1, 1, 2, 1, 17, 1, 3, 1, 8, 27, 3, 9]
W189 = [4, 11, 1, 10, 1, 3, 10, 1, 10, 1, 1, 1, 6, 12, 1, 1, 1, 1, 10, 1, 3, 1, 6, 18, 2, 7]
W205 = [3, 13, 1, 11, 1, 3, 11, 1, 11, 1, 1, 1, 6, 12, 2, 1, 1, 1, 12, 1, 3, 1, 7, 20, 3, 7]
W354 = [4, 21, 1, 21, 1, 3, 21, 1, 21, 1, 1, 1, 11, 23, 1, 1, 3, 1, 21, 2, 3, 1, 12, 34, 4, 13]
WB = [12, 48, 5, 46, 5, 13, 41, 5, 42, 5, 5, 5, 25, 48, 5, 0, 8, 5, 48, 0, 12, 5, 26, 78, 8, 27]
AB_ = [60, 126, 100]
TABLE1 = ["KBAJFIGQSOELCDNM", "KBAJFIGQSPCLNDR", "MGQFIEOBKJAPCLNDR",
          "MNDCLEOBKJAPSR", "MGQFIEOBKJAPSR", "MGQFIEOSPCLNDR"]

OUT = []
FAILS = [0]


def say(s):
    OUT.append(s)


def check(label, ok):
    say(("PASS " if ok else "FAIL ") + label)
    if not ok:
        FAILS[0] += 1


def build(w, a):
    """Full graph: vertices 0..17 core, then chain interiors, then arms.  Returns
    n, adjacency, links (u, v, weight, interior list from u to v)."""
    n = 18
    links = []
    for name, we in zip(EDGES, w):
        u, v = NAMES.index(name[0]), NAMES.index(name[1])
        inner = list(range(n, n + we - 1))
        n += we - 1
        links.append([u, v, we, inner])
    tips = []
    for X, ax in zip("KMR", a):
        u = NAMES.index(X)
        inner = list(range(n, n + ax - 1))
        n += ax - 1
        tip = n
        n += 1
        tips.append(tip)
        links.append([u, tip, ax, inner])
    adj = [[] for _ in range(n)]
    for u, v, we, inner in links:
        seq = [u] + inner + [v]
        for i in range(len(seq) - 1):
            adj[seq[i]].append(seq[i + 1])
            adj[seq[i + 1]].append(seq[i])
    return n, adj, links, tips


def analyse(w, a):
    n, adj, links, tips = build(w, a)
    branch = list(range(18)) + tips
    inc = {}
    for li, (u, v, we, inner) in enumerate(links):
        inc.setdefault(u, []).append(li)
        inc.setdefault(v, []).append(li)
    ends = {}
    for li, (u, v, we, inner) in enumerate(links):
        ends[li] = (u, v)

    def piece(li, b, p):
        u, v, we, inner = links[li]
        seq = inner if b == u else inner[::-1]
        m = 0
        for x in seq[:p]:
            m |= 1 << x
        return m

    def options(b, usedlinks):
        out = [(-1, 0)]
        for li in inc[b]:
            if li not in usedlinks and links[li][2] >= 2:
                for p in range(1, links[li][2]):
                    out.append((li, p))
        return out

    best = [-1]
    found = []
    total = [0]
    # interior-only paths
    for u, v, we, inner in links:
        if we >= 3:
            total[0] += (we - 1) * (we - 2) // 2
            if we - 2 > best[0]:
                best[0] = we - 2
                found.clear()
            if we - 2 == best[0]:
                found.append(("interior", u, v))

    def consider(length, mk):
        if length > best[0]:
            best[0] = length
            found.clear()
        if length == best[0]:
            found.append(mk())

    def handle(seq, usedlinks, full, vmask):
        b0, bk = seq[0], seq[-1]
        if len(seq) == 1:
            ho = [(li, links[li][2] - 1) for li in inc[b0] if links[li][2] >= 2]
            s = sum(p for _, p in ho)
            total[0] += s + sum(x * y for (_, x), (_, y) in combinations(ho, 2))
            maxs = sorted([p for _, p in ho], reverse=True)
            top = sum(maxs[:2])
            if top < best[0]:
                return
            for (l1, p1), (l2, p2) in combinations([(-1, 0)] + ho, 2):
                if p1 + p2 == top:
                    consider(top, lambda l1=l1, p1=p1, l2=l2, p2=p2:
                             vmask | (piece(l1, b0, p1) if l1 >= 0 else 0) | piece(l2, b0, p2))
            return
        if b0 > bk:
            return
        hl = [li for li in inc[b0] if li not in usedlinks]
        tl = [li for li in inc[bk] if li not in usedlinks]
        hs = 1 + sum(links[li][2] - 1 for li in hl)
        ts = 1 + sum(links[li][2] - 1 for li in tl)
        cnt = hs * ts
        shared = [li for li in hl if li in tl]
        for li in shared:
            we = links[li][2]
            cnt -= we * (we - 1) // 2
        total[0] += cnt
        hmax = max([0] + [links[li][2] - 1 for li in hl])
        tmax = max([0] + [links[li][2] - 1 for li in tl])
        if full + hmax + tmax < best[0]:
            return
        for lh, p in options(b0, usedlinks):
            for lt, q in options(bk, usedlinks):
                if lh >= 0 and lh == lt and p + q > links[lh][2] - 1:
                    continue
                if full + p + q >= best[0]:
                    consider(full + p + q, lambda lh=lh, p=p, lt=lt, q=q:
                             vmask | (piece(lh, b0, p) if lh >= 0 else 0) | (piece(lt, bk, q) if lt >= 0 else 0))

    def dfs(seq, usedlinks, full, vmask):
        handle(seq, usedlinks, full, vmask)
        b = seq[-1]
        for li in inc[b]:
            if li in usedlinks:
                continue
            u, v, we, inner = links[li]
            c = v if b == u else u
            if (vmask >> c) & 1:
                continue
            m = vmask | (1 << c)
            for x in inner:
                m |= 1 << x
            usedlinks.add(li)
            seq.append(c)
            dfs(seq, usedlinks, full + we, m)
            seq.pop()
            usedlinks.discard(li)

    for b in branch:
        dfs([b], set(), 0, 1 << b)
    paths = []
    for f in found:
        if not isinstance(f, tuple) and f not in paths:
            paths.append(f)
    # paths: distinct vertex sets of longest paths; len(found): number of longest paths
    return n, adj, links, best[0], paths, len(found), total[0]


def mu(paths, n):
    allm = (1 << n) - 1
    for k in range(1, min(len(paths), 8) + 1):
        for c in combinations(paths, k):
            m = allm
            for p in c:
                m &= p
            if m == 0:
                return k
    return 0  # 0 means: no empty intersection found (mu = infinity)


def bipartite(n, adj):
    col = [-1] * n
    for s in range(n):
        if col[s] >= 0:
            continue
        col[s] = 0
        st = [s]
        while st:
            u = st.pop()
            for v in adj[u]:
                if col[v] < 0:
                    col[v] = 1 - col[u]
                    st.append(v)
                elif col[v] == col[u]:
                    return False
    return True


def dist_from(n, adj, mask):
    d = [-1] * n
    q = [x for x in range(n) if (mask >> x) & 1]
    for x in q:
        d[x] = 0
    i = 0
    while i < len(q):
        u = q[i]
        i += 1
        for v in adj[u]:
            if d[v] < 0:
                d[v] = d[u] + 1
                q.append(v)
    return d


def min_dist_sum(n, adj, paths):
    ds = [dist_from(n, adj, p) for p in paths]
    return min(sum(d[v] for d in ds) for v in range(n))


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def run(mut):
    cases = []
    w342 = list(W342)
    if mut == 5:
        w342 = list(W342_LETTER)
    if mut == 1:
        w342[23] += 1   # PS weight 27 -> 28
    a342 = list(A342)
    if mut == 2:
        a342[0] -= 1
    # 1. Agarsky G1 (PDF Figure 1)
    n, adj, links, L, paths, nf, tot = analyse(w342, a342)
    say("G342: |V|=%d |E|=%d L=%d longest=%d nontrivial_paths=%d" % (n, sum(len(x) for x in adj) // 2, L, len(paths), tot))
    check("G342 |V|=342 |E|=350", n == 342 and sum(len(x) for x in adj) == 700)
    check("G342 nontrivial paths up to reversal = 13686559 (Appendix C)", tot == 13686559)
    check("G342 L=244 with exactly 6 longest paths (Theorem 1)", L == 244 and nf == 6 and len(paths) == 6)
    m = mu(paths, n)
    check("G342 mu=6", m == 6)
    allm = (1 << n) - 1
    fives = sorted(popcount(allm & eval_and(c)) for c in combinations(paths, 5))
    say("G342 five-path intersection sizes: %s" % fives)
    check("G342 five-path sizes 1,33,34,36,61,79 (Appendix C)", fives == [1, 33, 34, 36, 61, 79])
    core = []
    for p in paths:
        core.append(sorted(NAMES[x] for x in range(18) if (p >> x) & 1))
    want = [sorted(set(r)) for r in TABLE1]
    check("G342 longest paths = Table 1 core vertex sets", sorted(core) == sorted(want))
    ms = min_dist_sum(n, adj, paths)
    check("G342 min distance sum = 1 (Corollary 5, t=1)", ms == 1)
    # 2. Agarsky G_2 (t=2): 692 vertices, bipartite, min distance sum 2
    t2 = 3 if mut == 3 else 2
    if True:
        n2, adj2, l2, L2, p2, nf2, tot2 = analyse([t2 * x for x in W342], [t2 * x for x in A342])
        check("G_2 |V|=692, L=488, 6 longest (Theorem 4, t=2)", n2 == 692 and L2 == 488 and len(p2) == 6)
        check("G_2 bipartite (Corollary 6)", bipartite(n2, adj2))
        check("G_2 min distance sum = 2 = (692+8)/350 (Corollary 5)", min_dist_sum(n2, adj2, p2) == 2)
    # 3. Letter's transcription of G1 weights (AJ=17, BK=15): a different graph
    n3, adj3, l3, L3, p3, nf3, tot3 = analyse(W342_LETTER, A342)
    check("letter's 'Agarsky' weights differ from PDF Figure 1 (AJ,BK)", W342_LETTER != W342)
    check("letter's weights: L=244, 6 longest, paths=13689173 (not 13686559)", L3 == 244 and len(p3) == 6 and tot3 == 13689173)
    # path totals below were also obtained by a separate brute-force DFS on the full graphs
    check("path totals G189 4224968, G205 4980199, G273 8929990, G354 15124876",
          analyse(W189, [17, 31, 25])[6] == 4224968 and analyse(W205, [17, 34, 27])[6] == 4980199 and
          analyse(W342_LETTER, [24, 45, 36])[6] == 8929990 and analyse(W354, [30, 58, 47])[6] == 15124876)
    # 4. Claimed records: refuted
    claims = [("G273", W342_LETTER, [24, 45, 36], 273, 198, 6, 200),
              ("G189", W189, [17, 31, 25], 189, 136, 23, 137),
              ("G205", W205, [17, 34, 27], 205, 148, 20, 149),
              ("G354", W354, [30, 58, 47], 354, 256, 6, 257)]
    if mut == 4:
        claims[1] = ("G189", W189, [17, 31, 25], 189, 136, 23, 136)
    for name, w, a, nv, Lc, kc, Lreal in claims:
        n4, adj4, l4, L4, p4, nf4, tot4 = analyse(w, a)
        m4 = mu(p4, n4)
        say("%s: |V|=%d claimed L=%d, actual L=%d, longest paths=%d (claimed %d), vertex sets=%d, mu=%s, bipartite=%s" %
            (name, n4, Lc, L4, nf4, kc, len(p4), m4 if m4 else "inf", bipartite(n4, adj4)))
        check("%s actual L=%d > claimed %d, only 2 longest paths (1 vertex set), mu=inf" % (name, Lreal, Lc),
              n4 == nv and L4 == Lreal and L4 > Lc and nf4 == 2 and len(p4) == 1 and m4 == 0)
    # 5. Claimed family H_1 = w_base + w_273
    wh = [x + y for x, y in zip(WB, W342_LETTER)]
    ah = [x + y for x, y in zip(AB_, [24, 45, 36])]
    n5, adj5, l5, L5, p5, nf5, tot5 = analyse(wh, ah)
    say("H_1: |V|=%d claimed L=764, actual L=%d, longest paths=%d, vertex sets=%d" % (n5, L5, nf5, len(p5)))
    check("H_1 |V|=1086, actual L=779 > 764, 2 longest paths, mu=inf", n5 == 1086 and L5 == 779 and nf5 == 2 and mu(p5, n5) == 0)
    # 6. Agarsky core with arms shortened by k (exploratory)
    for k, want_n, want_cnt, want_mu in [(20, 282, 6, 6), (21, 279, 8, 6)]:
        n6, adj6, l6, L6, p6, nf6, tot6 = analyse(W342, [x - k for x in A342])
        m6 = mu(p6, n6)
        say("arms-%d: |V|=%d L=%d longest paths=%d vertex sets=%d mu=%s" % (k, n6, L6, nf6, len(p6), m6 if m6 else "inf"))
        ok = n6 == want_n and nf6 == want_cnt and (want_mu is None or m6 == want_mu)
        check("arms shortened by %d: |V|=%d with %d longest paths" % (k, want_n, want_cnt), ok)
        if k == 20:
            check("arms-20 min distance sum = 1, so d_6 >= 1/282 (EFKT ratio)", min_dist_sum(n6, adj6, p6) == 1)
            check("arms-20 longest paths = Table 1 core sets", sorted(sorted(NAMES[x] for x in range(18) if (p >> x) & 1) for p in p6) == sorted(want))
    # 7. constants
    check("5/813 > 1/350 (larger linear coefficient), ratio 1750/813", Fraction(5, 813) > Fraction(1, 350) and Fraction(5, 813) / Fraction(1, 350) == Fraction(1750, 813))


def eval_and(c):
    m = -1
    for p in c:
        m &= p
    return m


def main():
    mut = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        mut = int(sys.argv[2])
    run(mut)
    for s in OUT:
        sys.stdout.write(s + "\n")
    sys.stdout.write("RESULT %s fails=%d\n" % ("OK" if FAILS[0] == 0 else "FAIL", FAILS[0]))
    return 0 if FAILS[0] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
