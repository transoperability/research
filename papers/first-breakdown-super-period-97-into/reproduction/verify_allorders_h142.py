#!/usr/bin/env python3
"""Pure standard-library all-orders certified-integer verifier for the
32-plateau breakdown staircase over all 660 consecutive orders 6 <= m <= 665.

For every integer order 6 <= m <= 665:
  1. Evaluates sign(A(m, k, c)) using rigorous certified-integer interval
     arithmetic at precision 2^1500 (with exact binary-splitting Fraction
     fallback if an interval ever straddles zero).
  2. At k = 2m - 10 + o(m), scans every integer c in
     [max(k + 3, c_lo_ref(m) - 12), c_hi_ref(m) + 12] (where c_lo_ref, c_hi_ref
     linearly interpolate the plateau endpoint windows; c >= k + 2 at m = 6
     for compatibility with the start boundary [8, 16]) and confirms a single
     contiguous non-positive window [cmin(m), cmax(m)] strictly bracketed by
     positive values.
  3. At k + 1, scans every integer c >= k + 4 with |c - c_mid(m)| <= 45, and at
     k + 2, scans every integer c >= k + 5 with |c - c_mid(m)| <= 10, confirming
     A(m, k_i, c) > 0 everywhere (where c_mid(m) = (cmin(m) + cmax(m)) // 2).
  4. Confirms that all 63 printed boundary/transition windows (m = 6 and
     m_o - 1, m_o for all 31 transitions) match Table 1 and Theorem 1 exactly.

Imports only fractions.Fraction, math.comb, and sys.
Zero floating-point arithmetic, zero assert statements, zero file writes.
"""

from fractions import Fraction
from math import comb
import sys


SHIFT = 1500

BOUNDARY_START = (6, 2, 8, 16)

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
]

JUMPS = [r[0] for r in TRANSITIONS]

PLATEAU_BOUNDS = {}
PLATEAU_BOUNDS[0] = (
    BOUNDARY_START[0],
    BOUNDARY_START[2],
    BOUNDARY_START[3],
    TRANSITIONS[0][0] - 1,
    TRANSITIONS[0][3],
    TRANSITIONS[0][4],
)
for _i in range(len(TRANSITIONS) - 1):
    _r = TRANSITIONS[_i]
    _rn = TRANSITIONS[_i + 1]
    PLATEAU_BOUNDS[_r[1]] = (_r[0], _r[6], _r[7], _rn[0] - 1, _rn[3], _rn[4])
_rl = TRANSITIONS[-1]
PLATEAU_BOUNDS[_rl[1]] = (_rl[0], _rl[6], _rl[7], _rl[0], _rl[6], _rl[7])

EXPECTED_WINDOWS = {BOUNDARY_START[0]: (BOUNDARY_START[1], BOUNDARY_START[2], BOUNDARY_START[3])}
for _mj, _o, _kp, _cp0, _cp1, _kr, _cr0, _cr1 in TRANSITIONS:
    EXPECTED_WINDOWS[_mj - 1] = (_kp, _cp0, _cp1)
    EXPECTED_WINDOWS[_mj] = (_kr, _cr0, _cr1)


def _W(d, a):
    return comb(d + a - 1, a) - d


def _bs_sum(terms, lo, hi):
    if lo + 1 == hi:
        return terms[lo]
    mid = (lo + hi) // 2
    n1, d1 = _bs_sum(terms, lo, mid)
    n2, d2 = _bs_sum(terms, mid, hi)
    return (n1 * d2 + n2 * d1, d1 * d2)


def _exact_sign(m, k, c):
    terms = []
    cm = 1
    for j in range(m + 1):
        a = 2 + j
        wc = _W(c, a)
        num = cm * (k * _W(c + 1, a) + _W(c - k, a))
        if j & 1:
            num = -num
        terms.append((num, wc))
        cm = cm * (m - j) // (j + 1)
    tn, td = _bs_sum(terms, 0, len(terms))
    val = Fraction(tn, td)
    if val > 0:
        return 1
    if val < 0:
        return -1
    return 0


