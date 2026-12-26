"""Exact integer verifier for SELF-W2-P01-OQ1:
Ancilla-free controlled-depth vs total-depth bounds for coherent Move_m
transversals on path P_m and hypercube Q_d routing graphs.
Pure Python stdlib (sys only): zero floats, zero divisions, zero asserts.
"""
import sys


def ceil_log2(m):
    if m <= 1:
        return 0
    k = 0
    p = 1
    while p < m:
        p = p * 2
        k = k + 1
    return k


def apply_hypercube_move_tree(d, j):
    """Apply d parallel layers of single-bit-controlled Q_d swaps to source m-1 = 2^d - 1.
    Layer ell (0 <= ell < d) swaps (u, u ^ 2^ell) for u in the active prefix tree
    (all higher bits == 1), controlled by bit ell of target j.
    Returns (final_pos, all_layers_disjoint, gate_count).
    """
    m = 1 << d
    pos = m - 1
    gate_count = 0
    disjoint_ok = True
    # Process from MSB (ell = d-1) down to LSB (ell = 0)
    for step in range(d):
        ell = d - 1 - step
        # All pairs (u, u ^ (1 << ell)) with bits > ell fixed to 1 and bits < ell fixed to 1
        # Wait: exact tree routing from 1^d to arbitrary j:
        # At step s (0..d-1), we decide bit (d-1-s). Higher bits already match j,
        # lower bits are still 1. So there are 2^s distinct prefixes for the higher bits!
        layer_edges = []
        seen_vertices = set()
        low_mask = (1 << ell) - 1
        for high_val in range(1 << step):
            u = (high_val << (ell + 1)) | (1 << ell) | low_mask
            v = u ^ (1 << ell)
            if u in seen_vertices or v in seen_vertices:
                disjoint_ok = False
            seen_vertices.add(u)
            seen_vertices.add(v)
            layer_edges.append((u, v))
            gate_count = gate_count + 1
        ctrl_bit = (j >> ell) & 1
        # Source starts with bit ell = 1; swap to 0 if ctrl_bit == 0
        if ctrl_bit == 0:
            for u, v in layer_edges:
                if pos == u:
                    pos = v
                    break
                elif pos == v:
                    pos = u
                    break
    return pos, disjoint_ok, gate_count


def main():
    negative_mode = ("--negative" in sys.argv)
    total_checks = 0
    failed = 0

    def check(cond, label):
        nonlocal total_checks, failed
        total_checks = total_checks + 1
        if not cond:
            failed = failed + 1
            print("FAIL:", label)

    print("SELF_W2_P01_OQ1_START")

    # Suite 1: Universal doubling bound for m = 2..32
    for m in range(2, 33):
        lb = ceil_log2(m)
        check((1 << lb) >= m, "doubling_upper_" + str(m))
        check((1 << (lb - 1)) < m, "doubling_tight_" + str(m))

    # Suite 2: Exact Q_d hypercube tree transversal for d = 1..5 (m = 2, 4, 8, 16, 32)
    print("TABLE_START")
    print("d,m,path_total,path_mid_ctrl,cube_total,cube_ctrl,cube_cswaps,adj_expanded_depth,bijection_ok")
    for d in range(1, 6):
        m = 1 << d
        targets = []
        all_disjoint = True
        gate_counts = set()
        for j in range(m):
            pos, disj, gc = apply_hypercube_move_tree(d, j)
            targets.append(pos)
            if not disj:
                all_disjoint = False
            gate_counts.add(gc)

        if negative_mode and d == 3:
            # Tamper: drop last target to break bijection
            targets[-1] = targets[0]

        bijection_ok = (len(set(targets)) == m) and (set(targets) == set(range(m)))
        exact_identity_ok = (targets == list(range(m)))
        check(bijection_ok, "bijection_d" + str(d))
        check(exact_identity_ok, "exact_map_d" + str(d))
        check(all_disjoint, "disjoint_layers_d" + str(d))
        check(gate_counts == {m - 1}, "exact_cswaps_d" + str(d))

        path_total = m - 1
        path_mid_ctrl = m >> 1  # floor(m/2)
        cube_total = d
        cube_ctrl = d
        adj_expanded = 0
        for ell in range(d):
            adj_expanded = adj_expanded + ((1 << (ell + 1)) - 1)
        check(adj_expanded == 2 * (m - 1) - d, "adj_expanded_formula_d" + str(d))
        if d >= 2:
            check(adj_expanded > path_total, "adj_expanded_gt_path_d" + str(d))

        print(
            "{},{},{},{},{},{},{},{},{}".format(
                d, m, path_total, path_mid_ctrl, cube_total, cube_ctrl, m - 1, adj_expanded, bijection_ok
            )
        )
    print("TABLE_END")

    # Suite 3: Built-in negative control (dropping final layer misses half the targets)
    dropped_targets = set()
    d_nc = 4
    m_nc = 1 << d_nc
    for j in range(m_nc):
        # Only run first d_nc - 1 layers (ell = 3, 2, 1)
        pos = m_nc - 1
        for step in range(d_nc - 1):
            ell = d_nc - 1 - step
            if ((j >> ell) & 1) == 0:
                pos = pos ^ (1 << ell)
        dropped_targets.add(pos)
    check(len(dropped_targets) == (m_nc >> 1), "nc_drop_last_layer_misses_half")

    print("TOTAL_CHECKS={} FAILED={}".format(total_checks, failed))
    print("SELF_W2_P01_OQ1_END")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
