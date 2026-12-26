from collections import deque
from fractions import Fraction


def build_multihub_graph(m, edges_c, p_list):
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


def coalition_payoff(n_total, adj, subset):
    s = len(subset)
    sset = set(subset)
    d_s = {}
    for i in subset:
        cnt = 0
        for j in adj[i]:
            if j in sset:
                cnt += 1
        d_s[i] = cnt
    v_s = {i: (n_total + 1) * d_s[i] - (s - 1) for i in subset}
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


def verify_theorem1_multihub():
    checks = 0
    # Test universal Neighbor-Cancellation & Non-Neighbor Collapse Law across varied core graphs & leaf profiles
    p3 = [(0, 1), (1, 2)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    c4_e = c4 + [(0, 2)]
    p4 = [(0, 1), (1, 2), (2, 3)]
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]

    cores = [
        (7, join_edges(3, p3, 4, c4)),
        (7, join_edges(3, p3, 4, c4_e)),
        (8, join_edges(4, p4, 4, c4)),
        (8, join_edges(4, k4, 4, c4)),
        # Sparse cycle + path (non-join)
        (8, [(i, (i + 1) % 8) for i in range(8)]),
    ]

    leaf_profiles_7 = [
        [1, 1, 1, 1, 1, 1, 1],
        [5, 1, 1, 8, 1, 3, 1],
        [1, 4, 2, 10, 2, 15, 1],
    ]
    leaf_profiles_8 = [
        [1, 1, 1, 1, 1, 1, 1, 1],
        [6, 1, 3, 1, 9, 1, 12, 1],
        [2, 5, 1, 7, 1, 8, 1, 11],
    ]

    for m, edges_c in cores:
        profiles = leaf_profiles_7 if m == 7 else leaf_profiles_8
        adj_c = [set() for _ in range(m)]
        for u, v in edges_c:
            adj_c[u].add(v)
            adj_c[v].add(u)
        deg_c = [len(adj_c[i]) for i in range(m)]

        for p_list in profiles:
            n_tot, adj, leaves = build_multihub_graph(m, edges_c, p_list)
            u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
            for w in range(m):
                dc = deg_c[w]
                pw = p_list[w]
                kh = pw + dc + 1
                # Compute Delta_D^(0)(w): sum_{z in N_C(w)} |N_C(z) \ N_C[w]| + dc
                nc_closed = adj_c[w] | {w}
                delta_d0 = 0
                for z in adj_c[w]:
                    ext_z = len(adj_c[z] - nc_closed)
                    delta_d0 += ext_z + 1
                sigma0 = delta_d0 - (2 * m - dc - 2)
                p_nbr = sum(p_list[z] - 1 for z in adj_c[w])
                p_out = sum(p_list[z] - 1 for z in range(m) if z not in nc_closed)

                h_w = [w] + list(adj_c[w]) + leaves[w]
                u_h = coalition_payoff(n_tot, adj, h_w)
                lhs = kh * (u_v[w] - u_h[w])

                rhs = (
                    (sigma0 - p_out) * pw
                    + (2 * m + p_nbr + p_out) * (delta_d0 + p_nbr)
                    - (dc + 1) * (2 * m - dc - 2 + p_nbr + p_out)
                )
                if lhs != rhs:
                    raise ValueError(f"Theorem 1 multihub mismatch at m={m}, w={w}: {lhs} != {rhs}")
                checks += 1
    return checks


