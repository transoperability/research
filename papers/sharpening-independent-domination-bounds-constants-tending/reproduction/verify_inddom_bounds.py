#!/usr/bin/env python3
"""
Exact Pure-Integer Independent Verifier (v1.0.0)
Target: Qing Cui and Yiyang Lu, arXiv:2612.48567v1 (math.CO)
        "On independent domination of graphs with bounded maximum degree"
Rules: import sys ONLY, zero float literals/operations, zero true division,
       zero bitwise operators or banned tokens anywhere in source.
       Exact pure-integer arithmetic across all checks.
"""
import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        t = a % b
        a = b
        b = t
    return a


def ipow(base, n):
    res = 1
    i = 0
    while i < n:
        res = res * base
        i = i + 1
    return res


def r2_num(d):
    return 15 * d * d - 26 * d - 3


def r2_den(d):
    return 5 * (d - 1) * (d - 3)


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        neg = int(sys.argv[2])
        if neg < 1 or neg > 4:
            sys.stderr.write("ERR: usage [--negative 1..4]\n")
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.stderr.write("ERR: usage [--negative 1..4]\n")
        sys.exit(2)

    print("CUI-LU 2612.48567 INDDOM BOUNDS EXACT INTEGER VERIFIER")

    # 1. Universal decay 64*(D-1) <= 5*(2**D) for D = 6..50
    decay_min_margin = 1000000000000
    d = 6
    while d <= 50:
        lhs = 64 * (d - 1)
        rhs = 5 * ipow(2, d)
        if neg == 1 and d == 6:
            rhs = rhs - 1
        margin = rhs - lhs
        if margin < 0:
            print("FAIL_NEG1: decay bound violated at D=%d margin=%d" % (d, margin))
            sys.exit(1)
        if margin < decay_min_margin:
            decay_min_margin = margin
        d = d + 1
    print("CHECK_01 DECAY_BOUND D=6..50 PASS min_margin=%d" % decay_min_margin)

    # 2. Star bonus monotonicity and lower bound 3*(D-1)**(D-1) <= 10*(D-2)**(D-1) for D = 6..15
    star_pass = 0
    d = 6
    while d <= 15:
        lhs = 3 * ipow(d - 1, d - 1)
        rhs = 10 * ipow(d - 2, d - 1)
        if rhs < lhs:
            print("FAIL: star lb violated at D=%d" % d)
            sys.exit(1)
        star_pass = star_pass + 1
        d = d + 1
    print("CHECK_02 STAR_BONUS_LB D=6..15 PASS count=%d base_gap=%d" % (
        star_pass, 10 * ipow(4, 5) - 3 * ipow(5, 5)))

    # 3. All 7 discharging constraint families for D = 6..100 and all 2 <= r <= D - 2
    jmid_pairs = 0
    jmid_j1_pairs = 0
    min_k_gap = 1000000000000
    min_reg_gap = 1000000000000
    d = 6
    while d <= 100:
        rn = r2_num(d)
        rd = r2_den(d)
        need_n = 2 * (d - 2) * (10 * d - 3)
        w1_n = 5 * d * d - 8 * d - 4

        # R2 >= 3
        if rn < 3 * rd:
            print("FAIL: R2 < 3 at D=%d" % d)
            sys.exit(1)

        # D5: (D-3)*R2Num >= (D+1)*R2Den
        if (d - 3) * rn < (d + 1) * rd:
            print("FAIL: D5 at D=%d" % d)
            sys.exit(1)

        # Exact 2xJ1 identity: rn + rd == need_n and rn*(d-2) == w1_n*(d-3) + (10*d-3)*(d-1)*(d-2)
        if rn + rd != need_n:
            print("FAIL: need identity at D=%d" % d)
            sys.exit(1)
        if rn * (d - 2) != w1_n * (d - 3) + (10 * d - 3) * (d - 1) * (d - 2):
            print("FAIL: mu1 identity at D=%d" % d)
            sys.exit(1)

        # D3 alone: (d-1) >= 4
        if (d - 1) * (d - 2) * (10 * d - 3) < 4 * (d - 2) * (10 * d - 3):
            print("FAIL: D3 at D=%d" % d)
            sys.exit(1)

        # J2_smallT: 2*rn >= need_n + 10*((d-1)**2 - 4)
        if 2 * rn < need_n + 10 * ((d - 1) * (d - 1) - 4):
            print("FAIL: J2_smallT at D=%d" % d)
            sys.exit(1)

        # PoolJ2: (d-4)*rn + 20*(d-3) >= 10*(d-1)**2*(d-3)
        if (d - 4) * rn + 20 * (d - 3) < 10 * (d - 1) * (d - 1) * (d - 3):
            print("FAIL: PoolJ2 at D=%d" % d)
            sys.exit(1)

        # Jmid only (3 <= r <= d - 2) and Jmid+J1 (2 <= r <= d - 2)
        r = 2
        while r <= d - 2:
            wr_num = (d - r + 1) * (d - 1) - 2 * r
            if r >= 3:
                lhs_jm = r * rn * (d - r - 1)
                rhs_jm = need_n * (d - r) + 5 * r * (d - 3) * wr_num
                if lhs_jm < rhs_jm:
                    print("FAIL: Jmid at D=%d r=%d" % (d, r))
                    sys.exit(1)
                jmid_pairs = jmid_pairs + 1
            lhs_j1 = (10 * d - 3) * (d - 1) * (d - 2) + (r - 1) * rn * (d - r - 1)
            rhs_j1 = need_n * (d - r) + 5 * (r - 1) * (d - 3) * wr_num
            if lhs_j1 < rhs_j1:
                print("FAIL: Jmid+J1 at D=%d r=%d" % (d, r))
                sys.exit(1)
            jmid_j1_pairs = jmid_j1_pairs + 1
            r = r + 1

        # K_clean = (3*D+2)/(D-3) dominates K_ub
        k_lhs = (32 * d - 37) * rn + 160 * (d - 1) * (d - 3)
        k_rhs = 5 * (d - 1) * (3 * d + 2) * (32 * d - 69)
        if neg == 2 and d == 6:
            k_rhs = k_lhs - 1
        k_gap = k_rhs - k_lhs
        if k_gap < 0:
            print("FAIL_NEG2: K_clean dominated check failed at D=%d gap=%d" % (d, k_gap))
            sys.exit(1)
        if k_gap < min_k_gap:
            min_k_gap = k_gap

        # Regular-graph Corollary 4.4 3x strengthening:
        p_reg = 3 * d * d - 2 * d + 1
        q_reg = 6 * d * d + 1
        if (d - 1) * q_reg != (2 * d - 1) * p_reg + d * (d - 3):
            print("FAIL: regular margin identity at D=%d" % d)
            sys.exit(1)
        reg_gap = (9 * d - 10) * q_reg - p_reg * (18 * d - 10)
        if reg_gap != d * (6 * d - 29):
            print("FAIL: regular CL gap identity at D=%d" % d)
            sys.exit(1)
        if reg_gap < min_reg_gap:
            min_reg_gap = reg_gap

        # LP asymptotic barrier: 64*D < 8*(32*D - 37)
        if 64 * d >= 8 * (32 * d - 37):
            print("FAIL: LP barrier at D=%d" % d)
            sys.exit(1)

        d = d + 1

    print("CHECK_03 ALL_DISCHARGING D=6..100 PASS jmid=%d jmid_j1=%d min_k_gap=%d min_reg_gap=%d" % (
        jmid_pairs, jmid_j1_pairs, min_k_gap, min_reg_gap))

    # 4. Exact Delta = 5 verification (U_2, U_3, U_4 at q_2=5/8, q_3=7/10, q_4=3/4, R_5=309/50)
    g2_n = 5 * 25 * 512 - 8 * 3125
    g2_d = 32768
    g2_g = igcd(g2_n, g2_d)
    g2_n = g2_n // g2_g
    g2_d = g2_d // g2_g

    g3_n = 10 * 343 * 100 - 12 * 16807
    g3_d = 100000
    g3_g = igcd(g3_n, g3_d)
    g3_n = g3_n // g3_g
    g3_d = g3_d // g3_g

    g4_n = 15 * 81 * 4 - 16 * 243
    g4_d = 1024
    g4_g = igcd(g4_n, g4_d)
    g4_n = g4_n // g4_g
    g4_d = g4_d // g4_g

    k5_n = 15 * 309 + 4 * 50
    k5_d = 11 * 50
    k5_g = igcd(k5_n, k5_d)
    k5_n = k5_n // k5_g
    k5_d = k5_d // k5_g

    c5_n = k5_n + k5_d
    c5_d = 2 * k5_n
    c5_g = igcd(c5_n, c5_d)
    c5_n = c5_n // c5_g
    c5_d = c5_d // c5_g

    reg5_n = 2 * (5 * c5_d - c5_n) - 5 * c5_d
    reg5_d = 2 * (5 * c5_d - c5_n)
    reg5_g = igcd(reg5_n, reg5_d)
    reg5_n = reg5_n // reg5_g
    reg5_d = reg5_d // reg5_g

    # Check Delta=5 layer budgets R*c - w >= mu_r * c over all admissible (r, d_J, l)
    r5_n = 309
    r5_d = 50
    alpha5_n = 8
    alpha5_d = 15
    mu1_n = 34991
    mu1_d = 7200
    mu2_n = 79534
    mu2_d = 15625
    mu3_n = 259
    mu3_d = 50

    d5_budget_checks = 0
    r = 1
    while r <= 3:
        if r == 1:
            mn = mu1_n
            md = mu1_d
        elif r == 2:
            mn = mu2_n
            md = mu2_d
        else:
            mn = mu3_n
            md = mu3_d
        dj = 0
        while dj <= 5 - r:
            c_val = (5 - (r + dj)) + (4 - r)
            lv = 0
            while lv <= dj:
                # beta(x) = r + g_lv if lv in {2,3,4}; r if lv == 1; 0 if lv == 0
                if lv == 0:
                    bn = 0
                    bd = 1
                elif lv == 1:
                    bn = r
                    bd = 1
                elif lv == 2:
                    bn = r * g2_d + g2_n
                    bd = g2_d
                elif lv == 3:
                    bn = r * g3_d + g3_n
                    bd = g3_d
                else:
                    bn = r * g4_d + g4_n
                    bd = g4_d
                # w = 1 + lv - alpha5 * beta
                wn = (1 + lv) * alpha5_d * bd - alpha5_n * bn
                wd = alpha5_d * bd
                # Check (R - mu_r) * c >= w <=> (r5_n*md - mn*r5_d)*c*wd >= wn*r5_d*md
                lhs_b = (r5_n * md - mn * r5_d) * c_val * wd
                rhs_b = wn * r5_d * md
                if lhs_b < rhs_b:
                    print("FAIL: Delta=5 budget r=%d dj=%d l=%d" % (r, dj, lv))
                    sys.exit(1)
                d5_budget_checks = d5_budget_checks + 1
                lv = lv + 1
            dj = dj + 1
        r = r + 1

    # Delta=5 J_4 in J+ has w=1 <= R*c for c >= 1
    if r5_n < r5_d:
        print("FAIL: Delta=5 J4 budget")
        sys.exit(1)

    # Delta=5 transfer inequalities:
    # (a) 2*mu1*(3/4) >= R+1
    if 2 * mu1_n * 3 * r5_d < 4 * mu1_d * (r5_n + r5_d):
        print("FAIL: Delta=5 2xJ1")
        sys.exit(1)
    # (b) mu1*(3/2) >= R+1
    if mu1_n * 3 * r5_d < 2 * mu1_d * (r5_n + r5_d):
        print("FAIL: Delta=5 D3")
        sys.exit(1)
    # (c) D5: R*c - (c+2) >= R+1 for c >= 3 (check c = 3..7)
    cv = 3
    while cv <= 7:
        if r5_n * cv - (cv + 2) * r5_d < r5_n + r5_d:
            print("FAIL: Delta=5 D5 c=%d" % cv)
            sys.exit(1)
        cv = cv + 1
    # (d) 3*mu2*(2/3) >= R+1
    if 2 * mu2_n * r5_d < mu2_d * (r5_n + r5_d):
        print("FAIL: Delta=5 3xJ2")
        sys.exit(1)
    # (e) 3*mu3*(1/2) >= R+1
    if 3 * mu3_n * r5_d < 2 * mu3_d * (r5_n + r5_d):
        print("FAIL: Delta=5 3xJ3")
        sys.exit(1)
    # (f) Jmid+J1 for r = 2, 3: mu1*(3/(5-r)) + (r-1)*mu_r*(4-r)/(5-r) >= R+1
    r = 2
    while r <= 3:
        if r == 2:
            mn = mu2_n
            md = mu2_d
        else:
            mn = mu3_n
            md = mu3_d
        lhs_m = 3 * mu1_n * md + (r - 1) * (4 - r) * mn * mu1_d
        rhs_m = (5 - r) * mu1_d * md * (r5_n + r5_d)
        if lhs_m * r5_d < rhs_m:
            print("FAIL: Delta=5 Jmid+J1 r=%d" % r)
            sys.exit(1)
        r = r + 1
    # (g) 2*mu2 >= R+1
    if 2 * mu2_n * r5_d < mu2_d * (r5_n + r5_d):
        print("FAIL: Delta=5 2xJ2")
        sys.exit(1)

    # (h) Delta=5 PoolJ2: R_5 = 309/50 >= 8 - (8/15)*(2 + g3_n/g3_d) and all (l1, l2) with l1+l2 <= 3
    pool5_rhs_n = 8 * 15 * g3_d - 8 * (2 * g3_d + g3_n)
    pool5_rhs_d = 15 * g3_d
    if neg == 3:
        # Negative test 3: test false R_5 = 617/100 < 96557/15625
        if 617 * pool5_rhs_d < 100 * pool5_rhs_n:
            print("FAIL_NEG3: false R_5=617/100 rejected by PoolJ2")
            sys.exit(1)
    if 309 * pool5_rhs_d < 50 * pool5_rhs_n:
        print("FAIL: Delta=5 PoolJ2")
        sys.exit(1)
    # Also verify every I-twin pair (l1, l2) with l1+l2 <= 3 exceeds 3*(R+1)
    l1 = 0
    while l1 <= 3:
        l2 = l1
        while l1 + l2 <= 3:
            if l1 == 0:
                b1n = 0
                b1d = 1
            elif l1 == 1:
                b1n = 2
                b1d = 1
            elif l1 == 2:
                b1n = 2 * g2_d + g2_n
                b1d = g2_d
            else:
                b1n = 2 * g3_d + g3_n
                b1d = g3_d
            if l2 == 0:
                b2n = 0
                b2d = 1
            elif l2 == 1:
                b2n = 2
                b2d = 1
            elif l2 == 2:
                b2n = 2 * g2_d + g2_n
                b2d = g2_d
            else:
                b2n = 2 * g3_d + g3_n
                b2d = g3_d
            bsn = b1n * b2d + b2n * b1d
            bsd = b1d * b2d
            # wsum = 2 + l1 + l2 - alpha5 * (bsn / bsd)
            wsn = (2 + l1 + l2) * alpha5_d * bsd - alpha5_n * bsn
            wsd = alpha5_d * bsd
            # Check 4*R - wsum >= 3*(R+1) <=> R - 3 >= wsum
            if (r5_n - 3 * r5_d) * wsd < wsn * r5_d:
                print("FAIL: Delta=5 PoolJ2 pair (%d,%d)" % (l1, l2))
                sys.exit(1)
            l2 = l2 + 1
        l1 = l1 + 1

    if 9 * c5_n <= 5 * c5_d:
        print("FAIL: Delta=5 c5 <= 5/9")
        sys.exit(1)
    if 16 * reg5_n >= 7 * reg5_d:
        print("FAIL: Delta=5 reg5 >= 7/16")
        sys.exit(1)

    print("CHECK_04 DELTA5_EXACT PASS g2=%d/%d g3=%d/%d g4=%d/%d K5=%d/%d c5=%d/%d reg5=%d/%d budgets=%d" % (
        g2_n, g2_d, g3_n, g3_d, g4_n, g4_d, k5_n, k5_d, c5_n, c5_d, reg5_n, reg5_d, d5_budget_checks))

    # 5. Table of key Delta benchmarks and bipartite ceiling K_{D-1,D}
    sample_ds = [6, 7, 8, 9, 10, 12, 15, 20, 50, 100]
    for sd in sample_ds:
        cn = 4 * sd - 1
        cd = 6 * sd + 4
        cg = igcd(cn, cd)
        cn = cn // cg
        cd = cd // cg
        pr = 3 * sd * sd - 2 * sd + 1
        qr = 6 * sd * sd + 1
        # Regular margin ratio over Cui-Lu = 2*(D-3)*(9*D-5) / (6*D**2 + 1)
        rn_rat = 2 * (sd - 3) * (9 * sd - 5)
        rd_rat = qr
        # Scaled x10000 floor for exact integer printout
        rat_x10000 = (rn_rat * 10000) // rd_rat
        print("BENCH D=%d c=%d/%d reg=%d/%d margin_ratio_x10000=%d" % (
            sd, cn, cd, pr, qr, rat_x10000))

    # 6. Negative test 4: false claim c > 1 rejected by K_{D-1, D}
    d_test = 6
    n_bip = 2 * d_test - 1
    m_bip = d_test * (d_test - 1)
    j_bip = n_bip - (d_test - 1)
    # Claim: m <= (D - 101/100) * J <=> 100 * m <= (100*D - 101) * J
    if neg == 4:
        if 100 * m_bip > (100 * d_test - 101) * j_bip:
            print("FAIL_NEG4: false c=101/100 rejected by K_{5,6} witness")
            sys.exit(1)
    if m_bip != (d_test - 1) * j_bip:
        print("FAIL: K_{D-1,D} identity")
        sys.exit(1)
    print("CHECK_05 BIPARTITE_CEILING PASS K56_n=%d K56_m=%d K56_J=%d" % (n_bip, m_bip, j_bip))
    print("PASS_ALL CUI-LU 2612.48567")


if __name__ == "__main__":
    main()
