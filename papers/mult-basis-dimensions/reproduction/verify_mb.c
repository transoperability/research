/*
 * Exact Integer ISO C99 Verifier
 * Target: Ivan Kaygorodov, Abror Khudoyberdiyev, and Ramziddin Yusupov,
 *   "Algebras with a multiplicative basis: 2-dimensional algebras, embeddings, and open questions",
 *   arXiv:2612.38449v1 (23 Dec 2026), related to Conjectures 3, 9 and 2.
 *
 * Pure ISO C99, exact integer Gaussian elimination with per-row GCD reduction.
 * Produces byte-identical stdout and FNV-1a 64-bit digest with the Python version.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t g_fnv = 14695981039346656037ULL;

static void emit_line(const char *s) {
    const unsigned char *p = (const unsigned char *)s;
    while (*p) {
        g_fnv ^= (uint64_t)(*p);
        g_fnv *= 1099511628211ULL;
        p++;
    }
    g_fnv ^= (uint64_t)'\n';
    g_fnv *= 1099511628211ULL;
    fputs(s, stdout);
    fputc('\n', stdout);
}

static int64_t i64_abs(int64_t x) {
    return x < 0 ? -x : x;
}

static int64_t i64_gcd(int64_t a, int64_t b) {
    a = i64_abs(a);
    b = i64_abs(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static void row_gcd_reduce(int64_t *row, int ncols) {
    int64_t g = 0;
    for (int c = 0; c < ncols; c++) {
        if (row[c] != 0) {
            int64_t av = i64_abs(row[c]);
            g = (g == 0) ? av : i64_gcd(g, av);
        }
    }
    if (g > 1) {
        for (int c = 0; c < ncols; c++) {
            row[c] /= g;
        }
    }
}

#define MAX_ROWS 80
#define MAX_COLS 40

static int exact_int_rank(int64_t mat[MAX_ROWS][MAX_COLS], int nrows, int ncols) {
    int rank = 0;
    for (int col = 0; col < ncols; col++) {
        int piv = -1;
        for (int r = rank; r < nrows; r++) {
            if (mat[r][col] != 0) {
                piv = r;
                break;
            }
        }
        if (piv != -1) {
            if (piv != rank) {
                for (int c = 0; c < ncols; c++) {
                    int64_t tmp = mat[rank][c];
                    mat[rank][c] = mat[piv][c];
                    mat[piv][c] = tmp;
                }
            }
            int64_t pv = mat[rank][col];
            for (int r = rank + 1; r < nrows; r++) {
                int64_t val = mat[r][col];
                if (val != 0) {
                    int64_t g = i64_gcd(pv, val);
                    int64_t mp = pv / g;
                    int64_t mv = val / g;
                    for (int c = col; c < ncols; c++) {
                        mat[r][c] = mat[r][c] * mp - mat[rank][c] * mv;
                    }
                    row_gcd_reduce(mat[r], ncols);
                }
            }
            rank++;
        }
    }
    return rank;
}

static void check_shift_ranks(int n, const int64_t lam[10][10], int *min_rk_out, int *tot_rk_out) {
    int min_rk = n + 1;
    int tot_rk = 0;
    int64_t mat[MAX_ROWS][MAX_COLS];
    for (int d = 1; d < n; d++) {
        int nrows = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int64_t row[10];
                for (int c = 0; c < n; c++) row[c] = 0;
                row[i] += lam[(i + d) % n][j];
                row[j] += lam[i][(j + d) % n];
                row[(i + j) % n] -= lam[i][j];
                int nz = 0;
                for (int c = 0; c < n; c++) {
                    if (row[c] != 0) nz = 1;
                }
                if (nz) {
                    for (int c = 0; c < n; c++) mat[nrows][c] = row[c];
                    nrows++;
                }
            }
        }
        int rk = exact_int_rank(mat, nrows, n);
        if (rk < min_rk) min_rk = rk;
        tot_rk += rk;
    }
    *min_rk_out = min_rk;
    *tot_rk_out = tot_rk;
}

static int check_full_differential_rank(int n, const int64_t lam[10][10], int sym_mode) {
    int pair_i[20], pair_j[20];
    int pair_idx[5][5];
    int n_l = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            pair_idx[i][j] = -1;
            int take = (sym_mode == 0)
                || (sym_mode == 1 && i <= j)
                || (sym_mode == 2 && i < j);
            if (take) {
                pair_idx[i][j] = n_l;
                pair_i[n_l] = i;
                pair_j[n_l] = j;
                n_l++;
            }
        }
    }
    int n_x = n * n;
    int ncols = n_x + n_l;
    int64_t mat[MAX_ROWS][MAX_COLS];
    int nrows = 0;
    for (int p = 0; p < n_l; p++) {
        int i = pair_i[p];
        int j = pair_j[p];
        int kij = (i + j) % n;
        for (int t = 0; t < n; t++) {
            int64_t row[MAX_COLS];
            for (int c = 0; c < ncols; c++) row[c] = 0;
            if (t == kij) {
                row[n_x + p] += 1;
            }
            for (int r = 0; r < n; r++) {
                if ((r + j) % n == t) {
                    row[r * n + i] += lam[r][j];
                }
            }
            for (int s = 0; s < n; s++) {
                if ((i + s) % n == t) {
                    row[s * n + j] += lam[i][s];
                }
            }
            row[t * n + kij] -= lam[i][j];
            int nz = 0;
            for (int c = 0; c < ncols; c++) {
                if (row[c] != 0) nz = 1;
            }
            if (nz) {
                for (int c = 0; c < ncols; c++) mat[nrows][c] = row[c];
                nrows++;
            }
        }
    }
    return exact_int_rank(mat, nrows, ncols);
}

static int verify_single_orbit_degeneration(int n, int comm_flag, int64_t e00_coeff) {
    int64_t mu[10][10][10];
    memset(mu, 0, sizeof(mu));
    if (comm_flag == 0) {
        for (int k = 1; k < n; k++) {
            mu[0][k][k] = 1;
            mu[k][0][k] = -1;
        }
        for (int k = 2; k < n; k++) {
            mu[1][k][k - 1] = 1;
            mu[k][1][k - 1] = -1;
        }
    } else {
        mu[0][0][1] = e00_coeff;
        for (int k = 1; k < n; k++) {
            mu[0][k][k] = 1;
            mu[k][0][k] = 1;
        }
        for (int k = 2; k < n; k++) {
            mu[1][k][k - 1] = 1;
            mu[k][1][k - 1] = 1;
        }
    }

    int is_mb = 1;
    int sym_ok = 1;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int nz = 0;
            for (int k = 0; k < n; k++) {
                if (mu[i][j][k] != 0) nz++;
                if (comm_flag == 0 && mu[i][j][k] != -mu[j][i][k]) sym_ok = 0;
                if (comm_flag == 1 && mu[i][j][k] != mu[j][i][k]) sym_ok = 0;
            }
            if (nz > 1) is_mb = 0;
        }
    }

    int64_t t_vals[3] = {1, 2, 5};
    int deg_ok = 1;
    for (int ti = 0; ti < 3; ti++) {
        int64_t t_val = t_vals[ti];
        int64_t basis[10][10];
        memset(basis, 0, sizeof(basis));
        basis[0][0] = 1;
        basis[0][1] = 1;
        for (int k = 1; k < n; k++) basis[k][k] = t_val;

        for (int a = 0; a < n; a++) {
            for (int b = 0; b < n; b++) {
                int64_t v[10];
                for (int k = 0; k < n; k++) v[k] = 0;
                for (int i = 0; i < n; i++) {
                    int64_t bi = basis[a][i];
                    if (bi != 0) {
                        for (int j = 0; j < n; j++) {
                            int64_t bj = basis[b][j];
                            if (bj != 0) {
                                int64_t prod = bi * bj;
                                for (int k = 0; k < n; k++) {
                                    v[k] += prod * mu[i][j][k];
                                }
                            }
                        }
                    }
                }
                int64_t exp_c[10];
                for (int r = 0; r < n; r++) exp_c[r] = 0;
                if (a == 0 && b == 1) {
                    exp_c[1] = 1;
                } else if (a == 1 && b == 0) {
                    exp_c[1] = (comm_flag == 0) ? -1 : 1;
                } else if (a == 0 && b >= 2) {
                    exp_c[b - 1] = 1;
                    exp_c[b] = 1;
                } else if (a >= 2 && b == 0) {
                    int64_t sgn = (comm_flag == 0) ? -1 : 1;
                    exp_c[a - 1] = sgn;
                    exp_c[a] = sgn;
                } else if (a == 1 && b >= 2) {
                    exp_c[b - 1] = t_val;
                } else if (a >= 2 && b == 1) {
                    exp_c[a - 1] = (comm_flag == 0) ? -t_val : t_val;
                }

                for (int k = 0; k < n; k++) {
                    int64_t rhs = 0;
                    for (int r = 0; r < n; r++) rhs += exp_c[r] * basis[r][k];
                    if (v[k] != rhs) deg_ok = 0;
                }
            }
        }
    }
    return is_mb && sym_ok && deg_ok;
}

static int check_jordan_powers(int m, int max_p) {
    int64_t cur[10][10], jm[10][10], nxt[10][10];
    int64_t diff[MAX_ROWS][MAX_COLS];
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < m; j++) {
            cur[i][j] = (i == j) ? 1 : 0;
            jm[i][j] = (i == j || j == i + 1) ? 1 : 0;
        }
    }
    int ok = 1;
    for (int p = 1; p <= max_p; p++) {
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < m; j++) nxt[i][j] = 0;
            for (int k = 0; k < m; k++) {
                int64_t cik = cur[i][k];
                if (cik != 0) {
                    for (int j = 0; j < m; j++) nxt[i][j] += cik * jm[k][j];
                }
            }
        }
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < m; j++) cur[i][j] = nxt[i][j];
        }
        for (int i = 0; i < m; i++) {
            if (cur[i][i] != 1) ok = 0;
            if (i + 1 < m && cur[i][i + 1] != p) ok = 0;
            for (int j = 0; j < m; j++) {
                diff[i][j] = cur[i][j] - ((i == j) ? 1 : 0);
            }
        }
        int rk = exact_int_rank(diff, m, m);
        if (rk != m - 1) ok = 0;
    }
    return ok;
}

int main(int argc, char **argv) {
    const char *mode_kind = "normal";
    int mode_id = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        mode_kind = "negative";
        mode_id = atoi(argv[2]);
    } else if (argc == 3 && strcmp(argv[1], "--mutate") == 0) {
        mode_kind = "mutate";
        mode_id = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: %s [--negative N | --mutate N]\n", argv[0]);
        return 2;
    }

    int64_t lam00_comm = 2;
    int use_tourn_anti = 0;
    int64_t e00_comm_deg = -2;
    int dim_offset = 0;

    if (strcmp(mode_kind, "negative") == 0 || strcmp(mode_kind, "mutate") == 0) {
        if (mode_id == 1) {
            lam00_comm = 1;
        } else if (mode_id == 2) {
            use_tourn_anti = 1;
        } else if (mode_id == 3) {
            e00_comm_deg = -1;
        } else if (mode_id == 4) {
            dim_offset = 1;
        } else {
            fprintf(stderr, "Invalid mode_id\n");
            return 2;
        }
    }

    int failed = 0;
    char line[512];
    emit_line("MULTIPLICATIVE_BASIS_CHECK");
    snprintf(line, sizeof(line), "MODE=%s:%d", mode_kind, mode_id);
    emit_line(line);

    /* CHECK 1: General & Commutative Differential Rank */
    int c1_ok = 1;
    for (int n = 2; n <= 8; n++) {
        int64_t lam[10][10];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (lam00_comm == 1) {
                    lam[i][j] = (i == 0 || j == 0) ? 0 : 1;
                } else {
                    lam[i][j] = (i == 0 && j == 0) ? lam00_comm : 1;
                }
            }
        }
        int min_rk = 0, tot_rk = 0;
        check_shift_ranks(n, lam, &min_rk, &tot_rk);
        int target_gen = 2 * n * n - n + dim_offset;
        int target_comm = (3 * n * n - n) / 2 + dim_offset;
        int full_ok = 1;
        int full_gen = -1, full_comm = -1;
        if (n <= 4) {
            full_gen = check_full_differential_rank(n, lam, 0);
            full_comm = check_full_differential_rank(n, lam, 1);
            if (full_gen != target_gen || full_comm != target_comm) full_ok = 0;
        }
        int ub_ok = (target_gen <= 2 * n * n - n) && (target_comm <= (3 * n * n - n) / 2);
        int ok_n = (min_rk == n) && (tot_rk == n * (n - 1)) && full_ok && ub_ok;
        if (!ok_n) c1_ok = 0;
        snprintf(line, sizeof(line), "DIM_GEN_COMM n=%d min_shift_rk=%d full_gen=%d full_comm=%d ok=%d",
                 n, min_rk, full_gen, full_comm, ok_n);
        emit_line(line);
    }
    if (!c1_ok) failed = 1;

    /* CHECK 2: Anticommutative Differential Rank */
    int c2_ok = 1;
    for (int n = 3; n <= 8; n++) {
        int64_t lam[10][10];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (use_tourn_anti) {
                    lam[i][j] = (i < j) ? 1 : ((i > j) ? -1 : 0);
                } else {
                    lam[i][j] = (int64_t)(j - i);
                }
            }
        }
        int min_rk = 0, tot_rk = 0;
        check_shift_ranks(n, lam, &min_rk, &tot_rk);
        int target_anti = (3 * n * n - 3 * n) / 2 + dim_offset;
        int full_ok = 1;
        int full_anti = -1;
        if (n <= 4) {
            full_anti = check_full_differential_rank(n, lam, 2);
            if (full_anti != target_anti) full_ok = 0;
        }
        int ub_ok = (target_anti <= (3 * n * n - 3 * n) / 2);
        int ok_n = (min_rk == n) && (tot_rk == n * (n - 1)) && full_ok && ub_ok;
        if (!ok_n) c2_ok = 0;
        snprintf(line, sizeof(line), "DIM_ANTICOMM n=%d min_shift_rk=%d full_anti=%d ok=%d",
                 n, min_rk, full_anti, ok_n);
        emit_line(line);
    }
    if (!c2_ok) failed = 1;

    /* CHECK 3: Single-Orbit Degenerations */
    int c3_ok = 1;
    for (int n = 3; n <= 8; n++) {
        int ok_anti = verify_single_orbit_degeneration(n, 0, 0);
        int ok_comm = verify_single_orbit_degeneration(n, 1, e00_comm_deg);
        int ok_n = ok_anti && ok_comm;
        if (!ok_n) c3_ok = 0;
        snprintf(line, sizeof(line), "DEGEN n=%d anti_A_to_L=%d comm_A_to_L=%d ok=%d",
                 n, ok_anti, ok_comm, ok_n);
        emit_line(line);
    }
    if (!c3_ok) failed = 1;

    /* CHECK 4: Jordan Block Powers & Quasi-Multiplicative Codimension */
    int c4_ok = 1;
    for (int n = 3; n <= 8; n++) {
        int j_ok = check_jordan_powers(n - 1, 6);
        int64_t min_codim = (int64_t)n * n * n;
        for (int r = 1; r < n; r++) {
            int64_t m = n - r;
            int64_t d_bound = ((int64_t)n * n - (int64_t)r * r - m)
                + (int64_t)r * r * r + 2 * m * r + m * m * r;
            int64_t codim = (int64_t)n * n * n - d_bound;
            if (codim < min_codim) min_codim = codim;
        }
        int codim_ok = (min_codim >= (int64_t)n * n - n) && (min_codim >= 6);
        int ok_n = j_ok && codim_ok;
        if (!ok_n) c4_ok = 0;
        snprintf(line, sizeof(line), "JORDAN_QM n=%d jordan_p1_6=%d min_qm_codim=%lld ok=%d",
                 n, j_ok, (long long)min_codim, ok_n);
        emit_line(line);
    }
    if (!c4_ok) failed = 1;

    snprintf(line, sizeof(line), "SUMMARY status=%s", failed ? "FAIL_DETECTED" : "PASS_ALL");
    emit_line(line);
    printf("stream_hash=%016llx\n", (unsigned long long)g_fnv);
    return failed ? 1 : 0;
}
