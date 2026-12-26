"""Pure-stdlib verifier for the HHW root-family inclusion-exclusion identity."""

import itertools
import math
import sys


def root_count_formula(n, r, j):
    """Return N_j = C(n, r) - 2*C(n - 3, r) + C(n - 6 + j, r)."""
    return math.comb(n, r) - 2 * math.comb(n - 3, r) + math.comb(n - 6 + j, r)


def root_count_direct(n, r, j):
    """Directly enumerate r-subsets of [n] meeting both triples with |A & B| = j."""
    if j == 0:
        a_mask = 0b000111  # {0, 1, 2}
        b_mask = 0b111000  # {3, 4, 5}
    elif j == 1:
        a_mask = 0b000111  # {0, 1, 2}
        b_mask = 0b011001  # {0, 3, 4}
    else:
        raise ValueError(f"Unsupported intersection size j={j}")

    count = 0
    for comb in itertools.combinations(range(n), r):
        mask = 0
        for item in comb:
            mask |= 1 << item
        if (mask & a_mask) and (mask & b_mask):
            count += 1
    return count


def verify_case(n, r, expected_u, expected_v, expected_diff):
    n0_formula = root_count_formula(n, r, 0)
    n1_formula = root_count_formula(n, r, 1)
    pascal_diff = math.comb(n - 6, r - 1)

    if n0_formula != expected_u:
        raise ValueError(f"Formula N_0 mismatch for ({n},{r}): {n0_formula} != {expected_u}")
    if n1_formula != expected_v:
        raise ValueError(f"Formula N_1 mismatch for ({n},{r}): {n1_formula} != {expected_v}")
    if n1_formula - n0_formula != pascal_diff:
        raise ValueError(
            f"Pascal difference mismatch for ({n},{r}): {n1_formula - n0_formula} != {pascal_diff}"
        )
    if pascal_diff != expected_diff:
        raise ValueError(f"Expected diff mismatch for ({n},{r}): {pascal_diff} != {expected_diff}")

    n0_direct = root_count_direct(n, r, 0)
    n1_direct = root_count_direct(n, r, 1)

    if n0_direct != expected_u:
        raise ValueError(f"Direct enum N_0 mismatch for ({n},{r}): {n0_direct} != {expected_u}")
    if n1_direct != expected_v:
        raise ValueError(f"Direct enum N_1 mismatch for ({n},{r}): {n1_direct} != {expected_v}")
    if n1_direct - n0_direct != pascal_diff:
        raise ValueError(
            f"Direct enum diff mismatch for ({n},{r}): {n1_direct - n0_direct} != {pascal_diff}"
        )

    print(
        f"PASS ({n},{r}): U={n0_direct}, V={n1_direct}, "
        f"V-U={n1_direct - n0_direct} = C({n - 6},{r - 1})"
    )


def main():
    verify_case(20, 6, 17011, 19013, 2002)
    verify_case(23, 7, 109565, 121941, 12376)
    print("NOTE: Combinatorial root-count comparison does not replace a lower-bound certificate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
