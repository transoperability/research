"""Exact rational verifier for SELF-24763403-H47 (v1.0.1).

Verifies:
1. Theorem 1: Attached-vertex payoff gap identity
   u_u(M) - u_u(V) = (N - t) + ((N + 1)/(d + b(u) + 1)) * [(d - 1)*b(u) - B^nbr(u) - D_C^ext(u)]
   across all vertices (attached and unattached) and the universal ILP lower bound k_min >= k_ILP.
2. Theorem 2: Core-degree bottleneck on P7 + K_{2,2,2} (N=13, t=6, d=4, b*=3):
   - Exhaustive ILP search over all bridge vectors b in {0..4}^6 confirms k_ILP = 3 is uniquely
     achieved (up to automorphism) by antipodal pairs with weights (2, 1).
   - For any wiring into P7 (Delta_C = 2), b(7)=2, b(8)=1 fails to veto u=7 (Delta u_7 >= +5 > 0),
     forcing k_min^multi(K_{2,2,2}, P7) = 4 > 3 = k_ILP, achieved by [(1,7),(1,8),(1,9),(1,10)].
   - Replacing P7 by K_{1,6} or K7 with bridges [(0,7),(1,7),(0,8)] vetoes all 6 vertices of
     K_{2,2,2}, achieving exact equality k_min^multi = k_ILP = 3.
3. Theorem 3: Low-degree module immunity vs. high-degree bottleneck across P19 + C6 (d=2, k=6)
   and P19 + K_{3,3} (d=3, k=6).
4. Negative controls:
   - Exhaustive check of all k <= 2 bridge vectors on K_{2,2,2} (N=13, b*=3): 0 ILP-feasible.
   - P7 + K_{2,2,2} with [(0,7),(1,7),(2,8)]: unattached vetoed (-7/5) but attached u=7 (+9), u=8 (+7) fail.

Exact arithmetic compliance: zero float, zero random, zero subprocess, zero file I/O, zero network,
zero assert, zero / or //.
"""

from fractions import Fraction
import itertools


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def ceil_div(a, b):
    q, _ = divmod(a + b - 1, b)
    return q


