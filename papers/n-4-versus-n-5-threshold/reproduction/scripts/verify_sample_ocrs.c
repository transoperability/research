/* Integer replay for single-sample single-item online contention resolution (arXiv:2611.08673).
   Suite 1: n <= 3 and n = 4 schemes (arrival order known).
   Suite 2: n = 4 threshold dual; n = 5 dual for acceptance sets fixed in advance only.
     The n = 5 bound for all online policies is in check_independent_ocrs.py (part D).
   Suite 3: general-n upper bounds.  Suite 4: threshold-deficit lemma (sampled points).
   Suite 5: lower-bound function on a 50 x 50 x 20 grid only; the continuous region is part G there.
   Suite 6: uniform and unequal instances for Algorithm 3. */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv_u64(uint64_t h, int64_t x) {
    uint64_t v = (uint64_t)x;
    int i;
    for (i = 0; i < 8; i++) {
        h = (h ^ (v & 255ULL)) * 1099511628211ULL;
        v >>= 8;
    }
    return h;
}

static int64_t py_floor_div(int64_t a, int64_t b) {
    int64_t q = a / b;
    int64_t r = a % b;
    if (r != 0 && ((r < 0) != (b < 0))) {
        q -= 1;
    }
    return q;
}

static int64_t trunc_div(int64_t a, int64_t b) {
    return a / b;
}

static void ex_neg_bounds(int64_t x_num, int64_t scale, int64_t *out_lo, int64_t *out_hi) {
    int64_t s_lo = scale;
    int64_t s_hi = scale;
    int64_t t_lo = scale;
    int64_t t_hi = scale;
    int k;
    int64_t rem_hi;
    for (k = 1; k <= 18; k++) {
        int64_t den = (int64_t)k * scale;
        int64_t nt_lo = (t_lo * x_num) / den;
        int64_t nt_hi = (t_hi * x_num + den - 1) / den;
        t_lo = nt_lo;
        t_hi = nt_hi;
        if ((k & 1) == 1) {
            s_lo -= t_hi;
            s_hi -= t_lo;
        } else {
            s_lo += t_lo;
            s_hi += t_hi;
        }
    }
    rem_hi = (t_hi * x_num + 19 * scale - 1) / (19 * scale);
    s_lo -= rem_hi;
    if (s_lo < 0) {
        s_lo = 0;
    }
    *out_lo = s_lo;
    *out_hi = s_hi;
}

static int64_t neg_ln_one_minus_hi(int64_t x_num, int64_t scale) {
    int64_t tot_hi = 0;
    int64_t pwr_hi = scale;
    int j;
    int64_t tail_den;
    for (j = 0; j < 30; j++) {
        tot_hi += (pwr_hi + (int64_t)j + 1) / ((int64_t)j + 2);
        pwr_hi = (pwr_hi * x_num + scale - 1) / scale;
    }
    tail_den = 32 * (scale - x_num);
    tot_hi += (pwr_hi * scale + tail_den - 1) / tail_den;
    return tot_hi;
}

static void imul_scaled_bounds(int64_t num, int64_t den, int k_times, int64_t scale,
                               int64_t *out_lo, int64_t *out_hi) {
    int64_t lo = scale;
    int64_t hi = scale;
    int i;
    for (i = 0; i < k_times; i++) {
        lo = (lo * num) / den;
        hi = (hi * num + den - 1) / den;
    }
    *out_lo = lo;
    *out_hi = hi;
}

typedef struct {
    int mask;
    int wt;
} Entry2;

static void n4_direct_eval(int64_t D, int64_t p1, int64_t p2, int64_t p3,
                           int corrupt_flag, int64_t out[4]) {
    int w000 = corrupt_flag ? 0 : 1;
    int lens[8] = {3, 2, 2, 3, 2, 4, 4, 3};
    Entry2 pol[8][4];
    int64_t ps[3];
    int s_mask, idx, i, j;

    pol[0][0].mask = 12; pol[0][0].wt = 2;
    pol[0][1].mask = 14; pol[0][1].wt = w000;
    pol[0][2].mask = 15; pol[0][2].wt = 5;

    pol[1][0].mask = 14; pol[1][0].wt = 4;
    pol[1][1].mask = 15; pol[1][1].wt = 4;

    pol[2][0].mask = 12; pol[2][0].wt = 4;
    pol[2][1].mask = 15; pol[2][1].wt = 4;

    pol[3][0].mask = 12; pol[3][0].wt = 2;
    pol[3][1].mask = 14; pol[3][1].wt = 3;
    pol[3][2].mask = 15; pol[3][2].wt = 3;

    pol[4][0].mask = 8;  pol[4][0].wt = 4;
    pol[4][1].mask = 15; pol[4][1].wt = 4;

    pol[5][0].mask = 8;  pol[5][0].wt = 2;
    pol[5][1].mask = 10; pol[5][1].wt = 2;
    pol[5][2].mask = 14; pol[5][2].wt = 1;
    pol[5][3].mask = 15; pol[5][3].wt = 3;

    pol[6][0].mask = 8;  pol[6][0].wt = 4;
    pol[6][1].mask = 13; pol[6][1].wt = 2;
    pol[6][2].mask = 14; pol[6][2].wt = 1;
    pol[6][3].mask = 15; pol[6][3].wt = 1;

    pol[7][0].mask = 8;  pol[7][0].wt = 4;
    pol[7][1].mask = 10; pol[7][1].wt = 2;
    pol[7][2].mask = 13; pol[7][2].wt = 2;

    ps[0] = p1; ps[1] = p2; ps[2] = p3;
    out[0] = 0; out[1] = 0; out[2] = 0; out[3] = 0;

    for (s_mask = 0; s_mask < 8; s_mask++) {
        int64_t prS = 1;
        for (j = 0; j < 3; j++) {
            if ((s_mask >> j) & 1) {
                prS *= ps[j];
            } else {
                prS *= (D - ps[j]);
            }
        }
        for (idx = 0; idx < lens[s_mask]; idx++) {
            int d_mask = pol[s_mask][idx].mask;
            int64_t wt = pol[s_mask][idx].wt;
            int64_t reach = 1;
            for (i = 0; i < 4; i++) {
                if ((d_mask >> i) & 1) {
                    out[i] += prS * wt * reach;
                    if (i < 3) {
                        reach *= (D - ps[i]);
                    }
                } else {
                    if (i < 3) {
                        reach *= D;
                    }
                }
            }
        }
    }
}

