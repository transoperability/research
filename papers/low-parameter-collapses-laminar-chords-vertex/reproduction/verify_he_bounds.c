#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int a, b, c, n;
    int len1, len2, len3;
    const int (*m1)[2];
    const int (*m2)[2];
    const int (*m3)[2];
} BipWitness;

static const int W0_M1[1][2] = {{0,0}};
static const int W0_M2[1][2] = {{-1,-1}};
static const int W0_M3[1][2] = {{-1,-1}};
static const int W1_M1[2][2] = {{0,0}, {1,1}};
static const int W1_M2[1][2] = {{1,0}};
static const int W1_M3[1][2] = {{-1,-1}};
static const int W2_M1[3][2] = {{0,0}, {1,1}, {2,2}};
static const int W2_M2[2][2] = {{1,0}, {2,1}};
static const int W2_M3[1][2] = {{-1,-1}};
static const int W3_M1[5][2] = {{0,0}, {1,1}, {2,2}, {3,3}, {4,4}};
static const int W3_M2[3][2] = {{1,0}, {3,2}, {4,1}};
static const int W3_M3[3][2] = {{2,1}, {3,0}, {4,3}};
static const int W4_M1[8][2] = {{0,0}, {1,1}, {2,2}, {3,3}, {4,4}, {5,5}, {6,6}, {7,7}};
static const int W4_M2[6][2] = {{2,1}, {3,0}, {4,3}, {5,4}, {6,2}, {7,6}};
static const int W4_M3[5][2] = {{1,0}, {3,2}, {4,1}, {6,5}, {7,4}};
static const int W5_M1[11][2] = {{0,0}, {1,1}, {2,2}, {3,3}, {4,4}, {5,5}, {6,6}, {7,7}, {8,8}, {9,9}, {10,10}};
static const int W5_M2[9][2] = {{2,1}, {3,2}, {4,0}, {5,4}, {6,5}, {7,3}, {8,7}, {9,6}, {10,9}};
static const int W5_M3[7][2] = {{1,0}, {4,3}, {5,1}, {6,2}, {7,6}, {9,8}, {10,7}};
static const int W6_M1[14][2] = {{0,0}, {1,1}, {2,2}, {3,3}, {4,4}, {5,5}, {6,6}, {7,7}, {8,8}, {9,9}, {10,10}, {11,11}, {12,12}, {13,13}};
static const int W6_M2[12][2] = {{2,1}, {3,0}, {4,2}, {5,3}, {6,5}, {7,4}, {8,7}, {9,6}, {10,9}, {11,10}, {12,8}, {13,12}};
static const int W6_M3[9][2] = {{1,0}, {3,2}, {5,4}, {6,1}, {7,6}, {9,8}, {10,7}, {12,11}, {13,10}};
static const int W7_M1[13][2] = {{0,0}, {1,1}, {2,2}, {3,3}, {4,4}, {5,5}, {6,6}, {7,7}, {8,8}, {9,9}, {10,10}, {11,11}, {12,12}};
static const int W7_M2[10][2] = {{1,0}, {3,2}, {5,3}, {6,4}, {7,6}, {8,1}, {9,5}, {10,8}, {11,10}, {12,9}};
static const int W7_M3[10][2] = {{2,1}, {3,0}, {4,2}, {6,5}, {7,3}, {8,6}, {9,7}, {10,9}, {11,4}, {12,11}};
static const int W8_M1[18][2] = {{0,0}, {1,1}, {2,2}, {3,3}, {4,4}, {5,5}, {6,6}, {7,7}, {8,8}, {9,9}, {10,10}, {11,11}, {12,12}, {13,13}, {14,14}, {15,15}, {16,16}, {17,17}};
static const int W8_M2[15][2] = {{3,0}, {7,3}, {8,7}, {11,8}, {16,11}, {17,16}, {2,1}, {5,2}, {12,5}, {13,12}, {14,13}, {6,4}, {9,6}, {10,9}, {15,10}};
static const int W8_M3[14][2] = {{1,0}, {9,1}, {14,9}, {15,14}, {16,15}, {3,2}, {4,3}, {8,4}, {13,8}, {17,13}, {6,5}, {7,6}, {11,10}, {12,11}};
static const int W9_M1[3][2] = {{1,1}, {2,0}, {3,2}};
static const int W9_M2[3][2] = {{0,1}, {1,3}, {2,2}};
static const int W9_M3[3][2] = {{0,2}, {1,0}, {3,3}};
static const int W10_M1[6][2] = {{0,1}, {2,3}, {3,5}, {4,2}, {5,4}, {6,0}};
static const int W10_M2[6][2] = {{0,5}, {1,4}, {3,6}, {4,3}, {5,2}, {6,1}};
static const int W10_M3[5][2] = {{0,3}, {1,1}, {2,6}, {3,2}, {5,0}};
static const int W11_M1[9][2] = {{0,1}, {2,7}, {3,8}, {4,3}, {5,5}, {6,6}, {7,2}, {8,9}, {9,0}};
static const int W11_M2[9][2] = {{0,0}, {1,3}, {2,9}, {4,7}, {5,1}, {6,8}, {7,4}, {8,2}, {9,6}};
static const int W11_M3[7][2] = {{0,7}, {1,1}, {2,6}, {3,2}, {4,5}, {6,4}, {8,0}};
static const int W12_M1[12][2] = {{0,1}, {1,11}, {3,8}, {4,5}, {5,9}, {6,3}, {7,4}, {8,10}, {9,2}, {10,6}, {11,7}, {12,12}};
static const int W12_M2[12][2] = {{0,4}, {1,3}, {2,10}, {3,11}, {4,7}, {5,6}, {6,9}, {8,2}, {9,5}, {10,0}, {11,1}, {12,8}};
static const int W12_M3[9][2] = {{0,0}, {2,8}, {3,2}, {4,9}, {5,1}, {7,6}, {8,12}, {9,3}, {11,11}};
static const int W13_M1[11][2] = {{0,0}, {1,9}, {2,8}, {3,7}, {4,6}, {5,10}, {6,4}, {8,2}, {9,1}, {10,5}, {11,3}};
static const int W13_M2[10][2] = {{0,1}, {1,0}, {2,4}, {3,5}, {4,2}, {5,3}, {6,11}, {7,6}, {8,10}, {10,8}};
static const int W13_M3[10][2] = {{0,2}, {1,3}, {2,0}, {3,1}, {4,9}, {6,10}, {7,7}, {9,4}, {10,6}, {11,11}};

