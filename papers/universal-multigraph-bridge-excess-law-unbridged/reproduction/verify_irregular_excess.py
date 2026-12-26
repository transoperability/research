"""Exact rational verification for the universal irregular-module local bridge-excess law.

Author: Henry Chan Jung (B2AGI . TRANSOPERABILITY)
Concept DOI: https://doi.org/10.5281/zenodo.24763403
Uses only the Python standard library (fractions.Fraction); zero floats, zero asserts.
"""

from fractions import Fraction


def multigraph_payoff(adj_mult, subset, n_total, v, is_grand=False):
    """Exact average-degree-equalized payoff u_v(S) on a loopless multigraph."""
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


def build_pair(t, dt_edges, k, ck_edges, bridge_edges):
    """Build disjoint loopless multigraphs D_t (0..t-1) and C_k (t..t+k-1) plus bipartite bridge."""
    adj = {i: {} for i in range(t + k)}
    for u, w, m in dt_edges:
        add_edge(adj, u, w, m)
    for u, w, m in ck_edges:
        add_edge(adj, t + u, t + w, m)
    for v, u, m in bridge_edges:
        add_edge(adj, v, t + u, m)
    return adj, set(range(t)), set(range(t, t + k))


def irregular_excess(adj, set_d, set_c, v):
    """Return (d_v, b_v, q_v, delta_v, gamma_v) for arbitrary loopless multigraph D_t."""
    d_int = {u: sum(m for w, m in adj[u].items() if w in set_d) for u in set_d}
    deg_g = {u: sum(adj[u].values()) for u in adj}
    b_val = {u: sum(m for w, m in adj[u].items() if w in set_c) for u in set_d}

    dv = d_int[v]
    bv = b_val[v]
    D_v = sum(m * d_int[y] for y, m in adj[v].items() if y in set_d)
    q_v = Fraction(D_v + dv, dv + 1)

    b_int = sum(m * b_val[y] for y, m in adj[v].items() if y in set_d)
    ext_excess = sum((m * (deg_g[u] - q_v) for u, m in adj[v].items() if u in set_c), Fraction(0, 1))
    delta_v = Fraction(b_int, 1) + ext_excess - (dv + 1)

    # Pure integer scaled excess Gamma(v) = (d_v + 1) * Delta(v)
    ext_int = sum(m * ((dv + 1) * deg_g[u] - (D_v + dv)) for u, m in adj[v].items() if u in set_c)
    gamma_v = (dv + 1) * b_int + ext_int - (dv + 1) * (dv + 1)
    return dv, bv, q_v, delta_v, gamma_v


