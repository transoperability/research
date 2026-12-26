#!/usr/bin/env python3
"""Check exact examples for an affine position and modality score model."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def count_faithful(a_min: Fraction, delta: Fraction, beta: Fraction, n_grid: int) -> int:
    # Evaluate at u = 2*k/n_grid - 1 for k = 0..n_grid (n_grid+1 equally spaced speech positions)
    faithful = 0
    for k in range(n_grid + 1):
        u = Fraction(2 * k, n_grid) - Fraction(1)
        alpha = a_min + delta * (u * u)
        if alpha > beta:
            faithful += 1
    return faithful


def main() -> None:
    a_min = Fraction(1, 3)   # 1/3 middle attention floor
    delta = Fraction(1, 2)   # +1/2 edge boost (edge weight = 5/6)
    n_grid = 20              # 21 speech span positions

    # Phase 1: Full faithfulness (beta = 1/4 < 1/3)
    f1 = count_faithful(a_min, delta, Fraction(1, 4), n_grid)
    require(f1 == 21, f"Phase 1 must be 21/21, got {f1}")

    # Phase 2: Middle collapse (beta = 1/2 in (1/3, 5/6)): faithful iff u^2 > 1/3
    # Over grid 21 points (u in [-1, 1] step 0.1): |u| >= 0.6 => u^2 >= 0.36 > 1/3 => k in {0..4, 16..20} (10 points)
    f2 = count_faithful(a_min, delta, Fraction(1, 2), n_grid)
    require(f2 == 10, f"Phase 2 must be 10/21, got {f2}")

    # Phase 3: Total collapse (beta = 9/10 > 5/6)
    f3 = count_faithful(a_min, delta, Fraction(9, 10), n_grid)
    require(f3 == 0, f"Phase 3 must be 0/21, got {f3}")

    # Verify exact symmetry of failure positions around middle t = L/2
    for k in range(n_grid + 1):
        u_left = Fraction(2 * k, n_grid) - Fraction(1)
        u_right = Fraction(2 * (n_grid - k), n_grid) - Fraction(1)
        require(u_left * u_left == u_right * u_right, "Symmetry check failed")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: Increasing text-prior bias beta never increases faithful count
    if count_faithful(a_min, delta, Fraction(3, 5), n_grid) <= f2:
        neg += 1
    # NEGATIVE_CONTROL 2: With delta = 0 (flat position weight), no middle-only collapse exists (either 21 or 0)
    f_flat = count_faithful(a_min, Fraction(0), Fraction(1, 2), n_grid)
    if f_flat in (0, 21):
        neg += 1
    # NEGATIVE_CONTROL 3: Mutating a_min below beta breaks Phase 1 100% faithfulness
    if count_faithful(Fraction(1, 5), delta, Fraction(1, 4), n_grid) < 21:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(f"STUDY_010_KOALA_PASS phase1={f1}/21 phase2={f2}/21 phase3={f3}/21 negative_control={neg}")


if __name__ == "__main__":
    main()
