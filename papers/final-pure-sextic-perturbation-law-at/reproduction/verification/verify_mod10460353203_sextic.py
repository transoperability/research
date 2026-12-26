#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-10460353203 (3^21) Final Pure-Sextic Perturbation Law, Quadratic-Tail
  Wolstenholme Block, Mod-9 Sextic Cancellation, and the Twin Repunit
  Escalation Tower Through m = 9 (v_3 = 16, 17, 18, 19, 20, >=21)

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact Hensel coefficients S_2..S_24 in Z[1/2] and their mod-10460353203
     contributions T_k = 3^(k-1) * S_k / 2 (mod 10460353203), confirming
     single new activation of T_21 = 6,973,568,802 = 2*3^20 (v_3 = 20)
     while T_22, T_23, T_24 vanish modulo 3^21 (v_3 = 22, 23, 23), plus
     exact q_k = ((T_k // 27) * 2^(-1)) mod 3^18 (23 checks).
  2. Exact binomial-series valuation thresholds bin(1/2, m) * 54^m for
     1 <= m <= 8, confirming v_3(m=6) = 19 and v_3(m=7) = 22 so 3^21 is
     the exact final pure-sextic precision before the septic term enters
     at 3^22 (8 checks).
  3. Exact mod-10460353203 final pure-sextic perturbation law:
       y(s) == gamma(s) + 27 * d(s) (mod 10460353203)
       d(s) == Q_387420489 * gamma^(-1)
               - 27*2^(-1) * Q_14348907^2 * gamma^(-3)
               + 729*2^(-1) * Q_531441^3 * gamma^(-5)
               - 98415*8^(-1) * Q_19683^4 * gamma^(-7)
               + 3720087*8^(-1) * Q_729^5 * gamma^(-9)
               + 8*3^16 * Q_9^6 * gamma^(-11) (mod 387420489)
     Cross-checks quadratic-tail Wolstenholme-block identity at
     B = 3^10 = 59,049 (P_B(0) = 4,632,925,490, S_1 = 5*3^19 =
     5,811,307,335, B*S_1 == 0 mod 3^21, B^2*e_2(B) == 0 mod 3^21),
     Q_19683^4 mod 19683, Q_729^5 mod 729, Q_9^6 mod 9, ginv11_mod9
     against direct power-series inversion (0 <= k < 120), exact match
     against direct mod-10460353203 Hensel extraction (0 mismatches), and
     confirms dropping the sextic term produces 84 mismatches (first at
     k = 12) (7 checks).
  4. Theorem 2 (mod-9 sextic cancellation law):
       - t_6(27*r + 7) == 0 (mod 9) across 1 <= r <= 100
       - t_6(81*r + 7) == 0 (mod 9) across 1 <= r <= 100
     (2 checks).
  5. Exact O(log_3 n) quadratic-tail Wolstenholme-block mod-10460353203
     evaluation across:
       (a) base block m = 122 (k = 366, 367):
           y_366 = 4,132,324,566, y_367 = 5,205,715,371 (2 checks);
       (b) d_3 = 1 branch (q' = 81*t + 46, m = 729*q' + 122, k = 3*m + 1) at
           t in {40, 121, 364, 1093, 3280, 9841} (v_3 = 16, 17, 18, 19, 20, >=21)
           (6 checks);
       (c) d_3 = 2 branch (q' = 243*t + 154) at
           t in {40, 121, 364, 1093, 3280, 9841}, confirming t=1093 splits
           (7*3^19 vs 4*3^19), t=3280 re-converges identically at
           y == 2*3^20 = 6,973,568,802 (exact v_3 = 20), and t=9841
           (k = 5,230,248,046) vanishes mod 3^21 (v_3 >= 21) (6 checks);
       (d) t_5(k) == 0 (mod 729) and t_6(k) == 0 (mod 9) at all twelve
           repunit witnesses (2 checks).
Grand total: 23 + 8 + 7 + 2 + 2 + 6 + 6 + 2 = 56/56 exact checks.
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
    MOD = 10460353203    # 3^21
    MOD_D = 387420489    # 3^18
    MOD_Q = 14348907     # 3^15
    MOD_C = 531441       # 3^12
    MOD_4 = 19683        # 3^9
    MOD_5 = 729          # 3^6
    MOD_6 = 9            # 3^2
    B = 59049            # 3^10

    # Section 1: Exact Hensel contributions T_2..T_24 mod 10460353203 (23 checks)
    S = compute_exact_S(25)
    expected_T = {
        2: (2615088294, 3, 48427561),
        3: (1307544228, 3, 24213782),
        4: (1961315073, 3, 230030894),
        5: (2288221488, 4, 42374472),
        6: (3595402485, 6, 260291772),
        7: (7361385138, 7, 136321947),
        8: (8496523431, 7, 351053271),
        9: (7371992088, 9, 136518372),
        10: (7476961527, 10, 332172495),
        11: (1124529156, 12, 20824614),
        12: (1263235257, 12, 217103490),
        13: (3990590469, 13, 267610068),
        14: (3384747729, 13, 256390758),
        15: (1961017290, 14, 36315135),
        16: (3572877843, 16, 259874649),
        17: (1549681956, 18, 28697814),
        18: (4649045868, 19, 86093442),
        19: (7748409780, 18, 143489070),
        20: (9298091736, 19, 172186884),
        21: (6973568802, 20, 129140163),
        22: (0, 22, 0),
        23: (0, 23, 0),
        24: (0, 23, 0),
    }
    inv2_d = pow(2, -1, MOD_D)
    Q_list = [0, 0]
    for k in range(2, 25):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        qk = ((tk // 27) * inv2_d) % MOD_D if tk != 0 else 0
        exp_t, exp_v, exp_q = expected_T[k]
        check(tk == exp_t and vk == exp_v and qk == exp_q, f"T_{k}, q_{k} mod 3^21", counts)
        Q_list.append(qk)
    print("Section 1 PASS: T_2..T_24 and q_k mod 3^18 verified (23 checks); T_21 activates at v_3=20.")

    # Section 2: Binomial-series valuations bin(1/2, m) * 54^m for 1 <= m <= 8 (8 checks)
    expected_v3_bin = {1: 3, 2: 6, 3: 9, 4: 12, 5: 15, 6: 19, 7: 22, 8: 25}
    for m in range(1, 9):
        b = Fraction(1, 1)
        for j in range(m):
            b *= (Fraction(1, 2) - j) / (j + 1)
        term = b * (54 ** m)
        vm = v3(term.numerator) - v3(term.denominator)
        check(vm == expected_v3_bin[m], f"v3(bin(1/2,{m})*54^{m}) == {expected_v3_bin[m]}", counts)
    print("Section 2 PASS: Final pure-sextic ceiling v_3(m=7)=22 verified (8 checks).")

    # Quadratic-tail Wolstenholme-block unit factorial tables mod 3^21 (B = 3^10 = 59,049)
    p0 = 1
    s1_acc = 0
    s1_m3 = 0
    s2_m3 = 0
    pref = [1] * (B + 1)
    s1_pref = [0] * (B + 1)
    e2_pref = [0] * (B + 1)
    for j in range(1, B + 1):
        if j % 3 != 0:
            invj = pow(j, -1, MOD)
            p0 = (p0 * j) % MOD
            s1_acc = (s1_acc + invj) % MOD
            s1_m3 = (s1_m3 + (j % 3)) % 3
            s2_m3 = (s2_m3 + 1) % 3
        pref[j] = p0
        s1_pref[j] = s1_acc
        e2_pref[j] = ((s1_m3 * s1_m3 - s2_m3) * 2) % 3

    def u3_fact_mod21(n):
        res = 1
        while n > 0:
            q, r = divmod(n, B)
            if q:
                res = (res * pow(p0, q, MOD)) % MOD
            qB = q * B
            q_m3 = q % 3
            corr = (
                1 + qB * s1_pref[r] + ((q_m3 * q_m3 * e2_pref[r]) % 3) * (B * B)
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
        u_num = u3_fact_mod21(2 * k) % mod
        u_den = u3_fact_mod21(k) % mod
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

    def ginv11_mod9(k):
        if k < 0:
            return 0
        c = comb_2k_k_mod(k, 243, 5)
        num = (
            c
            * ((2 * k + 1) % 243)
            * ((2 * k + 3) % 243)
            * ((2 * k + 5) % 243)
            * ((2 * k + 7) % 243)
            * ((2 * k + 9) % 243)
        ) % 243
        val = (num // 27) % 9
        return (pow(-pow(8, -1, 9), k, 9) * val * pow(35, -1, 9)) % 9

    # Section 3: Sextic law, Wolstenholme sum, helpers, and Q powers (7 checks)
    check(
        p0 == 4632925490
        and s1_acc == 5811307335
        and (B * s1_acc) % MOD == 0
        and e2_pref[B] == 0,
        "Quadratic-tail Wolstenholme block identity at B=59049 mod 3^21",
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
        8: 8866, 9: 5507, 10: 1454, 11: 3731, 12: 16084, 13: 19366, 14: 14720,
        15: 18028, 16: 9052, 17: 4548, 18: 17442, 19: 1809, 20: 5751, 21: 2187,
        22: 8748, 23: 15309,
    }
    expected_Q5 = {
        10: 532, 11: 28, 12: 113, 13: 406, 14: 267, 15: 670, 16: 123, 17: 103,
        18: 448, 19: 679, 20: 323, 21: 327, 22: 126, 23: 216, 24: 648,
    }
    expected_Q6 = {
        12: 1, 13: 3, 15: 1, 16: 6, 17: 3, 18: 5, 19: 6, 20: 6, 21: 8, 23: 6,
        24: 1,
    }
    check(Q_4p == expected_Q4, "Q_19683^4 mod 19683", counts)
    check(Q_5p == expected_Q5, "Q_729^5 mod 729", counts)
    check(Q_6p == expected_Q6, "Q_9^6 mod 9", counts)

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
        all(ginv11_mod9(k) == g11[k] for k in range(L)),
        "ginv11_mod9 matches series inverse (0 <= k < 120)",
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

    check(mis_sextic == 0, "Sextic law matches Hensel mod 3^21 (0 <= k < 120)", counts)
    check(
        mis_quintic == 84 and first_mis == 12,
        "Dropping sextic term yields 84 mismatches starting at k=12",
        counts,
    )
    print("Section 3 PASS: Final pure-sextic law & quadratic-tail Wolstenholme verified (7 checks).")

    # Section 4: Mod-9 sextic cancellation law (2 checks)
    def eval_t6_mod9(k):
        return sum(c * ginv11_mod9(k - i) for i, c in Q_6p.items()) % MOD_6

    check(
        all(eval_t6_mod9(27 * r + 7) == 0 for r in range(1, 101)),
        "t_6(27r+7) == 0 mod 9 for 1 <= r <= 100",
        counts,
    )
    check(
        all(eval_t6_mod9(81 * r + 7) == 0 for r in range(1, 101)),
        "t_6(81r+7) == 0 mod 9 for 1 <= r <= 100",
        counts,
    )
    print("Section 4 PASS: Mod-9 sextic cancellation verified (2 checks).")

    # Section 5: O(log_3 n) Wolstenholme-block mod-10460353203 witness evaluation (16 checks)
    def eval_y_mod21(k):
        tt1 = sum(c * ginv1(k - i, MOD_D, 18) for i, c in Q_d.items()) % MOD_D
        tt2 = sum(c * ginv3(k - i, MOD_Q, 15) for i, c in Q_sq.items()) % MOD_Q
        tt3 = sum(c * ginv5(k - i, MOD_C, 13) for i, c in Q_cb.items()) % MOD_C
        tt4 = sum(c * ginv7(k - i, MOD_4, 10) for i, c in Q_4p.items()) % MOD_4
        tt5 = sum(c * ginv9(k - i, MOD_5, 7) for i, c in Q_5p.items()) % MOD_5
        tt6 = sum(c * ginv11_mod9(k - i) for i, c in Q_6p.items()) % MOD_6
        d_val = (tt1 + c2 * tt2 + c3 * tt3 + c4 * tt4 + c5 * tt5 + c6 * tt6) % MOD_D
        gk = (
            pow(-pow(8, -1, MOD), k, MOD)
            * (-1)
            * pow(2 * k - 1, -1, MOD)
            * comb_2k_k_mod(k, MOD, 21)
        ) % MOD
        return (gk + 27 * d_val) % MOD, tt5, tt6

    y366, _, _ = eval_y_mod21(366)
    y367, _, _ = eval_y_mod21(367)
    check(y366 == 4132324566, "Base block k=366 mod 3^21", counts)
    check(y367 == 5205715371, "Base block k=367 mod 3^21", counts)

    expected_d1 = {
        40: (7186849, 86093442),
        121: (21535756, 10202072877),
        364: (64582477, 774840978),
        1093: (193722640, 8135830269),
        3280: (581143129, 6973568802),
        9841: (1743404596, 0),
    }
    expected_d2 = {
        40: (21594805, 1764915561),
        121: (64641526, 5165606520),
        364: (193781689, 5423886846),
        1093: (581202178, 4649045868),
        3280: (1743463645, 6973568802),
        9841: (5230248046, 0),
    }

    t5_ok = True
    t6_ok = True
    for t_val, (exp_k, exp_y) in expected_d1.items():
        k_val = 3 * (729 * (81 * t_val + 46) + 122) + 1
        y_val, tt5, tt6 = eval_y_mod21(k_val)
        check(k_val == exp_k and y_val == exp_y, f"d3=1 witness t={t_val}", counts)
        if tt5 != 0:
            t5_ok = False
        if tt6 != 0:
            t6_ok = False

    for t_val, (exp_k, exp_y) in expected_d2.items():
        k_val = 3 * (729 * (243 * t_val + 154) + 122) + 1
        y_val, tt5, tt6 = eval_y_mod21(k_val)
        check(k_val == exp_k and y_val == exp_y, f"d3=2 witness t={t_val}", counts)
        if tt5 != 0:
            t5_ok = False
        if tt6 != 0:
            t6_ok = False

    check(t5_ok, "t_5 == 0 mod 729 at all 12 repunit witnesses", counts)
    check(t6_ok, "t_6 == 0 mod 9 at all 12 repunit witnesses", counts)
    print("Section 5 PASS: Base block & twin repunit tower m=4..9 verified (16 checks).")
    print(f"ALL CHECKS PASSED: {counts[0]}/{counts[1]}")


if __name__ == "__main__":
    main()
