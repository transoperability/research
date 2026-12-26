#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ3:
Two-Stage Row-then-Column Midpoint-Conjugation Compilation of Move_{r*c}
on 2D Grid Routing Graphs G_{r x c}.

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


def build_trimmed_hypercube_layers(m):
    d = ceil_log2(m)
    s = m - 1
    active = [0] * m
    active[s] = 1
    layers = []
    for t in range(d):
        ell = d - 1 - t
        mask = 1 << ell
        layer = []
        new_nodes = []
        for u in range(m):
            if active[u]:
                v = u ^ mask
                if v < m and not active[v]:
                    layer.append((ell, u, v))
                    new_nodes.append(v)
        for v in new_nodes:
            active[v] = 1
        layers.append(layer)
    return d, s, layers


def compile_1d_midpoint(m):
    """
    Returns (ok, d, total_depth, total_swaps, total_cswaps, compiled_layers).
    Each entry of compiled_layers is (pre_layers, ctrl_swaps, post_layers).
    """
    d, _, layers = build_trimmed_hypercube_layers(m)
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
                return False, d, 0, 0, 0, None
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
    return True, d, total_depth, total_swaps, total_cswaps, compiled_layers


def apply_1d_layer_on_grid(grid, r, c, axis, fixed_coord, swaps):
    """
    Apply parallel adjacent swaps along a 1D line of G_{r x c}.
    If axis == 0 (Stage 1: horizontal along fixed y = fixed_coord): swaps (x, y) <-> (x+1, y).
    If axis == 1 (Stage 2: vertical along fixed x = fixed_coord): swaps (x, y) <-> (x, y+1).
    Checks range and pairwise disjointness.
    """
    limit = r if axis == 0 else c
    used = [0] * limit
    for i in swaps:
        if i < 0 or i + 1 >= limit:
            return False
        if used[i] or used[i + 1]:
            return False
        used[i] = 1
        used[i + 1] = 1
    for i in swaps:
        if axis == 0:
            p1 = i * c + fixed_coord
            p2 = (i + 1) * c + fixed_coord
        else:
            p1 = fixed_coord * c + i
            p2 = fixed_coord * c + (i + 1)
        tmp = grid[p1]
        grid[p1] = grid[p2]
        grid[p2] = tmp
    return True


def simulate_grid_move(r, c, stage1_layers, stage2_layers, jx, jy, corrupt=False):
    """
    Simulate exact 2D grid circuit for target (jx, jy), source s = (r-1, c-1).
    """
    m = r * c
    s_idx = (r - 1) * c + (c - 1)
    t_idx = jx * c + jy
    grid = list(range(m))

    # Stage 1: route along bottom row y = c - 1
    for (pre_l, ctrl_l, post_l) in stage1_layers:
        for lyr in pre_l:
            if not apply_1d_layer_on_grid(grid, r, c, 0, c - 1, lyr):
                return False, -1
        active_c = []
        for (ell, u_bit, M) in ctrl_l:
            if corrupt and ell == 0:
                continue
            if is_bit_set(jx, ell) != u_bit:
                active_c.append(M)
        if not apply_1d_layer_on_grid(grid, r, c, 0, c - 1, active_c):
            return False, -1
        for lyr in post_l:
            if not apply_1d_layer_on_grid(grid, r, c, 0, c - 1, lyr):
                return False, -1

    # Stage 2: route simultaneously across ALL r columns x = 0..r-1
    for (pre_l, ctrl_l, post_l) in stage2_layers:
        for lyr in pre_l:
            for x in range(r):
                if not apply_1d_layer_on_grid(grid, r, c, 1, x, lyr):
                    return False, -1
        active_c = []
        for (ell, u_bit, M) in ctrl_l:
            if is_bit_set(jy, ell) != u_bit:
                active_c.append(M)
        for x in range(r):
            if not apply_1d_layer_on_grid(grid, r, c, 1, x, active_c):
                return False, -1
        for lyr in post_l:
            for x in range(r):
                if not apply_1d_layer_on_grid(grid, r, c, 1, x, lyr):
                    return False, -1

    pos_s = -1
    for p in range(m):
        if grid[p] == s_idx:
            pos_s = p
            break
    return pos_s == t_idx, pos_s


def expected_pow2_grid_depth(r, c, d1, d2):
    return (r + c - 2) + (d1 + d2 - 2)


