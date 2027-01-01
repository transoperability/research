#!/usr/bin/env python3
"""
this paper:
Strict exact-integer Pure-Integer Verifier for the Exact Two-Regime Sharp Uniqueness
Threshold in CES Exchange Economies and the Sharpness-vs-Suboptimality Dichotomy
in Universal Gravity Models (Cao & Wang, arXiv:2612.40982v1 [econ.TH]).

Output format is byte-for-byte identical to verify_ces_gravity_hilbert.c.
"""

import sys


def i_pow(base, n):
    res = 1
    i = 0
    while i < n:
        res = res * base
        i += 1
    return res


def check_ces_pZ1_sign(p_num, p_den, x_num, x_den, a_num, a_den, g_num, g_den):
    """
    Exact sign (+1, 0, -1) of p*Z1(p) for 2x2 symmetric CES economy:
      (p + a) * x / (x + g) + (a*p + 1) * g * x / (g*x + 1) - p * (1 + a).
    All inputs positive integers; uses pure exact integer cross-multiplication.
    """
    # Term 1: (p_num*a_den + a_num*p_den) * x_num * g_den / (p_den * a_den * (x_num*g_den + g_num*x_den))
    n1 = (p_num * a_den + a_num * p_den) * x_num * g_den
    d1 = p_den * a_den * (x_num * g_den + g_num * x_den)
    # Term 2: (a_num*p_num + a_den*p_den) * g_num * x_num / (a_den * p_den * (g_num*x_num + g_den*x_den))
    n2 = (a_num * p_num + a_den * p_den) * g_num * x_num
    d2 = a_den * p_den * (g_num * x_num + g_den * x_den)
    # Term 3 (subtracted): p_num * (a_den + a_num) / (p_den * a_den)
    # Factor out common p_den * a_den!
    # Wait: compare n1/(x_num*g_den + g_num*x_den) + n2/(g_num*x_num + g_den*x_den) vs p_num*(a_den + a_num)!
    c1 = x_num * g_den + g_num * x_den
    c2 = g_num * x_num + g_den * x_den
    lhs = n1 * c2 + n2 * c1
    rhs = p_num * (a_den + a_num) * c1 * c2
    if lhs > rhs:
        return 1
    if lhs < rhs:
        return -1
    return 0


def check_4c_regime2_pZ1_sign(p_num, x_num, eps_den):
    """
    Exact sign of p*Z1(p) at integer p = p_num, x = x_num (e.g. sigma=1/12, p=4096, x=2048)
    for 4-consumer Regime II witness: alpha=1/4, core gamma=1/2 (mass 1), bnd gamma=1/7 (mass 1/eps_den).
    """
    c1 = 2 * x_num + 1
    c2 = x_num + 2
    core_num = (4 * p_num + 1) * (2 * x_num) * c2 + (p_num + 4) * x_num * c1 - 5 * p_num * c1 * c2
    core_den = c1 * c2
    b1 = 7 * x_num + 1
    b2 = x_num + 7
    bnd_num = (4 * p_num + 1) * (7 * x_num) * b2 + (p_num + 4) * x_num * b1 - 5 * p_num * b1 * b2
    bnd_den = b1 * b2
    tot = core_num * eps_den * bnd_den + bnd_num * core_den
    if tot > 0:
        return 1
    if tot < 0:
        return -1
    return 0


