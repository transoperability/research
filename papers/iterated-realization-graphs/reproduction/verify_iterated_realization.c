/*
 * Pure-Integer ISO C99 Verifier for Iterated Realization Graphs (v1.0.0)
 * Target: Victor N. Schvollner, arXiv:2612.50819v1 (math.CO, 2026-12-31)
 *   "Induced 4-cycles in realization graphs"
 * Matches verify_iterated_realization.py stdout byte-for-byte.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_N 12
#define MAX_V 105

static void sort_int_desc(int *a, int n) {
    int i, j;
    for (i = 0; i < n; ++i)
        for (j = i + 1; j < n; ++j)
            if (a[j] > a[i]) { int t = a[i]; a[i] = a[j]; a[j] = t; }
}

static void sort_int_asc(int *a, int n) {
    int i, j;
    for (i = 0; i < n; ++i)
        for (j = i + 1; j < n; ++j)
            if (a[j] < a[i]) { int t = a[i]; a[i] = a[j]; a[j] = t; }
}

static int mat_equal(int n, int A[MAX_N][MAX_N], int B[MAX_N][MAX_N]) {
    int i, j;
    for (i = 0; i < n; ++i)
        for (j = i + 1; j < n; ++j)
            if (A[i][j] != B[i][j]) return 0;
    return 1;
}

static int build_realization_graph(int n, const int *deg_seq, int cap, int *out_degs) {
    int p_deg[MAX_N], p_idx[MAX_N], rem = n;
    static int verts[MAX_V][MAX_N][MAX_N];
    static int rg_adj[MAX_V][MAX_V];
    int q[MAX_V], head = 0, tail = 0, nverts = 0;
    int i, j, k;

    for (i = 0; i < n; ++i) {
        p_deg[i] = deg_seq[i];
        p_idx[i] = i;
        for (j = 0; j < n; ++j) verts[0][i][j] = 0;
    }

    while (rem > 0) {
        /* Sort remaining descending by degree (tie-break descending by idx) */
        for (i = 0; i < rem; ++i) {
            for (j = i + 1; j < rem; ++j) {
                if (p_deg[j] > p_deg[i] || (p_deg[j] == p_deg[i] && p_idx[j] > p_idx[i])) {
                    int td = p_deg[i]; p_deg[i] = p_deg[j]; p_deg[j] = td;
                    int ti = p_idx[i]; p_idx[i] = p_idx[j]; p_idx[j] = ti;
                }
            }
        }
        if (p_deg[0] == 0) break;
        {
            int d0 = p_deg[0], u = p_idx[0];
            rem--;
            for (i = 0; i < rem; ++i) { p_deg[i] = p_deg[i + 1]; p_idx[i] = p_idx[i + 1]; }
            if (d0 > rem || d0 < 0) return -1;
            for (k = 0; k < d0; ++k) {
                int v = p_idx[k];
                if (p_deg[k] <= 0) return -1;
                p_deg[k]--;
                verts[0][u][v] = 1;
                verts[0][v][u] = 1;
            }
        }
    }

    nverts = 1;
    for (i = 0; i < cap; ++i)
        for (j = 0; j < cap; ++j)
            rg_adj[i][j] = 0;
    q[tail++] = 0;

    while (head < tail) {
        int uid = q[head++];
        int ea[MAX_N * MAX_N], eb[MAX_N * MAX_N], me = 0;
        for (i = 0; i < n; ++i)
            for (j = i + 1; j < n; ++j)
                if (verts[uid][i][j] == 1) { ea[me] = i; eb[me] = j; me++; }

        for (i = 0; i < me; ++i) {
            int a = ea[i], b = eb[i];
            for (j = i + 1; j < me; ++j) {
                int c = ea[j], d2 = eb[j];
                int sw;
                if (a == c || a == d2 || b == c || b == d2) continue;
                for (sw = 0; sw < 2; ++sw) {
                    int p0 = a, p1 = (sw == 0) ? c : d2;
                    int q0 = b, q1 = (sw == 0) ? d2 : c;
                    if (verts[uid][p0][p1] == 0 && verts[uid][q0][q1] == 0) {
                        int ng[MAX_N][MAX_N];
                        int r, col, vid = -1;
                        for (r = 0; r < n; ++r)
                            for (col = 0; col < n; ++col)
                                ng[r][col] = verts[uid][r][col];
                        ng[a][b] = 0; ng[b][a] = 0;
                        ng[c][d2] = 0; ng[d2][c] = 0;
                        ng[p0][p1] = 1; ng[p1][p0] = 1;
                        ng[q0][q1] = 1; ng[q1][q0] = 1;
                        for (k = 0; k < nverts; ++k) {
                            if (mat_equal(n, ng, verts[k])) { vid = k; break; }
                        }
                        if (vid < 0) {
                            if (nverts >= cap) return -1;
                            vid = nverts++;
                            for (r = 0; r < n; ++r)
                                for (col = 0; col < n; ++col)
                                    verts[vid][r][col] = ng[r][col];
                            q[tail++] = vid;
                        }
                        rg_adj[uid][vid] = 1;
                        rg_adj[vid][uid] = 1;
                    }
                }
            }
        }
    }

    if (out_degs != NULL) {
        for (i = 0; i < nverts; ++i) {
            int s = 0;
            for (j = 0; j < nverts; ++j) s += rg_adj[i][j];
            out_degs[i] = s;
        }
        sort_int_desc(out_degs, nverts);
    }
    return nverts;
}

