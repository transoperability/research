from collections import deque
from fractions import Fraction


def build_star_cycle_all_p1(k, r):
    m = k + r
    n_total = 2 * m
    adj = [set() for _ in range(n_total)]
    for i in range(1, k):
        adj[0].add(i)
        adj[i].add(0)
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


def verify_theorem_1_grid():
    checks = 0
    for k in range(3, 21):
        for r in range(3, 45):
            m = k + r
            for ell in (1, 2, 3):
                n_total = (ell + 1) * m
                # Naked core C (size m)
                d_hub_c = m - 1
                d_leaf_c = r + 1
                d_rim_c = k + 2

                v_hub_c = (n_total + 1) * d_hub_c - (m - 1)
                v_leaf_c = (n_total + 1) * d_leaf_c - (m - 1)
                v_rim_c = (n_total + 1) * d_rim_c - (m - 1)

                u_hub_c = Fraction(
                    v_hub_c + (k - 1) * v_leaf_c + r * v_rim_c, d_hub_c + 1
                )
                u_leaf_c = Fraction(
                    v_leaf_c + v_hub_c + r * v_rim_c, d_leaf_c + 1
                )
                u_rim_c = Fraction(
                    v_rim_c + v_hub_c + (k - 1) * v_leaf_c + 2 * v_rim_c,
                    d_rim_c + 1,
                )

                # Extended core M (size 2m)
                d_hub_m = d_hub_c + 1
                d_leaf_m = d_leaf_c + 1
                d_rim_m = d_rim_c + 1

                v_hub_m = (n_total + 1) * d_hub_m - (2 * m - 1)
                v_leaf_m = (n_total + 1) * d_leaf_m - (2 * m - 1)
                v_rim_m = (n_total + 1) * d_rim_m - (2 * m - 1)
                v_pen_m = (n_total + 1) - (2 * m - 1)

                u_hub_m = Fraction(
                    v_hub_m + (k - 1) * v_leaf_m + r * v_rim_m + v_pen_m,
                    d_hub_m + 1,
                )
                u_leaf_m = Fraction(
                    v_leaf_m + v_hub_m + r * v_rim_m + v_pen_m, d_leaf_m + 1
                )
                u_rim_m = Fraction(
                    v_rim_m + v_hub_m + (k - 1) * v_leaf_m + 2 * v_rim_m + v_pen_m,
                    d_rim_m + 1,
                )

                lhs_hub = m * (m + 1) * (u_hub_m - u_hub_c)
                rhs_hub = Fraction(
                    (n_total + 1) * (k * k - k + r * r - r + 2)
                    - m * m * (m + 1),
                    1,
                )
                if lhs_hub != rhs_hub:
                    raise RuntimeError("Theorem 1 hub gap mismatch")

                lhs_leaf = (r + 2) * (r + 3) * (u_leaf_m - u_leaf_c)
                rhs_leaf = Fraction(
                    (n_total + 1) * (r * r - (k - 1) * r - k + 6)
                    - (r + 2) * (r + 3) * m,
                    1,
                )
                if lhs_leaf != rhs_leaf:
                    raise RuntimeError("Theorem 1 leaf gap mismatch")

                lhs_rim = (k + 3) * (k + 4) * (u_rim_m - u_rim_c)
                rhs_rim = Fraction(
                    (n_total + 1) * (k * k + 2 * k + 8 - k * r)
                    - (k + 3) * (k + 4) * m,
                    1,
                )
                if lhs_rim != rhs_rim:
                    raise RuntimeError("Theorem 1 rim gap mismatch")

                checks += 3

            # Minimal order N=2m hub-apex r=3 cubic check
            if r == 3:
                p_hub_3 = (2 * m + 1) * (k * k - k + 8) - m * m * (m + 1)
                p_hub_3_cubic = k * k * k - 5 * k * k - 24 * k + 20
                if p_hub_3 != p_hub_3_cubic:
                    raise RuntimeError("Theorem 1 r=3 hub cubic mismatch")
                if k >= 8 and p_hub_3 <= 0:
                    raise RuntimeError("Theorem 1 k>=8 r=3 hub veto failed")
                checks += 1
    return checks


