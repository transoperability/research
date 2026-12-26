#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ2:
Parallel Midpoint-Conjugation Compilation of the Trimmed Hypercube Move_m
Transversal in the Adjacent-Transposition (Young-Basis) Model.

Strict rules:
- stdlib `sys` only
- zero floating-point operations
- zero divisions (//, /, %)
- zero `assert` statements
- dual-mode verification (independent direct simulation vs. algebraic formula)
- `--negative` control exits with non-zero status (1)
"""
import sys


def bit_length_int(x):
    """Exact bit length of non-negative integer x without float/div."""
    n = 0
    v = x
    while v > 0:
        v >>= 1
        n += 1
    return n


def ceil_log2(m):
    """Exact ceil(log2(m)) for integer m >= 1."""
    if m <= 1:
        return 0
    return bit_length_int(m - 1)


def is_bit_set(x, bit):
    return (x >> bit) & 1


def apply_adjacent_swap(perm, i):
    """Swap positions i and i+1 in permutation array `perm` (in-place)."""
    tmp = perm[i]
    perm[i] = perm[i + 1]
    perm[i + 1] = tmp


def apply_layer_parallel_checked(perm, layer_swaps, m):
    """
    Apply a parallel layer of adjacent transpositions (i, i+1).
    Verifies every swap is in range [0, m-2] and pairwise disjoint.
    Returns (ok, err_msg).
    """
    used = [0] * m
    for i in layer_swaps:
        if i < 0 or i + 1 >= m:
            return False, "out-of-range adjacent swap"
        if used[i] or used[i + 1]:
            return False, "overlapping adjacent swaps in parallel layer"
        used[i] = 1
        used[i + 1] = 1
    for i in layer_swaps:
        apply_adjacent_swap(perm, i)
    return True, ""


def midpoint_conjugation_layers(a, b):
    """
    Exact parallel adjacent-transposition layers compiling transposition (a, b)
    with a < b into (W_fwd, center_swap, W_rev).
    Let L = b - a >= 1.
    Center pair is (M, M+1) where M = a + ((L - 1) >> 1).
    Left chain pushes a -> M (length = M - a).
    Right chain pushes b -> M + 1 (length = b - (M + 1)).
    Runs both chains in parallel from outside in.
    Returns (pre_layers, center_swap, post_layers).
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


def build_trimmed_hypercube_layers(m):
    """
    Build the trimmed MSB-to-LSB spanning tree layers for Move_m on Q_d,
    d = ceil_log2(m), rooted at s = m - 1.
    Returns (d, s, layers) where layers[t] = list of (bit_ell, u, v) with u in A_t,
    v = u ^ (1 << bit_ell) < m, v not in A_t.
    """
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


def compile_layer_midpoint_parallel(edges):
    """
    Compile a hypercube layer of edges [(ell, u, v), ...] into:
    - pre_layers: list of parallel uncontrolled adjacent-swap layers
    - ctrl_swaps: list of (ell, u_bit_at_ell, center_idx_M) for the single controlled layer
    - post_layers: list of parallel uncontrolled adjacent-swap layers
    Checks strict interval disjointness across all edges in the layer.
    """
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

    # Check pairwise disjointness of closed intervals [a, b]
    intervals.sort()
    for idx in range(len(intervals) - 1):
        if intervals[idx][1] >= intervals[idx + 1][0]:
            return False, "overlapping intervals in layer", None, None, None

    pre_layers = [[] for _ in range(max_pre)]
    post_layers = [[] for _ in range(max_pre)]
    ctrl_swaps = []

    for (ell, u_bit, pre, M, post) in compiled:
        k = len(pre)
        # Align innermost steps right before the center swap
        offset = max_pre - k
        for step in range(k):
            pre_layers[offset + step].extend(pre[step])
            post_layers[step].extend(post[step])
        ctrl_swaps.append((ell, u_bit, M))

    return True, "", pre_layers, ctrl_swaps, post_layers


def expected_single_swap_depth(L):
    """2 * floor(L / 2) + 1."""
    return ((L >> 1) << 1) + 1


def expected_power2_total_depth(d):
    """For m = 2^d (d >= 1): total depth = 2^d + d - 2."""
    m = 1 << d
    return m + d - 2


def expected_power2_naive_depth(d):
    """For m = 2^d (d >= 1): naive sequential depth = 2*(m - 1) - d."""
    m = 1 << d
    return ((m - 1) << 1) - d


def simulate_compiled_move_m(m, compiled_layers, j, corrupt_drop_center=False):
    """
    Simulate the compiled adjacent-transposition circuit on target index j.
    Tracks permutation `perm` where perm[pos] = label currently at position pos.
    For Move_m left transversal, we verify that label s = m - 1 ends at position j.
    Returns (ok, final_pos_of_s, err_msg).
    """
    s = m - 1
    perm = list(range(m))
    for (pre_layers, ctrl_swaps, post_layers) in compiled_layers:
        for lyr in pre_layers:
            ok, err = apply_layer_parallel_checked(perm, lyr, m)
            if not ok:
                return False, -1, err
        active_ctrl = []
        for (ell, u_bit, M) in ctrl_swaps:
            if corrupt_drop_center and ell == 0:
                continue
            if is_bit_set(j, ell) != u_bit:
                active_ctrl.append(M)
        ok, err = apply_layer_parallel_checked(perm, active_ctrl, m)
        if not ok:
            return False, -1, err
        for lyr in post_layers:
            ok, err = apply_layer_parallel_checked(perm, lyr, m)
            if not ok:
                return False, -1, err

    # Find position holding label s
    pos_s = -1
    for pos in range(m):
        if perm[pos] == s:
            pos_s = pos
            break
    return True, pos_s, ""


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

    # 1. Verify single-transposition midpoint conjugation for spans L = 1..16
    for L in range(1, 17):
        a = 0
        b = L
        pre, M, post = midpoint_conjugation_layers(a, b)
        depth = len(pre) + 1 + len(post)
        swaps_count = 1
        for lyr in pre:
            swaps_count += len(lyr)
        for lyr in post:
            swaps_count += len(lyr)

        check(depth == expected_single_swap_depth(L), "single-swap depth L=" + str(L))
        check(swaps_count == (L << 1) - 1, "single-swap count L=" + str(L))

        # Test controlled ON (must swap a <-> b, leave others fixed)
        perm_on = list(range(L + 1))
        ok = True
        for lyr in pre:
            r, _ = apply_layer_parallel_checked(perm_on, lyr, L + 1)
            ok = ok and r
        r, _ = apply_layer_parallel_checked(perm_on, [M], L + 1)
        ok = ok and r
        for lyr in post:
            r, _ = apply_layer_parallel_checked(perm_on, lyr, L + 1)
            ok = ok and r
        expected_on = list(range(L + 1))
        expected_on[a] = b
        expected_on[b] = a
        check(ok and perm_on == expected_on, "single-swap ON L=" + str(L))

        # Test controlled OFF (must be exact identity)
        perm_off = list(range(L + 1))
        ok = True
        for lyr in pre:
            r, _ = apply_layer_parallel_checked(perm_off, lyr, L + 1)
            ok = ok and r
        for lyr in post:
            r, _ = apply_layer_parallel_checked(perm_off, lyr, L + 1)
            ok = ok and r
        check(ok and perm_off == list(range(L + 1)), "single-swap OFF L=" + str(L))

    # 2. Verify compiled trimmed hypercube Move_m for ALL m = 2..64
    for m in range(2, 65):
        d, s, layers = build_trimmed_hypercube_layers(m)
        compiled_layers = []
        total_depth = 0
        ctrl_depth = 0
        total_adj_swaps = 0
        total_cswaps = 0
        all_ok = True
        for edges in layers:
            ok, err, pre_l, ctrl_l, post_l = compile_layer_midpoint_parallel(edges)
            if not ok:
                all_ok = False
                print("FAIL compile m=" + str(m) + ": " + err)
                break
            compiled_layers.append((pre_l, ctrl_l, post_l))
            total_depth += len(pre_l) + 1 + len(post_l)
            ctrl_depth += 1
            for lyr in pre_l:
                total_adj_swaps += len(lyr)
            for lyr in post_l:
                total_adj_swaps += len(lyr)
            total_cswaps += len(ctrl_l)

        check(all_ok, "disjoint midpoint compilation m=" + str(m))
        check(ctrl_depth == d, "ctrl_depth == ceil(log2(m)) m=" + str(m))
        check(total_cswaps == m - 1, "total_cswaps == m-1 m=" + str(m))

        # Exact closed-form checks for powers of two m = 2^d
        if m == (1 << d):
            check(total_depth == expected_power2_total_depth(d), "power2 total_depth d=" + str(d))
            naive_d = expected_power2_naive_depth(d)
            if d >= 3:
                check(total_depth < naive_d, "midpoint strictly beats naive d=" + str(d))
            elif d == 2:
                check(total_depth == naive_d, "midpoint ties naive at d=2")

        # Verify ALL target routes j in 0..m-1
        route_ok = True
        for j in range(m):
            ok, pos_s, err = simulate_compiled_move_m(
                m, compiled_layers, j, corrupt_drop_center=(negative and m == 4 and j == 0)
            )
            if not ok or pos_s != j:
                route_ok = False
            else:
                total_routes += 1
        check(route_ok, "all target routes m=" + str(m))

    # 3. Print compact comparison table for m = 2^d (d=1..6)
    print("TABLE d,m,path_total,path_mid_ctrl,mid_qd_total,mid_qd_ctrl,naive_qd_total,mid_qd_swaps")
    for d in range(1, 7):
        m = 1 << d
        _, _, layers = build_trimmed_hypercube_layers(m)
        mid_total = 0
        mid_swaps = 0
        for edges in layers:
            _, _, pre_l, ctrl_l, post_l = compile_layer_midpoint_parallel(edges)
            mid_total += len(pre_l) + 1 + len(post_l)
            for lyr in pre_l:
                mid_swaps += len(lyr)
            for lyr in post_l:
                mid_swaps += len(lyr)
            mid_swaps += len(ctrl_l)
        print(
            str(d) + "," + str(m) + "," + str(m - 1) + "," + str(m >> 1)
            + "," + str(mid_total) + "," + str(d)
            + "," + str(expected_power2_naive_depth(d)) + "," + str(mid_swaps)
        )

    print("SUMMARY passed=" + str(passed) + " failed=" + str(failed) + " routes=" + str(total_routes))
    return 0 if failed == 0 else 1


def main():
    negative = ("--negative" in sys.argv)
    rc = run_mode(negative=negative)
    sys.exit(rc)


if __name__ == "__main__":
    main()
