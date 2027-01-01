"""Exact rational dual-mode verifier for Inclusion-Switching Defect Ratios:
Universal Strict Convexity and Unimodality on Z_{>= 2} (v1.0.1).

Standard library only (fractions.Fraction, math, sys). Read-and-print only.
No asserts, no floating-point operations, no filesystem writes, no exec/eval.
"""

from fractions import Fraction
import math
import sys


def check(ok, label, checks):
    checks.append((label, bool(ok)))
    if not ok:
        print("FAIL:", label)


def W_int(d, a):
    return math.comb(a + d - 1, a) - d


def g_rat(k, a):
    return Fraction(W_int(k + 1, a), W_int(k, a))


def h_rat(k, a):
    return Fraction(a - 1, W_int(k, a))


def rho_rat(c, a):
    return Fraction(W_int(c, a + 1), W_int(c, a))


def f_rat(d, c, a):
    return Fraction(W_int(d, a), W_int(c, a))


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_sub(p, q):
    return poly_add(p, [-b for b in q])


def poly_shift(p, shift):
    res = [Fraction(0)]
    u_plus_s = [Fraction(shift), Fraction(1)]
    for coeff in reversed(p):
        res = poly_add(poly_mul(res, u_plus_s), [coeff])
    return res


def W_poly(d, shift=0):
    p = [Fraction(1)]
    for j in range(1, d):
        p = poly_mul(p, [Fraction(j), Fraction(1)])
    fac = Fraction(1, math.factorial(d - 1))
    p = [c * fac for c in p]
    p[0] -= d
    if shift != 0:
        p = poly_shift(p, shift)
    return p


def r1_quartic(h, c):
    return h * (h - 1) * (h - c) * (c * h + 4 * (h + c) + 10) + c * (c + 1) * (c * c + 9 * c + 14)


def r2_quartic(h, c):
    return r1_quartic(h, c) + 12 * (2 - c) * (c + 3)


def parse_args(argv):
    neg = None
    if len(argv) == 1:
        return None
    if len(argv) == 3 and argv[1] == "--negative" and argv[2] in ("1", "2"):
        return int(argv[2])
    sys.stderr.write("Usage: verify_h127.py [--negative {1|2}]\n")
    raise SystemExit(2)


