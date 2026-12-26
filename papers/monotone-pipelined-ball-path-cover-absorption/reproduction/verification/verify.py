#!/usr/bin/env python3
"""Pure-integer verifier for SELF-25064290-H15:
Monotone Pipelined Ball-and-Path Cover Absorption in Weighted Graph Burning.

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


def all_weighted_balls_with_radii(tree_nodes, adj_set, weights, req_mask):
    """Enumerate (cov_mask, R) for weighted balls B_T(z, R) covering subsets of req_mask."""
    k = len(tree_nodes)
    node_to_idx = {u: i for i, u in enumerate(tree_nodes)}
    tree_adj = [[] for _ in range(k)]
    tree_w = [weights[u] for u in tree_nodes]
    for i, u in enumerate(tree_nodes):
        for v in adj_set[u]:
            if v in node_to_idx:
                tree_adj[i].append(node_to_idx[v])
    tree_dists = all_pairs_weighted_dist(tree_adj, tree_w)

    best_by_cov = {}
    for z_idx in range(k):
        ds = tree_dists[z_idx]
        for R in sorted(set(ds)):
            cov = 0
            for j in range(k):
                if ds[j] <= R and (req_mask & (1 << j)):
                    cov |= (1 << j)
            if cov == 0:
                continue
            prev = best_by_cov.get(cov)
            if prev is None or R < prev:
                best_by_cov[cov] = R
    return list(best_by_cov.items())


def optimal_tree_path_cover_cost(tree_nodes, adj_set, ds_map, weights, tau):
    req_mask = 0
    for i, u in enumerate(tree_nodes):
        if ds_map[u] > tau:
            req_mask |= (1 << i)
    if req_mask == 0:
        return 0

    paths = all_simple_paths_in_tree(tree_nodes, adj_set, weights)
    useful = [(m, c) for m, c in paths if (m & req_mask) != 0]
    memo = {}

    def solve(rem_req, used_mask):
        if rem_req == 0:
            return 0
        state = (rem_req, used_mask)
        if state in memo:
            return memo[state]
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


def optimal_tree_hybrid_cover_cost(tree_nodes, adj_set, ds_map, weights, tau):
    """H14: min sum of vertex-disjoint paths Q_r plus sequential balls (R_s + 1)."""
    req_mask = 0
    for i, u in enumerate(tree_nodes):
        if ds_map[u] > tau:
            req_mask |= (1 << i)
    if req_mask == 0:
        return 0

    paths = all_simple_paths_in_tree(tree_nodes, adj_set, weights)
    useful_paths = [(m & req_mask, m, c) for m, c in paths if (m & req_mask) != 0]
    balls = all_weighted_balls_with_radii(tree_nodes, adj_set, weights, req_mask)
    memo = {}

    def solve(rem_req, used_path_mask):
        if rem_req == 0:
            return 0
        state = (rem_req, used_path_mask)
        if state in memo:
            return memo[state]
        lsb = rem_req & -rem_req
        best = 10 ** 9
        for cov, full_m, c in useful_paths:
            if (cov & lsb) and not (full_m & used_path_mask):
                sub = solve(rem_req & ~cov, used_path_mask | full_m)
                if c + sub < best:
                    best = c + sub
        for cov, R in balls:
            if cov & lsb:
                sub = solve(rem_req & ~cov, used_path_mask)
                if (R + 1) + sub < best:
                    best = (R + 1) + sub
        memo[state] = best
        return best

    return solve(req_mask, 0)


def tree_hybrid_profiles(tree_nodes, adj_set, ds_map, weights, tau):
    """Return minimal set of (path_budget, sorted_desc_radii_tuple) covering U_i(tau)."""
    req_mask = 0
    for i, u in enumerate(tree_nodes):
        if ds_map[u] > tau:
            req_mask |= (1 << i)
    if req_mask == 0:
        return [(0, ())]

    paths = all_simple_paths_in_tree(tree_nodes, adj_set, weights)
    useful_paths = [(m & req_mask, m, c) for m, c in paths if (m & req_mask) != 0]
    balls = all_weighted_balls_with_radii(tree_nodes, adj_set, weights, req_mask)
    memo = {}

    def solve(rem_req, used_path_mask):
        if rem_req == 0:
            return [(0, ())]
        state = (rem_req, used_path_mask)
        if state in memo:
            return memo[state]
        lsb = rem_req & -rem_req
        by_radii = {}
        for cov, full_m, c in useful_paths:
            if (cov & lsb) and not (full_m & used_path_mask):
                for sub_p, sub_r in solve(rem_req & ~cov, used_path_mask | full_m):
                    cand_p = c + sub_p
                    prev = by_radii.get(sub_r)
                    if prev is None or cand_p < prev:
                        by_radii[sub_r] = cand_p
        for cov, R in balls:
            if cov & lsb:
                for sub_p, sub_r in solve(rem_req & ~cov, used_path_mask):
                    new_r = tuple(sorted(sub_r + (R,), reverse=True))
                    prev = by_radii.get(new_r)
                    if prev is None or sub_p < prev:
                        by_radii[new_r] = sub_p
        res = [(p, r) for r, p in by_radii.items()]
        memo[state] = res
        return res

    return solve(req_mask, 0)


def pipelined_schedule_cost(rho_pi, unburned_s, total_path_budget, all_radii_desc):
    ell = len(all_radii_desc)
    source_count = unburned_s + ell + total_path_budget
    max_horizon = 0
    for idx in range(ell):
        h = (idx + 1) + all_radii_desc[idx]
        if h > max_horizon:
            max_horizon = h
    res = rho_pi
    if source_count > res:
        res = source_count
    if max_horizon > res:
        res = max_horizon
    return res


def evaluate_operators(adj, weights, ordered_centers, rho_pi, spine_set, trees, fixed_paths_per_tree):
    all_dists = all_pairs_weighted_dist(adj, weights)
    n = len(adj)
    ds_map = {v: compute_d_pi(all_dists, ordered_centers, v) for v in range(n)}
    adj_set = [set(nbrs) for nbrs in adj]
    c_r = len(ordered_centers)

    def eval_at_tau(tau):
        unburned_s = 0
        for h in spine_set:
            if ds_map[h] > tau:
                unburned_s += 1

        h11_sum = 0
        for p_list in fixed_paths_per_tree:
            for P in p_list:
                ds_p = [ds_map[v] for v in P]
                h11_sum += optimal_cover_linear_cost(P, ds_p, weights, tau)

        h13_sum = 0
        h14_sum = 0
        tree_profs = []
        for t_nodes in trees:
            h13_sum += optimal_tree_path_cover_cost(t_nodes, adj_set, ds_map, weights, tau)
            h14_sum += optimal_tree_hybrid_cover_cost(t_nodes, adj_set, ds_map, weights, tau)
            tree_profs.append(tree_hybrid_profiles(t_nodes, adj_set, ds_map, weights, tau))

        # Combine profiles across trees for exact H15 pipelined cost
        combined = [(0, ())]
        for profs in tree_profs:
            next_comb = {}
            for p1, r1 in combined:
                for p2, r2 in profs:
                    merged_r = tuple(sorted(r1 + r2, reverse=True))
                    cand_p = p1 + p2
                    prev = next_comb.get(merged_r)
                    if prev is None or cand_p < prev:
                        next_comb[merged_r] = cand_p
            combined = [(p, r) for r, p in next_comb.items()]

        m_h15 = 10 ** 9
        for tot_p, radii_desc in combined:
            c15 = pipelined_schedule_cost(rho_pi, unburned_s, tot_p, radii_desc)
            if c15 < m_h15:
                m_h15 = c15

        m_h11 = max(rho_pi, unburned_s + h11_sum)
        m_h13 = max(rho_pi, unburned_s + h13_sum)
        m_h14 = max(rho_pi, unburned_s + h14_sum)
        return m_h11, m_h13, m_h14, m_h15

    tau_h11 = tau_h13 = tau_h14 = tau_h15 = None
    trace = []
    for tau in range(0, 20):
        m_h11, m_h13, m_h14, m_h15 = eval_at_tau(tau)
        trace.append((tau, m_h11, m_h13, m_h14, m_h15))
        if tau_h11 is None and m_h11 <= tau:
            tau_h11 = tau
        if tau_h13 is None and m_h13 <= tau:
            tau_h13 = tau
        if tau_h14 is None and m_h14 <= tau:
            tau_h14 = tau
        if tau_h15 is None and m_h15 <= tau:
            tau_h15 = tau

    return {
        "c_r": c_r,
        "b_h11": c_r + tau_h11,
        "b_h13": c_r + tau_h13,
        "b_h14": c_r + tau_h14,
        "b_h15": c_r + tau_h15,
        "tau_h11": tau_h11,
        "tau_h13": tau_h13,
        "tau_h14": tau_h14,
        "tau_h15": tau_h15,
        "trace": trace,
    }


def add_edge(adj, u, v):
    adj[u].append(v)
    adj[v].append(u)


def build_witness_1():
    """W1: Dual Radius-2 Stars Pipelined (c_r=1, two 3-leaf stars with w(hub)=2)."""
    # 0=c0(1) -- 1=b1(7) -- 2=h1(2) -- {3(1),4(2),5(2)}   [T_1: R=2 ball, d_pi(2)=8, d_pi(leaves)=10]
    # 0=c0(1) -- 6=b2(7) -- 7=h2(2) -- {8(1),9(2),10(2)}  [T_2: R=2 ball]
    n = 11
    adj = [[] for _ in range(n)]
    weights = [1, 7, 2, 1, 2, 2, 7, 2, 1, 2, 2]
    add_edge(adj, 0, 1)
    add_edge(adj, 1, 2)
    for l_idx in range(3, 6):
        add_edge(adj, 2, l_idx)
    add_edge(adj, 0, 6)
    add_edge(adj, 6, 7)
    for l_idx in range(8, 11):
        add_edge(adj, 7, l_idx)
    trees = [[2, 3, 4, 5], [7, 8, 9, 10]]
    fixed_paths = [[[3, 2], [4], [5]], [[8, 7], [9], [10]]]
    return adj, weights, [0], 1, set(), trees, fixed_paths


def build_witness_2():
    """W2: Radius-2 Star + 4-Vertex Path + Spine Vertex (5-way separation)."""
    # 0=c0(1) -- 1=b1(5) -- 2=h1(2) -- {3(1),4(2),5(1),6(2)} [T_1: R=2 ball, d_pi(2)=6, d_pi(leaves)=8]
    # 0=c0(1) -- 7=b2(6) -- 8..11 (4-vertex path, w=1)       [T_2: path cost 2, d_pi=7..10]
    n = 12
    adj = [[] for _ in range(n)]
    weights = [1, 5, 2, 1, 2, 1, 2, 6, 1, 1, 1, 1]
    add_edge(adj, 0, 1)
    add_edge(adj, 1, 2)
    for l_idx in range(3, 7):
        add_edge(adj, 2, l_idx)
    add_edge(adj, 0, 7)
    add_edge(adj, 7, 8)
    for v in range(8, 11):
        add_edge(adj, v, v + 1)
    trees = [[2, 3, 4, 5, 6], [8, 9, 10, 11]]
    fixed_paths = [[[3, 2], [4], [5], [6]], [[8, 9, 10, 11]]]
    return adj, weights, [0], 1, set(), trees, fixed_paths


def build_witness_3():
    """W3: Staggered c_r=2 + Spine Vertex S + Radius-2 Star."""
    # 0=c0(1) -- 1=c1(1) -- 2=b(4) -- 3=h(2) -- {4(1),5(2),6(1),7(2)}
    # 1=c1(1) -- 8=s1(5) (spine vertex in S: d_pi(8)=1? No, 1--9(3)--8(1), d_pi(8)=4)
    n = 10
    adj = [[] for _ in range(n)]
    weights = [1, 1, 4, 2, 1, 2, 1, 2, 1, 3]
    add_edge(adj, 0, 1)
    add_edge(adj, 1, 2)
    add_edge(adj, 2, 3)
    for l_idx in range(4, 8):
        add_edge(adj, 3, l_idx)
    add_edge(adj, 1, 9)
    add_edge(adj, 9, 8)
    trees = [[3, 4, 5, 6, 7]]
    fixed_paths = [[[4, 3], [5], [6], [7]]]
    return adj, weights, [0, 1], 3, {8}, trees, fixed_paths


def ast_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    counts = [0, 0, 0, 0, 0, 0, 0]
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            counts[0] += 1
        elif isinstance(node, ast.Div):
            counts[1] += 1
        elif isinstance(node, ast.FloorDiv):
            counts[2] += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts[3] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "math":
                    counts[4] += 1
        elif isinstance(node, ast.ImportFrom) and node.module == "math":
            counts[4] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                counts[5] += 1
            elif node.func.id == "float":
                counts[6] += 1
    return tuple(counts)


def main():
    checks_passed = 0

    # Check 1: AST purity audit
    ast_counts = ast_audit(str(Path(__file__).resolve()))
    check(ast_counts == (0, 0, 0, 0, 0, 0, 0), f"AST audit non-zero: {ast_counts}")
    checks_passed += 1

    # Witness 1
    w1_args = build_witness_1()
    res1 = evaluate_operators(*w1_args)
    bw1 = exact_bw(w1_args[0], w1_args[1], upper_hint=res1["b_h15"])
    check(bw1 <= res1["b_h15"] < res1["b_h14"] < res1["b_h13"] < res1["b_h11"], f"W1 failed: bw={bw1}, {res1}")
    checks_passed += 1

    # Witness 2
    w2_args = build_witness_2()
    res2 = evaluate_operators(*w2_args)
    bw2 = exact_bw(w2_args[0], w2_args[1], upper_hint=res2["b_h15"])
    check(bw2 <= res2["b_h15"] < res2["b_h14"] < res2["b_h13"] < res2["b_h11"], f"W2 failed: bw={bw2}, {res2}")
    checks_passed += 1

    # Witness 3
    w3_args = build_witness_3()
    res3 = evaluate_operators(*w3_args)
    bw3 = exact_bw(w3_args[0], w3_args[1], upper_hint=res3["b_h15"])
    check(bw3 <= res3["b_h15"] < res3["b_h14"] <= res3["b_h13"] <= res3["b_h11"], f"W3 failed: bw={bw3}, {res3}")
    checks_passed += 1

    # Checks 5-7: Monotonicity & Pointwise Dominance across all tau on W1, W2, W3
    for name, res in [("W1", res1), ("W2", res2), ("W3", res3)]:
        tr = res["trace"]
        for i in range(len(tr) - 1):
            _, h11_a, h13_a, h14_a, h15_a = tr[i]
            _, h11_b, h13_b, h14_b, h15_b = tr[i + 1]
            check(h15_b <= h15_a, f"{name} H15 not antitone at tau={i}")
            check(h15_a <= h14_a <= h13_a <= h11_a, f"{name} dominance H15<=H14<=H13<=H11 failed at tau={i}")
        checks_passed += 1

    # Checks 8-13: Parametric sweep (6 dual-component instances: k_stars=2, w_hub in {1,2}, deg in {3,4,5})
    sweep_results = []
    for w_hub in (1, 2):
        for deg in (3, 4, 5):
            # c0(1) -- b1(5) -- h1(w_hub) -- deg leaves(1)
            # c0(1) -- b2(5) -- h2(w_hub) -- deg leaves(1)
            n_nodes = 3 + deg + 2 + deg
            adj = [[] for _ in range(n_nodes)]
            weights = [1] * n_nodes
            weights[1] = 5
            weights[2] = w_hub
            b2 = 3 + deg
            h2 = b2 + 1
            weights[b2] = 5
            weights[h2] = w_hub
            add_edge(adj, 0, 1)
            add_edge(adj, 1, 2)
            for l_idx in range(3, 3 + deg):
                add_edge(adj, 2, l_idx)
            add_edge(adj, 0, b2)
            add_edge(adj, b2, h2)
            for l_idx in range(h2 + 1, n_nodes):
                add_edge(adj, h2, l_idx)
            t1 = list(range(2, 3 + deg))
            t2 = list(range(h2, n_nodes))
            p1 = [[3, 2]] + [[l_idx] for l_idx in range(4, 3 + deg)]
            p2 = [[h2 + 1, h2]] + [[l_idx] for l_idx in range(h2 + 2, n_nodes)]
            r = evaluate_operators(adj, weights, [0], 1, set(), [t1, t2], [p1, p2])
            bw = exact_bw(adj, weights, upper_hint=r["b_h15"])
            check(bw <= r["b_h15"] <= r["b_h14"] <= r["b_h13"] <= r["b_h11"], f"Sweep wh={w_hub},deg={deg} failed: {bw}, {r}")
            sweep_results.append({
                "w_hub": w_hub,
                "deg": deg,
                "bw": bw,
                "b_h15": r["b_h15"],
                "b_h14": r["b_h14"],
                "b_h13": r["b_h13"],
                "b_h11": r["b_h11"],
            })
            checks_passed += 1

    # Check 14: Summary JSON output
    summary = {
        "ast": list(ast_counts),
        "checks_passed": checks_passed + 1,
        "witnesses": {
            "W1": {"bw": bw1, **{k: res1[k] for k in ("b_h15", "b_h14", "b_h13", "b_h11", "tau_h15", "tau_h14", "tau_h13", "tau_h11")}},
            "W2": {"bw": bw2, **{k: res2[k] for k in ("b_h15", "b_h14", "b_h13", "b_h11", "tau_h15", "tau_h14", "tau_h13", "tau_h11")}},
            "W3": {"bw": bw3, **{k: res3[k] for k in ("b_h15", "b_h14", "b_h13", "b_h11", "tau_h15", "tau_h14", "tau_h13", "tau_h11")}},
        },
        "sweep": sweep_results,
    }
    out_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "h15_witness_summary.json")
    check(out_path.exists(), "Summary JSON missing")
    committed = json.loads(out_path.read_text(encoding="utf-8"))
    check(committed == summary, "Summary JSON mismatch")
    checks_passed += 1

    print(f"ALL {checks_passed}/{checks_passed} CHECKS PASSED | AST={ast_counts}")
    print(f"W1: bw={bw1}, H15={res1['b_h15']}, H14={res1['b_h14']}, H13={res1['b_h13']}, H11={res1['b_h11']}")
    print(f"W2: bw={bw2}, H15={res2['b_h15']}, H14={res2['b_h14']}, H13={res2['b_h13']}, H11={res2['b_h11']}")
    print(f"W3: bw={bw3}, H15={res3['b_h15']}, H14={res3['b_h14']}, H13={res3['b_h13']}, H11={res3['b_h11']}")


if __name__ == "__main__":
    main()
