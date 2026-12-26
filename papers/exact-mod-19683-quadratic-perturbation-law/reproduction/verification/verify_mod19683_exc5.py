#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Exact Mod-19683 Quadratic Perturbation Law and Symmetry Breaking
  at the Third Ternary Digit on the Excess-5 Branch of the Odd-Cycle
  Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_11 in Z[1/2] and their mod-19683
     contributions 3^(k-1) * S_k / 2 (mod 19683), confirming degree-8 truncation
     for all k >= 9 (S_9 = 194244099/256, S_10 = -1314268071/256,
     S_11 = 18071666091/512 all vanish mod 19683) (10 checks).
  2. Exact mod-19683 quadratic perturbation law
       y(s) == gamma(s) + 27 * d(s) (mod 19683)
     with d(s) == (Q_729(s) - 27 * 2^(-1) * q_27(s)) * gamma(s)^(-1) (mod 729)
     and q_27(s) == Q_27(s)^2 * gamma(s)^(-3) (mod 27) (exact since 27^3 = 19683),
     verified against direct mod-19683 Hensel extraction across 0 <= k < 150
     plus exact polynomial Q_27(s)^2 mod 27 (2 checks).
  3. Direct mod-19683 Hensel triple at m = 122 giving [16497, 14580, 13824]
     with v_3 = [3, 6, 3] (1 check).
  4. Fast Granville-Lucas mod-19683 evaluation across 18 core excess-5 blocks
     q' = 9*r + 1 (0 <= r < 18, m = 729*q' + 122, k = 3*m + 1), verifying:
     (a) mod-6561 vanishing y_{3m+1} == 0 (mod 6561) on all 18 blocks,
     (b) exact third-digit symmetry-breaking law:
           y_{3m+1} == 2 * 6561 * b_{floor(r/3)} * [r mod 3 != 2] (mod 19683)
         locking both d_2 = 0 and d_2 = 1 at v_3 = 8 and vanishing d_2 = 2 to
         v_3 >= 9 (18 checks).
Grand total: 10 + 2 + 1 + 18 = 31/31 exact checks.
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
    """Exact 3-free part of n! modulo mod = 3^e via Granville's identity."""
    res = 1
    while n > 0:
        q, r = divmod(n, mod)
        if q & 1:
            res = (mod - res) % mod
        res = (res * pref[r]) % mod
        n //= 3
    return res


def comb_2k_k_mod(k, mod, pref):
    if k < 0:
        return 0
    e = v3_fact(2 * k) - 2 * v3_fact(k)
    if e >= 9 and mod == 19683:
        return 0
    u_num = u3_fact_mod(2 * k, mod, pref)
    u_den = u3_fact_mod(k, mod, pref)
    inv_den = pow(u_den, -1, mod)
    return (pow(3, e, mod) * u_num * inv_den * inv_den) % mod


def a_mod(k, mod, pref):
    return (pow(-pow(8, -1, mod), k, mod) * comb_2k_k_mod(k, mod, pref)) % mod


def ginv3_mod(k, mod, pref):
    return (
        pow(-pow(8, -1, mod), k, mod)
        * ((2 * k + 1) % mod)
        * comb_2k_k_mod(k, mod, pref)
    ) % mod


