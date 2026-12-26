"""Check shell identities by original Hamming distances and count triangle decompositions."""

from itertools import combinations
from pathlib import Path

from build_shell import PAIRS, WORD_PAIRS, TRIPLES, QUARTICS, zero_pair_graphs

HERE = Path(__file__).resolve().parent
CONTROL = HERE / "control120.txt"


def geometry_control():
    centers = set(map(int, CONTROL.read_text().split()))
    assert len(centers) == 120
    anchors = sorted(x for x in centers
                     if all(x == y or (x ^ y).bit_count() >= 3 for y in centers))
    assert len(anchors) == 6
    for origin in anchors:
        c = {x ^ origin for x in centers}
        assert not any(x.bit_count() in (1, 2) for x in c)
        excess = [sum((x ^ y).bit_count() <= 1 for y in c) - 1 for x in range(1024)]
        assert min(excess) >= 0
        r = {x: sum((x ^ y).bit_count() in (1, 2) for y in c) - 6 for x in WORD_PAIRS}
        t, q = set(TRIPLES) & c, set(QUARTICS) & c
        assert sum(r.values()) == 3 * len(t) + 6 * len(q) - 225
        for i in range(10):
            bit = 1 << i
            ri = sum(value for x, value in r.items() if x & bit)
            ti = sum(bool(x & bit) for x in t)
            qi = sum(bool(x & bit) for x in q)
            assert 2 * ti + 3 * qi == 45 + ri
        for x in WORD_PAIRS:
            tx = sum(y & x == x for y in t)
            total = sum(excess[y] for y in TRIPLES if y & x == x)
            assert total == 2 + 2 * r[x] - tx
        print(f"120-cover isolated anchor={origin} T={len(t)} Q={len(q)} R2={sum(r.values())}: PASS")


def decompositions(edges):
    lookup = {edge: [] for edge in edges}
    for tri in combinations(range(10), 3):
        border = frozenset(combinations(tri, 2))
        if border <= edges:
            for edge in border:
                lookup[edge].append((tri, border))

    def search(left, chosen):
        if not left:
            yield tuple(sorted(chosen))
            return
        def remaining(edge):
            return [(tri, face) for tri, face in lookup[edge] if face <= left]
        best = min((remaining(edge) for edge in left), key=len)
        for tri, face in best:
            yield from search(left - face, [*chosen, tri])

    return sorted(search(edges, []))


def verify_shape_counts():
    for k, (lengths, graph) in enumerate(zero_pair_graphs(), 1):
        dg = [{j if i == i0 else i for i, j in graph if i == i0 or j == i0}
              for i0 in range(10)]
        assert {len(n) for n in dg} == {3, 9}
        t = sum((9 + len(n)) // 2 for n in dg) // 3
        q = (75 - t) // 2
        leftovers = set(PAIRS) - graph
        sols = decompositions(leftovers)
        assert len(set(sols)) == len(sols)
        assert all({e for tri in row for e in combinations(tri, 2)} == leftovers for row in sols)
        print(f"zero shape{k} {lengths} T={t} Q={q} doubled_weight3={len(leftovers)//3}"
              f" triangle_decompositions={len(sols)}")
        if k == 5:
            assert len(sols) == 30
            print("Fano coordinate representative:", sols[0])


if __name__ == "__main__":
    geometry_control()
    verify_shape_counts()
