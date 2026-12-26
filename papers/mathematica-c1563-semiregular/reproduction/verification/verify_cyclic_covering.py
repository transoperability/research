"""Reproduce the block-list and cyclic-orbit checks in the paper."""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POINTS = range(15)
PAIRS = set(combinations(POINTS, 2))
TRIPLES = set(combinations(POINTS, 3))


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def load_blocks(name, size):
    blocks = [
        tuple(sorted(map(int, line.split())))
        for line in (ROOT / "witnesses" / name).read_text().splitlines()
        if line.strip()
    ]
    check(len(blocks) == len(set(blocks)) == size, f"{name}: expected {size} distinct blocks")
    check(all(len(b) == len(set(b)) == 6 and set(b) <= set(POINTS) for b in blocks),
          f"{name}: invalid block")
    return blocks


def check_witnesses():
    covering = load_blocks("witness_31.txt", 31)
    near = load_blocks("best_30.txt", 30)
    triples_31 = {t for b in covering for t in combinations(b, 3)}
    triples_30 = {t for b in near for t in combinations(b, 3)}
    degrees = Counter(x for b in near for x in b)
    counts = Counter(p for b in near for p in combinations(b, 2))
    check(triples_31 == TRIPLES, "31-block list misses a triple")
    check(TRIPLES - triples_30 == {(4, 10, 13), (5, 6, 8)}, "30-block list has different missed triples")
    check(degrees == {x: 12 for x in POINTS}, "30-block list is not 12-regular")
    check(Counter(counts[p] for p in PAIRS) == {3: 3, 4: 69, 5: 33},
          "30-block list has different pair multiplicities")
    check({p for p in PAIRS if counts[p] == 3} == {(4, 13), (6, 8), (10, 13)},
          "incorrect pairs of multiplicity three")
    print("Witnesses: 455/455 and 453/455; degrees and pair multiplicities match")


def check_orbits():
    orbit_id = {}
    n_orbits = 0
    for triple in sorted(TRIPLES):
        if triple in orbit_id:
            continue
        for shift in POINTS:
            translate = tuple(sorted((x + shift) % 15 for x in triple))
            orbit_id[translate] = n_orbits
        n_orbits += 1
    check(len(orbit_id) == 455 and n_orbits == 31, "wrong number of triples or orbits")
    bases = [(0, *tail) for tail in combinations(range(1, 15), 5)]
    masks = set()
    for block in bases:
        mask = 0
        for triple in combinations(block, 3):
            mask |= 1 << orbit_id[triple]
        masks.add(mask)
    full = (1 << n_orbits) - 1
    tested = covering_pairs = 0
    for a, b in combinations_with_replacement(sorted(masks), 2):
        tested += 1
        if a | b == full:
            covering_pairs += 1
    check((len(bases), len(masks), tested, covering_pairs) == (2002, 335, 56280, 0),
          f"orbit counts differ: {len(bases)}, {len(masks)}, {tested}, {covering_pairs}")
    print("Cyclic exclusion PASS: 31 orbits, 2002 bases, 335 masks, 56280 pairs, 0 covers")


if __name__ == "__main__":
    check_witnesses()
    check_orbits()
