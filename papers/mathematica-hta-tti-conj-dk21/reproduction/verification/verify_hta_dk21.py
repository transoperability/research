"""Exact integer checks for D_K(T) <= D_K(P_n), K = 21, every tree T of order n >= 2K.

Part 1  2K <= n <= N0-1: exact maximum of D_K over all non-path trees (dynamic program)
        and the extremal witness (P_{n-1} with a leaf attached to its second vertex).
Part 2  n >= N0: minimum lower sum at n = N0, N0+1, sharpness at N0-1,
        and the allocation inequality (including upper separation from n = 52).
Part 3  controls: the dynamic program against all trees of order at most 9,
        and the path formulas.
CLI:    no args -> full verification (exit 0 on PASS)
        --negative -> mutates expected gap from n-6 to n-5 (exit 1 on caught failure)
        unknown args -> exit 2
Standard library only; integers only; no files are read or written.
"""

import sys

K = 21
N0 = 61
NEG = -10**12
INF = 10**12


def need(cond, msg):
    if not cond:
        raise SystemExit("FAIL " + msg)


# ---------------------------------------------------------------- Part 1
def blank(s, k):
    return [[NEG] * (min(k - 1, s - a) + 1) for a in range(min(s, k) + 1)]


def join(out, x, y, k):
    """out = max(out, best way to put two disjoint vertex families side by side)."""
    for a, rx in enumerate(x):
        for b in range(min(len(y) - 1, k - a) + 1):
            ry = y[b]
            ro = out[a + b]
            for q, v in enumerate(rx):
                if v > NEG // 2:
                    hi = min(len(ry), k - q)
                    ro[q:q + hi] = [w if w > v + r else v + r
                                    for w, r in zip(ro[q:q + hi], ry)]


def merge(out, x):
    for ro, rx in zip(out, x):
        for q, v in enumerate(rx):
            if v > ro[q]:
                ro[q] = v


def add_root(out, forest, s, n, k):
    """Put a root above a forest of size s-1; its edge adds (a-q)(n-2s)."""
    step = n - 2 * s
    for a, row in enumerate(forest):
        for q, v in enumerate(row):
            if v <= NEG // 2:
                continue
            for aa, qq in ((a, q), (a + 1, q), (a, q + 1)):
                if aa <= k and qq <= k - 1:
                    w = v + (aa - qq) * step
                    if w > out[aa][qq]:
                        out[aa][qq] = w


def corner(x, y, k):
    best = NEG
    for a, rx in enumerate(x):
        b = k - a
        if b < len(y):
            ry = y[b]
            for q, v in enumerate(rx):
                r = k - 1 - q
                if r < len(ry) and v > NEG // 2 and v + ry[r] > best:
                    best = v + ry[r]
    return best


