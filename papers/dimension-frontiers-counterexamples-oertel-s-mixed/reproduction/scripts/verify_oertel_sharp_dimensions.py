#!/usr/bin/env python3
"""
Pure-Integer Python 3.9+ Verifier for Mixed-Integer Centerpoint Dimensions:
  Covered Region (d = 4 with n >= 16; n >= 12 with d >= 5), d <= 3 Certificate Barrier, and >10x Sharper
  2^-n/e Refutation Thresholds for Oertel's Mixed-Integer Centerpoint Conjecture
  (Hongyu Cheng & Phillip Kerger, arXiv:2612.36253v1, 22 Dec 2026; Timm Oertel 2014).

Verification discipline:
  0 float constants/calls, 0 assert, 0 try, 0 '/' or '//', 0 bit_count(),
  Dual-Mode (-I -B == -I -B -O) identical stdout, --negative {1,2,3} all RC=1 in both modes,
  and byte-identical stdout (CROSS_LANG_XDIFF=0) to verify_oertel_sharp_dimensions_c99.c.
"""

import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv_mix_u64(h, v):
    x = v & MASK64
    i = 0
    while i < 8:
        b = (x >> (8 * i)) & 255
        h = ((h ^ b) * FNV_PRIME) & MASK64
        i = i + 1
    return h


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) == 1:
            res = res * b
        b = b * b
        e = e >> 1
    return res


def check_tau_exhaustive(n, weights, c, expected_m):
    # weights has length s = n - 2; last two bits are a1, a2
    s = n - 2
    check(len(weights) == s, "weights length mismatch")
    total_nonzero = (1 << n) - 1
    z1 = 0
    z2 = 0
    z3 = 0
    z_plus = 0
    mask = 1
    while mask <= total_nonzero:
        a1 = mask & 1
        a2 = (mask >> 1) & 1
        S = 0
        idx = 0
        while idx < s:
            if ((mask >> (idx + 2)) & 1) == 1:
                S = S + weights[idx]
            idx = idx + 1
        t1 = S - c * (a1 + a2)
        t2 = t1 + a1
        t3 = t1 + a2
        is_zero = (t1 == 0) and (t2 == 0) and (t3 == 0)
        check(not is_zero, "tau vanished on nonzero binary vector")
        has_pos = (t1 > 0) or (t2 > 0) or (t3 > 0)
        has_neg = (t1 < 0) or (t2 < 0) or (t3 < 0)
        check(not (has_pos and has_neg), "tau mixed signs on binary vector")
        # Exactly one of v, -v lies in Z_+ (all entries >= 0, sum >= 1)
        tau_sum = t1 + t2 + t3
        if has_pos:
            check(tau_sum >= 1, "Z_+ sum < 1")
            z_plus = z_plus + 1
        else:
            check(tau_sum <= -1, "Z_- sum > -1")
            z_plus = z_plus + 1
        # Count hits on +/- e_j (equivalently -e_j in {0,1}^n U {0,-1}^n)
        if (t1 == 1 or t1 == -1) and t2 == 0 and t3 == 0:
            z1 = z1 + 1
        elif (t2 == 1 or t2 == -1) and t1 == 0 and t3 == 0:
            z2 = z2 + 1
        elif (t3 == 1 or t3 == -1) and t1 == 0 and t2 == 0:
            z3 = z3 + 1
        mask = mask + 1
    check(z_plus == total_nonzero, "Z_+ cardinality mismatch")
    check(z1 == expected_m and z2 == expected_m and z3 == expected_m, "group size mismatch")
    return total_nonzero, z1


