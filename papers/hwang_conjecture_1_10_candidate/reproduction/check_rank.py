"""Finite regression for the sharp rank proof, with nonzero off-diagonal maps."""
from fractions import Fraction
from itertools import accumulate, combinations_with_replacement
from random import Random


def exact_rank(matrix):
    basis = {}
    for row in matrix:
        reduced = list(map(Fraction, row))
        for j, pivot in sorted(basis.items()):
            if reduced[j]:
                coefficient = reduced[j]
                reduced = [x - coefficient * y for x, y in zip(reduced, pivot)]
        j = next((i for i, value in enumerate(reduced) if value), None)
        if j is not None:
            basis[j] = [value / reduced[j] for value in reduced]
    return len(basis)


def operator(profile, x, bundle_map):
    offsets = [0, *accumulate(degree + 1 for degree in profile)]
    matrix = [[0] * offsets[-1] for _ in range(offsets[-1])]
    h, e, f = x
    for i, a in enumerate(profile):
        for k in range(a + 1):
            column = offsets[i] + k
            matrix[column][column] += h * (a - 2 * k)
            if k > 0:
                matrix[column - 1][column] += e * k
            if k < a:
                matrix[column + 1][column] += f * (a - k)
        for j, b in enumerate(profile):
            for power, coefficient in enumerate(bundle_map.get((i, j), ())):
                for k in range(b + 1):
                    matrix[offsets[i] + k + power][offsets[j] + k] += coefficient
    return matrix


def main():
    rng = Random(240405941)
    samples = nonzero_off_diagonal = 0
    types = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, -1), (2, 1, -1)]
    profiles = [p for length in range(1, 4) for p in combinations_with_replacement(range(1, 5), length)]
    for profile in profiles:
        lower = min(sum(profile), min(profile) + 1)
        projection = operator(profile, (0, 0, 0), {(0, 0): (1,)})
        nilpotent = operator(profile, (0, 1, 0), {})
        if min(exact_rank(projection), exact_rank(nilpotent)) != lower:
            raise ValueError(f"upper witness mismatch {profile}")
        for x in types:
            for _ in range(4):
                bundle_map = {}
                for i, a in enumerate(profile):
                    for j, b in enumerate(profile):
                        if a >= b:
                            bundle_map[i, j] = tuple(rng.randrange(-2, 3) for _ in range(a - b + 1))
                matrix = operator(profile, x, bundle_map)
                rank = exact_rank(matrix)
                if rank and rank < lower:
                    raise ValueError(f"lower rank counterexample {profile}: {x}, {bundle_map}, {rank} < {lower}")
                samples += 1
                if any(i != j and any(c) for (i, j), c in bundle_map.items()):
                    nonzero_off_diagonal += 1
    singular_extra = operator((1, 2), (0, 0, 0), {})
    singular_extra[0][2] = 1  # An illegal map O(2) -> O(1) on section spaces.
    if exact_rank(singular_extra) != 1:
        raise ValueError("unrestricted block negative control failed")
    print(f"PASS profiles={len(profiles)} operators={samples} off_diagonal={nonzero_off_diagonal} controls=1/1")


if __name__ == "__main__":
    main()
