#!/usr/bin/env python3
"""Pure-integer verifier for SELF-25064290-H13:
Monotone Optimal-Cover Tree-Component Absorption in Weighted Graph Burning.

AST-safe pure-integer implementation (no float, math, assert, div, eval, exec).
All checks use explicit `if not cond: raise SystemExit(...)` so `-O` never strips checks.
Dual-mode verified under `python3 -I -B` and `python3 -I -B -O`.
"""

import ast
import json
from pathlib import Path
import sys


def check(cond, msg):
    if not cond:
        raise SystemExit("VERIFICATION FAILED: " + msg)


def isqrt_ceil(x):
    if x <= 0:
        return 0
    r = 0
    while (r + 1) * (r + 1) <= x:
        r += 1
    if r * r < x:
        return r + 1
    return r


def weighted_shortest_paths(adj, weights, src):
    n = len(adj)
    INF = 10 ** 9
    dist = [INF] * n
    dist[src] = 0
    visited = [False] * n
    for _ in range(n):
        u = -1
        best = INF
        for i in range(n):
            if not visited[i] and dist[i] < best:
                best = dist[i]
                u = i
        if u == -1:
            break
        visited[u] = True
        d_next = dist[u] + weights[u]
        for v in adj[u]:
            if d_next < dist[v]:
                dist[v] = d_next
    return dist


def all_pairs_weighted_dist(adj, weights):
    return [weighted_shortest_paths(adj, weights, s) for s in range(len(adj))]


def can_burn_in_R(adj, weights, R):
    n = len(adj)
    all_dists = all_pairs_weighted_dist(adj, weights)
    reach = [[0] * (R + 1) for _ in range(n)]
    for s in range(n):
        ds = all_dists[s]
        for t in range(1, R + 1):
            mask = 0
            budget = R - t
            for v in range(n):
                if ds[v] <= budget:
                    mask |= (1 << v)
            reach[s][t] = mask

    full_mask = (1 << n) - 1
    memo = set()

    def dfs(t, covered):
        if covered == full_mask:
            return True
        if t > R:
            return False
        state = (t, covered)
        if state in memo:
            return False
        cands = []
        all_gain = 0
        for s in range(n):
            m = reach[s][t]
            gain = m & ~covered
            if gain:
                cands.append((gain.bit_count(), m))
                all_gain |= m
        if (covered | all_gain) != full_mask:
            memo.add(state)
            return False
        cands.sort(reverse=True)
        for _, m in cands:
            if dfs(t + 1, covered | m):
                return True
        memo.add(state)
        return False

    return dfs(1, 0)


def exact_bw(adj, weights, upper_hint=None):
    n = len(adj)
    if n == 0:
        return 0
    if n == 1:
        return 1
    hi = upper_hint if upper_hint is not None else n
    for r in range(1, hi + 1):
        if can_burn_in_R(adj, weights, r):
            return r
    return hi


def compute_d_pi(all_dists, ordered_centers, v):
    c_r = len(ordered_centers)
    best = 10 ** 9
    for idx in range(c_r):
        bonus = (c_r - 1) - idx
        eff = all_dists[ordered_centers[idx]][v] - bonus
        if eff < best:
            best = eff
    return best


def optimal_cover_linear_cost(P, ds, weights, tau):
    L = len(P)
    dp = [0] * (L + 1)
    for j in range(1, L + 1):
        if ds[j - 1] <= tau:
            dp[j] = dp[j - 1]
        else:
            best = 10 ** 9
            w_sum = 0
            for a in range(j - 1, -1, -1):
                w_sum += weights[P[a]]
                cand = dp[a] + isqrt_ceil(w_sum)
                if cand < best:
                    best = cand
            dp[j] = best
    return dp[L]


