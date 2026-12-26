#!/usr/bin/env python3
"""Pure standard-library exact rational verifier checking the m=6 boundary
window [8,16] and the 40 tabulated pre-jump and reset windows (81 orders total,
m_1=10..m_40=883: outer positivity, endpoints/midpoint nonpositive, and
A(m,k+1,c)>0 at sampled c), plus tabulated arithmetic for the 40 transition
offset formulas, triple period-121 lock-in (73 -> 97^3 -> 121^3), L_res(40)=13
(largest width through o=40), tail slope 1535/752 across 131 <= m <= 882
(752 orders), and the 31-for-31 sign-biconditional feedback law. Orders between
jumps, full window interiors, and maximality of k*(m) are not certified by this
script.

CLI options:
  (no args)    Run all 5 checks (Checks 1-5).
  --tail-only  Run exact tabulated arithmetic checks only (Checks 3-5).
  --negative   Run Checks 3-5 with a mutated o=40 reset window (1983 -> 1982)
               to verify Check 5 rejects an altered width (exits 1).

Unknown arguments print usage to stderr and exit with status 2.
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
    (762, 35, 1546, 1672, 1735, 1549, 1700, 1711),
    (786, 36, 1595, 1725, 1789, 1598, 1755, 1764),
    (810, 37, 1644, 1779, 1843, 1647, 1809, 1817),
    (834, 38, 1693, 1832, 1897, 1696, 1864, 1870),
    (858, 39, 1742, 1886, 1951, 1745, 1920, 1922),
    (883, 40, 1793, 1941, 2009, 1796, 1971, 1983),
]

BOUNDARY_START = (6, 2, 8, 16)


def run_all(transitions=None, tail_only=False):
    if transitions is None:
        transitions = TRANSITIONS
    passed = 0
    total = 0

    if not tail_only:
        # Check 1: Outer brackets + interior endpoints/midpoint for all 40 transitions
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
            print("[PASS] Thm1_40_transition_windows_exact (pairs=40, bad=0)")
        else:
            print(f"[FAIL] Thm1_40_transition_windows_exact (bad={win_bad})")

        # Check 2: Next-gap clearance at left/mid/right of active windows + m=6 start boundary
        total += 1
        clear_bad = 0
        for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in transitions:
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
            print("[PASS] Thm1_next_gap_clear_and_start_boundary (m=6 & 40 jump pairs, sampled c, bad=0)")
        else:
            print(f"[FAIL] Thm1_next_gap_clear_and_start_boundary (bad={clear_bad})")

    # Check 3: Exact plateau formula k_pre = 2(m-1)-10+(o-1), k_res = 2m-10+o
    total += 1
    form_bad = 0
    for mj, o_new, kp, _, _, kr, _, _ in transitions:
        if kp != 2 * (mj - 1) - 10 + (o_new - 1) or kr != 2 * mj - 10 + o_new:
            form_bad += 1
    if form_bad == 0:
        passed += 1
        print("[PASS] Thm1_40_plateau_offset_formula (transitions=40, bad=0)")
    else:
        print(f"[FAIL] Thm1_40_plateau_offset_formula (bad={form_bad})")

    # Check 4: Triple period-121 lock-in (73 -> 97^3 -> 121^3) and exact tail slope 1535/752
    total += 1
    jumps = [r[0] for r in transitions]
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
        25,                              # start of next block (o=39)
    ]
    tail_durs = durs[8:]  # o = 9..39 (31 plateaus, 752 orders)
    stair_ok = (
        jumps[11] - jumps[8] == 73
        and jumps[15] - jumps[11] == 97
        and jumps[19] - jumps[15] == 97
        and jumps[23] - jumps[19] == 97
        and jumps[28] - jumps[23] == 121
        and jumps[33] - jumps[28] == 121
        and jumps[38] - jumps[33] == 121
        and durs[38] == 25
    )
    tail_density = Fraction(31, 883 - 131)
    tail_mean_dur = Fraction(883 - 131, 31)
    tail_slope = Fraction(2, 1) + tail_density
    slope_121 = Fraction(2, 1) + Fraction(5, 121)
    ok4 = (
        durs == want_durs
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 23
        and tail_durs.count(25) == 8
        and tail_density == Fraction(31, 752)
        and tail_mean_dur == Fraction(752, 31)
        and tail_slope == Fraction(1535, 752)
        and slope_121 == Fraction(247, 121)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_triple121_staircase_73_97x3_121x3 (752 orders, mean=752/31, slope=1535/752)")
    else:
        print(f"[FAIL] Thm2_triple121_staircase_73_97x3_121x3 durs={durs}")

    # Check 5: Monotone ceiling 11..69, max L_res(40)=13 (+10 tied record), troughs <=4, 31/31 biconditional
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in transitions]
    res_lens = [r[7] - r[6] + 1 for r in transitions]
    want_pre = [
        11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37,
        38, 40, 42, 44, 44, 45, 48, 49, 50, 51, 53, 54, 55, 56,
        57, 59, 60, 60, 62, 62, 64, 65, 65, 66, 66, 69,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2, 12, 10, 9, 7, 3, 13,
    ]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 39)
    )
    trough_ok = (
        [res_lens[15], res_lens[19], res_lens[23], res_lens[28], res_lens[33], res_lens[38]]
        == [1, 2, 4, 3, 2, 3]
        and dres[33] == 10
        and dres[38] == 10
        and max(res_lens) == 13
        and res_lens[39] == 13
    )
    if pre_lens == want_pre and res_lens == want_res and pre_nondec and bicond_ok and trough_ok:
        passed += 1
        print("[PASS] Thm3_max_Lres13_troughs_and_31_biconditional (pre=11..69, Lres40=13, +10, 31/31 exact)")
    else:
        print(f"[FAIL] Thm3_max_Lres13_troughs_and_31_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


def main(argv):
    if len(argv) == 0:
        return run_all()
    if argv == ["--tail-only"]:
        return run_all(tail_only=True)
    if argv == ["--negative"]:
        mutated = list(TRANSITIONS)
        last = mutated[39]
        mutated[39] = (last[0], last[1], last[2], last[3], last[4], last[5], last[6], last[7] - 1)
        return run_all(transitions=mutated, tail_only=True)
    sys.stderr.write("Usage: python3 verify_h145.py [--tail-only | --negative]\n")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