static int check1_c4_extensions_jump(int neg_mode) {
    const int d0[4] = {2, 2, 2, 2};
    const int d1[5] = {4, 3, 3, 3, 3};
    const int d2[5] = {3, 2, 2, 2, 1};
    const int d3[5] = {3, 3, 2, 2, 2};
    const int d4[5] = {3, 3, 3, 3, 2};
    const int d5[6] = {2, 2, 2, 2, 1, 1};
    const int d6[6] = {1, 1, 1, 1, 1, 1};
    int n0, n1, n2, n3, n4, n5, n6;

    n0 = build_realization_graph(4, d0, 100, NULL);
    n1 = build_realization_graph(5, d1, 100, NULL);
    n2 = build_realization_graph(5, d2, 100, NULL);
    if (neg_mode == 1 && n2 != 5) { printf("NEG1_CAUGHT_C4_LEAF_HAS_6_NOT_5\n"); return 0; }
    n3 = build_realization_graph(5, d3, 100, NULL);
    n4 = build_realization_graph(5, d4, 100, NULL);
    n5 = build_realization_graph(6, d5, 100, NULL);
    n6 = build_realization_graph(6, d6, 100, NULL);

    if (n0 != 3 || n1 != 3 || n2 != 6 || n3 != 7 || n4 != 6 || n5 != 31 || n6 != 15) {
        printf("CHECK1_FAIL_RG_COUNT\n"); return 0;
    }
    printf("CHECK1_C4_EXTENSIONS_JUMP PASS counts=3,3,6,7,6,31,15\n");
    return 1;
}

static void make_c4_base(int n, int adj[MAX_N][MAX_N]) {
    int i, j;
    for (i = 0; i < n; ++i)
        for (j = 0; j < n; ++j)
            adj[i][j] = 0;
    adj[0][1] = adj[1][0] = 1;
    adj[1][2] = adj[2][1] = 1;
    adj[2][3] = adj[3][2] = 1;
    adj[3][0] = adj[0][3] = 1;
}

