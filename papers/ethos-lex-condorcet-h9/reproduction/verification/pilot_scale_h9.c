#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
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

int main(void) {
    clock_t t0 = clock();
    init_triples(5);
    int idx4[4] = { tri_idx[0][1][2], tri_idx[0][1][3], tri_idx[0][2][3], tri_idx[1][2][3] };
    int idx5_new[6] = {
        tri_idx[0][1][4], tri_idx[0][2][4], tri_idx[0][3][4],
        tri_idx[1][2][4], tri_idx[1][3][4], tri_idx[2][3][4]
    };

    uint8_t r5[10];
    uint64_t total_ge8_exts = 0, cnt_all4_ge8 = 0, cnt_all4_ge8_le15 = 0, cnt_all4_ge8_ge16 = 0;
    uint64_t cnt_sz5_ge16 = 0, cnt_sz5_20 = 0, cnt_sz5_le15_nz = 0;
    int max_sz5_observed = 0;

    // Exhaustive over all 150 k=4 roots with sz4 >= 8 (and separately count sz4==7 roots)
    int roots_ge8[150];
    int n_roots_ge8 = 0, n_roots_7 = 0;
    for (int code = 0; code < 1296; code++) {
        int tmp = code;
        for (int i = 0; i < 4; i++) { r5[idx4[i]] = (uint8_t)(tmp % 6); tmp /= 6; }
        uint32_t sz4 = eval_subset_dp(5, 15, r5);
        if (sz4 >= 8) roots_ge8[n_roots_ge8++] = code;
        else if (sz4 == 7) n_roots_7++;
    }
    printf("k=4 roots: total=1296, sz>=8: %d, sz==7: %d\n", n_roots_ge8, n_roots_7);

    // Exhaustive over ALL 150 * 46,656 = 6,998,400 extensions of sz4 >= 8 roots!
    for (int ri = 0; ri < n_roots_ge8; ri++) {
        int tmp = roots_ge8[ri];
        for (int i = 0; i < 4; i++) { r5[idx4[i]] = (uint8_t)(tmp % 6); tmp /= 6; }
        for (int c5 = 0; c5 < 46656; c5++) {
            int t2 = c5;
            for (int j = 0; j < 6; j++) { r5[idx5_new[j]] = (uint8_t)(t2 % 6); t2 /= 6; }
            total_ge8_exts++;
            uint32_t sz5 = eval_subset_dp(5, 31, r5);
            if ((int)sz5 > max_sz5_observed) max_sz5_observed = (int)sz5;
            if (sz5 == 0) continue;
            if (sz5 >= 16) cnt_sz5_ge16++;
            else cnt_sz5_le15_nz++;
            if (sz5 == 20) cnt_sz5_20++;

            // Check if all five 4-subsets have sz >= 8
            int ok4 = 1;
            for (int omit = 0; omit < 4; omit++) { // 4-subset omitting 4 is already checked!
                if (eval_subset_dp(5, 31 ^ (1 << omit), r5) < 8) { ok4 = 0; break; }
            }
            if (ok4) {
                cnt_all4_ge8++;
                if (sz5 <= 15) cnt_all4_ge8_le15++;
                else cnt_all4_ge8_ge16++;
            }
        }
    }
    printf("EXHAUSTIVE k=4(>=8)->k=5 (%llu states in %.2fs): max_sz5=%d, sz5==20: %llu, sz5>=16: %llu, 0<sz5<=15: %llu\n",
           (unsigned long long)total_ge8_exts, (double)(clock() - t0) / CLOCKS_PER_SEC,
           max_sz5_observed, (unsigned long long)cnt_sz5_20,
           (unsigned long long)cnt_sz5_ge16, (unsigned long long)cnt_sz5_le15_nz);
    printf("  ALL-4-SUBSETS >= 8: total=%llu -> sz5<=15: %llu, sz5>=16: %llu\n",
           (unsigned long long)cnt_all4_ge8,
           (unsigned long long)cnt_all4_ge8_le15,
           (unsigned long long)cnt_all4_ge8_ge16);
    return 0;
}
