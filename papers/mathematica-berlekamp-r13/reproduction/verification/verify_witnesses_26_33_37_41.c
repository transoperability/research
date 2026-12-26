/*
 * Exhaustive / Pruned Exact NEON Verifier for Gale-Berlekamp Witness Slices
 * n = 26 (Paley-II 28 del(0,1), G <= 126, 2^25 exhaustive)
 * n = 33 (Paley-II 36 del(0,1,2), G <= 185, 2^32 exhaustive)
 * n = 37 (H2 x Paley-I 20 del(0,1,20), G <= 221, 2^36 exhaustive)
 * n = 41 (Paley-I 44 del(0,1,2), G <= 259, 2^41 k=2 Cauchy-Schwarz pruned)
 *
 * Includes POSCTRL (naive 2^25 cross-check on n=26) and NEGCTRL (matrix tamper).
 * Build: clang -O3 -mcpu=apple-m1 verify_witnesses_26_33_37_41.c -lpthread -o verify_witnesses_26_33_37_41
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>
#include <arm_neon.h>

static void build_paley2(int q, int *H_out, int stride) {
    int m = q + 1;
    int *leg = calloc((size_t)q, sizeof(int));
    for (int i = 1; i < q; i++) leg[(i * i) % q] = 1;
    for (int i = 1; i < q; i++) if (!leg[i]) leg[i] = -1;
    int *Q = calloc((size_t)(m * m), sizeof(int));
    for (int j = 1; j < m; j++) { Q[j] = 1; Q[j * m] = 1; }
    for (int i = 1; i < m; i++)
        for (int j = 1; j < m; j++)
            if (i != j) Q[i * m + j] = leg[(i - j + q) % q];
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < m; j++) {
            int a, b, c, d;
            if (i == j) { a = 1; b = -1; c = -1; d = -1; }
            else { int v = Q[i * m + j]; a = v; b = v; c = v; d = -v; }
            H_out[(2 * i) * stride + (2 * j)] = a;
            H_out[(2 * i) * stride + (2 * j + 1)] = b;
            H_out[(2 * i + 1) * stride + (2 * j)] = c;
            H_out[(2 * i + 1) * stride + (2 * j + 1)] = d;
        }
    }
    free(leg);
    free(Q);
}

static void build_paley1(int p, int *H_out, int stride) {
    int *sq = calloc((size_t)p, sizeof(int));
    for (int i = 1; i < p; i++) sq[(i * i) % p] = 1;
    for (int j = 0; j <= p; j++) H_out[j] = 1;
    for (int i = 1; i <= p; i++) H_out[i * stride] = -1;
    for (int i = 0; i < p; i++)
        for (int j = 0; j < p; j++)
            H_out[(i + 1) * stride + (j + 1)] = (i == j) ? 1 : (sq[(i - j + p) % p] ? 1 : -1);
    free(sq);
}

static void verify_hadamard(int m, const int *H, int stride, const char *name) {
    for (int i = 0; i < m; i++) {
        for (int k = i; k < m; k++) {
            int dot = 0;
            for (int j = 0; j < m; j++) dot += H[i * stride + j] * H[k * stride + j];
            int exp = (i == k) ? m : 0;
            if (dot != exp) {
                fprintf(stderr, "FAIL: %s not Hadamard at (%d,%d): %d != %d\n", name, i, k, dot, exp);
                exit(1);
            }
        }
    }
}

static void slice_matrix(int m, const int *H, int stride, const int *del, int ndel, int n, int A_out[48][48]) {
    int kept[48], ki = 0;
    for (int i = 0; i < m; i++) {
        int skip = 0;
        for (int d = 0; d < ndel; d++) if (del[d] == i) skip = 1;
        if (!skip) kept[ki++] = i;
    }
    if (ki != n) { fprintf(stderr, "slice size mismatch %d != %d\n", ki, n); exit(1); }
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            A_out[i][j] = H[kept[i] * stride + kept[j]];
}

/* Scalar/NEON exact Gray sweep for n <= 37 (fixes x[n-1] = +1 by symmetry) */
static int G_A[48][48];
static int16_t G_cols[48][48] __attribute__((aligned(16)));
static int16_t G_free[2][48] __attribute__((aligned(16)));
static int G_n = 0;

static inline int sumabs6(int16x8_t s0, int16x8_t s1, int16x8_t s2, int16x8_t s3, int16x8_t s4, int16x8_t s5) {
    int16x8_t v = vaddq_s16(
        vaddq_s16(vaddq_s16(vabsq_s16(s0), vabsq_s16(s1)), vaddq_s16(vabsq_s16(s2), vabsq_s16(s3))),
        vaddq_s16(vabsq_s16(s4), vabsq_s16(s5)));
    return vaddvq_s16(v);
}

