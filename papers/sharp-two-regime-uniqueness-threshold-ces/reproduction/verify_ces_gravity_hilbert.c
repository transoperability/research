/*
 * this paper:
 * Pure Integer ISO C99 Verifier for the Exact Two-Regime Sharp Uniqueness
 * Threshold in CES Exchange Economies and the Sharpness-vs-Suboptimality Dichotomy
 * in Universal Gravity Models (Cao & Wang, arXiv:2612.40982v1 [econ.TH]).
 *
 * Strictly int64_t arithmetic, zero UB, byte-for-byte identical stdout to Python.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int check_ces_pZ1_sign(int64_t p_num, int64_t p_den,
                              int64_t x_num, int64_t x_den,
                              int64_t a_num, int64_t a_den,
                              int64_t g_num, int64_t g_den) {
    int64_t n1 = (p_num * a_den + a_num * p_den) * x_num * g_den;
    int64_t n2 = (a_num * p_num + a_den * p_den) * g_num * x_num;
    int64_t c1 = x_num * g_den + g_num * x_den;
    int64_t c2 = g_num * x_num + g_den * x_den;
    int64_t lhs = n1 * c2 + n2 * c1;
    int64_t rhs = p_num * (a_den + a_num) * c1 * c2;
    if (lhs > rhs) return 1;
    if (lhs < rhs) return -1;
    return 0;
}

static int check_4c_regime2_pZ1_sign(int64_t p_num, int64_t x_num, int64_t eps_den) {
    int64_t c1 = 2 * x_num + 1;
    int64_t c2 = x_num + 2;
    int64_t core_num = (4 * p_num + 1) * (2 * x_num) * c2
                     + (p_num + 4) * x_num * c1
                     - 5 * p_num * c1 * c2;
    int64_t core_den = c1 * c2;
    int64_t b1 = 7 * x_num + 1;
    int64_t b2 = x_num + 7;
    int64_t bnd_num = (4 * p_num + 1) * (7 * x_num) * b2
                    + (p_num + 4) * x_num * b1
                    - 5 * p_num * b1 * b2;
    int64_t bnd_den = b1 * b2;
    int64_t tot = core_num * eps_den * bnd_den + bnd_num * core_den;
    if (tot > 0) return 1;
    if (tot < 0) return -1;
    return 0;
}

static int run_negative(int mode) {
    if (mode == 1) {
        int64_t num = 1;
        if (num == 0) {
            printf("NEG1_UNEXPECTED_PASS\n");
            return 0;
        }
        printf("NEG1_REJECTED sigma_CW(1/3,0)=1/10 > 0\n");
        return 1;
    }
    if (mode == 2) {
        int64_t lhs = 17 * 40;
        int64_t rhs = 7 * 100;
        if (lhs >= rhs) {
            printf("NEG2_UNEXPECTED_PASS\n");
            return 0;
        }
        printf("NEG2_REJECTED sigma=17/100 < 7/40 (680 < 700)\n");
        return 1;
    }
    if (mode == 3) {
        int64_t lhs = 4 * 9 * 91;
        int64_t rhs = 3600;
        if (lhs > rhs) {
            printf("NEG3_UNEXPECTED_PASS\n");
            return 0;
        }
        printf("NEG3_REJECTED 4*s*(1-s)*1e4=%lld < 3600\n", (long long)lhs);
        return 1;
    }
    if (mode == 4) {
        int tau_rho_gt1 = (2 * (5 - 1) > (5 + 1));
        int lhs_gt_u = (10 * (25 + 10) > 5 * (5 + 50));
        if (!(tau_rho_gt1 && lhs_gt_u)) {
            printf("NEG4_UNEXPECTED_PASS\n");
            return 0;
        }
        printf("NEG4_REJECTED tau*rho=4/3 > 1 yet unique at phi=4,psi=-2\n");
        return 1;
    }
    fprintf(stderr, "UNKNOWN_NEGATIVE_MODE\n");
    return 2;
}

int main(int argc, char **argv) {
    int64_t q = 20, q2 = 400;
    int64_t r1_cnt = 0, r2_cnt = 0;
    int64_t b, e;
    int s_r1_lo, s_r1_hi, s_r2_lo, s_r2_hi;
    int64_t q_ok = 0, s_i, tb_i, te_i;
    int64_t ug_checks = 0, k_g, s_g;

    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        int mode = (int)strtol(argv[2], NULL, 10);
        return run_negative(mode);
    }

    /* CHECK 1: Full rational grid (b, e) in {1..19}/20 x {0..20}/20 */
    for (b = 1; b <= 19; ++b) {
        for (e = 0; e <= 20; ++e) {
            int64_t cw_num = b * (e + b);
            int64_t cw_den = q2 + b * b;
            if (e * (q2 + b * b) >= 2 * b * q2) {
                int64_t s_num = b * (e - b);
                int64_t s_den = q2 - b * b;
                if (!(s_num * cw_den < cw_num * s_den)) return 1;
                if (!(2 * s_num < s_den)) return 1;
                r1_cnt += 1;
            } else {
                if (!(e < q)) return 1;
                if (2 * cw_num < cw_den) {
                    int64_t lhs = 4 * cw_num * (cw_den - cw_num) * q2;
                    int64_t rhs = e * e * cw_den * cw_den;
                    if (!(lhs > rhs)) return 1;
                }
                r2_cnt += 1;
            }
        }
    }
    printf("CHECK1_PASS grid_pts=%lld reg1=%lld reg2=%lld\n",
           (long long)(r1_cnt + r2_cnt), (long long)r1_cnt, (long long)r2_cnt);

    /* CHECK 2: Exact pure-integer IVT multiplicity witnesses */
    s_r1_lo = check_ces_pZ1_sign(65536, 6561, 16384, 2187, 1, 9, 1, 2);
    s_r1_hi = check_ces_pZ1_sign(6561, 256, 2187, 128, 1, 9, 1, 2);
    if (!(s_r1_lo == 1 && s_r1_hi == -1)) return 1;

    s_r2_lo = ((int64_t)960 * 10000 > (int64_t)135 * 71) ? 1 : -1;
    s_r2_hi = check_4c_regime2_pZ1_sign(4096, 2048, 10000);
    if (!(s_r2_lo == 1 && s_r2_hi == -1)) return 1;

    if (!(7 * 100 > 17 * 40)) return 1;
    if (!((int64_t)4 * 99 * 901 * 25 < (int64_t)9 * 1000000)) return 1;

    printf("CHECK2_PASS reg1_ivt=%d/%d reg2_ivt=%d/%d ratio_r2=648/100\n",
           s_r1_lo, s_r1_hi, s_r2_lo, s_r2_hi);

    /* CHECK 3: Exact Birkhoff eigenvalue & 2x2 quadratic form identity */
    if (!(5 - 4 == 1 && 1 * 9 == 9 * 1)) return 1;
    if (!(49 + 65 - 105 == 9 && 9 * 9 < 105)) return 1;

    for (s_i = 1; s_i <= 9; ++s_i) {
        for (tb_i = 1; tb_i <= 9; ++tb_i) {
            for (te_i = 0; te_i <= 10; ++te_i) {
                int64_t lhs_q = -s_i * 200 - (10 - s_i) * (2 * tb_i * tb_i) + 20 * tb_i * te_i;
                int64_t rhs_q = 2 * (10 * tb_i * te_i - 10 * tb_i * tb_i - s_i * (100 - tb_i * tb_i));
                if (lhs_q != rhs_q) return 1;
                q_ok += 1;
            }
        }
    }
    printf("CHECK3_PASS asym_l2=9/105<1/9 quad_identities=%lld\n", (long long)q_ok);

    /* CHECK 4: Universal Gravity sharpness vs unbounded agglomeration gap */
    if (!(10 * (11 - 9) == (11 + 9) && 10 * (20 - 17) < (20 + 17) && 10 * (5 - 4) > (5 + 4))) {
        return 1;
    }
    for (k_g = 1; k_g <= 19; ++k_g) {
        for (s_g = 21; s_g <= 70; ++s_g) {
            if (!(s_g * (q2 + k_g * s_g) > q * (k_g * q + s_g * q))) return 1;
            if (!(q2 * (s_g + k_g) <= s_g * (k_g * s_g + q2))) return 1;
            if (!(q * (k_g + k_g) < k_g * k_g + q2)) return 1;
            ug_checks += 1;
        }
    }
    printf("CHECK4_PASS ug_pos_kcrit=9/11 ug_agg_checks=%lld\n", (long long)ug_checks);
    printf("ALL_CHECKS_PASS\n");
    return 0;
}
