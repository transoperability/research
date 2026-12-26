#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int is_canon(const int *w, int n) {
    int seen = 0;
    for (int i = 0; i < n; ++i) {
        if (w[i] > seen) return 0;
        if (w[i] == seen) seen++;
    }
    return 1;
}

typedef struct {
    int q, n, t, d_req, N, M, nwords, d_cap;
    uint64_t *bits;
    int *sz;
    int *ord;
    int *dball;
    int *ndb;
    int best;
    int wit[8];
} Ctx;

static void init_ctx(Ctx *c, int q, int d_req, int n, int t) {
    c->q = q; c->n = n; c->t = t; c->d_req = d_req;
    int N = 1; for (int i = 0; i < n; ++i) N *= q;
    int M = 1; for (int i = 0; i < n - t; ++i) M *= q;
    c->N = N; c->M = M;
    c->nwords = (M + 63) / 64;
    c->bits = (uint64_t *)calloc((size_t)N * c->nwords, sizeof(uint64_t));
    c->sz = (int *)malloc((size_t)N * sizeof(int));
    c->ord = (int *)malloc((size_t)N * sizeof(int));
    c->d_cap = (d_req <= 1) ? 1 : (d_req == 2 ? 12 : 40);
    c->dball = (d_req >= 2) ? (int *)malloc((size_t)N * c->d_cap * sizeof(int)) : NULL;
    c->ndb = (d_req >= 2) ? (int *)calloc((size_t)N, sizeof(int)) : NULL;
    int w[12];
    for (int i = 0; i < N; ++i) {
        int tmp = i;
        for (int k = n - 1; k >= 0; --k) { w[k] = tmp % q; tmp /= q; }
        uint64_t *bp = c->bits + (size_t)i * c->nwords;
        for (int mask = 0; mask < (1 << n); ++mask) {
            int pc = __builtin_popcount(mask);
            if (pc == n - t) {
                int v = 0;
                for (int k = 0; k < n; ++k) if (mask & (1 << (n - 1 - k))) v = v * q + w[k];
                bp[v >> 6] |= (1ULL << (v & 63));
            }
            if (d_req >= 2 && pc == n - (d_req - 1)) {
                int v = 0;
                for (int k = 0; k < n; ++k) if (mask & (1 << (n - 1 - k))) v = v * q + w[k];
                int *dp = c->dball + (size_t)i * c->d_cap;
                int dup = 0;
                for (int u = 0; u < c->ndb[i]; ++u) if (dp[u] == v) { dup = 1; break; }
                if (!dup) dp[c->ndb[i]++] = v;
            }
        }
        int s = 0;
        for (int k = 0; k < c->nwords; ++k) s += __builtin_popcountll(bp[k]);
        c->sz[i] = s;
    }
    int *cnt = (int *)calloc((size_t)(M + 2), sizeof(int));
    for (int i = 0; i < N; ++i) cnt[c->sz[i]]++;
    int acc = 0;
    for (int v = M; v >= 0; --v) { int cc = cnt[v]; cnt[v] = acc; acc += cc; }
    for (int i = 0; i < N; ++i) c->ord[cnt[c->sz[i]]++] = i;
    free(cnt);
}

static void free_ctx(Ctx *c) {
    free(c->bits); free(c->sz); free(c->ord);
    if (c->dball) free(c->dball);
    if (c->ndb) free(c->ndb);
}

static int dist_ok(const Ctx *c, int i, int j) {
    if (c->d_req <= 1) return i != j;
    const int *di = c->dball + (size_t)i * c->d_cap;
    const int *dj = c->dball + (size_t)j * c->d_cap;
    int ni = c->ndb[i], nj = c->ndb[j];
    for (int a = 0; a < ni; ++a)
        for (int b = 0; b < nj; ++b)
            if (di[a] == dj[b]) return 0;
    return 1;
}

static int pop_and(const uint64_t *a, const uint64_t *b, int nw) {
    int s = 0;
    for (int k = 0; k < nw; ++k) s += __builtin_popcountll(a[k] & b[k]);
    return s;
}

static int pop_and3(const uint64_t *a, const uint64_t *b, const uint64_t *d, int nw) {
    int s = 0;
    for (int k = 0; k < nw; ++k) s += __builtin_popcountll(a[k] & b[k] & d[k]);
    return s;
}

