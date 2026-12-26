"""Exact rational verifier for zero-cost vs. vanishing-cost tie-breaking in two-neighbourhood Schelling games."""
from fractions import Fraction
import sys


def is_eq_stay_on_tie(s, u1_fn, u2_fn):
    """Standard non-atomic Nash equilibrium: indifferent residents stay."""
    v1 = u1_fn(s)
    v2 = u2_fn(Fraction(1) - s)
    if s > Fraction(0) and v1 < v2:
        return False
    if s < Fraction(1) and v2 < v1:
        return False
    return True


def is_eq_move_on_tie(s, u1_fn, u2_fn):
    """Strict-preference equilibrium: indifferent residents move to a vacant neighbourhood."""
    v1 = u1_fn(s)
    v2 = u2_fn(Fraction(1) - s)
    if s > Fraction(0) and v1 <= v2:
        return False
    if s < Fraction(1) and v2 <= v1:
        return False
    return True


def make_fig6_ramp(eps, delta):
    eta = eps * Fraction(1, 4)

    def g1(s):
        if s <= Fraction(1) - delta:
            return Fraction(1) - s
        step = s - (Fraction(1) - delta)
        return delta + (eta - delta) * step * Fraction(delta.denominator, delta.numerator)

    def g2(s):
        return Fraction(0)

    return g1, g2


def make_ex3_floor(delta):
    def g1(s):
        return Fraction(0)

    def g2(s):
        return s if s >= delta else delta

    return g1, g2


def main():
    grid_n = 1000
    inv_n = Fraction(1, grid_n)
    grid = [Fraction(k, grid_n) for k in range(grid_n + 1)]

    # 1. Positive ramp on Figure 6: unique NE (1, 0) under both tie-breaking rules
    ramp_cases = [
        (Fraction(1, 10), Fraction(1, 1000000)),
        (Fraction(1, 2), Fraction(1, 100)),
        (Fraction(1, 1), Fraction(1, 8)),
    ]
    ramp_ok = True
    for eps, delta in ramp_cases:
        g1, g2 = make_fig6_ramp(eps, delta)
        eq_stay = [s for s in grid if is_eq_stay_on_tie(s, g1, g2)]
        eq_move = [s for s in grid if is_eq_move_on_tie(s, g1, g2)]
        # Also test interior of the ramp at 1 - delta/2
        mid_ramp = Fraction(1) - delta * Fraction(1, 2)
        if is_eq_stay_on_tie(mid_ramp, g1, g2) or is_eq_move_on_tie(mid_ramp, g1, g2):
            ramp_ok = False
        if eq_stay != [Fraction(1)] or eq_move != [Fraction(1)]:
            ramp_ok = False
        welfare = g1(Fraction(1))
        cost = delta * eps * Fraction(1, 8)
        if welfare != eps * Fraction(1, 4) or cost <= Fraction(0):
            ramp_ok = False

    # 2. Zero-cost Figure 6 (g = f): stay-on-tie gives (1, 0) with welfare 0; move-on-tie gives none
    def f1_fig6(s):
        return Fraction(1) - s

    def f2_fig6(s):
        return Fraction(0)

    fig6_zero_stay = [s for s in grid if is_eq_stay_on_tie(s, f1_fig6, f2_fig6)]
    fig6_zero_move = [s for s in grid if is_eq_move_on_tie(s, f1_fig6, f2_fig6)]
    fig6_zero_ok = (
        fig6_zero_stay == [Fraction(1)]
        and f1_fig6(Fraction(1)) == Fraction(0)
        and len(fig6_zero_move) == 0
    )

    # 3. Minimal tie-breaking reversal (f1(s) = 0, f2(s) = s, opt = 1)
    def f1_ex3(s):
        return Fraction(0)

    def f2_ex3(s):
        return s

    ex3_zero_stay = [s for s in grid if is_eq_stay_on_tie(s, f1_ex3, f2_ex3)]
    ex3_zero_move = [s for s in grid if is_eq_move_on_tie(s, f1_ex3, f2_ex3)]
    # Worst-case welfare at c=0 under stay-on-tie is 0 (at s=1); under move-on-tie is 1 (at s=0)
    ex3_zero_ok = (
        ex3_zero_stay == [Fraction(0), Fraction(1)]
        and ex3_zero_move == [Fraction(0)]
        and f1_ex3(Fraction(1)) == Fraction(0)
        and f2_ex3(Fraction(1)) == Fraction(1)
    )

    # 4. Positive rudimentary floor g2^(delta)(s) = max(s, delta) on Example 3
    floor_deltas = [
        Fraction(1, 1000),
        Fraction(1, 100),
        Fraction(1, 10),
        Fraction(1, 1),
    ]
    ex3_floor_ok = True
    for delta in floor_deltas:
        g1, g2 = make_ex3_floor(delta)
        eq_stay = [s for s in grid if is_eq_stay_on_tie(s, g1, g2)]
        eq_move = [s for s in grid if is_eq_move_on_tie(s, g1, g2)]
        cost = delta * delta * Fraction(1, 2)
        if eq_stay != [Fraction(0)] or eq_move != [Fraction(0)]:
            ex3_floor_ok = False
        if g2(Fraction(1)) != Fraction(1) or cost <= Fraction(0):
            ex3_floor_ok = False

    # 5. Boundary checks: perturbing f2(s) = s + 1/100 breaks the c=0 tie at (1, 0)
    def f2_shifted(s):
        return s + Fraction(1, 100)

    shifted_stay = [s for s in grid if is_eq_stay_on_tie(s, f1_ex3, f2_shifted)]
    shifted_move = [s for s in grid if is_eq_move_on_tie(s, f1_ex3, f2_shifted)]
    boundary_ok = (shifted_stay == [Fraction(0)] and shifted_move == [Fraction(0)])

    overall = ramp_ok and fig6_zero_ok and ex3_zero_ok and ex3_floor_ok and boundary_ok
    print(
        "VANISHING_COST_TIEBREAK_PASS" if overall else "VANISHING_COST_TIEBREAK_FAIL",
        "grid_points=" + str(len(grid)),
        "ramp_cases=" + str(len(ramp_cases)),
        "floor_deltas=" + str(len(floor_deltas)),
        "fig6_zero_stay=" + str(len(fig6_zero_stay)),
        "fig6_zero_move=" + str(len(fig6_zero_move)),
        "ex3_zero_stay=" + str(len(ex3_zero_stay)),
        "ex3_zero_move=" + str(len(ex3_zero_move)),
        "boundary_ok=" + str(boundary_ok),
    )
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
