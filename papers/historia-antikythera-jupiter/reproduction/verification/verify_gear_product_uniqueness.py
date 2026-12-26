#!/usr/bin/env python3
"""Exact rational verifier for the gear-product Jupiter classification.

Enumerates all four-gear realizations (f, s, a, b) in [12, 99]^4 directly
from allowable gear products without any < 5,000 period-search cap, and
verifies bidirectional completeness and the exact open/closed threshold
intervals for uniqueness of (315, 344) at p = 1.092066 years.
"""
import math


def check(condition, message):
    if not condition:
        raise ValueError(message)


def max_prime_factor(n):
    largest = 1
    d = 2
    while d * d <= n:
        while n % d == 0:
            largest = d
            n //= d
        d += 1
    if n > 1:
        largest = n
    return largest


def year_counts_for_fixed(pi_val, y_val, gf, g_min=12, g_max=99):
    counts = set()
    for gs in range(g_min, g_max + 1):
        num = gf * gs * y_val
        if num % pi_val == 0:
            prod = num // pi_val
            for g1 in range(g_min, g_max + 1):
                if prod % g1 == 0:
                    g2 = prod // g1
                    if g_min <= g2 <= g_max:
                        counts.add(g1)
    return counts


def error_fraction(pi_val, y_val, p_num=546033, p_den=500000):
    """Exact |eps_y(Pi, Y)| = 360 * |p_num * Pi - p_den * Y| / (p_num * Pi) as (num, den)."""
    num = 360 * abs(p_num * pi_val - p_den * y_val)
    den = p_num * pi_val
    g = math.gcd(num, den)
    return (num // g, den // g)


def frac_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def frac_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def main():
    gears = list(range(12, 100))

    # Gate 1: Saturn (427, 442) and Mars (133, 284) common fixed gears and attainable Mars year gears
    sat_gf = [gf for gf in gears if year_counts_for_fixed(427, 442, gf)]
    mars_year_map = {gf: sorted(year_counts_for_fixed(133, 284, gf)) for gf in gears}
    common_gf = [gf for gf in sat_gf if mars_year_map[gf]]
    expected_gf = [14, 21, 28, 35, 42, 49, 56, 63, 70, 84, 98]
    check(common_gf == expected_gf, f"Expected 11 common fixed gears, got {common_gf}")

    total_fa = sum(len(mars_year_map[gf]) for gf in common_gf)
    check(total_fa == 46, f"Expected 46 (f, a) pairs, got {total_fa}")

    # Gate 2: Direct enumeration of all 46 * 88 * 88 = 356,224 allowable gear-product tuples
    ratio_witnesses = {}
    tuple_count = 0
    for gf in common_gf:
        for a in mars_year_map[gf]:
            for s in gears:
                fs = gf * s
                for b in gears:
                    ab = a * b
                    tuple_count += 1
                    g = math.gcd(fs, ab)
                    pi_val = fs // g
                    y_val = ab // g
                    check(1 <= pi_val <= 9801 and 1 <= y_val <= 9801, "Ratio exceeds 9801 bound")
                    if (pi_val, y_val) not in ratio_witnesses:
                        ratio_witnesses[(pi_val, y_val)] = []
                    ratio_witnesses[(pi_val, y_val)].append((gf, s, a, b))

    check(tuple_count == 356224, f"Expected 356224 tuples, got {tuple_count}")
    check(len(ratio_witnesses) == 36039, f"Expected 36039 distinct reduced ratios, got {len(ratio_witnesses)}")

    # Automatic smoothness (< 100 prime factors) for all 36,039 realized reduced ratios
    for pi_val, y_val in ratio_witnesses:
        check(max_prime_factor(pi_val) < 100 and max_prime_factor(y_val) < 100, "Smoothness check failed")

    # Gate 3: Exact ranking by annual error |eps_y|
    ranked = []
    for pair, witnesses in ratio_witnesses.items():
        err = error_fraction(pair[0], pair[1])
        ranked.append((err, pair, witnesses))
    from functools import cmp_to_key

    def cmp_err(x, y):
        diff = x[0][0] * y[0][1] - y[0][0] * x[0][1]
        if diff < 0:
            return -1
        if diff > 0:
            return 1
        if x[1] < y[1]:
            return -1
        if x[1] > y[1]:
            return 1
        return 0

    ranked.sort(key=cmp_to_key(cmp_err))

    e1, p1, w1 = ranked[0]
    e2, p2, w2 = ranked[1]
    e3, p3, w3 = ranked[2]

    check(p1 == (315, 344), f"Expected top ratio (315, 344), got {p1}")
    check(e1 == (3160, 3822231), f"Expected E1=3160/3822231, got {e1}")
    check(len({t[0] for t in w1}) == 11 and len(w1) == 35, "Expected all 11 common fixed gears and 35 witnesses for (315, 344)")

    check(p2 == (6111, 6674), f"Expected runner-up (6111, 6674), got {p2}")
    check(e2 == (7693480, 370756407), f"Expected E2=7693480/370756407, got {e2}")
    check(w2 == [(63, 97, 71, 94)], f"Expected unique witness (63, 97, 71, 94), got {w2}")

    check(p3 == (3381, 3692), f"Expected third ratio (3381, 3692), got {p3}")
    check(e3 == (5502920, 205126397), f"Expected E3=5502920/205126397, got {e3}")
    check(w3 == [(49, 69, 71, 52)], f"Expected unique witness (49, 69, 71, 52), got {w3}")

    # Gate 4: Bidirectional completeness cross-check against all reduced pairs (Pi, Y) in [1, 9801]^2 with |eps_y| <= 3/100
    cutoff_003 = (3, 100)
    cutoff_001 = (1, 100)
    direct_le_003 = []
    for pi_val in range(1, 9802):
        # 360 * |546033*Pi - 500000*Y| <= (3/100) * 546033 * Pi
        # => |546033*Pi - 500000*Y| <= 546033*Pi // 12000
        # Narrow integer window around (546033/500000)*Pi
        center = (546033 * pi_val) // 500000
        for y_val in range(max(1, center - 1), min(9801, center + 1) + 1):
            if math.gcd(pi_val, y_val) == 1 and frac_le(error_fraction(pi_val, y_val), cutoff_003):
                # Check if realizable at any common_gf with Mars year-gear match
                matched = False
                for gf in common_gf:
                    yc = year_counts_for_fixed(pi_val, y_val, gf)
                    if yc & set(mars_year_map[gf]):
                        matched = True
                        break
                if matched:
                    direct_le_003.append((pi_val, y_val))

    from_products_le_003 = sorted(
        pair for err, pair, _ in ranked if frac_le(err, cutoff_003)
    )
    check(direct_le_003 == from_products_le_003, "Bidirectional completeness mismatch below 0.03 deg/yr")
    check(set(direct_le_003) == {(315, 344), (6111, 6674), (3381, 3692)}, f"Unexpected set below 0.03: {direct_le_003}")

    # Gate 5: Exact open/closed endpoint verification for uniqueness interval
    # Strict cutoff |eps_y| < tau: unique iff tau in (E1, E2]
    strict_at_e1 = [pair for err, pair, _ in ranked if frac_lt(err, e1)]
    strict_at_e2 = [pair for err, pair, _ in ranked if frac_lt(err, e2)]
    strict_at_001 = [pair for err, pair, _ in ranked if frac_lt(err, cutoff_001)]
    eps_above_e2 = (e2[0] * 10**12 + e2[1], e2[1] * 10**12)
    strict_above_e2 = [pair for err, pair, _ in ranked if frac_lt(err, eps_above_e2)]

    check(strict_at_e1 == [], "Strict cutoff at E1 must be empty")
    check(strict_at_e2 == [(315, 344)], "Strict cutoff at E2 must keep (315, 344) unique")
    check(strict_at_001 == [(315, 344)], "Strict cutoff at 0.01 must keep (315, 344) unique")
    check(strict_above_e2 == [(315, 344), (6111, 6674)], "Strict cutoff above E2 must include (6111, 6674)")

    # Non-strict cutoff |eps_y| <= tau: unique iff tau in [E1, E2)
    nonstrict_at_e1 = [pair for err, pair, _ in ranked if frac_le(err, e1)]
    nonstrict_at_e2 = [pair for err, pair, _ in ranked if frac_le(err, e2)]
    check(nonstrict_at_e1 == [(315, 344)], "Non-strict cutoff at E1 must already select (315, 344)")
    check(nonstrict_at_e2 == [(315, 344), (6111, 6674)], "Non-strict cutoff at E2 must include (6111, 6674)")

    print(
        "ALL_VERIFIED "
        f"common_gf={len(common_gf)} "
        f"fa_pairs={total_fa} "
        f"tuples={tuple_count} "
        f"distinct_ratios={len(ratio_witnesses)} "
        f"rank1={p1[0]}/{p1[1]}:{e1[0]}/{e1[1]} "
        f"rank2={p2[0]}/{p2[1]}:{e2[0]}/{e2[1]} "
        f"strict_interval=({e1[0]}/{e1[1]},{e2[0]}/{e2[1]}] "
        f"nonstrict_interval=[{e1[0]}/{e1[1]},{e2[0]}/{e2[1]})"
    )


if __name__ == "__main__":
    main()