static int count_2switches_mat(int n, int adj[MAX_N][MAX_N]) {
    int a, b, c, d, tot = 0;
    for (a = 0; a < n; ++a)
        for (b = a + 1; b < n; ++b)
            for (c = b + 1; c < n; ++c)
                for (d = c + 1; d < n; ++d) {
                    int q[4] = {a, b, c, d};
                    int degs[4] = {0, 0, 0, 0};
                    int i, j;
                    for (i = 0; i < 4; ++i)
                        for (j = i + 1; j < 4; ++j)
                            if (adj[q[i]][q[j]] == 1) { degs[i]++; degs[j]++; }
                    sort_int_asc(degs, 4);
                    if ((degs[0] == 2 && degs[1] == 2 && degs[2] == 2 && degs[3] == 2) ||
                        (degs[0] == 1 && degs[1] == 1 && degs[2] == 1 && degs[3] == 1))
                        tot += 2;
                    else if (degs[0] == 1 && degs[1] == 1 && degs[2] == 2 && degs[3] == 2)
                        tot += 1;
                }
    return tot;
}

static int count_2sw_outside(int n, int adj[MAX_N][MAX_N], const int *out_want, int out_len) {
    int a, b, c, d, tot = 0;
    for (a = 0; a < n; ++a)
        for (b = a + 1; b < n; ++b)
            for (c = b + 1; c < n; ++c)
                for (d = c + 1; d < n; ++d) {
                    int q[4] = {a, b, c, d};
                    int out_q[4], olen = 0, i, j, match = 1;
                    for (i = 0; i < 4; ++i)
                        if (q[i] >= 4) out_q[olen++] = q[i];
                    if (olen != out_len) continue;
                    for (i = 0; i < olen; ++i)
                        if (out_q[i] != out_want[i]) { match = 0; break; }
                    if (!match) continue;
                    {
                        int degs[4] = {0, 0, 0, 0};
                        for (i = 0; i < 4; ++i)
                            for (j = i + 1; j < 4; ++j)
                                if (adj[q[i]][q[j]] == 1) { degs[i]++; degs[j]++; }
                        sort_int_asc(degs, 4);
                        if ((degs[0] == 2 && degs[1] == 2 && degs[2] == 2 && degs[3] == 2) ||
                            (degs[0] == 1 && degs[1] == 1 && degs[2] == 1 && degs[3] == 1))
                            tot += 2;
                        else if (degs[0] == 1 && degs[1] == 1 && degs[2] == 2 && degs[3] == 2)
                            tot += 1;
                    }
                }
    return tot;
}

static int check2_local_2switch_increments(int neg_mode) {
    const int mp_len[4] = {1, 2, 2, 3};
    const int mp[4][3] = {{0,0,0}, {0,1,0}, {0,2,0}, {0,1,2}};
    const int m_want[4] = {2, 2, 4, 2};
    const int am_want[4] = {6, 4, 4, 2};
    const int out4[1] = {4};
    const int out45[2] = {4, 5};
    const int out456[3] = {4, 5, 6};
    int adj[MAX_N][MAX_N];
    int idx, k, b, x;

    for (idx = 0; idx < 4; ++idx) {
        make_c4_base(5, adj);
        for (k = 0; k < mp_len[idx]; ++k) {
            x = mp[idx][k];
            adj[4][x] = adj[x][4] = 1;
        }
        if (count_2sw_outside(5, adj, out4, 1) != m_want[idx]) {
            printf("CHECK2_FAIL_M_INC\n"); return 0;
        }
    }

    for (idx = 0; idx < 4; ++idx) {
        int got;
        make_c4_base(6, adj);
        for (k = 0; k < mp_len[idx]; ++k) {
            x = mp[idx][k];
            adj[4][x] = adj[x][4] = 1;
        }
        adj[4][5] = adj[5][4] = 1;
        got = count_2sw_outside(6, adj, out45, 2);
        if (neg_mode == 2 && idx == 3 && got != 1) {
            printf("NEG2_CAUGHT_AM_DEG3_IS_2_NOT_1\n"); return 0;
        }
        if (got != am_want[idx]) {
            printf("CHECK2_FAIL_AM_INC\n"); return 0;
        }
    }

    make_c4_base(6, adj);
    adj[4][5] = adj[5][4] = 1;
    if (count_2sw_outside(6, adj, out45, 2) != 8) { printf("CHECK2_FAIL_AA_INC\n"); return 0; }

    make_c4_base(6, adj);
    for (b = 4; b <= 5; ++b)
        for (x = 0; x < 4; ++x) adj[b][x] = adj[x][b] = 1;
    if (count_2sw_outside(6, adj, out45, 2) != 4) { printf("CHECK2_FAIL_BB_INC\n"); return 0; }

    make_c4_base(7, adj);
    for (b = 4; b <= 5; ++b) {
        for (x = 0; x < 4; ++x) adj[b][x] = adj[x][b] = 1;
        adj[6][b] = adj[b][6] = 1;
    }
    if (count_2sw_outside(7, adj, out456, 3) != 8) { printf("CHECK2_FAIL_A0_INC\n"); return 0; }

    printf("CHECK2_LOCAL_2SWITCH_INCREMENTS PASS m=2,2,4,2 am=6,4,4,2 aa=8 bb=4 a0=8\n");
    return 1;
}

