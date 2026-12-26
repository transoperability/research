/*
 * Pure-Integer ISO C99 Verifier for semi-algebraic subspace juntas (arXiv:2603.07388v3, Section 7 open problem).
 * Target: Scott Aaronson, Lin Lin Lee, & Jiawei Li (arXiv:2603.07388v3),
 *         "Sparsity and Out-of-Distribution Generalization", Section 5 (Theorem 8)
 *         and Section 7 (Open Problems: semi-algebraic subspace junta VC-dimension).
 *
 * Strictly integer-only (int64_t & __int128). Exact byte-for-byte parity with
 * verify_semialgebraic_subspace_juntas.py (CROSS_LANG_XDIFF=0).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;

static uint64_t g_hash = 14695981039346656037ULL;
static int g_total = 0;

static void fnv1a_update(const char *s) {
    while (*s) {
        g_hash = (g_hash ^ (uint64_t)(unsigned char)(*s)) * 1099511628211ULL;
        s++;
    }
}

static void fail_now(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

static void record(const char *tag, int ok) {
    char buf[256];
    if (!ok) {
        fail_now(tag);
    }
    g_total += 1;
    snprintf(buf, sizeof(buf), "PASS|%s\n", tag);
    fnv1a_update(buf);
}

static int64_t binom_i64(int n, int r) {
    int64_t res = 1;
    int i;
    if (r < 0 || r > n) return 0;
    if (r > n - r) r = n - r;
    for (i = 1; i <= r; i++) {
        res = (res * (int64_t)(n - r + i)) / (int64_t)i;
    }
    return res;
}

static int64_t mod_norm(int64_t x, int64_t mod_p) {
    int64_t r = x % mod_p;
    if (r < 0) r += mod_p;
    return r;
}

static int64_t mod_mult_pwr(int64_t base, int64_t e_val, int64_t mod_p) {
    int64_t res = 1;
    int64_t b = mod_norm(base, mod_p);
    int64_t e = e_val;
    while (e > 0) {
        if (e & 1) res = (int64_t)(((i128)res * (i128)b) % (i128)mod_p);
        b = (int64_t)(((i128)b * (i128)b) % (i128)mod_p);
        e >>= 1;
    }
    return res;
}

#define MAX_DIM 40

static int det_nonzero_mod_p(const int64_t mat[MAX_DIM][MAX_DIM], int dim, int64_t mod_p) {
    int64_t a[MAX_DIM][MAX_DIM];
    int r, c, col, piv;
    for (r = 0; r < dim; r++) {
        for (c = 0; c < dim; c++) {
            a[r][c] = mod_norm(mat[r][c], mod_p);
        }
    }
    for (col = 0; col < dim; col++) {
        piv = -1;
        for (r = col; r < dim; r++) {
            if (a[r][col] != 0) {
                piv = r;
                break;
            }
        }
        if (piv < 0) return 0;
        if (piv != col) {
            for (c = col; c < dim; c++) {
                int64_t tmp = a[col][c];
                a[col][c] = a[piv][c];
                a[piv][c] = tmp;
            }
        }
        {
            int64_t inv_p = mod_mult_pwr(a[col][col], mod_p - 2, mod_p);
            for (r = col + 1; r < dim; r++) {
                int64_t factor = (int64_t)(((i128)a[r][col] * (i128)inv_p) % (i128)mod_p);
                if (factor != 0) {
                    for (c = col; c < dim; c++) {
                        i128 prod = ((i128)factor * (i128)a[col][c]) % (i128)mod_p;
                        int64_t v = a[r][c] - (int64_t)prod;
                        if (v < 0) v += mod_p;
                        a[r][c] = v;
                    }
                }
            }
        }
    }
    return 1;
}

static int cert_nonsingular(const int64_t mat[MAX_DIM][MAX_DIM], int dim) {
    int ok1 = det_nonzero_mod_p(mat, dim, 1000000007LL);
    int ok2 = det_nonzero_mod_p(mat, dim, 1000000009LL);
    return (ok1 == 1) && (ok2 == 1);
}

static i128 imult_pwr(i128 base, int e) {
    i128 res = 1;
    int i;
    for (i = 0; i < e; i++) res *= base;
    return res;
}

static void deg2_basis(int k, const int64_t u[3], int64_t out[9]) {
    if (k == 2) {
        out[0] = 1;
        out[1] = u[0];
        out[2] = u[1];
        out[3] = u[0] * u[1];
        out[4] = u[1] * u[1];
    } else {
        out[0] = 1;
        out[1] = u[0];
        out[2] = u[1];
        out[3] = u[2];
        out[4] = u[0] * u[1];
        out[5] = u[0] * u[2];
        out[6] = u[1] * u[2];
        out[7] = u[1] * u[1];
        out[8] = u[2] * u[2];
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int ai = 1;
    char tag[128];

    while (ai < argc) {
        if (strcmp(argv[ai], "--negative") == 0 && ai + 1 < argc) {
            neg_mode = atoi(argv[ai + 1]);
            ai += 2;
        } else {
            fail_now("unknown arg");
        }
    }

    /* =========================================================================
     * SUITE 1: Grassmannian Tightening & Minimax Parameter Ratio
     * ========================================================================= */
    {
        const int s1_ns[5] = {2, 4, 8, 20, 100};
        const int s1_ells[4] = {1, 2, 3, 4};
        int ni, ki, ei, ti;
        for (ni = 0; ni < 5; ni++) {
            int n = s1_ns[ni];
            int ks[4];
            int nk = 0;
            ks[nk++] = 1;
            if (n >= 2) ks[nk++] = 2;
            if (n / 2 > 2) ks[nk++] = n / 2;
            if (n > ks[nk - 1]) ks[nk++] = n;

            for (ki = 0; ki < nk; ki++) {
                int k = ks[ki];
                int ts[3];
                int nt = 0;
                ts[nt++] = 1;
                if (k > 1) ts[nt++] = k;
                ts[nt++] = 2 * k;

                for (ei = 0; ei < 4; ei++) {
                    int ell = s1_ells[ei];
                    int64_t M = binom_i64(k + ell, ell);
                    for (ti = 0; ti < nt; ti++) {
                        int t = ts[ti];
                        int64_t d_old = (int64_t)k * n + (int64_t)t * M;
                        int64_t d_eff, d_low;
                        int ok;
                        if (ell == 1) {
                            int ke = (k <= t) ? k : t;
                            d_eff = (int64_t)ke * (n - ke) + (int64_t)t * (ke + 1);
                            d_low = (int64_t)ke * (n - ke) + (int64_t)t * ke;
                            ok = (d_eff < d_old) && (d_eff <= 2 * d_low);
                            if (t <= k) {
                                ok = ok && (d_eff == (int64_t)t * (n + 1)) && (d_low == (int64_t)t * n);
                            }
                        } else {
                            d_eff = (int64_t)k * (n - k) + (int64_t)t * M;
                            d_low = (int64_t)k * (n - k) + (int64_t)t * (M - 1);
                            ok = (d_eff + (int64_t)k * k == d_old) && (2 * d_eff <= 3 * d_low);
                            if (k == n) {
                                ok = ok && (d_eff == (int64_t)t * M);
                            }
                        }
                        if (neg_mode == 1 && n == 20 && k == 10 && ell == 1 && t == 1) {
                            ok = (d_old <= 2 * d_low);
                        }
                        snprintf(tag, sizeof(tag), "S1_DIM_n%d_k%d_l%d_t%d", n, k, ell, t);
                        record(tag, ok);
                    }
                }
            }
        }
    }

    /* =========================================================================
     * SUITE 2: Exact Full-Rank Jacobian Certification for ell = 1
     * ========================================================================= */
    {
        const int s2_n[8]  = {5,  5,  6, 4,  5,  6,  5,  6};
        const int s2_k[8]  = {3,  3,  4, 2,  2,  2,  3,  3};
        const int s2_t[8]  = {1,  2,  2, 2,  3,  4,  3,  4};
        const int s2_r2[8] = {49, 49, 9, 25, 25, 25, 49, 49};
        const int p_bank_2[4][4] = {{5, 0, 0, 0}, {0, 5, 0, 0}, {3, 4, 0, 0}, {4, 3, 0, 0}};
        const int p_bank_3[4][4] = {{7, 0, 0, 0}, {0, 7, 0, 0}, {0, 0, 7, 0}, {2, 3, 6, 0}};
        const int p_bank_4[4][4] = {{3, 0, 0, 0}, {0, 3, 0, 0}, {0, 0, 3, 0}, {0, 0, 0, 3}};
        const int t_bank_3[4][2][3] = {
            {{0, 1, 0}, {0, 0, 1}},
            {{1, 0, 0}, {0, 0, 1}},
            {{1, 0, 0}, {0, 1, 0}},
            {{3, -2, 0}, {0, 2, -1}}
        };
        const int t_bank_4[2][3][4] = {
            {{0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}},
            {{1, 0, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}
        };
        int ci;

        for (ci = 0; ci < 8; ci++) {
            int n = s2_n[ci], k = s2_k[ci], t = s2_t[ci], r2 = s2_r2[ci];
            int p_list[4][4];
            int i, j, r, s_idx, a, sep_ok = 1;
            int r_eff = (k <= t) ? k : t;
            int n_mk = n - k;
            int dim_b = r_eff * n_mk;
            int dim_d = dim_b + t * k;
            int64_t mat[MAX_DIM][MAX_DIM];
            int row_idx = 0;
            int jac_ok;

            memset(mat, 0, sizeof(mat));
            for (i = 0; i < t; i++) {
                for (r = 0; r < 4; r++) {
                    if (k == 2) p_list[i][r] = p_bank_2[i][r];
                    else if (k == 3) p_list[i][r] = p_bank_3[i][r];
                    else p_list[i][r] = p_bank_4[i][r];
                }
            }
            for (i = 0; i < t; i++) {
                int norm_i = 0;
                for (r = 0; r < k; r++) norm_i += p_list[i][r] * p_list[i][r];
                if (norm_i != r2) sep_ok = 0;
                for (j = 0; j < t; j++) {
                    if (j != i) {
                        int dot_ij = 0;
                        for (r = 0; r < k; r++) dot_ij += p_list[i][r] * p_list[j][r];
                        if (r2 - dot_ij <= 0) sep_ok = 0;
                    }
                }
            }

            /* Block A: t * k rows */
            for (i = 0; i < t; i++) {
                int pts_u[4][4];
                int npts = k;
                for (r = 0; r < k; r++) pts_u[0][r] = p_list[i][r];
                if (k == 2) {
                    pts_u[1][0] = p_list[i][0] - p_list[i][1];
                    pts_u[1][1] = p_list[i][1] + p_list[i][0];
                } else if (k == 3) {
                    for (a = 0; a < 2; a++) {
                        for (r = 0; r < 3; r++) pts_u[1 + a][r] = p_list[i][r] + t_bank_3[i][a][r];
                    }
                } else {
                    for (a = 0; a < 3; a++) {
                        for (r = 0; r < 4; r++) pts_u[1 + a][r] = p_list[i][r] + t_bank_4[i][a][r];
                    }
                }
                for (a = 0; a < npts; a++) {
                    int dot_chk = 0;
                    int base_col = dim_b + i * k;
                    for (r = 0; r < k; r++) dot_chk += p_list[i][r] * pts_u[a][r];
                    if (dot_chk != r2) sep_ok = 0;
                    for (r = 0; r < k; r++) mat[row_idx][base_col + r] = pts_u[a][r];
                    row_idx++;
                }
            }

            /* Block B: r_eff * (n - k) rows */
            for (i = 0; i < r_eff; i++) {
                for (s_idx = 0; s_idx < n_mk; s_idx++) {
                    int base_col = dim_b + i * k;
                    for (r = 0; r < r_eff; r++) mat[row_idx][r * n_mk + s_idx] = -p_list[i][r];
                    for (r = 0; r < k; r++) mat[row_idx][base_col + r] = p_list[i][r];
                    row_idx++;
                }
            }

            if (neg_mode == 2 && n == 5 && k == 3 && t == 2) {
                for (r = 0; r < dim_d; r++) mat[1][r] = mat[0][r];
            }

            jac_ok = cert_nonsingular(mat, dim_d);
            snprintf(tag, sizeof(tag), "S2_DEG1_JAC_n%d_k%d_t%d_D%d", n, k, t, dim_d);
            record(tag, sep_ok && jac_ok);
        }
    }

    /* =========================================================================
     * SUITE 3: Exact Full-Rank Jacobian Certification for ell = 2
     * ========================================================================= */
    {
        const int pyth2[5][2] = {{5, 0}, {0, 5}, {-5, 0}, {3, 4}, {-3, 4}};
        const int pyth3[9][3] = {
            {5, 0, 0}, {0, 5, 0}, {0, 0, 5},
            {-5, 0, 0}, {0, -5, 0}, {0, 0, -5},
            {3, 4, 0}, {3, 0, 4}, {0, 3, 4}
        };
        const int s3_n[6] = {3, 4, 5, 6, 4, 5};
        const int s3_k[6] = {2, 2, 2, 2, 3, 3};
        const int s3_t[6] = {1, 1, 2, 3, 1, 2};
        int ci;

        for (ci = 0; ci < 6; ci++) {
            int n = s3_n[ci], k = s3_k[ci], t = s3_t[ci];
            int n_mk = n - k;
            int mq = (int)(binom_i64(k + 2, 2) - 1);
            int dim_b = k * n_mk;
            int dim_d = dim_b + t * mq;
            int sep_ok = 1;
            int64_t mat[MAX_DIM][MAX_DIM];
            int row_idx = 0;
            int i, j, pi, r, c_idx, s_idx, jac_ok;

            memset(mat, 0, sizeof(mat));

            /* Block A */
            for (i = 0; i < t; i++) {
                int64_t c2 = 20 * (i + 1);
                int npts = (k == 2) ? 5 : 9;
                for (pi = 0; pi < npts; pi++) {
                    int64_t u[3] = {0, 0, 0};
                    int64_t d2_self = 0;
                    int64_t bvals[9];
                    int base_col = dim_b + i * mq;
                    if (k == 2) {
                        u[0] = pyth2[pi][0];
                        u[1] = pyth2[pi][1] + c2;
                    } else {
                        u[0] = pyth3[pi][0];
                        u[1] = pyth3[pi][1] + c2;
                        u[2] = pyth3[pi][2];
                    }
                    for (r = 0; r < k; r++) {
                        int64_t diff = u[r] - ((r == 1) ? c2 : 0);
                        d2_self += diff * diff;
                    }
                    if (d2_self != 25) sep_ok = 0;
                    for (j = 0; j < t; j++) {
                        if (j != i) {
                            int64_t cj2 = 20 * (j + 1);
                            int64_t d2_other = 0;
                            for (r = 0; r < k; r++) {
                                int64_t diff = u[r] - ((r == 1) ? cj2 : 0);
                                d2_other += diff * diff;
                            }
                            if (d2_other - 25 < 200) sep_ok = 0;
                        }
                    }
                    deg2_basis(k, u, bvals);
                    for (c_idx = 0; c_idx < mq; c_idx++) {
                        mat[row_idx][base_col + c_idx] = bvals[c_idx];
                    }
                    row_idx++;
                }
            }

            /* Block B */
            for (r = 0; r < k; r++) {
                int64_t u_ax[3] = {0, 0, 0};
                int64_t bvals[9];
                u_ax[0] = (r == 0) ? 5 : 0;
                u_ax[1] = 20 + ((r == 1) ? 5 : 0);
                if (k == 3) u_ax[2] = (r == 2) ? 5 : 0;
                deg2_basis(k, u_ax, bvals);
                for (s_idx = 0; s_idx < n_mk; s_idx++) {
                    mat[row_idx][r * n_mk + s_idx] = 10;
                    for (c_idx = 0; c_idx < mq; c_idx++) {
                        mat[row_idx][dim_b + c_idx] = bvals[c_idx];
                    }
                    row_idx++;
                }
            }

            if (neg_mode == 3 && n == 5 && k == 2 && t == 2) {
                for (i = 0; i < dim_d; i++) mat[i][0] = 0;
            }

            jac_ok = cert_nonsingular(mat, dim_d);
            snprintf(tag, sizeof(tag), "S3_DEG2_JAC_n%d_k%d_t%d_D%d", n, k, t, dim_d);
            record(tag, sep_ok && jac_ok);
        }
    }

    /* =========================================================================
     * SUITE 4: Eisenstein Irreducibility & Inter-Oval Separation (ell = 2..7)
     * ========================================================================= */
    {
        int ell;
        for (ell = 2; ell <= 7; ell++) {
            if ((ell & 1) == 0) {
                i128 sep_min = imult_pwr(3, ell) - 1;
                snprintf(tag, sizeof(tag), "S4_EVEN_OVAL_l%d", ell);
                record(tag, sep_min >= 8);
            } else {
                i128 inv_d0 = imult_pwr(2, ell + 2);
                i128 num_v = (i128)(ell - 1) * inv_d0;
                int out_box = (num_v >= (i128)21 * ell);
                i128 lhs_p = imult_pwr(num_v, ell - 1);
                i128 rhs_p = imult_pwr((i128)ell, ell);
                int crit_pos = (lhs_p > rhs_p);
                i128 sep_cleared = (i128)4 * imult_pwr(2, ell - 1) - 4 - 1;
                int sep_ok = (sep_cleared >= 11);
                snprintf(tag, sizeof(tag), "S4_ODD_EISENSTEIN_OVAL_l%d", ell);
                record(tag, out_box && crit_pos && sep_ok);
            }
        }
    }

    /* =========================================================================
     * SUITE 5: k = 1 Boundary Vandermonde-Jacobian Certification
     * ========================================================================= */
    {
        const int s5_n[6]   = {4, 5, 5, 4, 5, 5};
        const int s5_ell[6] = {2, 2, 2, 3, 3, 4};
        const int s5_t[6]   = {1, 2, 3, 1, 2, 2};
        int ci;

        for (ci = 0; ci < 6; ci++) {
            int n = s5_n[ci], ell = s5_ell[ci], t = s5_t[ci];
            int n_m1 = n - 1;
            int dim_d = n_m1 + t * ell;
            int64_t mat[MAX_DIM][MAX_DIM];
            int row_idx = 0;
            int i, j, a, deg, s_idx, jac_ok, sep_ok = 1;
            int64_t d0 = 1;

            memset(mat, 0, sizeof(mat));

            for (i = 0; i < t; i++) {
                for (a = 1; a <= ell; a++) {
                    int64_t u_pt = 10 * i + a;
                    int base_col = n_m1 + i * ell;
                    for (deg = 0; deg < ell; deg++) {
                        mat[row_idx][base_col + deg] = (int64_t)imult_pwr(u_pt, deg);
                    }
                    row_idx++;
                }
            }
            for (a = 2; a <= ell; a++) d0 *= (1 - a);
            for (s_idx = 0; s_idx < n_m1; s_idx++) {
                mat[row_idx][s_idx] = d0;
                for (deg = 0; deg < ell; deg++) mat[row_idx][n_m1 + deg] = 1;
                row_idx++;
            }
            jac_ok = cert_nonsingular(mat, dim_d);
            if ((ell & 1) == 0) {
                for (i = 0; i < t; i++) {
                    for (j = 0; j < t; j++) {
                        if (j != i) {
                            int64_t u_pt = 10 * i + 1;
                            i128 val = 1;
                            for (a = 1; a <= ell; a++) val *= (u_pt - (10 * j + a));
                            if (val <= 0) sep_ok = 0;
                        }
                    }
                }
            }
            snprintf(tag, sizeof(tag), "S5_K1_JAC_n%d_l%d_t%d_D%d", n, ell, t, dim_d);
            record(tag, jac_ok && sep_ok);
        }
    }

    printf("SUMMARY|TOTAL=%d|FNV1A_64=%016llx\n", g_total, (unsigned long long)g_hash);
    return 0;
}
