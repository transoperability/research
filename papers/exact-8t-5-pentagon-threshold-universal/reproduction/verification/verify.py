"""Pure-integer, division-free verifier for the 8t/5 pentagon threshold and odd-cycle hierarchy."""


def fail(msg):
    raise RuntimeError(msg)


def require(cond, msg):
    if not cond:
        fail(msg)


def crosses(a, b, universe):
    return (
        len(a & b) > 0
        and len(a - b) > 0
        and len(b - a) > 0
        and (a | b) != universe
    )


def is_spanning_tree(num_vertices, edges):
    if len(edges) != num_vertices - 1:
        return False
    parent = list(range(num_vertices))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        if u == v:
            return False
        ru = find(u)
        rv = find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    root = find(0)
    for x in range(1, num_vertices):
        if find(x) != root:
            return False
    return True


def walecki_ham_paths(t):
    """Return t edge-disjoint Hamiltonian paths on K_{2t+1} (vertices 0..2t)."""
    m = 2 * t
    paths = []
    for j in range(t):
        verts = [m]
        for step in range(m):
            if step == 0:
                v = j
            else:
                half, rem = divmod(step + 1, 2)
                if rem == 0:
                    v = divmod(j + half, m)[1]
                else:
                    v = divmod(j - half, m)[1]
            verts.append(v)
        edges = []
        for idx in range(m):
            u = verts[idx]
            w = verts[idx + 1]
            if u < w:
                edges.append((u, w))
            else:
                edges.append((w, u))
        paths.append(edges)
    return paths


def template_trees():
    t1 = ((0, 1), (0, 2), (0, 3), (1, 4), (2, 5))
    t2 = ((0, 2), (0, 3), (1, 4), (2, 5), (4, 5))
    t3 = ((0, 1), (0, 2), (0, 3), (1, 4), (4, 5))
    t4 = ((0, 1), (0, 2), (0, 3), (2, 5), (4, 5))
    t5 = ((0, 1), (0, 3), (1, 4), (2, 5), (4, 5))
    return (t1, t2, t3, t4, t5)


def template_shores():
    return (
        frozenset((1, 4)),
        frozenset((4, 5)),
        frozenset((2, 5)),
        frozenset((1, 4, 5)),
        frozenset((2, 4, 5)),
    )


def select_trees_for_t(t, trees):
    q, rem = divmod(t, 5)
    chosen = []
    for _ in range(q):
        chosen.extend(trees)
    if rem == 1:
        chosen.append(trees[0])
    elif rem == 2:
        chosen.extend((trees[0], trees[2]))
    elif rem == 3:
        chosen.extend((trees[0], trees[2], trees[3]))
    elif rem == 4:
        chosen.extend((trees[0], trees[1], trees[3], trees[4]))
    return chosen


def ceil_div(num, den):
    q, r = divmod(num, den)
    if r > 0:
        return q + 1
    return q


def verify_template():
    shores = template_shores()
    universe = frozenset((1, 2, 3, 4, 5))
    for i in range(5):
        for j in range(i + 1, 5):
            expected_cross = (j - i == 1) or (i == 0 and j == 4)
            actual_cross = crosses(shores[i], shores[j], universe)
            require(
                actual_cross == expected_cross,
                "Template shores do not form induced C5",
            )
    trees = template_trees()
    expected_cuts = (
        (1, 2, 1, 2, 2),
        (1, 2, 2, 1, 2),
        (2, 1, 2, 1, 2),
        (2, 1, 2, 2, 1),
        (2, 2, 1, 2, 1),
    )
    for idx in range(5):
        require(is_spanning_tree(6, trees[idx]), "Template tree invalid")
        cuts = tuple(
            sum(1 for u, v in trees[idx] if (u in s) != (v in s))
            for s in shores
        )
        require(cuts == expected_cuts[idx], "Template cut vector mismatch")
        require(sum(cuts) == 8, "Template cut sum != 8")
    return 10 + 15


