"""Exact finite part of the one-paw characterization."""
from collections import Counter
from itertools import combinations, permutations, product
from math import lcm, prod


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def edges_of_clique(order):
    return tuple(combinations(range(order), 2))


def colorings(matrix, order, edges):
    return sum(
        all(matrix[colors[i]][colors[j]] for i, j in edges)
        for colors in product(range(len(matrix)), repeat=order)
    )


def fails(matrix, order, edges, cliques):
    degrees_plus_one = [1 + sum(v in edge for edge in edges) for v in range(order)]
    exponent = lcm(*degrees_plus_one)
    left = colorings(matrix, order, edges) ** exponent
    right = prod(cliques[d] ** (exponent // d) for d in degrees_plus_one)
    return left < right


def positive_eigenvalues(matrix):
    (a, b, c), (_, d, e), (_, _, f) = matrix
    trace = a + d + f
    minors = a * d + a * f + d * f - b * b - c * c - e * e
    determinant = a * (d * f - e * e) - b * (b * f - c * e) + c * (b * e - c * d)
    coeffs = [z for z in (1, -trace, minors, -determinant) if z]
    return sum(u * v < 0 for u, v in zip(coeffs, coeffs[1:]))


def run():
    three_color_exception = ((0, 1, 0), (1, 1, 1), (0, 1, 1))
    orders = tuple(permutations(range(3)))
    exceptional = {
        tuple(tuple(three_color_exception[i][j] for j in p) for i in p)
        for p in orders
    }
    positions = [(i, j) for i in range(3) for j in range(i, 3)]
    matrices = []
    for bits in product((0, 1), repeat=len(positions)):
        h = [[0] * 3 for _ in range(3)]
        for (i, j), value in zip(positions, bits):
            h[i][j] = h[j][i] = value
        matrices.append(tuple(map(tuple, h)))
    require(len(set(matrices)) == 64 and len(exceptional) == 6, "Target census")
    cliques = {
        h: [0] + [colorings(h, n, edges_of_clique(n)) for n in range(1, 5)]
        for h in matrices
    }
    failing_globally = {h for h in matrices if positive_eigenvalues(h) > 1 and h not in exceptional}
    require(all(positive_eigenvalues(h) == 2 for h in exceptional), "Exceptional inertia")
    require(len(failing_globally) == 28, "Classification counts")
    paw = ((0, 1), (0, 2), (0, 3), (1, 2))
    paw_masks = {
        tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in paw))
        for p in permutations(range(4))
    }
    require(len(paw_masks) == 12, "Paw relabelings")
    examples = Counter()
    largest_other = 0
    for n in range(1, 5):
        possible_edges = edges_of_clique(n)
        for bits in product((0, 1), repeat=len(possible_edges)):
            edges = tuple(edge for edge, present in zip(possible_edges, bits) if present)
            exclusions = {h for h in matrices if fails(h, n, edges, cliques[h])}
            require(exclusions <= failing_globally, ("False exclusion", n, edges))
            universal = exclusions == failing_globally
            require(universal == (n == 4 and edges in paw_masks), ("Uniqueness", n, edges))
            examples[n] += 1
            if not universal:
                largest_other = max(largest_other, len(exclusions))
    for h in matrices:
        direct = colorings(h, 4, paw)
        closed = sum(
            sum(h[i]) * sum(h[i][j] * h[j][k] * h[k][i] for j, k in product(range(3), repeat=2))
            for i in range(3)
        )
        require(direct == closed, ("Paw contractions", h))
    require(examples == {1: 1, 2: 2, 3: 8, 4: 64}, "Source census")
    require(largest_other == 22, "Largest non-paw exclusion count")
    print("ONE_PAW_PASS targets=64 passes=36 rejects=28 graphs=75 comparisons=4800 universal_paws=12 other_max=22 contractions=64")


if __name__ == "__main__":
    run()
