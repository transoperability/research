#!/usr/bin/env python3
"""
Exact 5-ZERO pure-rational verification for:
  "Bezout Hypermetric Obstructions and the Coprime Dichotomy for
   Symmetry Breaking in Diagonally Scaled Cut Cones"

Zero floating-point literals, zero float() calls, zero assert statements,
strict standard-library allow-list only (fractions, hashlib, json, math, sys).
"""

import hashlib
import json
import math
import sys
from fractions import Fraction


def check(cond, msg):
    if not cond:
        sys.stderr.write("VERIFICATION_FAILURE: " + msg + "\n")
        sys.exit(1)


def minimal_bezout(p, q):
    """Return unique minimal positive (k1, k2) with p*k1 - q*k2 = 1 (1 <= k1 < q, 1 <= k2 < p)."""
    for k1 in range(1, q):
        num = p * k1 - 1
        if num % q == 0:
            k2 = num // q
            if 1 <= k2 < p:
                return k1, k2
    check(False, "No minimal Bezout pair found for (%d, %d)" % (p, q))
    return 0, 0


def sym_cut_ratios(p, q, r, s):
    """Return (cA, cB, cAB) for S_p x S_q-symmetrized cut T_{(r,s)}."""
    cA = Fraction(2 * r * (p - r), p * (p - 1))
    cB = Fraction(2 * s * (q - s), q * (q - 1))
    cAB = Fraction(r * (q - s) + (p - r) * s, p * q)
    return cA, cB, cAB


def verify_theorem1_coprime_dichotomy():
    """Verify exact coprime dichotomy & Bezout AM-GM theorem for all 2 <= q <= p <= 15."""
    noncoprime_cases = 0
    coprime_cases = 0
    for q in range(2, 16):
        for p in range(q, 16):
            g = math.gcd(p, q)
            u_lor = Fraction(p * q, (p - 1) * (q - 1))
            if g > 1:
                r, s = p // g, q // g
                cA, cB, cAB = sym_cut_ratios(p, q, r, s)
                phi = (cA * cB) / (cAB * cAB)
                check(phi == u_lor, "Non-coprime (%d,%d) failed to attain u_Lor" % (p, q))
                noncoprime_cases += 1
            else:
                k1, k2 = minimal_bezout(p, q)
                l1, l2 = q - k1, p - k2
                check(p * k1 - q * k2 == 1, "Bezout L1 mismatch")
                check(q * l2 - p * l1 == 1, "Bezout L2 mismatch")
                check(k1 * l2 - k2 * l1 == 1, "Cross determinant mismatch")
                D = k1 * l2 + k2 * l1
                check(D == p * k1 + q * k2 - 2 * k1 * k2, "D formula mismatch")

                # Verify exact AM-GM positive combination of L1 and L2:
                # alpha * (k1^2, k2^2, k1*k2) + beta * (l1^2, l2^2, l1*l2) = (k1*l1, k2*l2, 2*k1*k2*l1*l2 / D)
                alpha = Fraction(l1 * l2, D)
                beta = Fraction(k1 * k2, D)
                check(alpha > 0 and beta > 0, "Positive weights required")
                coef_X = alpha * k1 * k1 + beta * l1 * l1
                coef_Y = alpha * k2 * k2 + beta * l2 * l2
                rhs = alpha * k1 * k2 + beta * l1 * l2
                check(coef_X == Fraction(k1 * l1), "coef_X identity mismatch")
                check(coef_Y == Fraction(k2 * l2), "coef_Y identity mismatch")
                check(rhs == Fraction(2 * k1 * k2 * l1 * l2, D), "rhs identity mismatch")

                # Upper bound from AM-GM: X*Y <= (rhs/2)^2 / (coef_X * coef_Y) = k1*k2*l1*l2 / D^2
                xy_bound = (rhs / 2) * (rhs / 2) / (coef_X * coef_Y)
                check(xy_bound == Fraction(k1 * k2 * l1 * l2, D * D), "AM-GM XY bound mismatch")
                u_bez = Fraction(4) * u_lor * xy_bound
                check(u_bez == u_lor * (Fraction(1) - Fraction(1, D * D)), "1 - 1/D^2 identity mismatch")
                check(u_bez < u_lor, "Strict coprime gap required")

                # Verify attainment by symmetrized cut T_{(k2, k1)}
                cA, cB, cAB = sym_cut_ratios(p, q, k2, k1)
                phi = (cA * cB) / (cAB * cAB)
                check(phi == u_bez, "T_{(k2,k1)} attainment mismatch for (%d,%d)" % (p, q))

                # Exhaustively verify every cut vertex (r, s) satisfies phi(r, s) <= u_bez
                for r in range(p + 1):
                    for s in range(q + 1):
                        if (r == 0 and s == 0) or (r == p and s == q):
                            continue
                        ca, cb, cab = sym_cut_ratios(p, q, r, s)
                        if cab > 0:
                            check((ca * cb) / (cab * cab) <= u_bez, "Cut vertex exceeded Bezout bound")
                coprime_cases += 1
    return {
        "noncoprime_cases": noncoprime_cases,
        "coprime_cases": coprime_cases,
    }


