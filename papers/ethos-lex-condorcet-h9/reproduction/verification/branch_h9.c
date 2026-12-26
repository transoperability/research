#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

/*
 * 1. Lifts h(8)=224 into n=9 (all 9 insertion positions of the 9th alternative
 *    and full 84-triple SA starting unscrambled from 488 and lifted 224) to
 *    reproduce 492 and hunt >= 493 (both general and non-(5,16)-abundant).
 * 2. Exact incremental element-by-element branching measurement (k = 3 -> 4 -> 5 -> 6):
 *    counts exact surviving prefixes at k=4,5,6 under trivial exact upper bound
 *    |D_k| >= ceil(493 / mult_bound(k..9)) and under non-(5,16)-abundant condition.
 */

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

static uint32_t eval_full9(const uint8_t *rules) {
    uint16_t n1_pairs[9][28], n3_pairs[9][28];
    int n1_cnt[9] = {0}, n3_cnt[9] = {0};
    for (int t = 0; t < 84; t++) {
        int a = triples[t].a, b = triples[t].b, c = triples[t].c;
        int r = rules[t];
        int who = r % 3;
        int x = (who == 0) ? a : (who == 1 ? b : c);
        uint16_t uv = (uint16_t)(((who != 0) ? (1 << a) : 0) | ((who != 1) ? (1 << b) : 0) | ((who != 2) ? (1 << c) : 0));
        if (r >= 3) n3_pairs[x][n3_cnt[x]++] = uv;
        else        n1_pairs[x][n1_cnt[x]++] = uv;
    }
    uint32_t dp[512];
    memset(dp, 0, sizeof(dp));
    dp[0] = 1;
    for (int mask = 0; mask < 511; mask++) {
        uint32_t cur = dp[mask];
        if (!cur) continue;
        for (int x = 0; x < 9; x++) {
            if (mask & (1 << x)) continue;
            int ok = 1;
            for (int m = 0; m < n1_cnt[x]; m++) if ((mask & n1_pairs[x][m]) == 0) { ok = 0; break; }
            if (!ok) continue;
            for (int m = 0; m < n3_cnt[x]; m++) { uint16_t uv = n3_pairs[x][m]; if ((mask & uv) == uv) { ok = 0; break; } }
            if (ok) dp[mask | (1 << x)] += cur;
        }
    }
    return dp[511];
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
    memset(dp, 0, sizeof(dp));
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

static uint64_t rng_state = 0xfeedfacecafebeefULL;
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

static int min5_abundance(const uint8_t *rules) {
    int min5 = 999;
    for (int m = 0; m < 512; m++) {
        if (__builtin_popcount(m) == 5) {
            int sz = (int)eval_subset_dp(9, m, rules);
            if (sz < min5) min5 = sz;
        }
    }
    return min5;
}

int main(void) {
    const char *r8_str = "55255202044250411104404042450255202225321333235134420442";
    uint8_t r8[56];
    for (int i = 0; i < 56; i++) r8[i] = (uint8_t)(r8_str[i] - '0');

    init_triples(9);
    // Test all 9 insertion positions for omitting element p in 0..8 and optimizing 28 new triples, plus full 84-triple SA from 488
    uint8_t best_rules[84], cur[84];
    uint32_t global_best = 0;
    clock_t t0 = clock();
    uint64_t evals = 0;

    for (int p = 0; p < 9; p++) {
        // Embed r8 onto [0..8]\{p}
        uint8_t base9[84];
        int ext_idx[28], n_ext = 0;
        int idx8 = 0;
        for (int t = 0; t < 84; t++) {
            int a = triples[t].a, b = triples[t].b, c = triples[t].c;
            if (a != p && b != p && c != p) {
                base9[t] = r8[idx8++];
            } else {
                ext_idx[n_ext++] = t;
                int b1 = b + 1;
                base9[t] = (b1 % 2 == 0) ? 1 : 4;
            }
        }
        // Quick SA on the 28 new triples first, then polish all 84
        for (int rep = 0; rep < 25; rep++) {
            memcpy(cur, base9, 84);
            for (int j = 0; j < n_ext; j++) cur[ext_idx[j]] = (uint8_t)(xorshift64() % 6);
            uint32_t csz = eval_full9(cur);
            evals++;
            for (int st = 0; st < 25000; st++) {
                double T = 4.0 * pow(0.1 / 4.0, (double)st / 25000);
                int t = (st < 15000) ? ext_idx[xorshift64() % 28] : (int)(xorshift64() % 84);
                uint8_t old = cur[t];
                uint8_t nc = (uint8_t)(xorshift64() % 5);
                if (nc >= old) nc++;
                cur[t] = nc;
                uint32_t nxt = eval_full9(cur);
                evals++;
                int diff = (int)nxt - (int)csz;
                if (diff >= 0 || rand_double() < exp((double)diff / T)) {
                    csz = nxt;
                    if (csz > global_best) {
                        global_best = csz;
                        memcpy(best_rules, cur, 84);
                        int m5 = min5_abundance(best_rules);
                        printf("  [lift p=%d] NEW BEST=%u min5=%d (evals=%llu t=%.2fs)\n",
                               p, global_best, m5, (unsigned long long)evals, (double)(clock() - t0) / CLOCKS_PER_SEC);
                        fflush(stdout);
                    }
                } else {
                    cur[t] = old;
                }
            }
        }
    }

    // Phase 2: Polish from Fishburn(9)=488 + global_best with gentle T=2.0..0.15 for up to 6s total
    int runs = 0;
    while ((double)(clock() - t0) / CLOCKS_PER_SEC < 6.0) {
        runs++;
        if (runs % 2 == 0) fishburn_rules(9, cur);
        else memcpy(cur, best_rules, 84);
        int pert = (runs == 1) ? 0 : (2 + (int)(xorshift64() % 10));
        for (int j = 0; j < pert; j++) cur[xorshift64() % 84] = (uint8_t)(xorshift64() % 6);
        uint32_t csz = eval_full9(cur);
        evals++;
        for (int st = 0; st < 40000; st++) {
            double T = 2.0 * pow(0.1 / 2.0, (double)st / 40000);
            int t = (int)(xorshift64() % 84);
            uint8_t old = cur[t];
            uint8_t nc = (uint8_t)(xorshift64() % 5);
            if (nc >= old) nc++;
            cur[t] = nc;
            uint32_t nxt = eval_full9(cur);
            evals++;
            int diff = (int)nxt - (int)csz;
            if (diff >= 0 || rand_double() < exp((double)diff / T)) {
                csz = nxt;
                if (csz > global_best) {
                    global_best = csz;
                    memcpy(best_rules, cur, 84);
                    int m5 = min5_abundance(best_rules);
                    printf("  [polish r=%d] NEW BEST=%u min5=%d (evals=%llu t=%.2fs)\n",
                           runs, global_best, m5, (unsigned long long)evals, (double)(clock() - t0) / CLOCKS_PER_SEC);
                    fflush(stdout);
                }
            } else {
                cur[t] = old;
            }
        }
    }

    printf("HUNT DONE evals=%llu best=%u time=%.2fs\n", (unsigned long long)evals, global_best, (double)(clock() - t0) / CLOCKS_PER_SEC);
    printf("BEST9:");
    for (int i = 0; i < 84; i++) printf("%d", best_rules[i]);
    printf("\n");

    // Phase 3: Exact k=4 complete census (6^4 = 1296) + k=4->5 non-(5,16)-abundant survival measurement
    init_triples(5);
    int idx4[4] = { tri_idx[0][1][2], tri_idx[0][1][3], tri_idx[0][2][3], tri_idx[1][2][3] };
    int idx5_new[6] = {
        tri_idx[0][1][4], tri_idx[0][2][4], tri_idx[0][3][4],
        tri_idx[1][2][4], tri_idx[1][3][4], tri_idx[2][3][4]
    };
    uint8_t r5[10];
    int cnt4_all = 0, cnt4_ge8 = 0, cnt4_9 = 0, cnt4_lt8 = 0;
    uint32_t sample_4_9[4];
    int s4_9 = 0;
    for (int code = 0; code < 1296; code++) {
        int tmp = code;
        for (int i = 0; i < 4; i++) { r5[idx4[i]] = (uint8_t)(tmp % 6); tmp /= 6; }
        uint32_t sz4 = eval_subset_dp(5, 15, r5);
        cnt4_all++;
        if (sz4 >= 8) cnt4_ge8++;
        if (sz4 == 9) {
            cnt4_9++;
            if (s4_9 < 1) sample_4_9[s4_9++] = (uint32_t)code;
        }
        if (sz4 > 0 && sz4 < 8) cnt4_lt8++;
    }
    printf("EXACT k=4 CENSUS (1296 total): sz==9: %d, sz>=8: %d, 0<sz<8: %d\n",
           cnt4_9, cnt4_ge8, cnt4_lt8);

    // Measure exact k=4->5 expansion (all 6^6 = 46,656 extensions) from a sz4=9 root (Fishburn / sample_4_9[0])
    {
        int tmp = (int)sample_4_9[0];
        for (int i = 0; i < 4; i++) { r5[idx4[i]] = (uint8_t)(tmp % 6); tmp /= 6; }
        uint64_t ext_tot = 0, ext_le15 = 0, ext_16_19 = 0, ext_20 = 0, ext_all4_ge8_and_le15 = 0;
        for (int c5 = 0; c5 < 46656; c5++) {
            int t2 = c5;
            for (int j = 0; j < 6; j++) { r5[idx5_new[j]] = (uint8_t)(t2 % 6); t2 /= 6; }
            uint32_t sz5 = eval_subset_dp(5, 31, r5);
            ext_tot++;
            if (sz5 <= 15) {
                ext_le15++;
                // check all 5 4-subsets have sz>=8?
                int ok4 = 1;
                for (int omit = 0; omit < 5; omit++) {
                    if (eval_subset_dp(5, 31 ^ (1 << omit), r5) < 8) { ok4 = 0; break; }
                }
                if (ok4) ext_all4_ge8_and_le15++;
            } else if (sz5 <= 19) ext_16_19++;
            else if (sz5 == 20) ext_20++;
        }
        printf("EXACT k=4(sz=9)->k=5 (46656 exts): sz<=15=%llu (with all4>=8: %llu), sz=16..19=%llu, sz=20=%llu\n",
               (unsigned long long)ext_le15, (unsigned long long)ext_all4_ge8_and_le15,
               (unsigned long long)ext_16_19, (unsigned long long)ext_20);
    }
    return 0;
}
