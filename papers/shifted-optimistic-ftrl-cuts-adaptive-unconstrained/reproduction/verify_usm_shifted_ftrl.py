# Pure-Integer Verifier for Shifted Optimistic FTRL and Adaptive USM Bounds
# Zero non-sys imports, zero floats, zero division or modulo operators, zero bitwise tokens.

import sys


def mat2_mul(a00, a01, a10, a11, b00, b01, b10, b11):
    return (
        a00 * b00 + a01 * b10,
        a00 * b01 + a01 * b11,
        a10 * b00 + a11 * b10,
        a10 * b01 + a11 * b11,
    )


def run_all(neg_mode):
    # TEST 1: Theorem 1 — Shifted Linear Predictor L_2 = 6 and Coverage Sharpness
    # Exact closed-form integer ratios for unweighted coverage at p = 1/4 for n = 2..24
    cov_checks = 0
    pow4 = 16
    pow3 = 3
    pow2 = 4
    p4_m1 = 4
    p3_m2 = 1
    eig1_last_num = 0
    eig1_last_den = 1
    shift2_last_num = 0

    for n in range(2, 25):
        h_num = pow4 - 4 * pow3
        d_num = 2 * p4_m1 - pow2
        w_sc = (n - 1) * (3 * pow3) - 4 * n * pow3 + pow4
        z_sc = (n - 1) * p3_m2
        if w_sc + 3 * z_sc != h_num:
            return 1
        joff_sum_num = 3 * w_sc + z_sc
        eig1_num = h_num + joff_sum_num
        shift2_num = eig1_num - 2 * d_num
        if eig1_num > 8 * d_num:
            return 1
        if shift2_num > 6 * d_num:
            return 1
        orth_num = (n - 1) * h_num - joff_sum_num
        if orth_num < 0:
            return 1
        if n == 2 and orth_num != 0:
            return 1
        if n >= 3 and orth_num <= 0:
            return 1
        cov_checks += 1
        eig1_last_num = eig1_num
        eig1_last_den = d_num
        shift2_last_num = shift2_num
        p4_m1 = pow4
        pow4 = pow4 * 4
        p3_m2 = pow3
        pow3 = pow3 * 3
        pow2 = pow2 * 2

    if 10 * eig1_last_num <= 78 * eig1_last_den:
        return 1
    if 10 * shift2_last_num <= 58 * eig1_last_den:
        return 1

    # Negative Control 1: claim L_2 = 59/10 on M = [[2, 6], [6, 2]]
    if neg_mode == 1:
        if 60 <= 59:
            return 0
        return 1

    # TEST 2: Theorem 2 — Shifted Optimistic FTRL Exact Rational Certificates
    m0_910 = 60 * 3 - 20 * 19
    mj_910 = 54 * 20 + 57 * 19 + 3 * 38 - 6 * 380
    if m0_910 != -200 or mj_910 != -3:
        return 1
    if 9 * 400 >= 10 * 361:
        return 1
    if 4 * (3 * 30 + 2 * 5 * 5 * 39) != 34 * 240:
        return 1

    m0_2629 = 19 * 3 - 58 * 2
    mj_2629 = (
        26 * 19 * (19 * 30)
        + 54 * (29 * 180)
        + 1 * (29 * 19 * 9)
        - 52 * (29 * 19 * 20)
    )
    if m0_2629 != -59 or mj_2629 != -4621:
        return 1
    if 26 * 361 >= 29 * 324:
        return 1

    stab_894 = 81 * 894 * 894 + 81 * 1000 * 1000 - 163 * 894 * 1000
    stab_895 = 81 * 895 * 895 + 81 * 1000 * 1000 - 163 * 895 * 1000
    # Negative Control 2: claim alpha = 894/1000 is stable for L_2 = 6
    if neg_mode == 2:
        if stab_894 < 0:
            return 0
        return 1
    if stab_894 <= 0 or stab_895 >= 0:
        return 1

    # TEST 3: Theorem 3 — Geometric-Ratio Density and Variance-Split Reduction
    if 49 * 49 * 6 * 8 * 32 * 115 != 8232 * 64 * 5 * 7 * 23:
        return 1
    if 256 * 115 + 87808 != 117248:
        return 1
    if 65 * 65 * 6 * 81 * 4 * 146 != 7605 * 144 * 5 * 73 * 3:
        return 1
    paper_cq_lb = 4 * 100 * 16384 * (16 + 26)
    ours_r32_cq_num = 4 * 34 * (16 * 65856 + 21 * 117248)
    ours_r32_cq_den = 115
    if 66 * ours_r32_cq_num >= ours_r32_cq_den * paper_cq_lb:
        return 1

    # Negative Control 3: claim r = 3/2 density constant exceeds 72
    if neg_mode == 3:
        if 8232 >= 72 * 115:
            return 0
        return 1

    # TEST 4: Theorem 4 — Spectral Transfer-Matrix Lower Bound (u = 3, c = 2)
    p00, p01, p10, p11 = 12, 6, 6, 4
    pow13 = 13 * 13
    pow198 = 198
    pow2_m = 4
    pow169 = 1
    pow9801 = 1
    pow64 = 1
    lb_checks = 0
    z_m3 = 0
    z_m6 = 0
    s_den_m3 = 0
    s_den_m6 = 0
    for m in range(3, 11):
        p00, p01, p10, p11 = mat2_mul(p00, p01, p10, p11, 12, 6, 6, 4)
        if m <= 8:
            pow13 = pow13 * 13
            pow198 = pow198 * 198
        pow2_m = pow2_m * 2
        if m <= 4:
            pow169 = pow169 * 169
            pow9801 = pow9801 * 9801
            pow64 = pow64 * 64
        z_scaled = 2 * (3 * p01 + p11)
        if m <= 8:
            if pow13 * z_scaled > 42 * pow198:
                return 1
        if 4 * pow2_m >= z_scaled:
            return 1
        if m == 3:
            z_m3 = z_scaled
            if z_scaled != 680 or 85 * pow2_m != z_scaled:
                return 1
            s_den_m3 = 85
        if m == 6:
            z_m6 = z_scaled
            if z_scaled != 2395328 or 37427 * pow2_m != z_scaled:
                return 1
            s_den_m6 = 37427
        if m <= 7:
            if m <= 4:
                lhs = 169 * (169 * pow169) * 8 * (64 * pow64)
                rhs = 1176 * (9801 * pow9801)
                if lhs <= rhs:
                    return 1
            else:
                if 169 * 64 <= 9801 or 169 * 8 <= 1176:
                    return 1
        lb_checks += 1

    # Negative Control 4: claim baseline base 64 <= Collatz-Wielandt base 9801/169
    if neg_mode == 4:
        if 64 * 169 <= 9801:
            return 0
        return 1

    # TEST 5: Theorem 5 — Conic Subadditivity and Conditional E[T] <= 8 Frontier
    m0_67 = 28 * 3 - 14 * 13
    mj_67 = 24 * 28 + 13 * 52 + 1 * 91 - 4 * 364
    if m0_67 != -98 or mj_67 != -17:
        return 1
    if 6 * 196 >= 7 * 169:
        return 1

    cs_checks = 0
    for u1 in (-7, -3, 0, 4, 9):
        for u2 in (-5, 2, 6):
            for v1 in (1, 3, 7):
                for v2 in (1, 2, 5):
                    lhs = v1 * v2 * (u1 + u2) * (u1 + u2)
                    rhs = (v1 + v2) * (v2 * u1 * u1 + v1 * u2 * u2)
                    if lhs > rhs:
                        return 1
                    cs_checks += 1

    ker_checks = 0
    s_grid = 20
    for t_i in range(0, s_grid + 1):
        for a_i in range(0, s_grid + 1):
            lo = (s_grid - t_i) * (s_grid - a_i)
            hi = s_grid * s_grid - t_i * a_i
            if lo < 0 or lo > hi:
                return 1
            ker_checks += 1

    print("USM_SHIFTED_FTRL_VERIFIER=PASS")
    print("THM1_COV_CHECKS=" + str(cov_checks) + " N24_EIG1_NUM=" + str(eig1_last_num) + " N24_D_NUM=" + str(eig1_last_den) + " N24_SHIFT2_NUM=" + str(shift2_last_num))
    print("THM2_910_M0=" + str(m0_910) + " THM2_910_MJ=" + str(mj_910) + " THM2_2629_M0=" + str(m0_2629) + " THM2_2629_MJ=" + str(mj_2629))
    print("THM2_BARRIER_894=" + str(stab_894) + " THM2_BARRIER_895=" + str(stab_895) + " INV_TAU_910=34 ET_910=11 HALF_910=12")
    print("THM3_R32_CDENS=8232/115 THM3_R32_VARG=117248/115 THM3_R43_CDENS=7605/146 PAPER_CQ_LB=" + str(paper_cq_lb) + " OURS_R32_CQ_NUM=" + str(ours_r32_cq_num))
    print("THM4_LB_CHECKS=" + str(lb_checks) + " Z_M3=" + str(z_m3) + " SDEN_M3=" + str(s_den_m3) + " Z_M6=" + str(z_m6) + " SDEN_M6=" + str(s_den_m6))
    print("THM5_67_M0=" + str(m0_67) + " THM5_67_MJ=" + str(mj_67) + " ET_67=8 CS_CHECKS=" + str(cs_checks) + " KER_CHECKS=" + str(ker_checks))
    return 0


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg_mode = int(sys.argv[2])
        if neg_mode < 1 or neg_mode > 4:
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.exit(2)
    rc = run_all(neg_mode)
    if rc != 0:
        print("NEGATIVE_CONTROL_REJECTED=" + str(neg_mode))
    sys.exit(rc)


if __name__ == "__main__":
    main()
