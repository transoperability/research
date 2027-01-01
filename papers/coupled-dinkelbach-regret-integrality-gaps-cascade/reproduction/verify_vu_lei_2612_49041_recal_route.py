# Pure-integer Python verifier for Vu et al. (arXiv:2612.49041v1) bounds (v1.0.1)
# Target: Viet Vu, Lihua Lei, Zhenyu Zhao, Xiaoman Luo, Sui Huang arXiv:2612.49041v1
# "Recalibrated Routing for LLM Judges: Optimizing Classification Metrics On A Budget"
# Uses only integer arithmetic and sys (no floating-point operations).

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


def norm_frac(n, d):
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = gcd_int(n, d)
    return (n // g, d // g)


def add_f(a, b):
    return norm_frac(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def sub_f(a, b):
    return norm_frac(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def mul_f(a, b):
    return norm_frac(a[0] * b[0], a[1] * b[1])


def div_f(a, b):
    return norm_frac(a[0] * b[1], a[1] * b[0])


def gt_f(a, b):
    return a[0] * b[1] > b[0] * a[1]


def ge_f(a, b):
    return a[0] * b[1] >= b[0] * a[1]


def main():
    args = sys.argv[1:]
    neg = 0
    if len(args) == 0:
        neg = 0
    elif len(args) == 2 and args[0] == "--negative":
        try:
            neg = int(args[1])
        except ValueError:
            sys.stderr.write("Usage: verify_vu_lei_2612_49041_recal_route.py [--negative {1,2,3,4}]\n")
            sys.exit(2)
        if neg not in (1, 2, 3, 4):
            sys.stderr.write("Usage: verify_vu_lei_2612_49041_recal_route.py [--negative {1,2,3,4}]\n")
            sys.exit(2)
    else:
        sys.stderr.write("Usage: verify_vu_lei_2612_49041_recal_route.py [--negative {1,2,3,4}]\n")
        sys.exit(2)

    # =========================================================================
    # PART 1: COUPLED-DINKELBACH BREAKDOWN, 2-CYCLE, AND PLUG-IN FIX
    # =========================================================================
    sys.stdout.write("=== PART 1: COUPLED DINKELBACH BREAKDOWN AND 2-CYCLE ===\n")
    rho = (9, 20)
    # States: (w, p_true, p_bar)
    plan_A = [((1, 2), (9, 10), (1, 5)), ((1, 2), (0, 1), (1, 10))]
    plan_B = [((1, 2), (3, 5), (3, 5)), ((1, 2), (3, 10), (3, 10))]

    def eval_plan_f1(states, phi):
        t = div_f(phi, (2, 1))
        q_val = mul_f((-phi[0], phi[1]), rho)
        tp = (0, 1)
        pos = (0, 1)
        for w, p_true, p_bar in states:
            if gt_f(p_bar, t):
                diff = sub_f(mul_f((2, 1), p_true), phi)
                q_val = add_f(q_val, mul_f(w, diff))
                tp = add_f(tp, mul_f(w, p_true))
                pos = add_f(pos, w)
        f1 = div_f(mul_f((2, 1), tp), add_f(pos, rho))
        return q_val, f1

    phi = (0, 1)
    best_f1 = (-1, 1)
    best_plan = 0
    for step in range(4):
        qA, fA = eval_plan_f1(plan_A, phi)
        qB, fB = eval_plan_f1(plan_B, phi)
        if ge_f(qB, qA):
            chosen = 2
            f_ch = fB
        else:
            chosen = 1
            f_ch = fA
        if gt_f(f_ch, best_f1):
            best_f1 = f_ch
            best_plan = chosen
        phi = f_ch
    va_oracle = (18, 19)
    regret = sub_f(va_oracle, best_f1)
    if neg == 1:
        regret = (0, 1)
    if not (best_plan == 2 and best_f1 == (12, 19) and regret == (6, 19)):
        die_check("Part1B misspecification permanent regret failed")

    # Root check for max_pi Q_pi(phi) = 0 at phi = 12/19 and scan check at phi = 3/10
    qA_root, _ = eval_plan_f1(plan_A, (12, 19))
    qB_root, fB_root = eval_plan_f1(plan_B, (12, 19))
    qA_scan, fA_scan = eval_plan_f1(plan_A, (3, 10))
    qB_scan, _ = eval_plan_f1(plan_B, (3, 10))
    if not (qB_root == (0, 1) and gt_f((0, 1), qA_root) and fB_root == (12, 19)):
        die_check("Part1B coupled root check failed")
    if not (gt_f(qA_scan, qB_scan) and fA_scan == (18, 19)):
        die_check("Part1B phi-scan check failed")

    # 1C: Finite-sample 2-cycle under 100pct calibrated scores
    items = [(1, (9, 10)), (0, (7, 20)), (1, (7, 20)), (0, (1, 10))]
    # Exact probability of (1, 0, 1, 0) conditional on fixed scores
    prob_pat = (1, 1)
    for y, s in items:
        factor = s if y == 1 else sub_f((1, 1), s)
        prob_pat = mul_f(prob_pat, factor)
    if prob_pat != (7371, 40000):
        die_check("Part1C label pattern probability failed")

    sum_y = (2, 1)
    phi_c = (0, 1)
    seq = []
    for step in range(5):
        t = div_f(phi_c, (2, 1))
        tp = (0, 1)
        pos = (0, 1)
        for y, s in items:
            if gt_f(s, t):
                if y == 1:
                    tp = add_f(tp, (1, 1))
                pos = add_f(pos, (1, 1))
        phi_c = div_f(mul_f((2, 1), tp), add_f(pos, sum_y))
        seq.append(phi_c)
    if not (seq[0] == (2, 3) and seq[1] == (4, 5) and seq[2] == (2, 3) and seq[3] == (4, 5)):
        die_check("Part1C finite-sample 2-cycle failed")

    # Plug-in Dinkelbach on same 4 items: strictly monotone 0 < 34/57 < 32/47 = 32/47
    sum_p = (17, 10)
    phi_p = (0, 1)
    pseq = []
    for step in range(4):
        t = div_f(phi_p, (2, 1))
        tp_hat = (0, 1)
        pos = (0, 1)
        for _, s in items:
            if gt_f(s, t):
                tp_hat = add_f(tp_hat, s)
                pos = add_f(pos, (1, 1))
        phi_p = div_f(mul_f((2, 1), tp_hat), add_f(pos, sum_p))
        pseq.append(phi_p)
    if not (pseq[0] == (34, 57) and pseq[1] == (32, 47) and pseq[2] == (32, 47) and gt_f(pseq[1], pseq[0])):
        die_check("Part1C plug-in monotone convergence failed")
    sys.stdout.write("MISSPEC_REGRET=6/19 CYCLE_2=2/3_4/5 PLUGIN_FIXED=32/47\n")

    # =========================================================================
    # PART 2: 1-CELL RANDOMIZED ROUTING INTEGRALITY GAP
    # =========================================================================
    sys.stdout.write("=== PART 2: RANDOMIZED VS DETERMINISTIC INTEGRALITY GAP ===\n")
    alpha = (9, 10)
    beta2 = (1, 1)
    k_list = [1, 4, 8, 16]
    for K in k_list:
        f_top = div_f(mul_f(add_f((1, 1), beta2), alpha), add_f(alpha, beta2))
        f_unif = div_f(mul_f(add_f((1, 1), beta2), alpha), add_f(alpha, mul_f((K, 1), beta2)))
        f_lim = div_f(add_f((1, 1), beta2), add_f((1, 1), mul_f((K, 1), beta2)))
        if neg == 2 and K == 8:
            f_top = (0, 1)
        if not (f_top == (18, 19) and gt_f(f_lim, f_unif) and gt_f(f_unif, (0, 1))):
            die_check("Part2 integrality gap check failed")
        sys.stdout.write("INT_GAP K=" + str(K) + " F_TOP=" + str(f_top[0]) + "/" + str(f_top[1]) +
                         " F_UNIF=" + str(f_unif[0]) + "/" + str(f_unif[1]) + "\n")

    # =========================================================================
    # PART 3: SMITH-RATIO COST LAW AND PURE-BINARY CASCADE REVERSAL
    # =========================================================================
    sys.stdout.write("=== PART 3: SMITH-RATIO AND PURE-BINARY CASCADE REVERSAL ===\n")
    c1 = (1, 1)
    c2 = (2, 1)
    # Explicit joint law of (y1, y2) -> (mass, positive_label_mass)
    m11, tp11 = (1, 8), (9, 80)
    m10, tp10 = (1, 4), (2, 80)
    m01, tp01 = (1, 8), (9, 80)
    m00, tp00 = (1, 2), (0, 1)
    total_m = add_f(add_f(m11, m10), add_f(m01, m00))
    p1 = add_f(m11, m10)
    p2 = add_f(m11, m01)
    rho_c = add_f(add_f(tp11, tp10), add_f(tp01, tp00))
    if not (total_m == (1, 1) and p1 == (3, 8) and p2 == (1, 4) and rho_c == (1, 4)):
        die_check("Part3 joint law marginals failed")

    ec12 = add_f(c1, mul_f(p1, c2))
    ec21 = add_f(c2, mul_f(p2, c1))
    sr1 = div_f(c1, sub_f((1, 1), p1))
    sr2 = div_f(c2, sub_f((1, 1), p2))

    # Derive partition 1^2: {y1=0}, {1,0}, {1,1}
    m12_0 = add_f(m00, m01)
    tp12_0 = add_f(tp00, tp01)
    r12_0 = div_f(tp12_0, m12_0)
    r12_10 = div_f(tp10, m10)
    r12_11 = div_f(tp11, m11)
    if not (r12_0 == (9, 50) and r12_10 == (1, 10) and r12_11 == (9, 10)):
        die_check("Part3 partition 1^2 cell rates failed")
    # Top-rate cumulative sets: {1,1}, {1,1}+{y1=0}, all
    v12_c1 = div_f(mul_f((2, 1), tp11), add_f(m11, rho_c))
    v12_c2 = div_f(mul_f((2, 1), add_f(tp11, tp12_0)), add_f(add_f(m11, m12_0), rho_c))
    v12_c3 = div_f(mul_f((2, 1), rho_c), add_f((1, 1), rho_c))

    # Derive partition 2^1: {y2=0}, {0,1}, {1,1}
    m21_0 = add_f(m00, m10)
    tp21_0 = add_f(tp00, tp10)
    r21_0 = div_f(tp21_0, m21_0)
    r21_01 = div_f(tp01, m01)
    r21_11 = div_f(tp11, m11)
    if not (r21_0 == (1, 30) and r21_01 == (9, 10) and r21_11 == (9, 10)):
        die_check("Part3 partition 2^1 cell rates failed")
    v21_c1 = div_f(mul_f((2, 1), add_f(tp01, tp11)), add_f(add_f(m01, m11), rho_c))
    eff12 = div_f(v12_c1, ec12)
    eff21 = div_f(v21_c1, ec21)
    if neg == 3:
        v21_c1 = (1, 2)
    if not (ec12 == (7, 4) and ec21 == (9, 4) and gt_f(ec21, ec12) and gt_f(sr2, sr1)):
        die_check("Part3 Smith-ratio cost check failed")
    if not (v12_c1 == (3, 5) and v12_c2 == (9, 20) and v12_c3 == (2, 5) and v21_c1 == (9, 10)):
        die_check("Part3 recalibrated F1 values failed")
    if not (gt_f(v21_c1, v12_c1) and eff12 == (12, 35) and eff21 == (2, 5) and gt_f(eff21, eff12)):
        die_check("Part3 pure-binary cascade reversal failed")
    sys.stdout.write("CASCADE_EC=7/4_VS_9/4 RECAL_F1=3/5_VS_9/10 EFF=12/35_VS_2/5\n")

    # =========================================================================
    # PART 4: ASYMMETRIC DENOMINATOR-AMPLIFICATION LAW FOR F_BETA REGRET
    # =========================================================================
    sys.stdout.write("=== PART 4: ASYMMETRIC DENOMINATOR AMPLIFICATION ===\n")
    w_hi, p_hi = (6, 100), (191, 360)
    w_up, p_up = (1, 100), (13, 30)
    w_dn, p_dn = (1, 100), (7, 30)
    w_0, p_0 = (92, 100), (0, 1)
    if add_f(add_f(w_hi, w_up), add_f(w_dn, w_0)) != (1, 1):
        die_check("Part4 stratum weights do not sum to 1")
    rho4 = add_f(add_f(mul_f(w_hi, p_hi), mul_f(w_up, p_up)), add_f(mul_f(w_dn, p_dn), mul_f(w_0, p_0)))
    e_star = add_f(w_hi, w_up)
    tp_star = add_f(mul_f(w_hi, p_hi), mul_f(w_up, p_up))
    v_star = div_f(mul_f((2, 1), tp_star), add_f(e_star, rho4))
    tau_star = div_f(v_star, (2, 1))
    l_under = mul_f((2, 1), mul_f(w_up, sub_f(p_up, tau_star)))
    l_over = mul_f((2, 1), mul_f(w_dn, sub_f(tau_star, p_dn)))
    f_under = div_f(mul_f((2, 1), mul_f(w_hi, p_hi)), add_f(w_hi, rho4))
    f_over = div_f(mul_f((2, 1), add_f(tp_star, mul_f(w_dn, p_dn))), add_f(add_f(e_star, w_dn), rho4))
    reg_under = sub_f(v_star, f_under)
    reg_over = sub_f(v_star, f_over)
    ratio_obs = div_f(reg_under, reg_over)
    ratio_pred = div_f(add_f(add_f(e_star, w_dn), rho4), add_f(w_hi, rho4))
    if neg == 4:
        ratio_obs = (1, 1)
    if not (rho4 == (77, 2000) and v_star == (2, 3) and tau_star == (1, 3)):
        die_check("Part4 safety distribution parameters failed")
    if not (l_under == (1, 500) and l_over == (1, 500)):
        die_check("Part4 equal Bayes loss check failed")
    if not (reg_under == (4, 197) and reg_over == (4, 237) and ratio_obs == (237, 197) and ratio_obs == ratio_pred):
        die_check("Part4 exact asymmetry ratio check failed")
    sys.stdout.write("SAFETY_VSTAR=2/3 REG_UNDER=4/197 REG_OVER=4/237 RATIO=237/197\n")

    sys.stdout.write("ALL_CHECKS_PASSED_RECAL_ROUTE\n")


if __name__ == "__main__":
    main()