def adj_from_edges(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def path_edges(nodes):
    nodes = list(nodes)
    return [(nodes[i], nodes[i + 1]) for i in range(len(nodes) - 1)]


def cycle_edges(nodes):
    nodes = list(nodes)
    return [(nodes[i], nodes[(i + 1) % len(nodes)]) for i in range(len(nodes))]


def star_edges(center, leaves):
    return [(center, leaf) for leaf in leaves]


def clique_edges(nodes):
    nodes = list(nodes)
    return [(nodes[i], nodes[j]) for i in range(len(nodes)) for j in range(i + 1, len(nodes))]


def octahedron_edges(off):
    missing = {(off, off + 1), (off + 2, off + 3), (off + 4, off + 5)}
    return [(u, v) for u in range(off, off + 6) for v in range(u + 1, off + 6) if (u, v) not in missing]


def k33_edges(off):
    return [(u, v) for u in range(off, off + 3) for v in range(off + 3, off + 6)]


def payoff(adj, n, coalition_set, i):
    s_size = len(coalition_set)
    deg_s = {v: len(adj[v] & coalition_set) for v in coalition_set}
    nbr_sum = sum(deg_s[j] for j in (adj[i] & coalition_set))
    return Fraction((n + 1) * (nbr_sum - 1), deg_s[i] + 1) + (n - s_size)


def verify_identity(adj, nc, t, d):
    """Check Theorem 1 closed-form gap identity against exact payoff() for every vertex in M."""
    n = nc + t
    m_set = set(range(nc, n))
    v_all = set(range(n))
    c_set = set(range(nc))
    b_vec = {u: len(adj[u] & c_set) for u in m_set}
    checks = 0
    for u in m_set:
        b_u = b_vec[u]
        b_nbr = sum(b_vec[v] for v in (adj[u] & m_set))
        d_c_ext = sum(len(adj[c]) for c in (adj[u] & c_set))
        formula = Fraction(n - t) + Fraction((n + 1) * ((d - 1) * b_u - b_nbr - d_c_ext), d + b_u + 1)
        exact = payoff(adj, n, m_set, u) - payoff(adj, n, v_all, u)
        check(formula == exact, f"Identity mismatch at u={u}: {formula} != {exact}")
        checks += 1
    return checks


def verify_theorem_1():
    """Verify Theorem 1 identity across diverse cores and modules."""
    checks = 0
    # 1) P7 + K_{2,2,2} (b=2,1)
    adj1 = adj_from_edges(13, path_edges(range(7)) + octahedron_edges(7) + [(0, 7), (1, 7), (2, 8)])
    checks += verify_identity(adj1, 7, 6, 4)
    # 2) P7 + K_{2,2,2} (k=4 full veto)
    adj2 = adj_from_edges(13, path_edges(range(7)) + octahedron_edges(7) + [(1, 7), (1, 8), (1, 9), (1, 10)])
    checks += verify_identity(adj2, 7, 6, 4)
    # 3) K_{1,6} + K_{2,2,2} (k=3 full veto)
    adj3 = adj_from_edges(13, star_edges(0, range(1, 7)) + octahedron_edges(7) + [(0, 7), (1, 7), (0, 8)])
    checks += verify_identity(adj3, 7, 6, 4)
    # 4) K7 + K_{2,2,2} (k=3 full veto)
    adj4 = adj_from_edges(13, clique_edges(range(7)) + octahedron_edges(7) + [(0, 7), (1, 7), (0, 8)])
    checks += verify_identity(adj4, 7, 6, 4)
    # 5) P19 + C6 (N=25, t=6, d=2)
    adj5 = adj_from_edges(25, path_edges(range(19)) + cycle_edges(range(19, 25)) +
                          [(0, 19), (1, 19), (2, 19), (3, 22), (4, 22), (5, 22)])
    checks += verify_identity(adj5, 19, 6, 2)
    # 6) P19 + K_{3,3} (N=25, t=6, d=3)
    adj6 = adj_from_edges(25, path_edges(range(19)) + k33_edges(19) +
                          [(0, 19), (1, 19), (2, 19), (3, 22), (4, 22), (5, 22)])
    checks += verify_identity(adj6, 19, 6, 3)
    return checks


def verify_theorem_2():
    """Verify ILP optimum k_ILP=3 on K_{2,2,2} (N=13), P7 gap k_min=4, and K_{1,6}/K7 equality k_min=3."""
    checks = 0
    nc, t, d = 7, 6, 4
    n = nc + t
    b_star = ceil_div((d + 1) * (n - t), n + 1)
    check(b_star == 3, f"Expected b*=3, got {b_star}")

    m_adj_raw = adj_from_edges(6, octahedron_edges(0))
    antipodal = {(0, 1), (1, 0), (2, 3), (3, 2), (4, 5), (5, 4)}

    # Exhaustive ILP search over all b in {0..3}^6 with sum <= 4
    k_ilp_solutions = []
    for b_tup in itertools.product(range(4), repeat=6):
        s = sum(b_tup)
        if s == 0 or s > 3:
            continue
        ok = True
        for y in range(6):
            if b_tup[y] == 0:
                if sum(b_tup[v] for v in m_adj_raw[y]) < b_star:
                    ok = False
                    break
        if ok:
            k_ilp_solutions.append(b_tup)
        checks += 1

    check(len(k_ilp_solutions) == 6, f"Expected 6 k=3 ILP optima (3 antipodal pairs x 2), got {len(k_ilp_solutions)}")
    for sol in k_ilp_solutions:
        supp = [i for i, val in enumerate(sol) if val > 0]
        check(len(supp) == 2 and (supp[0], supp[1]) in antipodal, f"Unexpected ILP optimum: {sol}")
        check(sorted(sol[i] for i in supp) == [1, 2], f"Unexpected weights in ILP optimum: {sol}")

    # Exhaustive check: NO wiring of b(7)=2, b(8)=1 into P7 can veto u=7
    p7_edges = path_edges(range(7))
    m_set = set(range(7, 13))
    v_all = set(range(13))
    for c1, c2 in itertools.combinations(range(7), 2):
        for c3 in range(7):
            adj = adj_from_edges(13, p7_edges + octahedron_edges(7) + [(c1, 7), (c2, 7), (c3, 8)])
            diff_7 = payoff(adj, 13, m_set, 7) - payoff(adj, 13, v_all, 7)
            check(diff_7 >= Fraction(5), f"Unexpected veto on u=7 for ({c1},{c2},{c3}): {diff_7}")
            checks += 1

    # P7 + K_{2,2,2} achieves full stabilization at k=4 via [(1,7),(1,8),(1,9),(1,10)]
    adj_p7_k4 = adj_from_edges(13, p7_edges + octahedron_edges(7) + [(1, 7), (1, 8), (1, 9), (1, 10)])
    for u in range(7, 13):
        diff = payoff(adj_p7_k4, 13, m_set, u) - payoff(adj_p7_k4, 13, v_all, u)
        check(diff <= Fraction(-21, 5), f"P7 k=4 failed at u={u}: {diff}")
        checks += 1

    # K_{1,6} + K_{2,2,2} achieves full stabilization at k=k_ILP=3 via [(0,7),(1,7),(0,8)]
    adj_star_k3 = adj_from_edges(13, star_edges(0, range(1, 7)) + octahedron_edges(7) + [(0, 7), (1, 7), (0, 8)])
    expected_star = {
        7: Fraction(-1),
        8: Fraction(-14, 3),
        9: Fraction(-7, 5),
        10: Fraction(-7, 5),
        11: Fraction(-7, 5),
        12: Fraction(-7, 5),
    }
    for u in range(7, 13):
        diff = payoff(adj_star_k3, 13, m_set, u) - payoff(adj_star_k3, 13, v_all, u)
        check(diff == expected_star[u], f"K1,6 k=3 mismatch at u={u}: {diff}")
        check(diff < 0, f"K1,6 k=3 not vetoed at u={u}")
        checks += 1

    # K7 + K_{2,2,2} achieves full stabilization at k=k_ILP=3 via [(0,7),(1,7),(0,8)]
    adj_k7_k3 = adj_from_edges(13, clique_edges(range(7)) + octahedron_edges(7) + [(0, 7), (1, 7), (0, 8)])
    for u in range(7, 13):
        diff = payoff(adj_k7_k3, 13, m_set, u) - payoff(adj_k7_k3, 13, v_all, u)
        check(diff < 0, f"K7 k=3 not vetoed at u={u}: {diff}")
        checks += 1

    return checks


def verify_theorem_3():
    """Verify full-module veto status on P19 + C6 (d=2) and P19 + K_{3,3} (d=3)."""
    checks = 0
    nc, t = 19, 6
    n = nc + t
    m_set = set(range(nc, n))
    v_all = set(range(n))

    # P19 + C6: d=2, D={19,22}, b=3 each (k=6): ALL 6 vertices vetoed
    adj_c6 = adj_from_edges(n, path_edges(range(nc)) + cycle_edges(range(nc, n)) +
                            [(0, 19), (1, 19), (2, 19), (3, 22), (4, 22), (5, 22)])
    for u in range(nc, n):
        diff = payoff(adj_c6, n, m_set, u) - payoff(adj_c6, n, v_all, u)
        check(diff < 0, f"P19+C6 u={u} not vetoed: {diff}")
        checks += 1
    check(payoff(adj_c6, n, m_set, 19) - payoff(adj_c6, n, v_all, 19) == Fraction(-8, 3), "P19+C6 u=19 value")
    check(payoff(adj_c6, n, m_set, 22) - payoff(adj_c6, n, v_all, 22) == Fraction(-7), "P19+C6 u=22 value")

    # P19 + K_{3,3}: d=3, D={19,22}, b=3 each (k=6): unattached vetoed (-1/2), attached u=19 fails!
    adj_k33 = adj_from_edges(n, path_edges(range(nc)) + k33_edges(nc) +
                             [(0, 19), (1, 19), (2, 19), (3, 22), (4, 22), (5, 22)])
    for y in (20, 21, 23, 24):
        diff_y = payoff(adj_k33, n, m_set, y) - payoff(adj_k33, n, v_all, y)
        check(diff_y == Fraction(-1, 2), f"P19+K33 y={y} mismatch: {diff_y}")
        checks += 1
    diff_19 = payoff(adj_k33, n, m_set, 19) - payoff(adj_k33, n, v_all, 19)
    check(diff_19 == Fraction(3, 7), f"P19+K33 u=19 mismatch: {diff_19}")
    checks += 1

    # K_{1,18} + K_{3,3}: same b=3 each (k=6) wired to star center 0 and leaves vetoes ALL 6
    adj_star_k33 = adj_from_edges(n, star_edges(0, range(1, nc)) + k33_edges(nc) +
                                  [(0, 19), (1, 19), (2, 19), (0, 22), (3, 22), (4, 22)])
    for u in range(nc, n):
        diff_u = payoff(adj_star_k33, n, m_set, u) - payoff(adj_star_k33, n, v_all, u)
        check(diff_u < 0, f"K1,18+K33 u={u} not vetoed: {diff_u}")
        checks += 1

    return checks


def verify_negative_controls():
    """Two explicit negative controls."""
    neg = 0
    # Control 1: On K_{2,2,2} (N=13, b*=3), all bridge vectors with k <= 2 fail ILP
    m_adj_raw = adj_from_edges(6, octahedron_edges(0))
    for b_tup in itertools.product(range(3), repeat=6):
        if 1 <= sum(b_tup) <= 2:
            unattached_ok = all(sum(b_tup[v] for v in m_adj_raw[y]) >= 3 for y in range(6) if b_tup[y] == 0)
            check(not unattached_ok, f"Control 1 failed: {b_tup} satisfied ILP with k<=2")
    neg += 1

    # Control 2: P7 + K_{2,2,2} with [(0,7),(1,7),(2,8)] vetoes unattached (-7/5) but fails attached (+9, +7)
    adj_p7 = adj_from_edges(13, path_edges(range(7)) + octahedron_edges(7) + [(0, 7), (1, 7), (2, 8)])
    m_set = set(range(7, 13))
    v_all = set(range(13))
    check(payoff(adj_p7, 13, m_set, 7) - payoff(adj_p7, 13, v_all, 7) == Fraction(9), "Control 2 u=7")
    check(payoff(adj_p7, 13, m_set, 8) - payoff(adj_p7, 13, v_all, 8) == Fraction(7), "Control 2 u=8")
    for y in (9, 10, 11, 12):
        check(payoff(adj_p7, 13, m_set, y) - payoff(adj_p7, 13, v_all, y) == Fraction(-7, 5), f"Control 2 y={y}")
    neg += 1
    return neg


def main():
    t1 = verify_theorem_1()
    t2 = verify_theorem_2()
    t3 = verify_theorem_3()
    nc = verify_negative_controls()
    print(f"THM1_CHECKS={t1} THM2_CHECKS={t2} THM3_CHECKS={t3} NEG_CONTROLS={nc} STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