static const BipWitness BIP_WITNESSES[14] = {
    {0, 1, 1, 1, 1, 0, 0, W0_M1, W0_M2, W0_M3},
    {0, 1, 2, 2, 2, 1, 0, W1_M1, W1_M2, W1_M3},
    {0, 1, 3, 3, 3, 2, 0, W2_M1, W2_M2, W2_M3},
    {0, 2, 2, 5, 5, 3, 3, W3_M1, W3_M2, W3_M3},
    {0, 2, 3, 8, 8, 6, 5, W4_M1, W4_M2, W4_M3},
    {0, 2, 4, 11, 11, 9, 7, W5_M1, W5_M2, W5_M3},
    {0, 2, 5, 14, 14, 12, 9, W6_M1, W6_M2, W6_M3},
    {0, 3, 3, 13, 13, 10, 10, W7_M1, W7_M2, W7_M3},
    {0, 3, 4, 18, 18, 15, 14, W8_M1, W8_M2, W8_M3},
    {1, 1, 1, 4, 3, 3, 3, W9_M1, W9_M2, W9_M3},
    {1, 1, 2, 7, 6, 6, 5, W10_M1, W10_M2, W10_M3},
    {1, 1, 3, 10, 9, 9, 7, W11_M1, W11_M2, W11_M3},
    {1, 1, 4, 13, 12, 12, 9, W12_M1, W12_M2, W12_M3},
    {1, 2, 2, 12, 11, 10, 10, W13_M1, W13_M2, W13_M3}
};

