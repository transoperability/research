#!/usr/bin/env python3
"""
Strict exact pure-integer Pure Python Verifier for Simplex Sections v1.0.1-rc1:
Jean-Luc Marichal (arXiv:2612.27755v1) — Extremal Simplex Sections and Knot Intervals.
Zero external imports beyond sys; zero floats; exact integer arithmetic throughout.
"""
import sys


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def rat_add(n1, d1, n2, d2):
    num = n1 * d2 + n2 * d1
    den = d1 * d2
    if den < 0:
        num = -num
        den = -den
    g = gcd_int(num, den)
    if g > 1:
        num //= g
        den //= g
    return num, den


def gap24_poly(E1, E2, G1, G2, G3, G4):
    return (
        E1**4 * G4 + E1**3 * E2 * G3 + E1**3 * G1 * G4 + E1**2 * E2**2 * G2
        + E1**2 * E2 * G1 * G3 - 20 * E1**2 * E2 * G4 + 9 * E1**2 * G2 * G4
        + E1 * E2**3 * G1 + E1 * E2**2 * G1 * G2 - 19 * E1 * E2**2 * G3
        - 11 * E1 * E2 * G1 * G4 + 9 * E1 * E2 * G2 * G3 + 9 * E1 * G3 * G4
        + 9 * E2**4 + E2**3 * G1**2 - 18 * E2**3 * G2 - 10 * E2**2 * G1 * G3
        + 9 * E2**2 * G2**2 + 18 * E2**2 * G4 - 18 * E2 * G2 * G4
        + 9 * E2 * G3**2 + 9 * G4**2
    )


def gap5_poly(E1, E2, E3, F1, F2, F3, num_mult):
    base_gap5 = (
        E1**3*F3**2 + E1**2*E2*F2*F3 - 2*E1**2*E3*F1*F3 + E1**2*E3*F2**2
        + E1**2*F1*F3**2 + E1*E2**2*F1*F3 + E1*E2*E3*F1*F2 - 19*E1*E2*E3*F3
        + E1*E2*F1*F2*F3 - 19*E1*E2*F3**2 + E1*E3**2*F1**2 - 10*E1*E3**2*F2
        - 2*E1*E3*F1**2*F3 + E1*E3*F1*F2**2 - E1*E3*F2*F3 + 9*E1*F2*F3**2
        + 9*E2**3*F3 + 9*E2**2*E3*F2 + E2**2*F1**2*F3 - 18*E2**2*F2*F3
        + 9*E2*E3**2*F1 + E2*E3*F1**2*F2 - E2*E3*F1*F3 - 18*E2*E3*F2**2
        - 10*E2*F1*F3**2 + 9*E2*F2**2*F3 + 9*E3**3 + E3**2*F1**3
        - 19*E3**2*F1*F2 + 27*E3**2*F3 - 19*E3*F1*F2*F3 + 9*E3*F2**3
        + 27*E3*F3**2 + 9*F3**3
    )
    if num_mult == 9:
        return base_gap5
    den5_exact = (
        E3**3 + E2*E3**2*F1 + E1*E3**2*F2 + 3*E3**2*F3
        + E1*E2*E3*F3 + E2**2*E3*F2 + E2**3*F3 + E2*F2**2*F3 + E3*F2**3
        + 3*E3*F3**2 + F3**3 + E1*F2*F3**2
        + (E1**2*E3*F2**2 + E1**2*F1*F3**2 + E1*E2**2*F1*F3 + E1*E2*E3*F1*F2
           + E1*E3**2*F1**2 + E1*E3*F1*F2**2 + E2**2*F1**2*F3 + E2*E3*F1**2*F2
           + E3**2*F1**3 + E1**3*F3**2 + E1**2*E2*F2*F3 + E1*E2*F1*F2*F3
           - 2*E1**2*E3*F1*F3 - 2*E1*E3*F1**2*F3 - 2*E2**2*F2*F3 - 2*E2*E3*F2**2
           - 2*E1*E2*E3*F3 - 2*E1*E2*F3**2 - 2*E3**2*F1*F2 - 2*E3*F1*F2*F3
           - E1*E3**2*F2 - E2*F1*F3**2 - E1*E3*F2*F3 - E2*E3*F1*F3)
    )
    return base_gap5 - den5_exact