def verify_theorem2_specializations():
    """Verify q=2 parity specialization, consecutive (q+1,q) family, and Fibonacci pairs."""
    # 1. q = 2, odd p = 3, 5, ..., 19
    odd_q2_cases = 0
    for p in range(3, 20, 2):
        k1, k2 = minimal_bezout(p, 2)
        l1, l2 = 2 - k1, p - k2
        D = k1 * l2 + k2 * l1
        check(D == p, "Expected D_{p,2} = p for odd p=%d" % p)
        u_lor = Fraction(2 * p, p - 1)
        u_sym = u_lor * (Fraction(1) - Fraction(1, D * D))
        check(u_sym == Fraction(2 * (p + 1), p), "Expected u_sym(p,2) = 2(p+1)/p")
        odd_q2_cases += 1

    # 2. Consecutive (q+1, q) for q = 2..15
    consec_cases = 0
    for q in range(2, 16):
        p = q + 1
        k1, k2 = minimal_bezout(p, q)
        check(k1 == 1 and k2 == 1, "Expected (k1,k2)=(1,1) for (q+1,q)")
        l1, l2 = q - 1, q
        D = k1 * l2 + k2 * l1
        check(D == 2 * q - 1, "Expected D_{q+1,q} = 2q-1")
        u_lor = Fraction(p * q, (p - 1) * (q - 1))
        check(u_lor == Fraction(q + 1, q - 1), "Consecutive u_Lor mismatch")
        u_sym = u_lor * (Fraction(1) - Fraction(1, D * D))
        check(u_sym == Fraction(4 * q * (q + 1), (2 * q - 1) * (2 * q - 1)), "Consecutive u_sym mismatch")
        consec_cases += 1

    # 3. Fibonacci pairs (F_{n+1}, F_n) for n = 3..12
    fib = [0, 1]
    for _ in range(14):
        fib.append(fib[-1] + fib[-2])
    fib_cases = 0
    for n in range(3, 13):
        p = fib[n + 1]
        q = fib[n]
        check(math.gcd(p, q) == 1, "Fibonacci pair must be coprime")
        k1, k2 = minimal_bezout(p, q)
        l1, l2 = q - k1, p - k2
        D = k1 * l2 + k2 * l1
        # Verify Cassini closed form:
        # When n is even: F_{n+1}*F_{n-1} - F_n^2 = +1 => (k1, k2) = (F_{n-1}, F_n) ... wait:
        # Check k1 < q = F_n and k2 < p = F_{n+1}:
        # If n is even: p*F_{n-1} - q*F_n = F_{n+1}*F_{n-1} - F_n^2 = +1 => k1 = F_{n-1}, k2 = F_n!
        # Then l1 = F_n - F_{n-1} = F_{n-2}, l2 = F_{n+1} - F_n = F_{n-1}!
        # So D = F_{n-1}^2 + F_n*F_{n-2} = 2*F_{n-1}^2 + (-1)^n? Let's check exact identity!
        if n % 2 == 0:
            check(k1 == fib[n - 1] and k2 == fib[n], "Even Fibonacci Bezout mismatch at n=%d" % n)
            check(D == fib[n - 1] * fib[n - 1] + fib[n] * fib[n - 2], "Even Fibonacci D mismatch")
        else:
            # When n is odd: F_{n+1}*F_{n-1} - F_n^2 = -1 => l1 = F_{n-1}, l2 = F_n, k1 = F_{n-2}, k2 = F_{n-1}
            check(k1 == fib[n - 2] and k2 == fib[n - 1], "Odd Fibonacci Bezout mismatch at n=%d" % n)
            check(D == fib[n - 2] * fib[n] + fib[n - 1] * fib[n - 1], "Odd Fibonacci D mismatch")
        # In BOTH parities, D = F_{n-1}^2 + F_n*F_{n-2} = F_{2n-2} + ... wait: check D = 2*F_{n-1}^2 - (-1)^n!
        check(D == 2 * fib[n - 1] * fib[n - 1] - ((-1) ** n), "Universal Fibonacci D identity mismatch at n=%d" % n)
        fib_cases += 1

    return {
        "odd_q2_cases": odd_q2_cases,
        "consec_cases": consec_cases,
        "fib_cases": fib_cases,
    }


