/*
 * TRUE Strict ISO C99 Twin Verifier (64-bit integer exact arithmetic only)
 *  * Target: Matthew O. Jackson, Shahir Safi, and Konstantin Sonin (arXiv:2612.10120v1)
 * Compiles with:
 *   -std=c99 -pedantic-errors -O3 -Wall -Wextra -Werror
 *   -std=c99 -pedantic-errors -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t fnv1a_update(uint64_t h, int64_t val) {
    uint64_t u = (uint64_t)val;
    uint64_t prime = 1099511628211ULL;
    for (int sh = 0; sh < 64; sh += 8) {
        h = (h ^ ((u >> sh) & 0xFFULL)) * prime;
    }
    return h;
}

static int popcount_i(int x) {
    int c = 0;
    while (x > 0) { c += (x & 1); x >>= 1; }
    return c;
}

#define MAXN 24

typedef struct {
    int n;
    int deg[MAXN];
    int adj[MAXN][MAXN];
} AdjList;

static void al_init(AdjList *g, int n) {
    g->n = n;
    for (int i = 0; i < n; ++i) g->deg[i] = 0;
}

static void al_add(AdjList *g, int u, int v) {
    g->adj[u][g->deg[u]++] = v;
}

static void al_add_undir(AdjList *g, int u, int v) {
    al_add(g, u, v);
    al_add(g, v, u);
}

static int apsp_connected(const AdjList *g, int D[MAXN][MAXN]) {
    int n = g->n;
    int q[MAXN];
    for (int s = 0; s < n; ++s) {
        for (int i = 0; i < n; ++i) D[s][i] = -1;
        D[s][s] = 0;
        int qh = 0, qt = 0;
        q[qt++] = s;
        while (qh < qt) {
            int u = q[qh++];
            int du = D[s][u] + 1;
            for (int k = 0; k < g->deg[u]; ++k) {
                int v = g->adj[u][k];
                if (D[s][v] == -1) { D[s][v] = du; q[qt++] = v; }
            }
        }
        for (int i = 0; i < n; ++i) if (D[s][i] == -1) return 0;
    }
    return 1;
}

static int count_cs_nodes(const AdjList *g) {
    int D[MAXN][MAXN];
    if (!apsp_connected(g, D)) return -1;
    int n = g->n;
    int cs = 0;
    for (int i = 0; i < n; ++i) {
        int beaten = 0;
        for (int j = 0; j < n; ++j) {
            if (i == j) continue;
            int votes = 0;
            for (int v = 0; v < n; ++v) if (D[v][j] < D[v][i]) votes++;
            if (2 * votes > n) { beaten = 1; break; }
        }
        if (!beaten) cs++;
    }
    return cs;
}

static int is_median_graph(const AdjList *g) {
    int D[MAXN][MAXN];
    if (!apsp_connected(g, D)) return 0;
    int n = g->n;
    for (int a = 0; a < n; ++a) {
        for (int b = a + 1; b < n; ++b) {
            int dab = D[a][b];
            for (int c = b + 1; c < n; ++c) {
                int dac = D[a][c], dbc = D[b][c];
                int mc = 0;
                for (int x = 0; x < n; ++x) {
                    if (D[a][x] + D[x][b] == dab &&
                        D[a][x] + D[x][c] == dac &&
                        D[b][x] + D[x][c] == dbc) mc++;
                }
                if (mc != 1) return 0;
            }
        }
    }
    return 1;
}

static void build_Q3_pendants(const int w[8], AdjList *g) {
    int n = 0;
    for (int i = 0; i < 8; ++i) n += w[i];
    al_init(g, n);
    for (int u = 0; u < 8; ++u) {
        for (int b = 0; b < 3; ++b) al_add(g, u, u ^ (1 << b));
    }
    int nxt = 8;
    for (int u = 0; u < 8; ++u) {
        for (int k = 0; k < w[u] - 1; ++k) {
            al_add_undir(g, u, nxt);
            nxt++;
        }
    }
}

static int P8_len[8][8];
static int P8_lst[8][8][8];

static int check_weighted_Q3_no_cs(const int w[8]) {
    int tot = 0;
    for (int i = 0; i < 8; ++i) tot += w[i];
    for (int i = 0; i < 8; ++i) {
        int beaten = 0;
        for (int j = 0; j < 8; ++j) {
            if (i == j) continue;
            int s = 0;
            for (int k = 0; k < P8_len[i][j]; ++k) s += w[P8_lst[i][j][k]];
            if (2 * s > tot) { beaten = 1; break; }
        }
        if (!beaten) return 0;
    }
    return 1;
}

static int exhaustive_small_n(int n) {
    int eu[20], ev[20], m = 0;
    for (int i = 0; i < n; ++i)
        for (int j = i + 1; j < n; ++j) { eu[m] = i; ev[m] = j; m++; }
    int found = 0;
    AdjList g;
    for (int mask = 0; mask < (1 << m); ++mask) {
        if (popcount_i(mask) < n) continue;
        al_init(&g, n);
        for (int k = 0; k < m; ++k) {
            if ((mask >> k) & 1) al_add_undir(&g, eu[k], ev[k]);
        }
        if (count_cs_nodes(&g) == 0) found++;
    }
    return found;
}

/* Exhaustive deg <= 3, deg(0)=3 search for n = 7, 8 */
static int d3_n, d3_ne, d3_eu[28], d3_ev[28];
static int d3_adj[10][10], d3_deg[10];
static int64_t d3_checked;
static int d3_found;