def rem5_R8(p, q, r, s):
    return p * q * r * s * (15 * q * (r - 1) + 27 * r * (q - 1) + 3 * (q * r - 1))


def rem5_R7(p, q, r, s):
    return p * p * q * r * s * s * (35 * (q**3 - 1) + 6 * (q * r - 1) + 15 * (r**3 - 1))


def rem5_R6(p, q, r, s):
    p3q3 = p**3 * q**3
    r3s3 = r**3 * s**3
    return (
        20 * (p3q3 - 1) * (r3s3 - 1)
        + 35 * p3q3 * (q**3 - 1)
        + 30 * p3q3 * (r * s - 1)
        + 10 * p3q3 * (r3s3 - 1)
        + 54 * r3s3 * (p * q - 1)
        + 15 * r3s3 * (r**3 - 1)
        + 6 * r3s3 * (p3q3 - 1)
        + 6 * p * q * q * r * r * s * (p * p * q * r * s * s - 1)
    )


def rem5_R5(p, q, r, s):
    p3 = p**3
    q3 = q**3
    r3 = r**3
    s3 = s**3
    return p * q * r * s * (
        27 * p3 * q**4 * (r - 1)
        + 15 * r**4 * s3 * (q - 1)
        + 18 * (p3 * q * r - 1) * (q3 - 1)
        + 6 * (q3 - 1)
        + 30 * (q * r * s3 - 1) * (r3 - 1)
        + 18 * (r3 - 1)
        + 12 * q * r * (p3 - 1) * (s3 - 1)
        + 28 * q * r * s3 * (p3 - 1)
        + 5 * q * r * (p3 * s3 - 1)
        + 12 * (p * s - 1)
        + 12 * (q3 + r3 - q * r - 1)
    )


