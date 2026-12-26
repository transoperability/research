"""Integer verification of complete-multipartite cycle-complement decompositions."""

from collections import Counter
from itertools import combinations
from math import gcd


CASES = {
    11: (118, 59, (29, 11, 22, 33), ((683, 11), (727, 3), (731, 9), (887, 5))),
    13: (344, 344, (176, 91, 130, 104, 52),
         ((2731, 26), (2907, 19), (2935, 4), (3511, 17), (3823, 3))),
}


def parts_of(n, mask):
    remaining = {i for i in range(n) if (mask >> i) & 1}
    parts = []
    while remaining:
        todo = [remaining.pop()]
        part = set(todo)
        while todo:
            node = todo.pop()
            neighbors = {(node - 1) % n, (node + 1) % n} & remaining
            part.update(neighbors)
            remaining.difference_update(neighbors)
            todo.extend(neighbors)
        parts.append(part)
    return parts


def cyclic_distance(n, a, b):
    return min((a - b) % n, (b - a) % n)


def edges_of(parts):
    return [(a, b) for left, right in combinations(parts, 2) for a in left for b in right]


def verify_case(n, threshold, denominator, weights, motifs):
    edge_counts, loads = Counter(), Counter()
    for mask, copies in motifs:
        parts = parts_of(n, mask)
        for offset in range(n):
            shifted = [{(v + offset) % n for v in part} for part in parts]
            for a, b in edges_of(shifted):
                edge_counts[tuple(sorted((a, b)))] += copies
            for part in shifted:
                for a in part:
                    loads[a] += copies

    distances = Counter()
    ideal_graph = set()
    for a, b in combinations(range(n), 2):
        distance = cyclic_distance(n, a, b)
        expect = threshold if distance > 1 else 0
        if edge_counts[a, b] != expect:
            raise RuntimeError(("wrong coverage", n, a, b, edge_counts[a, b], expect))
        distances[distance] += 1
        if expect:
            ideal_graph.add((a, b))
    if set(loads) != set(range(n)) or len(set(loads.values())) != 1:
        raise RuntimeError(("unbalanced participant loads", n, loads))
    load = loads[0]
    if load * denominator != threshold * sum(weights):
        raise RuntimeError(("primal and dual disagree", n))

    # Independently recover the dual of the original consecutive access structure.
    full = (1 << n) - 1
    arcs = [sum(1 << ((a + j) % n) for j in range(n - 2)) for a in range(n)]
    pair_masks = [(1 << a) | (1 << b) for a, b in ideal_graph]
    for coalition in range(1 << n):
        complement = full ^ coalition
        is_dual_qualified = all(complement & arc != arc for arc in arcs)
        if is_dual_qualified != any(coalition & pair == pair for pair in pair_masks):
            raise RuntimeError(("dual mismatch", n, coalition))

    # Any permitted complete multipartite motif on a subset must place each
    # induced cycle component in one part. Splitting between components maximizes
    # its dual weight because the weights are nonnegative.
    tight = 0
    for mask in range(1 << n):
        parts = parts_of(n, mask)
        weighted_edges = sum(weights[cyclic_distance(n, a, b) - 2] for a, b in edges_of(parts))
        cost = sum(len(part) for part in parts)
        if weighted_edges > denominator * cost:
            raise RuntimeError(("invalid dual motif", n, mask))
        tight += weighted_edges == denominator * cost
    common = gcd(load, threshold)
    print(f"n={n}: {len(ideal_graph)} edges x {threshold}, every load={load}, ratio={load//common}/{threshold//common}")
    print(f"  PASS: {1 << n} coalition dual checks and {1 << n} motif inequalities; {tight} tight subsets")
    return load


def main():
    for n, data in CASES.items():
        threshold, denominator, weights, motifs = data
        verify_case(n, threshold, denominator, weights, motifs)
        first, *other = motifs
        mutated = ((first[0], first[1] - 1), *other)
        try:
            verify_case(n, threshold, denominator, weights, mutated)
        except RuntimeError as error:
            if error.args[0][0] != "wrong coverage":
                raise
        else:
            raise RuntimeError(("coverage negative control failed", n))
    print("PASS: both one-copy deletion controls rejected")


if __name__ == "__main__":
    main()
