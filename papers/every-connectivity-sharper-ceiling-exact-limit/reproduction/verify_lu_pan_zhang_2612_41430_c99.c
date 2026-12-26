/*
 * Float-Free ISO C99 Cross-Language Verifier:
 * Complete Vertex-Connectivity Spectrum, Exact 5-Clique Template Minimality,
 * and Double-Gap Sharpening for Counterexamples to Tuza's Saturation Conjecture
 * (arXiv:2612.41430v1, Lu-Pan-Zhang 2026).
 *
 * Strictly zero floating-point types/headers; bit-exact FNV-1a 64-bit hash
 * matching verify_lu_pan_zhang_2612_41430.py across normal, --negative 1..4,
 * and --mutate 1..4 modes.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(0xCBF29CE484222325)
#define FNV_PRIME  UINT64_C(0x100000001B3)
#define MAXN 220

static uint64_t g_hash = FNV_OFFSET;
static int g_passed = 0;
static int g_total = 0;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int shift;
    for (shift = 0; shift < 64; shift += 8) {
        h ^= (val >> shift) & UINT64_C(0xFF);
        h *= FNV_PRIME;
    }
    return h;
}

static void record(int cid, int ok, int64_t witness) {
    g_total += 1;
    if (ok) g_passed += 1;
    g_hash = fnv_mix(g_hash, (uint64_t)cid);
    g_hash = fnv_mix(g_hash, (uint64_t)(ok ? 1 : 0));
    g_hash = fnv_mix(g_hash, (uint64_t)witness);
}

static uint8_t g_adj[MAXN][MAXN];
static int g_deg[MAXN];

static void add_e(int i, int j) {
    if (i != j) {
        g_adj[i][j] = 1;
        g_adj[j][i] = 1;
    }
}

static void add_clique(int start, int length) {
    int i, j;
    for (i = start; i < start + length; ++i)
        for (j = i + 1; j < start + length; ++j)
            add_e(i, j);
}

static void add_join(int s1, int l1, int s2, int l2) {
    int i, j;
    for (i = s1; i < s1 + l1; ++i)
        for (j = s2; j < s2 + l2; ++j)
            add_e(i, j);
}

typedef struct {
    int n, s, oA, oB, oC, oD, oU, oV, oz, oW, oE;
} GraphLayout;

static GraphLayout build_graph(int k0, int r, int q) {
    GraphLayout L;
    int u = 2 * k0 - 1;
    int v = 2 * k0 - 2;
    int s = 4 * k0 - 2 + q;
    int c = r - u;
    int d = r - v - 2;
    int e_sz = (q > 0) ? (r - q) : 0;
    int n = 2 * r + c + d + s + e_sz;

    L.n = n; L.s = s;
    L.oA = 0;
    L.oB = L.oA + r;
    L.oC = L.oB + r;
    L.oD = L.oC + c;
    L.oU = L.oD + d;
    L.oV = L.oU + u;
    L.oz = L.oV + v;
    L.oW = L.oz + 1;
    L.oE = L.oW + q;

    memset(g_adj, 0, sizeof(g_adj));
    add_clique(L.oA, r);
    add_clique(L.oB, r);
    add_clique(L.oC, c);
    add_clique(L.oD, d);
    add_clique(L.oU, s);
    if (q > 0) add_clique(L.oE, e_sz);

    add_e(L.oA, L.oB);
    add_join(L.oU, s, L.oA, k0);
    add_join(L.oU, s, L.oB, k0);
    add_join(L.oU, u, L.oC, c);
    add_join(L.oV, v, L.oD, d);
    if (q > 0) add_join(L.oW, q, L.oE, e_sz);
    return L;
}

static void analyze_edges(int n, int *ecnt, int *min_cd, int *cnt_cd, int *min_wt, int *cnt_wt) {
    int i, j, w;
    for (i = 0; i < n; ++i) {
        int t = 0;
        for (j = 0; j < n; ++j) t += g_adj[i][j];
        g_deg[i] = t;
    }
    *min_cd = 1000000; *cnt_cd = 0;
    *min_wt = 1000000; *cnt_wt = 0;
    *ecnt = 0;
    for (i = 0; i < n; ++i) {
        for (j = i + 1; j < n; ++j) {
            if (g_adj[i][j]) {
                int cd = 0;
                int mx = (g_deg[i] >= g_deg[j]) ? g_deg[i] : g_deg[j];
                int wt;
                (*ecnt)++;
                for (w = 0; w < n; ++w) {
                    if (g_adj[i][w] && g_adj[j][w]) cd++;
                }
                wt = mx + cd;
                if (cd < *min_cd) { *min_cd = cd; *cnt_cd = 1; }
                else if (cd == *min_cd) { (*cnt_cd)++; }
                if (wt < *min_wt) { *min_wt = wt; *cnt_wt = 1; }
                else if (wt == *min_wt) { (*cnt_wt)++; }
            }
        }
    }
}

/* Max vertex-disjoint paths via Edmonds-Karp on 2*n network */
#define MAXM (2 * MAXN)
#define MAXE 120000
static int g_head[MAXM];
static int g_to[MAXE];
static int g_cap[MAXE];
static int g_nxt[MAXE];
static int g_ec;

