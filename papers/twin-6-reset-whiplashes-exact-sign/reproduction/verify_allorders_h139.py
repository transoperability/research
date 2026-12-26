#!/usr/bin/env python3
"""Pure standard-library all-orders certified-integer verifier for the
23-plateau breakdown staircase over all 442 consecutive orders 6 <= m <= 447.

For every integer order 6 <= m <= 447:
  1. Evaluates sign(Phi_m(k, c)) using rigorous certified-integer interval
     arithmetic at precision 2^1200 (with exact binary-splitting Fraction
     fallback if an interval ever straddles zero).
  2. At k = 2m - 10 + o(m), scans every integer c in
     [max(k + 2, c_lo_ref(m) - 20), c_hi_ref(m) + 20] (where c_lo_ref, c_hi_ref
     linearly interpolate the plateau window endpoints) and confirms a single
     contiguous non-positive window [cmin(m), cmax(m)] strictly bracketed inside
     the scanned range (with Phi > 0 at cmin-1 and cmax+1).
  3. At k + 1, k + 2, k + 3, scans every integer c in the same range
     [max(k_i + 2, c_lo_ref(m) - 20), c_hi_ref(m) + 20] and confirms
     Phi_m(k_i, c) > 0 everywhere.
  4. Confirms that all 45 printed windows (m = 6 and m_o - 1, m_o for all 22
     transitions) match Table 1 exactly.

Imports only fractions.Fraction, math.comb, and sys.
Zero floating-point arithmetic, zero assert statements, zero file writes.
"""

from fractions import Fraction
from math import comb
import sys


SHIFT = 1200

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
]

JUMPS = [r[0] for r in TRANSITIONS]

# Plateau endpoints: o -> (m_start, cmin_start, cmax_start, m_end, cmin_end, cmax_end)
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
    # Initialize binomials C(d + a - 1, a) for a = 2 (j = 0)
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
    margin = 20
    orders_checked = 0
    evals = 0
    fallbacks = [0]
    win_bad = 0
    next_bad = 0
    table_bad = 0

    for m in range(6, 448):
        orders_checked += 1
        o = plateau_offset(m)
        k = 2 * m - 10 + o
        c_lo_ref, c_hi_ref = ref_bounds(m, o)
        c_lo = max(k + 2, c_lo_ref - margin)
        c_hi = c_hi_ref + margin

        nonpos = []
        for c in range(c_lo, c_hi + 1):
            evals += 1
            s = certified_sign(m, k, c, fallbacks)
            if s <= 0:
                nonpos.append(c)

        if not nonpos:
            win_bad += 1
        else:
            cmin, cmax = nonpos[0], nonpos[-1]
            # Verify single contiguous interval and strictly inside scan bounds
            if len(nonpos) != cmax - cmin + 1:
                win_bad += 1
            if (cmin == c_lo and c_lo > k + 2) or cmax == c_hi:
                win_bad += 1
            if m in EXPECTED_WINDOWS:
                ek, ec0, ec1 = EXPECTED_WINDOWS[m]
                if (k, cmin, cmax) != (ek, ec0, ec1):
                    table_bad += 1

        for dk in (1, 2, 3):
            ki = k + dk
            ci_lo = max(ki + 2, c_lo_ref - margin)
            ci_hi = c_hi_ref + margin
            for c in range(ci_lo, ci_hi + 1):
                evals += 1
                if certified_sign(m, ki, c, fallbacks) <= 0:
                    next_bad += 1

    passed = 0
    total = 3

    if win_bad == 0:
        passed += 1
        print(f"[PASS] All_442_orders_contiguous_windows (orders={orders_checked}, margin={margin}, bad=0)")
    else:
        print(f"[FAIL] All_442_orders_contiguous_windows (bad={win_bad})")

    if next_bad == 0:
        passed += 1
        print(f"[PASS] All_442_orders_k1_k2_k3_positive (orders={orders_checked}, dk=1..3, bad=0)")
    else:
        print(f"[FAIL] All_442_orders_k1_k2_k3_positive (bad={next_bad})")

    if table_bad == 0:
        passed += 1
        print(f"[PASS] Exact_match_45_table_windows (windows={len(EXPECTED_WINDOWS)}, bad=0)")
    else:
        print(f"[FAIL] Exact_match_45_table_windows (bad={table_bad})")

    print(f"STATS: orders={orders_checked}, evals={evals}, fallbacks={fallbacks[0]}, shift_bits={SHIFT}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all())