static int check_bipartite_3ur(int n, int a_miss, int b_miss, int c_miss,
                               int len1, const int (*m1)[2],
                               int len2, const int (*m2)[2],
                               int len3, const int (*m3)[2]) {
    int edge_seen[80][80];
    int used_a[80], used_b[80];
    int adj[160][4], adj_cnt[160], indeg[160], stk[160];
    int i, j, col, idx, top, cnt, cur, nxt, total_v;
    const int (*ms[3])[2];
    int lens[3];

    if (n > 80) return 0;
    if (len1 != n - a_miss || len2 != n - b_miss || len3 != n - c_miss) return 0;
    memset(edge_seen, 0, sizeof(edge_seen));
    ms[0] = m1; ms[1] = m2; ms[2] = m3;
    lens[0] = len1; lens[1] = len2; lens[2] = len3;

    for (idx = 0; idx < 3; idx++) {
        memset(used_a, 0, sizeof(used_a));
        memset(used_b, 0, sizeof(used_b));
        for (i = 0; i < lens[idx]; i++) {
            int u = ms[idx][i][0];
            int v = ms[idx][i][1];
            if (u < 0 || u >= n || v < 0 || v >= n) return 0;
            if (used_a[u] || used_b[v] || edge_seen[u][v]) return 0;
            used_a[u] = 1;
            used_b[v] = 1;
            edge_seen[u][v] = 1;
        }
    }

    total_v = 2 * n;
    for (col = 0; col < 3; col++) {
        for (i = 0; i < total_v; i++) {
            adj_cnt[i] = 0;
            indeg[i] = 0;
        }
        for (idx = 0; idx < 3; idx++) {
            for (i = 0; i < lens[idx]; i++) {
                int u = ms[idx][i][0];
                int v = ms[idx][i][1];
                if (idx == col) {
                    adj[u][adj_cnt[u]++] = n + v;
                    indeg[n + v]++;
                } else {
                    adj[n + v][adj_cnt[n + v]++] = u;
                    indeg[u]++;
                }
            }
        }
        top = 0;
        for (i = 0; i < total_v; i++) {
            if (indeg[i] == 0) stk[top++] = i;
        }
        cnt = 0;
        while (top > 0) {
            cur = stk[--top];
            cnt++;
            for (j = 0; j < adj_cnt[cur]; j++) {
                nxt = adj[cur][j];
                indeg[nxt]--;
                if (indeg[nxt] == 0) stk[top++] = nxt;
            }
        }
        if (cnt != total_v) return 0;
    }
    return 1;
}

static int build_p2_zigzag(int s, int m1[][2], int *l1, int m2[][2], int *l2, int m3[][2], int *l3) {
    int seq_p[80], seq_q[80];
    int p_list[2][80], p_cnt[2];
    int q_list[30][80], q_cnt[30];
    int n = 0, j, u, i;

    seq_p[n] = 0; seq_q[n] = 0; n++;
    seq_p[n] = 1; seq_q[n] = 0; n++;
    for (j = 1; j < s; j++) {
        if (j % 2 == 1) {
            seq_p[n] = 1; seq_q[n] = j; n++;
            seq_p[n] = 0; seq_q[n] = j; n++;
            seq_p[n] = 0; seq_q[n] = 0; n++;
        } else {
            seq_p[n] = 0; seq_q[n] = j; n++;
            seq_p[n] = 1; seq_q[n] = j; n++;
            seq_p[n] = 1; seq_q[n] = 0; n++;
        }
    }
    p_cnt[0] = 0; p_cnt[1] = 0;
    for (j = 0; j < s; j++) q_cnt[j] = 0;
    for (u = 0; u < n; u++) {
        p_list[seq_p[u]][p_cnt[seq_p[u]]++] = u;
        q_list[seq_q[u]][q_cnt[seq_q[u]]++] = u;
    }
    *l1 = n;
    for (u = 0; u < n; u++) { m1[u][0] = u; m1[u][1] = u; }
    *l2 = 0;
    for (i = 0; i < 2; i++) {
        for (j = 0; j + 1 < p_cnt[i]; j++) {
            m2[*l2][0] = p_list[i][j + 1];
            m2[*l2][1] = p_list[i][j];
            (*l2)++;
        }
    }
    *l3 = 0;
    for (i = 0; i < s; i++) {
        for (j = 0; j + 1 < q_cnt[i]; j++) {
            m3[*l3][0] = q_list[i][j + 1];
            m3[*l3][1] = q_list[i][j];
            (*l3)++;
        }
    }
    return n;
}

