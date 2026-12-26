"""Exact rational verifier for Section 4 (Sparse Support Classification and
Codimension-Two Numerical Characterization) of Zero-Block Coordinate Projection
Volumes (Version 1.0.1).

Pure Python 3 standard library (fractions, itertools, sys only). Zero floats,
zero asserts. Supports dual-mode (-I -S -B and -I -S -B -O) and --negative
(exit code 2).
"""
from fractions import Fraction as F
from itertools import combinations
import sys


def require(condition, description):
    if not condition:
        sys.stdout.write(f"VERIFICATION_FAILED: {description}\n")
        sys.exit(1)


def det2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def determinant(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum(
        (-1) ** j * a * determinant([row[:j] + row[j + 1:] for row in rows[1:]])
        for j, a in enumerate(rows[0])
        if a
    )


def ptolemy(values, n):
    for a, b, c, d in combinations(range(n), 4):
        products = [
            values[a, b] * values[c, d],
            values[a, c] * values[b, d],
            values[a, d] * values[b, c],
        ]
        if 2 * max(products) != sum(products):
            return False
    return True


def check_parallelotope(vectors):
    n = len(vectors)
    pairs = tuple(combinations(range(n), 2))
    minors = {(i, j): det2(vectors[i], vectors[j]) for i, j in pairs}
    a, b = next(pair for pair, value in minors.items() if value)
    delta = F(minors[a, b])
    complement = [i for i in range(n) if i not in (a, b)]
    basis = [[int(i == j) for j in complement] for i in range(n)]
    basis[a] = [-det2(vectors[j], vectors[b]) / delta for j in complement]
    basis[b] = [-det2(vectors[a], vectors[j]) / delta for j in complement]
    for row in basis:
        row[0] *= abs(delta)
    require(
        all(
            sum(vectors[i][k] * basis[i][j] for i in range(n)) == 0
            for k in range(2)
            for j in range(n - 2)
        ),
        "kernel basis",
    )
    volumes = {
        (i, j): abs(
            determinant([row for k, row in enumerate(basis) if k not in (i, j)])
        )
        for i, j in pairs
    }
    require(
        volumes == {pair: abs(value) for pair, value in minors.items()},
        "projection determinants",
    )
    require(ptolemy(volumes, n), "Ptolemy")
    return volumes


def main():
    neg_mode = "--negative" in sys.argv[1:]

    # Build the weighted K(2,2) plus isolate witness and check its two negative controls
    values = check_parallelotope([(1, 0), (2, 0), (0, 3), (0, 4), (0, 0)])
    require(
        {pair: w for pair, w in values.items() if w}
        == {(0, 2): 3, (0, 3): 4, (1, 2): 6, (1, 3): 8},
        "weighted K(2,2) plus isolate",
    )
    perturbed = dict(values)
    perturbed[1, 3] += 1
    disjoint_edges = {
        pair: int(pair in ((0, 1), (2, 3))) for pair in combinations(range(5), 2)
    }

    if neg_mode:
        require(not ptolemy(perturbed, 5), "same support, impossible weights")
        require(not ptolemy(disjoint_edges, 5), "disjoint edges obstruction")
        print("NEGATIVE_CONTROL_CERTIFIED: sparse_ptolemy_obstructions=2")
        sys.exit(2)

    require(not ptolemy(perturbed, 5), "same support, impossible weights")
    require(not ptolemy(disjoint_edges, 5), "disjoint edges obstruction")

    count = 1
    for n in range(4, 9):
        for isolates in range(n - 1):
            for size in range(1, n - isolates):
                check_parallelotope(
                    [(i + 1, 0) for i in range(size)]
                    + [(j + 1, j + 1) for j in range(n - isolates - size)]
                    + [(0, 0)] * isolates
                )
                count += 1
    print(f"SPARSE_PROJECTION_CONSTRUCTIONS_PASS: {count}")
    print("SPARSE_NEGATIVE_CONTROLS_INLINE_PASS: 2")
    print("ALL_SPARSE_VERIFICATIONS_PASSED")


if __name__ == "__main__":
    main()