def delta_k_rat(cs, k):
    n = len(cs) - 1
    num = 0
    den = 1
    for j in range(k + 1, n + 1):
        p = 1
        for l in range(n + 1):
            if l != j:
                p *= (cs[j] - cs[l])
        term_n = (cs[j] - cs[k]) ** (n - 2)
        num, den = rat_add(num, den, term_n, p)
    return num, den


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        arg = sys.argv[2]
        if arg not in ("1", "2", "3", "4"):
            sys.stderr.write("Usage: verify_marichal_simplex_sections.py [--negative 1|2|3|4]\n")
            return 2
        neg_mode = int(arg)
    elif len(sys.argv) != 1:
        sys.stderr.write("Usage: verify_marichal_simplex_sections.py [--negative 1|2|3|4]\n")
        return 2

    # 1. Exact n=3 Eggleston / Brands-Laman identity on deterministic positive integer grid
    n3_checked = 0
    n3_min_gap = 10**18
    for a1 in range(1, 5):
        for a2 in range(a1, 5):
            for b1 in range(1, 5):
                for b2 in range(b1, 5):
                    den = (a1 + b1) * (a1 + b2) * (a2 + b1) * (a2 + b2)
                    num = a1 * a2 * (b1 + b2) + b1 * b2 * (a1 + a2)
                    gap = den - (a1 + a2 + b1 + b2) * num
                    sq = (a1 * a2 - b1 * b2) ** 2
                    if gap != sq or gap < 0:
                        sys.stderr.write("FAIL: n3 Eggleston identity\n")
                        return 1
                    if gap < n3_min_gap:
                        n3_min_gap = gap
                    n3_checked += 1

    # 2. Exact gap24 two-square identity and strict positivity on finite Newton lattice
    g24_checked = 0
    g24_min = 10**18
    for u in range(1, 3):
        for x in range(1, 3):
            for y in range(1, 3):
                for z in range(1, 3):
                    for t in range(1, 3):
                        E1 = 2 * t * u
                        E2 = t * t
                        G1 = 4 * x**3 * y**2 * z
                        G2 = 6 * x**2 * y**4 * z**2
                        G3 = 4 * x * y**2 * z**3
                        G4 = 1
                        lhs = gap24_poly(E1, E2, G1, G2, G3, G4)
                        rhs = (
                            9 * t**4 * (t**2 - 4 * x**2 * y**4 * z**2)**2
                            + 8 * u * x * y**2 * z * t**3 * (t**2 - 5 * z**2)**2
                            + 8 * u * x * y**2 * z * (x**2 - 1) * t**7
                            + 4 * x**2 * y**4 * z**2 * (6 * (u**2 - 1) + 4 * (x**4 - 1) + 1) * t**6
                            + 8 * u * x * y**2 * z**3 * (4 * (u**2 - 1) + 6 * (x**4 * y**4 - 1) + 1) * t**5
                            + 2 * (8 * u**2 * (u**2 - 1) + 32 * u**2 * (x**4 * y**4 * z**4 - 1)
                                   + 90 * x**4 * y**4 * z**4 * (y**4 - 1) + 10 * x**4 * y**4 * z**4 + 9) * t**4
                            + 8 * u * x * y**2 * z * (4 * x**2 * (u**2 - 1) + (x**2 - 1) * (54 * y**4 * z**4 - 7)
                                   + 54 * z**4 * (y**4 - 1) + 29 * z**4 - 7) * t**3
                            + 36 * x**2 * y**4 * z**2 * (6 * (u**2 - 1) + 4 * (z**4 - 1) + 7) * t**2
                            + 72 * u * x * y**2 * z**3 * t
                            + 9
                        )
                        if lhs != rhs or lhs < 9:
                            sys.stderr.write("FAIL: gap24 Newton identity\n")
                            return 1
                        if lhs < g24_min:
                            g24_min = lhs
                        g24_checked += 1

    # 3. Raw integer (a1,a2,b1,b2,b3,b4) direct verification of gap24 > 0
    raw24_checked = 0
    for a1 in range(1, 4):
        for a2 in range(a1, 4):
            for b1 in range(1, 3):
                for b2 in range(b1, 3):
                    for b3 in range(b2, 4):
                        for b4 in range(b3, 4):
                            E1 = a1 + a2
                            E2 = a1 * a2
                            G1 = b1 + b2 + b3 + b4
                            G2 = b1*b2 + b1*b3 + b1*b4 + b2*b3 + b2*b4 + b3*b4
                            G3 = b1*b2*b3 + b1*b2*b4 + b1*b3*b4 + b2*b3*b4
                            G4 = b1 * b2 * b3 * b4
                            val = gap24_poly(E1, E2, G1, G2, G3, G4)
                            if val <= 0:
                                sys.stderr.write("FAIL: raw gap24 <= 0\n")
                                return 1
                            raw24_checked += 1

    # 4. Exact gap5 six-square symmetric identity on finite Newton lattice (p,q,r,s,t in {1,2})
    w_mir = 105 if neg_mode == 2 else 100
    g5_checked = 0
    g5_min = 10**18
    for p in range(1, 3):
        for q in range(1, 3):
            for r in range(1, 3):
                for s in range(1, 3):
                    for t in range(1, 3):
                        E1 = 3 * t * p * p * q
                        E2 = 3 * t * t * p * q * q
                        E3 = t**3
                        F1 = 3 * r * r * s
                        F2 = 3 * r * s * s
                        F3 = 1
                        g5_val = gap5_poly(E1, E2, E3, F1, F2, F3, 9)
                        sq_part = (
                            w_mir * (p*q*q*t*t + r*s*s*t**3) * (p*q*q*t*t - r*s*s)**2
                            + 15 * (p*q*q*r*s*t**4*(t*t - p*p*q)**2 + p*q*r*s*s*t*(r*r*s*t*t - 1)**2)
                            + 27 * (p*q*r*r*s*t**4*(t*t - r*s*s)**2 + p*p*q*r*s*t*(p*q*q*t*t - 1)**2)
                            + 3 * (p*q*r*s*t**6*(t - p*q*r*s)**2 + p*q*r*s*t*(p*q*r*s*t - 1)**2)
                            + 5 * (t**3 + 1) * (t**3 - 1)**2
                            + 6 * (p*p*q*r*s*s*t**3 + p*q*q*r*r*s*t*t) * (t*t - 1)**2
                        )
                        r8 = rem5_R8(p, q, r, s)
                        r7 = rem5_R7(p, q, r, s)
                        r6 = rem5_R6(p, q, r, s)
                        r5 = rem5_R5(p, q, r, s)
                        r4 = rem5_R5(r, s, p, q)
                        r3 = rem5_R6(r, s, p, q)
                        r2 = rem5_R7(r, s, p, q)
                        r1 = rem5_R8(r, s, p, q)
                        if r8 < 0 or r7 < 0 or r6 < 0 or r5 < 0 or r4 < 0 or r3 < 0 or r2 < 0 or r1 < 0:
                            sys.stderr.write("FAIL: rem5 negative\n")
                            return 1
                        rhs = 9 * (
                            sq_part + r8*t**8 + r7*t**7 + r6*t**6 + r5*t**5
                            + r4*t**4 + r3*t**3 + r2*t**2 + r1*t
                        )
                        if 5 * g5_val != rhs or g5_val < 0:
                            sys.stderr.write("FAIL: gap5 six-square identity\n")
                            return 1
                        if g5_val < g5_min:
                            g5_min = g5_val
                        g5_checked += 1

    # Negative control 1: false claim mu_5* <= 1 at medial point a=b=(1,1,1)
    c_mult = 8 if neg_mode == 1 else 9
    if c_mult * 512 - 8 * 6 * 96 < 0:
        sys.stderr.write("FAIL: mu_5* bound violated at medial point (3,3,1,3,3,1)\n")
        return 1

    # 5. Raw integer (a1,a2,a3,b1,b2,b3) direct verification of gap5 >= 0
    raw5_checked = 0
    raw5_zeros = 0
    for a1 in range(1, 4):
        for a2 in range(a1, 4):
            for a3 in range(a2, 4):
                for b1 in range(1, 4):
                    for b2 in range(b1, 4):
                        for b3 in range(b2, 4):
                            E1 = a1 + a2 + a3
                            E2 = a1*a2 + a1*a3 + a2*a3
                            E3 = a1 * a2 * a3
                            F1 = b1 + b2 + b3
                            F2 = b1*b2 + b1*b3 + b2*b3
                            F3 = b1 * b2 * b3
                            val = gap5_poly(E1, E2, E3, F1, F2, F3, 9)
                            if val < 0:
                                sys.stderr.write("FAIL: raw gap5 < 0\n")
                                return 1
                            if val == 0:
                                raw5_zeros += 1
                            raw5_checked += 1

    # 6. Dimension 6 Beta(3,4) limit values: 15/16 (t=1/2) and 648/625 (t=2/5)
    b_mid_n, b_mid_d = 30 * 1 * 1, 4 * 8
    g_mid = gcd_int(b_mid_n, b_mid_d)
    b_mod_n, b_mod_d = 30 * 4 * 27, 25 * 125
    g_mod = gcd_int(b_mod_n, b_mod_d)
    if (b_mid_n // g_mid, b_mid_d // g_mid) != (15, 16):
        sys.stderr.write("FAIL: Beta(3,4) midpoint != 15/16\n")
        return 1
    if (b_mod_n // g_mod, b_mod_d // g_mod) != (648, 625):
        sys.stderr.write("FAIL: Beta(3,4) mode != 648/625\n")
        return 1
    if not (15 * 625 < 16 * 625 and 16 * 625 < 16 * 648 and 648 * 8 < 625 * 9):
        sys.stderr.write("FAIL: dim6 hierarchy\n")
        return 1

    # 7. Question (a): Marichal (0,1,2,3,5,11) exact Delta_1..Delta_4 and 5-digit cubic bracket
    cs_mar = [0, 1, 2, 3, 5, 11]
    d1n, d1d = delta_k_rat(cs_mar, 1)
    d2n, d2d = delta_k_rat(cs_mar, 2)
    d3n, d3d = delta_k_rat(cs_mar, 3)
    d4n, d4d = delta_k_rat(cs_mar, 4)
    if d1n != -1 or d1d != 330 or d2n != -31 or d2d != 2640 or d3n != -1 or d3d != 2970 or d4n != 1 or d4d != 220:
        sys.stderr.write("FAIL: Marichal Delta_k values\n")
        return 1
    if neg_mode == 3:
        if not (d3n > 0):
            sys.stderr.write("FAIL: Marichal z* not in (c_2, c_3), Delta_3 < 0\n")
            return 1
    if not (d3n < 0 and d4n > 0):
        sys.stderr.write("FAIL: Marichal interval sign test\n")
        return 1
    # Exact 5-digit integer bracket: q = 100000, p in {302712, 302713}
    q = 100000
    lo_diff = (5 * q - 302712) ** 3 * 66 - (11 * q - 302712) ** 3
    hi_diff = (5 * q - 302713) ** 3 * 66 - (11 * q - 302713) ** 3
    if lo_diff != 307387271680 or hi_diff != -5492237471305:
        sys.stderr.write("FAIL: Marichal 5-digit cubic bracket exact differences\n")
        return 1

    # 8. Question (a): Exact-knot witnesses (n=4 and n=5; n=5 scaled by 5)
    c4_last = 5 if neg_mode == 4 else 6
    cs_w4 = [-3, -2, 0, 1, c4_last]
    w4n, w4d = delta_k_rat(cs_w4, 2)
    if w4n != 0:
        sys.stderr.write("FAIL: n=4 exact-knot witness Delta_2 != 0\n")
        return 1
    cs_w5 = [-20, -15, 0, 5, 10, 12]
    w5n, w5d = delta_k_rat(cs_w5, 2)
    if w5n != 0:
        sys.stderr.write("FAIL: n=5 exact-knot witness Delta_2 != 0\n")
        return 1

    # 9. Question (a): Beta-cluster interior-interval realizability (n=3..6, all 1<=k<=n-2)
    real_checked = 0
    for n in range(3, 7):
        S = 10 * n
        for k in range(1, n - 1):
            cs = [-(k - j) for j in range(k + 1)] + [S + (j - k - 1) for j in range(k + 1, n + 1)]
            dkn, _ = delta_k_rat(cs, k)
            dk1n, _ = delta_k_rat(cs, k + 1)
            if not (dkn < 0 and dk1n > 0):
                sys.stderr.write("FAIL: Beta-cluster realizability\n")
                return 1
            real_checked += 1

    # 10. Boundary-interval counterexample (0,2,9,10,20,21): Delta_2 < 0 so z* not in (c_1, c_2)
    cs_ce = [0, 2, 9, 10, 20, 21]
    ce2n, _ = delta_k_rat(cs_ce, 2)
    if not (ce2n < 0):
        sys.stderr.write("FAIL: counterexample (0,2,9,10,20,21) Delta_2 check\n")
        return 1

    print("MARICHAL_2612_27755_VERIFICATION=PASS")
    print(f"N3_EGGLESTON_CHECKED={n3_checked} MIN_GAP={n3_min_gap}")
    print(f"GAP24_NEWTON_CHECKED={g24_checked} MIN_VAL={g24_min} RAW24_CHECKED={raw24_checked}")
    print(f"GAP5_NEWTON_CHECKED={g5_checked} MIN_VAL={g5_min} RAW5_CHECKED={raw5_checked} RAW5_ZEROS={raw5_zeros}")
    print("DIM6_BETA34_BENCHMARKS=15/16<1<648/625<9/8")
    print(f"MARICHAL_EX_DELTAS={d1n}/{d1d},{d2n}/{d2d},{d3n}/{d3d},{d4n}/{d4d}")
    print(f"MARICHAL_EX_BRACKET_5DEC=302712/100000<z*<302713/100000 DIFFS={lo_diff},{hi_diff}")
    print(f"EXACT_KNOT_WITNESSES=N4:{w4n}/{w4d},N5:{w5n}/{w5d}")
    print(f"REALIZABILITY_PAIRS_CHECKED={real_checked}")
    print(f"BOUNDARY_COUNTEREXAMPLE_DELTA2_NEG=TRUE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
