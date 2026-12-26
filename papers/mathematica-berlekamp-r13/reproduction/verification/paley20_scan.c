#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

static uint64_t rng_state = 9876543210123ULL;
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

void shuffle_arr(int *a, int n) {
    for (int i = n - 1; i > 0; i--) {
        int j = (int)(xorshift64() % (i + 1));
        int t = a[i]; a[i] = a[j]; a[j] = t;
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
    // Build Paley20
    int qr[19] = {0};
    for (int x = 1; x < 19; x++) qr[(x * x) % 19] = 1;
    int P20[20][20] = {0};
    for (int i = 0; i < 19; i++) {
        P20[19][i] = 1; P20[i][19] = 1;
        for (int j = 0; j < 19; j++) {
            P20[i][j] = (i == j || !qr[(j - i + 19) % 19]) ? 1 : 0;
        }
    }
    // Check Paley20 full (n=20)
    uint32_t c20[24] = {0};
    for (int j = 0; j < 20; j++) for (int i = 0; i < 20; i++) if (P20[i][j]) c20[j] |= (1U << i);
    int v20 = eval_exact(20, c20);
    printf("Paley20 exact (n=20): i=%d (G=%d, G/n^1.5=%.4f)\n", v20, 400 - 2*v20, (400 - 2*v20) / (20*sqrt(20.0)));
    save_best(20, c20, v20);

    // Check random row/col deletions of Paley20 for n=17, 18, 19
    int best[20] = {0};
    int reps[20] = {0};
    reps[17] = 150; reps[18] = 80; reps[19] = 40;
    for (int n = 17; n <= 19; n++) {
        int r_idx[20], c_idx[20];
        for (int k = 0; k < 20; k++) { r_idx[k] = k; c_idx[k] = k; }
        for (int t = 0; t < reps[n]; t++) {
            if (t > 0) { shuffle_arr(r_idx, 20); shuffle_arr(c_idx, 20); }
            uint32_t cols[24] = {0};
            for (int j = 0; j < n; j++) for (int i = 0; i < n; i++) if (P20[r_idx[i]][c_idx[j]]) cols[j] |= (1U << i);
            int v = eval_exact(n, cols);
            if (v > best[n]) {
                best[n] = v;
                printf("Paley20 slice n=%d (t=%d): i=%d (G=%d, G/n^1.5=%.4f)\n",
                       n, t, v, n*n - 2*v, (n*n - 2*v) / (n * sqrt((double)n)));
                fflush(stdout);
                save_best(n, cols, v);
            }
        }
    }
    return 0;
}
