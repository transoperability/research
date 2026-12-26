#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-1594323 (3^13) Quartic Perturbation Law, Identical Excess-5 Quartic
  Cancellation, and the Seven-Level Excess-5 Valuation Cascade of the
  Odd-Cycle Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_16 in Z[1/2] and their mod-1594323
     contributions T_k = 3^(k-1) * S_k / 2 (mod 1594323), confirming that S_11
     and S_12 both turn nonzero (T_11 == T_12 == 531441 mod 1594323, v_3 = 12)
     while T_13..T_16 vanish modulo 1594323 (v_3 = 13, 13, 14, 16) (15 checks).
  2. Exact mod-1594323 quartic perturbation law (first active quartic term!):
       y(s) == gamma(s) + 27 * d(s) (mod 1594323)
       d(s) == Q_59049 * gamma^(-1) - 27*2^(-1) * Q_2187^2 * gamma^(-3)
               + 729*2^(-1) * Q_81^3 * gamma^(-5)
               + 2*19683 * Q_3^4 * gamma^(-7) (mod 59049)
     Checks Q_2187^2 mod 2187, Q_81^3 mod 81, Q_3^4 mod 3, exact match against
     direct mod-1594323 Hensel extraction across 0 <= k < 120 (0 mismatches),
     and confirms dropping the quartic term produces 35 mismatches (first at k=8)
     (5 checks).
  3. Identical Excess-5 Quartic Cancellation (Theorem 2): verifies
     t_4(9r + 7) == 0 (mod 3) across 0 <= r < 200 (1 check).
  4. Fast Granville-Lucas mod-1594323 evaluation across:
       (a) base block m = 122 (k = 366, 367, 368) (1 check);
       (b) 18 quintuply-vanishing d_3 = 1 blocks q' = 81*t + 46 (0 <= t < 18,
           up to k = 3,112,468), all vanishing to v_3 >= 13 (18 checks);
       (c) 12 blocks of the d_3 = 2 sub-branches q' = 243*t + 154 and
           q' = 243*t + 235 (0 <= t < 6 each, up to k = 3,171,517), confirming
           y == 2*531441*b_{t//3}*[t%3==0] and y == 531441*b_{t//3}*[t%3==0]
           respectively (12 checks).
       (d) non-locking t == 0 (mod 3) witnesses t = 6 (first such t, b_2 = 0)
           and t = 18 (b_6 = 0) on both sub-branches q' = 243*t + 154 and
           q' = 243*t + 235, all vanishing mod 1594323 (4 checks).
Grand total: 15 + 5 + 1 + 1 + 18 + 12 + 4 = 56/56 exact checks.
"""
from fractions import Fraction
import sys


def check(cond, label, counts):
    counts[1] += 1
    if cond:
        counts[0] += 1
    else:
        print("FAIL:", label)
        sys.exit(1)


def v3(n):
    if n == 0:
        return 10**9
    n = abs(n)
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def v3_fact(n):
    s = 0
    while n > 0:
        n //= 3
        s += n
    return s


def b_mod3(m):
    if m < 0:
        return 0
    res = 1
    while m > 0:
        d = m % 3
        if d == 2:
            return 0
        if d == 1:
            res = (res * 2) % 3
        m //= 3
    return res


def build_unit_fact_prefix(mod):
    pref = [1] * (mod + 1)
    acc = 1
    for j in range(1, mod + 1):
        if j % 3 != 0:
            acc = (acc * j) % mod
        pref[j] = acc
    return pref


def u3_fact_mod(n, mod, pref):
    res = 1
    while n > 0:
        q, r = divmod(n, mod)
        if q & 1:
            res = (mod - res) % mod
        res = (res * pref[r]) % mod
        n //= 3
    return res


def comb_2k_k_mod(k, mod, pref, max_e):
    if k < 0:
        return 0
    e = v3_fact(2 * k) - 2 * v3_fact(k)
    if e >= max_e:
        return 0
    u_num = u3_fact_mod(2 * k, mod, pref)
    u_den = u3_fact_mod(k, mod, pref)
    inv_den = pow(u_den, -1, mod)
    return (pow(3, e, mod) * u_num * inv_den * inv_den) % mod


def ginv1_mod(k, mod, pref, max_e):
    return (pow(-pow(8, -1, mod), k, mod) * comb_2k_k_mod(k, mod, pref, max_e)) % mod


def ginv3_mod(k, mod, pref, max_e):
    return (
        pow(-pow(8, -1, mod), k, mod)
        * ((2 * k + 1) % mod)
        * comb_2k_k_mod(k, mod, pref, max_e)
    ) % mod


def ginv5_mod81(k, pref243):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 243, pref243, 5)
    num = (c * ((2 * k + 1) % 243) * ((2 * k + 3) % 243)) % 243
    val = (num // 3) % 81
    return (pow(-pow(8, -1, 81), k, 81) * val) % 81


def ginv7_mod3(k, pref9):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 9, pref9, 2)
    num = (c * ((2 * k + 1) % 9) * ((2 * k + 3) % 9) * ((2 * k + 5) % 9)) % 9
    val = (num // 3) % 3
    return (val * 2) % 3


def gamma_exact_mod(k, mod, pref_hi, max_e):
    if k == 0:
        return 1
    denom = 2 * k - 1
    t = v3(denom)
    if t == 0:
        c = comb_2k_k_mod(k, mod, pref_hi, max_e)
        inv_d = pow(denom, -1, mod)
        sgn = 1 if (k - 1) % 2 == 0 else -1
        return (sgn * pow(pow(8, -1, mod), k, mod) * c * inv_d) % mod
    e_c = v3_fact(2 * k) - 2 * v3_fact(k)
    u_num = u3_fact_mod(2 * k, mod, pref_hi)
    u_den = u3_fact_mod(k, mod, pref_hi)
    inv_u = pow(u_den, -1, mod)
    c_unit = (u_num * inv_u * inv_u) % mod
    inv_du = pow(denom // (3 ** t), -1, mod)
    sgn = 1 if (k - 1) % 2 == 0 else -1
    return (
        sgn
        * pow(3, e_c - t, mod)
        * pow(pow(8, -1, mod), k, mod)
        * c_unit
        * inv_du
    ) % mod


def compute_exact_S(length):
    p0 = [Fraction(0)] * length
    r0 = [Fraction(0)] * length
    P = [Fraction(20)] + [Fraction(0)] * (length - 1)
    R = [Fraction(4)] + [Fraction(0)] * (length - 1)
    c3 = {1: Fraction(4)}
    c2 = {1: Fraction(16), 2: Fraction(2)}
    c1 = {2: Fraction(-4), 3: Fraction(-4)}
    c0 = {4: Fraction(1)}
    for k in range(1, length):
        rhs0 = c0.get(k, Fraction(0)) - sum(r0[i] * R[k - i] for i in range(1, k))
        r0[k] = rhs0 / 4
        rhs1 = c1.get(k, Fraction(0)) - sum(
            p0[i] * R[k - i] - r0[i] * P[k - i] for i in range(1, k)
        )
        p0[k] = (rhs1 + 20 * r0[k]) / 4
        P[k] = p0[k] - c3.get(k, Fraction(0))
        rhs2 = c2.get(k, Fraction(0)) + sum(p0[i] * P[k - i] for i in range(1, k))
        R[k] = rhs2 - r0[k] + 20 * p0[k]
    rho = [Fraction(2)] + [Fraction(0)] * (length - 1)
    for k in range(1, length):
        s = sum(rho[i] * rho[k - i] for i in range(1, k))
        rho[k] = (R[k] - s) / 4
    return [(P[k] + 2 * rho[k]) / 4 for k in range(length)]


def compute_hensel_y_mod(length, mod):
    inv2 = pow(2, -1, mod)
    inv4 = pow(4, -1, mod)
    p0 = [0] * length
    r0 = [0] * length
    P = [20 % mod] + [0] * (length - 1)
    R = [4 % mod] + [0] * (length - 1)
    c3 = {1: 4}
    c2 = {1: 16, 2: 2}
    c1 = {2: -4, 3: -4}
    c0 = {4: 1}
    for k in range(1, length):
        rhs0 = (c0.get(k, 0) - sum(r0[i] * R[k - i] for i in range(1, k))) % mod
        r0[k] = (rhs0 * inv4) % mod
        rhs1 = (
            c1.get(k, 0)
            - sum(p0[i] * R[k - i] - r0[i] * P[k - i] for i in range(1, k))
        ) % mod
        p0[k] = ((rhs1 + 20 * r0[k]) * inv4) % mod
        P[k] = (p0[k] - c3.get(k, 0)) % mod
        rhs2 = (c2.get(k, 0) + sum(p0[i] * P[k - i] for i in range(1, k))) % mod
        R[k] = (rhs2 - r0[k] + 20 * p0[k]) % mod
    rho = [2 % mod] + [0] * (length - 1)
    for k in range(1, length):
        s = sum(rho[i] * rho[k - i] for i in range(1, k)) % mod
        rho[k] = ((R[k] - s) * inv4) % mod
    S = [((P[k] + 2 * rho[k]) * inv4) % mod for k in range(length)]
    y2 = [1] + [((S[k] * pow(3, k - 1, mod) * inv2) % mod) for k in range(1, length)]
    y = [1] + [0] * (length - 1)
    for k in range(1, length):
        s = sum(y[i] * y[k - i] for i in range(1, k)) % mod
        y[k] = ((y2[k] - s) * inv2) % mod
    return y


def poly_mul_dict(a, b, mod):
    res = {}
    for i, ai in a.items():
        if ai == 0:
            continue
        for j, bj in b.items():
            if bj == 0:
                continue
            res[i + j] = (res.get(i + j, 0) + ai * bj) % mod
    return {k: v for k, v in res.items() if v != 0}


def main():
    counts = [0, 0]
    MOD = 1594323  # 3^13
    MOD_D = 59049  # 3^10
    MOD_Q = 2187   # 3^7
    MOD_C = 81     # 3^4
    MOD_4 = 3      # 3^1

    # Section 1: Exact S_2..S_16 and mod-1594323 activation (15 checks)
    S = compute_exact_S(17)
    expected_T = {
        2: (398574, 3),
        3: (199368, 3),
        4: (297783, 3),
        5: (367983, 4),
        6: (204120, 6),
        7: (395847, 7),
        8: (376164, 7),
        9: (1436859, 9),
        10: (1180980, 10),
        11: (531441, 12),
        12: (531441, 12),
        13: (0, 13),
        14: (0, 13),
        15: (0, 14),
        16: (0, 16),
    }
    for k in range(2, 17):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        exp_t, exp_v = expected_T[k]
        check(tk == exp_t and vk == exp_v, f"T_{k} mod 1594323", counts)
    print("Section 1 PASS: T_2..T_16 mod 1594323 verified (15 checks); T_11=T_12=531441 active.")

    # Section 2: Quartic perturbation law mod 1594323 vs direct Hensel (5 checks)
    Q_list = [
        0, 0, 7381, 3692, 35039, 36339, 3780, 36855, 6966, 56133,
        21870, 39366, 39366,
    ]
    Q_dict = {i: v for i, v in enumerate(Q_list) if v != 0}
    Q_sq = poly_mul_dict(Q_dict, Q_dict, MOD_Q)
    Q_sq_c = poly_mul_dict(
        {k: v % MOD_C for k, v in Q_dict.items()},
        {k: v % MOD_C for k, v in Q_dict.items()},
        MOD_C,
    )
    Q_cb = poly_mul_dict(Q_sq_c, {k: v % MOD_C for k, v in Q_dict.items()}, MOD_C)
    Q_sq_4 = poly_mul_dict(
        {k: v % MOD_4 for k, v in Q_dict.items()},
        {k: v % MOD_4 for k, v in Q_dict.items()},
        MOD_4,
    )
    Q_4 = poly_mul_dict(Q_sq_4, Q_sq_4, MOD_4)

    expected_Q_sq = {
        4: 991, 5: 1264, 6: 2015, 7: 1712, 8: 1036,
        9: 879, 10: 1926, 11: 243, 12: 648, 13: 1215,
    }
    expected_Q_cb = {
        6: 28, 7: 6, 8: 18, 9: 77, 11: 33,
        12: 17, 13: 18, 14: 54, 15: 54,
    }
    expected_Q_4 = {
        8: 1, 9: 2, 10: 2, 11: 2, 12: 1,
        13: 1, 14: 2, 15: 1, 16: 1,
    }
    check(Q_sq == expected_Q_sq, "Q_2187^2 mod 2187", counts)
    check(Q_cb == expected_Q_cb, "Q_81^3 mod 81", counts)
    check(Q_4 == expected_Q_4, "Q_3^4 mod 3", counts)

    L = 120
    y_exact = compute_hensel_y_mod(L, MOD)
    gamma = [1] + [0] * (L - 1)
    inv2 = pow(2, -1, MOD)
    for k in range(1, L):
        s = sum(gamma[i] * gamma[k - i] for i in range(1, k)) % MOD
        gamma[k] = (((inv2 if k == 1 else 0) - s) * inv2) % MOD

    inv_g = [1] + [0] * (L - 1)
    for k in range(1, L):
        inv_g[k] = (-sum(gamma[i] * inv_g[k - i] for i in range(1, k + 1))) % MOD_D

    def poly_mul_trunc(a, b, mod):
        c = [0] * L
        for i, ai in enumerate(a):
            if ai == 0:
                continue
            for j, bj in enumerate(b):
                if i + j >= L:
                    break
                if bj:
                    c[i + j] = (c[i + j] + ai * bj) % mod
        return c

    inv_g2 = poly_mul_trunc(inv_g, inv_g, MOD_Q)
    inv_g3 = poly_mul_trunc(inv_g2, inv_g, MOD_Q)
    inv_g4 = poly_mul_trunc(inv_g3, inv_g, MOD_C)
    inv_g5 = poly_mul_trunc(inv_g4, inv_g, MOD_C)
    inv_g6 = poly_mul_trunc(inv_g5, inv_g, MOD_4)
    inv_g7 = poly_mul_trunc(inv_g6, inv_g, MOD_4)

    Q_arr = Q_list + [0] * (L - len(Q_list))
    Q_sq_arr = [Q_sq.get(i, 0) for i in range(L)]
    Q_cb_arr = [Q_cb.get(i, 0) for i in range(L)]
    Q_4_arr = [Q_4.get(i, 0) for i in range(L)]

    t1_arr = poly_mul_trunc(Q_arr, inv_g, MOD_D)
    t2_arr = poly_mul_trunc(Q_sq_arr, inv_g3, MOD_Q)
    t3_arr = poly_mul_trunc(Q_cb_arr, inv_g5, MOD_C)
    t4_arr = poly_mul_trunc(Q_4_arr, inv_g7, MOD_4)
    inv2_d = pow(2, -1, MOD_D)
    d_with = [
        (t1_arr[k] - 27 * inv2_d * t2_arr[k] + 729 * inv2_d * t3_arr[k] + 2 * 19683 * t4_arr[k]) % MOD_D
        for k in range(L)
    ]
    d_without = [
        (t1_arr[k] - 27 * inv2_d * t2_arr[k] + 729 * inv2_d * t3_arr[k]) % MOD_D
        for k in range(L)
    ]
    y_with = [(gamma[k] + 27 * d_with[k]) % MOD for k in range(L)]
    y_without = [(gamma[k] + 27 * d_without[k]) % MOD for k in range(L)]
    mm_without = [k for k in range(L) if y_without[k] != y_exact[k]]
    check(y_with == y_exact, "quartic law vs direct Hensel 0<=k<120", counts)
    check(len(mm_without) == 35 and mm_without[0] == 8, "quartic omission yields 35 mismatches (first k=8)", counts)
    print("Section 2 PASS: Quartic law 0/120 mismatches; dropping quartic term gives 35/120 (first k=8).")

    # Section 3: Identical Excess-5 Quartic Cancellation (1 check)
    pref_hi = build_unit_fact_prefix(MOD)
    pref_d = [x % MOD_D for x in pref_hi[:MOD_D + 1]]
    pref_q = [x % MOD_Q for x in pref_hi[:MOD_Q + 1]]
    pref_243 = [x % 243 for x in pref_hi[:244]]
    pref_9 = [x % 9 for x in pref_hi[:10]]

    t4_nonzero = 0
    for r in range(200):
        k = 9 * r + 7
        t4_val = sum(
            coeff * ginv7_mod3(k - j, pref_9) for j, coeff in Q_4.items() if k >= j
        ) % MOD_4
        if t4_val != 0:
            t4_nonzero += 1
    check(t4_nonzero == 0, "quartic excess-5 cancellation 0<=r<200", counts)
    print("Section 3 PASS: Excess-5 quartic cancellation t_4(9r+7) == 0 (mod 3) for all 0<=r<200.")

    # Section 4a: Base block m = 122 triple mod 1594323 (1 check)
    def eval_y_1594323(k):
        g = gamma_exact_mod(k, MOD, pref_hi, 13)
        t1 = sum(
            coeff * ginv1_mod(k - j, MOD_D, pref_d, 10)
            for j, coeff in Q_dict.items()
            if k >= j
        ) % MOD_D
        t2 = sum(
            coeff * ginv3_mod(k - j, MOD_Q, pref_q, 7)
            for j, coeff in Q_sq.items()
            if k >= j
        ) % MOD_Q
        t3 = sum(
            coeff * ginv5_mod81(k - j, pref_243)
            for j, coeff in Q_cb.items()
            if k >= j
        ) % MOD_C
        t4 = sum(
            coeff * ginv7_mod3(k - j, pref_9)
            for j, coeff in Q_4.items()
            if k >= j
        ) % MOD_4
        d = (t1 - 27 * inv2_d * t2 + 729 * inv2_d * t3 + 2 * 19683 * t4) % MOD_D
        return (g + 27 * d) % MOD

    y_base = [eval_y_1594323(366), eval_y_1594323(367), eval_y_1594323(368)]
    check(
        y_base == [1433673, 250776, 742095] and [x % 531441 for x in y_base] == [370791, 250776, 210654],
        "base block m=122 triple mod 1594323",
        counts,
    )
    print(f"Section 4a PASS: m=122 triple mod 1594323 = {y_base}.")

    # Section 4b: 18 quintuply-vanishing d_3 = 1 blocks q' = 81*t + 46 (0 <= t < 18)
    for t in range(18):
        qp = 81 * t + 46
        m = 729 * qp + 122
        k = 3 * m + 1
        y_val = eval_y_1594323(k)
        check(y_val == 0, f"d3=1 block t={t} q'={qp} k={k}", counts)
    print("Section 4b PASS: 18 d_3=1 blocks q'=81t+46 (up to k=3,112,468) vanish mod 1594323.")

    # Section 4c: 12 d_3=2 sub-branch blocks q' = 243*t + 154 and 243*t + 235
    for t in range(6):
        qp5 = 243 * t + 154
        k5 = 3 * (729 * qp5 + 122) + 1
        exp5 = (2 * 531441 * b_mod3(t // 3)) % MOD if (t % 3 == 0) else 0
        check(eval_y_1594323(k5) == exp5, f"s=9t+5 t={t} q'={qp5} k={k5}", counts)

        qp8 = 243 * t + 235
        k8 = 3 * (729 * qp8 + 122) + 1
        exp8 = (531441 * b_mod3(t // 3)) % MOD if (t % 3 == 0) else 0
        check(eval_y_1594323(k8) == exp8, f"s=9t+8 t={t} q'={qp8} k={k8}", counts)
    print("Section 4c PASS: 12 blocks q'=243t+154 / 243t+235 (up to k=3,171,517) verified.")

    # Section 4d: Non-locking t == 0 (mod 3) witnesses (t = 6, 18)
    for t in (6, 18):
        qp5 = 243 * t + 154
        k5 = 3 * (729 * qp5 + 122) + 1
        check(
            b_mod3(t // 3) == 0 and eval_y_1594323(k5) == 0,
            f"non-locking t={t} q'={qp5} k={k5}",
            counts,
        )
        qp8 = 243 * t + 235
        k8 = 3 * (729 * qp8 + 122) + 1
        check(
            b_mod3(t // 3) == 0 and eval_y_1594323(k8) == 0,
            f"non-locking t={t} q'={qp8} k={k8}",
            counts,
        )
    print("Section 4d PASS: Non-locking t=6 (b_2=0) and t=18 (b_6=0) vanish mod 1594323 on both sub-branches (4 checks).")
    print(f"TOTAL: {counts[0]}/{counts[1]} PASS")


if __name__ == "__main__":
    main()
