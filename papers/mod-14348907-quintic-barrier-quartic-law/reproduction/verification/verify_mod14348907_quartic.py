#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-14348907 (3^15) Quintic-Barrier Quartic Law, Seventh-Lift Persistence
  of q'=46, and the Nine-Level Excess-5 Valuation Cascade of the Odd-Cycle
  Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_18 in Z[1/2] and their mod-14348907
     contributions T_k = 3^(k-1) * S_k / 2 (mod 14348907), confirming that S_15
     activates (T_15 == 9565938 = 2*3^14 mod 14348907, v_3 = 14) while
     T_16..T_18 vanish modulo 14348907 (v_3 = 16, 18, 19) (17 checks).
  2. Exact mod-14348907 quartic perturbation law at the quintic barrier
     (27^5 = 3^15 == 0 mod 3^15):
       y(s) == gamma(s) + 27 * d(s) (mod 14348907)
       d(s) == Q_531441 * gamma^(-1) - 27*2^(-1) * Q_19683^2 * gamma^(-3)
               + 729*2^(-1) * Q_729^3 * gamma^(-5)
               + 23*19683 * Q_27^4 * gamma^(-7) (mod 531441)
     Checks Q_19683^2 mod 19683, Q_729^3 mod 729, Q_27^4 mod 27, exact match
     against direct mod-14348907 Hensel extraction across 0 <= k < 120
     (0 mismatches), and confirms reverting the quartic coefficient from 23
     to 5 yields 35 mismatches (first at k=8) (5 checks).
  3. Lifted Granville-Lucas inverse-power helpers ginv5_mod729 and ginv7_mod27
     verified against direct power-series inversion across 0 <= k < 80 (2 checks).
  4. Fast Granville-Lucas mod-14348907 evaluation across:
       (a) base block m = 122 (k = 366, 367, 368) (1 check);
       (b) 18 d_3 = 1 blocks unresolved at 3^14 (q' = 81*t + 46, t%9 not in {1,2,3},
           0 <= t < 27, up to k = 4,706,791), confirming
           y == 4782969 * b_{t//27} * w1(t%27) (mod 14348907) (18 checks);
       (c) 16 d_3 = 2 blocks unresolved at 3^14 (q' = 243*t + 154 and
           q' = 243*t + 235, t%9 in {4,5,7,8}, 0 <= t < 18, 8 blocks each,
           up to k = 9,548,809) (16 checks).
Grand total: 17 + 5 + 2 + 1 + 18 + 16 = 59/59 exact checks.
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


def ginv5_mod729(k, pref2187):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 2187, pref2187, 7)
    num = (c * ((2 * k + 1) % 2187) * ((2 * k + 3) % 2187)) % 2187
    val = (num // 3) % 729
    return (pow(-pow(8, -1, 729), k, 729) * val) % 729


def ginv7_mod27(k, pref81):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 81, pref81, 4)
    num = (c * ((2 * k + 1) % 81) * ((2 * k + 3) % 81) * ((2 * k + 5) % 81)) % 81
    val = (num // 3) % 27
    return (pow(-pow(8, -1, 27), k, 27) * val * pow(5, -1, 27)) % 27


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
    MOD = 14348907   # 3^15
    MOD_D = 531441   # 3^12
    MOD_Q = 19683    # 3^9
    MOD_C = 729      # 3^6
    MOD_4 = 27       # 3^3

    # Section 1: Exact S_2..S_18 and mod-14348907 activation (17 checks)
    S = compute_exact_S(19)
    expected_T = {
        2: (3587220, 3),
        3: (1793691, 3),
        4: (9863721, 3),
        5: (6745275, 4),
        6: (8175735, 6),
        7: (395847, 7),
        8: (1970487, 7),
        9: (11002797, 9),
        10: (1180980, 10),
        11: (5314410, 12),
        12: (531441, 12),
        13: (1594323, 13),
        14: (12754584, 13),
        15: (9565938, 14),
        16: (0, 16),
        17: (0, 18),
        18: (0, 19),
    }
    for k in range(2, 19):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        exp_t, exp_v = expected_T[k]
        check(tk == exp_t and vk == exp_v, f"T_{k} mod 14348907", counts)
    print("Section 1 PASS: T_2..T_18 mod 14348907 verified (17 checks); T_15=9565938 active.")

    # Section 2: Quartic law at the quintic barrier mod 14348907 (5 checks)
    Q_list = [
        0, 0, 66430, 298937, 448382, 390633, 417123, 273051,
        302211, 469476, 21870, 98415, 275562, 295245, 236196, 177147,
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
        4: 16300, 5: 18760, 6: 6389, 7: 10460, 8: 11971, 9: 14001,
        10: 19422, 11: 13365, 12: 15957, 13: 9963, 14: 4374, 16: 6561,
    }
    expected_Q_cb = {
        6: 514, 7: 492, 8: 666, 9: 158, 10: 486, 11: 519,
        12: 98, 13: 99, 14: 216, 15: 216, 16: 486,
    }
    expected_Q_4 = {
        8: 10, 9: 26, 10: 23, 11: 5, 12: 19,
        13: 7, 14: 5, 15: 19, 16: 7, 17: 12,
    }
    check(Q_sq == expected_Q_sq, "Q_19683^2 mod 19683", counts)
    check(Q_cb == expected_Q_cb, "Q_729^3 mod 729", counts)
    check(Q_4 == expected_Q_4, "Q_27^4 mod 27", counts)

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
        (t1_arr[k] - 27 * inv2_d * t2_arr[k] + 729 * inv2_d * t3_arr[k] + 23 * 19683 * t4_arr[k]) % MOD_D
        for k in range(L)
    ]
    d_old = [
        (t1_arr[k] - 27 * inv2_d * t2_arr[k] + 729 * inv2_d * t3_arr[k] + 5 * 19683 * t4_arr[k]) % MOD_D
        for k in range(L)
    ]
    y_with = [(gamma[k] + 27 * d_with[k]) % MOD for k in range(L)]
    y_old = [(gamma[k] + 27 * d_old[k]) % MOD for k in range(L)]
    mm_old = [k for k in range(L) if y_old[k] != y_exact[k]]
    check(y_with == y_exact, "mod-14348907 quartic law vs direct Hensel 0<=k<120", counts)
    check(len(mm_old) == 35 and mm_old[0] == 8, "mod-9 quartic coeff 5 yields 35 mismatches (first k=8)", counts)
    print("Section 2 PASS: Quartic law at quintic barrier 0/120 mismatches; old coeff 5 gives 35/120.")

    # Section 3: Verify ginv5_mod729 and ginv7_mod27 vs direct series (2 checks)
    pref_hi = build_unit_fact_prefix(MOD)
    pref_d = [x % MOD_D for x in pref_hi[:MOD_D + 1]]
    pref_q = [x % MOD_Q for x in pref_hi[:MOD_Q + 1]]
    pref_2187 = [x % 2187 for x in pref_hi[:2188]]
    pref_81 = [x % 81 for x in pref_hi[:82]]

    check(
        all(inv_g5[k] == ginv5_mod729(k, pref_2187) for k in range(80)),
        "ginv5_mod729 vs series 0<=k<80",
        counts,
    )
    check(
        all(inv_g7[k] == ginv7_mod27(k, pref_81) for k in range(80)),
        "ginv7_mod27 vs series 0<=k<80",
        counts,
    )
    print("Section 3 PASS: ginv5_mod729 and ginv7_mod27 match power-series inversion (0/80 each).")

    # Section 4a: Base block m = 122 triple mod 14348907 (1 check)
    def eval_y_14348907(k):
        g = gamma_exact_mod(k, MOD, pref_hi, 15)
        t1 = sum(
            coeff * ginv1_mod(k - j, MOD_D, pref_d, 12)
            for j, coeff in Q_dict.items()
            if k >= j
        ) % MOD_D
        t2 = sum(
            coeff * ginv3_mod(k - j, MOD_Q, pref_q, 9)
            for j, coeff in Q_sq.items()
            if k >= j
        ) % MOD_Q
        t3 = sum(
            coeff * ginv5_mod729(k - j, pref_2187)
            for j, coeff in Q_cb.items()
            if k >= j
        ) % MOD_C
        t4 = sum(
            coeff * ginv7_mod27(k - j, pref_81)
            for j, coeff in Q_4.items()
            if k >= j
        ) % MOD_4
        d = (t1 - 27 * inv2_d * t2 + 729 * inv2_d * t3 + 23 * 19683 * t4) % MOD_D
        return (g + 27 * d) % MOD

    y_base = [eval_y_14348907(366), eval_y_14348907(367), eval_y_14348907(368)]
    check(
        y_base == [14188257, 11411037, 13496679]
        and [x % 4782969 for x in y_base] == [4622319, 1845099, 3930741],
        "base block m=122 triple mod 14348907",
        counts,
    )
    print(f"Section 4a PASS: m=122 triple mod 14348907 = {y_base}.")

    # Section 4b: 18 d_3 = 1 blocks unresolved at 3^14 (0 <= t < 27, t%9 not in {1,2,3})
    for t in range(27):
        if t % 9 in (1, 2, 3):
            continue
        qp = 81 * t + 46
        k = 3 * (729 * qp + 122) + 1
        r = t % 27
        if r in (4, 5, 6):
            w = 2
        elif r in (7, 8, 9):
            w = 1
        else:
            w = 0
        exp = (4782969 * b_mod3(t // 27) * w) % MOD
        check(eval_y_14348907(k) == exp, f"d3=1 block t={t} q'={qp} k={k}", counts)
    print("Section 4b PASS: 18 d_3=1 blocks (up to k=4,706,791) verified; q'=46 persists at v_3>=15.")

    # Section 4c: 16 d_3 = 2 blocks unresolved at 3^14 (0 <= t < 18, t%9 in {4,5,7,8})
    for t in range(18):
        if t % 9 not in (4, 5, 7, 8):
            continue
        r = t % 27
        w5 = 2 if r in (4, 8) else (1 if r in (5, 7) else 0)
        qp5 = 243 * t + 154
        k5 = 3 * (729 * qp5 + 122) + 1
        exp5 = (4782969 * b_mod3(t // 27) * w5) % MOD
        check(eval_y_14348907(k5) == exp5, f"s=9t+5 t={t} q'={qp5} k={k5}", counts)

        qp8 = 243 * t + 235
        k8 = 3 * (729 * qp8 + 122) + 1
        exp8 = (2 * exp5) % MOD
        check(eval_y_14348907(k8) == exp8, f"s=9t+8 t={t} q'={qp8} k={k8}", counts)
    print("Section 4c PASS: 16 d_3=2 blocks (up to k=9,548,809) match mod-27 Lucas law.")
    print(f"TOTAL: {counts[0]}/{counts[1]} PASS")


if __name__ == "__main__":
    main()