static int g_passed = 0;
static int g_total = 0;
static uint64_t g_hash = 14695981039346656037ULL;

static void check_test(const char *tid, int cond, int64_t wit) {
    int ok = cond ? 1 : 0;
    g_total += 1;
    g_passed += ok;
    g_hash = fnv_u64(g_hash, wit);
    g_hash = fnv_u64(g_hash, (int64_t)ok);
    printf("TEST %s %s wit=%lld\n", tid, ok ? "PASS" : "FAIL", (long long)wit);
}

static int64_t ub_million_from_lo(int64_t E_lo8, int64_t p0_lo8, int64_t p1_lo8,
                                  int64_t q1_n, int64_t q1_d) {
    int64_t E4 = E_lo8 / 10000;
    int64_t p0_4 = p0_lo8 / 10000;
    int64_t p1_4 = p1_lo8 / 10000;
    int64_t S4 = 10000;
    int64_t num4 = E4 * S4 * (q1_d * S4 - q1_n * p0_4) + q1_n * p0_4 * S4 * S4;
    int64_t den4 = 2 * q1_n * p0_4 * S4 + E4 * (q1_n * p1_4 + S4 * (2 * q1_d - q1_n));
    return (100 * num4 + den4 - 1) / den4;
}

static void eval_unif_n_alg3(int n_val, int64_t delta_milli, int64_t S8,
                             int64_t *out_lo, int64_t *out_hi) {
    int64_t pn_lo, pn_hi, pm_lo, pm_hi;
    int64_t w0 = 500 - delta_milli;
    int64_t pT0_lo, pT0_hi;
    imul_scaled_bounds(n_val - 1, n_val, n_val, S8, &pn_lo, &pn_hi);
    imul_scaled_bounds(n_val - 1, n_val, n_val - 1, S8, &pm_lo, &pm_hi);
    pT0_lo = pn_lo + (w0 * pm_lo) / 1000;
    pT0_hi = pn_hi + (w0 * pm_hi + 999) / 1000;
    *out_lo = (pT0_hi * pn_lo) / S8 + ((S8 - pT0_hi) * (S8 - pn_lo)) / S8;
    *out_hi = (pT0_lo * pn_hi + S8 - 1) / S8 + ((S8 - pT0_lo) * (S8 - pn_hi) + S8 - 1) / S8;
}

static int check_a2345_fixed_r(int64_t rv, int64_t *out_mn) {
    int64_t D = 10;
    int ok = 1;
    int64_t mn = 1000000000000000000LL;
    int64_t c2n = rv * (rv - 1);
    int64_t c3n = (rv >= 3) ? c2n * (rv - 2) : 0;
    int64_t c4n = (rv >= 4) ? c3n * (rv - 3) : 0;
    int64_t c5n = (rv >= 5) ? c4n * (rv - 4) : 0;
    int64_t qn;
    for (qn = 1; qn <= D; qn++) {
        int64_t t2 = 60 * (rv * rv - c2n) * rv * rv * qn * qn * D * D * D;
        int64_t t3 = 30 * (rv * rv * rv - c3n) * rv * qn * qn * qn * D * D;
        int64_t t4 = 9 * (rv * rv * rv * rv - c4n) * qn * qn * qn * qn * D;
        int64_t val = (t2 - t3 + t4) * rv
            - 2 * (rv * rv * rv * rv * rv - c5n) * qn * qn * qn * qn * qn;
        if (val <= 0) {
            ok = 0;
        }
        if (val < mn) {
            mn = val;
        }
    }
    *out_mn = mn;
    return ok;
}

