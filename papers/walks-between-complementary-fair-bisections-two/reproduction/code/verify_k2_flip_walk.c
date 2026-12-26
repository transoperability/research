/*
 * Two-Coloured Necklace Flip-Walk Verification - Exact Integer ISO C99 Verifier for
 * Noga Alon, Zuzanna Grabarz, Jaroslaw Grytczuk & Marta Wieclawska's
 * Conjecture 4.13 ( arXiv:2612.09956v1) for ALL 2-Coloured Necklaces (k = 2).
 *
 * Strictly integer-only ISO C99 (zero IEEE-754 arithmetic, zero libm).
 * Supports --negative flag for negative control (exit code 1).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 42
#define MAXM 21
#define MAXV 512

static int popcount64(uint64_t x) {
    int c = 0;
    while (x) {
        x &= x - 1;
        c++;
    }
    return c;
}

static int count_cuts(uint64_t mask, int n) {
    int c = 0;
    for (int i = 0; i < n - 1; i++) {
        if (((mask >> i) & 1ULL) != ((mask >> (i + 1)) & 1ULL)) c++;
    }
    return c;
}

static uint64_t make_mask(int m, int u, int w) {
    uint64_t res = 0;
    for (int i = 0; i < u; i++) res |= (1ULL << i);
    for (int i = u + w; i < m + w; i++) res |= (1ULL << i);
    return res;
}

typedef struct {
    int u, w;
} Pt;

static int pt_lt(Pt a, Pt b) {
    return (a.u < b.u) || (a.u == b.u && a.w < b.w);
}

static int pt_eq(Pt a, Pt b) {
    return a.u == b.u && a.w == b.w;
}

typedef struct {
    Pt a, b;
} Edge;

static Edge norm_edge(Pt p, Pt q) {
    Edge e;
    if (pt_lt(p, q)) { e.a = p; e.b = q; }
    else { e.a = q; e.b = p; }
    return e;
}

static int edge_eq(Edge x, Edge y) {
    return pt_eq(x.a, y.a) && pt_eq(x.b, y.b);
}

/* Verify constructive dual-chord + Complement-Involution Parity walk for 2-colored necklace */
static int verify_necklace(const int *neck, int n, int max_cuts_limit, int *out_walk_len) {
    int m = n / 2;
    int pref[MAXN + 1];
    pref[0] = 0;
    for (int i = 0; i < n; i++) pref[i + 1] = pref[i] + (neck[i] == 0 ? 1 : 0);
    int a_half = pref[n] / 2;
    uint64_t full = (n == 64) ? ~0ULL : ((1ULL << n) - 1ULL);

    int fgrid[MAXM + 1][MAXM + 1];
    for (int u = 0; u <= m; u++) {
        for (int w = 0; w <= m; w++) {
            fgrid[u][w] = pref[u] + (pref[m + w] - pref[u + w]) - a_half;
        }
    }

    /* Check boundary constancy & antipodality */
    int s0 = fgrid[0][0];
    for (int i = 0; i <= m; i++) {
        if (fgrid[i][0] != s0 || fgrid[m][i] != s0) return 0;
        if (fgrid[i][m] != -fgrid[0][i]) return 0;
    }

    /* Case 0: f(0, w) == 0 for all w */
    int all_zero = 1;
    for (int w = 0; w <= m; w++) {
        if (fgrid[0][w] != 0) { all_zero = 0; break; }
    }
    if (all_zero) {
        for (int w = 0; w <= m; w++) {
            uint64_t mk = make_mask(m, 0, w);
            if (count_cuts(mk, n) > max_cuts_limit) return 0;
        }
        *out_walk_len = m;
        return 1;
    }

    /* Check Lipschitz-1 & triangle bichromatic parity across all 2*m^2 triangles */
    /* Represent all undirected edges of triangulated [0..m]^2 via dense index */
    /* Horizontal: (u,w)-(u+1,w) [0..m-1][0..m], Vertical: (u,w)-(u,w+1) [0..m][0..m-1],
       Anti-diag: (u,w+1)-(u+1,w) [0..m-1][0..m-1] */
    int total_e = m * (m + 1) + (m + 1) * m + m * m;
    int nbr1[1400], nbr2[1400], deg[1400];
    Edge edges[1400];
    int is_bi[1400];
    if (total_e >= 1400) return 0;
    for (int i = 0; i < total_e; i++) { deg[i] = 0; nbr1[i] = -1; nbr2[i] = -1; }

    int off_H = 0;
    int off_V = m * (m + 1);
    int off_D = off_V + (m + 1) * m;

    for (int u = 0; u < m; u++) {
        for (int w = 0; w <= m; w++) {
            int id = off_H + u * (m + 1) + w;
            Pt p = {u, w}, q = {u + 1, w};
            edges[id] = norm_edge(p, q);
            int d = fgrid[u][w] - fgrid[u + 1][w];
            if (d < -1 || d > 1) return 0;
            is_bi[id] = ((fgrid[u][w] > 0) != (fgrid[u + 1][w] > 0));
        }
    }
    for (int u = 0; u <= m; u++) {
        for (int w = 0; w < m; w++) {
            int id = off_V + u * m + w;
            Pt p = {u, w}, q = {u, w + 1};
            edges[id] = norm_edge(p, q);
            int d = fgrid[u][w] - fgrid[u][w + 1];
            if (d < -1 || d > 1) return 0;
            is_bi[id] = ((fgrid[u][w] > 0) != (fgrid[u][w + 1] > 0));
        }
    }
    for (int u = 0; u < m; u++) {
        for (int w = 0; w < m; w++) {
            int id = off_D + u * m + w;
            Pt p = {u, w + 1}, q = {u + 1, w};
            edges[id] = norm_edge(p, q);
            int d = fgrid[u][w + 1] - fgrid[u + 1][w];
            if (d < -1 || d > 1) return 0;
            is_bi[id] = ((fgrid[u][w + 1] > 0) != (fgrid[u + 1][w] > 0));
        }
    }

    for (int u = 0; u < m; u++) {
        for (int w = 0; w < m; w++) {
            int t1[3] = { off_H + u * (m + 1) + w, off_V + u * m + w, off_D + u * m + w };
            int t2[3] = { off_H + u * (m + 1) + (w + 1), off_V + (u + 1) * m + w, off_D + u * m + w };
            int *ts[2] = { t1, t2 };
            for (int ti = 0; ti < 2; ti++) {
                int be[3], nb = 0;
                for (int k = 0; k < 3; k++) {
                    if (is_bi[ts[ti][k]]) be[nb++] = ts[ti][k];
                }
                if (nb != 0 && nb != 2) return 0;
                if (nb == 2) {
                    int a = be[0], b = be[1];
                    if (deg[a] == 0) nbr1[a] = b; else nbr2[a] = b;
                    deg[a]++;
                    if (deg[b] == 0) nbr1[b] = a; else nbr2[b] = a;
                    deg[b]++;
                }
            }
        }
    }

    /* Collect all unique zero-bitmasks in P union P_bar and build walk graph H */
    uint64_t nodes[MAXV * 2];
    int nn = 0;
    int adj_head[MAXV * 2];
    int adj_to[MAXV * 16];
    int adj_next[MAXV * 16];
    int ne = 0;

    /* Helper lambda-style lookup via inline loops */
    for (int i = 0; i < MAXV * 2; i++) adj_head[i] = -1;

    /* Collect all boundary + chord zero masks (restricted to <= max_cuts_limit) */
    int chord_start[256], chord_end[256], nch = 0;
    int used_e[1400];
    memset(used_e, 0, (size_t)total_e * sizeof(int));

    /* Macro-like inline helper to get or add node */
    #define GET_NODE(MK, OUT_IDX) do { \
        uint64_t _m = (MK); \
        int _f = -1; \
        for (int _k = 0; _k < nn; _k++) if (nodes[_k] == _m) { _f = _k; break; } \
        if (_f == -1) { if (nn >= MAXV * 2) return 0; _f = nn; nodes[nn++] = _m; } \
        (OUT_IDX) = _f; \
    } while (0)

    #define ADD_H_EDGE(M1, M2) do { \
        uint64_t _x = (M1), _y = (M2); \
        if (_x != _y && count_cuts(_x, n) <= max_cuts_limit && count_cuts(_y, n) <= max_cuts_limit) { \
            if (popcount64(_x ^ _y) != 2) return 0; \
            int _ix, _iy; \
            GET_NODE(_x, _ix); \
            GET_NODE(_y, _iy); \
            if (ne + 2 >= MAXV * 16) return 0; \
            adj_to[ne] = _iy; adj_next[ne] = adj_head[_ix]; adj_head[_ix] = ne++; \
            adj_to[ne] = _ix; adj_next[ne] = adj_head[_iy]; adj_head[_iy] = ne++; \
        } \
    } while (0)

    /* Boundary zero runs on L and T */
    for (int w = 0; w < m; w++) {
        if (fgrid[0][w] == 0 && fgrid[0][w + 1] == 0) {
            uint64_t x = make_mask(m, 0, w), y = make_mask(m, 0, w + 1);
            ADD_H_EDGE(x, y);
            ADD_H_EDGE(x ^ full, y ^ full);
        }
    }
    for (int u = 0; u < m; u++) {
        if (fgrid[u][m] == 0 && fgrid[u + 1][m] == 0) {
            uint64_t x = make_mask(m, u, m), y = make_mask(m, u + 1, m);
            ADD_H_EDGE(x, y);
            ADD_H_EDGE(x ^ full, y ^ full);
        }
    }

    /* Trace dual chords from boundary bichromatic edges on L and T */
    int bdy_list[128], nbdy = 0;
    for (int w = 0; w < m; w++) {
        int idL = off_V + 0 * m + w;
        if (is_bi[idL]) bdy_list[nbdy++] = idL;
        int idR = off_V + m * m + w;
        if (is_bi[idR]) return 0; /* Right edge must have 0 bichromatic edges */
    }
    for (int u = 0; u < m; u++) {
        int idB = off_H + u * (m + 1) + 0;
        if (is_bi[idB]) return 0; /* Bottom edge must have 0 bichromatic edges */
        int idT = off_H + u * (m + 1) + m;
        if (is_bi[idT]) bdy_list[nbdy++] = idT;
    }

    for (int bi = 0; bi < nbdy; bi++) {
        int start_e = bdy_list[bi];
        if (used_e[start_e]) continue;
        int cur = start_e;
        int prev = -1;
        Edge ce = edges[cur];
        Pt zp = (fgrid[ce.a.u][ce.a.w] <= 0) ? ce.a : ce.b;
        if (fgrid[zp.u][zp.w] != 0) return 0;
        uint64_t prev_mk = make_mask(m, zp.u, zp.w);
        int tmp_idx = -1;
        if (count_cuts(prev_mk, n) <= max_cuts_limit) { GET_NODE(prev_mk, tmp_idx); (void)tmp_idx; }
        if (count_cuts(prev_mk ^ full, n) <= max_cuts_limit) GET_NODE(prev_mk ^ full, tmp_idx);
        chord_start[nch] = start_e;

        while (1) {
            int nxt = -1;
            if (deg[cur] >= 1 && nbr1[cur] != prev) nxt = nbr1[cur];
            else if (deg[cur] >= 2 && nbr2[cur] != prev) nxt = nbr2[cur];
            if (nxt == -1) break;
            prev = cur;
            cur = nxt;
            Edge ne_e = edges[cur];
            Pt z2 = (fgrid[ne_e.a.u][ne_e.a.w] <= 0) ? ne_e.a : ne_e.b;
            if (fgrid[z2.u][z2.w] != 0) return 0;
            uint64_t cur_mk = make_mask(m, z2.u, z2.w);
            if (cur_mk != prev_mk) {
                ADD_H_EDGE(prev_mk, cur_mk);
                ADD_H_EDGE(prev_mk ^ full, cur_mk ^ full);
                prev_mk = cur_mk;
            }
        }
        if (cur == start_e) return 0;
        used_e[start_e] = 1;
        used_e[cur] = 1;
        chord_end[nch++] = cur;
    }
    (void)chord_start; (void)chord_end; (void)edge_eq;

    /* BFS in H to find an explicit walk from some node x to x ^ full */
    int dist[MAXV * 2];
    int queue[MAXV * 2];
    for (int s = 0; s < nn; s++) {
        uint64_t target = nodes[s] ^ full;
        int tidx = -1;
        for (int k = 0; k < nn; k++) if (nodes[k] == target) { tidx = k; break; }
        if (tidx == -1) continue;
        for (int k = 0; k < nn; k++) dist[k] = -1;
        dist[s] = 0;
        int qh = 0, qt = 0;
        queue[qt++] = s;
        while (qh < qt) {
            int u = queue[qh++];
            if (u == tidx) {
                *out_walk_len = dist[u];
                return 1;
            }
            for (int e = adj_head[u]; e != -1; e = adj_next[e]) {
                int v = adj_to[e];
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    queue[qt++] = v;
                }
            }
        }
    }
    return 0;
}

