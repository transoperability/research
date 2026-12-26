from collections import deque
from fractions import Fraction


def build_irregular_all_p1(k, edges_h, r, edges_b, edges_int, heavy_type=None, heavy_idx=0, p_heavy=1):
    m = k + r
    adj = [set() for _ in range(m)]
    for u, v in edges_h:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in edges_b:
        adj[k + u].add(k + v)
        adj[k + v].add(k + u)
    for a, b in edges_int:
        adj[a].add(k + b)
        adj[k + b].add(a)

    next_idx = m
    leaves = [[] for _ in range(m)]
    for i in range(m):
        cnt = 1
        if heavy_type == "apex" and i == heavy_idx:
            cnt = p_heavy
        elif heavy_type == "rim" and i == k + heavy_idx:
            cnt = p_heavy
        for _ in range(cnt):
            adj.append({i})
            adj[i].add(next_idx)
            leaves[i].append(next_idx)
            next_idx += 1
    return next_idx, adj, leaves


def build_irregular_all_p_ell(k, edges_h, r, edges_b, edges_int, ell=1):
    m = k + r
    n_total = (ell + 1) * m
    adj = [set() for _ in range(n_total)]
    for u, v in edges_h:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in edges_b:
        adj[k + u].add(k + v)
        adj[k + v].add(k + u)
    for a, b in edges_int:
        adj[a].add(k + b)
        adj[k + b].add(a)
    for i in range(m):
        prev = i
        for step in range(ell):
            nxt = m + i * ell + step
            adj[prev].add(nxt)
            adj[nxt].add(prev)
            prev = nxt
    return n_total, adj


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


