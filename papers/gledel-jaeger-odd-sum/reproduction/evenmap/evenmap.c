/* evenmap.c — 2026-11-18. Map of ALL question sets of size m for static black-peg Mastermind on K_a x K_b x K_c
   (first question fixed to (0,0,0) by vertex-transitivity; the other m-1 are distinct, in increasing vertex index).
   For every set: number of colliding pairs of secrets (0 = resolving) and its shape
     M = number of pegs with exactly one missing colour (sets with a peg missing >= 2 colours go to class M=4),
     E = sum over pegs of  x_p - 2(n_p - miss_p) + m,  x_p = number of colours used exactly once on peg p.
   Per class (M,E): number of sets, minimum number of colliding pairs, number of sets at the minimum, one example,
   and (for up to SAMPLE sets at the minimum) a histogram of the colliding pairs by support (bitmask of pegs where they differ).
   usage: evenmap a b c m stride offset      -> second question index i1 runs over i1 % stride == offset
   progress on stderr (one line per finished i1); result JSON on stdout. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 400
#define MAXM 9
#define SAMPLE 2000
static int dims[3], N, m, stride, offset;
static int col[MAXN][3];
static uint32_t sig[MAXM][MAXN];
static int cc[3][16];
static int q[MAXM];
static uint32_t *stamp; static uint16_t *cnt; static uint32_t ep = 0;
typedef struct { unsigned long long sets, atmin, sampled; long minpairs; int ex[MAXM]; unsigned long long hist[8]; } cls;
static cls st[5][24];
static unsigned long long leaves = 0;

static inline void addq(int d, int v) {
    q[d] = v;
    const uint32_t *prev = d ? sig[d - 1] : NULL; uint32_t *cur = sig[d];
    int x = col[v][0], y = col[v][1], z = col[v][2];
    for (int u = 0; u < N; u++) {
        uint32_t s = (col[u][0] == x) + (col[u][1] == y) + (col[u][2] == z);
        cur[u] = (prev ? prev[u] * 4u : 0u) + s;
    }
    cc[0][x]++; cc[1][y]++; cc[2][z]++;
}
static inline void delq(int v) { cc[0][col[v][0]]--; cc[1][col[v][1]]--; cc[2][col[v][2]]--; }

static void leaf(void) {
    leaves++;
    const uint32_t *s = sig[m - 1]; long pairs = 0; ep++;
    for (int u = 0; u < N; u++) { uint32_t k = s[u]; if (stamp[k] != ep) { stamp[k] = ep; cnt[k] = 0; } pairs += cnt[k]; cnt[k]++; }
    int M = 0, E = 0, bad = 0;
    for (int p = 0; p < 3; p++) {
        int pres = 0, x = 0;
        for (int c = 0; c < dims[p]; c++) { if (cc[p][c] > 0) pres++; if (cc[p][c] == 1) x++; }
        int miss = dims[p] - pres; if (miss > 1) bad = 1; if (miss == 1) M++;
        E += x - 2 * (dims[p] - miss) + m;
    }
    if (bad) { M = 4; E = 0; } if (E > 23) E = 23; if (E < 0) E = 0;
    cls *c = &st[M][E]; c->sets++;
    if (c->sets == 1 || pairs < c->minpairs) { c->minpairs = pairs; c->atmin = 0; c->sampled = 0; memset(c->hist, 0, sizeof c->hist); memcpy(c->ex, q, sizeof(int) * m); }
    if (pairs == c->minpairs) {
        c->atmin++;
        if (c->sampled < SAMPLE && pairs > 0) {
            c->sampled++;
            for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) if (s[u] == s[v]) {
                int sup = (col[u][0] != col[v][0]) | ((col[u][1] != col[v][1]) << 1) | ((col[u][2] != col[v][2]) << 2);
                c->hist[sup]++;
            }
        }
    }
}
static void rec(int d, int start) {
    if (d == m) { leaf(); return; }
    for (int v = start; v <= N - (m - d); v++) {
        if (d == 1 && (v % stride) != offset) continue;
        addq(d, v); rec(d + 1, v + 1); delq(v);
        if (d == 1) { fprintf(stderr, "i1=%d/%d leaves=%llu\n", v, N - 1, leaves); fflush(stderr); }
    }
}
int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: evenmap a b c m stride offset\n"); return 2; }
    dims[0] = atoi(argv[1]); dims[1] = atoi(argv[2]); dims[2] = atoi(argv[3]); m = atoi(argv[4]); stride = atoi(argv[5]); offset = atoi(argv[6]);
    N = dims[0] * dims[1] * dims[2]; if (N > MAXN || m > MAXM || m < 2) return 3;
    for (int x = 0; x < dims[0]; x++) for (int y = 0; y < dims[1]; y++) for (int z = 0; z < dims[2]; z++) { int v = (x * dims[1] + y) * dims[2] + z; col[v][0] = x; col[v][1] = y; col[v][2] = z; }
    size_t T = (size_t)1 << (2 * m); stamp = calloc(T, sizeof(uint32_t)); cnt = calloc(T, sizeof(uint16_t));
    addq(0, 0); rec(1, 1);
    printf("{\"dims\":[%d,%d,%d],\"m\":%d,\"stride\":%d,\"offset\":%d,\"leaves\":%llu,\"classes\":[", dims[0], dims[1], dims[2], m, stride, offset, leaves);
    int first = 1;
    for (int M = 0; M < 5; M++) for (int E = 0; E < 24; E++) { cls *c = &st[M][E]; if (!c->sets) continue;
        printf("%s{\"M\":%d,\"E\":%d,\"sets\":%llu,\"minpairs\":%ld,\"atmin\":%llu,\"sampled\":%llu,\"hist\":[", first ? "" : ",", M, E, c->sets, c->minpairs, c->atmin, c->sampled); first = 0;
        for (int h = 0; h < 8; h++) printf("%s%llu", h ? "," : "", c->hist[h]);
        printf("],\"example\":[");
        for (int i = 0; i < m; i++) printf("%s[%d,%d,%d]", i ? "," : "", col[c->ex[i]][0], col[c->ex[i]][1], col[c->ex[i]][2]);
        printf("]}"); }
    printf("]}\n"); return 0;
}