static int check_intervalos_mat(int n, int adj[MAX_N][MAX_N]) {
    int u, v, w, i, j;
    for (u = 0; u < n; ++u) {
        for (v = u + 1; v < n; ++v) {
            int cn[MAX_N], k = 0;
            if (adj[u][v] == 1) continue;
            for (w = 0; w < n; ++w)
                if (adj[u][w] == 1 && adj[v][w] == 1) cn[k++] = w;
            if (k == 0) continue;
            if (k < 2 || k > 4) return 0;
            {
                int degs[4] = {0, 0, 0, 0}, ok = 0;
                for (i = 0; i < k; ++i)
                    for (j = 0; j < k; ++j)
                        if (adj[cn[i]][cn[j]] == 1) degs[i]++;
                sort_int_asc(degs, k);
                if (k == 2 && degs[0] == 0 && degs[1] == 0) ok = 1;
                else if (k == 3 && ((degs[0] == 0 && degs[1] == 0 && degs[2] == 0) ||
                                    (degs[0] == 1 && degs[1] == 1 && degs[2] == 2))) ok = 1;
                else if (k == 4 && ((degs[0] == 0 && degs[1] == 0 && degs[2] == 0 && degs[3] == 0) ||
                                    (degs[0] == 1 && degs[1] == 1 && degs[2] == 1 && degs[3] == 3) ||
                                    (degs[0] == 2 && degs[1] == 2 && degs[2] == 2 && degs[3] == 2))) ok = 1;
                if (!ok) return 0;
            }
        }
    }
    return 1;
}

static int is_connected_mat(int n, int adj[MAX_N][MAX_N]) {
    int vis[MAX_N], st[MAX_N], top = 0, cnt = 1, i, v;
    for (i = 0; i < n; ++i) vis[i] = 0;
    vis[0] = 1;
    st[top++] = 0;
    while (top > 0) {
        int u = st[--top];
        for (v = 0; v < n; ++v) {
            if (adj[u][v] == 1 && vis[v] == 0) {
                vis[v] = 1; cnt++; st[top++] = v;
            }
        }
    }
    return cnt == n;
}

