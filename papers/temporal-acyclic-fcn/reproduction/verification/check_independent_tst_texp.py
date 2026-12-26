"""Independent exhaustive small-case checker for a note on arXiv:2612.39701v1
(Komusiewicz, Majumdar, Morawietz, Sommer: Restless Paths, Spanning Trees, and
Exploration in Nearly Temporally Acyclic Graphs). Strict temporal paths only.

  A  Temporal Spanning Tree (strict): a re-implementation of the pivot /
     component-tree / unique-bi-path characterisation behind the FPT claim for
     fvn + fcn (feedback connection set F given) is compared with brute force
     over every spanning tree, on all label assignments with label sets from
     {1,2,3} on the 4-vertex footprints C4, paw and diamond, and label sets of
     size >= 2 on K4 (F = a minimum
     strict feedback connection set). Every tree it outputs is re-checked for
     temporal connectivity, and bi-path uniqueness is counted.
  B  Always-connected, strictly temporally acyclic temporal graphs whose
     footprint is the cycle C_k: maximum lifetime is 2 for k = 3 and k for
     k = 4, 5, 6 (exhaustive over all snapshot sequences).
  C  Always-connected, strictly temporally acyclic temporal graphs on n = 4, 5
     vertices with a non-tree footprint: maximum lifetime equals n (so lifetime
     >= 2n - 1 forces a static tree), and every footprint edge has frequency
     >= L - (n - 2) (spanning-tree snapshots, exhaustive).
  D  Temporal Exploration for lifetime L <= n on strictly temporally acyclic
     graphs (no connectivity assumption): a polynomial dynamic programme
     (non-backtracking walks plus at most one immediate bounce) agrees with
     brute force on every acyclic sequence with n = 4, L = 3 and L = 4.

Usage: python3 check_independent_tst_texp.py [--mutate K]   (K = 1..6)
Exit code 0 iff every check passes.
"""
import sys
import itertools

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
    MUT = int(sys.argv[2])

NEG = -10 ** 9
POS = 10 ** 9


