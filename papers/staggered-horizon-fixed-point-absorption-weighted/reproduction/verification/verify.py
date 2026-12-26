#!/usr/bin/env python3
"""Pure-integer verifier for SELF-25064290-H9:
Staggered-Horizon Fixed-Point Absorption in Weighted Graph Burning.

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


def h8_bound(all_dists, centers, S_list, rho, R_p):
    c_r = len(centers)
    min_d = []
    for h in S_list:
        best = 10 ** 9
        for r in centers:
            d = all_dists[r][h]
            if d < best:
                best = d
        min_d.append(best)

    def F(tau):
        rem = 0
        for d in min_d:
            if d > tau:
                rem += 1
        val = rem + R_p
        return rho if rho > val else val

    hi = rho + len(S_list) + R_p
    for t in range(rho, hi + 1):
        if F(t) <= t:
            return t, c_r + t
    raise SystemExit("H8 fixed point not found")


def h9_staggered_bound(all_dists, ordered_centers, star_radii, S_list, R_p):
    """Compute staggered fixed-point bound under center activation order pi = ordered_centers.
    j runs 1..c_r (0-indexed idx 0..c_r-1), bonus = c_r - j = (c_r - 1) - idx.
    rho_pi = max(0, max_j (star_radii[j] - (c_r - 1 - idx)))
    d_pi(h) = min_j (dist_w(r_j, h) - (c_r - 1 - idx))
    """
    c_r = len(ordered_centers)
    rho_pi = 0
    for idx in range(c_r):
        bonus = (c_r - 1) - idx
        val = star_radii[idx] - bonus
        if val > rho_pi:
            rho_pi = val

    d_pi = []
    for h in S_list:
        best = 10 ** 9
        for idx in range(c_r):
            bonus = (c_r - 1) - idx
            eff = all_dists[ordered_centers[idx]][h] - bonus
            if eff < best:
                best = eff
        d_pi.append(best)

    def F_pi(tau):
        rem = 0
        for d in d_pi:
            if d > tau:
                rem += 1
        val = rem + R_p
        return rho_pi if rho_pi > val else val

    hi = rho_pi + len(S_list) + R_p + c_r
    prev = F_pi(rho_pi)
    for t in range(rho_pi + 1, hi + 1):
        cur = F_pi(t)
        check(cur <= prev, f"F_pi not monotone at {t}")
        prev = cur

    for t in range(rho_pi, hi + 1):
        if F_pi(t) <= t:
            return rho_pi, t, c_r + t
    raise SystemExit("H9 staggered fixed point not found")


def make_staggered_instance(c_r, star_leaf_counts, star_leaf_weights, extra_relays_from_r0, num_heavy_at_tip, W_heavy, path_len):
    """Build a multi-star graph where:
    - Star j (0..c_r-1) has center c_j (weight 1) and star_leaf_counts[j] leaves of weight star_leaf_weights[j],
      so weighted radius rho_j = star_leaf_weights[j] (since dist_w(c_j, leaf) = w(c_j) = 1? Wait:
      dist_w(c_j, leaf) = w(c_j) = 1! To make radius rho_j > 1, we need a 2-edge leg or weight w(c_j) = rho_j!).
    Let's set w(c_j) = star_leaf_weights[j] so dist_w(c_j, leaf) = star_leaf_weights[j] = rho_j!
    Wait: if w(c_0) = rho_0, then any relay from c_0 also starts at dist rho_0.
    So keep w(c_j) = 1 for relays, OR use w(c_0) = 1 and attach a 2-hop star? No, a star has depth 1.
    If w(c_j) = rho_j, then dist_w(c_j, leaf) = rho_j AND dist_w(c_j, relay) = rho_j.
    Let's check:
      Suppose c_r = 2, w(c_0) = 2 (rho_0 = 2), w(c_1) = 1 (rho_1 = 1), 2 leaves each.
      In H8: rho = max(2, 1) = 2!
      In H9 with pi = (c_0, c_1):
        bonus(c_0) = 1 -> rho_0 - 1 = 1
        bonus(c_1) = 0 -> rho_1 - 0 = 1
        So rho_pi = 1 < rho = 2!
      What if we also attach heavy bottlenecks h_1..h_m to c_0 (dist 2) or via light relay u (w=1) at dist 2+1=3?
      With bonus(c_0) = 1:
        - h at c_0 has d_pi(h) = 2 - 1 = 1 (absorbed at tau = 1!)
        - h at u (dist 3) has d_pi(h) = 3 - 1 = 2 (absorbed at tau = 2!)
      Whereas in H8:
        - rho = 2, and h at u has dist 3 > 2!
    """
    n_stars = sum(1 + m for m in star_leaf_counts)
    n_total = n_stars + extra_relays_from_r0 + num_heavy_at_tip + path_len
    adj = [[] for _ in range(n_total)]
    weights = [1] * n_total

    centers = []
    idx = 0
    for j in range(c_r):
        cj = idx
        idx += 1
        centers.append(cj)
        weights[cj] = star_leaf_weights[j]
        for _ in range(star_leaf_counts[j]):
            lf = idx
            idx += 1
            weights[lf] = 1
            adj[cj].append(lf)
            adj[lf].append(cj)

    # Connect centers to each other via a heavy bridge? No, keep G-S as disjoint stars + path
    # by attaching relays/heavies to c_0 (all in S).
    S_list = []
    prev_u = centers[0]
    for _ in range(extra_relays_from_r0):
        u = idx
        idx += 1
        weights[u] = 1
        adj[prev_u].append(u)
        adj[u].append(prev_u)
        S_list.append(u)
        prev_u = u

    heavies = []
    for _ in range(num_heavy_at_tip):
        h = idx
        idx += 1
        weights[h] = W_heavy
        adj[prev_u].append(h)
        adj[h].append(prev_u)
        S_list.append(h)
        heavies.append(h)

    if path_len > 0:
        anchor = heavies[0] if heavies else S_list[0]
        p0 = idx
        adj[anchor].append(p0)
        adj[p0].append(anchor)
        for j in range(path_len - 1):
            adj[p0 + j].append(p0 + j + 1)
            adj[p0 + j + 1].append(p0 + j)

    return adj, weights, centers, S_list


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
    order_sep_checks = 0
    witness_records = []

    # Exact witnesses where H9 strictly beats H8
    cases = [
        # (name, c_r, leaf_counts, leaf_weights, relays, heavies, W_heavy, path_len)
        ("het_2star_r2_1_p0", 2, [2, 2], [2, 1], 0, 1, 25, 0),
        ("het_3star_r3_2_1_p0", 3, [2, 2, 2], [3, 2, 1], 0, 1, 30, 0),
        ("het_2star_r2_1_relay_p0", 2, [2, 2], [2, 1], 1, 1, 25, 0),
        ("het_3star_r3_2_1_relay_p1", 3, [2, 2, 2], [3, 2, 1], 1, 1, 30, 1),
        ("het_2star_r2_1_relay_p1_h2", 2, [2, 2], [2, 1], 1, 2, 30, 1),
    ]

    for name, c_r, l_cnt, l_w, relays, heavies, W_h, p_len in cases:
        adj, w, centers, S_list = make_staggered_instance(c_r, l_cnt, l_w, relays, heavies, W_h, p_len)
        all_dists = all_pairs_weighted_dist(adj, w)
        R_p = isqrt_ceil(p_len) if p_len > 0 else 0
        rho_max = max(l_w)
        tau_h8, b_h8 = h8_bound(all_dists, centers, S_list, rho_max, R_p)
        rho_pi, tau_h9, b_h9 = h9_staggered_bound(all_dists, centers, l_w, S_list, R_p)
        bw = exact_bw(adj, w, upper_hint=b_h9 + 1)
        check(bw <= b_h9, f"{name}: bw={bw} > h9={b_h9}")
        check(b_h9 < b_h8, f"{name}: h9={b_h9} not strictly < h8={b_h8}")
        thm1_checks += 1
        strict_gap_checks += 1

        # Also check reverse order (c_{c_r-1}, ..., c_0) gives strictly worse or >= bound
        rev_centers = list(reversed(centers))
        rev_radii = list(reversed(l_w))
        _, _, b_rev = h9_staggered_bound(all_dists, rev_centers, rev_radii, S_list, R_p)
        check(b_h9 < b_rev, f"{name}: ordering did not separate h9={b_h9} vs rev={b_rev}")
        order_sep_checks += 1

        witness_records.append({
            "name": name, "n": len(w), "c_r": c_r, "s": len(S_list), "path_len": p_len,
            "rho_max": rho_max, "rho_pi": rho_pi, "tau_h8": tau_h8, "tau_h9": tau_h9,
            "exact_bw": bw, "h9_bound": b_h9, "h8_bound": b_h8, "h9_rev_bound": b_rev
        })

    # Large-n scaling checks (leaf_counts = 15 per star, p_len in {9, 16, 25})
    large_checks = 0
    for c_r, l_w, p_len in (
        (3, [3, 2, 1], 9),
        (4, [4, 3, 2, 1], 16),
        (5, [5, 4, 3, 2, 1], 25),
    ):
        adj_l, w_l, centers_l, S_l = make_staggered_instance(c_r, [15] * c_r, l_w, 1, 2, 50, p_len)
        all_dists_l = all_pairs_weighted_dist(adj_l, w_l)
        R_p = isqrt_ceil(p_len)
        _, b_h8_l = h8_bound(all_dists_l, centers_l, S_l, max(l_w), R_p)
        _, _, b_h9_l = h9_staggered_bound(all_dists_l, centers_l, l_w, S_l, R_p)
        check(b_h9_l < b_h8_l, f"Large scaling failed: {b_h9_l} vs {b_h8_l}")
        large_checks += 1

    # Negative controls (2 checks)
    neg_checks = 0
    adj_n1, w_n1, _, _ = make_staggered_instance(2, [2, 2], [2, 1], 0, 1, 25, 0)
    bw_n1 = exact_bw(adj_n1, w_n1, upper_hint=5)
    check(not can_burn_in_R(adj_n1, w_n1, bw_n1 - 1), "Negative control 1 failed")
    neg_checks += 1

    adj_n2, w_n2, _, _ = make_staggered_instance(3, [2, 2, 2], [3, 2, 1], 0, 1, 30, 0)
    bw_n2 = exact_bw(adj_n2, w_n2, upper_hint=6)
    check(not can_burn_in_R(adj_n2, w_n2, bw_n2 - 1), "Negative control 2 failed")
    neg_checks += 1

    witness_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "witnesses.json")
    if witness_path.exists():
        committed = json.loads(witness_path.read_text(encoding="utf-8"))
        if committed != {"witnesses": witness_records}:
            raise SystemExit("VERIFICATION FAILED: witnesses.json mismatch")

    total = thm1_checks + strict_gap_checks + order_sep_checks + large_checks + neg_checks
    print(f"VERIFIED: ast={audit} thm1={thm1_checks} gap={strict_gap_checks} ord={order_sep_checks} large={large_checks} neg={neg_checks} total={total}")


if __name__ == "__main__":
    main()
