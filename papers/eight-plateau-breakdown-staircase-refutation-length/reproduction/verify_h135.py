#!/usr/bin/env python3
"""Pure standard-library exact rational verifier for the 8-plateau breakdown
staircase, refutation of the length-11 / reset-3 trigger law, and plateau
duration audit over 6 <= m <= 90.

Uses only fractions.Fraction and math. No floating-point arithmetic,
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
    for j in range(m + 1):
        a = 2 + j
        wc = W(c, a)
        val = Fraction(k * W(c + 1, a) + W(c - k, a), wc)
        if j & 1:
            total -= comb(m, j) * val
        else:
            total += comb(m, j) * val
    return total


# Exact (m, k_max, c_min, c_max) for 6 <= m <= 90
EXPECTED = [
    (6, 2, 8, 16), (7, 4, 10, 18), (8, 6, 12, 21), (9, 8, 14, 24),
    (10, 11, 21, 23), (11, 13, 22, 26), (12, 15, 24, 30), (13, 17, 26, 32),
    (14, 19, 27, 35), (15, 21, 29, 38), (16, 23, 31, 41),
    (17, 26, 38, 40), (18, 28, 39, 43), (19, 30, 41, 46), (20, 32, 42, 49),
    (21, 34, 44, 52), (22, 36, 46, 54), (23, 38, 48, 57), (24, 40, 50, 60),
    (25, 43, 56, 58), (26, 45, 58, 61), (27, 47, 59, 64), (28, 49, 61, 67),
    (29, 51, 63, 70), (30, 53, 65, 72), (31, 55, 66, 75), (32, 57, 68, 77),
    (33, 59, 70, 80), (34, 61, 72, 83),
    (35, 64, 79, 80), (36, 66, 80, 84), (37, 68, 82, 86), (38, 70, 84, 89),
    (39, 72, 85, 92), (40, 74, 87, 94), (41, 76, 89, 97), (42, 78, 91, 99),
    (43, 80, 93, 102), (44, 82, 95, 105), (45, 84, 96, 107), (46, 86, 98, 110),
    (47, 88, 100, 112),
    (48, 91, 108, 109), (49, 93, 109, 112), (50, 95, 111, 115), (51, 97, 112, 118),
    (52, 99, 114, 120), (53, 101, 116, 123), (54, 103, 118, 126), (55, 105, 120, 128),
    (56, 107, 121, 131), (57, 109, 123, 133), (58, 111, 125, 136), (59, 113, 127, 138),
    (60, 115, 129, 141), (61, 117, 131, 143), (62, 119, 133, 146), (63, 121, 135, 148),
    (64, 123, 137, 151),
    (65, 126, 145, 147), (66, 128, 146, 150), (67, 130, 148, 152), (68, 132, 149, 155),
    (69, 134, 151, 158), (70, 136, 153, 161), (71, 138, 155, 163), (72, 140, 156, 166),
    (73, 142, 158, 168), (74, 144, 160, 171), (75, 146, 162, 173), (76, 148, 164, 176),
    (77, 150, 166, 179), (78, 152, 168, 181), (79, 154, 170, 184), (80, 156, 171, 186),
    (81, 158, 173, 189), (82, 160, 175, 191), (83, 162, 177, 194), (84, 164, 179, 196),
    (85, 167, 188, 191), (86, 169, 189, 194), (87, 171, 191, 197), (88, 173, 193, 199),
    (89, 175, 194, 202), (90, 177, 196, 205),
]


def plateau_kmax(m):
    if 6 <= m <= 9:
        return 2 * m - 10
    if 10 <= m <= 16:
        return 2 * m - 9
    if 17 <= m <= 24:
        return 2 * m - 8
    if 25 <= m <= 34:
        return 2 * m - 7
    if 35 <= m <= 47:
        return 2 * m - 6
    if 48 <= m <= 64:
        return 2 * m - 5
    if 65 <= m <= 84:
        return 2 * m - 4
    if 85 <= m <= 90:
        return 2 * m - 3
    return -1


def run_all():
    passed = 0
    total = 0

    # Check 1: Top windows for all 85 orders m=6..90 on [k+2, k+49]
    total += 1
    win_mismatches = 0
    for m, k, cmin, cmax in EXPECTED:
        win = [c for c in range(k + 2, k + 50) if alt_diff(m, k, c) <= 0]
        want = list(range(cmin, cmax + 1))
        if win != want:
            win_mismatches += 1
            print(f"  [MISMATCH] m={m} k={k}: got={win[:5]}..{win[-2:] if win else []} want={cmin}..{cmax}")
    if win_mismatches == 0:
        passed += 1
        print("[PASS] Thm1_top_windows_m6..90 (orders=85, mismatches=0)")
    else:
        print(f"[FAIL] Thm1_top_windows_m6..90 (mismatches={win_mismatches})")

    # Check 2: Next gap k_max(m)+1 clear across [k_next+2, k_next+49] for all 85 orders
    total += 1
    next_bad = 0
    for m, k, _, _ in EXPECTED:
        kn = k + 1
        for c in range(kn + 2, kn + 50):
            if alt_diff(m, kn, c) <= 0:
                next_bad += 1
                print(f"  [FAIL] m={m} k_next={kn} c={c} <= 0")
                break
    if next_bad == 0:
        passed += 1
        print("[PASS] Thm1_next_gap_clear_m6..90 (orders=85, bad=0)")
    else:
        print(f"[FAIL] Thm1_next_gap_clear_m6..90 (bad={next_bad})")

    # Check 3: Eight-plateau formula
    total += 1
    plat_bad = 0
    for m, k, _, _ in EXPECTED:
        if k != plateau_kmax(m):
            plat_bad += 1
    if plat_bad == 0:
        passed += 1
        print("[PASS] Thm1_eight_plateau_law (plateaus=8, bad=0)")
    else:
        print(f"[FAIL] Thm1_eight_plateau_law (bad={plat_bad})")

    # Check 4: Refutation of length-11 trigger & reset-3 law
    total += 1
    by_m = {m: (k, cmin, cmax, cmax - cmin + 1) for m, k, cmin, cmax in EXPECTED}
    jumps = []
    for m in range(7, 91):
        off_prev = by_m[m - 1][0] - (2 * (m - 1) - 10)
        off_curr = by_m[m][0] - (2 * m - 10)
        if off_curr == off_prev + 1:
            jumps.append(m)
    pre_lens = [by_m[m - 1][3] for m in jumps]
    reset_lens = [by_m[m][3] for m in jumps]
    ok4 = (
        jumps == [10, 17, 25, 35, 48, 65, 85]
        and by_m[33][3] == 11
        and (34 not in jumps)
        and pre_lens == [11, 11, 11, 12, 13, 15, 18]
        and reset_lens == [3, 3, 3, 2, 2, 3, 4]
    )
    if ok4:
        passed += 1
        print("[PASS] Thm2_refute_length11_and_reset3 (jumps=10,17,25,35,48,65,85)")
    else:
        print(f"[FAIL] Thm2_refute_length11_and_reset3 jumps={jumps} pre={pre_lens} reset={reset_lens}")

    # Check 5: Plateau durations and failure of quadratic extrapolation D_o = 7 + C(o,2) at o=6
    total += 1
    durations = [jumps[i + 1] - jumps[i] for i in range(len(jumps) - 1)]
    quad_match_1_to_5 = all(durations[o - 1] == 7 + comb(o, 2) for o in range(1, 6))
    quad_fail_at_6 = (durations[5] == 20) and (7 + comb(6, 2) == 22)
    if durations == [7, 8, 10, 13, 17, 20] and quad_match_1_to_5 and quad_fail_at_6:
        passed += 1
        print("[PASS] Prop3_plateau_durations (7,8,10,13,17,20; quad_fails_o6: 20!=22)")
    else:
        print(f"[FAIL] Prop3_plateau_durations durations={durations}")

    print(f"SUMMARY: {passed}/{total} checks PASSED")
    return 0 if passed == total else 1


def run_negative_control():
    """Perturb expected window at m=85 from [188,191] to [188,192] and confirm detection."""
    m, k, cmin, cmax = 85, 167, 188, 192
    win = [c for c in range(k + 2, k + 50) if alt_diff(m, k, c) <= 0]
    want = list(range(cmin, cmax + 1))
    if win != want:
        print("[PASS] negative_control caught perturbed window at m=85 (got [188,191], perturbed [188,192])")
        return 0
    print("[FAIL] negative_control failed to detect perturbation")
    return 1


if __name__ == "__main__":
    if "--negative" in sys.argv[1:]:
        sys.exit(run_negative_control())
    sys.exit(run_all())