static int dfs_alt(int u, int u0, int need_col, int ci, int o1, int o2,
                   int adj[3][32][2], int acnt[3][32], int vis[32]) {
    int i, w;
    if (need_col) {
        for (i = 0; i < acnt[ci][u]; i++) {
            w = adj[ci][u][i];
            if (!vis[w]) {
                vis[w] = 1;
                if (dfs_alt(w, u0, 0, ci, o1, o2, adj, acnt, vis)) return 1;
                vis[w] = 0;
            }
        }
    } else {
        for (i = 0; i < acnt[o1][u]; i++) {
            w = adj[o1][u][i];
            if (w == u0) return 1;
            if (!vis[w]) {
                vis[w] = 1;
                if (dfs_alt(w, u0, 1, ci, o1, o2, adj, acnt, vis)) return 1;
                vis[w] = 0;
            }
        }
        for (i = 0; i < acnt[o2][u]; i++) {
            w = adj[o2][u][i];
            if (w == u0) return 1;
            if (!vis[w]) {
                vis[w] = 1;
                if (dfs_alt(w, u0, 1, ci, o1, o2, adj, acnt, vis)) return 1;
                vis[w] = 0;
            }
        }
    }
    return 0;
}

static int has_alt_cycle_general(int n, int l1, const int m1[][2],
                                 int l2, const int m2[][2],
                                 int l3, const int m3[][2]) {
    int adj[3][32][2], acnt[3][32], vis[32];
    int i, ci, o1, o2;
    const int (*ms[3])[2];
    int lens[3];

    if (n <= 0 || n > 32) return 1;
    memset(acnt, 0, sizeof(acnt));
    ms[0] = m1; ms[1] = m2; ms[2] = m3;
    lens[0] = l1; lens[1] = l2; lens[2] = l3;
    for (ci = 0; ci < 3; ci++) {
        for (i = 0; i < lens[ci]; i++) {
            int u = ms[ci][i][0], v = ms[ci][i][1];
            adj[ci][u][acnt[ci][u]++] = v;
            adj[ci][v][acnt[ci][v]++] = u;
        }
    }
    for (ci = 0; ci < 3; ci++) {
        o1 = (ci + 1) % 3;
        o2 = (ci + 2) % 3;
        for (i = 0; i < lens[ci]; i++) {
            int u0 = ms[ci][i][0], v0 = ms[ci][i][1];
            memset(vis, 0, sizeof(vis));
            vis[u0] = 1;
            vis[v0] = 1;
            if (dfs_alt(v0, u0, 0, ci, o1, o2, adj, acnt, vis)) return 1;
        }
    }
    return 0;
}

typedef struct {
    int n, allow_tri, h3;
    int l1, l2;
    int m1[16][2], m2[16][2];
    int used[24];
    int chosen[16][2];
    int clen;
    long nodes;
} Q3State;

static int q3_bt(Q3State *st, int start_u, int left) {
    int u, v, rem, k, skipped, min_v, bad, i;
    st->nodes++;
    if (left == 0) return 1;
    rem = 0;
    for (u = start_u; u < st->n; u++) {
        if (!st->used[u]) rem++;
    }
    if (rem < 2 * left) return 0;
    u = start_u;
    while (u < st->n && st->used[u]) u++;
    if (u >= st->n) return 0;
    min_v = st->allow_tri ? (u + 2) : (u + 4);
    for (v = min_v; v < st->n; v += 2) {
        if (st->used[v]) continue;
        bad = 0;
        for (i = 0; i < st->clen; i++) {
            int x = st->chosen[i][0], y = st->chosen[i][1];
            int dux, dvy, duy, dvx;
            if ((u % 2) != (x % 2)) {
                if ((u < x && x < v && v < y) || (x < u && u < y && y < v)) {
                    bad = 1; break;
                }
            }
            dux = (u >= x) ? (u - x) : (x - u);
            dvy = (v >= y) ? (v - y) : (y - v);
            duy = (u >= y) ? (u - y) : (y - u);
            dvx = (v >= x) ? (v - x) : (x - v);
            if ((dux == 1 && dvy == 1) || (duy == 1 && dvx == 1)) {
                bad = 1; break;
            }
        }
        if (bad) continue;
        st->chosen[st->clen][0] = u;
        st->chosen[st->clen][1] = v;
        st->clen++;
        st->used[u] = 1;
        st->used[v] = 1;
        if (!has_alt_cycle_general(st->n, st->l1, st->m1, st->l2, st->m2, st->clen, st->chosen)) {
            if (q3_bt(st, u + 1, left - 1)) return 1;
        }
        st->clen--;
        st->used[u] = 0;
        st->used[v] = 0;
    }
    skipped = 0;
    for (k = 0; k < u; k++) {
        if (!st->used[k]) skipped++;
    }
    if (skipped + 1 <= st->h3) {
        return q3_bt(st, u + 1, left);
    }
    return 0;
}

