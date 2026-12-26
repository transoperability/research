from collections import deque
from fractions import Fraction


def build_path_cycle_all_p1(k, r):
    m = k + r
    n_total = 2 * m
    adj = [set() for _ in range(n_total)]
    for i in range(k - 1):
        adj[i].add(i + 1)
        adj[i + 1].add(i)
    for i in range(r):
        u = k + i
        v = k + ((i + 1) % r)
        adj[u].add(v)
        adj[v].add(u)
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


def verify_path_and_general_hub_grid():
    checks = 0
    # 1. Path-apex wheel P_k + C_r identities and r* = 2k+3 for k >= 4
    for k in range(3, 19):
        r_end_star = None
        r_near_star = None
        r_deep_star = None
        for r in range(3, 45):
            m = k + r
            for ell in (1, 2, 3):
                n_total = (ell + 1) * m
                # Endpoint apex (deg_H = 1, neighbor deg_H = 2)
                d_end_c = r + 1
                sum_end_c = (r + 2) + r * (k + 2)
                v_end_c = (n_total + 1) * d_end_c - (m - 1)
                v_near_c = (n_total + 1) * (r + 2) - (m - 1)
                v_rim_c = (n_total + 1) * (k + 2) - (m - 1)
                u_end_c = Fraction(v_end_c + v_near_c + r * v_rim_c, d_end_c + 1)

                v_end_m = (n_total + 1) * (d_end_c + 1) - (2 * m - 1)
                v_near_m = (n_total + 1) * (r + 3) - (2 * m - 1)
                v_rim_m = (n_total + 1) * (k + 3) - (2 * m - 1)
                v_pen_m = (n_total + 1) - (2 * m - 1)
                u_end_m = Fraction(
                    v_end_m + v_near_m + r * v_rim_m + v_pen_m, d_end_c + 2
                )

                lhs_end = (r + 2) * (r + 3) * (u_end_m - u_end_c)
                rhs_end = Fraction(
                    (n_total + 1) * (r * r - (k - 1) * r + 3)
                    - (r + 2) * (r + 3) * m,
                    1,
                )
                if lhs_end != rhs_end:
                    raise RuntimeError("P_k endpoint gap mismatch")

                # Near-endpoint interior apex (deg_H = 2, sigma_N = 2 if k==3 else 3)
                sigma_near = 2 if k == 3 else 3
                d_near_c = r + 2
                sum_near_c = sigma_near + 2 * r + r * (k + 2)
                lhs_near_num = (n_total + 1) * (
                    r * r - (k - 2) * r + 10 - sigma_near
                ) - (r + 3) * (r + 4) * m
                # Direct payoff check
                v_deep_c = (n_total + 1) * (r + 2) - (m - 1)
                nbr_sum_c = (2 * v_end_c) if k == 3 else (v_end_c + v_deep_c)
                u_near_c = Fraction(
                    v_near_c + nbr_sum_c + r * v_rim_c, d_near_c + 1
                )
                v_deep_m = (n_total + 1) * (r + 3) - (2 * m - 1)
                nbr_sum_m = (2 * v_end_m) if k == 3 else (v_end_m + v_deep_m)
                u_near_m = Fraction(
                    v_near_m + nbr_sum_m + r * v_rim_m + v_pen_m, d_near_c + 2
                )
                if (r + 3) * (r + 4) * (u_near_m - u_near_c) != Fraction(
                    lhs_near_num, 1
                ):
                    raise RuntimeError("P_k near-interior gap mismatch")

                # Deep interior apex (k >= 5, sigma_N = 4)
                if k >= 5:
                    u_deep_c = Fraction(
                        v_deep_c + 2 * v_deep_c + r * v_rim_c, d_near_c + 1
                    )
                    u_deep_m = Fraction(
                        v_deep_m + 2 * v_deep_m + r * v_rim_m + v_pen_m,
                        d_near_c + 2,
                    )
                    rhs_deep = Fraction(
                        (n_total + 1) * (r * r - (k - 2) * r + 6)
                        - (r + 3) * (r + 4) * m,
                        1,
                    )
                    if (r + 3) * (r + 4) * (u_deep_m - u_deep_c) != rhs_deep:
                        raise RuntimeError("P_k deep-interior gap mismatch")
                    checks += 1

                checks += 2

            # Minimal order N=2m thresholds
            p_end = (2 * m + 1) * (r * r - (k - 1) * r + 3) - (r + 2) * (
                r + 3
            ) * m
            if r_end_star is None and p_end > 0:
                r_end_star = r
            sigma_near = 2 if k == 3 else 3
            p_near = (2 * m + 1) * (r * r - (k - 2) * r + 10 - sigma_near) - (
                r + 3
            ) * (r + 4) * m
            if r_near_star is None and p_near > 0:
                r_near_star = r
            if k >= 5:
                p_deep = (2 * m + 1) * (r * r - (k - 2) * r + 6) - (r + 3) * (
                    r + 4
                ) * m
                if r_deep_star is None and p_deep > 0:
                    r_deep_star = r

        if k >= 4 and (r_end_star != 2 * k + 3 or r_near_star != 2 * k + 3):
            raise RuntimeError("P_k threshold mismatch")
        if k >= 5 and r_deep_star != 2 * k + 3:
            raise RuntimeError("P_k deep threshold mismatch")
        checks += 1

    # 2. General apex graph H_k hub-degree threshold delta_min(k) at r=3, N=2m
    expected_dmin = {
        8: 7,
        9: 8,
        10: 8,
        11: 9,
        12: 9,
        13: 9,
        14: 10,
        15: 10,
        16: 10,
        17: 11,
        18: 11,
        19: 11,
        20: 12,
    }
    for k in range(3, 21):
        d_min = None
        for delta in range(1, k):
            val = (2 * k + 7) * (
                delta * delta + 4 * delta + 11 - 3 * k
            ) - (delta + 4) * (delta + 5) * (k + 3)
            if val > 0:
                d_min = delta
                break
            checks += 1
        if k <= 7 and d_min is not None:
            raise RuntimeError("k <= 7 should have no r=3 hub veto")
        if k >= 8 and d_min != expected_dmin[k]:
            raise RuntimeError(f"delta_min mismatch at k={k}: {d_min}")
        checks += 1

    return checks


