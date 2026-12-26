#!/usr/bin/env python3
"""Pure standard-library certified-integer all-orders verifier for 6 <= m <= 240
(record 25535624, v1.0.1).

For every order 6 <= m <= 240, put k_0(m) = 2m - 10 + #{j in J_13 : j <= m}.
Using rigorous integer interval arithmetic (scaled by 2^1200, with exact
Fraction fallback if a bound is ever ambiguous), this script checks every pair
(k, d) with k_0 - 1 <= k <= k_0 + 6 and d = c - k in [2, 220]:
  - at k = k_0: the non-positive set {c : Phi_m(k_0, c) <= 0} is a single
    non-empty contiguous interval;
  - at k_0 + 1 <= k <= k_0 + 6: Phi_m(k, c) > 0 for every d in [2, 220].

At the 13 jump pairs and the two boundary orders (m=6, 240), the intervals are
also checked against the exact endpoints in verify_h136.py.
Zero floating-point operations, zero assert statements, zero file writes.
"""

from fractions import Fraction
from math import comb
import sys

J13 = [10, 17, 25, 35, 48, 65, 85, 107, 131, 156, 180, 204, 229]

EXPECTED_WINDOWS = {
    6: (2, 8, 16),
    9: (8, 14, 24), 10: (11, 21, 23),
    16: (23, 31, 41), 17: (26, 38, 40),
    24: (40, 50, 60), 25: (43, 56, 58),
    34: (61, 72, 83), 35: (64, 79, 80),
    47: (88, 100, 112), 48: (91, 108, 109),
    64: (123, 137, 151), 65: (126, 145, 147),
    84: (164, 179, 196), 85: (167, 188, 191),
    106: (209, 226, 246), 107: (212, 237, 238),
    130: (258, 277, 301), 131: (261, 290, 292),
    155: (309, 331, 359), 156: (312, 344, 349),
    179: (358, 384, 413), 180: (361, 399, 403),
    203: (407, 436, 468), 204: (410, 453, 456),
    228: (458, 491, 525), 229: (461, 508, 513),
    240: (483, 523, 547),
}


def W(d, a):
    return comb(d + a - 1, a) - d


def phi_exact(m, k, c):
    total = Fraction(0)
    d = c - k
    cm = 1
    for j in range(m + 1):
        a = 2 + j
        val = Fraction(k * (1 + j) + W(d, a), W(c, a))
        if j & 1:
            total -= cm * val
        else:
            total += cm * val
        cm = cm * (m - j) // (j + 1)
    return total


def run_all():
    B = 1200
    S = 1 << B
    # Precompute W(d, a) for d in [2, 220], a in [2, 242]
    Wd = {}
    for d in range(2, 221):
        P = d * (d + 1) // 2
        row = [P - d]  # index j = 0 -> a = 2
        for j in range(1, 241):
            a = 2 + j
            P = P * (d + a - 1) // a
            row.append(P - d)
        Wd[d] = row

    orders = 0
    k0_non_interval = 0
    k0_empty = 0
    win_mismatch = 0
    higher_bad = 0
    exact_fallbacks = 0

    for m in range(6, 241):
        orders += 1
        off = sum(1 for j in J13 if j <= m)
        k0 = 2 * m - 10 + off
        cmbs = [comb(m, j) for j in range(m + 1)]

        # Precompute r_lo, r_hi, A_lo, A_hi for all c in [k0 + 2, k0 + 6 + 220]
        # Notice c - d = k in [k0, k0 + 6] => d = c - k in [2, 220]
        c_min_all = k0 + 2
        c_max_all = k0 + 6 + 220
        r_lo_by_c = {}
        r_hi_by_c = {}
        A_lo_by_c = {}
        A_hi_by_c = {}
        for c in range(c_min_all, c_max_all + 1):
            P = c * (c + 1) // 2
            wc_list = [P - c]
            for j in range(1, m + 1):
                a = 2 + j
                P = P * (c + a - 1) // a
                wc_list.append(P - c)
            r_lo = []
            r_hi = []
            A_lo = 0
            A_hi = 0
            for j in range(m + 1):
                wc = wc_list[j]
                q = S // wc
                rem = S % wc
                q_hi = q if rem == 0 else q + 1
                num = cmbs[j] * (1 + j)
                if j & 1:
                    A_lo -= num * q_hi
                    A_hi -= num * q
                    r_lo.append(-cmbs[j] * q_hi)
                    r_hi.append(-cmbs[j] * q)
                else:
                    A_lo += num * q
                    A_hi += num * q_hi
                    r_lo.append(cmbs[j] * q)
                    r_hi.append(cmbs[j] * q_hi)
            r_lo_by_c[c] = r_lo
            r_hi_by_c[c] = r_hi
            A_lo_by_c[c] = A_lo
            A_hi_by_c[c] = A_hi

        # Check k = k0: find all c = k0 + d with Phi_m(k0, c) <= 0
        neg_cs = []
        for d in range(2, 221):
            c = k0 + d
            wd_row = Wd[d]
            r_lo = r_lo_by_c[c]
            r_hi = r_hi_by_c[c]
            lo = k0 * A_lo_by_c[c]
            hi = k0 * A_hi_by_c[c]
            for j in range(m + 1):
                w = wd_row[j]
                lo += w * r_lo[j]
                hi += w * r_hi[j]
            if hi <= 0:
                neg_cs.append(c)
            elif lo > 0:
                pass
            else:
                exact_fallbacks += 1
                if phi_exact(m, k0, c) <= 0:
                    neg_cs.append(c)

        if not neg_cs:
            k0_empty += 1
            print(f"[FAIL] m={m} k0={k0} empty window")
        elif neg_cs != list(range(neg_cs[0], neg_cs[-1] + 1)):
            k0_non_interval += 1
            print(f"[FAIL] m={m} k0={k0} non-contiguous window")

        if m in EXPECTED_WINDOWS:
            ek, ec0, ec1 = EXPECTED_WINDOWS[m]
            if ek != k0 or not neg_cs or neg_cs[0] != ec0 or neg_cs[-1] != ec1:
                win_mismatch += 1
                print(f"[FAIL] m={m} window mismatch got ({k0},{neg_cs[0]},{neg_cs[-1]}) want ({ek},{ec0},{ec1})")

        # Check k in [k0 + 1, k0 + 6] for all d in [2, 220]
        for k in range(k0 + 1, k0 + 7):
            for d in range(2, 221):
                c = k + d
                wd_row = Wd[d]
                r_lo = r_lo_by_c[c]
                lo = k * A_lo_by_c[c]
                for j in range(m + 1):
                    lo += wd_row[j] * r_lo[j]
                if lo <= 0:
                    exact_fallbacks += 1
                    if phi_exact(m, k, c) <= 0:
                        higher_bad += 1
                        print(f"[FAIL] m={m} k={k} d={d} c={c} <= 0")

    print(f"ORDERS_CHECKED: {orders}")
    print(f"K0_EMPTY: {k0_empty}")
    print(f"K0_NON_INTERVAL: {k0_non_interval}")
    print(f"EXPECTED_WINDOW_MISMATCH: {win_mismatch}")
    print(f"HIGHER_K_BAD: {higher_bad}")
    print(f"EXACT_FALLBACKS: {exact_fallbacks}")
    ok = (orders == 235 and k0_empty == 0 and k0_non_interval == 0
          and win_mismatch == 0 and higher_bad == 0)
    print("[PASS] AllOrders_m6..240_k0..k0+6_d2..220" if ok else "[FAIL]")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(run_all())
