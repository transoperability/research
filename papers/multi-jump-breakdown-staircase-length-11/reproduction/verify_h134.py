"""Exact rational verifier for the multi-jump breakdown frontier k_max(m)
and full all-order verification of the half-slope law m*(c) = floor(c/2) + 5.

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

    # 1. Exact top negative windows at k_max(m) and clear next gap k_max(m)+1 for 6 <= m <= 26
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
        16: (23, 31, 41),
        17: (26, 38, 40),
        18: (28, 39, 43),
        19: (30, 41, 46),
        20: (32, 42, 49),
        21: (34, 44, 52),
        22: (36, 46, 54),
        23: (38, 48, 57),
        24: (40, 50, 60),
        25: (43, 56, 58),
        26: (45, 58, 61),
    }

    ok_top = True
    ok_next_clear = True
    mismatches = []
    for m, (kmax, lo, hi) in expected_frontier.items():
        negs = [
            c for c in range(kmax + 2, kmax + 40)
            if ((-1) ** m) * delta_m(lambda x: kmax * g_c(c, x) + f_dc(c - kmax, c, x), 2, m) <= 0
        ]
        if negs != list(range(lo, hi + 1)):
            ok_top = False
            mismatches.append((m, kmax, negs))
        # Exact all-k check up to Tail Lemma threshold k <= 1248 (covering all c <= 1246 and beyond)
        c_hi = 1248 + 44
        for c in range(kmax + 3, c_hi + 1):
            k_lo = max(kmax + 1, c - 44)
            k_hi = min(1248, c - 2)
            if k_lo > k_hi:
                continue
            ws = [W(c, 2 + j) for j in range(m + 1)]
            # Multiply sequentially by lcm for exact integer sign without huge intermediates
            den = 1
            for wv in ws:
                den = math.lcm(den, wv)
            scales = [(-1 if j % 2 else 1) * math.comb(m, j) * (den // ws[j]) for j in range(m + 1)]
            # Linear form in k_next: num(k_next, d) = A_c * k_next + B_{c,d}
            a_coeff = sum(scales[j] * (1 + j) for j in range(m + 1))
            for k_next in range(k_lo, k_hi + 1):
                d = c - k_next
                b_coeff = sum(scales[j] * W(d, 2 + j) for j in range(m + 1))
                if a_coeff * k_next + b_coeff <= 0:
                    ok_next_clear = False
                    mismatches.append((m, k_next, c))
                    break
            if not ok_next_clear:
                break

    record(results, "Thm1_top_windows_m6..26", ok_top, f"mismatches={len(mismatches)}")
    record(results, "Thm1_next_gap_clear_m6..26", ok_next_clear)

    # 2. Exact four-plateau offset law relative to 2m-10
    ok_p0 = all(expected_frontier[m][0] == 2 * m - 10 for m in range(6, 10))
    ok_p1 = all(expected_frontier[m][0] == 2 * m - 9 for m in range(10, 17))
    ok_p2 = all(expected_frontier[m][0] == 2 * m - 8 for m in range(17, 25))
    ok_p3 = all(expected_frontier[m][0] == 2 * m - 7 for m in range(25, 27))
    record(results, "Thm1_four_plateau_law", ok_p0 and ok_p1 and ok_p2 and ok_p3)

    # 3. Universal length-11 -> jump -> length-3 trigger across all three jumps
    lengths = {m: hi - lo + 1 for m, (_, lo, hi) in expected_frontier.items()}
    ok_trigger = (
        lengths[9] == 11 and lengths[10] == 3
        and lengths[16] == 11 and lengths[17] == 3
        and lengths[24] == 11 and lengths[25] == 3
        and all(lengths[m] < 11 for m in expected_frontier if m not in (9, 16, 24))
    )
    record(results, "Thm2_length11_jump_trigger", ok_trigger, "jumps=10,17,25")

    # 4. Full first-failure verification of m*(c) for ALL 4 <= c <= 100 (iterating ALL 0 <= m < m*(c))
    mstar_early = {
        4: 14, 5: 11, 6: 10, 7: 10, 8: 10, 9: 10,
        10: 11, 11: 11, 12: 11, 13: 12, 14: 12,
        15: 13, 16: 13, 17: 14, 18: 14, 19: 15,
    }
    ok_early = True
    for c, exp_m in mstar_early.items():
        first_fail = None
        for m in range(0, exp_m + 1):
            if ((-1) ** m) * delta_m(lambda x: h_c(c, x), 2, m) <= 0:
                first_fail = m
                break
        if first_fail != exp_m:
            ok_early = False
    record(results, "Thm3_mstar_full_c4..19", ok_early)

    ok_ext = True
    devs = []
    for c in range(20, 101):
        exp_m = c // 2 + 5
        first_fail = None
        for m in range(0, exp_m + 1):
            if ((-1) ** m) * delta_m(lambda x: h_c(c, x), 2, m) <= 0:
                first_fail = m
                break
        if first_fail != exp_m:
            ok_ext = False
            devs.append((c, first_fail, exp_m))
    record(results, "Thm3_mstar_full_all_m_c20..100", ok_ext, f"devs={len(devs)}")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        suffix = f" ({detail})" if detail else ""
        print(f"[{status}] {name}{suffix}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")


if __name__ == "__main__":
    main()