static int exhaustive_q3_search(int n, int allow_tri, long *out_nodes) {
    Q3State st;
    int k, res;
    memset(&st, 0, sizeof(st));
    st.n = n;
    st.allow_tri = allow_tri;
    st.h3 = 4;
    st.l1 = n / 2;
    st.l2 = n / 2 - 1;
    for (k = 0; k < st.l1; k++) { st.m1[k][0] = 2 * k; st.m1[k][1] = 2 * k + 1; }
    for (k = 0; k < st.l2; k++) { st.m2[k][0] = 2 * k + 1; st.m2[k][1] = 2 * k + 2; }
    res = q3_bt(&st, 0, (n - 4) / 2);
    *out_nodes = st.nodes;
    return res;
}

static int solve_ps_exact(int p, int s, int *out_nodes);
static int run_all(int neg_mode, int deep) {
    int s, i, n, l1, l2, l3, zig_ok, wit_ok;
    int m1[80][2], m2[80][2], m3[80][2];

    if (neg_mode == 1) {
        n = build_p2_zigzag(3, m1, &l1, m2, &l2, m3, &l3);
        m3[l3][0] = 2; m3[l3][1] = 7; l3++;
        if (!check_bipartite_3ur(n, 0, 2, 2, l1, m1, l2, m2, l3, m3)) {
            printf("NEGATIVE_1_REJECTED: corrupted p=2 zigzag fails 3-UR matching check\n");
            return 1;
        }
        return 0;
    }
    if (neg_mode == 2) {
        const int a1[2][2] = {{0,1},{2,3}};
        const int a2[2][2] = {{0,2},{1,4}};
        const int a3[2][2] = {{1,2},{3,4}};
        if (has_alt_cycle_general(5, 2, a1, 2, a2, 2, a3)) {
            printf("NEGATIVE_2_REJECTED: nested-triangle 5-vertex graph contains 3-alternating 4-cycle\n");
            return 1;
        }
        return 0;
    }
    if (neg_mode == 3) {
        const int a1[2][2] = {{0,1},{2,3}};
        const int a2[1][2] = {{1,2}};
        const int a3[1][2] = {{0,3}};
        if (has_alt_cycle_general(4, 2, a1, 1, a2, 1, a3)) {
            printf("NEGATIVE_3_REJECTED: opposite-parity chord (0,3) on H12 creates 1-alternating cycle\n");
            return 1;
        }
        return 0;
    }
    if (neg_mode == 4) {
        long m = 4, h = (m + 2) / 3;
        long gap = 2 * 47 * h * (m - h) - (8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4);
        if (gap < 0) {
            printf("NEGATIVE_4_REJECTED: near-miss A=47 fails at m=4 h=2 with gap=%ld\n", gap);
            return 1;
        }
        return 0;
    }

    printf("VERIFIER: HE_2612_41226_LOVASZ_PLUMMER_THREE_MATCHING_BOUNDS\n");

    zig_ok = 0;
    for (s = 1; s <= 25; s++) {
        n = build_p2_zigzag(s, m1, &l1, m2, &l2, m3, &l3);
        if (n != 3 * s - 1) return 1;
        if (!check_bipartite_3ur(n, 0, 2, s, l1, m1, l2, m2, l3, m3)) return 1;
        zig_ok++;
    }
    printf("CHECK_1_P2_ZIGZAG_FAMILY: PASS (%d/25 exact |A|=3s-1, |V|=6s-2)\n", zig_ok);

    wit_ok = 0;
    for (i = 0; i < 14; i++) {
        const BipWitness *w = &BIP_WITNESSES[i];
        int formula = 2 * (w->a * w->b + w->b * w->c + w->c * w->a) - (w->a + w->b + w->c) + 1;
        if (w->n != formula) return 1;
        if (!check_bipartite_3ur(w->n, w->a, w->b, w->c, w->len1, w->m1, w->len2, w->m2, w->len3, w->m3)) return 1;
        wit_ok++;
    }
    printf("CHECK_2_BIPARTITE_14_WITNESSES: PASS (%d/14 attain quadratic law; maximality proved for rows 1-9 only)\n", wit_ok);

    {
        const int tf_ns[5] = {10, 12, 14, 16, 18};
        const int gen_ns[3] = {14, 16, 18};
        long tf_nodes = 0, gen_nodes = 0, cnt = 0;
        for (i = 0; i < 5; i++) {
            int res = exhaustive_q3_search(tf_ns[i], 0, &cnt);
            tf_nodes += cnt;
            if (tf_ns[i] == 10 && !res) return 1;
            if (tf_ns[i] > 10 && res) return 1;
        }
        for (i = 0; i < 3; i++) {
            int res = exhaustive_q3_search(gen_ns[i], 1, &cnt);
            gen_nodes += cnt;
            if (gen_ns[i] == 14 && !res) return 1;
            if (gen_ns[i] > 14 && res) return 1;
        }
        printf("CHECK_3_EXACT_Q3_EXHAUSTIVE: PASS (tf_max=10 nodes=%ld, gen_max=14 nodes=%ld)\n", tf_nodes, gen_nodes);
    }

    {
        int m1_18[9][2], m2_18[8][2], m1_22[11][2], m2_22[10][2];
        const int m3_18[6][2] = {{0,8},{1,5},{3,7},{9,17},{10,14},{12,16}};
        const int m3_22[8][2] = {{0,2},{3,9},{5,17},{6,8},{10,12},{13,21},{14,16},{18,20}};
        for (i = 0; i < 9; i++) { m1_18[i][0] = 2 * i; m1_18[i][1] = 2 * i + 1; }
        for (i = 0; i < 8; i++) { m2_18[i][0] = 2 * i + 1; m2_18[i][1] = 2 * i + 2; }
        if (has_alt_cycle_general(18, 9, m1_18, 8, m2_18, 6, m3_18)) return 1;
        for (i = 0; i < 11; i++) { m1_22[i][0] = 2 * i; m1_22[i][1] = 2 * i + 1; }
        for (i = 0; i < 10; i++) { m2_22[i][0] = 2 * i + 1; m2_22[i][1] = 2 * i + 2; }
        if (has_alt_cycle_general(22, 11, m1_22, 10, m2_22, 8, m3_22)) return 1;
        printf("CHECK_4_Q4_H2_2_WITNESSES: PASS (tf_n=18, gen_n=22 verified 3-UR)\n");
    }

    {
        int p, max_m2_vj = 0, m2_bound;
        for (p = 1; p < 8; p++) {
            int sv = 8 - p;
            int vj = p * sv * (p + sv - 2) + 2;
            if (vj > p * sv * (p + sv)) return 1;
            if (vj > max_m2_vj) max_m2_vj = vj;
        }
        m2_bound = 2 * max_m2_vj + 2 + 2 * 14 + 2 * 6;
        if (max_m2_vj != 98 || m2_bound != 238) return 1;
        printf("CHECK_5_SOURCE_SINK_AND_M2: PASS (max_vj=98, m2_bound=238 < 714)\n");
    }

    {
        long m, h, g48, g55;
        long min_gap_48 = 1000000000L, min_gap_55 = 1000000000L;
        long gap47_m4, gap54_m3;
        for (m = 3; m <= 200; m++) {
            h = (m + 2) / 3;
            g48 = 2 * 48 * h * (m - h) - (8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4);
            g55 = 2 * 55 * h * (m - h) - (8 * (m + 1 + h) * (m + 1 + h) + 20 * h);
            if (g48 < 0 || g55 < 0) return 1;
            if (g48 < min_gap_48) min_gap_48 = g48;
            if (g55 < min_gap_55) min_gap_55 = g55;
        }
        gap47_m4 = 2 * 47 * 2 * 2 - (8 * 6 * 6 + 8 * 6 + 40 + 4);
        gap54_m3 = 2 * 54 * 1 * 2 - (8 * 5 * 5 + 20);
        if (min_gap_48 != 4 || min_gap_55 != 0 || gap47_m4 != -4 || gap54_m3 != -4) return 1;
        printf("CHECK_6_CONDITIONAL_QUADRATIC_COLLAPSE: PASS (A=48 min_gap=%ld, A=55 min_gap=%ld, r0=192/220)\n",
               min_gap_48, min_gap_55);
    }

    {
        long m, h, g, min_g34_s = 1000000000L, min_g34_c = 1000000000L;
        long d138, d139, d143, d144;
        for (m = 21; m <= 200; m++) {
            h = (m + 2) / 3;
            g = 2 * 34 * h * (m - h) - (8 * (m + h) * (m + h) + 8 * (m + h) + 20 * h + 4);
            if (g < 0) return 1;
            if (g < min_g34_s) min_g34_s = g;
        }
        for (m = 32; m <= 200; m++) {
            h = (m + 2) / 3;
            g = 2 * 34 * h * (m - h) - (8 * (m + 1 + h) * (m + 1 + h) + 20 * h);
            if (g < 0) return 1;
            if (g < min_g34_c) min_g34_c = g;
        }
        d138 = 138L * 138 * 138 - (136L * 138 * 138 + 289L * 138 - 418);
        d139 = 139L * 139 * 139 - (136L * 139 * 139 + 289L * 139 - 418);
        d143 = 143L * 143 * 143 - (136L * 143 * 143 + 1031L * 143 - 1160);
        d144 = 144L * 144 * 144 - (136L * 144 * 144 + 1031L * 144 - 1160);
        if (min_g34_s != 12 || min_g34_c != 0 || d138 != -1376 || d139 != 18210 || d143 != -3130 || d144 != 18584) return 1;
        printf("CHECK_7_LINEAR_TERM_THRESHOLD: PASS (A=34 min_gap_s=%ld min_gap_c=%ld, r0=139/144)\n", min_g34_s, min_g34_c);
    }

    {
        int tmp_n = 0, p33_n = 0, p33_m = 0;
        if (solve_ps_exact(1, 3, &tmp_n) != 3) return 1;
        if (solve_ps_exact(2, 2, &tmp_n) != 5) return 1;
        if (solve_ps_exact(2, 3, &tmp_n) != 8) return 1;
        if (solve_ps_exact(2, 4, &tmp_n) != 11) return 1;
        p33_m = solve_ps_exact(3, 3, &p33_n);
        if (p33_m != 13 || p33_n != 53150) return 1;
        printf("CHECK_8_P3S3_EXACT_DFS: PASS (max_A=%d nodes=%d)\n", p33_m, p33_n);
    }
    if (deep) {
        int p34_n = 0, p34_m = solve_ps_exact(3, 4, &p34_n);
        if (p34_m != 18 || p34_n != 20618761) return 1;
        printf("CHECK_9_P3S4_EXACT_DFS: PASS (max_A=%d nodes=%d)\n", p34_m, p34_n);
    }
    printf("ALL_CHECKS_PASSED\n");
    return 0;
}


