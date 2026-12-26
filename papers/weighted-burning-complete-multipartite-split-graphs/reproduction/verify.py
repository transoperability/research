import heapq
import itertools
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


def make_multipartite(parts, weight):
    edges = []
    offsets = []
    cur = 0
    for p in parts:
        offsets.append(list(range(cur, cur + p)))
        cur += p
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            for u in offsets[i]:
                for v in offsets[j]:
                    edges.append((u, v, weight))
    return cur, edges


def formula_multipartite(parts, weight):
    n_total = sum(parts)
    n_min = min(parts)
    return min(n_total, max(weight + 1, n_min), 2 * weight + 1)


def make_split_graph(k, m, w_clique, w_bridge):
    edges = []
    for i in range(k):
        for j in range(i + 1, k):
            edges.append((i, j, w_clique))
    for i in range(k):
        for j in range(k, k + m):
            edges.append((i, j, w_bridge))
    return k + m, edges


def formula_split_graph(k, m, w_clique, w_bridge):
    d_c = min(w_clique, 2 * w_bridge)
    # Check each L from 1 to k+m
    for length in range(1, k + m + 1):
        if length >= max(w_bridge, d_c) + 1:
            return length
        if length <= w_bridge:
            # I_m needs m dedicated rounds; remaining L - m rounds must burn K_k
            if length >= m + k:
                return length
            if length >= m + 1 and length - 1 >= d_c:
                return length
        else:
            # W_B + 1 <= L <= D_C: 1 source in K_k covers I_m, remaining k-1 in K_k need k-1 rounds
            if length >= min(k, m):
                return length
    return k + m


def run_all_checks():
    checks = 0
    failures = 0

    def check(cond, msg):
        nonlocal checks, failures
        checks += 1
        if not cond:
            failures += 1
            print("FAIL:", msg)

    rng = random.Random(2026121743)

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

    # 2. Theorem 1: Complete Multipartite Formula across diverse parts and weights
    part_configs = [
        (1, 1), (1, 5), (2, 2), (2, 4), (3, 3), (3, 5), (4, 5),
        (1, 2, 3), (2, 2, 2), (2, 3, 4), (3, 3, 3), (1, 1, 2, 3), (2, 2, 2, 2)
    ]
    for parts in part_configs:
        for w in (1, 2, 3, 4, 5, 10):
            n, edges = make_multipartite(parts, w)
            bw = exact_burning_number_bitmask(n, edges)
            exp = formula_multipartite(parts, w)
            check(bw == exp, f"Multipartite mismatch parts={parts}, w={w}: {bw} vs {exp}")

    # 3. Theorem 2: Complete Split Graph Formula across (k, m, W_C, W_B)
    for k in (1, 2, 3, 4, 5):
        for m in (1, 2, 3, 4):
            for wc in (1, 2, 4, 8):
                for wb in (1, 2, 3, 6):
                    n, edges = make_split_graph(k, m, wc, wb)
                    bw = exact_burning_number_bitmask(n, edges)
                    exp = formula_split_graph(k, m, wc, wb)
                    check(bw == exp, f"Split mismatch k={k},m={m},wc={wc},wb={wb}: {bw} vs {exp}")

    print(f"CHECKS={checks} FAILURES={failures}")
    return failures == 0


if __name__ == "__main__":
    ok = run_all_checks()
    raise SystemExit(0 if ok else 1)
