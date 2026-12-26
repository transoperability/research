#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MAXN 22
static uint64_t dp[MAXN][MAXN];
static int w[MAXN];
static int target_m;
static uint64_t fails_any = 0;
static uint64_t fails_strict = 0;
static uint64_t fails_end = 0; // test specifically flipping at FIRST equal pair or LAST equal pair!

static uint64_t eval_word(const int *arr, int m) {
    uint64_t d[MAXN][MAXN];
    for (int i = 0; i <= m; i++) d[i][i] = 1;
    for (int len = 1; len <= m; len++) {
        for (int l = 0; l <= m - len; l++) {
            int r = l + len;
            int y = arr[r - 1];
            uint64_t s = d[l][r - 1];
            for (int k = l; k < r - 1; k++) {
                if (arr[k] != y) s += d[l][k + 1] * d[k + 1][r - 1];
            }
            d[l][r] = s;
        }
    }
    return d[0][m];
}

void dfs(int m) {
    if (m == target_m) {
        uint64_t r0 = dp[0][m];
        int has_eq = 0;
        uint64_t best_flip = 0;
        int tmp[MAXN];
        int first_p = -1, last_p = -1;
        for (int p = 1; p < m; p++) {
            if (w[p - 1] == w[p]) {
                if (first_p < 0) first_p = p;
                last_p = p;
                has_eq = 1;
                for (int i = 0; i < m; i++) tmp[i] = (i < p) ? w[i] : (1 - w[i]);
                uint64_t val = eval_word(tmp, m);
                if (val > best_flip) best_flip = val;
            }
        }
        if (has_eq) {
            if (best_flip < r0) {
                fails_any++;
                if (fails_any <= 10) {
                    printf("FAIL(<) m=%d w=", m);
                    for (int i = 0; i < m; i++) printf("%d", w[i]);
                    printf(" r0=%llu best_flip=%llu\n", (unsigned long long)r0, (unsigned long long)best_flip);
                }
            }
            if (best_flip <= r0) fails_strict++;
            // Check just {first_p, last_p}:
            uint64_t best_ends = 0;
            for (int idx = 0; idx < 2; idx++) {
                int p = idx == 0 ? first_p : last_p;
                for (int i = 0; i < m; i++) tmp[i] = (i < p) ? w[i] : (1 - w[i]);
                uint64_t val = eval_word(tmp, m);
                if (val > best_ends) best_ends = val;
            }
            if (best_ends < r0) fails_end++;
        }
        return;
    }
    int end_y = (m == 0) ? 0 : 1;
    for (int y = 0; y <= end_y; y++) {
        w[m] = y;
        dp[m + 1][m + 1] = 1;
        for (int l = m; l >= 0; l--) {
            uint64_t s = dp[l][m];
            for (int k = l; k < m; k++) if (w[k] != y) s += dp[l][k + 1] * dp[k + 1][m];
            dp[l][m + 1] = s;
        }
        dfs(m + 1);
    }
}

int main() {
    dp[0][0] = 1;
    for (int m = 2; m <= 16; m++) {
        target_m = m;
        fails_any = fails_strict = fails_end = 0;
        dfs(0);
        printf("m=%2d (n=%2d): fails_any(<)=%llu, fails_strict(<=)=%llu, fails_first_or_last(<)=%llu\n",
               m, m + 1, (unsigned long long)fails_any, (unsigned long long)fails_strict, (unsigned long long)fails_end);
        fflush(stdout);
    }
    return 0;
}
