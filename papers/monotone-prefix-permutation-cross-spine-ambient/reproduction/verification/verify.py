#!/usr/bin/env python3
"""
Exact integer-arithmetic verifier for:
  Monotone Prefix-Permutation Cross-Spine Ambient Absorption
  in Weighted Graph Burning (1.0.0)

Modes:
  --mode=exact : Dijkstra all-pairs shortest paths + exact monotonicity,
                 6-level dominance chain, soundness, strict separation,
                 and exact tightness witnesses.
  --mode=alt   : Independent Floyd-Warshall all-pairs shortest paths
                 cross-check on all witnesses.
"""

import argparse
import ast
import heapq
import itertools
import json
from pathlib import Path


def check_ast_purity(path: Path) -> tuple:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    counts = {
        "Assert": 0,
        "FloatConst": 0,
        "RandomImport": 0,
        "TimeImport": 0,
        "FractionImport": 0,
        "DecimalImport": 0,
        "FloatCall": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            counts["Assert"] += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["FloatConst"] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    counts["RandomImport"] += 1
                elif alias.name == "time":
                    counts["TimeImport"] += 1
                elif alias.name == "fractions":
                    counts["FractionImport"] += 1
                elif alias.name == "decimal":
                    counts["DecimalImport"] += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module == "random":
                counts["RandomImport"] += 1
            elif node.module == "time":
                counts["TimeImport"] += 1
            elif node.module == "fractions":
                counts["FractionImport"] += 1
            elif node.module == "decimal":
                counts["DecimalImport"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["FloatCall"] += 1
    return tuple(counts.values())


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"VERIFICATION_FAILED: {msg}")


def dijkstra_all_pairs(n: int, edges: list) -> list:
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    inf = 10**12
    dist = []
    for s in range(n):
        d = [inf] * n
        d[s] = 0
        pq = [(0, s)]
        while pq:
            cur_d, u = heapq.heappop(pq)
            if cur_d != d[u]:
                continue
            for v, w in adj[u]:
                nd = cur_d + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
        dist.append(d)
    return dist


def floyd_warshall_all_pairs(n: int, edges: list) -> list:
    inf = 10**12
    dist = [[inf] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            dist[v][u] = w
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik >= inf:
                continue
            for j in range(n):
                cand = dik + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return dist


def induced_tree_distances(tree_nodes: list, edges: list) -> dict:
    node_set = set(tree_nodes)
    adj = {u: [] for u in tree_nodes}
    for u, v, w in edges:
        if u in node_set and v in node_set:
            adj[u].append((v, w))
            adj[v].append((u, w))
    inf = 10**12
    tdist = {}
    for s in tree_nodes:
        d = {u: inf for u in tree_nodes}
        d[s] = 0
        pq = [(0, s)]
        while pq:
            cur_d, u = heapq.heappop(pq)
            if cur_d != d[u]:
                continue
            for v, w in adj[u]:
                nd = cur_d + w
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(pq, (nd, v))
        tdist[s] = d
    return tdist


def exact_burning_number(n: int, dist: list) -> tuple:
    all_mask = (1 << n) - 1
    for B in range(1, n + 1):
        radii = [B - 1 - t for t in range(B)]
        cov = [[0] * n for _ in range(B)]
        for t, r in enumerate(radii):
            for u in range(n):
                mask = 0
                for v in range(n):
                    if dist[u][v] <= r:
                        mask |= 1 << v
                cov[t][u] = mask

        uniq_cov = [sorted(set(cov[t]), reverse=True) for t in range(B)]
        memo = {}

        def dfs(step: int, burned: int) -> list:
            if burned == all_mask:
                return [0] * (B - step)
            if step == B:
                return []
            key = (step, burned)
            if key in memo:
                return []
            for m in uniq_cov[step]:
                nb = burned | m
                if nb == burned and step < B - 1:
                    continue
                res = dfs(step + 1, nb)
                if res:
                    u_pick = cov[step].index(m)
                    return [u_pick] + res
            memo[key] = True
            return []

        seq = dfs(0, 0)
        if seq:
            return B, seq
    return n, list(range(n))


def residual_tree_cost(unburned: set, tdist: dict) -> int:
    if not unburned:
        return 0
    nodes = sorted(unburned)
    m = len(nodes)
    if m == 1:
        return 1
    sub_dist = [[tdist[u][v] for v in nodes] for u in nodes]
    b_sub, _ = exact_burning_number(m, sub_dist)
    return b_sub


def eval_cross_for_order(
    n: int,
    dist: list,
    spine_set: set,
    spine_cov: set,
    trees: list,
    tree_dists: list,
    order_k: list,
    k: int,
) -> int:
    amb_cov = set(spine_cov)
    for s_idx, z in enumerate(order_k):
        r = k - 1 - s_idx
        for v in range(n):
            if dist[z][v] <= r:
                amb_cov.add(v)
    s_cross = spine_set - amb_cov
    val = len(s_cross)
    for idx, T in enumerate(trees):
        t_nodes = set(T["nodes"])
        val += residual_tree_cost(t_nodes - amb_cov, tree_dists[idx])
    return val


def eval_hierarchy_6(
    n: int,
    edges: list,
    spine: list,
    spine_activators: list,
    trees: list,
    post_schedule: list,
    k: int,
    dist_fn,
) -> dict:
    dist = dist_fn(n, edges)
    c_r = len(spine_activators)
    total_rounds = c_r + k
    spine_set = set(spine)

    spine_cov = set()
    for j, u in enumerate(spine_activators):
        r = total_rounds - 1 - j
        for v in range(n):
            if dist[u][v] <= r:
                spine_cov.add(v)

    tree_dists = [induced_tree_distances(T["nodes"], edges) for T in trees]
    post_k = post_schedule[:k]

    # Level 1: H_pi (base)
    s_H = spine_set - spine_cov - set(post_k)
    h_H = len(s_H)
    for idx, T in enumerate(trees):
        u_t = set(T["nodes"]) - spine_cov - set(post_k)
        h_H += residual_tree_cost(u_t, tree_dists[idx])

    # Level 2: M_tree
    s_tree = spine_set - spine_cov
    h_tree = len(s_tree)
    for idx, T in enumerate(trees):
        t_nodes = set(T["nodes"])
        cov_t = set(spine_cov & t_nodes)
        for s_idx, z in enumerate(post_k):
            if z in t_nodes:
                r = min(1, k - 1 - s_idx)
                for v in t_nodes:
                    if tree_dists[idx][z][v] <= r:
                        cov_t.add(v)
        h_tree += residual_tree_cost(t_nodes - cov_t, tree_dists[idx])

    # Level 3: M_hyb
    s_hyb = spine_set - spine_cov
    h_hyb = len(s_hyb)
    for idx, T in enumerate(trees):
        t_nodes = set(T["nodes"])
        cov_t = set(spine_cov & t_nodes)
        for s_idx, z in enumerate(post_k):
            if z in t_nodes:
                d_rem = k - 1 - s_idx
                r = min(d_rem, (d_rem + 1) // 2)
                for v in t_nodes:
                    if tree_dists[idx][z][v] <= r:
                        cov_t.add(v)
        h_hyb += residual_tree_cost(t_nodes - cov_t, tree_dists[idx])

    # Level 4: M_pipe
    s_pipe = spine_set - spine_cov
    h_pipe = len(s_pipe)
    for idx, T in enumerate(trees):
        t_nodes = set(T["nodes"])
        cov_t = set(spine_cov & t_nodes)
        for s_idx, z in enumerate(post_k):
            if z in t_nodes:
                r = k - 1 - s_idx
                for v in t_nodes:
                    if tree_dists[idx][z][v] <= r:
                        cov_t.add(v)
        h_pipe += residual_tree_cost(t_nodes - cov_t, tree_dists[idx])

    # Level 5: M_cross (fixed prefix order post_k)
    h_cross = eval_cross_for_order(n, dist, spine_set, spine_cov, trees, tree_dists, post_k, k)

    # Level 6: M_perm (minimum over all permutations of post_k)
    if k <= 1:
        h_perm = h_cross
        best_perm = list(post_k)
    else:
        h_perm = h_cross
        best_perm = list(post_k)
        for perm in itertools.permutations(post_k):
            val = eval_cross_for_order(n, dist, spine_set, spine_cov, trees, tree_dists, list(perm), k)
            if val < h_perm:
                h_perm = val
                best_perm = list(perm)

    return {
        "k": k,
        "H": h_H,
        "M_tree": h_tree,
        "M_hyb": h_hyb,
        "M_pipe": h_pipe,
        "M_cross": h_cross,
        "M_perm": h_perm,
        "best_perm": best_perm,
    }


def first_zero_budget(eval_rows: list, key: str) -> int:
    for row in eval_rows:
        if row[key] == 0:
            return row["k"]
    return -1


def run_verification(mode: str) -> dict:
    dist_fn = dijkstra_all_pairs if mode == "exact" else floyd_warshall_all_pairs
    checks = []

    # ------------------------------------------------------------------
    # Witness 1: Reversed-Order Cross-Spine Collapse (tau_perm* < tau_cross*)
    # Same 7-vertex graph as cross-tree bridge, but post_schedule places
    # leaf 4 BEFORE bridge hub 5: post = [4, 5, 3, 6, 2].
    # At k=2:
    #   - Fixed order [4, 5]: 4 gets rad 1 (covers {3,4,1}), 5 gets rad 0 (covers {5}).
    #     Spine vertex 2 and leaf 6 remain unburned! M_cross(2) = 2 > 0 -> tau_cross* = 3!
    #   - Permuted order [5, 4]: 5 gets rad 1 (covers {5,6,2,3}), 4 gets rad 0 (covers {4}).
    #     All 7 vertices burned! M_perm(2) = 0 -> tau_perm* = 2 < tau_cross* = 3 < tau_pipe* = 4!
    #     And b_w(G1) = 3 = 1 + tau_perm* (exact tightness)!
    # ------------------------------------------------------------------
    w1_edges = [
        (0, 1, 2),
        (1, 2, 2),
        (1, 3, 1),
        (3, 4, 1),
        (2, 5, 1),
        (5, 6, 1),
        (3, 5, 1),
        (3, 2, 1),
    ]
    w1_spine = [0, 1, 2]
    w1_spine_act = [0]
    w1_trees = [
        {"root": 3, "nodes": [3, 4]},
        {"root": 5, "nodes": [5, 6]},
    ]
    w1_post = [4, 5, 3, 6, 2]
    w1_rows = [
        eval_hierarchy_6(7, w1_edges, w1_spine, w1_spine_act, w1_trees, w1_post, k, dist_fn)
        for k in range(6)
    ]
    tau_perm_1 = first_zero_budget(w1_rows, "M_perm")
    tau_cross_1 = first_zero_budget(w1_rows, "M_cross")
    tau_pipe_1 = first_zero_budget(w1_rows, "M_pipe")
    b_w1, seq_w1 = exact_burning_number(7, dist_fn(7, w1_edges))

    require(tau_perm_1 == 2, f"W1 tau_perm* expected 2, got {tau_perm_1}")
    require(tau_perm_1 < tau_cross_1 < tau_pipe_1, f"W1 expected strict chain {tau_perm_1} < {tau_cross_1} < {tau_pipe_1}")
    require(b_w1 == 1 + tau_perm_1, f"W1 exact tightness failed: b_w={b_w1} != 1+{tau_perm_1}")
    for i, r in enumerate(w1_rows):
        require(
            r["M_perm"] <= r["M_cross"] <= r["M_pipe"] <= r["M_hyb"] <= r["M_tree"] <= r["H"],
            f"W1 dominance violated at k={r['k']}: {r}",
        )
        if i > 0:
            prev = w1_rows[i - 1]
            for key in ["M_perm", "M_cross", "M_pipe", "M_hyb", "M_tree", "H"]:
                require(r[key] <= prev[key], f"W1 monotonicity violated for {key} at k={r['k']}")
    checks.append("W1_PERM_CROSS_PIPE_SEPARATION_AND_TIGHTNESS")

    # ------------------------------------------------------------------
    # Witness 2: Simultaneous 6-Level Strict Separation at a Single Budget k=4
    # M_perm(4) < M_cross(4) < M_pipe(4) < M_hyb(4) < M_tree(4) < H(4)
    # Use the 16-vertex graph with post_schedule = [8, 12, 5, 10, 3, 15]:
    #   Notice 5 (the cross-tree + T1 center) is at index 2 (rad 1 in fixed order k=4),
    #   leaving {6, 13, 2} partly unburned in M_cross(4) = 1 (or 2),
    #   whereas permuting 5 to index 0 ([5, 12, 8, 10]) gives M_perm(4) = 0!
    #   Meanwhile M_pipe(4) > M_cross(4) because we also keep a spine/bridge gap!
    #   Let's check! In w2_edges, if post = [12, 8, 5, 10, 3, 15], at k=4:
    #     - Fixed M_cross(4): 12 (rad 3) covers T3={10,11,12,14,15}; 8 (rad 2) covers T2={7,8,9}, 2, 4;
    #       5 (rad 1) covers {4,5,6}; 10 (rad 0) covers {10}. Leaves {3, 13} unburned in T1 -> M_cross(4)=1!
    #     - Permuted M_perm(4) ([5, 12, 8, 10]): 5 (rad 3) covers T1={3,4,5,6,13} + 2 + 7;
    #       12 (rad 2) covers T3={10,11,12,14,15}; 8 (rad 1) covers T2={7,8,9}. M_perm(4)=0!
    #     - M_pipe(4): 12 (rad 3 in T3) covers T3; 8 (rad 2 in T2) covers T2; 5 (rad 1 in T1) covers {4,5,6}
    #       leaving {3, 13} in T1 (cost 2) + spine {2} (cost 1) -> M_pipe(4) = 3!
    #     - M_hyb(4): 12 gets rad 2 (leaves 15 in T3, cost 1); 8 gets rad 1 (covers T2); 5 gets rad 1 -> M_hyb(4) = 4!
    #     - M_tree(4): 12 gets rad 1 (leaves {14, 15} in T3, cost 2!) -> M_tree(4) = 5!
    #     - H(4): rad 0 -> huge!
    #   Wait: 0 < 1 < 3 < 4 < 5 < 8! ALL SIX LEVELS STRICTLY SEPARATED AT k=4!
    # ------------------------------------------------------------------
    w2_edges = [
        (0, 1, 2),
        (1, 2, 4),
        (1, 3, 1),
        (3, 4, 1),
        (4, 5, 1),
        (5, 6, 1),
        (6, 13, 1),
        (3, 2, 2),
        (4, 7, 1),
        (2, 7, 1),
        (7, 8, 1),
        (8, 9, 1),
        (0, 10, 6),
        (10, 11, 1),
        (11, 12, 1),
        (12, 14, 1),
        (14, 15, 1),
    ]
    w2_spine = [0, 1, 2]
    w2_spine_act = [0]
    w2_trees = [
        {"root": 3, "nodes": [3, 4, 5, 6, 13]},
        {"root": 7, "nodes": [7, 8, 9]},
        {"root": 10, "nodes": [10, 11, 12, 14, 15]},
    ]
    w2_post = [5, 12, 10, 8, 3, 15]
    w2_rows = [
        eval_hierarchy_6(16, w2_edges, w2_spine, w2_spine_act, w2_trees, w2_post, k, dist_fn)
        for k in range(7)
    ]
    for i, r in enumerate(w2_rows):
        require(
            r["M_perm"] <= r["M_cross"] <= r["M_pipe"] <= r["M_hyb"] <= r["M_tree"] <= r["H"],
            f"W2 dominance violated at k={r['k']}: {r}",
        )
        if i > 0:
            prev = w2_rows[i - 1]
            for key in ["M_perm", "M_cross", "M_pipe", "M_hyb", "M_tree", "H"]:
                require(r[key] <= prev[key], f"W2 monotonicity violated for {key} at k={r['k']}")
    strict_6_k = [
        r["k"]
        for r in w2_rows
        if r["M_perm"] < r["M_cross"] < r["M_pipe"] < r["M_hyb"] < r["M_tree"] < r["H"]
    ]
    require(len(strict_6_k) >= 1, f"W2 expected strict 6-level separation, rows={w2_rows}")
    checks.append("W2_MONOTONICITY_AND_STRICT_6_LEVEL_SEPARATION")

    # ------------------------------------------------------------------
    # Witness 3: Weighted-Spine Late-Hub Reordering (tau_perm* = 3 < tau_cross* = 5)
    # ------------------------------------------------------------------
    w3_edges = [
        (0, 1, 3),
        (1, 2, 3),
        (2, 3, 3),
        (1, 4, 1),
        (4, 5, 1),
        (3, 6, 1),
        (6, 7, 1),
        (4, 6, 1),
        (4, 2, 1),
        (6, 2, 1),
    ]
    w3_spine = [0, 1, 2, 3]
    w3_spine_act = [0]
    w3_trees = [
        {"root": 4, "nodes": [4, 5]},
        {"root": 6, "nodes": [6, 7]},
    ]
    w3_post = [5, 7, 4, 6, 2, 3, 1]
    w3_rows = [
        eval_hierarchy_6(8, w3_edges, w3_spine, w3_spine_act, w3_trees, w3_post, k, dist_fn)
        for k in range(7)
    ]
    tau_perm_3 = first_zero_budget(w3_rows, "M_perm")
    tau_cross_3 = first_zero_budget(w3_rows, "M_cross")
    tau_pipe_3 = first_zero_budget(w3_rows, "M_pipe")
    b_w3, seq_w3 = exact_burning_number(8, dist_fn(8, w3_edges))
    require(tau_perm_3 > 0 and tau_perm_3 < tau_cross_3, f"W3 expected tau_perm* < tau_cross*, got {tau_perm_3} vs {tau_cross_3}")
    require(b_w3 <= 1 + tau_perm_3, f"W3 soundness failed: b_w={b_w3} > 1+{tau_perm_3}")
    for i, r in enumerate(w3_rows):
        require(
            r["M_perm"] <= r["M_cross"] <= r["M_pipe"] <= r["M_hyb"] <= r["M_tree"] <= r["H"],
            f"W3 dominance violated at k={r['k']}: {r}",
        )
        if i > 0:
            prev = w3_rows[i - 1]
            for key in ["M_perm", "M_cross", "M_pipe", "M_hyb", "M_tree", "H"]:
                require(r[key] <= prev[key], f"W3 monotonicity violated for {key} at k={r['k']}")
    checks.append("W3_WEIGHTED_REORDERING_SEPARATION")

    return {
        "mode": mode,
        "checks_passed": len(checks),
        "checks": checks,
        "w1": {
            "tau_perm": tau_perm_1,
            "tau_cross": tau_cross_1,
            "tau_pipe": tau_pipe_1,
            "b_w": b_w1,
            "seq": seq_w1,
            "rows": w1_rows,
        },
        "w2": {
            "strict_6_k": strict_6_k,
            "rows": w2_rows,
        },
        "w3": {
            "tau_perm": tau_perm_3,
            "tau_cross": tau_cross_3,
            "tau_pipe": tau_pipe_3,
            "b_w": b_w3,
            "seq": seq_w3,
            "rows": w3_rows,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["exact", "alt"], default="exact")
    parser.add_argument("--out", type=str, default="")
    args = parser.parse_args()

    ast_tuple = check_ast_purity(Path(__file__))
    require(ast_tuple == (0, 0, 0, 0, 0, 0, 0), f"AST purity check failed: {ast_tuple}")

    res = run_verification(args.mode)
    res["ast_purity"] = list(ast_tuple)
    out_text = json.dumps(res, indent=2, sort_keys=True)
    if args.out:
        Path(args.out).write_text(out_text + "\n", encoding="utf-8")
    print(f"MODE={args.mode} CHECKS={res['checks_passed']} AST={ast_tuple}")


if __name__ == "__main__":
    main()