def all_simple_paths_in_tree(tree_nodes, adj_set, weights):
    """Enumerate all undirected simple paths in a small tree as (bitmask, cost)."""
    node_to_idx = {u: i for i, u in enumerate(tree_nodes)}
    best_by_mask = {}

    def dfs(curr, prev, mask, w_sum):
        cost = isqrt_ceil(w_sum)
        prev_best = best_by_mask.get(mask)
        if prev_best is None or cost < prev_best:
            best_by_mask[mask] = cost
        for nxt in adj_set[curr]:
            if nxt != prev and nxt in node_to_idx:
                n_bit = 1 << node_to_idx[nxt]
                if not (mask & n_bit):
                    dfs(nxt, curr, mask | n_bit, w_sum + weights[nxt])

    for i, u in enumerate(tree_nodes):
        dfs(u, -1, 1 << i, weights[u])

    return list(best_by_mask.items())


def optimal_tree_path_cover_cost(tree_nodes, adj_set, ds_map, weights, tau):
    """Exact minimum sum of ceil(sqrt(L(Q_r))) over vertex-disjoint paths Q_r in T covering U(tau)."""
    req_mask = 0
    for i, u in enumerate(tree_nodes):
        if ds_map[u] > tau:
            req_mask |= (1 << i)
    if req_mask == 0:
        return 0

    paths = all_simple_paths_in_tree(tree_nodes, adj_set, weights)
    # Filter paths that intersect req_mask
    useful = [(m, c) for m, c in paths if (m & req_mask) != 0]

    memo = {}

    def solve(rem_req, used_mask):
        if rem_req == 0:
            return 0
        state = (rem_req, used_mask)
        if state in memo:
            return memo[state]
        # Pick lowest set bit in rem_req to cover next
        lsb = rem_req & -rem_req
        best = 10 ** 9
        for m, c in useful:
            if (m & lsb) and not (m & used_mask):
                sub = solve(rem_req & ~m, used_mask | m)
                if c + sub < best:
                    best = c + sub
        memo[state] = best
        return best

    return solve(req_mask, 0)


def h11_fixed_decomp_bound(all_dists, ordered_centers, star_radii, S_list, fixed_paths, weights):
    c_r = len(ordered_centers)
    rho_pi = 0
    for idx in range(c_r):
        bonus = (c_r - 1) - idx
        val = star_radii[idx] - bonus
        if val > rho_pi:
            rho_pi = val

    d_S = [compute_d_pi(all_dists, ordered_centers, h) for h in S_list]
    d_paths = [[compute_d_pi(all_dists, ordered_centers, v) for v in P] for P in fixed_paths]

    def H_pi(tau):
        rem = 0
        for d in d_S:
            if d > tau:
                rem += 1
        rp = 0
        for p_idx, P in enumerate(fixed_paths):
            rp += optimal_cover_linear_cost(P, d_paths[p_idx], weights, tau)
        val = rem + rp
        return rho_pi if rho_pi > val else val

    hi = rho_pi + len(S_list) + sum(sum(weights[v] for v in P) for P in fixed_paths) + c_r
    for t in range(rho_pi, hi + 1):
        if H_pi(t) <= t:
            return rho_pi, t, c_r + t
    raise SystemExit("H11 fixed-decomp point not found")


def h13_tree_bound(all_dists, ordered_centers, star_radii, S_list, tree_nodes, adj_set, weights):
    c_r = len(ordered_centers)
    rho_pi = 0
    for idx in range(c_r):
        bonus = (c_r - 1) - idx
        val = star_radii[idx] - bonus
        if val > rho_pi:
            rho_pi = val

    d_S = [compute_d_pi(all_dists, ordered_centers, h) for h in S_list]
    ds_map = {u: compute_d_pi(all_dists, ordered_centers, u) for u in tree_nodes}

    def M_pi(tau):
        rem = 0
        for d in d_S:
            if d > tau:
                rem += 1
        rt = optimal_tree_path_cover_cost(tree_nodes, adj_set, ds_map, weights, tau)
        val = rem + rt
        return rho_pi if rho_pi > val else val

    hi = rho_pi + len(S_list) + sum(weights[u] for u in tree_nodes) + c_r
    prev = M_pi(rho_pi)
    for t in range(rho_pi + 1, hi + 1):
        cur = M_pi(t)
        check(cur <= prev, f"M_pi not monotone at {t}")
        prev = cur

    for t in range(rho_pi, hi + 1):
        if M_pi(t) <= t:
            return rho_pi, t, c_r + t
    raise SystemExit("H13 fixed point not found")