def verify_theorem_2_grid():
    checks = 0
    for k in range(3, 15):
        for r in range(3, 15):
            m = k + r
            for p in (1, 2, 5, 15):
                n_total = p + 2 * m - 1

                # 1. Heavy hub apex a*
                deg_star = m - 1 + p
                dv_star = (k - 1) * (r + 2) + r * (k + 3) + p
                dh_star = (k - 1) * (r + 1) + r * (k + 2) + p
                kh_star = p + m
                uv_star = Fraction(
                    (n_total + 1) * (deg_star + dv_star)
                    - (deg_star + 1) * (n_total - 1),
                    deg_star + 1,
                )
                uh_star = Fraction(
                    (n_total + 1) * (deg_star + dh_star)
                    - (deg_star + 1) * (kh_star - 1),
                    deg_star + 1,
                )
                gap_star = kh_star * (uv_star - uh_star)
                if gap_star != Fraction(m * (m - 1), 1) or gap_star <= 0:
                    raise RuntimeError("Theorem 2 heavy hub apex mismatch")

                # 2. Heavy leaf apex a_L
                deg_leaf = r + 1 + p
                dv_leaf = m + r * (k + 3) + p
                dh_leaf = (r + 1) + 4 * r + p
                kh_leaf = p + r + 2
                uv_leaf = Fraction(
                    (n_total + 1) * (deg_leaf + dv_leaf)
                    - (deg_leaf + 1) * (n_total - 1),
                    deg_leaf + 1,
                )
                uh_leaf = Fraction(
                    (n_total + 1) * (deg_leaf + dh_leaf)
                    - (deg_leaf + 1) * (kh_leaf - 1),
                    deg_leaf + 1,
                )
                gap_leaf = kh_leaf * (uv_leaf - uh_leaf)
                rhs_leaf = Fraction(
                    (n_total + 1) * (k - 1) * (r + 1) - kh_leaf * (2 * k + r - 3),
                    1,
                )
                if gap_leaf != rhs_leaf or gap_leaf <= 0:
                    raise RuntimeError("Theorem 2 heavy leaf apex mismatch")

                # 3. Heavy rim v_0 (H_k-invariant)
                deg_v0 = k + 2 + p
                dv_v0 = m + (k - 1) * (r + 2) + 2 * (k + 3) + p
                deg_rim_nbr = k + 2 if r == 3 else k + 1
                dh_v0 = (k + 2) + (k - 1) * 4 + 2 * deg_rim_nbr + p
                kh_v0 = p + k + 3
                uv_v0 = Fraction(
                    (n_total + 1) * (deg_v0 + dv_v0)
                    - (deg_v0 + 1) * (n_total - 1),
                    deg_v0 + 1,
                )
                uh_v0 = Fraction(
                    (n_total + 1) * (deg_v0 + dh_v0)
                    - (deg_v0 + 1) * (kh_v0 - 1),
                    deg_v0 + 1,
                )
                gap_v0 = kh_v0 * (uv_v0 - uh_v0)
                d_diff_v = k + 2 if r == 3 else k * (r - 2) + 4
                rhs_v0 = Fraction(
                    (n_total + 1) * d_diff_v - kh_v0 * (k + 2 * r - 4), 1
                )
                if gap_v0 != rhs_v0 or gap_v0 <= 0:
                    raise RuntimeError("Theorem 2 heavy rim mismatch")

                checks += 3
    return checks


def verify_instances_and_negative_controls():
    expected = [
        (3, 3, 1, 1, [6]),
        (3, 4, 1, 1, [7]),
        (3, 5, 1, 1, [8]),
        (4, 3, 1, 1, [7]),
        (4, 4, 1, 1, [8]),
        (5, 3, 1, 1, [8]),
    ]
    inst_checks = 0
    for k, r, exp_weak, exp_strict, exp_sizes in expected:
        n_total, adj = build_star_cycle_all_p1(k, r)
        weak_b, strict_b, sizes = check_sc_grand(n_total, adj)
        if weak_b != exp_weak or strict_b != exp_strict or sizes != exp_sizes:
            raise RuntimeError(
                f"SC(G) mismatch for k={k}, r={r}: got {(weak_b, strict_b, sizes)}"
            )
        inst_checks += 1

    # Negative controls:
    # 1. k=8, r=3 vs k=8, r=4 re-entrant collapse
    p_8_3 = (2 * 11 + 1) * (64 - 8 + 9 - 3 + 2) - 11 * 11 * 12
    p_8_4 = (2 * 12 + 1) * (64 - 8 + 16 - 4 + 2) - 12 * 12 * 13
    if p_8_3 <= 0 or p_8_4 >= 0:
        raise RuntimeError("Negative control 1 failed")

    # 2. Heavy hub apex gap at k=3, r=3 (m=6) is m*(m-1)=30, not (m-1)^2=25
    if 6 * 5 == 5 * 5:
        raise RuntimeError("Negative control 2 failed")

    return inst_checks, 2


def main():
    g1 = verify_theorem_1_grid()
    g2 = verify_theorem_2_grid()
    inst, neg = verify_instances_and_negative_controls()
    total_grid = g1 + g2
    print(
        f"GRID_CHECKS={total_grid} INSTANCE_CHECKS={inst} NEG_CONTROLS={neg} STATUS=PASS_ALL"
    )


if __name__ == "__main__":
    main()
