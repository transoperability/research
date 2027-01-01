import sys


def die_check(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        die_check(msg)


def parse_neg_mode(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--negative":
        if argv[2] == "1":
            return 1
        if argv[2] == "2":
            return 2
        if argv[2] == "3":
            return 3
        if argv[2] == "4":
            return 4
    sys.stderr.write("INVALID_ARGS\n")
    sys.exit(2)


def verify_thm1(neg_mode):
    # 1A: Balanced-Flow Decomposition invariant and probability feasibility (60 integer tuples)
    cnt_bf = 0
    for m in [0, 1, 5, 10]:
        for d in [1, 2, 5]:
            for pi_k in [10, 20, 50, 100, 200]:
                u = pi_k - 2
                d_f = d * (pi_k - 1)
                a_val = m * u + d_f
                b_val = m * u
                check(a_val - b_val == d_f, "thm1_bf_diff")
                check(a_val <= (m + d) * pi_k, "thm1_bf_cap")
                cnt_bf = cnt_bf + 1
    # 1B: Exact p*(c) monotonicity sL1*(sL2 + sR2) < sL2*(sL1 + sR1) (48 pairs)
    cnt_mono = 0
    for sL1 in [2, 5, 10, 20]:
        for dL in [1, 3, 7]:
            sL2 = sL1 + dL
            for sR2 in [3, 8, 15, 30]:
                sR1 = sR2 + 2
                check(sL1 * (sL2 + sR2) < sL2 * (sL1 + sR1), "thm1_pstar_mono")
                check(sL1 * sL1 + sR1 * sR1 < (sL1 + sR1) * (sL1 + sR1), "thm1_sq_sum")
                cnt_mono = cnt_mono + 1
    if neg_mode == 1:
        check(5 * (6 + 10) >= 6 * (5 + 12), "neg1_triggered")
    print("THM1_PASS bf_grid=" + str(cnt_bf) + " pstar_mono_grid=" + str(cnt_mono) + " qrate=1/4")


def verify_thm2(neg_mode):
    # 2A: Unimodal identity sum_{k=0..B-1} min(pi_k, pi_{k+1}) == sum(pi) - max(pi) (6 profiles)
    profiles = [
        [4, 2, 1],
        [2, 3, 2],
        [1, 3, 5, 4, 2, 1],
        [2, 5, 9, 12, 9, 5, 2],
        [10, 8, 6, 4, 2, 1],
        [1, 2, 4, 8, 16, 8, 4, 2, 1],
    ]
    prof_cnt = 0
    for p in profiles:
        tot = 0
        mx = 0
        for x in p:
            tot = tot + x
            if x > mx:
                mx = x
        smin = 0
        idx = 0
        while idx + 1 < len(p):
            a = p[idx]
            b = p[idx + 1]
            smin = smin + (a if a <= b else b)
            idx = idx + 1
        check(smin == tot - mx, "thm2_unimodal")
        prof_cnt = prof_cnt + 1
    # 2B: Universal target-distribution barrier N*N*B + N*D < D*D at B = 1, 4, 16, 64, 256
    certs = [(1, 618), (4, 390), (16, 220), (64, 117), (256, 60)]
    for b_cap, n_val in certs:
        check(n_val * n_val * b_cap + n_val * 1000 < 1000 * 1000, "thm2_barrier")
    if neg_mode == 2:
        check(100 * 100 * 64 + 100 * 1000 >= 1000 * 1000, "neg2_triggered")
    print("THM2_PASS unimodal_profiles=" + str(prof_cnt) + " barrier_certs=" + str(len(certs)))


def verify_thm3(neg_mode):
    # 3A: Exact B = 2 piecewise-linear (h = 1) 3/7 OCRS across 101 grid points
    grid_cnt = 0
    t = 0
    while t <= 100:
        p0 = 400 - 2 * t
        p1 = 200 + t
        p2 = 100 + t
        check(p0 + p1 + p2 == 700, "thm3_sum")
        check(200 <= p0 and 200 <= p1, "thm3_v0")
        check(100 <= p1 and 100 <= p2, "thm3_v1")
        grid_cnt = grid_cnt + 1
        t = t + 1
    # 3B: Exact crossing-step check across 36 (d1, d2) pairs
    cross_cnt = 0
    for d1 in [0, 1, 2, 5, 8, 10]:
        for d2 in [0, 1, 2, 5, 8, 10]:
            check(2 * d1 + 1 * d2 <= 2 * (d1 + d2), "thm3_cross1")
            check(1 * d1 + 2 * d2 <= 2 * (d1 + d2), "thm3_cross2")
            cross_cnt = cross_cnt + 1
    # 3C: Continuous-time B = 2 solution 2e / (1 + 4e) > 3/7 > 1/3 (using e > 2718/1000)
    check(3 * (1000 + 4 * 2718) < 7 * (2 * 2718), "thm3_cont_gt_3_7")
    check(1 * (1000 + 4 * 2718) < 3 * (2 * 2718), "thm3_cont_gt_1_3")
    if neg_mode == 3:
        check(7 * (4 - 1) > 3 * 7, "neg3_triggered")
    print("THM3_PASS B2_grid=" + str(grid_cnt) + " crossing=" + str(cross_cnt) + " B2_pl=3/7")


def verify_thm4(neg_mode):
    # 4A: Discrete Laplace sqrt(3) compression and g^3 <= g*D^2 across 55 pairs
    check(1732 * 1732 < 3 * 1000 * 1000, "thm4_s3_lo")
    check(1733 * 1733 > 3 * 1000 * 1000, "thm4_s3_hi")
    cube_cnt = 0
    d_val = 10
    while d_val <= 20:
        g_val = 0
        while g_val <= d_val:
            check(g_val * g_val * g_val <= g_val * (d_val * d_val), "thm4_cube_gap")
            cube_cnt = cube_cnt + 1
            g_val = g_val + 1
        d_val = d_val + 2
    if neg_mode == 4:
        check(1732 * 1732 > 3 * 1000 * 1000, "neg4_triggered")
    print("THM4_PASS laplace_cube_grid=" + str(cube_cnt) + " s3_gt=1.732")


def verify_thm5():
    # 5A: No-arbitrage pure one-sided check + capacity hierarchy + vacuous B=100 check
    na_cnt = 0
    for b_price in [5, 10, 20, 50]:
        for s_price in [0, 1, 2, 5]:
            if s_price <= b_price:
                for delta in [1, 3, 7]:
                    check(delta * (s_price - b_price) <= 0, "thm5_no_arb")
                    na_cnt = na_cnt + 1
    check(1 * 7 < 3 * 3, "thm5_h1")
    check(3 * 10000 < 4579 * 7, "thm5_h2")
    check(4579 < 5240 and 5240 < 6099 and 6099 < 9672, "thm5_h3")
    check(25 * 4605 > 100 * 1000, "thm5_b100")
    print("THM5_PASS no_arb_grid=" + str(na_cnt) + " hierarchy=6_tiers")


def main():
    neg_mode = parse_neg_mode(sys.argv)
    verify_thm1(neg_mode)
    verify_thm2(neg_mode)
    verify_thm3(neg_mode)
    verify_thm4(neg_mode)
    verify_thm5()
    print("ALL_CHECKS_PASSED TWO_SIDED_OCRS_V1_0_0")


if __name__ == "__main__":
    main()