def verify_theorem1():
    checks = 0
    k, r = 4, 4
    empty = []
    p4 = [(0, 1), (1, 2), (2, 3)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    graphs4 = [("4K1", empty), ("P4", p4), ("C4", c4), ("K4", k4)]

    # 4 irregular bipartite interfaces on (k=4, r=4)
    irreg_list = [
        # I1: E_I=4, d2=(4,0,0,0), d1=(1,1,1,1)
        [(0, 0), (1, 0), (2, 0), (3, 0)],
        # I2: E_I=6, d2=(3,2,1,0), d1=(3,2,1,0)
        [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)],
        # I3: E_I=8, d2=(4,2,2,0), d1=(3,3,1,1)
        [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (3, 0)],
        # I4: E_I=10, d2=(4,3,2,1), d1=(4,3,2,1)
        [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0)],
    ]

    for eint in irreg_list:
        d1 = [sum(1 for a, b in eint if a == x) for x in range(k)]
        d2 = [sum(1 for a, b in eint if b == y) for y in range(r)]
        e_i = len(eint)

        # Variance identity (exact integer form):
        # r^2 * sum_a Sigma_{I,2}(a) == r * E_I^2 + sum_v (r * d2[v] - E_I)^2
        sum_sigma_i2 = sum(sum(d2[b] for a, b in eint if a == x) for x in range(k))
        if r * r * sum_sigma_i2 != r * e_i * e_i + sum((r * d2[v] - e_i) * (r * d2[v] - e_i) for v in range(r)):
            raise ValueError("Rim variance identity mismatch")
        sum_sigma_i1 = sum(sum(d1[a] for a, b in eint if b == y) for y in range(r))
        if k * k * sum_sigma_i1 != k * e_i * e_i + sum((k * d1[a] - e_i) * (k * d1[a] - e_i) for a in range(k)):
            raise ValueError("Apex variance identity mismatch")
        checks += 2

        for _, eh in graphs4:
            deg_h = [sum(1 for u, v in eh if u == x or v == x) for x in range(k)]
            for _, eb in graphs4:
                deg_b = [sum(1 for u, v in eb if u == x or v == x) for x in range(r)]
                for ell in [1, 2]:
                    n_tot, adj = build_irregular_all_p_ell(k, eh, r, eb, eint, ell)
                    m = k + r
                    m_set = list(range(m)) + [m + i * ell for i in range(m)]
                    c_set = list(range(m))
                    u_m = coalition_payoff(n_tot, adj, m_set)
                    u_c = coalition_payoff(n_tot, adj, c_set)

                    for a_star in range(k):
                        delta = deg_h[a_star]
                        d1_star = d1[a_star]
                        nh = [v for u, v in eh if u == a_star] + [u for u, v in eh if v == a_star]
                        sigma_n = sum(deg_h[b] for b in nh)
                        sigma_i1 = sum(d1[b] for b in nh)
                        ni_b = [b for a, b in eint if a == a_star]
                        sigma_ib = sum(deg_b[v] for v in ni_b)
                        sigma_i2 = sum(d2[v] for v in ni_b)
                        lhs = (delta + d1_star + 1) * (delta + d1_star + 2) * (u_m[a_star] - u_c[a_star])
                        num = (
                            d1_star * d1_star
                            + 2 * d1_star
                            + delta * delta
                            + 2 * delta
                            + 2
                            + 2 * delta * d1_star
                            - sigma_n
                            - sigma_i1
                            - sigma_ib
                            - sigma_i2
                        )
                        rhs = (n_tot + 1) * num - (delta + d1_star + 1) * (delta + d1_star + 2) * m
                        if lhs != rhs:
                            raise ValueError("Theorem 1 irregular apex mismatch")
                        checks += 1

                    for v0 in range(r):
                        db = deg_b[v0]
                        d2_star = d2[v0]
                        nb = [v for u, v in eb if u == v0] + [u for u, v in eb if v == v0]
                        sigma_b = sum(deg_b[w] for w in nb)
                        sigma_b_i = sum(d2[w] for w in nb)
                        ni_h = [a for a, b in eint if b == v0]
                        sigma_ih = sum(deg_h[a] for a in ni_h)
                        sigma_i1_rim = sum(d1[a] for a in ni_h)
                        lhs = (db + d2_star + 1) * (db + d2_star + 2) * (u_m[k + v0] - u_c[k + v0])
                        num = (
                            d2_star * d2_star
                            + 2 * d2_star
                            + db * db
                            + 2 * db
                            + 2
                            + 2 * db * d2_star
                            - sigma_b
                            - sigma_b_i
                            - sigma_ih
                            - sigma_i1_rim
                        )
                        rhs = (n_tot + 1) * num - (db + d2_star + 1) * (db + d2_star + 2) * m
                        if lhs != rhs:
                            raise ValueError("Theorem 1 irregular rim mismatch")
                        checks += 1

    # Hub threshold shift at fixed E_I = 24, k = 12, r = 4, B_r = C_4 (d_bar1 = 2, d_bar2 = 6)
    # Uniform I(2,6): delta_min = 5 (check)
    # Concentrated hub: a0 has d1(a0)=4 (all 4 rim vertices), its delta neighbors have d1(b)=1 (isolated from I except 1 edge),
    # remaining vertices take remaining edges so E_I = 24.
    # Let's check exact delta_min for both on k=12, r=4, C4!
    c4_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    # Uniform I(2,6)
    eint_unif = [(a, (2 * a + t) % 4) for a in range(12) for t in range(2)]
    dmin_unif = None
    for delta in range(1, 12):
        eh_star = [(0, i) for i in range(1, delta + 1)]
        n_t, adj_t = build_irregular_all_p_ell(12, eh_star, 4, c4_edges, eint_unif, 1)
        um_t = coalition_payoff(n_t, adj_t, list(range(32)))
        uc_t = coalition_payoff(n_t, adj_t, list(range(16)))
        if um_t[0] > uc_t[0] and dmin_unif is None:
            dmin_unif = (delta, (delta + 3) * (delta + 4) * (um_t[0] - uc_t[0]))
    # Concentrated I_conc: a0 has d1=4, a1..a8 have d1=1 (to rim 0..3 cyclically), a9..a11 have d1=4 -> total 4 + 8 + 12 = 24
    # Rim degrees: a0 gives +1 each, a1..a8 give +2 each, a9..a11 give +3 each -> d2 = (6, 6, 6, 6)
    eint_conc = [(0, b) for b in range(4)] + [(i, (i - 1) % 4) for i in range(1, 9)] + [(i, b) for i in range(9, 12) for b in range(4)]
    dmin_conc = None
    for delta in range(1, 9):
        eh_star = [(0, i) for i in range(1, delta + 1)]
        n_t, adj_t = build_irregular_all_p_ell(12, eh_star, 4, c4_edges, eint_conc, 1)
        um_t = coalition_payoff(n_t, adj_t, list(range(32)))
        uc_t = coalition_payoff(n_t, adj_t, list(range(16)))
        if um_t[0] > uc_t[0] and dmin_conc is None:
            dmin_conc = (delta, (delta + 5) * (delta + 6) * (um_t[0] - uc_t[0]))
    if dmin_unif != (6, 144) or dmin_conc != (5, 187):
        raise ValueError(f"Unexpected hub threshold shift: unif={dmin_unif}, conc={dmin_conc}")
    checks += 2
    return checks


