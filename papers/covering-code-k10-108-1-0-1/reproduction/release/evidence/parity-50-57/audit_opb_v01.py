"""Rebuild the necessary rows from Hamming distances and check the four zero-slack inputs."""

import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path

from check_certs_v02 import load_opb, read_rows, require


POINTS = range(1024)
EVEN = [x for x in POINTS if x.bit_count() % 2 == 0]
ODD = [x for x in POINTS if x.bit_count() % 2 == 1]
PAIRS = [x for x in POINTS if x.bit_count() == 2]
TRIPLES = [x for x in POINTS if x.bit_count() == 3]
QUADS = [x for x in POINTS if x.bit_count() == 4]
ALL_PAIRS = set(PAIRS)
SLACK = {x: range(1024 + 3 * i, 1027 + 3 * i) for i, x in enumerate(EVEN)}


def row(rel, rhs, *groups):
    coefficients = Counter()
    for words, weight in groups:
        for word in words:
            coefficients[word] += weight
    return tuple(sorted((x, n) for x, n in coefficients.items() if n)), rel, rhs


def normalize(rows):
    return Counter(row(rel, rhs, *(([x], n) for x, n in terms)) for terms, rel, rhs in rows)


def base_rows():
    def neighbors(x, dist):
        return [y for y in POINTS if (y ^ x).bit_count() == dist]

    near = {x: neighbors(x, 1) for x in POINTS}
    yield from (row(">=", 1, ([x] + near[x], 1)) for x in POINTS)
    yield row("=", 50, (EVEN, 1))
    yield row("=", 57, (ODD, 1))
    yield row(">=", 1, ([0], 1))
    for x in EVEN:
        far = neighbors(x, 2)
        radius = near[x] + far
        i, j, k = SLACK[x]
        yield row(">=", 6, (radius, 1), ([x], 6), (SLACK[x], -1))
        yield row(">=", -6, (radius, -1), ([x], 49), (SLACK[x], 1))
        yield row(">=", -1, ([x, i], -1))
        yield row(">=", 0, ([i], 1), ([j], -1))
        yield row(">=", 0, ([j], 1), ([k], -1))
        yield row(">=", 4, (far, 1), ([x, i], 4))
        yield row(">=", -5, (far, -1), ([x, i], 40))
        yield row(">=", -45, (far, -1), ([x], -44))
        yield row(">=", -100, (near[x], -1), (far, -2), ([x], -97))
    yield row("=", 3, (range(1024, 2560), 1))
    for y, u in zip(ODD, range(2560, 3072)):
        yield row(">=", -2, ([y] + near[y], -1))
        yield row(">=", 0, (near[y], 1), ([u], -2))
        yield row(">=", -1, (near[y], -1), ([u], 1))
    yield row(">=", 26, (range(2560, 3072), 1))
    yield row(">=", -44, (range(2560, 3072), -1))


def zero_rows():
    yield from (row("=", 0, ([x], 1)) for x in POINTS if x.bit_count() in (1, 2))
    yield row("=", 0, ([v for x in PAIRS for v in SLACK[x]], 1))
    yield row("=", 75, (TRIPLES, 1), (QUADS, 2))
    for i in range(10):
        bit = 1 << i
        triples = [x for x in TRIPLES if x & bit]
        quads = [x for x in QUADS if x & bit]
        incident = [v for x in PAIRS if x & bit for v in SLACK[x]]
        yield row(">=", 5, (triples, 1))
        yield row("<=", 9, (triples, 1), (incident, -1))
        yield row("=", 45, (triples, 2), (quads, 3), (incident, -1))
        yield row("=", 6, (triples, 1), ([3072 + i], -3))
        yield row("=", 11, (quads, 1), ([3072 + i], 2))
    yield row(">=", 1, (range(3072, 3082), 1))
    yield row("<=", 3, (range(3072, 3082), 1))


def check_shape(tag, cycles, rows, base, common):
    if cycles:
        repeated = {1 | (1 << i) for i in range(1, 10)}
        start = 1
        for length in cycles:
            repeated.update((1 << (start + i)) | (1 << (start + (i + 1) % length)) for i in range(length))
            start += length
    else:
        repeated = {x for x in PAIRS if x & 7}
    required = base + common + Counter(
        row("=", 1 + int(x in repeated), ([y for y in TRIPLES if x & y == x], 1))
        for x in PAIRS
    )
    require(not required - rows, f"type {tag} missing base or pair rows")
    residual = rows - required
    marked = []
    for x in TRIPLES:
        terms = [x] + [y for y in QUADS if (x ^ y).bit_count() == 1]
        single, double = row("=", 1, (terms, 1)), row("=", 2, (terms, 1))
        require(residual[single] + residual[double] == 1, f"type {tag} multiplicity for {x}")
        if residual[double]:
            marked.append(x)
    require(sum(residual.values()) == len(TRIPLES), f"type {tag} extra constraints")
    decomposition = Counter(pair for x in marked for pair in PAIRS if x & pair == pair)
    require(decomposition == Counter(ALL_PAIRS - repeated), f"type {tag} marker topology")
    print(f"type {tag}: base=7174 common=109 pair=45 triple=120 marked={len(marked)} all accounted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("opb_dir", type=Path)
    args = parser.parse_args()
    base = Counter(base_rows())
    variables, base_actual = read_rows(args.base.read_bytes())
    require(variables == 3072 and base == normalize(base_actual), "base model mismatch")
    common = Counter(zero_rows())
    for tag, cycles in ((1, (9,)), (2, (3, 6)), (4, (3, 3, 3)), (5, ())):
        _, _, _, rows = load_opb(args.opb_dir, f"shell0_refined{tag}")
        check_shape(tag, cycles, normalize(rows), base, common)
    print("ALL_FOUR_OPB_ROWS_MATCH_ORIGINAL_GEOMETRY")


if __name__ == "__main__":
    main()