#define PS_MAXN 20
static int ps_best;
static int ps_nodes;
static int ps_p, ps_s;
static int ps_last_p[4], ps_last_q[5];
static int ps_succ_p[PS_MAXN], ps_succ_q[PS_MAXN];
static unsigned int ps_e2_out[PS_MAXN], ps_e3_out[PS_MAXN];

/* Exact auxiliary-digraph E2/E3 reachability DFS (portable ISO C99).
 * Projection/lifting along M1 gives: D2 acyclic iff E2 acyclic, D3 acyclic
 * iff E3 acyclic; edge distinctness iff u2 != u3. Appending v = idx adds
 *   E2: succ_P(u3) -> v, v -> u2, v -> succ_Q(u2),
 *   E3: succ_Q(u2) -> v, v -> u3, v -> succ_P(u3).
 * Rejecting iff an exit of v reaches succ_P(u3) in old E2 (or succ_Q(u2) in
 * old E3) is exact; first-use D1-topological words with valid prefixes make
 * the search complete.
 */
static int ps_ctz(unsigned int x) {
    int c = 0;
    while ((x & 1u) == 0u) { x >>= 1; c++; }
    return c;
}

static int ps_reaches(const unsigned int *adj, unsigned int start_mask, int target) {
    unsigned int seen = start_mask;
    unsigned int frontier = start_mask;
    if ((start_mask >> target) & 1u) return 1;
    while (frontier) {
        int x = ps_ctz(frontier);
        unsigned int nxt;
        frontier &= frontier - 1u;
        nxt = adj[x] & ~seen;
        if ((nxt >> target) & 1u) return 1;
        seen |= nxt;
        frontier |= nxt;
    }
    return 0;
}

