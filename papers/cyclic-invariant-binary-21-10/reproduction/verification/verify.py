#!/usr/bin/env python3
"""Exact orbit census and a 32-word cyclic-invariant binary code."""
from collections import Counter
from itertools import combinations

N = 21
MASK = (1 << N) - 1
popcount = getattr(int, "bit_count", lambda word: bin(word).count("1"))


def rotate(word):
    return ((word << 1) | (word >> (N - 1))) & MASK


def orbit(word):
    result = [word]
    shifted = rotate(word)
    while shifted != word:
        result.append(shifted)
        shifted = rotate(shifted)
    return tuple(result)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def enumerate_orbits():
    seen = bytearray(1 << N)
    total_counts = Counter()
    admissible = []
    for word in range(1 << N):
        if seen[word]:
            continue
        block = orbit(word)
        for rotation in block:
            seen[rotation] = 1
        total_counts[len(block)] += 1
        if all(popcount(word ^ rotation) >= 10 for rotation in block[1:]):
            admissible.append(block)
    return total_counts, admissible


def compatible(left, right):
    return min(popcount(left[0] ^ word) for word in right) >= 10


def main():
    total_counts, blocks = enumerate_orbits()
    expected_total = {1: 2, 3: 2, 7: 18, 21: 99858}
    require(total_counts == expected_total, f"Unexpected total orbit counts: {total_counts}")
    require(
        sum(length * count for length, count in total_counts.items()) == (1 << N),
        "Orbit word-count partition does not sum to 2^21",
    )

    counts = Counter(map(len, blocks))
    require(counts == {1: 2, 3: 2, 7: 4, 21: 2808}, f"Unexpected admissible orbit totals: {counts}")
    require(
        sum(len(block) == 21 and popcount(block[0]) >= 10 for block in blocks) == 2396,
        "Zero-compatible 21-orbit count changed",
    )

    edges = Counter()
    for left, right in combinations(blocks, 2):
        if compatible(left, right):
            edges[tuple(sorted((len(left), len(right))))] += 1
    expected = {
        (1, 1): 1,
        (1, 3): 2,
        (1, 7): 4,
        (1, 21): 4792,
        (3, 7): 8,
        (3, 21): 456,
        (7, 21): 52,
    }
    require(edges == expected, f"Unexpected orbit compatibility totals: {edges}")
    require(
        all(popcount(block[0]) not in (10, 11) for block in blocks if len(block) in (3, 7)),
        "A short nonconstant orbit is compatible with both constants",
    )

    # Witness attainment
    witness_blocks = [orbit(word) for word in (0, 72031, 478877, 898779)]
    require([len(block) for block in witness_blocks] == [1, 21, 7, 3], "Witness lengths changed")
    words = [word for block in witness_blocks for word in block]
    require(len(set(words)) == len(words) == 32, "Witness size or distinctness failed")
    minimum = min(popcount(a ^ b) for a, b in combinations(words, 2))
    require(minimum == 10, f"Witness distance changed: {minimum}")
    require(all(rotate(word) in words for word in words), "Witness is not rotation-invariant")

    # Negative controls: distance-1 failure and non-admissible period-7 orbit
    require(not compatible(orbit(1), orbit(0)), "Distance-one negative control failed")
    non_admissible_7 = orbit(0b000000100000010000001)
    require(len(non_admissible_7) == 7, "Period-7 negative control orbit length changed")
    require(
        any(popcount(non_admissible_7[0] ^ rot) < 10 for rot in non_admissible_7[1:]),
        "Period-7 negative control unexpectedly admissible",
    )

    print(
        f"CYCLIC_21_10_PASS max_size=32 total_orbits={sum(total_counts.values())} "
        f"admissible={len(blocks)} compatible_pairs={sum(edges.values())} witness=32 min_distance=10"
    )


if __name__ == "__main__":
    main()