def gamma_exact_mod(k, mod, pref_hi, mod_hi):
    if k == 0:
        return 1
    denom = 2 * k - 1
    t = v3(denom)
    if t == 0:
        c = comb_2k_k_mod(k, mod, pref_hi)
        inv_d = pow(denom, -1, mod)
        sgn = 1 if (k - 1) % 2 == 0 else -1
        return (sgn * pow(pow(8, -1, mod), k, mod) * c * inv_d) % mod
    # Lift modulus by 3^t so exact cancellation is performed in integers
    e_c = v3_fact(2 * k) - 2 * v3_fact(k)
    assert_free_e = e_c - t
    u_num = u3_fact_mod(2 * k, mod_hi, pref_hi)
    u_den = u3_fact_mod(k, mod_hi, pref_hi)
    inv_u_den = pow(u_den, -1, mod_hi)
    c_unit = (u_num * inv_u_den * inv_u_den) % mod_hi
    d_unit = denom // (3 ** t)
    inv_d_unit = pow(d_unit, -1, mod_hi)
    sgn = 1 if (k - 1) % 2 == 0 else -1
    val = (
        sgn
        * pow(3, assert_free_e, mod)
        * pow(pow(8, -1, mod), k, mod)
        * (c_unit % mod)
        * (inv_d_unit % mod)
    ) % mod
    return val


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
    MOD = 19683      # 3^9
    MOD_D = 729      # 3^6
    MOD_Q = 27       # 3^3

    # Section 1: Exact S_2..S_11 and mod-19683 truncation (10 checks)
    S = compute_exact_S(12)
    expected_S = {
        2: Fraction(-9, 2),
        3: Fraction(69, 4),
        4: Fraction(-683, 8),
        5: Fraction(7595, 16),
        6: Fraction(-45291, 16),
        7: Fraction(566193, 32),
        8: Fraction(-14643131, 128),
        9: Fraction(194244099, 256),
        10: Fraction(-1314268071, 256),
        11: Fraction(18071666091, 512),
    }
    expected_mod19683 = {
        2: 4914,
        3: 2538,
        4: 2538,
        5: 13689,
        6: 7290,
        7: 2187,
        8: 2187,
        9: 0,
        10: 0,
        11: 0,
    }
    Q729 = [0] * 9
    for k in range(2, 12):
        term = S[k] * (3 ** (k - 1)) / 2
        val = (term.numerator * pow(term.denominator, -1, MOD)) % MOD
        check(
            S[k] == expected_S[k] and val == expected_mod19683[k],
            f"exact_S_mod19683_{k}",
            counts,
        )
        if k <= 8:
            Q729[k] = ((val * pow(2, -1, MOD)) % MOD) // 27

    # Section 2: Quadratic closed form vs Hensel mod 19683 (0..149) + Q27_sq (2 checks)
    Q27 = [q % MOD_Q for q in Q729]
    Q27_sq = [0] * 11
    for i in range(len(Q27)):
        for j in range(len(Q27)):
            if i + j < 11:
                Q27_sq[i + j] = (Q27_sq[i + j] + Q27[i] * Q27[j]) % MOD_Q
    check(
        Q27_sq == [0, 0, 0, 0, 19, 22, 17, 11, 10, 15, 9],
        "Q27_sq_mod27",
        counts,
    )

    pref_19683 = build_unit_fact_prefix(MOD)
    pref_729 = pref_19683[: MOD_D + 1]
    pref_27 = pref_19683[: MOD_Q + 1]
    inv2_D = pow(2, -1, MOD_D)

    N_check = 150
    y_hensel = compute_hensel_y_mod(N_check, MOD)
    y_cf = []
    for k in range(N_check):
        tlin = (
            sum(Q729[i] * a_mod(k - i, MOD_D, pref_729) for i in range(2, 9) if k - i >= 0)
            % MOD_D
        )
        q27 = (
            sum(
                Q27_sq[i] * ginv3_mod(k - i, MOD_Q, pref_27)
                for i in range(len(Q27_sq))
                if k - i >= 0 and Q27_sq[i] != 0
            )
            % MOD_Q
        )
        d = (tlin - 27 * inv2_D * q27) % MOD_D
        y_cf.append((gamma_exact_mod(k, MOD, pref_19683, MOD) + 27 * d) % MOD)
    check(y_cf == y_hensel, "mod19683_quad_closed_form_0_149", counts)

    # Section 3: Direct mod-19683 Hensel triple at m = 122 (1 check)
    y_122_full = compute_hensel_y_mod(370, MOD)
    t122 = y_122_full[366:369]
    check(
        t122 == [16497, 14580, 13824] and [v3(x) for x in t122] == [3, 6, 3],
        "m122_hensel_triple_mod19683",
        counts,
    )

    # Section 4: 18 core blocks q' = 9*r + 1 (0 <= r < 18) via Granville-Lucas (18 checks)
    samples = []
    for r in range(18):
        qp = 9 * r + 1
        m = 729 * qp + 122
        idx = 3 * m + 1
        tlin = sum(Q729[i] * a_mod(idx - i, MOD_D, pref_729) for i in range(2, 9)) % MOD_D
        q27 = (
            sum(
                Q27_sq[i] * ginv3_mod(idx - i, MOD_Q, pref_27)
                for i in range(len(Q27_sq))
                if Q27_sq[i] != 0
            )
            % MOD_Q
        )
        d = (tlin - 27 * inv2_D * q27) % MOD_D
        gm = gamma_exact_mod(idx, MOD, pref_19683, MOD)
        y19683 = (gm + 27 * d) % MOD
        pred = (2 * 6561 * b_mod3(r // 3) * (1 if (r % 3) != 2 else 0)) % MOD
        ok = (y19683 % 6561 == 0) and (y19683 == pred)
        check(ok, f"exc5_mod19683_r{r}_q{qp}", counts)
        samples.append((qp, r % 3, y19683))

    print(f"CHECKS_PASSED: {counts[0]}/{counts[1]}")
    print(f"Q729_COEFFS: {Q729}")
    print(f"Q27_SQ: {Q27_sq}")
    print(f"M122_Y19683: {t122}")
    print(f"FIRST_DOUBLE_ZERO_Q1_M851_Y2554: {samples[0][2]}")
    print(f"SAMPLES_18: {samples}")


if __name__ == "__main__":
    main()
