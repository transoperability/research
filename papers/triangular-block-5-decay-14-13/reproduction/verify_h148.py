#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 49-plateau breakdown
staircase, 48 probed jump transitions up to m_48 = 1076 (crossing L_pre=75 and
c=2400), the exact triangular decay 14 -> 13 -> 11 -> 8 (differences -1, -2, -3)
in Block 5 ahead of the m_49 = 1100 threshold test, exact tail slope 643/315
across 131 <= m <= 1075 (945 orders, 39 plateaus), and the 39-for-39 exact
sign-biconditional feedback law.

Scope note: Check 1 probes window endpoints, midpoint, and outer neighbours at
the 48 jump pairs (pre-jump and reset). Check 2 probes next-gap clearance k+1
at three indices per jump pair plus the full interior [8, 16] and outer
neighbours of the m=6 start boundary (6, 2). Window interiors beyond these
probes, k >= k*+2, and non-jump orders are not checked here.

Modes:
  (no args)   Full probe suite (Checks 1-5)
  --sample    Fast exact sample: o=46..48 Check 1+2 probes + (6,2) full
              interior [8, 16] and outer neighbours (59 probes) + Checks 3-5
  --negative  Built-in negative control: two perturbations (o=48 cmax_res
              2413 -> 2414 and m_48 1076 -> 1077), reporting mutations=2/2
              and exiting with status 1

Uses only fractions.Fraction, math.comb, and sys with exact integer binary-
splitting rational summation. No floating-point arithmetic, no assert
statements, no file writes.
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
    where g_c(a) = W(c+1, a)/W(c, a) and f_{d, c}(a) = W(d, a)/W(c, a) with
    W(d, a) = C(d+a-1, a) - d (d >= 1, a >= 2), via pure-integer iterative
    binomials and recursive binary splitting.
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
]

BOUNDARY_START = (6, 2, 8, 16)


