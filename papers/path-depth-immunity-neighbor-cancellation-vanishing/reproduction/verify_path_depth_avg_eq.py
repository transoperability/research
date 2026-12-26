from collections import deque
from fractions import Fraction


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


def verify_theorem1_path_depth():
    checks = 0
    p3 = [(0, 1), (1, 2)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    p4 = [(0, 1), (1, 2), (2, 3)]
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    c8 = [(i, (i + 1) % 8) for i in range(8)]

    cores = [
        (4, p4),
        (4, k4),
        (7, join_edges(3, p3, 4, c4)),
        (8, c8),
    ]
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
            u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
            for w in range(m):
                dc = deg_c[w]
                ell_w = ell_list[w]
                nc_closed = adj_c[w] | {w}
                delta_d0 = 0
                for z in adj_c[w]:
                    delta_d0 += len(adj_c[z] - nc_closed) + 1
                l_tot_other = sum(ell_list[z] - 1 for z in range(m) if z != w)

                h_w = [w] + list(adj_c[w]) + paths[w]
                u_h = coalition_payoff(n_tot, adj, h_w)
                lhs = (dc + 2) * (u_v[w] - u_h[w])
                rhs = (
                    delta_d0 * ell_w
                    + (delta_d0 - dc - 2) * l_tot_other
                    + 2 * m * delta_d0
                    - (dc + 2) * (2 * m - dc - 2)
                )
                if lhs != rhs:
                    raise ValueError(f"Theorem 1 path-depth mismatch at m={m}, w={w}: {lhs} != {rhs}")
                checks += 1
    return checks


def verify_theorem2_dichotomy_and_sc():
    checks = 0
    # 1. Strong Core (P_3 + C_4): H38 collapsed under p_{v2}=10, but H39 preserves universal immunity for ALL L_other!
    p3 = [(0, 1), (1, 2)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    edges_p3c4 = join_edges(3, p3, 4, c4)
    for ell_v0 in [1, 5, 25]:
        for ell_v2 in [1, 10, 50]:
            n_t, adj_t, paths_t = build_path_depth_graph(7, edges_p3c4, [1, 1, 1, ell_v0, 1, ell_v2, 1])
            uv = coalition_payoff(n_t, adj_t, list(range(n_t)))
            hv0 = [3] + [u for u in adj_t[3] if u < 7] + paths_t[3]
            uh = coalition_payoff(n_t, adj_t, hv0)
            if uv[3] <= uh[3]:
                raise ValueError("P3+C4 rim must remain immune under path-depth growth")
            checks += 1

    # 2. Weak Core (K_4, delta_d0=3 < d_C+2=5, slope wrt L_other = -2 < 0):
    # At ell_0 = 1, L_other = 0 -> immune (+4); at L_other = 10 -> strictly blocked by H_0!
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    n_k0, adj_k0, paths_k0 = build_path_depth_graph(4, k4, [1, 1, 1, 1])
    uv_k0 = coalition_payoff(n_k0, adj_k0, list(range(n_k0)))
    h_k0 = [0] + [u for u in adj_k0[0] if u < 4] + paths_k0[0]
    uh_k0 = coalition_payoff(n_k0, adj_k0, h_k0)
    # 5*(u_0(V) - u_0(H_0)) = 3(1) + 0 + 8(3) - 5(3) = 12
    if 5 * (uv_k0[0] - uh_k0[0]) != 12:
        raise ValueError("K4 baseline gap mismatch")
    checks += 1

    # Increase L_other to 7 (e.g. ell = [1, 8, 1, 1]): 5*gap = 3 - 2(7) + 12 - 3 = -2 < 0!
    # Wait: 3(1) + (-2)(7) + 24 - 15 = 3 - 14 + 9 = -2 < 0!
    # Check if H_0 strictly blocks V at ell = [1, 8, 1, 1] (and at [1, 15, 1, 1]):
    n_k7, adj_k7, paths_k7 = build_path_depth_graph(4, k4, [1, 8, 1, 1])
    uv_k7 = coalition_payoff(n_k7, adj_k7, list(range(n_k7)))
    h_k7 = [0] + [u for u in adj_k7[0] if u < 4] + paths_k7[0]
    uh_k7 = coalition_payoff(n_k7, adj_k7, h_k7)
    if 5 * (uv_k7[0] - uh_k7[0]) != -2 or not all(uh_k7[z] > uv_k7[z] for z in h_k7):
        raise ValueError("K4 must flip to strict SC(G) blocker at L_other=7")
    checks += 1

    # 3. Exhaustive connected-coalition SC(G) checks on K_4 path-depth family (m=4, N=8..15)
    # ell=[1,1,1,1] (N=8), ell=[1,4,1,1] (N=11), ell=[1,8,1,1] (N=15)
    sc_out = []
    for prof in [[1, 1, 1, 1], [1, 4, 1, 1], [1, 8, 1, 1]]:
        n_t, adj_t, _ = build_path_depth_graph(4, k4, prof)
        wb, sb, sz = check_sc_grand(n_t, adj_t)
        sc_out.append((prof, wb, sb, sz))
        checks += 1
    expected_sc = [
        ([1, 1, 1, 1], 1, 1, [4]),
        ([1, 4, 1, 1], 7, 7, [2, 3, 6, 7, 8]),
        ([1, 8, 1, 1], 31, 27, [2, 3, 4, 5, 6, 7, 8]),
    ]
    if sc_out != expected_sc:
        raise ValueError(f"Unexpected SC(G) in K4 path-depth: {sc_out}")
    return checks


def main():
    c1 = verify_theorem1_path_depth()
    c2 = verify_theorem2_dichotomy_and_sc()
    print(f"THEOREM1_CHECKS={c1}")
    print(f"THEOREM2_AND_SC_CHECKS={c2}")
    print(f"TOTAL_CHECKS={c1 + c2}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
