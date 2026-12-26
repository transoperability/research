from collections import deque
from fractions import Fraction


def build_join_all_p1(k, edges_h, r, edges_b):
    m = k + r
    n_total = 2 * m
    adj = [set() for _ in range(n_total)]
    for u, v in edges_h:
        adj[u].add(v)
        adj[v].add(u)
    for u, v in edges_b:
        adj[k + u].add(k + v)
        adj[k + v].add(k + u)
    for i in range(k):
        for j in range(k, m):
            adj[i].add(j)
            adj[j].add(i)
    for i in range(m):
        adj[i].add(m + i)
        adj[m + i].add(i)
    return n_total, adj


def check_sc_grand(n_total, adj):
    deg_v = [len(adj[i]) for i in range(n_total)]
    v_v = [(n_total + 1) * deg_v[i] - (n_total - 1) for i in range(n_total)]
    u_v = [
        Fraction(v_v[i] + sum(v_v[j] for j in adj[i]), deg_v[i] + 1)
        for i in range(n_total)
    ]
    strict_blockers = 0
    weak_blockers = 0
    blocker_sizes = set()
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
            weak_blockers += 1
            blocker_sizes.add(s)
            if all_gt:
                strict_blockers += 1
    return weak_blockers, strict_blockers, sorted(blocker_sizes)


def verify_naked_core_general_rim():
    checks = 0
    # 1. Exact apex payoff-gap identity for H_k + B_r with q excess edges (q = |E(B_r)| - r)
    # Test on P_k + (C_r + e) (q=1) and P_k + (C_r + 2e) (q=2)
    for k in range(3, 17):
        r_end_q1 = None
        r_near_q1 = None
        r_deep_q1 = None
        for r in range(4, 42):
            m = k + r
            for q in (0, 1, 2):
                # Construct B_r = C_r + q chords (0-2, and 1-3 if q==2)
                eb = [(i, (i + 1) % r) for i in range(r)]
                if q >= 1:
                    eb.append((0, 2))
                if q >= 2:
                    eb.append((1, 3))
                deg_b = [0] * r
                for u, v in eb:
                    deg_b[u] += 1
                    deg_b[v] += 1
                sum_deg_b = sum(deg_b)  # 2 * |E(B_r)| = 2*(r+q)

                for ell in (1, 2):
                    n_total = (ell + 1) * m
                    # Endpoint of P_k: delta=1, sigma_N=2
                    d_end_c = r + 1
                    v_end_c = (n_total + 1) * d_end_c - (m - 1)
                    v_near_c = (n_total + 1) * (r + 2) - (m - 1)
                    sum_rim_c = sum((n_total + 1) * (deg_b[i] + k) - (m - 1) for i in range(r))
                    u_end_c = Fraction(v_end_c + v_near_c + sum_rim_c, d_end_c + 1)

                    v_end_m = (n_total + 1) * (d_end_c + 1) - (2 * m - 1)
                    v_near_m = (n_total + 1) * (r + 3) - (2 * m - 1)
                    sum_rim_m = sum((n_total + 1) * (deg_b[i] + k + 1) - (2 * m - 1) for i in range(r))
                    v_pen_m = (n_total + 1) - (2 * m - 1)
                    u_end_m = Fraction(v_end_m + v_near_m + sum_rim_m + v_pen_m, d_end_c + 2)

                    lhs_end = (r + 2) * (r + 3) * (u_end_m - u_end_c)
                    rhs_end = Fraction(
                        (n_total + 1) * (r * r - (k - 1) * r + 3 - 2 * q)
                        - (r + 2) * (r + 3) * m,
                        1,
                    )
                    if lhs_end != rhs_end:
                        raise RuntimeError("Apex endpoint gap mismatch for H_k + B_r")

                    # Rim vertex v=0 (chord endpoint when q>=1, d_B = 2 + (1 if q>=1 else 0))
                    db_0 = deg_b[0]
                    # Compute Sigma_B(0) directly
                    nbrs_0 = []
                    for u, v in eb:
                        if u == 0:
                            nbrs_0.append(v)
                        elif v == 0:
                            nbrs_0.append(u)
                    sigma_b0 = sum(deg_b[w] for w in nbrs_0)
                    # Sum of degrees in C over P_k: 2*(k-1) + k*r
                    e_h = k - 1
                    d_v0_c = db_0 + k
                    v_0_c = (n_total + 1) * d_v0_c - (m - 1)
                    v_deep_c = (n_total + 1) * (r + 2) - (m - 1)
                    sum_h_c = 2 * v_end_c + (k - 2) * v_deep_c
                    sum_bnbr_c = sum((n_total + 1) * (deg_b[w] + k) - (m - 1) for w in nbrs_0)
                    u_0_c = Fraction(v_0_c + sum_h_c + sum_bnbr_c, d_v0_c + 1)

                    v_0_m = (n_total + 1) * (d_v0_c + 1) - (2 * m - 1)
                    v_deep_m = (n_total + 1) * (r + 3) - (2 * m - 1)
                    sum_h_m = 2 * v_end_m + (k - 2) * v_deep_m
                    sum_bnbr_m = sum((n_total + 1) * (deg_b[w] + k + 1) - (2 * m - 1) for w in nbrs_0)
                    u_0_m = Fraction(v_0_m + sum_h_m + sum_bnbr_m + v_pen_m, d_v0_c + 2)

                    lhs_rim = (d_v0_c + 1) * (d_v0_c + 2) * (u_0_m - u_0_c)
                    rhs_rim = Fraction(
                        (n_total + 1) * (
                            k * k + (db_0 - r + 2) * k + db_0 * db_0 + 2 * db_0 + 2 - sigma_b0 - 2 * e_h
                        )
                        - (d_v0_c + 1) * (d_v0_c + 2) * m,
                        1,
                    )
                    if lhs_rim != rhs_rim:
                        raise RuntimeError("Rim gap mismatch for H_k + B_r")
                    checks += 2

            # Check P_k + (C_r + e) (q=1) locks all tiers onto r* = 2k+3 for k >= 4
            p_end = (2 * m + 1) * (r * r - (k - 1) * r + 1) - (r + 2) * (r + 3) * m
            if r_end_q1 is None and p_end > 0:
                r_end_q1 = r
            sigma_near = 2 if k == 3 else 3
            p_near = (2 * m + 1) * (r * r - (k - 2) * r + 8 - sigma_near) - (r + 3) * (r + 4) * m
            if r_near_q1 is None and p_near > 0:
                r_near_q1 = r
            if k >= 5:
                p_deep = (2 * m + 1) * (r * r - (k - 2) * r + 4) - (r + 3) * (r + 4) * m
                if r_deep_q1 is None and p_deep > 0:
                    r_deep_q1 = r

        if k >= 4 and (r_end_q1 != 2 * k + 3 or r_near_q1 != 2 * k + 3):
            raise RuntimeError("P_k + (C_r+e) threshold mismatch")
        if k >= 5 and r_deep_q1 != 2 * k + 3:
            raise RuntimeError("P_k + (C_r+e) deep threshold mismatch")
        checks += 1

    # 2. Hub-degree threshold delta_min(k, r=4, q) for q=0 (C_4), q=1 (C_4+e), q=2 (K_4)
    expected_r4 = {
        (10, 0): 9, (10, 1): 9, (10, 2): None,
        (11, 0): 10, (11, 1): 10, (11, 2): 10,
        (12, 0): 10, (12, 1): 10, (12, 2): 11,
        (15, 0): 11, (15, 1): 12, (15, 2): 12,
        (18, 0): 12, (18, 1): 13, (18, 2): 13,
        (21, 0): 13, (21, 1): 14, (21, 2): 14,
    }
    for k in range(3, 22):
        m = k + 4
        for q in (0, 1, 2):
            d_min = None
            for delta in range(1, k):
                val = (2 * m + 1) * (delta * delta + 5 * delta + 18 - 4 * k - 2 * q) - (delta + 5) * (delta + 6) * m
                if val > 0:
                    d_min = delta
                    break
                checks += 1
            if k <= 9 and d_min is not None:
                raise RuntimeError("k <= 9 should have no r=4 hub veto")
            if (k, q) in expected_r4 and d_min != expected_r4[(k, q)]:
                raise RuntimeError("r=4 delta_min mismatch")
            checks += 1

    return checks


