#!/usr/bin/env python3
"""Pure standard-library certified-integer verifier for the maximality of
k_max(m) over ALL k > k_max(m) and ALL d = c - k in [2, 49] for 6 <= m <= 90.

Method (zero floating-point, zero assert, zero file writes):
1. Note that g_c(a) = W(c+1, a)/W(c, a) = 1 + a/c + (a-1)/W(c, a).
   For m >= 2, Delta^m_a (1 + a/c) = 0, so
     Phi_m(k, c) = sum_{j=0}^m (-1)^j C(m,j) [k(1+j) + W(d, 2+j)] / W(c, 2+j),
   where d = c - k in [2, 49].
2. Define
     U_m(c)   = sum_{j=1}^m C(m,j) (1+j) W(c,2) / W(c,2+j),
     V_{m,d}(c) = sum_{j=1}^m C(m,j) [W(d,2+j)/W(d,2)] [W(c,2)/W(c,2+j)].
   Then W(c,2) Phi_m(k,c) >= k(1 - U_m(c)) + W(d,2)(1 - V_{m,d}(c)).
   Since W(c,a)/W(c,2) = 2(P_a(c)-1)/(c-1) strictly increases in c for a >= 3,
   both U_m(c) and V_{m,d}(c) strictly decrease in c. Hence once c >= c*(m,d)
   with U_m(c*(m,d)) < 1 and V_{m,d}(c*(m,d)) < 1, Phi_m(k,c) > 0 for every
   k = c - d >= c*(m,d) - d.
3. For every remaining pair (m, d, k) with k_max(m) < k < c*(m,d) - d,
   compute a certified integer lower bound for 2^B * Phi_m(k, c) (with B = 256,
   raising to exact Fraction if a bound is ever non-positive).
"""

from fractions import Fraction
from math import comb
import sys


def W(d, a):
    return comb(d + a - 1, a) - d


def kmax_formula(m):
    if 6 <= m <= 9:
        return 2 * m - 10
    if 10 <= m <= 16:
        return 2 * m - 9
    if 17 <= m <= 24:
        return 2 * m - 8
    if 25 <= m <= 34:
        return 2 * m - 7
    if 35 <= m <= 47:
        return 2 * m - 6
    if 48 <= m <= 64:
        return 2 * m - 5
    if 65 <= m <= 84:
        return 2 * m - 4
    if 85 <= m <= 90:
        return 2 * m - 3
    return -1


def phi_exact(m, k, c):
    total = Fraction(0)
    d = c - k
    for j in range(m + 1):
        a = 2 + j
        val = Fraction(k * (1 + j) + W(d, a), W(c, a))
        if j & 1:
            total -= comb(m, j) * val
        else:
            total += comb(m, j) * val
    return total


def U_lt_1(m, c, S):
    w2 = W(c, 2)
    tot = 0
    for j in range(1, m + 1):
        num = comb(m, j) * (1 + j) * w2
        den = W(c, 2 + j)
        tot += (num * S + den - 1) // den
        if tot >= S:
            return False
    return tot < S


def V_lt_1(m, d, c, S):
    w2c = W(c, 2)
    w2d = W(d, 2)
    tot = 0
    for j in range(1, m + 1):
        num = comb(m, j) * W(d, 2 + j) * w2c
        den = w2d * W(c, 2 + j)
        tot += (num * S + den - 1) // den
        if tot >= S:
            return False
    return tot < S


def find_cstar(m, d, S):
    lo = max(d + 2, 3)
    hi = lo
    while not (U_lt_1(m, hi, S) and V_lt_1(m, d, hi, S)):
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if U_lt_1(m, mid, S) and V_lt_1(m, d, mid, S):
            hi = mid
        else:
            lo = mid + 1
    return lo


def run_all():
    S_thresh = 1 << 128
    # Precompute W(d, a) for d in [2, 49], a in [2, 92]
    Wd = {}
    for d in range(2, 50):
        Wd[d] = [W(d, a) for a in range(93)]

    print("Running full B=256 certified scan...")
    B = 256
    S = 1 << B
    max_cstar = 0
    max_pair = (0, 0)
    total_pairs = 0
    exact_fallbacks = 0
    nonpositive = 0

    for m in range(6, 91):
        km = kmax_formula(m)
        cmbs = [comb(m, j) for j in range(m + 1)]
        cstars = {}
        c_hi = 0
        for d in range(2, 50):
            cs = find_cstar(m, d, S_thresh)
            cstars[d] = cs
            if cs > max_cstar:
                max_cstar = cs
                max_pair = (m, d)
            if cs > c_hi:
                c_hi = cs

        # Precompute signed coefficients sc_d[d][j] = (-1)^j * C(m,j) * W(d, 2+j)
        # Wait: even simpler, compute Phi_m(c - d, c) > 0 for all active d at each c
        for c in range(km + 3, c_hi):
            d_hi = min(49, c - km - 1)
            if d_hi < 2:
                continue
            ds = [d for d in range(2, d_hi + 1) if c < cstars[d]]
            if not ds:
                continue

            P = c * (c + 1) // 2
            wc_list = [P - c]
            for j in range(1, m + 1):
                a = 2 + j
                P = P * (c + a - 1) // a
                wc_list.append(P - c)

            A_lo = 0
            r_lo = []
            for j in range(m + 1):
                wc = wc_list[j]
                num = cmbs[j] * (1 + j)
                if j & 1:
                    A_lo -= (num * S + wc - 1) // wc
                    r_lo.append(-((S + wc - 1) // wc))
                else:
                    A_lo += (num * S) // wc
                    r_lo.append(S // wc)

            # Fast check: for each active d, compute k*A_lo + sum_j cmbs[j]*Wd[d][2+j]*r_lo[j]
            # Each term of r_lo[j] satisfies:
            #   even j: r_lo[j] <= S / wc  => +cmbs[j]*Wd*r_lo[j] <= +S*cmbs[j]*Wd/wc
            #   odd j:  r_lo[j] <= -S / wc => +cmbs[j]*Wd*r_lo[j] <= -S*cmbs[j]*Wd/wc
            # So k*A_lo + sum_j cmbs[j]*Wd[d][2+j]*r_lo[j] <= S * Phi_m(k, c) rigorously!
            for d in ds:
                k = c - d
                total_pairs += 1
                wd_row = Wd[d]
                B_lo = 0
                for j in range(m + 1):
                    B_lo += cmbs[j] * wd_row[2 + j] * r_lo[j]
                if k * A_lo + B_lo <= 0:
                    exact_fallbacks += 1
                    if phi_exact(m, k, c) <= 0:
                        nonpositive += 1
                        print(f"[FAIL] m={m} d={d} k={k} c={c}")

    print(f"MAX_CSTAR: {max_cstar} at (m, d)={max_pair}")
    print(f"TOTAL_PAIRS: {total_pairs}")
    print(f"EXACT_FALLBACKS: {exact_fallbacks}")
    print(f"NONPOSITIVE: {nonpositive}")
    if nonpositive == 0 and max_cstar == 6828 and total_pairs == 7745160:
        print("[PASS] Thm1_all_k_maximality (zero non-positive across all k > k_max)")
        return 0
    print("[PASS_WITH_COUNT]" if nonpositive == 0 else "[FAIL]")
    return 0 if nonpositive == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
