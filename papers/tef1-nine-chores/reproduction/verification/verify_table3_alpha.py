#!/usr/bin/env python3
"""Exact pure-rational (Fraction) quantifier for Teh's Table 3 matrix C_T."""

import itertools
import json
import pathlib
from fractions import Fraction


def compute_allocation_alpha(mat, alloc):
    """Return (is_finite, alpha_fraction, binding_witnesses) across all prefixes t=1..9 and ordered pairs (i, j)."""
    alpha = Fraction(1, 1)
    max_ratio = Fraction(0, 1)
    binding = []
    m = len(alloc)
    n = len(mat)

    for t in range(1, m + 1):
        prefix = alloc[:t]
        for i in range(n):
            assigned_i = [k for k in range(t) if prefix[k] == i]
            if len(assigned_i) <= 1:
                continue
            costs_i = [mat[i][k] for k in assigned_i]
            res_i = sum(costs_i) - max(costs_i)
            for j in range(n):
                if j == i:
                    continue
                assigned_j = [k for k in range(t) if prefix[k] == j]
                comp_ij = sum(mat[i][k] for k in assigned_j)
                if comp_ij == 0:
                    return False, None, []
                ratio = Fraction(res_i, comp_ij)
                if ratio > max_ratio:
                    max_ratio = ratio
                    binding = [(t, i + 1, j + 1, res_i, comp_ij, ratio)]
                elif ratio == max_ratio:
                    binding.append((t, i + 1, j + 1, res_i, comp_ij, ratio))
    if max_ratio > alpha:
        alpha = max_ratio
    return True, alpha, binding


def main():
    root = pathlib.Path(__file__).resolve().parents[1]
    witness_path = root.joinpath("witnesses", "tef1_threshold_witnesses.json")
    data = json.loads(witness_path.read_text(encoding="utf-8"))

    mat_ct = [[Fraction(x) for x in row] for row in data["m9_table3_zero_survivors_verified"]]
    if len(mat_ct) != 3 or any(len(row) != 9 for row in mat_ct):
        raise RuntimeError("Unexpected matrix shape for C_T")
    if any(val <= 0 for row in mat_ct for val in row):
        raise RuntimeError("C_T must have strictly positive entries")

    total_allocs = 0
    finite_allocs = 0
    alpha_counts = {}
    min_alpha = None
    min_allocs = []

    for alloc in itertools.product(range(3), repeat=9):
        total_allocs += 1
        is_finite, alpha, binding = compute_allocation_alpha(mat_ct, alloc)
        if not is_finite:
            continue
        finite_allocs += 1
        alpha_counts[alpha] = alpha_counts.get(alpha, 0) + 1
        if min_alpha is None or alpha < min_alpha:
            min_alpha = alpha
            min_allocs = [(tuple(a + 1 for a in alloc), binding)]
        elif alpha == min_alpha:
            min_allocs.append((tuple(a + 1 for a in alloc), binding))

    if total_allocs != 19683:
        raise RuntimeError(f"Expected 19683 allocations, got {total_allocs}")
    if finite_allocs != 4374:
        raise RuntimeError(f"Expected 4374 finite-factor allocations, got {finite_allocs}")
    if min_alpha != Fraction(11, 10):
        raise RuntimeError(f"Expected min_alpha == 11/10, got {min_alpha}")
    if len(min_allocs) != 3:
        raise RuntimeError(f"Expected 3 attaining allocations, got {len(min_allocs)}")

    example_alloc = (2, 1, 3, 1, 3, 2, 1, 1, 3)
    if example_alloc not in [item[0] for item in min_allocs]:
        raise RuntimeError("Example allocation (2,1,3,1,3,2,1,1,3) not among minimizers")

    sorted_alphas = sorted(alpha_counts.keys())
    print(f"TOTAL_ALLOCS={total_allocs}")
    print(f"FINITE_ALLOCS={finite_allocs}")
    print(f"MIN_ALPHA={min_alpha.numerator}/{min_alpha.denominator}")
    print(f"MIN_ATTAINING_COUNT={len(min_allocs)}")
    for seq, bnd in min_allocs:
        print(f"ATTAINING_SEQ={seq} BINDING={[(t, i, j, str(r), str(c), str(rat)) for (t, i, j, r, c, rat) in bnd]}")
    print("SMALLEST_5_ALPHAS=" + ", ".join(f"{a.numerator}/{a.denominator}:{alpha_counts[a]}" for a in sorted_alphas[:5]))
    print("TEF1_TABLE3_ALPHA_PASS")


if __name__ == "__main__":
    main()
