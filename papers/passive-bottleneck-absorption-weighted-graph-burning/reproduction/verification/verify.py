#!/usr/bin/env python3
"""Pure-integer read-only verifier for Passive-Bottleneck Absorption in Weighted Graph Burning.

AST-safe pure-integer implementation (no float, math, assert, div, eval, exec, os, or file writes).
All checks use explicit `if not cond: raise SystemExit(...)` so `-O` never strips checks.
Dual-mode verified under `python3 -I -B` and `python3 -I -B -O`.
"""

import ast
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


def h5_bound(c_r, rho, s, n_p, c_p, W_prime):
    R_p = (isqrt_ceil(n_p * W_prime) + c_p - 1) if c_p >= 1 else 0
    inner = s + R_p
    if rho > inner:
        inner = rho
    return c_r + inner


def h7_bound(c_r, rho, s_rem, n_p, c_p, W_prime):
    R_p = (isqrt_ceil(n_p * W_prime) + c_p - 1) if c_p >= 1 else 0
    inner = s_rem + R_p
    if rho > inner:
        inner = rho
    return c_r + inner


def make_heavy_spine_star_caterpillar(k_spine, m_leaves, W_prime, W_heavy):
    """Spine of k_spine heavy vertices 0..k_spine-1 (weight W_heavy) forming a path.
    Each spine vertex i is adjacent to a light star center c_i (weight W_prime) with m_leaves leaves (weight W_prime).
    Total vertices n = k_spine * (2 + m_leaves).
    Here s = k_spine, c_r = k_spine, rho = W_prime, and every spine vertex i is adjacent to c_i,
    so dist_w(c_i, i) = W_prime <= rho => S_abs = S, s_rem = 0.
    """
    n = k_spine * (2 + m_leaves)
    adj = [[] for _ in range(n)]
    weights = [W_prime] * n
    for i in range(k_spine):
        weights[i] = W_heavy
        if i + 1 < k_spine:
            adj[i].append(i + 1)
            adj[i + 1].append(i)
    centers = []
    idx = k_spine
    for i in range(k_spine):
        c = idx
        idx += 1
        centers.append(c)
        adj[i].append(c)
        adj[c].append(i)
        for _ in range(m_leaves):
            lf = idx
            idx += 1
            adj[c].append(lf)
            adj[lf].append(c)
    return adj, weights, centers


def make_heavy_spine_with_unabsorbed_bottleneck(k_spine, m_leaves, W_prime, W_heavy):
    """Same heavy spine 0..k_spine-1 with star bushes, PLUS 1 isolated-branch heavy vertex u*
    attached only to spine vertex 0 (so u* is NOT within W' of any light star center: s_rem = 1).
    """
    adj, weights, centers = make_heavy_spine_star_caterpillar(k_spine, m_leaves, W_prime, W_heavy)
    u_star = len(weights)
    adj.append([0])
    adj[0].append(u_star)
    weights.append(W_heavy)
    return adj, weights, centers, u_star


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
    allowed_imports = {"ast", "sys"}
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
    exact_checks = 0

    # 1. Exact verification on s > W' heavy-spine star-caterpillars (S_rem = empty)
    cases = [
        ("spine_3_star2_W1", 3, 2, 1, 20),
        ("spine_3_star3_W1", 3, 3, 1, 20),
        ("spine_4_star2_W1", 4, 2, 1, 25),
        ("spine_3_star2_W2", 3, 2, 2, 30),
    ]
    for name, k_sp, m_lf, W_prime, W_heavy in cases:
        adj, w, centers = make_heavy_spine_star_caterpillar(k_sp, m_lf, W_prime, W_heavy)
        all_dists = all_pairs_weighted_dist(adj, w)
        for i in range(k_sp):
            check(all_dists[centers[i]][i] <= W_prime, f"{name}: absorption failed for {i}")
        b_h7 = h7_bound(c_r=k_sp, rho=W_prime, s_rem=0, n_p=0, c_p=0, W_prime=W_prime)
        b_h5 = h5_bound(c_r=k_sp, rho=W_prime, s=k_sp, n_p=0, c_p=0, W_prime=W_prime)
        bw = exact_bw(adj, w, upper_hint=b_h7 + 1)
        check(bw == b_h7 and b_h7 < b_h5, f"{name}: bw={bw}, h7={b_h7}, h5={b_h5}")
        thm1_checks += 1
        exact_checks += 1

    # 2. Mixed absorption: 3 absorbed spine vertices + 1 unabsorbed bottleneck u* (s=4, s_rem=1)
    adj_m, w_m, centers_m, u_star = make_heavy_spine_with_unabsorbed_bottleneck(3, 2, 1, 20)
    all_dists_m = all_pairs_weighted_dist(adj_m, w_m)
    for i in range(3):
        check(all_dists_m[centers_m[i]][i] <= 1, "Mixed absorption failed")
    check(all_dists_m[centers_m[0]][u_star] > 1, "u_star should not be absorbed")
    b_h7_m = h7_bound(c_r=3, rho=1, s_rem=1, n_p=0, c_p=0, W_prime=1)
    b_h5_m = h5_bound(c_r=3, rho=1, s=4, n_p=0, c_p=0, W_prime=1)
    bw_m = exact_bw(adj_m, w_m, upper_hint=b_h7_m + 1)
    check(bw_m == b_h7_m and b_h7_m < b_h5_m, f"Mixed failed: bw={bw_m}, h7={b_h7_m}, h5={b_h5_m}")
    thm1_checks += 1
    exact_checks += 1

    # 3. Large-n constructive verification on k_spine in {5, 10, 20}, m_leaves=10, W'=1, W_heavy=100
    large_checks = 0
    for k_sp in (5, 10, 20):
        adj_l, w_l, centers_l = make_heavy_spine_star_caterpillar(k_sp, 10, 1, 100)
        b_h7_l = h7_bound(c_r=k_sp, rho=1, s_rem=0, n_p=0, c_p=0, W_prime=1)
        b_h5_l = h5_bound(c_r=k_sp, rho=1, s=k_sp, n_p=0, c_p=0, W_prime=1)
        check(b_h7_l == k_sp + 1 and b_h5_l == 2 * k_sp, "Large bound mismatch")
        for j in range(k_sp):
            d = weighted_shortest_paths(adj_l, w_l, centers_l[j])
            check((j + 1) + d[j] <= b_h7_l, "Spine vertex missed deadline")
        large_checks += 1

    # 4. Negative controls (2 checks)
    neg_checks = 0
    adj_n1, w_n1, _ = make_heavy_spine_star_caterpillar(4, 2, 1, 25)
    check(not can_burn_in_R(adj_n1, w_n1, 4), "Negative control 1 failed")
    neg_checks += 1

    adj_n2, w_n2, _, _ = make_heavy_spine_with_unabsorbed_bottleneck(3, 2, 1, 20)
    check(not can_burn_in_R(adj_n2, w_n2, 3), "Negative control 2 failed")
    neg_checks += 1

    total = thm1_checks + exact_checks + large_checks + neg_checks
    print(f"VERIFIED: ast={audit} thm1={thm1_checks} exact={exact_checks} large={large_checks} neg={neg_checks} total={total}")


if __name__ == "__main__":
    main()