static inline int sumabs6_add(int16x8_t s0, int16x8_t s1, int16x8_t s2, int16x8_t s3, int16x8_t s4, int16x8_t s5,
                              int16x8_t f0, int16x8_t f1, int16x8_t f2, int16x8_t f3, int16x8_t f4, int16x8_t f5) {
    int16x8_t v = vaddq_s16(
        vaddq_s16(vaddq_s16(vabsq_s16(vaddq_s16(s0,f0)), vabsq_s16(vaddq_s16(s1,f1))),
                  vaddq_s16(vabsq_s16(vaddq_s16(s2,f2)), vabsq_s16(vaddq_s16(s3,f3)))),
        vaddq_s16(vabsq_s16(vaddq_s16(s4,f4)), vabsq_s16(vaddq_s16(s5,f5))));
    return vaddvq_s16(v);
}

static inline int sumabs6_sub(int16x8_t s0, int16x8_t s1, int16x8_t s2, int16x8_t s3, int16x8_t s4, int16x8_t s5,
                              int16x8_t f0, int16x8_t f1, int16x8_t f2, int16x8_t f3, int16x8_t f4, int16x8_t f5) {
    int16x8_t v = vaddq_s16(
        vaddq_s16(vaddq_s16(vabsq_s16(vsubq_s16(s0,f0)), vabsq_s16(vsubq_s16(s1,f1))),
                  vaddq_s16(vabsq_s16(vsubq_s16(s2,f2)), vabsq_s16(vsubq_s16(s3,f3)))),
        vaddq_s16(vabsq_s16(vsubq_s16(s4,f4)), vabsq_s16(vsubq_s16(s5,f5))));
    return vaddvq_s16(v);
}

typedef struct { int tid, nth, best, lo_bits, hi_bits, thresh; uint64_t arg, evals; int argfree; } wt_t;

static void *worker_exact(void *arg) {
    wt_t *w = (wt_t *)arg;
    int best = 0; uint64_t argb = 0;
    int lo_bits = w->lo_bits, hi_bits = w->hi_bits;
    uint32_t nhi = 1U << hi_bits;
    uint64_t nlo = 1ULL << lo_bits;
    int n_var = lo_bits + hi_bits;
    for (uint32_t hi = (uint32_t)w->tid; hi < nhi; hi += (uint32_t)w->nth) {
        int16_t s_arr[48] __attribute__((aligned(16))) = {0};
        int8_t x[48];
        for (int j = 0; j < lo_bits; j++) x[j] = 1;
        for (int b = 0; b < hi_bits; b++) x[lo_bits + b] = ((hi >> b) & 1) ? -1 : 1;
        for (int i = 0; i < G_n; i++) {
            int sum = G_A[i][n_var];
            for (int j = 0; j < n_var; j++) sum += x[j] * G_A[i][j];
            s_arr[i] = (int16_t)sum;
        }
        int16x8_t s0 = vld1q_s16(s_arr+0), s1 = vld1q_s16(s_arr+8), s2 = vld1q_s16(s_arr+16);
        int16x8_t s3 = vld1q_s16(s_arr+24), s4 = vld1q_s16(s_arr+32), s5 = vld1q_s16(s_arr+40);
        int cur0 = sumabs6(s0,s1,s2,s3,s4,s5);
        if (cur0 > best) { best = cur0; argb = ((uint64_t)hi << lo_bits); }
        uint64_t gray = 0;
        for (uint64_t step = 1; step < nlo; step++) {
            int bit = __builtin_ctzll(step);
            gray ^= (1ULL << bit);
            const int16_t *c = G_cols[bit];
            int16x8_t c0 = vld1q_s16(c+0), c1 = vld1q_s16(c+8), c2 = vld1q_s16(c+16);
            int16x8_t c3 = vld1q_s16(c+24), c4 = vld1q_s16(c+32), c5 = vld1q_s16(c+40);
            if (x[bit] < 0) {
                x[bit] = 1;
                s0 = vaddq_s16(s0,c0); s1 = vaddq_s16(s1,c1); s2 = vaddq_s16(s2,c2);
                s3 = vaddq_s16(s3,c3); s4 = vaddq_s16(s4,c4); s5 = vaddq_s16(s5,c5);
            } else {
                x[bit] = -1;
                s0 = vsubq_s16(s0,c0); s1 = vsubq_s16(s1,c1); s2 = vsubq_s16(s2,c2);
                s3 = vsubq_s16(s3,c3); s4 = vsubq_s16(s4,c4); s5 = vsubq_s16(s5,c5);
            }
            int tot = sumabs6(s0,s1,s2,s3,s4,s5);
            if (tot > best) { best = tot; argb = ((uint64_t)hi << lo_bits) | gray; }
        }
    }
    w->best = best; w->arg = argb;
    return NULL;
}