def verify_theorem2_competition_and_sc():
    checks = 0
    # 1. Adjacent Shielding vs Non-Adjacent Collapse in complete join P_3 + C_4 (m=7)
    # In P_3 + C_4, rim vertex v0=3 (C4 idx 0) has sigma0 = 2 > 0 (always immune as single hub!)
    p3 = [(0, 1), (1, 2)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    edges_p3c4 = join_edges(3, p3, 4, c4)

    # Case A: Single heavy hub v0 (idx 3) with p_v0 = 20 -> immune!
    p_single = [1, 1, 1, 20, 1, 1, 1]
    n_s, adj_s, l_s = build_multihub_graph(7, edges_p3c4, p_single)
    uv_s = coalition_payoff(n_s, adj_s, list(range(n_s)))
    hv0_s = [3] + [u for u in adj_s[3] if u < 7] + l_s[3]
    uh_s = coalition_payoff(n_s, adj_s, hv0_s)
    if uv_s[3] <= uh_s[3]:
        raise ValueError("Single heavy rim in P3+C4 must be immune")
    checks += 1

    # Case B: Adjacent second heavy hub v1 (idx 4) with p_v1 = 10 -> P_out=0, P_nbr=9 -> even MORE immune!
    p_adj = [1, 1, 1, 20, 10, 1, 1]
    n_a, adj_a, l_a = build_multihub_graph(7, edges_p3c4, p_adj)
    uv_a = coalition_payoff(n_a, adj_a, list(range(n_a)))
    hv0_a = [3] + [u for u in adj_a[3] if u < 7] + l_a[3]
    uh_a = coalition_payoff(n_a, adj_a, hv0_a)
    if len(hv0_a) * (uv_a[3] - uh_a[3]) <= len(hv0_s) * (uv_s[3] - uh_s[3]):
        raise ValueError("Adjacent heavy neighbor must strictly boost shielding")
    checks += 1

    # Case C1: Non-adjacent second heavy hub v2 (idx 5) with p_v2 = 10 -> P_out=9 > sigma0=2 -> sigma_rim = -7 < 0!
    # At p_v0 = 25, v0 already gains (+16/31) but common neighbors veto (-38 < 0).
    p_nonadj_25 = [1, 1, 1, 25, 1, 10, 1]
    n_n25, adj_n25, l_n25 = build_multihub_graph(7, edges_p3c4, p_nonadj_25)
    uv_n25 = coalition_payoff(n_n25, adj_n25, list(range(n_n25)))
    hv0_n25 = [3] + [u for u in adj_n25[3] if u < 7] + l_n25[3]
    uh_n25 = coalition_payoff(n_n25, adj_n25, hv0_n25)
    if uh_n25[3] <= uv_n25[3] or min(uh_n25[z] - uv_n25[z] for z in hv0_n25) >= 0:
        raise ValueError("Expected neighbor veto window at pv0=25")
    checks += 1

    # Case C2: At p_v0 = 50, H_{v0} overcomes neighbor veto and strictly blocks V (min gain = +83/28 > 0)!
    p_nonadj_50 = [1, 1, 1, 50, 1, 10, 1]
    n_n50, adj_n50, l_n50 = build_multihub_graph(7, edges_p3c4, p_nonadj_50)
    uv_n50 = coalition_payoff(n_n50, adj_n50, list(range(n_n50)))
    hv0_n50 = [3] + [u for u in adj_n50[3] if u < 7] + l_n50[3]
    uh_n50 = coalition_payoff(n_n50, adj_n50, hv0_n50)
    if not all(uh_n50[z] > uv_n50[z] for z in hv0_n50):
        raise ValueError("Non-adjacent heavy hub must strictly block V at pv0=50")
    checks += 1

    # 2. Symmetric competition & Mutual Neighbor Veto in P_3 + P_4 vs Sparse C_8
    p4_edges = [(0, 1), (1, 2), (2, 3)]
    edges_p3p4 = join_edges(3, p3, 4, p4_edges)
    s0_v0 = None
    s0_v2 = None
    for p in range(1, 30):
        p_sym = [1, 1, 1, p, 1, p, 1]
        n_t, adj_t, l_t = build_multihub_graph(7, edges_p3p4, p_sym)
        uv_t = coalition_payoff(n_t, adj_t, list(range(n_t)))
        hv0 = [3] + [u for u in adj_t[3] if u < 7] + l_t[3]
        uh0 = coalition_payoff(n_t, adj_t, hv0)
        if s0_v0 is None and uh0[3] > uv_t[3]:
            s0_v0 = p
        if all(uh0[z] > uv_t[z] for z in hv0):
            raise ValueError("Mutual neighbor veto should prevent H_{v0} blocking when p_v0 == p_v2")
        hv2 = [5] + [u for u in adj_t[5] if u < 7] + l_t[5]
        uh2 = coalition_payoff(n_t, adj_t, hv2)
        if s0_v2 is None and uh2[5] > uv_t[5]:
            s0_v2 = p
        if all(uh2[z] > uv_t[z] for z in hv2):
            raise ValueError("Mutual neighbor veto should prevent H_{v2} blocking when p_v0 == p_v2")
    if (s0_v0, s0_v2) != (17, 13):
        raise ValueError(f"Unexpected self-gain thresholds: {(s0_v0, s0_v2)}")
    checks += 1

    # Sparse C_8 (no common neighbors between 0 and 4): strict blocking at p = 4
    c8 = [(i, (i + 1) % 8) for i in range(8)]
    first_c8 = None
    for p in range(1, 10):
        n_t, adj_t, l_t = build_multihub_graph(8, c8, [p, 1, 1, 1, p, 1, 1, 1])
        uv_t = coalition_payoff(n_t, adj_t, list(range(n_t)))
        h0 = [0] + [u for u in adj_t[0] if u < 8] + l_t[0]
        uh0 = coalition_payoff(n_t, adj_t, h0)
        if first_c8 is None and all(uh0[z] > uv_t[z] for z in h0):
            first_c8 = p
    if first_c8 != 4:
        raise ValueError(f"Unexpected C8 blocker threshold: {first_c8}")
    checks += 1

    # 3. Exhaustive connected-coalition SC(G) checks on P_3 + C_4 (m=7, N=16)
    # Single hub p=[1,1,1,3,1,1,1] (N=16) vs Non-adjacent pair p=[1,1,1,2,1,2,1] (N=16)
    sc_cases = [
        ("P3+C4 single p3=3 (N=16)", [1, 1, 1, 3, 1, 1, 1]),
        ("P3+C4 nonadj p3=2,p5=2 (N=16)", [1, 1, 1, 2, 1, 2, 1]),
        ("P3+C4 adj p3=2,p4=2 (N=16)", [1, 1, 1, 2, 2, 1, 1]),
    ]
    sc_out = []
    for label, p_prof in sc_cases:
        n_t, adj_t, _ = build_multihub_graph(7, edges_p3c4, p_prof)
        wb, sb, sz = check_sc_grand(n_t, adj_t)
        sc_out.append((label, wb, sb, sz))
        checks += 1
    expected_sc = [
        ("P3+C4 single p3=3 (N=16)", 0, 0, []),
        ("P3+C4 nonadj p3=2,p5=2 (N=16)", 0, 0, []),
        ("P3+C4 adj p3=2,p4=2 (N=16)", 0, 0, []),
    ]
    if sc_out != expected_sc:
        raise ValueError(f"Unexpected SC(G) in P3+C4 N=16: {sc_out}")

    return checks


def main():
    c1 = verify_theorem1_multihub()
    c2 = verify_theorem2_competition_and_sc()
    print(f"THEOREM1_CHECKS={c1}")
    print(f"THEOREM2_AND_SC_CHECKS={c2}")
    print(f"TOTAL_CHECKS={c1 + c2}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
