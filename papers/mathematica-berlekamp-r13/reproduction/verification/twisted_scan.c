#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

static uint64_t rng_state = 202612010130ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    rng_state = x;
    return x;
}

static inline int eval_exact(int n, const uint32_t *cols) {
    int H = 1 << (n - 1);
    int mn = 1000000;
    for (int r = 0; r < H; r++) {
        int s = 0;
        for (int j = 0; j < n; j++) {
            int c = __builtin_popcount(cols[j] ^ (uint32_t)r);
            int d = n - c;
            s += (c < d ? c : d);
        }
        if (s < mn) mn = s;
    }
    return mn;
}

void build_sylvester(int sz, int M[32][32]) {
    M[0][0] = 0;
    for (int k = 1; k < sz; k <<= 1) {
        for (int i = 0; i < k; i++) {
            for (int j = 0; j < k; j++) {
                int v = M[i][j];
                M[i][j + k] = v;
                M[i + k][j] = v;
                M[i + k][j + k] = v ^ 1;
            }
        }
    }
}

void shuffle_arr(int *a, int n) {
    for (int i = n - 1; i > 0; i--) {
        int j = (int)(xorshift64() % (i + 1));
        int t = a[i]; a[i] = a[j]; a[j] = t;
    }
}

void twist_hadamard(int sz, const int base[32][32], int out[32][32]) {
    int half = sz / 2;
    int rp[32], cp[32], sr[32], sc[32];
    for (int i = 0; i < half; i++) {
        rp[i] = i; cp[i] = i;
        sr[i] = (int)(xorshift64() & 1);
        sc[i] = (int)(xorshift64() & 1);
    }
    shuffle_arr(rp, half);
    shuffle_arr(cp, half);
    for (int i = 0; i < half; i++) {
        for (int j = 0; j < half; j++) {
            int v1 = base[i][j];
            out[i][j] = v1;
            out[i][j + half] = v1;
            int v2 = base[rp[i]][cp[j]] ^ sr[i] ^ sc[j];
            out[i + half][j] = v2;
            out[i + half][j + half] = v2 ^ 1;
        }
    }
}

void extract_cols(int n, int sz, const int M[32][32], const int *rows, const int *cols_idx, uint32_t *out_cols) {
    for (int j = 0; j < n; j++) {
        uint32_t mask = 0;
        int cj = cols_idx[j];
        for (int i = 0; i < n; i++) {
            if (M[rows[i]][cj]) mask |= (1U << i);
        }
        out_cols[j] = mask;
    }
}

void save_best(int n, const uint32_t *cols, int val) {
    char fname[128];
    snprintf(fname, sizeof(fname), "best_n%d_i%d.txt", n, val);
    FILE *f = fopen(fname, "w");
    if (!f) return;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) fputc(((cols[j] >> i) & 1U) ? '1' : '0', f);
        fputc('\n', f);
    }
    fclose(f);
}

int main(void) {
    clock_t t0 = clock();
    int H8[32][32] = {0}, H16[32][32] = {0}, M16[32][32] = {0}, M16_b[32][32] = {0}, M32[32][32] = {0};
    build_sylvester(8, H8);
    build_sylvester(16, H16);

    int best_val[21] = {0};
    uint32_t best_cols[21][24];

    // Part 1: n = 13..16 on 3000 twisted H16 matrices
    for (int t = 0; t < 3000; t++) {
        if (t == 0) memcpy(M16, H16, sizeof(M16));
        else twist_hadamard(16, H8, M16);

        // Permute rows/cols of M16 for slice extraction (and identity at first)
        int r_idx[16], c_idx[16];
        for (int k = 0; k < 16; k++) { r_idx[k] = k; c_idx[k] = k; }
        for (int slice = 0; slice < 3; slice++) {
            if (slice > 0) { shuffle_arr(r_idx, 16); shuffle_arr(c_idx, 16); }
            for (int n = 13; n <= 16; n++) {
                if (n == 16 && slice > 0) continue; // full 16x16 invariant under row/col perm
                uint32_t cols[24];
                extract_cols(n, 16, M16, r_idx, c_idx, cols);
                int v = eval_exact(n, cols);
                if (v > best_val[n]) {
                    best_val[n] = v;
                    memcpy(best_cols[n], cols, sizeof(cols));
                    printf("[H16 twist t=%d s=%d] NEW BEST n=%d: i=%d (G=%d)\n", t, slice, n, v, n*n - 2*v);
                    fflush(stdout);
                    save_best(n, cols, v);
                }
            }
        }
    }

    // Part 2: n = 17..20 on twisted H32 (constructed from 2 independent twisted H16 blocks!)
    int num_t32[21] = {0};
    num_t32[17] = 120; num_t32[18] = 80; num_t32[19] = 40; num_t32[20] = 25;
    for (int t = 0; t < 120; t++) {
        twist_hadamard(16, H8, M16);
        // Randomly permute top half M16_b rows/cols inside H32
        int rp[16], cp[16], sr[16], sc[16];
        for (int i = 0; i < 16; i++) { rp[i] = i; cp[i] = i; sr[i] = xorshift64() & 1; sc[i] = xorshift64() & 1; }
        shuffle_arr(rp, 16); shuffle_arr(cp, 16);
        twist_hadamard(16, H8, M16_b);
        for (int i = 0; i < 16; i++) {
            for (int j = 0; j < 16; j++) {
                int v1 = M16[i][j];
                M32[i][j] = v1; M32[i][j + 16] = v1;
                int v2 = M16_b[rp[i]][cp[j]] ^ sr[i] ^ sc[j];
                M32[i + 16][j] = v2; M32[i + 16][j + 16] = v2 ^ 1;
            }
        }
        int r_idx[32], c_idx[32];
        for (int k = 0; k < 32; k++) { r_idx[k] = k; c_idx[k] = k; }
        shuffle_arr(r_idx, 32); shuffle_arr(c_idx, 32);
        for (int n = 17; n <= 20; n++) {
            if (t >= num_t32[n]) continue;
            uint32_t cols[24];
            extract_cols(n, 32, M32, r_idx, c_idx, cols);
            int v = eval_exact(n, cols);
            if (v > best_val[n]) {
                best_val[n] = v;
                memcpy(best_cols[n], cols, sizeof(cols));
                printf("[H32 twist t=%d] NEW BEST n=%d: i=%d (G=%d)\n", t, n, v, n*n - 2*v);
                fflush(stdout);
                save_best(n, cols, v);
            }
        }
    }

    printf("DONE in %.2fs: summary:\n", (double)(clock() - t0) / CLOCKS_PER_SEC);
    for (int n = 13; n <= 20; n++) {
        printf("  n=%2d: best_i=%d, G=%d, G/n^1.5=%.4f\n",
               n, best_val[n], n*n - 2*best_val[n], (n*n - 2*best_val[n]) / (n * sqrt((double)n)));
    }
    return 0;
}
