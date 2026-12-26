#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define MAXN 10
#define MAXT 120

typedef struct { int a, b, c; } Triple;
static Triple triples[MAXT];
static int tri_idx[MAXN][MAXN][MAXN];
static int num_tri = 0;

static void init_triples(int n) {
    num_tri = 0;
    memset(tri_idx, -1, sizeof(tri_idx));
    for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++)
            for (int c = b + 1; c < n; c++) {
                tri_idx[a][b][c] = num_tri;
                triples[num_tri++] = (Triple){a, b, c};
            }
}

static uint32_t eval_full(int n, const uint8_t *rules) {
    int nt = num_tri;
    int full = (1 << n) - 1;
    uint16_t n1_pairs[10][45], n3_pairs[10][45];
    int n1_cnt[10] = {0}, n3_cnt[10] = {0};
    for (int t = 0; t < nt; t++) {
        int a = triples[t].a, b = triples[t].b, c = triples[t].c;
        int r = rules[t];
        int who = r % 3;
        int x = (who == 0) ? a : (who == 1 ? b : c);
        uint16_t uv = (uint16_t)(((who != 0) ? (1 << a) : 0) | ((who != 1) ? (1 << b) : 0) | ((who != 2) ? (1 << c) : 0));
        if (r >= 3) n3_pairs[x][n3_cnt[x]++] = uv;
        else        n1_pairs[x][n1_cnt[x]++] = uv;
    }
    uint32_t dp[1024];
    memset(dp, 0, sizeof(uint32_t) * (1 << n));
    dp[0] = 1;
    for (int mask = 0; mask < full; mask++) {
        uint32_t cur = dp[mask];
        if (!cur) continue;
        for (int x = 0; x < n; x++) {
            if (mask & (1 << x)) continue;
            int ok = 1;
            for (int m = 0; m < n1_cnt[x]; m++) {
                if ((mask & n1_pairs[x][m]) == 0) { ok = 0; break; }
            }
            if (!ok) continue;
            for (int m = 0; m < n3_cnt[x]; m++) {
                uint16_t uv = n3_pairs[x][m];
                if ((mask & uv) == uv) { ok = 0; break; }
            }
            if (ok) dp[mask | (1 << x)] += cur;
        }
    }
    return dp[full];
}

static uint32_t eval_subset_dp(int n, int sub_mask, const uint8_t *rules) {
    int elems[10], k = 0;
    for (int i = 0; i < n; i++) if (sub_mask & (1 << i)) elems[k++] = i;
    int full = (1 << k) - 1;
    uint16_t n1_pairs[10][45], n3_pairs[10][45];
    int n1_cnt[10] = {0}, n3_cnt[10] = {0};
    for (int i = 0; i < k; i++)
        for (int j = i + 1; j < k; j++)
            for (int l = j + 1; l < k; l++) {
                int r = rules[tri_idx[elems[i]][elems[j]][elems[l]]];
                int who = r % 3;
                int loc_x = (who == 0) ? i : (who == 1 ? j : l);
                uint16_t loc_uv = (uint16_t)(((who != 0) ? (1 << i) : 0) | ((who != 1) ? (1 << j) : 0) | ((who != 2) ? (1 << l) : 0));
                if (r >= 3) n3_pairs[loc_x][n3_cnt[loc_x]++] = loc_uv;
                else        n1_pairs[loc_x][n1_cnt[loc_x]++] = loc_uv;
            }
    uint32_t dp[1024];
    memset(dp, 0, sizeof(uint32_t) * (1 << k));
    dp[0] = 1;
    for (int mask = 0; mask < full; mask++) {
        uint32_t cur = dp[mask];
        if (!cur) continue;
        for (int x = 0; x < k; x++) {
            if (mask & (1 << x)) continue;
            int ok = 1;
            for (int m = 0; m < n1_cnt[x]; m++) if ((mask & n1_pairs[x][m]) == 0) { ok = 0; break; }
            if (!ok) continue;
            for (int m = 0; m < n3_cnt[x]; m++) { uint16_t uv = n3_pairs[x][m]; if ((mask & uv) == uv) { ok = 0; break; } }
            if (ok) dp[mask | (1 << x)] += cur;
        }
    }
    return dp[full];
}

static uint64_t rng_state = 0x123456789abcdef1ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return rng_state = x;
}
static inline double rand_double(void) {
    return (double)(xorshift64() >> 11) * (1.0 / 9007199254740992.0);
}

static void fishburn_rules(int n, uint8_t *rules) {
    init_triples(n);
    for (int t = 0; t < num_tri; t++) {
        int b1 = triples[t].b + 1;
        rules[t] = (b1 % 2 == 0) ? 1 : 4;
    }
}