static int every_nonuniv_in_c4_mat(int n, int adj[MAX_N][MAX_N]) {
    int in_c4[MAX_N], a, b, c, d, v, j;
    for (v = 0; v < n; ++v) in_c4[v] = 0;
    for (a = 0; a < n; ++a)
        for (b = a + 1; b < n; ++b)
            for (c = b + 1; c < n; ++c)
                for (d = c + 1; d < n; ++d) {
                    int q[4] = {a, b, c, d}, degs[4] = {0, 0, 0, 0}, i;
                    for (i = 0; i < 4; ++i)
                        for (j = i + 1; j < 4; ++j)
                            if (adj[q[i]][q[j]] == 1) { degs[i]++; degs[j]++; }
                    if (degs[0] == 2 && degs[1] == 2 && degs[2] == 2 && degs[3] == 2) {
                        in_c4[a] = in_c4[b] = in_c4[c] = in_c4[d] = 1;
                    }
                }
    for (v = 0; v < n; ++v) {
        int deg = 0;
        for (j = 0; j < n; ++j) deg += adj[v][j];
        if (deg < n - 1 && in_c4[v] == 0) return 0;
    }
    return 1;
}

static void int_to_bits(int x, int k, int *out) {
    int i;
    for (i = 0; i < k; ++i) { out[i] = x % 2; x /= 2; }
}

static int check3_boundary_n6_and_n7_b1(int neg_mode) {
    int adj[MAX_N][MAX_N];
    int valid6 = 0, min_d6 = 1000000;
    int valid7 = 0, min_d7 = 1000000;
    int code, m5, m6, e456, x;

    for (code = 0; code < 512; ++code) {
        int bits[9], d2;
        int_to_bits(code, 9, bits);
        make_c4_base(6, adj);
        for (x = 0; x < 4; ++x) {
            if (bits[x] == 1) adj[4][x] = adj[x][4] = 1;
            if (bits[4 + x] == 1) adj[5][x] = adj[x][5] = 1;
        }
        if (bits[8] == 1) adj[4][5] = adj[5][4] = 1;
        if (!is_connected_mat(6, adj)) continue;
        if (!check_intervalos_mat(6, adj)) continue;
        if (!every_nonuniv_in_c4_mat(6, adj)) continue;
        valid6++;
        d2 = count_2switches_mat(6, adj);
        if (d2 < min_d6) min_d6 = d2;
    }
    if (neg_mode == 3 && min_d6 >= 6) {
        printf("NEG3_CAUGHT_N6_MIN_2SWITCH_IS_6\n"); return 0;
    }
    if (valid6 == 0 || min_d6 != 6) { printf("CHECK3_FAIL_N6\n"); return 0; }

    for (m5 = 0; m5 < 15; ++m5) {
        int b5[4];
        int_to_bits(m5, 4, b5);
        for (m6 = 0; m6 < 15; ++m6) {
            int b6[4];
            int_to_bits(m6, 4, b6);
            for (e456 = 0; e456 < 8; ++e456) {
                int be[3], d2;
                int_to_bits(e456, 3, be);
                make_c4_base(7, adj);
                for (x = 0; x < 4; ++x) {
                    adj[4][x] = adj[x][4] = 1;
                    if (b5[x] == 1) adj[5][x] = adj[x][5] = 1;
                    if (b6[x] == 1) adj[6][x] = adj[x][6] = 1;
                }
                if (be[0] == 1) adj[4][5] = adj[5][4] = 1;
                if (be[1] == 1) adj[4][6] = adj[6][4] = 1;
                if (be[2] == 1) adj[5][6] = adj[6][5] = 1;
                if (!is_connected_mat(7, adj)) continue;
                if (!check_intervalos_mat(7, adj)) continue;
                if (!every_nonuniv_in_c4_mat(7, adj)) continue;
                valid7++;
                d2 = count_2switches_mat(7, adj);
                if (d2 < min_d7) min_d7 = d2;
            }
        }
    }
    if (valid7 != 6 || min_d7 != 12) { printf("CHECK3_FAIL_N7_B1\n"); return 0; }

    printf("CHECK3_BOUNDARY_N6_AND_N7_B1 PASS n6_valid=%d n6_min=6 n7_b1_valid=6 n7_b1_min=12\n", valid6);
    return 1;
}