def exact_gap(n, k):
    """(D_k(P_n), max of D_k over trees of order n other than P_n)."""
    m = n // 2
    path = [[[0]]]          # endpoint-rooted path of size s
    other = [blank(0, k)]   # every other rooted tree of size s
    any_ = [[[0]]]
    two = [blank(0, k)]     # forests with at least two components, sizes <= m
    one = [[[0]]]           # forests with at least one component
    for s in range(1, n):
        if s <= m:
            p = blank(s, k)
            add_root(p, path[s - 1], s, n, k)
            o = blank(s, k)
            if s > 1:
                add_root(o, other[s - 1], s, n, k)
                add_root(o, two[s - 1], s, n, k)
            e = blank(s, k)
            merge(e, p)
            merge(e, o)
            path.append(p)
            other.append(o)
            any_.append(e)
        t = blank(s, k)
        for x in range(1, min(m, s // 2) + 1):
            join(t, any_[x], one[s - x], k)
        g = blank(s, k)
        merge(g, t)
        if s <= m:
            merge(g, any_[s])
        two.append(t)
        one.append(g)
    r = n - 1 - m
    best = max(corner(other[m], any_[r], k), corner(any_[m], other[r], k))
    for x in range(1, (n - 1) // 3 + 1):
        best = max(best, corner(any_[x], two[n - 1 - x], k))
    return corner(path[m], path[r], k), best


def extremal_witness_dk(n, k):
    """D_k for P_{n-1} with an extra leaf attached to its second vertex (index 1)."""
    # Vertices 0..n-2 form a path; vertex n-1 is adjacent to vertex 1.
    L = n - 1
    trans = []
    for u in range(L):
        s = sum(abs(u - v) for v in range(L)) + (abs(u - 1) + 1)
        trans.append(s)
    # Vertex n-1: distance to u in 0..L-1 is abs(u - 1) + 1
    trans.append(sum(abs(u - 1) + 1 for u in range(L)))
    trans.sort()
    return sum(trans[-k:]) - sum(trans[:k])


# ---------------------------------------------------------------- Part 2
def min_lower(n, k):
    """Minimum over all trees of order n of the k smallest centroid-shifted weights."""
    m = n // 2
    top = k - 1
    forest = [[INF] * k for _ in range(n)]
    forest[0][0] = 0
    single = [None] * (m + 1)
    for s in range(1, n):
        best = forest[s]
        if s <= m:
            single[s] = [0] + [q * (n - 2 * s) + forest[s - 1][q - 1] if q <= s else INF
                               for q in range(1, k)]
            best[:] = single[s]
        for x in range(1, min(m, s // 2) + 1):
            for a in range(min(x, top) + 1):
                u = single[x][a]
                row = forest[s - x]
                for q in range(k - a):
                    if u + row[q] < best[a + q]:
                        best[a + q] = u + row[q]
    return forest[n - 1][top]


def path_weights(n):
    m = n // 2
    return sorted([0] + [d * (n - 2 * s + d - 1)
                         for s in (m, n - 1 - m) for d in range(1, s + 1)])


def partitions(n, top):
    if n == 0:
        yield ()
        return
    for x in range(min(n, top), 0, -1):
        for rest in partitions(n - x, x):
            yield (x,) + rest


def allocation_check(k, n0):
    """Inequality (5) for every allocation with r >= 3 parts and all n >= n0.

    Returns (partition_count, min_margin_4num_at_n0, min_margin_partition).
    With c = (r-2)^2 / sum(1/a_i), multiply by 4 * den(c) to stay in integers.
    """
    a, b = (k + 1) // 2, k // 2
    lin = lambda p: sum(x * (x - 1) // 2 for x in p)
    sq = lambda p: sum((x - 1) * x * (2 * x - 1) // 6 for x in p)
    count = 0
    M = n0 - 1              # N = M/2
    min_val_scaled = None
    min_part = None
    for p in partitions(k, k):
        if len(p) < 3:
            continue
        prod = 1
        for x in p:
            prod *= x
        num = (len(p) - 2) ** 2 * prod
        den = sum(prod // x for x in p)
        dj = lin((a, b)) - lin(p)
        dq = sq(p) - sq((a, b))
        lhs = num * M * M - 4 * den * M * dj - 4 * den * dq - den * k
        need(lhs > 0, "allocation %s at n0=%d" % (p, n0))
        need(num * M > 2 * den * dj, "allocation slope %s at n0=%d" % (p, n0))
        # Compare lhs / (4 * den) using exact cross-multiplication
        if min_val_scaled is None or lhs * min_val_scaled[1] < min_val_scaled[0] * (4 * den):
            min_val_scaled = (lhs, 4 * den)
            min_part = p
        count += 1
    return count, min_val_scaled, min_part


# ---------------------------------------------------------------- Part 3
def rooted(n, memo={1: [()]}):
    if n not in memo:
        found = set()

        def rec(rem, cap, cur):
            if rem == 0:
                found.add(cur)
                return
            for s in range(1, rem + 1):
                for t in rooted(s):
                    if cap is None or (s, t) <= cap:
                        rec(rem - s, (s, t), cur + (t,))
        rec(n - 1, None, ())
        memo[n] = sorted(found)
    return memo[n]


def transmissions(tree):
    adj = []

    def build(t, parent):
        i = len(adj)
        adj.append([])
        if parent is not None:
            adj[i].append(parent)
            adj[parent].append(i)
        for c in t:
            build(c, i)
    build(tree, None)
    out = []
    for u in range(len(adj)):
        dist = {u: 0}
        queue = [u]
        for x in queue:
            for y in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1
                    queue.append(y)
        out.append(sum(dist.values()))
    return sorted(out), max(len(x) for x in adj) <= 2


def small_orders():
    cases = 0
    for n in range(4, 10):
        data = [transmissions(t) for t in rooted(n)]
        for k in range(1, n // 2 + 1):
            gap = [(sum(t[-k:]) - sum(t[:k]), is_path) for t, is_path in data]
            direct = (max(g for g, p in gap if p), max(g for g, p in gap if not p))
            need(direct == exact_gap(n, k), "small order n=%d k=%d" % (n, k))
            cases += 1
    return cases


def main():
    args = sys.argv[1:]
    negative = False
    if args == ["--negative"]:
        negative = True
    elif args:
        print("UNKNOWN_ARG=" + args[0])
        raise SystemExit(2)

    cases = small_orders()
    print("control: DP equals enumeration of all trees, 4 <= n <= 9:", cases, "cases", flush=True)
    for n in range(2 * K, 2 * N0):
        w = path_weights(n)
        m = n // 2
        gap = sum(w[-K:]) - sum(w[:K])
        need(sum(w[:K]) == 770, "path lower sum")
        need(gap == (21 * m * m - 221 * m if n % 2 == 0 else 21 * m * m - 200 * m - 100), "path formula")
    print("path formulas: OK", flush=True)

    lam61 = min_lower(N0, K)
    lam62 = min_lower(N0 + 1, K)
    lam60 = min_lower(N0 - 1, K)
    need(lam61 == sum(path_weights(N0)[:K]), "lower sum N0")
    need(lam62 == sum(path_weights(N0 + 1)[:K]), "lower sum N0+1")
    need(lam60 == 762 and lam60 < sum(path_weights(N0 - 1)[:K]), "N0 sharpness")
    print("lower sums at n = %d, %d: OK (sharpness lambda(%d)=%d < 770)" % (N0, N0 + 1, N0 - 1, lam60), flush=True)

    count, (num_m, den_m), min_part = allocation_check(K, N0)
    # Also confirm upper allocation separates from n = 52 with exact min margin 22 at (7, 7, 7)
    _, (num52, den52), part52 = allocation_check(K, 52)
    need(num52 == 22 * den52 and part52 == (7, 7, 7), "allocation min margin n=52")
    # Check exact fraction 979/4 for min_part at N0=61
    need(num_m * 4 == 979 * den_m and min_part == (10, 10, 1), "allocation min margin")
    print("allocation inequality: %d partitions OK (upper separates from n=52; min margin at n=%d is 979/4 at %s)"
          % (count, N0, min_part), flush=True)

    for n in range(2 * K, N0):
        p, other = exact_gap(n, K)
        w = path_weights(n)
        need(p == sum(w[-K:]) - sum(w[:K]), "path value n=%d" % n)
        expected_gap = (n - 5) if negative else (n - 6)
        need(p - other == expected_gap, "gap mutated n=%d: actual=%d expected=%d" % (n, p - other, expected_gap))
        need(p - extremal_witness_dk(n, K) == n - 6, "witness n=%d" % n)
    print("exact maximum, %d <= n <= %d: best non-path tree is n-6 below the path (attained by leaf on vertex 2)"
          % (2 * K, N0 - 1), flush=True)
    print("PASS", flush=True)


if __name__ == "__main__":
    main()
