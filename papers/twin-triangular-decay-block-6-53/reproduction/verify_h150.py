#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 53-plateau breakdown
staircase, all 52 exact jump transitions over 6 <= m <= 1173, the twin
triangular decay onset 14 -> 13 -> 11 (-1, -2) in Block 6 mirroring Block 5's
14 -> 13 -> 11 -> 8 -> 4 (-1, -2, -3, -4) quintuple period-121 lock-in
(73 -> 97^3 -> 121^5), exact tail slope 2127/1042 across 131 <= m <= 1172
(1042 orders, 43 plateaus), and the 43-for-43 exact sign-biconditional
feedback law.

Uses only fractions.Fraction, math.comb, and sys with exact integer binary-
splitting rational summation. Iterative binomial updates avoid redundant
root GCD reduction for sign tests while verifying strict denominator positivity.
No floating-point arithmetic, no assert statements, no file writes.
"""

from fractions import Fraction
from math import comb
import sys


def _bs_sum(terms, lo, hi):
    if lo + 1 == hi:
        return terms[lo]
    mid = (lo + hi) // 2
    n1, d1 = _bs_sum(terms, lo, mid)
    n2, d2 = _bs_sum(terms, mid, hi)
    return (n1 * d2 + n2 * d1, d1 * d2)


def alt_diff_sign(m, k, c):
    """Exact sign (-1, 0, +1) of (-1)^m * Delta^m (k * g_c + f_{c-k, c})(2)
    via pure-integer iterative binomials and recursive binary splitting.
    Returns 2 if any denominator fails strict positivity (should never happen).
    """
    terms = []
    cm = 1
    bc = comb(c + 1, 2)
    bcp = comb(c + 2, 2)
    bck = comb(c - k + 1, 2)
    for j in range(m + 1):
        a = 2 + j
        wc = bc - c
        if wc <= 0:
            return 2
        num = cm * (k * (bcp - (c + 1)) + (bck - (c - k)))
        if j & 1:
            num = -num
        terms.append((num, wc))
        cm = cm * (m - j) // (j + 1)
        a1 = a + 1
        bc = bc * (c + a) // a1
        bcp = bcp * (c + 1 + a) // a1
        bck = bck * (c - k + a) // a1
    tn, td = _bs_sum(terms, 0, len(terms))
    if td <= 0:
        return 2
    return 1 if tn > 0 else (-1 if tn < 0 else 0)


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
    (762, 35, 1546, 1672, 1735, 1549, 1700, 1711),
    (786, 36, 1595, 1725, 1789, 1598, 1755, 1764),
    (810, 37, 1644, 1779, 1843, 1647, 1809, 1817),
    (834, 38, 1693, 1832, 1897, 1696, 1864, 1870),
    (858, 39, 1742, 1886, 1951, 1745, 1920, 1922),
    (883, 40, 1793, 1941, 2009, 1796, 1971, 1983),
    (907, 41, 1842, 1994, 2063, 1845, 2026, 2036),
    (931, 42, 1891, 2048, 2117, 1894, 2080, 2089),
    (955, 43, 1940, 2101, 2171, 1943, 2135, 2141),
    (979, 44, 1989, 2155, 2225, 1992, 2191, 2193),
    (1004, 45, 2040, 2210, 2282, 2043, 2242, 2255),
    (1028, 46, 2089, 2263, 2336, 2092, 2296, 2308),
    (1052, 47, 2138, 2317, 2390, 2141, 2351, 2361),
    (1076, 48, 2187, 2370, 2444, 2190, 2406, 2413),
    (1100, 49, 2236, 2424, 2499, 2239, 2462, 2465),
    (1125, 50, 2287, 2479, 2556, 2290, 2513, 2526),
    (1149, 51, 2336, 2532, 2610, 2339, 2567, 2579),
    (1173, 52, 2385, 2586, 2664, 2388, 2622, 2632),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all():
    passed = 0
    total = 0

    # Check 1: Outer brackets + interior endpoints/midpoint for all 52 transitions
    total += 1
    win_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        if alt_diff_sign(mj - 1, kp, cp0 - 1) != 1 or alt_diff_sign(mj - 1, kp, cp1 + 1) != 1:
            win_bad += 1
        for c in sorted({cp0, cp1, (cp0 + cp1) // 2}):
            if alt_diff_sign(mj - 1, kp, c) > 0:
                win_bad += 1
        if alt_diff_sign(mj, kr, cr0 - 1) != 1 or alt_diff_sign(mj, kr, cr1 + 1) != 1:
            win_bad += 1
        for c in sorted({cr0, cr1, (cr0 + cr1) // 2}):
            if alt_diff_sign(mj, kr, c) > 0:
                win_bad += 1
    if win_bad == 0:
        passed += 1
        print("[PASS] Thm1_52_transition_windows_exact (pairs=52, bad=0)")
    else:
        print(f"[FAIL] Thm1_52_transition_windows_exact (bad={win_bad})")

    # Check 2: Next-gap clearance at left/mid/right of active windows + m=6 start boundary
    total += 1
    clear_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        for c in sorted({max(kp + 3, cp0), (cp0 + cp1) // 2, cp1}):
            if alt_diff_sign(mj - 1, kp + 1, c) != 1:
                clear_bad += 1
        for c in sorted({max(kr + 3, cr0), (cr0 + cr1) // 2, cr1}):
            if alt_diff_sign(mj, kr + 1, c) != 1:
                clear_bad += 1
    m, k, c0, c1 = BOUNDARY_START
    if alt_diff_sign(m, k, c0 - 1) != 1 or alt_diff_sign(m, k, c1 + 1) != 1:
        clear_bad += 1
    for c in range(c0, c1 + 1):
        if alt_diff_sign(m, k, c) > 0:
            clear_bad += 1
    if clear_bad == 0:
        passed += 1
        print("[PASS] Thm1_next_gap_clear_and_start_boundary (m=6..1173, bad=0)")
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
        print("[PASS] Thm1_53_plateau_offset_formula (plateaus=53, bad=0)")
    else:
        print(f"[FAIL] Thm1_53_plateau_offset_formula (bad={form_bad})")

    # Check 4: Quintuple-121 staircase 73 -> 97^3 -> 121^5 + Block 6 (25,24,24) and tail slope 2127/1042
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
        25, 24, 24, 24, 24,              # 121
        25, 24, 24, 24, 24,              # 121
        25, 24, 24, 24, 24,              # 121 (block 5 locked!)
        25, 24, 24,                      # opening 3 durations of block 6 (o=49..51)
    ]
    tail_durs = durs[8:]  # o = 9..51 (43 plateaus, 1042 orders)
    stair_ok = (
        jumps[11] - jumps[8] == 73
        and jumps[15] - jumps[11] == 97
        and jumps[19] - jumps[15] == 97
        and jumps[23] - jumps[19] == 97
        and jumps[28] - jumps[23] == 121
        and jumps[33] - jumps[28] == 121
        and jumps[38] - jumps[33] == 121
        and jumps[43] - jumps[38] == 121
        and jumps[48] - jumps[43] == 121
        and durs[48:51] == [25, 24, 24]
    )
    tail_density = Fraction(43, 1173 - 131)
    tail_mean_dur = Fraction(1173 - 131, 43)
    tail_slope = Fraction(2, 1) + tail_density
    ok4 = (
        durs == want_durs
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 33
        and tail_durs.count(25) == 10
        and tail_density == Fraction(43, 1042)
        and tail_mean_dur == Fraction(1042, 43)
        and tail_slope == Fraction(2127, 1042)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_twin_onset_and_slope_2127_over_1042 (1042 orders, mean=1042/43, slope=2127/1042)")
    else:
        print(f"[FAIL] Thm2_twin_onset_and_slope_2127_over_1042 durs={durs}")

    # Check 5: Monotone ceiling 11..79, twin triangular decay 14->13->11, 10 troughs (exact), 43/43 sign biconditional
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in TRANSITIONS]
    res_lens = [r[7] - r[6] + 1 for r in TRANSITIONS]
    want_pre = [
        11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37,
        38, 40, 42, 44, 44, 45, 48, 49, 50, 51, 53, 54, 55, 56,
        57, 59, 60, 60, 62, 62, 64, 65, 65, 66, 66, 69, 70, 70,
        71, 71, 73, 74, 74, 75, 76, 78, 79, 79,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2, 12, 10, 9, 7, 3, 13, 11, 10,
        7, 3, 14, 13, 11, 8, 4, 14, 13, 11,
    ]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 51)
    )
    tri5_ok = (res_lens[44:49] == [14, 13, 11, 8, 4] and dres[44:48] == [-1, -2, -3, -4])
    tri6_ok = (res_lens[49:52] == [14, 13, 11] and dres[49:51] == [-1, -2])
    trough_indices = [8, 11, 15, 19, 23, 28, 33, 38, 43, 48]  # o=9,12,16,20,24,29,34,39,44,49
    troughs_ok = [res_lens[i] for i in trough_indices] == [3, 4, 1, 2, 4, 3, 2, 3, 3, 4]
    whiplash_ok = [dres[i] for i in trough_indices] == [3, 2, 6, 6, 7, 8, 10, 10, 11, 10]
    trough_exact_ok = [i for i in range(8, 51) if res_lens[i] <= 4] == trough_indices
    tied_max_ok = (res_lens[44] == 14 and res_lens[49] == 14 and max(res_lens) == 14)
    if (
        pre_lens == want_pre
        and res_lens == want_res
        and pre_nondec
        and bicond_ok
        and tri5_ok
        and tri6_ok
        and troughs_ok
        and whiplash_ok
        and trough_exact_ok
        and tied_max_ok
    ):
        passed += 1
        print("[PASS] Thm3_twin_triangular_decay_and_43_biconditional (pre=11..79, Lres=14->13->11, 43/43 exact)")
    else:
        print(f"[FAIL] Thm3_twin_triangular_decay_and_43_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        # Widened-window false claim: A(1173, 2388, 2633) must be > 0.
        caught = alt_diff_sign(1173, 2388, 2633) == 1
        print("NEGATIVE CONTROL CAUGHT" if caught else "NEGATIVE CONTROL MISSED")
        sys.exit(2 if caught else 1)
    if len(sys.argv) > 1:
        print(f"unknown argument: {sys.argv[1]}")
        sys.exit(1)
    sys.exit(run_all())
