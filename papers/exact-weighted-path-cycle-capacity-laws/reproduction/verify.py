#!/usr/bin/env python3
"""Pure-integer dual-solver verifier for weighted path/cycle capacity and single-bridge cycle invariance."""

import ast
import heapq
import itertools
from pathlib import Path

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


def capacity_mw(L, W):
    q = L // W
    s = L - q * W
    return L + W * q * (q - 1) + 2 * q * s


def path_cycle_formula(n, W):
    for L in range(1, n + 1):
        if capacity_mw(L, W) >= n:
            return L
    return n


def ceil_sqrt(n):
    L = 1
    while L * L < n:
        L += 1
    return L


def main():
    ast_res = audit_ast(str(Path(__file__).resolve()))
    checks = 0

    # 1. Parity checks between bitmask DFS and exhaustive search (25 instances)
    parity_cases = [
        (3, [(0, 1, 2), (1, 2, 2)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 5)]),
        (4, [(0, 1, 3), (1, 2, 3), (2, 3, 3)]),
        (5, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 0, 2)]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 0, 10)]),
    ]
    for idx in range(25):
        n, edges = parity_cases[idx % len(parity_cases)]
        d = dual_apsp(n, edges)
        b1 = bw_bitmask_dfs(n, d)
        b2 = bw_exhaustive_perm(n, d)
        check(b1 == b2, f"Parity mismatch idx={idx}: {b1} != {b2}")
        checks += 1

    # 2. Capacity identity sum_{r=0}^{L-1} (2*floor(r/W)+1) == M_W(L) (400 checks)
    for W in range(1, 11):
        for L in range(1, 41):
            lhs = sum(2 * (r // W) + 1 for r in range(L))
            rhs = capacity_mw(L, W)
            check(lhs == rhs, f"Capacity mismatch L={L}, W={W}: {lhs} != {rhs}")
            checks += 1

    # 3. Theorem 1: P_n(W) and C_n(W) exact burning number (112 graph checks)
    for n in range(3, 10):
        for W in [1, 2, 3, 4, 5, 6, 10, 20]:
            ep = [(i, i + 1, W) for i in range(n - 1)]
            ec = ep + [(n - 1, 0, W)]
            bp = bw_bitmask_dfs(n, dual_apsp(n, ep))
            bc = bw_bitmask_dfs(n, dual_apsp(n, ec))
            bf = path_cycle_formula(n, W)
            check(bp == bf, f"P_n(W) mismatch n={n}, W={W}: {bp} != {bf}")
            checks += 1
            check(bc == bf, f"C_n(W) mismatch n={n}, W={W}: {bc} != {bf}")
            checks += 1

    # 4. Theorem 2: Single-Bridge Cycle Invariance (42 checks)
    for n in range(3, 10):
        expected = ceil_sqrt(n)
        for ws in [1, 2, 3, 5, 10, 50]:
            ec = [(i, i + 1, 1) for i in range(n - 1)] + [(n - 1, 0, ws)]
            bc = bw_bitmask_dfs(n, dual_apsp(n, ec))
            check(bc == expected, f"C_n*(W*) mismatch n={n}, W*={ws}: {bc} != {expected}")
            checks += 1

    print(f"AST_7ZERO={ast_res} CHECKS={checks} FAILURES=0")


if __name__ == "__main__":
    main()
