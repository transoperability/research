#!/usr/bin/env python3
"""
Standalone read-only exact verifier for:
  Sharp Excess-3 Threshold, Base-3 Characterization, and Exact Mod-81 Sign Law
  for the Odd-Cycle Luce-Mixture Laurent Tower

Pure Python 3.9+ / 3.12+ standard library only (fractions, math, sys).
Zero floating-point operations, zero assertions, zero eval/exec, zero file writes.

Verifies:
  1. Exact binomial identity gamma_k = (-1)^(k-1) * binom(2k,k) / (8^k * (2k-1))
     for k = 1..40 in exact rational arithmetic (40 checks).
  2. Exact base-3 IFF characterization: for t = 1..5 and m = 1..1500,
     v_3(binom(2m, m)) == t and b_{m-1} != 0 (mod 3)
     iff m = 3^(t+1) * q' + (3^t + 1)/2 with all base-3 digits of q' in {0, 1}
     (5 checks, exhaustively checked over 7,500 pairs).
  3. Wilson factorial-unit recurrence f(3a + r) == (-1)^a * r! * f(a) (mod 3)
     for n = 1..200 (1 check) and the closed-form proof
     binom(2m, m)/3^3 == -binom(2q', q') == b_{m-1} (mod 3) for all 256
     values of q' in {0, 1}_3^* with length <= 8 (256 checks; total 257).
  4. Direct mod-81 square-root extraction and exact mod-81 sign law
     y_{3m+r}/27 == (-b_{m-1}, b_{m-1}, -b_{m-1}) (mod 3) for all excess-3 blocks
     and exact sharp dichotomy at t >= 4 (m = 41, 122, 284) over 0 <= k < 1000
     plus m = 338 (12 checks; grand total 314/314).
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


def has_only_01_base3(n):
    while n > 0:
        if n % 3 == 2:
            return False
        n //= 3
    return True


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


def gamma_exact(k):
    num = Fraction(1)
    for j in range(k):
        num *= (Fraction(1, 2) - j)
    return num / math.factorial(k) / (2**k)


def gamma_mod(length, mod):
    inv2 = pow(2, -1, mod)
    g = [0] * length
    g[0] = 1
    for k in range(1, length):
        target = inv2 if k == 1 else 0
        conv = sum(g[j] * g[k - j] for j in range(1, k)) % mod
        g[k] = ((target - conv) * inv2) % mod
    return g


def delta_mod3(length):
    d = [0] * length
    for k in range(length):
        r = k % 3
        if r == 2:
            d[k] = (b_mod3((k - 2) // 3) + b_mod3((k - 5) // 3)) % 3
        elif r == 0:
            d[k] = b_mod3((k - 3) // 3)
        else:
            d[k] = 0
    return d


def main():
    counts = [0, 0]

    # Section 1: Exact rational identity for gamma_k (40 checks)
    for k in range(1, 41):
        lhs = gamma_exact(k)
        rhs = Fraction((-1)**(k - 1) * math.comb(2 * k, k), (8**k) * (2 * k - 1))
        check(lhs == rhs, f"gamma_exact({k})", counts)

    # Section 2: Exact base-3 IFF characterization for t = 1..5 on m = 1..1500 (5 checks)
    t_hits = {}
    for t in range(1, 6):
        found = []
        expected = []
        step = 3**(t + 1)
        rem = (3**t + 1) // 2
        for m in range(1, 1501):
            if v3(math.comb(2 * m, m)) == t and b_mod3(m - 1) != 0:
                found.append(m)
            if m >= rem and (m - rem) % step == 0 and has_only_01_base3((m - rem) // step):
                expected.append(m)
        check(found == expected, f"base3_iff_t{t}", counts)
        t_hits[t] = found

    # Section 3: Wilson factorial-unit recurrence & closed form for m = 81q' + 14 (256 + 1 = 257 checks)
    rec_ok = True
    for n in range(1, 201):
        a, r = divmod(n, 3)
        rf = 2 if r == 2 else 1
        sign = 2 if a % 2 == 1 else 1
        if fact3_unit(n) != (sign * rf * fact3_unit(a)) % 3:
            rec_ok = False
    check(rec_ok, "wilson_recurrence_1_200", counts)

    for mask in range(1 << 8):
        qp = sum(3**i for i in range(8) if (mask >> i) & 1)
        m = 81 * qp + 14
        fm = fact3_unit(m)
        f2m = fact3_unit(2 * m)
        fq = fact3_unit(qp)
        f2q = fact3_unit(2 * qp)
        # Closed-form Wilson reductions
        u_binom = (f2m * fm * fm) % 3
        u_q_neg = (2 * f2q * fq * fq) % 3
        bm1 = b_mod3(m - 1)
        ok = (
            fm == fq
            and f2m == (2 * f2q) % 3
            and u_binom == u_q_neg
            and u_binom == bm1
        )
        check(ok, f"exc3_wilson_q{qp}", counts)

    # Section 4: Direct mod-81 verification of excess-3 sign law & sharp dichotomy (12 checks)
    N = 1000
    g81 = gamma_mod(N, 81)
    d3 = delta_mod3(N)
    exc3_sign_ok = True
    exc3_blocks = []
    exc3_nonzero_b_blocks = []
    for m in range(N // 3):
        if v3(math.comb(2 * m, m)) == 3:
            exc3_blocks.append(m)
            g_t = [g81[3 * m + r] // 27 if g81[3 * m + r] % 27 == 0 else -1 for r in range(3)]
            d_t = [d3[3 * m + r] for r in range(3)]
            y_t = [(g81[3 * m + r] + 27 * d3[3 * m + r]) % 81 for r in range(3)]
            bm1 = b_mod3(m - 1)
            if -1 in g_t or 0 in y_t:
                exc3_sign_ok = False
            if bm1 != 0:
                exc3_nonzero_b_blocks.append((m, bm1, g_t, d_t, y_t))
                expected_y = [(2 * bm1) % 3 * 27, bm1 * 27, (2 * bm1) % 3 * 27]
                if g_t != [bm1, bm1, bm1] or y_t != expected_y:
                    exc3_sign_ok = False
            else:
                if d_t != [0, 0, 0] or any(y_t[r] != g81[3 * m + r] for r in range(3)):
                    exc3_sign_ok = False
    check(exc3_sign_ok, "exc3_sign_law_all_blocks_0_999", counts)
    check(len(exc3_blocks) > 0, "exc3_blocks_nonempty", counts)
    check([x[0] for x in exc3_nonzero_b_blocks] == [14, 95, 257], "exc3_nonzero_b_list", counts)

    # Check exact table rows for m = 14, 95, 257 and sharp contrast at m = 41, 122, 284
    expected_exc3_y = {
        14: [27, 54, 27],
        95: [54, 27, 54],
        257: [54, 27, 54],
    }
    for m, exp_y in expected_exc3_y.items():
        y_t = [(g81[3 * m + r] + 27 * d3[3 * m + r]) % 81 for r in range(3)]
        check(y_t == exp_y, f"exc3_table_m{m}", counts)

    expected_exc4_y = {
        41: [27, 0, 27],
        122: [54, 0, 54],
        284: [54, 0, 54],
    }
    for m, exp_y in expected_exc4_y.items():
        y_t = [(g81[3 * m + r] + 27 * d3[3 * m + r]) % 81 for r in range(3)]
        check(y_t == exp_y, f"exc4_contrast_m{m}", counts)

    # Check all k with excess <= 3 across 0 <= k < 1000 satisfy Kummer law exactly
    exc_le3_ok = True
    exc_le3_count = 0
    for k in range(N):
        m = k // 3
        kv = v3(math.comb(2 * m, m))
        if kv <= 3:
            exc_le3_count += 1
            yk = (g81[k] + 27 * d3[k]) % 81
            if v3(yk) != kv:
                exc_le3_ok = False
    check(exc_le3_ok, "kummer_all_exc_le3_0_999", counts)

    # Also verify first non-trivial exc-3 block beyond N=1000: m = 338 (q' = 4)
    m338 = 338
    g_ext = gamma_mod(3 * m338 + 3, 81)
    d_ext = delta_mod3(3 * m338 + 3)
    y338 = [(g_ext[3 * m338 + r] + 27 * d_ext[3 * m338 + r]) % 81 for r in range(3)]
    check(y338 == [27, 54, 27], "exc3_table_m338", counts)

    # Check exact threshold: zero exc<=3 exceptions, exact minimum counterexample at m=41 (k=123)
    min_ce = None
    for k in range(N):
        m = k // 3
        kv = v3(math.comb(2 * m, m))
        yk = (g81[k] + 27 * d3[k]) % 81
        if v3(yk) != kv:
            min_ce = k
            break
    check(min_ce == 123, "min_counterexample_k123", counts)

    # Output summary
    print(f"CHECKS_PASSED: {counts[0]}/{counts[1]}")
    print(f"T3_HITS_1_1500: {t_hits[3]}")
    print(f"T4_HITS_1_1500: {t_hits[4]}")
    print(f"EXC_LE3_COUNT_0_999: {exc_le3_count}")
    print(f"EXC3_BLOCKS_0_999: {len(exc3_blocks)}")
    print(f"EXC3_NONZERO_B_0_999: {[x[0] for x in exc3_nonzero_b_blocks]}")
    print(f"M14_Y_MOD81: {[(g81[42 + r] + 27 * d3[42 + r]) % 81 for r in range(3)]}")
    print(f"M95_Y_MOD81: {[(g81[285 + r] + 27 * d3[285 + r]) % 81 for r in range(3)]}")
    print(f"M257_Y_MOD81: {[(g81[771 + r] + 27 * d3[771 + r]) % 81 for r in range(3)]}")
    print(f"M338_Y_MOD81: {y338}")
    print(f"MIN_COUNTEREXAMPLE_K: {min_ce}")


if __name__ == "__main__":
    main()
