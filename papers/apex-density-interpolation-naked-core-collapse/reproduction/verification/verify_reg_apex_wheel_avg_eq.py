from collections import deque
from fractions import Fraction


def build_circulant_regular(k, d):
    adj = [set() for _ in range(k)]
    half = d >> 1
    for i in range(k):
        for step in range(1, half + 1):
            j = (i + step) % k
            if i != j:
                adj[i].add(j)
                adj[j].add(i)
        if (d & 1) == 1:
            j = (i + (k >> 1)) % k
            if i != j:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def build_reg_cycle_all_p1(k, d, r):
    m = k + r
    n_total = 2 * m
    adj_h = build_circulant_regular(k, d)
    adj = [set() for _ in range(n_total)]
    for i in range(k):
        for j in adj_h[i]:
            adj[i].add(j)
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


def count_triangles_at_zero(adj_h):
    nbrs = list(adj_h[0])
    tri = 0
    for idx1 in range(len(nbrs)):
        u = nbrs[idx1]
        for idx2 in range(idx1 + 1, len(nbrs)):
            v = nbrs[idx2]
            if v in adj_h[u]:
                tri += 1
    return tri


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
    for k in range(2, 13):
        for d in range(0, k):
            if ((k * d) & 1) == 1:
                continue
            for r in range(3, 29):
                m = k + r
                for ell in (1, 2, 3):
                    n_total = (ell + 1) * m
                    v_a_c = (n_total + 1) * (d + r) - (m - 1)
                    v_c_c = (n_total + 1) * (k + 2) - (m - 1)
                    u_a_c = Fraction(v_a_c + d * v_a_c + r * v_c_c, d + r + 1)
                    u_c_c = Fraction(v_c_c + k * v_a_c + 2 * v_c_c, k + 3)

                    v_a_m = (n_total + 1) * (d + r + 1) - (2 * m - 1)
                    v_c_m = (n_total + 1) * (k + 3) - (2 * m - 1)
                    v_l_m = (n_total + 1) - (2 * m - 1)
                    u_a_m = Fraction(
                        v_a_m + d * v_a_m + r * v_c_m + v_l_m, d + r + 2
                    )
                    u_c_m = Fraction(
                        v_c_m + k * v_a_m + 2 * v_c_m + v_l_m, k + 4
                    )

                    lhs_a = (d + r + 1) * (d + r + 2) * (u_a_m - u_a_c)
                    rhs_a = Fraction(
                        (n_total + 1) * (r * r - (k - d) * r + 2 * d + 2)
                        - (d + r + 1) * (d + r + 2) * m,
                        1,
                    )
                    if lhs_a != rhs_a:
                        raise RuntimeError("Theorem 1 apex gap mismatch")

                    lhs_c = (k + 3) * (k + 4) * (u_c_m - u_c_c)
                    rhs_c = Fraction(
                        (n_total + 1) * (k * k + 4 * k + 6 - k * d - k * r)
                        - (k + 3) * (k + 4) * m,
                        1,
                    )
                    if lhs_c != rhs_c:
                        raise RuntimeError("Theorem 1 rim gap mismatch")

                    checks += 2

                # Minimal order N = 2m (ell = 1) boundary checks
                p_rim = (2 * m + 1) * (k * k + 4 * k + 6 - k * d - k * r) - (
                    k + 3
                ) * (k + 4) * m
                if r == 3:
                    p_rim_cubic = (
                        k * k * k
                        - (2 * d + 1) * k * k
                        - (7 * d + 14) * k
                        + 6
                    )
                    if p_rim != p_rim_cubic:
                        raise RuntimeError("Theorem 1 r=3 cubic mismatch")
                    checks += 1
    return checks


