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

static uint64_t rng_state = 0xabcdef0123456789ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return rng_state = x;
}
static inline double rand_double(void) {
    return (double)(xorshift64() >> 11) * (1.0 / 9007199254740992.0);
}

int main(void) {
    // 1. Inspect min4, min5, max8 of our 492 witness
    const char *r9_492 = "055255000000404040450055000055255202044250411104404042450255302225321333235134420442";
    uint8_t rules[84], cur[84], best_non[84];
    init_triples(9);
    for (int i = 0; i < 84; i++) rules[i] = (uint8_t)(r9_492[i] - '0');

    int min4 = 999, min5 = 999, max8 = 0, min8 = 999;
    for (int m = 0; m < 512; m++) {
        int pc = __builtin_popcount(m);
        if (pc == 4) { int s = eval_subset_dp(9, m, rules); if (s < min4) min4 = s; }
        else if (pc == 5) { int s = eval_subset_dp(9, m, rules); if (s < min5) min5 = s; }
        else if (pc == 8) { int s = eval_subset_dp(9, m, rules); if (s > max8) max8 = s; if (s < min8) min8 = s; }
    }
    printf("492 witness check: full=%u min4=%d min5=%d min8=%d max8=%d\n",
           eval_full9(rules), min4, min5, min8, max8);

    // 2. Focused SA searching non-(5,16)-abundant branch (penalize if |D[0..4]| > 15!)
    clock_t t0 = clock();
    uint32_t best_non_sz = 0;
    uint64_t evals = 0;
    for (int rep = 0; rep < 60 && (double)(clock() - t0) / CLOCKS_PER_SEC < 4.5; rep++) {
        memcpy(cur, rules, 84);
        int pert = 2 + (int)(xorshift64() % 12);
        for (int j = 0; j < pert; j++) cur[xorshift64() % 84] = (uint8_t)(xorshift64() % 6);
        uint32_t csz = eval_full9(cur);
        int cs5 = (int)eval_subset_dp(9, 31, cur);
        double cobj = (double)csz - (cs5 > 15 ? 40.0 * (cs5 - 15) : 0.0);
        evals++;
        for (int st = 0; st < 40000; st++) {
            double T = 3.0 * pow(0.1 / 3.0, (double)st / 40000);
            int t = (int)(xorshift64() % 84);
            uint8_t old = cur[t];
            uint8_t nc = (uint8_t)(xorshift64() % 5);
            if (nc >= old) nc++;
            cur[t] = nc;
            uint32_t nsz = eval_full9(cur);
            int ns5 = (int)eval_subset_dp(9, 31, cur);
            evals++;
            double nobj = (double)nsz - (ns5 > 15 ? 40.0 * (ns5 - 15) : 0.0);
            if (nobj >= cobj || rand_double() < exp((nobj - cobj) / T)) {
                cobj = nobj; csz = nsz; cs5 = ns5;
                if (ns5 <= 15 && nsz > best_non_sz) {
                    best_non_sz = nsz;
                    memcpy(best_non, cur, 84);
                    printf("  [NON-(5,16)] NEW BEST=%u (s5=%d evals=%llu t=%.2fs)\n",
                           best_non_sz, ns5, (unsigned long long)evals, (double)(clock() - t0) / CLOCKS_PER_SEC);
                    fflush(stdout);
                }
            } else {
                cur[t] = old;
            }
        }
    }

    // 3. Measure k=5 -> k=6 branching survival (492 witness prefix + random valid k=5 rules with sz5<=15 & sz5>=16)
    init_triples(6);
    int idx5[10], idx6_new[10], p5 = 0, p6 = 0;
    for (int t = 0; t < 20; t++) {
        if (triples[t].c < 5) idx5[p5++] = t;
        else idx6_new[p6++] = t;
    }
    // Check 100,000 random extensions of 492's [0..4] (size 16 or 17) into k=6 (6^10 = 60,466,176 total)
    uint8_t r6[20];
    init_triples(9);
    // Copy 492 rules on [0..4]
    for (int i = 0; i < 10; i++) r6[idx5[i]] = rules[i]; // Note: first 10 of init_triples(9) are NOT [0..4] because sorted a<b<c! Fix mapping:
    int m5 = 0;
    for (int a = 0; a < 5; a++)
        for (int b = a + 1; b < 5; b++)
            for (int c = b + 1; c < 5; c++)
                r6[idx5[m5++]] = rules[tri_idx[a][b][c]];
    init_triples(6);
    uint64_t samp = 200000, surv_40 = 0, surv_42 = 0, surv_45 = 0;
    for (uint64_t s = 0; s < samp; s++) {
        for (int j = 0; j < 10; j++) r6[idx6_new[j]] = (uint8_t)(xorshift64() % 6);
        uint32_t sz6 = eval_subset_dp(6, 63, r6);
        if (sz6 >= 40) surv_40++;
        if (sz6 >= 42) surv_42++;
        if (sz6 == 45) surv_45++;
    }
    printf("k=5(sz=%u)->k=6 sample %llu / 60466176: sz6>=40: %llu (est %.0f/root), sz6>=42: %llu, sz6==45: %llu\n",
           eval_subset_dp(6, 31, r6), (unsigned long long)samp,
           (unsigned long long)surv_40, 60466176.0 * surv_40 / samp,
           (unsigned long long)surv_42, (unsigned long long)surv_45);
    if (best_non_sz > 0) {
        printf("BEST_NON516:");
        for (int i = 0; i < 84; i++) printf("%d", best_non[i]);
        printf("\n");
    }
    return 0;
}
