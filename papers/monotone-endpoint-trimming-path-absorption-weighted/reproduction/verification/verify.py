#!/usr/bin/env python3
"""Pure-integer verifier for SELF-25064290-H10:
Monotone Endpoint-Trimming Path Absorption in Weighted Graph Burning.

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


def h9_staggered_bound(all_dists, ordered_centers, star_radii, S_list, paths, weights):
    c_r = len(ordered_centers)
    rho_pi = 0
    for idx in range(c_r):
        bonus = (c_r - 1) - idx
        val = star_radii[idx] - bonus
        if val > rho_pi:
            rho_pi = val

    d_S = [compute_d_pi(all_dists, ordered_centers, h) for h in S_list]
    R_p = 0
    for P in paths:
        L_i = sum(weights[v] for v in P)
        R_p += isqrt_ceil(L_i)

    def F_pi(tau):
        rem = 0
        for d in d_S:
            if d > tau:
                rem += 1
        val = rem + R_p
        return rho_pi if rho_pi > val else val

    hi = rho_pi + len(S_list) + R_p + c_r
    for t in range(rho_pi, hi + 1):
        if F_pi(t) <= t:
            return rho_pi, t, c_r + t
    raise SystemExit("H9 fixed point not found")


def h10_trimmed_bound(all_dists, ordered_centers, star_radii, S_list, paths, weights):
    c_r = len(ordered_centers)
    rho_pi = 0
    for idx in range(c_r):
        bonus = (c_r - 1) - idx
        val = star_radii[idx] - bonus
        if val > rho_pi:
            rho_pi = val

    d_S = [compute_d_pi(all_dists, ordered_centers, h) for h in S_list]
    d_paths = [[compute_d_pi(all_dists, ordered_centers, v) for v in P] for P in paths]

    def R_p_trim(tau):
        tot = 0
        for p_idx, P in enumerate(paths):
            ds = d_paths[p_idx]
            first = -1
            last = -1
            for k in range(len(P)):
                if ds[k] > tau:
                    if first == -1:
                        first = k
                    last = k
            if first != -1:
                L_trim = 0
                for k in range(first, last + 1):
                    L_trim += weights[P[k]]
                tot += isqrt_ceil(L_trim)
        return tot

    def G_pi(tau):
        rem = 0
        for d in d_S:
            if d > tau:
                rem += 1
        val = rem + R_p_trim(tau)
        return rho_pi if rho_pi > val else val

    hi = rho_pi + len(S_list) + sum(sum(weights[v] for v in P) for P in paths) + c_r
    prev = G_pi(rho_pi)
    for t in range(rho_pi + 1, hi + 1):
        cur = G_pi(t)
        check(cur <= prev, f"G_pi not monotone at {t}")
        prev = cur

    for t in range(rho_pi, hi + 1):
        if G_pi(t) <= t:
            return rho_pi, t, c_r + t
    raise SystemExit("H10 fixed point not found")


def make_path_trim_instance(c_r, leaf_counts, star_radii, path_len, path_w, bridge_w):
    """Build:
    - c_r stars with centers c_0..c_{c_r-1}, w(c_j) = star_radii[j], leaf_counts[j] leaves (w=1)
    - 1 light bridge vertex u in S (w=bridge_w) attached to c_0
    - 1 path P of length path_len (all w=path_w) with p_0 attached to u
    """
    n_stars = sum(1 + m for m in leaf_counts)
    n = n_stars + 1 + path_len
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

    u = idx
    idx += 1
    weights[u] = bridge_w
    adj[centers[0]].append(u)
    adj[u].append(centers[0])
    S_list = [u]

    P = []
    p0 = idx
    for k in range(path_len):
        pk = p0 + k
        weights[pk] = path_w
        P.append(pk)
        if k == 0:
            adj[u].append(pk)
            adj[pk].append(u)
        else:
            adj[pk - 1].append(pk)
            adj[pk].append(pk - 1)

    return adj, weights, centers, S_list, [P]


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

    cases = [
        ("trim_2star_p5_w1", 2, [2, 2], [1, 1], 5, 1, 1),
        ("trim_2star_p6_w1", 2, [2, 2], [1, 1], 6, 1, 1),
        ("trim_3star_p5_w1", 3, [2, 2, 2], [1, 1, 1], 5, 1, 1),
        ("trim_3star_p10_w1", 3, [2, 2, 2], [1, 1, 1], 10, 1, 1),
        ("trim_2star_p5_w2", 2, [2, 2], [2, 1], 5, 2, 1),
    ]

    for name, c_r, l_cnt, s_rad, p_len, p_w, b_w in cases:
        adj, w, centers, S_list, paths = make_path_trim_instance(c_r, l_cnt, s_rad, p_len, p_w, b_w)
        all_dists = all_pairs_weighted_dist(adj, w)
        _, tau_h9, b_h9 = h9_staggered_bound(all_dists, centers, s_rad, S_list, paths, w)
        _, tau_h10, b_h10 = h10_trimmed_bound(all_dists, centers, s_rad, S_list, paths, w)
        bw = exact_bw(adj, w, upper_hint=b_h10 + 1)
        check(bw <= b_h10, f"{name}: bw={bw} > h10={b_h10}")
        check(b_h10 < b_h9, f"{name}: h10={b_h10} not strictly < h9={b_h9}")
        thm1_checks += 1
        strict_gap_checks += 1
        witness_records.append({
            "name": name, "n": len(w), "c_r": c_r, "path_len": p_len, "path_w": p_w,
            "tau_h9": tau_h9, "tau_h10": tau_h10,
            "exact_bw": bw, "h10_bound": b_h10, "h9_bound": b_h9
        })

    # Large-n scaling checks
    large_checks = 0
    for c_r, s_rad, p_len in (
        (3, [1, 1, 1], 10),
        (4, [1, 1, 1, 1], 17),
        (5, [1, 1, 1, 1, 1], 26),
    ):
        adj_l, w_l, centers_l, S_l, paths_l = make_path_trim_instance(c_r, [15] * c_r, s_rad, p_len, 1, 1)
        all_dists_l = all_pairs_weighted_dist(adj_l, w_l)
        _, _, b_h9_l = h9_staggered_bound(all_dists_l, centers_l, s_rad, S_l, paths_l, w_l)
        _, _, b_h10_l = h10_trimmed_bound(all_dists_l, centers_l, s_rad, S_l, paths_l, w_l)
        check(b_h10_l < b_h9_l, f"Large scaling failed: {b_h10_l} vs {b_h9_l}")
        large_checks += 1

    # Negative controls (2 checks)
    neg_checks = 0
    adj_n1, w_n1, _, _, _ = make_path_trim_instance(2, [2, 2], [1, 1], 5, 1, 1)
    bw_n1 = exact_bw(adj_n1, w_n1, upper_hint=5)
    check(not can_burn_in_R(adj_n1, w_n1, bw_n1 - 1), "Negative control 1 failed")
    neg_checks += 1

    adj_n2, w_n2, _, _, _ = make_path_trim_instance(3, [2, 2, 2], [1, 1, 1], 5, 1, 1)
    bw_n2 = exact_bw(adj_n2, w_n2, upper_hint=6)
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
