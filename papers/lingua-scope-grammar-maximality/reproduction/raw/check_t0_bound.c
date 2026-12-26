#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define MAXN 25
// Theorem 7.2 bottom-up vs top-down on DFS?
// Note T0[0][m] can be updated in DFS ONLY when appending LEFT (w -> y w), OR wait:
// In Theorem 7.2: T_ell(0, m) = sum_{0<=k<m, o_k=ell} p_{1-ell}(0, k) * M_ell(k+1, m).
// Remember M_0(k+1, m) = M_1(k+1, m) = |R(w[k+1..m-1])| = dp[k+1][m] (when k+1 < m, else 1)!
// AND p_0(0, k) = T0_pref(k) (already known along DFS? Wait: T0(0, k) depends ONLY on prefix w[0..k-1]!).
// SO IF WE STORE T0_pref[0..m] and T1_pref[0..m] ON THE DFS STACK:
// When appending w[m] = y (moving m -> m+1):
// We ALREADY know dp[0..m+1][m+1]!
// And T0_pref[m+1] = sum_{0<=k<=m, w[k]==0} (k==0 ? 1 : T1_pref[k]) * dp[k+1][m+1]!
// T1_pref[m+1] = sum_{0<=k<=m, w[k]==1} (k==0 ? 1 : T0_pref[k]) * dp[k+1][m+1]!
//Wait: at DFS node m, dp[k+1][m+1] is computed for ALL k! So T0_pref[m+1] takes O(m)!!

static uint64_t dp[MAXN][MAXN];
static uint64_t T0p[MAXN], T1p[MAXN];
static int w[MAXN];
static uint64_t alt_T0[MAXN + 2], alt_T1[MAXN + 2], alt_U[MAXN + 2], alt_a[MAXN + 2];
static uint64_t max_T0[MAXN + 2];
static int target_m;

void dfs(int m) {
    int n = m + 1;
    if (m > 0) {
        if (T0p[m] > max_T0[n]) max_T0[n] = T0p[m];
        if (T1p[m] > max_T0[n]) max_T0[n] = T1p[m];
    }
    if (m == target_m) return;
    int start_y = 0;
    int end_y = (m == 0) ? 0 : 1; // by 0<->1 symmetry fix w[0]=0
    for (int y = start_y; y <= end_y; y++) {
        w[m] = y;
        dp[m + 1][m + 1] = 1;
        for (int l = m; l >= 0; l--) {
            uint64_t s = dp[l][m];
            for (int k = l; k < m; k++) {
                if (w[k] != y) s += dp[l][k + 1] * dp[k + 1][m];
            }
            dp[l][m + 1] = s;
        }
        uint64_t s0 = 0, s1 = 0;
        for (int k = 0; k <= m; k++) {
            uint64_t right = dp[k + 1][m + 1];
            if (w[k] == 0) s0 += (k == 0 ? 1 : T1p[k]) * right;
            else s1 += (k == 0 ? 1 : T0p[k]) * right;
        }
        T0p[m + 1] = s0;
        T1p[m + 1] = s1;
        dfs(m + 1);
    }
}

int main(int argc, char **argv) {
    int nmax = argc > 1 ? atoi(argv[1]) : 22;
    target_m = nmax - 1;
    // Compute alt values:
    uint64_t dpa[MAXN + 2][MAXN + 2], ta0[MAXN + 2], ta1[MAXN + 2];
    int wa[MAXN + 2];
    for (int i = 0; i <= nmax; i++) { wa[i] = i & 1; dpa[i][i] = 1; }
    alt_a[1] = 1; alt_U[1] = 1;
    for (int r = 1; r < nmax; r++) {
        int y = wa[r - 1];
        dpa[r][r] = 1;
        for (int l = r - 1; l >= 0; l--) {
            uint64_t s = dpa[l][r - 1];
            for (int k = l; k < r - 1; k++) if (wa[k] != y) s += dpa[l][k + 1] * dpa[k + 1][r - 1];
            dpa[l][r] = s;
        }
        uint64_t s0 = 0, s1 = 0;
        for (int k = 0; k < r; k++) {
            if (wa[k] == 0) s0 += (k == 0 ? 1 : ta1[k]) * dpa[k + 1][r];
            else s1 += (k == 0 ? 1 : ta0[k]) * dpa[k + 1][r];
        }
        ta0[r] = s0; ta1[r] = s1;
        alt_T0[r + 1] = s0; alt_T1[r + 1] = s1;
        alt_U[r + 1] = s0 > s1 ? s0 : s1;
        alt_a[r + 1] = dpa[0][r];
    }
    // Check identity sum_{k=0}^{m-1} U(k+1)*a(m-k) == a(m+1):
    for (int n = 2; n <= nmax; n++) {
        uint64_t rhs = 0;
        for (int k = 0; k < n - 1; k++) rhs += alt_U[k + 1] * alt_a[n - 1 - k];
        if (rhs != alt_a[n]) printf("MISMATCH identity at n=%d: rhs=%llu vs a=%llu\n", n, (unsigned long long)rhs, (unsigned long long)alt_a[n]);
    }
    dp[0][0] = 1;
    dfs(0);
    for (int n = 2; n <= nmax; n++) {
        printf("n=%2d: max_T01=%12llu vs U(n)=%12llu | equal=%d\n",
               n, (unsigned long long)max_T0[n], (unsigned long long)alt_U[n], max_T0[n] == alt_U[n]);
    }
    return 0;
}
