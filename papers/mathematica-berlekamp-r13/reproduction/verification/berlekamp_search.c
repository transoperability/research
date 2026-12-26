#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

static inline int col_cost(int n, uint32_t col, uint32_t r) {
    int c = __builtin_popcount(col ^ r);
    int d = n - c;
    return c < d ? c : d;
}

typedef struct {
    int n;
    int half_R; // 2^(n-1)
    uint32_t cols[24];
    uint8_t col_scores[24][1 << 19]; // up to n=20 (half_R <= 524288)
    uint16_t total_score[1 << 19];
} State;

static State g_st;
static uint64_t rng_state = 88172645463325252ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13;
    x ^= x >> 7;
    x ^= x << 17;
    rng_state = x;
    return x;
}
static inline double rand01(void) {
    return (xorshift64() >> 11) * (1.0 / 9007199254740992.0);
}

void init_state(int n, const uint32_t *init_cols) {
    g_st.n = n;
    g_st.half_R = 1 << (n - 1);
    memset(g_st.total_score, 0, g_st.half_R * sizeof(uint16_t));
    for (int j = 0; j < n; j++) {
        g_st.cols[j] = init_cols[j];
        for (int r = 0; r < g_st.half_R; r++) {
            uint8_t sc = (uint8_t)col_cost(n, g_st.cols[j], (uint32_t)r);
            g_st.col_scores[j][r] = sc;
            g_st.total_score[r] += sc;
        }
    }
}

void eval_summary(int *out_min, int *out_cmin, int *out_cmin1, int *out_cmin2) {
    int H = g_st.half_R;
    int mn = 1000000;
    for (int r = 0; r < H; r++) {
        if (g_st.total_score[r] < mn) mn = g_st.total_score[r];
    }
    int c0 = 0, c1 = 0, c2 = 0;
    for (int r = 0; r < H; r++) {
        int d = g_st.total_score[r] - mn;
        if (d == 0) c0++;
        else if (d == 1) c1++;
        else if (d == 2) c2++;
    }
    *out_min = mn; *out_cmin = c0; *out_cmin1 = c1; *out_cmin2 = c2;
}

// Compute exact energy for flipping bit i0 in column j0 WITHOUT mutating g_st yet
void eval_flip_col_bit(int j0, int i0, int *out_min, int *out_cmin, int *out_cmin1, int *out_cmin2) {
    int n = g_st.n;
    int H = g_st.half_R;
    uint32_t new_col = g_st.cols[j0] ^ (1U << i0);
    const uint8_t *old_sc = g_st.col_scores[j0];
    const uint16_t *tot = g_st.total_score;
    int mn = 1000000;
    static uint16_t tmp_tot[1 << 19];
    for (int r = 0; r < H; r++) {
        uint8_t nsc = (uint8_t)col_cost(n, new_col, (uint32_t)r);
        uint16_t nt = tot[r] - old_sc[r] + nsc;
        tmp_tot[r] = nt;
        if (nt < mn) mn = nt;
    }
    int c0 = 0, c1 = 0, c2 = 0;
    for (int r = 0; r < H; r++) {
        int d = tmp_tot[r] - mn;
        if (d == 0) c0++;
        else if (d == 1) c1++;
        else if (d == 2) c2++;
    }
    *out_min = mn; *out_cmin = c0; *out_cmin1 = c1; *out_cmin2 = c2;
}

void apply_flip_col_bit(int j0, int i0) {
    int n = g_st.n;
    int H = g_st.half_R;
    uint32_t new_col = g_st.cols[j0] ^ (1U << i0);
    g_st.cols[j0] = new_col;
    uint8_t *old_sc = g_st.col_scores[j0];
    uint16_t *tot = g_st.total_score;
    for (int r = 0; r < H; r++) {
        uint8_t nsc = (uint8_t)col_cost(n, new_col, (uint32_t)r);
        tot[r] = tot[r] - old_sc[r] + nsc;
        old_sc[r] = nsc;
    }
}

// Smooth objective to maximize (higher is better)
static inline double obj_val(int mn, int c0, int c1, int c2) {
    return (double)mn * 10.0 - 1.2 * log(1.0 + c0) - 0.25 * log(1.0 + c1) - 0.05 * log(1.0 + c2);
}

int exact_verify_raw(int n, const uint32_t *cols) {
    int R = 1 << n;
    int mn = 1000000;
    for (int r = 0; r < R; r++) {
        int s = 0;
        for (int j = 0; j < n; j++) s += col_cost(n, cols[j], (uint32_t)r);
        if (s < mn) mn = s;
    }
    return mn;
}

void print_matrix(int n, const uint32_t *cols) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            putchar(((cols[j] >> i) & 1U) ? '1' : '0');
        }
        putchar('\n');
    }
}

