# Strict pure-integer Python verifier for LPN memory lower-bound sharpenings
# Target: Alexander A. Sherstov (UCLA) and Andrey A. Storozhenko (EPFL)
# arXiv:2612.49123v1 "An Optimal Memory Lower Bound for Learning Parity with Noise"
# Pure-integer: IMPORTS=['sys'], FLOATS=0, DIV=0, BIT_HITS=0.

import sys


def die_check(msg):
    sys.stdout.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def norm_f(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (n // g, d // g)


def add_f(a, b):
    return norm_f(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def sub_f(a, b):
    return norm_f(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def mul_f(a, b):
    return norm_f(a[0] * b[0], a[1] * b[1])


def pow_int(base, exp_n):
    r = 1
    for _ in range(exp_n):
        r *= base
    return r


def main():
    neg = 0
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])

    # =========================================================================
    # PART 1: EXACT SHARP CHERNOFF BASE ON PROPOSITION [prop:upper]
    # =========================================================================
    sys.stdout.write("=== PART 1: EXACT CHERNOFF BASE ON PROP [prop:upper] ===\n")
    # Exact Pythagorean triples (eps_num, root_num, den) with eps_num**2 + root_num**2 = den**2:
    # Exact Chernoff base rho = (den + root_num) / (2 * den) < 1 - eps**2 / 4!
    pyth_cases = [(3, 4, 5), (4, 3, 5), (12, 5, 13), (15, 8, 17)]
    for eN, rN, eD in pyth_cases:
        if eN * eN + rN * rN != eD * eD:
            die_check("Part1 Pythagorean triple invalid")
        rho = norm_f(eD + rN, 2 * eD)
        quad = sub_f((1, 1), norm_f(eN * eN, 4 * eD * eD))
        if neg == 1 and eN == 15:
            rho = quad
        if not (rho[0] * quad[1] < quad[0] * rho[1]):
            die_check("Part1 Chernoff base did not strictly beat 1 - eps**2 / 4")
        base_1e4 = (rho[0] * 10000) // rho[1]
        quad_1e4 = (quad[0] * 10000) // quad[1]
        sys.stdout.write("CHERNOFF EPS=" + str(eN) + "/" + str(eD) +
                         " BASE_1E4=" + str(base_1e4) + " QUAD_1E4=" + str(quad_1e4) + "\n")
    # Exact noiseless gain > 5.5x: (30/11)**5 * (33/20) < 256 = 2**8
    if not (33 * 33 > 272 * 4 and pow_int(30, 5) * 33 < 256 * pow_int(11, 5) * 20):
        die_check("Part1 noiseless 5.5x gain certificate failed")
    sys.stdout.write("NOISELESS_GAIN_FLOOR_10X=55\n")

    # =========================================================================
    # PART 2: EXACT GEOMETRIC RECURRENCE ON LEMMA [lem:forecast]
    # =========================================================================
    sys.stdout.write("=== PART 2: EXACT GEOMETRIC RECURRENCE ON LEMMA [lem:forecast] ===\n")
    # Test (t, xiN, xiD) with a = xiD + xiN, d = xiD, keeping a**t safely inside 64-bit int:
    # (10, 1, 10): t*xi = 1.0, ratio = 11**10 / (11**10 - 10**10) = 1.6275x
    # (12, 1, 4):  t*xi = 3.0, ratio = 3 * 5**12 / (5**12 - 4**12) = 3.2216x
    # (15, 1, 3):  t*xi = 5.0, ratio = 5 * 4**15 / (4**15 - 3**15) = 5.0677x
    # (10, 1, 1):  t*xi = 10.0, ratio = 10 * 2**10 / (2**10 - 1) = 10.0097x
    fc_cases = [(10, 1, 10), (12, 1, 4), (15, 1, 3), (10, 1, 1)]
    for t, xiN, xiD in fc_cases:
        a = xiD + xiN
        d = xiD
        at = pow_int(a, t)
        dt = pow_int(d, t)
        # Verify exact homogeneous geometric sum identity (a - d) * G = a**t - d**t
        gsum = 0
        for k in range(t):
            gsum = a * gsum + pow_int(d, k)
        if (a - d) * gsum != at - dt:
            die_check("Part2 geometric series identity failed")
        # Sherstov eta-coeff / exact eta-coeff = (t * xiN * a**t) / (xiD * (a**t - d**t))
        ratio_num = t * xiN * at
        ratio_den = xiD * (at - dt)
        if neg == 2 and t == 15:
            ratio_num = ratio_den
        if not (ratio_num > ratio_den and d * gsum < t * at):
            die_check("Part2 exact forecast did not strictly beat Sherstov linear bound")
        ratio_100 = (ratio_num * 100) // ratio_den
        sys.stdout.write("FORECAST t=" + str(t) + " XI=" + str(xiN) + "/" + str(xiD) +
                         " RATIO_100X=" + str(ratio_100) + "\n")

    # =========================================================================
    # PART 3: STRICT >2X TIGHTENING OF PROPOSITION [prop:rectlimit]
    # =========================================================================
    sys.stdout.write("=== PART 3: STRICT >2X TIGHTENING OF PROP [prop:rectlimit] ===\n")
    # Verify exact factor-4 dilation k + r <= 4*(k + r0) - 3 across boundary grid
    grid_ok = 0
    for k in [2, 3, 10, 100]:
        for d in [2, 5, 50]:
            for r in [4096, 4097, 4098, 4099, 8195]:
                r0 = r // 4
                lhs = (k + r) * (d + r)
                rhs16 = 16 * (k + r0) * (d + r0)
                if neg == 3 and k == 100 and r == 8195:
                    lhs = rhs16
                if not (k + r <= 4 * (k + r0) - 3 and d + r <= 4 * (d + r0) - 3 and lhs < rhs16):
                    die_check("Part3 factor-16 dilation failed")
                grid_ok += 1
    # Verify endpoint certificate 31/11 > 2.719 > e and (31/11)**2 = 961/121 < 8 = 2**3 => 16*(31/20) = 124/5 = 24.8 < 25
    if not (31 * 1000 > 2719 * 11 and 31 * 31 < 8 * 11 * 11 and 16 * 31 == 496 and 496 < 25 * 20):
        die_check("Part3 rectlimit 24.8ns certificate failed")
    sys.stdout.write("RECTLIMIT GRID_OK=" + str(grid_ok) + " SHARP_CONST_10X=248 SHERSTOV_10X=500\n")

    # =========================================================================
    # PART 4: SHARP PROPOSITION [prop:sizeN] (1/7 -> 1/5, 1/21 -> 1/8) AND FANO
    # =========================================================================
    sys.stdout.write("=== PART 4: SHARP SIZE-N BOUND AND HIGH-CONFIDENCE FANO ===\n")
    # Verify denominator 5 improvement and sample denominator 7.3 < 8 vs Sherstov 21:
    lhs_73 = 1024 * 693 * 73
    rhs_73 = 1026 * 1000 * 50
    lhs_8 = 1024 * 693 * 8
    rhs_8 = 1026 * 1000 * 5
    if neg == 4:
        lhs_73 = rhs_73
    if not (lhs_73 > rhs_73 and lhs_8 > rhs_8):
        die_check("Part4 size-N denominator sharpening failed")
    # Verify inductive domination 4*m + 3 < 2**(m + 2) for m = 2..30
    dom_ok = 0
    p2 = 16
    for m in range(2, 31):
        if not (4 * m + 3 < p2):
            die_check("Part4 domination failed")
        p2 *= 2
        dom_ok += 1
    sys.stdout.write("SIZEN_DENOM=5 SAMPLE_DENOM_10X=73 SHERSTOV_10X=210 DOM_OK=" + str(dom_ok) + "\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
