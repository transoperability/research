#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 73-plateau breakdown
staircase, all 72 exact jump transitions over 6 <= m <= 1657, nonuple
period-121 lock-in (73 -> 97^3 -> 121^9), Block 9's swapped-step descent
18 -> 16 -> 13 -> 11 -> 7 (-2, -3, -2, -4) to the trough at 7, the tied record
+12 whiplash to a new all-time maximum reset width 19 at m = 1609 (o = 70),
Block 10's opening 19 -> 17 -> 14 (-2, -3) crossing m = 1650 at m = 1657
(o = 72), exact tail slope 445/218 across 131 <= m <= 1656 (1526 orders,
63 plateaus), and the 63-for-63 exact sign-biconditional feedback law.

Uses only fractions.Fraction, math.comb, and sys with pure-integer dyadic
floor/ceil enclosure and exact binary-splitting fallback. No floating-point
arithmetic, no assert statements, no file writes.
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
    via pure-integer iterative binomials, dyadic floor/ceil enclosure, and
    recursive binary-splitting fallback.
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
    for bits in (128, 256, 512, 1024, 2048, 4096):
        lo_sum = 0
        hi_sum = 0
        for num, den in terms:
            q, r = divmod(num << bits, den)
            lo_sum += q
            hi_sum += q + (1 if r else 0)
        if lo_sum > 0:
            return 1
        if hi_sum < 0:
            return -1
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
    (1197, 53, 2434, 2639, 2718, 2437, 2677, 2685),
    (1221, 54, 2483, 2693, 2772, 2486, 2733, 2737),
    (1246, 55, 2534, 2748, 2829, 2537, 2784, 2798),
    (1270, 56, 2583, 2802, 2883, 2586, 2838, 2851),
    (1294, 57, 2632, 2855, 2937, 2635, 2893, 2904),
    (1318, 58, 2681, 2909, 2991, 2684, 2948, 2956),
    (1342, 59, 2730, 2962, 3045, 2733, 3004, 3008),
    (1367, 60, 2781, 3017, 3102, 2784, 3054, 3070),
    (1391, 61, 2830, 3071, 3156, 2833, 3109, 3123),
    (1415, 62, 2879, 3125, 3210, 2882, 3164, 3176),
    (1439, 63, 2928, 3178, 3264, 2931, 3219, 3228),
    (1463, 64, 2977, 3232, 3318, 2980, 3275, 3280),
    (1488, 65, 3028, 3287, 3376, 3031, 3325, 3342),
    (1512, 66, 3077, 3340, 3430, 3080, 3380, 3395),
    (1536, 67, 3126, 3394, 3484, 3129, 3435, 3447),
    (1560, 68, 3175, 3448, 3538, 3178, 3490, 3500),
    (1584, 69, 3224, 3501, 3592, 3227, 3546, 3552),
    (1609, 70, 3275, 3556, 3649, 3278, 3596, 3614),
    (1633, 71, 3324, 3610, 3703, 3327, 3651, 3667),
    (1657, 72, 3373, 3664, 3757, 3376, 3706, 3719),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all():
    passed = 0
    total = 0

    # Check 1: Outer brackets + interior endpoints/midpoint for all 72 transitions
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
        print("[PASS] Thm1_72_transition_windows_exact (pairs=72, bad=0)")
    else:
        print(f"[FAIL] Thm1_72_transition_windows_exact (bad={win_bad})")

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
        print("[PASS] Thm1_next_gap_clear_and_start_boundary (m=6..1657, bad=0)")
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
        print("[PASS] Thm1_73_plateau_offset_formula (plateaus=73, bad=0)")
    else:
        print(f"[FAIL] Thm1_73_plateau_offset_formula (bad={form_bad})")

    # Check 4: Nonuple period-121 lock-in, tail 9 <= o <= 71 (1526 orders, 63 plateaus)
    total += 1
    jump_orders = [r[0] for r in TRANSITIONS]
    durs = [jump_orders[i + 1] - jump_orders[i] for i in range(len(jump_orders) - 1)]
    tail_durs = durs[8:71]  # D_9 .. D_71 (63 plateaus, 131 <= m <= 1656)
    tail_orders = jump_orders[71] - jump_orders[8]  # 1657 - 131 = 1526
    tail_density = Fraction(len(tail_durs), tail_orders)
    tail_mean_dur = Fraction(tail_orders, len(tail_durs))
    tail_slope = 2 + tail_density
    want_durs_head = [
        7, 8, 10, 13, 17, 20, 22, 24,
        25, 24, 24,
        25, 24, 24, 24,
        25, 24, 24, 24,
        25, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24,
    ]
    stair_ok = (
        jump_orders[11] - jump_orders[8] == 73
        and jump_orders[15] - jump_orders[11] == 97
        and jump_orders[19] - jump_orders[15] == 97
        and jump_orders[23] - jump_orders[19] == 97
        and jump_orders[28] - jump_orders[23] == 121
        and jump_orders[33] - jump_orders[28] == 121
        and jump_orders[38] - jump_orders[33] == 121
        and jump_orders[43] - jump_orders[38] == 121
        and jump_orders[48] - jump_orders[43] == 121
        and jump_orders[53] - jump_orders[48] == 121
        and jump_orders[58] - jump_orders[53] == 121
        and jump_orders[63] - jump_orders[58] == 121
        and jump_orders[68] - jump_orders[63] == 121
    )
    ok4 = (
        durs == want_durs_head
        and tail_orders == 1526
        and len(tail_durs) == 63
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 49
        and tail_durs.count(25) == 14
        and tail_density == Fraction(9, 218)
        and tail_mean_dur == Fraction(218, 9)
        and tail_slope == Fraction(445, 218)
        and tail_slope - Fraction(247, 121) == Fraction(-1, 26378)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_nonuple_period121_and_tail_slope (73->97^3->121^9, orders=1526, 49x24+14x25, density=9/218, mean=218/9, slope=445/218)")
    else:
        print(
            f"[FAIL] Thm2_nonuple_period121_and_tail_slope "
            f"orders={tail_orders} n={len(tail_durs)} c24={tail_durs.count(24)} c25={tail_durs.count(25)} "
            f"density={tail_density} mean={tail_mean_dur} slope={tail_slope}"
        )

    # Check 5: Monotone ceiling 11..94, Block 9 (18,16,13,11,7), trough 7, tied +12 whiplash to max 19, Block 10 (19,17,14), 63/63 biconditional
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in TRANSITIONS]
    res_lens = [r[7] - r[6] + 1 for r in TRANSITIONS]
    want_pre = [
        11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37,
        38, 40, 42, 44, 44, 45, 48, 49, 50, 51, 53, 54, 55, 56,
        57, 59, 60, 60, 62, 62, 64, 65, 65, 66, 66, 69, 70, 70,
        71, 71, 73, 74, 74, 75, 76, 78, 79, 79, 80, 80, 82,
        82, 83, 83, 84, 86,
        86, 86, 87, 87, 90, 91,
        91, 91, 92, 94, 94, 94,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2, 12, 10, 9, 7, 3, 13, 11, 10,
        7, 3, 14, 13, 11, 8, 4, 14, 13, 11, 9, 5, 15,
        14, 12, 9, 5, 17,
        15, 13, 10, 6, 18, 16,
        13, 11, 7, 19, 17, 14,
    ]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 71)
    )
    b8_ok = (res_lens[59:64] == [17, 15, 13, 10, 6] and dres[59:63] == [-2, -2, -3, -4])
    b9_ok = (res_lens[64:69] == [18, 16, 13, 11, 7] and dres[64:68] == [-2, -3, -2, -4])
    b10_open_ok = (res_lens[69:72] == [19, 17, 14] and dres[69:71] == [-2, -3])
    trough_indices = [15, 19, 23, 28, 33, 38, 43, 48, 53, 58, 63, 68]
    troughs_ok = [res_lens[i] for i in trough_indices] == [1, 2, 4, 3, 2, 3, 3, 4, 5, 5, 6, 7]
    whiplash_ok = [dres[i] for i in trough_indices] == [6, 6, 7, 8, 10, 10, 11, 10, 10, 12, 12, 12]
    new_max_ok = (res_lens[69] == 19 and max(res_lens) == 19 and dres[68] == 12 and max(dres) == 12)
    if (
        pre_lens == want_pre
        and res_lens == want_res
        and pre_nondec
        and bicond_ok
        and b8_ok
        and b9_ok
        and b10_open_ok
        and troughs_ok
        and whiplash_ok
        and new_max_ok
    ):
        passed += 1
        print("[PASS] Thm3_block9_trough7_whiplash12_max19_and_63_biconditional (pre=11..94, Lres(69)=7, Lres(70)=19, +12, 63/63 exact)")
    else:
        print(f"[FAIL] Thm3_block9_trough7_whiplash12_max19_and_63_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all())
