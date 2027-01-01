"""Exact rational verifier for the multi-jump breakdown frontier k_max(m),
window-extension check at k_max(m), eventual-frontier constants, and full
all-order verification of the half-slope law m*(c) = floor(c/2) + 5 on
20 <= c <= 160.

Pure standard library (fractions.Fraction, math, sys). Read-only, prints
results only. Zero assertions, zero float calls, zero file writes.
"""

from fractions import Fraction
import math
import sys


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


def kappa(d):
    return (
        Fraction(d, 2)
        - Fraction(65, 8)
        - Fraction(81, 32) * d * (d + 1) * (Fraction(2, 3) ** (d + 2))
    )


def certify_V_sign_interval(m, n=11, d=39, scale=10**40):
    """Exact pure-integer outward-rounded interval sign for c^2*V at (m,n,d)."""
    k = 2 * m + n
    c = k + d
    bc = c * (c + 1) // 2
    bd = d * (d + 1) // 2
    cm = 1
    lo = 0
    hi = 0
    for j in range(m + 1):
        wc = bc - c
        wd = bd - d
        num = cm * (k * (j + 1) + wd) * scale
        q = num // wc
        r = num - q * wc
        t_lo = q
        t_hi = q + (1 if r > 0 else 0)
        if j % 2 == 0:
            lo += t_lo
            hi += t_hi
        else:
            lo -= t_hi
            hi -= t_lo
        if j < m:
            cm = (cm * (m - j)) // (j + 1)
            bc = (bc * (c + j + 2)) // (j + 3)
            bd = (bd * (d + j + 2)) // (j + 3)
    return lo, hi


def record(results, name, ok, detail=""):
    results.append((name, ok, detail))


def main():
    args = sys.argv[1:]
    negative = False
    if args == ["--negative"]:
        negative = True
    elif args:
        print(f"USAGE_ERROR: unknown args {args}", file=sys.stderr)
        sys.exit(2)
    results = []

    # 1. Exact top negative windows at k_max(m) and clear next gap k_max(m)+1 for 6 <= m <= 26
    expected_frontier = {
        6: (2, 8, 16),
        7: (4, 10, 18),
        8: (6, 12, 21),
        9: (8, 14, 25 if negative else 24),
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
    ok_ext80 = True
    mismatches = []
    ext80_fails = 0
    for m, (kmax, lo, hi) in expected_frontier.items():
        negs = [
            c for c in range(kmax + 2, kmax + 40)
            if ((-1) ** m) * delta_m(lambda x: kmax * g_c(c, x) + f_dc(c - kmax, c, x), 2, m) <= 0
        ]
        if negs != list(range(lo, hi + 1)):
            ok_top = False
            mismatches.append((m, kmax, negs))
        # Check widened band c in [kmax + 40, kmax + 80] directly at k = kmax
        for c in range(kmax + 40, kmax + 81):
            if ((-1) ** m) * delta_m(lambda x: kmax * g_c(c, x) + f_dc(c - kmax, c, x), 2, m) <= 0:
                ok_ext80 = False
                ext80_fails += 1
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
    record(results, "Thm1_window_ext_kmax_c_le_k80", ok_ext80, f"fails={ext80_fails}")

    # 2. Exact four-plateau offset law relative to 2m-10
    ok_p0 = all(expected_frontier[m][0] == 2 * m - 10 for m in range(6, 10))
    ok_p1 = all(expected_frontier[m][0] == 2 * m - 9 for m in range(10, 17))
    ok_p2 = all(expected_frontier[m][0] == 2 * m - 8 for m in range(17, 25))
    ok_p3 = all(expected_frontier[m][0] == 2 * m - 7 for m in range(25, 27))
    record(results, "Thm1_four_plateau_law", ok_p0 and ok_p1 and ok_p2 and ok_p3)

    # 3. Finite-range length-11 -> jump -> length-3 profile on 6 <= m <= 26
    lengths = {m: hi - lo + 1 for m, (_, lo, hi) in expected_frontier.items()}
    ok_profile = (
        lengths[9] == 11 and lengths[10] == 3
        and lengths[16] == 11 and lengths[17] == 3
        and lengths[24] == 11 and lengths[25] == 3
        and all(lengths[m] < 11 for m in expected_frontier if m not in (9, 16, 24))
    )
    record(results, "Thm2_length11_profile_m6..26", ok_profile, "jumps=10,17,25")

    # 4. Exact rational verification of eventual-frontier constants
    y = Fraction(-1, 2)
    f_val = 6 / (1 - y) ** 4 - 4 / (1 - y) ** 3
    df_val = 24 / (1 - y) ** 5 - 12 / (1 - y) ** 4
    d2f_val = 120 / (1 - y) ** 6 - 48 / (1 - y) ** 5
    s0 = f_val
    s1 = y * df_val
    s2 = y ** 2 * d2f_val + s1
    g1_half = Fraction(4) - (2 * (s2 - s1) + (s2 + 3 * s1 + 2 * s0)) / 2
    ok_eventual = (
        s0 == 0
        and s1 == Fraction(-32, 81)
        and s2 == Fraction(160, 243)
        and g1_half == Fraction(260, 81)
        and all(kappa(d) < 11 for d in range(2, 39))
        and Fraction(11) < kappa(39) < Fraction(12)
        and all(kappa(d) < 16 for d in range(2, 49))
        and Fraction(16) < kappa(49) < Fraction(17)
        and all(kappa(d) < 31 for d in range(2, 79))
        and Fraction(31) < kappa(79) < kappa(80) < Fraction(32)
    )
    record(results, "Thm_eventual_constants_exact", ok_eventual, "g1(1/2)=260/81,D=39/49/80")

    # 5. Full first-failure verification of m*(c) for ALL 4 <= c <= 160 (iterating ALL 0 <= m < m*(c))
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
    record(results, "Prop_mstar_full_c4..19", ok_early)

    ok_ext = True
    devs = []
    for c in range(20, 161):
        exp_m = c // 2 + 5
        first_fail = None
        for m in range(0, exp_m + 1):
            if ((-1) ** m) * delta_m(lambda x: h_c(c, x), 2, m) <= 0:
                first_fail = m
                break
        if first_fail != exp_m:
            ok_ext = False
            devs.append((c, first_fail, exp_m))
    record(results, "Prop_mstar_full_all_m_c20..160", ok_ext, f"devs={len(devs)}")

    # 6. Exact rational M=7514 threshold and pure-integer interval sign certification at m=7254, 7255
    c1 = Fraction(260, 81)
    c2 = Fraction(1483, 1)
    ok_m7514 = (
        Fraction(1, 2) * (Fraction(32, 81) * (7513 + 2) - c1) - c2 == Fraction(-13, 81)
        and Fraction(1, 2) * (Fraction(32, 81) * (7514 + 2) - c1) - c2 == Fraction(1, 27)
    )
    lo_7254, hi_7254 = certify_V_sign_interval(7254, 11, 39)
    lo_7255, hi_7255 = certify_V_sign_interval(7255, 11, 39)
    ok_bn = ok_m7514 and (lo_7254 > 0) and (hi_7255 < 0)
    record(results, "Thm_eventual_M7514_and_m7254_7255_exact", ok_bn, "M=7514,V(7254)>0,V(7255)<0")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        suffix = f" ({detail})" if detail else ""
        print(f"[{status}] {name}{suffix}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
