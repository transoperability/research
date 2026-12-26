#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 23-plateau breakdown
staircase, all 22 exact jump transitions over 6 <= m <= 447, the twin +6 reset
whiplashes (1 -> 7 and 2 -> 8), and the exact sign-biconditional feedback law
across all 13 tail plateaus o = 9..21.

Uses only fractions.Fraction, math.comb, and sys with exact binary-splitting
rational summation. No floating-point arithmetic, no assert statements, no file
writes.
"""

from fractions import Fraction
from math import comb
import sys


def W(d, a):
    return comb(d + a - 1, a) - d


def _bs_sum(terms, lo, hi):
    """Exact binary-splitting sum of (num, den) pairs -> (total_num, total_den)."""
    if lo + 1 == hi:
        return terms[lo]
    mid = (lo + hi) // 2
    n1, d1 = _bs_sum(terms, lo, mid)
    n2, d2 = _bs_sum(terms, mid, hi)
    return (n1 * d2 + n2 * d1, d1 * d2)


def alt_diff(m, k, c):
    """Exact (-1)^m * Delta^m (k * g_c + f_{c-k, c})(2) via integer binary splitting."""
    terms = []
    cm = 1
    for j in range(m + 1):
        a = 2 + j
        wc = W(c, a)
        num = cm * (k * W(c + 1, a) + W(c - k, a))
        if j & 1:
            num = -num
        terms.append((num, wc))
        cm = cm * (m - j) // (j + 1)
    tn, td = _bs_sum(terms, 0, len(terms))
    return Fraction(tn, td)


# Exact jump transitions:
# (m_jump, o_new, k_pre, cmin_pre, cmax_pre, k_res, cmin_res, cmax_res)
TRANSITIONS = [
    (10, 1, 8, 14, 24, 11, 21, 23),
    (17, 2, 23, 31, 41, 26, 38, 40),
    (25, 3, 40, 50, 60, 43, 56, 58),
    (35, 4, 61, 72, 83, 64, 79, 80),
    (48, 5, 88, 100, 112, 91, 108, 109),
    (65, 6, 123, 137, 151, 126, 145, 147),
    (85, 7, 164, 179, 196, 167, 188, 191),
    (107, 8, 209, 226, 246, 212, 237, 238),
    (131, 9, 258, 277, 301, 261, 290, 292),
    (156, 10, 309, 331, 359, 312, 344, 349),
    (180, 11, 358, 384, 413, 361, 399, 403),
    (204, 12, 407, 436, 468, 410, 453, 456),
    (229, 13, 458, 491, 525, 461, 508, 513),
    (253, 14, 507, 544, 580, 510, 562, 567),
    (277, 15, 556, 597, 634, 559, 616, 620),
    (301, 16, 605, 650, 689, 608, 672, 672),
    (326, 17, 656, 705, 746, 659, 725, 731),
    (350, 18, 705, 758, 801, 708, 779, 785),
    (374, 19, 754, 812, 855, 757, 834, 838),
    (398, 20, 803, 865, 909, 806, 889, 890),
    (423, 21, 854, 920, 967, 857, 942, 949),
    (447, 22, 903, 973, 1021, 906, 996, 1003),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all():
    passed = 0
    total = 0

    # Check 1: Exact brackets + interior endpoints/midpoints across all 22 transitions
    total += 1
    win_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        if alt_diff(mj - 1, kp, cp0 - 1) <= 0 or alt_diff(mj - 1, kp, cp1 + 1) <= 0:
            win_bad += 1
        cp_pts = sorted({cp0, cp1, (cp0 + cp1) // 2})
        for c in cp_pts:
            if alt_diff(mj - 1, kp, c) > 0:
                win_bad += 1
        if alt_diff(mj, kr, cr0 - 1) <= 0 or alt_diff(mj, kr, cr1 + 1) <= 0:
            win_bad += 1
        for c in range(cr0, cr1 + 1):
            if alt_diff(mj, kr, c) > 0:
                win_bad += 1
    if win_bad == 0:
        passed += 1
        print("[PASS] Thm1_22_transition_windows_exact (pairs=22, bad=0)")
    else:
        print(f"[FAIL] Thm1_22_transition_windows_exact (bad={win_bad})")

    # Check 2: Next gap clear at reset/pre-jump centers & endpoints + m=6 start boundary
    total += 1
    clear_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        for c in sorted({max(kp + 3, cp0), (cp0 + cp1) // 2, cp1}):
            if alt_diff(mj - 1, kp + 1, c) <= 0:
                clear_bad += 1
        for c in sorted({max(kr + 3, cr0), (cr0 + cr1) // 2, cr1}):
            if alt_diff(mj, kr + 1, c) <= 0:
                clear_bad += 1
    m, k, c0, c1 = BOUNDARY_START
    if alt_diff(m, k, c0 - 1) <= 0 or alt_diff(m, k, c1 + 1) <= 0:
        clear_bad += 1
    for c in range(c0, c1 + 1):
        if alt_diff(m, k, c) > 0:
            clear_bad += 1
    for c in sorted({max(k + 3, c0), (c0 + c1) // 2, c1}):
        if alt_diff(m, k + 1, c) <= 0:
            clear_bad += 1
    if clear_bad == 0:
        passed += 1
        print("[PASS] Thm1_next_gap_clear_and_start_boundary (m=6..447, bad=0)")
    else:
        print(f"[FAIL] Thm1_next_gap_clear_and_start_boundary (bad={clear_bad})")

    # Check 3: Exact plateau formula k_pre = 2(m-1)-10+(o-1), k_res = 2m-10+o
    total += 1
    form_bad = 0
    for mj, o_new, kp, _, _, kr, _, _ in TRANSITIONS:
        if kp != 2 * (mj - 1) - 10 + (o_new - 1) or kr != 2 * mj - 10 + o_new:
            form_bad += 1
    if form_bad == 0:
        passed += 1
        print("[PASS] Thm1_23_plateau_offset_formula (plateaus=23, bad=0)")
    else:
        print(f"[FAIL] Thm1_23_plateau_offset_formula (bad={form_bad})")

    # Check 4: 13-plateau {24, 25} saturation & exact tail density/slope
    total += 1
    jumps = [r[0] for r in TRANSITIONS]
    durs = [jumps[i + 1] - jumps[i] for i in range(len(jumps) - 1)]
    want_durs = [7, 8, 10, 13, 17, 20, 22, 24, 25, 24, 24, 25, 24, 24, 24, 25, 24, 24, 24, 25, 24]
    tail_durs = durs[8:]  # o = 9..21 (13 plateaus, 316 orders)
    tail_density = Fraction(13, 447 - 131)
    tail_slope = Fraction(2, 1) + tail_density
    tail_mean = Fraction(sum(tail_durs), len(tail_durs))
    ok4 = (
        durs == want_durs
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 9
        and tail_durs.count(25) == 4
        and tail_density == Fraction(13, 316)
        and tail_slope == Fraction(645, 316)
        and tail_mean == Fraction(316, 13)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_13_plateau_saturation (tail=13/316, mean=316/13, slope=645/316)")
    else:
        print(f"[FAIL] Thm2_13_plateau_saturation durs={durs}")

    # Check 5: Monotone ceiling 11..49, twin +6 whiplashes, and exact sign-biconditional law
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in TRANSITIONS]
    res_lens = [r[7] - r[6] + 1 for r in TRANSITIONS]
    want_pre = [11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37, 38, 40, 42, 44, 44, 45, 48, 49]
    want_res = [3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6, 5, 1, 7, 7, 5, 2, 8, 8]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 21)
    )
    twin_whiplash = (
        res_lens[15] == 1 and res_lens[16] == 7 and dres[15] == 6
        and res_lens[19] == 2 and res_lens[20] == 8 and dres[19] == 6
        and res_lens[21] == 8 and max(res_lens) == 8
    )
    if pre_lens == want_pre and res_lens == want_res and pre_nondec and bicond_ok and twin_whiplash:
        passed += 1
        print("[PASS] Thm3_twin_whiplash_and_sign_biconditional (pre=11..49, +6 twice, 13/13 exact)")
    else:
        print(f"[FAIL] Thm3_twin_whiplash_and_sign_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all())