def _check_arithmetic(rows):
    """Run Checks 3, 4, and 5 purely on the transition table."""
    passed = 0
    total = 0

    # Check 3: Exact plateau formula k_pre = 2(m-1)-10+(o-1), k_res = 2m-10+o
    total += 1
    form_bad = 0
    for mj, o_new, kp, _, _, kr, _, _ in rows:
        if kp != 2 * (mj - 1) - 10 + (o_new - 1) or kr != 2 * mj - 10 + o_new:
            form_bad += 1
    if form_bad == 0:
        passed += 1
        print("[PASS] Thm1_49_plateau_offset_formula (plateaus=49, bad=0)")
    else:
        print(f"[FAIL] Thm1_49_plateau_offset_formula (bad={form_bad})")

    # Check 4: Quadruple-121 staircase 73 -> 97^3 -> 121^4 + block-5 opening (25,24,24,24) and exact tail slope 643/315
    total += 1
    jumps = [r[0] for r in rows]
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
        25, 24, 24, 24,                  # opening of block 5 (o=44..47)
    ]
    tail_durs = durs[8:]  # o = 9..47 (39 plateaus, 945 orders)
    stair_ok = (
        jumps[11] - jumps[8] == 73
        and jumps[15] - jumps[11] == 97
        and jumps[19] - jumps[15] == 97
        and jumps[23] - jumps[19] == 97
        and jumps[28] - jumps[23] == 121
        and jumps[33] - jumps[28] == 121
        and jumps[38] - jumps[33] == 121
        and jumps[43] - jumps[38] == 121
        and durs[43:47] == [25, 24, 24, 24]
    )
    tail_density = Fraction(39, 1076 - 131)
    tail_mean_dur = Fraction(1076 - 131, 39)
    tail_slope = Fraction(2, 1) + tail_density
    ok4 = (
        durs == want_durs
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 30
        and tail_durs.count(25) == 9
        and tail_density == Fraction(13, 315)
        and tail_mean_dur == Fraction(315, 13)
        and tail_slope == Fraction(643, 315)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_block5_opening_and_slope_643_over_315 (945 orders, mean=315/13, slope=643/315)")
    else:
        print(f"[FAIL] Thm2_block5_opening_and_slope_643_over_315 durs={durs}")

    # Check 5: Monotone ceiling 11..75, triangular decay 14->13->11->8 (-1,-2,-3), 39/39 sign biconditional
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in rows]
    res_lens = [r[7] - r[6] + 1 for r in rows]
    want_pre = [
        11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37,
        38, 40, 42, 44, 44, 45, 48, 49, 50, 51, 53, 54, 55, 56,
        57, 59, 60, 60, 62, 62, 64, 65, 65, 66, 66, 69, 70, 70,
        71, 71, 73, 74, 74, 75,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2, 12, 10, 9, 7, 3, 13, 11, 10,
        7, 3, 14, 13, 11, 8,
    ]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 47)
    )
    tri_decay_ok = (res_lens[44:48] == [14, 13, 11, 8] and dres[44:47] == [-1, -2, -3])
    if pre_lens == want_pre and res_lens == want_res and pre_nondec and bicond_ok and tri_decay_ok:
        passed += 1
        print("[PASS] Thm3_triangular_decay_14_to_8_and_39_biconditional (pre=11..75, Lres48=8, 39/39 exact)")
    else:
        print(f"[FAIL] Thm3_triangular_decay_14_to_8_and_39_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    return passed, total


def _probe_rows(rows):
    """Run Check 1 (endpoints, mid, outer neighbours) and Check 2 (k+1 probes)
    on the given transition rows plus BOUNDARY_START full interior [8, 16].
    """
    win_bad = 0
    clear_bad = 0
    probes = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in rows:
        for c in (cp0 - 1, cp1 + 1):
            probes += 1
            if alt_diff_sign(mj - 1, kp, c) != 1:
                win_bad += 1
        for c in sorted({cp0, cp1, (cp0 + cp1) // 2}):
            probes += 1
            if alt_diff_sign(mj - 1, kp, c) > 0:
                win_bad += 1
        for c in (cr0 - 1, cr1 + 1):
            probes += 1
            if alt_diff_sign(mj, kr, c) != 1:
                win_bad += 1
        for c in sorted({cr0, cr1, (cr0 + cr1) // 2}):
            probes += 1
            if alt_diff_sign(mj, kr, c) > 0:
                win_bad += 1
        for c in sorted({max(kp + 3, cp0), (cp0 + cp1) // 2, cp1}):
            probes += 1
            if alt_diff_sign(mj - 1, kp + 1, c) != 1:
                clear_bad += 1
        for c in sorted({max(kr + 3, cr0), (cr0 + cr1) // 2, cr1}):
            probes += 1
            if alt_diff_sign(mj, kr + 1, c) != 1:
                clear_bad += 1

    m, k, c0, c1 = BOUNDARY_START
    for c in (c0 - 1, c1 + 1):
        probes += 1
        if alt_diff_sign(m, k, c) != 1:
            clear_bad += 1
    for c in range(c0, c1 + 1):
        probes += 1
        if alt_diff_sign(m, k, c) > 0:
            clear_bad += 1

    return probes, win_bad, clear_bad


def run_negative():
    """Built-in negative control: perturb (1) TRANSITIONS[47] (o=48) cmax_res
    2413 -> 2414 (+1) and (2) TRANSITIONS[47] m_48 1076 -> 1077 (+1), confirming
    both are caught and exiting with status 1.
    """
    caught = 0
    total = 2

    # Mutation 1: o=48 cmax_res 2413 -> 2414
    rows1 = list(TRANSITIONS)
    mj, o_new, kp, cp0, cp1, kr, cr0, cr1 = rows1[47]
    rows1[47] = (mj, o_new, kp, cp0, cp1, kr, cr0, cr1 + 1)
    s_new_end = alt_diff_sign(mj, kr, cr1 + 1)
    bad_sign1 = 1 if s_new_end > 0 else 0
    data_ok1 = (rows1[47][7] - rows1[47][6] + 1) == 8
    print(f"[FAIL] negative_control[1] o=48 cmax_res perturbed {cr1}->{cr1 + 1}: sign_at_end={s_new_end} bad_sign={bad_sign1} data_check_ok={data_ok1}")
    if bad_sign1 > 0 and not data_ok1:
        caught += 1

    # Mutation 2: o=48 m_48 1076 -> 1077
    rows2 = list(TRANSITIONS)
    rows2[47] = (mj + 1, o_new, kp, cp0, cp1, kr, cr0, cr1)
    formula_ok2 = (kr == 2 * (mj + 1) - 10 + o_new)
    dur_ok2 = ((mj + 1) - rows2[46][0] == 24)
    print(f"[FAIL] negative_control[2] o=48 m_48 perturbed {mj}->{mj + 1}: formula_ok={formula_ok2} dur_ok={dur_ok2}")
    if (not formula_ok2) and (not dur_ok2):
        caught += 1

    if caught == total:
        print(f"NEGATIVE_CONTROL: PASS (mutations={caught}/{total} caught; returning exit 1)")
        return 1
    print(f"NEGATIVE_CONTROL: ERROR (mutations={caught}/{total} caught)")
    return 2


def run_all(sample_only=False):
    target_rows = TRANSITIONS[45:48] if sample_only else TRANSITIONS
    probes, win_bad, clear_bad = _probe_rows(target_rows)

    passed = 0
    total = 0

    total += 1
    if win_bad == 0:
        passed += 1
        label = "o=46..48" if sample_only else "pairs=48"
        print(f"[PASS] Thm1_48_transition_windows_exact ({label}, bad=0)")
    else:
        print(f"[FAIL] Thm1_48_transition_windows_exact (bad={win_bad})")

    total += 1
    if clear_bad == 0:
        passed += 1
        label = "o=46..48 + (6,2)" if sample_only else "48 jump pairs + (6,2)"
        print(f"[PASS] Thm1_next_gap_clear_and_start_boundary ({label}, bad=0)")
    else:
        print(f"[FAIL] Thm1_next_gap_clear_and_start_boundary (bad={clear_bad})")

    arith_passed, arith_total = _check_arithmetic(TRANSITIONS)
    passed += arith_passed
    total += arith_total

    if sample_only:
        print(f"SAMPLE probes={probes} bad={win_bad + clear_bad}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    if "--negative" in sys.argv[1:]:
        sys.exit(run_negative())
    sys.exit(run_all(sample_only=("--sample" in sys.argv[1:])))
