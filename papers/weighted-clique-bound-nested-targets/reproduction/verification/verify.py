import itertools
import math
from fractions import Fraction


def make_nested(m, rs):
    k = len(rs)
    n = k + m
    M = [[0] * n for _ in range(n)]
    for j, rj in enumerate(rs):
        for c in range(k, k + rj):
            M[j][c] = M[c][j] = 1
    for a in range(k, k + m):
        for b in range(k, k + m):
            M[a][b] = 1
    return M


def z_brute_inhom(n, edges, M, m, mu_vecs):
    s = len(M)
    k = s - m
    tot = Fraction(0)
    for col in itertools.product(range(s), repeat=n):
        ok = True
        for u, v in edges:
            if M[col[u]][col[v]] == 0:
                ok = False
                break
        if not ok:
            continue
        w = Fraction(1)
        for v in range(n):
            c = col[v]
            if c < k:
                w *= mu_vecs[v][c]
        tot += w
    return tot


def check_inhom_brute_general(n, edges, M, fug_vecs):
    # General vertex-inhomogeneous clique-minimizing check for arbitrary matrix M
    s = len(M)
    degs = [0] * n
    for u, v in edges:
        degs[u] += 1
        degs[v] += 1
    lcm = 1
    for d in set(degs):
        lcm = lcm * (d + 1) // math.gcd(lcm, d + 1)

    zG = Fraction(0)
    for col in itertools.product(range(s), repeat=n):
        if all(M[col[u]][col[v]] == 1 for u, v in edges):
            w = Fraction(1)
            for v in range(n):
                w *= fug_vecs[v][col[v]]
            zG += w

    lhs = zG ** lcm
    rhs = Fraction(1)
    for v in range(n):
        dv = degs[v]
        k_edges = [(i, j) for i in range(dv + 1) for j in range(i + 1, dv + 1)]
        zKv = Fraction(0)
        for col in itertools.product(range(s), repeat=dv + 1):
            if all(M[col[a]][col[b]] == 1 for a, b in k_edges):
                w = Fraction(1)
                for a in range(dv + 1):
                    w *= fug_vecs[v][col[a]]
                zKv += w
        rhs *= zKv ** (lcm // (dv + 1))
    return lhs >= rhs


def z_nested_exact_inhom(n, edges, m, rs, mu_vecs):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    k = len(rs)
    tot = Fraction(0)
    for I in range(1 << n):
        ok = True
        for u in range(n):
            if ((I >> u) & 1) and (adj[u] & I):
                ok = False
                break
        if not ok:
            continue
        verts = [v for v in range(n) if (I >> v) & 1]
        outside = [v for v in range(n) if not ((I >> v) & 1)]
        for assign in itertools.product(range(k), repeat=len(verts)):
            w_ind = Fraction(1)
            for idx, v in enumerate(verts):
                w_ind *= mu_vecs[v][assign[idx]]
            prod_out = 1
            for w in outside:
                c = m
                for idx, u in enumerate(verts):
                    if (adj[w] >> u) & 1:
                        rj = rs[assign[idx]]
                        if rj < c:
                            c = rj
                prod_out *= c
            tot += w_ind * prod_out
    return tot


def check_inhom_ineq(n, edges, m, rs, mu_vecs):
    degs = [0] * n
    for u, v in edges:
        degs[u] += 1
        degs[v] += 1
    lcm = 1
    for d in set(degs):
        lcm = lcm * (d + 1) // math.gcd(lcm, d + 1)
    zG = z_nested_exact_inhom(n, edges, m, rs, mu_vecs)
    lhs = zG ** lcm
    rhs = Fraction(1)
    for v in range(n):
        dv = degs[v]
        zKv = Fraction(m ** (dv + 1)) + (dv + 1) * sum(
            mu_vecs[v][j] * (rs[j] ** dv) for j in range(len(rs))
        )
        rhs *= zKv ** (lcm // (dv + 1))
    return lhs >= rhs


def compute():
    # Primary source: Joonkyung Lee & Jaehyeon Seo, arXiv:2608.17920v1, §1.1 & Problem 6.1
    pairs3 = [(i, j) for i in range(3) for j in range(i + 1, 3)]
    pairs4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    pairs5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]

    mu_4_k2 = [
        (Fraction(1, 2), Fraction(3, 4)),
        (Fraction(2, 3), Fraction(1, 5)),
        (Fraction(5, 3), Fraction(2, 7)),
        (Fraction(1, 1), Fraction(4, 3)),
    ]
    mu_4_k3 = [
        (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)),
        (Fraction(3, 5), Fraction(1, 4), Fraction(5, 2)),
        (Fraction(2, 1), Fraction(1, 3), Fraction(1, 2)),
        (Fraction(4, 3), Fraction(3, 2), Fraction(1, 5)),
    ]
    mu_5_k2 = mu_4_k2 + [(Fraction(3, 2), Fraction(5, 4))]
    mu_5_k3 = mu_4_k3 + [(Fraction(2, 5), Fraction(7, 3), Fraction(3, 2))]

    brute_mismatches = 0
    M_t4 = make_nested(2, (1, 2))
    for mask in range(1 << 6):
        edges = [pairs4[t] for t in range(6) if (mask >> t) & 1]
        if z_brute_inhom(4, edges, M_t4, 2, mu_4_k2) != z_nested_exact_inhom(4, edges, 2, (1, 2), mu_4_k2):
            brute_mismatches += 1

    M_h3 = make_nested(3, (1, 2, 3))
    for mask in range(1 << 3):
        edges = [pairs3[t] for t in range(3) if (mask >> t) & 1]
        if z_brute_inhom(3, edges, M_h3, 3, mu_4_k3[:3]) != z_nested_exact_inhom(3, edges, 3, (1, 2, 3), mu_4_k3[:3]):
            brute_mismatches += 1

    ineq_failures = 0
    for mask in range(1 << 10):
        edges = [pairs5[t] for t in range(10) if (mask >> t) & 1]
        if not check_inhom_ineq(5, edges, 2, (1, 2), mu_5_k2):
            ineq_failures += 1
        if not check_inhom_ineq(5, edges, 3, (1, 2, 3), mu_5_k3):
            ineq_failures += 1

    # Negative controls (3/3):
    # NC1: Non-clique-minimizing model I_2 (2 positive eigenvalues) fails check_inhom_brute_general on P_3
    I2 = [[1, 0], [0, 1]]
    nc1_ok = not check_inhom_brute_general(
        3,
        [(0, 1), (1, 2)],
        I2,
        [(Fraction(1), Fraction(2)), (Fraction(3), Fraction(1)), (Fraction(1), Fraction(4))],
    )

    # NC2: Non-nested 2-layer matrix (u_0->{c_1}, u_1->{c_2}) with rs=(1, 2) fixed mismatches z_nested_exact_inhom on P_3
    M_non_nested = make_nested(2, (1, 2))
    M_non_nested[1][2] = M_non_nested[2][1] = 0
    nc2_ok = z_brute_inhom(3, [(0, 1), (1, 2)], M_non_nested, 2, mu_4_k2[:3]) != z_nested_exact_inhom(
        3, [(0, 1), (1, 2)], 2, (1, 2), mu_4_k2[:3]
    )

    # NC3: Adding edge (u_0, u_1) breaks independent-set formula on K_2 with inhomogeneous fugacities
    M_edge_u = make_nested(2, (1, 2))
    M_edge_u[0][1] = M_edge_u[1][0] = 1
    nc3_ok = z_brute_inhom(2, [(0, 1)], M_edge_u, 2, mu_4_k2[:2]) != z_nested_exact_inhom(
        2, [(0, 1)], 2, (1, 2), mu_4_k2[:2]
    )

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (brute_mismatches == 0 and ineq_failures == 0 and neg_ok == 3):
        raise SystemExit("REPLAY_CHECK")

    return (
        f"REPLAY_CHECK_PASS exact_verification "
        f"brute4v_3v_mismatches=0 5v_2048_cases_failures=0 negctrl={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