def main():
    neg = parse_args(sys.argv)
    checks = []

    # 1. Fundamental identities for g_k(a) and rho_c(a)
    id_g_ok = True
    id_rho_ok = True
    id_beta_ok = True
    for c in range(2, 25):
        for a in range(2, 12):
            if g_rat(c, a) != Fraction(1) + Fraction(a, c) + h_rat(c, a):
                id_g_ok = False
            beta = Fraction(a + c, a + 1)
            eps = Fraction(c * (c - 1), (a + c) * W_int(c, a))
            if rho_rat(c, a) != beta * (Fraction(1) + eps):
                id_rho_ok = False
            if c >= 3 and a >= 3:
                lhs = beta / Fraction(a + c + 1, a + 2) - Fraction(a * a, a * a - 1)
                rhs = Fraction((c - 2) * a - 2 * c, (a - 1) * (a + 1) * (a + c + 1))
                if lhs != rhs:
                    id_beta_ok = False
    check(id_g_ok, "identity_g_k_decomp_c2_24_a2_11", checks)
    check(id_rho_ok, "identity_rho_c_factor_c2_24_a2_11", checks)
    check(id_beta_ok, "identity_beta_ratio_diff_c3_24_a3_11", checks)

    # 2. Sharpness of c >= 3 for strict convexity of g_c
    d2_g2_zero = all(
        g_rat(2, a + 2) - 2 * g_rat(2, a + 1) + g_rat(2, a) == 0
        for a in range(2, 20)
    )
    check(d2_g2_zero, "sharpness_g2_affine", checks)

    # 3. Exhaustive check of the 8 finite pairs with c >= 3, a >= 3, (c-2)a <= 2c
    expected_8 = [(3, 3), (3, 4), (3, 5), (3, 6), (4, 3), (4, 4), (5, 3), (6, 3)]
    found_8 = []
    for a in range(3, 100):
        c_max = (2 * a) // (a - 2)
        for c in range(3, c_max + 1):
            found_8.append((c, a))
    found_8.sort()
    check(found_8 == expected_8, "exact_8_finite_pairs_enumeration", checks)

    print("=== TABLE 1: 8 finite pairs for Theorem 1 (log-convexity of h_c) ===")
    all_8_ok = True
    for c, a in expected_8:
        logcvx_diff = h_rat(c, a) * h_rat(c, a + 2) - h_rat(c, a + 1) ** 2
        d2h = h_rat(c, a + 2) - 2 * h_rat(c, a + 1) + h_rat(c, a)
        d2g = g_rat(c, a + 2) - 2 * g_rat(c, a + 1) + g_rat(c, a)
        ratio_gap = rho_rat(c, a) / rho_rat(c, a + 1) - Fraction(a * a, a * a - 1)
        ok_pair = (logcvx_diff > 0) and (d2h > 0) and (d2h == d2g) and (d2h < h_rat(c, a)) and (ratio_gap > 0)
        if not ok_pair:
            all_8_ok = False
        print(f"c={c}, a={a}: d2g=d2h={d2h}, h={h_rat(c,a)}, rho_ratio_gap={ratio_gap}, ok={ok_pair}")
    check(all_8_ok, "theorem1_8_finite_pairs_all_pass", checks)

    # 4. Theorem 1 grid spot-check: c=3..100, a=3..12
    thm1_grid_ok = True
    for c in range(3, 101):
        for a in range(3, 13):
            d2h = h_rat(c, a + 2) - 2 * h_rat(c, a + 1) + h_rat(c, a)
            if not (0 < d2h < h_rat(c, a)):
                thm1_grid_ok = False
            if not (h_rat(c, a + 1) < h_rat(c, a)):
                thm1_grid_ok = False
    check(thm1_grid_ok, "theorem1_grid_c3_100_a3_12", checks)

    # 5. Theorem 2: Base case at a=3 for k=14 (and failure for k=13) + induction factor check
    base_13 = W_int(13, 3) - 13 * 2 * (13 + 5)
    base_14 = W_int(14, 3) - 14 * 2 * (14 + 5)
    check(base_13 == -26, "theorem2_base_k13_diff_minus26", checks)
    check(base_14 == 14, "theorem2_base_k14_diff_14", checks)
    base_formula_ok = all(
        W_int(k, 3) - 2 * k * (k + 5) == Fraction(k * (k * k - 9 * k - 64), 6)
        for k in range(3, 60)
    )
    check(base_formula_ok, "theorem2_base_cubic_identity_k3_59", checks)
    ind_ok = True
    for k in range(14, 50):
        for a in range(3, 25):
            lhs = (a + k) * (a - 1) * (k + a + 2) - a * (a + 1) * (k + a + 3)
            rhs = (k * (a - 1) - 2 * a) * (k + a + 2) - a * (a + 1)
            if lhs != rhs or lhs <= a * (a + 1):
                ind_ok = False
    check(ind_ok, "theorem2_induction_step_k14_49_a3_24", checks)

    # 6. Theorem 2: Exact univariate polynomial L_k(u+3) positivity & leading coefficient for k = 2..13
    print("\n=== TABLE 2: Shifted polynomial L_k(u+3) for k = 2..13 ===")
    all_L_ok = True
    lead_formula_ok = True
    for k in range(2, 14):
        w0 = W_poly(k, 0)
        w1 = W_poly(k, 1)
        w2 = W_poly(k, 2)
        v0 = W_poly(k + 1, 0)
        v1 = W_poly(k + 1, 1)
        v2 = W_poly(k + 1, 2)
        lhs = poly_mul(poly_mul(v1, v1), poly_mul(w0, w2))
        rhs = poly_mul(poly_mul(v0, v2), poly_mul(w1, w1))
        Ls = poly_shift(poly_sub(lhs, rhs), 3)
        while len(Ls) > 1 and Ls[-1] == 0:
            Ls.pop()
        deg = len(Ls) - 1
        nonpos = sum(1 for coeff in Ls if coeff <= 0)
        expected_lead = Fraction(1, (math.factorial(k - 1) * math.factorial(k)) ** 2)
        if Ls[-1] != expected_lead:
            lead_formula_ok = False
        ok_k = (deg == 4 * (k - 1)) and (nonpos == 0)
        if not ok_k:
            all_L_ok = False
        print(f"k={k:2d}: deg={deg:2d}, nonpos={nonpos}, L_k(3)={Ls[0]}, lead={Ls[-1]}")
    check(all_L_ok, "theorem2_shifted_Lk_all_positive_k2_13", checks)
    check(lead_formula_ok, "theorem2_Lk_leading_coeff_formula_k2_13", checks)

    # 7. Theorem 2 sharpness at a=2: exact factorization for all k = 2..200
    a2_id_ok = True
    a2_sign_ok = True
    k_limit = 200
    for k in range(2, k_limit + 1):
        lhs = g_rat(k, 2) * g_rat(k, 4) - g_rat(k, 3) ** 2
        if neg == 1 and k == 8:
            # Mutation 1: perturb sign of constant term (-34 -> +34)
            rhs = Fraction((k + 1) ** 2 * (k * k - 3 * k + 34), (k - 1) ** 2 * (k + 4) ** 2 * (k * k + 7 * k + 18))
        else:
            rhs = Fraction((k + 1) ** 2 * (k * k - 3 * k - 34), (k - 1) ** 2 * (k + 4) ** 2 * (k * k + 7 * k + 18))
        if lhs != rhs:
            a2_id_ok = False
        if (lhs > 0) != (k >= 8):
            a2_sign_ok = False
    check(a2_id_ok, "sharpness_a2_exact_factorization_k2_200", checks)
    check(a2_sign_ok, "sharpness_a2_fails_iff_k_ge_8_on_2_200", checks)
    print(
        f"\n=== A=2 SHARPNESS ===\n"
        f"k=7: k^2-3k-34={7*7-3*7-34}, g_7(2)g_7(4)-g_7(3)^2={g_rat(7,2)*g_rat(7,4)-g_rat(7,3)**2}\n"
        f"k=8: k^2-3k-34={8*8-3*8-34}, g_8(2)g_8(4)-g_8(3)^2={g_rat(8,2)*g_rat(8,4)-g_rat(8,3)**2}"
    )

    # 8. Exact r_h^(i)(c) identity for R_i^(h,c)(4) - R_i^(h,c)(3)
    r1_id_ok = True
    r2_id_ok = True
    for h in range(2, 30):
        for c in range(h + 1, 45):
            denom = c * (c - 1) * (c + 4) * (c * c + 7 * c + 18)
            r1_diff = (f_rat(h, c, 4) + 1 + g_rat(c, 4)) - (f_rat(h, c, 3) + 1 + g_rat(c, 3))
            if r1_diff != Fraction(r1_quartic(h, c), denom):
                r1_id_ok = False
            if h >= 3:
                r2_diff = (f_rat(2, c, 4) + f_rat(h, c, 4) + 1 + g_rat(c, 4)) - (
                    f_rat(2, c, 3) + f_rat(h, c, 3) + 1 + g_rat(c, 3)
                )
                if r2_diff != Fraction(r2_quartic(h, c), denom):
                    r2_id_ok = False
    check(r1_id_ok, "identity_r1_quartic_h2_29_c_le44", checks)
    check(r2_id_ok, "identity_r2_quartic_h3_29_c_le44", checks)

    # 9. Extension to a = 2 (resolving strict convexity on Z_{>= 2})
    d2_g2_ext_ok = True
    d2_f2_ext_ok = True
    for c in range(3, 60):
        denom = (c - 1) * (c + 4) * (c * c + 7 * c + 18)
        d2g2 = g_rat(c, 4) - 2 * g_rat(c, 3) + g_rat(c, 2)
        if neg == 2 and c == 3:
            # Mutation 2: wrong sign on d2_g_c(2)
            expected_g = Fraction(-2 * (c - 2) * (c + 1), denom)
        else:
            expected_g = Fraction(2 * (c - 2) * (c + 1), denom)
        if d2g2 != expected_g or d2g2 <= 0:
            d2_g2_ext_ok = False
        for d in range(2, c):
            d2f2 = f_rat(d, c, 4) - 2 * f_rat(d, c, 3) + f_rat(d, c, 2)
            num_f = d * (d - 1) * (c - d) * (c * (c - d) + 3 * c - 4 * d + 8)
            expected_f = Fraction(num_f, c * denom)
            if d2f2 != expected_f or d2f2 <= 0:
                d2_f2_ext_ok = False
    check(d2_g2_ext_ok, "extension_a2_d2_gc_identity_c3_59", checks)
    check(d2_f2_ext_ok, "extension_a2_d2_fdc_identity_d2_lt_c_le59", checks)

    # 10. Theorem 3 grid check on defect ratios R_1^(h,c) and R_2^(h,c) on a >= 2
    thm3_grid_ok = True
    for h in range(2, 20):
        for c in range(h + 1, 30):
            for a in range(2, 10):
                r1_0 = f_rat(h, c, a) + 1 + g_rat(c, a)
                r1_1 = f_rat(h, c, a + 1) + 1 + g_rat(c, a + 1)
                r1_2 = f_rat(h, c, a + 2) + 1 + g_rat(c, a + 2)
                if not (r1_2 - 2 * r1_1 + r1_0 > 0):
                    thm3_grid_ok = False
                if h >= 3:
                    r2_0 = f_rat(2, c, a) + r1_0
                    r2_1 = f_rat(2, c, a + 1) + r1_1
                    r2_2 = f_rat(2, c, a + 2) + r1_2
                    if not (r2_2 - 2 * r2_1 + r2_0 > 0):
                        thm3_grid_ok = False
    check(thm3_grid_ok, "theorem3_R1_R2_strict_convexity_grid_a2_9", checks)

    # 11. Corollary boundary check: r_h^(i)(c) >= 0 => R_i(a+1) > R_i(a) for a >= 4
    cor_ok = True
    cor_checked = 0
    for h in range(3, 25):
        for c in range(h + 2, 140):
            v1 = r1_quartic(h, c)
            if v1 >= 0:
                cor_checked += 1
                for a in range(4, 9):
                    r1_a = f_rat(h, c, a) + 1 + g_rat(c, a)
                    r1_ap = f_rat(h, c, a + 1) + 1 + g_rat(c, a + 1)
                    if not (r1_ap > r1_a):
                        cor_ok = False
                if v1 > 0:
                    r1_3 = f_rat(h, c, 3) + 1 + g_rat(c, 3)
                    r1_4 = f_rat(h, c, 4) + 1 + g_rat(c, 4)
                    if not (r1_4 > r1_3):
                        cor_ok = False
            v2 = r2_quartic(h, c)
            if v2 >= 0:
                cor_checked += 1
                for a in range(4, 9):
                    r2_a = f_rat(2, c, a) + f_rat(h, c, a) + 1 + g_rat(c, a)
                    r2_ap = f_rat(2, c, a + 1) + f_rat(h, c, a + 1) + 1 + g_rat(c, a + 1)
                    if not (r2_ap > r2_a):
                        cor_ok = False
                if v2 > 0:
                    r2_3 = f_rat(2, c, 3) + f_rat(h, c, 3) + 1 + g_rat(c, 3)
                    r2_4 = f_rat(2, c, 4) + f_rat(h, c, 4) + 1 + g_rat(c, 4)
                    if not (r2_4 > r2_3):
                        cor_ok = False
    check(cor_ok and cor_checked > 0, f"corollary_tail_positivity_checked_{cor_checked}", checks)

    # 12. Specific sample check: algebraic identity (1-x)^2/k^2 - (1+(a+x)/k)*(x/k) == (1-(k+a+2)x)/k^2
    x_id_ok = True
    for k in range(3, 20):
        for a in range(3, 12):
            x = k * h_rat(k, a)
            lhs = (Fraction(1) - x) ** 2 / (k * k) - (Fraction(1) + (a + x) / k) * (x / k)
            rhs = (Fraction(1) - (k + a + 2) * x) / (k * k)
            if lhs != rhs:
                x_id_ok = False
    check(x_id_ok, "theorem2_x_cancellation_identity", checks)

    # 13. Worked example print for p. 1: (h, c) = (3, 10)
    print("\n=== WORKED EXAMPLE (h=3, c=10) ===")
    print(f"r_3^(1)(10) = {r1_quartic(3, 10)}, r_3^(2)(10) = {r2_quartic(3, 10)}")
    for a in range(2, 6):
        val = f_rat(3, 10, a) + 1 + g_rat(10, a)
        d2 = (f_rat(3, 10, a + 2) + 1 + g_rat(10, a + 2)) - 2 * (f_rat(3, 10, a + 1) + 1 + g_rat(10, a + 1)) + val
        print(f"a={a}: R_1^(3,10)={val}, Delta^2 R_1={d2}")

    # Summary
    passed = sum(1 for _, ok in checks if ok)
    total = len(checks)
    print(f"\n=== SUMMARY: {passed}/{total} checks PASSED ===")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
