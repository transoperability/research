#!/usr/bin/env python3
"""
Exact Symbolic & Arithmetic Verification for OPERATION STUDY #8:
Symmetric First-Order Correlation-Immune Boolean Functions (OEIS A210571):
- Theorem 1: Complete Non-Existence of Step-4 Collisions (c_r != c_{r+4}) for ALL n >= 9
  via exact quartic reduction Q^2 + (n^2 - 3n - 14)Q - (n + 4)(n^2 - 4) = 0
  and consecutive-square sandwich (n^2 - n - 2)^2 < Delta_4(n) < (n^2 - n - 1)^2
  for ALL n >= 35, plus exhaustive non-square check for 9 <= n <= 34.
- Corollary 1: Complete Classification of ALL Step-s Collisions for 1 <= s <= 4:
    c_r = c_{r+s}  <=>  s in {1, 2} and (n - 2r - s)^2 = n + s.

Pure Python 3.9+ stdlib only (math.comb, math.isqrt). Zero float, zero assert.
Author: Henry Chan Jung
"""

from math import comb, isqrt
import sys


def c_val(n, i):
    if i < 0 or i > n:
        return 0
    return comb(n - 1, i) - (comb(n - 1, i - 1) if i > 0 else 0)


def is_square(x):
    if x < 0:
        return False
    r = isqrt(x)
    return r * r == x


def main():
    # ------------------------------------------------------------------
    # 1. Exact Bivariate Polynomial Identity for Step-4 (10x10 grid; deg 4 in q, deg 4 in n)
    #    16*[(n-2r)(r+1)(r+2)(r+3)(r+4) - (n-2r-8)(n-r)(n-r-1)(n-r-2)(n-r-3)]
    #    = 8*n*[ -q^4 + (-n^2 + 3n + 14)*q^2 + (n + 4)*(n^2 - 4) ]
    #    where q = n - 2r - 4.
    # ------------------------------------------------------------------
    poly_ok = True
    for n in range(9, 19):
        for r in range(0, 10):
            q = n - 2 * r - 4
            lhs = 16 * (n - 2 * r) * (r + 1) * (r + 2) * (r + 3) * (r + 4)
            rhs = 16 * (n - 2 * r - 8) * (n - r) * (n - r - 1) * (n - r - 2) * (n - r - 3)
            poly_val = 8 * n * (-(q ** 4) + (-n * n + 3 * n + 14) * (q * q) + (n + 4) * (n * n - 4))
            if lhs - rhs != poly_val:
                poly_ok = False

    # ------------------------------------------------------------------
    # 2. Discriminant Identity & Consecutive-Square Sandwich (9 <= n < 300)
    # ------------------------------------------------------------------
    sandwich_ok = True
    finite_9_34_checked = 0
    for n in range(9, 300):
        B = n * n - 3 * n - 14
        C = -(n + 4) * (n * n - 4)
        Delta4 = B * B - 4 * C
        if Delta4 != (n ** 4) - 2 * (n ** 3) - 3 * (n * n) + 68 * n + 132:
            sandwich_ok = False
        lo = n * n - n - 2
        hi = n * n - n - 1
        if Delta4 - lo * lo != 64 * (n + 2):
            sandwich_ok = False
        if hi * hi - Delta4 != 2 * n * n - 66 * n - 131:
            sandwich_ok = False
        if n >= 35:
            t = n - 35
            if hi * hi - Delta4 != 9 + 74 * t + 2 * t * t:
                sandwich_ok = False
            if not (lo * lo < Delta4 < hi * hi):
                sandwich_ok = False
        else:
            if is_square(Delta4):
                sandwich_ok = False
            finite_9_34_checked += 1

    # ------------------------------------------------------------------
    # 3. Direct Verification of Corollary 1 (ALL s in 1..4 across 4 <= n <= 400)
    # ------------------------------------------------------------------
    cor1_ok = True
    cor1_checks = 0
    hits_by_s = {1: 0, 2: 0, 3: 0, 4: 0}
    for n in range(4, 401):
        half = n // 2
        for s in (1, 2, 3, 4):
            for r in range(max(0, half - s)):
                eq_c = (c_val(n, r) == c_val(n, r + s))
                q = n - 2 * r - s
                pred = (s in (1, 2)) and (q * q == n + s)
                if eq_c != pred:
                    cor1_ok = False
                if eq_c:
                    hits_by_s[s] += 1
                cor1_checks += 1

    # ------------------------------------------------------------------
    # 4. Negative Controls (3/3)
    # ------------------------------------------------------------------
    negative_control = 0
    # NC1: Upper sandwich (n^2 - n - 1)^2 - Delta_4(n) is NEGATIVE at n = 34 (-63 < 0), confirming n >= 35 is sharp!
    if 2 * 34 * 34 - 66 * 34 - 131 == -63 < 0:
        negative_control += 1
    # NC2: Step-1 hit at n = 8 (c_2 = c_3) and Step-2 hit at n = 34 (c_13 = c_15) confirm s=1,2 DO occur
    if c_val(8, 2) == c_val(8, 3) and c_val(34, 13) == c_val(34, 15):
        negative_control += 1
    # NC3: At n = 35, upper sandwich is strictly positive (+9 > 0), confirming exact transition 34 -> 35
    if 2 * 35 * 35 - 66 * 35 - 131 == 9 > 0:
        negative_control += 1

    if poly_ok and sandwich_ok and cor1_ok and finite_9_34_checked == 26 and negative_control == 3:
        print(
            "SYMCI_STEP4_PASS "
            f"poly_10x10=OK "
            f"finite_9_34={finite_9_34_checked}/26(squares=0) "
            f"sandwich_n>=35=OK "
            f"cor1_s1to4_checks={cor1_checks}(hits=s1:{hits_by_s[1]},s2:{hits_by_s[2]},s3:{hits_by_s[3]},s4:{hits_by_s[4]}) "
            f"negative_control={negative_control}/3"
        )
        return 0
    else:
        print(
            f"SYMCI_STEP4_FAIL poly={poly_ok} sand={sandwich_ok} cor1={cor1_ok} negative_control={negative_control}/3"
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
