/*
 * ReCal-Route v1.0.1 — Pure-Integer Strict ISO C99 Verifier
 * Target: Viet Vu, Lihua Lei, Zhenyu Zhao, Xiaoman Luo, Sui Huang arXiv:2612.49041v1
 * "Recalibrated Routing for LLM Judges: Optimizing Classification Metrics On A Budget"
 * Exact 64-bit signed integer rational arithmetic only.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t n;
    int64_t d;
} Frac;

static void die_check(const char *msg) {
    printf("CHECK_FAILED: %s\n", msg);
    exit(1);
}

static int64_t gcd_i64(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Frac mkf(int64_t n, int64_t d) {
    Frac r;
    int64_t g;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    g = gcd_i64(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Frac add_f(Frac a, Frac b) {
    return mkf(a.n * b.d + b.n * a.d, a.d * b.d);
}

static Frac sub_f(Frac a, Frac b) {
    return mkf(a.n * b.d - b.n * a.d, a.d * b.d);
}

static Frac mul_f(Frac a, Frac b) {
    int64_t g1 = gcd_i64(a.n, b.d);
    int64_t g2 = gcd_i64(b.n, a.d);
    return mkf((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Frac div_f(Frac a, Frac b) {
    Frac inv;
    inv.n = b.d;
    inv.d = b.n;
    return mul_f(a, inv);
}

static int gt_f(Frac a, Frac b) {
    return a.n * b.d > b.n * a.d;
}

static int ge_f(Frac a, Frac b) {
    return a.n * b.d >= b.n * a.d;
}

static int eq_f(Frac a, Frac b) {
    return a.n == b.n && a.d == b.d;
}

typedef struct {
    Frac w;
    Frac p_true;
    Frac p_bar;
} State;

static void eval_plan_f1(const State *st, int m, Frac rho, Frac phi, Frac *out_q, Frac *out_f1) {
    Frac t = div_f(phi, mkf(2, 1));
    Frac q_val = mul_f(mkf(-phi.n, phi.d), rho);
    Frac tp = mkf(0, 1);
    Frac pos = mkf(0, 1);
    int i;
    for (i = 0; i < m; i++) {
        if (gt_f(st[i].p_bar, t)) {
            Frac diff = sub_f(mul_f(mkf(2, 1), st[i].p_true), phi);
            q_val = add_f(q_val, mul_f(st[i].w, diff));
            tp = add_f(tp, mul_f(st[i].w, st[i].p_true));
            pos = add_f(pos, st[i].w);
        }
    }
    *out_q = q_val;
    *out_f1 = div_f(mul_f(mkf(2, 1), tp), add_f(pos, rho));
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    }

    /* =========================================================================
     * PART 1: COUPLED-DINKELBACH BREAKDOWN, 2-CYCLE, AND PLUG-IN FIX
     * ========================================================================= */
    printf("=== PART 1: COUPLED DINKELBACH BREAKDOWN AND 2-CYCLE ===\n");
    {
        Frac rho = mkf(9, 20);
        State plan_A[2];
        State plan_B[2];
        Frac phi = mkf(0, 1);
        Frac best_f1 = mkf(-1, 1);
        int best_plan = 0;
        int step;
        Frac regret;
        Frac qA_root, fA_root, qB_root, fB_root;
        Frac qA_scan, fA_scan, qB_scan, fB_scan;

        plan_A[0].w = mkf(1, 2); plan_A[0].p_true = mkf(9, 10); plan_A[0].p_bar = mkf(1, 5);
        plan_A[1].w = mkf(1, 2); plan_A[1].p_true = mkf(0, 1);  plan_A[1].p_bar = mkf(1, 10);
        plan_B[0].w = mkf(1, 2); plan_B[0].p_true = mkf(3, 5);  plan_B[0].p_bar = mkf(3, 5);
        plan_B[1].w = mkf(1, 2); plan_B[1].p_true = mkf(3, 10); plan_B[1].p_bar = mkf(3, 10);

        for (step = 0; step < 4; step++) {
            Frac qA, fA, qB, fB, f_ch;
            int chosen;
            eval_plan_f1(plan_A, 2, rho, phi, &qA, &fA);
            eval_plan_f1(plan_B, 2, rho, phi, &qB, &fB);
            if (ge_f(qB, qA)) {
                chosen = 2;
                f_ch = fB;
            } else {
                chosen = 1;
                f_ch = fA;
            }
            if (gt_f(f_ch, best_f1)) {
                best_f1 = f_ch;
                best_plan = chosen;
            }
            phi = f_ch;
        }
        regret = sub_f(mkf(18, 19), best_f1);
        if (neg == 1) {
            regret = mkf(0, 1);
        }
        if (!(best_plan == 2 && eq_f(best_f1, mkf(12, 19)) && eq_f(regret, mkf(6, 19)))) {
            die_check("Part1B misspecification permanent regret failed");
        }
        eval_plan_f1(plan_A, 2, rho, mkf(12, 19), &qA_root, &fA_root);
        eval_plan_f1(plan_B, 2, rho, mkf(12, 19), &qB_root, &fB_root);
        eval_plan_f1(plan_A, 2, rho, mkf(3, 10), &qA_scan, &fA_scan);
        eval_plan_f1(plan_B, 2, rho, mkf(3, 10), &qB_scan, &fB_scan);
        if (!(eq_f(qB_root, mkf(0, 1)) && gt_f(mkf(0, 1), qA_root) && eq_f(fB_root, mkf(12, 19)))) {
            die_check("Part1B coupled root check failed");
        }
        if (!(gt_f(qA_scan, qB_scan) && eq_f(fA_scan, mkf(18, 19)))) {
            die_check("Part1B phi-scan check failed");
        }
    }

    /* 1C: Finite-sample 2-cycle and plug-in convergence */
    {
        int ys[4] = {1, 0, 1, 0};
        Frac sc[4];
        Frac sum_y = mkf(2, 1);
        Frac sum_p = mkf(17, 10);
        Frac phi_c = mkf(0, 1);
        Frac phi_p = mkf(0, 1);
        Frac prob_pat = mkf(1, 1);
        Frac seq[5];
        Frac pseq[4];
        int step, i;

        sc[0] = mkf(9, 10);
        sc[1] = mkf(7, 20);
        sc[2] = mkf(7, 20);
        sc[3] = mkf(1, 10);

        for (i = 0; i < 4; i++) {
            Frac factor = ys[i] == 1 ? sc[i] : sub_f(mkf(1, 1), sc[i]);
            prob_pat = mul_f(prob_pat, factor);
        }
        if (!eq_f(prob_pat, mkf(7371, 40000))) {
            die_check("Part1C label pattern probability failed");
        }

        for (step = 0; step < 5; step++) {
            Frac t = div_f(phi_c, mkf(2, 1));
            Frac tp = mkf(0, 1);
            Frac pos = mkf(0, 1);
            for (i = 0; i < 4; i++) {
                if (gt_f(sc[i], t)) {
                    if (ys[i] == 1) tp = add_f(tp, mkf(1, 1));
                    pos = add_f(pos, mkf(1, 1));
                }
            }
            phi_c = div_f(mul_f(mkf(2, 1), tp), add_f(pos, sum_y));
            seq[step] = phi_c;
        }
        if (!(eq_f(seq[0], mkf(2, 3)) && eq_f(seq[1], mkf(4, 5)) &&
              eq_f(seq[2], mkf(2, 3)) && eq_f(seq[3], mkf(4, 5)))) {
            die_check("Part1C finite-sample 2-cycle failed");
        }

        for (step = 0; step < 4; step++) {
            Frac t = div_f(phi_p, mkf(2, 1));
            Frac tp_hat = mkf(0, 1);
            Frac pos = mkf(0, 1);
            for (i = 0; i < 4; i++) {
                if (gt_f(sc[i], t)) {
                    tp_hat = add_f(tp_hat, sc[i]);
                    pos = add_f(pos, mkf(1, 1));
                }
            }
            phi_p = div_f(mul_f(mkf(2, 1), tp_hat), add_f(pos, sum_p));
            pseq[step] = phi_p;
        }
        if (!(eq_f(pseq[0], mkf(34, 57)) && eq_f(pseq[1], mkf(32, 47)) &&
              eq_f(pseq[2], mkf(32, 47)) && gt_f(pseq[1], pseq[0]))) {
            die_check("Part1C plug-in monotone convergence failed");
        }
    }
    printf("MISSPEC_REGRET=6/19 CYCLE_2=2/3_4/5 PLUGIN_FIXED=32/47\n");

    /* =========================================================================
     * PART 2: 1-CELL RANDOMIZED ROUTING INTEGRALITY GAP
     * ========================================================================= */
    printf("=== PART 2: RANDOMIZED VS DETERMINISTIC INTEGRALITY GAP ===\n");
    {
        Frac alpha = mkf(9, 10);
        Frac beta2 = mkf(1, 1);
        int k_list[4] = {1, 4, 8, 16};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            int K = k_list[idx];
            Frac f_top = div_f(mul_f(add_f(mkf(1, 1), beta2), alpha), add_f(alpha, beta2));
            Frac f_unif = div_f(mul_f(add_f(mkf(1, 1), beta2), alpha), add_f(alpha, mul_f(mkf(K, 1), beta2)));
            Frac f_lim = div_f(add_f(mkf(1, 1), beta2), add_f(mkf(1, 1), mul_f(mkf(K, 1), beta2)));
            if (neg == 2 && K == 8) {
                f_top = mkf(0, 1);
            }
            if (!(eq_f(f_top, mkf(18, 19)) && gt_f(f_lim, f_unif) && gt_f(f_unif, mkf(0, 1)))) {
                die_check("Part2 integrality gap check failed");
            }
            printf("INT_GAP K=%d F_TOP=%lld/%lld F_UNIF=%lld/%lld\n",
                   K, (long long)f_top.n, (long long)f_top.d, (long long)f_unif.n, (long long)f_unif.d);
        }
    }

    /* =========================================================================
     * PART 3: SMITH-RATIO COST LAW AND PURE-BINARY CASCADE REVERSAL
     * ========================================================================= */
    printf("=== PART 3: SMITH-RATIO AND PURE-BINARY CASCADE REVERSAL ===\n");
    {
        Frac c1 = mkf(1, 1);
        Frac c2 = mkf(2, 1);
        Frac m11 = mkf(1, 8), tp11 = mkf(9, 80);
        Frac m10 = mkf(1, 4), tp10 = mkf(2, 80);
        Frac m01 = mkf(1, 8), tp01 = mkf(9, 80);
        Frac m00 = mkf(1, 2), tp00 = mkf(0, 1);
        Frac total_m = add_f(add_f(m11, m10), add_f(m01, m00));
        Frac p1 = add_f(m11, m10);
        Frac p2 = add_f(m11, m01);
        Frac rho_c = add_f(add_f(tp11, tp10), add_f(tp01, tp00));
        Frac ec12 = add_f(c1, mul_f(p1, c2));
        Frac ec21 = add_f(c2, mul_f(p2, c1));
        Frac sr1 = div_f(c1, sub_f(mkf(1, 1), p1));
        Frac sr2 = div_f(c2, sub_f(mkf(1, 1), p2));
        Frac m12_0 = add_f(m00, m01), tp12_0 = add_f(tp00, tp01);
        Frac m21_0 = add_f(m00, m10), tp21_0 = add_f(tp00, tp10);
        Frac v12_c1 = div_f(mul_f(mkf(2, 1), tp11), add_f(m11, rho_c));
        Frac v12_c2 = div_f(mul_f(mkf(2, 1), add_f(tp11, tp12_0)), add_f(add_f(m11, m12_0), rho_c));
        Frac v12_c3 = div_f(mul_f(mkf(2, 1), rho_c), add_f(mkf(1, 1), rho_c));
        Frac v21_c1 = div_f(mul_f(mkf(2, 1), add_f(tp01, tp11)), add_f(add_f(m01, m11), rho_c));
        Frac eff12 = div_f(v12_c1, ec12);
        Frac eff21 = div_f(v21_c1, ec21);

        if (!(eq_f(total_m, mkf(1, 1)) && eq_f(p1, mkf(3, 8)) && eq_f(p2, mkf(1, 4)) && eq_f(rho_c, mkf(1, 4)))) {
            die_check("Part3 joint law marginals failed");
        }
        if (!(eq_f(div_f(tp12_0, m12_0), mkf(9, 50)) && eq_f(div_f(tp10, m10), mkf(1, 10)) &&
              eq_f(div_f(tp11, m11), mkf(9, 10)))) {
            die_check("Part3 partition 1^2 cell rates failed");
        }
        if (!(eq_f(div_f(tp21_0, m21_0), mkf(1, 30)) && eq_f(div_f(tp01, m01), mkf(9, 10)) &&
              eq_f(div_f(tp11, m11), mkf(9, 10)))) {
            die_check("Part3 partition 2^1 cell rates failed");
        }
        if (neg == 3) {
            v21_c1 = mkf(1, 2);
        }
        if (!(eq_f(ec12, mkf(7, 4)) && eq_f(ec21, mkf(9, 4)) && gt_f(ec21, ec12) && gt_f(sr2, sr1))) {
            die_check("Part3 Smith-ratio cost check failed");
        }
        if (!(eq_f(v12_c1, mkf(3, 5)) && eq_f(v12_c2, mkf(9, 20)) &&
              eq_f(v12_c3, mkf(2, 5)) && eq_f(v21_c1, mkf(9, 10)))) {
            die_check("Part3 recalibrated F1 values failed");
        }
        if (!(gt_f(v21_c1, v12_c1) && eq_f(eff12, mkf(12, 35)) &&
              eq_f(eff21, mkf(2, 5)) && gt_f(eff21, eff12))) {
            die_check("Part3 pure-binary cascade reversal failed");
        }
    }
    printf("CASCADE_EC=7/4_VS_9/4 RECAL_F1=3/5_VS_9/10 EFF=12/35_VS_2/5\n");

    /* =========================================================================
     * PART 4: ASYMMETRIC DENOMINATOR-AMPLIFICATION LAW FOR F_BETA REGRET
     * ========================================================================= */
    printf("=== PART 4: ASYMMETRIC DENOMINATOR AMPLIFICATION ===\n");
    {
        Frac w_hi = mkf(6, 100), p_hi = mkf(191, 360);
        Frac w_up = mkf(1, 100), p_up = mkf(13, 30);
        Frac w_dn = mkf(1, 100), p_dn = mkf(7, 30);
        Frac w_0 = mkf(92, 100), p_0 = mkf(0, 1);
        Frac rho4 = add_f(add_f(mul_f(w_hi, p_hi), mul_f(w_up, p_up)), add_f(mul_f(w_dn, p_dn), mul_f(w_0, p_0)));
        Frac e_star = add_f(w_hi, w_up);
        Frac tp_star = add_f(mul_f(w_hi, p_hi), mul_f(w_up, p_up));
        Frac v_star = div_f(mul_f(mkf(2, 1), tp_star), add_f(e_star, rho4));
        Frac tau_star = div_f(v_star, mkf(2, 1));
        Frac l_under = mul_f(mkf(2, 1), mul_f(w_up, sub_f(p_up, tau_star)));
        Frac l_over = mul_f(mkf(2, 1), mul_f(w_dn, sub_f(tau_star, p_dn)));
        Frac f_under = div_f(mul_f(mkf(2, 1), mul_f(w_hi, p_hi)), add_f(w_hi, rho4));
        Frac f_over = div_f(mul_f(mkf(2, 1), add_f(tp_star, mul_f(w_dn, p_dn))), add_f(add_f(e_star, w_dn), rho4));
        Frac reg_under = sub_f(v_star, f_under);
        Frac reg_over = sub_f(v_star, f_over);
        Frac ratio_obs = div_f(reg_under, reg_over);
        Frac ratio_pred = div_f(add_f(add_f(e_star, w_dn), rho4), add_f(w_hi, rho4));
        if (!eq_f(add_f(add_f(w_hi, w_up), add_f(w_dn, w_0)), mkf(1, 1))) {
            die_check("Part4 stratum weights do not sum to 1");
        }
        if (neg == 4) {
            ratio_obs = mkf(1, 1);
        }
        if (!(eq_f(rho4, mkf(77, 2000)) && eq_f(v_star, mkf(2, 3)) && eq_f(tau_star, mkf(1, 3)))) {
            die_check("Part4 safety distribution parameters failed");
        }
        if (!(eq_f(l_under, mkf(1, 500)) && eq_f(l_over, mkf(1, 500)))) {
            die_check("Part4 equal Bayes loss check failed");
        }
        if (!(eq_f(reg_under, mkf(4, 197)) && eq_f(reg_over, mkf(4, 237)) &&
              eq_f(ratio_obs, mkf(237, 197)) && eq_f(ratio_obs, ratio_pred))) {
            die_check("Part4 exact asymmetry ratio check failed");
        }
    }
    printf("SAFETY_VSTAR=2/3 REG_UNDER=4/197 REG_OVER=4/237 RATIO=237/197\n");

    printf("ALL_CHECKS_PASSED_RECAL_ROUTE\n");
    return 0;
}
