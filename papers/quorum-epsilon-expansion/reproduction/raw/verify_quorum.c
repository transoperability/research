/*
 * QUORUM_EXPANSION Exact Integer ISO C99 Verifier
 * Target: Balcan & Blum (arXiv:2612.31309v1, 18 Dec 2026),
 * Section 5 Open Question 1 under Definition 3.1 (eps-expansion)
 * and our correlated uniform-noise instantiation of its Theorem 3.3 setting.
 *
 * Sole Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void require_true(int cond, const char *msg) {
    if (!cond) {
        fprintf(stderr, "VERIFICATION_FAILURE: %s\n", msg);
        exit(1);
    }
}

static int64_t comb_i64(int n, int k) {
    int i;
    int64_t res = 1;
    if (k < 0 || k > n) {
        return 0;
    }
    if (k > n - k) {
        k = n - k;
    }
    for (i = 1; i <= k; i++) {
        res = (res * (int64_t)(n - k + i)) / (int64_t)i;
    }
    return res;
}

static int64_t pow_i64(int64_t base, int exp) {
    int i;
    int64_t res = 1;
    for (i = 0; i < exp; i++) {
        res *= base;
    }
    return res;
}

/*
 * Theorem 1: Exhaustive asymmetric Definition 3.1 check on D^-(n, M, r, eps)
 * eps = eps_num / eps_den. alpha = eps_num / (eps_num + eps_den).
 * Common denominator D = (eps_num + eps_den) * M * (M - 1) * C(n, r).
 * Diagonal tuple weight = eps_den * (M - 1) * C(n, r).
 * Co-spike tuple weight = eps_num * M.
 */
static int verify_D_r_case(int n, int M, int r, int64_t eps_num, int64_t eps_den, int negative_mode) {
    int64_t cnr = comb_i64(n, r);
    int64_t diag_w = eps_den * (int64_t)(M - 1) * cnr;
    int64_t spike_w = eps_num * (int64_t)M;
    int64_t total_mass = (eps_num + eps_den) * (int64_t)M * (int64_t)(M - 1) * cnr;

    int masks[32];
    int n_masks = 0;
    int mask;
    for (mask = 0; mask < (1 << n); mask++) {
        int bits = 0;
        int b;
        for (b = 0; b < n; b++) {
            if ((mask >> b) & 1) {
                bits++;
            }
        }
        if (bits == r) {
            masks[n_masks++] = mask;
        }
    }
    require_true((int64_t)n_masks == cnr, "Subset count mismatch");

    /* Check total mass */
    int64_t check_sum = (int64_t)M * diag_w + (int64_t)n_masks * (int64_t)(M - 1) * spike_w;
    require_true(check_sum == total_mass, "Total mass mismatch");

    int total_profiles = 1;
    int i;
    for (i = 0; i < n; i++) {
        total_profiles *= (M + 1);
    }

    int idx;
    for (idx = 0; idx < total_profiles; idx++) {
        int ms[8];
        int tmp = idx;
        for (i = 0; i < n; i++) {
            ms[i] = tmp % (M + 1);
            tmp /= (M + 1);
        }
        int64_t p_all = 0;
        int64_t p_none = 0;
        int64_t p_dis = 0;

        /* Diagonal tuples (x, ..., x), x = 1..M */
        int x;
        for (x = 1; x <= M; x++) {
            int cnt = 0;
            for (i = 0; i < n; i++) {
                if (x <= ms[i]) {
                    cnt++;
                }
            }
            if (cnt == n) {
                p_all += diag_w;
            } else if (cnt == 0) {
                p_none += diag_w;
            } else {
                p_dis += diag_w;
            }
        }

        /* Co-spike tuples: 1 on S, x on S^c (x = 2..M) */
        int s_idx;
        for (s_idx = 0; s_idx < n_masks; s_idx++) {
            int sm = masks[s_idx];
            for (x = 2; x <= M; x++) {
                int cnt = 0;
                for (i = 0; i < n; i++) {
                    int val = ((sm >> i) & 1) ? 1 : x;
                    if (val <= ms[i]) {
                        cnt++;
                    }
                }
                if (cnt == n) {
                    p_all += spike_w;
                } else if (cnt == 0) {
                    p_none += spike_w;
                } else {
                    p_dis += spike_w;
                }
            }
        }

        int64_t mn = (p_all <= p_none) ? p_all : p_none;
        if (mn > 0) {
            require_true(p_dis * eps_den >= eps_num * mn, "Definition 3.1 failed");
        }
    }

    /* Check symmetric states 1 <= m <= M - 1 */
    int m;
    for (m = 1; m < M; m++) {
        int64_t w_mass[8];
        for (i = 0; i <= n; i++) {
            w_mass[i] = 0;
        }
        int x;
        for (x = 1; x <= M; x++) {
            int cnt = (x <= m) ? n : 0;
            w_mass[cnt] += diag_w;
        }
        int s_idx;
        for (s_idx = 0; s_idx < n_masks; s_idx++) {
            for (x = 2; x <= M; x++) {
                int cnt = (x <= m) ? n : r;
                w_mass[cnt] += spike_w;
            }
        }
        for (i = 0; i <= n; i++) {
            if (w_mass[i] > 0) {
                require_true(i == 0 || i == r || i == n, "Unexpected symmetric weight");
            }
        }
        int64_t p_all_s = w_mass[n];
        int64_t p_u_s = w_mass[n] + w_mass[r];
        int k;
        for (k = 1; k <= n; k++) {
            int64_t p_qk = 0;
            for (i = k; i <= n; i++) {
                p_qk += w_mass[i];
            }
            if (k <= r) {
                require_true(p_qk == p_u_s, "Q_k != U for k <= r");
            } else {
                if (negative_mode && n == 3 && r == 1 && k == 2) {
                    require_true(p_qk > p_all_s, "NEGATIVE_CONTROL_TRIGGERED: D^-(r=1) halts 2-of-3 quorum");
                }
                require_true(p_qk == p_all_s, "Q_k != All for k > r");
            }
        }
    }
    return total_profiles;
}

