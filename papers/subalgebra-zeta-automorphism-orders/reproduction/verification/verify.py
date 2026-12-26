"""Independent small-field bracket replay plus arbitrary-profile constructions."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod


def require(condition, message):
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=None)
def gaussian(field, n, k):
    if k < 0 or k > n:
        return 0
    if n == 0:
        return 1
    return gaussian(field, n - 1, k - 1) + field**k * gaussian(field, n - 1, k)


def subspaces(field, dim):
    for k in range(dim + 1):
        for pivots in combinations(range(dim), k):
            slots = [(r, c) for r, p in enumerate(pivots)
                     for c in range(p + 1, dim) if c not in pivots]
            for values in product(range(field), repeat=len(slots)):
                matrix = [[int(c == p) for c in range(dim)] for p in pivots]
                for (r, c), value in zip(slots, values):
                    matrix[r][c] = value
                yield pivots, tuple(map(tuple, matrix))


def bracket(a, b, diag, field):
    return (0,) + tuple(d * (a[0] * y - b[0] * x) % field
                        for x, y, d in zip(a[1:], b[1:], diag))


def contains(vector, pivots, basis, field):
    remainder = list(vector)
    for pivot, row in zip(pivots, basis):
        if remainder[pivot]:
            multiple = remainder[pivot]
            remainder = [(a - multiple * b) % field for a, b in zip(remainder, row)]
    return not any(remainder)


def classify(field, diag):
    standard = tuple(tuple(int(col == row) for col in range(len(diag) + 1))
                     for row in range(len(diag) + 1))
    records = set()
    tests = 0
    for pivots, basis in subspaces(field, len(standard)):
        is_sub = all(contains(bracket(a, b, diag, field), pivots, basis, field)
                     for a, b in combinations(basis, 2))
        is_ideal = all(contains(bracket(a, b, diag, field), pivots, basis, field)
                       for a, b in product(standard, basis))
        if is_sub:
            records.add((basis, is_ideal))
        tests += 1
    return records, tests


def expected_counts(field, diag):
    n = len(diag)
    stable = [1]
    for size in Counter(diag).values():
        coefficients = [0] * (len(stable) + size)
        for i, coefficient in enumerate(stable):
            for j in range(size + 1):
                coefficients[i + j] += coefficient * gaussian(field, size, j)
        stable = coefficients
    subs = tuple(gaussian(field, n, k) +
                 (field**(n - k + 1) * stable[k - 1] if k else 0)
                 for k in range(n + 2))
    return subs, tuple(stable) + (1,)


def verify_lattices():
    pairs = [
        (5, (1, 4), (1, 2)),
        (7, (1, 2, 4), (1, 2, 3)),
        (3, (1, 1, 1, 2), (2, 2, 2, 1)),
    ]
    tests = 0
    for field, first, second in pairs:
        left, count_left = classify(field, first)
        right, count_right = classify(field, second)
        require(left == right, "ambient subspaces or marked ideals differ")
        subs, ideals = expected_counts(field, first)
        actual = Counter(len(basis) for basis, _ in left)
        actual_ideals = Counter(len(basis) for basis, ideal in left if ideal)
        require(tuple(actual[k] for k in range(len(subs))) == subs, "subalgebra counts")
        require(tuple(actual_ideals[k] for k in range(len(ideals))) == ideals, "ideal counts")
        tests += count_left + count_right
    negative, _ = classify(5, (1, 1))
    distinct, _ = classify(5, (1, 2))
    require(negative != distinct, "a multiplicity change must be detected")
    return tests


def primitive(field):
    return next(a for a in range(1, field)
                if len({pow(a, j, field) for j in range(field - 1)}) == field - 1)


def color_stabilizer(field, coloring):
    return {a for a in range(1, field)
            if all(coloring.get(a * x % field) == weight for x, weight in coloring.items())}


def canonical_coloring(field, colors, order):
    quotient_size = (field - 1) // order
    primitive_element = primitive(field)
    residues = [color for color, size in enumerate(colors, 1) for _ in range(size // order)]
    return {
        pow(primitive_element, j, field): residues[j % quotient_size]
        for j in range(field - 1) if j % quotient_size < len(residues)
    }


def verify_orders():
    certificates = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for colors in product(range(p), repeat=3):
            used = sum(colors)
            if not 0 < used <= p - 1:
                continue
            bound = gcd(p - 1, gcd(*colors))
            possible = (p - 1,) if max(colors) == p - 1 else tuple(
                h for h in range(1, bound + 1) if bound % h == 0)
            for h in possible:
                coloring = canonical_coloring(p, colors, h)
                actual = Counter(coloring.values())
                require(tuple(actual[j] for j in range(1, 4)) == colors, "wrong profile")
                require(len(color_stabilizer(p, coloring)) == h, "wrong multiplier order")
                certificates += 1

    orders = []
    cases = [(5, (1, 4)), (5, (1, 2))]
    for p in (5, 7, 11, 13):
        cases += [(p, (1, p - 1)), (p, (2, p - 1))]
    for field, diag in cases:
        subtotal = 0
        for a, b, c, d in product(range(field), repeat=4):
            if (a * d - b * c) % field == 0:
                continue
            B = ((a, b), (c, d))
            subtotal += sum(
                all(B[i][j] * (diag[j] - scale * diag[i]) % field == 0
                    for i, j in product(range(2), repeat=2))
                for scale in range(1, field)
            )
        orders.append(field**2 * subtotal)
    require(orders[:2] == [800, 400], "independent matrix enumeration")
    expected = []
    for p in (5, 7, 11, 13):
        expected += [2 * p**2 * (p - 1)**2, p**2 * (p - 1)**2]
    require(orders[2:] == expected, "automorphism orders of Lee's pair")
    require({len(color_stabilizer(13, canonical_coloring(13, (6,), h)))
             for h in (1, 2, 3, 6)} == {1, 2, 3, 6}, "seven-dimensional example")
    return certificates


def check_profile_decoding():
    checked = 0
    for a, b, c in product(range(7), repeat=3):
        n = a + 2 * b + 3 * c
        if n == 0:
            continue
        field = a + b + c + 1
        encoded = a + b * (1 + field) + c * (1 + field + field**2)
        digits = []
        while encoded:
            encoded, digit = divmod(encoded, field)
            digits.append(digit)
        digits += [0] * (4 - len(digits))
        require(tuple(digits[i] - digits[i + 1] for i in range(3)) == (a, b, c),
                "failed to recover multiplicities from the coefficient")
        checked += 1
    unbalanced, _ = expected_counts(3, (1, 1, 1, 2))
    balanced, _ = expected_counts(3, (1, 1, 2, 2))
    require(unbalanced[2] != balanced[2], "equal eigenvalue count should not hide multiplicities")
    return checked


def main():
    subspace_tests = verify_lattices()
    certificates = verify_orders()
    profiles = check_profile_decoding()
    print(f"LEE_LIE_REPLAY_PASS subspaces={subspace_tests} stabilizers={certificates} "
          f"decoded={profiles} aut_F5=800,400 aut_F13_factors=1,2,3,6 distinct_checks=2 lee_pair_p=5,7,11,13")


if __name__ == "__main__":
    main()
