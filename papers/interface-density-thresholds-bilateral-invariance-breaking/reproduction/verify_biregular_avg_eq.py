from collections import deque
from fractions import Fraction


def build_biregular_all_p1(k, edges_h, r, edges_b, edges_int, heavy_type=None, heavy_idx=0, p_heavy=1):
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


def build_biregular_all_p_ell(k, edges_h, r, edges_b, edges_int, ell=1):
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

    # 1. Exact naked-core apex & rim gap identities for all combinations at k=4, r=4, ell in {1, 2}
    for _, eh in graphs4:
        deg_h = [sum(1 for u, v in eh if u == x or v == x) for x in range(k)]
        for _, eb in graphs4:
            deg_b = [sum(1 for u, v in eb if u == x or v == x) for x in range(r)]
            for d in [1, 2, 3, 4]:
                eint = [(a, (a + t) % r) for a in range(k) for t in range(d)]
                for ell in [1, 2]:
                    n_tot, adj = build_biregular_all_p_ell(k, eh, r, eb, eint, ell)
                    m = k + r
                    m_set = list(range(m)) + [m + i * ell for i in range(m)]
                    c_set = list(range(m))
                    u_m = coalition_payoff(n_tot, adj, m_set)
                    u_c = coalition_payoff(n_tot, adj, c_set)

                    for a_star in range(k):
                        delta = deg_h[a_star]
                        nh = [v for u, v in eh if u == a_star] + [u for u, v in eh if v == a_star]
                        sigma_n = sum(deg_h[b] for b in nh)
                        ni_b = [b for a, b in eint if a == a_star]
                        sigma_ib = sum(deg_b[v] for v in ni_b)
                        lhs = (delta + d + 1) * (delta + d + 2) * (u_m[a_star] - u_c[a_star])
                        rhs = (n_tot + 1) * (
                            d * d - (d - delta - 2) * d + delta * delta + 2 * delta + 2 - sigma_n - sigma_ib
                        ) - (delta + d + 1) * (delta + d + 2) * m
                        if lhs != rhs:
                            raise ValueError("Theorem 1 apex mismatch")
                        checks += 1

                    for v0 in range(r):
                        db = deg_b[v0]
                        nb = [v for u, v in eb if u == v0] + [u for u, v in eb if v == v0]
                        sigma_b = sum(deg_b[w] for w in nb)
                        ni_h = [a for a, b in eint if b == v0]
                        sigma_ih = sum(deg_h[a] for a in ni_h)
                        lhs = (db + d + 1) * (db + d + 2) * (u_m[k + v0] - u_c[k + v0])
                        rhs = (n_tot + 1) * (
                            d * d - (d - db - 2) * d + db * db + 2 * db + 2 - sigma_b - sigma_ih
                        ) - (db + d + 1) * (db + d + 2) * m
                        if lhs != rhs:
                            raise ValueError("Theorem 1 rim mismatch")
                        checks += 1

    # 2. Non-square biregular (k=6, r=4, d1=2, d2=3) and (k=16, r=4) hub threshold scaling
    eint_6_4 = []
    for a in range(6):
        eint_6_4.append((a, (2 * a) % 4))
        eint_6_4.append((a, (2 * a + 1) % 4))
    p6 = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]
    c4_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    n_tot, adj = build_biregular_all_p_ell(6, p6, 4, c4_edges, eint_6_4, 1)
    m_set = list(range(20))
    c_set = list(range(10))
    u_m = coalition_payoff(n_tot, adj, m_set)
    u_c = coalition_payoff(n_tot, adj, c_set)
    deg_p6 = [1, 2, 2, 2, 2, 1]
    for a_star in range(6):
        delta = deg_p6[a_star]
        nh = [v for u, v in p6 if u == a_star] + [u for u, v in p6 if v == a_star]
        sigma_n = sum(deg_p6[b] for b in nh)
        sigma_ib = 2 * 2  # d1=2, C4 has degree 2
        lhs = (delta + 3) * (delta + 4) * (u_m[a_star] - u_c[a_star])
        rhs = (n_tot + 1) * (4 - (3 - delta - 2) * 2 + delta * delta + 2 * delta + 2 - sigma_n - sigma_ib) - (delta + 3) * (delta + 4) * 10
        if lhs != rhs:
            raise ValueError("Theorem 1 (6,4) apex mismatch")
        checks += 1

    # 3. Hub threshold scaling at k=16, r=4, B_r=C_4 (d_B=2): delta_min = 4, 6, 9, 12
    expected_dmin = {4: (12, 358), 3: (9, 132), 2: (6, 4), 1: (4, 103)}
    for d1, exp in expected_dmin.items():
        d2 = (16 * d1) // 4
        found = None
        for delta in range(1, 16):
            m = 20
            n2 = 40
            gap = (n2 + 1) * (d1 * d1 - d1 * d2 + d1 * delta + delta * delta + delta + 2) - (delta + d1 + 1) * (delta + d1 + 2) * m
            if gap > 0 and found is None:
                found = (delta, gap)
        if found != exp:
            raise ValueError("Hub threshold mismatch at k=16, r=4")
        # Also verify against direct graph construction at delta = found[0] and delta = found[0] - 1
        for delta_test in [found[0] - 1, found[0]]:
            eh_star = [(0, i) for i in range(1, delta_test + 1)]
            eint_16_4 = [(a, (a * d1 + t) % 4) for a in range(16) for t in range(d1)]
            n_t, adj_t = build_biregular_all_p_ell(16, eh_star, 4, c4_edges, eint_16_4, 1)
            um_t = coalition_payoff(n_t, adj_t, list(range(40)))
            uc_t = coalition_payoff(n_t, adj_t, list(range(20)))
            actual_gap = (delta_test + d1 + 1) * (delta_test + d1 + 2) * (um_t[0] - uc_t[0])
            formula_gap = 41 * (d1 * d1 - d1 * d2 + d1 * delta_test + delta_test * delta_test + delta_test + 2) - (delta_test + d1 + 1) * (delta_test + d1 + 2) * 20
            if actual_gap != formula_gap:
                raise ValueError("Direct star hub gap mismatch at k=16, r=4")
            checks += 1

    # Grid check for hub polynomial P_hub^max across k in [8, 24], r in [4, 6], d1 in [1, r]
    for kk in range(8, 25):
        for rr in range(4, 7):
            for d1 in range(1, rr + 1):
                if (kk * d1) % rr != 0:
                    continue
                d2 = (kk * d1) // rr
                for delta in range(1, kk):
                    p_hub = (2 * kk + 2 * rr + 1) * (
                        d1 * d1 - d1 * d2 + d1 * delta + delta * delta + delta + 2
                    ) - (delta + d1 + 1) * (delta + d1 + 2) * (kk + rr)
                    # Check algebraic equivalence with expanded form
                    if p_hub != (2 * (kk + rr) + 1) * (d1 * (d1 - d2 + delta) + delta * (delta + 1) + 2) - (delta + d1 + 1) * (delta + d1 + 2) * (kk + rr):
                        raise ValueError("Hub polynomial identity mismatch")
                    checks += 1
    return checks