def connected(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == n


def has_strict_cycle(n, edges, labs, skip):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        if i in skip:
            continue
        for t in labs[i]:
            adj[u].append((v, t))
            adj[v].append((u, t))
    for s in range(n):
        st = [(s, NEG, 1 << s, 0)]
        while st:
            u, tc, mask, ln = st.pop()
            for w, t in adj[u]:
                if t <= tc:
                    continue
                if w == s and ln >= 2:
                    return True
                if not (mask >> w) & 1:
                    st.append((w, t, mask | (1 << w), ln + 1))
    return False


def min_fcs(n, edges, labs):
    for k in range(0, 3):
        for F in itertools.combinations(range(len(edges)), k):
            if not has_strict_cycle(n, edges, labs, set(F)):
                return list(F)
    return None


def tc_strict(n, tedges, tlabs):
    tes = sorted((t, u, v) for (u, v), ls in zip(tedges, tlabs) for t in ls)
    for s in range(n):
        ea = [POS] * n
        ea[s] = NEG
        i = 0
        while i < len(tes):
            t = tes[i][0]
            j = i
            upd = []
            while j < len(tes) and tes[j][0] == t:
                _, u, v = tes[j]
                if ea[u] < t:
                    upd.append(v)
                if ea[v] < t:
                    upd.append(u)
                j += 1
            for w in upd:
                if ea[w] > t:
                    ea[w] = t
            i = j
        if max(ea) >= POS:
            return False
    return True


def brute_tst(n, edges, labs):
    for T in itertools.combinations(range(len(edges)), n - 1):
        te = [edges[i] for i in T]
        if connected(n, te) and tc_strict(n, te, [labs[i] for i in T]):
            return True
    return False


# ---------------------------------------------------------------- block A
def step(lab, lat, ear):
    """Extend a bi-path by one edge with label set lab, away from the root.
    lat: the vertex must be reached before time lat (towards the root);
    ear: the vertex is left after time ear (away from the root)."""
    a = NEG
    b = POS
    for t in lab:
        if MUT == 1:
            if t <= lat and t > a:
                a = t
        else:
            if t < lat and t > a:
                a = t
        if t > ear and t < b:
            b = t
    if a == NEG or b == POS:
        return None
    return (a, b)


def admissible(n, edges, labs, hset, roots):
    """roots: dict root -> (lat, ear). Enumerate all simple paths from the roots
    inside H (edge indices hset). Returns (info, maxcount) where info[w] =
    (parent, lat, ear) for the unique feasible bi-path, maxcount = max number of
    distinct feasible bi-paths of a vertex."""
    adj = [[] for _ in range(n)]
    for i in hset:
        u, v = edges[i]
        adj[u].append((v, i))
        adj[v].append((u, i))
    found = {}
    for r, (lat, ear) in roots.items():
        st = [(r, lat, ear, 1 << r, (r,))]
        while st:
            y, la, ea, mask, path = st.pop()
            for w, i in adj[y]:
                if (mask >> w) & 1 or w in roots:
                    continue
                nxt = step(labs[i], la, ea)
                if nxt is None:
                    continue
                p2 = path + (w,)
                found.setdefault(w, []).append((p2, y, nxt[0], nxt[1]))
                st.append((w, nxt[0], nxt[1], mask | (1 << w), p2))
    info = {}
    mx = 0
    for w, lst in found.items():
        paths = set(x[0] for x in lst)
        mx = max(mx, len(paths))
        p2, y, a, b = lst[0]
        info[w] = (y, a, b)
    return info, mx


def own_tst(n, edges, labs, F):
    """Returns (answer, uniqueness_violations, unsound_trees)."""
    Fs = set(F)
    H = [i for i in range(len(edges)) if i not in Fs]
    times = sorted(set(t for l in labs for t in l))
    viol = 0
    bad = 0
    starts = []
    for p in range(n):
        for t in times:
            starts.append(([({p: (t, t - 1)}, H)], [], None))
    for e in range(len(edges)):
        x, y = edges[e]
        for t in labs[e]:
            if e in Fs:
                starts.append(([({x: (t, t)}, H), ({y: (t, t)}, H)], [e], e))
            else:
                starts.append(([({x: (t, t), y: (t, t)}, [i for i in H if i != e])], [], e))
    for comps0, used0, pe in starts:
        base = []
        for roots, hs in comps0:
            info, mx = admissible(n, edges, labs, hs, roots)
            if mx > 1:
                viol += 1
            base.append((roots, info))
        stack = [(base, used0, [])]
        while stack:
            comps, used, links = stack.pop()
            res = colour(n, edges, labs, comps, links, pe)
            if res is not None:
                if not tc_strict(n, [edges[i] for i in res], [labs[i] for i in res]):
                    bad += 1
                return True, viol, bad
            if MUT == 5:
                continue
            for e in F:
                if e in used:
                    continue
                for u, v in (edges[e], edges[e][::-1]):
                    for c, (roots, info) in enumerate(comps):
                        if u in roots:
                            la, ea = roots[u]
                        elif u in info:
                            la, ea = info[u][1], info[u][2]
                        else:
                            continue
                        w = step(labs[e], la, ea)
                        if w is None:
                            continue
                        nr = {v: (w[0], w[1])}
                        ninfo, mx = admissible(n, edges, labs, H, nr)
                        if mx > 1:
                            viol += 1
                        stack.append((comps + [(nr, ninfo)], used + [e], links + [(c, u, e)]))
    return False, viol, bad


def colour(n, edges, labs, comps, links, pe):
    fixed = {}
    for c, (roots, info) in enumerate(comps):
        for r in roots:
            if r in fixed:
                return None
            fixed[r] = c
    free = [v for v in range(n) if v not in fixed]
    eidx = {}
    for i, (u, v) in enumerate(edges):
        eidx[(u, v)] = i
        eidx[(v, u)] = i
    for cols in itertools.product(range(len(comps)), repeat=len(free)):
        col = dict(fixed)
        for v, c in zip(free, cols):
            col[v] = c
        ok = True
        for c, u, e in links:
            if col[u] != c:
                ok = False
                break
        if not ok:
            continue
        tree = set()
        for v in free:
            info = comps[col[v]][1]
            if v not in info or col[info[v][0]] != col[v]:
                ok = False
                break
            tree.add(eidx[(v, info[v][0])])
        if not ok:
            continue
        for c, u, e in links:
            tree.add(e)
        if pe is not None:
            tree.add(pe)
        return sorted(tree)
    return None


def block_a():
    g4 = {"C4": [(0, 1), (1, 2), (2, 3), (0, 3)],
          "paw": [(0, 1), (1, 2), (0, 2), (2, 3)],
          "diamond": [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]}
    sets = [list(c) for r in (1, 2, 3) for c in itertools.combinations((1, 2, 3), r)]
    tot = 0
    mism = 0
    viol = 0
    bad = 0
    yes = 0
    byk = {}
    big = [list(c) for c in sets if len(c) >= 2]
    g4["K4"] = [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2), (1, 3)]
    for name, edges in g4.items():
        pool = big if name == "K4" else sets
        for labs in itertools.product(pool, repeat=len(edges)):
            F = min_fcs(4, edges, labs)
            if F is None:
                continue
            b = brute_tst(4, edges, labs)
            a, v, bd = own_tst(4, edges, labs, F)
            tot += 1
            yes += b
            viol += v
            bad += bd
            mism += (a != b)
            byk[len(F)] = byk.get(len(F), 0) + 1
    print("A TST: instances=%d yes=%d by|F|=%s mismatches=%d uniqueness_violations=%d unsound=%d"
          % (tot, yes, dict(sorted(byk.items())), mism, viol, bad))
    return mism == 0 and viol == 0 and bad == 0 and tot == 21609 + 4096 and byk.get(2, 0) > 0