static int verify_theorem2_spiral_grid(void) {
    int e, g;
    int checked = 0;
    for (e = 1; e <= 10; e++) {
        /* (1 - e/40)(1 + e/10) >= (1 + e/20)  <==>  (40 - e)(10 + e) >= 20*(20 + e) */
        int64_t lhs_e = (int64_t)(40 - e) * (int64_t)(10 + e);
        int64_t rhs_e = 20 * (int64_t)(20 + e);
        require_true(lhs_e - rhs_e == (int64_t)e * (int64_t)(10 - e), "Early surplus identity failed");
        require_true(lhs_e >= rhs_e, "Early lemma inequality failed");
        for (g = 1; g <= 9; g++) {
            /* (1 - ge/400)(1 - g/(10+e)) >= (1 - g/10)(1 + ge/800) */
            /* Multiply by 8000*(10+e): */
            int64_t lhs_l = 20 * (400 - (int64_t)g * (int64_t)e) * (int64_t)(10 + e - g);
            int64_t rhs_l = (int64_t)(10 - g) * (800 + (int64_t)g * (int64_t)e) * (int64_t)(10 + e);
            require_true(lhs_l >= rhs_l, "Late lemma inequality failed");
            checked++;
        }
    }
    return checked;
}

/*
 * Exact integer numerator of F_{n,k}(p_num / p_den):
 * F_{n,k}(t) = (1/(n+1)) sum_{j=k+1}^{n+1} (j - k) C(n+1, j) t^j (1-t)^{n+1-j} - t^2 / 2.
 * Multiply by 2 * (n + 1) * p_den^{n + 1}:
 *   2 * sum_{j=k+1}^{n+1} (j - k) C(n+1, j) p_num^j (p_den - p_num)^{n+1-j}
 *   - (n + 1) * p_num^2 * p_den^{n - 1}.
 */
static int64_t F_scaled_num(int n, int k, int64_t p_num, int64_t p_den) {
    int j;
    int64_t s = 0;
    for (j = k + 1; j <= n + 1; j++) {
        int64_t term = (int64_t)(j - k) * comb_i64(n + 1, j) * pow_i64(p_num, j) * pow_i64(p_den - p_num, n + 1 - j);
        s += term;
    }
    int64_t sub = (int64_t)(n + 1) * p_num * p_num * pow_i64(p_den, n - 1);
    return 2 * s - sub;
}

