"""Exact rational verifier for path-depth immunity and breadth vs. depth in avg-EQ games.

Usage:
    python3 -I -S -B verify_path_depth_avg_eq.py
    python3 -I -B -O verify_path_depth_avg_eq.py
    python3 -I -S -B verify_path_depth_avg_eq.py --negative 1
    python3 -I -S -B verify_path_depth_avg_eq.py --negative 2
"""

from collections import deque
from fractions import Fraction
import sys


def build_path_depth_graph(m, edges_c, ell_list):
    adj = [set() for _ in range(m)]
    for u, v in edges_c:
        adj[u].add(v)
        adj[v].add(u)
    next_idx = m
    paths = [[] for _ in range(m)]
    for i in range(m):
        prev = i
        for _ in range(ell_list[i]):
            adj.append({prev})
            adj[prev].add(next_idx)
            paths[i].append(next_idx)
            prev = next_idx
            next_idx += 1
    return next_idx, adj, paths


def build_breadth_graph(m, edges_c, p_list):
    adj = [set() for _ in range(m)]
    for u, v in edges_c:
        adj[u].add(v)
        adj[v].add(u)
    next_idx = m
    leaves = [[] for _ in range(m)]
    for i in range(m):
        for _ in range(p_list[i]):
            adj.append({i})
            adj[i].add(next_idx)
            leaves[i].append(next_idx)
            next_idx += 1
    return next_idx, adj, leaves


def coalition_payoff(n_total, adj, subset, coef_n=None):
    if coef_n is None:
        coef_n = n_total + 1
    s = len(subset)
    sset = set(subset)
    d_s = {}
    for i in subset:
        cnt = 0
        for j in adj[i]:
            if j in sset:
                cnt += 1
        d_s[i] = cnt
    v_s = {i: coef_n * d_s[i] - (s - 1) for i in subset}
    u_s = {}
    for i in subset:
        nbr_sum = 0
        for j in adj[i]:
            if j in sset:
                nbr_sum += v_s[j]
        u_s[i] = Fraction(v_s[i] + nbr_sum, d_s[i] + 1)
    return u_s


def check_sc_grand(n_total, adj):
    deg_v = [len(adj[i]) for i in range(n_total)]
    v_v = [(n_total + 1) * deg_v[i] - (n_total - 1) for i in range(n_total)]
    u_v = [
        Fraction(v_v[i] + sum(v_v[j] for j in adj[i]), deg_v[i] + 1)
        for i in range(n_total)
    ]
    strict_b = 0
    weak_b = 0
    sizes = set()
    full_mask = (1 << n_total) - 1
    for mask in range(1, full_mask):
        verts = [i for i in range(n_total) if ((mask >> i) & 1) == 1]
        s = len(verts)
        seen = 1 << verts[0]
        q = deque([verts[0]])
        cnt = 1
        while q:
            u = q.popleft()
            for w in adj[u]:
                if (((mask >> w) & 1) == 1) and (((seen >> w) & 1) == 0):
                    seen |= 1 << w
                    q.append(w)
                    cnt += 1
        if cnt != s:
            continue
        d_s = {}
        for i in verts:
            deg_i = 0
            for j in adj[i]:
                if ((mask >> j) & 1) == 1:
                    deg_i += 1
            d_s[i] = deg_i
        v_s = {i: (n_total + 1) * d_s[i] - (s - 1) for i in verts}
        all_ge = True
        any_gt = False
        all_gt = True
        for i in verts:
            nbr_sum = 0
            for j in adj[i]:
                if ((mask >> j) & 1) == 1:
                    nbr_sum += v_s[j]
            ui_s = Fraction(v_s[i] + nbr_sum, d_s[i] + 1)
            if ui_s < u_v[i]:
                all_ge = False
                all_gt = False
                break
            if ui_s == u_v[i]:
                all_gt = False
            else:
                any_gt = True
        if all_ge and any_gt:
            weak_b += 1
            sizes.add(s)
            if all_gt:
                strict_b += 1
    return weak_b, strict_b, sorted(sizes)


def join_edges(k, edges_h, r, edges_b):
    edges = list(edges_h)
    for u, v in edges_b:
        edges.append((k + u, k + v))
    for a in range(k):
        for b in range(r):
            edges.append((a, k + b))
    return edges