static void ps_dfs(int idx, int used_p, int used_q) {
    int mp, mq, pi, qi;
    unsigned int bit_v = 1u << idx;
    ps_nodes++;
    if (idx > ps_best) ps_best = idx;
    mp = (used_p < ps_p) ? used_p + 1 : ps_p;
    mq = (used_q < ps_s) ? used_q + 1 : ps_s;
    for (pi = 0; pi < mp; pi++) {
        int u2 = ps_last_p[pi];
        int sq = (u2 != -1) ? ps_succ_q[u2] : -1;
        unsigned int exit2 = 0u;
        if (u2 != -1) exit2 |= (1u << u2);
        if (sq != -1) exit2 |= (1u << sq);
        for (qi = 0; qi < mq; qi++) {
            int u3 = ps_last_q[qi];
            int sp;
            unsigned int exit3 = 0u;
            if (u2 != -1 && u2 == u3) continue;
            sp = (u3 != -1) ? ps_succ_p[u3] : -1;
            if (sp != -1 && exit2 != 0u && ps_reaches(ps_e2_out, exit2, sp)) continue;
            if (u3 != -1) exit3 |= (1u << u3);
            if (sp != -1) exit3 |= (1u << sp);
            if (sq != -1 && exit3 != 0u && ps_reaches(ps_e3_out, exit3, sq)) continue;

            if (u2 != -1) ps_succ_p[u2] = idx;
            if (u3 != -1) ps_succ_q[u3] = idx;
            ps_succ_p[idx] = -1;
            ps_succ_q[idx] = -1;
            ps_e2_out[idx] = exit2;
            ps_e3_out[idx] = exit3;
            if (sp != -1) ps_e2_out[sp] |= bit_v;
            if (sq != -1) ps_e3_out[sq] |= bit_v;
            ps_last_p[pi] = idx;
            ps_last_q[qi] = idx;
            ps_dfs(idx + 1, used_p + (pi == used_p ? 1 : 0), used_q + (qi == used_q ? 1 : 0));
            ps_last_p[pi] = u2;
            ps_last_q[qi] = u3;
            if (sp != -1) ps_e2_out[sp] &= ~bit_v;
            if (sq != -1) ps_e3_out[sq] &= ~bit_v;
            if (u2 != -1) ps_succ_p[u2] = -1;
            if (u3 != -1) ps_succ_q[u3] = -1;
        }
    }
}

static int solve_ps_exact(int p, int s, int *out_nodes) {
    int i;
    ps_p = p; ps_s = s; ps_best = 0; ps_nodes = 0;
    for (i = 0; i < 4; i++) ps_last_p[i] = -1;
    for (i = 0; i < 5; i++) ps_last_q[i] = -1;
    for (i = 0; i < PS_MAXN; i++) {
        ps_succ_p[i] = -1;
        ps_succ_q[i] = -1;
        ps_e2_out[i] = 0u;
        ps_e3_out[i] = 0u;
    }
    ps_dfs(0, 0, 0);
    *out_nodes = ps_nodes;
    return ps_best;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int deep = 0;
    if (argc == 1) {
        /* default checks */
    } else if (argc == 2 && strcmp(argv[1], "--deep") == 0) {
        deep = 1;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strlen(argv[2]) != 1 || argv[2][0] < '1' || argv[2][0] > '4') {
            printf("USAGE: verify [--negative 1|2|3|4 | --deep]\n");
            return 2;
        }
        neg_mode = argv[2][0] - '0';
    } else {
        printf("USAGE: verify [--negative 1|2|3|4 | --deep]\n");
        return 2;
    }
    return run_all(neg_mode, deep);
}