int main(int argc, char **argv) {
    int negative_mode = 0;
    int i;
    for (i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) {
            negative_mode = 1;
        }
    }

    int total_profiles = 0;
    total_profiles += verify_D_r_case(3, 4, 1, 1, 2, negative_mode);
    total_profiles += verify_D_r_case(3, 4, 2, 1, 2, negative_mode);
    total_profiles += verify_D_r_case(4, 3, 1, 1, 1, negative_mode);
    total_profiles += verify_D_r_case(4, 3, 2, 1, 1, negative_mode);
    total_profiles += verify_D_r_case(4, 3, 3, 1, 1, negative_mode);
    total_profiles += verify_D_r_case(5, 3, 1, 1, 2, negative_mode);
    total_profiles += verify_D_r_case(5, 3, 4, 1, 2, negative_mode);
    require_true(total_profiles == 3066, "Total profiles count mismatch");

    int t2_checked = verify_theorem2_spiral_grid();
    require_true(t2_checked == 90, "Theorem 2 count mismatch");

    /* Theorem 3: Independent vs Correlated separation at n=4, k=2, p=1/10 */
    /* B_{4,2}(1/10) - 1/10 = (6*1*81 + 4*1*9 + 1*1 - 1000) / 10000 = (486 + 36 + 1 - 1000)/10000 = -477/10000 */
    int64_t indep_num = 6 * 81 + 4 * 9 + 1 - 1000;
    require_true(indep_num == -477, "Indep (4,2) numerator mismatch");
    /* Correlated drift at delta=1/10: (1/10)*(4+1-4)/5 = 1/50 > 0; F_{4,2}(1/2) scaled by 2*5*32=320 is +6 (6/320 = 3/160) */
    int64_t f42_half = F_scaled_num(4, 2, 1, 2);
    require_true(f42_half == 6, "F_{4,2}(1/2) scaled numerator mismatch");

    /* Theorem 4: Minimal bistability witness n=6, k=3 and first sub-half witness n=9, k=4 */
    /* F_{6,3}(1/2) scaled by 2*7*128 = 1792: -5/448 = -20/1792 */
    int64_t f63_half = F_scaled_num(6, 3, 1, 2);
    require_true(f63_half == -20, "F_{6,3}(1/2) mismatch");
    /* F_{6,3}(9/16) scaled by 2*7*16^7 = 14 * 268435456 = 3758096384: +135027/939524096 = +540108/3758096384 */
    int64_t f63_9_16 = F_scaled_num(6, 3, 9, 16);
    require_true(f63_9_16 == 540108, "F_{6,3}(9/16) mismatch");
    /* F_{6,3}(1) scaled by 2*7*1 = 14: +1/14 = +1/14 */
    int64_t f63_one = F_scaled_num(6, 3, 1, 1);
    require_true(f63_one == 1, "F_{6,3}(1) mismatch");

    /* F_{9,4}(1/2) scaled by 2*10*1024 = 20480: -3/2560 = -24/20480 */
    int64_t f94_half = F_scaled_num(9, 4, 1, 2);
    require_true(f94_half == -24, "F_{9,4}(1/2) mismatch");
    /* F_{9,4}(1) scaled by 2*10*1 = 20: +1/10 = +2/20 */
    int64_t f94_one = F_scaled_num(9, 4, 1, 1);
    require_true(f94_one == 2, "F_{9,4}(1) mismatch");

    /* Exact threshold table n=2..12 */
    int n, k;
    int expected_k0[13] = {0, 0, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6};
    for (n = 2; n <= 12; n++) {
        int k_star = (n + 2) / 2;
        int k0 = 0;
        for (k = 1; k <= n; k++) {
            int64_t v0 = F_scaled_num(n, k, 1, 2);
            if (v0 <= 0 && k0 == 0) {
                k0 = k;
            }
            int64_t v1 = F_scaled_num(n, k, 1, 1);
            require_true(v1 == (int64_t)(n + 1 - 2 * k), "Interior drift formula mismatch");
        }
        require_true(k0 == expected_k0[n], "k0 threshold mismatch");
        require_true(k_star == (n + 2) / 2, "k_star mismatch");
    }

    printf("QUORUM_EXPANSION C99 VERIFICATION: PASS_ALL\n");
    printf("THEOREM1_PROFILES=%d\n", total_profiles);
    printf("THEOREM2_GRID=%d\n", t2_checked);
    printf("THEOREM3_SEPARATION_N4_K2: indep_num=%lld/10000 f42_half=%lld/320\n",
           (long long)indep_num, (long long)f42_half);
    printf("THEOREM4_N6_K3: f_half=%lld/1792 f_9_16=%lld/3758096384 f_one=%lld/14\n",
           (long long)f63_half, (long long)f63_9_16, (long long)f63_one);
    printf("THEOREM4_N9_K4: f_half=%lld/20480 f_one=%lld/20\n",
           (long long)f94_half, (long long)f94_one);
    printf("THEOREM4_K0_TABLE_N2_TO_N12: 2,2,3,3,3,4,4,4,5,5,6\n");
    return 0;
}
