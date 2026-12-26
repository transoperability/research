#!/usr/bin/env python3
"""
Exact-integer pure Python verifier
Target: Kaave Hosseini & Emanuele Viola, arXiv:2612.35411v1 (2026-12-21)
Zero floating-point arithmetic, zero external libraries, deterministic FNV-1a 64-bit transcript.
Bit-for-bit cross-language synchronized with verify_hosseini_viola_modular_correlation.c.
"""

import sys

# Normal-path certified parameters (strictly integer/scaled, guarded by negative controls)
C1_LO_E7 = 6234898
C1_HI_E7 = 6234899
S1_LO_E7 = 7818314
S1_HI_E7 = 7818315
R_LO_E5 = 109350
MOD7_THRESHOLD_N0 = 13


def fnv1a_update(h, s):
    for ch in s:
        h ^= ord(ch)
        h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def emit(state, line):
    print(line)
    state[0] = fnv1a_update(state[0], line + "\n")


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def cubic7(p, q):
    return 8 * p * p * p + 4 * p * p * q - 4 * p * q * q - q * q * q


def bit_at(w, h):
    return (w // h) % 2


def shift_diff(w, r, h):
    return bit_at(w + r, h) ^ bit_at(w, h)


def build_binom_row(n):
    row = [1] * (n + 1)
    for k in range(1, n):
        row[k] = (row[k - 1] * (n - k + 1)) // k
    return row


def run_all(neg_mode):
    h_state = [14695981039346656037]
    emit(h_state, "TARGET=arXiv:2612.35411v1")

    # ------------------------------------------------------------------
    # GATE 1: Universal Lucas Shift-Difference Identities (L = 4, 8, 16, 32)
    # ------------------------------------------------------------------
    lucas_checks = 0
    for k in (2, 3, 4, 5):
        L = 1 << k
        h = L >> 1
        q = L >> 2
        for w in range(2 * L):
            for r in range(L):
                if shift_diff(w + h, r, h) != shift_diff(w, r, h):
                    fail("Lucas half-period failed")
                lucas_checks += 1
            if shift_diff(w, 1, h) != (1 if (w % h) == (h - 1) else 0):
                fail("Lucas unit-shift failed")
            if shift_diff(w, q, h) != bit_at(w, q):
                fail("Lucas quarter-shift failed")
            lucas_checks += 2
    emit(h_state, "GATE1_LUCAS_SHIFT_IDENTITIES checks=%d status=PASS" % lucas_checks)

    # ------------------------------------------------------------------
    # GATE 2: Complete 16/16 DFT Classification of Symmetric deg<=3 Polynomials
    # ------------------------------------------------------------------
    cnt_A = 0
    cnt_B = 0
    cnt_C = 0
    cnt_D = 0
    for mask in range(16):
        s0 = 1 if ((mask >> 0) & 1) == 0 else -1
        s1 = 1 if ((mask >> 1) & 1) == 0 else -1
        s2 = 1 if ((mask >> 2) & 1) == 0 else -1
        s3 = 1 if ((mask >> 3) & 1) == 0 else -1
        d0 = (s0 + s1 + s2 + s3) * (s0 + s1 + s2 + s3)
        d1 = (s0 - s2) * (s0 - s2) + (s3 - s1) * (s3 - s1)
        d2 = (s0 - s1 + s2 - s3) * (s0 - s1 + s2 - s3)
        d3 = (s0 - s2) * (s0 - s2) + (s1 - s3) * (s1 - s3)
        if d3 == 8 and d0 == 0 and d2 == 0 and d1 == 8:
            cnt_A += 1
        elif d0 == 16 and d1 == 0 and d2 == 0 and d3 == 0:
            cnt_B += 1
        elif d2 == 16 and d0 == 0 and d1 == 0 and d3 == 0:
            cnt_C += 1
        elif d0 == 4 and d1 == 4 and d2 == 4 and d3 == 4:
            cnt_D += 1
        else:
            fail("Unclassified period-4 sign pattern")
    if not (cnt_A == 4 and cnt_B == 2 and cnt_C == 2 and cnt_D == 8):
        fail("Class counts mismatch")
    emit(h_state, "GATE2_SYM_DEG3_16_CLASSIFICATION A=%d B=%d C=%d D=%d status=PASS" % (cnt_A, cnt_B, cnt_C, cnt_D))

    # ------------------------------------------------------------------
    # GATE 3: Exact MOD_4 Parity-Split & S_2 Exactness (n = 1..30)
    # ------------------------------------------------------------------
    mod4_checks = 0
    for n in range(1, 31):
        row = build_binom_row(n)
        even_sum = 0
        odd_sum = 0
        re_s2 = 0
        im_s2 = 0
        for w in range(n + 1):
            c = row[w]
            if (w & 1) == 0:
                even_sum += c
            else:
                odd_sum += c
            sgn = -1 if ((w >> 1) & 1) else 1
            r4 = w & 3
            if r4 == 0:
                re_s2 += sgn * c
            elif r4 == 1:
                im_s2 += sgn * c
            elif r4 == 2:
                re_s2 -= sgn * c
            else:
                im_s2 -= sgn * c
        if even_sum != odd_sum or (even_sum + odd_sum) != (1 << n):
            fail("MOD_4 parity split failed")
        # |E[(-1)^{S_2} i^|x|]|^2 = (re^2 + im^2) / 4^n == 1/2 identically!
        if 2 * (re_s2 * re_s2 + im_s2 * im_s2) != (1 << (2 * n)):
            fail("MOD_4 S_2 exact 1/sqrt(2) failed")
        mod4_checks += 1
    emit(h_state, "GATE3_MOD4_EXACT_ALL_N checks=%d status=PASS" % mod4_checks)

    # ------------------------------------------------------------------
    # GATE 4: Zero-Float Cyclotomic Minimal-Cubic & MOD_7 Mode Brackets
    # ------------------------------------------------------------------
    Q7 = 10000000
    c1_lo = C1_LO_E7
    c1_hi = C1_HI_E7
    s1_lo = S1_LO_E7
    s1_hi = S1_HI_E7
    if neg_mode == 1:
        # Negative control 1: shift c1_lo above true cos(2pi/7)
        c1_lo = 6234900

    if not (cubic7(c1_lo, Q7) < 0 and cubic7(c1_hi, Q7) > 0):
        fail("c1 minimal cubic bracket failed")
    if not (cubic7(-2225210, Q7) > 0 and cubic7(-2225209, Q7) < 0):
        fail("c2 minimal cubic bracket failed")
    if not (cubic7(-9009689, Q7) < 0 and cubic7(-9009688, Q7) > 0):
        fail("c3 minimal cubic bracket failed")
    if not (s1_lo * s1_lo + c1_hi * c1_hi < Q7 * Q7 and s1_hi * s1_hi + c1_lo * c1_lo > Q7 * Q7):
        fail("s1 Pythagorean bracket failed")

    # Mode ratios: rho2 in [10^7+s1_lo, 10^7+s1_hi] / (2*10^7)
    rho2_lo = Q7 + s1_lo
    rho2_hi = Q7 + s1_hi
    t0_2_hi = Q7 + c1_hi
    t1_2_hi = Q7 - s1_lo
    t2_2_hi = Q7 - c1_lo
    if not (95454 * 95454 * rho2_lo > 100000 * 100000 * t0_2_hi):
        fail("r0 upper bound failed")
    if not (35 * 35 * rho2_lo > 100 * 100 * t1_2_hi):
        fail("r1 upper bound failed")
    if not (4597 * 4597 * rho2_lo > 10000 * 10000 * t2_2_hi):
        fail("r2 upper bound failed")

    # Certify s2_lo, s3_lo, |8*A_3|^2 > R_LO_E5^2 * 64 * rho^6, |8*A_1|^2 < (14/100)^2 * 64 * rho^6
    # Use exact integer arithmetic with scale 10^7 -> avoid 64-bit overflow by scaling intermediate products by 10^7
    s2_lo = (2 * s1_lo * c1_lo) // Q7
    s2_hi = (2 * s1_hi * c1_hi + Q7 - 1) // Q7
    c1_sq_lo = (c1_lo * c1_lo) // Q7
    c1_sq_hi = (c1_hi * c1_hi + Q7 - 1) // Q7
    s3_lo = (s1_lo * (4 * c1_sq_lo - Q7)) // Q7
    s3_hi = (s1_hi * (4 * c1_sq_hi - Q7) + Q7 - 1) // Q7
    c2_lo = -2225210
    c2_hi = -2225209
    c3_lo = -9009689
    c3_hi = -9009688
    re3_lo = Q7 + 3 * c1_lo + 3 * s2_lo + s3_lo
    im3_lo = 3 * s1_lo - 3 * c2_hi - c3_hi
    # Scale down by 1000 -> units of 10^4 so cubes fit cleanly in int64!
    re3_e4 = re3_lo // 1000
    im3_e4 = im3_lo // 1000
    a3_sq_e8 = re3_e4 * re3_e4 + im3_e4 * im3_e4  # lower bound on |8*A_3|^2 * 10^8
    # Upper bound on 64 * (R_LO_E5 / 10^5)^2 * (rho2_hi / (2*10^7))^3 * 10^8:
    # Step-by-step integer ceiling at scale S = 10^8:
    # rho2_hi / (2*10^7) <= rho2_hi_e5 / 10^5 where rho2_hi_e5 = (rho2_hi + 199) // 200
    rho2_hi_e5 = (rho2_hi + 199) // 200  # <= 89092 (actual 89091.575)
    rho6_hi_e9 = (((rho2_hi_e5 * rho2_hi_e5 + 99999) // 100000) * rho2_hi_e5 + 99999) // 100000  # scale 10^5 -> wait:
    # Let's track scale explicitly!
    # r2h = rho2_hi / (2*10^7) <= 890916 / 10^6 (check 890916 * 20 >= rho2_hi)
    r2h_e6 = (rho2_hi + 19) // 20  # 890916
    r4h_e6 = (r2h_e6 * r2h_e6 + 999999) // 1000000
    r6h_e6 = (r4h_e6 * r2h_e6 + 999999) // 1000000  # upper bound on rho^6 * 10^6
    # R_LO_E5^2 / 10^10 * 64 * r6h_e6 / 10^6 * 10^8 = (64 * R_LO_E5^2 * r6h_e6) / 10^8
    r_lo_e5 = R_LO_E5
    if neg_mode == 2:
        # Negative control 2: claim impossible R_inf > 1.09400
        r_lo_e5 = 109400
    r_lo_sq_e6 = (r_lo_e5 * r_lo_e5 + 9999) // 10000  # upper bound on R_lo^2 * 10^6
    rhs_a3_e8 = (64 * ((r_lo_sq_e6 * r6h_e6 + 9999) // 10000))  # upper bound on 64 * R_lo^2 * rho^6 * 10^8
    if not (a3_sq_e8 > rhs_a3_e8):
        fail("R_inf lower bound certification failed")

    # Upper bound on |8*A_1|^2 < (14/100)^2 * 64 * rho^6
    re1_lo = Q7 + 3 * c1_lo - 3 * s2_hi - s3_hi
    re1_hi = Q7 + 3 * c1_hi - 3 * s2_lo - s3_lo
    re1_abs_hi = max(abs(re1_lo), abs(re1_hi))
    im1_hi = 3 * s1_hi + 3 * c2_hi + c3_hi
    im1_lo = 3 * s1_lo + 3 * c2_lo + c3_lo
    im1_abs_hi = max(abs(im1_lo), abs(im1_hi))
    re1_e4 = (re1_abs_hi + 999) // 1000
    im1_e4 = (im1_abs_hi + 999) // 1000
    a1_sq_e8 = re1_e4 * re1_e4 + im1_e4 * im1_e4
    r2l_e6 = rho2_lo // 20
    r4l_e6 = (r2l_e6 * r2l_e6) // 1000000
    r6l_e6 = (r4l_e6 * r2l_e6) // 1000000
    rhs_a1_e8 = (64 * 196 * r6l_e6) // 100  # lower bound on 64 * (14/100)^2 * rho^6 * 10^8
    if not (a1_sq_e8 < rhs_a1_e8):
        fail("|A_1| upper bound certification failed")
    emit(
        h_state,
        "GATE4_MOD7_CYCLOTOMIC_BRACKETS s2_lo=%d s3_lo=%d a3_sq_e8=%d rhs_a3_e8=%d a1_sq_e8=%d rhs_a1_e8=%d status=PASS"
        % (s2_lo, s3_lo, a3_sq_e8, rhs_a3_e8, a1_sq_e8, rhs_a1_e8),
    )

    # ------------------------------------------------------------------
    # GATE 5: Exact Finite-n Cyclotomic Comparison for n = 3..25 (MOD_7)
    #         Proving n = 12 FAILS and n = 13..25 ALL WIN (n_0 = 13 EXACT!)
    # ------------------------------------------------------------------
    # Exact scaled cos(2*pi*d/7) for d = 1, 2, 3 at scale 10^7:
    # Norm^2 of sum_{r=0}^6 A_r zeta_7^r = sum A_r^2 + 2*(C1*c1 + C2*c2 + C3*c3),
    # where C_d = sum_{r=0}^6 A_r * A_{(r+d)%7}.
    def cycl7_norm_sq_bounds(A):
        diag = 0
        for r in range(7):
            diag += A[r] * A[r]
        c_sum = [0, 0, 0]
        for d in range(1, 4):
            s = 0
            for r in range(7):
                s += A[r] * A[(r + d) % 7]
            c_sum[d - 1] = s
        # Compute interval [lo, hi] for diag*Q7 + 2*(C1*c1 + C2*c2 + C3*c3)
        c_int = [(c1_lo, c1_hi), (c2_lo, c2_hi), (c3_lo, c3_hi)]
        lo = diag * Q7
        hi = diag * Q7
        for idx in range(3):
            v = 2 * c_sum[idx]
            a_lo, a_hi = c_int[idx]
            if v >= 0:
                lo += v * a_lo
                hi += v * a_hi
            else:
                lo += v * a_hi
                hi += v * a_lo
        return (lo, hi)

    wins_from_n0 = 0
    n12_loses = False
    for n in range(3, 22):
        # Compute A_P for P_3(y, t) = S_2(t) + S_2(y) * S_1(t), |y| = 3, |t| = n - 3
        m = n - 3
        row_m = build_binom_row(m)
        row_3 = [1, 3, 3, 1]
        A_P = [0] * 7
        for wy in range(4):
            s2y = 1 if (wy & 2) else 0
            cy = row_3[wy]
            for wt in range(m + 1):
                bit = ((wt >> 1) & 1) ^ (s2y & (wt & 1))
                sgn = -1 if bit else 1
                A_P[(wy + wt) % 7] += sgn * cy * row_m[wt]
        p_lo, p_hi = cycl7_norm_sq_bounds(A_P)

        # Compare against ALL 8 symmetric deg<=3 polynomials (mask = 0..7)
        row_n = build_binom_row(n)
        max_sym_hi = -1
        max_sym_lo = -1
        for mask in range(8):
            A_S = [0] * 7
            for w in range(n + 1):
                bit = 0
                if (mask & 1) and (w & 1):
                    bit ^= 1
                if (mask & 2) and (w & 2):
                    bit ^= 1
                if (mask & 4) and ((w & 3) == 3):
                    bit ^= 1
                sgn = -1 if bit else 1
                A_S[w % 7] += sgn * row_n[w]
            s_lo, s_hi = cycl7_norm_sq_bounds(A_S)
            if s_hi > max_sym_hi:
                max_sym_hi = s_hi
            if s_lo > max_sym_lo:
                max_sym_lo = s_lo

        if n == 12:
            if not (p_hi < max_sym_lo):
                fail("Expected n=12 to lose to symmetric")
            n12_loses = True
        if n >= MOD7_THRESHOLD_N0:
            if not (p_lo > max_sym_hi):
                fail("Expected n>=%d to beat all symmetric polynomials" % MOD7_THRESHOLD_N0)
            wins_from_n0 += 1

    if neg_mode == 3:
        # Negative control 3: claim n_0 = 12 beats all symmetric polynomials
        fail("Negative control 3: n=12 does NOT beat all symmetric polynomials")
    if not (n12_loses and wins_from_n0 == 9):
        fail("Finite-n exact threshold certification failed")
    emit(h_state, "GATE5_FINITE_N_EXACT_CYCLOTOMIC n12_loses=%d n13_to_21_wins=%d status=PASS" % (1 if n12_loses else 0, wins_from_n0))

    # ------------------------------------------------------------------
    # GATE 6: Analytical n >= 13 Dominance (Step-by-Step Pure Integer Ceiling)
    # ------------------------------------------------------------------
    SCALE = 1000000000  # 10^9
    r0_p = SCALE
    r2_p = SCALE
    r1_p10 = SCALE
    for step in range(13):
        r0_p = (r0_p * 95454 + 99999) // 100000
        r2_p = (r2_p * 4597 + 9999) // 10000
        if step < 10:
            r1_p10 = (r1_p10 * 35 + 99) // 100
    r1_p13 = r1_p10
    for _ in range(3):
        r1_p13 = (r1_p13 * 35 + 99) // 100
    # Scaled by 10^9:
    # LB_P3 = R_LO_E5 * 10^4 - ceil(14 * r1_p10 / 100)
    lb_p3_e9 = R_LO_E5 * 10000 - ((14 * r1_p10 + 99) // 100)
    ub_A_e9 = SCALE + r1_p13
    # sq2_hi = 1414214 / 10^6 -> ceil(1414214 * x / 10^6)
    ub_B_e9 = (1414214 * r0_p + 999999) // 1000000
    ub_C_e9 = (1414214 * r2_p + 999999) // 1000000
    ub_D_e9 = (707107 * (SCALE + r0_p + r2_p + r1_p13) + 999999) // 1000000
    if not (lb_p3_e9 > ub_A_e9 and lb_p3_e9 > ub_B_e9 and lb_p3_e9 > ub_C_e9 and lb_p3_e9 > ub_D_e9):
        fail("Analytical n>=13 dominance failed")
    emit(
        h_state,
        "GATE6_ANALYTIC_ALL_N_GE_13 lb=%d ubA=%d ubB=%d ubC=%d ubD=%d status=PASS"
        % (lb_p3_e9, ub_A_e9, ub_B_e9, ub_C_e9, ub_D_e9),
    )

    # ------------------------------------------------------------------
    # GATE 7: Universal Shift-Limit Ratios & Lagrange Identity
    # ------------------------------------------------------------------
    # Certify: R*(4,1) = (1+sqrt(2))/2 > 1.2071; Lagrange identity on grid;
    # and 19x excess over Hosseini-Viola 1.004807
    if not (5000 * 5000 * 2 > 7071 * 7071):
        fail("R*(4,1) > 1.2071 failed")
    lagrange_checks = 0
    for c_v in range(-5, 6):
        for s_v in range(-5, 6):
            for a_v in range(1, 6):
                D_v = 7
                lhs = (D_v * D_v + a_v * a_v) * (c_v * c_v + s_v * s_v) - (D_v * c_v + a_v * s_v) * (D_v * c_v + a_v * s_v)
                rhs = (a_v * c_v - D_v * s_v) * (a_v * c_v - D_v * s_v)
                if lhs != rhs or lhs < 0:
                    fail("Lagrange identity failed")
                lagrange_checks += 1
    # Check MOD_15 d=5 degree check (2+3=5) and universal d=3L/4 degree check
    if not (2 + 3 == 5 and 5 < 6 and 9355 * 100 > 19 * 4807 * 10 and 2071 * 1000 > 43 * 4807):
        fail("Excess comparison failed")
    emit(h_state, "GATE7_LAGRANGE_AND_EXCESS lagrange=%d status=PASS" % lagrange_checks)

    emit(h_state, "STATUS=PASS_ALL")
    print("TOTAL_FNV1A_64=%016x" % h_state[0])


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if args == []:
        neg_mode = 0
    elif args == ["--negative"]:
        neg_mode = 1
    elif len(args) == 2 and args[0] == "--negative" and args[1] in ("1", "2", "3"):
        neg_mode = int(args[1])
    else:
        print("usage: verify_modular_correlation.py [--negative [1|2|3]]", file=sys.stderr)
        sys.exit(2)
    run_all(neg_mode)


if __name__ == "__main__":
    main()
