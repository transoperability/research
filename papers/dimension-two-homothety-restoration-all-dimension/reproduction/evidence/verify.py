#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for d-dimensional hypercube
four-step pedal iteration under P = (t, 0, ..., 0).
"""

from fractions import Fraction
import sys


def d_plus(d: int, t: Fraction) -> Fraction:
    """Exact polynomial D_+(d, t) in the denominator of f_{y,R}(t)."""
    return (
        (d**3) * (t**4 - 2 * t**2 + 1)
        + (d**2) * (t**6 - 2 * t**5 - 8 * t**4 + 8 * t**3 + 7 * t**2 - 6 * t)
        + d * (-2 * t**6 + 4 * t**5 + 19 * t**4 - 24 * t**3 - 4 * t**2 + 8 * t)
        + (t**6 - 2 * t**5 - 12 * t**4 + 16 * t**3)
    )


def pedal_4_step(d: int, t: Fraction):
    """Direct geometric 4-step pedal computation on C_d = [-1,1]^d at P = (t, 0, ..., 0)."""
    up = (1 - t) / (1 + (d - 1) * (1 - t) ** 2)
    um = -(1 + t) / (1 + (d - 1) * (1 + t) ** 2)
    wp = (1 - t) ** 2 / (1 + (d - 1) * (1 - t) ** 2)
    wm = (1 + t) ** 2 / (1 + (d - 1) * (1 + t) ** 2)

    det = up * wm - um * wp
    alpha = (wm - wp) / det
    beta = (up - um) / det
    denom = alpha**2 + beta**2
    x_eq = alpha / denom
    y_eq = beta / denom

    hx_r = Fraction(1) / up
    hy_r = (1 - x_eq / up) / y_eq
    n2_r = hx_r**2 + (d - 1) * hy_r**2
    fx_r = hx_r / n2_r
    fy_r = hy_r / n2_r

    hx_l = Fraction(1) / um
    hy_l = (1 - x_eq / um) / y_eq
    n2_l = hx_l**2 + (d - 1) * hy_l**2
    fx_l = hx_l / n2_l
    fy_l = hy_l / n2_l

    return (wp, wm, x_eq, y_eq, fx_r, fy_r, fx_l, fy_l)


def closed_form_w_diff(d: int, t: Fraction) -> Fraction:
    return (4 * t) / (
        (1 + (d - 1) * (1 - t) ** 2) * (1 + (d - 1) * (1 + t) ** 2)
    )


def closed_form_fy_diff(d: int, t: Fraction) -> Fraction:
    num = (
        -4
        * t
        * (d - 2)
        * (1 - t**2)
        * (d - (d - 1) * t**2)
        * ((d - 1) * t**4 - (3 * d - 6) * t**2 + 2 * d)
    )
    return num / (d_plus(d, t) * d_plus(d, -t))


def main() -> int:
    t_samples = [
        Fraction(-3, 4),
        Fraction(-1, 2),
        Fraction(-1, 3),
        Fraction(-1, 5),
        Fraction(0),
        Fraction(1, 5),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(3, 4),
    ]

    # 1. Verify Theorem 1 (P=0), Theorem 2 (2-step w_diff), and Theorem 3 (4-step fy_diff)
    # across dimensions d = 2..10 and 9 rational t-samples (81 cases).
    cases = 0
    d2_square_ok = 0
    d3plus_break_ok = 0

    for d in range(2, 11):
        for t in t_samples:
            wp, wm, x_eq, y_eq, fx_r, fy_r, fx_l, fy_l = pedal_4_step(d, t)
            cases += 1

            # Theorem 1: Origin P = 0 gives D_0^2 = (1/d)C_d and D_0^4 = (1/d^2)C_d
            if t == 0:
                if wp != Fraction(1, d) or wm != Fraction(1, d):
                    raise AssertionError(f"Step 2 origin mismatch at d={d}")
                if fx_r != Fraction(1, d**2) or fy_r != Fraction(1, d**2):
                    raise AssertionError(f"Step 4 origin mismatch at d={d}")
                if fx_l != Fraction(-1, d**2) or fy_l != Fraction(1, d**2):
                    raise AssertionError(f"Step 4 origin left mismatch at d={d}")

            # Theorem 2: Exact 2-step half-width difference
            if wm - wp != closed_form_w_diff(d, t):
                raise AssertionError(f"w_diff mismatch at d={d}, t={t}")

            # Theorem 3: Exact 4-step half-width difference & D_+(d, t) > 0
            if d_plus(d, t) <= 0 or d_plus(d, -t) <= 0:
                raise AssertionError(f"D_plus non-positive at d={d}, t={t}")
            if fy_l - fy_r != closed_form_fy_diff(d, t):
                raise AssertionError(f"fy_diff mismatch at d={d}, t={t}")

            if d == 2:
                # Exact square restoration for d = 2:
                # fx_r - fx_l == 2 * fy_r == 2 * fy_l
                half_w = (1 - t**2) / ((t**2 - 2 * t + 2) * (t**2 + 2 * t + 2))
                if fy_r != half_w or fy_l != half_w or (fx_r - fx_l) != 2 * half_w:
                    raise AssertionError(f"d=2 square restoration failed at t={t}")
                d2_square_ok += 1
            else:
                if t != 0 and fy_l == fy_r:
                    raise AssertionError(f"Unexpected symmetry at d={d}, t={t}")
                if t != 0:
                    d3plus_break_ok += 1

    # 2. Negative controls:
    # NC1: At d=2, t=1/3, step 2 is NOT a square (wm != wp)
    wp2, wm2, *_ = pedal_4_step(2, Fraction(1, 3))
    nc1_step2_nonsquare = wm2 != wp2
    if not nc1_step2_nonsquare:
        raise AssertionError("NC1 failed: d=2 step 2 was unexpectedly square")

    # NC2: At d=4, t=1/3, step 4 breaks symmetry (fy_l != fy_r)
    _, _, _, _, _, fyr4, _, fyl4 = pedal_4_step(4, Fraction(1, 3))
    nc2_d4_asymmetric = fyl4 != fyr4
    if not nc2_d4_asymmetric:
        raise AssertionError("NC2 failed: d=4 step 4 was unexpectedly symmetric")

    print(
        f"HYPERCUBE_PEDAL_PASS cases={cases} d2_square={d2_square_ok}/9 "
        f"d3plus_break={d3plus_break_ok}/64 nc1={nc1_step2_nonsquare} nc2={nc2_d4_asymmetric}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