def expected_pow2_grid_swaps(r, c, d1, d2):
    return (d2 - 1) * r * c + d1 * r + 1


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

    # 1. Exact power-of-two grids G_{r x c} with r, c in {2, 4, 8, 16} (simulate routes for m <= 64)
    pow2_sizes = [2, 4, 8, 16]
    for r in pow2_sizes:
        for c in pow2_sizes:
            m = r * c
            ok1, d1, dep1, sw1, cs1, st1 = compile_1d_midpoint(r)
            ok2, d2, dep2, sw2, cs2, st2 = compile_1d_midpoint(c)
            check(ok1 and ok2, "compile grid " + str(r) + "x" + str(c))
            tot_dep = dep1 + dep2
            tot_ctrl = d1 + d2
            tot_cswaps = cs1 + r * cs2
            tot_swaps = sw1 + r * sw2
            check(tot_ctrl == ceil_log2(m), "opt ctrl depth " + str(r) + "x" + str(c))
            check(tot_cswaps == m - 1, "exact m-1 CSWAP " + str(r) + "x" + str(c))
            check(tot_dep == expected_pow2_grid_depth(r, c, d1, d2), "exact depth " + str(r) + "x" + str(c))
            check(tot_swaps == expected_pow2_grid_swaps(r, c, d1, d2), "exact swaps " + str(r) + "x" + str(c))
            if r > c:
                # Compare against reversed orientation (c x r)
                sw_rev = expected_pow2_grid_swaps(c, r, d2, d1)
                diff_actual = sw_rev - tot_swaps
                diff_form1 = (d1 - d2) * r * c - (d1 * r - d2 * c)
                diff_form2 = d1 * r * (c - 1) - d2 * c * (r - 1)
                check(tot_swaps < sw_rev, "long-side-first strictly fewer swaps " + str(r) + "x" + str(c))
                check(diff_actual == diff_form1, "cor1 diff form1 " + str(r) + "x" + str(c))
                check(diff_actual == diff_form2, "cor1 diff form2 " + str(r) + "x" + str(c))
                check(diff_actual >= d2 * c, "cor1 lower bound d2*c " + str(r) + "x" + str(c))
            if m <= 64:
                all_r_ok = True
                for jx in range(r):
                    for jy in range(c):
                        corrupt_here = (negative and r == 2 and c == 2 and jx == 0 and jy == 0)
                        ok_r, _ = simulate_grid_move(r, c, st1, st2, jx, jy, corrupt=corrupt_here)
                        if not ok_r:
                            all_r_ok = False
                        else:
                            total_routes += 1
                check(all_r_ok, "all routes " + str(r) + "x" + str(c))

    # 2. Non-power-of-two grids G_{r x c}
    general_pairs = [(3, 3), (3, 5), (5, 3), (6, 4), (7, 5), (5, 7)]
    for (r, c) in general_pairs:
        m = r * c
        ok1, d1, dep1, sw1, cs1, st1 = compile_1d_midpoint(r)
        ok2, d2, dep2, sw2, cs2, st2 = compile_1d_midpoint(c)
        check(ok1 and ok2, "compile gen grid " + str(r) + "x" + str(c))
        tot_ctrl = d1 + d2
        tot_cswaps = cs1 + r * cs2
        check(tot_ctrl <= ceil_log2(m) + 1, "gen ctrl depth <= ceil(log2 m)+1 " + str(r) + "x" + str(c))
        check(tot_cswaps == m - 1, "gen exact m-1 CSWAP " + str(r) + "x" + str(c))
        all_r_ok = True
        for jx in range(r):
            for jy in range(c):
                ok_r, _ = simulate_grid_move(r, c, st1, st2, jx, jy)
                if not ok_r:
                    all_r_ok = False
                else:
                    total_routes += 1
        check(all_r_ok, "gen all routes " + str(r) + "x" + str(c))

    # 3. Print comparison table for square & rectangular grids
    print("TABLE r,c,m,light_cone,grid_depth,grid_ctrl,grid_swaps,rev_swaps")
    sample_grids = [(2, 2), (4, 4), (8, 8), (16, 16), (8, 2), (16, 4), (16, 8)]
    for (r, c) in sample_grids:
        m = r * c
        d1 = ceil_log2(r)
        d2 = ceil_log2(c)
        lc = r + c - 2
        gd = expected_pow2_grid_depth(r, c, d1, d2)
        gc = d1 + d2
        gs = expected_pow2_grid_swaps(r, c, d1, d2)
        rs = expected_pow2_grid_swaps(c, r, d2, d1)
        print(
            str(r) + "," + str(c) + "," + str(m) + "," + str(lc)
            + "," + str(gd) + "," + str(gc) + "," + str(gs) + "," + str(rs)
        )

    print("SUMMARY passed=" + str(passed) + " failed=" + str(failed) + " routes=" + str(total_routes))
    return 0 if failed == 0 else 1


def main():
    negative = ("--negative" in sys.argv)
    sys.exit(run_mode(negative=negative))


if __name__ == "__main__":
    main()
