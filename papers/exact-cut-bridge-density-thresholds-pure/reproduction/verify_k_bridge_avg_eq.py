"""Exact rational verifier for SELF-24763403-H44 (1.0.0-rc1).

Verifies:
1. Theorem 1: Universal k-bridge pure-module peeling identity across diverse
   modules (K4, P4, C6, P3+C4) and cores (K3, K7, C5) with k in {1, 2, 3, 4}.
2. Theorem 2: Exact cut-bridge density threshold k/t >= (N - t)/(N + 1) on K_t
   modules across a grid of (N, t, k) and k = t core-degree boundary.
3. Theorem 3: Exhaustive coalition stability (all 2^N - 1 coalitions) on:
   - K7 + K5 (N=12, t=5, k*=3) for k=1..5 (same-hub and cross-core)
   - K7 + K6 (N=13, t=6, k*=3) for k=2, 3, 4
   - Internal sub-cut boundary: (K4 -- K3) + K5 (N=12, k=3) where K5 is
     stabilized yet K4 union K5 peels off K3 across the internal 1-bridge.
4. Negative controls:
   - Sub-threshold k=2 on K7 + K5 leaves K7 as strict blocker (+9/7 on unattached).
   - Non-clique module C6 (t=6) with k=3 bridges on non-adjacent vertices
     deviates from the simplified K_t threshold formula.

5-ZERO compliance: zero float, zero random, zero subprocess, zero file I/O, zero network.
Uses explicit RuntimeError checks (never bare assert) so -O executes all checks.
"""