// Recursive search for clique of size target_l
static void dfs(Ctx *c, int depth, int target_l, const uint64_t *cur_bits, const int *cands, int ncands, int *cur_ids) {
    if (depth == target_l) {
        int s = 0;
        for (int k = 0; k < c->nwords; ++k) s += __builtin_popcountll(cur_bits[k]);
        if (s > c->best) {
            c->best = s;
            for (int r = 0; r < target_l; ++r) c->wit[r] = cur_ids[r];
        }
        return;
    }
    if (ncands < target_l - depth) return;
    uint64_t next_bits[256]; // nwords <= 256 (M <= 16384)
    int *next_cands = (int *)malloc((size_t)ncands * sizeof(int));
    for (int idx = 0; idx < ncands; ++idx) {
        if (ncands - idx < target_l - depth) break;
        int u = cands[idx];
        if (c->sz[u] <= c->best) break;
        const uint64_t *bu = c->bits + (size_t)u * c->nwords;
        int s = 0;
        for (int k = 0; k < c->nwords; ++k) {
            next_bits[k] = cur_bits[k] & bu[k];
            s += __builtin_popcountll(next_bits[k]);
        }
        if (s <= c->best) continue;
        cur_ids[depth] = u;
        if (depth + 1 == target_l) {
            c->best = s;
            for (int r = 0; r < target_l; ++r) c->wit[r] = cur_ids[r];
            continue;
        }
        int nn = 0;
        for (int jdx = idx + 1; jdx < ncands; ++jdx) {
            int v = cands[jdx];
            if (c->sz[v] <= c->best) break;
            if (!dist_ok(c, u, v)) continue;
            if (pop_and(next_bits, c->bits + (size_t)v * c->nwords, c->nwords) > c->best) {
                next_cands[nn++] = v;
            }
        }
        if (nn >= target_l - (depth + 1)) {
            dfs(c, depth + 1, target_l, next_bits, next_cands, nn, cur_ids);
        }
    }
    free(next_cands);
}

static void run_case(int q, int d_req, int ell, int n, int t) {
    if (n - t < 0) return;
    Ctx ctx;
    init_ctx(&ctx, q, d_req, n, t);
    ctx.best = -1;
    int *cands = (int *)malloc((size_t)ctx.N * sizeof(int));
    int cur_ids[8];
    int w[12];
    for (int ii = 0; ii < ctx.N; ++ii) {
        int i = ctx.ord[ii];
        if (ctx.sz[i] <= ctx.best) break;
        int tmp = i;
        for (int k = n - 1; k >= 0; --k) { w[k] = tmp % q; tmp /= q; }
        if (!is_canon(w, n)) continue;
        const uint64_t *bi = ctx.bits + (size_t)i * ctx.nwords;
        int nn = 0;
        for (int jj = 0; jj < ctx.N; ++jj) {
            int j = ctx.ord[jj];
            if (ctx.sz[j] <= ctx.best) break;
            if (j == i) continue;
            if (!dist_ok(&ctx, i, j)) continue;
            if (pop_and(bi, ctx.bits + (size_t)j * ctx.nwords, ctx.nwords) > ctx.best) {
                cands[nn++] = j;
            }
        }
        cur_ids[0] = i;
        if (nn >= ell - 1) {
            if (ell == 3) {
                for (int a = 0; a < nn; ++a) {
                    int u = cands[a];
                    if (ctx.sz[u] <= ctx.best) break;
                    const uint64_t *bu = ctx.bits + (size_t)u * ctx.nwords;
                    if (pop_and(bi, bu, ctx.nwords) <= ctx.best) continue;
                    for (int b = a + 1; b < nn; ++b) {
                        int v = cands[b];
                        if (ctx.sz[v] <= ctx.best) break;
                        if (!dist_ok(&ctx, u, v)) continue;
                        int s = pop_and3(bi, bu, ctx.bits + (size_t)v * ctx.nwords, ctx.nwords);
                        if (s > ctx.best) {
                            ctx.best = s;
                            ctx.wit[0] = i; ctx.wit[1] = u; ctx.wit[2] = v;
                        }
                    }
                }
            } else {
                dfs(&ctx, 1, ell, bi, cands, nn, cur_ids);
            }
        }
    }
    printf("q=%d d=%d l=%d n=%d t=%d : exact N=%5d | wit=", q, d_req, ell, n, t, ctx.best);
    if (ctx.best >= 0) {
        for (int r = 0; r < ell; ++r) {
            int tmp = ctx.wit[r];
            for (int k = n - 1; k >= 0; --k) { w[k] = tmp % q; tmp /= q; }
            for (int k = 0; k < n; ++k) putchar('0' + w[k]);
            if (r + 1 < ell) putchar(',');
        }
    }
    putchar('\n');
    fflush(stdout);
    free(cands);
    free_ctx(&ctx);
}

int main(void) {
    printf("=== Binary baseline q=2 l=3,4 d=1 ===\n");
    for (int t = 1; t <= 4; ++t)
        for (int n = t + 2; n <= 8; ++n)
            run_case(2, 1, 3, n, t);
    for (int t = 1; t <= 3; ++t)
        for (int n = t + 3; n <= 8; ++n)
            run_case(2, 1, 4, n, t);

    printf("=== q=3 l=3 d=1 (Zhu Question 1) ===\n");
    for (int t = 1; t <= 5; ++t)
        for (int n = t + 1; n <= 8; ++n)
            run_case(3, 1, 3, n, t);

    printf("=== q=3 l=4 d=1 ===\n");
    for (int t = 1; t <= 4; ++t)
        for (int n = t + 1; n <= 7; ++n)
            run_case(3, 1, 4, n, t);

    printf("=== q=4 l=3 d=1 ===\n");
    for (int t = 1; t <= 4; ++t)
        for (int n = t + 1; n <= 7; ++n)
            run_case(4, 1, 3, n, t);

    printf("=== q=3 l=3 d=2 (Zhu Question 2) ===\n");
    for (int t = 2; t <= 5; ++t)
        for (int n = t + 1; n <= 8; ++n)
            run_case(3, 2, 3, n, t);
    return 0;
}