static uint32_t run_sa(int n, double secs, uint8_t *out_best, const uint8_t *seed_opt) {
    init_triples(n);
    int nt = num_tri;
    uint8_t cur[MAXT], best[MAXT];
    uint32_t global_best = 0;
    clock_t t0 = clock();
    uint64_t evals = 0;
    int run = 0;

    while ((double)(clock() - t0) / CLOCKS_PER_SEC < secs) {
        run++;
        if (seed_opt && run % 2 == 1) {
            memcpy(cur, seed_opt, nt);
            for (int j = 0; j < 6 + (int)(xorshift64() % 14); j++)
                cur[xorshift64() % nt] = (uint8_t)(xorshift64() % 6);
        } else if (global_best > 0 && run % 3 == 0) {
            memcpy(cur, best, nt);
            for (int j = 0; j < 4 + (int)(xorshift64() % 18); j++)
                cur[xorshift64() % nt] = (uint8_t)(xorshift64() % 6);
        } else {
            fishburn_rules(n, cur);
            if (run > 1) {
                int p = (run % 5 == 0) ? nt : (4 + (int)(xorshift64() % 25));
                for (int j = 0; j < p; j++) cur[xorshift64() % nt] = (uint8_t)(xorshift64() % 6);
            }
        }
        uint32_t cur_sz = eval_full(n, cur);
        evals++;
        if (cur_sz > global_best) {
            global_best = cur_sz;
            memcpy(best, cur, nt);
            printf("  [n=%d] NEW BEST=%u (run=%d evals=%llu t=%.2fs)\n",
                   n, global_best, run, (unsigned long long)evals, (double)(clock() - t0) / CLOCKS_PER_SEC);
            fflush(stdout);
        }
        int steps = (n == 8) ? 80000 : 120000;
        double T0 = (n == 8) ? 6.0 : 10.0, T1 = 0.25;
        for (int st = 0; st < steps; st++) {
            if ((st & 4095) == 0 && (double)(clock() - t0) / CLOCKS_PER_SEC >= secs) break;
            double T = T0 * pow(T1 / T0, (double)st / steps);
            int t = (int)(xorshift64() % nt);
            uint8_t old = cur[t];
            uint8_t nc = (uint8_t)(xorshift64() % 5);
            if (nc >= old) nc++;
            cur[t] = nc;
            uint32_t nxt = eval_full(n, cur);
            evals++;
            int diff = (int)nxt - (int)cur_sz;
            if (diff >= 0 || rand_double() < exp((double)diff / T)) {
                cur_sz = nxt;
                if (cur_sz > global_best) {
                    global_best = cur_sz;
                    memcpy(best, cur, nt);
                    printf("  [n=%d] NEW BEST=%u (run=%d evals=%llu t=%.2fs)\n",
                           n, global_best, run, (unsigned long long)evals, (double)(clock() - t0) / CLOCKS_PER_SEC);
                    fflush(stdout);
                }
            } else {
                cur[t] = old;
            }
        }
    }
    memcpy(out_best, best, nt);
    printf("[n=%d] SA DONE runs=%d evals=%llu best=%u\n", n, run, (unsigned long long)evals, global_best);
    return global_best;
}

int main(void) {
    uint8_t best8[MAXT], seed9[MAXT], best9[MAXT];
    uint32_t b8 = run_sa(8, 3.0, best8, NULL);
    printf("n=8 best=%u BEST8_RULES:", b8);
    init_triples(8);
    for (int i = 0; i < num_tri; i++) printf("%d", best8[i]);
    printf("\n");

    // Lift best8 to n=9 seed (84 triples): keep [0..7] rules, Fishburn on triples containing 8
    fishburn_rules(9, seed9);
    for (int t = 0; t < num_tri; t++) {
        if (triples[t].c < 8) {
            // find index in n=8
            int idx8 = 0;
            for (int a = 0; a < 8; a++)
                for (int b = a + 1; b < 8; b++)
                    for (int c = b + 1; c < 8; c++) {
                        if (a == triples[t].a && b == triples[t].b && c == triples[t].c)
                            seed9[t] = best8[idx8];
                        idx8++;
                    }
        }
    }
    uint32_t b9 = run_sa(9, 8.0, best9, seed9);
    init_triples(9);
    int min5 = 999;
    for (int m = 0; m < 512; m++)
        if (__builtin_popcount(m) == 5) {
            int sz = (int)eval_subset_dp(9, m, best9);
            if (sz < min5) min5 = sz;
        }
    printf("n=9 best=%u min5_abund=%d BEST9_RULES:", b9, min5);
    for (int i = 0; i < 84; i++) printf("%d", best9[i]);
    printf("\n");
    return 0;
}
