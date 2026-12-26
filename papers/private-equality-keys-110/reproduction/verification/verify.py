"""Exact checks for the ten-input upper bound and the spectral lower-bound proof."""

from collections import Counter
from itertools import combinations, product


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_affine_construction():
    q = 11
    keys = list(product(range(1, q), range(q)))
    require(len(keys) == 110, "wrong key count")
    equal = {(z, z): q - 1 for z in range(q)}
    unequal = {(z, t): 1 for z, t in product(range(q), repeat=2) if z != t}
    for x, y in product(range(10), repeat=2):
        counts = Counter(((a*x+b) % q, (a*y+b) % q) for a, b in keys)
        require(counts == (equal if x == y else unequal), ("transcript", x, y))

    def transcript(x, y):
        return Counter(((a*x+b) % q, (a*y+b) % q) for a, b in keys[:-1])

    require(transcript(0, 1) != transcript(0, 2), "deleted key should break privacy")
    print("PASS affine upper bound: 110 keys, 100 input pairs, deletion negative control")


def check_mass_budgets():
    survivors = []
    for mass in range(14, 20):
        for extra in range(20 - mass):
            small_cells = 67 if mass == 14 else mass * (23 - mass) // 2
            require(4 * (small_cells - 11 * extra) > 2*mass + extra,
                    ("ordinary cell incidence", mass, extra))
            for agreement in range(7, 10):
                needed = (11-agreement) * (agreement-3-extra//2)
                if needed <= 2 * (mass-12):
                    survivors.append((mass, extra, agreement))
    require(survivors == [(17, 2, 9), (18, 0, 9), (18, 1, 9), (19, 0, 9)],
            ("survivors", survivors))
    for mass, extra, agreement in survivors:
        choices = [
            (s, t) for s in range(2, mass + 1) for t in range(s, mass + 1)
            if max(0, agreement+1-2*s) + max(0, agreement+1-2*t) <= extra
            and s+t-4 <= mass-12
        ]
        expected = [(4, 5)] if mass == 17 else [(5, 5)] if mass == 18 else [(5, 5), (5, 6)]
        require(choices == expected, (mass, choices, expected))
    require(13 < 3*11 and 8 > 2+1, "odd mass or distinct links")
    print("PASS residual budget: 63 triples, four survivors before disagreement arguments")


def check_line_graph():
    size = 12
    infinity = size - 1
    matchings = [
        [tuple(sorted((center, infinity)))] + [
            tuple(sorted(((center-j) % infinity, (center+j) % infinity)))
            for j in range(1, (infinity+1)//2)
        ]
        for center in range(infinity)
    ]
    edges = [edge for matching in matchings for edge in matching]
    require(Counter(edges) == Counter(combinations(range(size), 2)), "not a one-factorization")
    rows = [tuple(next(i for i, edge in enumerate(matching) if v in edge)
                  for matching in matchings) for v in range(size)]
    require(len(set(rows)) == size, "star signatures must be distinct")

    def moments(weighted_rows):
        # Integer units of one half. Split stars should preserve the moments.
        single = Counter()
        pairs = Counter()
        for row, weight in weighted_rows:
            for i, symbol in enumerate(row):
                single[i, symbol] += weight
            for i, j in combinations(range(infinity), 2):
                pairs[i, row[i], j, row[j]] += weight
        return single, pairs

    stars = [(row, 2) for row in rows]
    single, pairs = moments(stars)
    require(len(single) == 66 and set(single.values()) == {4}, "marginal weights")
    require(len(pairs) == 660 and set(pairs.values()) == {2}, "joint weights")
    split = [(row, 1) for row in rows for _ in range(2)]
    require(moments(split) == (single, pairs), "duplicate-star control changed moments")
    require(len({row for row, _ in split}) < len(split), "duplicate-star negative control")
    require(moments(stars[:-1]) != (single, pairs), "missing-star negative control")

    adjacency = [[int(i != j and bool(set(e) & set(f))) for j, f in enumerate(edges)]
                 for i, e in enumerate(edges)]
    require(all(sum(row) == 20 for row in adjacency), "wrong degree")
    h = [[cell + 2*(i == j) for j, cell in enumerate(row)] for i, row in enumerate(adjacency)]
    for i, j in product(range(66), repeat=2):
        square = sum(h[i][k]*h[k][j] for k in range(66))
        require(square == 10*h[i][j]+4, ("integer Gram identity", i, j))
    print("PASS line graph: 66 cells, all 4356 identities, duplicate- and missing-star controls")


if __name__ == "__main__":
    check_affine_construction()
    check_mass_budgets()
    check_line_graph()
    print("PRIVATE_EQUALITY_110_REPLAY_PASS")