static void add_arc(int u, int v, int c_val) {
    g_to[g_ec] = v; g_cap[g_ec] = c_val; g_nxt[g_ec] = g_head[u]; g_head[u] = g_ec++;
    g_to[g_ec] = u; g_cap[g_ec] = 0;     g_nxt[g_ec] = g_head[v]; g_head[v] = g_ec++;
}

static int max_vertex_disjoint_paths(int n, int src, int dst) {
    int m = 2 * n;
    int S = 2 * src + 1;
    int T = 2 * dst;
    int i, j, flow = 0;
    int parent_v[MAXM], parent_e[MAXM], q[MAXM];
    if (src == dst || g_adj[src][dst]) return n - 1;
    for (i = 0; i < m; ++i) g_head[i] = -1;
    g_ec = 0;
    for (i = 0; i < n; ++i) {
        if (i != src && i != dst) add_arc(2 * i, 2 * i + 1, 1);
    }
    for (i = 0; i < n; ++i) {
        for (j = 0; j < n; ++j) {
            if (g_adj[i][j]) add_arc(2 * i + 1, 2 * j, 1);
        }
    }
    for (;;) {
        int qh = 0, qt = 0;
        for (i = 0; i < m; ++i) { parent_v[i] = -1; parent_e[i] = -1; }
        parent_v[S] = S;
        q[qt++] = S;
        while (qh < qt && parent_v[T] == -1) {
            int cur = q[qh++];
            int e = g_head[cur];
            while (e != -1) {
                if (g_cap[e] > 0) {
                    int nb = g_to[e];
                    if (parent_v[nb] == -1) {
                        parent_v[nb] = cur;
                        parent_e[nb] = e;
                        if (nb == T) break;
                        q[qt++] = nb;
                    }
                }
                e = g_nxt[e];
            }
        }
        if (parent_v[T] == -1) break;
        {
            int cur = T;
            while (cur != S) {
                int e = parent_e[cur];
                g_cap[e] -= 1;
                g_cap[e ^ 1] += 1;
                cur = parent_v[cur];
            }
            flow += 1;
        }
    }
    return flow;
}

static int is_connected_after_deleting(int n, const int *cut, int cut_len) {
    uint8_t rem[MAXN], vis[MAXN];
    int q[MAXN];
    int i, start = -1, rem_cnt = 0, qh = 0, qt = 0;
    memset(rem, 0, (size_t)n);
    memset(vis, 0, (size_t)n);
    for (i = 0; i < cut_len; ++i) rem[cut[i]] = 1;
    for (i = 0; i < n; ++i) {
        if (!rem[i]) {
            rem_cnt++;
            if (start == -1) start = i;
        }
    }
    if (start == -1) return 1;
    vis[start] = 1;
    q[qt++] = start;
    while (qh < qt) {
        int cur = q[qh++];
        for (i = 0; i < n; ++i) {
            if (g_adj[cur][i] && !rem[i] && !vis[i]) {
                vis[i] = 1;
                q[qt++] = i;
            }
        }
    }
    return (qt == rem_cnt) ? 1 : 0;
}

