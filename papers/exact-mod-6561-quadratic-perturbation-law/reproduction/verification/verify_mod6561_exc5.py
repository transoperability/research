#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Exact Mod-6561 Quadratic Perturbation Law and Two-Digit Ternary Splitting
  on the Excess-5 Branch of the Odd-Cycle Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_9 in Z[1/2] and their mod-6561
     contributions 3^(k-1) * S_k / 2 (mod 6561), confirming degree-8 truncation
     R_243 = [0, 0, 182, 94, 94, 21, 27, 81, 81] and
     Q_243 = [0, 0, 91, 47, 47, 132, 135, 162, 162] (8 checks).
  2. Exact mod-6561 quadratic perturbation law y(s) == gamma(s) + 27*d(s) (mod 6561)
     with d(s) == (Q_243(s) - 27 * 2^(-1) * q_9(s)) * gamma(s)^(-1) (mod 243) and
     q_9(s) == Q_9(s)^2 * gamma(s)^(-3) (mod 9) against direct mod-6561 Hensel
     extraction across 0 <= k < 150 (1 check), plus exact polynomial
     Q_9(s)^2 == [0, 0, 0, 0, 1, 4, 8, 2, 1, 6, 0] (mod 9) (1 check; total 2).
  3. Direct mod-6561 Hensel triple at m = 122 giving [3375, 1458, 702] with
     v_3 = [3, 6, 3] (1 check).
  4. Exact mod-6561 evaluation across all 12 core excess-5 blocks
     q' in {0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31} (m = 729*q' + 122):
     verifying mod-2187 consistency y_{3m+1} == 729 * b_{floor(q'/3)} * (1 + b_{q'%3})
     on all 12 blocks and the exact mod-6561 splitting law on the q' == 1 (mod 3)
     branch: y_{3m+1} == 0 (mod 6561) (v_3 >= 8) for q' == 1 (mod 9) and
     y_{3m+1} == 2187 * b_{floor(q'/9)} (mod 6561) (v_3 = 7) for q' == 4 (mod 9)
     (12 checks).
Grand total: 8 + 2 + 1 + 12 = 23/23 exact checks.
"""
from fractions import Fraction
import math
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


def a_mod(k, mod):
    return (pow(-pow(8, -1, mod), k, mod) * math.comb(2 * k, k)) % mod


def ginv3_mod(k, mod):
    return (pow(-pow(8, -1, mod), k, mod) * (2 * k + 1) * math.comb(2 * k, k)) % mod


def gamma_exact_mod(k, mod):
    if k == 0:
        return 1
    num = ((-1) ** (k - 1)) * math.comb(2 * k, k)
    den = (8 ** k) * (2 * k - 1)
    g = math.gcd(abs(num), den)
    num //= g
    den //= g
    return (num * pow(den, -1, mod)) % mod


def main():
    counts = [0, 0]

    # Section 1: Exact S_2..S_9 and mod-6561 truncation (8 checks)
    S = compute_exact_S(10)
    expected_S = {
        2: Fraction(-9, 2),
        3: Fraction(69, 4),
        4: Fraction(-683, 8),
        5: Fraction(7595, 16),
        6: Fraction(-45291, 16),
        7: Fraction(566193, 32),
        8: Fraction(-14643131, 128),
        9: Fraction(194244099, 256),
    }
    expected_mod6561 = {2: 4914, 3: 2538, 4: 2538, 5: 567, 6: 729, 7: 2187, 8: 2187, 9: 0}
    R243 = [0] * 9
    Q243 = [0] * 9
    for k in range(2, 10):
        term = S[k] * (3 ** (k - 1)) / 2
        val = (term.numerator * pow(term.denominator, -1, 6561)) % 6561
        check(S[k] == expected_S[k] and val == expected_mod6561[k], f"exact_S_mod6561_{k}", counts)
        if k <= 8:
            R243[k] = val // 27
            Q243[k] = (val * pow(2, -1, 6561)) % 6561 // 27

    # Section 2: Quadratic closed form vs Hensel mod 6561 (0..149) + Q9_sq (2 checks)
    Q9 = [q % 9 for q in Q243]
    Q9_sq = [0] * 11
    for i in range(len(Q9)):
        for j in range(len(Q9)):
            if i + j < 11:
                Q9_sq[i + j] = (Q9_sq[i + j] + Q9[i] * Q9[j]) % 9
    check(Q9_sq == [0, 0, 0, 0, 1, 4, 8, 2, 1, 6, 0], "Q9_sq_mod9", counts)

    N_check = 150
    inv2_243 = pow(2, -1, 243)
    y_hensel = compute_hensel_y_mod(N_check, 6561)
    y_cf = []
    for k in range(N_check):
        tlin = sum(Q243[i] * a_mod(k - i, 243) for i in range(2, 9) if k - i >= 0) % 243
        q9 = sum(Q9_sq[i] * ginv3_mod(k - i, 9) for i in range(len(Q9_sq)) if k - i >= 0 and Q9_sq[i] != 0) % 9
        d = (tlin - 27 * inv2_243 * q9) % 243
        y_cf.append((gamma_exact_mod(k, 6561) + 27 * d) % 6561)
    check(y_cf == y_hensel, "mod6561_quad_closed_form_0_149", counts)

    # Section 3: Direct mod-6561 Hensel triple at m = 122 (1 check)
    y_122_full = compute_hensel_y_mod(370, 6561)
    t122 = y_122_full[366:369]
    check(t122 == [3375, 1458, 702] and [v3(x) for x in t122] == [3, 6, 3], "m122_hensel_triple_mod6561", counts)

    # Section 4: 12 excess-5 blocks mod 6561 (12 checks)
    qps = [0, 1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31]
    summary = []
    for qp in qps:
        m = 729 * qp + 122
        idx = 3 * m + 1
        tlin = sum(Q243[i] * a_mod(idx - i, 243) for i in range(2, 9)) % 243
        q9 = sum(Q9_sq[i] * ginv3_mod(idx - i, 9) for i in range(len(Q9_sq)) if Q9_sq[i] != 0) % 9
        d = (tlin - 27 * inv2_243 * q9) % 243
        gm = gamma_exact_mod(idx, 6561)
        y6561 = (gm + 27 * d) % 6561
        pred2187 = (729 * b_mod3(qp // 3) * (1 + b_mod3(qp % 3))) % 2187
        ok = (y6561 % 2187 == pred2187)
        if qp % 3 == 1:
            pred6561 = 0 if qp % 9 == 1 else (2187 * b_mod3(qp // 9)) % 6561
            ok = ok and (y6561 == pred6561)
        check(ok, f"exc5_mod6561_q{qp}", counts)
        summary.append((qp, q9, y6561))

    print(f"CHECKS_PASSED: {counts[0]}/{counts[1]}")
    print(f"Q243_COEFFS: {Q243}")
    print(f"S9_EXACT: {S[9]}")
    print(f"M122_Y6561: {t122}")
    print(f"SPLITTING_SAMPLES: {summary}")


if __name__ == "__main__":
    main()