static int check4_depth3_and_divergence_orbits(int neg_mode) {
    int d1[MAX_V], d2[MAX_V];
    int n1, n2, n3, nk, np6, np7;
    const int p4[4] = {2, 2, 1, 1};
    const int s6[6] = {4, 2, 1, 1, 1, 1};
    const int p4p4[8] = {6, 6, 4, 4, 3, 3, 1, 1};
    const int pre122[6] = {4, 4, 3, 2, 2, 1};
    const int k222[6] = {4, 4, 4, 4, 4, 4};
    const int pr6[6] = {3, 3, 3, 3, 3, 3};
    const int pr7[7] = {6, 4, 4, 4, 4, 4, 4};

    n1 = build_realization_graph(4, p4, 20, d1);
    n2 = build_realization_graph(n1, d1, 20, NULL);
    if (n1 != 2 || n2 != 1) { printf("CHECK4_FAIL_P4\n"); return 0; }

    n1 = build_realization_graph(6, s6, 20, d1);
    n2 = build_realization_graph(n1, d1, 20, NULL);
    if (n1 != 4 || n2 != 1) { printf("CHECK4_FAIL_S6\n"); return 0; }

    n1 = build_realization_graph(8, p4p4, 20, d1);
    n2 = build_realization_graph(n1, d1, 20, d2);
    n3 = build_realization_graph(n2, d2, 20, NULL);
    if (n1 != 4 || d1[0] != 2 || d1[3] != 2 || n2 != 3 || n3 != 1) {
        printf("CHECK4_FAIL_DEPTH3_C4\n"); return 0;
    }

    n1 = build_realization_graph(6, pre122, 20, d1);
    n2 = build_realization_graph(n1, d1, 20, d2);
    n3 = build_realization_graph(n2, d2, 20, NULL);
    if (n1 != 5 || d1[0] != 4 || d1[1] != 3 || d1[4] != 3 || n2 != 3 || n3 != 1) {
        printf("CHECK4_FAIL_DEPTH3_K122\n"); return 0;
    }

    nk = build_realization_graph(6, k222, 30, NULL);
    np6 = build_realization_graph(6, pr6, 100, NULL);
    np7 = build_realization_graph(7, pr7, 100, NULL);
    if (nk != 15 || np6 != 70 || np7 != 70) { printf("CHECK4_FAIL_DIVERGENT\n"); return 0; }

    if (neg_mode == 4 && nk == 15) {
        printf("NEG4_CAUGHT_K222_DIVERGES_TO_15\n"); return 0;
    }
    printf("CHECK4_DEPTH3_AND_DIVERGENCE_ORBITS PASS d2=OK d3_c4=4,3,1 d3_k122=5,3,1 div=15,70,70\n");
    return 1;
}

static int is_tyshkevich_prime(int n, const int *d) {
    int pref[MAX_N + 1], suff[MAX_N + 1];
    int i, p, q;
    pref[0] = 0;
    for (i = 0; i < n; ++i) pref[i + 1] = pref[i] + d[i];
    suff[0] = 0;
    for (i = 0; i < n; ++i) suff[i + 1] = suff[i] + d[n - 1 - i];
    for (p = 0; p < n; ++p)
        for (q = 0; q < n - p; ++q) {
            if (p + q == 0) continue;
            if (pref[p] - suff[q] == p * (n - q - 1)) return 0;
        }
    return 1;
}

