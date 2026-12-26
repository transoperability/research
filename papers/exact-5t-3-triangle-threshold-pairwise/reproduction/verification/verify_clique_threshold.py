"""Read-only exact verifier for pairwise crossing cut clique thresholds under tree packing.

Verifies:
1. All 80 simple-graph witnesses for m in {2..9} shores and t in {1..10} edge-disjoint spanning trees:
   - exact pairwise crossing Venn witnesses across all C(m, 2) shore pairs;
   - exact missing-overlap control (removing the full-set region breaks pairwise crossing);
   - Walecki path decomposition of K_{2t+1} lifted across m+2 regions with distinct vertex offsets;
   - simplicity, edge-disjointness, acyclicity, and spanning-tree edge counts;
   - exact sum bound sum_i |delta(S_i)| == (2m - 1)t and exact max bound 2t - floor(t / m).
2. Anchor checks:
   - (m=3, t=3): |V|=35, union-of-trees |E|=102, full-cliques+cross-edges |E|=117, cuts=[5,5,5].
   - (m=4, t=1): |V|=18, union-of-trees |E|=17, cuts=[1,2,2,2].
3. Two-coordinate projection bound check on all 99 three-shore Venn configurations containing (0,0,0).
4. Clique-number bound corollary check for t <= L < 2t across t in {1..10}.
"""

from itertools import combinations
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def pairwise_crossing(labels, m):
    full_four = frozenset(((0, 0), (0, 1), (1, 0), (1, 1)))
    for i, j in combinations(range(m), 2):
        seen = frozenset(((1 if i in lab else 0), (1 if j in lab else 0)) for lab in labels)
        if seen != full_four:
            return False
    return True


def verify_v3_venn_census():
    # Enumerate all subsets of {0,1}^3 containing (0,0,0) with size in {4..8}.
    others = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a, b, c) != (0, 0, 0)]
    total_subsets = 0
    crossing_count = 0
    min_sum_m4 = None
    min_sum_m5 = None
    for mask in range(1 << 7):
        subset = [(0, 0, 0)]
        for bit in range(7):
            if (mask >> bit) & 1:
                subset.append(others[bit])
        size = len(subset)
        if size < 4:
            continue
        total_subsets += 1
        # Check pairwise crossing for the 3 coordinates
        full_four = frozenset(((0, 0), (0, 1), (1, 0), (1, 1)))
        is_cross = True
        for i, j in ((0, 1), (0, 2), (1, 2)):
            seen = frozenset((u[i], u[j]) for u in subset)
            if seen != full_four:
                is_cross = False
                break
        if not is_cross:
            continue
        crossing_count += 1
        # Minimum spanning tree weight under Hamming distance (Kruskal, pure integer).
        edges = []
        for a in range(size):
            for b in range(a + 1, size):
                w = (
                    (subset[a][0] != subset[b][0])
                    + (subset[a][1] != subset[b][1])
                    + (subset[a][2] != subset[b][2])
                )
                edges.append((w, a, b))
        edges.sort()
        parent = list(range(size))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        mst_w = 0
        used = 0
        for w, a, b in edges:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                mst_w += w
                used += 1
                if used == size - 1:
                    break
        if used != size - 1:
            fail("Disconnected MST in Venn census")
        if mst_w < 5:
            fail("Found crossing 3-shore configuration with MST weight < 5")
        if size == 4 and (min_sum_m4 is None or mst_w < min_sum_m4):
            min_sum_m4 = mst_w
        if size == 5 and (min_sum_m5 is None or mst_w < min_sum_m5):
            min_sum_m5 = mst_w
    if total_subsets != 99:
        fail(f"Expected 99 subsets of size >= 4, got {total_subsets}")
    if crossing_count != 26:
        fail(f"Expected 26 crossing configurations, got {crossing_count}")
    if min_sum_m4 != 6:
        fail(f"Expected m=4 min MST weight 6, got {min_sum_m4}")
    if min_sum_m5 != 5:
        fail(f"Expected m=5 min MST weight 5, got {min_sum_m5}")
    return total_subsets, crossing_count, min_sum_m4, min_sum_m5


def walecki_order(t, j):
    modulus = 2 * t
    order = [modulus, j]
    for step in range(1, t):
        order.append((j - step) % modulus)
        order.append((j + step) % modulus)
    order.append((j - t) % modulus)
    return order


