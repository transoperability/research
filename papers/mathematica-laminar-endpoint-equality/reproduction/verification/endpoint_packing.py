"""Check endpoint cuts with explicit disjoint simple spanning-tree packings."""
from itertools import combinations


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def packing(vectors, n):
    edges = set()
    for tree in vectors:
        require(len(tree) == n - 1, "wrong spanning-tree edge count")
        require(all(0 <= a < b < n for a, b in tree), "not a simple tree")
        require(edges.isdisjoint(tree), "the packed trees share an edge")
        edges.update(tree)
        reached = {0}
        frontier = [0]
        for u in frontier:
            for a, b in tree:
                if u not in (a, b):
                    continue
                v = b if a == u else a
                if v not in reached:
                    reached.add(v)
                    frontier.append(v)
        require(len(reached) == n, "packed edge list is disconnected")
    return edges


def at_endpoint(vectors, n):
    edges = packing(vectors, n)
    t = len(vectors)
    vertex_set = set(range(n))

    def crosses_edge(shore, edge):
        a, b = edge
        return (a in shore) != (b in shore)

    shores = []
    coloring = {}
    for size in range(1, n):
        for items in combinations(range(1, n), size):
            shore = frozenset(items)
            if 2 * sum(crosses_edge(shore, e) for e in edges) <= 3 * t:
                shores.append(shore)
                coloring[shore] = sum(crosses_edge(shore, e) for e in vectors[0]) == 1

    crossings = []
    for first, second in combinations(shores, 2):
        if first & second and first - second and second - first and vertex_set - (first | second):
            require(coloring[first] != coloring[second], "mono-colored crossing at endpoint")
            crossings.append((first, second))
    return crossings


def one_sum(copies, base):
    combined = []
    for tree in base:
        enlarged = set()
        for copy in range(copies):
            def embed(v):
                return 6 * copy + v if v else 0
            enlarged.update((embed(a), embed(b)) for a, b in tree)
        combined.append(enlarged)
    return combined



def clique_path(offset, t, start):
    order = [start]
    for distance in range(1, t):
        order.extend([(start - distance) % (2 * t), (start + distance) % (2 * t)])
    order.append((start - t) % (2 * t))
    vertices = [offset + i for i in order]
    return {tuple(sorted((a, b))) for a, b in zip(vertices, vertices[1:])}


def minimum_simple_even_example(t):
    # C and A are opposite large regions. B and D are singletons.
    a = set(range(2 * t, 4 * t))
    b, d = 4 * t, 4 * t + 1
    vectors = []
    for i in range(t):
        tree = clique_path(0, t, i) | clique_path(2 * t, t, i)
        tree.update({(i, d), (i + 2 * t, d)})
        tree.add((i + 2 * t if i < t // 2 else i, b))
        vectors.append(tree)
    edges = packing(vectors, 4 * t + 2)
    for shore in (a | {b}, a | {d}):
        crossing_count = sum((left in shore) != (right in shore) for left, right in edges)
        require(2 * crossing_count == 3 * t, "the specified cut missed the endpoint")
    print(f"PASS: t={t}, {4 * t + 2} vertices, two specified crossing endpoint cuts")



def check_chain():
    copies = 3
    trees = []
    for i in range(2):
        tree = set()
        for block in range(copies):
            tree |= clique_path(4 * block, 2, i)
        tree |= {(4 * block + i, 4 * (block + 1) + i) for block in range(copies - 1)}
        a, b = 4 * copies, 4 * copies + 1
        tree.add((i, a))
        if i == 0:
            tree.add((a, b))
        else:
            tree.add((4 * (copies - 1) + i, b))
        trees.append(tree)
    edges = packing(trees, 4 * copies + 2)

    def cut_size(shore):
        return sum((u in shore) != (v in shore) for u, v in edges)

    require(cut_size({a, b}) == 3, "the central cut misses the endpoint")
    for length in (1, 2):
        shore = {a} | set(range(4 * length))
        require(cut_size(shore) == 3, "a crossing partner misses the endpoint")
    print("PASS: a single endpoint shore crosses two others")


def main():
    # Four regions: A={1}, B={2}, C={0}, D={3,4,5,6}.
    trees = (
        {(1, 2), (0, 3), (1, 3), (3, 4), (4, 5), (5, 6)},
        {(0, 2), (0, 4), (1, 4), (3, 5), (3, 6), (4, 6)},
    )
    crosses = at_endpoint(trees, 7)
    expected = {frozenset({1, 2}), frozenset({1, 3, 4, 5, 6})}
    require(len(crosses) == 1 and set(crosses[0]) == expected, "missing one-family obstruction")
    print("PASS: 7 vertices, two disjoint trees, crossing shores {1,2} and {1,3,4,5,6}")

    crosses = at_endpoint(one_sum(2, trees), 13)
    require(len(crosses) == 2, "missing two-pair obstruction")
    print("PASS: 13 vertices, two disjoint trees, exactly two crossing pairs")

    try:
        packing((trees[0], trees[0]), 7)
    except ValueError as error:
        require(str(error) == "the packed trees share an edge", "unexpected rejection path")
    else:
        raise SystemExit("FAIL: an overlapping packing was accepted")
    print("PASS: invalid packing rejected")

    check_chain()

    for t in (4, 6, 8):
        minimum_simple_even_example(t)


if __name__ == "__main__":
    main()
