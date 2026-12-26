"""Check the small obstruction to tiling Q6 with neighborhoods of three-vertex paths."""

from collections import Counter
from itertools import combinations, product

def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAIL: " + msg)


Q6 = frozenset(range(64))
COORDINATE_PAIRS = tuple(combinations(range(6), 2))
CASES = {
    (28, 29, 30): (2, 36),
    (28, 29, 60): (4, 14),
    (29, 28, 31): (4, 7),
    (29, 28, 61): (4, 7),
    (60, 44, 28): (1, 13),
    (60, 52, 28): (4, 21),
    (60, 61, 28): (4, 7),
}


def neighborhoods():
    return {
        (center, center ^ (1 << first), center ^ (1 << second)):
            frozenset(
                vertex for vertex in Q6
                if min((vertex ^ word).bit_count() for word in (
                    center, center ^ (1 << first), center ^ (1 << second)
                )) <= 1
            )
        for center in sorted(Q6)
        for first, second in COORDINATE_PAIRS
    }


def permute(vertex, swaps):
    for left, swap in zip((0, 2, 4), swaps):
        if swap and ((vertex >> left) ^ (vertex >> (left + 1))) & 1:
            vertex ^= 3 << left
    return vertex


def orbit(path):
    images = set()
    for swaps in product((False, True), repeat=3):
        center, first, second = (permute(word, swaps) for word in path)
        first, second = sorted((first, second), key=lambda word: center ^ word)
        images.add((center, first, second))
    return images


def verify():
    shapes = neighborhoods()
    require(len(shapes) == 960 and all(len(sites) == 16 for sites in shapes.values()), "shapes count/size")
    first = shapes[0, 1, 2]
    require(12 not in first, "12 in first")
    residual = {path: sites for path, sites in shapes.items() if sites.isdisjoint(first)}
    require(len(residual) == 162, "residual count")
    seconds = {path for path, sites in residual.items() if 12 in sites}
    require(len(seconds) == 23, "seconds count")

    seen = set()
    for path, (count, gap) in CASES.items():
        images = orbit(path)
        require(len(images) == count and images <= seconds and seen.isdisjoint(images), "orbit mismatch")
        seen.update(images)
        second = residual[path]
        require(gap not in first | second, "gap in first|second")
        require(all(gap not in sites for sites in residual.values() if sites.isdisjoint(second)), "gap covered")
    require(seen == seconds, "seen != seconds")
    print("PASS: 7/7 orbit representatives cover all 23 second paths and block a vertex each.")

    gaps = Counter()
    for path in sorted(seconds):
        second = residual[path]
        candidates = (sites for sites in residual.values() if sites.isdisjoint(second))
        uncovered = Q6 - first - second - frozenset().union(*candidates)
        require(uncovered, "no uncovered vertex")
        gaps[min(uncovered)] += 1
    print("PASS: 23/23 second paths independently blocked without orbit reduction.")
    print(f"PASS: first-path-normalized exact tilings = 0. Gap counts: {dict(sorted(gaps.items()))}")


if __name__ == "__main__":
    verify()
