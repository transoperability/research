#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ6:
Ancilla-Free Single-Edge Fault Detours on the Center Row of 2D Grids G_{r x c}
with Exact Logarithmic Penalty and Left/Right Midpoint Asymmetry.

Strict rules:
- stdlib `sys` only
- zero floating-point operations
- zero divisions (//, /, %)
- zero `assert` statements
- dual-mode verification (-B vs -O)
- `--negative` control exits with non-zero status (1)
"""
import sys


def bit_length_int(x):
    n = 0
    v = x
    while v > 0:
        v >>= 1
        n += 1
    return n


def ceil_log2(m):
    if m <= 1:
        return 0
    return bit_length_int(m - 1)


def is_bit_set(x, bit):
    return (x >> bit) & 1


def midpoint_conjugation_layers(a, b):
    L = b - a
    half_minus_1 = (L - 1) >> 1
    M = a + half_minus_1
    left_len = M - a
    right_len = b - (M + 1)
    max_len = left_len if left_len >= right_len else right_len
    pre_layers = []
    for step in range(max_len):
        layer = []
        if step < left_len:
            layer.append(a + step)
        if step < right_len:
            layer.append(b - 1 - step)
        pre_layers.append(layer)
    post_layers = []
    for step in range(max_len - 1, -1, -1):
        post_layers.append(list(pre_layers[step]))
    return pre_layers, M, post_layers


def build_centered_tree_layers(m):
    d = ceil_log2(m)
    s = 1 << (d - 1)
    layers = [[(d - 1, s, s - 1)]]
    active_L = [0] * m
    active_L[s - 1] = 1
    active_R = [0] * m
    active_R[s] = 1
    for t in range(1, d):
        ell = d - 1 - t
        mask = 1 << ell
        layer = []
        new_L = []
        new_R = []
        for u in range(s):
            if active_L[u]:
                v = u ^ mask
                if v < s and not active_L[v]:
                    layer.append((ell, u, v))
                    new_L.append(v)
        for u in range(s, m):
            if active_R[u]:
                v = u ^ mask
                if v >= s and v < m and not active_R[v]:
                    layer.append((ell, u, v))
                    new_R.append(v)
        for v in new_L:
            active_L[v] = 1
        for v in new_R:
            active_R[v] = 1
        layers.append(layer)
    return d, s, layers


def compile_1d_centered_midpoint(m):
    d, s, layers = build_centered_tree_layers(m)
    compiled_layers = []
    total_depth = 0
    total_swaps = 0
    total_cswaps = 0
    for edges in layers:
        intervals = []
        compiled = []
        max_pre = 0
        for (ell, u, v) in edges:
            a = u if u < v else v
            b = v if v > u else u
            intervals.append((a, b))
            pre, M, post = midpoint_conjugation_layers(a, b)
            if len(pre) > max_pre:
                max_pre = len(pre)
            compiled.append((ell, is_bit_set(u, ell), pre, M, post))
        intervals.sort()
        for idx in range(len(intervals) - 1):
            if intervals[idx][1] >= intervals[idx + 1][0]:
                return False, d, s, 0, 0, 0, None
        pre_l = [[] for _ in range(max_pre)]
        post_l = [[] for _ in range(max_pre)]
        ctrl_l = []
        for (ell, u_bit, pre, M, post) in compiled:
            k = len(pre)
            offset = max_pre - k
            for step in range(k):
                pre_l[offset + step].extend(pre[step])
                post_l[step].extend(post[step])
            ctrl_l.append((ell, u_bit, M))
        compiled_layers.append((pre_l, ctrl_l, post_l))
        total_depth += len(pre_l) + 1 + len(post_l)
        for lyr in pre_l:
            total_swaps += len(lyr)
        for lyr in post_l:
            total_swaps += len(lyr)
        total_swaps += len(ctrl_l)
        total_cswaps += len(ctrl_l)
    return True, d, s, total_depth, total_swaps, total_cswaps, compiled_layers


def compute_edge_multiplicities(r, layers):
    counts = [0] * (r - 1)
    for (pre_l, ctrl_l, post_l) in layers:
        for lyr in pre_l:
            for e in lyr:
                counts[e] += 1
        for (_, _, M) in ctrl_l:
            counts[M] += 1
        for lyr in post_l:
            for e in lyr:
                counts[e] += 1
    return counts


def apply_detour_stage1_layer(grid, r, c, sy, swaps, fault_u, allow_fault=False):
    """
    Apply a parallel horizontal swap layer on row y = sy.
    If fault_u is in swaps, execute the 1-plaquette detour via row y = sy - 1:
      Pre (depth +1, swaps +2): swap (fault_u, sy)<->(fault_u, sy-1) and (fault_u+1, sy)<->(fault_u+1, sy-1)
      Mid (same depth slot):    swap (fault_u, sy-1)<->(fault_u+1, sy-1)
      Post (depth +1, swaps +2): unswap both vertical edges.
    Returns (ok, used_depth, used_swaps, touched_fault).
    """
    used = [0] * r
    for u in swaps:
        if u < 0 or u + 1 >= r or used[u] or used[u + 1]:
            return False, 0, 0, False
        used[u] = 1
        used[u + 1] = 1

    if fault_u in swaps and not allow_fault:
        # 1. Non-fault horizontal swaps execute in parallel with the vertical pre-layer
        def do_swap(p1, p2):
            tmp = grid[p1]
            grid[p1] = grid[p2]
            grid[p2] = tmp

        A = fault_u * c + sy
        B = (fault_u + 1) * c + sy
        C = fault_u * c + (sy - 1)
        D = (fault_u + 1) * c + (sy - 1)

        # Pre: both vertical edges in parallel (2 swaps)
        do_swap(A, C)
        do_swap(B, D)
        # Mid: bottom horizontal edge (C, D) in parallel with all other intact row swaps
        do_swap(C, D)
        for u in swaps:
            if u != fault_u:
                do_swap(u * c + sy, (u + 1) * c + sy)
        # Post: unswap both vertical edges in parallel (2 swaps)
        do_swap(A, C)
        do_swap(B, D)
        return True, 3, len(swaps) + 4, False
    else:
        touched = (fault_u in swaps)
        for u in swaps:
            p1 = u * c + sy
            p2 = (u + 1) * c + sy
            tmp = grid[p1]
            grid[p1] = grid[p2]
            grid[p2] = tmp
        return True, 1, len(swaps), touched


def apply_1d_vertical_layer(grid, r, c, x, swaps):
    used = [0] * c
    for y in swaps:
        if y < 0 or y + 1 >= c or used[y] or used[y + 1]:
            return False
        used[y] = 1
        used[y + 1] = 1
    for y in swaps:
        p1 = x * c + y
        p2 = x * c + (y + 1)
        tmp = grid[p1]
        grid[p1] = grid[p2]
        grid[p2] = tmp
    return True


def simulate_faulty_grid_move(r, c, sx, sy, st1, st2, fault_u, jx, jy, allow_fault=False):
    m = r * c
    s_idx = sx * c + sy
    t_idx = jx * c + jy
    grid = list(range(m))
    tot_depth = 0
    tot_swaps = 0
    tot_cswaps = 0
    any_fault_touched = False

    # Stage 1 with 1-plaquette detour on fault_u
    for (pre_l, ctrl_l, post_l) in st1:
        for lyr in pre_l:
            ok, dep, sw, tf = apply_detour_stage1_layer(grid, r, c, sy, lyr, fault_u, allow_fault=allow_fault)
            if not ok:
                return False, 0, 0, 0, True
            tot_depth += dep
            tot_swaps += sw
            if tf:
                any_fault_touched = True
        active_c = []
        for (ell, u_bit, M) in ctrl_l:
            if is_bit_set(jx, ell) != u_bit:
                active_c.append(M)
        # Active ctrl layer depth accounts for worst-case active fault_u
        ok, dep, sw, tf = apply_detour_stage1_layer(grid, r, c, sy, active_c, fault_u, allow_fault=allow_fault)
        if not ok:
            return False, 0, 0, 0, True
        tot_depth += dep
        tot_swaps += sw
        tot_cswaps += len(ctrl_l)
        if tf:
            any_fault_touched = True
        for lyr in post_l:
            ok, dep, sw, tf = apply_detour_stage1_layer(grid, r, c, sy, lyr, fault_u, allow_fault=allow_fault)
            if not ok:
                return False, 0, 0, 0, True
            tot_depth += dep
            tot_swaps += sw
            if tf:
                any_fault_touched = True

    # Verify detour vertices on row sy-1 are 100% restored identically after Stage 1
    for x in range(r):
        idx = x * c + (sy - 1)
        if grid[idx] != idx:
            return False, tot_depth, tot_swaps, tot_cswaps, any_fault_touched

    # Stage 2: all r vertical columns untouched by horizontal fault
    for (pre_l, ctrl_l, post_l) in st2:
        for lyr in pre_l:
            for x in range(r):
                if not apply_1d_vertical_layer(grid, r, c, x, lyr):
                    return False, 0, 0, 0, True
        active_c = []
        for (ell, u_bit, M) in ctrl_l:
            if is_bit_set(jy, ell) != u_bit:
                active_c.append(M)
        for x in range(r):
            if not apply_1d_vertical_layer(grid, r, c, x, active_c):
                return False, 0, 0, 0, True
        for lyr in post_l:
            for x in range(r):
                if not apply_1d_vertical_layer(grid, r, c, x, lyr):
                    return False, 0, 0, 0, True

    pos_s = -1
    for p in range(m):
        if grid[p] == s_idx:
            pos_s = p
            break
    ok_final = (pos_s == t_idx) and (not any_fault_touched)
    return ok_final, tot_depth, tot_swaps, tot_cswaps, any_fault_touched


def run_mode(negative=False):
    passed = 0
    failed = 0
    total_routes = 0

    def check(cond, msg):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print("FAIL:", msg)

    # 1. Exact edge multiplicity laws for r = 2^d (d = 1, 2, 3, 4, 5)
    for d in [1, 2, 3, 4, 5]:
        r = 1 << d
        ok, _, sx, dep, sw, cs, st1 = compile_1d_centered_midpoint(r)
        check(ok, "compile 1d r=" + str(r))
        counts = compute_edge_multiplicities(r, st1)
        tot_cnt = 0
        max_cnt = 0
        for v in counts:
            tot_cnt += v
            if v > max_cnt:
                max_cnt = v
        check(tot_cnt == sw, "sum(mu) == G_1D,ctr r=" + str(r))
        check(counts[sx - 1] == 1, "center edge mu == 1 r=" + str(r))
        if d >= 2:
            expected_max = (d << 1) - 3
            check(max_cnt == expected_max, "max mu == 2d-3 r=" + str(r))
            check(counts[sx - 2] == expected_max, "left neighbor unique max r=" + str(r))
        if d >= 3:
            expected_right = (d << 1) - 4
            check(counts[sx] == expected_right, "right neighbor == 2d-4 r=" + str(r))
            # Confirm strict uniqueness of left neighbor max
            max_ties = 0
            for v in counts:
                if v == max_cnt:
                    max_ties += 1
            check(max_ties == 1, "unique worst edge r=" + str(r))

    # 2. Full 2D faulty-edge detour simulation across power-of-two grids
    test_grids = [(4, 2), (4, 4), (8, 2), (8, 4)]
    for (r, c) in test_grids:
        ok1, d1, sx, dep1, sw1, cs1, st1 = compile_1d_centered_midpoint(r)
        ok2, d2, sy, dep2, sw2, cs2, st2 = compile_1d_centered_midpoint(c)
        check(ok1 and ok2, "compile grid " + str(r) + "x" + str(c))
        counts = compute_edge_multiplicities(r, st1)
        # Test every possible faulty horizontal edge u = 0..r-2 on center row y = sy
        for fault_u in range(r - 1):
            all_ok = True
            mu = counts[fault_u]
            # Check worst-case active route (all target bits force CSWAPs active)
            # Worst-case penalty: dD = 2*mu, dG = 4*mu
            for jx in range(r):
                for jy in range(c):
                    allow_f = (negative and r == 4 and c == 2 and fault_u == 1 and jx == 0 and jy == 0)
                    ok_r, dep_s1, sw_s1, cs_s1, tf = simulate_faulty_grid_move(
                        r, c, sx, sy, st1, st2, fault_u, jx, jy, allow_fault=allow_f
                    )
                    if not ok_r or tf:
                        all_ok = False
                    else:
                        total_routes += 1
                    # Verify per-route detour penalty is bounded by 2*mu depth and 4*mu swaps
                    if dep_s1 > dep1 + (mu << 1) or sw_s1 > sw1 + (mu << 2) or cs_s1 != cs1:
                        all_ok = False
            check(all_ok, "fault detour " + str(r) + "x" + str(c) + " u=" + str(fault_u))

    # 3. Verify exact summary table
    print("TABLE r,d,mu_ctr,mu_left,mu_right,dD_ctr,dG_ctr,dD_max,dG_max")
    for d in [1, 2, 3, 4, 5]:
        r = 1 << d
        _, _, sx, _, _, _, st1 = compile_1d_centered_midpoint(r)
        counts = compute_edge_multiplicities(r, st1)
        mu_ctr = counts[sx - 1]
        mu_left = counts[sx - 2] if d >= 2 else 0
        mu_right = counts[sx] if d >= 3 else 0
        max_mu = mu_left if d >= 2 else mu_ctr
        print(
            str(r) + "," + str(d) + "," + str(mu_ctr) + "," + str(mu_left) + "," + str(mu_right)
            + "," + str(mu_ctr << 1) + "," + str(mu_ctr << 2)
            + "," + str(max_mu << 1) + "," + str(max_mu << 2)
        )

    print("SUMMARY passed=" + str(passed) + " failed=" + str(failed) + " routes=" + str(total_routes))
    return 0 if failed == 0 else 1


def main():
    negative = ("--negative" in sys.argv)
    sys.exit(run_mode(negative=negative))


if __name__ == "__main__":
    main()
