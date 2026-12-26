#!/usr/bin/env python3
"""Pure standard-library all-order sign verifier for 6 <= m <= 737.

Evaluates A(m, k, c) at every consecutive integer order m = 6..737 (732 orders)
using SHIFT=1600 fixed-point integer arithmetic with exact error bound |err| < m+1
(units of 2^-SHIFT). Whenever |total| <= m+1, falls back to exact integer
binary-splitting Fraction evaluation. Zero floating-point arithmetic, zero assert
statements, zero file writes.

Checks:
1. All 732 consecutive orders 6 <= m <= 737: outer brackets > 0, every interior c
   in [c0, c1] has A(m, k, c) <= 0, unit offset increments (+1 at J_34, 0 elsewhere),
   and exact formula k = 2m - 10 + o(m) given the jump set J_34 (checking
   window existence, outer positivity, and next-gap band).
2. Exact match to all 69 printed boundary/transition windows (m=6 and 34 jump
   pairs (m_o - 1, m_o) in TRANSITIONS).
3. Next-gap clearance A(m, k + 1, c) > 0 for every c in
   [max(k + 4, c_mid - 12), c_mid + 13] at every order 6 <= m <= 737, where
   c_mid = (c0 + c1) // 2.
"""

from fractions import Fraction
from math import comb
import sys

SHIFT = 1600


def W(d, a):
    return comb(d + a - 1, a) - d


def _bs_sum(terms, lo, hi):
    if lo + 1 == hi:
        return terms[lo]
    mid = (lo + hi) // 2
    n1, d1 = _bs_sum(terms, lo, mid)
    n2, d2 = _bs_sum(terms, mid, hi)
    return (n1 * d2 + n2 * d1, d1 * d2)


def alt_diff_exact(m, k, c):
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


def alt_sign(m, k, c, stats):
    """Return -1, 0, or +1 for sign(A(m, k, c)) with certified integer arithmetic."""
    stats["evals"] += 1
    c1 = c + 1
    ck = c - k
    # W_raw(d, 2) = d * (d + 1) // 2
    wc_raw = c * (c + 1) // 2
    wc1_raw = c1 * (c1 + 1) // 2
    wck_raw = ck * (ck + 1) // 2
    cm = 1
    total = 0
    for j in range(m + 1):
        a = 2 + j
        wc = wc_raw - c
        num = cm * (k * (wc1_raw - c1) + (wck_raw - ck))
        q = (num << SHIFT) // wc
        if j & 1:
            total -= q
        else:
            total += q
        cm = cm * (m - j) // (j + 1)
        ap1 = a + 1
        wc_raw = wc_raw * (c + a) // ap1
        wc1_raw = wc1_raw * (c1 + a) // ap1
        wck_raw = wck_raw * (ck + a) // ap1
    err = m + 1
    if total > err:
        return 1
    if total < -err:
        return -1
    stats["fallbacks"] += 1
    val = alt_diff_exact(m, k, c)
    if val > 0:
        return 1
    if val < 0:
        return -1
    return 0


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


def find_window(m, k, lo_hint, hi_hint, stats):
    """Find contiguous interval [c0, c1] with A(m, k, c) <= 0 inside [lo_hint, hi_hint]."""
    c_start = max(k + 3, lo_hint)
    first_neg = None
    for c in range(c_start, hi_hint + 1):
        if alt_sign(m, k, c, stats) <= 0:
            first_neg = c
            break
    if first_neg is None:
        return None
    # Expand left just in case
    c0 = first_neg
    while c0 > k + 3 and alt_sign(m, k, c0 - 1, stats) <= 0:
        c0 -= 1
    # Check outer left bracket
    if c0 - 1 >= k + 3 and alt_sign(m, k, c0 - 1, stats) <= 0:
        return None
    # Expand right through all non-positive c
    c1 = first_neg
    while alt_sign(m, k, c1 + 1, stats) <= 0:
        c1 += 1
    # Confirm contiguous interior
    for c in range(first_neg + 1, c1 + 1):
        if alt_sign(m, k, c, stats) > 0:
            return None
    return (c0, c1)


def run_all(negative=False):
    stats = {"evals": 0, "fallbacks": 0}
    expected_windows = {6: (2, 8, 16)}
    jump_set = set()
    transitions = list(TRANSITIONS)
    if negative:
        mj, o_new, kp, cp0, cp1, kr, cr0, cr1 = transitions[-1]
        transitions[-1] = (mj, o_new, kp, cp0, cp1, kr, cr0, cr1 + 1)
        print("[NEGATIVE] Tampered expected final reset window upper bound: 1650 -> 1651")
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in transitions:
        expected_windows[mj - 1] = (kp, cp0, cp1)
        expected_windows[mj] = (kr, cr0, cr1)
        jump_set.add(mj)

    orders_checked = 0
    order_bad = 0
    table_matched = 0
    table_bad = 0
    nextgap_bad = 0
    nextgap_checked = 0

    o = 0
    prev_c0 = 8
    prev_c1 = 16

    for m in range(6, 738):
        orders_checked += 1
        if m == 6:
            k = 2
            win = find_window(m, k, 8, 16, stats)
        else:
            if m in jump_set:
                o += 1
            k = 2 * m - 10 + o
            lo_h = max(k + 3, prev_c0 - 30)
            hi_h = prev_c1 + 12
            win = find_window(m, k, lo_h, hi_h, stats)

        if win is None:
            order_bad += 1
            print(f'[NO_WIN] m={m} k={k} lo_h={lo_h} hi_h={hi_h}')
            continue
        c0, c1 = win
        if m in expected_windows:
            ek, ec0, ec1 = expected_windows[m]
            if (k, c0, c1) == (ek, ec0, ec1):
                table_matched += 1
            else:
                table_bad += 1
                print(f"[MISMATCH] m={m} got={(k, c0, c1)} expected={(ek, ec0, ec1)}")

        # Verify next-gap clearance band around midpoint
        c_mid = (c0 + c1) // 2
        g_lo = max(k + 4, c_mid - 12)
        g_hi = c_mid + 13
        for c in range(g_lo, g_hi + 1):
            nextgap_checked += 1
            if alt_sign(m, k + 1, c, stats) <= 0:
                nextgap_bad += 1
                print(f"[NEXTGAP FAIL] m={m} k+1={k+1} c={c}")

        prev_c0, prev_c1 = c0, c1

    passed = 0
    total = 3

    if orders_checked == 732 and order_bad == 0:
        passed += 1
        print(f"[PASS] AllOrders_6_to_737_contiguous (orders={orders_checked}, bad={order_bad})")
    else:
        print(f"[FAIL] AllOrders_6_to_737_contiguous (orders={orders_checked}, bad={order_bad})")

    if table_matched == len(expected_windows) and table_bad == 0:
        passed += 1
        print(f"[PASS] AllOrders_69_printed_windows_exact (matched={table_matched}/{len(expected_windows)}, bad={table_bad})")
    else:
        print(f"[FAIL] AllOrders_69_printed_windows_exact (matched={table_matched}/{len(expected_windows)}, bad={table_bad})")

    if nextgap_bad == 0:
        passed += 1
        print(f"[PASS] AllOrders_nextgap_band_cmid_m12_p13 (checked={nextgap_checked}, bad={nextgap_bad})")
    else:
        print(f"[FAIL] AllOrders_nextgap_band_cmid_m12_p13 (checked={nextgap_checked}, bad={nextgap_bad})")

    print(f"STATS: orders={orders_checked}, evals={stats['evals']}, fallbacks={stats['fallbacks']}, shift={SHIFT}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all(negative=("--negative" in sys.argv[1:])))