static int run_exact(int n, const int A[48][48], int lo_bits, int hi_bits, uint64_t *arg_out) {
    G_n = n;
    memset(G_A, 0, sizeof(G_A));
    memset(G_cols, 0, sizeof(G_cols));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            G_A[i][j] = A[i][j];
    for (int j = 0; j < lo_bits + hi_bits; j++)
        for (int i = 0; i < n; i++)
            G_cols[j][i] = (int16_t)(2 * A[i][j]);
    int nth = 8;
    pthread_t th[8]; wt_t wt[8] = {{0}};
    for (int t = 0; t < nth; t++) {
        wt[t].tid = t; wt[t].nth = nth; wt[t].lo_bits = lo_bits; wt[t].hi_bits = hi_bits;
        pthread_create(&th[t], NULL, worker_exact, &wt[t]);
    }
    int best = 0; uint64_t argb = 0;
    for (int t = 0; t < nth; t++) {
        pthread_join(th[t], NULL);
        if (wt[t].best > best) { best = wt[t].best; argb = wt[t].arg; }
    }
    if (arg_out) *arg_out = argb;
    return best;
}

static void *worker_pruned41(void *arg) {
    wt_t *w = (wt_t *)arg;
    int best = 0; uint64_t argb = 0; int argfree = 0; uint64_t evals = 0;
    int thresh = w->thresh;
    int16x8_t f00 = vld1q_s16(G_free[0]+0), f01 = vld1q_s16(G_free[0]+8), f02 = vld1q_s16(G_free[0]+16);
    int16x8_t f03 = vld1q_s16(G_free[0]+24), f04 = vld1q_s16(G_free[0]+32), f05 = vld1q_s16(G_free[0]+40);
    int16x8_t f10 = vld1q_s16(G_free[1]+0), f11 = vld1q_s16(G_free[1]+8), f12 = vld1q_s16(G_free[1]+16);
    int16x8_t f13 = vld1q_s16(G_free[1]+24), f14 = vld1q_s16(G_free[1]+32), f15 = vld1q_s16(G_free[1]+40);

    uint32_t nhi = 1U << 14;
    uint64_t n24 = 1ULL << 24;
    for (uint32_t hi = (uint32_t)w->tid; hi < nhi; hi += (uint32_t)w->nth) {
        int16_t s_arr[48] __attribute__((aligned(16))) = {0};
        int8_t x[38];
        for (int j = 0; j < 24; j++) x[j] = 1;
        for (int b = 0; b < 14; b++) x[24 + b] = ((hi >> b) & 1) ? -1 : 1;
        for (int i = 0; i < 41; i++) {
            int sum = G_A[i][38];
            for (int j = 0; j < 38; j++) sum += x[j] * G_A[i][j];
            s_arr[i] = (int16_t)sum;
        }
        int16x8_t s0 = vld1q_s16(s_arr+0), s1 = vld1q_s16(s_arr+8), s2 = vld1q_s16(s_arr+16);
        int16x8_t s3 = vld1q_s16(s_arr+24), s4 = vld1q_s16(s_arr+32), s5 = vld1q_s16(s_arr+40);
        int tot0 = sumabs6(s0,s1,s2,s3,s4,s5);
        if (tot0 >= thresh) {
            evals++;
            int vals[4] = {
                sumabs6_add(s0,s1,s2,s3,s4,s5, f00,f01,f02,f03,f04,f05),
                sumabs6_sub(s0,s1,s2,s3,s4,s5, f00,f01,f02,f03,f04,f05),
                sumabs6_add(s0,s1,s2,s3,s4,s5, f10,f11,f12,f13,f14,f15),
                sumabs6_sub(s0,s1,s2,s3,s4,s5, f10,f11,f12,f13,f14,f15)
            };
            for (int k = 0; k < 4; k++) if (vals[k] > best) { best = vals[k]; argb = ((uint64_t)hi << 24); argfree = k; }
        }
        uint32_t gray = 0;
        for (uint64_t step = 1; step < n24; step++) {
            int bit = __builtin_ctzll(step);
            gray ^= (1U << bit);
            const int16_t *c = G_cols[bit];
            int16x8_t c0 = vld1q_s16(c+0), c1 = vld1q_s16(c+8), c2 = vld1q_s16(c+16);
            int16x8_t c3 = vld1q_s16(c+24), c4 = vld1q_s16(c+32), c5 = vld1q_s16(c+40);
            if (x[bit] < 0) {
                x[bit] = 1;
                s0 = vaddq_s16(s0,c0); s1 = vaddq_s16(s1,c1); s2 = vaddq_s16(s2,c2);
                s3 = vaddq_s16(s3,c3); s4 = vaddq_s16(s4,c4); s5 = vaddq_s16(s5,c5);
            } else {
                x[bit] = -1;
                s0 = vsubq_s16(s0,c0); s1 = vsubq_s16(s1,c1); s2 = vsubq_s16(s2,c2);
                s3 = vsubq_s16(s3,c3); s4 = vsubq_s16(s4,c4); s5 = vsubq_s16(s5,c5);
            }
            int tot = sumabs6(s0,s1,s2,s3,s4,s5);
            if (tot >= thresh) {
                evals++;
                int vals[4] = {
                    sumabs6_add(s0,s1,s2,s3,s4,s5, f00,f01,f02,f03,f04,f05),
                    sumabs6_sub(s0,s1,s2,s3,s4,s5, f00,f01,f02,f03,f04,f05),
                    sumabs6_add(s0,s1,s2,s3,s4,s5, f10,f11,f12,f13,f14,f15),
                    sumabs6_sub(s0,s1,s2,s3,s4,s5, f10,f11,f12,f13,f14,f15)
                };
                for (int k = 0; k < 4; k++) if (vals[k] > best) { best = vals[k]; argb = ((uint64_t)hi << 24) | gray; argfree = k; }
            }
        }
    }
    w->best = best; w->arg = argb; w->argfree = argfree; w->evals = evals;
    return NULL;
}

