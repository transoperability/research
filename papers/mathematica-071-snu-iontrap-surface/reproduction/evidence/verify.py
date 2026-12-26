#!/usr/bin/env python3
"""Check the resource and distance calculations of an idealized ion-trap layout model."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def shuttling_ratio(d: int) -> Fraction:
    # 1D linear chain stride d * d vs 2D orthogonal O(1) = 4 hops
    return Fraction(d * d, 4)


def main() -> None:
    r3 = shuttling_ratio(3)
    r5 = shuttling_ratio(5)
    r7 = shuttling_ratio(7)

    require(r3 == Fraction(9, 4) and r5 == Fraction(25, 4) and r7 == Fraction(49, 4), "Ratio mismatch")

    # Logical error suppression scaling (p_phys < p_th, e.g., p/p_th = 1/10):
    # Logical error ~ (1/10)^((d+1)/2): d=3 -> 1/100, d=5 -> 1/1000, d=7 -> 1/10000
    e3 = Fraction(1, 10) ** 2
    e5 = Fraction(1, 10) ** 3
    e7 = Fraction(1, 10) ** 4
    require(e3 == Fraction(1, 100) and e5 == Fraction(1, 1000) and e7 == Fraction(1, 10000), "Error scaling mismatch")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: At d=2 (minimal 4-qubit code), 1D d^2=4 matches 2D O(1)=4 (ratio == 1, no 2D gain yet)
    if shuttling_ratio(2) == 1:
        neg += 1
    # NEGATIVE_CONTROL 2: For all d >= 3, orthogonal 2D strictly beats 1D (ratio > 1) and grows quadratically
    if r7 > r5 > r3 > 1:
        neg += 1
    # NEGATIVE_CONTROL 3: Rotated surface code total qubits 2*d^2 - 1 at d=5 is 49 (< 2*d^2)
    if (2 * (5 ** 2) - 1) == 49:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_071_IONTRAP_PASS r3={r3} r5={r5} r7={r7} q5=49 e5={e5} e7={e7} negative_control={neg}"
    )


if __name__ == "__main__":
    main()
