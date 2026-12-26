#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Onset of the Cubic Perturbation Term at Mod 59049 (3^10),
  Identical Excess-5 Cubic Cancellation, and Uniform v_3 >= 10 Jump
  on the Triply-Vanishing Branch

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_12 in Z[1/2] and their mod-59049
     contributions T_k = 3^(k-1) * S_k / 2 (mod 59049), confirming that S_9
     turns nonzero (T_9 == 19683 mod 59049, v_3 = 9) while S_10, S_11, S_12
     remain 0 (mod 59049) (11 checks).
  2. Exact mod-59049 cubic perturbation law:
       y(s) == gamma(s) + 27 * d(s) (mod 59049)
       d(s) == (Q_2187(s) - 27 * 2^(-1) * q_81(s) + 729 * 2^(-1) * c_3(s)) * gamma(s)^(-1) (mod 2187)
     where q_81(s) == Q_81(s)^2 * gamma(s)^(-3) (mod 81) and
     c_3(s) == Q_3(s)^3 * gamma(s)^(-4) (mod 3) (Frobenius Q_3^3 = s^6 + 2s^9 + 2s^12).
     Checks Q_81^2 mod 81, Q_3^3 mod 3, exact match vs direct mod-59049 Hensel
     extraction on 0 <= k < 120, AND confirms dropping c_3 breaks k = 6 (4 checks).
  3. Exact O(log_3 k) identity for [s^k] (1 - s)^(-5/2) (mod 3) verified
     against direct convolution on 0 <= k < 200 (1 check).
  4. Direct mod-59049 Hensel triple at base block m = 122 giving
     [16497, 14580, 33507] with v_3 = [3, 6, 3] (1 check).
  5. Fast Granville-Lucas mod-59049 evaluation across all 12 triply-vanishing
     excess-5 blocks q' = 27*s + 19 (0 <= s < 12, m = 729*q' + 122, k = 3*m + 1),
     confirming c_3 == 0 (mod 3) and y_{3m+1} == 0 (mod 59049) (v_3 >= 10)
     uniformly on all 12 blocks (12 checks).
Grand total: 11 + 4 + 1 + 1 + 12 = 29/29 exact checks.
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


def prefix_sum_b_mod3(M):
    if M < 0:
        return 0
    q, r = divmod(M, 3)
    return b_mod3(q) if r == 0 else 0


def ginv5_mod3_fast(k):
    res = 0
    for r in range(3):
        if k < r:
            continue
        br = b_mod3(r)
        if br == 0:
            continue
        M = (k - r) // 3
        ps = prefix_sum_b_mod3(M)
        res = (res + ((k - r + 1) % 3) * br * ps) % 3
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


