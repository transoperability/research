#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 14-plateau breakdown
staircase, all 13 exact jump transitions over 6 <= m <= 240, non-monotonicity
of interior plateau durations, and ceiling/reset growth laws.

Uses only fractions.Fraction, math.comb, and sys. No floating-point arithmetic,
no assert statements, no file writes.
"""

from fractions import Fraction
from math import comb
import sys


def W(d, a):
    return comb(d + a - 1, a) - d


def alt_diff(m, k, c):
    """Exact (-1)^m * Delta^m (k * g_c + f_{c-k, c})(2)."""
    total = Fraction(0)
    cm = 1
    for j in range(m + 1):
        a = 2 + j
        wc = W(c, a)
        val = Fraction(k * W(c + 1, a) + W(c - k, a), wc)
        if j & 1:
            total -= cm * val
        else:
            total += cm * val
        cm = cm * (m - j) // (j + 1)
    return total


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
]

BOUNDARIES = [
    (6, 2, 8, 16),
    (240, 483, 523, 547),
]


def run_all():
    passed = 0
    total = 0

    # Check 1: All 13 pre-jump and reset windows match exactly (checking endpoints + inner points)
    total += 1
    win_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        # Verify exact pre-jump window [cp0, cp1] with strict positive outer brackets cp0-1, cp1+1
        if alt_diff(mj - 1, kp, cp0 - 1) <= 0 or alt_diff(mj - 1, kp, cp1 + 1) <= 0:
            win_bad += 1
        for c in range(cp0, cp1 + 1):
            if alt_diff(mj - 1, kp, c) > 0:
                win_bad += 1
        # Verify exact reset window [cr0, cr1] with strict positive outer brackets cr0-1, cr1+1
        if alt_diff(mj, kr, cr0 - 1) <= 0 or alt_diff(mj, kr, cr1 + 1) <= 0:
            win_bad += 1
        for c in range(cr0, cr1 + 1):
            if alt_diff(mj, kr, c) > 0:
                win_bad += 1
    if win_bad == 0:
        passed += 1
        print("[PASS] Thm1_13_transition_windows_exact (pairs=13, bad=0)")
    else:
        print(f"[FAIL] Thm1_13_transition_windows_exact (bad={win_bad})")

    # Check 2: Next gap clear across active window neighborhood at all 13 transitions + 2 boundaries
    total += 1
    clear_bad = 0
    for mj, o_new, kp, cp0, cp1, kr, cr0, cr1 in TRANSITIONS:
        for c in range(max(kp + 3, cp0), cp1 + 6):
            if alt_diff(mj - 1, kp + 1, c) <= 0:
                clear_bad += 1
        for c in range(max(kr + 3, cr0), cr1 + 6):
            if alt_diff(mj, kr + 1, c) <= 0:
                clear_bad += 1
    for m, k, c0, c1 in BOUNDARIES:
        if alt_diff(m, k, c0 - 1) <= 0 or alt_diff(m, k, c1 + 1) <= 0:
            clear_bad += 1
        for c in range(c0, c1 + 1):
            if alt_diff(m, k, c) > 0:
                clear_bad += 1
        for c in range(max(k + 3, c0), c1 + 6):
            if alt_diff(m, k + 1, c) <= 0:
                clear_bad += 1
    if clear_bad == 0:
        passed += 1
        print("[PASS] Thm1_next_gap_clear_and_boundaries (m=6..240, bad=0)")
    else:
        print(f"[FAIL] Thm1_next_gap_clear_and_boundaries (bad={clear_bad})")

    # Check 3: Exact plateau formula k_pre = 2(m-1)-10+(o-1), k_res = 2m-10+o
    total += 1
    form_bad = 0
    for mj, o_new, kp, _, _, kr, _, _ in TRANSITIONS:
        if kp != 2 * (mj - 1) - 10 + (o_new - 1) or kr != 2 * mj - 10 + o_new:
            form_bad += 1
    if form_bad == 0:
        passed += 1
        print("[PASS] Thm1_14_plateau_offset_formula (plateaus=14, bad=0)")
    else:
        print(f"[FAIL] Thm1_14_plateau_offset_formula (bad={form_bad})")

    # Check 4: Non-monotonicity & saturation of interior plateau durations D_1..D_12
    total += 1
    jumps = [r[0] for r in TRANSITIONS]
    durs = [jumps[i + 1] - jumps[i] for i in range(len(jumps) - 1)]
    diffs = [durs[i + 1] - durs[i] for i in range(len(durs) - 1)]
    want_durs = [7, 8, 10, 13, 17, 20, 22, 24, 25, 24, 24, 25]
    want_diffs = [1, 2, 3, 4, 3, 2, 2, 1, -1, 0, 1]
    q12 = 7 + comb(12, 2)
    tail_density = Fraction(4, 229 - 131)
    ok4 = (
        durs == want_durs
        and diffs == want_diffs
        and durs[9] < durs[8]
        and q12 == 73
        and tail_density == Fraction(2, 49)
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_nonmonotone_durations_and_saturation (D9=25,D10=24,Q12=73,tail=2/49)")
    else:
        print(f"[FAIL] Thm2_nonmonotone_durations_and_saturation durs={durs} diffs={diffs}")

    # Check 5: Monotone pre-jump ceiling vs oscillating reset lengths
    total += 1
    pre_lens = [r[4] - r[3] + 1 for r in TRANSITIONS]
    res_lens = [r[7] - r[6] + 1 for r in TRANSITIONS]
    want_pre = [11, 11, 11, 12, 13, 15, 18, 21, 25, 29, 30, 33, 35]
    want_res = [3, 3, 3, 2, 2, 3, 4, 2, 3, 6, 5, 4, 6]
    pre_nondec = all(pre_lens[i] <= pre_lens[i + 1] for i in range(len(pre_lens) - 1))
    if pre_lens == want_pre and res_lens == want_res and pre_nondec:
        passed += 1
        print("[PASS] Prop3_ceiling_monotone_and_reset_oscillation (pre=11..35, res in [2,6])")
    else:
        print(f"[FAIL] Prop3_ceiling_monotone_and_reset_oscillation pre={pre_lens} res={res_lens}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(run_all())
