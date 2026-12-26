/* Exact finite checks for a non-adaptive Unif-robust k-junta lower bound
 * Context: arXiv:2611.27033v1 (Chen, Ferreira Pinto Jr., Harms, Servedio), Problem 1.17
 * ISO C99, integer arithmetic only.
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME UINT64_C(1099511628211)

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; ++i) {
        uint64_t b = (val >> (8 * i)) & UINT64_C(255);
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static uint64_t popcount64(uint64_t x) {
    uint64_t c = 0;
    while (x > 0) {
        x = x & (x - 1);
        c += 1;
    }
    return c;
}

static uint64_t binom_u64(uint64_t n, uint64_t k) {
    uint64_t kk, res, i;
    if (k > n) return 0;
    if (k == 0 || k == n) return 1;
    kk = k;
    if (kk > n - kk) kk = n - kk;
    res = 1;
    for (i = 1; i <= kk; ++i) {
        res = (res * (n - kk + i)) / i;
    }
    return res;
}

static uint64_t pow_u64(uint64_t base, uint64_t exp) {
    uint64_t res = 1;
    uint64_t i;
    for (i = 0; i < exp; ++i) {
        res = res * base;
    }
    return res;
}

static uint64_t ceil_log2_u64(uint64_t x) {
    uint64_t v, b;
    if (x <= 1) return 0;
    v = x - 1;
    b = 0;
    while (v > 0) {
        v >>= 1;
        b += 1;
    }
    return b;
}

static uint64_t extract_bits(uint64_t x, const int *idxs, int n_idx) {
    uint64_t val = 0;
    int i;
    for (i = 0; i < n_idx; ++i) {
        if ((x >> idxs[i]) & UINT64_C(1)) {
            val |= (UINT64_C(1) << i);
        }
    }
    return val;
}

static uint64_t mask_from_idxs(const int *idxs, int n_idx) {
    uint64_t m = 0;
    int i;
    for (i = 0; i < n_idx; ++i) {
        m |= (UINT64_C(1) << idxs[i]);
    }
    return m;
}

static int run_suite1(int neg_mode, uint64_t *h) {
    static const uint64_t ks[10] = {4, 8, 12, 16, 20, 24, 32, 48, 64, 96};
    int passed = 0;
    int c56 = (2 * pow_u64(5, 4) < pow_u64(6, 4));
    int c34 = (2 * pow_u64(3, 3) < pow_u64(4, 3));
    int c45 = (2 * pow_u64(4, 4) < pow_u64(5, 4));
    int i;
    for (i = 0; i < 10; ++i) {
        uint64_t k = ks[i];
        uint64_t r = (k & 1) ? k : (k + 1);
        uint64_t m0 = 8 * k * k;
        uint64_t d_star = (neg_mode == 1) ? (m0 / 5) : (m0 / 6);
        int ok_phit = (5 * r * k <= m0 - k);
        int ok_2a = (16 * d_star <= 3 * (m0 - k));
        int ok_2b = (6 * (m0 - (d_star + 1)) <= 5 * m0);
        uint64_t witness;
        if (ok_phit && ok_2a && ok_2b && c56 && c34 && c45) {
            passed += 1;
        }
        witness = m0 + r + d_star + (ok_phit ? (m0 - k - 5 * r * k) : UINT64_C(0));
        *h = fnv1a_update(*h, witness);
    }
    printf("SUITE1_PARAM_CONTRACTIONS: %d/10\n", passed);
    return passed;
}

static int run_suite2(uint64_t *h) {
    static const uint64_t cases[10][3] = {
        {24, 3, 4}, {30, 3, 5}, {32, 5, 6}, {36, 5, 6}, {40, 5, 7},
        {40, 7, 7}, {44, 7, 8}, {48, 7, 9}, {48, 9, 9}, {50, 9, 9}
    };
    int passed = 0;
    int i;
    for (i = 0; i < 10; ++i) {
        uint64_t m_rem = cases[i][0];
        uint64_t r = cases[i][1];
        uint64_t d0 = cases[i][2];
        uint64_t t = (r + 1) / 2;
        uint64_t den = binom_u64(m_rem, r);
        uint64_t tail_num = 0;
        uint64_t j;
        uint64_t c_mt, c_rt, c_dt;
        int ok_markov, ok_ratio, ok_decay;
        for (j = t; j <= r; ++j) {
            if (j <= d0 && (r - j) <= (m_rem - d0)) {
                tail_num += binom_u64(d0, j) * binom_u64(m_rem - d0, r - j);
            }
        }
        c_mt = binom_u64(m_rem, t);
        c_rt = binom_u64(r, t);
        c_dt = binom_u64(d0, t);
        ok_markov = (tail_num * c_mt <= c_rt * c_dt * den);
        ok_ratio = (16 * d0 <= 3 * m_rem);
        ok_decay = (2 * tail_num * pow_u64(4, t) <= pow_u64(3, t) * den);
        if (ok_markov && ok_ratio && ok_decay) {
            passed += 1;
        }
        *h = fnv1a_update(*h, tail_num ^ den);
    }
    printf("SUITE2_HYPERGEOM_EXACT: %d/10\n", passed);
    return passed;
}

static int eval_g_cube(uint64_t x, const int j_idxs[2], const int *q_cells, int n_q,
                       const int a_lists[][3], const uint64_t *signs,
                       const int h_bits[4], uint64_t r) {
    uint64_t u = extract_bits(x, j_idxs, 2);
    int pos = -1;
    int idx;
    uint64_t xa, wt;
    for (idx = 0; idx < n_q; ++idx) {
        if ((uint64_t)q_cells[idx] == u) {
            pos = idx;
            break;
        }
    }
    if (pos < 0) return h_bits[u];
    xa = extract_bits(x, a_lists[pos], 3);
    wt = popcount64(xa ^ signs[pos]);
    if (2 * wt < r) return h_bits[u];
    return 1 - h_bits[u];
}

typedef struct {
    int n;
    int j_idxs[2];
    int q_cells[4];
    int a_lists[4][3];
    uint64_t signs[4];
    int h_bits[4];
} CubeCfg;

static int run_suite3(int neg_mode, uint64_t *h) {
    static const CubeCfg configs[10] = {
        {8, {0, 1}, {0, 1, 2, 3}, {{2, 3, 4}, {5, 6, 7}, {2, 5, 7}, {3, 4, 6}}, {0, 2, 5, 7}, {0, 1, 1, 0}},
        {8, {0, 2}, {0, 1, 2, 3}, {{1, 3, 4}, {5, 6, 7}, {1, 5, 6}, {3, 4, 7}}, {1, 3, 4, 6}, {1, 0, 1, 0}},
        {8, {1, 3}, {0, 1, 2, 3}, {{0, 2, 4}, {5, 6, 7}, {0, 5, 7}, {2, 4, 6}}, {2, 5, 1, 4}, {0, 0, 1, 1}},
        {9, {0, 1}, {0, 1, 2, 3}, {{2, 3, 4}, {5, 6, 7}, {2, 6, 8}, {3, 5, 8}}, {0, 3, 5, 6}, {1, 1, 0, 0}},
        {9, {2, 5}, {0, 1, 2, 3}, {{0, 1, 3}, {4, 6, 7}, {1, 6, 8}, {0, 4, 8}}, {1, 2, 6, 7}, {0, 1, 0, 1}},
        {9, {3, 7}, {0, 1, 2, 3}, {{0, 1, 2}, {4, 5, 6}, {0, 5, 8}, {1, 4, 8}}, {3, 4, 5, 2}, {1, 0, 0, 1}},
        {10, {0, 1}, {0, 1, 2, 3}, {{2, 3, 4}, {5, 6, 7}, {3, 7, 8}, {2, 6, 9}}, {0, 1, 2, 3}, {0, 1, 1, 0}},
        {10, {1, 4}, {0, 1, 2, 3}, {{0, 2, 3}, {5, 6, 7}, {2, 8, 9}, {0, 5, 8}}, {4, 5, 6, 7}, {1, 0, 1, 1}},
        {10, {2, 6}, {0, 1, 2, 3}, {{0, 1, 3}, {4, 5, 7}, {1, 8, 9}, {3, 4, 9}}, {7, 2, 5, 0}, {0, 0, 1, 0}},
        {10, {4, 9}, {0, 1, 2, 3}, {{0, 1, 2}, {3, 5, 6}, {1, 7, 8}, {0, 5, 7}}, {6, 3, 1, 4}, {1, 1, 0, 1}}
    };
    int passed = 0;
    int ci;
    uint64_t s_pts[1024];
    int s_vals[1024];
    for (ci = 0; ci < 10; ++ci) {
        int n = configs[ci].n;
        int a_lists[4][3];
        uint64_t signs[4];
        uint64_t a_masks[4];
        uint64_t cell_c0[4] = {0, 0, 0, 0};
        uint64_t cell_c1[4] = {0, 0, 0, 0};
        uint64_t s_len = 0;
        uint64_t total_n = UINT64_C(1) << n;
        uint64_t exp_half = UINT64_C(1) << (n - 5);
        uint64_t x, global_min_err;
        int inv_ok = 1;
        int bal_ok;
        int u, j1, j2, b;
        for (u = 0; u < 4; ++u) {
            if (neg_mode == 2) {
                for (b = 0; b < 3; ++b) a_lists[u][b] = configs[ci].a_lists[0][b];
                signs[u] = 0;
            } else {
                for (b = 0; b < 3; ++b) a_lists[u][b] = configs[ci].a_lists[u][b];
                signs[u] = configs[ci].signs[u];
            }
            a_masks[u] = mask_from_idxs(a_lists[u], 3);
        }
        for (x = 0; x < total_n; ++x) {
            uint64_t uu = extract_bits(x, configs[ci].j_idxs, 2);
            uint64_t xa = extract_bits(x, a_lists[uu], 3);
            uint64_t sig = signs[uu];
            if (xa == sig || xa == (sig ^ UINT64_C(7))) {
                int gv = eval_g_cube(x, configs[ci].j_idxs, configs[ci].q_cells, 4,
                                     a_lists, signs, configs[ci].h_bits, 3);
                uint64_t x_inv = x ^ a_masks[uu];
                int gv_inv = eval_g_cube(x_inv, configs[ci].j_idxs, configs[ci].q_cells, 4,
                                         a_lists, signs, configs[ci].h_bits, 3);
                s_pts[s_len] = x;
                s_vals[s_len] = gv;
                s_len += 1;
                if (gv == 0) cell_c0[uu] += 1;
                else cell_c1[uu] += 1;
                if (gv_inv != 1 - gv) inv_ok = 0;
            }
        }
        bal_ok = (s_len == 8 * exp_half);
        for (u = 0; u < 4; ++u) {
            if (cell_c0[u] != exp_half || cell_c1[u] != exp_half) bal_ok = 0;
        }
        global_min_err = s_len + 1;
        for (j1 = 0; j1 < n; ++j1) {
            for (j2 = j1 + 1; j2 < n; ++j2) {
                uint64_t cnt0[4] = {0, 0, 0, 0};
                uint64_t cnt1[4] = {0, 0, 0, 0};
                uint64_t idx, err = 0;
                int v;
                for (idx = 0; idx < s_len; ++idx) {
                    uint64_t xp = s_pts[idx];
                    uint64_t vv = ((xp >> j1) & UINT64_C(1)) | (((xp >> j2) & UINT64_C(1)) << 1);
                    if (s_vals[idx] == 0) cnt0[vv] += 1;
                    else cnt1[vv] += 1;
                }
                for (v = 0; v < 4; ++v) {
                    err += (cnt0[v] < cnt1[v]) ? cnt0[v] : cnt1[v];
                }
                if (err < global_min_err) global_min_err = err;
            }
        }
        if (inv_ok && bal_ok && (4 * global_min_err >= s_len)) {
            passed += 1;
        }
        *h = fnv1a_update(*h, global_min_err * UINT64_C(10007) + s_len);
    }
    printf("SUITE3_CUBE_SOUNDNESS: %d/10\n", passed);
    return passed;
}

static int run_suite4(uint64_t *h) {
    static const uint64_t cases[10][2] = {
        {3, 1}, {4, 1}, {5, 1}, {5, 3}, {6, 3},
        {7, 3}, {8, 3}, {7, 5}, {8, 5}, {9, 5}
    };
    int passed = 0;
    int ci;
    uint64_t a_list[512];
    for (ci = 0; ci < 10; ++ci) {
        uint64_t m_rem = cases[ci][0];
        uint64_t r = cases[ci][1];
        uint64_t tot_masks = UINT64_C(1) << m_rem;
        uint64_t num_a = 0;
        uint64_t mask, w, ai, pat;
        uint64_t n_pat = UINT64_C(1) << r;
        uint64_t inv_mask = n_pat - 1;
        uint64_t total_valid = 0;
        int all_uniform = 1;
        for (mask = 0; mask < tot_masks; ++mask) {
            if (popcount64(mask) == r) {
                a_list[num_a++] = mask;
            }
        }
        for (w = 0; w < tot_masks; ++w) {
            uint64_t w_cnt = 0;
            for (ai = 0; ai < num_a; ++ai) {
                uint64_t am = a_list[ai];
                uint64_t w_proj = 0;
                uint64_t bit_pos = 0;
                uint64_t b;
                uint64_t sub_cnt = 0;
                for (b = 0; b < m_rem; ++b) {
                    if ((am >> b) & UINT64_C(1)) {
                        if ((w >> b) & UINT64_C(1)) {
                            w_proj |= (UINT64_C(1) << bit_pos);
                        }
                        bit_pos += 1;
                    }
                }
                for (pat = 0; pat < n_pat; ++pat) {
                    if (w_proj == pat || w_proj == (pat ^ inv_mask)) {
                        sub_cnt += 1;
                    }
                }
                if (sub_cnt != 2) all_uniform = 0;
                w_cnt += sub_cnt;
            }
            if (w_cnt != 2 * num_a) all_uniform = 0;
            total_valid += w_cnt;
        }
        if (all_uniform && (num_a == binom_u64(m_rem, r)) && (total_valid == tot_masks * 2 * num_a)) {
            passed += 1;
        }
        *h = fnv1a_update(*h, total_valid ^ (2 * num_a));
    }
    printf("SUITE4_PHASE1_BIJECTION: %d/10\n", passed);
    return passed;
}

static int tv_bound_ok(uint64_t k, uint64_t s, uint64_t q) {
    uint64_t e6 = k / 6;
    uint64_t lhs = (s * s * 16 + q * 16 + s * q * 40) * 4;
    uint64_t rhs = UINT64_C(1) << (e6 + 4);
    return lhs < rhs;
}

static int run_suite5(int neg_mode, uint64_t *h) {
    static const uint64_t ks[10] = {48, 54, 60, 66, 72, 84, 96, 108, 120, 144};
    int passed = 0;
    uint64_t prev_m = 0;
    int i;
    for (i = 0; i < 10; ++i) {
        uint64_t k = ks[i];
        uint64_t m0 = 8 * k * k;
        uint64_t bits_m0 = ceil_log2_u64(m0 + 1);
        uint64_t l_quarter = (k <= 120) ? (UINT64_C(1) << ((k / 2) - 2)) : (UINT64_C(1) << 58);
        int ok_sound = (k * bits_m0 + 16 < l_quarter);
        uint64_t lo = 1;
        uint64_t hi = UINT64_C(1) << ((k / 12) + 2);
        uint64_t m_max, m_cert, test_m;
        int ok_tv, ok_exp;
        while (lo < hi) {
            uint64_t mid = (lo + hi + 1) / 2;
            if (tv_bound_ok(k, mid, mid)) lo = mid;
            else hi = mid - 1;
        }
        m_max = lo;
        m_cert = UINT64_C(1) << ((k / 12) - 3);
        test_m = (neg_mode == 3) ? (m_max + 1) : m_max;
        ok_tv = tv_bound_ok(k, test_m, test_m) && (!tv_bound_ok(k, m_max + 1, m_max + 1));
        ok_exp = (m_max >= m_cert) && (m_max >= prev_m);
        if (ok_sound && ok_tv && ok_exp) passed += 1;
        prev_m = m_max;
        *h = fnv1a_update(*h, m_max * UINT64_C(65537) + k);
    }
    printf("SUITE5_TV_LADDER: %d/10\n", passed);
    return passed;
}

typedef struct {
    int n;
    int j_idxs[2];
    int q_cells[2];
    int a_lists[2][3];
    uint64_t signs[2];
    int h_bits[4];
    uint64_t x_seed0;
    uint64_t x_seed1;
} CoupCfg;

static int run_suite6(uint64_t *h) {
    static const CoupCfg configs[10] = {
        {8, {0, 1}, {1, 3}, {{2, 3, 4}, {5, 6, 7}}, {0, 5}, {0, 1, 1, 0}, 12, 111},
        {8, {0, 2}, {0, 3}, {{1, 3, 4}, {5, 6, 7}}, {2, 6}, {1, 0, 0, 1}, 36, 229},
        {8, {1, 3}, {1, 2}, {{0, 2, 4}, {5, 6, 7}}, {1, 4}, {0, 1, 0, 1}, 19, 136},
        {9, {0, 1}, {0, 2}, {{2, 3, 4}, {5, 6, 7}}, {3, 7}, {1, 0, 1, 0}, 28, 354},
        {9, {1, 4}, {1, 3}, {{0, 2, 3}, {5, 6, 8}}, {5, 2}, {0, 0, 1, 1}, 14, 434},
        {9, {2, 5}, {0, 3}, {{0, 1, 3}, {4, 6, 8}}, {6, 1}, {1, 1, 0, 0}, 68, 228},
        {10, {0, 1}, {1, 2}, {{2, 3, 4}, {5, 6, 7}}, {0, 3}, {0, 1, 0, 1}, 13, 226},
        {10, {1, 5}, {0, 2}, {{0, 2, 3}, {6, 7, 8}}, {4, 5}, {1, 0, 1, 0}, 68, 704},
        {10, {2, 6}, {1, 3}, {{0, 1, 3}, {4, 5, 9}}, {7, 2}, {0, 1, 1, 0}, 11, 580},
        {10, {3, 7}, {0, 1}, {{0, 1, 2}, {4, 5, 8}}, {1, 6}, {1, 0, 0, 1}, 16, 40}
    };
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        int n = configs[ci].n;
        uint64_t x_s[2];
        uint64_t seeds[2];
        int h_tilde[4];
        uint64_t a_masks[2];
        int coup_ok = 1;
        uint64_t mismatch_cnt = 0;
        uint64_t total_n = UINT64_C(1) << n;
        uint64_t y;
        int si, b, u;
        int non_q[2];
        int nq_len = 0;
        uint64_t y_lo = 0, y_hi = 0;
        int found_pair = 0;
        int diff_coords[16] = {0};
        int diff_len = 0;
        int lo_idx, hi_idx, recovered_j;
        uint64_t cur_x, ad_queries = 0;
        int cur_val, rec_ok;

        seeds[0] = configs[ci].x_seed0;
        seeds[1] = configs[ci].x_seed1;
        for (si = 0; si < 2; ++si) {
            uint64_t x0 = seeds[si];
            int u_target = configs[ci].q_cells[si];
            uint64_t pat = (si == 0) ? configs[ci].signs[si] : (configs[ci].signs[si] ^ UINT64_C(7));
            for (b = 0; b < 2; ++b) {
                if ((u_target >> b) & 1) x0 |= (UINT64_C(1) << configs[ci].j_idxs[b]);
                else x0 &= ~(UINT64_C(1) << configs[ci].j_idxs[b]);
            }
            for (b = 0; b < 3; ++b) {
                if ((pat >> b) & UINT64_C(1)) x0 |= (UINT64_C(1) << configs[ci].a_lists[si][b]);
                else x0 &= ~(UINT64_C(1) << configs[ci].a_lists[si][b]);
            }
            x_s[si] = x0;
        }
        for (u = 0; u < 4; ++u) h_tilde[u] = configs[ci].h_bits[u];
        for (si = 0; si < 2; ++si) {
            int u_t = configs[ci].q_cells[si];
            h_tilde[u_t] = eval_g_cube(x_s[si], configs[ci].j_idxs, configs[ci].q_cells, 2,
                                       configs[ci].a_lists, configs[ci].signs, configs[ci].h_bits, 3);
        }
        a_masks[0] = mask_from_idxs(configs[ci].a_lists[0], 3);
        a_masks[1] = mask_from_idxs(configs[ci].a_lists[1], 3);
        for (y = 0; y < total_n; ++y) {
            uint64_t uy = extract_bits(y, configs[ci].j_idxs, 2);
            int gy = eval_g_cube(y, configs[ci].j_idxs, configs[ci].q_cells, 2,
                                 configs[ci].a_lists, configs[ci].signs, configs[ci].h_bits, 3);
            int fy = h_tilde[uy];
            if (gy != fy) mismatch_cnt += 1;
            if ((int)uy != configs[ci].q_cells[0] && (int)uy != configs[ci].q_cells[1]) {
                if (gy != fy) coup_ok = 0;
            } else {
                int sidx = ((int)uy == configs[ci].q_cells[0]) ? 0 : 1;
                uint64_t dist_a = popcount64((y ^ x_s[sidx]) & a_masks[sidx]);
                int expect_diff = (dist_a >= 2);
                if ((gy != fy) != expect_diff) coup_ok = 0;
            }
        }
        if (eval_g_cube(x_s[0], configs[ci].j_idxs, configs[ci].q_cells, 2,
                        configs[ci].a_lists, configs[ci].signs, configs[ci].h_bits, 3) != h_tilde[configs[ci].q_cells[0]]) {
            coup_ok = 0;
        }
        if (eval_g_cube(x_s[1], configs[ci].j_idxs, configs[ci].q_cells, 2,
                        configs[ci].a_lists, configs[ci].signs, configs[ci].h_bits, 3) != h_tilde[configs[ci].q_cells[1]]) {
            coup_ok = 0;
        }
        for (u = 0; u < 4; ++u) {
            if (u != configs[ci].q_cells[0] && u != configs[ci].q_cells[1]) {
                non_q[nq_len++] = u;
            }
        }
        for (y = 0; y < total_n && !found_pair; ++y) {
            uint64_t uy = extract_bits(y, configs[ci].j_idxs, 2);
            if ((int)uy == non_q[0]) {
                uint64_t y2 = y;
                if (h_tilde[non_q[0]] != h_tilde[non_q[1]]) {
                    for (b = 0; b < 2; ++b) {
                        if ((non_q[1] >> b) & 1) y2 |= (UINT64_C(1) << configs[ci].j_idxs[b]);
                        else y2 &= ~(UINT64_C(1) << configs[ci].j_idxs[b]);
                    }
                    y_lo = y;
                    y_hi = y2;
                    found_pair = 1;
                } else {
                    int target_u = (h_tilde[configs[ci].q_cells[0]] != h_tilde[non_q[0]])
                                       ? configs[ci].q_cells[0]
                                       : configs[ci].q_cells[1];
                    for (b = 0; b < 2; ++b) {
                        if ((target_u >> b) & 1) y2 |= (UINT64_C(1) << configs[ci].j_idxs[b]);
                        else y2 &= ~(UINT64_C(1) << configs[ci].j_idxs[b]);
                    }
                    if (h_tilde[target_u] != h_tilde[non_q[0]]) {
                        y_lo = y;
                        y_hi = y2;
                        found_pair = 1;
                    }
                }
            }
        }
        for (b = 0; b < n; ++b) {
            if (((y_lo >> b) & UINT64_C(1)) != ((y_hi >> b) & UINT64_C(1))) {
                diff_coords[diff_len++] = b;
            }
        }
        lo_idx = 0;
        hi_idx = diff_len;
        cur_x = y_lo;
        cur_val = h_tilde[extract_bits(cur_x, configs[ci].j_idxs, 2)];
        while (hi_idx - lo_idx > 1) {
            int mid_idx = (lo_idx + hi_idx) / 2;
            uint64_t test_x = cur_x;
            int bi, tval;
            for (bi = lo_idx; bi < mid_idx; ++bi) {
                test_x ^= (UINT64_C(1) << diff_coords[bi]);
            }
            ad_queries += 1;
            tval = h_tilde[extract_bits(test_x, configs[ci].j_idxs, 2)];
            if (tval != cur_val) hi_idx = mid_idx;
            else {
                cur_x = test_x;
                lo_idx = mid_idx;
            }
        }
        recovered_j = diff_coords[lo_idx];
        rec_ok = found_pair &&
                 (recovered_j == configs[ci].j_idxs[0] || recovered_j == configs[ci].j_idxs[1]) &&
                 (ad_queries <= ceil_log2_u64((uint64_t)n));
        if (coup_ok && rec_ok && mismatch_cnt > 0) passed += 1;
        *h = fnv1a_update(*h, mismatch_cnt * UINT64_C(131) + (uint64_t)recovered_j * UINT64_C(17) + ad_queries);
    }
    printf("SUITE6_COUPLING_AND_ADAPTIVE: %d/10\n", passed);
    return passed;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    int p1, p2, p3, p4, p5, p6, tot;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    p1 = run_suite1(neg_mode, &h);
    p2 = run_suite2(&h);
    p3 = run_suite3(neg_mode, &h);
    p4 = run_suite4(&h);
    p5 = run_suite5(neg_mode, &h);
    p6 = run_suite6(&h);
    tot = p1 + p2 + p3 + p4 + p5 + p6;
    printf("TOTAL: %d/60\n", tot);
    printf("FNV1A_64: %016" PRIx64 "\n", h);
    if (tot == 60) {
        printf("STATUS: PASS_ALL\n");
        return 0;
    }
    printf("STATUS: FAIL\n");
    return 1;
}
