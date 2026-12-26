#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 122-plateau breakdown
staircase, all 121 exact jump transitions over 6 <= m <= 2842, the double
period-121 return after the second period-145 macro-block (73 -> 97^3 ->
121^10 -> 145 -> 121^5 -> 145 -> 121^2), the record +18 single-jump whiplash
at o = 112 (m = 2625) and +17 rebound at o = 117 (m = 2746), the triple
maximum reset width L_res = 23 (o = 106, 112, 117), the fifth strict decrease
in L_pre (120 -> 119 at o = 114, m = 2673), exact tail invariants across
131 <= m <= 2841 (2711 orders, 112 plateaus), and the 112-for-112 exact
sign-biconditional feedback law.

Scope note: Check 1 certifies the outer positive brackets (c_min-1, c_max+1) and
interior nonpositive probe points (c_min, c_max, midpoint) at every exact jump
pair (m_j - 1, m_j) for 1 <= j <= 121. Check 2 certifies next-gap clearance at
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
    (2383, 102, 4855, 5282, 5394, 4858, 5331, 5350),
    (2407, 103, 4904, 5336, 5448, 4907, 5386, 5403),
    (2431, 104, 4953, 5389, 5502, 4956, 5441, 5455),
    (2455, 105, 5002, 5443, 5556, 5005, 5497, 5506),
    (2480, 106, 5053, 5498, 5613, 5056, 5547, 5569),
    (2504, 107, 5102, 5552, 5667, 5105, 5602, 5622),
    (2528, 108, 5151, 5606, 5721, 5154, 5657, 5674),
    (2552, 109, 5200, 5659, 5775, 5203, 5712, 5727),
    (2576, 110, 5249, 5713, 5829, 5252, 5768, 5778),
    (2600, 111, 5298, 5767, 5882, 5301, 5825, 5829),
    (2625, 112, 5349, 5822, 5940, 5352, 5872, 5894),
    (2649, 113, 5398, 5875, 5994, 5401, 5928, 5946),
    (2673, 114, 5447, 5929, 6047, 5450, 5983, 5998),
    (2697, 115, 5496, 5983, 6101, 5499, 6039, 6050),
    (2721, 116, 5545, 6037, 6155, 5548, 6096, 6101),
    (2746, 117, 5596, 6092, 6212, 5599, 6143, 6165),
    (2770, 118, 5645, 6145, 6266, 5648, 6198, 6218),
    (2794, 119, 5694, 6199, 6320, 5697, 6254, 6270),
    (2818, 120, 5743, 6253, 6374, 5746, 6309, 6322),
    (2842, 121, 5792, 6307, 6428, 5795, 6366, 6373),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all():
    passed = 0
    total = 0

    # Check 1: Outer brackets + interior endpoints/midpoint for all 121 transitions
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
        print("[PASS] Thm1_121_transition_windows_exact (pairs=121, bad=0)")
    else:
        print(f"[FAIL] Thm1_121_transition_windows_exact (bad={win_bad})")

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
        print("[PASS] Thm1_next_gap_clear_and_start_boundary (jump_pairs=121, boundary_m=6, bad=0)")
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
        print("[PASS] Thm1_122_plateau_offset_formula (plateaus=122, bad=0)")
    else:
        print(f"[FAIL] Thm1_122_plateau_offset_formula (bad={form_bad})")

    # Check 4: Double period-121 return (73->97^3->121^10->145->121^5->145->121^2) & tail 9 <= o <= 120
    total += 1
    jump_orders = [r[0] for r in TRANSITIONS]
    durs = [jump_orders[i + 1] - jump_orders[i] for i in range(len(jump_orders) - 1)]
    tail_durs = durs[8:]
    tail_orders = sum(tail_durs)
    tail_density = Fraction(len(tail_durs), tail_orders)
    tail_mean_dur = Fraction(tail_orders, len(tail_durs))
    tail_slope = Fraction(2) + tail_density
    trough_o = [9, 12, 16, 20, 24, 29, 34, 39, 44, 49, 54, 59, 64, 69, 74, 80, 85, 90, 95, 100, 105, 111, 116, 121]
    trough_m = [TRANSITIONS[o - 1][0] for o in trough_o]
    macro_diffs = [trough_m[i + 1] - trough_m[i] for i in range(len(trough_m) - 1)]
    stair_ok = (
        macro_diffs == [73] + [97] * 3 + [121] * 10 + [145] + [121] * 5 + [145] + [121] * 2
        and durs[110:115] == [25, 24, 24, 24, 24]
        and durs[115:120] == [25, 24, 24, 24, 24]
    )
    ok4 = (
        stair_ok
        and len(tail_durs) == 112
        and tail_orders == 2711
        and tail_durs.count(24) == 89
        and tail_durs.count(25) == 23
        and tail_density == Fraction(112, 2711)
        and tail_mean_dur == Fraction(2711, 112)
        and tail_slope == Fraction(5534, 2711)
        and tail_slope - Fraction(247, 121) == Fraction(-3, 328031)
    )
    if ok4:
        passed += 1
        print(
            f"[PASS] Thm2_double121_return_and_tail_slope "
            f"(73->97^3->121^10->145->121^5->145->121^2, orders={tail_orders}, "
            f"89x24+23x25, density={tail_density}, mean={tail_mean_dur}, slope={tail_slope})"
        )
    else:
        print(
            f"[FAIL] Thm2_double121_return_and_tail_slope "
            f"orders={tail_orders} n={len(tail_durs)} c24={tail_durs.count(24)} c25={tail_durs.count(25)} "
            f"density={tail_density} mean={tail_mean_dur} slope={tail_slope} stair={stair_ok} macro={macro_diffs}"
        )

    # Check 5: Record +18 whiplash, triple L_res=23, 5th L_pre drop (120->119 at o=114), 112/112 sign biconditional
    total += 1
    Lpre = [r[4] - r[3] + 1 for r in TRANSITIONS]
    Lres = [r[7] - r[6] + 1 for r in TRANSITIONS]
    drops = [(TRANSITIONS[i][1], Lpre[i - 1], Lpre[i]) for i in range(1, len(TRANSITIONS)) if Lpre[i] < Lpre[i - 1]]
    whip_max = max((Lres[i] - Lres[i - 1], TRANSITIONS[i][1]) for i in range(1, len(TRANSITIONS)))
    bicon_ok = sum(
        1 for i in range(8, len(TRANSITIONS) - 1)
        if ((jump_orders[i + 1] - jump_orders[i]) == 25) == ((Lres[i + 1] - Lres[i]) > 0)
    )
    b18_ok = Lres[111:116] == [23, 19, 16, 12, 6]
    b19_ok = Lres[116:121] == [23, 21, 17, 14, 8]
    triple_23 = [TRANSITIONS[i][1] for i in range(len(TRANSITIONS)) if Lres[i] == 23]
    ok5 = (
        drops == [(85, 102, 101), (89, 105, 104), (93, 108, 107), (111, 117, 116), (114, 120, 119)]
        and b18_ok
        and b19_ok
        and max(Lres) == 23
        and triple_23 == [106, 112, 117]
        and whip_max == (18, 112)
        and (Lres[116] - Lres[115]) == 17
        and bicon_ok == 112
    )
    if ok5:
        passed += 1
        print(
            "[PASS] Thm3_whiplash18_triple23_drop5_and_112_feedback "
            "(whiplash_max=+18@112, +17@117, Lres23=[106,112,117], "
            "pre_drops=[(85,102,101),(89,105,104),(93,108,107),(111,117,116),(114,120,119)], 112/112 exact)"
        )
    else:
        print(
            f"[FAIL] Thm3_whiplash18_triple23_drop5_and_112_feedback "
            f"drops={drops} b18={Lres[111:116]} b19={Lres[116:121]} triple={triple_23} whip={whip_max} bicon={bicon_ok}"
        )

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    raise SystemExit(run_all())