def verify_universal_heavy_apex_grid():
    checks = 0
    # Test on P_k (non-regular, degree heterogeneity) and K_{1,d} U (k-1-d)K_1
    for k in range(3, 12):
        adj_h = [set() for _ in range(k)]
        for i in range(k - 1):
            adj_h[i].add(i + 1)
            adj_h[i + 1].add(i)
        for a0 in range(k):
            delta = len(adj_h[a0])
            sigma_n = sum(len(adj_h[b]) for b in adj_h[a0])
            tri_0 = 0
            for r in range(3, 11):
                m = k + r
                for p in (1, 2, 5):
                    n_total = p + 2 * m - 1
                    deg_v = delta + r + p
                    d_v = sigma_n + delta * (r + 1) + r * (k + 3) + p
                    d_h = delta * (r + 1) + 2 * tri_0 + r * (delta + 3) + p
                    k_h = p + delta + r + 1
                    u_v = Fraction(
                        (n_total + 1) * (deg_v + d_v)
                        - (deg_v + 1) * (n_total - 1),
                        deg_v + 1,
                    )
                    u_h = Fraction(
                        (n_total + 1) * (deg_v + d_h)
                        - (deg_v + 1) * (k_h - 1),
                        deg_v + 1,
                    )
                    gap = k_h * (u_v - u_h)
                    rhs = Fraction(
                        (n_total + 1) * (sigma_n - 2 * tri_0 + r * (k - delta))
                        - k_h * (2 * k + r - delta - 2),
                        1,
                    )
                    slope = (k - delta - 1) * (r - 2) + (
                        sigma_n - delta - 2 * tri_0
                    )
                    if gap != rhs or gap <= 0 or slope < 0:
                        raise RuntimeError("Universal heavy-apex mismatch")
                    checks += 1
    return checks


def verify_instances_and_negative_controls():
    expected = [
        (3, 3, 1, 1, [6]),
        (4, 3, 1, 1, [7]),
        (4, 4, 1, 1, [8]),
        (5, 3, 1, 1, [8]),
        (5, 4, 1, 1, [9]),
    ]
    inst_checks = 0
    for k, r, exp_weak, exp_strict, exp_sizes in expected:
        n_total, adj = build_path_cycle_all_p1(k, r)
        weak_b, strict_b, sizes = check_sc_grand(n_total, adj)
        if weak_b != exp_weak or strict_b != exp_strict or sizes != exp_sizes:
            raise RuntimeError(
                f"SC(G) mismatch for P_{k}+C_{r}: got {(weak_b, strict_b, sizes)}"
            )
        inst_checks += 1

    # Negative controls:
    # 1. At k=10, delta=7 gives negative P_hub_max (-61 < 0) while delta=8 gives +51 > 0
    p_10_7 = 27 * (49 + 28 + 11 - 30) - 11 * 12 * 13
    p_10_8 = 27 * (64 + 32 + 11 - 30) - 12 * 13 * 13
    if p_10_7 >= 0 or p_10_8 <= 0:
        raise RuntimeError("Negative control 1 failed")

    # 2. P_5 + C_3 has no r=3 veto (collapses), unlike K_{1,7}+C_3 at k=8
    p_path_5_3 = 17 * (9 - 3 * 3 + 6) - 6 * 7 * 8
    if p_path_5_3 >= 0:
        raise RuntimeError("Negative control 2 failed")

    return inst_checks, 2


def main():
    g1 = verify_path_and_general_hub_grid()
    g2 = verify_universal_heavy_apex_grid()
    inst, neg = verify_instances_and_negative_controls()
    total_grid = g1 + g2
    print(
        f"GRID_CHECKS={total_grid} INSTANCE_CHECKS={inst} NEG_CONTROLS={neg} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
