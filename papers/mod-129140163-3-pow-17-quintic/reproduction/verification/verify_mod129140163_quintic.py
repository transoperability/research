#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-129140163 (3^17) Quintic Perturbation Law, Exact v_3 = 16 Resolution
  of Both t = 40 Witnesses, and the Mod-9 Quintic Cancellation Law in the
  Odd-Cycle Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact Hensel coefficients S_2..S_20 in Z[1/2] and their mod-129140163
     contributions T_k = 3^(k-1) * S_k / 2 (mod 129140163), confirming
     T_16 = 86093442 (v_3 = 16) activates while T_17..T_20 vanish modulo
     3^17 (v_3 = 18, 19, 18, 19) (19 checks).
  2. Exact binomial-series valuation thresholds bin(1/2, m) * 54^m for
     1 <= m <= 8, confirming v_3(m=5) = 15 and the extra-factor jump
     v_3(m=6) = 19 (quintic truncation exact through 3^18) (8 checks).
  3. Exact mod-129140163 quintic perturbation law:
       y(s) == gamma(s) + 27 * d(s) (mod 129140163)
       d(s) == Q_4782969 * gamma^(-1)
               - 27*2^(-1) * Q_177147^2 * gamma^(-3)
               + 729*2^(-1) * Q_6561^3 * gamma^(-5)
               + 212*19683 * Q_243^4 * gamma^(-7)
               + 2*531441 * Q_9^5 * gamma^(-9) (mod 4782969)
     Cross-checks Wolstenholme-block unit factorial identity (s1 == 0 mod 3^17
     at B = 3^9 = 19,683), ginv5_mod6561, ginv7_mod243, ginv9_mod9 against
     direct power-series inversion (0 <= k < 120), Q_9^5 mod 9, Q_243^4 mod 243,
     exact match against direct mod-129140163 Hensel extraction (0 mismatches),
     and confirms dropping the quintic term produces 82 mismatches (first at
     k = 10) (8 checks).
  4. Theorem 2 (mod-9 quintic cancellation law):
       - supp(ginv9_mod9) mod 9 == {0, 3, 6} (0 <= k < 300)
       - t_5(27*r + 7) == 0 (mod 9) across 1 <= r <= 100
       - t_5(9*r + 7) mod 9 has exactly 32 nonzero values across 0 <= r < 200
         (all in {3, 6}, first at k = 16 with t_5 = 6) (3 checks).
  5. Exact O(log_3 n) Wolstenholme-block mod-129140163 evaluation across:
       (a) base block m = 122 (k = 366, 367, 368) = [128979513, 40108851, 13496679]
           (1 check);
       (b) d_3 = 1 branch (q' = 81*t + 46, m = 729*q' + 122, k = 3*m + 1) at
           t in {0, 13, 27, 40, 81}, resolving t = 40 (q' = 3286, k = 7,186,849)
           to y == 86093442 = 2 * 3^16 (mod 3^17), i.e. v_3 = 16 exact (5 checks);
       (c) d_3 = 2, s = 9*t + 5 branch (q' = 243*t + 154) at t in {13, 40},
           resolving t = 40 (q' = 9874, k = 21,594,805) to
           y == 86093442 = 2 * 3^16 (mod 3^17), i.e. v_3 = 16 exact (2 checks);
       (d) t_5(k) == 0 (mod 9) at both t = 40 witnesses (2 checks).
Grand total: 19 + 8 + 8 + 3 + 1 + 5 + 2 + 2 = 48/48 exact checks.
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


def poly_mul_dict(a, b, mod):
    res = {}
    for i, ai in a.items():
        if ai == 0:
            continue
        for j, bj in b.items():
            if bj == 0:
                continue
            k = i + j
            val = (res.get(k, 0) + ai * bj) % mod
            if val:
                res[k] = val
            elif k in res:
                del res[k]
    return res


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


def main():
    counts = [0, 0]
    MOD = 129140163      # 3^17
    MOD_PREV = 43046721  # 3^16
    MOD_D = 4782969      # 3^14
    MOD_Q = 177147       # 3^11
    MOD_C = 6561         # 3^8
    MOD_4 = 243          # 3^5
    MOD_5 = 9            # 3^2
    B = 19683            # 3^9

    # Section 1: Exact Hensel contributions T_2..T_20 mod 129140163 (19 checks)
    S = compute_exact_S(21)
    expected_T = {
        2: (32285034, 3),
        3: (16142598, 3),
        4: (24212628, 3),
        5: (92838717, 4),
        6: (108618084, 6),
        7: (395847, 7),
        8: (102412836, 7),
        9: (11002797, 9),
        10: (115972236, 10),
        11: (91407852, 12),
        12: (100973790, 12),
        13: (116385579, 13),
        14: (27103491, 13),
        15: (23914845, 14),
        16: (86093442, 16),
        17: (0, 18),
        18: (0, 19),
        19: (0, 18),
        20: (0, 19),
    }
    inv2_d = pow(2, -1, MOD_D)
    Q_list = [0, 0]
    for k in range(2, 21):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        exp_t, exp_v = expected_T[k]
        check(tk == exp_t and vk == exp_v, f"T_{k} mod 129140163", counts)
        if tk != 0:
            Q_list.append(((tk // 27) * inv2_d) % MOD_D)
    print("Section 1 PASS: T_2..T_20 mod 129140163 verified (19 checks); T_16 activates at v_3=16.")

    # Section 2: Binomial-series valuations bin(1/2, m) * 54^m for 1 <= m <= 8 (8 checks)
    expected_v3_bin = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25}
    for m in range(1, 9):
        b = Fraction(1, 1)
        for j in range(m):
            b *= (Fraction(1, 2) - j) / (j + 1)
        term = b * (54 ** m)
        vm = v3(term.numerator) - v3(term.denominator)
        check(vm == expected_v3_bin[m], f"v3(bin(1/2,{m})*54^{m}) == {expected_v3_bin[m]}", counts)
    print("Section 2 PASS: Sextic threshold jump v_3(m=6)=19 verified (8 checks).")

    # Build Wolstenholme-block unit factorial tables mod 3^17 (B = 3^9 = 19,683)
    p0 = 1
    s_acc = 0
    pref = [1] * (B + 1)
    s_pref = [0] * (B + 1)
    for j in range(1, B + 1):
        if j % 3 != 0:
            p0 = (p0 * j) % MOD
            s_acc = (s_acc + pow(j, -1, MOD)) % MOD
        pref[j] = p0
        s_pref[j] = s_acc

    def u3_fact_mod17(n):
        res = 1
        while n > 0:
            q, r = divmod(n, B)
            if q:
                res = (res * pow(p0, q, MOD)) % MOD
            tail = (pref[r] * (1 + q * B * s_pref[r])) % MOD
            res = (res * tail) % MOD
            n //= 3
        return res

    def comb_2k_k_mod(k, mod, max_e):
        if k < 0:
            return 0
        e = v3_fact(2 * k) - 2 * v3_fact(k)
        if e >= max_e:
            return 0
        u_num = u3_fact_mod17(2 * k) % mod
        u_den = u3_fact_mod17(k) % mod
        inv_den = pow(u_den, -1, mod)
        return (pow(3, e, mod) * u_num * inv_den * inv_den) % mod

    def ginv1(k, mod, max_e):
        return (pow(-pow(8, -1, mod), k, mod) * comb_2k_k_mod(k, mod, max_e)) % mod

    def ginv3(k, mod, max_e):
        return (
            pow(-pow(8, -1, mod), k, mod)
            * ((2 * k + 1) % mod)
            * comb_2k_k_mod(k, mod, max_e)
        ) % mod

    def ginv5(k, mod, max_e_plus1):
        if k < 0:
            return 0
        m3 = mod * 3
        c = comb_2k_k_mod(k, m3, max_e_plus1)
        num = (c * ((2 * k + 1) % m3) * ((2 * k + 3) % m3)) % m3
        val = (num // 3) % mod
        return (pow(-pow(8, -1, mod), k, mod) * val) % mod

    def ginv7(k, mod, max_e_plus1):
        if k < 0:
            return 0
        m3 = mod * 3
        c = comb_2k_k_mod(k, m3, max_e_plus1)
        num = (
            c * ((2 * k + 1) % m3) * ((2 * k + 3) % m3) * ((2 * k + 5) % m3)
        ) % m3
        val = (num // 3) % mod
        return (pow(-pow(8, -1, mod), k, mod) * val * pow(5, -1, mod)) % mod

    def ginv9_mod9(k):
        if k < 0:
            return 0
        c = comb_2k_k_mod(k, 27, 3)
        num = (
            c
            * ((2 * k + 1) % 27)
            * ((2 * k + 3) % 27)
            * ((2 * k + 5) % 27)
            * ((2 * k + 7) % 27)
        ) % 27
        val = (num // 3) % 9
        return (pow(-pow(8, -1, 9), k, 9) * val * pow(35, -1, 9)) % 9

    # Section 3: Quintic law, Wolstenholme sum, helpers, and Q powers (8 checks)
    check(s_acc == 0 and p0 == 123766703, "Wolstenholme block identity at B=19683", counts)

    Q_d = {i: v % MOD_D for i, v in enumerate(Q_list) if v % MOD_D}
    Q_q = {i: v % MOD_Q for i, v in enumerate(Q_list) if v % MOD_Q}
    Q_c = {i: v % MOD_C for i, v in enumerate(Q_list) if v % MOD_C}
    Q_4b = {i: v % MOD_4 for i, v in enumerate(Q_list) if v % MOD_4}
    Q_5b = {i: v % MOD_5 for i, v in enumerate(Q_list) if v % MOD_5}

    Q_sq = poly_mul_dict(Q_q, Q_q, MOD_Q)
    Q_cb = poly_mul_dict(poly_mul_dict(Q_c, Q_c, MOD_C), Q_c, MOD_C)
    Q_sq4 = poly_mul_dict(Q_4b, Q_4b, MOD_4)
    Q_4p = poly_mul_dict(Q_sq4, Q_sq4, MOD_4)
    Q_sq5 = poly_mul_dict(Q_5b, Q_5b, MOD_5)
    Q_5p = poly_mul_dict(poly_mul_dict(Q_sq5, Q_sq5, MOD_5), Q_5b, MOD_5)

    expected_Q4 = {
        8: 118, 9: 161, 10: 239, 11: 86, 12: 46, 13: 169, 14: 140,
        15: 46, 16: 61, 17: 174, 18: 189, 19: 108, 20: 162,
    }
    expected_Q5 = {
        10: 1, 11: 1, 12: 5, 13: 1, 14: 6, 15: 4,
        16: 6, 17: 4, 18: 7, 19: 4, 20: 8, 21: 3,
    }
    check(Q_4p == expected_Q4, "Q_243^4 mod 243", counts)
    check(Q_5p == expected_Q5, "Q_9^5 mod 9", counts)

    L = 120
    inv2_mod = pow(2, -1, MOD)
    gamma = [1] + [0] * (L - 1)
    for k in range(1, L):
        s = sum(gamma[i] * gamma[k - i] for i in range(1, k)) % MOD
        gamma[k] = (((inv2_mod if k == 1 else 0) - s) * inv2_mod) % MOD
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

    check(all(ginv5(k, MOD_C, 9) == inv_g5[k] for k in range(L)), "ginv5_mod6561", counts)
    check(all(ginv7(k, MOD_4, 6) == inv_g7[k] for k in range(L)), "ginv7_mod243", counts)
    check(all(ginv9_mod9(k) == inv_g9[k] for k in range(L)), "ginv9_mod9", counts)

    c2 = (-27 * inv2_d) % MOD_D
    c3 = (729 * inv2_d) % MOD_D
    c4 = (212 * 19683) % MOD_D
    c5 = (2 * 531441) % MOD_D

    def eval_y(k, include_quintic=True):
        g0 = ginv1(k, MOD, 17)
        gm1 = ginv1(k - 1, MOD, 17) if k > 0 else 0
        gam = (g0 + inv2_mod * gm1) % MOD
        t1 = sum(c * ginv1(k - j, MOD_D, 14) for j, c in Q_d.items()) % MOD_D
        t2 = sum(c * ginv3(k - j, MOD_Q, 11) for j, c in Q_sq.items()) % MOD_Q
        t3 = sum(c * ginv5(k - j, MOD_C, 9) for j, c in Q_cb.items()) % MOD_C
        t4 = sum(c * ginv7(k - j, MOD_4, 6) for j, c in Q_4p.items()) % MOD_4
        t5 = sum(c * ginv9_mod9(k - j) for j, c in Q_5p.items()) % MOD_5
        d = (
            t1 + c2 * t2 + c3 * t3 + c4 * t4 + (c5 * t5 if include_quintic else 0)
        ) % MOD_D
        return (gam + 27 * d) % MOD, t5

    y_hensel = compute_hensel_y_mod(L, MOD)
    mm_with = [k for k in range(L) if eval_y(k, True)[0] != y_hensel[k]]
    mm_without = [k for k in range(L) if eval_y(k, False)[0] != y_hensel[k]]
    check(len(mm_with) == 0, "Quintic law matches Hensel mod 3^17 (0<=k<120)", counts)
    check(len(mm_without) == 82 and mm_without[0] == 10, "Dropping quintic gives 82 mismatches", counts)
    print("Section 3 PASS: Quintic law, helpers, and Q powers verified (8 checks).")

    # Section 4: Theorem 2 (mod-9 quintic cancellation law) (3 checks)
    supp_g9 = sorted(set(k % 9 for k in range(300) if ginv9_mod9(k) != 0))
    check(supp_g9 == [0, 3, 6], "supp(ginv9_mod9) mod 9 == {0,3,6}", counts)

    nz_27 = sum(
        1
        for r in range(1, 101)
        if sum(c * ginv9_mod9(27 * r + 7 - j) for j, c in Q_5p.items()) % 9 != 0
    )
    check(nz_27 == 0, "t_5(27r+7) == 0 (mod 9) for 1<=r<=100", counts)

    nz_9 = [
        (r, 9 * r + 7, sum(c * ginv9_mod9(9 * r + 7 - j) for j, c in Q_5p.items()) % 9)
        for r in range(200)
        if sum(c * ginv9_mod9(9 * r + 7 - j) for j, c in Q_5p.items()) % 9 != 0
    ]
    check(
        len(nz_9) == 32 and nz_9[0] == (1, 16, 6) and all(v in (3, 6) for _, _, v in nz_9),
        "t_5(9r+7) mod 9 has 32 nonzero values in {3,6}",
        counts,
    )
    print("Section 4 PASS: Mod-9 quintic cancellation law verified (3 checks).")

    # Section 5: Base block m=122 and exact v_3=16 resolution of both t=40 witnesses (10 checks)
    m122 = [eval_y(366 + i)[0] for i in range(3)]
    check(m122 == [128979513, 40108851, 13496679], "base block m=122 mod 3^17", counts)

    expected_d1 = {
        0: 71744535,   # q'=46,   k=100,969   (mod 3^16 = 2*3^15)
        13: 100442349, # q'=1099, k=2,403,880 (mod 3^16 = 1*3^15)
        27: 28697814,  # q'=2233, k=4,883,938 (mod 3^16 = 2*3^15)
        40: 86093442,  # q'=3286, k=7,186,849 (== 2*3^16 -> v_3=16 EXACT!)
        81: 57395628,  # q'=6607, k=14,449,876 (mod 3^16 = 1*3^15)
    }
    t5_d1_40 = None
    for t, exp_y in expected_d1.items():
        qp = 81 * t + 46
        k = 3 * (729 * qp + 122) + 1
        yk, t5k = eval_y(k, True)
        if t == 40:
            t5_d1_40 = t5k
        check(yk == exp_y, f"d3=1 t={t} q'={qp} k={k}", counts)

    expected_d2 = {
        13: 57395628,  # q'=3313, k=7,245,898  (mod 3^16 = 1*3^15)
        40: 86093442,  # q'=9874, k=21,594,805 (== 2*3^16 -> v_3=16 EXACT!)
    }
    t5_d2_40 = None
    for t, exp_y in expected_d2.items():
        qp = 243 * t + 154
        k = 3 * (729 * qp + 122) + 1
        yk, t5k = eval_y(k, True)
        if t == 40:
            t5_d2_40 = t5k
        check(yk == exp_y, f"d3=2 t={t} q'={qp} k={k}", counts)

    check(t5_d1_40 == 0, "t_5 == 0 (mod 9) at d3=1 t=40", counts)
    check(t5_d2_40 == 0, "t_5 == 0 (mod 9) at d3=2 t=40", counts)
    print("Section 5 PASS: Base block m=122 and both t=40 witnesses resolved at v_3=16 (10 checks).")

    print(f"TOTAL: {counts[0]}/{counts[1]} PASS")


if __name__ == "__main__":
    main()
