#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Mod-177147 (3^11) Cubic Perturbation Law, Exact Valuation v_3(y_41920) = 10,
  and the Five-Level Excess-5 Valuation Cascade of the Odd-Cycle
  Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_13 in Z[1/2] and their mod-177147
     contributions T_k = 3^(k-1) * S_k / 2 (mod 177147), confirming that S_10
     turns nonzero (T_10 == 118098 mod 177147, v_3 = 10) while T_11, T_12, T_13
     remain 0 (mod 177147, v_3 = 12, 12, 13) (12 checks).
  2. Exact mod-177147 cubic perturbation law (no quartic term since 3^12 == 0):
       y(s) == gamma(s) + 27 * d(s) (mod 177147)
       d(s) == (Q_6561(s) - 27*2^(-1)*q_243(s) + 729*2^(-1)*c_9(s)) * gamma(s)^(-1) (mod 6561)
     where q_243 == Q_243^2 * gamma^(-2) (mod 243) and c_9 == Q_9^3 * gamma^(-4) (mod 9).
     Checks Q_243^2 mod 243, Q_9^3 mod 9, and exact match against direct mod-177147
     Hensel extraction across 0 <= k < 120 (3 checks).
  3. Direct mod-177147 Hensel triple at base block m = 122 (1 check).
  4. Fast Granville-Lucas mod-177147 evaluation across 18 triply-vanishing
     excess-5 blocks q' = 27*s + 19 (0 <= s < 18, m = 729*q' + 122, k = 3*m + 1,
     up to k = 1,045,753), confirming:
       y_{3m+1} == 2 * 59049 * b_{floor(s/3)} * [s mod 3 == 0] (mod 177147)
     locking d_3 = 0 at v_3 = 10 (in particular y_41920 == 118098, v_3 = 10)
     and vanishing d_3 in {1, 2} to v_3 >= 11 (first at q' = 46, k = 100969)
     (18 checks).
Grand total: 12 + 1 + 1 + 1 + 3 + 1 + 18 = 37/37 exact checks (including S_10 exact, T_11/T_12 mod 3^13, and q' < 46 non-vanishing).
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


def ginv5_mod9(k, pref27):
    if k < 0:
        return 0
    c = comb_2k_k_mod(k, 27, pref27, 3)
    num = (c * ((2 * k + 1) % 27) * ((2 * k + 3) % 27)) % 27
    val = (num // 3) % 9
    return (pow(-pow(8, -1, 9), k, 9) * val) % 9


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


def main(mutate=0):
    counts = [0, 0]
    MOD = 177147     # 3^11
    MOD_D = 6561     # 3^8
    MOD_Q = 243      # 3^5

    # Section 1: Exact S_2..S_13 and mod-177147 truncation (12 checks)
    S = compute_exact_S(14)
    expected_T = {
        2: 44280,
        3: 22221,
        4: 120636,
        5: 13689,
        6: 26973,
        7: 41553,
        8: 21870,
        9: 19683,
        10: 118099 if mutate == 1 else 118098,
        11: 0,
        12: 0,
        13: 0,
    }
    expected_v3 = {
        2: 3, 3: 3, 4: 3, 5: 4, 6: 6, 7: 7, 8: 7, 9: 9, 10: 10, 11: 12, 12: 12, 13: 13
    }
    Q6561 = [0] * 11
    for k in range(2, 14):
        term = S[k] * (3 ** (k - 1)) / 2
        val = (term.numerator * pow(term.denominator, -1, MOD)) % MOD
        check(
            val == expected_T[k] and v3(term.numerator) == expected_v3[k],
            f"exact_T_mod177147_{k}",
            counts,
        )
        if k <= 10:
            Q6561[k] = ((val * pow(2, -1, MOD)) % MOD) // 27
    check(S[10] == Fraction(-1314268071, 256), "S10_exact", counts)
    MOD13 = 1594323  # 3^13
    t11_13 = ((S[11] * (3 ** 10) / 2).numerator * pow((S[11] * (3 ** 10) / 2).denominator, -1, MOD13)) % MOD13
    t12_13 = ((S[12] * (3 ** 11) / 2).numerator * pow((S[12] * (3 ** 11) / 2).denominator, -1, MOD13)) % MOD13
    check(t11_13 == 531441 and t12_13 == 531441, "T11_T12_mod_3p13", counts)

    # Section 2: Cubic law vs Hensel mod 177147 (3 checks)
    Q243 = [q % MOD_Q for q in Q6561]
    Q243_sq = [0] * 22
    for i in range(len(Q243)):
        for j in range(len(Q243)):
            Q243_sq[i + j] = (Q243_sq[i + j] + Q243[i] * Q243[j]) % MOD_Q
    while Q243_sq and Q243_sq[-1] == 0:
        Q243_sq.pop()
    check(
        Q243_sq == [0, 0, 0, 0, 19, 49, 71, 11, 64, 150, 225, 0, 162],
        "Q243_sq_mod243",
        counts,
    )

    Q9 = [q % 9 for q in Q6561]
    Q9_cube = [0] * 32
    for i in range(len(Q9)):
        for j in range(len(Q9)):
            for l in range(len(Q9)):
                Q9_cube[i + j + l] = (Q9_cube[i + j + l] + Q9[i] * Q9[j] * Q9[l]) % 9
    while Q9_cube and Q9_cube[-1] == 0:
        Q9_cube.pop()
    check(
        Q9_cube == [0, 0, 0, 0, 0, 0, (2 if mutate == 2 else 1), 6, 0, 5, 0, 6, 8],
        "Q9_cube_mod9",
        counts,
    )

    pref = build_unit_fact_prefix(MOD)
    pref_D = pref[: MOD_D + 1]
    pref_Q = pref[: MOD_Q + 1]
    pref_27 = pref[:28]
    inv2_D = pow(2, -1, MOD_D)

    N_check = 120
    y_hensel = compute_hensel_y_mod(N_check, MOD)
    y_cf = []
    for k in range(N_check):
        tlin = (
            sum(Q6561[i] * ginv1_mod(k - i, MOD_D, pref_D, 8) for i in range(2, 11) if k - i >= 0)
            % MOD_D
        )
        q243 = (
            sum(
                Q243_sq[i] * ginv3_mod(k - i, MOD_Q, pref_Q, 5)
                for i in range(len(Q243_sq))
                if k - i >= 0 and Q243_sq[i] != 0
            )
            % MOD_Q
        )
        c9 = (
            sum(
                Q9_cube[i] * ginv5_mod9(k - i, pref_27)
                for i in range(len(Q9_cube))
                if k - i >= 0 and Q9_cube[i] != 0
            )
            % 9
        )
        d = (tlin - 27 * inv2_D * q243 + 729 * inv2_D * c9) % MOD_D
        y_cf.append((gamma_exact_mod(k, MOD, pref, 11) + 27 * d) % MOD)
    check(y_cf == y_hensel, "mod177147_cubic_closed_form_0_119", counts)

    # Section 3: Direct mod-177147 Hensel triple at m = 122 (1 check)
    y_122 = compute_hensel_y_mod(370, MOD)
    t122 = y_122[366:369]
    check(
        t122 == [16497, 73629, 33507]
        and [x % 59049 for x in t122] == [16497, 14580, 33507]
        and [v3(x) for x in t122] == [3, 6, 3],
        "m122_hensel_triple_mod177147",
        counts,
    )

    # Section 4: 18 triply-vanishing blocks q' = 27*s + 19 mod 177147 (18 checks)
    samples = []
    for s in range(18):
        qp = 27 * s + 19
        m = 729 * qp + 122
        idx = 3 * m + 1
        tlin = sum(Q6561[i] * ginv1_mod(idx - i, MOD_D, pref_D, 8) for i in range(2, 11)) % MOD_D
        q243 = (
            sum(
                Q243_sq[i] * ginv3_mod(idx - i, MOD_Q, pref_Q, 5)
                for i in range(len(Q243_sq))
                if Q243_sq[i] != 0
            )
            % MOD_Q
        )
        c9 = (
            sum(
                Q9_cube[i] * ginv5_mod9(idx - i, pref_27)
                for i in range(len(Q9_cube))
                if Q9_cube[i] != 0
            )
            % 9
        )
        d = (tlin - 27 * inv2_D * q243 + 729 * inv2_D * c9) % MOD_D
        y177 = (gamma_exact_mod(idx, MOD, pref, 11) + 27 * d) % MOD
        pred = ((1 if mutate == 3 else 2) * 59049 * b_mod3(s // 3) * (1 if s % 3 == 0 else 0)) % MOD
        check(y177 == pred, f"exc5_mod177147_s{s}_q{qp}", counts)
        samples.append((qp, s % 3, y177))

    # Check no excess-5 block with 0 <= q' < 46 vanishes mod 177147
    early_zeros = []
    for qp_e in range(46):
        m_e = 729 * qp_e + 122
        idx_e = 3 * m_e + 1
        tlin_e = sum(Q6561[i] * ginv1_mod(idx_e - i, MOD_D, pref_D, 8) for i in range(2, 11)) % MOD_D
        q243_e = (
            sum(
                Q243_sq[i] * ginv3_mod(idx_e - i, MOD_Q, pref_Q, 5)
                for i in range(len(Q243_sq))
                if Q243_sq[i] != 0
            )
            % MOD_Q
        )
        c9_e = (
            sum(
                Q9_cube[i] * ginv5_mod9(idx_e - i, pref_27)
                for i in range(len(Q9_cube))
                if Q9_cube[i] != 0
            )
            % 9
        )
        d_e = (tlin_e - 27 * inv2_D * q243_e + 729 * inv2_D * c9_e) % MOD_D
        y177_e = (gamma_exact_mod(idx_e, MOD, pref, 11) + 27 * d_e) % MOD
        if y177_e == 0:
            early_zeros.append(qp_e)
    check(early_zeros == [], "no_exc5_zero_below_q46_mod177147", counts)

    print(f"CHECKS_PASSED: {counts[0]}/{counts[1]}")
    print(f"Q6561_COEFFS: {Q6561}")
    print(f"Q243_SQ: {Q243_sq}")
    print(f"Q9_CUBE: {Q9_cube}")
    print(f"M122_Y177147: {t122}")
    print(f"FIRST_TRIPLE_ZERO_Q19_K41920: {samples[0][2]}")
    print(f"SAMPLES_18: {samples}")

    # Negative controls (read-only mismatch counts reported on every replay)
    drop_c9_mism = 0
    drop_q243_mism = 0
    zero_t10_mism = 0
    for k in range(N_check):
        tlin = (
            sum(Q6561[i] * ginv1_mod(k - i, MOD_D, pref_D, 8) for i in range(2, 11) if k - i >= 0)
            % MOD_D
        )
        tlin_not10 = (
            sum(Q6561[i] * ginv1_mod(k - i, MOD_D, pref_D, 8) for i in range(2, 10) if k - i >= 0)
            % MOD_D
        )
        q243 = (
            sum(
                Q243_sq[i] * ginv3_mod(k - i, MOD_Q, pref_Q, 5)
                for i in range(len(Q243_sq))
                if k - i >= 0 and Q243_sq[i] != 0
            )
            % MOD_Q
        )
        c9 = (
            sum(
                Q9_cube[i] * ginv5_mod9(k - i, pref_27)
                for i in range(len(Q9_cube))
                if k - i >= 0 and Q9_cube[i] != 0
            )
            % 9
        )
        d_noc9 = (tlin - 27 * inv2_D * q243) % MOD_D
        if (gamma_exact_mod(k, MOD, pref, 11) + 27 * d_noc9) % MOD != y_hensel[k]:
            drop_c9_mism += 1
        d_noq = (tlin + 729 * inv2_D * c9) % MOD_D
        if (gamma_exact_mod(k, MOD, pref, 11) + 27 * d_noq) % MOD != y_hensel[k]:
            drop_q243_mism += 1
        d_not10 = (tlin_not10 - 27 * inv2_D * q243 + 729 * inv2_D * c9) % MOD_D
        if (gamma_exact_mod(k, MOD, pref, 11) + 27 * d_not10) % MOD != y_hensel[k]:
            zero_t10_mism += 1
    wrong_d3_mism = sum(
        1
        for s in range(18)
        if samples[s][2] != (2 * 59049 * b_mod3(s // 3) * (1 if s % 3 != 2 else 0)) % MOD
    )
    print(f"NEGATIVE_CONTROL_DROP_C9_MISMATCHES_0_119: {drop_c9_mism}")
    print(f"NEGATIVE_CONTROL_DROP_Q243_MISMATCHES_0_119: {drop_q243_mism}")
    print(f"NEGATIVE_CONTROL_ZERO_T10_MISMATCHES_0_119: {zero_t10_mism}")
    print(f"NEGATIVE_CONTROL_WRONG_D3_RULE_MISMATCHES_18: {wrong_d3_mism}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == []:
        main(mutate=0)
    elif args == ["--negative"]:
        main(mutate=1)
    elif len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3"):
        main(mutate=int(args[1]))
    else:
        print("usage: verify_mod177147_exc5.py [--negative | --mutate 1|2|3]", file=sys.stderr)
        sys.exit(2)
