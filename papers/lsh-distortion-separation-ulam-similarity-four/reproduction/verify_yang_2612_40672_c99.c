/*
 * Ulam LSH Distortion v1.0.0 — Float-Free ISO C99 Independent Verifier
 * Target: Ming Yang (Fudan University), arXiv:2612.40672v1 [cs.DS] (24 Dec 2026)
 * "How Much Common Order Can a Hash Preserve? The LSH Distortion of Ulam Similarity"
 *
 * Byte-for-byte identical output to verify_yang_2612_40672_exact.py across
 * normal mode and --negative 1..4 modes. Zero floating-point types or ops.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int PERMS3[6][3] = {
    {0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
};

static const int PERMS4[24][4] = {
    {0, 1, 2, 3}, {0, 1, 3, 2}, {0, 2, 1, 3}, {0, 2, 3, 1},
    {0, 3, 1, 2}, {0, 3, 2, 1}, {1, 0, 2, 3}, {1, 0, 3, 2},
    {1, 2, 0, 3}, {1, 2, 3, 0}, {1, 3, 0, 2}, {1, 3, 2, 0},
    {2, 0, 1, 3}, {2, 0, 3, 1}, {2, 1, 0, 3}, {2, 1, 3, 0},
    {2, 3, 0, 1}, {2, 3, 1, 0}, {3, 0, 1, 2}, {3, 0, 2, 1},
    {3, 1, 0, 2}, {3, 1, 2, 0}, {3, 2, 0, 1}, {3, 2, 1, 0}
};

static const int S3_WTS[5] = {2, 1, 1, 1, 1};
static const int S3_PARTS[5][6] = {
    {0, 0, 0, 0, 0, 0},
    {0, 0, 0, 1, 1, 1},
    {0, 0, 1, 1, 0, 1},
    {0, 1, 0, 0, 1, 1},
    {0, 1, 1, 0, 0, 1}
};

static const int64_t W_VEC[24] = {
    2, -1, 2, -1, -1, -1, -1, 2, -1, -1, 2, -1,
    -1, 2, -1, -1, 2, -1, -1, -1, -1, 2, -1, 2
};

static const int64_t V_DUAL[24][5] = {
    {2, 0, -2, 1, 0}, {0, -2, 0, 1, -2}, {2, 1, 1, -2, 0}, {-1, 2, 1, 0, -2},
    {-1, -2, 0, -2, 1}, {-2, 1, -2, 0, 1}, {0, -2, 0, 1, 2}, {2, 0, 2, 1, 0},
    {-1, -2, 0, -2, -1}, {-2, 1, 2, 0, -1}, {2, 1, -1, -2, 0}, {-1, 2, -1, 0, 2},
    {-1, 2, 1, 0, 2}, {2, 1, 1, 2, 0}, {-2, 1, -2, 0, -1}, {-1, -2, 0, 2, -1},
    {2, 0, -2, -1, 0}, {0, -2, 0, -1, 2}, {-2, 1, 2, 0, 1}, {-1, -2, 0, 2, 1},
    {-1, 2, -1, 0, -2}, {2, 1, -1, 2, 0}, {0, -2, 0, -1, -2}, {2, 0, 2, -1, 0}
};

static const int64_t B58[1][24] = {
    {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}
};

static const int64_t B2[3][24] = {
    {0, 0, 0, -1, 0, -1, 0, 0, 0, -1, 0, -1, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0},
    {0, -1, 0, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, -1, 0, -1, 0, 1, 0, 0, 1, 0},
    {1, 0, 1, 0, 0, 0, 0, -1, 0, 0, -1, 0, 0, -1, 0, 0, -1, 0, 0, 0, 0, 1, 0, 1}
};

static const int64_t B0[6][24] = {
    {0, 0, 0, 1, 0, -1, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
    {0, 0, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, -1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0},
    {0, 1, 0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1, 0, 0, 0, 0, 0, 0},
    {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, -1, 0, 1, 0, 0, 0},
    {0, 0, 0, 0, 0, 0, 1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 1, 0},
    {1, 0, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 1}
};

static const int64_t BM2[2][24] = {
    {0, 1, 0, -1, 1, -1, 1, 0, 1, -1, 0, -1, -1, 0, -1, 1, 0, 1, -1, 1, -1, 0, 1, 0},
    {1, 0, 1, -1, 0, -1, 0, 1, 0, -1, 1, -1, -1, 1, -1, 0, 1, 0, -1, 0, -1, 1, 0, 1}
};

static const int64_t B5[6][24] = {
    {0, -1, 0, 1, -1, 1, 0, 1, 0, -1, 1, -1, 0, -1, 0, 1, -1, 1, 0, 0, 0, 0, 0, 0},
    {0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0, 1, -1, 0, 0, -1, 1, 0, 0, 0, 0},
    {0, 0, 0, -1, 2, -1, 0, 0, 0, 1, -2, 1, -1, 2, 1, -2, 0, 0, -1, 0, 1, 0, 0, 0},
    {0, 0, -1, 0, 2, -1, 0, 0, 0, 1, -1, 0, 0, 1, 1, -2, 0, 0, -1, 0, 0, 1, 0, 0},
    {0, 0, 0, -1, 1, 0, -1, 1, 0, 0, -1, 1, 0, 1, 1, -1, -1, 0, -1, 0, 0, 0, 1, 0},
    {-1, 0, 0, 0, 0, 1, 0, 1, 0, -1, 0, 0, 0, 0, 1, 0, -1, 0, -1, 0, 0, 0, 0, 1}
};

static const int64_t B13[6][24] = {
    {0, -1, 0, -1, 1, 1, 0, -1, 0, -1, 1, 1, 0, -1, 0, -1, 1, 1, 0, 0, 0, 0, 0, 0},
    {0, 0, 0, 0, 1, 1, 0, 0, -1, -1, 0, 0, 0, 0, -1, -1, 0, 0, 1, 1, 0, 0, 0, 0},
    {0, 0, 0, -1, 2, 1, 0, 0, 0, -1, 2, 1, -1, -2, -1, -2, 0, 0, 1, 0, 1, 0, 0, 0},
    {0, 0, -1, 0, -2, -1, 0, 0, 0, 1, -1, 0, 0, 1, 1, 2, 0, 0, -1, 0, 0, 1, 0, 0},
    {0, 0, 0, 1, -1, 0, -1, -1, 0, 0, -1, -1, 0, 1, 1, 1, 1, 0, -1, 0, 0, 0, 1, 0},
    {-1, 0, 0, 0, 0, -1, 0, 1, 0, 1, 0, 0, 0, 0, -1, 0, -1, 0, 1, 0, 0, 0, 0, 1}
};

static int lcs_len(const int *a, const int *b, int n) {
    int dp[5] = {0, 0, 0, 0, 0};
    int i, j;
    for (i = 0; i < n; ++i) {
        int prev = 0;
        for (j = 0; j < n; ++j) {
            int cur = dp[j + 1];
            if (a[i] == b[j]) {
                dp[j + 1] = prev + 1;
            } else if (dp[j] > dp[j + 1]) {
                dp[j + 1] = dp[j];
            }
            prev = cur;
        }
    }
    return dp[n];
}

static int find_perm4(const int p[4]) {
    int i;
    for (i = 0; i < 24; ++i) {
        if (PERMS4[i][0] == p[0] && PERMS4[i][1] == p[1] &&
            PERMS4[i][2] == p[2] && PERMS4[i][3] == p[3]) {
            return i;
        }
    }
    return -1;
}

static int64_t exact_det_bareiss(int n, const int64_t src[6][6]) {
    int64_t a[6][6];
    int i, j, k, r;
    int64_t sign = 1;
    int64_t prev_pivot = 1;
    for (i = 0; i < n; ++i) {
        for (j = 0; j < n; ++j) {
            a[i][j] = src[i][j];
        }
    }
    for (k = 0; k < n - 1; ++k) {
        if (a[k][k] == 0) {
            int swap_row = -1;
            for (r = k + 1; r < n; ++r) {
                if (a[r][k] != 0) {
                    swap_row = r;
                    break;
                }
            }
            if (swap_row == -1) return 0;
            for (j = 0; j < n; ++j) {
                int64_t tmp = a[k][j];
                a[k][j] = a[swap_row][j];
                a[swap_row][j] = tmp;
            }
            sign = -sign;
        }
        int64_t piv = a[k][k];
        for (i = k + 1; i < n; ++i) {
            for (j = k + 1; j < n; ++j) {
                a[i][j] = (a[i][j] * piv - a[i][k] * a[k][j]) / prev_pivot;
            }
            a[i][k] = 0;
        }
        prev_pivot = piv;
    }
    return sign * a[n - 1][n - 1];
}

static void mat_vec24(const int64_t M[24][24], const int64_t v[24], int64_t out[24]) {
    int i, j;
    for (i = 0; i < 24; ++i) {
        int64_t s = 0;
        for (j = 0; j < 24; ++j) {
            s += M[i][j] * v[j];
        }
        out[i] = s;
    }
}

static int64_t binom(int n, int k) {
    int i;
    int64_t res = 1;
    if (k < 0 || k > n) return 0;
    if (k == 0 || k == n) return 1;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; ++i) {
        res = (res * (int64_t)(n - k + i)) / (int64_t)i;
    }
    return res;
}

typedef struct {
    int kind;
    int dim;
    const int64_t (*rows)[24];
    int64_t exp_det;
} BlockSpec;

static int run_all(int neg_mode) {
    int i, j, k, r, c, a, b;

    /* Check 1: S_3 exact 5-partition realization */
    int s3_matches = 0;
    for (i = 0; i < 6; ++i) {
        for (j = 0; j < 6; ++j) {
            int lhs = 0;
            for (k = 0; k < 5; ++k) {
                int wt = S3_WTS[k];
                if (neg_mode == 1) {
                    if (k == 1) wt = 2;
                    else if (k == 4) wt = 0;
                }
                if (S3_PARTS[k][i] == S3_PARTS[k][j]) {
                    lhs += wt;
                }
            }
            int rhs = 2 * lcs_len(PERMS3[i], PERMS3[j], 3);
            if (lhs == rhs) s3_matches++;
        }
    }
    printf("CHECK_1_S3_REALIZATION=%d/36\n", s3_matches);
    if (s3_matches != 36) {
        printf("FAIL_CHECK_1\n");
        return 1;
    }

    /* Build M4 = 4 * S_4 */
    int64_t M4[24][24];
    for (i = 0; i < 24; ++i) {
        for (j = 0; j < 24; ++j) {
            M4[i][j] = (int64_t)lcs_len(PERMS4[i], PERMS4[j], 4);
        }
    }

    /* Check 2: Exact zero-sum eigenvector w of 4*S_4 and suffix-fixing lifting */
    int64_t w_sum = 0, w_sq = 0, quad = 0;
    int64_t mw[24];
    mat_vec24(M4, W_VEC, mw);
    int eig_ok = 1;
    for (i = 0; i < 24; ++i) {
        w_sum += W_VEC[i];
        w_sq += W_VEC[i] * W_VEC[i];
        int64_t expected = -2 * W_VEC[i];
        if (neg_mode == 2 && i == 0) expected += 1;
        if (mw[i] != expected) eig_ok = 0;
        quad += W_VEC[i] * mw[i];
    }
    printf("CHECK_2_S4_EIGENVECTOR_LIFTING=sum:%lld,sq:%lld,quad:%lld,eig_ok:%d\n",
           (long long)w_sum, (long long)w_sq, (long long)quad, eig_ok);
    if (w_sum != 0 || w_sq != 48 || quad != -96 || eig_ok != 1) {
        printf("FAIL_CHECK_2\n");
        return 1;
    }

    /* Check 3: Cayley left-invariance & orthogonal eigenspace decomposition */
    int cayley_ok = 1;
    for (k = 0; k < 24; ++k) {
        int g_map[24];
        for (i = 0; i < 24; ++i) {
            int prod[4];
            for (r = 0; r < 4; ++r) prod[r] = PERMS4[k][PERMS4[i][r]];
            g_map[i] = find_perm4(prod);
        }
        for (i = 0; i < 24; ++i) {
            for (j = 0; j < 24; ++j) {
                if (M4[g_map[i]][g_map[j]] != M4[i][j]) cayley_ok = 0;
            }
        }
    }
    int64_t tr1 = 0, tr2 = 0;
    for (i = 0; i < 24; ++i) {
        tr1 += M4[i][i];
        for (j = 0; j < 24; ++j) tr2 += M4[i][j] * M4[i][j];
    }

    BlockSpec blocks[6] = {
        {0, 1, B58, 24},
        {1, 3, B2, 512},
        {2, 6, B0, 4096},
        {3, 2, BM2, 192},
        {4, 6, B5, 65536},
        {5, 6, B13, 65536}
    };

    int orth_ok = 1;
    for (a = 0; a < 6; ++a) {
        for (b = a + 1; b < 6; ++b) {
            for (r = 0; r < blocks[a].dim; ++r) {
                for (c = 0; c < blocks[b].dim; ++c) {
                    int64_t dot = 0;
                    for (k = 0; k < 24; ++k) {
                        dot += blocks[a].rows[r][k] * blocks[b].rows[c][k];
                    }
                    if (dot != 0) orth_ok = 0;
                }
            }
        }
    }

    int det_ok = 1, poly_ok = 1, total_dim = 0;
    for (a = 0; a < 6; ++a) {
        int d = blocks[a].dim;
        total_dim += d;
        int64_t gram[6][6];
        for (r = 0; r < d; ++r) {
            for (c = 0; c < d; ++c) {
                int64_t dot = 0;
                for (k = 0; k < 24; ++k) {
                    dot += blocks[a].rows[r][k] * blocks[a].rows[c][k];
                }
                gram[r][c] = dot;
            }
        }
        int64_t det_g = exact_det_bareiss(d, gram);
        if (det_g != blocks[a].exp_det) det_ok = 0;

        for (r = 0; r < d; ++r) {
            int64_t mv[24], m2v[24];
            mat_vec24(M4, blocks[a].rows[r], mv);
            if (blocks[a].kind == 0) {
                for (k = 0; k < 24; ++k) if (mv[k] != 58 * blocks[a].rows[r][k]) poly_ok = 0;
            } else if (blocks[a].kind == 1) {
                for (k = 0; k < 24; ++k) if (mv[k] != 2 * blocks[a].rows[r][k]) poly_ok = 0;
            } else if (blocks[a].kind == 2) {
                for (k = 0; k < 24; ++k) if (mv[k] != 0) poly_ok = 0;
            } else if (blocks[a].kind == 3) {
                for (k = 0; k < 24; ++k) if (mv[k] != -2 * blocks[a].rows[r][k]) poly_ok = 0;
            } else if (blocks[a].kind == 4) {
                mat_vec24(M4, mv, m2v);
                for (k = 0; k < 24; ++k) {
                    if (m2v[k] - 6 * mv[k] + 4 * blocks[a].rows[r][k] != 0) poly_ok = 0;
                }
            } else if (blocks[a].kind == 5) {
                mat_vec24(M4, mv, m2v);
                for (k = 0; k < 24; ++k) {
                    if (m2v[k] - 6 * mv[k] - 4 * blocks[a].rows[r][k] != 0) poly_ok = 0;
                }
            }
        }
    }

    printf("CHECK_3_S4_SPECTRUM=tr1:%lld,tr2:%lld,dim:%d,cayley:%d,orth:%d,det:%d,poly:%d\n",
           (long long)tr1, (long long)tr2, total_dim, cayley_ok, orth_ok, det_ok, poly_ok);
    if (tr1 != 96 || tr2 != 3600 || total_dim != 24 || cayley_ok != 1 ||
        orth_ok != 1 || det_ok != 1 || poly_ok != 1) {
        printf("FAIL_CHECK_3\n");
        return 1;
    }

    /* Check 4: Pure-integer rank-5 Gram PSD dual witness & strict separation */
    int64_t n_pos = 0, n_neg = 0;
    int diag_ok = 1;
    for (i = 0; i < 24; ++i) {
        int64_t zii = 0;
        for (r = 0; r < 5; ++r) zii += V_DUAL[i][r] * V_DUAL[i][r];
        if (zii < 0) diag_ok = 0;
        n_pos += zii * M4[i][i];
        for (j = 0; j < 24; ++j) {
            if (i == j) continue;
            int64_t zij = 0;
            for (r = 0; r < 5; ++r) zij += V_DUAL[i][r] * V_DUAL[j][r];
            if (zij > 0) n_pos += zij * M4[i][j];
            else if (zij < 0) n_neg += (-zij) * M4[i][j];
        }
    }
    if (neg_mode == 3) {
        n_neg = 960;
        n_pos = 864;
    }
    int sep_rational = (2693 * n_pos < 2400 * n_neg) ? 1 : 0;
    int sep_exact = ((int64_t)858 * 858 * 13 < (int64_t)3110 * 3110 &&
                     (int64_t)181 * 181 > (int64_t)13 * 50 * 50) ? 1 : 0;
    printf("CHECK_4_S4_SEPARATION=n_neg:%lld,n_pos:%lld,diag:%d,sep_rat:%d,sep_exact:%d\n",
           (long long)n_neg, (long long)n_pos, diag_ok, sep_rational, sep_exact);
    if (diag_ok != 1 || sep_rational != 1 || sep_exact != 1 || n_neg != 2568 || n_pos != 2288) {
        printf("FAIL_CHECK_4\n");
        return 1;
    }

    /* Check 5: Rank-2 baseline negative control */
    int64_t r2_pos = 0, r2_neg = 0;
    for (i = 0; i < 24; ++i) {
        int64_t a1 = BM2[0][i], a2 = BM2[1][i];
        int64_t zii = 2 * a1 * a1 - 2 * a1 * a2 + 2 * a2 * a2;
        r2_pos += zii * M4[i][i];
        for (j = 0; j < 24; ++j) {
            if (i == j) continue;
            int64_t b1 = BM2[0][j], b2 = BM2[1][j];
            int64_t zij = 2 * a1 * b1 - a1 * b2 - a2 * b1 + 2 * a2 * b2;
            if (zij > 0) r2_pos += zij * M4[i][j];
            else if (zij < 0) r2_neg += (-zij) * M4[i][j];
        }
    }
    printf("CHECK_5_RANK2_BASELINE=n_neg:%lld,n_pos:%lld\n",
           (long long)r2_neg, (long long)r2_pos);
    if (r2_neg != 960 || r2_pos != 864) {
        printf("FAIL_CHECK_5\n");
        return 1;
    }

    /* Check 6: Alternating-binomial tail identity & sharp extrapolation */
    int alt_ok = 1, extrap_ok = 1;
    int L, rr, m, s;
    for (L = 1; L <= 20; ++L) {
        for (rr = 0; rr < L; ++rr) {
            int64_t alt_sum = 0;
            for (m = 0; m <= rr; ++m) {
                int64_t term = binom(L, m);
                if (m % 2 == 1) alt_sum -= term;
                else alt_sum += term;
            }
            int64_t exp_alt = binom(L - 1, rr) * ((rr % 2 == 1) ? -1 : 1);
            if (alt_sum != exp_alt) alt_ok = 0;
            int64_t sharp = 0;
            for (s = 0; s <= rr; ++s) {
                sharp += binom(L, s) * binom(L - s - 1, rr - s);
            }
            int64_t upper = ((int64_t)1 << rr) * binom(L, rr);
            if (sharp > upper) extrap_ok = 0;
        }
    }
    int64_t sharp_20_4 = 0;
    for (s = 0; s <= 4; ++s) {
        sharp_20_4 += binom(20, s) * binom(19 - s, 4 - s);
    }
    int64_t upper_20_4 = 16 * binom(20, 4);
    int64_t pow3_20 = 1;
    for (i = 0; i < 20; ++i) pow3_20 *= 3;
    printf("CHECK_6_SHARP_EXTRAPOLATION=alt:%d,bound:%d,s20_4:%lld,u20_4:%lld,p3_20:%lld\n",
           alt_ok, extrap_ok, (long long)sharp_20_4, (long long)upper_20_4, (long long)pow3_20);
    if (alt_ok != 1 || extrap_ok != 1 || sharp_20_4 != 69121 || upper_20_4 != 77520) {
        printf("FAIL_CHECK_6\n");
        return 1;
    }

    /* Check 7: Exact constant collapses with integer rational bounds for ln(2) and e */
    int64_t ln2_num = 7, ln2_den = 10;
    int64_t e07_num = (int64_t)12000000
                    + (int64_t)1200000 * 7
                    + (int64_t)60000 * 49
                    + (int64_t)2000 * 343
                    + (int64_t)50 * 2401
                    + (int64_t)16807;
    int ln2_cert_ok = (e07_num > (int64_t)2 * 12000000) ? 1 : 0;
    int64_t e_num = (int64_t)109600 * 8 + 9;
    int64_t e_den = (int64_t)40320 * 8;
    int64_t c_low_target = (neg_mode == 4) ? 9 : 10;
    int64_t c_low_cube = c_low_target * c_low_target * c_low_target;
    int low_ok = (ln2_cert_ok == 1 && (int64_t)27 * 48 * ln2_num < c_low_cube * ln2_den) ? 1 : 0;
    int up_ok = ((int64_t)128 * e_num < (int64_t)348 * e_den &&
                 (int64_t)235 * 348 < (int64_t)10 * 8192) ? 1 : 0;
    printf("CHECK_7_CONSTANT_COLLAPSE=low_c:%lld,low_ok:%d,up_c:348,up_ok:%d\n",
           (long long)c_low_target, low_ok, up_ok);
    if (low_ok != 1 || up_ok != 1) {
        printf("FAIL_CHECK_7\n");
        return 1;
    }

    printf("ALL_CHECKS_PASSED\n");
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") != 0 && strcmp(argv[2], "2") != 0 &&
            strcmp(argv[2], "3") != 0 && strcmp(argv[2], "4") != 0) {
            printf("USAGE_ERROR\n");
            return 2;
        }
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        printf("USAGE_ERROR\n");
        return 2;
    }
    return run_all(neg_mode);
}
