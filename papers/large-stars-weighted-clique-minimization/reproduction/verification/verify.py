"""Integer checks for the large-star criterion and the two-color theorem."""
from itertools import combinations, product
from math import comb, prod


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def clique_by_assignments(matrix, order):
    return sum(
        prod(matrix[colors[i]][colors[j]] for i, j in combinations(range(order), 2))
        for colors in product(range(len(matrix)), repeat=order)
    )


def cycle(matrix, order):
    dimension = len(matrix)
    powers = [[int(i == j) for j in range(dimension)] for i in range(dimension)]
    for _ in range(order):
        powers = [
            [sum(row[k] * matrix[k][j] for k in range(dimension)) for j in range(dimension)]
            for row in powers
        ]
    return sum(powers[i][i] for i in range(dimension))


def matching_reward_clique(order):
    weight = 0
    for a in range(order + 1):
        for b in range(order - a + 1):
            for c in range(order - a - b + 1):
                d = order - a - b - c
                multiplicity = comb(order, a) * comb(order-a, b) * comb(order-a-b, c)
                weight += multiplicity * 2**(a*d + b*c)
    return weight


def first_star_failure(matrix, clique, max_leaves):
    row_sums = [sum(row) for row in matrix]
    total_weight = sum(row_sums)
    for leaves in range(1, max_leaves + 1):
        clique_order = leaves + 1
        left = sum(row_sum**leaves for row_sum in row_sums)
        if left**(2 * clique_order) < total_weight**(leaves * clique_order) * clique(clique_order)**2:
            return leaves
    return None


def run():
    target = ((1, 1, 1, 2), (1, 1, 2, 1), (1, 2, 1, 1), (2, 1, 1, 1))
    for m in range(2, 8):
        direct = clique_by_assignments(target, m)
        require(direct == matching_reward_clique(m), ("Clique count", m))
    require(matching_reward_clique(7) == 1832044, "Seven-vertex clique count")
    require(first_star_failure(target, matching_reward_clique, 6) == 6, "First star witness")
    for r in range(3, 31):
        observed = cycle(target, r)
        require(observed == 5**r + 1 + 2*(-1)**r, ("Spectral cycle count", r))
        require(observed**3 >= 124**r, ("Cycle comparison", r))
    require(25 >= 20 and 25**2 < 2*20**2, "Diagonal and large-star criteria")
    all_ones = ((1, 1), (1, 1))
    loopless_edge = ((0, 1), (1, 0))
    for control in (all_ones, loopless_edge):
        require(first_star_failure(control, lambda m: clique_by_assignments(control, m), 6) is None, "Star control")
    two_color_cases = 0
    for a, b, c in product(range(6), repeat=3):
        matrix = ((a, c), (c, b))
        passes = cycle(matrix, 4)**3 >= clique_by_assignments(matrix, 3)**4
        require(passes == (a*b <= c*c), ("Two-color test", a, b, c))
        two_color_cases += 1
    print(
        "LARGE_STAR_PASS exact_clique_counts=6 first_failed_star=6 "
        "cycle_checks=28 two_color_checks=" + str(two_color_cases) + " controls=2/2"
    )


if __name__ == "__main__":
    run()