static int run_all(int neg_mode) {

    {
        int row_sums[8];
        int all_8 = 1, tot_r = 0, i;
        int64_t D3 = 20, p1, p2, p3;
        int n3_ok = 1;
        int64_t n3_cnt = 0, n3_min_margin = 1000000000LL;
        int64_t c3_u;
        int64_t D4 = 12;
        int c_id_ok[4] = {1, 1, 1, 1};
        int c_ge_ok[4] = {1, 1, 1, 1};
        int c_hyp_eq[4] = {1, 1, 1, 1};
        int64_t c_acc_sum[4] = {0, 0, 0, 0};
        int64_t cnt4 = 0, hyp4 = 0;
        int64_t out4[4];

        row_sums[0] = 2 + ((neg_mode == 1) ? 0 : 1) + 5;
        row_sums[1] = 8; row_sums[2] = 8; row_sums[3] = 8;
        row_sums[4] = 8; row_sums[5] = 8; row_sums[6] = 8; row_sums[7] = 8;
        for (i = 0; i < 8; i++) {
            tot_r += row_sums[i];
            if (row_sums[i] != 8) all_8 = 0;
        }
        check_test("1.1", all_8 == 1 && tot_r == 64, (int64_t)tot_r);

        for (p1 = 0; p1 <= D3; p1++) {
            for (p2 = 0; p2 <= D3 - p1; p2++) {
                int64_t t0 = 2 * D3 - p1 - p2;
                int64_t m1 = D3 * t0 - D3 * D3;
                int64_t m2 = t0 * (D3 - p1) + p1 * D3 - D3 * D3;
                int64_t m3 = t0 * (D3 - p1) * (D3 - p2) + p1 * D3 * (D3 - p2) + p2 * D3 * D3 - D3 * D3 * D3;
                n3_cnt += 1;
                if (m1 < 0 || m2 < 0 || m3 < 0) n3_ok = 0;
                if (m3 < n3_min_margin) n3_min_margin = m3;
            }
        }
        check_test("1.2", n3_ok == 1 && n3_cnt == 231 && n3_min_margin == 0, n3_cnt * 1000 + n3_min_margin);

        c3_u = 4 * 2 * 2 + 1 * 3 * 2 + 1 * 3 * 3;
        check_test("1.3", c3_u == 31 && 2 * c3_u > 54, c3_u);

        for (p1 = 0; p1 <= D4; p1++) {
            for (p2 = 0; p2 <= D4 - p1; p2++) {
                for (p3 = 0; p3 <= D4 - p1 - p2; p3++) {
                    int64_t s = D4 - p1 - p2 - p3;
                    int64_t h1 = 4 * D4 * D4 * D4;
                    int64_t h2 = h1 * D4;
                    int64_t h3 = h2 * D4;
                    int64_t h4 = h3 * D4;
                    int64_t fac = (D4 - p1) * (D4 - p2) + 3 * D4 * D4 - D4 * p2;
                    int64_t targ_v[4];
                    int64_t halfs[4];
                    int idx;
                    cnt4 += 1;
                    if (s == 0) hyp4 += 1;
                    n4_direct_eval(D4, p1, p2, p3, neg_mode == 1, out4);
                    targ_v[0] = h1 + D4 * D4 * s;
                    targ_v[1] = h2 + D4 * D4 * (2 * D4 - p1) * s;
                    targ_v[2] = h3 + D4 * D4 * s * fac;
                    targ_v[3] = h4 + D4 * D4 * (D4 - p3) * s * fac;
                    halfs[0] = h1; halfs[1] = h2; halfs[2] = h3; halfs[3] = h4;
                    for (idx = 0; idx < 4; idx++) {
                        if (out4[idx] != targ_v[idx]) c_id_ok[idx] = 0;
                        if (out4[idx] < halfs[idx]) c_ge_ok[idx] = 0;
                        if (s == 0 && out4[idx] != halfs[idx]) c_hyp_eq[idx] = 0;
                        c_acc_sum[idx] += out4[idx] - halfs[idx];
                    }
                }
            }
        }
        check_test("1.4", c_id_ok[0] == 1 && c_ge_ok[0] == 1 && c_hyp_eq[0] == 1 && cnt4 == 455, c_acc_sum[0]);
        check_test("1.5", c_id_ok[1] == 1 && c_ge_ok[1] == 1 && c_hyp_eq[1] == 1, c_acc_sum[1]);
        check_test("1.6", c_id_ok[2] == 1 && c_ge_ok[2] == 1 && c_hyp_eq[2] == 1, c_acc_sum[2]);
        check_test("1.7", c_id_ok[3] == 1 && c_ge_ok[3] == 1 && c_hyp_eq[3] == 1 && hyp4 == 91, c_acc_sum[3]);

        n4_direct_eval(10, 0, 0, 0, neg_mode == 1, out4);
        check_test("1.8", out4[0] == 5000 && out4[1] == 60000 && out4[2] == 800000 && out4[3] == 8000000,
                   out4[0] + out4[1]);
        n4_direct_eval(10, 4, 3, 3, neg_mode == 1, out4);
        check_test("1.9", out4[0] == 4000 && out4[1] == 40000 && out4[2] == 400000 && out4[3] == 4000000,
                   out4[2] + out4[3]);
        n4_direct_eval(10, 2, 5, 2, neg_mode == 1, out4);
        check_test("1.10", out4[0] == 4100 && out4[1] == 41800 && out4[2] == 429000 && out4[3] == 4232000,
                   out4[3]);
    }

    {
        static const int64_t inst4_num[4][4] = {
            {1, 1, 0, 0}, {1, 0, 1, 0}, {0, 1, 1, 0}, {1, 1, 1, 0}
        };
        static const int64_t inst4_den[4] = {2, 2, 2, 3};
        static const int dual4[12][3] = {
            {0, 0, 50}, {0, 1, 17}, {0, 2, 33},
            {1, 0, 67}, {1, 1, 33}, {1, 3, 67},
            {2, 0, 67}, {2, 2, 33}, {2, 3, 67},
            {3, 1, 113}, {3, 2, 113}, {3, 3, 339}
        };
        static const int thresh_masks[5] = {15, 14, 12, 8, 0};
        const int64_t LCM4 = 46656LL;
        int64_t w4_sum = 0, d4_tot = 0, d4_gen_tot = 0;
        int i, s_mask, ti, d_mask, k, j;

        static const int64_t inst5_num[13][5] = {
            {1, 1, 0, 0, 0}, {0, 1, 0, 1, 0}, {0, 0, 1, 1, 0},
            {1, 1, 0, 1, 0}, {1, 0, 1, 1, 0}, {0, 1, 1, 1, 0},
            {1, 2, 1, 0, 0}, {1, 1, 2, 0, 0},
            {2, 1, 1, 1, 0}, {1, 1, 2, 1, 0}, {1, 1, 1, 2, 0},
            {3, 1, 1, 0, 0}, {14, 3, 3, 0, 0}
        };
        static const int64_t inst5_den[13] = {2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 5, 5, 20};
        static const int dual5[38][3] = {
            {0, 0, 1887}, {0, 1, 1791}, {0, 2, 3620},
            {1, 1, 69}, {1, 2, 125},
            {2, 0, 36}, {2, 1, 108}, {2, 2, 459},
            {3, 0, 226}, {3, 1, 442}, {3, 2, 1126},
            {4, 0, 772}, {4, 1, 461}, {4, 2, 1050},
            {5, 0, 551}, {5, 2, 407}, {5, 3, 147}, {5, 4, 441},
            {6, 1, 415}, {6, 3, 221},
            {7, 0, 611}, {7, 1, 310}, {7, 2, 2778},
            {8, 0, 1632}, {8, 1, 155}, {8, 3, 1026}, {8, 4, 5129},
            {9, 0, 882}, {9, 1, 1860}, {9, 3, 2334}, {9, 4, 11668},
            {10, 1, 223}, {10, 3, 961}, {10, 4, 2404},
            {11, 0, 1160}, {11, 1, 111}, {11, 3, 2066},
            {12, 1, 337}
        };
        const int64_t LCM5 = 291600000000LL;
        int64_t w5_sum = 0, d5_tot = 0, d5_thresh_tot = 0;
        int64_t d5_per_s[16];
        int d5_best_d[16];
        int inst5_ok = 1;
        int64_t r5_num, r5_den, target_num_5;
        int non_th_cnt = 0, pos_cnt = 0;

        for (i = 0; i < 12; i++) w4_sum += dual4[i][2];
        for (s_mask = 0; s_mask < 8; s_mask++) {
            int64_t best_s = -1;
            for (ti = 0; ti < 5; ti++) {
                int dm = thresh_masks[ti];
                int64_t sc = 0;
                for (k = 0; k < 12; k++) {
                    int ip = dual4[k][0], el = dual4[k][1];
                    int64_t w = dual4[k][2], den = inst4_den[ip], val = LCM4;
                    if (!((dm >> el) & 1)) continue;
                    for (j = 0; j < 3; j++) {
                        int64_t pj = inst4_num[ip][j];
                        val = (val / den) * (((s_mask >> j) & 1) ? pj : (den - pj));
                    }
                    if (val == 0) continue;
                    for (j = 0; j < el; j++) {
                        if ((dm >> j) & 1) {
                            val = (val / den) * (den - inst4_num[ip][j]);
                        }
                    }
                    sc += w * val;
                }
                if (sc > best_s) best_s = sc;
            }
            d4_tot += best_s;
        }
        check_test("2.1", w4_sum == 999 && d4_tot == 23229720LL, d4_tot);
        check_test("2.2", 2 * d4_tot < LCM4 * w4_sum && d4_tot * 10000 < 4984 * LCM4 * w4_sum,
                   LCM4 * w4_sum - 2 * d4_tot);

        for (s_mask = 0; s_mask < 8; s_mask++) {
            int64_t best_s = -1;
            for (d_mask = 0; d_mask < 16; d_mask++) {
                int64_t sc = 0;
                for (k = 0; k < 12; k++) {
                    int ip = dual4[k][0], el = dual4[k][1];
                    int64_t w = dual4[k][2], den = inst4_den[ip], val = LCM4;
                    if (!((d_mask >> el) & 1)) continue;
                    for (j = 0; j < 3; j++) {
                        int64_t pj = inst4_num[ip][j];
                        val = (val / den) * (((s_mask >> j) & 1) ? pj : (den - pj));
                    }
                    if (val == 0) continue;
                    for (j = 0; j < el; j++) {
                        if ((d_mask >> j) & 1) {
                            val = (val / den) * (den - inst4_num[ip][j]);
                        }
                    }
                    sc += w * val;
                }
                if (sc > best_s) best_s = sc;
            }
            d4_gen_tot += best_s;
        }
        check_test("2.3", d4_gen_tot > d4_tot && 2 * d4_gen_tot >= LCM4 * w4_sum, d4_gen_tot - d4_tot);

        for (i = 0; i < 38; i++) w5_sum += dual5[i][2];
        check_test("2.4", w5_sum == 50001, w5_sum);

        for (i = 0; i < 13; i++) {
            int64_t s_ip = 0;
            for (j = 0; j < 5; j++) s_ip += inst5_num[i][j];
            if (s_ip != inst5_den[i]) inst5_ok = 0;
        }
        check_test("2.5", inst5_ok == 1, 13);

        for (s_mask = 0; s_mask < 16; s_mask++) {
            int64_t best_s = -1, best_th = -1;
            int best_d = -1;
            for (d_mask = 0; d_mask < 32; d_mask++) {
                int64_t sc = 0;
                int is_th = (d_mask == 31 || d_mask == 30 || d_mask == 28 || d_mask == 24 || d_mask == 16 || d_mask == 0);
                for (k = 0; k < 38; k++) {
                    int ip = dual5[k][0], el = dual5[k][1];
                    int64_t w = dual5[k][2], den = inst5_den[ip], val = LCM5;
                    if (!((d_mask >> el) & 1)) continue;
                    for (j = 0; j < 4; j++) {
                        int64_t pj = inst5_num[ip][j];
                        val = (val / den) * (((s_mask >> j) & 1) ? pj : (den - pj));
                    }
                    if (val == 0) continue;
                    for (j = 0; j < el; j++) {
                        if ((d_mask >> j) & 1) {
                            val = (val / den) * (den - inst5_num[ip][j]);
                        }
                    }
                    sc += w * val;
                }
                if (sc > best_s) { best_s = sc; best_d = d_mask; }
                if (is_th && sc > best_th) { best_th = sc; }
            }
            d5_tot += best_s;
            d5_thresh_tot += best_th;
            d5_per_s[s_mask] = best_s;
            d5_best_d[s_mask] = best_d;
        }
        check_test("2.6", d5_tot == 7287459895673001LL && (d5_tot % 81) == 0, d5_tot / 81);
        target_num_5 = (neg_mode == 2) ? 49900LL : 50000LL;
        r5_num = d5_tot / 81;
        r5_den = (LCM5 / 81) * w5_sum;
        check_test("2.7", 2 * r5_num < r5_den && r5_num * 1000 < target_num_5 * (r5_den / 100),
                   r5_den - 2 * r5_num);
        check_test("2.8", r5_num * 1000 < 49982LL * (r5_den / 100), r5_num / 1000000LL);
        check_test("2.9", d5_thresh_tot < d5_tot, (d5_tot - d5_thresh_tot) / 1000000LL);
        for (s_mask = 0; s_mask < 16; s_mask++) {
            int dm = d5_best_d[s_mask];
            int is_th = (dm == 31 || dm == 30 || dm == 28 || dm == 24 || dm == 16 || dm == 0);
            if (d5_per_s[s_mask] > 0) pos_cnt += 1;
            if (!is_th) non_th_cnt += 1;
        }
        check_test("2.10", pos_cnt == 16 && non_th_cnt > 0, (int64_t)(non_th_cnt * 100 + pos_cnt));
    }

    {
        const int64_t S8 = 100000000LL;
        int64_t dln_num = 1 * (81 - 8) + 16 * 8;
        int64_t dln_den = 2 * 16 * 8 + 1 * (12 + 135);
        int64_t e2_lo, e2_hi, e06_lo, e06_hi, e608_lo, e608_hi;
        int64_t u_k3, u_k5, c_lim_25, c_lim_opt;
        int fin_m[4] = {10, 20, 30, 40};
        int64_t fin_thr[4] = {496600LL, 496300LL, 496200LL, 496150LL};
        int idx_f;
        char buf[16];

        check_test("3.1", dln_num == 201 && dln_den == 403, dln_num * 1000 + dln_den);
        ex_neg_bounds(2 * S8, S8, &e2_lo, &e2_hi);
        ex_neg_bounds(60000000LL, S8, &e06_lo, &e06_hi);
        check_test("3.2", e2_lo > 13533500LL && e2_hi < 13533600LL && e06_lo > 54881100LL && e06_hi < 54881200LL,
                   e2_lo);

        u_k3 = ub_million_from_lo(e2_lo, (8 * S8) / 27, (4 * S8) / 9, 1, 3);
        check_test("3.3", u_k3 < 498200LL && u_k3 > 498000LL, u_k3);
        u_k5 = ub_million_from_lo(e2_lo, (1024 * S8) / 3125, (256 * S8) / 625, 1, 5);
        check_test("3.4", u_k5 < 497800LL && u_k5 > 497600LL, u_k5);

        for (idx_f = 0; idx_f < 4; idx_f++) {
            int mf = fin_m[idx_f];
            int rf = mf;
            int64_t E_f_lo, E_f_hi, pr_lo, pr_hi, prm1_lo, prm1_hi;
            int64_t p0_f_lo, p1_f_lo, c_fin;
            imul_scaled_bounds(mf - 1, mf, 2 * mf, S8, &E_f_lo, &E_f_hi);
            imul_scaled_bounds(5 * rf - 3, 5 * rf, rf, S8, &pr_lo, &pr_hi);
            imul_scaled_bounds(5 * rf - 3, 5 * rf, rf - 1, S8, &prm1_lo, &prm1_hi);
            p0_f_lo = (3 * pr_lo) / 5;
            p1_f_lo = (2 * pr_lo) / 5 + (9 * prm1_lo) / 25;
            c_fin = ub_million_from_lo(E_f_lo, p0_f_lo, p1_f_lo, 2, 5);
            sprintf(buf, "3.%d", 5 + idx_f);
            check_test(buf, c_fin < fin_thr[idx_f] && c_fin > 495900LL, c_fin);
        }

        c_lim_25 = ub_million_from_lo(e2_lo, (3 * e06_lo) / 5, (19 * e06_lo) / 25, 2, 5);
        check_test("3.9", c_lim_25 < 496000LL && c_lim_25 < 495960LL && c_lim_25 > 495900LL, c_lim_25);

        ex_neg_bounds(60800000LL, S8, &e608_lo, &e608_hi);
        c_lim_opt = ub_million_from_lo(e2_lo, (76 * e608_lo) / 125, (11901 * e608_lo) / 15625, 49, 125);
        check_test("3.10", c_lim_opt < 495960LL && c_lim_opt <= c_lim_25 + 10, c_lim_opt);
    }

    {
        const int64_t S8 = 100000000LL;
        int phi_id_ok = 1, con_ok = 1, p_ok = 1, g3_ok = 1, quad_ok = 1;
        int64_t phi_sum = 0, con_min_gap = 1000000000LL;
        int64_t mn_r2, mn_r3, mn_r4;
        int ok_r2, ok_r3, ok_r4;
        int64_t p_min = 1000000000000000000LL, g3_min = 1000000000LL;
        int64_t e1_lo, e1_hi, phi1_lo, phi1_hi, dln_c_lo, gp1_hi;
        int64_t quad_min_slack = 1000000000LL;
        int64_t z, k, ui, qi;

        for (z = 0; z < 26; z++) {
            int64_t lhs = ((z <= 1) ? 0 : (z - 1)) + 2;
            int64_t rhs = (z + 1) + ((z == 0) ? 1 : 0);
            if (lhs != rhs) phi_id_ok = 0;
            phi_sum += lhs;
        }
        check_test("4.1", phi_id_ok == 1 && phi_sum == 352, phi_sum);

        for (k = 3; k <= 40; k++) {
            int64_t gap = (k - 1) * (k - 1) * (k + 2) - k * (k + 1);
            if (gap <= 0) con_ok = 0;
            if (gap < con_min_gap) con_min_gap = gap;
        }
        check_test("4.2", con_ok == 1 && con_min_gap == 8, con_min_gap);

        ok_r2 = check_a2345_fixed_r(2, &mn_r2);
        check_test("4.3", ok_r2 == 1 && mn_r2 > 0, mn_r2);
        ok_r3 = check_a2345_fixed_r(3, &mn_r3);
        check_test("4.4", ok_r3 == 1 && mn_r3 > 0, mn_r3);
        ok_r4 = check_a2345_fixed_r(4, &mn_r4);
        check_test("4.5", ok_r4 == 1 && mn_r4 > 0, mn_r4);

        for (ui = 0; ui <= 20; ui++) {
            for (qi = 0; qi <= 20; qi++) {
                int64_t Dq = 20, Du = 100;
                int64_t q1 = qi, q2 = qi * qi, q3 = q2 * qi;
                int64_t u1 = ui, u2 = ui * ui, u3 = u2 * ui;
                int64_t val = 48 * q3 * u3 - 100 * q3 * u2 * Du + 70 * q3 * u1 * Du * Du - 20 * q3 * Du * Du * Du
                            + 54 * q2 * Dq * u2 * Du - 99 * q2 * Dq * u1 * Du * Du + 54 * q2 * Dq * Du * Du * Du
                            + 60 * q1 * Dq * Dq * u1 * Du * Du - 90 * q1 * Dq * Dq * Du * Du * Du
                            + 60 * Dq * Dq * Dq * Du * Du * Du;
                if (val <= 0) p_ok = 0;
                if (val < p_min) p_min = val;
            }
        }
        check_test("4.6", p_ok == 1 && p_min > 0, p_min / 1000000LL);

        for (qi = 0; qi <= 20; qi++) {
            int64_t v = 105 * 8000 - 126 * 400 * qi + 70 * 20 * qi * qi - 25 * qi * qi * qi;
            if (v < 24 * 8000) g3_ok = 0;
            if (v < g3_min) g3_min = v;
        }
        check_test("4.7", g3_ok == 1 && g3_min == 24 * 8000, g3_min);

        ex_neg_bounds(S8, S8, &e1_lo, &e1_hi);
        phi1_lo = (3 * e1_lo) / 2 - S8 / 2;
        phi1_hi = (3 * e1_hi + 1) / 2 - S8 / 2;
        dln_c_lo = (S8 - e1_hi) / 12;
        check_test("4.8", phi1_lo > 5181900LL && phi1_hi < 5181930LL && phi1_hi < dln_c_lo, phi1_hi);

        for (k = 1; k <= 20; k++) {
            int64_t qn = k * (S8 / 20);
            int64_t eq_lo, eq_hi, phi_q_hi, rhs_lo, slack;
            ex_neg_bounds(qn, S8, &eq_lo, &eq_hi);
            phi_q_hi = S8 / 2 - ((S8 - eq_hi) * S8) / qn + (eq_hi + 1) / 2;
            rhs_lo = (phi1_lo * k * (20 + k)) / 800;
            slack = rhs_lo - phi_q_hi;
            if (k < 20 && slack < 0) quad_ok = 0;
            if (k < 20 && slack < quad_min_slack) quad_min_slack = slack;
        }
        check_test("4.9", quad_ok == 1 && quad_min_slack > 0, quad_min_slack);

        gp1_hi = (19 * e1_hi + 3) / 4 - (7 * S8) / 4;
        check_test("4.10", gp1_hi < 0 && gp1_hi > -300000LL, -gp1_hi);
    }

    {
        const int64_t S8 = 100000000LL;
        const int64_t S7 = 10000000LL;
        const int64_t delta14 = 140000LL;
        int sw_ok = 1, tl_ok = 1, mc_i;
        int64_t sw_cnt = 0, tl_sum = 0;
        int64_t Ms[3] = {1, 2, 1}, Cs[3] = {0, 1, 1};
        int64_t x, y, a, ai, bi, wi;
        int64_t k05_hi, e1_lo, e1_hi, phi1_hi, phi1_7_hi;
        int64_t max_s1_ub = 0, max_smix_ub = 0, max_loss_alg3 = 0, max_loss_d014 = 0;
        int64_t lb_alg3, lb_d014;
        const int64_t G = 50;

        for (mc_i = 0; mc_i < 3; mc_i++) {
            int64_t M = Ms[mc_i], c = Cs[mc_i];
            for (x = 0; x <= 10; x++) {
                for (y = 0; y <= x; y++) {
                    int64_t lhs, rhs;
                    if (x + y > 10) continue;
                    sw_cnt += 1;
                    lhs = x * (y * (10 - y) * (10 * M - c * y)) - y * (x * (10 - x) * (10 * M - c * x));
                    rhs = x * y * (x - y) * ((M + c) * 10 - c * (x + y));
                    if (lhs != rhs || lhs < 0) sw_ok = 0;
                }
            }
        }
        check_test("5.1", sw_ok == 1 && sw_cnt == 108, sw_cnt);

        for (a = 0; a <= 20; a++) {
            for (x = 0; x <= 20 - a; x++) {
                int64_t diff = (20 * a + (20 - a) * x) - (20 - x) * (a + x);
                if (diff != x * x) tl_ok = 0;
                tl_sum += diff;
            }
        }
        check_test("5.2", tl_ok == 1 && tl_sum == 16170, tl_sum);

        k05_hi = neg_ln_one_minus_hi(5000000LL, S7);
        check_test("5.3", k05_hi > 7725880LL && k05_hi < 7726000LL, k05_hi);

        ex_neg_bounds(S8, S8, &e1_lo, &e1_hi);
        phi1_hi = (3 * e1_hi + 1) / 2 - S8 / 2;
        phi1_7_hi = (phi1_hi + 9) / 10;

        for (ai = 0; ai <= G; ai++) {
            int64_t a7 = ai * (S7 / G);
            for (bi = 0; bi <= G - ai; bi++) {
                int64_t b7 = bi * (S7 / G);
                int64_t s7 = a7 + b7;
                if (bi == 0) {
                    int64_t g0 = S7 - a7;
                    int64_t a2 = (a7 * a7) / S7;
                    int64_t s1_v = (a2 * g0) / S7;
                    int64_t sm_v = (s1_v * (S7 - a7 / 2)) / S7;
                    int64_t s2_7 = (s7 * s7) / S7;
                    int64_t q_term = py_floor_div(g0 * (py_floor_div(g0 * (S7 + s2_7), S7) - s7), S7);
                    int64_t l0 = (phi1_7_hi * sm_v + S7 - 1) / S7;
                    int64_t ld = l0 + trunc_div(delta14 * q_term, S7);
                    if (s1_v > max_s1_ub) max_s1_ub = s1_v;
                    if (sm_v > max_smix_ub) max_smix_ub = sm_v;
                    if (l0 > max_loss_alg3) max_loss_alg3 = l0;
                    if (ld > max_loss_d014) max_loss_d014 = ld;
                    continue;
                }
                {
                    int64_t M7 = (a7 < b7) ? a7 : b7;
                    int64_t kM_hi = (M7 == 0) ? (S7 / 2) : neg_ln_one_minus_hi(M7, S7);
                    int64_t Wmax = (M7 * b7) / S7;
                    int64_t oma = S7 - a7;
                    int64_t a2_oma = (((a7 * a7) / S7) * oma) / S7;
                    int64_t C1 = S7 + (oma * b7) / S7 - a2_oma;
                    int64_t Cmix = S7 + (oma * b7) / S7 - (a2_oma * (S7 - a7 / 2)) / S7;
                    int64_t eb_lo, eb_hi, g0_hi;
                    ex_neg_bounds(b7 * 10, S8, &eb_lo, &eb_hi);
                    g0_hi = (oma * (eb_hi / 10)) / S7;
                    for (wi = 0; wi <= 20; wi++) {
                        int64_t W = (Wmax * wi) / 20;
                        int64_t arg8 = b7 * 10 + ((kM_hi * W + S7 - 1) / S7) * 10;
                        int64_t g1_lo8, g1_hi8, g1_lo, g0_lo;
                        int64_t w2b, term1, s1_ub, coeff_w2, term_m, sm_ub, l0;
                        int64_t s2_7, q_lo, q_hi, q_max, ld;
                        if (arg8 > 2 * S8) arg8 = 2 * S8;
                        ex_neg_bounds(arg8, S8, &g1_lo8, &g1_hi8);
                        g1_lo = g1_lo8 / 10;
                        g0_lo = (oma * g1_lo) / S7;
                        w2b = (W * W) / b7;
                        term1 = C1 + (a7 * W) / S7 + w2b;
                        s1_ub = S7 - (g1_lo * term1) / S7;
                        if (s1_ub > max_s1_ub) max_s1_ub = s1_ub;
                        coeff_w2 = (3 * S7 - a7 - M7) / 2;
                        term_m = Cmix + (3 * a7 * W) / (2 * S7) + (coeff_w2 * w2b) / S7;
                        sm_ub = S7 - (g1_lo * term_m) / S7;
                        if (sm_ub > max_smix_ub) max_smix_ub = sm_ub;
                        l0 = (phi1_7_hi * sm_ub + S7 - 1) / S7;
                        if (l0 > max_loss_alg3) max_loss_alg3 = l0;
                        s2_7 = (s7 * s7) / S7;
                        q_lo = trunc_div(g0_lo * (trunc_div(g0_lo * (S7 + s2_7), S7) - s7), S7);
                        q_hi = trunc_div(g0_hi * (trunc_div(g0_hi * (S7 + s2_7), S7) - s7), S7);
                        q_max = (q_lo > q_hi) ? q_lo : q_hi;
                        ld = l0 + trunc_div(delta14 * q_max, S7) + 1;
                        if (ld > max_loss_d014) max_loss_d014 = ld;
                    }
                }
            }
        }
        check_test("5.4", max_s1_ub < 3295000LL && max_s1_ub > 3280000LL, max_s1_ub);
        check_test("5.5", max_s1_ub * 3 < S7, S7 - 3 * max_s1_ub);
        check_test("5.6", max_smix_ub < 3045000LL && max_smix_ub > 3030000LL, max_smix_ub);
        lb_alg3 = S7 / 2 - max_loss_alg3;
        lb_d014 = S7 / 2 - max_loss_d014;
        check_test("5.7", lb_alg3 > 4842000LL && lb_alg3 < 4845000LL, lb_alg3);
        check_test("5.8", lb_d014 > 4856000LL && lb_d014 < 4860000LL, lb_d014);
        check_test("5.9", lb_alg3 - 4802460LL > 39500LL, lb_alg3 - 4802460LL);
        check_test("5.10", lb_d014 - 4802460LL > 53500LL, lb_d014 - 4802460LL);
    }

    {
        const int64_t S8 = 100000000LL;
        int64_t u2_lo, u2_hi, u3_lo, u3_hi, u5_lo, u5_hi, u20_lo, u20_hi;
        int64_t e1_lo, e1_hi, e2_lo, e2_hi, cpoi_lo, cpoi_hi;
        int64_t elam_lo, elam_hi, i0_lo, i0_hi, t_42_lo, t_42_hi, i1_lo, i1_hi;
        int64_t phil_lo, phil_hi, tbp_lo, tbp_hi, w1_lo, w1_hi, w2_lo, w2_hi;
        int64_t loss_asym_lo, loss_asym_hi, casym_lo, casym_hi;
        int64_t thr_68, gain_poi_lo, cpoi_d_lo, g_asym_1, g_asym_2, gain_asym_lo, casym_d_lo;
        int cond_68;

        eval_unif_n_alg3(2, 0, S8, &u2_lo, &u2_hi);
        check_test("6.1", u2_lo == 50000000LL && u2_hi == 50000000LL, u2_lo);
        eval_unif_n_alg3(3, 0, S8, &u3_lo, &u3_hi);
        check_test("6.2", u3_lo > 49245500LL && u3_hi < 49245600LL, u3_lo);
        eval_unif_n_alg3(5, 0, S8, &u5_lo, &u5_hi);
        check_test("6.3", u5_lo > 48880000LL && u5_hi < 48900000LL, u5_lo);
        eval_unif_n_alg3(20, 0, S8, &u20_lo, &u20_hi);
        check_test("6.4", u20_lo > 48660000LL && u20_hi < 48680000LL, u20_lo);

        ex_neg_bounds(S8, S8, &e1_lo, &e1_hi);
        ex_neg_bounds(2 * S8, S8, &e2_lo, &e2_hi);
        cpoi_lo = S8 - (5 * e1_hi + 1) / 2 + 3 * e2_lo;
        cpoi_hi = S8 - (5 * e1_lo) / 2 + 3 * e2_hi;
        check_test("6.5", cpoi_lo > 48630600LL && cpoi_hi < 48630800LL, cpoi_lo);

        ex_neg_bounds(68000000LL, S8, &elam_lo, &elam_hi);
        i0_lo = (25 * (S8 - elam_hi)) / 17;
        i0_hi = (25 * (S8 - elam_lo) + 16) / 17;
        t_42_hi = (42 * elam_hi + 24) / 25;
        t_42_lo = (42 * elam_lo) / 25;
        i1_lo = (625 * (S8 - t_42_hi)) / 289;
        i1_hi = (625 * (S8 - t_42_lo) + 288) / 289;
        phil_lo = S8 / 2 + elam_lo / 2 - i0_hi;
        phil_hi = S8 / 2 + (elam_hi + 1) / 2 - i0_lo;
        tbp_lo = S8 / 2 + (17 * elam_lo) / 50 - i0_hi + (8 * i1_lo) / 25;
        tbp_hi = S8 / 2 + (17 * elam_hi + 49) / 50 - i0_lo + (8 * i1_hi + 24) / 25;
        w1_lo = (64 * elam_lo) / 625;
        w1_hi = (64 * elam_hi + 624) / 625;
        w2_lo = S8 - (914 * elam_hi + 624) / 625;
        w2_hi = S8 - (914 * elam_lo) / 625;
        loss_asym_lo = (w1_lo * phil_lo) / S8 + (w2_lo * tbp_lo) / S8;
        loss_asym_hi = (w1_hi * phil_hi + S8 - 1) / S8 + (w2_hi * tbp_hi + S8 - 1) / S8;
        casym_lo = S8 / 2 - loss_asym_hi;
        casym_hi = S8 / 2 - loss_asym_lo;

        check_test("6.6", phil_lo > 2770000LL && phil_hi < 2780000LL, phil_lo);
        check_test("6.7", casym_lo > 48567000LL && casym_hi < 48569000LL, casym_lo);
        thr_68 = (neg_mode == 3) ? 48600000LL : 48569000LL;
        cond_68 = (neg_mode == 3) ? (casym_lo >= thr_68) : (casym_hi < cpoi_lo && casym_hi < thr_68);
        check_test("6.8", cond_68, cpoi_lo - casym_hi);

        gain_poi_lo = (e1_lo - 2 * e2_hi) / 80;
        cpoi_d_lo = cpoi_lo + gain_poi_lo;
        check_test("6.9", cpoi_d_lo > 48750000LL && cpoi_d_lo < 48760000LL, cpoi_d_lo);

        g_asym_1 = (((8 * elam_lo) / 25) * ((8 * elam_lo) / 25)) / S8;
        g_asym_2 = (((17 * elam_lo) / 25) * w2_lo) / S8;
        gain_asym_lo = (g_asym_1 + g_asym_2) / 80;
        casym_d_lo = casym_lo + gain_asym_lo;
        check_test("6.10", casym_d_lo > 48700000LL && casym_d_lo < 48750000LL, casym_d_lo);
    }

    printf("SUMMARY passed=%d total=%d status=%s FNV1A_64=%016llx\n",
           g_passed, g_total, (g_passed == g_total) ? "PASS_ALL" : "FAIL",
           (unsigned long long)g_hash);
    return (g_passed == g_total) ? 0 : 1;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    }
    return run_all(neg);
}
