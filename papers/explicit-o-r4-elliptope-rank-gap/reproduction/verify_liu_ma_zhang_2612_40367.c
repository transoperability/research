/*
 * Elliptope SDP Rank-Gap (math.OC):
 * Float-Free Strict ISO C99 Independent Verifier for Liu, Ma, and Zhang (arXiv:2612.40367v1, Section 5).
 * Byte-for-byte identical output to verify_liu_ma_zhang_2612_40367.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int parse_negative_mode(int argc, char **argv) {
    if (argc == 1) {
        return 0;
    }
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) return 1;
        if (strcmp(argv[2], "2") == 0) return 2;
        if (strcmp(argv[2], "3") == 0) return 3;
        if (strcmp(argv[2], "4") == 0) return 4;
    }
    fprintf(stderr, "Usage: verify_liu_ma_zhang_2612_40367_c99 [--negative 1|2|3|4]\n");
    exit(2);
}

static uint32_t gf_mul(uint32_t a, uint32_t b, uint32_t mod, int t) {
    uint32_t res = 0;
    for (int i = 0; i < t; ++i) {
        if (b & 1U) {
            res ^= a;
        }
        uint32_t hi = a & (1U << (t - 1));
        a <<= 1;
        if (hi) {
            a ^= mod;
        }
        b >>= 1;
    }
    return res;
}

static uint32_t gf_pwr(uint32_t a, uint32_t e, uint32_t mod, int t) {
    uint32_t res = 1;
    uint32_t base = a;
    while (e > 0) {
        if (e & 1U) {
            res = gf_mul(res, base, mod, t);
        }
        base = gf_mul(base, base, mod, t);
        e >>= 1;
    }
    return res;
}

static void bch_columns(int d, int t, uint32_t mod, uint32_t third_deg, uint32_t fourth_deg, uint32_t *cols) {
    for (int i = 0; i < d; ++i) {
        uint32_t x = gf_pwr(2U, (uint32_t)i, mod, t);
        uint32_t p1 = x;
        uint32_t p3 = gf_pwr(x, 3U, mod, t);
        uint32_t p5 = gf_pwr(x, third_deg, mod, t);
        uint32_t p7 = gf_pwr(x, fourth_deg, mod, t);
        cols[i] = p1 | (p3 << t) | (p5 << (2 * t)) | (p7 << (3 * t));
    }
}

static int check_even_k_indep(const uint32_t *cols, int d, int k) {
    if (k == 2) {
        for (int i = 0; i < d; ++i)
            for (int j = i + 1; j < d; ++j)
                if ((cols[i] ^ cols[j]) == 0U) return 0;
        return 1;
    }
    if (k == 4) {
        for (int i0 = 0; i0 < d; ++i0)
            for (int i1 = i0 + 1; i1 < d; ++i1) {
                uint32_t x1 = cols[i0] ^ cols[i1];
                for (int i2 = i1 + 1; i2 < d; ++i2) {
                    uint32_t x2 = x1 ^ cols[i2];
                    for (int i3 = i2 + 1; i3 < d; ++i3)
                        if ((x2 ^ cols[i3]) == 0U) return 0;
                }
            }
        return 1;
    }
    if (k == 6) {
        for (int i0 = 0; i0 < d; ++i0)
            for (int i1 = i0 + 1; i1 < d; ++i1) {
                uint32_t x1 = cols[i0] ^ cols[i1];
                for (int i2 = i1 + 1; i2 < d; ++i2) {
                    uint32_t x2 = x1 ^ cols[i2];
                    for (int i3 = i2 + 1; i3 < d; ++i3) {
                        uint32_t x3 = x2 ^ cols[i3];
                        for (int i4 = i3 + 1; i4 < d; ++i4) {
                            uint32_t x4 = x3 ^ cols[i4];
                            for (int i5 = i4 + 1; i5 < d; ++i5)
                                if ((x4 ^ cols[i5]) == 0U) return 0;
                        }
                    }
                }
            }
        return 1;
    }
    if (k == 8) {
        for (int i0 = 0; i0 < d; ++i0)
            for (int i1 = i0 + 1; i1 < d; ++i1) {
                uint32_t x1 = cols[i0] ^ cols[i1];
                for (int i2 = i1 + 1; i2 < d; ++i2) {
                    uint32_t x2 = x1 ^ cols[i2];
                    for (int i3 = i2 + 1; i3 < d; ++i3) {
                        uint32_t x3 = x2 ^ cols[i3];
                        for (int i4 = i3 + 1; i4 < d; ++i4) {
                            uint32_t x4 = x3 ^ cols[i4];
                            for (int i5 = i4 + 1; i5 < d; ++i5) {
                                uint32_t x5 = x4 ^ cols[i5];
                                for (int i6 = i5 + 1; i6 < d; ++i6) {
                                    uint32_t x6 = x5 ^ cols[i6];
                                    for (int i7 = i6 + 1; i7 < d; ++i7)
                                        if ((x6 ^ cols[i7]) == 0U) return 0;
                                }
                            }
                        }
                    }
                }
            }
        return 1;
    }
    return 0;
}

static int ceil_bitlen_2r_plus_1(int64_t r) {
    int64_t target = 2 * r + 1;
    int t = 1;
    int64_t p = 2;
    while (p < target) {
        p <<= 1;
        t += 1;
    }
    return t;
}

static void check_rademacher_identity(int d, const int64_t mat[6][6], int64_t kurt_cap,
                                      int *id_ok, int *kurt_ok, int64_t *s_exact_out, int64_t *e4_out) {
    int64_t n_states = (int64_t)1 << d;
    int64_t sum_s2 = 0;
    int64_t sum_s4 = 0;
    for (int64_t mask = 0; mask < n_states; ++mask) {
        int64_t s = 0;
        for (int i = 0; i < d; ++i) {
            int64_t si = ((mask >> i) & 1) ? 1 : -1;
            for (int j = i + 1; j < d; ++j) {
                int64_t sj = ((mask >> j) & 1) ? 1 : -1;
                s += mat[i][j] * si * sj;
            }
        }
        int64_t s2 = s * s;
        sum_s2 += s2;
        sum_s4 += s2 * s2;
    }

    int64_t s_exact = 0;
    int64_t e4 = 0;
    int64_t r2_sum = 0;
    for (int i = 0; i < d; ++i) {
        int64_t row_sq = 0;
        for (int j = 0; j < d; ++j) {
            int64_t v = mat[i][j];
            row_sq += v * v;
            if (j > i) {
                s_exact += v * v;
                e4 += v * v * v * v;
            }
        }
        r2_sum += row_sq * row_sq;
    }

    int64_t b2[6][6];
    for (int i = 0; i < d; ++i) {
        for (int j = 0; j < d; ++j) {
            int64_t acc = 0;
            for (int k = 0; k < d; ++k) {
                acc += mat[i][k] * mat[k][j];
            }
            b2[i][j] = acc;
        }
    }
    int64_t tr_b4 = 0;
    for (int i = 0; i < d; ++i)
        for (int j = 0; j < d; ++j)
            tr_b4 += b2[i][j] * b2[j][i];

    int64_t pred_s2 = s_exact * n_states;
    int64_t pred_s4 = (3 * s_exact * s_exact + 3 * tr_b4 + 4 * e4 - 6 * r2_sum) * n_states;
    *id_ok = (sum_s2 == pred_s2 && sum_s4 == pred_s4) ? 1 : 0;
    *kurt_ok = (sum_s4 <= kurt_cap * s_exact * s_exact * n_states) ? 1 : 0;
    *s_exact_out = s_exact;
    *e4_out = sum_s4 / n_states;
}

static void verify_two_orbit_idempotent(int d, int *two_des_ok, int *m_total, int *h_sz) {
    int H = 1 << (d - 1);
    int hyps[64][8];
    for (int mask = 0; mask < H; ++mask) {
        hyps[mask][0] = 1;
        for (int k = 0; k < d - 1; ++k) {
            hyps[mask][k + 1] = ((mask >> k) & 1) ? 1 : -1;
        }
    }
    int ok = 1;
    for (int a = 0; a < d; ++a) {
        for (int b = 0; b < d; ++b) {
            int acc = 0;
            for (int idx = 0; idx < H; ++idx) {
                acc += hyps[idx][a] * hyps[idx][b];
            }
            int target = (a == b) ? H : 0;
            if (acc != target) ok = 0;
        }
    }
    *two_des_ok = ok;
    *m_total = d + H;
    *h_sz = H;
}

int main(int argc, char **argv) {
    int neg = parse_negative_mode(argc, argv);
    int all_ok = 1;

    printf("BCH_EVEN_8WISE_CHECKS:\n");
    uint32_t third_deg = (neg == 1) ? 2U : 5U;
    uint32_t fourth_deg = (neg == 1) ? 4U : 7U;
    const int bch_d[4] = {7, 8, 10, 15};
    const int bch_t[4] = {3, 4, 4, 4};
    const uint32_t bch_mod[4] = {11U, 19U, 19U, 19U};
    const int bch_mk[4] = {6, 8, 8, 4};
    for (int c = 0; c < 4; ++c) {
        uint32_t cols[16];
        bch_columns(bch_d[c], bch_t[c], bch_mod[c], third_deg, fourth_deg, cols);
        int ok_all = 1;
        for (int k = 2; k <= bch_mk[c]; k += 2) {
            if (check_even_k_indep(cols, bch_d[c], k) == 0) ok_all = 0;
        }
        if (ok_all == 0) all_ok = 0;
        printf("BCH d=%d t=%d max_even_k=%d antipodal_size=%lld ok=%d\n",
               bch_d[c], bch_t[c], bch_mk[c], (long long)((int64_t)1 << (4 * bch_t[c])), ok_all);
    }

    printf("POLYNOMIAL_M_R_BOUNDS:\n");
    int64_t gap_den = (neg == 3) ? 68 : 69;
    int m_poly_ok = 1, gap_ok = 1, bp_ok = 1;
    for (int64_t r = 1; r <= 50; ++r) {
        int t = ceil_bitlen_2r_plus_1(r);
        int64_t q = (int64_t)1 << t;
        int64_t bch_sz = q * q * q * q;
        int64_t full_sz = (r <= 20) ? ((int64_t)1 << (2 * r - 1)) : (bch_sz + 1);
        int64_t m_r = 2 * r + ((full_sz < bch_sz) ? full_sz : bch_sz);
        int64_t bound = 256 * r * r * r * r + 2 * r;
        if ((((int64_t)1 << t) - 1) < 2 * r || q > 4 * r || m_r > bound) m_poly_ok = 0;
        if (gap_den * (272 * r - 1) < 18496 * r) gap_ok = 0;
        int64_t bp = ((r + 1) * (r + 2)) / 2;
        if (2 * bp != (r + 1) * (r + 2) || m_r < bp) bp_ok = 0;
        if (r == 1 || r == 2 || r == 3 || r == 4 || r == 8 || r == 16 || r == 32 || r == 50) {
            printf("MR r=%lld d=%lld t=%d M_r=%lld bound=%lld bp_lower=%lld\n",
                   (long long)r, (long long)(2 * r), t, (long long)m_r, (long long)bound, (long long)bp);
        }
    }
    if (m_poly_ok == 0 || gap_ok == 0 || bp_ok == 0) all_ok = 0;
    printf("POLY_SUMMARY m_poly_ok=%d gap_den=%lld gap_ok=%d bp_ok=%d\n",
           m_poly_ok, (long long)gap_den, gap_ok, bp_ok);

    printf("RADEMACHER_CHAOS_4TH_MOMENT:\n");
    int64_t kurt_cap = (neg == 2) ? 14 : 15;
    const char *names[5] = {"K4", "W4", "K5", "W5", "K6"};
    const int dims[5] = {4, 4, 5, 5, 6};
    const int64_t mats[5][6][6] = {
        {
            {0, 1, 1, 1, 0, 0},
            {1, 0, 1, 1, 0, 0},
            {1, 1, 0, 1, 0, 0},
            {1, 1, 1, 0, 0, 0},
            {0, 0, 0, 0, 0, 0},
            {0, 0, 0, 0, 0, 0}
        },
        {
            {0, 2, -1, 3, 0, 0},
            {2, 0, 4, -2, 0, 0},
            {-1, 4, 0, 1, 0, 0},
            {3, -2, 1, 0, 0, 0},
            {0, 0, 0, 0, 0, 0},
            {0, 0, 0, 0, 0, 0}
        },
        {
            {0, 1, 1, 1, 1, 0},
            {1, 0, 1, 1, 1, 0},
            {1, 1, 0, 1, 1, 0},
            {1, 1, 1, 0, 1, 0},
            {1, 1, 1, 1, 0, 0},
            {0, 0, 0, 0, 0, 0}
        },
        {
            {0, 3, -2, 1, 0, 0},
            {3, 0, 1, -1, 2, 0},
            {-2, 1, 0, 4, -3, 0},
            {1, -1, 4, 0, 2, 0},
            {0, 2, -3, 2, 0, 0},
            {0, 0, 0, 0, 0, 0}
        },
        {
            {0, 1, 1, 1, 1, 1},
            {1, 0, 1, 1, 1, 1},
            {1, 1, 0, 1, 1, 1},
            {1, 1, 1, 0, 1, 1},
            {1, 1, 1, 1, 0, 1},
            {1, 1, 1, 1, 1, 0}
        }
    };
    for (int i = 0; i < 5; ++i) {
        int id_ok = 0, k_ok = 0;
        int64_t s_ex = 0, e4_ex = 0;
        check_rademacher_identity(dims[i], mats[i], kurt_cap, &id_ok, &k_ok, &s_ex, &e4_ex);
        if (id_ok == 0 || k_ok == 0) all_ok = 0;
        printf("CHAOS %s d=%d s=%lld E_S4=%lld id_ok=%d kurt_ok=%d\n",
               names[i], dims[i], (long long)s_ex, (long long)e4_ex, id_ok, k_ok);
    }

    const int64_t kd_ds[3] = {10, 50, 100};
    for (int idx = 0; idx < 3; ++idx) {
        int64_t d = kd_ds[idx];
        int64_t dm1 = d - 1;
        int64_t num4 = 3 * d * d * dm1 * dm1
                     + 12 * dm1 * dm1 * dm1 * dm1
                     + 12 * dm1
                     + 8 * d * dm1
                     - 24 * d * dm1 * dm1;
        int64_t den4 = d * d * dm1 * dm1;
        int64_t gap_fac = 4 * d * dm1 * (12 * d - 17);
        int fac_ok = (15 * den4 - num4 == gap_fac && gap_fac > 0) ? 1 : 0;
        int cap_ok = (num4 <= kurt_cap * den4) ? 1 : 0;
        if (fac_ok == 0 || cap_ok == 0) all_ok = 0;
        printf("KD_ASYMP d=%lld num4=%lld den4=%lld fac_ok=%d cap_ok=%d\n",
               (long long)d, (long long)num4, (long long)den4, fac_ok, cap_ok);
    }

    printf("TWO_ORBIT_EXACT_CHECKS:\n");
    for (int r_val = 1; r_val <= 3; ++r_val) {
        int ok2 = 0, m_tot = 0, h_sz = 0;
        verify_two_orbit_idempotent(2 * r_val, &ok2, &m_tot, &h_sz);
        if (ok2 == 0) all_ok = 0;
        printf("ORBIT r=%d d=%d m=%d H=%d two_design_idemp_ok=%d\n",
               r_val, 2 * r_val, m_tot, h_sz, ok2);
    }

    int64_t best_x = 0, best_y = 0;
    for (int mask = 0; mask < 16; ++mask) {
        int64_t e0 = (mask & 1) ? 1 : -1;
        int64_t e1 = (mask & 2) ? 1 : -1;
        int64_t e2 = (mask & 4) ? 1 : -1;
        int64_t e3 = (mask & 8) ? 1 : -1;
        int64_t ax = 4 * e0;
        int64_t bx = 15 * (e2 + e3);
        int64_t ay = 4 * e1;
        int64_t by = 15 * (e2 - e3);
        int64_t xv = ax * ax + 2 * bx * bx + ay * ay + 2 * by * by;
        int64_t yv = 2 * ax * bx + 2 * ay * by;
        int64_t dx = xv - best_x;
        int64_t dy = yv - best_y;
        int gt = 0;
        if (dx >= 0 && dy >= 0) {
            gt = (dx > 0 || dy > 0) ? 1 : 0;
        } else if (dx <= 0 && dy <= 0) {
            gt = 0;
        } else if (dx > 0 && dy < 0) {
            gt = (dx * dx > 2 * dy * dy) ? 1 : 0;
        } else {
            gt = (2 * dy * dy > dx * dx) ? 1 : 0;
        }
        if (gt) {
            best_x = xv;
            best_y = yv;
        }
    }
    int r1_exact_ok = (best_x == 1832 && best_y == 240 && (int64_t)2 * 3000 * 3000 < (int64_t)4266 * 4266) ? 1 : 0;
    int64_t k3_best = 0;
    for (int mask = 0; mask < 8; ++mask) {
        int64_t e0 = (mask & 1) ? 1 : -1;
        int64_t e1 = (mask & 2) ? 1 : -1;
        int64_t e2 = (mask & 4) ? 1 : -1;
        int64_t s = e0 + e1 + e2;
        int64_t val = 9 - s * s;
        if (val > k3_best) k3_best = val;
    }
    int k3_ok = (k3_best == 8) ? 1 : 0;
    if (r1_exact_ok == 0 || k3_ok == 0) all_ok = 0;
    printf("R1_EXACT best_X=%lld best_Y=%lld r1_exact_ok=%d K3_val1=%lld k3_ok=%d\n",
           (long long)best_x, (long long)best_y, r1_exact_ok, (long long)k3_best, k3_ok);

    printf("DIAGONAL_RELAXATION_DICHOTOMY:\n");
    int eta_persist_ok = 1, eta_collapse_ok = 1;
    const int64_t rs[5] = {1, 2, 3, 5, 10};
    for (int i = 0; i < 5; ++i) {
        int64_t rv = rs[i];
        int64_t lhs = (138 * rv + 1) * (69 * rv - 1);
        int64_t rhs = (138 * rv - 1) * (69 * rv);
        if (lhs > rhs) eta_persist_ok = 0;
        int64_t mut = (neg == 4 && rv == 1) ? 1 : 0;
        int64_t w_sum_num = 2 * (rv * 2) + 15 * (2 * rv) + mut;
        int64_t w_sum_den = 17 * 2 * rv;
        if (w_sum_num != w_sum_den) eta_collapse_ok = 0;
    }
    if (eta_persist_ok == 0 || eta_collapse_ok == 0) all_ok = 0;
    printf("DICHOTOMY eta_persist_ok=%d eta_collapse_ok=%d\n", eta_persist_ok, eta_collapse_ok);

    if (all_ok) {
        printf("ALL_CHECKS_PASS\n");
        return 0;
    }
    printf("CHECK_FAILED\n");
    return 1;
}
