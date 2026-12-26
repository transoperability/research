#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-43046721 (3^16) Quintic Perturbation Law, One-Line Excess-5 Quintic
  Cancellation, and Resolution of v_3(y_100969) = 15 in the Odd-Cycle
  Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact Hensel coefficients S_2..S_19 in Z[1/2] and their mod-43046721
     contributions T_k = 3^(k-1) * S_k / 2 (mod 43046721), confirming
     T_16..T_19 vanish modulo 43046721 (v_3 = 16, 18, 19, 18) (18 checks).
  2. Exact mod-43046721 quintic perturbation law (first active quintic term!):
       y(s) == gamma(s) + 27 * d(s) (mod 43046721)
       d(s) == Q_1594323 * gamma^(-1) - 27*2^(-1) * Q_59049^2 * gamma^(-3)
               + 729*2^(-1) * Q_2187^3 * gamma^(-5)
               + 50*19683 * Q_81^4 * gamma^(-7)
               + 2*531441 * Q_3^5 * gamma^(-9) (mod 1594323)
     Checks Q_59049^2 mod 59049, Q_2187^3 mod 2187, Q_81^4 mod 81, Q_3^5 mod 3,
     exact match against direct mod-43046721 Hensel extraction (0 <= k < 120,
     0 mismatches), and confirms dropping the quintic term produces 47 mismatches
     (first at k=10) (6 checks).
  3. Lifted Granville-Lucas inverse-power helpers (ginv5_mod2187, ginv7_mod81,
     ginv9_mod3) verified against direct power-series inversion (0 <= k < 120),
     plus Theorem 2 (one-line excess-5 quintic cancellation t_5(9r+7) == 0 mod 3
     across 0 <= r < 200) (4 checks).
  4. Checkpointed fast Granville-Lucas mod-43046721 evaluation across:
       (a) base block m = 122 (k = 366, 367, 368) (1 check);
       (b) 13 d_3 = 1 blocks unresolved at 3^15 (q' = 81*t + 46, incl. t = 0
           q' = 46 k = 100,969 resolving to y_100969 == 2*14348907, v_3 = 15)
           (13 checks);
       (c) 8 d_3 = 2 sub-branch blocks unresolved at 3^15 (q' = 243*t + 154,
           up to k = 14,154,631), all resolving at v_3 = 15 (8 checks).
Grand total: 18 + 6 + 4 + 1 + 13 + 8 = 50/50 exact checks.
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


def ginv5_mod2187(k, pref6561):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 6561, pref6561, 8)
    num = (c * ((2 * k + 1) % 6561) * ((2 * k + 3) % 6561)) % 6561
    val = (num // 3) % 2187
    return (pow(-pow(8, -1, 2187), k, 2187) * val) % 2187


def ginv7_mod81(k, pref243):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 243, pref243, 5)
    num = (c * ((2 * k + 1) % 243) * ((2 * k + 3) % 243) * ((2 * k + 5) % 243)) % 243
    val = (num // 3) % 81
    return (pow(-pow(8, -1, 81), k, 81) * val * pow(5, -1, 81)) % 81


def ginv9_mod3(k):
    if k < 0 or k % 9 != 0:
        return 0
    return b_mod3(k // 9)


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
    MOD = 43046721    # 3^16
    MOD_D = 1594323   # 3^13
    MOD_Q = 59049     # 3^10
    MOD_C = 2187      # 3^7
    MOD_4 = 81        # 3^4
    MOD_5 = 3         # 3^1

    # Section 1: Exact S_2..S_19 mod 43046721 (18 checks)
    S = compute_exact_S(20)
    expected_T = {
        2: (32285034, 3),
        3: (16142598, 3),
        4: (24212628, 3),
        5: (6745275, 4),
        6: (22524642, 6),
        7: (395847, 7),
        8: (16319394, 7),
        9: (11002797, 9),
        10: (29878794, 10),
        11: (5314410, 12),
        12: (14880348, 12),
        13: (30292137, 13),
        14: (27103491, 13),
        15: (23914845, 14),
        16: (0, 16),
        17: (0, 18),
        18: (0, 19),
        19: (0, 18),
    }
    for k in range(2, 20):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        exp_t, exp_v = expected_T[k]
        check(tk == exp_t and vk == exp_v, f"T_{k} mod 43046721", counts)
    print("Section 1 PASS: T_2..T_19 mod 43046721 verified (18 checks); T_16..T_19 == 0.")

    # Section 2: Quintic perturbation law mod 43046721 (6 checks)
    Q_list = [
        0, 0, 597871, 298937, 448382, 922074, 417123, 804492,
        302211, 1000917, 553311, 98415, 275562, 1358127, 1299078, 1240029,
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
    Q_5 = poly_mul_dict(
        {k: v % MOD_5 for k, v in Q_4.items()},
        {k: v % MOD_5 for k, v in Q_dict.items()},
        MOD_5,
    )

    expected_Q_sq = {
        4: 35983, 5: 58126, 6: 26072, 7: 10460, 8: 51337, 9: 33684,
        10: 19422, 11: 13365, 12: 15957, 13: 49329, 14: 24057, 15: 19683, 16: 26244,
    }
    expected_Q_cb = {
        6: 1243, 7: 1950, 8: 1395, 9: 158, 10: 486, 11: 519,
        12: 1556, 13: 1557, 14: 1674, 15: 216, 16: 1215, 17: 729,
    }
    expected_Q_4 = {
        8: 37, 9: 80, 10: 77, 11: 5, 12: 46, 13: 7,
        14: 59, 15: 46, 16: 61, 17: 12, 18: 27, 19: 27,
    }
    expected_Q_5 = {
        10: 1, 11: 1, 12: 2, 13: 1, 15: 1, 17: 1, 18: 1, 19: 1, 20: 2,
    }
    check(Q_sq == expected_Q_sq, "Q_59049^2 mod 59049", counts)
    check(Q_cb == expected_Q_cb, "Q_2187^3 mod 2187", counts)
    check(Q_4 == expected_Q_4, "Q_81^4 mod 81", counts)
    check(Q_5 == expected_Q_5, "Q_3^5 mod 3", counts)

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

    inv_g3 = poly_mul_trunc(poly_mul_trunc(inv_g, inv_g, MOD_Q), inv_g, MOD_Q)
    inv_g5 = poly_mul_trunc(poly_mul_trunc(inv_g3, inv_g, MOD_C), inv_g, MOD_C)
    inv_g7 = poly_mul_trunc(poly_mul_trunc(inv_g5, inv_g, MOD_4), inv_g, MOD_4)
    inv_g9 = poly_mul_trunc(poly_mul_trunc(inv_g7, inv_g, MOD_5), inv_g, MOD_5)

    Q_arr = Q_list + [0] * (L - len(Q_list))
    t1_arr = poly_mul_trunc(Q_arr, inv_g, MOD_D)
    t2_arr = poly_mul_trunc([Q_sq.get(i, 0) for i in range(L)], inv_g3, MOD_Q)
    t3_arr = poly_mul_trunc([Q_cb.get(i, 0) for i in range(L)], inv_g5, MOD_C)
    t4_arr = poly_mul_trunc([Q_4.get(i, 0) for i in range(L)], inv_g7, MOD_4)
    t5_arr = poly_mul_trunc([Q_5.get(i, 0) for i in range(L)], inv_g9, MOD_5)
    inv2_d = pow(2, -1, MOD_D)
    d_with = [
        (
            t1_arr[k]
            - 27 * inv2_d * t2_arr[k]
            + 729 * inv2_d * t3_arr[k]
            + 50 * 19683 * t4_arr[k]
            + 2 * 531441 * t5_arr[k]
        )
        % MOD_D
        for k in range(L)
    ]
    d_without = [
        (
            t1_arr[k]
            - 27 * inv2_d * t2_arr[k]
            + 729 * inv2_d * t3_arr[k]
            + 50 * 19683 * t4_arr[k]
        )
        % MOD_D
        for k in range(L)
    ]
    y_with = [(gamma[k] + 27 * d_with[k]) % MOD for k in range(L)]
    y_without = [(gamma[k] + 27 * d_without[k]) % MOD for k in range(L)]
    mm_without = [k for k in range(L) if y_without[k] != y_exact[k]]
    check(y_with == y_exact, "quintic law vs direct Hensel 0<=k<120", counts)
    check(
        len(mm_without) == 47 and mm_without[0] == 10,
        "quintic omission yields 47 mismatches (first k=10)",
        counts,
    )
    print("Section 2 PASS: Quintic law 0/120 mismatches; dropping quintic gives 47/120 (first k=10).")

    # Section 3: Lifted inverse-power helpers + Theorem 2 (4 checks)
    pref_d = build_unit_fact_prefix(MOD_D)
    pref_q = [x % MOD_Q for x in pref_d[:MOD_Q + 1]]
    pref_6561 = [x % 6561 for x in pref_d[:6562]]
    pref_243 = [x % 243 for x in pref_d[:244]]

    check(
        all(inv_g5[k] == ginv5_mod2187(k, pref_6561) for k in range(L)),
        "ginv5_mod2187 vs series 0<=k<120",
        counts,
    )
    check(
        all(inv_g7[k] == ginv7_mod81(k, pref_243) for k in range(L)),
        "ginv7_mod81 vs series 0<=k<120",
        counts,
    )
    check(
        all(inv_g9[k] == ginv9_mod3(k) for k in range(L)),
        "ginv9_mod3 vs series 0<=k<120",
        counts,
    )
    t5_nz = sum(
        1
        for r in range(200)
        if sum(c * ginv9_mod3(9 * r + 7 - j) for j, c in Q_5.items() if 9 * r + 7 >= j) % 3 != 0
    )
    check(t5_nz == 0, "excess-5 quintic cancellation 0<=r<200", counts)
    print("Section 3 PASS: helpers 0/120 each; excess-5 quintic cancellation t_5(9r+7)==0 (0<=r<200).")

    # Section 4: Checkpointed unit factorial mod 43046721 (step = 59049, 729 blocks)
    STEP = 59049
    N_BLOCKS = MOD // STEP
    block_prod = [1] * (N_BLOCKS + 1)
    acc = 1
    for b in range(N_BLOCKS):
        start = b * STEP
        for j in range(1, STEP):
            if j % 3 != 0:
                acc = (acc * (start + j)) % MOD
        block_prod[b + 1] = acc

    def unit_fact_upto_mod(r):
        b, rem = divmod(r, STEP)
        res = block_prod[b]
        base = b * STEP
        for j in range(1, rem + 1):
            if j % 3 != 0:
                res = (res * (base + j)) % MOD
        return res

    def u3_fact_mod_hi(n):
        res = 1
        while n > 0:
            q, r = divmod(n, MOD)
            if q & 1:
                res = (MOD - res) % MOD
            res = (res * unit_fact_upto_mod(r)) % MOD
            n //= 3
        return res

    def gamma_exact_mod_hi(k):
        if k == 0:
            return 1
        denom = 2 * k - 1
        t = v3(denom)
        if t == 0:
            e = v3_fact(2 * k) - 2 * v3_fact(k)
            if e >= 16:
                c = 0
            else:
                un = u3_fact_mod_hi(2 * k)
                ud = u3_fact_mod_hi(k)
                iu = pow(ud, -1, MOD)
                c = (pow(3, e, MOD) * un * iu * iu) % MOD
            return (
                (1 if (k - 1) % 2 == 0 else -1)
                * pow(pow(8, -1, MOD), k, MOD)
                * c
                * pow(denom, -1, MOD)
            ) % MOD
        e_c = v3_fact(2 * k) - 2 * v3_fact(k)
        un = u3_fact_mod_hi(2 * k)
        ud = u3_fact_mod_hi(k)
        iu = pow(ud, -1, MOD)
        return (
            (1 if (k - 1) % 2 == 0 else -1)
            * pow(3, e_c - t, MOD)
            * pow(pow(8, -1, MOD), k, MOD)
            * ((un * iu * iu) % MOD)
            * pow(denom // (3 ** t), -1, MOD)
        ) % MOD

    def eval_y_43046721(k):
        g = gamma_exact_mod_hi(k)
        t1 = sum(c * ginv1_mod(k - j, MOD_D, pref_d, 13) for j, c in Q_dict.items() if k >= j) % MOD_D
        t2 = sum(c * ginv3_mod(k - j, MOD_Q, pref_q, 10) for j, c in Q_sq.items() if k >= j) % MOD_Q
        t3 = sum(c * ginv5_mod2187(k - j, pref_6561) for j, c in Q_cb.items() if k >= j) % MOD_C
        t4 = sum(c * ginv7_mod81(k - j, pref_243) for j, c in Q_4.items() if k >= j) % MOD_4
        t5 = sum(c * ginv9_mod3(k - j) for j, c in Q_5.items() if k >= j) % MOD_5
        d = (
            t1
            - 27 * inv2_d * t2
            + 729 * inv2_d * t3
            + 50 * 19683 * t4
            + 2 * 531441 * t5
        ) % MOD_D
        return (g + 27 * d) % MOD

    # Section 4a: Base block m = 122 (1 check)
    y_base = [eval_y_43046721(366), eval_y_43046721(367), eval_y_43046721(368)]
    check(
        y_base == [42886071, 40108851, 13496679]
        and [x % 14348907 for x in y_base] == [14188257, 11411037, 13496679],
        "base block m=122 triple mod 43046721",
        counts,
    )
    print(f"Section 4a PASS: m=122 triple mod 43046721 = {y_base}.")

    # Section 4b: 13 d_3 = 1 blocks unresolved at 3^15, resolving q'=46!
    expected_d1 = {
        0: 2, 13: 1, 14: 1, 15: 1, 16: 2, 17: 2, 18: 2,
        22: 2, 23: 2, 24: 2, 25: 1, 26: 1, 27: 2,
    }
    for t, mult in expected_d1.items():
        qp = 81 * t + 46
        k = 3 * (729 * qp + 122) + 1
        check(eval_y_43046721(k) == mult * 14348907, f"d3=1 t={t} q'={qp} k={k}", counts)
    print("Section 4b PASS: 13 d_3=1 blocks resolved at v_3=15, incl. q'=46 (y_100969 == 2*14348907).")

    # Section 4c: 8 d_3 = 2 sub-branch blocks unresolved at 3^15
    expected_d2 = {
        13: 1, 14: 2, 16: 2, 17: 1,
        22: 2, 23: 1, 25: 1, 26: 2,
    }
    for t, mult in expected_d2.items():
        qp = 243 * t + 154
        k = 3 * (729 * qp + 122) + 1
        check(eval_y_43046721(k) == mult * 14348907, f"d3=2 s=9t+5 t={t} q'={qp} k={k}", counts)
    print("Section 4c PASS: 8 d_3=2 blocks (up to k=14,154,631) resolved at v_3=15.")
    print(f"TOTAL: {counts[0]}/{counts[1]} PASS")


if __name__ == "__main__":
    main()
