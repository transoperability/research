"""Exact read-only verifier for reliable multicast tree fan-out and check spacing.

Standard library only (fractions, functools, math, sys). Run with:
    python3 -I verification/verify_multicast_tree.py
    python3 -I -O verification/verify_multicast_tree.py
    python3 -I verification/verify_multicast_tree.py --negative-check
"""

from fractions import Fraction
from functools import lru_cache
from math import comb
import sys

N = 1024


@lru_cache(None)
def R_inc_excl(k, r):
    return sum(((-1) ** (j - 1) * Fraction(comb(k, j), 1) / (1 - r ** j) for j in range(1, k + 1)), Fraction(0))


def R_dp(k, r):
    rr = [Fraction(0)]
    for j in range(1, k + 1):
        s = sum(Fraction(comb(j, i)) * (r ** i) * ((1 - r) ** (j - i)) * rr[i] for i in range(1, j))
        rr.append((1 + s) / (1 - r ** j))
    return rr[k]


def depth(k):
    d, n = 0, 1
    while n < N:
        d, n = d + 1, n * k
    return d


def base_factor(k):
    return depth(k) * (1 + Fraction(k, 20))


def cost_line(D, k, rho):
    q = (1 + 9 * Fraction(7, 9) ** D) / 100
    c = rho * q
    r = (q - c) / (1 - c)
    z = base_factor(k) * R_inc_excl(k, r) / (1 - c)
    return z, z * D


def eval_line(line, s):
    return line[0] + s * line[1]


def bracket12(x):
    n = x.numerator * 10 ** 12 // x.denominator
    return f"{n}/10^12..{n + 1}/10^12"


def main():
    negative_check = "--negative-check" in sys.argv
    K = [k for k in range(2, N + 1) if k == 2 or depth(k) < depth(k - 1)]
    if K != [2, 3, 4, 6, 11, 32, 1024]:
        raise SystemExit("Unexpected minimal fan-out set")
    if min(K, key=base_factor) != 11 or base_factor(11) != Fraction(93, 20):
        raise SystemExit("Unexpected minimum base factor")
    if not (base_factor(11) * (1 + Fraction(21, 25)) > 8):
        raise SystemExit("D>=21 pruning bound failed")

    dp_checks = 0
    for rho in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        lines = {(D, k): cost_line(D, k, rho) for D in range(21) for k in K if base_factor(k) < 8}
        if len(lines) != 84:
            raise SystemExit(f"Expected 84 candidate lines, got {len(lines)}")
        winner = min(lines, key=lambda x: eval_line(lines[x], Fraction(1, 20)))
        a, b = lines[winner]
        lo = max(((a - z) / (t - b), x) for x, (z, t) in lines.items() if t > b)
        upper = [((z - a) / (b - t), x) for x, (z, t) in lines.items() if t < b]
        hi = min(upper) if upper else None

        if rho != 1:
            if hi is None or not (Fraction(1, 25) <= lo[0] < Fraction(1, 20) < hi[0] <= Fraction(3, 50)):
                raise SystemExit(f"Interval outside pruning window at rho={rho}: lo={lo[0]}, hi={hi[0] if hi else None}")
            win_val = eval_line(lines[winner], Fraction(1, 20))
            if not all(eval_line(z, Fraction(1, 20)) > win_val for x, z in lines.items() if x != winner):
                raise SystemExit(f"Winner {winner} not strictly unique at rho={rho}, s=1/20")
        L = max(Fraction(1, 25), lo[0])
        U = min(Fraction(3, 50), hi[0]) if hi else Fraction(3, 50)
        if not (L <= Fraction(1, 20) <= U and eval_line(lines[winner], L) < 8 and eval_line(lines[winner], U) < 8):
            raise SystemExit(f"Pruning envelope violated at rho={rho}")
        for s in (L, U, (L + U) / 2):
            if any(eval_line(z, s) < eval_line(lines[winner], s) for z in lines.values()):
                raise SystemExit(f"Winner dominated at rho={rho}, s={s}")

        if rho in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            for s, other in ((lo[0], lo[1]), (hi[0], hi[1])):
                ties = {x for x, z in lines.items() if eval_line(z, s) == eval_line(lines[winner], s)}
                if ties != {winner, other}:
                    raise SystemExit(f"Tie set mismatch at rho={rho}, s={s}: {ties}")

        if rho in (Fraction(0), Fraction(1, 2)):
            for (D, k), (z, _) in lines.items():
                q = (1 + 9 * Fraction(7, 9) ** D) / 100
                c = rho * q
                r = (q - c) / (1 - c)
                if base_factor(k) * R_dp(k, r) / (1 - c) != z:
                    raise SystemExit(f"DP mismatch at rho={rho}, D={D}, k={k}")
                dp_checks += 1

        if rho == Fraction(1, 2) and negative_check and winner != (3, 6):
            raise SystemExit("NEGATIVE_CHECK_REJECTED: (3,6) is not optimal at rho=1/2 (winner is (3,11))")

        hi_str = f"{bracket12(hi[0])} tie={hi[1]}" if hi else "None"
        print(
            f"rho={rho} winner={winner} cost_at_0.05={bracket12(eval_line(lines[winner], Fraction(1, 20)))} "
            f"L={bracket12(lo[0])} tie={lo[1]} U={hi_str}"
        )

    # Check exact threshold for rho=1 across D=1..100
    for D in range(1, 101):
        thr = (1 - Fraction(7, 9) ** D) / (10 * D)
        if (thr == Fraction(1, 45)) != (D == 1) or thr > Fraction(1, 45):
            raise SystemExit(f"Full-common threshold violation at D={D}")

    # Verify (0,11) exact cost at rho=1
    if cost_line(0, 11, Fraction(1))[0] != Fraction(31, 6):
        raise SystemExit("rho=1 exact cost mismatch")

    print(f"dp_checks={dp_checks} full_common_D_checked=100 rho1_cost=31/6")
    print("MULTICAST_TREE_PASS")


if __name__ == "__main__":
    main()