int main(int argc, char **argv) {
    if (argc < 4) {
        fprintf(stderr, "Usage: %s <n> <restarts> <steps_per_restart> [seed] [init_mode]\n", argv[0]);
        return 1;
    }
    int n = atoi(argv[1]);
    int restarts = atoi(argv[2]);
    int steps = atoi(argv[3]);
    uint64_t base_seed = (argc >= 5) ? strtoull(argv[4], NULL, 10) : 20261201ULL;
    int init_mode = (argc >= 6) ? atoi(argv[5]) : 0; // 0=random, 1=Paley/QR+rand, 2=Hadamard-like

    int global_best = -1;
    uint32_t best_cols[24] = {0};

    clock_t t0 = clock();
    for (int rs = 0; rs < restarts; rs++) {
        rng_state = base_seed + (uint64_t)rs * 0x9e3779b97f4a7c15ULL;
        if (rng_state == 0) rng_state = 123456789ULL;
        uint32_t cols[24] = {0};
        if (init_mode == 1 && n == 13) {
            // Quadratic residue mod 13 circulant + slight perturbation
            int qr[13] = {0};
            for (int x = 1; x < 13; x++) qr[(x * x) % 13] = 1;
            for (int i = 0; i < 13; i++) {
                for (int j = 0; j < 13; j++) {
                    int bit = qr[(j - i + 13) % 13];
                    if (rs > 0 && (xorshift64() % 10) == 0) bit ^= 1;
                    if (bit) cols[j] |= (1U << i);
                }
            }
        } else if (init_mode == 2 && n <= 16) {
            // Sylvester Hadamard H16 submatrix (prefix at rs==0, perturbed/shuffled subsets for rs>0)
            int H16[16][16];
            H16[0][0] = 0;
            for (int sz = 1; sz < 16; sz <<= 1) {
                for (int i = 0; i < sz; i++) {
                    for (int j = 0; j < sz; j++) {
                        int v = H16[i][j];
                        H16[i][j + sz] = v;
                        H16[i + sz][j] = v;
                        H16[i + sz][j + sz] = v ^ 1;
                    }
                }
            }
            int rperm[16], cperm[16];
            for (int k = 0; k < 16; k++) { rperm[k] = k; cperm[k] = k; }
            if (rs > 0) {
                for (int k = 15; k > 0; k--) {
                    int r1 = (int)(xorshift64() % (k + 1)); int t = rperm[k]; rperm[k] = rperm[r1]; rperm[r1] = t;
                    int r2 = (int)(xorshift64() % (k + 1)); t = cperm[k]; cperm[k] = cperm[r2]; cperm[r2] = t;
                }
            }
            for (int j = 0; j < n; j++) {
                for (int i = 0; i < n; i++) {
                    int bit = H16[rperm[i]][cperm[j]];
                    if (rs >= 8 && (xorshift64() % 12) == 0) bit ^= 1;
                    if (bit) cols[j] |= (1U << i);
                }
            }
        } else if (init_mode == 3 && n <= 20) {
            // Sylvester H32 prefix/submatrix
            int H32[32][32];
            H32[0][0] = 0;
            for (int sz = 1; sz < 32; sz <<= 1) {
                for (int i = 0; i < sz; i++) {
                    for (int j = 0; j < sz; j++) {
                        int v = H32[i][j];
                        H32[i][j + sz] = v;
                        H32[i + sz][j] = v;
                        H32[i + sz][j + sz] = v ^ 1;
                    }
                }
            }
            int rperm[32], cperm[32];
            for (int k = 0; k < 32; k++) { rperm[k] = k; cperm[k] = k; }
            if (rs > 0) {
                for (int k = 31; k > 0; k--) {
                    int r1 = (int)(xorshift64() % (k + 1)); int t = rperm[k]; rperm[k] = rperm[r1]; rperm[r1] = t;
                    int r2 = (int)(xorshift64() % (k + 1)); t = cperm[k]; cperm[k] = cperm[r2]; cperm[r2] = t;
                }
            }
            for (int j = 0; j < n; j++) {
                for (int i = 0; i < n; i++) {
                    if (H32[rperm[i]][cperm[j]]) cols[j] |= (1U << i);
                }
            }
        } else {
            for (int j = 0; j < n; j++) {
                cols[j] = (uint32_t)(xorshift64() & ((1U << n) - 1));
            }
        }
        // Normalize row 0 and col 0 to 0 without loss of generality (optional, keeps search space tight)
        for (int j = 0; j < n; j++) cols[j] &= ~1U;
        cols[0] = 0;

        init_state(n, cols);
        int cur_mn, cur_c0, cur_c1, cur_c2;
        eval_summary(&cur_mn, &cur_c0, &cur_c1, &cur_c2);
        double cur_obj = obj_val(cur_mn, cur_c0, cur_c1, cur_c2);

        if (cur_mn > global_best) {
            global_best = cur_mn;
            memcpy(best_cols, g_st.cols, n * sizeof(uint32_t));
        }

        double T_start = 22.0, T_end = 0.08;
        for (int st = 0; st < steps; st++) {
            double frac = (double)st / (double)(steps > 1 ? steps - 1 : 1);
            double T = T_start * pow(T_end / T_start, frac);
            // Pick i0 in 1..n-1, j0 in 1..n-1 (since row 0 and col 0 fixed to 0 WLOG!)
            int i0 = 1 + (int)(xorshift64() % (n - 1));
            int j0 = 1 + (int)(xorshift64() % (n - 1));
            int n_mn, n_c0, n_c1, n_c2;
            eval_flip_col_bit(j0, i0, &n_mn, &n_c0, &n_c1, &n_c2);
            double n_obj = obj_val(n_mn, n_c0, n_c1, n_c2);
            double diff = n_obj - cur_obj;
            if (diff >= 0.0 || exp(diff / T) > rand01()) {
                apply_flip_col_bit(j0, i0);
                cur_mn = n_mn; cur_c0 = n_c0; cur_c1 = n_c1; cur_c2 = n_c2;
                cur_obj = n_obj;
                if (cur_mn > global_best) {
                    global_best = cur_mn;
                    memcpy(best_cols, g_st.cols, n * sizeof(uint32_t));
                    fprintf(stderr, "[n=%d rs=%d st=%d] NEW BEST i(Theta)=%d (c0=%d)\n", n, rs, st, global_best, cur_c0);
                    fflush(stderr);
                }
            }
        }
    }
    int verified = exact_verify_raw(n, best_cols);
    double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("n=%d best=%d verified=%d elapsed=%.3fs\n", n, global_best, verified, el);
    print_matrix(n, best_cols);
    return 0;
}
