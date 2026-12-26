"""Exact rational verifier for complete-monotonicity failure and sharp k-gap thresholds.

Pure standard library (fractions.Fraction, math). Read-only, prints results only.
Zero assertions, zero float calls, zero file writes.
"""

from fractions import Fraction
import math


def W(d, a):
    return math.comb(d + a - 1, a) - d


def q3(x):
    return x + 4


def q4(x):
    return x * x + 7 * x + 18


def q5(x):
    return x * x * x + 11 * x * x + 46 * x + 96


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


def bpoly_add(p, q, s=1):
    out = dict(p)
    for m, v in q.items():
        nv = out.get(m, 0) + s * v
        if nv == 0:
            out.pop(m, None)
        else:
            out[m] = nv
    return out


def bpoly_mul(p, q):
    out = {}
    for (a1, b1), v1 in p.items():
        for (a2, b2), v2 in q.items():
            key = (a1 + a2, b1 + b2)
            nv = out.get(key, 0) + v1 * v2
            if nv == 0:
                out.pop(key, None)
            else:
                out[key] = nv
    return out


def bpoly_const(val):
    return {} if val == 0 else {(0, 0): val}


def poly_c(coeffs):
    return {(i, 0): a for i, a in enumerate(coeffs) if a}


def bpoly_sub_cmk(coeffs):
    cmk = {(1, 0): 1, (0, 1): -1}
    out = {}
    pw = bpoly_const(1)
    for a in coeffs:
        if a:
            out = bpoly_add(out, bpoly_mul(bpoly_const(a), pw))
        pw = bpoly_mul(pw, cmk)
    return out


def bpoly_eval(p, c, k):
    return sum(v * (c ** a) * (k ** b) for (a, b), v in p.items())


def bpoly_shift_uv(p):
    # Substitute c = u + v + 3, k = v + 1 (bijection Z_{>=0}^2 -> {k >= 1, c >= k + 2})
    U = {(1, 0): 1}
    V = {(0, 1): 1}
    c_sub = bpoly_add(bpoly_add(U, V), bpoly_const(3))
    k_sub = bpoly_add(V, bpoly_const(1))
    max_a = max(a for a, _ in p)
    max_b = max(b for _, b in p)
    c_pows = [bpoly_const(1)]
    for _ in range(max_a):
        c_pows.append(bpoly_mul(c_pows[-1], c_sub))
    k_pows = [bpoly_const(1)]
    for _ in range(max_b):
        k_pows.append(bpoly_mul(k_pows[-1], k_sub))
    out = {}
    for (a, b), val in p.items():
        term = bpoly_mul(bpoly_const(val), bpoly_mul(c_pows[a], k_pows[b]))
        out = bpoly_add(out, term)
    return out


def record(results, name, ok, detail=""):
    results.append((name, ok, detail))


