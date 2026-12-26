#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-31381059609 (3^22) True Final Pure-Sextic Ceiling, Mod-27 Sextic
  Cancellation Split, and Twin Repunit Self-Similarity Through m = 10
  (k = 15,690,601,249; v_3 = 16..21, >=22)

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact Hensel coefficients S_2..S_25 in Z[1/2] and their mod-31381059609
     contributions T_k = 3^(k-1) * S_k / 2 (mod 31381059609), confirming
     zero new activations at v_3 = 21 (T_22, T_23, T_24, T_25 vanish modulo
     3^22 with v_3 = 22, 23, 23, 25), plus exact
     q_k = ((T_k // 27) * 2^(-1)) mod 3^19 (24 checks).
  2. Exact binomial-series valuation thresholds bin(1/2, m) * 54^m for
     1 <= m <= 8, confirming v_3(m=7) = 22 so 3^22 is the TRUE final
     pure-sextic precision before the septic term activates at 3^23 (8 checks).
  3. Exact mod-31381059609 pure-sextic perturbation law:
       y(s) == gamma(s) + 27 * d(s) (mod 31381059609)
       d(s) == Q_1162261467 * gamma^(-1)
               - 27*2^(-1) * Q_43046721^2 * gamma^(-3)
               + 729*2^(-1) * Q_1594323^3 * gamma^(-5)
               - 98415*8^(-1) * Q_59049^4 * gamma^(-7)
               + 3720087*8^(-1) * Q_2187^5 * gamma^(-9)
               + 8*3^16 * Q_27^6 * gamma^(-11) (mod 1162261467)
     Cross-checks Wolstenholme-block identity at B = 3^10 = 59,049
     (P_B(0) = 4,632,925,490, S_1 = 5*3^19, B*S_1 == 0 mod 3^22,
     e_2(B) == 0 mod 9), Q_59049^4, Q_2187^5, Q_27^6, ginv11_mod27
     against direct power-series inversion (0 <= k < 120), exact match
     against direct mod-31381059609 Hensel extraction (0 mismatches), and
     confirms dropping the sextic term produces 100 mismatches (first at
     k = 12) (7 checks).
  4. Theorem 2 (sharp mod-27 sextic cancellation split):
       - t_6(27*r + 7) != 0 (mod 27) hits 12 values across 1 <= r <= 100
         (first at r = 1, k = 34)
       - t_6(81*r + 7) == 0 (mod 27) across all 1 <= r <= 100 (2 checks).
  5. Exact O(log_3 n) Wolstenholme-block mod-31381059609 evaluation across:
       (a) base block m = 122 (k = 366, 367):
           y_366 = 14,592,677,769, y_367 = 26,126,421,777 (2 checks);
       (b) d_3 = 1 branch at t in {40, 121, 364, 1093, 3280, 9841, 29524}
           (v_3 = 16..21, >=22) (7 checks);
       (c) d_3 = 2 branch at t in {40, 121, 364, 1093, 3280, 9841, 29524},
           confirming m=9 re-converges identically at y == 1*3^21 =
           10,460,353,203 (exact v_3 = 21) and m=10 (k = 15,690,601,249)
           vanishes mod 3^22 (v_3 >= 22) (7 checks);
       (d) t_6(k) == 0 (mod 27) at all 14 repunit witnesses (1 check).
  6. Exact O(log_3 n) Wolstenholme-block mod-3^25 (847,288,609,443) evaluation
     with B = 3^11 = 177,147 and the septic (m = 7) term included, proving that
     the mod-27 period-2 self-similarity continues through m = 10 on both
     branches:
       - d_3 = 1: v_3 = m+12, u mod 27 = (2, 25, 2, 25, 2, 25, 2) for m=4..10
       - d_3 = 2: v_3 = m+12, u mod 27 = (14, 13, 14, 13, 14, 13, 14) for m=4..10
     and confirming reduction modulo 3^22 matches Table 2 (1 + 14 = 15 checks).
Grand total: 24 + 8 + 7 + 2 + 2 + 7 + 7 + 1 + 1 + 14 = 73/73 exact checks.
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
    MOD = 31381059609    # 3^22
    MOD_D = 1162261467   # 3^19
    MOD_Q = 43046721     # 3^16
    MOD_C = 1594323      # 3^13
    MOD_4 = 59049        # 3^10
    MOD_5 = 2187         # 3^7
    MOD_6 = 27           # 3^3
    B = 59049            # 3^10

    # Section 1: Exact Hensel contributions T_2..T_25 mod 31381059609 (24 checks)
    S = compute_exact_S(26)
    expected_T = {
        2: (23535794700, 3, 435848050),
        3: (11767897431, 3, 799054760),
        4: (1961315073, 3, 617451383),
        5: (12748574691, 4, 817215450),
        6: (24516108891, 6, 1035132750),
        7: (7361385138, 7, 136321947),
        8: (29417229837, 7, 1125894249),
        9: (28292698494, 9, 523938861),
        10: (17937314730, 10, 332172495),
        11: (11584882359, 12, 795665592),
        12: (22183941663, 12, 991944468),
        13: (14450943672, 13, 267610068),
        14: (3384747729, 13, 643811247),
        15: (1961017290, 14, 36315135),
        16: (3572877843, 16, 647295138),
        17: (12010035159, 18, 803538792),
        18: (25569752274, 19, 473513931),
        19: (28669116186, 18, 530909559),
        20: (19758444939, 19, 947027862),
        21: (6973568802, 20, 129140163),
        22: (0, 22, 0),
        23: (0, 23, 0),
        24: (0, 23, 0),
        25: (0, 25, 0),
    }
    inv2_d = pow(2, -1, MOD_D)
    Q_list = [0, 0]
    for k in range(2, 26):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        qk = ((tk // 27) * inv2_d) % MOD_D if tk != 0 else 0
        exp_t, exp_v, exp_q = expected_T[k]
        check(tk == exp_t and vk == exp_v and qk == exp_q, f"T_{k}, q_{k} mod 3^22", counts)
        Q_list.append(qk)
    print("Section 1 PASS: T_2..T_25 and q_k mod 3^19 verified (24 checks); zero new activations at v_3=21.")

    # Section 2: Binomial-series valuations bin(1/2, m) * 54^m for 1 <= m <= 8 (8 checks)
    expected_v3_bin = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25}
    for m in range(1, 9):
        b = Fraction(1, 1)
        for j in range(m):
            b *= (Fraction(1, 2) - j) / (j + 1)
        term = b * (54 ** m)
        vm = v3(term.numerator) - v3(term.denominator)
        check(vm == expected_v3_bin[m], f"v3(bin(1/2,{m})*54^{m}) == {expected_v3_bin[m]}", counts)
    print("Section 2 PASS: True final pure-sextic ceiling v_3(m=7)=22 verified (8 checks).")

    # Wolstenholme-block unit factorial tables mod 3^22 (B = 3^10 = 59,049, e_2 mod 9)
    p0 = 1
    s1_acc = 0
    s1_m9 = 0
    s2_m9 = 0
    pref = [1] * (B + 1)
    s1_pref = [0] * (B + 1)
    e2_pref = [0] * (B + 1)
    inv2_9 = pow(2, -1, 9)
    for j in range(1, B + 1):
        if j % 3 != 0:
            invj = pow(j, -1, MOD)
            p0 = (p0 * j) % MOD
            s1_acc = (s1_acc + invj) % MOD
            im9 = invj % 9
            s1_m9 = (s1_m9 + im9) % 9
            s2_m9 = (s2_m9 + im9 * im9) % 9
        pref[j] = p0
        s1_pref[j] = s1_acc
        e2_pref[j] = ((s1_m9 * s1_m9 - s2_m9) * inv2_9) % 9

    def u3_fact_mod22(n):
        res = 1
        while n > 0:
            q, r = divmod(n, B)
            if q:
                res = (res * pow(p0, q, MOD)) % MOD
            q_m9 = q % 9
            corr = (
                1 + q * B * s1_pref[r] + ((q_m9 * q_m9 * e2_pref[r]) % 9) * (B * B)
            ) % MOD
            res = (res * pref[r] * corr) % MOD
            n //= 3
        return res

    def comb_2k_k_mod(k, mod, max_e):
        if k < 0:
            return 0
        e = v3_fact(2 * k) - 2 * v3_fact(k)
        if e >= max_e:
            return 0
        u_num = u3_fact_mod22(2 * k) % mod
        u_den = u3_fact_mod22(k) % mod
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

    def ginv9(k, mod, max_e_plus1):
        if k < 0:
            return 0
        m3 = mod * 3
        c = comb_2k_k_mod(k, m3, max_e_plus1)
        num = (
            c
            * ((2 * k + 1) % m3)
            * ((2 * k + 3) % m3)
            * ((2 * k + 5) % m3)
            * ((2 * k + 7) % m3)
        ) % m3
        val = (num // 3) % mod
        return (pow(-pow(8, -1, mod), k, mod) * val * pow(35, -1, mod)) % mod

    def ginv11_mod27(k):
        if k < 0:
            return 0
        m = 729
        c = comb_2k_k_mod(k, m, 6)
        num = (
            c
            * ((2 * k + 1) % m)
            * ((2 * k + 3) % m)
            * ((2 * k + 5) % m)
            * ((2 * k + 7) % m)
            * ((2 * k + 9) % m)
        ) % m
        val = (num // 27) % 27
        return (pow(-pow(8, -1, 27), k, 27) * val * pow(35, -1, 27)) % 27

    # Section 3: Pure-sextic law, Wolstenholme sum, helpers, and Q powers (7 checks)
    check(
        p0 == 4632925490
        and s1_acc == 5811307335
        and (B * s1_acc) % MOD == 0
        and e2_pref[B] == 0,
        "Wolstenholme e_2-mod-9 block identity at B=59049 mod 3^22",
        counts,
    )

    Q_d = {i: v % MOD_D for i, v in enumerate(Q_list) if v % MOD_D}
    Q_q = {i: v % MOD_Q for i, v in enumerate(Q_list) if v % MOD_Q}
    Q_c = {i: v % MOD_C for i, v in enumerate(Q_list) if v % MOD_C}
    Q_4b = {i: v % MOD_4 for i, v in enumerate(Q_list) if v % MOD_4}
    Q_5b = {i: v % MOD_5 for i, v in enumerate(Q_list) if v % MOD_5}
    Q_6b = {i: v % MOD_6 for i, v in enumerate(Q_list) if v % MOD_6}

    Q_sq = poly_mul_dict(Q_q, Q_q, MOD_Q)
    Q_cb = poly_mul_dict(poly_mul_dict(Q_c, Q_c, MOD_C), Q_c, MOD_C)
    Q_sq4 = poly_mul_dict(Q_4b, Q_4b, MOD_4)
    Q_4p = poly_mul_dict(Q_sq4, Q_sq4, MOD_4)
    Q_sq5 = poly_mul_dict(Q_5b, Q_5b, MOD_5)
    Q_5p = poly_mul_dict(poly_mul_dict(Q_sq5, Q_sq5, MOD_5), Q_5b, MOD_5)
    Q_sq6 = poly_mul_dict(Q_6b, Q_6b, MOD_6)
    Q_6p = poly_mul_dict(poly_mul_dict(Q_sq6, Q_sq6, MOD_6), Q_sq6, MOD_6)

    expected_Q4 = {
        8: 8866, 9: 5507, 10: 40820, 11: 3731, 12: 35767, 13: 19366, 14: 14720,
        15: 18028, 16: 28735, 17: 24231, 18: 56808, 19: 41175, 20: 45117,
        21: 41553, 22: 8748, 23: 54675, 24: 19683,
    }
    expected_Q5 = {
        10: 532, 11: 28, 12: 842, 13: 1135, 14: 267, 15: 2128, 16: 1581,
        17: 832, 18: 1177, 19: 1408, 20: 1052, 21: 1785, 22: 855, 23: 1674,
        24: 1377, 25: 1458,
    }
    expected_Q6 = {
        12: 1, 13: 12, 14: 18, 15: 19, 16: 6, 17: 3, 18: 14, 19: 24, 20: 24,
        21: 26, 23: 15, 24: 19, 25: 18,
    }
    check(Q_4p == expected_Q4, "Q_59049^4 mod 59049", counts)
    check(Q_5p == expected_Q5, "Q_2187^5 mod 2187", counts)
    check(Q_6p == expected_Q6, "Q_27^6 mod 27", counts)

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

    g3 = poly_mul_trunc(poly_mul_trunc(inv_g, inv_g, MOD_Q), inv_g, MOD_Q)
    g5 = poly_mul_trunc(poly_mul_trunc(g3, inv_g, MOD_C), inv_g, MOD_C)
    g7 = poly_mul_trunc(poly_mul_trunc(g5, inv_g, MOD_4), inv_g, MOD_4)
    g9 = poly_mul_trunc(poly_mul_trunc(g7, inv_g, MOD_5), inv_g, MOD_5)
    g11 = poly_mul_trunc(poly_mul_trunc(g9, inv_g, MOD_6), inv_g, MOD_6)

    check(
        all(ginv11_mod27(k) == g11[k] for k in range(L)),
        "ginv11_mod27 matches series inverse (0 <= k < 120)",
        counts,
    )

    def dict_to_list(d):
        a = [0] * L
        for k, v in d.items():
            if k < L:
                a[k] = v
        return a

    t1 = poly_mul_trunc(dict_to_list(Q_d), inv_g, MOD_D)
    t2 = poly_mul_trunc(dict_to_list(Q_sq), g3, MOD_Q)
    t3 = poly_mul_trunc(dict_to_list(Q_cb), g5, MOD_C)
    t4 = poly_mul_trunc(dict_to_list(Q_4p), g7, MOD_4)
    t5 = poly_mul_trunc(dict_to_list(Q_5p), g9, MOD_5)
    t6 = poly_mul_trunc(dict_to_list(Q_6p), g11, MOD_6)

    c2 = (-27 * pow(2, -1, MOD_D)) % MOD_D
    c3 = (729 * pow(2, -1, MOD_D)) % MOD_D
    c4 = (-98415 * pow(8, -1, MOD_D)) % MOD_D
    c5 = (3720087 * pow(8, -1, MOD_D)) % MOD_D
    c6 = (-301327047 * pow(16, -1, MOD_D)) % MOD_D

    y_hensel = compute_hensel_y_mod(L, MOD)
    mis_sextic = 0
    mis_quintic = 0
    first_mis = -1
    for k in range(L):
        d_q = (t1[k] + c2 * t2[k] + c3 * t3[k] + c4 * t4[k] + c5 * t5[k]) % MOD_D
        d_s = (d_q + c6 * t6[k]) % MOD_D
        if (gamma[k] + 27 * d_s) % MOD != y_hensel[k]:
            mis_sextic += 1
        if (gamma[k] + 27 * d_q) % MOD != y_hensel[k]:
            mis_quintic += 1
            if first_mis < 0:
                first_mis = k

    check(mis_sextic == 0, "Pure-sextic law matches Hensel mod 3^22 (0 <= k < 120)", counts)
    check(
        mis_quintic == 100 and first_mis == 12,
        "Dropping sextic term yields 100 mismatches starting at k=12",
        counts,
    )
    print("Section 3 PASS: True final pure-sextic law verified (7 checks).")

    # Section 4: Sharp mod-27 sextic cancellation split (2 checks)
    def eval_t6_mod27(k):
        return sum(c * ginv11_mod27(k - i) for i, c in Q_6p.items()) % MOD_6

    hits_27 = [r for r in range(1, 101) if eval_t6_mod27(27 * r + 7) != 0]
    check(
        len(hits_27) == 12 and hits_27[0] == 1,
        "t_6(27r+7) mod 27 breaks at 12 values (first r=1)",
        counts,
    )
    check(
        all(eval_t6_mod27(81 * r + 7) == 0 for r in range(1, 101)),
        "t_6(81r+7) == 0 mod 27 for 1 <= r <= 100",
        counts,
    )
    print("Section 4 PASS: Sharp mod-27 sextic cancellation split verified (2 checks).")

    # Section 5: O(log_3 n) Wolstenholme-block mod-31381059609 witness tower m=4..10 (17 checks)
    def eval_y_mod22(k):
        tt1 = sum(c * ginv1(k - i, MOD_D, 19) for i, c in Q_d.items()) % MOD_D
        tt2 = sum(c * ginv3(k - i, MOD_Q, 16) for i, c in Q_sq.items()) % MOD_Q
        tt3 = sum(c * ginv5(k - i, MOD_C, 14) for i, c in Q_cb.items()) % MOD_C
        tt4 = sum(c * ginv7(k - i, MOD_4, 11) for i, c in Q_4p.items()) % MOD_4
        tt5 = sum(c * ginv9(k - i, MOD_5, 8) for i, c in Q_5p.items()) % MOD_5
        tt6 = sum(c * ginv11_mod27(k - i) for i, c in Q_6p.items()) % MOD_6
        d_val = (tt1 + c2 * tt2 + c3 * tt3 + c4 * tt4 + c5 * tt5 + c6 * tt6) % MOD_D
        gk = (
            pow(-pow(8, -1, MOD), k, MOD)
            * (-1)
            * pow(2 * k - 1, -1, MOD)
            * comb_2k_k_mod(k, MOD, 22)
        ) % MOD
        return (gk + 27 * d_val) % MOD, tt6

    y366, _ = eval_y_mod22(366)
    y367, _ = eval_y_mod22(367)
    check(y366 == 14592677769, "Base block k=366 mod 3^22", counts)
    check(y367 == 26126421777, "Base block k=367 mod 3^22", counts)

    expected_d1 = {
        40: (7186849, 86093442),
        121: (21535756, 10202072877),
        364: (64582477, 774840978),
        1093: (193722640, 29056536675),
        3280: (581143129, 6973568802),
        9841: (1743404596, 10460353203),
        29524: (5230188997, 0),
    }
    expected_d2 = {
        40: (21594805, 12225268764),
        121: (64641526, 26086312926),
        364: (193781689, 15884240049),
        1093: (581202178, 15109399071),
        3280: (1743463645, 17433922005),
        9841: (5230248046, 10460353203),
        29524: (15690601249, 0),
    }

    t6_ok = True
    for t_val, (exp_k, exp_y) in expected_d1.items():
        k_val = 3 * (729 * (81 * t_val + 46) + 122) + 1
        y_val, tt6 = eval_y_mod22(k_val)
        check(k_val == exp_k and y_val == exp_y, f"d3=1 witness t={t_val}", counts)
        if tt6 != 0:
            t6_ok = False

    for t_val, (exp_k, exp_y) in expected_d2.items():
        k_val = 3 * (729 * (243 * t_val + 154) + 122) + 1
        y_val, tt6 = eval_y_mod22(k_val)
        check(k_val == exp_k and y_val == exp_y, f"d3=2 witness t={t_val}", counts)
        if tt6 != 0:
            t6_ok = False

    check(t6_ok, "t_6 == 0 mod 27 at all 14 repunit witnesses", counts)
    print("Section 5 PASS: Base block & twin repunit tower m=4..10 verified (17 checks).")

    # Section 6: Higher-precision mod-3^25 verification through m=10 (15 checks)
    MOD25 = 3 ** 25
    MOD_D25 = 3 ** 22
    B25 = 3 ** 11
    p0_25 = 1
    s1_25 = 0
    s1_m9_25 = 0
    s2_m9_25 = 0
    pref25 = [1] * (B25 + 1)
    s1_pref25 = [0] * (B25 + 1)
    e2_pref25 = [0] * (B25 + 1)
    for j in range(1, B25 + 1):
        if j % 3 != 0:
            invj = pow(j, -1, MOD25)
            p0_25 = (p0_25 * j) % MOD25
            s1_25 = (s1_25 + invj) % MOD25
            im9 = invj % 9
            s1_m9_25 = (s1_m9_25 + im9) % 9
            s2_m9_25 = (s2_m9_25 + im9 * im9) % 9
        pref25[j] = p0_25
        s1_pref25[j] = s1_25
        e2_pref25[j] = ((s1_m9_25 * s1_m9_25 - s2_m9_25) * inv2_9) % 9

    check(
        (B25 * s1_25) % MOD25 == 0 and e2_pref25[B25] == 0,
        "Wolstenholme block identity at B=3^11 mod 3^25",
        counts,
    )

    def u3_fact_mod25(n):
        res = 1
        while n > 0:
            q, r = divmod(n, B25)
            if q:
                res = (res * pow(p0_25, q, MOD25)) % MOD25
            q_m9 = q % 9
            corr = (
                1 + q * B25 * s1_pref25[r] + ((q_m9 * q_m9 * e2_pref25[r]) % 9) * (B25 * B25)
            ) % MOD25
            res = (res * pref25[r] * corr) % MOD25
            n //= 3
        return res

    def comb_2k_k_mod25(k, mod, max_e):
        if k < 0:
            return 0
        e = v3_fact(2 * k) - 2 * v3_fact(k)
        if e >= max_e:
            return 0
        u_num = u3_fact_mod25(2 * k) % mod
        u_den = u3_fact_mod25(k) % mod
        inv_den = pow(u_den, -1, mod)
        return (pow(3, e, mod) * u_num * inv_den * inv_den) % mod

    def ginv_odd_25(k, p_idx, mod, max_e):
        if k < 0:
            return 0
        den = 1
        for j in range(1, p_idx):
            den *= 2 * j - 1
        dv = v3(den)
        du = den // (3 ** dv)
        m3 = mod * (3 ** dv)
        c = comb_2k_k_mod25(k, m3, max_e + dv)
        num = c
        for j in range(1, p_idx):
            num = (num * ((2 * k + 2 * j - 1) % m3)) % m3
        val = (num // (3 ** dv)) % mod
        return (pow(-pow(8, -1, mod), k, mod) * val * pow(du, -1, mod)) % mod

    inv2_d25 = pow(2, -1, MOD_D25)
    Q_list25 = [0, 0]
    for k in range(2, 26):
        num, den = S[k].numerator, S[k].denominator
        tk = ((pow(3, k - 1, MOD25) * (num % MOD25)) * pow((2 * den) % MOD25, -1, MOD25)) % MOD25
        qk = ((tk // 27) * inv2_d25) % MOD_D25 if tk != 0 else 0
        Q_list25.append(qk)

    mods25 = []
    coeffs25 = []
    Q_pows25 = []
    for m_ord in range(1, 8):
        b = Fraction(1, 1)
        for j in range(m_ord):
            b *= (Fraction(1, 2) - j) / (j + 1)
        term = b * (54 ** m_ord) / 27
        vm = v3(term.numerator) - v3(term.denominator)
        cm = ((term.numerator % MOD_D25) * pow(term.denominator % MOD_D25, -1, MOD_D25)) % MOD_D25
        coeffs25.append(cm)
        rm = 22 - vm
        mm = 3 ** rm
        mods25.append((rm, mm))
        q_base = {i: v % mm for i, v in enumerate(Q_list25) if v % mm}
        qp = {0: 1}
        for _ in range(m_ord):
            qp = poly_mul_dict(qp, q_base, mm)
        Q_pows25.append(qp)

    def eval_y_mod25(k):
        d_val = 0
        for idx in range(7):
            rm, mm = mods25[idx]
            tt = sum(c * ginv_odd_25(k - i, idx + 1, mm, rm) for i, c in Q_pows25[idx].items()) % mm
            d_val = (d_val + coeffs25[idx] * tt) % MOD_D25
        gk = (
            pow(-pow(8, -1, MOD25), k, MOD25)
            * (-1)
            * pow(2 * k - 1, -1, MOD25)
            * comb_2k_k_mod25(k, MOD25, 25)
        ) % MOD25
        return (gk + 27 * d_val) % MOD25

    expected_u_d1 = {4: 2, 5: 25, 6: 2, 7: 25, 8: 2, 9: 25, 10: 2}
    expected_u_d2 = {4: 14, 5: 13, 6: 14, 7: 13, 8: 14, 9: 13, 10: 14}
    for m_lvl in range(4, 11):
        t_val = (3 ** m_lvl - 1) // 2
        k1 = 3 * (729 * (81 * t_val + 46) + 122) + 1
        y1 = eval_y_mod25(k1)
        v1 = v3(y1)
        u1 = (y1 // (3 ** v1)) % 27
        check(
            v1 == m_lvl + 12 and u1 == expected_u_d1[m_lvl] and (y1 % MOD) == expected_d1[t_val][1],
            f"d3=1 mod-3^25 m={m_lvl}",
            counts,
        )
        k2 = 3 * (729 * (243 * t_val + 154) + 122) + 1
        y2 = eval_y_mod25(k2)
        v2 = v3(y2)
        u2 = (y2 // (3 ** v2)) % 27
        check(
            v2 == m_lvl + 12 and u2 == expected_u_d2[m_lvl] and (y2 % MOD) == expected_d2[t_val][1],
            f"d3=2 mod-3^25 m={m_lvl}",
            counts,
        )
    print("Section 6 PASS: mod-3^25 period-2 self-similarity through m=10 verified (15 checks).")
    print(f"ALL CHECKS PASSED: {counts[0]}/{counts[1]}")


if __name__ == "__main__":
    main()
