import heapq
import itertools
import math
import random


def apsp_floyd_warshall(n, edges):
    inf = 10**12
    dist = [[inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        dk = dist[k]
        for i in range(n):
            dik = dist[i][k]
            if dik >= inf:
                continue
            di = dist[i]
            for j in range(n):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def apsp_dijkstra(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    inf = 10**12
    dist = [[inf] * n for _ in range(n)]
    for src in range(n):
        d = dist[src]
        d[src] = 0
        pq = [(0, src)]
        while pq:
            du, u = heapq.heappop(pq)
            if du != d[u]:
                continue
            for v, w in adj[u]:
                nd = du + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
    return dist


def is_connected(n, edges):
    if n <= 1:
        return True
    adj = [[] for _ in range(n)]
    for u, v, _ in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def delete_vertex(n, edges, v):
    mapping = {}
    idx = 0
    for i in range(n):
        if i != v:
            mapping[i] = idx
            idx += 1
    new_edges = []
    for a, b, w in edges:
        if a != v and b != v:
            new_edges.append((mapping[a], mapping[b], w))
    return n - 1, new_edges


def can_burn_bitmask(n, dist, length):
    if length >= n:
        return True
    full = (1 << n) - 1
    cands = []
    for rad in range(length):
        seen = set()
        lst = []
        for v in range(n):
            mask = 0
            dv = dist[v]
            for x in range(n):
                if dv[x] <= rad:
                    mask |= 1 << x
            if mask not in seen:
                seen.add(mask)
                lst.append(mask)
        cands.append(lst)

    def dfs(round_idx, covered):
        if covered == full:
            return True
        if round_idx == length:
            return False
        rad = length - 1 - round_idx
        for mask in cands[rad]:
            nxt = covered | mask
            if nxt != covered and dfs(round_idx + 1, nxt):
                return True
        return False

    return dfs(0, 0)


def exact_burning_number_bitmask(n, edges):
    dist = apsp_floyd_warshall(n, edges)
    for length in range(1, n + 1):
        if can_burn_bitmask(n, dist, length):
            return length
    return n


def exact_burning_number_bruteforce(n, edges):
    dist = apsp_dijkstra(n, edges)
    for length in range(1, n + 1):
        if length >= n:
            return length
        for seq in itertools.permutations(range(n), length):
            covered = 0
            for t, b in enumerate(seq):
                rad = length - 1 - t
                db = dist[b]
                for x in range(n):
                    if db[x] <= rad:
                        covered |= 1 << x
            if covered == (1 << n) - 1:
                return length
    return n


def make_weighted_fan(m, weight):
    # Vertices 0..m-1 form P_m(1); vertex m is apex v connected to all 0..m-1 with weight W
    edges = [(i, i + 1, 1) for i in range(m - 1)]
    for i in range(m):
        edges.append((m, i, weight))
    return m + 1, edges, m


def make_tight_deletion_family(length_gv, weight):
    """
    Connected graph H_{L, W} with L = length_gv >= 1 and W >= L such that
    b_w(H_{L,W} - v) = L and b_w(H_{L,W}) = L + 1.
    Base H - v: L isolated-like vertices separated by 1000 (star-like or path of weight 1000),
    with v attached to vertex 0 by weight W.
    """
    n = length_gv + 1
    edges = [(0, i, 1000) for i in range(1, length_gv)]
    v = length_gv
    edges.append((0, v, weight))
    return n, edges, v


def run_all_checks():
    checks = 0
    failures = 0

    def check(cond, msg):
        nonlocal checks, failures
        checks += 1
        if not cond:
            failures += 1
            print("FAIL:", msg)

    rng = random.Random(2026121741)

    # 1. Dual APSP & Dual Burning Solver Parity on 25 small graphs
    for idx in range(25):
        n = rng.randint(4, 7)
        edges = [(i - 1, i, rng.choice([1, 2, 3, 10])) for i in range(1, n)]
        for _ in range(rng.randint(0, 2)):
            a, b = rng.sample(range(n), 2)
            edges.append((a, b, rng.choice([1, 2, 5, 20])))
        d1 = apsp_floyd_warshall(n, edges)
        d2 = apsp_dijkstra(n, edges)
        check(d1 == d2, f"APSP mismatch on trial {idx}")
        b1 = exact_burning_number_bitmask(n, edges)
        b2 = exact_burning_number_bruteforce(n, edges)
        check(b1 == b2, f"Burning solver mismatch on trial {idx}: {b1} vs {b2}")

    # 2. Theorem 1: b_w(G) <= b_w(G - v) + 1 across 250 random connected deletions
    tested = 0
    while tested < 250:
        n = rng.randint(4, 9)
        edges = [(rng.randint(0, i - 1), i, rng.choice([1, 2, 3, 5, 25, 100])) for i in range(1, n)]
        for _ in range(rng.randint(1, 4)):
            a, b = rng.sample(range(n), 2)
            edges.append((a, b, rng.choice([1, 2, 4, 15, 100])))
        v = rng.randrange(n)
        nd, ed = delete_vertex(n, edges, v)
        if not is_connected(nd, ed):
            continue
        bw_g = exact_burning_number_bitmask(n, edges)
        bw_gv = exact_burning_number_bitmask(nd, ed)
        check(bw_g <= bw_gv + 1, f"Theorem 1 violated at {tested}: {bw_g} > {bw_gv} + 1")
        tested += 1

    # Tightness family H_{L, W} for L=1,2,3 and W >= L
    for length_gv in (1, 2, 3):
        for weight in (length_gv, length_gv + 2, 20, 100):
            n, edges, v = make_tight_deletion_family(length_gv, weight)
            nd, ed = delete_vertex(n, edges, v)
            bw_g = exact_burning_number_bitmask(n, edges)
            bw_gv = exact_burning_number_bitmask(nd, ed)
            check(bw_gv == length_gv, f"H_{{L,W}}-v mismatch L={length_gv},W={weight}: {bw_gv}")
            check(bw_g == length_gv + 1, f"H_{{L,W}} mismatch L={length_gv},W={weight}: {bw_g}")

    # 3. Theorem 2: Tree-leaf (0, +1) stability across 100 random weighted trees
    for idx in range(100):
        n = rng.randint(4, 10)
        edges = [(rng.randint(0, i - 1), i, rng.choice([1, 2, 3, 10, 50])) for i in range(1, n)]
        deg = [0] * n
        for u, v, _ in edges:
            deg[u] += 1
            deg[v] += 1
        leaves = [i for i in range(n) if deg[i] == 1]
        leaf = rng.choice(leaves)
        nd, ed = delete_vertex(n, edges, leaf)
        bw_t = exact_burning_number_bitmask(n, edges)
        bw_tl = exact_burning_number_bitmask(nd, ed)
        check(bw_tl <= bw_t <= bw_tl + 1, f"Tree-leaf stability violated at {idx}: {bw_tl}, {bw_t}")

    # 4. Theorem 3: Exact Weighted Fan Identity b_w(F_{m,W}) = min(floor(sqrt(m)) + 1, W + 1)
    for m in range(1, 13):
        for weight in range(1, 6):
            n, edges, v = make_weighted_fan(m, weight)
            nd, ed = delete_vertex(n, edges, v)
            bw_fan = exact_burning_number_bitmask(n, edges)
            bw_path = exact_burning_number_bitmask(nd, ed)
            expected_path = math.isqrt(m - 1) + 1
            expected_fan = min(math.isqrt(m) + 1, weight + 1)
            check(bw_path == expected_path, f"Path mismatch m={m}: {bw_path} vs {expected_path}")
            check(bw_fan == expected_fan, f"Fan mismatch m={m},W={weight}: {bw_fan} vs {expected_fan}")

    print(f"CHECKS={checks} FAILURES={failures}")
    return failures == 0


if __name__ == "__main__":
    ok = run_all_checks()
    raise SystemExit(0 if ok else 1)