def run_all(neg_mode):
    p3 = [(0, 1), (1, 2)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    p4 = [(0, 1), (1, 2), (2, 3)]
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    c8 = [(i, (i + 1) % 8) for i in range(8)]
    edges_p3c4 = join_edges(3, p3, 4, c4)

    # 1. Theorem 1 — Exact path-depth identity checks (69 checks across P_4, K_4, P_3+C_4, C_8)
    thm1_checks = 0
    cores = [(4, p4), (4, k4), (7, edges_p3c4), (8, c8)]
    profiles_4 = [[1, 1, 1, 1], [3, 1, 5, 2], [2, 6, 1, 4]]
    profiles_7 = [[1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 4, 1, 10, 1], [2, 5, 1, 3, 6, 2, 1]]
    profiles_8 = [[1, 1, 1, 1, 1, 1, 1, 1], [3, 1, 1, 1, 7, 1, 1, 1], [2, 4, 1, 3, 5, 1, 2, 1]]

    for m, edges_c in cores:
        profiles = profiles_4 if m == 4 else (profiles_7 if m == 7 else profiles_8)
        adj_c = [set() for _ in range(m)]
        for u, v in edges_c:
            adj_c[u].add(v)
            adj_c[v].add(u)
        deg_c = [len(adj_c[i]) for i in range(m)]

        for ell_list in profiles:
            n_tot, adj, paths = build_path_depth_graph(m, edges_c, ell_list)
            coef_n = n_tot if neg_mode == 1 else n_tot + 1
            u_v = coalition_payoff(n_tot, adj, list(range(n_tot)), coef_n=coef_n)
            for w in range(m):
                dc = deg_c[w]
                ell_w = ell_list[w]
                nc_closed = adj_c[w] | {w}
                delta_d0 = sum(len(adj_c[z] - nc_closed) + 1 for z in adj_c[w])
                l_tot_other = sum(ell_list[z] - 1 for z in range(m) if z != w)
                h_w = [w] + list(adj_c[w]) + paths[w]
                u_h = coalition_payoff(n_tot, adj, h_w, coef_n=coef_n)
                lhs = (dc + 2) * (u_v[w] - u_h[w])
                rhs = (
                    delta_d0 * ell_w
                    + (delta_d0 - dc - 2) * l_tot_other
                    + 2 * m * delta_d0
                    - (dc + 2) * (2 * m - dc - 2)
                )
                if lhs != rhs:
                    return 1
                thm1_checks += 1

    # 2. Theorem 2 — Strong core (P_3+C_4 rim v_0), weak core (K_4 and P_3+C_4 center a_1), and SC(G)
    dich_checks = 0
    for ell_v0 in [1, 5, 25]:
        for ell_v2 in [1, 10, 50]:
            n_t, adj_t, paths_t = build_path_depth_graph(7, edges_p3c4, [1, 1, 1, ell_v0, 1, ell_v2, 1])
            uv = coalition_payoff(n_t, adj_t, list(range(n_t)))
            hv0 = [3] + [u for u in adj_t[3] if u < 7] + paths_t[3]
            uh = coalition_payoff(n_t, adj_t, hv0)
            if uv[3] <= uh[3]:
                return 1
            dich_checks += 1

    # K_4 baseline (ell=[1,1,1,1]) and flip (ell=[1,8,1,1])
    n_k0, adj_k0, paths_k0 = build_path_depth_graph(4, k4, [1, 1, 1, 1])
    uv_k0 = coalition_payoff(n_k0, adj_k0, list(range(n_k0)))
    h_k0 = [0] + [u for u in adj_k0[0] if u < 4] + paths_k0[0]
    uh_k0 = coalition_payoff(n_k0, adj_k0, h_k0)
    if 5 * (uv_k0[0] - uh_k0[0]) != 12:
        return 1
    dich_checks += 1

    n_k7, adj_k7, paths_k7 = build_path_depth_graph(4, k4, [1, 8, 1, 1])
    uv_k7 = coalition_payoff(n_k7, adj_k7, list(range(n_k7)))
    h_k7 = [0] + [u for u in adj_k7[0] if u < 4] + paths_k7[0]
    uh_k7 = coalition_payoff(n_k7, adj_k7, h_k7)
    if 5 * (uv_k7[0] - uh_k7[0]) != -2 or not all(uh_k7[z] > uv_k7[z] for z in h_k7):
        return 1
    dich_checks += 1

    # P_3+C_4 center vertex a_1 (index 1, d_C=6, Delta_D^(0)=6 < 8, threshold L* = 21)
    for ell_v2, expected_gap in [(22, 0), (23, -2)]:
        n_c, adj_c_g, paths_c = build_path_depth_graph(7, edges_p3c4, [1, 1, 1, 1, 1, ell_v2, 1])
        uv_c = coalition_payoff(n_c, adj_c_g, list(range(n_c)))
        ha1 = [1] + [u for u in adj_c_g[1] if u < 7] + paths_c[1]
        uh_c = coalition_payoff(n_c, adj_c_g, ha1)
        if 8 * (uv_c[1] - uh_c[1]) != expected_gap:
            return 1
        dich_checks += 1

    # 3. Exhaustive SC(G) checks on K_4 path-depth family (N=8, 11, 15)
    sc_out = []
    for prof in [[1, 1, 1, 1], [1, 4, 1, 1], [1, 8, 1, 1]]:
        n_t, adj_t, _ = build_path_depth_graph(4, k4, prof)
        wb, sb, sz = check_sc_grand(n_t, adj_t)
        sc_out.append((prof, wb, sb, sz))
        dich_checks += 1
    expected_sc = [
        ([1, 1, 1, 1], 1, 1, [4]),
        ([1, 4, 1, 1], 7, 7, [2, 3, 6, 7, 8]),
        ([1, 8, 1, 1], 31, 27, [2, 3, 4, 5, 6, 7, 8]),
    ]
    if sc_out != expected_sc:
        return 1

    # 4. Breadth (parallel P_1 leaves) exact comparison checks + breadth identity
    breadth_checks = 0
    # P_3+C_4 at p_{v_2} = 10 (index 5), others 1 -> N=23, 7*(u_{v_0}(V) - u_{v_0}(H_{v_0})) = +128
    n_b1, adj_b1, leaves_b1 = build_breadth_graph(7, edges_p3c4, [1, 1, 1, 1, 1, 10, 1])
    uv_b1 = coalition_payoff(n_b1, adj_b1, list(range(n_b1)))
    hb1 = [3] + [u for u in adj_b1[3] if u < 7] + leaves_b1[3]
    uh_b1 = coalition_payoff(n_b1, adj_b1, hb1)
    gap_b1 = 7 * (uv_b1[3] - uh_b1[3])
    if neg_mode == 2:
        if gap_b1 >= 0:
            return 1
    elif gap_b1 != 128 or n_b1 != 23:
        return 1
    breadth_checks += 1

    # P_3+C_4 breadth monotonicity at p_{v_2} = 1 (+101) and p_{v_2} = 50 (+248)
    for pv2, exp_g in [(1, 101), (50, 248)]:
        n_bm, adj_bm, leaves_bm = build_breadth_graph(7, edges_p3c4, [1, 1, 1, 1, 1, pv2, 1])
        uv_bm = coalition_payoff(n_bm, adj_bm, list(range(n_bm)))
        hbm = [3] + [u for u in adj_bm[3] if u < 7] + leaves_bm[3]
        uh_bm = coalition_payoff(n_bm, adj_bm, hbm)
        if 7 * (uv_bm[3] - uh_bm[3]) != exp_g:
            return 1
        breadth_checks += 1

    # K_4 breadth p=[1,4,1,1] -> N=11, 5*(u_0(V) - u_0(H_0)) = +42 (NOT +6)
    n_bk, adj_bk, leaves_bk = build_breadth_graph(4, k4, [1, 4, 1, 1])
    uv_bk = coalition_payoff(n_bk, adj_bk, list(range(n_bk)))
    hbk = [0] + [u for u in adj_bk[0] if u < 4] + leaves_bk[0]
    uh_bk = coalition_payoff(n_bk, adj_bk, hbk)
    if 5 * (uv_bk[0] - uh_bk[0]) != 42 or n_bk != 11:
        return 1
    breadth_checks += 1

    # General breadth identity check across all vertices of P_4, K_4, P_3+C_4
    for m, edges_c in [(4, p4), (4, k4), (7, edges_p3c4)]:
        adj_c = [set() for _ in range(m)]
        for u, v in edges_c:
            adj_c[u].add(v)
            adj_c[v].add(u)
        deg_c = [len(adj_c[i]) for i in range(m)]
        p_list = [1 + (i % 3) for i in range(m)]
        n_bg, adj_bg, leaves_bg = build_breadth_graph(m, edges_c, p_list)
        uv_bg = coalition_payoff(n_bg, adj_bg, list(range(n_bg)))
        for w in range(m):
            dc = deg_c[w]
            nc_closed = adj_c[w] | {w}
            delta_d0 = sum(len(adj_c[z] - nc_closed) + 1 for z in adj_c[w])
            nbr_bonus = sum(p_list[z] - 1 for z in adj_c[w])
            k_h = dc + 1 + p_list[w]
            h_bg = [w] + list(adj_c[w]) + leaves_bg[w]
            uh_bg = coalition_payoff(n_bg, adj_bg, h_bg)
            mult = dc + 1 + p_list[w]
            lhs = mult * (uv_bg[w] - uh_bg[w])
            rhs = (n_bg + 1) * (delta_d0 + nbr_bonus) - mult * (n_bg - k_h)
            if lhs != rhs:
                return 1
            breadth_checks += 1

    print("THEOREM1_CHECKS=" + str(thm1_checks))
    print("THEOREM2_AND_SC_CHECKS=" + str(dich_checks))
    print("BREADTH_CHECKS=" + str(breadth_checks))
    print("TOTAL_CHECKS=" + str(thm1_checks + dich_checks + breadth_checks))
    print("STATUS=PASS_ALL")
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg_mode = int(sys.argv[2])
        except ValueError:
            sys.exit(2)
        if neg_mode < 1 or neg_mode > 2:
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.exit(2)
    rc = run_all(neg_mode)
    if rc != 0:
        print("NEGATIVE_CONTROL_REJECTED=" + str(neg_mode))
    sys.exit(rc)


if __name__ == "__main__":
    main()