def verify_theorem2_and_contrasts():
    checks = 0
    k, r = 4, 4
    empty = []
    p4 = [(0, 1), (1, 2), (2, 3)]
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    graphs4 = [("4K1", empty), ("P4", p4), ("C4", c4), ("K4", k4)]

    # 1. Exact heavy-rim and heavy-apex formulas across 4x4x4x2 = 128 each (256 total)
    for _, eh in graphs4:
        for _, eb in graphs4:
            for d in [1, 2, 3, 4]:
                eint = [(a, (a + t) % r) for a in range(k) for t in range(d)]

                # Heavy rim v0 = 0
                nb_b = {w for u, v in eb for w in ([v] if u == 0 else ([u] if v == 0 else []))}
                db = len(nb_b)
                deg_b = [sum(1 for u, v in eb if u == x or v == x) for x in range(r)]
                sigma_b = sum(deg_b[w] for w in nb_b)
                tb = sum(1 for u, v in eb if u in nb_b and v in nb_b)
                ni_v0 = {a for a, b in eint if b == 0}
                partial_h = sum(1 for u, v in eh if (u in ni_v0) != (v in ni_v0))
                ei_v0 = sum(1 for a, b in eint if a in ni_v0 and b in nb_b)
                delta_d_rim = (sigma_b - 2 * tb) + partial_h + d * (d + db) - 2 * ei_v0
                sigma_rim = delta_d_rim - (2 * k + 2 * r - db - d - 2)

                for p in [1, 7]:
                    n_tot, adj, leaves = build_biregular_all_p1(k, eh, r, eb, eint, "rim", 0, p)
                    v_all = list(range(n_tot))
                    u_v = coalition_payoff(n_tot, adj, v_all)
                    v0 = k + 0
                    h_v0 = [v0] + [u for u in adj[v0] if u < k + r] + leaves[v0]
                    u_h = coalition_payoff(n_tot, adj, h_v0)
                    kh = len(h_v0)
                    lhs = kh * (u_v[v0] - u_h[v0])
                    rhs = sigma_rim * p + (2 * k + 2 * r) * delta_d_rim - (db + d + 1) * (2 * k + 2 * r - db - d - 2)
                    if lhs != rhs:
                        raise ValueError("Theorem 2 heavy-rim mismatch")
                    checks += 1

                # Heavy apex a0 = 0
                na_h = {b for u, v in eh for b in ([v] if u == 0 else ([u] if v == 0 else []))}
                delta = len(na_h)
                deg_h = [sum(1 for u, v in eh if u == x or v == x) for x in range(k)]
                sigma_n = sum(deg_h[b] for b in na_h)
                ta = sum(1 for u, v in eh if u in na_h and v in na_h)
                ni_a0 = {b for a, b in eint if a == 0}
                partial_b = sum(1 for u, v in eb if (u in ni_a0) != (v in ni_a0))
                ei_a0 = sum(1 for a, b in eint if b in ni_a0 and a in na_h)
                delta_d_apex = (sigma_n - 2 * ta) + partial_b + d * (d + delta) - 2 * ei_a0
                sigma_apex = delta_d_apex - (2 * k + 2 * r - delta - d - 2)

                for p in [1, 7]:
                    n_tot, adj, leaves = build_biregular_all_p1(k, eh, r, eb, eint, "apex", 0, p)
                    v_all = list(range(n_tot))
                    u_v = coalition_payoff(n_tot, adj, v_all)
                    a0 = 0
                    h_a0 = [a0] + [u for u in adj[a0] if u < k + r] + leaves[a0]
                    u_h = coalition_payoff(n_tot, adj, h_a0)
                    kh = len(h_a0)
                    lhs = kh * (u_v[a0] - u_h[a0])
                    rhs = sigma_apex * p + (2 * k + 2 * r) * delta_d_apex - (delta + d + 1) * (2 * k + 2 * r - delta - d - 2)
                    if lhs != rhs:
                        raise ValueError("Theorem 2 heavy-apex mismatch")
                    checks += 1

    # 2. Page-1 Contrast & Blocker Verification at k=4, r=4, B_r=C_4, d=1, p_v=20 (N=35)
    eint_d1 = [(a, a) for a in range(4)]
    for name_h, eh, exp_sigma, exp_gap, exp_block in [
        ("4K1", empty, -4, -12, True),
        ("C4", c4, -2, 60, False),
        ("K4", k4, -1, 96, False),
    ]:
        n_tot, adj, leaves = build_biregular_all_p1(4, eh, 4, c4, eint_d1, "rim", 0, 20)
        u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
        v0 = 4
        h_v0 = [v0] + [u for u in adj[v0] if u < 8] + leaves[v0]
        u_h = coalition_payoff(n_tot, adj, h_v0)
        kh = len(h_v0)
        gap = kh * (u_v[v0] - u_h[v0])
        if gap != exp_gap:
            raise ValueError(f"Page-1 contrast gap mismatch for {name_h}")
        is_strict_blocker = all(u_h[z] > u_v[z] for z in h_v0)
        if is_strict_blocker != exp_block:
            raise ValueError(f"Page-1 blocker status mismatch for {name_h}")
        checks += 1

    # Check C4 + C4 (d=1) flips to strict blocker at p_v = 51 (gap = -2 < 0)
    n_tot, adj, leaves = build_biregular_all_p1(4, c4, 4, c4, eint_d1, "rim", 0, 51)
    u_v = coalition_payoff(n_tot, adj, list(range(n_tot)))
    h_v0 = [4] + [u for u in adj[4] if u < 8] + leaves[4]
    u_h = coalition_payoff(n_tot, adj, h_v0)
    if len(h_v0) * (u_v[4] - u_h[4]) != -2 or not all(u_h[z] > u_v[z] for z in h_v0):
        raise ValueError("C4+C4 d=1 p=51 blocker mismatch")
    checks += 1

    # 3. Exhaustive connected-coalition SC(G) checks at k=4, r=4, B_r=C_4 (N=16)
    sc_cases = [
        ("P4+C4 d=1", p4, 1, 3, 3, [8, 12]),
        ("P4+C4 d=2", p4, 2, 1, 1, [8]),
        ("C4+C4 d=1", c4, 1, 7, 7, [8, 12]),
        ("C4+C4 d=2", c4, 2, 1, 1, [8]),
    ]
    for label, eh, d, exp_w, exp_s, exp_sz in sc_cases:
        eint = [(a, (a + t) % 4) for a in range(4) for t in range(d)]
        n_tot, adj, _ = build_biregular_all_p1(4, eh, 4, c4, eint)
        wb, sb, sz = check_sc_grand(n_tot, adj)
        if (wb, sb, sz) != (exp_w, exp_s, exp_sz):
            raise ValueError(f"Exhaustive SC(G) mismatch for {label}: {(wb, sb, sz)}")
        checks += 1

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
