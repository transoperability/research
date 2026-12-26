#!/usr/bin/env python3
"""Check exact examples and controls for the scalar majority-vote recurrence."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def majority3(q: Fraction) -> Fraction:
    return Fraction(3) * (q ** 2) - Fraction(2) * (q ** 3)


def main() -> None:
    q_hi = Fraction(3, 4)
    q_lo = Fraction(1, 3)

    q1_hi = majority3(q_hi)
    q2_hi = majority3(q1_hi)
    q1_lo = majority3(q_lo)

    require(q1_hi == Fraction(27, 32), f"q1_hi mismatch: {q1_hi}")
    require(q2_hi == Fraction(15309, 16384), f"q2_hi mismatch: {q2_hi}")
    require(q1_lo == Fraction(7, 27), f"q1_lo mismatch: {q1_lo}")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: Exact fixed point at q = 1/2 (P_3(1/2) == 1/2) — phase transition boundary
    if majority3(Fraction(1, 2)) == Fraction(1, 2):
        neg += 1
    # NEGATIVE_CONTROL 2: Above 1/2 strictly amplifies (q2_hi > q1_hi > q_hi)
    if q2_hi > q1_hi > q_hi:
        neg += 1
    # NEGATIVE_CONTROL 3: Below 1/2 strictly degrades (q1_lo < q_lo)
    if q1_lo < q_lo:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_066_POSTECH_COTT_PASS q1_hi={q1_hi} q2_hi={q2_hi} "
        f"q1_lo={q1_lo} fixed=1/2 negative_control={neg}"
    )


if __name__ == "__main__":
    main()
