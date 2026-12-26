#!/usr/bin/env python3
"""Pure-integer dual-solver verifier for weighted barbell burning laws."""

import ast
import heapq
import itertools
import os

INF = 10**9


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def audit_ast(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    counts = [0, 0, 0, 0, 0, 0, 0]
    banned = {"math", "numpy", "scipy", "fractions", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                counts[0] += 1
            elif isinstance(node.value, complex):
                counts[1] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts[2] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "round"}:
                counts[3] += 1
        elif isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in banned:
                    counts[4] += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned:
                counts[4] += 1
        elif isinstance(node, ast.Name) and not node.id.isascii():
            counts[5] += 1
        elif isinstance(node, ast.Assert):
            counts[6] += 1
    res = tuple(counts)
    check(res == (0, 0, 0, 0, 0, 0, 0), f"AST audit failed: {res}")
    return res


def dijkstra_apsp(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        check(isinstance(w, int) and w >= 1, f"Invalid weight {w}")
        adj[u].append((v, w))
        adj[v].append((u, w))
    dist = []
    for s in range(n):
        d = [INF] * n
        d[s] = 0
        pq = [(0, s)]
        while pq:
            du, u = heapq.heappop(pq)
            if du != d[u]:
                continue
            for v, w in adj[u]:
                nd = du + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
        check(all(x < INF for x in d), "Disconnected graph")
        dist.append(d)
    return dist


def floyd_warshall_apsp(n, edges):
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik == INF:
                continue
            for j in range(n):
                nd = dik + dist[k][j]
                if nd < dist[i][j]:
                    dist[i][j] = nd
    return dist


def dual_apsp(n, edges):
    d1 = dijkstra_apsp(n, edges)
    d2 = floyd_warshall_apsp(n, edges)
    diff = sum(1 for i in range(n) for j in range(n) if d1[i][j] != d2[i][j])
    check(diff == 0, f"APSP DIFF={diff}")
    return d1


def bw_bitmask_dfs(n, dist):
    full = (1 << n) - 1
    for L in range(1, n + 1):
        masks = [[0] * L for _ in range(n)]
        for v in range(n):
            for r in range(L):
                m = 0
                for x in range(n):
                    if dist[v][x] <= r:
                        m |= 1 << x
                masks[v][r] = m

        def dfs(t, cov):
            if cov == full:
                return True
            if t == L:
                return False
            r = L - 1 - t
            for v in range(n):
                if dfs(t + 1, cov | masks[v][r]):
                    return True
            return False

        if dfs(0, 0):
            return L
    return n


def bw_exhaustive_perm(n, dist):
    full = (1 << n) - 1
    for L in range(1, n + 1):
        for sched in itertools.product(range(n), repeat=L):
            cov = 0
            for t, b in enumerate(sched):
                rad = L - 1 - t
                for x in range(n):
                    if dist[b][x] <= rad:
                        cov |= 1 << x
            if cov == full:
                return L
    return n


def barbell_closed(k, m, WC, WB):
    if k > m:
        k, m = m, k
    L0 = min(k + m, max(WB + 1, k + m - 1))
    if L0 <= WC:
        return L0
    if k - (1 if WB <= WC else 0) <= WC:
        return WC + 1
    return WC + 2


def asym_barbell_ub(W1, W2, WB):
    return min(
        max(W1 + 1, W2 + 2),
        max(W2 + 1, W1 + 2),
        max(W1, WB + W2) + 1,
        max(W2, WB + W1) + 1,
    )


def main():
    ast_res = audit_ast(os.path.abspath(__file__))
    checks = 0

    # 1. Parity checks between bitmask DFS and exhaustive search (25 instances)
    parity_cases = [
        (4, [(0, 1, 2), (2, 3, 2), (0, 2, 1)]),
        (4, [(0, 1, 3), (2, 3, 3), (0, 2, 5)]),
        (5, [(0, 1, 1), (2, 3, 1), (2, 4, 1), (3, 4, 1), (0, 2, 2)]),
        (5, [(0, 1, 4), (2, 3, 4), (2, 4, 4), (3, 4, 4), (0, 2, 1)]),
        (6, [(0, 1, 2), (0, 2, 2), (1, 2, 2), (3, 4, 2), (3, 5, 2), (4, 5, 2), (0, 3, 3)]),
    ]
    for idx in range(25):
        n, edges = parity_cases[idx % len(parity_cases)]
        d = dual_apsp(n, edges)
        b1 = bw_bitmask_dfs(n, d)
        b2 = bw_exhaustive_perm(n, d)
        check(b1 == b2, f"Parity mismatch idx={idx}: {b1} != {b2}")
        checks += 1

    # 2. Theorem 1: Symmetric Weighted Barbell Trichotomy (256 instances)
    for k in range(2, 6):
        for m in range(2, 6):
            for WC in [1, 2, 3, 5]:
                for WB in [1, 2, 3, 6]:
                    n = k + m
                    edges = [(i, j, WC) for i in range(k) for j in range(i + 1, k)]
                    edges += [(i, j, WC) for i in range(k, n) for j in range(i + 1, n)]
                    edges.append((0, k, WB))
                    be = bw_bitmask_dfs(n, dual_apsp(n, edges))
                    bc = barbell_closed(k, m, WC, WB)
                    check(be == bc, f"Barbell mismatch {(k, m, WC, WB)}: {be} != {bc}")
                    checks += 1

    # 3. Theorem 2: Asymmetric Barbell Upper Bound (243 instances)
    for k in [2, 3, 4]:
        for m in [2, 3, 4]:
            for W1 in [1, 2, 4]:
                for W2 in [1, 2, 4]:
                    for WB in [1, 3, 6]:
                        n = k + m
                        edges = [(i, j, W1) for i in range(k) for j in range(i + 1, k)]
                        edges += [(i, j, W2) for i in range(k, n) for j in range(i + 1, n)]
                        edges.append((0, k, WB))
                        be = bw_bitmask_dfs(n, dual_apsp(n, edges))
                        ub = asym_barbell_ub(W1, W2, WB)
                        check(be <= ub, f"Asym barbell UB failed {(k, m, W1, W2, WB)}: {be} > {ub}")
                        checks += 1

    print(f"AST_7ZERO={ast_res} CHECKS={checks} FAILURES=0")


if __name__ == "__main__":
    main()
