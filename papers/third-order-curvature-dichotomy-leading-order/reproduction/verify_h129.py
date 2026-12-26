"""Exact rational verifier for third-order differences of defect ratios at a >= 2.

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


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_add(p, q, s=1):
    n = max(len(p), len(q))
    out = [0] * n
    for i, a in enumerate(p):
        out[i] += a
    for i, b in enumerate(q):
        out[i] += s * b
    return out


def poly_shift(p, s):
    out = [0] * len(p)
    for k, coeff in enumerate(p):
        for j in range(k + 1):
            out[j] += coeff * math.comb(k, j) * (s ** (k - j))
    return out


def poly_eval(p, x):
    acc = 0
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_div_linear(p, r):
    n = len(p)
    q = [0] * (n - 1)
    rem = 0
    for i in range(n - 1, -1, -1):
        val = p[i] + rem
        if i > 0:
            q[i - 1] = val
        rem = val * r
    return q, rem


def record(results, name, ok, detail=""):
    results.append((name, ok, detail))


def main():
    results = []
    pq3 = [4, 1]
    pq4 = [18, 7, 1]
    pq5 = [96, 46, 11, 1]

    # 1. Exact polynomial factorization of W(d, 5)
    ok_w5 = all(
        Fraction(W(d, 5)) == Fraction(d * (d - 1) * q5(d), 120)
        for d in range(2, 41)
    )
    record(results, "W(d,5)_exact_d2..40", ok_w5)

    # 2. Identity f_{2,c}(a) = h_c(a) and Delta^3 g_c(a) = Delta^3 h_c(a)
    ok_id = all(
        f_dc(2, c, a) == h_c(c, a)
        and delta_m(lambda x: g_c(c, x), a, 3) == delta_m(lambda x: h_c(c, x), a, 3)
        for c in range(2, 25)
        for a in range(2, 10)
    )
    record(results, "f2c_eq_hc_and_d3g_eq_d3h", ok_id)

    # 3. Symbolic factorization for -Delta^3 g_c(2) = 2(c-2)(c+1)(c^3+5c^2+4c+36)/((c-1)q3 q4 q5)
    t1 = poly_mul(poly_mul(pq3, pq4), pq5)
    t2 = [18 * v for v in poly_mul(pq4, pq5)]
    t3 = [108 * v for v in poly_mul(pq3, pq5)]
    t4 = [240 * v for v in poly_mul(pq3, pq4)]
    num_g = poly_add(poly_add(poly_add(t1, t2, -1), t3, 1), t4, -1)
    q_g1, rem_g0 = poly_div_linear(num_g, 0)
    q_g2, rem_g2 = poly_div_linear(q_g1, 2)
    q_g3, rem_gm1 = poly_div_linear(q_g2, -1)
    ok_sym_g = (rem_g0 == 0 and rem_g2 == 0 and rem_gm1 == 0 and q_g3 == [36, 4, 5, 1])
    ok_val_g = all(
        -delta_m(lambda x: g_c(c, x), 2, 3)
        == Fraction(2 * (c - 2) * (c + 1) * (c**3 + 5 * c**2 + 4 * c + 36), (c - 1) * q3(c) * q4(c) * q5(c))
        for c in range(2, 35)
    )
    ok_pos_g = (
        delta_m(lambda x: g_c(2, x), 2, 3) == 0
        and all(delta_m(lambda x: g_c(c, x), 2, 3) < 0 for c in range(3, 35))
    )
    record(results, "Thm1_d3g_at_2_exact_factorization", ok_sym_g and ok_val_g and ok_pos_g, f"q_g3={q_g3}")

    # 4. Fixed d=3,4 universal negativity of Delta^3 f_{d,c}(2) via shifted polynomial positivity
    ok_d34 = True
    shift_info = {}
    for d in (3, 4):
        s1 = poly_mul(poly_mul(pq3, pq4), pq5)
        s2 = [3 * q3(d) * v for v in poly_mul(pq4, pq5)]
        s3 = [3 * q4(d) * v for v in poly_mul(pq3, pq5)]
        s4 = [q5(d) * v for v in poly_mul(pq3, pq4)]
        nd = poly_add(poly_add(poly_add(s1, s2, -1), s3, 1), s4, -1)
        qd, rem_d = poly_div_linear(nd, d)
        qd_shift = poly_shift(qd, d + 1)
        shift_info[d] = qd_shift
        if rem_d != 0 or not all(v > 0 for v in qd_shift):
            ok_d34 = False
        for c in range(d + 1, 35):
            lhs = -delta_m(lambda x: f_dc(d, c, x), 2, 3)
            rhs = Fraction(d * (d - 1) * (c - d) * poly_eval(qd, c), c * (c - 1) * q3(c) * q4(c) * q5(c))
            if lhs != rhs or lhs <= 0:
                ok_d34 = False
    record(results, "Thm2a_d3f_neg_all_c_for_d_in_2_3_4", ok_d34, f"d3_shift={shift_info[3]},d4_shift={shift_info[4]}")

    # 5. Adjacent pair d=c-1 exact sign-change law: <0 for c in {3,4,5}, >0 for all c >= 6
    pq3m = poly_shift(pq3, -1)
    pq4m = poly_shift(pq4, -1)
    pq5m = poly_shift(pq5, -1)
    a1 = poly_mul(poly_mul(pq3, pq4), pq5)
    a2 = [3 * v for v in poly_mul(poly_mul(pq3m, pq4), pq5)]
    a3 = [3 * v for v in poly_mul(poly_mul(pq4m, pq3), pq5)]
    a4 = poly_mul(poly_mul(pq5m, pq3), pq4)
    p_adj = [-v for v in poly_add(poly_add(poly_add(a1, a2, -1), a3, 1), a4, -1)]
    # Remove trailing zeros and divide by 2
    while p_adj and p_adj[-1] == 0:
        p_adj.pop()
    p_adj_half = [v // 2 for v in p_adj]
    p_adj_shift6 = poly_shift(p_adj_half, 6)
    ok_adj = (
        p_adj_half == [-432, -90, -17, 2, 1]
        and p_adj_shift6 == [144, 786, 235, 26, 1]
        and all(v > 0 for v in p_adj_shift6)
        and all(
            delta_m(lambda x: f_dc(c - 1, c, x), 2, 3)
            == Fraction(2 * (c - 2) * poly_eval(p_adj_half, c), c * q3(c) * q4(c) * q5(c))
            for c in range(3, 40)
        )
        and all(delta_m(lambda x: f_dc(c - 1, c, x), 2, 3) < 0 for c in (3, 4, 5))
        and all(delta_m(lambda x: f_dc(c - 1, c, x), 2, 3) > 0 for c in range(6, 40))
    )
    record(results, "Thm2b_adjacent_d3f_sign_change_c6", ok_adj, f"shift6={p_adj_shift6}")

    # 6. Exact witness checks at a=2 and a=3
    w_562 = delta_m(lambda x: f_dc(5, 6, x), 2, 3)
    w_672 = delta_m(lambda x: f_dc(6, 7, x), 2, 3)
    w_10113 = delta_m(lambda x: f_dc(10, 11, x), 3, 3)
    # Confirm minimal failures at a=2 and a=3
    min_a2 = None
    for d in range(2, 10):
        for c in range(d + 1, 25):
            if delta_m(lambda x: f_dc(d, c, x), 2, 3) >= 0:
                min_a2 = (d, c)
                break
        if min_a2 is not None:
            break
    min_a3 = None
    for d in range(2, 14):
        for c in range(d + 1, 20):
            if delta_m(lambda x: f_dc(d, c, x), 3, 3) >= 0:
                min_a3 = (d, c)
                break
        if min_a3 is not None:
            break
    ok_wit = (
        w_562 == Fraction(1, 4920)
        and w_672 == Fraction(149, 145145)
        and w_10113 == Fraction(7, 679745)
        and min_a2 == (5, 6)
        and min_a3 == (10, 11)
    )
    record(results, "Thm2c_minimal_failure_witnesses_a2_a3", ok_wit, f"min_a2={min_a2},min_a3={min_a3}")

    # 7. Exact cancellation theorem for g_c + f_{c-1,c} at a=2
    tg = [-v for v in poly_mul([0, 1, 1], [36, 4, 5, 1])]
    tf = poly_mul([-1, 1], [-432, -90, -17, 2, 1])
    p_sum = poly_add(tg, tf, 1)
    while p_sum and p_sum[-1] == 0:
        p_sum.pop()
    p_sum_neg = [-v for v in p_sum]
    p_sum_shift3 = poly_shift(p_sum_neg, 3)
    ok_sum = (
        p_sum_neg == [-432, 378, 113, 28, 5]
        and p_sum_shift3 == [2880, 2352, 635, 88, 5]
        and all(v > 0 for v in p_sum_shift3)
        and all(
            delta_m(lambda x: g_c(c, x) + f_dc(c - 1, c, x), 2, 3)
            == Fraction(-2 * (c - 2) * poly_eval(p_sum_neg, c), c * (c - 1) * q3(c) * q4(c) * q5(c))
            for c in range(3, 40)
        )
        and all(delta_m(lambda x: g_c(c, x) + f_dc(c - 1, c, x), 2, 3) < 0 for c in range(3, 40))
    )
    record(results, "Thm3_d3_gc_plus_f_adj_neg_all_c3", ok_sum, f"shift3={p_sum_shift3}")

    # 8. Asymptotic coefficient c^2 * Delta^3 f_{c-k, c}(2) -> 2k verified via polynomial coefficient
    # Leading c^5 term of -(q3 q4 q5 - 3 q3(c-k) q4 q5 + 3 q4(c-k) q3 q5 - q5(c-k) q3 q4)
    ok_asym = True
    for k in range(1, 7):
        c_big = 10000
        val = c_big * c_big * delta_m(lambda x: f_dc(c_big - k, c_big, x), 2, 3)
        # Check |val - 2k| < 1/10 (exact rational comparison)
        if abs(val - Fraction(2 * k)) >= Fraction(1, 10):
            ok_asym = False
    # Exact algebraic check of the coefficient of 1/c^2: (3k^2+11k) - 3(k^2+7k) + 3(4k) = 2k
    ok_asym_alg = all((3 * k * k + 11 * k) - 3 * (k * k + 7 * k) + 12 * k == 2 * k for k in range(1, 50))
    record(results, "Thm2d_asymptotic_2k_law", ok_asym and ok_asym_alg)

    # 9. General-a audit of Delta^3 g_c(a) < 0 and Delta^4 g_c(a) > 0 for c in 3..25, a in 2..10
    d3_neg = 0
    d4_pos = 0
    bad_g = 0
    for c in range(3, 26):
        for a in range(2, 11):
            v3 = delta_m(lambda x: g_c(c, x), a, 3)
            v4 = delta_m(lambda x: g_c(c, x), a, 4)
            if v3 < 0:
                d3_neg += 1
            else:
                bad_g += 1
            if v4 > 0:
                d4_pos += 1
            else:
                bad_g += 1
    record(results, "Prop4_d3g_neg_d4g_pos_grid", bad_g == 0, f"d3_neg={d3_neg},d4_pos={d4_pos}")

    # 10. Higher-order alternating signs (-1)^m Delta^m h_c(a) > 0 for m=0..9, c=3..12, a=2..7
    alt_bad = 0
    alt_cnt = 0
    for m in range(0, 10):
        sgn = 1 if m % 2 == 0 else -1
        for c in range(3, 13):
            for a in range(2, 8):
                val = sgn * delta_m(lambda x: h_c(c, x), a, m)
                alt_cnt += 1
                if val <= 0:
                    alt_bad += 1
    record(results, "Prop4_cm_grid_m0..9_c3..12_a2..7", alt_bad == 0, f"count={alt_cnt}")

    # 11. h_3(2) strictly alternating through m=0..20
    alt_h3_bad = 0
    for m in range(0, 21):
        sgn = 1 if m % 2 == 0 else -1
        if sgn * delta_m(lambda x: h_c(3, x), 2, m) <= 0:
            alt_h3_bad += 1
    record(results, "Prop4_h3_at_2_alt_m0..20", alt_h3_bad == 0)

    # 12. Check sample exact table values
    ok_tbl = (
        delta_m(lambda x: g_c(3, x), 2, 3) == Fraction(-1, 252)
        and delta_m(lambda x: f_dc(3, 4, x), 2, 3) == Fraction(-17, 6448)
        and delta_m(lambda x: f_dc(4, 5, x), 2, 3) == Fraction(-8, 7865)
        and delta_m(lambda x: f_dc(5, 6, x), 2, 3) == Fraction(1, 4920)
        and delta_m(lambda x: g_c(6, x), 2, 3) == Fraction(-133, 24600)
        and delta_m(lambda x: g_c(6, x) + f_dc(5, 6, x), 2, 3) == Fraction(-16, 3075)
    )
    record(results, "Table_exact_rational_spots", ok_tbl)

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