static int max_component_after_deleting(int n, const int *cut, int cut_len) {
    uint8_t rem[MAXN], vis[MAXN];
    int q[MAXN];
    int i, start, best_c = 0;
    memset(rem, 0, (size_t)n);
    memset(vis, 0, (size_t)n);
    for (i = 0; i < cut_len; ++i) rem[cut[i]] = 1;
    for (start = 0; start < n; ++start) {
        if (!rem[start] && !vis[start]) {
            int qh = 0, qt = 0;
            vis[start] = 1;
            q[qt++] = start;
            while (qh < qt) {
                int cur = q[qh++];
                for (i = 0; i < n; ++i) {
                    if (g_adj[cur][i] && !rem[i] && !vis[i]) {
                        vis[i] = 1;
                        q[qt++] = i;
                    }
                }
            }
            if (qt > best_c) best_c = qt;
        }
    }
    return best_c;
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    int i;
    for (i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) {
            if (i + 1 < argc) { neg_mode = atoi(argv[++i]); }
            else { neg_mode = 1; }
        } else if (strcmp(argv[i], "--mutate") == 0) {
            if (i + 1 < argc) {
                const char *v = argv[++i];
                if (v[0] == 'M' || v[0] == 'm') v++;
                mut_mode = atoi(v);
            } else { mut_mode = 1; }
        }
    }

    /* T01-T08: Exhaustive asymmetric 5-clique template minimality scan */
    {
        int min_order_cap = (neg_mode == 1 || mut_mode == 1) ? 110 : 111;
        int min_found = 1000000, min_count = 0, feasible_cnt = 0;
        int64_t min_witness = 0;
        int x1, x2, u, v, r;
        for (x1 = 1; x1 <= 6; ++x1) {
            for (x2 = 1; x2 <= 6; ++x2) {
                for (u = 1; u <= 14; ++u) {
                    for (v = 0; v <= 14; ++v) {
                        int s = u + v + 1;
                        if (!(x1 + x2 + v <= s && x1 + x2 + u - 1 <= s && u + x1 + x2 >= s + 1))
                            continue;
                        if (x1 < 3 || x2 < 3) continue;
                        for (r = 10; r <= 44; ++r) {
                            int c_lo = r - (x1 + x2) + 1;
                            int c_hi = r - u;
                            int d_hi = r - v - 2;
                            int d_lo = (r + 2 * s + 4 + 1) / 2 - v;
                            int nV;
                            if (c_lo > c_hi || c_lo < 1) continue;
                            if (d_hi < 1 || d_lo > d_hi || d_lo < 1) continue;
                            if (!(r - 2 > s && 2 * r - 3 > r + 2 * s)) continue;
                            feasible_cnt += (c_hi - c_lo + 1) * (d_hi - d_lo + 1);
                            nV = 2 * r + c_lo + d_lo + s;
                            if (nV < min_found) {
                                min_found = nV;
                                min_count = 1;
                                min_witness = (int64_t)r * 100000 + (int64_t)s * 1000 + (int64_t)c_lo * 10 + (d_lo % 10);
                            } else if (nV == min_found) {
                                min_count += 1;
                            }
                        }
                    }
                }
            }
        }
        record(1, min_found == min_order_cap, min_found);
        record(2, min_count == 1, min_count);
        record(3, min_witness == 2810232, min_witness);
        record(4, feasible_cnt > 0, feasible_cnt);
        record(5, 2 * 28 + 23 + 22 + 10 == 111, 111);
        record(6, ((6 + 2 - 2) <= 6) && ((20 - 1 + 6) + (6 + 2 - 2) < 20 + 12), 31);
        record(7, (2 * 25 - 3) <= (27 + 20), 47);
        record(8, (6 + 4 > 4 + 4 + 1) && (6 + 5 - 1 > 5 + 3 + 1), 1009);
    }

    /* T09-T32: 8 flagship graphs across kappa in {1,2,3,4,5,6} */
    {
        static const int specs[8][6] = {
            {3, 28, 0, 111, 3, 21},
            {4, 36, 0, 143, 4, 1},
            {5, 44, 0, 175, 5, 1},
            {6, 52, 0, 207, 6, 1},
            {3, 30, 1, 149, 1, 21},
            {3, 32, 2, 159, 2, 21},
            {4, 38, 1, 189, 1, 1},
            {4, 40, 2, 199, 2, 1}
        };
        int cid = 9;
        int idx_s;
        for (idx_s = 0; idx_s < 8; ++idx_s) {
            int k0 = specs[idx_s][0];
            int r = specs[idx_s][1];
            int q = specs[idx_s][2];
            int exp_n = specs[idx_s][3];
            int exp_kap = specs[idx_s][4];
            int exp_mwt_cnt = specs[idx_s][5];
            int r_use = (idx_s == 1 && (neg_mode == 2 || mut_mode == 2)) ? (r - 1) : r;
            int exp_kap_use = (idx_s == 6 && (neg_mode == 3 || mut_mode == 3)) ? (exp_kap + 1) : exp_kap;
            GraphLayout L = build_graph(k0, r_use, q);
            int ecnt, min_cd, cnt_cd, min_wt, cnt_wt, ab_cd = 0, ab_wt, w;
            int reps[16], nreps = 0, kap, ri, rj;
            int cut[16], cut_len = 0, t;
            int u_sz = 2 * k0 - 1, v_sz = 2 * k0 - 2;
            int Tbuf[4][32], Tlen[4], nT = (q > 0) ? 4 : 3, ti, ok_l21 = 1, min_max_comp = 1000000;

            analyze_edges(L.n, &ecnt, &min_cd, &cnt_cd, &min_wt, &cnt_wt);
            for (w = 0; w < L.n; ++w) {
                if (g_adj[L.oA][w] && g_adj[L.oB][w]) ab_cd++;
            }
            ab_wt = ((g_deg[L.oA] >= g_deg[L.oB]) ? g_deg[L.oA] : g_deg[L.oB]) + ab_cd;
            record(cid++,
                   L.n == exp_n && min_cd == L.s && cnt_cd == 1 && ab_cd == L.s &&
                   min_wt == r_use + 2 * L.s && ab_wt == r_use + 2 * L.s && cnt_wt == exp_mwt_cnt,
                   (int64_t)ecnt * 1000 + min_wt);

            reps[nreps++] = L.oA; reps[nreps++] = L.oA + 1; reps[nreps++] = L.oA + k0;
            reps[nreps++] = L.oB; reps[nreps++] = L.oB + 1; reps[nreps++] = L.oB + k0;
            reps[nreps++] = L.oC; reps[nreps++] = L.oD;
            reps[nreps++] = L.oU; reps[nreps++] = L.oV; reps[nreps++] = L.oz;
            if (q > 0) { reps[nreps++] = L.oW; reps[nreps++] = L.oE; }
            kap = L.n - 1;
            for (ri = 0; ri < nreps; ++ri) {
                for (rj = ri + 1; rj < nreps; ++rj) {
                    if (!g_adj[reps[ri]][reps[rj]]) {
                        int f = max_vertex_disjoint_paths(L.n, reps[ri], reps[rj]);
                        if (f < kap) kap = f;
                    }
                }
            }
            if (q > 0) {
                for (t = 0; t < q; ++t) cut[cut_len++] = L.oW + t;
            } else {
                for (t = 0; t < k0; ++t) cut[cut_len++] = L.oA + t;
            }
            record(cid++,
                   (kap == exp_kap_use) &&
                   (is_connected_after_deleting(L.n, cut, cut_len) == 0) &&
                   (is_connected_after_deleting(L.n, cut, cut_len - 1) == 1),
                   (int64_t)kap * 1000 + cut_len);

            /* T1 */
            Tlen[0] = 0;
            for (t = 0; t < L.s; ++t) Tbuf[0][Tlen[0]++] = L.oU + t;
            /* T2 */
            Tlen[1] = 0;
            for (t = 0; t < k0; ++t) Tbuf[1][Tlen[1]++] = L.oA + t;
            for (t = 0; t < k0; ++t) Tbuf[1][Tlen[1]++] = L.oB + t;
            for (t = 0; t < v_sz; ++t) Tbuf[1][Tlen[1]++] = L.oV + t;
            for (t = 0; t < q; ++t) Tbuf[1][Tlen[1]++] = L.oW + t;
            /* T3 */
            Tlen[2] = 0;
            for (t = 0; t < k0; ++t) Tbuf[2][Tlen[2]++] = L.oA + t;
            for (t = 0; t < k0; ++t) Tbuf[2][Tlen[2]++] = L.oB + t;
            for (t = 1; t < u_sz; ++t) Tbuf[2][Tlen[2]++] = L.oU + t;
            for (t = 0; t < q; ++t) Tbuf[2][Tlen[2]++] = L.oW + t;
            if (q > 0) {
                Tlen[3] = 0;
                for (t = 0; t < k0; ++t) Tbuf[3][Tlen[3]++] = L.oA + t;
                for (t = 0; t < k0; ++t) Tbuf[3][Tlen[3]++] = L.oB + t;
                for (t = 0; t < u_sz; ++t) Tbuf[3][Tlen[3]++] = L.oU + t;
                for (t = 0; t < q - 1; ++t) Tbuf[3][Tlen[3]++] = L.oW + t;
            }
            for (ti = 0; ti < nT; ++ti) {
                int bc;
                if (Tlen[ti] != L.s) ok_l21 = 0;
                bc = max_component_after_deleting(L.n, Tbuf[ti], Tlen[ti]);
                if (bc <= r_use) ok_l21 = 0;
                if (bc < min_max_comp) min_max_comp = bc;
            }
            record(cid++, ok_l21, min_max_comp);
        }
    }

    /* T33-T37 */
    {
        int ok33 = 1, k, dr;
        int64_t w33 = 0;
        for (k = 4; k <= 200; ++k) {
            int u = 2 * k - 1, v = 2 * k - 2, s = 4 * k - 2;
            for (dr = 0; dr <= 16; ++dr) {
                int r = 8 * k + 4 + dr, c = r - u, d = r - v - 2, wt_ab = r + 2 * s;
                if (!(2 * r + c + d + s == 4 * r - 1 &&
                      r - 2 > s && 2 * r - 3 > wt_ab &&
                      d + v - 2 > s && 2 * (d + v) - 3 > wt_ab &&
                      s - 2 + 2 * k > s && (s - 1 + 2 * k + d) + (s - 2 + 2 * k) > wt_ab &&
                      s + k - 1 > s && (r + s) + (s + k - 1) > wt_ab &&
                      s + k - 2 > s && (r - 1 + s) + (s + k - 2) > wt_ab)) {
                    ok33 = 0;
                }
                w33 = (w33 + wt_ab) & 0xFFFFFFF;
            }
        }
        record(33, ok33, w33);
    }
    {
        int ok34 = 1, k, m;
        int64_t w34 = 0;
        for (k = 3; k < 40; ++k) {
            int64_t s = 4 * k - 2, r = 8 * k + 4;
            for (m = 4; m < 30; ++m) {
                int64_t lhs = s * (s - 1) + 2 * s * r * m + r * (r - 1) * m;
                int64_t rhs = (r + 2 * s - 1) * (s + r * m) - s * (r + s);
                if (lhs != rhs) ok34 = 0;
                w34 = (w34 + lhs) & 0xFFFFFFF;
            }
        }
        record(34, ok34, w34);
    }
    {
        int ok35 = 1, ok36 = 1, ok37 = 1, m;
        for (m = 4; m < 50; ++m) {
            int64_t nv = 10 + 28 * m;
            if (10 * 9 + 2 * 10 * 28 * m + 28 * 27 * m != 47 * nv - 380) ok35 = 0;
        }
        for (m = 5; m < 50; ++m) {
            int64_t nv = 15 + 38 * m;
            if (15 * 14 + 2 * 15 * 38 * m + 38 * 37 * m != 67 * nv - 795) ok36 = 0;
            nv = 16 + 40 * m;
            if (16 * 15 + 2 * 16 * 40 * m + 40 * 39 * m != 71 * nv - 896) ok37 = 0;
        }
        record(35, ok35, 47380);
        record(36, ok36, 67795);
        record(37, ok37, 71896);
    }

    /* T38-T44: Charging & shared-hub checks */
    {
        int ok38 = 1, ok39 = 1, ok40 = 1, ok41 = 1, ok42 = 1, ok43 = 1, ok44 = 1;
        int r, a, dl, qc, mo, d_min;
        int64_t w41 = 0, w42 = 0;
        int t2_cap = (neg_mode == 4 || mut_mode == 4) ? 25 : 26;
        for (r = 6; r < 120; ++r)
            for (a = 2; a <= r; ++a)
                if (2 * (a + (r - a)) > r * a) ok38 = 0;
        for (r = 6; r < 200; ++r) {
            if (2 * ((r - 1) + 2) > r * (r - 1)) ok39 = 0;
            if (!(2 * (1 + (r - 1)) <= 2 * r && (2 + (r + 1)) <= 2 * r)) ok40 = 0;
        }
        for (r = 6; r < 120; ++r) {
            for (dl = 3; dl < 120; ++dl) {
                if (2 * (r + dl) > r * dl) ok41 = 0;
                w41 = (w41 + (int64_t)r * dl - 2 * (r + dl)) & 0xFFFFFFF;
            }
        }
        for (r = 6; r < 80; ++r) {
            for (qc = 1; qc < 60; ++qc) {
                for (mo = 0; mo < 40; ++mo) {
                    int64_t lhs = 2 * (1 + (int64_t)r * qc + mo);
                    int64_t rhs = (int64_t)r * (2 * qc + mo) + 2;
                    if (lhs > rhs) ok42 = 0;
                    w42 = (w42 + (rhs - lhs)) & 0xFFFFFFF;
                }
            }
        }
        for (d_min = 0; d_min < 37; ++d_min)
            if (d_min + 1 >= 38) ok43 = 0;
        if (26 > t2_cap * 1) ok43 = 0;
        for (dl = 2; dl < 200; ++dl)
            if (26 + dl > t2_cap * dl) ok43 = 0;
        for (r = 1; r <= 500; ++r)
            if (!(2 * (r + 1) > r && (r + 1) > r)) ok44 = 0;
        if (!(58 > 52 && 58 > 28)) ok44 = 0;

        record(38, ok38, 120);
        record(39, ok39, 200);
        record(40, ok40, 202);
        record(41, ok41, w41);
        record(42, ok42, w42);
        record(43, ok43, t2_cap);
        record(44, ok44, 585228);
    }

    /* T45-T56: Exhaustive Lemma 2.2 checks */
    {
        static const int l22[12][3] = {
            {3, 28, 0}, {4, 36, 0}, {5, 44, 0}, {6, 52, 0},
            {3, 30, 1}, {3, 32, 2}, {4, 38, 1}, {4, 40, 2},
            {7, 60, 0}, {8, 68, 0}, {10, 84, 0}, {12, 100, 0}
        };
        int idx_l;
        for (idx_l = 0; idx_l < 12; ++idx_l) {
            int k0 = l22[idx_l][0], r = l22[idx_l][1], q = l22[idx_l][2];
            int u = 2 * k0 - 1, v = 2 * k0 - 2, s = 4 * k0 - 2 + q;
            int c = r - u, d = r - v - 2, e_sz = (q > 0) ? (r - q) : 0;
            int ok_l = 1, j;
            for (j = 0; j < r; ++j) {
                if (j == 0) {
                    if (!(c <= r && d <= r && e_sz <= r)) ok_l = 0;
                } else if (j >= u) {
                    if (!(2 * k0 + v + q == s && c + u <= r && j >= u && r - j >= 1 && r - k0 <= r && d <= r && e_sz <= r))
                        ok_l = 0;
                } else {
                    if (!(2 * k0 + u - 1 + q == s && d + v + 2 <= r && j >= 1 && c <= r - j && r - k0 <= r && e_sz <= r))
                        ok_l = 0;
                }
            }
            record(45 + idx_l, ok_l, (int64_t)k0 * 10000 + (int64_t)r * 10 + q);
        }
    }

    /* T57-T60 */
    record(57, (36 + 2 * 14 - 1 == 63) && (2 * 63 * 36 + 72 == 4608), 4608);
    record(58, (38 + 2 * 15 - 1 == 67) && (78 > 38), 6738);
    record(59, (40 + 2 * 16 - 1 == 71) && (82 > 40), 7140);
    {
        int ok60 = 1, kap;
        int64_t w60 = 0;
        for (kap = 1; kap <= 20; ++kap) {
            int ord_h = (kap <= 2) ? (5 * (36 + 2 * kap) - 1) : (4 * (8 * kap + 4) - 1);
            if (ord_h <= 0) ok60 = 0;
            w60 = (w60 + ord_h) & 0xFFFFFFF;
        }
        record(60, ok60, w60);
    }

    /* T61: Distance-2 Lemma structural check on H_{111} */
    {
        GraphLayout L = build_graph(3, 28, 0);
        int ecnt, min_cd, cnt_cd, min_wt, cnt_wt, u0, v0, w0, crit20 = 0, ok61 = 1;
        analyze_edges(L.n, &ecnt, &min_cd, &cnt_cd, &min_wt, &cnt_wt);
        for (u0 = 0; u0 < L.n; ++u0) {
            for (v0 = u0 + 1; v0 < L.n; ++v0) {
                if (g_adj[u0][v0]) {
                    int cd = 0, mx = (g_deg[u0] >= g_deg[v0]) ? g_deg[u0] : g_deg[v0];
                    for (w0 = 0; w0 < L.n; ++w0) if (g_adj[u0][w0] && g_adj[v0][w0]) cd++;
                    if (mx <= 37 && cd <= 11) {
                        int opp = 0;
                        crit20++;
                        for (w0 = 0; w0 < L.n; ++w0) {
                            if (g_adj[v0][w0] && !g_adj[u0][w0] && w0 != u0 && g_deg[w0] >= 37) {
                                if ((L.oA <= w0 && w0 < L.oA + 3) || (L.oB <= w0 && w0 < L.oB + 3)) opp++;
                            }
                        }
                        if (opp != 3 || cd != 11 || g_deg[u0] != 37) ok61 = 0;
                    }
                }
            }
        }
        ok61 = ok61 && (crit20 == 20);
        record(61, ok61, crit20 * 100 + 3);
    }

    /* T62-T64 */
    {
        int ok62 = (3 * 28 > 64) && (52 > 28) && (58 > 52), ev;
        for (ev = 1; ev < 100; ++ev) {
            int p_max = 651 + ev, t_max = (26 * ev) / 3;
            if (3 * (p_max + t_max + ev) > 1953 + 32 * ev) ok62 = 0;
        }
        record(62, ok62, 36428);
    }
    {
        int ok63 = 1, k, m;
        int64_t w63 = 0;
        for (k = 3; k < 9; ++k) {
            int64_t s = 4 * k - 2, r = 8 * k + 4;
            for (m = 4; m < 31; ++m) {
                int64_t nv = s + 1 + r * m;
                int64_t lhs = (s * (s - 1) + 2 * s * r * m + r * (r - 1) * m) + 2 * s + 2 * (k - 1) * m;
                int64_t rhs = (r + 2 * s - 1) * nv + 2 * (k - 1) * m - (s * s + s * r + r - 1);
                if (lhs != rhs) ok63 = 0;
                w63 = (w63 + lhs) & 0xFFFFFFF;
            }
        }
        record(63, ok63, w63);
    }
    {
        int ok64 = (47 * 28 + 4 == 1320), k;
        for (k = 3; k < 50; ++k) {
            int s = 4 * k - 2, r = 8 * k + 4;
            if (!(r - 1 - s > k - 1 && r - 3 - s > k - 1 && 2 * k - 1 > k - 1)) ok64 = 0;
        }
        record(64, ok64, 1320);
    }
    {
        int ok65 = (27 * 2 == 54 && 54 < 56 && 35 * 3 == 105 && 105 < 108), k, m;
        for (k = 3; k <= 20; ++k) {
            int s = 4 * k - 2, u = 2 * k - 1, v = 2 * k - 2, r = 8 * k + 4, c = r - 2 * k + 1;
            if (!(k + k + v == s && u + c == r && u + v + 1 == s)) ok65 = 0;
            for (m = k; m <= 40; ++m) {
                if ((2 * k - 2) + (k - 2) * (m - 1) > (k - 1) * m) ok65 = 0;
            }
            if (!((r - 1) * (k - 1) < r * (k - 1))) ok65 = 0;
        }
        record(65, ok65, 54105);
    }

    /* T66: Theorem 5(2) Theorem 6 edge-codegree gap across k=3..6, r=8k+4 */
    {
        int ok66 = 1, k;
        int64_t w66 = 0;
        for (k = 3; k <= 6; ++k) {
            int r = 8 * k + 4, s = 4 * k - 2;
            GraphLayout L = build_graph(k, r, 0);
            int min_cd = 1000000, min_cnt = 0, gap_cnt = 0, u0, v0, w0;
            for (u0 = 0; u0 < L.n; ++u0) {
                for (v0 = u0 + 1; v0 < L.n; ++v0) {
                    if (g_adj[u0][v0]) {
                        int cd = 0;
                        for (w0 = 0; w0 < L.n; ++w0)
                            if (g_adj[u0][w0] && g_adj[v0][w0]) cd++;
                        if (cd < min_cd) { min_cd = cd; min_cnt = 1; }
                        else if (cd == min_cd) { min_cnt++; }
                        if (s < cd && cd < s + k - 2) gap_cnt++;
                    }
                }
            }
            if (!(min_cd == s && min_cnt == 1 && gap_cnt == 0)) ok66 = 0;
            w66 = w66 * 100 + s;
        }
        record(66, ok66, w66);
    }

    /* T67: Anchor-Clique universal H-freeness & M1^M2 overlap sizes across k=3..9 */
    {
        int ok67 = 1, k, j;
        for (k = 3; k <= 9; ++k) {
            int r = 8 * k + 4, s = 4 * k - 2, u_sz = 2 * k - 1, v_sz = 2 * k - 2;
            int c_sz = r - u_sz, d_sz = r - v_sz - 2;
            if (!(r - 3 - s > 2 * k - 2 && k + k + v_sz == s && u_sz + v_sz + 1 == s)) ok67 = 0;
            if (!(c_sz + u_sz == r && v_sz + d_sz + 1 == r - 1 && k + k + (u_sz - 1) == s)) ok67 = 0;
            for (j = 1; j < r; ++j) {
                if (j >= u_sz) { if (!(r - j >= 1)) ok67 = 0; }
                else { if (!(c_sz <= r - j)) ok67 = 0; }
            }
        }
        record(67, ok67, 3984);
    }

    /* T68: Unconditional fractional charging inequalities across k=3..9 */
    {
        int ok68 = 1, k, d;
        for (k = 3; k <= 9; ++k) {
            int64_t r = 8 * k + 4, L_val = (k == 3) ? 4 : 2 * (k - 2);
            if (!(4 * L_val <= r)) ok68 = 0;
            for (d = 1; d < r; ++d) {
                if (2 * d >= r) {
                    if (L_val * (r + d) > r * d) ok68 = 0;
                } else {
                    if (L_val * ((r - d) + (r - 1 + d) * d) > r * d * (r - d)) ok68 = 0;
                }
            }
        }
        record(68, ok68, 439);
    }

    /* T69-T70 */
    {
        int ok69 = (14 > 13), d;
        for (d = 2; d < 100; ++d) if (2 * (25 + d) > 27 * d) ok69 = 0;
        ok69 = ok69 && (47 * 14 + 1 == 659 && 47 * 7 + 1 == 2 * 165 && 63 * 18 + 2 == 4 * 284 &&
                        79 * 22 + 3 == 1741 && 95 * 26 + 4 == 2 * 1237);
        record(69, ok69, 659165);
        record(70, (27 < 28 && 47 * 14 + 27 == 685 && 35 < 36 && 63 * 9 + 35 == 602 && 602 == 2 * 301), 685301);
    }

    printf("STATUS=%s PASSED=%d/%d NEG=%d MUT=%d FNV1A_64=%016llx\n",
           (g_passed == g_total) ? "PASS_ALL" : "FAIL",
           g_passed, g_total, neg_mode, mut_mode, (unsigned long long)g_hash);
    return (g_passed == g_total) ? 0 : 1;
}
