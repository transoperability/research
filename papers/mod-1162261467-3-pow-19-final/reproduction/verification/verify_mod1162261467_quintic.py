#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-1162261467 (3^19) Final Quintic Perturbation Law, Twin Repunit
  Escalation Tower Through m = 7 (v_3 = 16, 17, 18, >=19), and the
  Mod-81 Quintic Cancellation Law in the Odd-Cycle Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact Hensel coefficients S_2..S_22 in Z[1/2] and their mod-1162261467
     contributions T_k = 3^(k-1) * S_k / 2 (mod 1162261467), confirming
     dual activation of T_17 = 387,420,489 = 1*3^18 and T_19 = 774,840,978 =
     2*3^18 (both v_3 = 18) while T_18, T_20, T_21, T_22 vanish modulo 3^19
     (v_3 = 19, 19, 20, 22), plus exact q_k = ((T_k // 27) * 2^(-1)) mod 3^16
     (21 checks).
  2. Exact binomial-series valuation thresholds bin(1/2, m) * 54^m for
     1 <= m <= 8, confirming v_3(m=6) = 19 so 3^19 is the exact final pure
     quintic precision before the sextic term enters at 3^20 (8 checks).
  3. Exact mod-1162261467 quintic perturbation law:
       y(s) == gamma(s) + 27 * d(s) (mod 1162261467)
       d(s) == Q_43046721 * gamma^(-1)
               - 27*2^(-1) * Q_1594323^2 * gamma^(-3)
               + 729*2^(-1) * Q_59049^3 * gamma^(-5)
               + 1913*19683 * Q_2187^4 * gamma^(-7)
               + 11*531441 * Q_81^5 * gamma^(-9) (mod 43046721)
     Cross-checks Wolstenholme-block identity at B = 3^10 = 59,049
     (S_1 == 0 mod 3^19 identically, P_B(0) = 1,146,141,089),
     Q_2187^4 mod 2187, Q_81^5 mod 81, ginv5_mod59049, ginv7_mod2187,
     ginv9_mod81 against direct power-series inversion (0 <= k < 120),
     exact match against direct mod-1162261467 Hensel extraction
     (0 mismatches), and confirms dropping the quintic term produces
     105 mismatches (first at k = 10) (8 checks).
  4. Theorem 2 (mod-81 quintic cancellation law):
       - t_5(27*r + 7) == 0 (mod 81) across 1 <= r <= 100
       - t_5(81*r + 7) == 0 (mod 81) across 1 <= r <= 100 (2 checks).
  5. Exact O(log_3 n) Wolstenholme-block mod-1162261467 evaluation across:
       (a) base block m = 122 (k = 366, 367, 368) = [645540165, 556669503, 400917168]
           (1 check);
       (b) d_3 = 1 branch (q' = 81*t + 46, m = 729*q' + 122, k = 3*m + 1) at
           t in {40, 121, 364, 1093} (v_3 = 16, 17, 18 exact, >=19) (4 checks);
       (c) d_3 = 2 branch (q' = 243*t + 154) at t in {40, 121, 364, 1093}
           showing the t=121 split (7*3^17 vs 4*3^17), t=364 re-convergence
           at y == 2*3^18 = 774,840,978 (v_3 = 18 exact), and t=1093 vanishing
           mod 3^19 (v_3 >= 19, k = 581,202,178) (4 checks);
       (d) t_5(k) == 0 (mod 81) at all eight repunit witnesses (2 checks).
Grand total: 21 + 8 + 8 + 2 + 1 + 4 + 4 + 2 = 50/50 exact checks.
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
    MOD = 1162261467     # 3^19
    MOD_D = 43046721     # 3^16
    MOD_Q = 1594323      # 3^13
    MOD_C = 59049        # 3^10
    MOD_4 = 2187         # 3^7
    MOD_5 = 81           # 3^4
    B = 59049            # 3^10

    # Section 1: Exact Hensel contributions T_2..T_22 mod 1162261467 (21 checks)
    S = compute_exact_S(23)
    expected_T = {
        2: (290565360, 3, 5380840),
        3: (145282761, 3, 24213782),
        4: (799053606, 3, 14797289),
        5: (1125960021, 4, 42374472),
        6: (108618084, 6, 2011446),
        7: (387816336, 7, 7181784),
        8: (360693162, 7, 6679503),
        9: (398423286, 9, 7378209),
        10: (503392725, 10, 30845448),
        11: (1124529156, 12, 20824614),
        12: (100973790, 12, 1869885),
        13: (503806068, 13, 9329742),
        14: (1060224795, 13, 41157153),
        15: (798755823, 14, 36315135),
        16: (86093442, 16, 1594323),
        17: (387420489, 18, 28697814),
        18: (0, 19, 0),
        19: (774840978, 18, 14348907),
        20: (0, 19, 0),
        21: (0, 20, 0),
        22: (0, 22, 0),
    }
    inv2_d = pow(2, -1, MOD_D)
    Q_list = [0, 0]
    for k in range(2, 23):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        qk = ((tk // 27) * inv2_d) % MOD_D if tk != 0 else 0
        exp_t, exp_v, exp_q = expected_T[k]
        check(tk == exp_t and vk == exp_v and qk == exp_q, f"T_{k}, q_{k} mod 3^19", counts)
        Q_list.append(qk)
    print("Section 1 PASS: T_2..T_22 and q_k mod 3^16 verified (21 checks); T_17 and T_19 activate at v_3=18.")

    # Section 2: Binomial-series valuations bin(1/2, m) * 54^m for 1 <= m <= 8 (8 checks)
    expected_v3_bin = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25}
    for m in range(1, 9):
        b = Fraction(1, 1)
        for j in range(m):
            b *= (Fraction(1, 2) - j) / (j + 1)
        term = b * (54 ** m)
        vm = v3(term.numerator) - v3(term.denominator)
        check(vm == expected_v3_bin[m], f"v3(bin(1/2,{m})*54^{m}) == {expected_v3_bin[m]}", counts)
    print("Section 2 PASS: Final quintic ceiling v_3(m=6)=19 verified (8 checks).")

    # Build Wolstenholme-block unit factorial tables mod 3^19 (B = 3^10 = 59,049)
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

    def u3_fact_mod19(n):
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
        u_num = u3_fact_mod19(2 * k) % mod
        u_den = u3_fact_mod19(k) % mod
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

    def ginv9_mod81(k):
        if k < 0:
            return 0
        c = comb_2k_k_mod(k, 243, 5)
        num = (
            c
            * ((2 * k + 1) % 243)
            * ((2 * k + 3) % 243)
            * ((2 * k + 5) % 243)
            * ((2 * k + 7) % 243)
        ) % 243
        val = (num // 3) % 81
        return (pow(-pow(8, -1, 81), k, 81) * val * pow(35, -1, 81)) % 81

    # Section 3: Quintic law, Wolstenholme sum, helpers, and Q powers (8 checks)
    check(
        s_acc == 0 and p0 == 1146141089,
        "Wolstenholme block identity at B=59049 mod 3^19",
        counts,
    )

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
        8: 118, 9: 1133, 10: 1454, 11: 1544, 12: 775, 13: 1870, 14: 1598,
        15: 532, 16: 304, 17: 174, 18: 2133, 19: 1809, 20: 1377,
    }
    expected_Q5 = {
        10: 46, 11: 28, 12: 32, 13: 1, 14: 24, 15: 22, 16: 42,
        17: 22, 18: 43, 19: 31, 20: 80, 21: 3, 22: 45, 23: 54,
    }
    check(Q_4p == expected_Q4, "Q_2187^4 mod 2187", counts)
    check(Q_5p == expected_Q5, "Q_81^5 mod 81", counts)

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

    check(all(ginv5(k, MOD_C, 11) == inv_g5[k] for k in range(L)), "ginv5_mod59049", counts)
    check(all(ginv7(k, MOD_4, 8) == inv_g7[k] for k in range(L)), "ginv7_mod2187", counts)
    check(all(ginv9_mod81(k) == inv_g9[k] for k in range(L)), "ginv9_mod81", counts)

    c2 = (-27 * inv2_d) % MOD_D
    c3 = (729 * inv2_d) % MOD_D
    c4 = (1913 * 19683) % MOD_D
    c5 = (11 * 531441) % MOD_D

    def eval_y(k, include_quintic=True):
        g0 = ginv1(k, MOD, 19)
        gm1 = ginv1(k - 1, MOD, 19) if k > 0 else 0
        gam = (g0 + inv2_mod * gm1) % MOD
        t1 = sum(c * ginv1(k - j, MOD_D, 16) for j, c in Q_d.items()) % MOD_D
        t2 = sum(c * ginv3(k - j, MOD_Q, 13) for j, c in Q_sq.items()) % MOD_Q
        t3 = sum(c * ginv5(k - j, MOD_C, 11) for j, c in Q_cb.items()) % MOD_C
        t4 = sum(c * ginv7(k - j, MOD_4, 8) for j, c in Q_4p.items()) % MOD_4
        t5 = sum(c * ginv9_mod81(k - j) for j, c in Q_5p.items()) % MOD_5
        d = (
            t1 + c2 * t2 + c3 * t3 + c4 * t4 + (c5 * t5 if include_quintic else 0)
        ) % MOD_D
        return (gam + 27 * d) % MOD, t5

    y_hensel = compute_hensel_y_mod(L, MOD)
    mm_with = [k for k in range(L) if eval_y(k, True)[0] != y_hensel[k]]
    mm_without = [k for k in range(L) if eval_y(k, False)[0] != y_hensel[k]]
    check(len(mm_with) == 0, "Quintic law matches Hensel mod 3^19 (0<=k<120)", counts)
    check(
        len(mm_without) == 105 and mm_without[0] == 10,
        "Dropping quintic gives 105 mismatches",
        counts,
    )
    print("Section 3 PASS: Quintic law, Wolstenholme identity, and Q powers verified (8 checks).")

    # Section 4: Theorem 2 (mod-81 quintic cancellation law) (2 checks)
    nz_27 = sum(
        1
        for r in range(1, 101)
        if sum(c * ginv9_mod81(27 * r + 7 - j) for j, c in Q_5p.items()) % 81 != 0
    )
    check(nz_27 == 0, "t_5(27r+7) == 0 (mod 81) for 1<=r<=100", counts)

    nz_81 = sum(
        1
        for r in range(1, 101)
        if sum(c * ginv9_mod81(81 * r + 7 - j) for j, c in Q_5p.items()) % 81 != 0
    )
    check(nz_81 == 0, "t_5(81r+7) == 0 (mod 81) for 1<=r<=100", counts)
    print("Section 4 PASS: Mod-81 quintic cancellation law verified (2 checks).")

    # Section 5: Base block m=122 and Twin Repunit Escalation Tower through m=7 (11 checks)
    m122 = [eval_y(366 + i)[0] for i in range(3)]
    check(m122 == [645540165, 556669503, 400917168], "base block m=122 mod 3^19", counts)

    expected_d1 = {
        40: 86093442,    # 2 * 3^16 (v_3 = 16 exact)
        121: 903981141,  # 7 * 3^17 (v_3 = 17 exact)
        364: 774840978,  # 2 * 3^18 (v_3 = 18 exact)
        1093: 0,         # 0 mod 3^19 (v_3 >= 19)
    }
    t5_d1 = []
    for t, exp_y in expected_d1.items():
        qp = 81 * t + 46
        k = 3 * (729 * qp + 122) + 1
        yk, t5k = eval_y(k, True)
        t5_d1.append(t5k)
        check(yk == exp_y, f"d3=1 t={t} q'={qp} k={k}", counts)

    expected_d2 = {
        40: 602654094,   # 14 * 3^16 (v_3 = 16 exact)
        121: 516560652,  # 4 * 3^17  (v_3 = 17 exact; splits from d3=1 mod 3^19)
        364: 774840978,  # 2 * 3^18  (v_3 = 18 exact; re-converges)
        1093: 0,         # 0 mod 3^19 (v_3 >= 19; re-converges)
    }
    t5_d2 = []
    for t, exp_y in expected_d2.items():
        qp = 243 * t + 154
        k = 3 * (729 * qp + 122) + 1
        yk, t5k = eval_y(k, True)
        t5_d2.append(t5k)
        check(yk == exp_y, f"d3=2 t={t} q'={qp} k={k}", counts)

    check(all(v == 0 for v in t5_d1), "t_5 == 0 (mod 81) at d3=1 repunits", counts)
    check(all(v == 0 for v in t5_d2), "t_5 == 0 (mod 81) at d3=2 repunits", counts)
    print("Section 5 PASS: Base block m=122 and twin repunit tower through m=7 verified (11 checks).")

    print(f"TOTAL: {counts[0]}/{counts[1]} PASS")


if __name__ == "__main__":
    main()
