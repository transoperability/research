"""Exact rational verification for the universal local bridge-excess surplus law.

Author: Henry Chan Jung (B2AGI . TRANSOPERABILITY)
Concept DOI: https://doi.org/10.5281/zenodo.24763403
Uses only the Python standard library (fractions.Fraction); zero floats, zero asserts.
"""

from fractions import Fraction


def multigraph_payoff(adj_mult, subset, n_total, v, is_grand=False):
    """Exact average-degree-equalized payoff u_v(S) on a loopless multigraph.

    adj_mult[u][w] = edge multiplicity between u and w (symmetric, no self-loops).
    """
    s_set = set(subset)
    deg_s = {u: sum(m for w, m in adj_mult[u].items() if w in s_set) for u in s_set}
    d_sum = sum(m * deg_s[w] for w, m in adj_mult[v].items() if w in s_set)
    outside = 0 if is_grand else (n_total - len(s_set))
    return Fraction(n_total + 1, deg_s[v] + 1) * (d_sum - 1) + Fraction(outside, 1)


def add_edge(adj_mult, u, w, mult=1):
    if mult <= 0:
        return
    adj_mult[u][w] = adj_mult[u].get(w, 0) + mult
    adj_mult[w][u] = adj_mult[w].get(u, 0) + mult


def build_regular_mult(t, d):
    adj = {i: {} for i in range(t)}
    seen = set()
    half = d // 2
    for i in range(t):
        for step in range(1, half + 1):
            j = (i + step) % t
            e = (min(i, j), max(i, j))
            if e not in seen:
                seen.add(e)
                add_edge(adj, i, j, 1)
    if d % 2 == 1:
        for i in range(t // 2):
            j = i + t // 2
            e = (min(i, j), max(i, j))
            if e not in seen:
                seen.add(e)
                add_edge(adj, i, j, 1)
    return adj


def combine_with_bridge(dt_adj, ck_edges, k, bridge_edges):
    """Combine a d-regular graph D_t (0..t-1) and arbitrary C_k (t..t+k-1) via bridge_edges (v, u, mult)."""
    t = len(dt_adj)
    adj = {i: dict(dt_adj[i]) for i in range(t)}
    for j in range(k):
        adj[t + j] = {}
    for u, w, m in ck_edges:
        add_edge(adj, t + u, t + w, m)
    for v, u, m in bridge_edges:
        add_edge(adj, v, t + u, m)
    return adj, set(range(t)), set(range(t, t + k))


def local_bridge_excess(adj, set_d, set_c, d, v):
    """Compute exact Delta(v) = B_int(v) + sum_{u in N_B(v)} (deg_G(u) - d) - (d + 1) and b(v)."""
    deg_g = {u: sum(adj[u].values()) for u in adj}
    b_val = {u: sum(m for w, m in adj[u].items() if w in set_c) for u in set_d}
    b_int = sum(m * b_val[y] for y, m in adj[v].items() if y in set_d)
    ext_excess = sum(m * (deg_g[u] - d) for u, m in adj[v].items() if u in set_c)
    return b_val[v], b_int + ext_excess - (d + 1)


def main():
    checks = 0
    failures = 0

    def check_eq(got, exp, label):
        nonlocal checks, failures
        checks += 1
        if got != exp:
            failures += 1
            print(f"FAIL {label}: got={got} exp={exp}")

    # 1. Irregular simple and multigraph bridges from d-regular D_t to arbitrary (non-regular) C_k
    test_cases = [
        # (name, t, d, k, ck_edges, bridge_edges)
        ("C4_to_P3_irreg", 4, 2, 3, [(0, 1, 1), (1, 2, 1)], [(0, 0, 1), (0, 1, 1), (1, 2, 1)]),
        ("K4_to_star_multi", 4, 3, 4, [(0, 1, 1), (0, 2, 1), (0, 3, 1)], [(0, 0, 2), (1, 1, 1), (2, 0, 1), (3, 2, 3)]),
        ("C5_to_K3_multi", 5, 2, 3, [(0, 1, 1), (1, 2, 1), (0, 2, 1)], [(0, 0, 3), (1, 1, 1), (3, 2, 2)]),
        ("K3_to_asym_multi", 3, 2, 3, [(0, 1, 2), (1, 2, 1)], [(0, 0, 2), (1, 1, 1)]),
        ("C6_to_K2_sparse", 6, 2, 2, [(0, 1, 1)], [(0, 0, 1), (1, 0, 1), (2, 1, 1), (4, 1, 2)]),
        ("K4_to_I2_indirect_veto", 4, 3, 2, [], [(1, 0, 1), (1, 1, 1), (2, 0, 1), (2, 1, 1), (3, 0, 1), (3, 1, 1)]),
        ("K4_to_I2_indirect_const", 4, 3, 2, [], [(1, 0, 2), (2, 1, 2)]),
        ("K4_to_I2_indirect_peel", 4, 3, 2, [], [(1, 0, 1), (2, 1, 1), (3, 0, 1)]),
        ("K2_to_K3_multi_hub", 2, 1, 3, [(0, 1, 1), (1, 2, 1), (0, 2, 1)], [(0, 0, 2), (1, 1, 1)]),
        ("C4_to_C4_skew", 4, 2, 4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)], [(0, 0, 1), (1, 0, 1), (2, 1, 2), (3, 2, 1)]),
    ]

    for name, t, d, k, ck_edges, bridge_edges in test_cases:
        dt_adj = build_regular_mult(t, d)
        adj, set_d, set_c = combine_with_bridge(dt_adj, ck_edges, k, bridge_edges)
        set_v = set_d | set_c
        for v in range(t):
            bv, delta_v = local_bridge_excess(adj, set_d, set_c, d, v)
            slope_exp = Fraction(delta_v, d + bv + 1)
            for n_val in (t + k, t + k + 9, t + k + 23):
                got = multigraph_payoff(adj, set_v, n_val, v, True) - multigraph_payoff(adj, set_d, n_val, v, False)
                exp = (n_val + 1) * slope_exp + (t + 1)
                check_eq(got, exp, f"univ_{name}_v{v}_N{n_val}")

    # 2. Indirect-loading phase transition on unbridged vertex 0 in K_4 (b(0) = 0)
    k4 = build_regular_mult(4, 3)
    # Peel: B_int(0) = 3 -> Delta = -1, slope = -1/4
    adj_p, sd_p, sc_p = combine_with_bridge(k4, [], 2, [(1, 0, 1), (2, 1, 1), (3, 0, 1)])
    check_eq(local_bridge_excess(adj_p, sd_p, sc_p, 3, 0), (0, -1), "indirect_peel_delta")
    check_eq(multigraph_payoff(adj_p, sd_p | sc_p, 19, 0, True) - multigraph_payoff(adj_p, sd_p, 19, 0, False),
             Fraction(0, 1), "indirect_peel_tie_N19")
    # Constant: B_int(0) = 4 -> Delta = 0, exact constant surplus 5
    adj_c, sd_c, sc_c = combine_with_bridge(k4, [], 2, [(1, 0, 2), (2, 1, 2)])
    check_eq(local_bridge_excess(adj_c, sd_c, sc_c, 3, 0), (0, 0), "indirect_const_delta")
    for n_val in (6, 20, 100):
        check_eq(multigraph_payoff(adj_c, sd_c | sc_c, n_val, 0, True) - multigraph_payoff(adj_c, sd_c, n_val, 0, False),
                 Fraction(5, 1), f"indirect_const_N{n_val}")
    # Veto: B_int(0) = 6 -> Delta = +2, slope = +1/2
    adj_v, sd_v, sc_v = combine_with_bridge(k4, [], 2, [(1, 0, 1), (1, 1, 1), (2, 0, 1), (2, 1, 1), (3, 0, 1), (3, 1, 1)])
    check_eq(local_bridge_excess(adj_v, sd_v, sc_v, 3, 0), (0, 2), "indirect_veto_delta")
    check_eq(multigraph_payoff(adj_v, sd_v | sc_v, 6, 0, True) - multigraph_payoff(adj_v, sd_v, 6, 0, False),
             Fraction(17, 2), "indirect_veto_N6")

    # 3. Exact unification checks recovering earlier special families from Delta(v)
    # 3a. Spanning (r,s)-biregular: K_4 matched to C_4 (t=4, d=3, k=4, c=2, r=1, s=1) -> Delta = 1*(2+1)-4 = -1
    adj_b, sd_b, sc_b = combine_with_bridge(k4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)], 4,
                                            [(0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1)])
    for v in range(4):
        check_eq(local_bridge_excess(adj_b, sd_b, sc_b, 3, v), (1, -1), f"unif_bireg_v{v}")
    # 3b. Single bridge: C_4 -- C_4 (d=c=2) -> w: Delta=-2, adj: Delta=-2, opp: Delta=-3
    c4 = build_regular_mult(4, 2)
    adj_s, sd_s, sc_s = combine_with_bridge(c4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)], 4, [(0, 0, 1)])
    check_eq(local_bridge_excess(adj_s, sd_s, sc_s, 2, 0), (1, -2), "unif_sb_w")
    check_eq(local_bridge_excess(adj_s, sd_s, sc_s, 2, 1), (0, -2), "unif_sb_adj")
    check_eq(local_bridge_excess(adj_s, sd_s, sc_s, 2, 2), (0, -3), "unif_sb_nonadj")
    # 3c. Complete join: I_3 join K_2 (t=2, d=1, k=3, c=0) -> Delta = (3-1)*2 = 4, slope = 4/5
    k2 = build_regular_mult(2, 1)
    adj_j, sd_j, sc_j = combine_with_bridge(k2, [], 3, [(0, 0, 1), (0, 1, 1), (0, 2, 1), (1, 0, 1), (1, 1, 1), (1, 2, 1)])
    for v in range(2):
        check_eq(local_bridge_excess(adj_j, sd_j, sc_j, 1, v), (3, 4), f"unif_join_v{v}")
    # 3d. Local matching: C_6 with adjacent M={0,1,2} -> v1: Delta=0, v0: Delta=-1, v3: Delta=-2
    c6 = build_regular_mult(6, 2)
    adj_m, sd_m, sc_m = combine_with_bridge(c6, [(i, (i + 1) % 6, 1) for i in range(6)], 6,
                                            [(0, 0, 1), (1, 1, 1), (2, 2, 1)])
    check_eq(local_bridge_excess(adj_m, sd_m, sc_m, 2, 1), (1, 0), "unif_match_v1")
    check_eq(local_bridge_excess(adj_m, sd_m, sc_m, 2, 0), (1, -1), "unif_match_v0")
    check_eq(local_bridge_excess(adj_m, sd_m, sc_m, 2, 3), (0, -2), "unif_match_v3")
    check_eq(local_bridge_excess(adj_m, sd_m, sc_m, 2, 4), (0, -3), "unif_match_v4")

    # 4. Full sweep of all irregular bridge-degree profiles (b_0, b_1, b_2) in {0,1,2,3}^3 on K_3 -> I_2
    k3 = build_regular_mult(3, 2)
    sweep_cases = 0
    for b0 in range(4):
        for b1 in range(4):
            for b2 in range(4):
                if b0 + b1 + b2 == 0:
                    continue
                sweep_cases += 1
                edges = []
                for v, bv in enumerate((b0, b1, b2)):
                    if bv > 0:
                        edges.append((v, 0, bv))
                adj_sw, sd_sw, sc_sw = combine_with_bridge(k3, [], 2, edges)
                for v in range(3):
                    bv, delta_v = local_bridge_excess(adj_sw, sd_sw, sc_sw, 2, v)
                    got = multigraph_payoff(adj_sw, sd_sw | sc_sw, 11, v, True) - multigraph_payoff(adj_sw, sd_sw, 11, v, False)
                    exp = Fraction(12 * delta_v, 2 + bv + 1) + 4
                    check_eq(got, exp, f"sweep_{b0}_{b1}_{b2}_v{v}")

    status = "PASS_ALL" if failures == 0 else f"FAIL_{failures}"
    print(f"TEST_CASES={len(test_cases)} SWEEP_PROFILES={sweep_cases}")
    print(f"UNIVERSAL_EXCESS_CHECKS={checks} STATUS={status}")


if __name__ == "__main__":
    main()