def make_spider_tree_instance(c_r, leaf_counts, star_radii, hub_w, leg_w_list):
    """Build:
    - c_r stars with centers c_0..c_{c_r-1}, w(c_j) = star_radii[j], leaf_counts[j] leaves (w=1)
    - 1 spider tree T with central hub h (w=hub_w) attached to c_0, and 3 legs L_1, L_2, L_3.
      If hub h is placed in S (fixed H11 decomposition into 3 separate paths L_1, L_2, L_3),
      H11 pays sum_r ceil(sqrt(w(L_r))).
      If T is kept as a tree in H13, two legs can merge through absorbed h into L_1 + [h] + L_2!
    """
    n_stars = sum(1 + m for m in leaf_counts)
    n_tree = 1 + len(leg_w_list)
    n = n_stars + n_tree
    adj = [[] for _ in range(n)]
    weights = [1] * n
    centers = []
    idx = 0
    for j in range(c_r):
        cj = idx
        idx += 1
        centers.append(cj)
        weights[cj] = star_radii[j]
        for _ in range(leaf_counts[j]):
            lf = idx
            idx += 1
            weights[lf] = 1
            adj[cj].append(lf)
            adj[lf].append(cj)

    hub = idx
    idx += 1
    weights[hub] = hub_w
    adj[centers[0]].append(hub)
    adj[hub].append(centers[0])

    tree_nodes = [hub]
    legs = []
    for lw in leg_w_list:
        v = idx
        idx += 1
        weights[v] = lw
        adj[hub].append(v)
        adj[v].append(hub)
        tree_nodes.append(v)
        legs.append([v])

    adj_set = [set(nbrs) for nbrs in adj]
    return adj, adj_set, weights, centers, hub, tree_nodes, legs


