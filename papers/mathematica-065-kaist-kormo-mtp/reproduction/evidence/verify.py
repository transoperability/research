#!/usr/bin/env python3
"""Check the stated accepted-prefix and slowdown examples in exact arithmetic."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def mtp_speedup(k: int, alpha: Fraction, c: Fraction):
    exp_len = sum(alpha ** j for j in range(k + 1))
    cost = Fraction(1) + c * Fraction(k)
    return exp_len, exp_len / cost


def main() -> None:
    c = Fraction(1, 10)
    l_hi, s_hi = mtp_speedup(4, Fraction(4, 5), c)
    l_lo, s_lo = mtp_speedup(4, Fraction(1, 2), c)

    require(l_hi == Fraction(2101, 625) and s_hi == Fraction(2101, 875), f"High regime mismatch: {l_hi}, {s_hi}")
    require(l_lo == Fraction(31, 16) and s_lo == Fraction(155, 112), f"Low regime mismatch: {l_lo}, {s_lo}")

    # Overhead inversion at K=1 when c > alpha (e.g. alpha=1/5, c=1/4 -> S < 1)
    _, s_inv = mtp_speedup(1, Fraction(1, 5), Fraction(1, 4))
    require(s_inv == Fraction(24, 25) and s_inv < 1, f"Inversion mismatch: {s_inv}")

    # 3 NEGATIVE_CONTROLs
    neg = 0
    # NEGATIVE_CONTROL 1: At zero acceptance (alpha = 0), E[L] = 1 and S = 1/(1+cK) < 1 (pure overhead!)
    l0, s0 = mtp_speedup(4, Fraction(0), c)
    if l0 == 1 and s0 == Fraction(5, 7) < 1:
        neg += 1
    # NEGATIVE_CONTROL 2: At exact boundary c == alpha (K=1), S == 1 (break-even)
    if mtp_speedup(1, Fraction(1, 5), Fraction(1, 5))[1] == 1:
        neg += 1
    # NEGATIVE_CONTROL 3: High confidence (alpha=4/5) strictly beats low confidence (alpha=1/2)
    if s_hi > s_lo:
        neg += 1
    require(neg == 3, "NEGATIVE_CONTROL mismatch")

    print(
        f"STUDY_065_KORMO_PASS l_hi={l_hi} s_hi={s_hi} l_lo={l_lo} s_lo={s_lo} "
        f"s_inv={s_inv} negative_control={neg}"
    )


if __name__ == "__main__":
    main()
