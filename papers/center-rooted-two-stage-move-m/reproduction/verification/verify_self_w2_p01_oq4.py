#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ4:
Center-Rooted Two-Stage Move_{r*c} Routing on 2D Grids G_{r x c}
with Halved Light-Cone Depth.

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
    """
    Uncontrolled symmetric conjugation layers mapping the long-range edge (a, b)
    to the adjacent midpoint edge (M, M+1).
    """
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
    """
    Build the exact centered binary-splitting tree on {0, ..., m-1} rooted at
    s = 2^(d-1) where d = ceil_log2(m).
    Step 0: adjacent split edge (s-1, s) on bit d-1 (maps s to s-1 if j_{d-1} == 0).
    Steps 1..d-1: parallel trimmed-hypercube edges inside
      L = {0, ..., s-1} (rooted at s-1, right end) and
      R = {s, ..., m-1} (rooted at s, left end).
    """
    d = ceil_log2(m)
    s = 1 << (d - 1)
    layers = []

    # Layer 0: single adjacent split edge (ell=d-1, u=s, v=s-1)
    layers.append([(d - 1, s, s - 1)])

    # Active subsets for L and R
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
    """
    Compile centered Move_m on path P_m using parallel midpoint conjugation.
    Returns (ok, d, s, total_depth, total_swaps, total_cswaps, compiled_layers).
    """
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


def apply_1d_layer_on_grid(grid, r, c, axis, fixed_coord, swaps):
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


def simulate_centered_grid_move(r, c, sx, sy, stage1_layers, stage2_layers, jx, jy, corrupt=False):
    m = r * c
    s_idx = sx * c + sy
    t_idx = jx * c + jy
    grid = list(range(m))

    # Stage 1: center horizontal line y = sy
    for (pre_l, ctrl_l, post_l) in stage1_layers:
        for lyr in pre_l:
            if not apply_1d_layer_on_grid(grid, r, c, 0, sy, lyr):
                return False, -1
        active_c = []
        for (ell, u_bit, M) in ctrl_l:
            if corrupt and ell == 0:
                continue
            if is_bit_set(jx, ell) != u_bit:
                active_c.append(M)
        if not apply_1d_layer_on_grid(grid, r, c, 0, sy, active_c):
            return False, -1
        for lyr in post_l:
            if not apply_1d_layer_on_grid(grid, r, c, 0, sy, lyr):
                return False, -1

    # Stage 2: ALL r vertical columns simultaneously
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


def expected_1d_ctr_depth(m, d):
    if d == 1:
        return 1
    return (m >> 1) + d - 2


def expected_1d_ctr_swaps(m, d):
    return (d - 2) * m + 3


def expected_grid_ctr_depth(r, c, d1, d2):
    return expected_1d_ctr_depth(r, d1) + expected_1d_ctr_depth(c, d2)


def expected_grid_ctr_swaps(r, c, d1, d2):
    return (d2 - 2) * r * c + (d1 + 1) * r + 3


