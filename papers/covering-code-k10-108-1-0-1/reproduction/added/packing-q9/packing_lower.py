"""Bound Q9 overlaps by adding points to a maximal distance-three packing."""

from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "catalogues"
COUNTS = {36: 19502, 37: 732, 38: 58, 39: 3, 40: 1}
AXES = [1 << i for i in range(9)]
STEPS = [*AXES, *(a ^ b for a, b in combinations(AXES, 2))]
NEAR = [tuple(v ^ step for step in STEPS) for v in range(512)]
TEST = range(50, 54)


def load(k):
    tokens = iter(map(int, (INPUTS / f"obk_{k}.txt").read_text().split()))
    assert (next(tokens), next(tokens)) == (COUNTS[k], 9)
    for _ in range(COUNTS[k]):
        assert next(tokens) == k
        pack = tuple(next(tokens) for _ in range(k))
        assert len(set(pack)) == k and all(0 <= v < 512 for v in pack)
        assert all((u ^ v).bit_count() >= 3 for u, v in combinations(pack, 2))
        yield pack
    assert next(tokens, None) is None


def near_counts(pack, with_unique=False):
    distances = [0] * 512
    for u in pack:
        for v in NEAR[u]:
            distances[v] += 1
    order = sorted(d for d in distances if d)
    if with_unique:
        return order, [v for v, d in enumerate(distances) if d == 1]
    return order


def update_independence_bound(vertices, record):
    if len(vertices) <= record:
        return record
    edges = [
        sum(1 << j for j, w in enumerate(vertices) if 0 < (v ^ w).bit_count() <= 2)
        for v in vertices
    ]

    def has_independent(active, need):
        if need == 0:
            return True
        if active.bit_count() < need:
            return False
        pivot = max((i for i in range(len(vertices)) if (active >> i) & 1),
                    key=lambda i: (active & edges[i]).bit_count())
        if not active & edges[pivot]:
            return True
        rest = active ^ (1 << pivot)
        return has_independent(rest & ~edges[pivot], need - 1) or has_independent(rest, need)

    all_vertices = (1 << len(vertices)) - 1
    while has_independent(all_vertices, record + 1):
        record += 1
    return record


def check_punctures(pack, order):
    extended = [v | ((v.bit_count() % 2) << 9) for v in pack]
    for bit in range(10):
        lower = (1 << bit) - 1
        punctured = [(v & lower) | ((v >> (bit + 1)) << bit) for v in extended]
        assert near_counts(punctured) == order


def main():
    catalogs = {k: tuple(load(k)) for k in COUNTS}
    lower = {}
    for k in sorted(catalogs, reverse=True):
        best = {c: 1024 for c in TEST}
        cases = 0
        max_unique = 0
        independence = 0
        for parent in range(k, 41):
            for representative in catalogs[parent]:
                for pack in combinations(representative, k):
                    order, unique = near_counts(pack, with_unique=True)
                    if k >= 38:
                        check_punctures(pack, order)
                    assert len(order) >= max(TEST) - k
                    cases += 1
                    max_unique = max(max_unique, len(unique))
                    independence = update_independence_bound(unique, independence)
                    for c in TEST:
                        best[c] = min(best[c], 2 * sum(order[:c-k]))
        for c, bound in best.items():
            extra = c - k
            lower[k, c] = max(bound, 2 * extra + max(0, extra - independence))
        print(f"k={k}, packs/subsets={cases}, max unique={max_unique}, "
              f"max independent unique={independence}, "
              f"L(S) lower={[lower[k, c] for c in TEST]} at c={list(TEST)}")

    # Reconcile with the existing 168-cell table. Keep the 7 outstanding c=50
    # cells separate from the 48 independently established exclusions.
    sizes = Counter()
    for c in range(51, 54):
        for h in range(432 - 8 * c, 106 - c):
            if c+h < 62:
                continue
            overlap = 10 * c + h - 512
            size_minimum = c - overlap // 2
            if size_minimum < min(catalogs):
                continue
            bound = min(lower[k, c] for k in range(size_minimum, 41))
            if bound > overlap:
                print(f"EXCLUDE c{c}_u{h}: packing size {size_minimum}..40, L(S)={overlap} < {bound}")
                sizes[c] += 1
    print("New exclusions:", dict(sizes))


if __name__ == "__main__":
    main()
