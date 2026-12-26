#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-531441 (3^12) Cubic Perturbation Law, Quartic Barrier Theorem,
  and the Six-Level Excess-5 Valuation Cascade of the Odd-Cycle
  Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_15 in Z[1/2] and their mod-531441
     contributions T_k = 3^(k-1) * S_k / 2 (mod 531441), confirming that T_11..T_15
     all vanish modulo 531441 with valuations v_3 = 12, 12, 13, 13, 14 (14 checks).
  2. Exact mod-531441 cubic perturbation law (no quartic term since 27^4 = 3^12 == 0):
       y(s) == gamma(s) + 27 * d(s) (mod 531441)
       d(s) == Q_19683 * gamma^(-1) - 27*2^(-1) * Q_729^2 * gamma^(-3)
               + 729*2^(-1) * Q_27^3 * gamma^(-5) (mod 19683)
     Checks Q_729^2 mod 729, Q_27^3 mod 27, and exact match against direct mod-531441
     Hensel extraction across 0 <= k < 120 (3 checks).
  3. Direct mod-531441 Hensel triple at base block m = 122 (k = 366, 367, 368) (1 check).
  4. Fast Granville-Lucas mod-531441 evaluation across:
       (a) all 18 quadruply-vanishing excess-5 blocks q' = 27*s + 19
           (0 <= s < 27, s mod 3 != 0, up to k = 1,577,194), confirming that every
           d_3 = 1 block vanishes to v_3 >= 12 (first at q' = 46, k = 100969) and
           every d_3 = 2 block obeys y == 177147 * b_{s//9} * [s mod 9 == 2]
           (18 checks);
       (b) 12 Lucas-locked d_3 = 2 blocks q' = 243*t + 73 (0 <= t < 12, up to
           k = 6,005,869), confirming y_{3m+1} == 177147 * b_t (mod 531441) and
           exact valuation v_3(y_{160018}) = 11 at q' = 73 (12 checks).
Grand total: 14 + 3 + 1 + 18 + 12 = 48/48 exact checks.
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


def ginv5_mod27(k, pref81):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 81, pref81, 4)
    num = (c * ((2 * k + 1) % 81) * ((2 * k + 3) % 81)) % 81
    val = (num // 3) % 27
    return (pow(-pow(8, -1, 27), k, 27) * val) % 27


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
    MOD = 531441   # 3^12
    MOD_D = 19683  # 3^9
    MOD_Q = 729    # 3^6
    MOD_C = 27     # 3^3

    # Section 1: Exact S_2..S_15 and mod-531441 truncation (14 checks)
    S = compute_exact_S(16)
    expected_T = {
        2: (398574, 3),
        3: (199368, 3),
        4: (297783, 3),
        5: (367983, 4),
        6: (204120, 6),
        7: (395847, 7),
        8: (376164, 7),
        9: (373977, 9),
        10: (118098, 10),
        11: (0, 12),
        12: (0, 12),
        13: (0, 13),
        14: (0, 13),
        15: (0, 14),
    }
    for k in range(2, 16):
        num, den = S[k].numerator, S[k].denominator
        vk = (k - 1) + v3(num) - v3(den)
        tk = (
            (pow(3, k - 1, MOD) * (num % MOD)) * pow((2 * den) % MOD, -1, MOD)
        ) % MOD
        exp_t, exp_v = expected_T[k]
        check(tk == exp_t and vk == exp_v, f"T_{k} mod 531441", counts)
    print("Section 1 PASS: T_2..T_15 mod 531441 verified (14 checks); T_11..T_15 vanish.")

    # Section 2: Cubic perturbation law mod 531441 vs direct Hensel (3 checks)
    Q_list = [0, 0, 7381, 3692, 15356, 16656, 3780, 17172, 6966, 16767, 2187]
    Q_dict = {i: v for i, v in enumerate(Q_list) if v != 0}
    Q_sq = poly_mul_dict(Q_dict, Q_dict, MOD_Q)
    Q_sq_c = poly_mul_dict(
        {k: v % MOD_C for k, v in Q_dict.items()},
        {k: v % MOD_C for k, v in Q_dict.items()},
        MOD_C,
    )
    Q_cube = poly_mul_dict(Q_sq_c, {k: v % MOD_C for k, v in Q_dict.items()}, MOD_C)

    expected_Q_sq = {
        4: 262, 5: 535, 6: 557, 7: 254, 8: 307,
        9: 150, 10: 468, 11: 243, 12: 648, 13: 486,
    }
    expected_Q_cube = {6: 1, 7: 6, 8: 18, 9: 23, 11: 6, 12: 17, 13: 18}
    check(Q_sq == expected_Q_sq, "Q_729^2 mod 729", counts)
    check(Q_cube == expected_Q_cube, "Q_27^3 mod 27", counts)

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

    Q_arr = Q_list + [0] * (L - len(Q_list))
    Q_sq_arr = [Q_sq.get(i, 0) for i in range(L)]
    Q_cb_arr = [Q_cube.get(i, 0) for i in range(L)]

    t1_arr = poly_mul_trunc(Q_arr, inv_g, MOD_D)
    t2_arr = poly_mul_trunc(Q_sq_arr, inv_g3, MOD_Q)
    t3_arr = poly_mul_trunc(Q_cb_arr, inv_g5, MOD_C)
    inv2_d = pow(2, -1, MOD_D)
    d_pred = [
        (t1_arr[k] - 27 * inv2_d * t2_arr[k] + 729 * inv2_d * t3_arr[k]) % MOD_D
        for k in range(L)
    ]
    y_pred = [(gamma[k] + 27 * d_pred[k]) % MOD for k in range(L)]
    check(y_pred == y_exact, "cubic law vs direct Hensel 0<=k<120", counts)
    print("Section 2 PASS: Cubic perturbation law matches direct Hensel on 0<=k<120 (0 mismatches).")

    # Section 3: Base block m = 122 (k = 366, 367, 368) via direct Hensel mod 531441 (1 check)
    pref_hi = build_unit_fact_prefix(MOD)
    pref_d = build_unit_fact_prefix(MOD_D)
    pref_q = build_unit_fact_prefix(MOD_Q)
    pref_81 = build_unit_fact_prefix(81)

    def eval_y_531441(k):
        g = gamma_exact_mod(k, MOD, pref_hi, 12)
        t1 = sum(
            coeff * ginv1_mod(k - j, MOD_D, pref_d, 9)
            for j, coeff in Q_dict.items()
            if k >= j
        ) % MOD_D
        t2 = sum(
            coeff * ginv3_mod(k - j, MOD_Q, pref_q, 6)
            for j, coeff in Q_sq.items()
            if k >= j
        ) % MOD_Q
        t3 = sum(
            coeff * ginv5_mod27(k - j, pref_81)
            for j, coeff in Q_cube.items()
            if k >= j
        ) % MOD_C
        d = (t1 - 27 * inv2_d * t2 + 729 * inv2_d * t3) % MOD_D
        return (g + 27 * d) % MOD

    y_369 = compute_hensel_y_mod(369, MOD)
    base_triple = [y_369[366], y_369[367], y_369[368]]
    base_fast = [eval_y_531441(366), eval_y_531441(367), eval_y_531441(368)]
    check(
        base_triple == [370791, 250776, 210654] and base_fast == base_triple,
        "base block m=122 triple mod 531441",
        counts,
    )
    print(f"Section 3 PASS: m=122 triple mod 531441 = {base_triple} (v_3 = [3, 6, 3]).")

    # Section 4a: 18 quadruply-vanishing blocks q' = 27*s + 19 (0 <= s < 27, s%3 != 0)
    for s in range(27):
        if s % 3 == 0:
            continue
        qp = 27 * s + 19
        m = 729 * qp + 122
        k = 3 * m + 1
        y_val = eval_y_531441(k)
        expected = (177147 * b_mod3(s // 9)) % MOD if (s % 9 == 2) else 0
        check(y_val == expected, f"quadruple-vanish s={s} q'={qp} k={k}", counts)
    print("Section 4a PASS: 18 quadruply-vanishing blocks (0<=s<27, s%3!=0) verified.")

    # Section 4b: 12 Lucas-locked d_3 = 2 blocks q' = 243*t + 73 (0 <= t < 12)
    for t in range(12):
        qp = 243 * t + 73
        m = 729 * qp + 122
        k = 3 * m + 1
        y_val = eval_y_531441(k)
        expected = (177147 * b_mod3(t)) % MOD
        check(y_val == expected, f"d3=2 lock t={t} q'={qp} k={k}", counts)
    print("Section 4b PASS: 12 blocks q'=243t+73 (up to k=6,005,869) match 177147*b_t mod 531441.")
    print(f"TOTAL: {counts[0]}/{counts[1]} PASS")


if __name__ == "__main__":
    main()
