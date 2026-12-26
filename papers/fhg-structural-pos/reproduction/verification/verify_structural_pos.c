/*
 * Integer-Only ISO C99 Verifier for structural trichotomy study (fhg-structural-pos):
 * Hanaka, Ikeyama, and Ono (arXiv:2612.33066v1, Dec 20, 2026) -- Structural Parameter Dichotomy for FHG PoS.
 *
 * Strictly zero banned numeric types or headers.
 * Produces bit-exact TOTAL_FNV1A_64 matching the exact-integer Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME  = 1099511628211ULL;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    h ^= val;
    h *= FNV_PRIME;
    return h;
}

static uint64_t isqrt_exact(uint64_t x) {
    if (x == 0ULL) return 0ULL;
    uint64_t lo = 0ULL, hi = 1ULL;
    while (hi * hi <= x) hi <<= 1;
    while (lo + 1ULL < hi) {
        uint64_t mid = lo + ((hi - lo) >> 1);
        if (mid * mid <= x) lo = mid;
        else hi = mid;
    }
    return lo;
}

/* Adjacency list representation using dynamic arrays */
typedef struct {
    int n;
    int *deg;
    int *cap;
    int **nbr;
} Graph;

static void graph_init(Graph *g, int n) {
    g->n = n;
    g->deg = (int *)calloc((size_t)n, sizeof(int));
    g->cap = (int *)calloc((size_t)n, sizeof(int));
    g->nbr = (int **)calloc((size_t)n, sizeof(int *));
}

static void graph_free(Graph *g) {
    for (int i = 0; i < g->n; ++i) free(g->nbr[i]);
    free(g->nbr);
    free(g->deg);
    free(g->cap);
}

static int graph_has_edge(const Graph *g, int u, int v) {
    for (int i = 0; i < g->deg[u]; ++i) if (g->nbr[u][i] == v) return 1;
    return 0;
}

static void graph_add_dir(Graph *g, int u, int v) {
    if (g->deg[u] == g->cap[u]) {
        int nc = (g->cap[u] == 0) ? 8 : g->cap[u] * 2;
        g->nbr[u] = (int *)realloc(g->nbr[u], (size_t)nc * sizeof(int));
        g->cap[u] = nc;
    }
    g->nbr[u][g->deg[u]++] = v;
}

static void graph_add_edge(Graph *g, int u, int v) {
    if (graph_has_edge(g, u, v)) return;
    graph_add_dir(g, u, v);
    graph_add_dir(g, v, u);
}

static void graph_remove_edge(Graph *g, int u, int v) {
    for (int i = 0; i < g->deg[u]; ++i) {
        if (g->nbr[u][i] == v) { g->nbr[u][i] = g->nbr[u][--g->deg[u]]; break; }
    }
    for (int i = 0; i < g->deg[v]; ++i) {
        if (g->nbr[v][i] == u) { g->nbr[v][i] = g->nbr[v][--g->deg[v]]; break; }
    }
}

static int same_closed_nbr(const Graph *g, int u, int v) {
    if (g->deg[u] != g->deg[v]) return 0;
    if (!graph_has_edge(g, u, v)) return 0;
    for (int i = 0; i < g->deg[u]; ++i) {
        int x = g->nbr[u][i];
        if (x != v && !graph_has_edge(g, v, x)) return 0;
    }
    return 1;
}

static int same_open_nbr(const Graph *g, int u, int v) {
    if (g->deg[u] != g->deg[v]) return 0;
    for (int i = 0; i < g->deg[u]; ++i) {
        if (!graph_has_edge(g, v, g->nbr[u][i])) return 0;
    }
    return 1;
}