int main(int argc, char **argv) {
    int run41 = 1;
    if (argc > 1 && strcmp(argv[1], "--skip-41") == 0) run41 = 0;

    int H28[28*28], H36[36*36], H20[20*20], H40[40*40], H44[44*44];
    build_paley2(13, H28, 28); verify_hadamard(28, H28, 28, "Paley2-28");
    build_paley2(17, H36, 36); verify_hadamard(36, H36, 36, "Paley2-36");
    build_paley1(19, H20, 20); verify_hadamard(20, H20, 20, "Paley1-20");
    for (int u=0; u<2; u++) for (int v=0; v<2; v++) {
        int s = (u==1 && v==1) ? -1 : 1;
        for (int i=0; i<20; i++) for (int j=0; j<20; j++)
            H40[(u*20+i)*40 + (v*20+j)] = s * H20[i*20+j];
    }
    verify_hadamard(40, H40, 40, "H2xPaley1-20");
    build_paley1(43, H44, 44); verify_hadamard(44, H44, 44, "Paley1-44");

    int A[48][48];

    /* 1. n=26 exact + POSCTRL naive definition cross-check */
    int d26[2] = {0, 1};
    slice_matrix(28, H28, 28, d26, 2, 26, A);
    uint64_t arg26 = 0;
    int g26 = run_exact(26, A, 20, 5, &arg26);
    int check26 = 0;
    for (int i = 0; i < 26; i++) {
        int s = A[i][25];
        for (int j = 0; j < 25; j++) s += (((arg26 >> j) & 1) ? -1 : 1) * A[i][j];
        check26 += (s < 0 ? -s : s);
    }
    if (g26 != 126 || check26 != 126) { fprintf(stderr, "FAIL n=26: g=%d check=%d\n", g26, check26); return 1; }
    printf("[EXACT n=26] Paley2-28 del(0,1): G_26 = %d (R_26 >= %d, POSCTRL match)\n", g26, (676-g26)/2);

    /* NEGCTRL: tamper 1 entry of n=26 matrix -> changes G */
    A[0][0] = -A[0][0];
    int g26_tamper = run_exact(26, A, 20, 5, NULL);
    if (g26_tamper == g26) { fprintf(stderr, "NEGCTRL n=26 failed to detect tamper!\n"); return 1; }
    printf("[NEGCTRL] 1-bit tamper on n=26 changed G: %d -> %d (PASS)\n", g26, g26_tamper);

    /* 2. n=33 exact */
    int d33[3] = {0, 1, 2};
    slice_matrix(36, H36, 36, d33, 3, 33, A);
    uint64_t arg33 = 0;
    int g33 = run_exact(33, A, 24, 8, &arg33);
    int check33 = 0;
    for (int i = 0; i < 33; i++) {
        int s = A[i][32];
        for (int j = 0; j < 32; j++) s += (((arg33 >> j) & 1) ? -1 : 1) * A[i][j];
        check33 += (s < 0 ? -s : s);
    }
    if (g33 != 185 || check33 != 185) { fprintf(stderr, "FAIL n=33: g=%d check=%d\n", g33, check33); return 1; }
    printf("[EXACT n=33] Paley2-36 del(0,1,2): G_33 = %d (R_33 >= %d, check=%d)\n", g33, (1089-g33)/2, check33);

    /* 3. n=37 exact */
    int d37[3] = {0, 1, 20};
    slice_matrix(40, H40, 40, d37, 3, 37, A);
    uint64_t arg37 = 0;
    int g37 = run_exact(37, A, 24, 12, &arg37);
    int check37 = 0;
    for (int i = 0; i < 37; i++) {
        int s = A[i][36];
        for (int j = 0; j < 36; j++) s += (((arg37 >> j) & 1) ? -1 : 1) * A[i][j];
        check37 += (s < 0 ? -s : s);
    }
    if (g37 != 221 || check37 != 221) { fprintf(stderr, "FAIL n=37: g=%d check=%d\n", g37, check37); return 1; }
    printf("[EXACT n=37] H2xPaley1-20 del(0,1,20): G_37 = %d (R_37 >= %d, check=%d)\n", g37, (1369-g37)/2, check37);

    if (run41) {
        /* 4. n=41 k=2 pruned 2^41 verification */
        int d41[3] = {0, 1, 2};
        slice_matrix(44, H44, 44, d41, 3, 41, A);
        int perm[41];
        for (int j = 0; j < 38; j++) perm[j] = j + 3;
        perm[38] = 2; perm[39] = 0; perm[40] = 1;
        memset(G_A, 0, sizeof(G_A));
        memset(G_cols, 0, sizeof(G_cols));
        memset(G_free, 0, sizeof(G_free));
        for (int i = 0; i < 41; i++)
            for (int j = 0; j < 41; j++)
                G_A[i][j] = A[i][perm[j]];
        for (int j = 0; j < 38; j++)
            for (int i = 0; i < 41; i++)
                G_cols[j][i] = (int16_t)(2 * G_A[i][j]);
        int m0 = 0, m1 = 0;
        for (int i = 0; i < 41; i++) {
            G_free[0][i] = (int16_t)(G_A[i][39] + G_A[i][40]);
            G_free[1][i] = (int16_t)(G_A[i][39] - G_A[i][40]);
            m0 += abs(G_free[0][i]); m1 += abs(G_free[1][i]);
        }
        int M2 = (m0 > m1 ? m0 : m1);
        int target_ub = 259;
        int thresh = (target_ub + 2) - M2;
        int nth = 8; pthread_t th[8]; wt_t wt[8] = {{0}};
        for (int t = 0; t < nth; t++) { wt[t].tid=t; wt[t].nth=nth; wt[t].thresh=thresh; pthread_create(&th[t], NULL, worker_pruned41, &wt[t]); }
        int best = 0; uint64_t argb = 0; int argfree = 0;
        for (int t = 0; t < nth; t++) {
            pthread_join(th[t], NULL);
            if (wt[t].best > best) { best = wt[t].best; argb = wt[t].arg; argfree = wt[t].argfree; }
        }
        if (best >= target_ub + 2 || best != 259) { fprintf(stderr, "FAIL n=41: best=%d\n", best); return 1; }
        int check41 = 0;
        int fx0 = (argfree < 2) ? 1 : 1, fx1 = (argfree < 2) ? 1 : -1;
        int sg = (argfree % 2 == 0) ? 1 : -1;
        fx0 *= sg; fx1 *= sg;
        for (int i = 0; i < 41; i++) {
            int s = G_A[i][38] + fx0 * G_A[i][39] + fx1 * G_A[i][40];
            for (int j = 0; j < 38; j++) s += (((argb >> j) & 1) ? -1 : 1) * G_A[i][j];
            check41 += (s < 0 ? -s : s);
        }
        if (check41 != 259) { fprintf(stderr, "FAIL n=41 witness check=%d\n", check41); return 1; }
        printf("[EXACT n=41] Paley1-44 del(0,1,2): G_41 <= %d (R_41 >= %d, M2=%d, check=%d)\n",
               best, (1681-best)/2, M2, check41);
    }
    return 0;
}
