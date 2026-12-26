"""Replay the finite tables of Section 3 of main.tex directly on the 64 vertices of Q6."""

import argparse
from collections import Counter
from itertools import combinations

def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


VERTICES = range(64)
FULL = (1 << 64) - 1
BALLS = tuple(
    (1 << vertex) | sum(1 << (vertex ^ (1 << axis)) for axis in range(6))
    for vertex in VERTICES
)
PARTITIONS = ((3, 3, 7), (3, 4, 6), (3, 5, 5), (4, 4, 5))
PATH3 = (0, 1, 2)
PATH4 = (0, 1, 3, 7)
STAR4 = (0, 1, 2, 4)
SQUARE4 = (0, 1, 2, 3)


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def center_mask(words):
    return sum(1 << word for word in words)


def neighborhood(words):
    covered = 0
    for word in words:
        covered |= BALLS[word]
    return covered


def small_components():
    """Enumerate all 3-, 4-, and 5-vertex connected sets by connected growth."""
    shapes = {}
    for center in VERTICES:
        for first, second in combinations(range(6), 2):
            words = (center, center ^ (1 << first), center ^ (1 << second))
            shapes[center_mask(words)] = neighborhood(words)
    components = {3: shapes}
    for size in (4, 5):
        grown = {}
        for code, covered in components[size - 1].items():
            for vertex in vertices(covered & ~code):
                grown[code | (1 << vertex)] = covered | BALLS[vertex]
        components[size] = grown
    return components


def tight_three_counts(first, second_regions, last_size):
    counts = Counter()
    for second in second_regions:
        if first & second:
            continue
        remainder = FULL ^ first ^ second
        allowed = tuple(
            vertex for vertex in vertices(remainder)
            if BALLS[vertex] & remainder == BALLS[vertex]
        )
        if len(allowed) < last_size:
            counts["few centers"] += 1
        elif neighborhood(allowed) != remainder:
            counts["uncoverable point"] += 1
        else:
            raise RuntimeError(f"VERIFICATION_FAIL: {(first, second, last_size, allowed)}")
    return counts


def check_three(components, all_anchors):
    tight = {
        size: [area for area in cells.values() if area.bit_count() == 4 * size + 4]
        for size, cells in components.items()
    }
    require([len(tight[size]) for size in (3, 4, 5)] == [960, 4080, 11520], "tight counts")
    expected = [
        (150, 12), (411, 0), (612, 0), (216, 0), (261, 0),
    ]
    visited = []
    for first_size, second_size, last_size in PARTITIONS:
        if all_anchors:
            counts = Counter()
            for first in tight[first_size]:
                counts.update(tight_three_counts(first, tight[second_size], last_size))
            print(f"{(first_size, second_size, last_size)}: {len(tight[first_size])} anchors,"
                  f" {sum(counts.values())} disjoint pairs blocked", flush=True)
            continue
        anchors = (PATH3,) if first_size == 3 else (PATH4, SQUARE4)
        for anchor in anchors:
            counts = tight_three_counts(neighborhood(anchor), tight[second_size], last_size)
            row = (counts["few centers"], counts["uncoverable point"])
            visited.append(row)
            print(f"{(first_size, second_size, last_size)}, anchor {anchor}: {row}")
    if not all_anchors:
        require(visited == expected, "visited != expected")


def check_four_anchor(first, paths):
    """Cover the least-supported uncovered vertex at each path selection."""
    visits = Counter()

    def visit(covered, left, candidates):
        visits[left] += 1
        require(covered != FULL and left >= 1, "invalid recursion state")
        remaining = FULL ^ covered
        minimum = remaining.bit_count() - 16 * (left - 1)
        if minimum > 16:
            return
        eligible = []
        choices = [[] for _ in VERTICES]
        for code, area in candidates:
            new = area & remaining
            if new.bit_count() < minimum:
                continue
            eligible.append((code, area))
            for vertex in vertices(new):
                choices[vertex].append((code, area))
        pivot = min(vertices(remaining), key=lambda vertex: len(choices[vertex]))
        if left == 1:
            require(not choices[pivot], f"unexpected completion: {first}, {covered}")
            return
        for code, area in choices[pivot]:
            visit(covered | area, left - 1,
                  [(other, shadow) for other, shadow in eligible if not code & shadow])

    visit(first, 3, [(code, area) for code, area in paths.items() if not code & first])
    return visits[2], visits[1]


def check_four(components, all_anchors):
    if all_anchors:
        total = Counter()
        for first in components[4].values():
            total.update(dict(zip((2, 1), check_four_anchor(first, components[3]))))
        print(f"{len(components[4])} original four-vertex anchors;"
              f" {total[2]} first-path and {total[1]} second-path branches blocked", flush=True)
        return
    for shape, expected in ((PATH4, (75, 31)), (STAR4, (63, 75)), (SQUARE4, (106, 204))):
        counts = check_four_anchor(neighborhood(shape), components[3])
        require(counts == expected, "four-component counts mismatch")
        print(f"four components, anchor {shape}: {counts}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-anchors", action="store_true",
                        help="check every anchor on Q6 without normalizing by symmetry")
    options = parser.parse_args()
    components = small_components()
    require(len(components[3]) == 960 and len(components[4]) == 5360, "component counts")
    check_three(components, options.all_anchors)
    check_four(components, options.all_anchors)
    print("PASS: all possible component profiles of a 13-word local identifying code excluded.")


if __name__ == "__main__":
    main()