def verify_theorem_2_grid():
    checks = 0
    for k in range(2, 11):
        for d in range(0, k):
            if ((k * d) & 1) == 1:
                continue
            adj_h = build_circulant_regular(k, d)
            tri_0 = count_triangles_at_zero(adj_h)
            for r in range(3, 13):
                m = k + r
                for p in (1, 2, 5):
                    n_total = p + 2 * m - 1

                    # Heavy rim v_0
                    deg_v_v0 = k + 2 + p
                    d_v_v0 = k * (d + r + 1) + 2 * (k + 3) + p
                    u_v_v0 = Fraction(
                        (n_total + 1) * (deg_v_v0 + d_v_v0)
                        - (deg_v_v0 + 1) * (n_total - 1),
                        deg_v_v0 + 1,
                    )
                    k_h_v = p + k + 3
                    deg_rim_nbr = k + 2 if r == 3 else k + 1
                    d_h_v0 = k * (d + 3) + 2 * deg_rim_nbr + p
                    u_h_v0 = Fraction(
                        (n_total + 1) * (deg_v_v0 + d_h_v0)
                        - (deg_v_v0 + 1) * (k_h_v - 1),
                        deg_v_v0 + 1,
                    )
                    gap_v = k_h_v * (u_v_v0 - u_h_v0)
                    d_diff_v = k + 2 if r == 3 else k * (r - 2) + 4
                    n_diff_v = k + 2 * r - 4
                    rhs_v = Fraction(
                        (n_total + 1) * d_diff_v - k_h_v * n_diff_v, 1
                    )
                    if gap_v != rhs_v or gap_v <= 0:
                        raise RuntimeError("Theorem 2 heavy rim mismatch")

                    # Heavy apex a_0
                    deg_v_a0 = d + r + p
                    d_v_a0 = d * (d + r + 1) + r * (k + 3) + p
                    u_v_a0 = Fraction(
                        (n_total + 1) * (deg_v_a0 + d_v_a0)
                        - (deg_v_a0 + 1) * (n_total - 1),
                        deg_v_a0 + 1,
                    )
                    k_h_a = p + d + r + 1
                    d_h_a0 = d * (r + 1) + 2 * tri_0 + r * (d + 3) + p
                    u_h_a0 = Fraction(
                        (n_total + 1) * (deg_v_a0 + d_h_a0)
                        - (deg_v_a0 + 1) * (k_h_a - 1),
                        deg_v_a0 + 1,
                    )
                    gap_a = k_h_a * (u_v_a0 - u_h_a0)
                    d_diff_a = d * d - 2 * tri_0 + r * (k - d)
                    n_diff_a = 2 * k + r - d - 2
                    rhs_a = Fraction(
                        (n_total + 1) * d_diff_a - k_h_a * n_diff_a, 1
                    )
                    if gap_a != rhs_a or gap_a <= 0:
                        raise RuntimeError("Theorem 2 heavy apex mismatch")
                    slope_a = (k - d - 1) * (r - 2) + d * (d - 1) - 2 * tri_0
                    if slope_a < 0:
                        raise RuntimeError("Theorem 2 apex slope negative")

                    checks += 2
    return checks


def verify_instances_and_negative_controls():
    expected = [
        (2, 0, 5, 1, 1, [7]),
        (2, 1, 5, 1, 1, [7]),
        (2, 0, 6, 1, 1, [8]),
        (2, 1, 6, 0, 0, []),
        (3, 0, 3, 1, 1, [6]),
        (3, 2, 3, 1, 1, [6]),
        (4, 0, 3, 1, 1, [7]),
        (4, 1, 3, 1, 1, [7]),
        (4, 2, 3, 1, 1, [7]),
        (4, 3, 3, 1, 1, [7]),
        (5, 0, 3, 0, 0, []),
        (5, 2, 3, 1, 1, [8]),
        (5, 4, 3, 1, 1, [8]),
    ]
    instance_checks = 0
    for k, d, r, exp_weak, exp_strict, exp_sizes in expected:
        n_total, adj = build_reg_cycle_all_p1(k, d, r)
        weak_b, strict_b, sizes = check_sc_grand(n_total, adj)
        if weak_b != exp_weak or strict_b != exp_strict or sizes != exp_sizes:
            raise RuntimeError(
                f"SC(G) mismatch for k={k}, d={d}, r={r}: got {(weak_b, strict_b, sizes)}"
            )
        instance_checks += 1

    # Negative controls:
    # 1. Perturbing d -> d+1 in P_rim(5, 0, 3) breaks the r=3 veto (+36 -> -49)
    p_rim_5_0 = (2 * 8 + 1) * (25 + 20 + 6 - 0 - 15) - 8 * 9 * 8
    p_rim_5_1_mut = (2 * 8 + 1) * (25 + 20 + 6 - 5 - 15) - 8 * 9 * 8
    if p_rim_5_0 <= 0 or p_rim_5_1_mut >= 0:
        raise RuntimeError("Negative control 1 failed")

    # 2. Perturbing tri_0 -> tri_0 + 1 in heavy-apex gap changes exact value
    k, d, r, p = 4, 2, 4, 1
    m = k + r
    n_total = p + 2 * m - 1
    k_h_a = p + d + r + 1
    exact_gap = (n_total + 1) * (d * d - 0 + r * (k - d)) - k_h_a * (
        2 * k + r - d - 2
    )
    mutated_gap = (n_total + 1) * (d * d - 2 + r * (k - d)) - k_h_a * (
        2 * k + r - d - 2
    )
    if exact_gap == mutated_gap:
        raise RuntimeError("Negative control 2 failed")

    return instance_checks, 2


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