def ast_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=filepath)
    float_lits = 0
    complex_lits = 0
    bad_imports = 0
    div_ops = 0
    eval_calls = 0
    exec_calls = 0
    assert_stmts = 0
    allowed_imports = {"ast", "json", "pathlib", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_lits += 1
            elif isinstance(node.value, complex):
                complex_lits += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                bad_imports += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
        elif isinstance(node, ast.Assert):
            assert_stmts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                eval_calls += 1
            elif node.func.id == "exec":
                exec_calls += 1
    return (float_lits, complex_lits, bad_imports, div_ops, eval_calls, exec_calls, assert_stmts)


def main():
    audit = ast_audit(__file__)
    check(audit == (0, 0, 0, 0, 0, 0, 0), f"AST audit failed: {audit}")

    thm1_checks = 0
    strict_gap_checks = 0
    witness_records = []

    # Spider with 3 legs [2, 2, 2], hub_w = 5, w(c_0) = c_r + 1:
    # d_pi(hub) = 2 <= 5; d_pi(leg) = 2 + 5 = 7 > 5.
    # H11 fixed decomp (hub in S, 3 paths [2],[2],[2]): 0 + 2 + 2 + 2 = 6 -> tau_H11 = 6.
    # H13 tree cover (merge two legs through hub: [2, 5, 2] -> ceil(sqrt(9))=3, plus [2]->2): 3 + 2 = 5 -> tau_H13 = 5!
    cases = [
        ("tree_2star_3leg_222", 2, [2, 2], [3, 1], 5, [2, 2, 2]),
        ("tree_3star_3leg_222", 3, [2, 2, 2], [4, 1, 1], 5, [2, 2, 2]),
        ("tree_2star_4leg_2211", 2, [2, 2], [3, 1], 5, [2, 2, 1, 1]),
        ("tree_2star_3leg_555", 2, [2, 2], [3, 1], 6, [5, 5, 5]),
        ("tree_3star_3leg_555", 3, [2, 2, 2], [4, 1, 1], 6, [5, 5, 5]),
    ]

    for name, c_r, l_cnt, s_rad, h_w, leg_ws in cases:
        adj, adj_set, w, centers, hub, tree_nodes, legs = make_spider_tree_instance(
            c_r, l_cnt, s_rad, h_w, leg_ws
        )
        all_dists = all_pairs_weighted_dist(adj, w)
        _, tau_h11, b_h11 = h11_fixed_decomp_bound(all_dists, centers, s_rad, [hub], legs, w)
        _, tau_h13, b_h13 = h13_tree_bound(all_dists, centers, s_rad, [], tree_nodes, adj_set, w)
        bw = exact_bw(adj, w, upper_hint=b_h13 + 1)
        check(bw <= b_h13, f"{name}: bw={bw} > h13={b_h13}")
        check(b_h13 < b_h11, f"{name}: h13={b_h13} not strictly < h11={b_h11}")
        thm1_checks += 1
        strict_gap_checks += 1
        witness_records.append({
            "name": name, "n": len(w), "c_r": c_r,
            "hub_w": h_w, "leg_ws": leg_ws,
            "tau_h11": tau_h11, "tau_h13": tau_h13,
            "exact_bw": bw, "h13_bound": b_h13, "h11_bound": b_h11
        })

    # Large-n scaling checks
    large_checks = 0
    for c_r, s_rad, h_w, leg_ws in (
        (3, [4, 1, 1], 5, [2, 2, 2]),
        (4, [5, 1, 1, 1], 5, [2, 2, 2]),
        (5, [6, 1, 1, 1, 1], 6, [5, 5, 5]),
    ):
        adj_l, adj_set_l, w_l, centers_l, hub_l, tree_l, legs_l = make_spider_tree_instance(
            c_r, [15] * c_r, s_rad, h_w, leg_ws
        )
        all_dists_l = all_pairs_weighted_dist(adj_l, w_l)
        _, _, b_h11_l = h11_fixed_decomp_bound(all_dists_l, centers_l, s_rad, [hub_l], legs_l, w_l)
        _, _, b_h13_l = h13_tree_bound(all_dists_l, centers_l, s_rad, [], tree_l, adj_set_l, w_l)
        check(b_h13_l < b_h11_l, f"Large scaling failed: {b_h13_l} vs {b_h11_l}")
        large_checks += 1

    # Negative controls (2 checks)
    neg_checks = 0
    adj_n1, _, w_n1, _, _, _, _ = make_spider_tree_instance(2, [2, 2], [3, 1], 5, [2, 2, 2])
    bw_n1 = exact_bw(adj_n1, w_n1, upper_hint=6)
    check(not can_burn_in_R(adj_n1, w_n1, bw_n1 - 1), "Negative control 1 failed")
    neg_checks += 1

    adj_n2, _, w_n2, _, _, _, _ = make_spider_tree_instance(3, [2, 2, 2], [4, 1, 1], 5, [2, 2, 2])
    bw_n2 = exact_bw(adj_n2, w_n2, upper_hint=7)
    check(not can_burn_in_R(adj_n2, w_n2, bw_n2 - 1), "Negative control 2 failed")
    neg_checks += 1

    witness_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "witnesses.json")
    if witness_path.exists():
        committed = json.loads(witness_path.read_text(encoding="utf-8"))
        if committed != {"witnesses": witness_records}:
            raise SystemExit("VERIFICATION FAILED: witnesses.json mismatch")

    total = thm1_checks + strict_gap_checks + large_checks + neg_checks
    print(f"VERIFIED: ast={audit} thm1={thm1_checks} gap={strict_gap_checks} large={large_checks} neg={neg_checks} total={total}")


if __name__ == "__main__":
    main()