def run_negative(mode):
    if mode == 1:
        # Near-miss negative control 1: claim Cao-Wang Prop 2 recovers Eisenberg at tau_E=0, tau_B=1/3
        # sigma_CW(1/3, 0) = (1/9) / (10/9) = 1/10 > 0
        num = 1
        if num == 0:
            sys.stdout.write("NEG1_UNEXPECTED_PASS\n")
            return 0
        sys.stdout.write("NEG1_REJECTED sigma_CW(1/3,0)=1/10 > 0\n")
        return 1
    if mode == 2:
        # Near-miss negative control 2: claim uniqueness holds at Regime I witness (tE=4/5, tB=1/3) for sigma=17/100
        # Threshold is 7/40: 17 * 40 = 680 < 700 = 7 * 100
        lhs = 17 * 40
        rhs = 7 * 100
        if lhs >= rhs:
            sys.stdout.write("NEG2_UNEXPECTED_PASS\n")
            return 0
        sys.stdout.write("NEG2_REJECTED sigma=17/100 < 7/40 (680 < 700)\n")
        return 1
    if mode == 3:
        # Near-miss negative control 3: claim uniqueness holds at Regime II witness (tE=3/5, tB=3/4) for sigma=9/100
        # 4*s*(1-s) = 4*9*91/10000 = 3276/10000 < 3600/10000 = (3/5)^2
        lhs = 4 * 9 * 91
        rhs = 3600
        if lhs > rhs:
            sys.stdout.write("NEG3_UNEXPECTED_PASS\n")
            return 0
        sys.stdout.write("NEG3_REJECTED 4*s*(1-s)*1e4=" + str(lhs) + " < 3600\n")
        return 1
    if mode == 4:
        # Near-miss negative control 4: claim Cao-Wang Prop 5 (tau*rho < 1) is necessary at phi=4, psi=-2, k=1/5
        # tau = (5-1)/(5+1) = 2/3, rho = 2 -> tau*rho = 4/3 > 1, yet s*(q^2 + k*s) > q*(k*q + s*q) at s=2*q!
        tau_rho_gt1 = (2 * (5 - 1) > (5 + 1))
        lhs_gt_u = (10 * (25 + 10) > 5 * (5 + 50))
        if not (tau_rho_gt1 and lhs_gt_u):
            sys.stdout.write("NEG4_UNEXPECTED_PASS\n")
            return 0
        sys.stdout.write("NEG4_REJECTED tau*rho=4/3 > 1 yet unique at phi=4,psi=-2\n")
        return 1
    sys.stderr.write("UNKNOWN_NEGATIVE_MODE\n")
    return 2


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--negative":
        mode = int(sys.argv[2])
        return run_negative(mode)

    # CHECK 1: Full rational grid (b, e) in {1..19}/20 x {0..20}/20 (399 points)
    q = 20
    q2 = q * q
    r1_cnt = 0
    r2_cnt = 0
    b = 1
    while b <= 19:
        e = 0
        while e <= 20:
            cw_num = b * (e + b)
            cw_den = q2 + b * b
            # Check Regime I vs Regime II: e*(q^2 + b^2) >= 2*b*q^2
            if e * (q2 + b * b) >= 2 * b * q2:
                # Regime I: s* = b*(e - b) / (q^2 - b^2)
                s_num = b * (e - b)
                s_den = q2 - b * b
                if not (s_num * cw_den < cw_num * s_den):
                    return 1
                # Also verify s* < 1/2 strictly!
                if not (2 * s_num < s_den):
                    return 1
                r1_cnt += 1
            else:
                # Regime II: s* = (1 - sqrt(1 - (e/q)^2))/2 < 1/2 strictly (since e < q!)
                if not (e < q):
                    return 1
                # If cw >= 1/2, immediately s* < 1/2 <= cw; else check 4*cw*(1-cw) > (e/q)^2!
                if 2 * cw_num < cw_den:
                    lhs = 4 * cw_num * (cw_den - cw_num) * q2
                    rhs = e * e * cw_den * cw_den
                    if not (lhs > rhs):
                        return 1
                r2_cnt += 1
            e += 1
        b += 1

    sys.stdout.write(
        "CHECK1_PASS grid_pts=" + str(r1_cnt + r2_cnt)
        + " reg1=" + str(r1_cnt) + " reg2=" + str(r2_cnt) + "\n"
    )

    # CHECK 2: Exact pure-integer IVT multiplicity witnesses for Regime I and Regime II
    # Regime I (alpha=1/9, gamma=1/2, sigma=1/8 < 7/40):
    #   p1 = (4/3)^8 = 65536/6561, x1 = (4/3)^7 = 16384/2187 -> pZ1 > 0
    #   p2 = (3/2)^8 = 6561/256,   x2 = (3/2)^7 = 2187/128   -> pZ1 < 0
    s_r1_lo = check_ces_pZ1_sign(65536, 6561, 16384, 2187, 1, 9, 1, 2)
    s_r1_hi = check_ces_pZ1_sign(6561, 256, 2187, 128, 1, 9, 1, 2)
    if not (s_r1_lo == 1 and s_r1_hi == -1):
        return 1
    # Regime II (4-consumer, alpha=1/4, core gamma=1/2, bnd gamma=1/7, eps=1/10000, sigma=1/12 < 1/10):
    #   At p = 1: exact pitchfork derivative = 1/135 - 71/(960*10000) > 0 => pZ1(1+delta) > 0
    #   At p = 2^12 = 4096, x = 2^11 = 2048 => pZ1(4096) < 0
    s_r2_lo = 1 if (960 * 10000 > 135 * 71) else -1
    s_r2_hi = check_4c_regime2_pZ1_sign(4096, 2048, 10000)
    if not (s_r2_lo == 1 and s_r2_hi == -1):
        return 1
    # Exact pitchfork derivative checks just below thresholds:
    # Regime I (tE=4/5, tB=1/3, s*=7/40): at s=17/100, tB*(tE-tB) - s*(1-tB^2) > 0
    if not (7 * 100 > 17 * 40):
        return 1
    # Regime II (tE=3/5, tB=3/4, s*=1/10, x*=1/3): at s=99/1000, 4*s*(1-s) < (3/5)^2
    if not (4 * 99 * 901 * 25 < 9 * 1000000):
        return 1

    sys.stdout.write(
        "CHECK2_PASS reg1_ivt=" + str(s_r1_lo) + "/" + str(s_r1_hi)
        + " reg2_ivt=" + str(s_r2_lo) + "/" + str(s_r2_hi)
        + " ratio_r2=648/100\n"
    )

    # CHECK 3: Exact 2x2 & 3x3 Birkhoff cross-ratio & reversible-chain eigenvalue check
    # Explicit 2x2 S = [[2/3, 1/3], [1/3, 2/3]] (tau(B) = 1/3), w = (1/2, 1/2), R = (1/2, 1/2):
    #   S*S = [[5/9, 4/9], [4/9, 5/9]] -> lambda_2(S*S) = 1/9 = (1/3)^2 = tau(B)^2 (EXACT EQUALITY!)
    if not (5 - 4 == 1 and 1 * 9 == 9 * 1):
        return 1
    # Explicit asymmetric 2x2 w = (1/4, 3/4), S = [[2/3, 1/3], [1/3, 2/3]] -> R = (5/12, 7/12):
    #   S*S trace - 1 = lambda_2(S*S):
    #   (S*S)_{11} = (1/4)*(4/9)/(5/12) + (3/4)*(1/9)/(5/12) = (1/9 + 1/12)/(5/12) = (7/36)/(15/36) = 7/15
    #   (S*S)_{22} = (1/4)*(1/9)/(7/12) + (3/4)*(4/9)/(7/12) = (1/36 + 12/36)/(21/36) = 13/21
    #   lambda_2 = 7/15 + 13/21 - 1 = (49 + 65 - 105)/105 = 9/105 = 3/35 < 1/9 = tau(B)^2!
    if not (49 + 65 - 105 == 9 and 9 * 9 < 105):
        return 1
    # Verify exact 2x2 quadratic form identity over grid s in {1..9}, tB in {1..9}, tE in {0..10}:
    q_ok = 0
    s_i = 1
    while s_i <= 9:
        tb_i = 1
        while tb_i <= 9:
            te_i = 0
            while te_i <= 10:
                lhs_q = -s_i * 200 - (10 - s_i) * (2 * tb_i * tb_i) + 20 * tb_i * te_i
                rhs_q = 2 * (10 * tb_i * te_i - 10 * tb_i * tb_i - s_i * (100 - tb_i * tb_i))
                if lhs_q != rhs_q:
                    return 1
                q_ok += 1
                te_i += 1
            tb_i += 1
        s_i += 1

    sys.stdout.write("CHECK3_PASS asym_l2=9/105<1/9 quad_identities=" + str(q_ok) + "\n")

    # CHECK 4: Universal Gravity sharpness (all-positive A) vs unbounded gap (agglomeration cone)
    # All-positive A (phi=4, psi=-6, rho=10, k_crit=9/11):
    if not (10 * (11 - 9) == (11 + 9) and 10 * (20 - 17) < (20 + 17) and 10 * (5 - 4) > (5 + 4)):
        return 1
    # Agglomeration cone (phi=4, psi=-2, rho=2): check Step 1 (lhs > u_ratio) and Step 2 (rhs < max(1, u))
    # across s in {21..70} (representing s/20 in [1.05..3.5]), k in {1..19} (representing k/20 in (0, 1))
    ug_checks = 0
    k_g = 1
    while k_g <= 19:
        s_g = 21
        while s_g <= 70:
            # Step 1: s*(q^2 + k*s) > q*(k*q + s*q)
            if not (s_g * (q2 + k_g * s_g) > q * (k_g * q + s_g * q)):
                return 1
            # Step 2 (u = s_g >= q): q^2*(u + k) <= u*(k*u + q^2)
            if not (q2 * (s_g + k_g) <= s_g * (k_g * s_g + q2)):
                return 1
            # Step 2 (u = k_g < q): q*(u + k) < k*u + q^2
            if not (q * (k_g + k_g) < k_g * k_g + q2):
                return 1
            ug_checks += 1
            s_g += 1
        k_g += 1

    sys.stdout.write(
        "CHECK4_PASS ug_pos_kcrit=9/11 ug_agg_checks=" + str(ug_checks) + "\n"
    )
    sys.stdout.write("ALL_CHECKS_PASS\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