static void d3_check(void) {
    d3_checked++;
    int n = d3_n;
    int full_mask = (1 << n) - 1;
    int vis = 1, q[10], qh = 0, qt = 0;
    q[qt++] = 0;
    while (qh < qt) {
        int u = q[qh++];
        for (int v = 0; v < n; ++v) {
            if (d3_adj[u][v] && !(vis & (1 << v))) { vis |= (1 << v); q[qt++] = v; }
        }
    }
    if (vis != full_mask) return;
    int D[10][10];
    for (int s = 0; s < n; ++s) {
        for (int i = 0; i < n; ++i) D[s][i] = -1;
        D[s][s] = 0;
        qh = 0; qt = 0;
        q[qt++] = s;
        while (qh < qt) {
            int u = q[qh++];
            int du = D[s][u] + 1;
            for (int v = 0; v < n; ++v) {
                if (d3_adj[u][v] && D[s][v] == -1) { D[s][v] = du; q[qt++] = v; }
            }
        }
    }
    for (int i = 0; i < n; ++i) {
        int beaten = 0;
        for (int j = 0; j < n; ++j) {
            if (i == j) continue;
            int cnt = 0;
            for (int v = 0; v < n; ++v) if (D[v][j] < D[v][i]) cnt++;
            if (2 * cnt > n) { beaten = 1; break; }
        }
        if (!beaten) return;
    }
    d3_found++;
}

static void d3_dfs(int idx) {
    if (idx == d3_ne) { d3_check(); return; }
    int u = d3_eu[idx], v = d3_ev[idx];
    d3_dfs(idx + 1);
    if (d3_deg[u] < 3 && d3_deg[v] < 3) {
        d3_adj[u][v] = d3_adj[v][u] = 1;
        d3_deg[u]++; d3_deg[v]++;
        d3_dfs(idx + 1);
        d3_adj[u][v] = d3_adj[v][u] = 0;
        d3_deg[u]--; d3_deg[v]--;
    }
}

static void run_exhaustive_deg3(int n, int64_t *out_chk, int *out_found) {
    d3_n = n;
    memset(d3_adj, 0, sizeof(d3_adj));
    memset(d3_deg, 0, sizeof(d3_deg));
    d3_adj[0][1] = d3_adj[1][0] = 1;
    d3_adj[0][2] = d3_adj[2][0] = 1;
    d3_adj[0][3] = d3_adj[3][0] = 1;
    d3_deg[0] = 3; d3_deg[1] = d3_deg[2] = d3_deg[3] = 1;
    d3_ne = 0;
    for (int i = 1; i < n; ++i)
        for (int j = i + 1; j < n; ++j) { d3_eu[d3_ne] = i; d3_ev[d3_ne] = j; d3_ne++; }
    d3_checked = 0;
    d3_found = 0;
    d3_dfs(0);
    *out_chk = d3_checked;
    *out_found = d3_found;
}

