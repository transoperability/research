/* Brute-force simple-path enumerator (strict ISO C99).
 * Reads "n m" then m edges "u v". Counts all simple paths with s < end,
 * finds maximum length L and number of maximizers NMAX, and prints results.
 * Note: does not compute vertex-set intersections or mu(G).
 */
#include <stdio.h>
#include <stdlib.h>

#define MAXN 4096
#define MAXDEG 8

static int n, m, deg[MAXN], adj[MAXN][MAXDEG];
static unsigned char used[MAXN];
static long long npaths = 0;
static int best = -1;
static int nbest = 0;

static void dfs(int u, int len, int s) {
    if (len > 0 && s < u) {
        npaths++;
        if (len > best) {
            best = len;
            nbest = 1;
        } else if (len == best) {
            nbest++;
        }
    }
    for (int i = 0; i < deg[u]; i++) {
        int v = adj[u][i];
        if (!used[v]) {
            used[v] = 1;
            dfs(v, len + 1, s);
            used[v] = 0;
        }
    }
}

int main(void) {
    if (scanf("%d %d", &n, &m) != 2) return 2;
    if (n <= 0 || n > MAXN || m < 0) return 3;
    for (int i = 0; i < m; i++) {
        int a, b;
        if (scanf("%d %d", &a, &b) != 2) return 2;
        if (a < 0 || a >= n || b < 0 || b >= n) return 3;
        if (deg[a] >= MAXDEG || deg[b] >= MAXDEG) return 4;
        adj[a][deg[a]++] = b;
        adj[b][deg[b]++] = a;
    }
    for (int s = 0; s < n; s++) {
        used[s] = 1;
        dfs(s, 0, s);
        used[s] = 0;
    }
    printf("N %d M %d PATHS %lld L %d NMAX %d\n", n, m, npaths, best, nbest);
    return 0;
}