def verify_witness(m, t):
    labels = [frozenset()] + [frozenset((i,)) for i in range(m)] + [frozenset(range(m))]
    n_regions = len(labels)
    if n_regions != m + 2:
        fail("Unexpected region count")
    if not pairwise_crossing(labels, m):
        fail(f"Venn witness check failed for m={m}, t={t}")
    if pairwise_crossing(labels[:-1], m):
        fail(f"Missing-overlap control failed for m={m}, t={t}")

    width = 2 * t + 1
    n_vertices = n_regions * width
    used_edges = set()
    cut_sizes = [0] * m

    for j in range(t):
        order = walecki_order(t, j)
        if len(order) != width or len(set(order)) != width:
            fail(f"Invalid Walecki order for t={t}, j={j}")

        tree_edges = []
        for a in range(n_regions):
            base = a * width
            for idx in range(width - 1):
                tree_edges.append((base + order[idx], base + order[idx + 1]))

        # Inter-region tree: empty set (0) to every singleton (1..m), plus singleton (1 + j mod m) to full set (m+1).
        for i in range(1, m + 1):
            tree_edges.append((j, i * width + j))
        tree_edges.append(((1 + (j % m)) * width + j, (m + 1) * width + j))

        if len(tree_edges) != n_vertices - 1:
            fail(f"Wrong edge count in tree j={j} for m={m}, t={t}")

        parent = list(range(n_vertices))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in tree_edges:
            if u == v:
                fail("Self-loop detected")
            e = (u, v) if u < v else (v, u)
            if e in used_edges:
                fail(f"Duplicate/non-disjoint edge detected for m={m}, t={t}")
            used_edges.add(e)
            ru, rv = find(u), find(v)
            if ru == rv:
                fail(f"Cycle detected in tree j={j} for m={m}, t={t}")
            parent[ru] = rv
            diff = labels[u // width] ^ labels[v // width]
            for i in diff:
                cut_sizes[i] += 1

    expected_sum = (2 * m - 1) * t
    expected_max = 2 * t - (t // m)
    expected_ceil = ((2 * m - 1) * t + m - 1) // m
    if expected_max != expected_ceil:
        fail("Integer identity ceil((2m-1)t/m) == 2t - floor(t/m) failed")
    if sum(cut_sizes) != expected_sum:
        fail(f"Sum mismatch for m={m}, t={t}: got {sum(cut_sizes)}, expected {expected_sum}")
    if max(cut_sizes) != expected_max:
        fail(f"Max mismatch for m={m}, t={t}: got {max(cut_sizes)}, expected {expected_max}")

    union_edges = len(used_edges)
    full_clique_edges = n_regions * (width * (width - 1) // 2) + t * (n_regions - 1)
    return n_vertices, union_edges, full_clique_edges, cut_sizes


def verify_corollary():
    checks = 0
    for t in range(1, 11):
        for L in range(t, 2 * t):
            w_bound = t // (2 * t - L)
            if w_bound >= 2:
                # Construction with m = w_bound must fit within max cut size <= L.
                _, _, _, cuts = verify_witness(w_bound, t)
                if max(cuts) > L:
                    fail(f"Corollary tightness failed for t={t}, L={L}, m={w_bound}")
                # Any m = w_bound + 1 must force max cut size > L.
                m_plus = w_bound + 1
                min_forced = 2 * t - (t // m_plus)
                if min_forced <= L:
                    fail(f"Corollary upper bound failed for t={t}, L={L}, m={m_plus}")
            checks += 1
    return checks


def main():
    passed = 0
    total_s, cross_c, m4_min, m5_min = verify_v3_venn_census()
    passed += 1

    witness_count = 0
    for m in range(2, 10):
        for t in range(1, 11):
            verify_witness(m, t)
            witness_count += 1
            passed += 1

    # Explicit published & extension anchors
    v33, e33_union, e33_full, c33 = verify_witness(3, 3)
    if (v33, e33_union, e33_full, c33) != (35, 102, 117, [5, 5, 5]):
        fail(f"Anchor (3,3) mismatch: {(v33, e33_union, e33_full, c33)}")
    passed += 1

    v41, e41_union, e41_full, c41 = verify_witness(4, 1)
    if (v41, e41_union, c41) != (18, 17, [1, 2, 2, 2]):
        fail(f"Anchor (4,1) mismatch: {(v41, e41_union, c41)}")
    passed += 1

    cor_checks = verify_corollary()
    passed += 1

    print(
        f"PASS {passed}/{passed}: venn=({total_s},{cross_c},m4={m4_min},m5={m5_min}) "
        f"witnesses={witness_count} controls={witness_count} "
        f"anchor_3_3=(V={v33},E_union={e33_union},E_full={e33_full},cuts={c33}) "
        f"anchor_4_1=(V={v41},E_union={e41_union},E_full={e41_full},cuts={c41}) "
        f"corollary_pairs={cor_checks}"
    )


if __name__ == "__main__":
    main()