static int comp_w[8];
static int comp_cnt, comp_both_open;

static void enum_comp(int k, int rem) {
    if (k == 7) {
        comp_w[7] = rem;
        if (check_weighted_Q3_no_cs(comp_w)) {
            comp_cnt++;
            int eo = (comp_w[0] == 1 || comp_w[3] == 1 || comp_w[5] == 1 || comp_w[6] == 1);
            int oo = (comp_w[1] == 1 || comp_w[2] == 1 || comp_w[4] == 1 || comp_w[7] == 1);
            if (eo && oo) comp_both_open++;
        }
        return;
    }
    int max_x = rem - (7 - k);
    for (int x = 1; x <= max_x; ++x) {
        comp_w[k] = x;
        enum_comp(k + 1, rem - x);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else return 2;
    }

    int passed = 0, total = 60;
    uint64_t fnv = 14695981039346656037ULL;

    /* Precompute Q_3 supporter sets P8 */
    for (int i = 0; i < 8; ++i) {
        for (int j = 0; j < 8; ++j) {
            P8_len[i][j] = 0;
            for (int v = 0; v < 8; ++v) {
                if (popcount_i(v ^ j) < popcount_i(v ^ i)) {
                    P8_lst[i][j][P8_len[i][j]++] = v;
                }
            }
        }
    }

    /* GROUP 1 [1..10]: Theorem 1 — Exact Minimum Order n_min = 9 */
    AdjList H9;
    al_init(&H9, 9);
    for (int u = 0; u < 6; ++u) al_add_undir(&H9, u, (u + 1) % 6);
    al_add_undir(&H9, 0, 6);
    al_add_undir(&H9, 2, 7);
    al_add_undir(&H9, 4, 8);
    int cs_H9;
    if (neg_mode == 1) {
        AdjList H9b = H9;
        al_add_undir(&H9b, 0, 3);
        cs_H9 = count_cs_nodes(&H9b);
    } else {
        cs_H9 = count_cs_nodes(&H9);
    }
    int ok1 = (cs_H9 == 0) ? 1 : 0;
    passed += ok1;
    fnv = fnv1a_update(fnv, ok1);
    fnv = fnv1a_update(fnv, cs_H9);

    int leg_lens[2] = {2, 3};
    for (int li = 0; li < 2; ++li) {
        int ll = leg_lens[li];
        int nc = 6 + 3 * ll;
        AdjList gc;
        al_init(&gc, nc);
        for (int u = 0; u < 6; ++u) al_add_undir(&gc, u, (u + 1) % 6);
        int nxt = 6;
        int hubs[3] = {0, 2, 4};
        for (int hi = 0; hi < 3; ++hi) {
            int prev = hubs[hi];
            for (int k = 0; k < ll; ++k) {
                al_add_undir(&gc, prev, nxt);
                prev = nxt; nxt++;
            }
        }
        int ok = (count_cs_nodes(&gc) == 0) ? 1 : 0;
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, nc);
    }

    AdjList C8;
    al_init(&C8, 8);
    for (int i = 0; i < 8; ++i) al_add_undir(&C8, i, (i + 1) % 8);
    int cs_C8 = count_cs_nodes(&C8);
    int ok4 = (cs_C8 == 8) ? 1 : 0;
    passed += ok4;
    fnv = fnv1a_update(fnv, ok4);
    fnv = fnv1a_update(fnv, cs_C8);

    for (int ns = 4; ns <= 6; ++ns) {
        int fs = exhaustive_small_n(ns);
        int ok = (fs == 0) ? 1 : 0;
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, fs);
    }

    int64_t chk7 = 0, chk8 = 0;
    int f7 = 0, f8 = 0;
    run_exhaustive_deg3(7, &chk7, &f7);
    int ok8 = (chk7 == 4303 && f7 == 0) ? 1 : 0;
    passed += ok8;
    fnv = fnv1a_update(fnv, ok8);
    fnv = fnv1a_update(fnv, chk7);

    run_exhaustive_deg3(8, &chk8, &f8);
    int ok9 = (chk8 == 65542 && f8 == 0) ? 1 : 0;
    passed += ok9;
    fnv = fnv1a_update(fnv, ok9);
    fnv = fnv1a_update(fnv, chk8);

    int ok10 = 1;
    for (int cut = 0; cut < 6; ++cut) {
        AdjList gd;
        al_init(&gd, 9);
        for (int u = 0; u < 6; ++u) {
            if (u != cut) al_add_undir(&gd, u, (u + 1) % 6);
        }
        al_add_undir(&gd, 0, 6);
        al_add_undir(&gd, 2, 7);
        al_add_undir(&gd, 4, 8);
        if (count_cs_nodes(&gd) == 0) ok10 = 0;
    }
    passed += ok10;
    fnv = fnv1a_update(fnv, ok10);

    /* GROUP 2 [11..28]: Theorem 2 — Exhaustive Q_3 + Pendants n=8..17 & M_13 / M_18 */
    int exp_c[18];
    memset(exp_c, 0, sizeof(exp_c));
    exp_c[13] = 8; exp_c[15] = 56; exp_c[17] = 232;
    for (int S = 8; S <= 17; ++S) {
        comp_cnt = 0;
        comp_both_open = 0;
        enum_comp(0, S);
        int tgt = exp_c[S];
        if (neg_mode == 2 && S == 13) tgt = 0;
        int ok = (comp_cnt == tgt && comp_both_open == 0) ? 1 : 0;
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, comp_cnt);
    }

    int w13[8] = {1, 2, 2, 1, 2, 1, 1, 3};
    AdjList M13;
    build_Q3_pendants(w13, &M13);
    int ok21 = (M13.n == 13 && is_median_graph(&M13)) ? 1 : 0;
    int ok22 = (count_cs_nodes(&M13) == 0) ? 1 : 0;
    passed += ok21 + ok22;
    fnv = fnv1a_update(fnv, ok21);
    fnv = fnv1a_update(fnv, ok22);

    int w18[8] = {1, 3, 3, 1, 3, 1, 1, 5};
    AdjList M18;
    build_Q3_pendants(w18, &M18);
    int ok23 = (M18.n == 18 && is_median_graph(&M18)) ? 1 : 0;
    int ok24 = (count_cs_nodes(&M18) == 0) ? 1 : 0;
    passed += ok23 + ok24;
    fnv = fnv1a_update(fnv, ok23);
    fnv = fnv1a_update(fnv, ok24);

    int lr[4][8] = {
        {1, 1, 2, 1, 2, 1, 1, 3},
        {1, 2, 1, 1, 2, 1, 1, 3},
        {1, 2, 2, 1, 1, 1, 1, 3},
        {1, 2, 2, 1, 2, 1, 1, 2}
    };
    for (int i = 0; i < 4; ++i) {
        AdjList gr;
        build_Q3_pendants(lr[i], &gr);
        int csr = count_cs_nodes(&gr);
        int ok = (gr.n == 12 && csr > 0) ? 1 : 0;
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, csr);
    }

    /* GROUP 3 [29..44]: Infinite Odd (13+2t) & Even (18+2t) Families */
    for (int t = 0; t < 8; ++t) {
        int wo[8] = {1, 2, 2, 1, 2 + t, 1, 1, 3 + t};
        int ok = check_weighted_Q3_no_cs(wo);
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, 13 + 2 * t);
    }
    for (int t = 0; t < 8; ++t) {
        int we[8] = {1, 3, 3, 1, 3 + t, 1, 1, 5 + t};
        int ok = check_weighted_Q3_no_cs(we);
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, 18 + 2 * t);
    }

    /* GROUP 4 [45..52]: Open-Cube Positive Checks & Non-Pendant Mulder Expansions */
    int opn_w[5][8] = {
        {1, 1, 2, 1, 2, 1, 1, 5},
        {1, 1, 3, 1, 3, 1, 1, 4},
        {2, 1, 2, 1, 2, 2, 2, 4},
        {1, 3, 3, 2, 3, 1, 2, 1},
        {3, 1, 4, 1, 4, 1, 1, 6}
    };
    for (int i = 0; i < 5; ++i) {
        int ok = (check_weighted_Q3_no_cs(opn_w[i]) == 0) ? 1 : 0;
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
    }

    AdjList e10;
    al_init(&e10, 10);
    for (int u = 0; u < 8; ++u)
        for (int b = 0; b < 3; ++b) al_add(&e10, u, u ^ (1 << b));
    al_add_undir(&e10, 0, 8);
    al_add_undir(&e10, 1, 9);
    al_add_undir(&e10, 8, 9);
    int ok50 = (is_median_graph(&e10) && count_cs_nodes(&e10) > 0) ? 1 : 0;
    passed += ok50;
    fnv = fnv1a_update(fnv, ok50);

    AdjList f12;
    al_init(&f12, 12);
    for (int u = 0; u < 8; ++u)
        for (int b = 0; b < 3; ++b) al_add(&f12, u, u ^ (1 << b));
    for (int idx = 0; idx < 4; ++idx) {
        int nu = 8 + idx;
        al_add_undir(&f12, idx, nu);
        for (int b = 0; b < 2; ++b) al_add(&f12, nu, 8 + (idx ^ (1 << b)));
    }
    int ok51 = (is_median_graph(&f12) && count_cs_nodes(&f12) > 0) ? 1 : 0;
    passed += ok51;
    fnv = fnv1a_update(fnv, ok51);

    AdjList ee12 = e10;
    ee12.n = 12;
    ee12.deg[10] = 0; ee12.deg[11] = 0;
    al_add_undir(&ee12, 6, 10);
    al_add_undir(&ee12, 7, 11);
    al_add_undir(&ee12, 10, 11);
    int ok52 = (is_median_graph(&ee12) && count_cs_nodes(&ee12) > 0) ? 1 : 0;
    passed += ok52;
    fnv = fnv1a_update(fnv, ok52);

    /* GROUP 5 [53..60]: Theorem 3 — Exact Distance-Sharp Threshold tau*(d) */
    for (int d = 3; d <= 7; ++d) {
        int r = d / 2 + 1;
        int64_t B = 100;
        int Nv = 1 << d;
        int64_t votes_1d = 0, other = 0, side0_rest = 0;
        for (int v = 1; v < Nv; ++v) {
            int pv = popcount_i(v);
            int64_t wv = (pv == r) ? B : 1;
            if (pv >= r) votes_1d += wv; else other += wv;
            if ((v & 1) == 0) side0_rest += wv;
        }
        int64_t w0 = votes_1d - other - 1;
        int64_t tot = w0 + other + votes_1d;
        int64_t side0 = w0 + side0_rest;
        int64_t a_num = 2 * d - r;
        int64_t a_den = 2 * d;
        int ok = 1;
        if (!(2 * side0 > tot && 2 * votes_1d > tot)) ok = 0;
        if (!(a_den * side0 < a_num * tot)) ok = 0;
        if (!(100 * a_den * side0 > (100 * a_num - a_den) * tot)) ok = 0;
        if (neg_mode == 3 && d == 5) {
            if (3 * side0 > 2 * tot) ok = 0;
        }
        passed += ok;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, side0);
        fnv = fnv1a_update(fnv, tot);
    }

    int ok58 = 1;
    for (int d = 1; d <= 20; ++d) {
        int r = d / 2 + 1;
        if (!(4 * (2 * d - r) < 3 * (2 * d))) ok58 = 0;
    }
    passed += ok58;
    fnv = fnv1a_update(fnv, ok58);

    int ok59 = 1;
    for (int m = 0; m <= 25; ++m) {
        if (!((3 * m + 1) * (4 * (m + 1) + 2) < (3 * (m + 1) + 1) * (4 * m + 2))) ok59 = 0;
    }
    passed += ok59;
    fnv = fnv1a_update(fnv, ok59);

    int ok60 = (5 * 3 < 2 * 8 && 2 * 10 < 7 * 3) ? 1 : 0;
    passed += ok60;
    fnv = fnv1a_update(fnv, ok60);

    printf("JACKSON_2612_10120_POLITICAL_NETWORKS_MEDIAN_COUP_VERIFIER\n");
    printf("CHECKS_PASSED=%d/%d\n", passed, total);
    printf("FNV1A_64=%016llx\n", (unsigned long long)fnv);
    if (passed != total) {
        printf("STATUS=FAIL\n");
        return 1;
    }
    printf("STATUS=PASS_ALL\n");
    return 0;
}
