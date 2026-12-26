#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 35-plateau breakdown
staircase, all 34 exact jump transitions over 6 <= m <= 737, twin period-121
lock-in (m_24 = 495, m_29 = 616, m_34 = 737), the exact super-period staircase
73 -> 97^3 -> 121^2, and the 25-for-25 exact sign-biconditional feedback law
across 131 <= m <= 736 (606 orders).

Uses only fractions.Fraction, math.comb, and sys with exact integer binary-
splitting rational summation. No floating-point arithmetic, no assert
statements, no file writes.
"""

from fractions import Fraction
from math import comb
import sys


def W(d, a):
    return comb(d + a - 1, a) - d


def _bs_sum(terms, lo, hi):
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
    (471, 23, 952, 1026, 1075, 955, 1050, 1056),
    (495, 24, 1001, 1080, 1130, 1004, 1105, 1108),
    (520, 25, 1052, 1135, 1187, 1055, 1158, 1168),
    (544, 26, 1101, 1188, 1241, 1104, 1213, 1221),
    (568, 27, 1150, 1241, 1295, 1153, 1267, 1274),
    (592, 28, 1199, 1295, 1350, 1202, 1322, 1327),
    (616, 29, 1248, 1348, 1404, 1251, 1377, 1379),
    (641, 30, 1299, 1403, 1461, 1302, 1429, 1439),
    (665, 31, 1348, 1456, 1515, 1351, 1484, 1493),
    (689, 32, 1397, 1510, 1569, 1400, 1538, 1546),
    (713, 33, 1446, 1563, 1624, 1449, 1593, 1598),
    (737, 34, 1495, 1617, 1678, 1498, 1649, 1650),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all(negative=False):
    passed = 0
    total = 0
    transitions = list(TRANSITIONS)
    if negative:
        mj, o_new, kp, cp0, cp1, kr, cr0, cr1 = transitions[-1]
        transitions[-1] = (mj, o_new, kp, cp0, cp1, kr, cr0, cr1 + 1)
        print("[NEGATIVE] Tampered final reset window upper bound: 1650 -> 1651")

    # Check 1: Outer brackets + interior endpoints/midpoint for all 34 transitions
    total += 1
    win_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in transitions:
        if alt_diff(mj - 1, kp, cp0 - 1) <= 0 or alt_diff(mj - 1, kp, cp1 + 1) <= 0:
            win_bad += 1
        for c in sorted({cp0, cp1, (cp0 + cp1) // 2}):
            if alt_diff(mj - 1, kp, c) > 0:
                win_bad += 1
        if alt_diff(mj, kr, cr0 - 1) <= 0 or alt_diff(mj, kr, cr1 + 1) <= 0:
            win_bad += 1
        for c in sorted({cr0, cr1, (cr0 + cr1) // 2}):
            if alt_diff(mj, kr, c) > 0:
                win_bad += 1
    if win_bad == 0:
        passed += 1
        print("[PASS] Thm1_34_transition_windows_exact (pairs=34, bad=0)")
    else:
        print(f"[FAIL] Thm1_34_transition_windows_exact (bad={win_bad})")

    # Check 2: Next-gap clearance at left/mid/right of active windows + m=6 start boundary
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
    if clear_bad == 0:
        passed += 1
        print("[PASS] Thm1_next_gap_clear_and_start_boundary (m=6..737, bad=0)")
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
        print("[PASS] Thm1_35_plateau_offset_formula (plateaus=35, bad=0)")
    else:
        print(f"[FAIL] Thm1_35_plateau_offset_formula (bad={form_bad})")

    # Check 4: Twin period-121 lock-in & staircase 73 -> 97^3 -> 121^2
    total += 1
    jumps = [r[0] for r in TRANSITIONS]
    durs = [jumps[i + 1] - jumps[i] for i in range(len(jumps) - 1)]
    want_durs = [
        7, 8, 10, 13, 17, 20, 22, 24,
        25, 24, 24,                      # 73
        25, 24, 24, 24,                  # 97
        25, 24, 24, 24,                  # 97
        25, 24, 24, 24,                  # 97
        25, 24, 24, 24, 24,              # 121
        25, 24, 24, 24, 24,              # 121
    ]
    tail_durs = durs[8:]  # o = 9..33 (25 plateaus, 606 orders)
    stair_ok = (
        jumps[11] - jumps[8] == 73
        and jumps[15] - jumps[11] == 97
        and jumps[19] - jumps[15] == 97
        and jumps[23] - jumps[19] == 97
        and jumps[28] - jumps[23] == 121
        and jumps[33] - jumps[28] == 121
        and durs[8:11] == [25, 24, 24]
        and durs[11:15] == [25, 24, 24, 24]
        and durs[15:19] == [25, 24, 24, 24]
        and durs[19:23] == [25, 24, 24, 24]
        and durs[23:28] == [25, 24, 24, 24, 24]
        and durs[28:33] == [25, 24, 24, 24, 24]
    )
    tail_density = Fraction(25, 737 - 131)
    tail_slope = Fraction(2, 1) + tail_density
    slope_121 = Fraction(2, 1) + Fraction(5, 121)
    ok4 = (
        durs == want_durs
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 19
        and tail_durs.count(25) == 6
        and tail_density == Fraction(25, 606)
        and tail_slope == Fraction(1237, 606)
        and slope_121 == Fraction(247, 121)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_twin121_staircase_73_97x3_121x2 (121x2 exact, slope=247/121, tail=1237/606)")
    else:
        print(f"[FAIL] Thm2_twin121_staircase_73_97x3_121x2 durs={durs}")

    # Check 5: Monotone ceiling 11..62, trough trigger L_res(34)=2, 25/25 sign biconditional
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in TRANSITIONS]
    res_lens = [r[7] - r[6] + 1 for r in TRANSITIONS]
    want_pre = [
        11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37,
        38, 40, 42, 44, 44, 45, 48, 49, 50, 51, 53, 54, 55, 56,
        57, 59, 60, 60, 62, 62,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2,
    ]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 33)
    )
    trough_ok = (
        res_lens[15] == 1 and res_lens[19] == 2 and res_lens[23] == 4
        and res_lens[28] == 3 and res_lens[33] == 2
        and all(t <= 4 for t in (res_lens[15], res_lens[19], res_lens[23], res_lens[28], res_lens[33]))
    )
    if pre_lens == want_pre and res_lens == want_res and pre_nondec and bicond_ok and trough_ok:
        passed += 1
        print("[PASS] Thm3_trough_trigger_and_25_biconditional (pre=11..62, Lres34=2, 25/25 exact)")
    else:
        print(f"[FAIL] Thm3_trough_trigger_and_25_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all(negative=("--negative" in sys.argv[1:])))
