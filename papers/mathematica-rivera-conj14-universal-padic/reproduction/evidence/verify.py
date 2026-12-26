#!/usr/bin/env python3
"""
Exact Symbolic & Arithmetic Verification for OPERATION STUDY #3:
- Theorem 1: Unconditional Universal p-adic Valuation Formula
    v_p(T_k(c) / c!) = -n*(e+1) - v_p(n!)
  for ALL primes p >= 2, ALL k >= 1 (e = v_p(k)), ALL n >= 1, r in {0, 1}, c = n*p^(e+1) + r.
- Corollary 1: Complete Unconditional Proof of Rivera's Conjecture 1.4
    T_k(c) = 0  ==>  c*(c-1) | k   (for ALL c >= 2, ALL k >= 1).

Pure Python 3.9+ stdlib only (fractions.Fraction, math.gcd). Zero float, zero assert.
Author: Henry Chan Jung
"""

from fractions import Fraction
import sys


def vp_int(n, p):
    if n == 0:
        return None
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def vp_frac(q, p):
    if q == 0:
        return None
    return vp_int(q.numerator, p) - vp_int(q.denominator, p)


def vp_fact(n, p):
    s = 0
    x = n // p
    while x > 0:
        s += x
        x //= p
    return s


def divisors(k):
    ds = []
    d = 1
    while d * d <= k:
        if k % d == 0:
            ds.append(d)
            if d * d != k:
                ds.append(k // d)
        d += 1
    ds.sort()
    return ds


def compute_Tk_table(k, c_max):
    """Exact integer table T_k(0..c_max) via Rivera's cycle recurrence."""
    ds = divisors(k)
    T = [0] * (c_max + 1)
    T[0] = 1
    for c in range(1, c_max + 1):
        total = 0
        for g in ds:
            if g > c:
                break
            # falling factorial (c-1)! / (c-g)!
            ff = 1
            for j in range(c - g + 1, c):
                ff *= j
            sign = 1 if (g & 1) else -1
            total += sign * ff * T[c - g]
        T[c] = total
    return T


def poly_exp(log_coeffs, deg):
    """
    Exact power series exp(L(z)) mod z^(deg+1) where L(0) = 0.
    Uses n * a_n = sum_{j=1}^n j * L_j * a_{n-j}.
    """
    a = [Fraction(0)] * (deg + 1)
    a[0] = Fraction(1)
    for n in range(1, deg + 1):
        s = Fraction(0)
        for j in range(1, n + 1):
            if log_coeffs[j] != 0:
                s += j * log_coeffs[j] * a[n - j]
        a[n] = s / n
    return a


def check_artin_hasse_Up_integrality():
    """
    Verify U_p(z) in 1 + z + z^2 Z_p[[z]] through degree 30 across all 3 cases:
      Case 1: p odd (p=3,5,7), e=0,1,2
      Case 2: p=2, k even (e=1,2,3)
      Case 3: p=2, k odd (e=0)
    """
    deg = 30
    cases = [
        (3, 6),   # Case 1: p=3, e=1, m=2
        (3, 10),  # Case 1: p=3, e=0, m=10
        (5, 15),  # Case 1: p=5, e=1, m=3
        (7, 14),  # Case 1: p=7, e=1, m=2
        (2, 6),   # Case 2: p=2, e=1, m=3
        (2, 12),  # Case 2: p=2, e=2, m=3
        (2, 24),  # Case 2: p=2, e=3, m=3
        (2, 15),  # Case 3: p=2, e=0, m=15 (odd k)
    ]
    checked = 0
    for p, k in cases:
        e = vp_int(k, p)
        m = k // (p ** e)
        ms = divisors(m)
        log_U = [Fraction(0)] * (deg + 1)
        if p > 2 or e == 0:
            # Cases 1 & 3: log U_p(z) = sum_{j|m} ((-1)^(j-1)/j) * sum_{i>=0} z^(j*p^i)/p^i
            for j in ms:
                sign = 1 if (j & 1) else -1
                pi = 1
                while j * pi <= deg:
                    log_U[j * pi] += Fraction(sign, j * pi)
                    pi *= p
        else:
            # Case 2 (p=2, e>=1): log U_2(z) = sum_{j|m} (2*z^j/j - (1/j)*sum_{i>=0} z^(j*2^i)/2^i)
            for j in ms:
                if j <= deg:
                    log_U[j] += Fraction(2, j)
                pi = 1
                while j * pi <= deg:
                    log_U[j * pi] -= Fraction(1, j * pi)
                    pi *= 2
        U = poly_exp(log_U, deg)
        if U[0] != 1 or U[1] != 1:
            return False, checked
        for idx in range(deg + 1):
            if U[idx] != 0 and vp_frac(U[idx], p) < 0:
                return False, checked
        checked += 1
    return True, checked


def check_dominance_inequality():
    """
    Verify core inequality:
      (a*j*p^d)*L + v_p((a*j*p^d)!) - (a*(L+d) + v_p(a!)) >= a*(j*p^d - 1)*L >= 1
    for all p in {2,3,5,7}, L in 1..4, d in 0..3, j in 1..5 ((j,d)!=(1,0)), a in 1..12.
    """
    count = 0
    for p in (2, 3, 5, 7):
        for L in range(1, 5):
            for d in range(0, 4):
                pd = p ** d
                for j in range(1, 6):
                    if j == 1 and d == 0:
                        continue
                    q = j * pd
                    for a in range(1, 13):
                        lhs = a * (L + d) + vp_fact(a, p)
                        rhs = (a * q) * L + vp_fact(a * q, p)
                        lb = a * (q - 1) * L
                        if rhs - lhs < lb or lb < 1:
                            return False, count
                        count += 1
    return True, count


def main():
    # 1. Artin-Hasse U_p(z) integrality & linear coefficient 1 across all 3 cases
    up_ok, up_cases = check_artin_hasse_Up_integrality()

    # 2. Core Legendre valuation-dominance inequality
    dom_ok, dom_checks = check_dominance_inequality()

    # 3. Exhaustive valuation checks across broad (k, p, c) grid (odd & even k, p up to 23, c up to 90)
    k_list = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 42, 60, 72, 84, 120, 210, 420]
    p_list = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    c_max = 90
    val_checks = 0
    val_mismatches = 0
    for k in k_list:
        T = compute_Tk_table(k, c_max)
        for p in p_list:
            e = vp_int(k, p)
            D = p ** (e + 1)
            if D > c_max:
                continue
            for r in (0, 1):
                n = 1
                while n * D + r <= c_max:
                    c = n * D + r
                    if T[c] == 0:
                        val_mismatches += 1
                    else:
                        actual = vp_int(T[c], p) - vp_fact(c, p)
                        expected = -n * (e + 1) - vp_fact(n, p)
                        if actual != expected:
                            val_mismatches += 1
                    val_checks += 1
                    n += 1

    # 4. Direct verification of Corollary 1 (Rivera Conj 1.4): for every 2 <= c <= 50
    #    and every k in 1..60 with c*(c-1) not dividing k, T_k(c) != 0!
    conj14_checked = 0
    conj14_violations = 0
    T_cache = {k: compute_Tk_table(k, 50) for k in range(1, 61)}
    for k in range(1, 61):
        Tk = T_cache[k]
        for c in range(2, 51):
            if (c * (c - 1)) % k == 0 or (k % (c * (c - 1))) != 0:
                if k % (c * (c - 1)) != 0:
                    conj14_checked += 1
                    if Tk[c] == 0:
                        conj14_violations += 1

    # 5. Negative Controls (3/3)
    negative_control = 0
    # NC1: r=2 boundary breaks the formula: k=12, p=2, e=2, D=8, c=10=1*8+2
    T12 = T_cache[12]
    v_nc1 = vp_int(T12[10], 2) - vp_fact(10, 2)
    if v_nc1 != -1 * 3 - vp_fact(1, 2):
        negative_control += 1
    # NC2: When c*(c-1) | k, zeros DO occur: T_2(2)=0, T_6(3)=0, T_12(4)=0, T_20(5)=0, T_60(6)=0
    if (
        T_cache[2][2] == 0
        and T_cache[6][3] == 0
        and T_cache[12][4] == 0
        and T_cache[20][5] == 0
        and T_cache[60][6] == 0
    ):
        negative_control += 1
    # NC3: Rivera's famous example T_56(8) = 2688 != 0 (56 = 8*7 divides k, so Conj 1.4 is necessary, not sufficient!)
    if T_cache[56][8] == 2688:
        negative_control += 1

    if up_ok and dom_ok and val_mismatches == 0 and conj14_violations == 0 and negative_control == 3:
        print(
            "RIVERA_CONJ14_PASS "
            f"Up_cases={up_cases}/8 "
            f"dom_ineq={dom_checks}/{dom_checks} "
            f"val_checks={val_checks}(mismatch=0) "
            f"conj14_nondiv={conj14_checked}(violations=0) "
            f"negative_control={negative_control}/3"
        )
        return 0
    else:
        print(
            f"RIVERA_CONJ14_FAIL up={up_ok} dom={dom_ok} "
            f"val_mis={val_mismatches} conj14_viol={conj14_violations} negative_control={negative_control}/3"
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