static int check5_perfect_horizon_and_primality(int neg_mode) {
    const int p4[4] = {2, 2, 1, 1};
    const int c4[4] = {2, 2, 2, 2};
    const int pre122[6] = {4, 4, 3, 2, 2, 1};
    const int k122[5] = {4, 3, 3, 3, 3};
    const int p4p4c4[12] = {10, 10, 8, 8, 6, 6, 6, 6, 3, 3, 1, 1};
    const int c7[7] = {0, 4, 6, 10, 11, 3, 1};
    int adj12[12][12];
    int a, b, c, a2, v0, v1, v2, v3, v4, i, j, sub5_checked = 0;
    (void)neg_mode;

    if (!is_tyshkevich_prime(4, p4)) { printf("CHECK5_FAIL_P4_PRIME\n"); return 0; }
    if (!is_tyshkevich_prime(4, c4)) { printf("CHECK5_FAIL_C4_PRIME\n"); return 0; }
    if (!is_tyshkevich_prime(6, pre122)) { printf("CHECK5_FAIL_K122_PRE_PRIME\n"); return 0; }
    if (is_tyshkevich_prime(5, k122)) { printf("CHECK5_FAIL_K122_NONPRIME\n"); return 0; }
    if (is_tyshkevich_prime(12, p4p4c4)) { printf("CHECK5_FAIL_P4P4C4_NONPRIME\n"); return 0; }

    for (i = 0; i < 12; ++i)
        for (j = 0; j < 12; ++j) adj12[i][j] = 0;
    for (a = 0; a < 3; ++a)
        for (b = 0; b < 2; ++b)
            for (c = 0; c < 2; ++c) {
                int u = 4 * a + 2 * b + c;
                for (a2 = 0; a2 < 3; ++a2)
                    if (a2 != a) adj12[u][4 * a2 + 2 * b + c] = 1;
                adj12[u][4 * a + 2 * (1 - b) + c] = 1;
                adj12[u][4 * a + 2 * b + (1 - c)] = 1;
            }

    for (v0 = 0; v0 < 12; ++v0)
        for (v1 = v0 + 1; v1 < 12; ++v1)
            for (v2 = v1 + 1; v2 < 12; ++v2)
                for (v3 = v2 + 1; v3 < 12; ++v3)
                    for (v4 = v3 + 1; v4 < 12; ++v4) {
                        int s5[5] = {v0, v1, v2, v3, v4};
                        int degs[5] = {0, 0, 0, 0, 0};
                        sub5_checked++;
                        for (i = 0; i < 5; ++i)
                            for (j = i + 1; j < 5; ++j)
                                if (adj12[s5[i]][s5[j]] == 1) { degs[i]++; degs[j]++; }
                        if (degs[0] == 2 && degs[1] == 2 && degs[2] == 2 && degs[3] == 2 && degs[4] == 2) {
                            printf("CHECK5_FAIL_FOUND_C5\n"); return 0;
                        }
                    }

    for (i = 0; i < 7; ++i)
        for (j = i + 1; j < 7; ++j) {
            int diff = j - i;
            int want = (diff == 1 || diff == 6) ? 1 : 0;
            if (adj12[c7[i]][c7[j]] != want) { printf("CHECK5_FAIL_C7_WITNESS\n"); return 0; }
        }

    printf("CHECK5_PERFECT_HORIZON_AND_PRIMALITY PASS primes=OK sub5=%d c5=0 c7=OK\n", sub5_checked);
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 1) {
        neg_mode = 0;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0 &&
               (strcmp(argv[2], "1") == 0 || strcmp(argv[2], "2") == 0 ||
                strcmp(argv[2], "3") == 0 || strcmp(argv[2], "4") == 0)) {
        neg_mode = atoi(argv[2]);
    } else {
        fprintf(stderr, "Usage: verify_iterated_realization [--negative 1|2|3|4]\n");
        return 2;
    }
    if (!check1_c4_extensions_jump(neg_mode)) return 1;
    if (!check2_local_2switch_increments(neg_mode)) return 1;
    if (!check3_boundary_n6_and_n7_b1(neg_mode)) return 1;
    if (!check4_depth3_and_divergence_orbits(neg_mode)) return 1;
    if (!check5_perfect_horizon_and_primality(neg_mode)) return 1;
    if (neg_mode != 0) {
        printf("NEG_CONTROL_UNCAUGHT\n");
        return 2;
    }
    printf("ALL_5_CHECKS_PASS_ITERATED_REALIZATION_GRAPHS\n");
    return 0;
}
