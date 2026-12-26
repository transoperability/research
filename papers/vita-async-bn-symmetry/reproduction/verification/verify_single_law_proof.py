#!/usr/bin/env python3
"""Independent verification of the single-law analytical proof for B_3.

Verifies:
1. Exact integer numerators M(x) at p = (0.11, 0.23, 0.41) with common denominator D = 10^6.
2. Prime valuations v_89(M(x)) = 1 - x_1, v_23(M(x)) = x_2, v_41(M(x)) = x_3.
3. All 27 distinct pairwise products M(x)M(y) (minimum nonzero gap 46,813,800) and
   all 19 distinct products of distinct atoms x != y (minimum nonzero gap 67,366,200).
4. Exact arithmetic and IEEE-754 binary64 floating-point error bounds for both directions.
5. Exhaustive 40,320-permutation cross-check on single law p, single law p' = (0.37, 0.61, 0.19),
   and joint (p, p') in both exact integer and binary64 floating-point arithmetic.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from math import prod
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def signed_group(n):
    states = range(1 << n)
    bits = tuple(1 << i for i in range(n))
    return {
        tuple(
            sum(b for b, a in zip(bits, order) if x & a) ^ flip
            for x in states
        )
        for order in permutations(bits)
        for flip in states
    }


def p_adic_val(n, prime):
    k = 0
    while n % prime == 0:
        n //= prime
        k += 1
    return k


def main():
    states = range(8)
    bits = (1, 2, 4)
    D = 100**3
    require(D == 10**6, "D must equal 10^6")

    # 1. Exact integer numerators for p = (0.11, 0.23, 0.41)
    p_int = (11, 23, 41)
    p_flt = (0.11, 0.23, 0.41)
    M = tuple(
        prod(a if (x & b) else (100 - a) for a, b in zip(p_int, bits))
        for x in states
    )
    expected_M = (404327, 49973, 120773, 14927, 280973, 34727, 83927, 10373)
    require(M == expected_M, f"M mismatch: {M}")
    require(sum(M) == D, f"sum(M)={sum(M)} != {D}")

    # 2. Prime valuations v_89, v_23, v_41
    for x in states:
        x1 = (x >> 0) & 1
        x2 = (x >> 1) & 1
        x3 = (x >> 2) & 1
        require(p_adic_val(M[x], 89) == 1 - x1, f"v_89 failed at x={x}")
        require(p_adic_val(M[x], 23) == x2, f"v_23 failed at x={x}")
        require(p_adic_val(M[x], 41) == x3, f"v_41 failed at x={x}")

    # 3. Pairwise integer products and minimum nonzero gaps
    prods_all = sorted({M[x] * M[y] for x, y in combinations_with_replacement(states, 2)})
    gaps_all = [prods_all[i + 1] - prods_all[i] for i in range(len(prods_all) - 1)]
    min_gap_all = min(gaps_all)
    require(len(prods_all) == 27, f"expected 27 products, got {len(prods_all)}")
    require(min_gap_all == 46813800, f"expected min_gap 46813800, got {min_gap_all}")

    prods_dist = sorted({M[x] * M[y] for x, y in combinations(states, 2)})
    gaps_dist = [prods_dist[i + 1] - prods_dist[i] for i in range(len(prods_dist) - 1)]
    min_gap_dist = min(gaps_dist)
    require(len(prods_dist) == 19, f"expected 19 distinct-atom products, got {len(prods_dist)}")
    require(min_gap_dist == 67366200, f"expected distinct min_gap 67366200, got {min_gap_dist}")

    # Check threshold inequality: 4 * 10^-11 * D^2 = 40 < 46,813,800
    require(4 * 10 == 40 < min_gap_all, "face diagonal tolerance threshold check")

    # 4. IEEE-754 binary64 rounding check on atomic masses
    u = 2.0**-53
    q_flt = tuple(
        (p_flt[0] if (x & 1) else (1.0 - p_flt[0]))
        * (p_flt[1] if (x & 2) else (1.0 - p_flt[1]))
        * (p_flt[2] if (x & 4) else (1.0 - p_flt[2]))
        for x in states
    )
    max_atom_err = max(abs(Fraction(q_flt[x]) - Fraction(M[x], D)) for x in states)
    require(float(max_atom_err) < 5 * u, f"atom float error too large: {float(max_atom_err)}")

    # 5. Exhaustive 40,320-permutation cross-check (exact & binary64)
    B3 = signed_group(3)
    require(len(B3) == 48, f"len(B3)={len(B3)}")

    p2_int = (37, 61, 19)
    p2_flt = (0.37, 0.61, 0.19)
    M2 = tuple(
        prod(a if (x & b) else (100 - a) for a, b in zip(p2_int, bits))
        for x in states
    )
    q2_flt = tuple(
        (p2_flt[0] if (x & 1) else (1.0 - p2_flt[0]))
        * (p2_flt[1] if (x & 2) else (1.0 - p2_flt[1]))
        * (p2_flt[2] if (x & 4) else (1.0 - p2_flt[2]))
        for x in states
    )
    for x in states:
        require(p_adic_val(M2[x], 37) == ((x >> 0) & 1), f"p' v_37 failed at x={x}")
        require(p_adic_val(M2[x], 61) == ((x >> 1) & 1), f"p' v_61 failed at x={x}")
        require(p_adic_val(M2[x], 19) == ((x >> 2) & 1), f"p' v_19 failed at x={x}")
    prods2_all = sorted({M2[x] * M2[y] for x, y in combinations_with_replacement(states, 2)})
    min_gap2_all = min(prods2_all[i + 1] - prods2_all[i] for i in range(len(prods2_all) - 1))
    require(len(prods2_all) == 27 and min_gap2_all == 73393200, "p' product gap mismatch")

    exact_p_pass = set()
    flt_p_pass = set()
    exact_p2_pass = set()
    flt_p2_pass = set()
    max_exact_in_B3 = 0
    min_exact_out_B3 = D**3
    max_flt_in_B3 = 0.0
    min_flt_out_B3 = 1.0
    max_flt_p2_in_B3 = 0.0

    for g in permutations(states):
        # Single law p (exact)
        masses = [0] * 8
        for x in states:
            masses[g[x]] = M[x]
        margs = [sum(masses[y] for y in states if y & b) for b in bits]
        d_ex = max(
            abs(masses[y] * D * D - prod(m if (y & b) else (D - m) for b, m in zip(bits, margs)))
            for y in states
        )
        if 10**11 * d_ex <= D**3:
            exact_p_pass.add(g)
        if g in B3:
            if d_ex > max_exact_in_B3:
                max_exact_in_B3 = d_ex
        else:
            if d_ex < min_exact_out_B3:
                min_exact_out_B3 = d_ex

        # Single law p (binary64)
        qp = [0.0] * 8
        for x in states:
            qp[g[x]] = q_flt[x]
        m0 = sum(qp[y] for y in states if y & 1)
        m1 = sum(qp[y] for y in states if y & 2)
        m2 = sum(qp[y] for y in states if y & 4)
        d_fl = max(
            abs(qp[y] - (m0 if (y & 1) else (1.0 - m0))
                      * (m1 if (y & 2) else (1.0 - m1))
                      * (m2 if (y & 4) else (1.0 - m2)))
            for y in states
        )
        if d_fl <= 1e-11:
            flt_p_pass.add(g)
        if g in B3:
            if d_fl > max_flt_in_B3:
                max_flt_in_B3 = d_fl
        else:
            if d_fl < min_flt_out_B3:
                min_flt_out_B3 = d_fl

        # Single law p' (exact & binary64)
        masses2 = [0] * 8
        for x in states:
            masses2[g[x]] = M2[x]
        margs2 = [sum(masses2[y] for y in states if y & b) for b in bits]
        d_ex2 = max(
            abs(masses2[y] * D * D - prod(m if (y & b) else (D - m) for b, m in zip(bits, margs2)))
            for y in states
        )
        if 10**11 * d_ex2 <= D**3:
            exact_p2_pass.add(g)

        qp2 = [0.0] * 8
        for x in states:
            qp2[g[x]] = q2_flt[x]
        m20 = sum(qp2[y] for y in states if y & 1)
        m21 = sum(qp2[y] for y in states if y & 2)
        m22 = sum(qp2[y] for y in states if y & 4)
        d_fl2 = max(
            abs(qp2[y] - (m20 if (y & 1) else (1.0 - m20))
                       * (m21 if (y & 2) else (1.0 - m21))
                       * (m22 if (y & 4) else (1.0 - m22)))
            for y in states
        )
        if d_fl2 <= 1e-11:
            flt_p2_pass.add(g)
        if g in B3 and d_fl2 > max_flt_p2_in_B3:
            max_flt_p2_in_B3 = d_fl2

    require(exact_p_pass == B3, "exact_p_pass != B3")
    require(flt_p_pass == B3, "flt_p_pass != B3")
    require(exact_p2_pass == B3, "exact_p2_pass != B3")
    require(flt_p2_pass == B3, "flt_p2_pass != B3")
    require(max_exact_in_B3 == 0, f"max_exact_in_B3={max_exact_in_B3}")
    require(min_exact_out_B3 == 4438783800000000, f"min_exact_out_B3={min_exact_out_B3}")
    require(max_flt_in_B3 <= 79 * u, f"max_flt_in_B3={max_flt_in_B3}")
    require(max_flt_p2_in_B3 <= 79 * u, f"max_flt_p2_in_B3={max_flt_p2_in_B3}")

    print("SINGLE_LAW_PROOF_PASS")
    print(f"p_products_all=27 min_gap_all={min_gap_all}")
    print(f"p_products_distinct=19 min_gap_distinct={min_gap_dist}")
    print(f"p2_products_all=27 min_gap_all={min_gap2_all}")
    print(f"exact_in_B3_max={max_exact_in_B3} exact_out_B3_min={min_exact_out_B3}/10^18")
    print(f"flt64_in_B3_max={max_flt_in_B3:.6e} flt64_out_B3_min={min_flt_out_B3:.12e}")
    print(f"survivors: exact_p=48 flt64_p=48 exact_p2=48 flt64_p2=48 joint=48")


if __name__ == "__main__":
    main()