def verify_bilateral_local_star_immunity():
    checks = 0
    # Test heavy-rim H_k-invariance across C_r, C_r+e, and K_r, and heavy-apex B_r-invariance
    for k in range(3, 10):
        for r in range(4, 9):
            m = k + r
            for b_type in ("C_r", "C_r+e", "K_r"):
                adj_b = [set() for _ in range(r)]
                if b_type in ("C_r", "C_r+e"):
                    for i in range(r):
                        adj_b[i].add((i + 1) % r)
                        adj_b[(i + 1) % r].add(i)
                    if b_type == "C_r+e":
                        adj_b[0].add(2)
                        adj_b[2].add(0)
                else:
                    for i in range(r):
                        for j in range(i + 1, r):
                            adj_b[i].add(j)
                            adj_b[j].add(i)

                # Test heavy rim at every vertex v_0 in B_r
                for v0 in range(r):
                    db = len(adj_b[v0])
                    sigma_b = sum(len(adj_b[w]) for w in adj_b[v0])
                    tri_b = 0
                    nbrs = sorted(adj_b[v0])
                    for idx_a in range(len(nbrs)):
                        for idx_b in range(idx_a + 1, len(nbrs)):
                            if nbrs[idx_b] in adj_b[nbrs[idx_a]]:
                                tri_b += 1
                    for p_v in (1, 2, 5):
                        n_total = p_v + 2 * m - 1
                        k_h = p_v + db + k + 1
                        # Compare against explicit degree sums for H_k = P_k (sum deg = 2(k-1))
                        e_h = k - 1
                        deg_v = p_v + db + k
                        d_v = (2 * e_h + k * (r + 1)) + (sigma_b + db * (k + 1)) + p_v
                        d_h = (2 * e_h + k * (db + 1)) + (db + 2 * tri_b + db * k) + p_v
                        u_v = Fraction((n_total + 1) * (deg_v + d_v) - (deg_v + 1) * (n_total - 1), deg_v + 1)
                        u_h = Fraction((n_total + 1) * (deg_v + d_h) - (deg_v + 1) * (k_h - 1), deg_v + 1)
                        gap = k_h * (u_v - u_h)
                        rhs = Fraction(
                            (n_total + 1) * (k * (r - db) + sigma_b - 2 * tri_b)
                            - k_h * (k + 2 * r - db - 2),
                            1,
                        )
                        slope_prime = (k - 2) * (r - db - 1) + (sigma_b - db - 2 * tri_b)
                        expanded = (
                            slope_prime * p_v
                            + (2 * k + 2 * r) * (k * (r - db) + sigma_b - 2 * tri_b)
                            - (db + k + 1) * (k + 2 * r - db - 2)
                        )
                        if gap != rhs or gap != expanded or gap <= 0 or slope_prime < 0:
                            raise RuntimeError("Heavy-rim bilateral immunity mismatch")
                        checks += 1

                # Test heavy apex B_r-invariance on P_k endpoints and interior
                for delta, sigma_n in ((1, 2), (2, 3)):
                    tri_a = 0
                    for p_a in (1, 2, 5):
                        n_total = p_a + 2 * m - 1
                        k_h = p_a + delta + r + 1
                        deg_v = delta + r + p_a
                        sum_deg_b = sum(len(adj_b[i]) for i in range(r))
                        d_v = (sigma_n + delta * (r + 1)) + (sum_deg_b + r * (k + 1)) + p_a
                        d_h = (delta * (r + 1) + 2 * tri_a) + (sum_deg_b + r * (delta + 1)) + p_a
                        u_v = Fraction((n_total + 1) * (deg_v + d_v) - (deg_v + 1) * (n_total - 1), deg_v + 1)
                        u_h = Fraction((n_total + 1) * (deg_v + d_h) - (deg_v + 1) * (k_h - 1), deg_v + 1)
                        gap = k_h * (u_v - u_h)
                        rhs = Fraction(
                            (n_total + 1) * (sigma_n - 2 * tri_a + r * (k - delta))
                            - k_h * (2 * k + r - delta - 2),
                            1,
                        )
                        if gap != rhs or gap <= 0:
                            raise RuntimeError("Heavy-apex B_r-invariance mismatch")
                        checks += 1
    return checks


