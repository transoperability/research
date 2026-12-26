#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 102-plateau breakdown
staircase, all 101 exact jump transitions over 6 <= m <= 2359 (passing the
centennial jump o = 100 at m = 2334), the return to quadruple period-121
(73 -> 97^3 -> 121^10 -> 145 -> 121^4), the exact +1 pointwise shift between
Blocks 14 and 15 (both with step sequence (-3, -2, -4, -5)), the third strict
decrease in L_pre (108 -> 107 at m = 2165, matching the spacing 85, 89, 93),
the quadruple flat plateau 110^4 (o = 96..99), the tied all-time maximum
L_res = 22 at o = 96 (m = 2238) and o = 101 (m = 2359), exact tail invariants
across 131 <= m <= 2358 (2228 orders, 92 plateaus), and the 92-for-92 exact
sign-biconditional feedback law.

Scope note: Check 1 certifies the outer positive brackets (c_min-1, c_max+1) and
interior nonpositive probe points (c_min, c_max, midpoint) at every exact jump
pair (m_j - 1, m_j) for 1 <= j <= 101. Check 2 certifies next-gap clearance at
k+1 at left/mid/right of each active window and exhaustively checks the start
boundary m = 6. Intermediate non-jump orders are not exhaustively scanned by
this script.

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
    (1681, 73, 3422, 3717, 3811, 3425, 3761, 3772),
    (1705, 74, 3471, 3771, 3865, 3474, 3817, 3824),
    (1730, 75, 3522, 3826, 3922, 3525, 3867, 3885),
    (1754, 76, 3571, 3880, 3976, 3574, 3922, 3938),
    (1778, 77, 3620, 3933, 4030, 3623, 3977, 3991),
    (1802, 78, 3669, 3987, 4084, 3672, 4032, 4043),
    (1826, 79, 3718, 4041, 4138, 3721, 4087, 4096),
    (1850, 80, 3767, 4094, 4192, 3770, 4145, 4146),
    (1875, 81, 3818, 4149, 4249, 3821, 4193, 4210),
    (1899, 82, 3867, 4203, 4303, 3870, 4247, 4263),
    (1923, 83, 3916, 4257, 4357, 3919, 4303, 4315),
    (1947, 84, 3965, 4310, 4411, 3968, 4358, 4367),
    (1971, 85, 4014, 4364, 4464, 4017, 4415, 4418),
    (1996, 86, 4065, 4419, 4522, 4068, 4463, 4482),
    (2020, 87, 4114, 4473, 4576, 4117, 4518, 4535),
    (2044, 88, 4163, 4526, 4630, 4166, 4573, 4587),
    (2068, 89, 4212, 4580, 4683, 4215, 4629, 4639),
    (2092, 90, 4261, 4634, 4737, 4264, 4685, 4690),
    (2117, 91, 4312, 4689, 4795, 4315, 4734, 4754),
    (2141, 92, 4361, 4742, 4849, 4364, 4789, 4806),
    (2165, 93, 4410, 4796, 4902, 4413, 4844, 4859),
    (2189, 94, 4459, 4850, 4956, 4462, 4900, 4911),
    (2213, 95, 4508, 4904, 5010, 4511, 4956, 4962),
    (2238, 96, 4559, 4958, 5067, 4562, 5005, 5026),
    (2262, 97, 4608, 5012, 5121, 4611, 5060, 5078),
    (2286, 98, 4657, 5066, 5175, 4660, 5115, 5131),
    (2310, 99, 4706, 5120, 5229, 4709, 5171, 5183),
    (2334, 100, 4755, 5173, 5283, 4758, 5227, 5234),
    (2359, 101, 4806, 5228, 5340, 4809, 5276, 5297),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all():
    passed = 0
    total = 0

    # Check 1: Outer brackets + interior endpoints/midpoint for all 81 transitions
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
        print("[PASS] Thm1_101_transition_windows_exact (pairs=101, bad=0)")
    else:
        print(f"[FAIL] Thm1_101_transition_windows_exact (bad={win_bad})")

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
        print("[PASS] Thm1_next_gap_clear_and_start_boundary (jump_pairs=101, boundary_m=6, bad=0)")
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
        print("[PASS] Thm1_102_plateau_offset_formula (plateaus=102, bad=0)")
    else:
        print(f"[FAIL] Thm1_102_plateau_offset_formula (bad={form_bad})")

    # Check 4: Decuple period-121 lock-in, break to period-145, tail 9 <= o <= 80 (1744 orders, 72 plateaus)
    total += 1
    jump_orders = [r[0] for r in TRANSITIONS]
    durs = [jump_orders[i + 1] - jump_orders[i] for i in range(len(jump_orders) - 1)]
    tail_durs = durs[8:100]  # D_9 .. D_100 (92 plateaus, 131 <= m <= 2358)
    tail_orders = jump_orders[100] - jump_orders[8]  # 2359 - 131 = 2228
    tail_density = Fraction(len(tail_durs), tail_orders)
    tail_mean_dur = Fraction(tail_orders, len(tail_durs))
    tail_slope = 2 + tail_density
    want_durs = [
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
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25, 24, 24, 24, 24,
        25,
    ]
    stair_ok = (
        jump_orders[11] - jump_orders[8] == 73
        and jump_orders[15] - jump_orders[11] == 97
        and jump_orders[19] - jump_orders[15] == 97
        and jump_orders[23] - jump_orders[19] == 97
        and all(jump_orders[23 + 5 * (b + 1)] - jump_orders[23 + 5 * b] == 121 for b in range(10))
        and jump_orders[79] - jump_orders[73] == 145
        and jump_orders[84] - jump_orders[79] == 121
        and jump_orders[89] - jump_orders[84] == 121
        and jump_orders[94] - jump_orders[89] == 121
        and jump_orders[99] - jump_orders[94] == 121
    )
    ok4 = (
        durs == want_durs
        and tail_orders == 2228
        and len(tail_durs) == 92
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 72
        and tail_durs.count(25) == 20
        and tail_density == Fraction(23, 557)
        and tail_mean_dur == Fraction(557, 23)
        and tail_slope == Fraction(1137, 557)
        and tail_slope - Fraction(247, 121) == Fraction(-2, 67397)
    )
    if ok4:
        passed += 1
        print(
            f"[PASS] Thm2_return121x4_centennial_and_tail_slope "
            f"(73->97^3->121^10->145->121^4, orders={tail_orders}, "
            f"72x24+20x25, density={tail_density}, mean={tail_mean_dur}, slope={tail_slope})"
        )
    else:
        print(
            f"[FAIL] Thm2_return121x4_centennial_and_tail_slope "
            f"orders={tail_orders} n={len(tail_durs)} c24={tail_durs.count(24)} c25={tail_durs.count(25)} "
            f"density={tail_density} mean={tail_mean_dur} slope={tail_slope} stair={stair_ok}"
        )

    # Check 5: Monotone ceiling 11..101, Block 10 (19,17,14,12,8), Block 11 (19,17,15,12,10,2), +16 whiplash at m=2117, 72/72 biconditional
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
        95, 95, 97, 97, 98, 98, 98, 99,
        101,
        101, 101, 102, 101, 104,
        104, 105, 104, 104, 107,
        108, 107, 107, 107, 110,
        110, 110, 110, 111, 113,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2, 12, 10, 9, 7, 3, 13, 11, 10,
        7, 3, 14, 13, 11, 8, 4, 14, 13, 11, 9, 5, 15,
        14, 12, 9, 5, 17,
        15, 13, 10, 6, 18, 16,
        13, 11, 7, 19, 17, 14,
        12, 8, 19, 17, 15, 12, 10, 2,
        18,
        17, 13, 10, 4, 20,
        18, 15, 11, 6, 21,
        18, 16, 12, 7, 22,
        19, 17, 13, 8, 22,
    ]
    pre_nondec_84 = all(pre_lens[i] <= pre_lens[i + 1] for i in range(83))
    pre_drops = [(i + 2, pre_lens[i], pre_lens[i + 1]) for i in range(len(pre_lens) - 1) if pre_lens[i + 1] < pre_lens[i]]
    pre_drops_ok = (pre_drops == [(85, 102, 101), (89, 105, 104), (93, 108, 107)])
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 100)
    )
    b10_ok = (res_lens[69:74] == [19, 17, 14, 12, 8] and dres[69:73] == [-2, -3, -2, -4])
    b11_ok = (res_lens[74:80] == [19, 17, 15, 12, 10, 2] and dres[74:79] == [-2, -2, -3, -2, -8])
    b12_ok = (res_lens[80:85] == [18, 17, 13, 10, 4] and dres[80:84] == [-1, -4, -3, -6])
    b13_ok = (res_lens[85:90] == [20, 18, 15, 11, 6] and dres[85:89] == [-2, -3, -4, -5])
    b14_ok = (res_lens[90:95] == [21, 18, 16, 12, 7] and dres[90:94] == [-3, -2, -4, -5])
    b15_ok = (res_lens[95:100] == [22, 19, 17, 13, 8] and dres[95:99] == [-3, -2, -4, -5])
    twin_shift_ok = all(res_lens[95 + i] == res_lens[90 + i] + 1 for i in range(5))
    flat_110_ok = (pre_lens[95:99] == [110, 110, 110, 110] and pre_lens[92:95] == [107, 107, 107])
    trough_indices = [15, 19, 23, 28, 33, 38, 43, 48, 53, 58, 63, 68, 73, 79, 84, 89, 94, 99]
    troughs_ok = [res_lens[i] for i in trough_indices] == [1, 2, 4, 3, 2, 3, 3, 4, 5, 5, 6, 7, 8, 2, 4, 6, 7, 8]
    whiplash_ok = [dres[i] for i in trough_indices] == [6, 6, 7, 8, 10, 10, 11, 10, 10, 12, 12, 12, 11, 16, 16, 15, 15, 14]
    record_ok = (res_lens[95] == 22 and res_lens[100] == 22 and dres[94] == 15 and dres[99] == 14 and pre_lens[100] == 113 and res_lens[99] == 8)
    if (
        pre_lens == want_pre
        and res_lens == want_res
        and pre_nondec_84
        and pre_drops_ok
        and bicond_ok
        and b10_ok
        and b11_ok
        and b12_ok
        and b13_ok
        and b14_ok
        and b15_ok
        and twin_shift_ok
        and flat_110_ok
        and troughs_ok
        and whiplash_ok
        and record_ok
    ):
        passed += 1
        print("[PASS] Thm3_twin_shift_drops_and_Lres22 (pre_drops=[(85,102,101),(89,105,104),(93,108,107)], twin_shift=+1, Lres(96)=Lres(101)=22, 92/92 exact)")
    else:
        print(
            f"[FAIL] Thm3_block10_block11_break_and_whiplash16 "
            f"pre_ok={pre_lens==want_pre} res_ok={res_lens==want_res} "
            f"nondec84={pre_nondec_84} drops={pre_drops} bicond={bicond_ok} b10={b10_ok} b11={b11_ok} b12={b12_ok} b13={b13_ok} "
            f"troughs={troughs_ok} whip={whiplash_ok} rec={record_ok}"
        )

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all())
