from itertools import product
from math import gcd


def scale(k, point, moduli):
    return tuple(k * x % m for x, m in zip(point, moduli))


groups = points = normalize_only = 0
zero = (0, 0)
for n, h in product(range(2, 11), repeat=2):
    if gcd(n, h) != 1:
        continue
    factors = n, h
    residue = h * pow(h, -1, n)
    actual, admissible = set(), set()
    for point in product(range(n), range(h)):
        p, q = scale(residue, point, factors), scale(1 - residue, point, factors)
        summed = tuple((x + y) % m for x, y, m in zip(p, q, factors))
        if not (summed == point and scale(n, p, factors) == zero
                and scale(h, q, factors) == zero and scale(residue, p, factors) == p):
            raise RuntimeError("coprime projection mismatch")
        if p == point and point != zero:
            actual.add(point)
        if scale(n, point, factors) == zero and point != zero:
            admissible.add(point)
        normalize_only += p != zero and p != point
        points += 1
    if actual != admissible or len(actual) != n - 1:
        raise RuntimeError("validation set mismatch")
    groups += 1
print(f"SUBGROUP_VALIDATION_PASS groups={groups} points={points} normalization_only={normalize_only}")