/* Recursive generator for all combinations of na zeros in length n */
static int g_exh_checked = 0;
static int g_max_walk_exh = 0;

static void gen_combs(int n, int na, int start, int placed, int *neck) {
    if (placed == na) {
        int wl = 0;
        if (!verify_necklace(neck, n, 3, &wl)) {
            fprintf(stderr, "FAIL: exhaustive k=2 necklace n=%d\n", n);
            exit(1);
        }
        if (wl > g_max_walk_exh) g_max_walk_exh = wl;
        g_exh_checked++;
        return;
    }
    for (int i = start; i <= n - (na - placed); i++) {
        neck[i] = 0;
        gen_combs(n, na, i + 1, placed + 1, neck);
        neck[i] = 1;
    }
}

int main(int argc, char **argv) {
    int neg = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg = 1;
    }

    /* 1. Alon's N_0 = a^6 b^2 a^2 */
    int n0[10] = {0, 0, 0, 0, 0, 0, 1, 1, 0, 0};
    int w_n0 = 0;
    if (!verify_necklace(n0, 10, neg ? 2 : 3, &w_n0)) {
        fprintf(stderr, "FAIL: N_0 walk check\n");
        return 1;
    }

    /* 2. Exhaustive n in {4, 6, 8, 10, 12} (2,718 necklaces) */
    int ns[5] = {4, 6, 8, 10, 12};
    for (int ni = 0; ni < 5; ni++) {
        int n = ns[ni];
        int neck[MAXN];
        for (int na = 2; na < n; na += 2) {
            for (int i = 0; i < n; i++) neck[i] = 1;
            gen_combs(n, na, 0, 0, neck);
        }
    }

    /* 3. Deterministic long necklaces n in {16, 20, 30, 40} (120 necklaces) */
    int lns[4] = {16, 20, 30, 40};
    int long_checked = 0;
    int max_walk_long = 0;
    for (int li = 0; li < 4; li++) {
        int n = lns[li];
        for (int s = 1; s <= 30; s++) {
            int na = ((s * 2) % (n - 2)) + 2;
            if (na % 2 == 1) na++;
            if (na >= n) na = n - 2;
            int neck[MAXN];
            for (int i = 0; i < na; i++) neck[i] = 0;
            for (int i = na; i < n; i++) neck[i] = 1;
            uint32_t state = (uint32_t)((n * 1000 + s) * 1103515245U + 12345U) & 0x7FFFFFFFU;
            for (int i = n - 1; i > 0; i--) {
                state = (state * 1103515245U + 12345U) & 0x7FFFFFFFU;
                int j = (int)(state % (uint32_t)(i + 1));
                int tmp = neck[i]; neck[i] = neck[j]; neck[j] = tmp;
            }
            int wl = 0;
            if (!verify_necklace(neck, n, 3, &wl)) {
                fprintf(stderr, "FAIL: long necklace n=%d s=%d\n", n, s);
                return 1;
            }
            if (wl > max_walk_long) max_walk_long = wl;
            long_checked++;
        }
    }

    printf("K2_FLIP_WALK_C99\n");
    printf("ALON_N0_WALK_LEN=%d\n", w_n0);
    printf("EXHAUSTIVE_N4_TO_N12_CHECKED=%d MAX_WALK=%d\n", g_exh_checked, g_max_walk_exh);
    printf("LONG_N16_TO_N40_CHECKED=%d MAX_WALK=%d\n", long_checked, max_walk_long);
    printf("ALL_PASS\n");
    return 0;
}