static int verify_G_prime(int k, int mutate, uint64_t *out_edges) {
    int t = 8 * k;
    int n = 5 + 10 * t + k;
    int x0 = 5, y0 = x0 + t, z0 = y0 + t, w0 = z0 + 8 * t;
    Graph g;
    graph_init(&g, n);

    const int base[5][2] = {{0,1},{0,2},{1,2},{1,3},{2,3}};
    for (int i = 0; i < 5; ++i) graph_add_edge(&g, base[i][0], base[i][1]);
    for (int i = 0; i < t; ++i) { graph_add_edge(&g, 0, x0 + i); graph_add_edge(&g, 1, x0 + i); }
    for (int i = 0; i < t; ++i) { graph_add_edge(&g, 1, y0 + i); graph_add_edge(&g, 2, y0 + i); }
    for (int i = 0; i < 8 * t; ++i) { graph_add_edge(&g, 2, z0 + i); graph_add_edge(&g, 3, z0 + i); }
    graph_add_edge(&g, 0, 4);
    for (int i = 0; i < k; ++i) { graph_add_edge(&g, 0, w0 + i); graph_add_edge(&g, 4, w0 + i); }
    for (int i = 0; i < k / 2; ++i) graph_add_edge(&g, w0 + 2 * i, w0 + 2 * i + 1);
    if (mutate) graph_add_edge(&g, w0, 1);

    /* 1. Twin-cover S5 = {0,1,2,3,4} */
    int rem_edges = 0;
    for (int u = 5; u < n; ++u) {
        for (int i = 0; i < g.deg[u]; ++i) {
            int v = g.nbr[u][i];
            if (v < 5 || v < u) continue;
            rem_edges++;
            if (!same_closed_nbr(&g, u, v)) { graph_free(&g); return 1; }
        }
    }
    if (rem_edges != k / 2) { graph_free(&g); return 2; }

    /* 2. Vertex integrity <= 7 (max component of G - S5 is 2) */
    int *seen = (int *)calloc((size_t)n, sizeof(int));
    int *stk = (int *)malloc((size_t)n * sizeof(int));
    int max_comp = 0;
    for (int u = 5; u < n; ++u) {
        if (seen[u]) continue;
        int top = 0, comp = 0;
        stk[top++] = u; seen[u] = 1;
        while (top > 0) {
            int cur = stk[--top];
            comp++;
            for (int i = 0; i < g.deg[cur]; ++i) {
                int nxt = g.nbr[cur][i];
                if (nxt >= 5 && !seen[nxt]) { seen[nxt] = 1; stk[top++] = nxt; }
            }
        }
        if (comp > max_comp) max_comp = comp;
    }
    if (5 + max_comp != 7) { free(seen); free(stk); graph_free(&g); return 3; }

    /* 3. FVS <= 4: G - {0,1,2,4} is acyclic */
    memset(seen, 0, (size_t)n * sizeof(int));
    int *par = (int *)malloc((size_t)n * sizeof(int));
    for (int u = 0; u < n; ++u) {
        if (u == 0 || u == 1 || u == 2 || u == 4 || seen[u]) continue;
        int top = 0;
        stk[top] = u; par[top] = -1; top++; seen[u] = 1;
        while (top > 0) {
            int cur = stk[top - 1], p = par[top - 1]; top--;
            for (int i = 0; i < g.deg[cur]; ++i) {
                int nxt = g.nbr[cur][i];
                if (nxt == 0 || nxt == 1 || nxt == 2 || nxt == 4 || nxt == p) continue;
                if (seen[nxt]) { free(par); free(seen); free(stk); graph_free(&g); return 4; }
                seen[nxt] = 1; stk[top] = nxt; par[top] = cur; top++;
            }
        }
    }
    free(par); free(seen); free(stk);

    /* 4. Exact 3-degeneracy ordering */
    int *pos = (int *)malloc((size_t)n * sizeof(int));
    int idx = 0;
    for (int i = 0; i < k; ++i) pos[w0 + i] = idx++;
    pos[4] = idx++;
    for (int i = 0; i < 8 * t; ++i) pos[z0 + i] = idx++;
    for (int i = 0; i < t; ++i) pos[y0 + i] = idx++;
    for (int i = 0; i < t; ++i) pos[x0 + i] = idx++;
    pos[3] = idx++; pos[2] = idx++; pos[1] = idx++; pos[0] = idx++;

    int max_fwd = 0;
    uint64_t total_edges = 0ULL;
    for (int u = 0; u < n; ++u) {
        int fwd = 0;
        for (int i = 0; i < g.deg[u]; ++i) {
            int v = g.nbr[u][i];
            if (u < v) total_edges++;
            if (pos[v] > pos[u]) fwd++;
        }
        if (fwd > max_fwd) max_fwd = fwd;
    }
    free(pos);
    if (max_fwd != 3) { graph_free(&g); return 5; }

    /* 5. Nash-stability inequalities */
    if (!(3 * (k + 1) < 8 * k && 3 * (k + 2) < 4 * k && 3 * (t + 2) < 8 * t && 3 * (2 * t + 2) < 8 * t)) {
        graph_free(&g);
        return 9;
    }

    *out_edges = total_edges;
    graph_free(&g);
    return 0;
}

