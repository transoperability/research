"""Check the graph, independent sets, and exact weighted cover witnesses."""

from fractions import Fraction as F
from itertools import combinations


def confusable(u, v):
    if u > v:
        return confusable(v, u)
    if u < 4:
        a, b = divmod(u, 2)
        return (
            v < 4
            or v == 4 + a
            or v == 6 + b
            or v == 8 + 2 * b + a
        )
    if u < 6:
        return 6 <= v < 8 or (v >= 8 and (v - 8) % 2 == u - 4)
    if u < 8:
        return v >= 8 and (v - 8) // 2 == u - 6
    return False


CLIQUES = (
    (0, 1, 2, 3),
    (0, 4, 6, 8),
    (2, 5, 6, 9),
    (1, 4, 7, 10),
    (3, 5, 7, 11),
)


def cover(weights, silent_weight):
    for vertex in range(12):
        required = F(1) if vertex < 8 else silent_weight
        mass = sum(weight for cl, weight in zip(CLIQUES, weights) if vertex in cl)
        if mass < required:
            raise ValueError((vertex, mass, required))


def independent(vertices):
    if any(confusable(i, j) for i, j in combinations(vertices, 2)):
        raise ValueError(vertices)


def main():
    edge_set = {(i, j) for i, j in combinations(range(12), 2) if confusable(i, j)}
    cover_edges = {pair for cl in CLIQUES for pair in combinations(cl, 2)}
    if len(edge_set) != 30 or edge_set != cover_edges:
        raise ValueError("Edge list mismatch")
    print("30 graph edges agree with the five cliques")

    midpoint = (F(7, 3) + F(5, 2)) / 2
    if midpoint != F(29, 12):
        raise ValueError("The original midpoint is off chord")
    cover([F(1, 2)] * 5, F(1, 2))
    print("Exact midpoint and five half-weight cliques")

    # The coverage differences are affine on this closed interval.
    for w in (F(1, 2), F(1)):
        coeffs = (1 - w, w, w, w, w)
        cover(coeffs, w)
        if sum(coeffs) != 1 + 3 * w:
            raise ValueError("Incorrect cover value")
    independent((0, 9, 10, 11))
    print("1+3w: affine cover endpoints and independent witness")

    # On the final ray the residuals at w=1 are nonnegative and
    # increasing w preserves coverage because each vertex is covered at least once.
    cover((0, 1, 1, 1, 1), F(1))
    independent((8, 9, 10, 11))
    print("4w: ray coverage and silent independent witness")
    print("PASS")


if __name__ == "__main__":
    main()
