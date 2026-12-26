"""Exact rational verifier for the step-up frontier k_max(m) and extended half-slope law.

Pure standard library (fractions.Fraction, math). Read-only, prints results only.
Zero assertions, zero float calls, zero file writes.
"""

from fractions import Fraction
import math


def W(d, a):
    return math.comb(d + a - 1, a) - d


def f_dc(d, c, a):
    return Fraction(W(d, a), W(c, a))


def g_c(c, a):
    return Fraction(W(c + 1, a), W(c, a))


def h_c(c, a):
    return Fraction(a - 1, W(c, a))


def delta_m(seq, a, m):
    total = Fraction(0)
    for j in range(m + 1):
        sign = 1 if (m - j) % 2 == 0 else -1
        total += sign * math.comb(m, j) * seq(a + j)
    return total


def record(results, name, ok, detail=""):
    results.append((name, ok, detail))


def main():
    results = []

    # 1. Exact top negative windows at k_max(m) and zero negatives at k_max(m)+1 for 6 <= m <= 15
    expected_frontier = {
        6: (2, 8, 16),
        7: (4, 10, 18),
        8: (6, 12, 21),
        9: (8, 14, 24),
        10: (11, 21, 23),
        11: (13, 22, 26),
        12: (15, 24, 30),
        13: (17, 26, 32),
        14: (19, 27, 35),
        15: (21, 29, 38),
    }

    ok_top = True
    ok_next_clear = True
    mismatches = []
    for m, (kmax, lo, hi) in expected_frontier.items():
        negs = [
            c for c in range(kmax + 2, kmax + 35)
            if ((-1) ** m) * delta_m(lambda x: kmax * g_c(c, x) + f_dc(c - kmax, c, x), 2, m) <= 0
        ]
        if negs != list(range(lo, hi + 1)):
            ok_top = False
            mismatches.append((m, kmax, negs))
        k_next = kmax + 1
        negs_next = [
            c for c in range(k_next + 2, k_next + 45)
            if ((-1) ** m) * delta_m(lambda x: k_next * g_c(c, x) + f_dc(c - k_next, c, x), 2, m) <= 0
        ]
        if negs_next:
            ok_next_clear = False
            mismatches.append((m, k_next, negs_next))

    record(results, "Thm1_top_windows_m6..15", ok_top, f"mismatches={len(mismatches)}")
    record(results, "Thm1_next_gap_clear_m6..15", ok_next_clear)

    # 2. Exact step-up intercept formula: k_max(m) = 2m-10 (6<=m<=9), 2m-9 (10<=m<=15)
    ok_step = (
        all(expected_frontier[m][0] == 2 * m - 10 for m in range(6, 10))
        and all(expected_frontier[m][0] == 2 * m - 9 for m in range(10, 16))
    )
    record(results, "Thm1_step_up_law_m6..15", ok_step)

    # 3. Minimal refutation witness of k_max(m) = 2(m-5) at (m, k) = (10, 11)
    v20 = ((-1) ** 10) * delta_m(lambda x: 11 * g_c(20, x) + f_dc(9, 20, x), 2, 10)
    v21 = ((-1) ** 10) * delta_m(lambda x: 11 * g_c(21, x) + f_dc(10, 21, x), 2, 10)
    v22 = ((-1) ** 10) * delta_m(lambda x: 11 * g_c(22, x) + f_dc(11, 22, x), 2, 10)
    v23 = ((-1) ** 10) * delta_m(lambda x: 11 * g_c(23, x) + f_dc(12, 23, x), 2, 10)
    v24 = ((-1) ** 10) * delta_m(lambda x: 11 * g_c(24, x) + f_dc(13, 24, x), 2, 10)

    exp_v21 = Fraction(-37667763416273905998770104044204293601401, 1653660112342908933895733696662783699042799775)
    exp_v22 = Fraction(-60560870707592606264232957045775154463817, 2139358710341140721772221339402575077329760788)
    exp_v23 = Fraction(-225244774680930422847178321731364, 15115807575178399490811356930897633643)

    ok_wit = (v20 > 0 and v21 == exp_v21 and v22 == exp_v22 and v23 == exp_v23 and v24 > 0)
    record(results, "Thm1_minimal_witness_m10_k11", ok_wit)

    # 4. Exact threshold alpha_{10,max}(11) at c=22 over 13 <= c <= 45
    a10_vals = []
    for c in range(13, 46):
        dg = delta_m(lambda x: g_c(c, x), 2, 10)
        df = delta_m(lambda x: f_dc(c - 11, c, x), 2, 10)
        if df < 0:
            a10_vals.append((dg / (-df), c))
    min_a10, c_a10 = min(a10_vals)
    exp_a10 = Fraction(
        20067055781097014397478966778538973846516271,
        222736122325417714378988322146439292408984942,
    )
    ok_a10 = (
        c_a10 == 22
        and min_a10 == exp_a10
        and Fraction(900, 10000) < min_a10 < Fraction(901, 10000)
        and min_a10 < Fraction(1, 11)
    )
    record(results, "Thm2_alpha10_max_k11_exact", ok_a10, f"c={c_a10}")

    # 5. Tightness of alpha_{10,max}(11) across 13 <= c <= 45
    ok_tight = all(
        delta_m(lambda x: g_c(c, x) + exp_a10 * f_dc(c - 11, c, x), 2, 10) >= 0
        for c in range(13, 46)
    ) and delta_m(lambda x: g_c(22, x) + exp_a10 * f_dc(11, 22, x), 2, 10) == Fraction(0)
    record(results, "Thm2_alpha10_tightness_c13..45", ok_tight)

    # 6. Extended half-slope law for m*(c): floor(c/2)+5 for ALL 20 <= c <= 70
    mstar_early = {
        4: 14, 5: 11, 6: 10, 7: 10, 8: 10, 9: 10,
        10: 11, 11: 11, 12: 11, 13: 12, 14: 12,
        15: 13, 16: 13, 17: 14, 18: 14, 19: 15,
    }
    ok_early = True
    for c, exp_m in mstar_early.items():
        ff = None
        for m in range(0, 20):
            if ((-1) ** m) * delta_m(lambda x: h_c(c, x), 2, m) <= 0:
                ff = m
                break
        if ff != exp_m:
            ok_early = False
    record(results, "Thm3_mstar_c4..19_exact", ok_early)

    ok_ext = True
    devs = []
    for c in range(20, 71):
        exp_m = c // 2 + 5
        # Verify strictly positive at m = exp_m - 1 and non-positive at m = exp_m
        prev_pos = ((-1) ** (exp_m - 1)) * delta_m(lambda x: h_c(c, x), 2, exp_m - 1) > 0
        curr_nonpos = ((-1) ** exp_m) * delta_m(lambda x: h_c(c, x), 2, exp_m) <= 0
        if not (prev_pos and curr_nonpos):
            ok_ext = False
            devs.append(c)
    record(results, "Thm3_mstar_floor_law_c20..70", ok_ext, f"devs={len(devs)}")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        suffix = f" ({detail})" if detail else ""
        print(f"[{status}] {name}{suffix}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")


if __name__ == "__main__":
    main()
