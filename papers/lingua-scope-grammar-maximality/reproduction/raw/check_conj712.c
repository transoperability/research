#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

// Exhaustive check of Conjecture 7.12 for n up to NMAX using exact DFS over operator words!
// Notice Proposition 7.11 gives dp[l][r] for 0 <= l <= r <= m when appending o_{r-1} at right!
// Specifically, as we extend word w of length d -> d+1 (setting w[d] = 0 or 1):
// We only need dp[l][d+1] for l = d, d-1, ..., 0 (d+1 integers!).
// Wait: dp[l][d] for all l <= d ALREADY computed along the DFS branch!
// Wait: we ALSO need dp[k+1][d+1] inside the loop? We compute l = d down to 0 so dp[k+1][d+1] is ALREADY computed if wait:
// In Prop 7.11 for subword [l, r]: split is dp[l][k+1] * dp[k+1][r-1] where r-1 = d!
// Both dp[l][k+1] (earlier column <= d) and dp[k+1][d] (column d!) are ALREADY KNOWN!
// So updating column d+1 takes O(d^2) per DFS node, OR at leaves only check inc(w, 0) and inc(w, 1)!
// Actually with N <= 22, O(d^2) is ~200 ops, 2^19 leaves * 200 ~ 10^8 ops ~ 0.1s with -O3!

#define MAXN 26
static uint64_t dp[MAXN][MAXN]; // dp[l][r] = |R(w[l..r-1])|
static int w[MAXN];
static uint64_t alt_a[MAXN + 2];
static uint64_t best_r[MAXN + 2];
static uint64_t best_inc[MAXN + 2];
static uint64_t runner_r[MAXN + 2];
static uint64_t runner_inc[MAXN + 2];
static int target_m;

void dfs(int m) {
    // At current length m (n = m + 1 atoms), update best_r and best_inc
    uint64_t r_cur = dp[0][m];
    int n = m + 1;
    if (r_cur > best_r[n]) {
        runner_r[n] = best_r[n];
        best_r[n] = r_cur;
    } else if (r_cur < best_r[n] && r_cur > runner_r[n]) {
        runner_r[n] = r_cur;
    }
    uint64_t inc0 = 0, inc1 = 0;
    for (int k = 0; k < m; k++) {
        uint64_t prod = dp[0][k + 1] * dp[k + 1][m];
        if (w[k] != 0) inc0 += prod;
        else inc1 += prod;
    }
    uint64_t mx_inc = inc0 > inc1 ? inc0 : inc1;
    if (mx_inc > best_inc[n]) {
        runner_inc[n] = best_inc[n];
        best_inc[n] = mx_inc;
    } else if (mx_inc < best_inc[n] && mx_inc > runner_inc[n]) {
        runner_inc[n] = mx_inc;
    }
    if (m == target_m) return;

    int start_y = (m == 0) ? 0 : 0;
    int end_y = (m == 0) ? 0 : 1; // fix w[0] = 0 by duality
    for (int y = start_y; y <= end_y; y++) {
        w[m] = y;
        dp[m + 1][m + 1] = 1;
        for (int l = m; l >= 0; l--) {
            uint64_t s = dp[l][m];
            for (int k = l; k < m; k++) {
                if (w[k] != y) {
                    s += dp[l][k + 1] * dp[k + 1][m];
                }
            }
            dp[l][m + 1] = s;
        }
        dfs(m + 1);
    }
}

int main(int argc, char **argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 21;
    target_m = nmax - 1;
    // compute alt_a up to nmax + 1
    uint64_t dpa[MAXN + 2][MAXN + 2];
    int wa[MAXN + 2];
    for (int i = 0; i <= nmax + 1; i++) {
        wa[i] = i & 1;
        dpa[i][i] = 1;
    }
    alt_a[1] = 1;
    for (int r = 1; r <= nmax; r++) {
        int y = wa[r - 1];
        dpa[r][r] = 1;
        for (int l = r - 1; l >= 0; l--) {
            uint64_t s = dpa[l][r - 1];
            for (int k = l; k < r - 1; k++) {
                if (wa[k] != y) s += dpa[l][k + 1] * dpa[k + 1][r - 1];
            }
            dpa[l][r] = s;
        }
        alt_a[r + 1] = dpa[0][r];
    }
    dp[0][0] = 1;
    dfs(0);
    for (int n = 2; n <= nmax; n++) {
        uint64_t a_inc = alt_a[n + 1] - alt_a[n];
        printf("n=%2d: best_R=%12llu (alt=%12llu, ok=%d, 2nd=%12llu) | best_inc=%12llu (alt_inc=%12llu, ok=%d, 2nd=%12llu)\n",
               n, (unsigned long long)best_r[n], (unsigned long long)alt_a[n], best_r[n] == alt_a[n], (unsigned long long)runner_r[n],
               (unsigned long long)best_inc[n], (unsigned long long)a_inc, best_inc[n] <= a_inc, (unsigned long long)runner_inc[n]);
    }
    return 0;
}