def main():
    checks = 0
    failures = 0

    def check_eq(got, exp, label):
        nonlocal checks, failures
        checks += 1
        if got != exp:
            failures += 1
            print(f"FAIL {label}: got={got} exp={exp}")

    # 1. Diverse irregular simple & multigraph modules D_t linked to arbitrary C_k
    cases = [
        ("K13_star_to_K2", 4, [(0, 1, 1), (0, 2, 1), (0, 3, 1)], 2, [(0, 1, 1)],
         [(0, 0, 1), (1, 1, 2)]),
        ("P4_to_P3_multi", 4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 3, [(0, 1, 1), (1, 2, 1)],
         [(0, 0, 2), (1, 1, 1), (3, 2, 3)]),
        ("K14_star_hub_load", 5, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], 2, [],
         [(0, 0, 2), (0, 1, 1)]),
        ("diamond_to_star", 4, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (1, 2, 1), (2, 3, 1)], 3, [(0, 1, 1), (0, 2, 1)],
         [(0, 0, 1), (1, 1, 2), (3, 0, 3)]),
        ("multi_Dt_to_multi_Ck", 4, [(0, 1, 2), (1, 2, 1), (2, 3, 3), (0, 3, 1)], 3, [(0, 1, 2), (1, 2, 1)],
         [(0, 0, 1), (1, 1, 2), (2, 2, 1), (3, 0, 2)]),
        ("paw_to_K3", 4, [(0, 1, 1), (1, 2, 1), (0, 2, 1), (2, 3, 1)], 3, [(0, 1, 1), (1, 2, 1), (0, 2, 1)],
         [(0, 0, 2), (2, 1, 1), (3, 2, 1)]),
        ("isolated_in_Dt", 3, [(0, 1, 1)], 2, [(0, 1, 1)],
         [(2, 0, 1), (2, 1, 2), (0, 0, 1)]),
        ("skew_tree_to_C4", 5, [(0, 1, 1), (1, 2, 1), (1, 3, 1), (3, 4, 1)], 4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)],
         [(1, 0, 1), (2, 1, 2), (4, 3, 1)]),
    ]

    for name, t, dt_e, k, ck_e, br_e in cases:
        adj, sd, sc = build_pair(t, dt_e, k, ck_e, br_e)
        sv = sd | sc
        for v in range(t):
            dv, bv, qv, delta_v, gamma_v = irregular_excess(adj, sd, sc, v)
            # Check exact integer scaling Gamma(v) == (d_v + 1) * Delta(v)
            check_eq(Fraction(gamma_v, 1), (dv + 1) * delta_v, f"gamma_{name}_v{v}")
            # Check exact surplus identity at 3 ambient sizes
            slope_exp = Fraction(gamma_v, (dv + 1) * (dv + bv + 1))
            for n_val in (t + k, t + k + 8, t + k + 25):
                got = multigraph_payoff(adj, sv, n_val, v, True) - multigraph_payoff(adj, sd, n_val, v, False)
                exp = (n_val + 1) * slope_exp + (t + 1)
                check_eq(got, exp, f"irreg_{name}_v{v}_N{n_val}")

    # 2. Unbridged-vertex D_v immunity check on K_{1,m} star leaf (v=1, b_1=0, d_1=1)
    # Regardless of hub degree m in {2,3,4,5,6}, Delta(1) = b(0) - 2!
    for m in range(2, 7):
        star_e = [(0, i, 1) for i in range(1, m + 1)]
        for b_hub in (1, 2, 3):
            adj_s, sd_s, sc_s = build_pair(m + 1, star_e, 1, [], [(0, 0, b_hub)])
            dv, bv, qv, delta_v, _ = irregular_excess(adj_s, sd_s, sc_s, 1)
            check_eq((dv, bv, qv, delta_v), (1, 0, Fraction(m + 1, 2), Fraction(b_hub - 2, 1)),
                     f"leaf_m{m}_bhub{b_hub}")
            # Verify exact surplus independent of m (except offset t+1 = m+2)
            got = multigraph_payoff(adj_s, sd_s | sc_s, 20, 1, True) - multigraph_payoff(adj_s, sd_s, 20, 1, False)
            exp = Fraction(21 * (b_hub - 2), 2) + (m + 2)
            check_eq(got, exp, f"leaf_payoff_m{m}_bhub{b_hub}")

    # 3. Regular specialization recovery: K_4 (d=3) linked to I_2 (indirect veto B_int=6)
    k4_e = [(i, j, 1) for i in range(4) for j in range(i + 1, 4)]
    adj_k4, sd_k4, sc_k4 = build_pair(4, k4_e, 2, [], [(1, 0, 1), (1, 1, 1), (2, 0, 1), (2, 1, 1), (3, 0, 1), (3, 1, 1)])
    dv, bv, qv, delta_v, gamma_v = irregular_excess(adj_k4, sd_k4, sc_k4, 0)
    check_eq((dv, bv, qv, delta_v, gamma_v), (3, 0, Fraction(3, 1), Fraction(2, 1), 8), "k4_reg_recovery")

    status = "PASS_ALL" if failures == 0 else f"FAIL_{failures}"
    print(f"CASES={len(cases)} STAR_LEAF_CHECKS=15")
    print(f"IRREGULAR_EXCESS_CHECKS={checks} STATUS={status}")


if __name__ == "__main__":
    main()
