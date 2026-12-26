#!/usr/bin/env python3
"""Exact rational verifier for:
Global Strict Convexity on Z_{>=2} and the Hyperbola (c-2)(d-2)=36
for Defect-Ratio Log-Convexity.

Standard library only (fractions.Fraction, math).
Zero floating-point operations, zero assertions, zero filesystem writes.
"""

from fractions import Fraction
import math


def W(d, a):
    return math.comb(a + d - 1, a) - d


def g(k, a):
    return Fraction(W(k + 1, a), W(k, a))


def h(k, a):
    return Fraction(a - 1, W(k, a))


def f(d, c, a):
    return Fraction(W(d, a), W(c, a))


def d2(seq_fn, a):
    return seq_fn(a + 2) - 2 * seq_fn(a + 1) + seq_fn(a)


def run_check(results, name, ok, detail=""):
    results.append((name, ok, detail))


def main():
    results = []

    # 1. Exact closed-form formulas for W(d, 2), W(d, 3), W(d, 4) for 2 <= d <= 100
    ok_w = True
    for d in range(2, 101):
        if W(d, 2) != d * (d - 1) // 2:
            ok_w = False
        if W(d, 3) != d * (d - 1) * (d + 4) // 6:
            ok_w = False
        if W(d, 4) != d * (d - 1) * (d * d + 7 * d + 18) // 24:
            ok_w = False
    run_check(results, "01_W_closed_forms_d2_to_100", ok_w, "99 d-values x 3 budgets")

    # 2. Exact closed-form factorization of Delta^2 f_{d,c}(2) for 2 <= d < c <= 60
    ok_d2f = True
    cnt_d2f = 0
    for c in range(3, 61):
        for d in range(2, c):
            lhs = d2(lambda a: f(d, c, a), 2)
            rhs = Fraction(
                d * (d - 1) * (c - d) * ((c + 4) * (c - 1 - d) + 12),
                c * (c - 1) * (c + 4) * (c * c + 7 * c + 18),
            )
            if lhs != rhs or lhs <= 0:
                ok_d2f = False
            cnt_d2f += 1
    run_check(results, "02_d2_f_closed_form_and_positivity", ok_d2f, f"{cnt_d2f} pairs")

    # 3. Quadratic discriminant identity 4AC - B^2 = -(c - 8)^2 for 2 <= c <= 200
    ok_disc = True
    for c in range(2, 201):
        A = c + 4
        B = -2 * c * c - 7 * c - 8
        C = c * (c * c + 3 * c + 8)
        if 4 * A * C - B * B != -(c - 8) * (c - 8):
            ok_disc = False
        # Also verify factorization of Ad^2 + Bd + C for sample d
        for d in (2, c - 1, c):
            if A * d * d + B * d + C != (c - d) * ((c + 4) * (c - 1 - d) + 12):
                ok_disc = False
    run_check(results, "03_discriminant_identity_c2_to_200", ok_disc, "4AC-B^2=-(c-8)^2")

    # 4. Exact closed-form Delta^2 g_c(2) = Delta^2 h_c(2) for 2 <= c <= 100
    ok_d2g = True
    for c in range(2, 101):
        dg = d2(lambda a: g(c, a), 2)
        dh = d2(lambda a: h(c, a), 2)
        closed = Fraction(
            2 * (c - 2) * (c + 1),
            (c - 1) * (c + 4) * (c * c + 7 * c + 18),
        )
        if dg != dh or dg != closed:
            ok_d2g = False
        if c == 2 and dg != 0:
            ok_d2g = False
        if c >= 3 and dg <= 0:
            ok_d2g = False
    run_check(results, "04_d2_g_and_h_closed_form_c2_to_100", ok_d2g, "c=2 zero; c>=3 strict >0")

    # 5. Exact hyperbola identity for f_{d,c}(2)f_{d,c}(4) - f_{d,c}(3)^2 for 2 <= d < c <= 60
    ok_hyp = True
    exact_ties = []
    pos_cnt = 0
    neg_cnt = 0
    for c in range(3, 61):
        for d in range(2, c):
            lhs = f(d, c, 2) * f(d, c, 4) - f(d, c, 3) ** 2
            rhs = Fraction(
                d * d * (d - 1) * (d - 1) * (c - d) * (36 - (c - 2) * (d - 2)),
                c * c * (c - 1) * (c - 1) * (c + 4) * (c + 4) * (c * c + 7 * c + 18),
            )
            if lhs != rhs:
                ok_hyp = False
            if lhs == 0:
                exact_ties.append((d, c))
            elif lhs > 0:
                pos_cnt += 1
            else:
                neg_cnt += 1
    expected_ties = [(3, 38), (4, 20), (5, 14), (6, 11)]
    ok_ties = sorted(exact_ties) == sorted(expected_ties)
    run_check(
        results,
        "05_hyperbola_identity_f_logconv",
        ok_hyp and ok_ties,
        f"pos={pos_cnt} neg={neg_cnt} ties={sorted(exact_ties)}",
    )

    # 6. Complete classification of integer solutions to (c-2)(d-2)=36 with 2 <= d < c
    sols = []
    for x in range(1, 37):
        if 36 % x == 0:
            y = 36 // x
            if x < y:
                sols.append((x + 2, y + 2))
    # Exclude x=1 (d=3, c=38) — WAIT! Check if (3,38) IS a valid pair!!
    # Let's check directly: (3-2)*(38-2) = 1*36 = 36!
    ok_sols = sorted(sols) == [(3, 38), (4, 20), (5, 14), (6, 11)]
    run_check(
        results,
        "06_exact_divisor_enumeration_36",
        ok_sols,
        f"all 2<=d<c ties: {sorted(sols)}",
    )

    # 7. Exact psi(x) partial fraction identity: (x^2+7x+18)/(x+4)^2 = 1 - 1/(x+4) + 6/(x+4)^2
    ok_psi = True
    for x in range(2, 101):
        lhs = Fraction(x * x + 7 * x + 18, (x + 4) ** 2)
        rhs = 1 - Fraction(1, x + 4) + Fraction(6, (x + 4) ** 2)
        if lhs != rhs:
            ok_psi = False
    run_check(results, "07_psi_partial_fraction_x2_to_100", ok_psi, "exact identity")

    # 8. Exact closed form for g_k(3)^2 - g_k(2)g_k(4) for 2 <= k <= 100
    ok_gk = True
    pos_k = []
    neg_first = None
    for k in range(2, 101):
        lhs = g(k, 3) ** 2 - g(k, 2) * g(k, 4)
        rhs = Fraction(
            (k + 1) ** 2 * (36 - (k - 1) * (k - 2)),
            (k - 1) ** 2 * (k + 4) ** 2 * (k * k + 7 * k + 18),
        )
        if lhs != rhs:
            ok_gk = False
        if k <= 7:
            if lhs <= 0:
                ok_gk = False
            pos_k.append(k)
        else:
            if lhs >= 0:
                ok_gk = False
            if neg_first is None:
                neg_first = k
    run_check(
        results,
        "08_gk_logconc_threshold_k2_to_100",
        ok_gk and pos_k == [2, 3, 4, 5, 6, 7] and neg_first == 8,
        f"pos={pos_k} first_neg={neg_first}",
    )

    # 9. Exact table values for g_k(3)^2 - g_k(2)g_k(4) at k=2..10
    ok_tbl_g = True
    tbl_g_lines = []
    for k in range(2, 11):
        val = g(k, 3) ** 2 - g(k, 2) * g(k, 4)
        num_core = 36 - (k - 1) * (k - 2)
        tbl_g_lines.append(f"k={k}:core={num_core}:val={val}")
        if (k <= 7 and num_core <= 0) or (k >= 8 and num_core >= 0):
            ok_tbl_g = False
    run_check(results, "09_table_gk_k2_to_10", ok_tbl_g, " ".join(tbl_g_lines[:4]))

    # 10. Direct strict convexity of R_1^{(h,c)} and R_2^{(h,c)} at a=2 (2 <= h < c <= 50)
    ok_r = True
    r_cnt = 0
    for c in range(3, 51):
        for hh in range(2, c):
            r1 = d2(lambda a: f(hh, c, a) + 1 + g(c, a), 2)
            r2 = d2(lambda a: f(2, c, a) + f(hh, c, a) + 1 + g(c, a), 2)
            if r1 <= 0 or r2 <= 0:
                ok_r = False
            r_cnt += 1
    run_check(results, "10_R1_R2_d2_at_a2_c3_to_50", ok_r, f"{r_cnt} pairs x 2 families")

    # 11. Exact witness check: f_{d,c} is NOT log-convex at a=2 yet IS strictly convex at a=2
    # for (d,c) = (3,38), (4,20), (5,14), (6,11), (8,9), (10,12)
    witnesses = [(3, 38), (4, 20), (5, 14), (6, 11), (8, 9), (10, 12)]
    ok_wit = True
    for d, c in witnesses:
        lc = f(d, c, 2) * f(d, c, 4) - f(d, c, 3) ** 2
        cv = d2(lambda a: f(d, c, a), 2)
        if lc > 0 or cv <= 0:
            ok_wit = False
    run_check(results, "11_separation_witnesses_logconv_vs_conv", ok_wit, f"{len(witnesses)} witnesses")

    # 12. Verify boundary values f_{3,38}, f_{4,20}, f_{5,14}, f_{6,11} exactly
    exact_tie_vals = []
    ok_et = True
    for d, c in [(3, 38), (4, 20), (5, 14), (6, 11)]:
        lc = f(d, c, 2) * f(d, c, 4) - f(d, c, 3) ** 2
        cv = d2(lambda a: f(d, c, a), 2)
        if lc != 0 or cv <= 0:
            ok_et = False
        exact_tie_vals.append(f"({d},{c}):d2={cv}")
    run_check(results, "12_exact_tie_d2_values", ok_et, " ".join(exact_tie_vals))

    # 13. Print explicit exact values for Table 1 (d2 f_{d,c}(2) and f_{d,c} log-conv gap)
    print("=== TABLE 1: EXACT TIE & SEPARATION WITNESSES ===")
    for d, c in [(3, 38), (4, 20), (5, 14), (6, 11), (7, 10), (8, 9), (10, 12)]:
        lc = f(d, c, 2) * f(d, c, 4) - f(d, c, 3) ** 2
        cv = d2(lambda a: f(d, c, a), 2)
        prod = (c - 2) * (d - 2)
        print(f"({d},{c}) | (c-2)(d-2)={prod} | lc_gap={lc} | d2={cv}")

    # 14. Print explicit exact values for Table 2 (g_k at a=2, k=2..11)
    print("=== TABLE 2: g_k AT a=2 ===")
    for k in range(2, 12):
        dg2 = d2(lambda a: g(k, a), 2)
        lc = g(k, 3) ** 2 - g(k, 2) * g(k, 4)
        core = 36 - (k - 1) * (k - 2)
        print(f"k={k} | 36-(k-1)(k-2)={core} | g_lc_gap={lc} | d2_g={dg2}")

    # 15. Verify minimal cushion Delta^2 f_{c-1,c}(2) = 12(c-2)/(c(c+4)(c^2+7c+18))
    ok_cush = True
    for c in range(3, 101):
        lhs = d2(lambda a: f(c - 1, c, a), 2)
        rhs = Fraction(12 * (c - 2), c * (c + 4) * (c * c + 7 * c + 18))
        if lhs != rhs or lhs <= 0:
            ok_cush = False
    run_check(results, "13_adjacent_cushion_formula_c3_to_100", ok_cush, "12(c-2)/(c(c+4)(c^2+7c+18))")

    # 16. Verify monotonicity implication: R(3) >= R(2) => R(4) > R(3) for R1, R2 in 2<=h<c<=40
    ok_mono = True
    checked_mono = 0
    for c in range(3, 41):
        for hh in range(2, c):
            for idx in (1, 2):
                if idx == 1:
                    fn = lambda a: f(hh, c, a) + 1 + g(c, a)
                else:
                    fn = lambda a: f(2, c, a) + f(hh, c, a) + 1 + g(c, a)
                if fn(3) >= fn(2):
                    if fn(4) <= fn(3):
                        ok_mono = False
                    checked_mono += 1
    run_check(results, "14_monotone_lift_a2_to_a3", ok_mono, f"{checked_mono} ascending cases")

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    print(f"=== VERIFY_H128 SUMMARY: {passed}/{total} checks PASSED ===")
    for name, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {detail}")


if __name__ == "__main__":
    main()
