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
    int half_R;
    uint32_t cols[24];
    uint8_t col_scores[24][1 << 16];
    uint16_t total_score[1 << 16];
} State;

static State g_st;
static uint64_t rng_state = 12345678987654321ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x;
    return x;
}
static inline double rand01(void) {
    return (xorshift64() >> 11) * (1.0 / 9007199254740992.0);
}

void build_h16(int n, uint32_t *cols) {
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
    for (int j = 0; j < n; j++) {
        cols[j] = 0;
        for (int i = 0; i < n; i++) {
            if (H16[i][j]) cols[j] |= (1U << i);
        }
    }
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

// Smooth potential to MINIMIZE: sum_r 2^(-(score[r] - ref)/1.0)
// Actually base=0.35: sum_r pow(0.35, score[r] - base)
static double eval_pot(int base, int *out_min, int *out_c0) {
    static const double W[16] = {
        28.0, 9.0, 3.0, 1.0, 0.35, 0.1225, 0.042875, 0.015,
        0.005, 0.0018, 0.0006, 0.0002, 0.00007, 0.00002, 0.0, 0.0
    };
    int H = g_st.half_R;
    int mn = 1000000;
    double p = 0.0;
    for (int r = 0; r < H; r++) {
        int s = g_st.total_score[r];
        if (s < mn) mn = s;
        int idx = s - (base - 3);
        if (idx < 0) p += 100.0 * (-(idx) + 1);
        else if (idx < 16) p += W[idx];
    }
    int c0 = 0;
    for (int r = 0; r < H; r++) if (g_st.total_score[r] == mn) c0++;
    *out_min = mn;
    *out_c0 = c0;
    return p;
}

static double try_flip_1(int j0, int i0, int base, int *out_min, int *out_c0) {
    static const double W[16] = {
        28.0, 9.0, 3.0, 1.0, 0.35, 0.1225, 0.042875, 0.015,
        0.005, 0.0018, 0.0006, 0.0002, 0.00007, 0.00002, 0.0, 0.0
    };
    int n = g_st.n, H = g_st.half_R;
    uint32_t ncol = g_st.cols[j0] ^ (1U << i0);
    const uint8_t *old_sc = g_st.col_scores[j0];
    const uint16_t *tot = g_st.total_score;
    int mn = 1000000, c0 = 0;
    double p = 0.0;
    for (int r = 0; r < H; r++) {
        int nsc = col_cost(n, ncol, (uint32_t)r);
        int s = tot[r] - old_sc[r] + nsc;
        if (s < mn) { mn = s; c0 = 1; }
        else if (s == mn) c0++;
        int idx = s - (base - 3);
        if (idx < 0) p += 100.0 * (-(idx) + 1);
        else if (idx < 16) p += W[idx];
    }
    *out_min = mn;
    *out_c0 = c0;
    return p;
}

void apply_flip_1(int j0, int i0) {
    int n = g_st.n, H = g_st.half_R;
    uint32_t ncol = g_st.cols[j0] ^ (1U << i0);
    g_st.cols[j0] = ncol;
    uint8_t *old_sc = g_st.col_scores[j0];
    uint16_t *tot = g_st.total_score;
    for (int r = 0; r < H; r++) {
        uint8_t nsc = (uint8_t)col_cost(n, ncol, (uint32_t)r);
        tot[r] = tot[r] - old_sc[r] + nsc;
        old_sc[r] = nsc;
    }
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

int main(int argc, char **argv) {
    int n = atoi(argv[1]);
    int restarts = atoi(argv[2]);
    int steps = atoi(argv[3]);
    uint32_t seed_cols[24], best_cols[24];
    build_h16(n, seed_cols);
    init_state(n, seed_cols);
    int init_mn, init_c0;
    eval_pot(60, &init_mn, &init_c0);
    int base = init_mn;
    int best_mn = init_mn, best_c0 = init_c0;
    memcpy(best_cols, seed_cols, sizeof(best_cols));
    printf("[n=%d] init H16 prefix: min=%d, c0=%d\n", n, init_mn, init_c0);

    for (int rs = 0; rs < restarts; rs++) {
        init_state(n, seed_cols);
        rng_state = 20261201ULL + (uint64_t)rs * 0x9e3779b97f4a7c15ULL;
        // Random kick of k bits on rs > 0
        if (rs > 0) {
            int kicks = 1 + (rs % 6);
            for (int k = 0; k < kicks; k++) {
                int i0 = (int)(xorshift64() % n);
                int j0 = (int)(xorshift64() % n);
                apply_flip_1(j0, i0);
            }
        }
        int mn, c0;
        double cur_p = eval_pot(base, &mn, &c0);
        int tabu[24][24] = {0};
        for (int st = 0; st < steps; st++) {
            // Evaluate all n*n moves, pick best non-tabu (or aspiration)
            double b_p = 1e30;
            int bi = -1, bj = -1, bmn = -1, bc0 = 1e9;
            // With small noise for SA diversity
            double T = 1.5 * pow(0.01 / 1.5, (double)st / steps);
            for (int j = 0; j < n; j++) {
                for (int i = 0; i < n; i++) {
                    int nmn, nc0;
                    double np = try_flip_1(j, i, base, &nmn, &nc0);
                    double score_p = np + T * (-log(1e-9 + rand01()));
                    if (nmn > best_mn || (nmn == best_mn && nc0 < best_c0) || (tabu[j][i] <= st && score_p < b_p)) {
                        b_p = score_p;
                        bi = i; bj = j; bmn = nmn; bc0 = nc0;
                        if (nmn > best_mn) break;
                    }
                }
                if (bmn > best_mn) break;
            }
            if (bi < 0) break;
            apply_flip_1(bj, bi);
            tabu[bj][bi] = st + 6 + (int)(xorshift64() % 5);
            cur_p = eval_pot(base, &mn, &c0);
            if (mn > best_mn || (mn == best_mn && c0 < best_c0)) {
                best_mn = mn; best_c0 = c0;
                memcpy(best_cols, g_st.cols, sizeof(best_cols));
                printf("  [rs=%d st=%d] NEW RECORD n=%d: min=%d (c0=%d)\n", rs, st, n, best_mn, best_c0);
                fflush(stdout);
            }
        }
    }
    int ver = exact_verify_raw(n, best_cols);
    printf("FINAL n=%d: best=%d (c0=%d), verified=%d\n", n, best_mn, best_c0, ver);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) putchar(((best_cols[j] >> i) & 1U) ? '1' : '0');
        putchar('\n');
    }
    return 0;
}