from fractions import Fraction


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def adj_from_edges(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def complete_edges(nodes):
    nodes = list(nodes)
    return [(nodes[i], nodes[j]) for i in range(len(nodes)) for j in range(i + 1, len(nodes))]


def cycle_edges(nodes):
    nodes = list(nodes)
    return [(nodes[i], nodes[(i + 1) % len(nodes)]) for i in range(len(nodes))]


def path_edges(nodes):
    nodes = list(nodes)
    return [(nodes[i], nodes[i + 1]) for i in range(len(nodes) - 1)]


def payoff(adj, n, coalition_set, i):
    """Average-degree-equalized payoff u_i(S) as exact Fraction."""
    s_size = len(coalition_set)
    deg_s = {}
    for v in coalition_set:
        deg_s[v] = len(adj[v] & coalition_set)
    nbr_sum = sum(deg_s[j] for j in (adj[i] & coalition_set))
    return Fraction((n + 1) * (nbr_sum - 1), deg_s[i] + 1) + (n - s_size)


def is_strictly_core_stable(adj, n):
    """Check V in SC(G) by exhaustive scan over all 2^N - 1 non-empty coalitions."""
    v_all = set(range(n))
    u_v = {i: payoff(adj, n, v_all, i) for i in range(n)}
    blockers = []
    for mask in range(1, 1 << n):
        s = {i for i in range(n) if (mask >> i) & 1}
        if all(payoff(adj, n, s, i) > u_v[i] for i in s):
            blockers.append(sorted(s))
    return len(blockers) == 0, blockers


def ceil_div(a, b):
    return (a + b - 1) // b


def verify_theorem_1():
    """Verify Universal k-Bridge Pure-Module Peeling Identity."""
    checks = 0
    cores = [
        ("K3", 3, complete_edges([0, 1, 2])),
        ("C5", 5, cycle_edges([0, 1, 2, 3, 4])),
        ("K7", 7, complete_edges(range(7))),
    ]
    modules = [
        ("K4", 4, lambda off: complete_edges(range(off, off + 4))),
        ("P4", 4, lambda off: path_edges(range(off, off + 4))),
        ("C6", 6, lambda off: cycle_edges(range(off, off + 6))),
        ("P3+C4", 7, lambda off: path_edges(range(off, off + 3)) + cycle_edges(range(off + 3, off + 7)) + [(off + 2, off + 3)]),
    ]
    for cname, nc, cedges in cores:
        for mname, t, medges_fn in modules:
            n = nc + t
            for k in (1, 2, 3, 4):
                for mode in ("same_hub", "cross_core"):
                    edges = list(cedges) + list(medges_fn(nc))
                    if mode == "same_hub":
                        for j in range(k):
                            edges.append((0, nc + (j % t)))
                    else:
                        for j in range(k):
                            edges.append((j % nc, nc + (j % t)))
                    adj = adj_from_edges(n, edges)
                    v_all = set(range(n))
                    m_set = set(range(nc, n))
                    for u in m_set:
                        d_m = len(adj[u] & m_set)
                        d_v = len(adj[u] & v_all)
                        b_ext = d_v - d_m
                        ext_nbrs = (adj[u] & v_all) - m_set
                        s_ext = sum(len(adj[z] & v_all) for z in ext_nbrs)
                        b_nbr = sum(len(adj[v] & v_all) - len(adj[v] & m_set) for v in (adj[u] & m_set))
                        sigma_in = sum(len(adj[v] & m_set) for v in (adj[u] & m_set))

                        lhs = (d_m + 1) * (d_v + 1) * (payoff(adj, n, m_set, u) - payoff(adj, n, v_all, u))
                        rhs = Fraction(
                            (n + 1) * (b_ext * (sigma_in - 1) - (d_m + 1) * (s_ext + b_nbr))
                            + (d_m + 1) * (d_v + 1) * (n - t)
                        )
                        check(lhs == rhs, f"Thm1 mismatch on {cname}+{mname} k={k} {mode} u={u}: {lhs} != {rhs}")
                        checks += 1
    return checks


def verify_theorem_2():
    """Verify Exact Cut-Bridge Density Threshold k/t >= (N-t)/(N+1) on K_t."""
    grid_checks = 0
    for t in range(3, 9):
        for nc in range(3, 12):
            n = nc + t
            k_star = ceil_div(t * (n - t), n + 1)
            for k in range(1, t + 1):
                edges = complete_edges(range(nc)) + complete_edges(range(nc, n))
                for j in range(k):
                    edges.append((0, nc + j))
                adj = adj_from_edges(n, edges)
                v_all = set(range(n))
                m_set = set(range(nc, n))

                if k < t:
                    y = nc + t - 1
                    diff_y = payoff(adj, n, m_set, y) - payoff(adj, n, v_all, y)
                    expected_y = Fraction(n - t) - Fraction((n + 1) * k, t)
                    check(diff_y == expected_y, f"Thm2 diff_y mismatch: {diff_y} != {expected_y}")
                    check((diff_y <= 0) == (k >= k_star), f"Thm2 threshold mismatch at N={n}, t={t}, k={k}")
                    grid_checks += 1

                if k == t:
                    u = nc
                    d_v_z = len(adj[0] & v_all)
                    lhs = (t + 1) * (payoff(adj, n, m_set, u) - payoff(adj, n, v_all, u))
                    rhs = Fraction((t + 1) * (n - t) - (d_v_z + 1) * (n + 1))
                    check(lhs == rhs, f"Thm2 k=t boundary mismatch: {lhs} != {rhs}")
                    grid_checks += 1
    return grid_checks


def verify_theorem_3():
    """Verify exhaustive stability on K7+K5 (N=12), K7+K6 (N=13), and (K4--K3)+K5."""
    instance_checks = 0

    # 1) K7 + K5 (N=12, t=5, k*=3) for k=1..5 same-hub and cross-core
    c_edges = complete_edges(range(7))
    m_edges = complete_edges(range(7, 12))
    c_list = list(range(7))
    for mode in ("same_hub", "cross_core"):
        for k in range(1, 6):
            if mode == "same_hub":
                edges = c_edges + m_edges + [(0, 7 + j) for j in range(k)]
            else:
                edges = c_edges + m_edges + [(j, 7 + j) for j in range(k)]
            adj = adj_from_edges(12, edges)
            stable, blockers = is_strictly_core_stable(adj, 12)
            if k < 3:
                check((not stable) and blockers == [c_list], f"Expected K7 blocker at {mode} k={k}, got {blockers}")
            else:
                check(stable and blockers == [], f"Expected stable at {mode} k={k}, got {blockers}")
            instance_checks += 1

    # 2) K7 + K6 (N=13, t=6, k*=3) for k=2, 3, 4
    c2_edges = complete_edges(range(7))
    m2_edges = complete_edges(range(7, 13))
    for k in (2, 3, 4):
        edges = c2_edges + m2_edges + [(0, 7 + j) for j in range(k)]
        adj = adj_from_edges(13, edges)
        stable, blockers = is_strictly_core_stable(adj, 13)
        if k == 2:
            check((not stable) and blockers == [list(range(7))], f"Expected K7 blocker at N=13 k=2, got {blockers}")
        else:
            check(stable and blockers == [], f"Expected stable at N=13 k={k}, got {blockers}")
        instance_checks += 1

    # 3) Internal sub-cut boundary: (K4 -- K3) + K5 (N=12, k=3 cross-core)
    # K5 is stabilized, yet K4 union K5 peels off K3 across the internal 1-bridge (1,4).
    subcut_edges = (
        complete_edges([0, 1, 2, 3])
        + complete_edges([4, 5, 6])
        + [(1, 4)]
        + complete_edges(range(7, 12))
        + [(0, 7), (2, 8), (3, 9)]
    )
    adj_sc = adj_from_edges(12, subcut_edges)
    stable_sc, blockers_sc = is_strictly_core_stable(adj_sc, 12)
    check((not stable_sc) and blockers_sc == [[0, 1, 2, 3, 7, 8, 9, 10, 11]], f"Unexpected subcut blockers: {blockers_sc}")
    instance_checks += 1

    return instance_checks


def verify_negative_controls():
    """Two explicit negative controls."""
    neg_checks = 0
    # Control 1: On K7 + K5 (N=12, k=2), unattached K7 vertex y=6 has u_y(K7)-u_y(V) = 5 - 13*2/7 = 9/7 > 0
    edges = complete_edges(range(7)) + complete_edges(range(7, 12)) + [(0, 7), (1, 8)]
    adj = adj_from_edges(12, edges)
    v_all = set(range(12))
    c_set = set(range(7))
    check(payoff(adj, 12, c_set, 6) - payoff(adj, 12, v_all, 6) == Fraction(9, 7), "Neg control 1 failed")
    neg_checks += 1

    # Control 2: Non-clique module C6 (t=6) with k=3 bridges on non-adjacent vertices fails K_t threshold
    edges2 = complete_edges(range(6)) + cycle_edges(range(6, 12)) + [(0, 6), (0, 8), (0, 10)]
    adj2 = adj_from_edges(12, edges2)
    v2 = set(range(12))
    m2 = set(range(6, 12))
    diff_7 = payoff(adj2, 12, m2, 7) - payoff(adj2, 12, v2, 7)
    check(diff_7 != Fraction(12 - 6) - Fraction(13 * 3, 6), "Neg control 2 failed")
    neg_checks += 1
    return neg_checks


def main():
    t1 = verify_theorem_1()
    t2 = verify_theorem_2()
    t3 = verify_theorem_3()
    nc = verify_negative_controls()
    print(f"THM1_CHECKS={t1} GRID_CHECKS={t2} INSTANCE_CHECKS={t3} NEG_CONTROLS={nc} STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