def verify_instances_and_negative_controls():
    c4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    c4_e = c4 + [(0, 2)]
    k4 = c4_e + [(1, 3)]
    expected = [
        (3, [(0, 1), (1, 2)], 4, c4_e, 1, 1, [7]),
        (3, [(0, 1), (1, 2)], 4, k4, 1, 1, [7]),
        (4, [(0, 1), (1, 2), (2, 3)], 4, c4_e, 1, 1, [8]),
        (4, [(0, 1), (0, 2)], 4, c4_e, 1, 1, [8]),
    ]
    inst_checks = 0
    for k, eh, r, eb, exp_w, exp_s, exp_sz in expected:
        n_total, adj = build_join_all_p1(k, eh, r, eb)
        wb, sb, sizes = check_sc_grand(n_total, adj)
        if wb != exp_w or sb != exp_s or sizes != exp_sz:
            raise RuntimeError("Exhaustive SC(G) mismatch")
        inst_checks += 1

    # Negative controls:
    # 1. k=15, r=4, delta=11, N=38: C_4 (q=0) gives +58 > 0, whereas C_4+e (q=1) gives -20 < 0
    g_q0 = 39 * (121 + 55 + 18 - 60) - 16 * 17 * 19
    g_q1 = 39 * (121 + 55 + 18 - 60 - 2) - 16 * 17 * 19
    g_q1_d12 = 39 * (144 + 60 + 18 - 60 - 2) - 17 * 18 * 19
    if g_q0 != 58 or g_q1 != -20 or g_q1_d12 != 426:
        raise RuntimeError("Negative control 1 failed")

    # 2. k=10, r=4, delta=9, N=28: C_4+e (q=1) gives +18 > 0, whereas K_4 (q=2) gives -40 < 0
    g_10_q1 = 29 * (81 + 45 + 18 - 40 - 2) - 14 * 15 * 14
    g_10_q2 = 29 * (81 + 45 + 18 - 40 - 4) - 14 * 15 * 14
    if g_10_q1 != 18 or g_10_q2 != -40:
        raise RuntimeError("Negative control 2 failed")

    return inst_checks, 2


def main():
    g1 = verify_naked_core_general_rim()
    g2 = verify_bilateral_local_star_immunity()
    inst, neg = verify_instances_and_negative_controls()
    total_grid = g1 + g2
    print(
        f"GRID_CHECKS={total_grid} INSTANCE_CHECKS={inst} NEG_CONTROLS={neg} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