def main():
    results = []

    # 1. Fundamental affine decomposition: g_c(a) = 1 + a/c + h_c(a) and Delta^m g_c = Delta^m h_c (m >= 2)
    ok_decomp = all(
        g_c(c, a) == Fraction(1) + Fraction(a, c) + h_c(c, a)
        for c in range(2, 25)
        for a in range(2, 12)
    )
    ok_dm_eq = all(
        delta_m(lambda x: g_c(c, x), a, m) == delta_m(lambda x: h_c(c, x), a, m)
        for c in range(3, 12)
        for a in range(2, 8)
        for m in range(2, 8)
    )
    record(results, "Affine_decomp_and_dm_equality", ok_decomp and ok_dm_eq)

    # 2. Theorem 1a: Exact closed form h_3(a) = 2/(a+4) and complete monotonicity
    ok_h3_closed = all(
        h_c(3, a) == Fraction(2, a + 4)
        for a in range(2, 50)
    )
    ok_h3_cm = True
    for a in range(2, 12):
        for m in range(0, 21):
            lhs = ((-1) ** m) * delta_m(lambda x: h_c(3, x), a, m)
            denom = 1
            for j in range(m + 1):
                denom *= (a + 4 + j)
            rhs = Fraction(2 * math.factorial(m), denom)
            if lhs != rhs or lhs <= 0:
                ok_h3_cm = False
    record(results, "Thm1a_h3_closed_form_and_CM", ok_h3_closed and ok_h3_cm)

    # 3. Theorem 1b: Exact closed form h_4(a) = 6/(a^2+7a+18) and minimal failure at m=14, a=2
    ok_h4_closed = all(
        h_c(4, a) == Fraction(6, q4(a))
        for a in range(2, 50)
    )
    h4_prev = [((-1) ** m) * delta_m(lambda x: h_c(4, x), 2, m) for m in range(14)]
    h4_m14 = ((-1) ** 14) * delta_m(lambda x: h_c(4, x), 2, 14)
    ok_h4_min = (
        all(v > 0 for v in h4_prev)
        and h4_m14 == Fraction(-213619175, 153923114999952)
        and h4_m14 < 0
    )
    # Confirm identical failure for g_4(2) at m=14
    g4_m14 = delta_m(lambda x: g_c(4, x), 2, 14)
    record(
        results,
        "Thm1b_h4_minimal_CM_failure_m14",
        ok_h4_closed and ok_h4_min and (g4_m14 == h4_m14),
        f"m14={h4_m14}",
    )

    # 4. Theorem 1c: First failure order m*(c) at a=2 for c=4..12
    expected_mstar = {
        4: 14,
        5: 11,
        6: 10,
        7: 10,
        8: 10,
        9: 10,
        10: 11,
        11: 11,
        12: 11,
    }
    observed_mstar = {}
    ok_mstar = True
    for c, exp_m in expected_mstar.items():
        first_fail = None
        for m in range(0, 20):
            val = ((-1) ** m) * delta_m(lambda x: h_c(c, x), 2, m)
            if val <= 0:
                first_fail = m
                break
        observed_mstar[c] = first_fail
        if first_fail != exp_m:
            ok_mstar = False
    record(results, "Thm1c_first_failure_orders_c4..12", ok_mstar, f"mstar={observed_mstar}")

    # 5. Exact witness values at m*(c) for c=4,5,6,7 at a=2
    w_c5_m11 = ((-1) ** 11) * delta_m(lambda x: h_c(5, x), 2, 11)
    w_c6_m10 = ((-1) ** 10) * delta_m(lambda x: h_c(6, x), 2, 10)
    w_c7_m10 = ((-1) ** 10) * delta_m(lambda x: h_c(7, x), 2, 10)
    ok_witnesses = (
        w_c5_m11 == Fraction(-377120599, 33479588571000)
        and w_c6_m10 == Fraction(-3211572739221, 187832861959722472)
        and w_c7_m10 == Fraction(-81428193610104665, 2983611186667620046538)
    )
    record(results, "Thm1c_exact_witnesses_c5_c6_c7", ok_witnesses)

    # 6. Growth of m*(4, a) for c=4, a=2..10
    expected_m4a = {2: 14, 3: 16, 4: 19, 5: 22, 6: 24, 7: 27, 8: 30, 9: 32, 10: 35}
    observed_m4a = {}
    ok_m4a = True
    for a, exp_m in expected_m4a.items():
        first_fail = None
        for m in range(0, 40):
            val = ((-1) ** m) * delta_m(lambda x: h_c(4, x), a, m)
            if val <= 0:
                first_fail = m
                break
        observed_m4a[a] = first_fail
        if first_fail != exp_m:
            ok_m4a = False
    record(results, "Prop1_h4_mstar_vs_a2..10", ok_m4a, f"m4a={observed_m4a}")

    # 7. Theorem 2a: Exact bivariate polynomial identity for -Delta^3(k*g_c + f_{c-k,c})(2)
    q3c, q4c, q5c = poly_c([4, 1]), poly_c([18, 7, 1]), poly_c([96, 46, 11, 1])
    q3d, q4d, q5d = bpoly_sub_cmk([4, 1]), bpoly_sub_cmk([18, 7, 1]), bpoly_sub_cmk([96, 46, 11, 1])
    t1 = bpoly_mul(bpoly_mul(q3c, q4c), q5c)
    t2 = bpoly_mul(bpoly_mul(q3d, q4c), q5c)
    t3 = bpoly_mul(bpoly_mul(q4d, q3c), q5c)
    t4 = bpoly_mul(bpoly_mul(q5d, q3c), q4c)
    num_neg_f = bpoly_add(bpoly_add(bpoly_add(t1, t2, -3), t3, 3), t4, -1)
    cmk = {(1, 0): 1, (0, 1): -1}
    cmk1 = bpoly_add(cmk, bpoly_const(-1))
    nf = bpoly_mul(bpoly_mul(cmk, cmk1), num_neg_f)
    ng = bpoly_mul(
        bpoly_const(2),
        bpoly_mul(
            poly_c([0, 1]),
            bpoly_mul(poly_c([-2, 1]), bpoly_mul(poly_c([1, 1]), poly_c([36, 4, 5, 1]))),
        ),
    )
    p_kc = bpoly_add(bpoly_mul({(0, 1): 1}, ng), nf, 1)

    ok_bpoly_shape = (
        len(p_kc) == 26
        and max(a for a, _ in p_kc) == 5
        and max(b for _, b in p_kc) == 5
        and {b: v for (a, b), v in p_kc.items() if a == 5} == {1: 4, 2: 5, 3: 1}
        and all(b >= 1 for _, b in p_kc)
    )
    ok_bpoly_eval = all(
        -delta_m(lambda x: k * g_c(c, x) + f_dc(c - k, c, x), 2, 3)
        == Fraction(bpoly_eval(p_kc, c, k), c * (c - 1) * q3(c) * q4(c) * q5(c))
        for k in range(1, 12)
        for c in range(k + 2, k + 20)
    )
    record(results, "Thm2a_bivariate_P_exact_identity", ok_bpoly_shape and ok_bpoly_eval, f"terms={len(p_kc)}")

    # 8. Theorem 2b: Strict positivity of ALL 37 coefficients after c=u+v+3, k=v+1
    p_uv = bpoly_shift_uv(p_kc)
    ok_uv_pos = (
        len(p_uv) == 37
        and all(v > 0 for v in p_uv.values())
        and p_uv.get((0, 0)) == 5760
    )
    record(
        results,
        "Thm2b_unimodular_shift_all_37_positive",
        ok_uv_pos,
        f"terms={len(p_uv)},const={p_uv.get((0,0))}",
    )

    # 9. Theorem 2c: Specialization k=1 matches H129 Theorem 3 exactly
    p_k1 = [0] * 6
    for (a, b), v in p_kc.items():
        p_k1[a] += v
    ok_k1 = (
        p_k1 == [1728, -2376, 304, 114, 36, 10]
        and all(
            bpoly_eval(p_kc, c, 1) == 2 * (c - 2) * (5 * c**4 + 28 * c**3 + 113 * c**2 + 378 * c - 432)
            for c in range(3, 40)
        )
    )
    record(results, "Thm2c_k1_recovers_H129_Thm3", ok_k1)

    # 10. Theorem 2d: Exact asymptotic coefficient -(k+1)(k+4) at alpha = 1/k
    ok_asym_alg = all(
        4 * k + 5 * k * k + k * k * k == k * (k + 1) * (k + 4)
        for k in range(1, 50)
    )
    ok_asym_num = True
    c_big = 20000
    for k in range(1, 6):
        val = (c_big ** 3) * delta_m(lambda x: g_c(c_big, x) + Fraction(1, k) * f_dc(c_big - k, c_big, x), 2, 3)
        target = Fraction(-(k + 1) * (k + 4))
        if abs(val - target) >= Fraction(1, 2):
            ok_asym_num = False
    record(results, "Thm2d_critical_c3_asymptotic_law", ok_asym_alg and ok_asym_num)

    # 11. Theorem 2e: Grid check of strict negativity at critical alpha = 1/k
    bad_crit = 0
    cnt_crit = 0
    for k in range(1, 16):
        for c in range(k + 2, k + 35):
            val = delta_m(lambda x: g_c(c, x) + Fraction(1, k) * f_dc(c - k, c, x), 2, 3)
            cnt_crit += 1
            if val >= 0:
                bad_crit += 1
    record(results, "Thm2e_critical_weight_grid_strictly_neg", bad_crit == 0, f"count={cnt_crit}")

    # 12. Spot-check exact table values for k=1,2,3 and c=k+2, k+3
    ok_spots = (
        delta_m(lambda x: g_c(3, x) + f_dc(2, 3, x), 2, 3) == Fraction(-1, 126)
        and delta_m(lambda x: 2 * g_c(4, x) + f_dc(2, 4, x), 2, 3) == Fraction(-49, 3224)
        and delta_m(lambda x: 3 * g_c(5, x) + f_dc(2, 5, x), 2, 3) == Fraction(-34, 1573)
    )
    record(results, "Table_spot_checks_exact", ok_spots)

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
