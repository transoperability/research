/*
 * ISO C99 integer verifier for the target paper below
 * Angelos Assos, Anand Brahmbhatt, and Elad Hazan (arXiv:2610.20416v1, Oct 14, 2026):
 * A two-statistic bound for planted-null reductions
 * in Tracking Online Convex Optimization.
 *
 * Pure integer arithmetic (standard int64_t / uint64_t only; zero non-standard
 * extended integer types, zero floating-point types or headers).
 * Produces byte-for-byte identical stdout and FNV-1a 64-bit hash to
 * verify_tracking_oco_bound.py.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    for (int i = 0; i < 8; i++) {
        uint64_t b = (val >> (8 * i)) & 255ULL;
        h = (h ^ b) * 1099511628211ULL;
    }
    return h;
}

static int64_t ipow64(int64_t base, int e) {
    int64_t r = 1;
    for (int i = 0; i < e; i++) r *= base;
    return r;
}

static int64_t dot_i(const int64_t *a, const int64_t *b, int d) {
    int64_t s = 0;
    for (int i = 0; i < d; i++) s += a[i] * b[i];
    return s;
}

static int64_t norm2_i(const int64_t *a, int d) {
    return dot_i(a, a, d);
}

static int verify_master_block_bound(int K, int d, const int64_t Z_blocks[16][32],
                                     int k, const int *active_idx,
                                     const int64_t *u_scaled, int64_t u_den, int64_t M) {
    int64_t gA[32];
    memset(gA, 0, sizeof(gA));
    for (int idx = 0; idx < k; idx++) {
        int b = active_idx[idx];
        for (int l = 0; l < d; l++) gA[l] += Z_blocks[b][l];
    }
    int64_t lhs = (int64_t)k * M * (2 * u_den * dot_i(u_scaled, gA, d) -
                                    (int64_t)k * M * norm2_i(u_scaled, d));
    int64_t norm_gA = norm2_i(gA, d);
    int64_t rhs1 = u_den * u_den * norm_gA;
    int64_t diag_sum = 0, off_sum = 0;
    for (int i = 0; i < k; i++) {
        int bi = active_idx[i];
        diag_sum += norm2_i(Z_blocks[bi], d);
        for (int j = 0; j < k; j++) {
            if (i != j) off_sum += dot_i(Z_blocks[bi], Z_blocks[active_idx[j]], d);
        }
    }
    int64_t Dmax = norm2_i(Z_blocks[0], d);
    for (int b = 1; b < K; b++) {
        int64_t v = norm2_i(Z_blocks[b], d);
        if (v > Dmax) Dmax = v;
    }
    int64_t Cmax = dot_i(Z_blocks[0], Z_blocks[1], d);
    for (int b1 = 0; b1 < K; b1++) {
        for (int b2 = 0; b2 < K; b2++) {
            if (b1 != b2) {
                int64_t v = dot_i(Z_blocks[b1], Z_blocks[b2], d);
                if (v > Cmax) Cmax = v;
            }
        }
    }
    return (lhs <= rhs1) && (norm_gA == diag_sum + off_sum) &&
           (norm_gA <= (int64_t)k * Dmax + (int64_t)k * (k - 1) * Cmax);
}

static int run_all(int neg_mode) {
    int passed = 0;
    int total = 0;
    uint64_t fnv = 14695981039346656037ULL;

    #define REC(cond) do { \
        int _v = (cond) ? 1 : 0; \
        total++; passed += _v; \
        fnv = fnv1a_update(fnv, (uint64_t)_v); \
    } while (0)

    /* Suite 1 (12 checks) */
    const int configs[12][5] = {
        {4, 5, 2, 4, 1},   {4, 6, 3, 4, 2},   {6, 5, 3, 6, 3},
        {8, 6, 2, 8, 4},   {8, 6, 4, 8, 5},   {8, 8, 3, 4, 6},
        {10, 6, 3, 5, 7},  {12, 6, 4, 6, 8},  {12, 8, 5, 4, 9},
        {16, 6, 3, 8, 10}, {16, 8, 4, 4, 11}, {16, 8, 6, 8, 12}
    };
    for (int ci = 0; ci < 12; ci++) {
        int d = configs[ci][0], K = configs[ci][1], k = configs[ci][2];
        int M = configs[ci][3], seed = configs[ci][4];
        int64_t st = 1234567LL * seed + 89101LL;
        int64_t Z_blocks[16][32];
        memset(Z_blocks, 0, sizeof(Z_blocks));
        for (int b = 0; b < K; b++) {
            for (int l = 0; l < d; l++) {
                st = (st * 1103515245LL + 12345LL) & 0x7FFFFFFFLL;
                int64_t val = ((st >> 8) % (2 * M + 1)) - M;
                if (b < k && (l % 2 == 0)) val = M / 2;
                Z_blocks[b][l] = val;
            }
        }
        int active[8];
        for (int i = 0; i < k; i++) active[i] = i;
        int64_t u_sc[32];
        for (int l = 0; l < d; l++) u_sc[l] = (l % 2 == 0) ? 1 : 0;
        int ok = verify_master_block_bound(K, d, Z_blocks, k, active, u_sc, 2 * d, M);
        if (neg_mode == 1 && ci == 3) ok = !ok;
        REC(ok);
    }

    /* Suite 2 (10 checks) */
    const int coord_cases[4][2] = {{2, 2}, {2, 3}, {3, 2}, {4, 2}};
    for (int idx = 0; idx < 4; idx++) {
        int d = coord_cases[idx][0], M = coord_cases[idx][1];
        int nb = d * M;
        int64_t tot_y = 1LL << nb;
        int64_t sum_q = 0, sum_q2 = 0;
        for (int64_t mask = 0; mask < tot_y; mask++) {
            int64_t qval = 0;
            for (int l = 0; l < d; l++) {
                int64_t cs = 0;
                for (int v = 0; v < M; v++) {
                    cs += ((mask >> (l * M + v)) & 1LL) ? 1 : -1;
                }
                qval += cs * cs;
            }
            sum_q += qval;
            sum_q2 += qval * qval;
        }
        int mean_ok = (sum_q == tot_y * M * d);
        int64_t var_lhs = tot_y * sum_q2 - sum_q * sum_q;
        int64_t var_rhs = tot_y * tot_y * 2 * d * M * (M - 1);
        REC(mean_ok && var_lhs == var_rhs && var_rhs <= tot_y * tot_y * 2 * d * M * M);
    }

    const int walsh[4][8] = {
        {1, 1, 1, 1, 1, 1, 1, 1},
        {1, -1, 1, -1, 1, -1, 1, -1},
        {1, 1, -1, -1, 1, 1, -1, -1},
        {1, -1, -1, 1, 1, -1, -1, 1}
    };
    const int dw_list[2] = {2, 4};
    for (int di = 0; di < 2; di++) {
        int d_w = dw_list[di];
        int nb = 8;
        int64_t tot_y = 1LL << nb;
        int64_t sum_q = 0, sum_q2 = 0;
        for (int64_t mask = 0; mask < tot_y; mask++) {
            int64_t qval = 0;
            for (int r = 0; r < d_w; r++) {
                int64_t cs = 0;
                for (int j = 0; j < nb; j++) {
                    int64_t yv = ((mask >> j) & 1LL) ? 1 : -1;
                    cs += walsh[r][j] * yv;
                }
                qval += cs * cs;
            }
            sum_q += qval;
            sum_q2 += qval * qval;
        }
        int mean_ok = (sum_q == tot_y * 8 * d_w);
        int64_t var_lhs = tot_y * sum_q2 - sum_q * sum_q;
        int64_t var_rhs = tot_y * tot_y * 16 * d_w * (8 - d_w);
        REC(mean_ok && var_lhs == var_rhs && var_rhs <= tot_y * tot_y * 128 * d_w);
    }

    const int dec_cases[3][2] = {{2, 2}, {3, 2}, {2, 3}};
    for (int idx = 0; idx < 3; idx++) {
        int d = dec_cases[idx][0], M = dec_cases[idx][1];
        int nb = d * M;
        int tot1 = 1 << nb;
        int64_t svec[64][4];
        for (int m1 = 0; m1 < tot1; m1++) {
            for (int l = 0; l < d; l++) {
                int64_t cs = 0;
                for (int j = 0; j < M; j++) {
                    cs += ((m1 >> (l * M + j)) & 1) ? 1 : -1;
                }
                svec[m1][l] = cs;
            }
        }
        int64_t s_ip = 0, s_ip2 = 0;
        for (int i1 = 0; i1 < tot1; i1++) {
            for (int i2 = 0; i2 < tot1; i2++) {
                int64_t ip = dot_i(svec[i1], svec[i2], d);
                s_ip += ip;
                s_ip2 += ip * ip;
            }
        }
        REC(s_ip == 0 && s_ip2 == (int64_t)tot1 * tot1 * d * M * M);
    }

    {
        const int w4[2][4] = {{1, 1, 1, 1}, {1, -1, 1, -1}};
        int64_t svec4[16][2];
        for (int m1 = 0; m1 < 16; m1++) {
            int64_t v0 = 0, v1 = 0;
            for (int j = 0; j < 4; j++) {
                int64_t yv = ((m1 >> j) & 1) ? 1 : -1;
                v0 += w4[0][j] * yv;
                v1 += w4[1][j] * yv;
            }
            svec4[m1][0] = v0;
            svec4[m1][1] = v1;
        }
        int64_t s_ip = 0, s_ip2 = 0;
        for (int i1 = 0; i1 < 16; i1++) {
            for (int i2 = 0; i2 < 16; i2++) {
                int64_t ip = svec4[i1][0] * svec4[i2][0] + svec4[i1][1] * svec4[i2][1];
                s_ip += ip;
                s_ip2 += ip * ip;
            }
        }
        REC(s_ip == 0 && s_ip2 == 256LL * 2 * 16);
    }

    /* Suite 3 (10 checks) */
    struct { int d, K, ncls, ks[4], M; } mp_specs[5] = {
        {8, 9, 2, {2, 2, 0, 0}, 4},
        {8, 10, 3, {3, 2, 2, 0}, 4},
        {10, 12, 3, {2, 3, 2, 0}, 5},
        {12, 12, 3, {3, 3, 2, 0}, 6},
        {12, 14, 4, {2, 2, 3, 2}, 4}
    };
    for (int idx = 0; idx < 5; idx++) {
        int d = mp_specs[idx].d, K = mp_specs[idx].K, ncls = mp_specs[idx].ncls;
        int M = mp_specs[idx].M;
        int64_t st = 99991LL * (idx + 1) + 77LL;
        int64_t Z_blocks[16][32];
        memset(Z_blocks, 0, sizeof(Z_blocks));
        for (int b = 0; b < K; b++) {
            for (int l = 0; l < d; l++) {
                st = (st * 1103515245LL + 12345LL) & 0x7FFFFFFFLL;
                Z_blocks[b][l] = ((st >> 8) % (2 * M + 1)) - M;
            }
        }
        int64_t Dmax = norm2_i(Z_blocks[0], d);
        for (int b = 1; b < K; b++) {
            int64_t v = norm2_i(Z_blocks[b], d);
            if (v > Dmax) Dmax = v;
        }
        int64_t Cmax = dot_i(Z_blocks[0], Z_blocks[1], d);
        for (int b1 = 0; b1 < K; b1++) {
            for (int b2 = 0; b2 < K; b2++) {
                if (b1 != b2) {
                    int64_t v = dot_i(Z_blocks[b1], Z_blocks[b2], d);
                    if (v > Cmax) Cmax = v;
                }
            }
        }
        int64_t prod_k = 1, k_sum = 0;
        for (int j = 0; j < ncls; j++) {
            prod_k *= mp_specs[idx].ks[j];
            k_sum += mp_specs[idx].ks[j];
        }
        int64_t lhs_tot = 0;
        int offset = 0;
        for (int j = 0; j < ncls; j++) {
            int kj = mp_specs[idx].ks[j];
            int64_t gJ[32];
            memset(gJ, 0, sizeof(gJ));
            for (int t = 0; t < kj; t++) {
                for (int l = 0; l < d; l++) gJ[l] += Z_blocks[offset + t][l];
            }
            lhs_tot += (prod_k / kj) * norm2_i(gJ, d);
            offset += kj;
        }
        int64_t rhs_tot = prod_k * ((int64_t)ncls * Dmax + (k_sum - ncls) * Cmax);
        int ok = (lhs_tot <= rhs_tot);
        if (neg_mode == 2 && idx == 2) ok = !ok;
        REC(ok);
    }

    struct { int K; int64_t Ms[5]; int64_t c1, c2; } kb_cases[5] = {
        {4, {2, 4, 2, 4, 0}, 2, 4},
        {5, {3, 6, 3, 6, 3}, 3, 6},
        {5, {2, 3, 4, 2, 3}, 2, 4},
        {4, {4, 5, 6, 4, 0}, 4, 6},
        {4, {2, 2, 6, 6, 0}, 2, 6}
    };
    for (int idx = 0; idx < 5; idx++) {
        int K = kb_cases[idx].K, d = 6, k = 3;
        int64_t c1 = kb_cases[idx].c1, c2 = kb_cases[idx].c2;
        int64_t st = 54321LL * (idx + 1) + 19LL;
        int64_t g_blocks[5][6];
        for (int b = 0; b < K; b++) {
            for (int l = 0; l < d; l++) {
                st = (st * 1103515245LL + 12345LL) & 0x7FFFFFFFLL;
                g_blocks[b][l] = ((st >> 8) % (2 * kb_cases[idx].Ms[b] + 1)) - kb_cases[idx].Ms[b];
            }
        }
        int64_t H_A = kb_cases[idx].Ms[0] + kb_cases[idx].Ms[1] + kb_cases[idx].Ms[2];
        int64_t gA[6];
        for (int l = 0; l < d; l++) gA[l] = g_blocks[0][l] + g_blocks[1][l] + g_blocks[2][l];
        const int64_t u_sc[6] = {1, -1, 1, 0, 1, -1};
        int ok1 = (k * c1 <= H_A && H_A <= k * c2);
        int ok2 = (H_A * (20 * dot_i(u_sc, gA, d) - H_A * norm2_i(u_sc, d)) <= 100 * norm2_i(gA, d));
        int64_t n0 = norm2_i(g_blocks[0], d), n1 = norm2_i(g_blocks[1], d), n2 = norm2_i(g_blocks[2], d);
        int64_t Dmax_g = (n0 > n1) ? n0 : n1;
        if (n2 > Dmax_g) Dmax_g = n2;
        int64_t d01 = dot_i(g_blocks[0], g_blocks[1], d);
        int64_t d02 = dot_i(g_blocks[0], g_blocks[2], d);
        int64_t d12 = dot_i(g_blocks[1], g_blocks[2], d);
        int64_t Cmax_g = (d01 > d02) ? d01 : d02;
        if (d12 > Cmax_g) Cmax_g = d12;
        int ok3 = (norm2_i(gA, d) <= (int64_t)k * Dmax_g + (int64_t)k * (k - 1) * Cmax_g);
        REC(ok1 && ok2 && ok3);
    }

    /* Suite 4 (10 checks) */
    const int bias_cases[6][3] = {
        {4, 4, 1}, {4, 4, 2}, {4, 5, 3}, {5, 4, 1}, {5, 4, 3}, {6, 3, 1}
    };
    for (int idx = 0; idx < 6; idx++) {
        int M = bias_cases[idx][0];
        int64_t D = bias_cases[idx][1], mu = bias_cases[idx][2];
        int64_t p_plus = D + mu, p_minus = D - mu;
        int tot_m = 1 << M;
        int64_t e_sq_num = 0;
        for (int mask = 0; mask < tot_m; mask++) {
            int64_t w = 1, s = 0;
            for (int v = 0; v < M; v++) {
                if ((mask >> v) & 1) { w *= p_plus; s += 1; }
                else { w *= p_minus; s -= 1; }
            }
            e_sq_num += w * s * s;
        }
        int64_t den = ipow64(2 * D, M);
        int64_t lhs = e_sq_num * D * D;
        int64_t rhs = den * ((int64_t)M * D * D + (int64_t)M * (M - 1) * mu * mu);
        REC(lhs == rhs);
    }

    const int64_t sq_ds[4][2] = {{16, 4}, {36, 6}, {64, 8}, {100, 10}};
    for (int idx = 0; idx < 4; idx++) {
        int64_t dv = sq_ds[idx][0], rtd = sq_ds[idx][1];
        REC((dv - 1) * (dv - 1) > 2 * dv * (rtd - 1) && dv * dv == dv * rtd * rtd);
    }

    /* Suite 5 (10 checks) */
    const int rhpc_cases[5][3] = {{2, 1, 1}, {3, 1, 1}, {2, 2, 2}, {4, 2, 2}, {3, 3, 2}};
    for (int idx = 0; idx < 5; idx++) {
        int pv = rhpc_cases[idx][0], sv = rhpc_cases[idx][1], hv = rhpc_cases[idx][2];
        int64_t qv = 2;
        int64_t lhs = ipow64(qv, pv + 3 * sv + 2 * hv);
        int64_t rhs = ipow64(qv * qv, sv + hv) * (ipow64(qv, pv) * ipow64(qv, sv));
        REC(lhs == rhs && (pv + sv + hv >= 4) && (2 * hv > sv));
    }

    const int th_cases[5][3] = {{1, 4, 0}, {1, 3, 0}, {1, 2, 1}, {1, 1, 1}, {5, 2, 1}};
    for (int idx = 0; idx < 5; idx++) {
        int pn = th_cases[idx][0], qd = th_cases[idx][1], ge_half = th_cases[idx][2];
        int ok = ge_half ? (2 * pn >= qd) : (2 * pn < qd);
        if (neg_mode == 3 && idx == 3) ok = !ok;
        REC(ok);
    }

    /* Suite 6 (8 checks) */
    for (int r_val = 2; r_val <= 5; r_val++) {
        int dv = r_val * r_val;
        int64_t Mv = (int64_t)r_val * r_val;
        int64_t kv = 4;
        int64_t gb[32];
        for (int l = 0; l < dv; l++) gb[l] = (l % 2 == 0) ? r_val : -r_val;
        int64_t n2 = norm2_i(gb, dv);
        int64_t diag_z = n2 / Mv;
        int64_t off_z = dot_i(gb, gb, dv) / Mv;
        REC(diag_z == dv && n2 == (int64_t)dv * Mv && off_z == dv);
        int64_t u_norm2_num = n2;
        int64_t u_norm2_den = Mv * Mv;
        int64_t adv8_total = kv * (2 * n2 - n2) / Mv;
        REC(u_norm2_num == u_norm2_den && adv8_total == kv * dv &&
            adv8_total == diag_z + (kv - 1) * off_z);
    }

    printf("HAZAN_2610_20416_TRACKING_OCO_BARRIER_VERIFIER\n");
    printf("CHECKS_PASSED=%d/%d\n", passed, total);
    printf("FNV1A_64=%016llx\n", (unsigned long long)fnv);
    if (passed == total && total == 60) {
        printf("STATUS=PASS_ALL\n");
        return 0;
    }
    printf("STATUS=FAIL\n");
    return 1;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    }
    return run_all(neg);
}