# ---------------------------------------------------------------- paths state (B, C, D)
def extend(paths, snap, n):
    new = set(paths)
    for (s, u, mask) in paths:
        for (a, b) in snap:
            for x, w in ((a, b), (b, a)):
                if x != u:
                    continue
                thr = 4 if MUT == 2 else 3
                if w == s and bin(mask).count("1") >= thr:
                    return None
                if not (mask >> w) & 1:
                    new.add((s, w, mask | (1 << w)))
    if MUT == 3:
        # non-strict relaxation: allow a second move inside the same snapshot
        return extend_once_more(frozenset(new), snap, n)
    return frozenset(new)


def extend_once_more(paths, snap, n):
    new = set(paths)
    for (s, u, mask) in paths:
        for (a, b) in snap:
            for x, w in ((a, b), (b, a)):
                if x == u and w == s and bin(mask).count("1") >= 3:
                    return None
                if x == u and not (mask >> w) & 1:
                    new.add((s, w, mask | (1 << w)))
    return frozenset(new)


def start(n):
    return frozenset((s, s, 1 << s) for s in range(n))


def block_b():
    ok = True
    for k in range(3, 7):
        edges = [(i, (i + 1) % k) for i in range(k)]
        best = [0]

        def dfs(paths, d, seen):
            if d >= 1 and seen == (1 << k) - 1 and d > best[0]:
                best[0] = d
            if d >= k + 2:
                return
            for mi in range(-1, k):
                snap = [e for i, e in enumerate(edges) if i != mi]
                np_ = extend(paths, snap, k)
                if np_ is None:
                    continue
                dfs(np_, d + 1, seen | sum(1 << i for i in range(k) if i != mi))
        dfs(start(k), 0, 0)
        want = 2 if k == 3 else k
        print("B cycle C_%d: max lifetime = %d (claim %d)" % (k, best[0], want))
        ok = ok and best[0] == want
    return ok