def expected_corner_grid_swaps(r, c, d1, d2):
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

    # 1. Exact 1D centered formulas for m in {2, 4, 8, 16, 32}
    for d in [1, 2, 3, 4, 5]:
        m = 1 << d
        ok, d_out, s, dep, sw, cs, _ = compile_1d_centered_midpoint(m)
        check(ok, "1d ctr compile m=" + str(m))
        check(d_out == d, "1d ctr ctrl_depth m=" + str(m))
        check(s == (m >> 1), "1d ctr center s=m/2 m=" + str(m))
        check(cs == m - 1, "1d ctr exact m-1 cswaps m=" + str(m))
        check(dep == expected_1d_ctr_depth(m, d), "1d ctr depth formula m=" + str(m))
        check(sw == expected_1d_ctr_swaps(m, d), "1d ctr swaps formula m=" + str(m))
        corner_sw = (d - 1) * m + 1
        check(corner_sw - sw == m - 2, "1d ctr swap savings m-2 m=" + str(m))

    # 2. Power-of-two 2D grids G_{r x c} with r, c in {2, 4, 8, 16}
    pow2_sizes = [2, 4, 8, 16]
    for r in pow2_sizes:
        for c in pow2_sizes:
            m = r * c
            ok1, d1, sx, dep1, sw1, cs1, st1 = compile_1d_centered_midpoint(r)
            ok2, d2, sy, dep2, sw2, cs2, st2 = compile_1d_centered_midpoint(c)
            check(ok1 and ok2, "2d ctr compile " + str(r) + "x" + str(c))
            tot_dep = dep1 + dep2
            tot_ctrl = d1 + d2
            tot_cswaps = cs1 + r * cs2
            tot_swaps = sw1 + r * sw2
            check(tot_ctrl == ceil_log2(m), "2d ctr opt ctrl depth " + str(r) + "x" + str(c))
            check(tot_cswaps == m - 1, "2d ctr exact m-1 cswap " + str(r) + "x" + str(c))
            check(tot_dep == expected_grid_ctr_depth(r, c, d1, d2), "2d ctr exact depth " + str(r) + "x" + str(c))
            if r >= 4 and c >= 4:
                lc = (r >> 1) + (c >> 1)
                check(tot_dep == lc + d1 + d2 - 4, "2d ctr lc+log2(m)-4 " + str(r) + "x" + str(c))
            check(tot_swaps == expected_grid_ctr_swaps(r, c, d1, d2), "2d ctr exact swaps " + str(r) + "x" + str(c))

            # Compare against corner-rooted OQ3 swap count: savings = r*(c-1) - 2
            corner_sw = expected_corner_grid_swaps(r, c, d1, d2)
            check(corner_sw - tot_swaps == r * (c - 1) - 2, "2d ctr vs corner diff " + str(r) + "x" + str(c))

            # Check long-side-first asymmetry (exact tie at 4x2, strict savings elsewhere)
            if r > c:
                sw_rev = expected_grid_ctr_swaps(c, r, d2, d1)
                diff_actual = sw_rev - tot_swaps
                diff_form = (d1 - d2) * r * c - (d1 + 1) * r + (d2 + 1) * c
                check(diff_actual == diff_form, "2d ctr asym form " + str(r) + "x" + str(c))
                if r == 4 and c == 2:
                    check(diff_actual == 0, "2d ctr unique tie at 4x2")
                else:
                    check(diff_actual > 0, "2d ctr strict long-first " + str(r) + "x" + str(c))

            if m <= 64:
                all_r_ok = True
                for jx in range(r):
                    for jy in range(c):
                        corrupt_here = (negative and r == 4 and c == 4 and jx == 0 and jy == 0)
                        ok_r, _ = simulate_centered_grid_move(r, c, sx, sy, st1, st2, jx, jy, corrupt=corrupt_here)
                        if not ok_r:
                            all_r_ok = False
                        else:
                            total_routes += 1
                check(all_r_ok, "2d ctr all routes " + str(r) + "x" + str(c))

    # 3. Non-power-of-two grids G_{r x c}
    general_pairs = [(3, 3), (3, 5), (5, 3), (6, 4), (7, 5), (5, 7)]
    for (r, c) in general_pairs:
        m = r * c
        ok1, d1, sx, dep1, sw1, cs1, st1 = compile_1d_centered_midpoint(r)
        ok2, d2, sy, dep2, sw2, cs2, st2 = compile_1d_centered_midpoint(c)
        check(ok1 and ok2, "gen ctr compile " + str(r) + "x" + str(c))
        tot_ctrl = d1 + d2
        tot_cswaps = cs1 + r * cs2
        check(tot_ctrl <= ceil_log2(m) + 1, "gen ctr ctrl <= ceil(log2 m)+1 " + str(r) + "x" + str(c))
        check(tot_cswaps == m - 1, "gen ctr exact m-1 cswap " + str(r) + "x" + str(c))
        all_r_ok = True
        for jx in range(r):
            for jy in range(c):
                ok_r, _ = simulate_centered_grid_move(r, c, sx, sy, st1, st2, jx, jy)
                if not ok_r:
                    all_r_ok = False
                else:
                    total_routes += 1
        check(all_r_ok, "gen ctr all routes " + str(r) + "x" + str(c))

    # 4. Print comparison table
    print("TABLE r,c,m,lc_ctr,depth_ctr,depth_corner,swaps_ctr,swaps_ctr_rev,swaps_corner")
    sample_grids = [(2, 2), (4, 4), (8, 8), (16, 16), (4, 2), (8, 2), (8, 4), (16, 4), (16, 8)]
    for (r, c) in sample_grids:
        m = r * c
        d1 = ceil_log2(r)
        d2 = ceil_log2(c)
        lc_ctr = (r >> 1) + (c >> 1)
        dep_ctr = expected_grid_ctr_depth(r, c, d1, d2)
        dep_cor = (r + c - 2) + (d1 + d2 - 2)
        sw_ctr = expected_grid_ctr_swaps(r, c, d1, d2)
        sw_rev = expected_grid_ctr_swaps(c, r, d2, d1)
        sw_cor = expected_corner_grid_swaps(r, c, d1, d2)
        print(
            str(r) + "," + str(c) + "," + str(m) + "," + str(lc_ctr)
            + "," + str(dep_ctr) + "," + str(dep_cor)
            + "," + str(sw_ctr) + "," + str(sw_rev) + "," + str(sw_cor)
        )

    print("SUMMARY passed=" + str(passed) + " failed=" + str(failed) + " routes=" + str(total_routes))
    return 0 if failed == 0 else 1


def main():
    negative = ("--negative" in sys.argv)
    sys.exit(run_mode(negative=negative))


if __name__ == "__main__":
    main()