def verify_lifted_simple_graphs(max_t):
    trees = template_trees()
    shores = template_shores()
    checks = 0
    sep_count = 0
    for t in range(1, max_t + 1):
        k_size = 2 * t + 1
        num_v = 6 * k_size
        paths = walecki_ham_paths(t)
        require(len(paths) == t, "Wrong number of Walecki paths")

        # Check internal clique paths are simple and pairwise edge-disjoint
        internal_edges = set()
        for j in range(t):
            for e in paths[j]:
                require(e not in internal_edges, "Duplicate edge in Walecki paths")
                internal_edges.add(e)
            checks += 1

        chosen = select_trees_for_t(t, trees)
        require(len(chosen) == t, "Wrong number of selected trees")

        all_graph_edges = set()
        for j in range(t):
            tree_edges = []
            for u in range(6):
                base = u * k_size
                for a, b in paths[j]:
                    edge = (base + a, base + b)
                    tree_edges.append(edge)
                    require(edge not in all_graph_edges, "Duplicate internal edge")
                    all_graph_edges.add(edge)
            for u, v in chosen[j]:
                gu = u * k_size + j
                gv = v * k_size + j
                edge = (gu, gv) if gu < gv else (gv, gu)
                tree_edges.append(edge)
                require(edge not in all_graph_edges, "Duplicate cross edge")
                all_graph_edges.add(edge)
            require(is_spanning_tree(num_v, tree_edges), "Lifted tree not spanning")
            checks += 1

        # Build lifted shores and verify induced C5 and exact cut sizes
        lifted_universe = frozenset(range(k_size, num_v))
        lifted_shores = []
        for s in shores:
            verts = []
            for u in s:
                base = u * k_size
                for x in range(k_size):
                    verts.append(base + x)
            lifted_shores.append(frozenset(verts))

        for i in range(5):
            for j in range(i + 1, 5):
                expected_cross = (j - i == 1) or (i == 0 and j == 4)
                require(
                    crosses(lifted_shores[i], lifted_shores[j], lifted_universe)
                    == expected_cross,
                    "Lifted shores do not form induced C5",
                )
        checks += 1

        cut_sizes = [
            sum(1 for u, v in all_graph_edges if (u in ls) != (v in ls))
            for ls in lifted_shores
        ]
        max_cut = max(cut_sizes)
        expected_max = ceil_div(8 * t, 5)
        require(max_cut == expected_max, "Max cut size != ceil(8t/5)")
        require(sum(cut_sizes) >= 8 * t, "Sum of cuts < 8t")
        if max_cut < ceil_div(5 * t, 3):
            sep_count += 1
        checks += 1
    return checks, sep_count


def verify_negative_controls():
    shores = template_shores()
    # NC1: Removing dummy vertex 3 breaks (S_4, S_5) crossing
    reduced_universe = frozenset((1, 2, 4, 5))
    require(
        not crosses(shores[3], shores[4], reduced_universe),
        "NC1 failed: S4 and S5 should not cross without vertex 3",
    )
    # NC2: Using T1 twice instead of (T1, T2, T3, T4, T5) at t=5 raises max cut to 9
    trees = template_trees()
    bad_five = (trees[0], trees[0], trees[2], trees[3], trees[4])
    bad_cuts = [
        sum(
            sum(1 for u, v in tr if (u in s) != (v in s))
            for tr in bad_five
        )
        for s in shores
    ]
    require(max(bad_cuts) == 9, "NC2 failed: expected max cut 9")
    return 2


def main():
    c_tpl = verify_template()
    c_lift, sep_count = verify_lifted_simple_graphs(15)
    c_nc = verify_negative_controls()
    total = c_tpl + c_lift + c_nc
    print(
        f"PENTAGON_THRESHOLD_PASS checks={total} fails=0 "
        f"lifted_t_max=15 sep_cases={sep_count} neg_ctrl={c_nc}"
    )


if __name__ == "__main__":
    main()