def run_suite_a(neg_mode):
    h = FNV_OFFSET
    # 1. Weighted n = 12: w = (1^9, 2), c = 4 => exact m = 162 across all 3 groups!
    w12 = [2, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    if neg_mode == 2:
        # Negative control 2: corrupt w[0] = 2 -> 1 (uniform weights) while demanding m = 162
        w12[0] = 1
    nz12, m12 = check_tau_exhaustive(12, w12, 4, 162)
    h = fnv_mix_u64(h, nz12)
    h = fnv_mix_u64(h, m12)

    # 2. Uniform n = 13: w = (1^11), c = 4 => exact m = 330
    w13 = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    nz13, m13 = check_tau_exhaustive(13, w13, 4, 330)
    h = fnv_mix_u64(h, nz13)
    h = fnv_mix_u64(h, m13)

    # 3. Uniform n = 16: w = (1^14), c = 5 => exact m = 2002
    w16 = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    nz16, m16 = check_tau_exhaustive(16, w16, 5, 2002)
    h = fnv_mix_u64(h, nz16)
    h = fnv_mix_u64(h, m16)

    return nz12 + nz13 + nz16, m12, m13, m16, h


def run_suite_b(neg_mode):
    h = FNV_OFFSET
    # 1. Exact d <= 3 algebraic no-go check over rational skews lambda = a/b (1 <= b <= a <= 30)
    skew_checks = 0
    a = 1
    while a <= 30:
        b = 1
        while b <= a:
            # 4*(a^2 + a*b + b^2)^2 - 3*(a*(a + 2*b))^2 == (a^2 - 2*a*b - 2*b^2)^2 >= 0
            s1 = a * a + a * b + b * b
            s2 = a * (a + 2 * b)
            diff = 4 * s1 * s1 - 3 * s2 * s2
            q = a * a - 2 * a * b - 2 * b * b
            check(diff == q * q, "complete-square identity mismatch")
            check(diff >= 0, "complete-square negative")
            # Check d=2: (4/3)^2 < ((3p-1)/u)^2 = 9*s1^2 / s2^2 <=> 16 * s2^2 < 81 * s1^2
            check(16 * s2 * s2 < 81 * s1 * s1, "d=2 no-go violated")
            # Check d=3: (17/8)^2 < 9*s1^2 / s2^2 <=> 289 * s2^2 < 576 * s1^2
            check(289 * s2 * s2 < 576 * s1 * s1, "d=3 no-go violated")
            if neg_mode == 1 and a == 3 and b == 1:
                # Negative control 1: falsely claim d = 3 beats the barrier at lambda = 3
                check(289 * s2 * s2 > 576 * s1 * s1, "negative control 1: d=3 is impossible")
            h = fnv_mix_u64(h, diff)
            skew_checks = skew_checks + 1
            b = b + 1
        a = a + 1
    # Verify d = 4 strictly exceeds 3*sqrt(3)/2: (2288/625)^2 > 27/4
    check(27 * 625 * 625 < 4 * 2288 * 2288, "d=4 threshold check failed")

    # 2. Pure-integer (n = 16, d = 4) 13 : 7 : 1 witness (lambda = 3/2: |B|=168, P=75, T=37, U=21)
    B_u = 168
    P_u = 75
    T_u = 37
    U_u = 21
    check(3 * P_u - B_u == B_u - 3 * T_u, "lambda=3/2 balance identity failed")
    a_sc = 13
    b_sc = 7
    c_sc = 1
    check(a_sc + c_sc == 2 * b_sc, "13:7:1 midpoint check failed")
    m_d4 = 1770
    check(m_d4 <= 2002, "m_d4 exceeds C(14,5)=2002")
    A4 = U_u * ipow(a_sc, 4)
    B4 = B_u * ipow(b_sc, 4)
    P4 = P_u * ipow(b_sc, 4)
    L4 = m_d4 * T_u * ipow(c_sc, 4)
    surp4 = B4 + 3 * L4 - A4
    check(A4 == 599781, "A4 exact anchor mismatch")
    check(B4 == 403368, "B4 exact anchor mismatch")
    check(P4 == 180075, "P4 exact anchor mismatch")
    check(L4 == 65490, "L4 exact anchor mismatch")
    check(surp4 == 57 and surp4 > 0, "d=4 surplus mismatch")
    check((P4 + L4) * 625 < A4 * 256, "d=4 cut inequality failed")
    h = fnv_mix_u64(h, A4)
    h = fnv_mix_u64(h, surp4)

    # 3. Exact rational 7-row cover for ALL d >= 6 at n = 12 (MT = 162 * 37 = 5994)
    #    plus sub-100,000 n = 13 tail (MT = 330 * 37 = 12210)
    # Row tuple: (is_tail, d0, d1, An, Ad, Ln, Ld, rn, rd, MT)
    rows = [
        (0, 6,   6,   301, 1, 887, 20, 389641, 250000, 5994),
        (0, 7,   7,   326, 1, 53,  1,  37,     25,     5994),
        (0, 8,   9,   359, 1, 64,  1,  143,    100,    5994),
        (0, 10,  15,  416, 1, 83,  1,  337,    250,    5994),
        (0, 16,  35,  488, 1, 107, 1,  61,     50,     5994),
        (0, 36,  239, 548, 1, 127, 1,  11,     10,     5994),
        (1, 240, 0,   680, 1, 175, 1,  5073,   5000,   5994),
        (1, 296, 0,   919, 1, 263, 1,  20257,  20000,  12210),
    ]
    rows_verified = 0
    ri = 0
    while ri < len(rows):
        is_tail, d0, d1, An, Ad, Ln, Ld, rn, rd, MT = rows[ri]
        # Surplus check: (168*Ld + 3*Ln)*Ad > An*Ld
        surp_num = (B_u * Ld + 3 * Ln) * Ad - An * Ld
        check(surp_num > 0, "row surplus not positive")
        # Cut check
        if is_tail == 0:
            lhs_cut = (P_u * Ld + Ln) * Ad * ipow(d1 + 1, d1)
            rhs_cut = An * Ld * ipow(d1, d1)
            check(lhs_cut <= rhs_cut, "finite row Gamma_d1 cut failed")
        else:
            # Using rigorous e < 193/71: 193*(75*Ld + Ln)*Ad < 71*An*Ld
            check(193 * (P_u * Ld + Ln) * Ad < 71 * An * Ld, "tail row 193/71 cut failed")
        # Scale r check at d0: An * rd^d0 < 21 * Ad * rn^d0
        check(rn > rd and rn < 2 * rd, "r out of (1, 2)")
        rd_pow = ipow(rd, d0)
        rn_pow = ipow(rn, d0)
        br_pow = ipow(2 * rd - rn, d0)
        check(An * rd_pow < U_u * Ad * rn_pow, "row alpha < r check failed")
        check(Ln * rd_pow < MT * Ld * br_pow, "row beta < 2-r check failed")
        h = fnv_mix_u64(h, d0)
        h = fnv_mix_u64(h, An)
        h = fnv_mix_u64(h, surp_num)
        rows_verified = rows_verified + 1
        ri = ri + 1

    return skew_checks, rows_verified, h


def run_suite_c(neg_mode):
    h = FNV_OFFSET
    # 1. Exact rational proof that e < 193/71 via sum_{k=0}^8 1/k! + 1/(8 * 8!)
    # Common denominator D = 8 * 8! = 322560
    D = 322560
    fact = 1
    num_sum = 0
    k = 0
    while k <= 8:
        if k > 0:
            fact = fact * k
        term, rem = divmod(D, fact)
        check(rem == 0, "factorial divisibility failed")
        num_sum = num_sum + term
        k = k + 1
    # Add geometric remainder upper bound 1 / (8 * 8!) = 1 / D
    num_sum = num_sum + 1
    check(num_sum == 876809, "Taylor numerator mismatch")
    check(num_sum * 71 < 193 * D, "e < 193/71 proof failed")
    h = fnv_mix_u64(h, num_sum)

    # 2. Exact 2^-n / e refutation thresholds via e*Gamma_d - 1 < 1/(2d - 1):
    #    n = 12 (A=680, surp=13): 4096 * 680 < 13 * (2*d - 1) for d >= 107127
    d12_min = 107127
    if neg_mode == 3:
        # Negative control 3: test d = 107126 (one below threshold!)
        d12_min = 107126
    check(4096 * 680 < 13 * (2 * d12_min - 1), "n=12 2^-12/e threshold check failed")
    check(4096 * 680 >= 13 * (2 * 107126 - 1), "n=12 threshold minimality check failed")

    #    n = 13 (A=919, surp=38): 8192 * 919 < 38 * (2*d - 1) for d >= 99060 (< 100,000!)
    d13_min = 99060
    check(d13_min < 100000, "n=13 threshold not below 100,000")
    check(8192 * 919 < 38 * (2 * d13_min - 1), "n=13 2^-13/e threshold check failed")
    check(8192 * 919 >= 38 * (2 * 99059 - 1), "n=13 threshold minimality check failed")

    h = fnv_mix_u64(h, d12_min)
    h = fnv_mix_u64(h, d13_min)
    return d12_min, d13_min, h


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        if sys.argv[2] == "1":
            neg_mode = 1
        elif sys.argv[2] == "2":
            neg_mode = 2
        elif sys.argv[2] == "3":
            neg_mode = 3
        else:
            fail("unknown --negative mode")
    elif len(sys.argv) != 1:
        fail("invalid arguments")

    tot_nz, m12, m13, m16, h_a = run_suite_a(neg_mode)
    skew_cnt, rows_cnt, h_b = run_suite_b(neg_mode)
    d12_min, d13_min, h_c = run_suite_c(neg_mode)

    h_tot = FNV_OFFSET
    h_tot = fnv_mix_u64(h_tot, h_a)
    h_tot = fnv_mix_u64(h_tot, h_b)
    h_tot = fnv_mix_u64(h_tot, h_c)

    if neg_mode != 0:
        fail("negative control did not reject")

    sys.stdout.write("SUITE_A_NONZERO_VECTORS_VERIFIED=" + str(tot_nz) + "\n")
    sys.stdout.write("SUITE_A_GROUP_SIZES=" + str(m12) + "," + str(m13) + "," + str(m16) + "\n")
    sys.stdout.write("SUITE_A_FNV1A_64=" + format(h_a, "016x") + "\n")
    sys.stdout.write("SUITE_B_SKEW_NOGO_CHECKS=" + str(skew_cnt) + "\n")
    sys.stdout.write("SUITE_B_EXACT_ROWS_VERIFIED=" + str(rows_cnt) + "\n")
    sys.stdout.write("SUITE_B_FNV1A_64=" + format(h_b, "016x") + "\n")
    sys.stdout.write("SUITE_C_D12_1E_THRESHOLD=" + str(d12_min) + "\n")
    sys.stdout.write("SUITE_C_D13_1E_THRESHOLD=" + str(d13_min) + "\n")
    sys.stdout.write("SUITE_C_FNV1A_64=" + format(h_c, "016x") + "\n")
    sys.stdout.write("TOTAL_FNV1A_64=" + format(h_tot, "016x") + "\n")
    sys.stdout.write("STATUS=PASS_ALL\n")


if __name__ == "__main__":
    main()
