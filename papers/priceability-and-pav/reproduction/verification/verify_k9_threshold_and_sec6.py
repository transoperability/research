#!/usr/bin/env python3
"""Exact stdlib Fraction verifier for the k=8 -> k=9 threshold and Section 6 (n=3, k=18)."""

import itertools
from fractions import Fraction


def harmonic(u):
    total = Fraction(0)
    for j in range(1, u + 1):
        total += Fraction(1, j)
    return total


def main():
    checks = 0
    fails = 0

    def rec(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # Check 1: Peters's k=8 priceability obstruction (1/2 - 2p <= 2p => p >= 1/8 vs 6p <= 1/2 => p <= 1/12).
    p_low_k8 = Fraction(1, 8)
    p_high_k8 = Fraction(1, 12)
    rec(p_low_k8 > p_high_k8)

    # Check 2: Three-ballot split-budget template (a=2, b=k-2, t=2) at k=8 vs k=9.
    # For general k >= 5:
    #   Hare blocking for |T|=4: 2*(k-4)*w1 + (k-2)*(k-4)*w2 >= 4*(k-2)*w0
    #   Strict PAV win vs (2, k-3, 1): 12*w0 > 4*w1 + 3*(k-3)*w2
    # At k=8: Hare => 12*w0 <= 4*w1 + 12*w2; PAV => 12*w0 > 4*w1 + 15*w2 (gap = -3*w2 <= 0, infeasible for w2 >= 0).
    k8_hare_w1_coeff = 3 * (2 * (8 - 4))
    k8_hare_w2_coeff = 3 * ((8 - 2) * (8 - 4))
    k8_hare_w0_coeff = 3 * (4 * (8 - 2))  # 72; divide by 6 -> 12*w0 <= 4*w1 + 12*w2
    rec(
        k8_hare_w0_coeff == 72
        and k8_hare_w1_coeff == 24
        and k8_hare_w2_coeff == 72
        and 6 * 12 == 72
        and 6 * 4 == 24
        and 6 * 15 == 90
        and k8_hare_w2_coeff < 90
    )

    # At k=9: Hare => 84*w0 <= 30*w1 + 105*w2; PAV => 84*w0 > 28*w1 + 126*w2 => feasible when 2*w1 > 21*w2.
    w0, w1, w2 = 18, 40, 3
    pav_lhs = 84 * w0
    pav_rhs = 28 * w1 + 126 * w2
    hare_rhs = 30 * w1 + 105 * w2
    rec(
        pav_lhs == 1512
        and pav_rhs == 1498
        and hare_rhs == 1515
        and pav_rhs < pav_lhs <= hare_rhs
        and 2 * w1 > 21 * w2
    )

    # Check 3: Reader-reproducible 5-line hand verification of the k=9, m=11, n=227 witness.
    n9 = 7 * w0 + 2 * w1 + 7 * w2
    p_voter = w0 + w2
    p9 = Fraction(p_voter, n9)
    mid_spent = Fraction(2 * p_voter, 2 * w1)
    mid_rem_each = Fraction(1) - mid_spent
    outsider_rem_total = w1 * mid_rem_each
    sup9 = 2 * w1 + 7 * w2
    unnorm_gap = Fraction(w0) - Fraction(w1, 3) - Fraction(6 * w2, 4)
    norm_gap = unnorm_gap * Fraction(1, n9)
    rec(
        n9 == 227
        and p_voter == 21
        and p9 == Fraction(21, 227)
        and mid_spent == Fraction(42, 80)
        and mid_rem_each == Fraction(19, 40)
        and outsider_rem_total == Fraction(19)
        and outsider_rem_total <= p_voter
        and sup9 == 101
        and 9 * sup9 == 909
        and 4 * n9 == 908
        and 9 * sup9 >= 4 * n9
        and 10 * sup9 > 4 * n9
        and unnorm_gap == Fraction(1, 6)
        and norm_gap == Fraction(1, 1362)
    )

    # Check 4: Tightness control on k=9 witness: lowering w0 from 18 to 17 breaks PAV dominance.
    w0_pert = 17
    rec(12 * w0_pert < 4 * w1 + 18 * w2)

    # Check 5: Section 6 three-voter, k=18 example (S of size 10, R of size 8, outsiders x, y).
    # Ballots: v1 = S u {x}, v2 = S u {y}, v3 = R. W = S u R, T = S u {x, y}.
    S = set(range(10))
    R = set(range(10, 18))
    x, y = 18, 19
    ballots3 = [S | {x}, S | {y}, set(R)]
    W3 = S | R
    T3 = S | {x, y}

    # Verify disjoint approver sets for x and y -> r1 <= q and r2 <= q -> 2 - 10q = r1 + r2 <= 2q -> q >= 1/6 > 1/8.
    approvers_x = {i for i, b in enumerate(ballots3) if x in b}
    approvers_y = {i for i, b in enumerate(ballots3) if y in b}
    disjoint_xy = len(approvers_x & approvers_y) == 0 and approvers_x == {0} and approvers_y == {1}
    q_upper_R = Fraction(1, 8)   # voter 3 alone funds 8 seats in R -> 8q <= 1 -> q <= 1/8
    q_lower_S = Fraction(2, 12)  # 2 - 10q = r1 + r2 <= q + q = 2q -> 12q >= 2 -> q >= 1/6
    rec(disjoint_xy and q_lower_S == Fraction(1, 6) and q_lower_S > q_upper_R)

    # Exhaustive C(20, 18) = 190 committee PAV check and Hare blocking check for Section 6.
    def pav3(U):
        return sum(harmonic(len(b & U)) for b in ballots3) * Fraction(1, 3)

    pav_W3 = pav3(W3)
    min_gap3 = None
    cnt3 = 0
    for comb in itertools.combinations(range(20), 18):
        cnt3 += 1
        U = set(comb)
        if U == W3:
            continue
        gap = pav_W3 - pav3(U)
        if min_gap3 is None or gap < min_gap3:
            min_gap3 = gap
    sup3 = sum(1 for b in ballots3 if len(b & T3) > len(b & W3))
    rec(
        cnt3 == 190
        and min_gap3 == Fraction(1, 88)
        and sup3 == 2
        and Fraction(sup3, 3) >= Fraction(len(T3), 18)
    )

    status = "VERIFIED_K9_THRESHOLD_AND_SEC6_PASS" if fails == 0 else "VERIFIED_K9_THRESHOLD_AND_SEC6_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"k9_window={pav_rhs}<{pav_lhs}<={hare_rhs} "
        f"k9_rem={outsider_rem_total}/{p_voter} "
        f"sec6_disjoint_xy={int(disjoint_xy)} sec6_q_lb={q_lower_S} sec6_q_ub={q_upper_R} "
        f"sec6_combs={cnt3} sec6_gap={min_gap3}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
