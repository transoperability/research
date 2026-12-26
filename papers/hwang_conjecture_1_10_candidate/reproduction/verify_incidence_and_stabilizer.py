"""Independent exact incidence and stabilizer checks for the proof candidate."""

from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import sys

# Isolated mode omits the script directory. Use the helper from this archive.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_rank import exact_rank


def four_block_coefficients(output_block, input_block):
    """Coefficients of evaluation (1,z) A (-z,1)^T for a 2 by 2 block A."""
    row_start, column_start = 2 * output_block, 2 * input_block
    coeffs = [[0] * 16 for _ in range(3)]
    coeffs[0][4 * row_start + column_start + 1] = 1
    coeffs[1][4 * row_start + column_start] = -1
    coeffs[1][4 * (row_start + 1) + column_start + 1] = 1
    coeffs[2][4 * (row_start + 1) + column_start] = -1
    return coeffs


def stabilizer_dimensions():
    lower_off_diagonal = four_block_coefficients(1, 0)
    upper_off_diagonal = four_block_coefficients(0, 1)
    diagonal_difference = [
        [left - right for left, right in zip(a, b)]
        for a, b in zip(four_block_coefficients(0, 0), four_block_coefficients(1, 1))
    ]
    curve_constraints = lower_off_diagonal + upper_off_diagonal + diagonal_difference
    point_constraints = [
        four_block_coefficients(i, j)[0] for i in range(2) for j in range(2)
    ]
    return 16 - exact_rank(curve_constraints), 16 - exact_rank(point_constraints)


def evaluation_nullity(degrees, points):
    dimension = sum(a + 1 for a in degrees)
    rows = []
    offset = 0
    for degree in degrees:
        for point in points:
            row = [0] * dimension
            row[offset : offset + degree + 1] = [point**k for k in range(degree + 1)]
            rows.append(row)
        offset += degree + 1
    return dimension - exact_rank(rows)


def check_incidence():
    profiles = [
        profile
        for size in range(1, 4)
        for profile in combinations_with_replacement(range(6), size)
    ]
    points = tuple(Fraction(x, 3) for x in (0, -1, 2, -4, 5, -7, 8, -10))
    matrices = 0
    for profile in profiles:
        highest_degree = max(profile)
        nullities = []
        for j in range(highest_degree + 3):
            actual = evaluation_nullity(profile, points[:j])
            predicted = sum(max(a + 1 - j, 0) for a in profile)
            if actual != predicted:
                raise ValueError(f"incidence nullity mismatch: {profile}, j={j}")
            nullities.append(actual)
            matrices += 1
        for a in range(highest_degree + 1):
            multiplicity = nullities[a] - 2 * nullities[a + 1] + nullities[a + 2]
            if multiplicity != profile.count(a):
                raise ValueError(f"multiplicity mismatch: {profile}, a={a}")
    if evaluation_nullity((1,), (points[0], points[0])) != 1:
        raise ValueError("repeated point negative control failed")
    if evaluation_nullity((0,), points[:2]) != 0:
        raise ValueError("trivial summand negative control failed")
    return len(profiles), matrices


if __name__ == "__main__":
    curve, point = stabilizer_dimensions()
    if (curve, point) != (7, 12):
        raise ValueError(f"stabilizer dimensions mismatch: {(curve, point)}")
    profiles, matrices = check_incidence()
    print(
        f"INDEPENDENT_CHECKS_PASS stabilizers={curve}/{point} "
        f"incidence_profiles={profiles} rational_matrices={matrices} "
        "negative_controls=2/2"
    )
