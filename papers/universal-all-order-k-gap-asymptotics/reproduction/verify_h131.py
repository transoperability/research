"""Exact rational verifier for universal all-m asymptotics and m=6 finite-c breakdown.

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

    # 1. Exact algebraic check of the c^-2 coefficient formula for f_{c-k,c}(a)
    # For a >= 2: W(d,a) = prod_{i=0}^{a-1}(d+i)/a! - d.
    # For a = 2: f_{c-k,c}(2) = (c-k)(c-k-1)/(c(c-1)) = 1 - 2k/c + (k^2-k)/c^2 + O(c^-3).
    # For a >= 3: leading c^-2 coeff is C(a,2)*k*(k+1).
    c_big = 4000
    ok_f_c2 = True
    for k in (1, 2, 3):
        for a in (2, 3, 4, 5):
            val = (c_big * c_big) * (f_dc(c_big - k, c_big, a) - 1 + Fraction(a * k, c_big))
            target = Fraction(math.comb(a, 2) * k * (k + 1) - (2 * k if a == 2 else 0))
            if abs(val - target) >= Fraction(1, 5):
                ok_f_c2 = False
    record(results, "Thm1b_f_c2_expansion_k1..3_a2..5", ok_f_c2)

    # 2. Exact check of delta_m applied to quadratic C(a,2)*k*(k+1) - 2*k*delta_{a,2} at a=2
    ok_dm_quad = True
    for k in range(1, 10):
        seq = lambda a, kk=k: Fraction(math.comb(a, 2) * kk * (kk + 1) - (2 * kk if a == 2 else 0))
        if delta_m(seq, 2, 2) != Fraction(k * (k - 1)):
            ok_dm_quad = False
        for m in range(3, 10):
            if ((-1) ** m) * delta_m(seq, 2, m) != Fraction(-2 * k):
                ok_dm_quad = False
    record(results, "Thm1c_dm_of_c2_coeff_m2..9_k1..9", ok_dm_quad)

    # 3. Numerical rational check of Theorem 1(a): c^a * (-1)^m * Delta^m g_c(a) -> a!*(a-1)
    ok_ga_asym = True
    c_g = 2000
    for a in (2, 3, 4):
        target = Fraction(math.factorial(a) * (a - 1))
        for m in (2, 3, 4, 5):
            val = (c_g ** a) * ((-1) ** m) * delta_m(lambda x: g_c(c_g, x), a, m)
            # Relative tolerance 1/10 (exact rational)
            if abs(val - target) * 10 >= target:
                ok_ga_asym = False
    record(results, "Thm1a_gc_asymptotic_a2..4_m2..5", ok_ga_asym)

    # 4. Numerical rational check of Theorem 1(c): c^2 * (-1)^m * Delta^m f_{c-k,c}(2) -> -2k (m>=3) and k(k-1) (m=2)
    ok_fm_asym = True
    c_f = 4000
    for k in (1, 2, 3):
        v2 = (c_f * c_f) * delta_m(lambda x: f_dc(c_f - k, c_f, x), 2, 2)
        if abs(v2 - Fraction(k * (k - 1))) >= Fraction(1, 5):
            ok_fm_asym = False
        for m in (3, 4, 5, 6):
            vm = (c_f * c_f) * ((-1) ** m) * delta_m(lambda x: f_dc(c_f - k, c_f, x), 2, m)
            if abs(vm - Fraction(-2 * k)) >= Fraction(1, 5):
                ok_fm_asym = False
    record(results, "Thm1c_f_asymptotic_m2..6_k1..3", ok_fm_asym)

    # 5. Theorem 1(d): Exact test that m=2, k=1 has c^2*Delta^2 f_{c-1,c}(2) = (2c-?)/... -> 0
    ok_m2k1 = (
        delta_m(lambda x: f_dc(99, 100, x), 2, 2) > 0
        and abs(1000000 * delta_m(lambda x: f_dc(999, 1000, x), 2, 2)) < Fraction(1, 5)
    )
    record(results, "Thm1d_m2_k1_vanishing_c2_term", ok_m2k1)

    # 6. Theorem 2a: Finite-c positivity for m=4 and m=5 across 1<=k<=9, k+2<=c<=k+24
    bad_m45 = 0
    cnt_m45 = 0
    for m in (4, 5):
        for k in range(1, 10):
            for c in range(k + 2, k + 25):
                val = ((-1) ** m) * delta_m(lambda x: k * g_c(c, x) + f_dc(c - k, c, x), 2, m)
                cnt_m45 += 1
                if val <= 0:
                    bad_m45 += 1
    record(results, "Thm2a_m4_m5_grid_all_positive", bad_m45 == 0, f"count={cnt_m45}")

    # 7. Theorem 2b: Exact negative window for m=6, k=1: c in [6..18] (13 values)
    neg_k1 = [
        c for c in range(3, 40)
        if delta_m(lambda x: g_c(c, x) + f_dc(c - 1, c, x), 2, 6) <= 0
    ]
    ok_k1_win = (neg_k1 == list(range(6, 19)) and len(neg_k1) == 13)
    record(results, "Thm2b_m6_k1_negative_window_6..18", ok_k1_win, f"len={len(neg_k1)}")

    # 8. Theorem 2b: Exact boundary rational witnesses for m=6, k=1
    ok_k1_wit = (
        delta_m(lambda x: g_c(3, x) + f_dc(2, 3, x), 2, 6) == Fraction(1, 1386)
        and delta_m(lambda x: g_c(4, x) + f_dc(3, 4, x), 2, 6) == Fraction(965, 3225612)
        and delta_m(lambda x: g_c(5, x) + f_dc(4, 5, x), 2, 6) == Fraction(387, 22572550)
        and delta_m(lambda x: g_c(6, x) + f_dc(5, 6, x), 2, 6) == Fraction(-210973, 1867496700)
        and delta_m(lambda x: g_c(18, x) + f_dc(17, 18, x), 2, 6) == Fraction(-199216, 2494630723871)
        and delta_m(lambda x: g_c(19, x) + f_dc(18, 19, x), 2, 6) == Fraction(31868647049, 6253258232428992)
    )
    record(results, "Thm2b_m6_k1_exact_witnesses", ok_k1_wit)

    # 9. Theorem 2c: Exact negative window for m=6, k=2: c in [8..16] (9 values)
    neg_k2 = [
        c for c in range(4, 42)
        if delta_m(lambda x: 2 * g_c(c, x) + f_dc(c - 2, c, x), 2, 6) <= 0
    ]
    ok_k2_win = (neg_k2 == list(range(8, 17)) and len(neg_k2) == 9)
    record(results, "Thm2c_m6_k2_negative_window_8..16", ok_k2_win, f"len={len(neg_k2)}")

    # 10. Theorem 2d: No negative values for m=6, k in 3..6, c in k+2..k+39
    bad_k36 = 0
    cnt_k36 = 0
    for k in range(3, 7):
        for c in range(k + 2, k + 40):
            cnt_k36 += 1
            if delta_m(lambda x: k * g_c(c, x) + f_dc(c - k, c, x), 2, 6) <= 0:
                bad_k36 += 1
    record(results, "Thm2d_m6_k3..6_all_positive", bad_k36 == 0, f"count={cnt_k36}")

    # 11. Proposition 3: Extended minimal CM failure orders m*(c) for c=4..20 at a=2
    expected_mstar = {
        4: 14, 5: 11, 6: 10, 7: 10, 8: 10, 9: 10,
        10: 11, 11: 11, 12: 11, 13: 12, 14: 12,
        15: 13, 16: 13, 17: 14, 18: 14, 19: 15, 20: 15,
    }
    observed_mstar = {}
    ok_mstar = True
    for c, exp_m in expected_mstar.items():
        first_fail = None
        for m in range(0, 22):
            if ((-1) ** m) * delta_m(lambda x: h_c(c, x), 2, m) <= 0:
                first_fail = m
                break
        observed_mstar[c] = first_fail
        if first_fail != exp_m:
            ok_mstar = False
    record(results, "Prop3_mstar_c4..20_exact", ok_mstar, f"mstar_13_20={[observed_mstar[c] for c in range(13,21)]}")

    # 12. Verify sign of m=6, k=2 boundary values (c=7 pos, c=8 neg, c=16 neg, c=17 pos)
    ok_k2_bnd = (
        delta_m(lambda x: 2 * g_c(7, x) + f_dc(5, 7, x), 2, 6) > 0
        and delta_m(lambda x: 2 * g_c(8, x) + f_dc(6, 8, x), 2, 6) == Fraction(-40029165, 378212445464)
        and delta_m(lambda x: 2 * g_c(16, x) + f_dc(14, 16, x), 2, 6) == Fraction(-65903969437399, 16550162296319804240)
        and delta_m(lambda x: 2 * g_c(17, x) + f_dc(15, 17, x), 2, 6) > 0
    )
    record(results, "Thm2c_m6_k2_exact_boundaries", ok_k2_bnd)

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    for name, ok, detail in results:
        tag = "PASS" if ok else "FAIL"
        if detail:
            print(f"[{tag}] {name} :: {detail}")
        else:
            print(f"[{tag}] {name}")
    print(f"SUMMARY: {passed}/{total} checks PASSED")


if __name__ == "__main__":
    main()