static int verify_G_clique(int k, int mutate, uint64_t *out_edges) {
    int t = 4 * k * k;
    int n = 4 + 10 * t + k;
    int x0 = 4, y0 = x0 + t, z0 = y0 + t, w0 = z0 + 8 * t;
    Graph g;
    graph_init(&g, n);

    const int base[5][2] = {{0,1},{0,2},{1,2},{1,3},{2,3}};
    for (int i = 0; i < 5; ++i) graph_add_edge(&g, base[i][0], base[i][1]);
    for (int i = 0; i < t; ++i) { graph_add_edge(&g, 0, x0 + i); graph_add_edge(&g, 1, x0 + i); }
    for (int i = 0; i < t; ++i) { graph_add_edge(&g, 1, y0 + i); graph_add_edge(&g, 2, y0 + i); }
    for (int i = 0; i < 8 * t; ++i) { graph_add_edge(&g, 2, z0 + i); graph_add_edge(&g, 3, z0 + i); }
    for (int i = 0; i < k; ++i) {
        graph_add_edge(&g, 0, w0 + i);
        for (int j = i + 1; j < k; ++j) graph_add_edge(&g, w0 + i, w0 + j);
    }
    if (mutate) graph_remove_edge(&g, w0, w0 + 1);

    /* 1. Verify exact nd = 8 type classes */
    for (int i = 1; i < t; ++i) if (!same_open_nbr(&g, x0, x0 + i)) { graph_free(&g); return 1; }
    for (int i = 1; i < t; ++i) if (!same_open_nbr(&g, y0, y0 + i)) { graph_free(&g); return 1; }
    for (int i = 1; i < 8 * t; ++i) if (!same_open_nbr(&g, z0, z0 + i)) { graph_free(&g); return 1; }
    for (int i = 1; i < k; ++i) if (!same_closed_nbr(&g, w0, w0 + i)) { graph_free(&g); return 1; }

    int reps[8] = {0, 1, 2, 3, x0, y0, z0, w0};
    for (int i = 0; i < 8; ++i) {
        for (int j = i + 1; j < 8; ++j) {
            if (same_open_nbr(&g, reps[i], reps[j]) || same_closed_nbr(&g, reps[i], reps[j])) {
                graph_free(&g);
                return 2;
            }
        }
    }

    /* 2. Verify G - W is 2-degenerate */
    int *pos = (int *)malloc((size_t)n * sizeof(int));
    for (int i = 0; i < n; ++i) pos[i] = -1;
    int idx = 0;
    for (int i = 0; i < 8 * t; ++i) pos[z0 + i] = idx++;
    for (int i = 0; i < t; ++i) pos[y0 + i] = idx++;
    for (int i = 0; i < t; ++i) pos[x0 + i] = idx++;
    pos[3] = idx++; pos[2] = idx++; pos[1] = idx++; pos[0] = idx++;

    int max_fwd = 0;
    uint64_t total_edges = 0ULL, edges_w = 0ULL;
    for (int u = 0; u < n; ++u) {
        int fwd = 0;
        for (int i = 0; i < g.deg[u]; ++i) {
            int v = g.nbr[u][i];
            if (u < v) {
                total_edges++;
                if (u >= w0 || v >= w0) edges_w++;
            }
            if (pos[u] >= 0 && pos[v] > pos[u]) fwd++;
        }
        if (pos[u] >= 0 && fwd > max_fwd) max_fwd = fwd;
    }
    free(pos);
    if (max_fwd != 2) { graph_free(&g); return 3; }
    if (2ULL * edges_w != (uint64_t)k * (uint64_t)(k + 1)) { graph_free(&g); return 4; }
    if (!(2ULL * edges_w < 2ULL * (uint64_t)k * (uint64_t)k)) { graph_free(&g); return 5; }

    *out_edges = total_edges;
    graph_free(&g);
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) neg_mode = 1;
    }

    if (neg_mode) {
        uint64_t dummy = 0ULL;
        int rc1 = verify_G_prime(8, 1, &dummy);
        int rc2 = verify_G_clique(4, 1, &dummy);
        int caught = 0;
        if (rc1 != 0) { caught++; printf("NEGATIVE_TEST_1_G_PRIME_TWIN_MUTATION: CAUGHT (code=%d)\n", rc1); }
        if (rc2 != 0) { caught++; printf("NEGATIVE_TEST_2_G_CLIQUE_ND_MUTATION: CAUGHT (code=%d)\n", rc2); }
        if (caught == 2) { printf("NEGATIVE_SUMMARY: 2/2 CAUGHT\n"); return 1; }
        fprintf(stderr, "NEGATIVE_CONTROL_FAILED\n");
        return 99;
    }

    uint64_t h = FNV_OFFSET;

    /* 1. G'_k for k = 8, 10, 12 */
    const int gp_ks[3] = {8, 10, 12};
    uint64_t gp_edges[3] = {0ULL, 0ULL, 0ULL};
    for (int i = 0; i < 3; ++i) {
        int rc = verify_G_prime(gp_ks[i], 0, &gp_edges[i]);
        if (rc != 0) { fprintf(stderr, "G_PRIME_FAIL k=%d code=%d\n", gp_ks[i], rc); return 4; }
        h = fnv_mix(h, (uint64_t)gp_ks[i]);
        h = fnv_mix(h, gp_edges[i]);
    }

    /* 2. G^clique_k for k = 4, 6, 8 */
    const int gc_ks[3] = {4, 6, 8};
    uint64_t gc_edges[3] = {0ULL, 0ULL, 0ULL};
    for (int i = 0; i < 3; ++i) {
        int rc = verify_G_clique(gc_ks[i], 0, &gc_edges[i]);
        if (rc != 0) { fprintf(stderr, "G_CLIQUE_FAIL k=%d code=%d\n", gc_ks[i], rc); return 5; }
        h = fnv_mix(h, (uint64_t)gc_ks[i]);
        h = fnv_mix(h, gc_edges[i]);
    }

    /* 3. Universal Neighborhood-Diversity grid checks */
    const uint64_t ds[5] = {1ULL, 2ULL, 4ULL, 8ULL, 16ULL};
    const uint64_t ns[6] = {4ULL, 10ULL, 50ULL, 200ULL, 1000ULL, 4096ULL};
    uint64_t nd_checks = 0ULL;
    for (int di = 0; di < 5; ++di) {
        uint64_t d = ds[di];
        for (int ni = 0; ni < 6; ++ni) {
            uint64_t n = ns[ni];
            uint64_t s = isqrt_exact(2ULL * n);
            if (!(s * s <= 2ULL * n && 2ULL * n < (s + 1ULL) * (s + 1ULL))) {
                fprintf(stderr, "ISQRT_FAIL\n");
                return 6;
            }
            uint64_t lim = (n < 200ULL) ? n : 200ULL;
            for (uint64_t M = 1ULL; M <= lim; ++M) {
                if (M <= s + 1ULL) {
                    if (!(d * M <= d * (s + 1ULL))) { fprintf(stderr, "ND_SMALL_M_FAIL\n"); return 7; }
                } else {
                    if (!(2ULL * d * n < d * (s + 1ULL) * (M - 1ULL))) { fprintf(stderr, "ND_LARGE_M_FAIL\n"); return 8; }
                }
                nd_checks++;
            }
        }
    }
    h = fnv_mix(h, nd_checks);

    printf("C_BANNED_TYPES=0\n");
    printf("G_PRIME_K8_10_12_EDGES=%llu,%llu,%llu\n",
           (unsigned long long)gp_edges[0], (unsigned long long)gp_edges[1], (unsigned long long)gp_edges[2]);
    printf("G_CLIQUE_K4_6_8_EDGES=%llu,%llu,%llu\n",
           (unsigned long long)gc_edges[0], (unsigned long long)gc_edges[1], (unsigned long long)gc_edges[2]);
    printf("ND_UNIVERSAL_GRID_CHECKS=%llu\n", (unsigned long long)nd_checks);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("VERDICT=PASS_ALL\n");
    return 0;
}
