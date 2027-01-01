/*
 * verify_bms_price_cone_gap_combining.c
 * BMS Price Cone v1.0.0 (archival reference header; fail-closed CLI updated in v1.0.3-rc1)
 * Pure-Integer Strict ISO C99 Cross-Language Verifier (C_BANNED=0)
 *
 * Target: Shrinivas Kudekar and Ruediger Urbanke,
 * "Degree Scaling Near Capacity for Uncoupled LDPC Ensembles under Belief Propagation"
 * (arXiv:2612.39978v1, [cs.IT]).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void fail_msg(const char *msg) {
    printf("VERIFY_FAIL: %s\n", msg);
    exit(1);
}

static int64_t int_mul_chain(int64_t base, int deg) {
    int64_t res = 1;
    int i;
    for (i = 0; i < deg; i++) {
        res *= base;
    }
    return res;
}

static void mod1_abel_convex_cone(int neg_mode) {
    int64_t beta_a[6] = {-20, 18, -2, 6, -3, 1};
    int64_t S_a[5];
    int64_t T_a[4];
    int64_t acc = 0, t_acc = 0;
    int64_t sum_b = 0;
    int64_t Q = 10;
    int64_t Q12 = int_mul_chain(10, 12);
    int checks = 0;
    int j, k, p;
    int64_t beta_c[6] = {-10, 12, -3, 1, 0, 0};
    int64_t ms9[6];
    int64_t lhs_c = 0, bound_c;

    for (j = 0; j < 6; j++) sum_b += beta_a[j];
    if (sum_b != 0) fail_msg("mod1_sum_zero_failed");

    for (j = 0; j < 5; j++) {
        acc += beta_a[j];
        S_a[j] = -acc;
    }
    for (k = 1; k < 5; k++) {
        t_acc += S_a[k];
        T_a[k - 1] = t_acc;
    }
    if (neg_mode == 1) T_a[2] = -1;
    for (k = 0; k < 4; k++) {
        if (T_a[k] < 0) fail_msg("mod1_second_order_cone_failed");
    }

    for (p = 0; p <= 10; p++) {
        int64_t ms[6];
        int64_t lhs = 0, g1, abel1, abel2;
        int l_idx;
        for (j = 0; j < 6; j++) {
            ms[j] = int_mul_chain(p, 2 * (j + 1)) * int_mul_chain(Q, 12 - 2 * (j + 1));
            lhs += beta_a[j] * (Q12 - ms[j]);
        }
        g1 = ms[0] - ms[1];
        abel1 = (-beta_a[0]) * g1;
        for (k = 1; k < 5; k++) abel1 += S_a[k] * (ms[k] - ms[k + 1]);
        abel2 = (-beta_a[0]) * g1;
        for (l_idx = 0; l_idx < 3; l_idx++) {
            int64_t dd = ms[l_idx + 1] - 2 * ms[l_idx + 2] + ms[l_idx + 3];
            if (dd < 0) fail_msg("mod1_second_diff_negative");
            abel2 += T_a[l_idx] * dd;
        }
        abel2 += T_a[3] * (ms[4] - ms[5]);
        if (lhs != abel1 || lhs != abel2) fail_msg("mod1_abel_identity_mismatch");
        if (lhs < (-beta_a[0]) * g1) fail_msg("mod1_dominance_violated");
        checks++;
    }

    for (j = 0; j < 6; j++) {
        ms9[j] = int_mul_chain(9, 2 * (j + 1)) * int_mul_chain(10, 12 - 2 * (j + 1));
        lhs_c += beta_c[j] * (Q12 - ms9[j]);
    }
    bound_c = (-beta_c[0]) * (ms9[0] - ms9[1]);
    if (lhs_c >= bound_c) fail_msg("mod1_noncone_separation_missing");

    printf("MOD1_PASS checks=%d T_cone=%lld,%lld,%lld,%lld noncone_gap=%lld\n",
           checks,
           (long long)T_a[0], (long long)T_a[1], (long long)T_a[2], (long long)T_a[3],
           (long long)(bound_c - lhs_c));
}

static void mod2_general_k_combining(int neg_mode) {
    int64_t Q = 10;
    int64_t Q2 = Q * Q;
    int xy_checks = 0, comb_checks = 0;
    int64_t a, b, xi, m, r;
    int64_t Q_k1 = 6, Q2_1 = 36, Q4_1 = 1296;
    int64_t Q_k2 = 3, Q2_2 = 9, Q4_2 = 81;

    for (a = 0; a < Q; a++) {
        for (b = 0; b < Q; b++) {
            int64_t rr = a * b;
            int64_t X = a * (Q2 - b * b);
            int64_t Y = b * (Q2 - a * a);
            if ((a + b) * (Q2 - rr) != X + Y) fail_msg("mod2_xy_plus_failed");
            if ((a - b) * (Q2 + rr) != X - Y) fail_msg("mod2_xy_minus_failed");
            xy_checks++;
        }
    }

    for (a = 0; a < Q_k1; a++) {
        for (b = 0; b < Q_k1; b++) {
            int64_t rr = a * b;
            int64_t X = a * (Q2_1 - b * b);
            int64_t Y = b * (Q2_1 - a * a);
            int64_t num_l = (Q2_1 - rr) * (X + Y) * (X + Y) + (Q2_1 + rr) * (X - Y) * (X - Y);
            int64_t den_l = int_mul_chain(Q4_1 - rr * rr, 3);
            int64_t lhs_i = 2 * int_mul_chain(Q_k1, 10) * num_l;
            int64_t rhs_i = den_l * (4 * X * X + Q4_1 * b * b);
            if (neg_mode == 2 && a == 4 && b == 4) lhs_i = rhs_i - 1;
            if (lhs_i < rhs_i) fail_msg("mod2_combining_k1_failed");
            comb_checks++;
        }
    }

    for (a = 0; a < Q_k2; a++) {
        for (b = 0; b < Q_k2; b++) {
            int64_t rr = a * b;
            int64_t X = a * (Q2_2 - b * b);
            int64_t Y = b * (Q2_2 - a * a);
            int64_t num_l = (Q2_2 - rr) * int_mul_chain(X + Y, 4) + (Q2_2 + rr) * int_mul_chain(X - Y, 4);
            int64_t den_l = int_mul_chain(Q4_2 - rr * rr, 5);
            int64_t lhs_i = 2 * int_mul_chain(Q_k2, 18) * num_l;
            int64_t rhs_i = den_l * (4 * int_mul_chain(X, 4) + int_mul_chain(Q_k2, 8) * int_mul_chain(b, 4));
            if (lhs_i < rhs_i) fail_msg("mod2_combining_k2_failed");
            comb_checks++;
        }
    }

    for (xi = 0; xi <= 10; xi++) {
        int64_t val = 4 * 100 + xi * (10 + xi);
        if (val > 40 * (10 + xi)) fail_msg("mod2_cs_upper_failed");
        if (val - 30 * (10 + xi) != (10 - xi) * (10 - xi)) fail_msg("mod2_cs_min3_failed");
    }
    for (m = 0; m <= 5; m++) {
        for (r = 0; r <= 4; r++) {
            if (int_mul_chain(25 - r * r, (int)m) * (25 + m * r * r) > int_mul_chain(25, (int)m + 1)) {
                fail_msg("mod2_bernoulli_failed");
            }
        }
    }

    printf("MOD2_PASS xy_checks=%d comb_checks=%d\n", xy_checks, comb_checks);
}

static void mod3_equal_m1_higher_order(int neg_mode) {
    int64_t beta_j2[5] = {0, -15, 9, 4, 2};
    int64_t Q = 10;
    int64_t Q10 = int_mul_chain(10, 10);
    int checks = 0;
    int p, j, i;
    int64_t u3 = 2, g1 = 3, g_scaled = 4 * 3, u3_chain = 1;

    if (beta_j2[0] != 0 || (beta_j2[0] + beta_j2[1] + beta_j2[2] + beta_j2[3] + beta_j2[4]) != 0 || beta_j2[1] >= 0) {
        fail_msg("mod3_beta_j2_setup_failed");
    }
    for (p = 0; p <= 10; p++) {
        int64_t ms[5];
        int64_t lhs = 0, g2, rhs;
        for (j = 0; j < 5; j++) {
            ms[j] = int_mul_chain(p, 2 * (j + 1)) * int_mul_chain(Q, 10 - 2 * (j + 1));
            lhs += beta_j2[j] * (Q10 - ms[j]);
        }
        g2 = ms[1] - ms[2];
        rhs = (-beta_j2[1]) * g2;
        if (neg_mode == 3 && p == 5) lhs = rhs - 1;
        if (lhs < rhs) fail_msg("mod3_higher_order_dom_failed");
        checks++;
    }
    for (i = 2; i <= 8; i++) {
        u3_chain *= u3;
        g_scaled = u3 * g_scaled + u3_chain * g1;
        if (g_scaled < (int64_t)i * u3_chain * g1) fail_msg("mod3_icopy_rec_failed");
    }
    printf("MOD3_PASS checks=%d final_g_scaled=%lld\n", checks, (long long)g_scaled);
}

static void mod4_prop_price_and_entropy(int neg_mode) {
    int checks = 0;
    int64_t r, j;
    int64_t D = 2520, s_direct = 0, s_alt = 0;

    for (r = 2; r < 30; r++) {
        int64_t lhs = (3 * (r + 1) - 1) * (r * (r + 1));
        int64_t rhs = (3 * r - 1) * ((r + 1) * (r + 2));
        if (lhs >= rhs) fail_msg("mod4_prop_price_mono_failed");
        checks++;
    }
    if (25 * 6 >= 5 * 31 || 31 * 100 != 124 * 25 || 31 * 100 >= 127 * 25) {
        fail_msg("mod4_r2_margin_failed");
    }
    for (j = 1; j <= 5; j++) {
        s_direct += D / (2 * j * (2 * j - 1));
        s_alt += (D / (2 * j - 1)) - (D / (2 * j));
    }
    if (neg_mode == 4) s_direct += 1;
    if (s_direct != s_alt) fail_msg("mod4_entropy_telescoping_failed");
    if (1000 * s_direct >= 694 * D) fail_msg("mod4_entropy_ln2_bound_failed");

    printf("MOD4_PASS checks=%d ent5_num=%lld ent5_den=%lld\n",
           checks, (long long)s_direct, (long long)D);
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0 &&
        argv[2][0] >= '1' && argv[2][0] <= '4' && argv[2][1] == '\0') {
        neg_mode = argv[2][0] - '0';
    } else if (argc != 1) {
        fprintf(stderr, "USAGE_ERROR: expected no arguments or '--negative {1|2|3|4}'\n");
        return 2;
    }
    mod1_abel_convex_cone(neg_mode);
    mod2_general_k_combining(neg_mode);
    mod3_equal_m1_higher_order(neg_mode);
    mod4_prop_price_and_entropy(neg_mode);
    printf("ALL_PASS_BMS_PRICE_CONE\n");
    return 0;
}