def verify_theorem3_single_orbit_rescue():
    """Verify exact single-orbit (q^2-1)-cut rescue for M_{q+1,q}(a,b) on ab = (q+1)/(q-1), q = 2..8."""
    orbit_cases = 0
    for q in range(2, 9):
        p = q + 1
        n = p + q
        u_lor = Fraction(q + 1, q - 1)
        for a in [Fraction(q + 1, q), Fraction(3, 2)]:
            b = u_lor / a
            # Build M_{q+1, q}(a, b)
            M = [[Fraction(0) for _ in range(n)] for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    if i == j:
                        continue
                    if i < p and j < p:
                        M[i][j] = a
                    elif i >= p and j >= p:
                        M[i][j] = b
                    else:
                        M[i][j] = Fraction(1)
            # D_sb = diag(1,...,1 [p], 1/a,...,1/a [q-1], 2/a [1])
            d = [Fraction(1) for _ in range(p)] + [Fraction(1) / a for _ in range(q - 1)] + [Fraction(2) / a]
            C = [[M[i][j] / (d[i] * d[j]) for j in range(n)] for i in range(n)]

            # Single-orbit reconstruction: w * sum_{i in A, j in B1} delta({i, j}) with w = a / (2*(q-1))
            w = a / Fraction(2 * (q - 1))
            recon = [[Fraction(0) for _ in range(n)] for _ in range(n)]
            cut_count = 0
            for i_cut in range(p):
                for j_cut in range(p, n - 1):
                    S = {i_cut, j_cut}
                    cut_count += 1
                    for u in range(n):
                        for v in range(n):
                            if (u in S) != (v in S):
                                recon[u][v] += w
            check(cut_count == q * q - 1, "Expected q^2 - 1 cuts")
            for u in range(n):
                for v in range(n):
                    check(recon[u][v] == C[u][v], "Single-orbit reconstruction mismatch at q=%d (%d,%d)" % (q, u, v))
            orbit_cases += 1
    return {"orbit_cases": orbit_cases}


def main():
    r1 = verify_theorem1_coprime_dichotomy()
    r2 = verify_theorem2_specializations()
    r3 = verify_theorem3_single_orbit_rescue()
    summary = {
        "theorem1_coprime_dichotomy": r1,
        "theorem2_specializations": r2,
        "theorem3_single_orbit_rescue": r3,
        "status": "ALL_CERTIFIED_EXACT_5ZERO",
    }
    payload = json.dumps(summary, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("SUMMARY=" + payload)
    print("VERIFICATION_SHA256=" + digest)


if __name__ == "__main__":
    main()