def certified_sign(m, k, c, fallbacks):
    """Return exact sign in {-1, 0, +1} via 2^SHIFT integer interval arithmetic."""
    ck = c - k
    c1 = c + 1
    bc = c * (c + 1) // 2
    bc1 = (c + 1) * (c + 2) // 2
    bck = ck * (ck + 1) // 2
    cm = 1
    lo = 0
    hi = 0
    sh = SHIFT
    for j in range(m + 1):
        a = 2 + j
        wc = bc - c
        num = cm * (k * (bc1 - c1) + (bck - ck))
        q, r = divmod(num << sh, wc)
        if j & 1:
            hi -= q
            lo -= q + (1 if r else 0)
        else:
            lo += q
            hi += q + (1 if r else 0)
        if j < m:
            na = a + 1
            bc = bc * (c + a) // na
            bc1 = bc1 * (c1 + a) // na
            bck = bck * (ck + a) // na
            cm = cm * (m - j) // (j + 1)
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    fallbacks[0] += 1
    return _exact_sign(m, k, c)


def plateau_offset(m):
    o = 0
    for mj in JUMPS:
        if m >= mj:
            o += 1
        else:
            break
    return o


def ref_bounds(m, o):
    ms, cs0, cs1, me, ce0, ce1 = PLATEAU_BOUNDS[o]
    if me == ms:
        return cs0, cs1
    t = m - ms
    span = me - ms
    c_lo = cs0 + (ce0 - cs0) * t // span
    c_hi = cs1 + (ce1 - cs1) * t // span
    return c_lo, c_hi


def run_all():
    margin = 12
    orders_checked = 0
    evals = 0
    fallbacks = [0]
    win_bad = 0
    next_bad = 0
    table_bad = 0

    for m in range(6, 666):
        orders_checked += 1
        o = plateau_offset(m)
        k = 2 * m - 10 + o
        c_lo_ref, c_hi_ref = ref_bounds(m, o)
        c_min_dom = k + 2 if m == 6 else k + 3
        c_lo = max(c_min_dom, c_lo_ref - margin)
        c_hi = c_hi_ref + margin

        nonpos = []
        for c in range(c_lo, c_hi + 1):
            evals += 1
            if certified_sign(m, k, c, fallbacks) <= 0:
                nonpos.append(c)

        if not nonpos:
            win_bad += 1
            c_mid = (c_lo_ref + c_hi_ref) // 2
        else:
            cmin, cmax = nonpos[0], nonpos[-1]
            c_mid = (cmin + cmax) // 2
            if len(nonpos) != cmax - cmin + 1:
                win_bad += 1
            if (cmin == c_lo and c_lo > c_min_dom) or cmax == c_hi:
                win_bad += 1
            if m in EXPECTED_WINDOWS:
                ek, ec0, ec1 = EXPECTED_WINDOWS[m]
                if (k, cmin, cmax) != (ek, ec0, ec1):
                    table_bad += 1

        # k + 1 within 45 of window midpoint (c >= k + 4)
        k1 = k + 1
        for c in range(max(k1 + 3, c_mid - 45), c_mid + 46):
            evals += 1
            if certified_sign(m, k1, c, fallbacks) <= 0:
                next_bad += 1

        # k + 2 within 10 of window midpoint (c >= k + 5)
        k2 = k + 2
        for c in range(max(k2 + 3, c_mid - 10), c_mid + 11):
            evals += 1
            if certified_sign(m, k2, c, fallbacks) <= 0:
                next_bad += 1

    passed = 0
    total = 3

    if win_bad == 0:
        passed += 1
        print(f"[PASS] All_660_orders_contiguous_windows (orders={orders_checked}, margin={margin}, bad=0)")
    else:
        print(f"[FAIL] All_660_orders_contiguous_windows (bad={win_bad})")

    if next_bad == 0:
        passed += 1
        print(f"[PASS] All_660_orders_k1_45_k2_10_positive (orders={orders_checked}, k1_r=45, k2_r=10, bad=0)")
    else:
        print(f"[FAIL] All_660_orders_k1_45_k2_10_positive (bad={next_bad})")

    if table_bad == 0:
        passed += 1
        print(f"[PASS] Exact_match_63_table_windows (windows={len(EXPECTED_WINDOWS)}, bad=0)")
    else:
        print(f"[FAIL] Exact_match_63_table_windows (bad={table_bad})")

    print(f"STATS: orders={orders_checked}, evals={evals}, fallbacks={fallbacks[0]}, shift_bits={SHIFT}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all())
