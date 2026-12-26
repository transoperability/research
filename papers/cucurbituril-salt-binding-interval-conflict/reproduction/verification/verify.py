#!/usr/bin/env python3
"""Exact interval comparison for Buczkowski (2022), Table 2."""
from fractions import Fraction
from itertools import combinations

# Added NaCl in mM, reported apparent affinity, reported plus/minus.
TABLE_2 = (
    (0, 10200, 490), (10, 5310, 160), (100, 2080, 70),
    (250, 930, 45), (500, 450, 45), (1000, 280, 35),
    (4000, 70, 50),
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def incompatible_triples(rows):
    for a, b, c in combinations(rows, 3):
        x0, y0, d0 = a
        x1, y1, d1 = b
        x2, y2, d2 = c
        t = Fraction(x1 - x0, x2 - x0)
        max_chord = (1-t) / (y0 - d0) + t / (y2 - d2)
        if Fraction(1, y1 + d1) > max_chord:
            yield (x0, x1, x2)


def main():
    violations = tuple(incompatible_triples(TABLE_2))
    expected = tuple((0, 10, x) for x in (100, 250, 500, 1000))
    require(violations == expected, f"Unexpected incompatible triples: {violations}")
    bound = 1 / (Fraction(10, 5470) - Fraction(9, 9710))
    require(bound == Fraction(5311370, 4787) < 2010, f"100 mM bound mismatch: {bound}")
    for added, center, radius in TABLE_2:
        total = Fraction(10 * added + 123, 10000)
        proposed = Fraction(19800) / (1 + 77 * total)
        inside = center - radius <= proposed <= center + radius
        require(inside == (added != 10), f"Single-site feasibility mismatch for {added} mM")
    removing_either_anchor = [k for k, *_ in TABLE_2
                               if not tuple(incompatible_triples([row for row in TABLE_2 if row[0] != k]))]
    require(removing_either_anchor == [0, 10], "Unexpected single-deletion pattern")
    print(f"RECIPROCAL_CONVEXITY_PASS triples=35 incompatible=4 bound={bound} single_site_without_10=6/6 one_point_repairs={removing_either_anchor}")


if __name__ == "__main__":
    main()
