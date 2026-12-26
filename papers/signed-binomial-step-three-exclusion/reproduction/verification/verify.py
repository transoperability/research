#!/usr/bin/env python3
"""Check the discriminants and the two-term exclusion using exact integers."""
from math import comb, isqrt, prod


def coefficients(n):
    return [(n - 2 * i) * comb(n, i) // n for i in range((n + 1) // 2)]


def discriminant(n):
    return 9 * n**4 - 6 * n**3 - 15 * n**2 + 48 * n + 64


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    small_square_gaps = []
    for n in range(7, 13):
        delta = discriminant(n)
        gap = delta - isqrt(delta)**2
        require(gap > 0, f"Square discriminant for n={n}")
        small_square_gaps.append(gap)

    checked = 0
    for n in range(7, 501):
        delta = discriminant(n)
        expanded = (3 * n * n - 3 * n - 10)**2 + 12 * (n + 3) * (n * n - 1)
        require(delta == expanded, f"Discriminant mismatch for n={n}")
        if n >= 13:
            lower = (3 * n * n - n - 3)**2
            upper = (3 * n * n - n - 2)**2
            require(lower < delta < upper, f"Square bounds fail for n={n}")
        weights = coefficients(n)
        for r in range(len(weights) - 3):
            require(weights[r] != weights[r + 3], f"Step-three collision at ({n}, {r})")
            q = n - 2 * r - 3
            left = (n - 2 * r) * prod(range(r + 1, r + 4))
            right = (n - 2 * r - 6) * prod(range(n - r - 2, n - r + 1))
            expected = q**4 + (3 * n * n - 3 * n - 10) * q * q - 3 * (n + 3) * (n * n - 1)
            require(-4 * (left - right) == expected, f"Polynomial reduction mismatch at ({n}, {r})")
            checked += 1

    weights_8, weights_14 = coefficients(8), coefficients(14)
    require(weights_8[2] == weights_8[3] == 14, "Step-one positive control failed")
    require(weights_14[4] == weights_14[6] == 429, "Step-two positive control failed")
    require((3 * 12**2 - 12 - 2)**2 - discriminant(12) == -12, "Square-bound transition control failed")
    print(f"STEP_THREE_PASS pairs={checked} small_square_gaps={small_square_gaps} controls=3/3")


if __name__ == "__main__":
    main()
