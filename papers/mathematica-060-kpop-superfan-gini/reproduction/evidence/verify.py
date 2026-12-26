#!/usr/bin/env python3
"""Verify exact examples and controls for the two-cohort listening model."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def superfan_share(f: Fraction, m: Fraction) -> Fraction:
    return (m * f) / (m * f + Fraction(1) - f)


def gini_two_class(f: Fraction, m: Fraction) -> Fraction:
    return superfan_share(f, m) - f


def main() -> None:
    f = Fraction(1, 10)
    m_star = (Fraction(1) - f) / f
    require(m_star == 9, f"Threshold m* mismatch: {m_star}")
    require(superfan_share(f, m_star) == Fraction(1, 2), "Share at m* must be 1/2")

    s_20 = superfan_share(f, Fraction(20))
    g_20 = gini_two_class(f, Fraction(20))
    require(s_20 == Fraction(20, 29), f"Share at m=20 mismatch: {s_20}")
    require(g_20 == Fraction(171, 290), f"Gini at m=20 mismatch: {g_20}")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: Homogeneous casual market (m = 1) has S == f and Gini == 0
    if superfan_share(f, Fraction(1)) == f and gini_two_class(f, Fraction(1)) == 0:
        neg += 1
    # NEGATIVE_CONTROL 2: Below m* (m = 5 < 9), superfans stay minority (< 1/2: 5/14)
    if superfan_share(f, Fraction(5)) == Fraction(5, 14) < Fraction(1, 2):
        neg += 1
    # NEGATIVE_CONTROL 3: At f = 1/20 (5% core fandom), majority dominance threshold doubles+ to m* = 19
    if ((Fraction(1) - Fraction(1, 20)) / Fraction(1, 20)) == 19:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_060_KPOPFAN_PASS m_star={m_star} s20={s_20} gini20={g_20} "
        f"s5={superfan_share(f, Fraction(5))} negative_control={neg}"
    )


if __name__ == "__main__":
    main()
