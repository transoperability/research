#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

/*
 * Exact Bitmask-DP Evaluator & Tabu Hunter for Peak-Pit Condorcet Domains (n <= 10)
 * Peak-pit never conditions on triple a < b < c:
 *   0: 1N1 (a not 1st), 1: 2N1 (b not 1st), 2: 3N1 (c not 1st),
 *   3: 1N3 (a not 3rd), 4: 2N3 (b not 3rd), 5: 3N3 (c not 3rd).
 * DP transition over mask in [0 .. (1<<n)-1]:
 *   x can be placed next at `mask` iff for all triples {x,u,v}:
 *     not (x has N1 and (mask & ((1<<u)|(1<<v))) == 0)
 *     not (x has N3 and (mask & ((1<<u)|(1<<v))) == ((1<<u)|(1<<v)))
 * Exact O(n * 2^n) evaluation verified against brute-force n! enumeration!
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

// Fast exact DP size of peak-pit domain on subset bitmask `sub_mask` (or full (1<<n)-1)
static uint32_t eval_subset_dp(int n, int sub_mask, const uint8_t *rules) {
    int elems[MAXN], k = 0;
    for (int i = 0; i < n; i++) if (sub_mask & (1 << i)) elems[k++] = i;
    int full = (1 << k) - 1;
    // Build local forbidden masks inside `k`-bit DP:
    // For local x in 0..k-1, collect pairs (local u, local v) whose N1 or N3 forbids x.
    uint16_t n1_pairs[MAXN][45], n3_pairs[MAXN][45];
    int n1_cnt[MAXN] = {0}, n3_cnt[MAXN] = {0};

    for (int i = 0; i < k; i++)
        for (int j = i + 1; j < k; j++)
            for (int l = j + 1; l < k; l++) {
                int r = rules[tri_idx[elems[i]][elems[j]][elems[l]]];
                int who = r % 3;
                int is_n3 = (r >= 3);
                int loc_x = (who == 0) ? i : (who == 1 ? j : l);
                int loc_uv = ((who != 0) ? (1 << i) : 0) | ((who != 1) ? (1 << j) : 0) | ((who != 2) ? (1 << l) : 0);
                if (is_n3) n3_pairs[loc_x][n3_cnt[loc_x]++] = (uint16_t)loc_uv;
                else       n1_pairs[loc_x][n1_cnt[loc_x]++] = (uint16_t)loc_uv;
            }

    static uint32_t dp[1 << MAXN];
    memset(dp, 0, sizeof(uint32_t) * (1 << k));
    dp[0] = 1;
    for (int mask = 0; mask < full; mask++) {
        uint32_t cur = dp[mask];
        if (!cur) continue;
        for (int x = 0; x < k; x++) {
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

// Fast n=9 full DP using pre-indexed rules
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
    return dp[511];
}

// Brute-force permutation counter for positive-control cross-check (n <= 8)
static int perm[10];
static uint8_t bf_used[10];
static uint32_t bf_count = 0;
static void bf_dfs(int n, int pos, const uint8_t *rules) {
    if (pos == n) {
        int rnk[10];
        for (int i = 0; i < n; i++) rnk[perm[i]] = i;
        for (int t = 0; t < num_tri; t++) {
            int ra = rnk[triples[t].a], rb = rnk[triples[t].b], rc = rnk[triples[t].c];
            int r = rules[t];
            int rw = (r % 3 == 0) ? ra : ((r % 3 == 1) ? rb : rc);
            if (r < 3) {
                if (rw < ra || rw < rb || rw < rc) {} // check smallest
                if ((rw <= ra) && (rw <= rb) && (rw <= rc)) return; // first!
            } else {
                if ((rw >= ra) && (rw >= rb) && (rw >= rc)) return; // last!
            }
        }
        bf_count++;
        return;
    }
    for (int x = 0; x < n; x++) {
        if (!bf_used[x]) { bf_used[x] = 1; perm[pos] = x; bf_dfs(n, pos + 1, rules); bf_used[x] = 0; }
    }
}

static uint64_t rng_state = 0x9e3779b97f4a7c15ULL;
static inline uint64_t xorshift64(void) {
    uint64_t x = rng_state;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return rng_state = x;
}

static void fishburn_rules(int n, uint8_t *rules) {
    init_triples(n);
    for (int t = 0; t < num_tri; t++) {
        int b1 = triples[t].b + 1; // 1-based middle element
        rules[t] = (b1 % 2 == 0) ? 1 : 4; // 2N1 (even), 2N3 (odd)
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

int main(int argc, char **argv) {
    uint8_t rules[MAXT];

    // 1. Cross-check DP against brute-force n! on Fishburn & random rules for n=3..7
    printf("=== STEP 1: Brute-force vs Bitmask-DP cross-check & Fishburn positive-control ===\n");
    for (int n = 3; n <= 9; n++) {
        fishburn_rules(n, rules);
        uint32_t dp_sz = eval_subset_dp(n, (1 << n) - 1, rules);
        if (n <= 7) {
            bf_count = 0; memset(bf_used, 0, sizeof(bf_used));
            bf_dfs(n, 0, rules);
            if (bf_count != dp_sz) {
                printf("BUG! n=%d bf=%u dp=%u\n", n, bf_count, dp_sz);
                return 1;
            }
        }
        printf("  Fishburn(n=%d): exact=%u%s\n", n, dp_sz, n <= 7 ? " (BF==DP verified)" : "");
    }

    // Also verify 10 random rules on n=7 against BF
    init_triples(7);
    for (int s = 0; s < 10; s++) {
        for (int t = 0; t < num_tri; t++) rules[t] = (uint8_t)(xorshift64() % 6);
        uint32_t dp_sz = eval_subset_dp(7, 127, rules);
        bf_count = 0; memset(bf_used, 0, sizeof(bf_used));
        bf_dfs(7, 0, rules);
        if (bf_count != dp_sz) { printf("BUG random n=7!\n"); return 1; }
    }
    printf("  Random 10/10 BF==DP n=7 PASS!\n");

    // 2. Hill-climb / Iterated Local Search on n=8 (positive-control 224) and n=9 (reproduce 492 + hunt >= 493)
    double tlim = argc >= 2 ? atof(argv[1]) : 8.0;
    clock_t t0 = clock();
    init_triples(9);
    uint8_t best_rules[84], cur[84];
    uint32_t global_best = 0;
    uint64_t evals = 0;
    int restarts = 0;

    while ((double)(clock() - t0) / CLOCKS_PER_SEC < tlim) {
        restarts++;
        if (restarts % 4 == 1) {
            fishburn_rules(9, cur);
            // perturb k random triples
            int p = 3 + (int)(xorshift64() % 18);
            for (int j = 0; j < p; j++) cur[xorshift64() % 84] = (uint8_t)(xorshift64() % 6);
        } else if (global_best >= 488 && (restarts % 4 == 2)) {
            memcpy(cur, best_rules, 84);
            int p = 4 + (int)(xorshift64() % 16);
            for (int j = 0; j < p; j++) cur[xorshift64() % 84] = (uint8_t)(xorshift64() % 6);
        } else {
            for (int t = 0; t < 84; t++) cur[t] = (uint8_t)(xorshift64() % 6);
        }

        uint32_t cur_sz = eval_full9(cur);
        evals++;
        int stale = 0;
        while (stale < 2 && (double)(clock() - t0) / CLOCKS_PER_SEC < tlim) {
            int best_t = -1, best_c = -1;
            uint32_t best_nb = cur_sz;
            // Randomized greedy 1-triple sweep (420 neighbors total!)
            int order[84];
            for (int i = 0; i < 84; i++) order[i] = i;
            for (int i = 83; i > 0; i--) {
                int j = (int)(xorshift64() % (i + 1));
                int tmp = order[i]; order[i] = order[j]; order[j] = tmp;
            }
            for (int oi = 0; oi < 84; oi++) {
                int t = order[oi];
                uint8_t old = cur[t];
                for (int c = 0; c < 6; c++) {
                    if (c == old) continue;
                    cur[t] = (uint8_t)c;
                    uint32_t sz = eval_full9(cur);
                    evals++;
                    if (sz > best_nb || (sz == best_nb && (xorshift64() & 7) == 0)) {
                        best_nb = sz; best_t = t; best_c = c;
                    }
                }
                cur[t] = old;
            }
            if (best_t >= 0 && best_nb > cur_sz) {
                cur[best_t] = (uint8_t)best_c;
                cur_sz = best_nb;
                stale = 0;
            } else if (best_t >= 0 && stale == 0) {
                cur[best_t] = (uint8_t)best_c; // 1 plateau step
                stale = 1;
            } else {
                break;
            }
        }
        if (cur_sz > global_best) {
            global_best = cur_sz;
            memcpy(best_rules, cur, 84);
            int m5 = min5_abundance(best_rules);
            printf("  NEW BEST n=9: size=%u min5_abund=%d (restarts=%d evals=%llu t=%.2fs)\n",
                   global_best, m5, restarts, (unsigned long long)evals, (double)(clock() - t0) / CLOCKS_PER_SEC);
            fflush(stdout);
            if (global_best >= 493) break;
        }
    }
    printf("DONE restarts=%d evals=%llu best=%u time=%.2fs\n",
           restarts, (unsigned long long)evals, global_best, (double)(clock() - t0) / CLOCKS_PER_SEC);
    if (global_best >= 488) {
        printf("BEST_RULES:");
        for (int t = 0; t < 84; t++) printf("%d", best_rules[t]);
        printf("\n");
    }
    return 0;
}