def block_c():
    ok = True
    for n in (4, 5):
        allp = list(itertools.combinations(range(n), 2))
        trees = [T for T in itertools.combinations(allp, n - 1) if connected(n, T)]
        tm = [sum(1 << allp.index(e) for e in T) for T in trees]
        memo = {}
        cap = 2 * n - 1
        freq_bad = [0]

        def rec(paths, fp, d):
            key = (paths, fp, d)
            if key in memo:
                return memo[key]
            best = d if (d >= 1 and bin(fp).count("1") >= n) else -1
            if d < cap:
                for T, m in zip(trees, tm):
                    np_ = extend(paths, T, n)
                    if np_ is None:
                        continue
                    r = rec(np_, fp | m, d + 1)
                    if r > best:
                        best = r
            memo[key] = best
            return best
        res = rec(start(n), 0, 0)

        # frequency bound on every acyclic sequence of spanning trees, n = 4, L <= 5
        if n == 4:
            slack = 3 if MUT == 6 else 2

            def fdfs(paths, seq):
                L = len(seq)
                if L >= 1:
                    for e in set(x for T in seq for x in T):
                        f = sum(1 for T in seq if e in T)
                        if f < L - (n - slack):
                            freq_bad[0] += 1
                if L == 5:
                    return
                for T in trees:
                    np_ = extend(paths, T, n)
                    if np_ is not None:
                        fdfs(np_, seq + [T])
            fdfs(start(n), [])
        print("C n=%d: max lifetime with non-tree footprint = %d (claim: < 2n-1 = %d; observed = n)  freq_violations=%d"
              % (n, res, 2 * n - 1, freq_bad[0]))
        ok = ok and res == n and freq_bad[0] == 0
    return ok


def explore_brute(n, snaps, s):
    full = (1 << n) - 1
    cur = {(s, 1 << s)}
    for sn in snaps:
        nxt = set(cur)
        for (u, m) in cur:
            for a, b in sn:
                if a == u:
                    nxt.add((b, m | (1 << b)))
                if b == u:
                    nxt.add((a, m | (1 << a)))
        cur = nxt
    return any(m == full for _, m in cur)


def explore_poly(n, snaps, s):
    L = len(snaps)
    if L <= n - 2:
        return False
    # (a) non-backtracking walk with n-1 moves, waiting allowed
    st = {(s, -1, 0)}
    for sn in snaps:
        nx = set(st)
        for (u, p, k) in st:
            for a, b in sn:
                for x, w in ((a, b), (b, a)):
                    if x == u and w != p:
                        nx.add((w, u, k + 1))
        st = nx
    if any(k >= n - 1 for _, _, k in st):
        return True
    if L != n or MUT == 4:
        return False
    # (b) exactly n moves at times 1..n with one immediate bounce
    # state: (cur, prev, prev2, bounced, just_bounced)
    st = {(s, -1, -1, 0, 0)}
    for sn in snaps:
        nx = set()
        for (u, p, p2, bo, jb) in st:
            for a, b in sn:
                for x, w in ((a, b), (b, a)):
                    if x != u:
                        continue
                    if w != p:
                        if jb and w == p2:
                            continue
                        nx.add((w, u, p if not jb else -1, bo, 0))
                    elif not bo:
                        nx.add((w, u, p2, 1, 1))
        st = nx
    return any(bo for (_, _, _, bo, _) in st)


def block_d():
    n = 4
    allp = list(itertools.combinations(range(n), 2))
    subs = [[e for i, e in enumerate(allp) if (m >> i) & 1] for m in range(1 << len(allp))]
    ok = True
    for L in (3, 4):
        cnt = [0, 0, 0]

        def dfs(paths, seq):
            if len(seq) == L:
                for s in range(n):
                    b = explore_brute(n, seq, s)
                    q = explore_poly(n, seq, s)
                    cnt[0] += 1
                    cnt[1] += b
                    cnt[2] += (b != q)
                return
            for sn in subs:
                np_ = extend(paths, sn, n)
                if np_ is not None:
                    dfs(np_, seq + [sn])
        dfs(start(n), [])
        print("D TEXP n=4 L=%d: (sequence,start) pairs=%d yes=%d mismatches=%d" % (L, cnt[0], cnt[1], cnt[2]))
        ok = ok and cnt[2] == 0 and cnt[1] > 0
    return ok


def main():
    results = []
    for name, fn in (("A", block_a), ("B", block_b), ("C", block_c), ("D", block_d)):
        r = fn()
        results.append((name, r))
        if not r:
            break  # fail fast: later blocks are not run after a failure
    allok = len(results) == 4 and all(r for _, r in results)
    print("RESULT " + " ".join("%s=%s" % (k, "PASS" if r else "FAIL") for k, r in results)
          + (" MUTATION=%d" % MUT if MUT else ""))
    sys.exit(0 if allok else 1)


main()
