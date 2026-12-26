"""Exact integer verifier for SELF-W2-P01-OQ1 (Extension to ALL m >= 2):
Trimmed MSB-to-LSB hypercube spanning-tree Move_m transversal.
Verifies exact bijection, valid in-range routing (< m), pairwise-disjoint layers,
exact total depth ceil(log2 m), exact binary-controlled depth ceil(log2 m),
and exact CSWAP gate count == m - 1 for EVERY m = 2..64.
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


def build_trimmed_tree_layers(m):
    """Build d = ceil(log2 m) parallel layers of edges in Q_d restricted to [0, m-1].
    Root is source = m - 1. Active set of vertices starts at {m - 1}.
    At layer step s (ell = d-1 down to 0), every active vertex u whose neighbor
    v = u ^ (1 << ell) satisfies v < m and v is not yet active joins the tree via (u, v).
    Because each edge connects a previously active vertex to a fresh vertex, the union
    of all layers is a rooted spanning tree on reachable vertices.
    """
    d = ceil_log2(m)
    src = m - 1
    active = [src]
    active_set = {src}
    layers = []
    for step in range(d):
        ell = d - 1 - step
        bit = 1 << ell
        layer = []
        new_active = []
        for u in active:
            v = u ^ bit
            if v < m and v not in active_set:
                layer.append((u, v, ell))
                new_active.append(v)
                active_set.add(v)
        layers.append(layer)
        active.extend(new_active)
    return d, layers, active_set


def route_target(m, d, layers, j):
    """Route source m-1 to target j using the single-bit-controlled layers."""
    pos = m - 1
    for layer in layers:
        for u, v, ell in layer:
            bit = 1 << ell
            if pos == u and ((j ^ u) & bit) != 0:
                pos = v
                break
    return pos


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

    print("SELF_W2_P01_OQ1_ALLM_START")
    total_targets_checked = 0

    for m in range(2, 65):
        d, layers, active_set = build_trimmed_tree_layers(m)
        # 1. Exact depth
        check(len(layers) == d, "depth_eq_ceil_log2_m" + str(m))
        # 2. All vertices covered (spanning tree)
        check(len(active_set) == m, "spanning_m" + str(m))
        # 3. Pairwise disjoint edges within every layer & exact edge count == m - 1
        edge_count = 0
        all_disjoint = True
        for layer in layers:
            seen = set()
            for u, v, ell in layer:
                edge_count = edge_count + 1
                if u in seen or v in seen:
                    all_disjoint = False
                seen.add(u)
                seen.add(v)
                if u >= m or v >= m:
                    all_disjoint = False
        check(all_disjoint, "disjoint_inrange_m" + str(m))
        if negative_mode and m == 13:
            edge_count = edge_count + 1
        check(edge_count == m - 1, "cswaps_eq_m_minus_1_m" + str(m))

        # 4. Exact routing r_j(m-1) = j for every j in 0..m-1
        route_ok = True
        for j in range(m):
            total_targets_checked = total_targets_checked + 1
            if route_target(m, d, layers, j) != j:
                route_ok = False
        check(route_ok, "exact_route_m" + str(m))

        # 5. Control bit consistency: every edge in layer step s shares the same bit ell
        ctrl_ok = True
        for step, layer in enumerate(layers):
            ell_exp = d - 1 - step
            for u, v, ell in layer:
                if ell != ell_exp:
                    ctrl_ok = False
        check(ctrl_ok, "single_bit_layer_m" + str(m))

    # Built-in negative control: non-power-of-two m = 13, drop final layer (ell = 0)
    d13, layers13, _ = build_trimmed_tree_layers(13)
    partial_layers = layers13[:-1]
    reached = set()
    for j in range(13):
        reached.add(route_target(13, d13, partial_layers, j))
    check(len(reached) < 13, "nc_drop_last_layer_m13")

    print("M_RANGE=2..64 TOTAL_TARGETS={} TOTAL_CHECKS={} FAILED={}".format(
        total_targets_checked, total_checks, failed
    ))
    print("SELF_W2_P01_OQ1_ALLM_END")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
