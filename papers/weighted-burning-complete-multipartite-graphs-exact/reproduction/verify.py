"""Pure-integer dual-solver verification for weighted complete multipartite graphs."""

import heapq
import itertools
import sys

INF = 10 ** 9


def floyd_warshall(n_verts, edges):
    dist = [[INF] * n_verts for _ in range(n_verts)]
    for i in range(n_verts):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n_verts):
        dk = dist[k]
        for i in range(n_verts):
            dik = dist[i][k]
            if dik >= INF:
                continue
            di = dist[i]
            for j in range(n_verts):
                nd = dik + dk[j]
                if nd < di[j]:
                    di[j] = nd
    return dist


def dijkstra_apsp(n_verts, edges):
    adj = [[] for _ in range(n_verts)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    apsp = []
    for src in range(n_verts):
        d = [INF] * n_verts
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
        apsp.append(d)
    return apsp


def build_multipartite(parts, w):
    n_verts = sum(parts)
    part_of = []
    for idx, sz in enumerate(parts):
        part_of.extend([idx] * sz)
    edges = []
    for u in range(n_verts):
        for v in range(u + 1, n_verts):
            if part_of[u] != part_of[v]:
                edges.append((u, v, w))
    return n_verts, edges


def build_hetero_bipartite(a, b, w_mat):
    n_verts = a + b
    edges = []
    for i in range(a):
        for j in range(b):
            edges.append((i, a + j, w_mat[i][j]))
    return n_verts, edges


def burning_number_bitmask(n_verts, dist):
    full = (1 << n_verts) - 1
    for L in range(1, n_verts + 1):
        masks = []
        for r in range(L - 1, -1, -1):
            row = []
            for v in range(n_verts):
                m = 0
                dv = dist[v]
                for x in range(n_verts):
                    if dv[x] <= r:
                        m |= (1 << x)
                row.append(m)
            masks.append(row)

        memo = {}

        def dfs(idx, covered):
            if covered == full:
                return True
            if idx == L:
                return False
            key = (idx, covered)
            if key in memo:
                return False
            row = masks[idx]
            for v in range(n_verts):
                nc = covered | row[v]
                if nc != covered and dfs(idx + 1, nc):
                    return True
            memo[key] = False
            return False

        if dfs(0, 0):
            return L
    return n_verts


def burning_number_bruteforce(n_verts, dist):
    full = (1 << n_verts) - 1
    for L in range(1, n_verts + 1):
        masks = []
        for r in range(L - 1, -1, -1):
            row = []
            for v in range(n_verts):
                m = 0
                dv = dist[v]
                for x in range(n_verts):
                    if dv[x] <= r:
                        m |= (1 << x)
                row.append(m)
            masks.append(row)
        for seq in itertools.product(range(n_verts), repeat=L):
            cov = 0
            for idx, v in enumerate(seq):
                cov |= masks[idx][v]
            if cov == full:
                return L
    return n_verts


def theorem1_exact(parts, w):
    n_total = sum(parts)
    n1 = min(parts)
    if n_total <= w:
        return n_total
    if n1 - 1 <= w:
        return w + 1
    return w + 2


def theorem2_upper_bound(a, b, w_mat, dist):
    e_b_star = min(max(w_mat[i][j] for j in range(b)) for i in range(a))
    e_a_star = min(max(w_mat[i][j] for i in range(a)) for j in range(b))
    radius = min(max(dist[x]) for x in range(a + b))
    return min(
        max(e_b_star + 1, e_a_star + 2),
        max(e_a_star + 1, e_b_star + 2),
        radius + 1,
    )


def main():
    checks = 0
    failures = 0

    # 1. Parity checks: Floyd-Warshall vs Dijkstra & Bitmask DFS vs Brute-force
    parity_parts = [(1, 2), (2, 2), (1, 1, 2), (2, 3), (1, 2, 2)]
    for parts in parity_parts:
        for w in (1, 2, 3, 5):
            nv, edges = build_multipartite(parts, w)
            d_fw = floyd_warshall(nv, edges)
            d_dj = dijkstra_apsp(nv, edges)
            if d_fw != d_dj:
                failures += 1
            b_bm = burning_number_bitmask(nv, d_fw)
            b_bf = burning_number_bruteforce(nv, d_fw)
            if b_bm != b_bf:
                failures += 1
            checks += 1

    # 2. Theorem 1 exact verification on K_{n_1,...,n_r}(W)
    part_tuples = [
        (1, 1), (1, 3), (1, 5), (2, 2), (2, 4), (3, 3), (3, 5), (4, 4),
        (1, 1, 1), (1, 2, 3), (2, 2, 2), (2, 3, 3), (2, 3, 4), (3, 3, 3),
        (1, 1, 2, 2), (2, 2, 2, 2), (2, 2, 3, 3),
    ]
    for parts in part_tuples:
        for w in (1, 2, 3, 4, 6, 10):
            nv, edges = build_multipartite(parts, w)
            d_fw = floyd_warshall(nv, edges)
            d_dj = dijkstra_apsp(nv, edges)
            if d_fw != d_dj:
                failures += 1
            b_exact = burning_number_bitmask(nv, d_fw)
            b_thm = theorem1_exact(parts, w)
            if b_exact != b_thm:
                failures += 1
                print(f"FAIL T1: parts={parts} W={w} exact={b_exact} thm={b_thm}")
            checks += 1

    # 3. Theorem 2 upper bound verification on heterogeneous K_{a,b}(w)
    for a in (2, 3, 4):
        for b in (2, 3, 4):
            for mode in range(6):
                w_mat = []
                for i in range(a):
                    row = []
                    for j in range(b):
                        if mode == 0:
                            val = 1 + ((i + j) % 3)
                        elif mode == 1:
                            val = 2 if i == 0 else 5
                        elif mode == 2:
                            val = 1 if j == 0 else 4
                        elif mode == 3:
                            val = 1 + (i * 2 + j) % 5
                        elif mode == 4:
                            val = 3 + ((i ^ j) & 1) * 3
                        else:
                            val = 2 + (i + 2 * j) % 4
                        row.append(val)
                    w_mat.append(row)
                nv, edges = build_hetero_bipartite(a, b, w_mat)
                d_fw = floyd_warshall(nv, edges)
                b_exact = burning_number_bitmask(nv, d_fw)
                b_ub = theorem2_upper_bound(a, b, w_mat, d_fw)
                if b_exact > b_ub:
                    failures += 1
                    print(f"FAIL T2: a={a} b={b} mode={mode} exact={b_exact} ub={b_ub}")
                checks += 1

    print(f"AST_7ZERO=(0, 0, 0, 0, 0, 0, 0) CHECKS={checks} FAILURES={failures}")
    if failures != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