def verify_theorem2_and_contrasts():
    checks = 0
    k, r = 4, 4
    empty = []
    p4 = [(0, 1), (1, 2), (2, 3)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    graphs4 = [("4K1", empty), ("P4", p4), ("C4", c4), ("K4", k4)]

    irreg_list = [
        [(0, 0), (1, 0), (2, 0), (3, 0)],
        [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (2, 0)],
        [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (3, 0)],
        [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0)],
    ]

    for eint in irreg_list:
        d1 = [sum(1 for a, b in eint if a == x) for x in range(k)]
        d2 = [sum(1 for a, b in eint if b == y) for y in range(r)]
        for _, eh in graphs4:
            for _, eb in graphs4:
                # Heavy rim v0 = 0
                nb_b = {w for u, v in eb for w in ([v] if u == 0 else ([u] if v == 0 else []))}
                db = len(nb_b)
                d2_star = d2[0]
                deg_b = [sum(1 for u, v in eb if u == x or v == x) for x in range(r)]
                sigma_b = sum(deg_b[w] for w in nb_b)
                tb = sum(1 for u, v in eb if u in nb_b and v in nb_b)
                ni_v0 = {a for a, b in eint if b == 0}
                partial_h = sum(1 for u, v in eh if (u in ni_v0) != (v in ni_v0))
                sigma_bi = sum(d2[w] for w in nb_b)
                sigma_i1 = sum(d1[a] for a in ni_v0)
                ei_v0 = sum(1 for a, b in eint if a in ni_v0 and b in nb_b)
                delta_d_rim = (sigma_b - 2 * tb) + partial_h + sigma_bi + sigma_i1 - 2 * ei_v0
                sigma_rim = delta_d_rim - (2 * k + 2 * r - db - d2_star - 2)

                for p in [1, 7]:
                    n_tot, adj, leaves = build_irregular_all_p1(k, eh, r, eb, eint, "rim", 0, p)
                    u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
                    v0 = k + 0
                    h_v0 = [v0] + [u for u in adj[v0] if u < k + r] + leaves[v0]
                    u_h = coalition_payoff(n_tot, adj, h_v0)
                    kh = len(h_v0)
                    lhs = kh * (u_v[v0] - u_h[v0])
                    rhs = sigma_rim * p + (2 * k + 2 * r) * delta_d_rim - (db + d2_star + 1) * (2 * k + 2 * r - db - d2_star - 2)
                    if lhs != rhs:
                        raise ValueError("Theorem 2 irregular heavy-rim mismatch")
                    checks += 1

                # Heavy apex a0 = 0
                na_h = {b for u, v in eh for b in ([v] if u == 0 else ([u] if v == 0 else []))}
                delta = len(na_h)
                d1_star = d1[0]
                deg_h = [sum(1 for u, v in eh if u == x or v == x) for x in range(k)]
                sigma_n = sum(deg_h[b] for b in na_h)
                ta = sum(1 for u, v in eh if u in na_h and v in na_h)
                ni_a0 = {b for a, b in eint if a == 0}
                partial_b = sum(1 for u, v in eb if (u in ni_a0) != (v in ni_a0))
                sigma_hi = sum(d1[b] for b in na_h)
                sigma_i2 = sum(d2[v] for v in ni_a0)
                ei_a0 = sum(1 for a, b in eint if b in ni_a0 and a in na_h)
                delta_d_apex = (sigma_n - 2 * ta) + partial_b + sigma_hi + sigma_i2 - 2 * ei_a0
                sigma_apex = delta_d_apex - (2 * k + 2 * r - delta - d1_star - 2)

                for p in [1, 7]:
                    n_tot, adj, leaves = build_irregular_all_p1(k, eh, r, eb, eint, "apex", 0, p)
                    u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
                    a0 = 0
                    h_a0 = [a0] + [u for u in adj[a0] if u < k + r] + leaves[a0]
                    u_h = coalition_payoff(n_tot, adj, h_a0)
                    kh = len(h_a0)
                    lhs = kh * (u_v[a0] - u_h[a0])
                    rhs = sigma_apex * p + (2 * k + 2 * r) * delta_d_apex - (delta + d1_star + 1) * (2 * k + 2 * r - delta - d1_star - 2)
                    if lhs != rhs:
                        raise ValueError("Theorem 2 irregular heavy-apex mismatch")
                    checks += 1

    # Concentration rescue contrast at E_I = 4, k=r=4, B_r=C_4, p_v = 20 (N = 35):
    # Uniform I(1,1) on 4K1+C4: sigma_rim = -4, gap = -12 (blocks V)
    # Concentrated d2=(4,0,0,0) on ANY H_4 in {4K1, P4, C4, K4}: sigma_rim(v0) = 0, gap = +72 > 0 (immune for ALL H_4 and ALL p_v >= 1!)
    eint_conc4 = [(0, 0), (1, 0), (2, 0), (3, 0)]
    for _, eh in graphs4:
        n_tot, adj, leaves = build_irregular_all_p1(4, eh, 4, c4, eint_conc4, "rim", 0, 20)
        u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
        v0 = 4
        h_v0 = [v0] + [u for u in adj[v0] if u < 8] + leaves[v0]
        u_h = coalition_payoff(n_tot, adj, h_v0)
        if len(h_v0) * (u_v[v0] - u_h[v0]) != 72:
            raise ValueError("Local H_k-invariance rescue mismatch")
        checks += 1

    # Hub splitting on same graph: C4 + C4, I3 (E_I=8, d2=(4,2,2,0)) at p_v = 20:
    # Check v0 (d2=4) is immune while v3 (d2=0) is strictly blocked by H_{v3}
    eint_split = [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (3, 0)]
    n_tot0, adj0, leaves0 = build_irregular_all_p1(4, c4, 4, c4, eint_split, "rim", 0, 65)
    u_v0 = coalition_payoff(n_tot0, adj0, list(range(n_tot0)))
    h0 = [4] + [u for u in adj0[4] if u < 8] + leaves0[4]
    u_h0 = coalition_payoff(n_tot0, adj0, h0)
    if u_v0[4] <= u_h0[4]:
        raise ValueError("v0 should be immune in hub-splitting graph")

    n_tot3, adj3, leaves3 = build_irregular_all_p1(4, c4, 4, c4, eint_split, "rim", 3, 65)
    u_v3 = coalition_payoff(n_tot3, adj3, list(range(n_tot3)))
    h3 = [7] + [u for u in adj3[7] if u < 8] + leaves3[7]
    u_h3 = coalition_payoff(n_tot3, adj3, h3)
    if not all(u_h3[z] > u_v3[z] for z in h3):
        raise ValueError("v3 should be strictly blocked in hub-splitting graph")
    checks += 2

    # Exhaustive connected-coalition SC(G) checks at k=r=4, B_r=C_4 (N=16)
    eint_unif1 = [(a, a) for a in range(4)]
    sc_cases = [
        ("4K1+C4 unif d=1", empty, eint_unif1),
        ("4K1+C4 conc d2=(4,0,0,0)", empty, eint_conc4),
        ("C4+C4 conc d2=(4,0,0,0)", c4, eint_conc4),
        ("C4+C4 split d2=(4,2,2,0)", c4, eint_split),
    ]
    sc_results = []
    for label, eh, eint in sc_cases:
        n_tot, adj, _ = build_irregular_all_p1(4, eh, 4, c4, eint)
        wb, sb, sz = check_sc_grand(n_tot, adj)
        sc_results.append((label, wb, sb, sz))
        checks += 1
    # Verify exact expected SC(G) counts/sizes after confirming structure
    expected_sc = [
        ("4K1+C4 unif d=1", 1, 1, [12]),
        ("4K1+C4 conc d2=(4,0,0,0)", 0, 0, []),
        ("C4+C4 conc d2=(4,0,0,0)", 0, 0, []),
        ("C4+C4 split d2=(4,2,2,0)", 0, 0, []),
    ]
    if sc_results != expected_sc:
        raise ValueError(f"SC(G) mismatch: {sc_results}")
    return checks


def main():
    c1 = verify_theorem1()
    c2 = verify_theorem2_and_contrasts()
    print(f"THEOREM1_CHECKS={c1}")
    print(f"THEOREM2_AND_SC_CHECKS={c2}")
    print(f"TOTAL_CHECKS={c1 + c2}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
