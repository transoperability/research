"""Exact enumeration of square, balanced, cyclic three-symbol ACFU arrays."""
from itertools import combinations, permutations
from math import gcd

N = 9
POINTS = frozenset(range(N))
EXAMPLE = ((0, 1, 3), (2, 4, 7), (5, 6, 8))


def differences(block):
    return {(x - y) % N for x in block for y in block if x != y}


def parallel_classes(base, width):
    blocks = [frozenset((a+s) % width for a in base) for s in range(width)]
    copies = width // len(base)
    return sum(len(set().union(*group)) == width for group in combinations(blocks, copies))


def canon(blocks):
    return min(tuple(sorted(tuple(sorted((a * x + b) % N for x in block)) for block in blocks))
               for a in range(1, N) if gcd(a, N) == 1 for b in range(N))


def check_cyclic():
    partitions = []
    total = 0
    for left in combinations(range(N), 3):
        for middle in combinations(sorted(POINTS - set(left)), 3):
            right = tuple(sorted(POINTS - set(left) - set(middle)))
            total += 1
            blocks = left, middle, right
            if all(len(differences(block)) == 6 for block in blocks):
                partitions.append(blocks)
    if EXAMPLE not in partitions or total != 1680:
        raise ValueError('incomplete cyclic enumeration')
    for blocks in partitions:
        for b in blocks:
            if parallel_classes(b, N) or parallel_classes({(-x) % N for x in b}, N):
                raise ValueError('a resolving class in the cyclic ternary case')
    orbit_reps = sorted({canon(blocks) for blocks in partitions})
    print('ternary ordered balanced base rows:', total)
    print('valid ternary cyclic arrays:', len(partitions))
    print('affine-and-symbol orbit representatives:', orbit_reps)
    print('parallel classes in either orientation of every layer: 0')

    word = {p: symbol for symbol,b in enumerate(EXAMPLE) for p in b}
    array = [[word[(seed - row) % N] for seed in range(N)] for row in range(N)]
    for orientation in (array, list(zip(*array))):
        if any(row.count(c) != 3 for row in orientation for c in range(3)):
            raise ValueError('explicit witness not doubly balanced')
        if any(sum(x == y == c for x,y in zip(left,right)) > 1
               for left,right in combinations(orientation,2) for c in range(3)):
            raise ValueError('explicit witness has an excessive fixed-colour collision')
    for b in EXAMPLE:
        not_hit = POINTS - {0} - differences(b)
        print('witness', b, 'disjoint shifts:', sorted(not_hit))
    print('explicit witness PASS')


def check_binary():
    points = set(range(4))
    blocks = list(combinations(points, 2))
    base_rows = 0
    valid = 0
    for selected in permutations(blocks, 4):
        base_rows += 1
        if any(sum(x in b for b in selected) != 2 for x in points):
            continue
        valid += 1
        for color in (0,1):
            rows = [set(b) if color == 0 else points - set(b) for b in selected]
            cols = [{i for i,b in enumerate(rows) if j in b} for j in points]
            for layer in (rows, cols):
                if not any(len(a | b) == 4 for a,b in combinations(layer, 2)):
                    raise ValueError('nonresolvable balanced binary control')
    print('binary ordered row choices:', base_rows, 'doubly balanced:', valid)
    print('binary layers and duals resolvable PASS')


if __name__ == '__main__':
    check_cyclic()
    check_binary()
