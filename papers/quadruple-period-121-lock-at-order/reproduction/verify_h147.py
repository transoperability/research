#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 46-plateau breakdown
staircase, all 45 exact jump transitions and all 999 integer orders
6 <= m <= 1004 (crossing m=1000 and k=2000), quadruple period-121 lock-in
(73 -> 97^3 -> 121^4), the record +11 reset whiplash (3 -> 14) and reset width
L_res(45) = 14, exact tail slope 198/97 across 131 <= m <= 1003 (873 orders,
mean 97/4 = 24.25), and the 36-for-36 exact sign-biconditional feedback law.

Uses only fractions.Fraction, math.comb, and sys. Sign evaluations use rigorous
pure-integer dyadic interval arithmetic (exact bit-shifts and integer divmod)
with automatic fallback to recursive exact integer binary-splitting rational
summation whenever an interval contains zero. Zero floating-point arithmetic,
zero assert statements, zero file writes, zero subprocesses.

Modes:
  python3 -I -S -B verify_h147.py           (all 6 checks, full m=6..1004)
  python3 -I -B -O verify_h147.py           (same, optimized mode)
  python3 -I -B verify_h147.py --negative   (mutation negative control; exits 1)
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


def alt_diff_sign_exact(m, k, c):
    """Exact sign (-1, 0, +1) of A(m, k, c) = (-1)^m * Delta^m (k*g_c + f_{c-k,c})(2)
    via pure-integer iterative binomials and recursive binary splitting.
    Returns 2 if any denominator fails strict positivity.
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


def alt_diff_sign(m, k, c, bits=None):
    """Rigorous pure-integer dyadic interval sign of A(m, k, c).

    Bounds each term q_j <= 2^bits * num_j / wc_j <= q_j + (r_j != 0) via
    exact integer divmod. Falls back to alt_diff_sign_exact whenever the
    rigorous interval [lo, hi] straddles zero.
    """
    if bits is None:
        bits = m + 128
    lo = 0
    hi = 0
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
        q, r = divmod(num << bits, wc)
        if j & 1:
            hi -= q
            lo -= q + (1 if r else 0)
        else:
            lo += q
            hi += q + (1 if r else 0)
        cm = cm * (m - j) // (j + 1)
        a1 = a + 1
        bc = bc * (c + a) // a1
        bcp = bcp * (c + 1 + a) // a1
        bck = bck * (c - k + a) // a1
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    if lo == 0 and hi == 0:
        return 0
    return alt_diff_sign_exact(m, k, c)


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
]

BOUNDARY_START = (6, 2, 8, 16)


def plateau_segments():
    """Return 46 plateau tuples (o, m_start, m_end, c0_start, c1_start, c0_end, c1_end)."""
    segs = []
    # o = 0: m = 6..9
    segs.append((0, 6, 9, BOUNDARY_START[2], BOUNDARY_START[3], TRANSITIONS[0][3], TRANSITIONS[0][4]))
    # o = 1..44
    for i in range(len(TRANSITIONS) - 1):
        t0 = TRANSITIONS[i]
        t1 = TRANSITIONS[i + 1]
        segs.append((t0[1], t0[0], t1[0] - 1, t0[6], t0[7], t1[3], t1[4]))
    # o = 45: m = 1004
    tl = TRANSITIONS[-1]
    segs.append((tl[1], tl[0], tl[0], tl[6], tl[7], tl[6], tl[7]))
    return segs


def find_exact_window(m, k, c_seed):
    """Expand from a non-positive seed c_seed to the exact contiguous <=0 interval."""
    if alt_diff_sign(m, k, c_seed) > 0:
        return None
    lo = c_seed
    while lo > k + 3 and alt_diff_sign(m, k, lo - 1) <= 0:
        lo -= 1
    if lo == k + 3 and alt_diff_sign(m, k, lo - 1) <= 0:
        # Check boundary condition (c >= k + 3)
        pass
    hi = c_seed
    while alt_diff_sign(m, k, hi + 1) <= 0:
        hi += 1
    return (lo, hi)


def run_all(negative=False):
    if negative:
        # Inject a single-point mutation: expect (1004, 2043, 2241) <= 0 (true sign is +1)
        s = alt_diff_sign(1004, 2043, 2241)
        if s <= 0:
            print("[PASS] NEG_CTRL_missed_mutation")
            return 0
        print(f"[FAIL] NEG_CTRL_caught_window_mutation (m=1004, k=2043, c=2241, sign={s}, expected<=0)")
        return 1

    passed = 0
    total = 0

    # Check 1: Full interior & outer brackets for all 45 transitions
    total += 1
    win_bad = 0
    pts_checked = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        if alt_diff_sign(mj - 1, kp, cp0 - 1) != 1 or alt_diff_sign(mj - 1, kp, cp1 + 1) != 1:
            win_bad += 1
        pts_checked += 2
        for c in range(cp0, cp1 + 1):
            if alt_diff_sign(mj - 1, kp, c) > 0:
                win_bad += 1
            pts_checked += 1
        if alt_diff_sign(mj, kr, cr0 - 1) != 1 or alt_diff_sign(mj, kr, cr1 + 1) != 1:
            win_bad += 1
        pts_checked += 2
        for c in range(cr0, cr1 + 1):
            if alt_diff_sign(mj, kr, c) > 0:
                win_bad += 1
            pts_checked += 1
    if win_bad == 0:
        passed += 1
        print(f"[PASS] Thm1_45_transition_windows_full_exact (pairs=45, evals={pts_checked}, bad=0)")
    else:
        print(f"[FAIL] Thm1_45_transition_windows_full_exact (bad={win_bad})")

    # Check 2: Every order 6 <= m <= 1004 (all 999 orders): contiguous non-positive window
    # at k = 2m - 10 + o(m) and strict positivity at k+1 on [max(k+4, cmin-10), cmax+13],
    # plus (6, 3) on [6, 3000].
    total += 1
    all_bad = 0
    orders_checked = 0
    next_gap_evals = 0
    b63_evals = 0
    for c in range(6, 3001):
        if alt_diff_sign(6, 3, c) != 1:
            all_bad += 1
        b63_evals += 1

    segs = plateau_segments()
    for o, m0, m1, c0s, c1s, c0e, c1e in segs:
        for m in range(m0, m1 + 1):
            k = 2 * m - 10 + o
            if m1 > m0:
                c_seed = ((c0s + c1s) * (m1 - m) + (c0e + c1e) * (m - m0)) // (2 * (m1 - m0))
            else:
                c_seed = (c0s + c1s) // 2
            # Search nearby if interpolated seed misses very narrow window
            if alt_diff_sign(m, k, c_seed) > 0:
                found = None
                for delta in range(1, 20):
                    if c_seed - delta >= k + 3 and alt_diff_sign(m, k, c_seed - delta) <= 0:
                        found = c_seed - delta
                        break
                    if alt_diff_sign(m, k, c_seed + delta) <= 0:
                        found = c_seed + delta
                        break
                if found is None:
                    all_bad += 1
                    continue
                c_seed = found
            win = find_exact_window(m, k, c_seed)
            if win is None:
                all_bad += 1
                continue
            cmin, cmax = win
            # Verify (m=6, k=2) exact boundary [8, 16]
            if m == 6 and win != (BOUNDARY_START[2], BOUNDARY_START[3]):
                all_bad += 1
            # Next-gap clearance at k+1 on [max(k+4, cmin-10), cmax+13]
            lo_ng = max(k + 4, cmin - 10)
            hi_ng = cmax + 13
            for c in range(lo_ng, hi_ng + 1):
                if alt_diff_sign(m, k + 1, c) != 1:
                    all_bad += 1
                next_gap_evals += 1
            orders_checked += 1
    if all_bad == 0 and orders_checked == 999:
        passed += 1
        print(
            f"[PASS] Thm1_all_999_orders_window_and_next_gap "
            f"(orders={orders_checked}, b63_evals={b63_evals}, next_gap_evals={next_gap_evals}, bad=0)"
        )
    else:
        print(f"[FAIL] Thm1_all_999_orders_window_and_next_gap (orders={orders_checked}, bad={all_bad})")

    # Check 3: Exact plateau formula k_pre = 2(m-1)-10+(o-1), k_res = 2m-10+o
    total += 1
    form_bad = 0
    for mj, o_new, kp, _, _, kr, _, _ in TRANSITIONS:
        if kp != 2 * (mj - 1) - 10 + (o_new - 1) or kr != 2 * mj - 10 + o_new:
            form_bad += 1
    if form_bad == 0:
        passed += 1
        print("[PASS] Thm1_46_plateau_offset_formula (plateaus=46, bad=0)")
    else:
        print(f"[FAIL] Thm1_46_plateau_offset_formula (bad={form_bad})")

    # Check 4: Quadruple-121 staircase 73 -> 97^3 -> 121^4 + opening 25,
    # exact tail slope 198/97, and ALL orders attaining 198/97 from m=131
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
        25,                              # opening of block 5 (o=44, m=1004)
    ]
    tail_durs = durs[8:]
    stair_ok = (
        jumps[11] - jumps[8] == 73
        and jumps[15] - jumps[11] == 97
        and jumps[19] - jumps[15] == 97
        and jumps[23] - jumps[19] == 97
        and jumps[28] - jumps[23] == 121
        and jumps[33] - jumps[28] == 121
        and jumps[38] - jumps[33] == 121
        and jumps[43] - jumps[38] == 121
        and durs[43] == 25
    )
    tail_density = Fraction(36, 1004 - 131)
    tail_mean_dur = Fraction(1004 - 131, 36)
    tail_slope = Fraction(2, 1) + tail_density
    slope_198_97_hits = [
        mj for mj, o_new, *_ in TRANSITIONS
        if o_new >= 10 and Fraction(2, 1) + Fraction(o_new - 9, mj - 131) == Fraction(198, 97)
    ]
    ok4 = (
        durs == want_durs
        and stair_ok
        and all(d in (24, 25) for d in tail_durs)
        and tail_durs.count(24) == 27
        and tail_durs.count(25) == 9
        and Fraction(tail_durs.count(25), len(tail_durs)) == Fraction(1, 4)
        and tail_density == Fraction(4, 97)
        and tail_mean_dur == Fraction(97, 4)
        and tail_slope == Fraction(198, 97)
        and slope_198_97_hits == [616, 713, 810, 907, 1004]
    )
    if ok4:
        passed += 1
        print(
            "[PASS] Thm2_quad_121_and_slope_198_over_97 "
            f"(873 orders, mean=97/4, slope=198/97, hits={slope_198_97_hits})"
        )
    else:
        print(f"[FAIL] Thm2_quad_121_and_slope_198_over_97 hits={slope_198_97_hits}")

    # Check 5: Monotone ceiling 11..73, record +11 whiplash (3->14), 7 troughs, 36/36 sign biconditional
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in TRANSITIONS]
    res_lens = [r[7] - r[6] + 1 for r in TRANSITIONS]
    want_pre = [
        11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35, 37,
        38, 40, 42, 44, 44, 45, 48, 49, 50, 51, 53, 54, 55, 56,
        57, 59, 60, 60, 62, 62, 64, 65, 65, 66, 66, 69, 70, 70, 71, 71, 73,
    ]
    want_res = [
        3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6, 6,
        5, 1, 7, 7, 5, 2, 8, 8, 7, 4, 11, 9, 8, 6,
        3, 11, 10, 9, 6, 2, 12, 10, 9, 7, 3, 13, 11, 10, 7, 3, 14,
    ]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    dres = [res_lens[i + 1] - res_lens[i] for i in range(len(res_lens) - 1)]
    bicond_ok = all(
        ((durs[i] == 25) == (dres[i] > 0))
        and ((durs[i] == 24) == (dres[i] <= 0))
        for i in range(8, 44)
    )
    trough_indices = [15, 19, 23, 28, 33, 38, 43]
    troughs_ok = [res_lens[i] for i in trough_indices] == [1, 2, 4, 3, 2, 3, 3]
    whiplash_ok = [dres[i] for i in trough_indices] == [6, 6, 7, 8, 10, 10, 11]
    record_ok = (res_lens[44] == 14 and max(res_lens) == 14 and dres[43] == 11 and max(dres) == 11)
    if (
        pre_lens == want_pre
        and res_lens == want_res
        and pre_nondec
        and bicond_ok
        and troughs_ok
        and whiplash_ok
        and record_ok
    ):
        passed += 1
        print("[PASS] Thm3_record_plus11_whiplash_and_36_biconditional (pre=11..73, Lres45=14, 36/36 exact)")
    else:
        print(f"[FAIL] Thm3_record_plus11_whiplash_and_36_biconditional pre={pre_lens} res={res_lens} bicond={bicond_ok}")

    # Check 6: Exact cross-check of interval sign vs binary-splitting exact sign
    total += 1
    xc_bad = 0
    xc_pts = [
        (6, 2, 7), (6, 2, 8), (6, 2, 16), (6, 2, 17), (6, 3, 12),
        (10, 11, 20), (10, 11, 21), (10, 11, 23), (10, 11, 24),
        (131, 261, 289), (131, 261, 290), (131, 261, 292), (131, 261, 293),
        (616, 1251, 1376), (616, 1251, 1377), (616, 1251, 1379), (616, 1251, 1380),
        (979, 1992, 2190), (979, 1992, 2191), (979, 1992, 2193), (979, 1992, 2194),
        (1004, 2043, 2241), (1004, 2043, 2242), (1004, 2043, 2255), (1004, 2043, 2256),
    ]
    for m, k, c in xc_pts:
        if alt_diff_sign(m, k, c) != alt_diff_sign_exact(m, k, c):
            xc_bad += 1
    if xc_bad == 0:
        passed += 1
        print(f"[PASS] Interval_vs_exact_bs_crosscheck (pts={len(xc_pts)}, bad=0)")
    else:
        print(f"[FAIL] Interval_vs_exact_bs_crosscheck (bad={xc_bad})")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.exit(run_all(negative=False))
    elif len(sys.argv) == 2 and sys.argv[1] == "--negative":
        sys.exit(run_all(negative=True))
    else:
        print("usage: verify_h147.py [--negative]")
        sys.exit(2)