def main():
    counts = [0, 0]
    MOD = 59049      # 3^10
    MOD_D = 2187     # 3^7
    MOD_Q = 81       # 3^4

    # Section 1: Exact S_2..S_12 and mod-59049 truncation (11 checks)
    S = compute_exact_S(13)
    expected_T = {
        2: 44280,
        3: 22221,
        4: 2538,
        5: 13689,
        6: 26973,
        7: 41553,
        8: 21870,
        9: 19683,
        10: 0,
        11: 0,
        12: 0,
    }
    expected_v3 = {2: 3, 3: 3, 4: 3, 5: 4, 6: 6, 7: 7, 8: 7, 9: 9, 10: 10, 11: 12, 12: 12}
    Q2187 = [0] * 10
    for k in range(2, 13):
        term = S[k] * (3 ** (k - 1)) / 2
        val = (term.numerator * pow(term.denominator, -1, MOD)) % MOD
        check(
            val == expected_T[k] and v3(term.numerator) == expected_v3[k],
            f"exact_T_mod59049_{k}",
            counts,
        )
        if k <= 9:
            Q2187[k] = ((val * pow(2, -1, MOD)) % MOD) // 27

    # Section 2: Cubic law vs Hensel mod 59049 (4 checks)
    Q81 = [q % MOD_Q for q in Q2187]
    Q81_sq = [0] * 19
    for i in range(len(Q81)):
        for j in range(len(Q81)):
            Q81_sq[i + j] = (Q81_sq[i + j] + Q81[i] * Q81[j]) % MOD_Q
    while Q81_sq and Q81_sq[-1] == 0:
        Q81_sq.pop()
    check(
        Q81_sq == [0, 0, 0, 0, 19, 49, 71, 11, 64, 69, 63],
        "Q81_sq_mod81",
        counts,
    )

    Q3 = [q % 3 for q in Q2187]
    Q3_cube = [0] * 28
    for i in range(len(Q3)):
        for j in range(len(Q3)):
            for l in range(len(Q3)):
                Q3_cube[i + j + l] = (Q3_cube[i + j + l] + Q3[i] * Q3[j] * Q3[l]) % 3
    while Q3_cube and Q3_cube[-1] == 0:
        Q3_cube.pop()
    check(
        Q3_cube == [0, 0, 0, 0, 0, 0, 1, 0, 0, 2, 0, 0, 2],
        "Q3_cube_frobenius_mod3",
        counts,
    )

    pref = build_unit_fact_prefix(MOD)
    pref_D = pref[: MOD_D + 1]
    pref_Q = pref[: MOD_Q + 1]
    inv2_D = pow(2, -1, MOD_D)

    N_check = 120
    y_hensel = compute_hensel_y_mod(N_check, MOD)
    y_cf = []
    y_nocubic = []
    for k in range(N_check):
        tlin = (
            sum(Q2187[i] * ginv1_mod(k - i, MOD_D, pref_D, 7) for i in range(2, 10) if k - i >= 0)
            % MOD_D
        )
        q81 = (
            sum(
                Q81_sq[i] * ginv3_mod(k - i, MOD_Q, pref_Q, 4)
                for i in range(len(Q81_sq))
                if k - i >= 0 and Q81_sq[i] != 0
            )
            % MOD_Q
        )
        c3 = (
            sum(
                Q3_cube[i] * ginv5_mod3_fast(k - i)
                for i in range(len(Q3_cube))
                if k - i >= 0 and Q3_cube[i] != 0
            )
            % 3
        )
        gm = gamma_exact_mod(k, MOD, pref, 10)
        d = (tlin - 27 * inv2_D * q81 + 729 * inv2_D * c3) % MOD_D
        d_nc = (tlin - 27 * inv2_D * q81) % MOD_D
        y_cf.append((gm + 27 * d) % MOD)
        y_nocubic.append((gm + 27 * d_nc) % MOD)
    check(y_cf == y_hensel, "mod59049_cubic_closed_form_0_119", counts)
    check(y_nocubic[6] != y_hensel[6], "cubic_term_essential_at_k6", counts)

    # Section 3: Fast ginv5_mod3 identity vs direct convolution (1 check)
    conv_ok = all(
        ginv5_mod3_fast(k)
        == sum(b_mod3(j) * ((k - j + 1) % 3) for j in range(k + 1)) % 3
        for k in range(200)
    )
    check(conv_ok, "ginv5_mod3_fast_0_199", counts)

    # Section 4: Direct mod-59049 Hensel triple at m = 122 (1 check)
    y_122 = compute_hensel_y_mod(370, MOD)
    t122 = y_122[366:369]
    check(
        t122 == [16497, 14580, 33507] and [v3(x) for x in t122] == [3, 6, 3],
        "m122_hensel_triple_mod59049",
        counts,
    )

    # Section 5: 12 triply-vanishing blocks q' = 27*s + 19 mod 59049 (12 checks)
    samples = []
    for s in range(12):
        qp = 27 * s + 19
        m = 729 * qp + 122
        idx = 3 * m + 1
        tlin = sum(Q2187[i] * ginv1_mod(idx - i, MOD_D, pref_D, 7) for i in range(2, 10)) % MOD_D
        q81 = (
            sum(
                Q81_sq[i] * ginv3_mod(idx - i, MOD_Q, pref_Q, 4)
                for i in range(len(Q81_sq))
                if Q81_sq[i] != 0
            )
            % MOD_Q
        )
        c3 = (
            sum(
                Q3_cube[i] * ginv5_mod3_fast(idx - i)
                for i in range(len(Q3_cube))
                if Q3_cube[i] != 0
            )
            % 3
        )
        d = (tlin - 27 * inv2_D * q81 + 729 * inv2_D * c3) % MOD_D
        y59049 = (gamma_exact_mod(idx, MOD, pref, 10) + 27 * d) % MOD
        check(c3 == 0 and y59049 == 0, f"triply_vanishing_s{s}_q{qp}", counts)
        samples.append((qp, idx, c3, y59049))

    print(f"CHECKS_PASSED: {counts[0]}/{counts[1]}")
    print(f"Q2187_COEFFS: {Q2187}")
    print(f"Q81_SQ: {Q81_sq}")
    print(f"Q3_CUBE: {Q3_cube}")
    print(f"M122_Y59049: {t122}")
    print(f"NO_CUBIC_MISMATCH_COUNT_0_119: {sum(1 for a, b in zip(y_nocubic, y_hensel) if a != b)}")
    print(f"SAMPLES_12: {samples}")


if __name__ == "__main__":
    main()
