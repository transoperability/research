#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Exact Mod-729 Closed Form, Excess-5 Middle-Term Cancellation, and
  Three-Index Drop to (3, 5, 3) in the Odd-Cycle Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact quartic Hensel coefficients S_2..S_6 in Z[1/2] (including
     S_6 = -45291/16, divisible by 3 so 3^5 * S_6 / 2 == 0 mod 729) and the
     degree-5 mod-729 square-root polynomial identity
       y(s)^2 == 1 + s/2 + 540*s^2 + 351*s^3 + 351*s^4 + 567*s^5  (mod 729)
     (5 checks).
  2. Exact mod-27 identity (-1)^k * 8^(-k) == 10^(k mod 3) (mod 27) for
     k = 0..29 (30 checks) and the exact mod-729 perturbation law
       delta_tilde(s) == (10*s^2 + 20*s^3 + 20*s^4 + 24*s^5) * gamma(s)^(-1) (mod 27)
     against direct mod-729 Hensel extraction of y(s) across 0 <= k < 200
     (1 check; total 31).
  3. Exact middle-term congruence delta_tilde_{3m+1} == -9*b_{m-1} (mod 27)
     for all m == 5 (mod 9) with 1 <= m <= 365 (41 checks).
  4. Six-step Wilson reduction binom(2m,m)/3^5 == b_{m-1} (mod 3) for all
     16 values of q' in {0,1}_3^* of length <= 4 (m = 729*q' + 122, 16 checks)
     plus exact mod-729 triples for m = 41, 122, 284, 365 verifying
     v_3 = [3, 4, 3], [3, >=6, 3], [3, 4, 3], and [3, 5, 3] (4 checks; total 20).
Grand total: 5 + 31 + 41 + 20 = 97/97 exact checks.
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


def fact3_unit(n):
    res = 1
    while n > 0:
        q, r = divmod(n, 3)
        if q % 2 == 1:
            res = (-res) % 3
        if r == 2:
            res = (res * 2) % 3
        n = q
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


def gamma_and_inv_mod(length, mod):
    inv2 = pow(2, -1, mod)
    g = [1] + [0] * (length - 1)
    for k in range(1, length):
        t = inv2 if k == 1 else 0
        g[k] = ((t - sum(g[i] * g[k - i] for i in range(1, k))) * inv2) % mod
    gi = [1] + [0] * (length - 1)
    for k in range(1, length):
        gi[k] = (-sum(g[j] * gi[k - j] for j in range(1, k + 1))) % mod
    return g, gi


def main():
    counts = [0, 0]

    # Section 1: Exact S_2..S_6 and mod-729 polynomial (5 checks)
    S = compute_exact_S(7)
    expected_S = {
        2: Fraction(-9, 2),
        3: Fraction(69, 4),
        4: Fraction(-683, 8),
        5: Fraction(7595, 16),
        6: Fraction(-45291, 16),
    }
    expected_mod729 = {2: 540, 3: 351, 4: 351, 5: 567, 6: 0}
    for k in range(2, 7):
        term = S[k] * (3**(k - 1)) / 2
        val = (term.numerator * pow(term.denominator, -1, 729)) % 729
        check(S[k] == expected_S[k] and val == expected_mod729[k], f"exact_S_mod729_{k}", counts)

    # Section 2: (-1)^k * 8^(-k) == 10^(k mod 3) (mod 27) (30 checks) + closed form vs Hensel (1 check)
    for k in range(30):
        lhs = (pow(-1, k) * pow(8, -k, 27)) % 27
        rhs = pow(10, k % 3, 27)
        check(lhs == rhs, f"prefactor_mod27_{k}", counts)

    P27 = [0, 0, 10, 20, 20, 24]
    N_check = 200
    g_c, _ = gamma_and_inv_mod(N_check, 729)
    _, gi_c = gamma_and_inv_mod(N_check, 27)
    dt_c = [0] * N_check
    for i, c in enumerate(P27):
        if c == 0:
            continue
        for j in range(N_check - i):
            dt_c[i + j] = (dt_c[i + j] + c * gi_c[j]) % 27
    y_hensel = compute_hensel_y_mod(N_check, 729)
    y_form = [(g_c[k] + 27 * dt_c[k]) % 729 for k in range(N_check)]
    check(y_hensel == y_form, "mod729_closed_form_0_199", counts)

    # Section 3: delta_tilde_{3m+1} == -9*b_{m-1} (mod 27) for all m == 5 (mod 9) up to 365 (41 checks)
    N_ext = 1105
    g_ext, _ = gamma_and_inv_mod(N_ext, 729)
    _, gi_ext = gamma_and_inv_mod(N_ext, 27)
    dt_ext = [0] * N_ext
    for i, c in enumerate(P27):
        if c == 0:
            continue
        for j in range(N_ext - i):
            dt_ext[i + j] = (dt_ext[i + j] + c * gi_ext[j]) % 27

    for m in range(5, 366, 9):
        lhs = dt_ext[3 * m + 1]
        rhs = (-9 * b_mod3(m - 1)) % 27
        check(lhs == rhs, f"middle_mod27_m{m}", counts)

    # Section 4: Six-step Wilson reduction for m = 729*q' + 122 (16 checks) + exact triples (4 checks)
    for mask in range(1 << 4):
        qp = sum(3**i for i in range(4) if (mask >> i) & 1)
        m = 729 * qp + 122
        fm = fact3_unit(m)
        f2m = fact3_unit(2 * m)
        u_binom = (f2m * fm * fm) % 3
        bm1 = b_mod3(m - 1)
        check(u_binom == bm1, f"exc5_wilson_q{qp}", counts)

    y_ext = [(g_ext[k] + 27 * dt_ext[k]) % 729 for k in range(N_ext)]
    expected_triples = {
        41: ([351, 567, 594], [3, 4, 3]),
        122: ([459, 0, 702], [3, 10**9, 3]),
        284: ([459, 648, 216], [3, 4, 3]),
        365: ([27, 486, 513], [3, 5, 3]),
    }
    for m, (exp_y, exp_v) in expected_triples.items():
        yt = y_ext[3 * m:3 * m + 3]
        vt = [v3(x) for x in yt]
        check(yt == exp_y and vt == exp_v, f"exact_triple_m{m}", counts)

    print(f"CHECKS_PASSED: {counts[0]}/{counts[1]}")
    print(f"S6_EXACT: {S[6]}")
    print(f"P27_COEFFS: {P27}")
    print(f"M41_Y729: {y_ext[123:126]}")
    print(f"M122_Y729: {y_ext[366:369]}")
    print(f"M284_Y729: {y_ext[852:855]}")
    print(f"M365_Y729: {y_ext[1095:1098]}")


if __name__ == "__main__":
    main()
