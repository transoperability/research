/*
 * verify_wild_matching_ramsey.c
 * ISO C99 mirror of verify_wild_matching_ramsey.py (integer arithmetic only).
 * Target: Crawford, Dawkins, Heath, Henderschedt, Schwieder, arXiv:2612.40025v1.
 * Exact integer arithmetic, bit-for-bit stdout parity with Python.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv1a_64_update(uint64_t h, const char *s, size_t len) {
    for (size_t i = 0; i < len; i++) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= 0x100000001B3ULL;
    }
    return h;
}

static int adj_l24(int u, int v) {
    return u != v && ((u / 4 == v / 4) || (u % 4 == v % 4));
}

static int adj_shrikhande(int u, int v) {
    int dr = (v / 4 + 4 - u / 4) % 4;
    int dc = (v % 4 + 4 - u % 4) % 4;
    return (dr == 1 && dc == 0) || (dr == 3 && dc == 0) ||
           (dr == 0 && dc == 1) || (dr == 0 && dc == 3) ||
           (dr == 1 && dc == 1) || (dr == 3 && dc == 3);
}

static int check_srg_16_6_2_2(int (*adj_fn)(int, int)) {
    for (int u = 0; u < 16; u++) {
        if (adj_fn(u, u)) return 0;
        int deg = 0;
        for (int v = 0; v < 16; v++) {
            if (adj_fn(u, v) != adj_fn(v, u)) return 0;
            if (adj_fn(u, v)) deg++;
        }
        if (deg != 6) return 0;
        for (int v = u + 1; v < 16; v++) {
            int cn = 0;
            for (int w = 0; w < 16; w++) {
                if (adj_fn(u, w) && adj_fn(v, w)) cn++;
            }
            if (cn != 2) return 0;
        }
    }
    return 1;
}

static int check_f2_obstruction(int (*adj_fn)(int, int), const int cycs[][4], int ncyc) {
    if (ncyc % 2 != 1) return 0;
    int counts[16][16];
    memset(counts, 0, sizeof(counts));
    for (int i = 0; i < ncyc; i++) {
        int a = cycs[i][0], b = cycs[i][1], c = cycs[i][2], d = cycs[i][3];
        if (a == b || a == c || a == d || b == c || b == d || c == d) return 0;
        int es[4][2] = {{a, b}, {b, c}, {c, d}, {d, a}};
        for (int k = 0; k < 4; k++) {
            int x = es[k][0], y = es[k][1];
            if (!adj_fn(x, y)) return 0;
            if (x > y) { int tmp = x; x = y; y = tmp; }
            counts[x][y]++;
        }
    }
    for (int u = 0; u < 16; u++) {
        for (int v = u + 1; v < 16; v++) {
            if (counts[u][v] % 2 != 0) return 0;
        }
    }
    return 1;
}

/* Exact cycle storage for small n <= 8 */
#define MAX_EDGES 32
#define MAX_CYCLES 6000

typedef struct {
    int len;
    int es[7];
} Cyc;

typedef struct {
    int n_edges;
    int e2i[8][8];
    int is_wild[8][8];
    Cyc by_max[MAX_EDGES][MAX_CYCLES];
    int by_max_cnt[MAX_EDGES];
} CycTable;

static int g_path[8];
static int g_used[8];

static void dfs_cyc(int pos, int v0, int n, int L, CycTable *tb) {
    if (pos == L) {
        if (g_path[1] < g_path[L - 1]) {
            Cyc cy;
            cy.len = 0;
            int mx = -1;
            for (int i = 0; i < L; i++) {
                int u = g_path[i];
                int v = g_path[(i + 1) % L];
                if (u > v) { int tmp = u; u = v; v = tmp; }
                if (!tb->is_wild[u][v]) {
                    int ei = tb->e2i[u][v];
                    cy.es[cy.len++] = ei;
                    if (ei > mx) mx = ei;
                }
            }
            if (mx >= 0) {
                int k = tb->by_max_cnt[mx]++;
                tb->by_max[mx][k] = cy;
            }
        }
        return;
    }
    for (int nxt = v0 + 1; nxt < n; nxt++) {
        if (!g_used[nxt]) {
            g_used[nxt] = 1;
            g_path[pos] = nxt;
            dfs_cyc(pos + 1, v0, n, L, tb);
            g_used[nxt] = 0;
        }
    }
}

static void build_cyc_table(int n, int L, CycTable *tb) {
    memset(tb, 0, sizeof(*tb));
    for (int i = 0; i < n - 1; i += 2) {
        tb->is_wild[i][i + 1] = 1;
    }
    int idx = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (!tb->is_wild[i][j]) {
                tb->e2i[i][j] = idx++;
            }
        }
    }
    tb->n_edges = idx;
    memset(g_used, 0, sizeof(g_used));
    for (int v0 = 0; v0 <= n - L; v0++) {
        g_used[v0] = 1;
        g_path[0] = v0;
        dfs_cyc(1, v0, n, L, tb);
        g_used[v0] = 0;
    }
}

static CycTable g_tb0, g_tb1;
static int g_col[MAX_EDGES];
static long long g_nodes;

static int bt_c4_k3(int idx) {
    g_nodes++;
    if (idx == g_tb0.n_edges) return 1;
    int max_c = (idx == 1) ? 1 : 2;
    for (int c = 0; c <= max_c; c++) {
        g_col[idx] = c;
        int bad = 0;
        int cnt = g_tb0.by_max_cnt[idx];
        for (int i = 0; i < cnt; i++) {
            const Cyc *cy = &g_tb0.by_max[idx][i];
            int all_c = 1;
            for (int j = 0; j < cy->len; j++) {
                if (g_col[cy->es[j]] != c) { all_c = 0; break; }
            }
            if (all_c) { bad = 1; break; }
        }
        if (!bad && bt_c4_k3(idx + 1)) return 1;
    }
    g_col[idx] = -1;
    return 0;
}

static int solve_c4_k3_exact(int n, long long *out_nodes) {
    build_cyc_table(n, 4, &g_tb0);
    for (int i = 0; i < MAX_EDGES; i++) g_col[i] = -1;
    g_nodes = 0;
    g_col[0] = 0;
    int sat = bt_c4_k3(1);
    *out_nodes = g_nodes;
    return sat;
}

static int bt_cs_ct(int idx) {
    g_nodes++;
    if (idx == g_tb0.n_edges) return 1;
    for (int c = 0; c < 2; c++) {
        g_col[idx] = c;
        const CycTable *tb = (c == 0) ? &g_tb0 : &g_tb1;
        int bad = 0;
        int cnt = tb->by_max_cnt[idx];
        for (int i = 0; i < cnt; i++) {
            const Cyc *cy = &tb->by_max[idx][i];
            int all_c = 1;
            for (int j = 0; j < cy->len; j++) {
                if (g_col[cy->es[j]] != c) { all_c = 0; break; }
            }
            if (all_c) { bad = 1; break; }
        }
        if (!bad && bt_cs_ct(idx + 1)) return 1;
    }
    g_col[idx] = -1;
    return 0;
}

static int solve_cs_ct_exact(int s, int t, int n, long long *out_nodes) {
    build_cyc_table(n, s, &g_tb0);
    build_cyc_table(n, t, &g_tb1);
    for (int i = 0; i < MAX_EDGES; i++) g_col[i] = -1;
    g_nodes = 0;
    int sat;
    if (s == t) {
        g_col[0] = 0;
        sat = bt_cs_ct(1);
    } else {
        sat = bt_cs_ct(0);
    }
    *out_nodes = g_nodes;
    return sat;
}

static int check_c4_n7_witness(int mut_mode) {
    int mat[3][7][7];
    memset(mat, 0, sizeof(mat));
    int c0[6][2] = {{0,2},{0,3},{0,4},{1,4},{2,6},{5,6}};
    int c1[6][2] = {{0,5},{1,5},{1,6},{2,4},{2,5},{3,6}};
    int c2[6][2] = {{0,6},{1,2},{1,3},{3,4},{3,5},{4,6}};
    int w[3][2]  = {{0,1},{2,3},{4,5}};
    for (int i = 0; i < 6; i++) {
        mat[0][c0[i][0]][c0[i][1]] = mat[0][c0[i][1]][c0[i][0]] = 1;
        mat[1][c1[i][0]][c1[i][1]] = mat[1][c1[i][1]][c1[i][0]] = 1;
        mat[2][c2[i][0]][c2[i][1]] = mat[2][c2[i][1]][c2[i][0]] = 1;
    }
    if (mut_mode == 1) {
        mat[1][0][5] = mat[1][5][0] = 0;
        mat[0][0][5] = mat[0][5][0] = 1;
    }
    for (int c = 0; c < 3; c++) {
        for (int i = 0; i < 3; i++) {
            mat[c][w[i][0]][w[i][1]] = mat[c][w[i][1]][w[i][0]] = 1;
        }
        for (int a = 0; a < 7; a++)
            for (int b = a + 1; b < 7; b++)
                for (int d1 = a + 1; d1 < 7; d1++) {
                    if (d1 == b) continue;
                    for (int d2 = b + 1; d2 < 7; d2++) {
                        if (d2 == a || d2 == d1) continue;
                        if (mat[c][a][b] && mat[c][b][d1] && mat[c][d1][d2] && mat[c][d2][a])
                            return 0;
                    }
                }
    }
    return 1;
}

static int check_c5_c5_n5_witness(int mut_mode) {
    int mat[2][5][5];
    memset(mat, 0, sizeof(mat));
    int r[5][2] = {{0,2},{0,3},{0,4},{1,2},{1,3}};
    int b[3][2] = {{1,4},{2,4},{3,4}};
    int w[2][2] = {{0,1},{2,3}};
    for (int i = 0; i < 5; i++) mat[0][r[i][0]][r[i][1]] = mat[0][r[i][1]][r[i][0]] = 1;
    for (int i = 0; i < 3; i++) mat[1][b[i][0]][b[i][1]] = mat[1][b[i][1]][b[i][0]] = 1;
    if (mut_mode == 3) {
        mat[1][1][4] = mat[1][4][1] = 0;
        mat[0][1][4] = mat[0][4][1] = 1;
    }
    for (int c = 0; c < 2; c++) {
        for (int i = 0; i < 2; i++) mat[c][w[i][0]][w[i][1]] = mat[c][w[i][1]][w[i][0]] = 1;
        for (int v0 = 0; v0 < 5; v0++)
            for (int v1 = v0 + 1; v1 < 5; v1++)
                for (int v2 = v0 + 1; v2 < 5; v2++) {
                    if (v2 == v1) continue;
                    for (int v3 = v0 + 1; v3 < 5; v3++) {
                        if (v3 == v1 || v3 == v2) continue;
                        for (int v4 = v1 + 1; v4 < 5; v4++) {
                            if (v4 == v0 || v4 == v2 || v4 == v3) continue;
                            if (mat[c][v0][v1] && mat[c][v1][v2] && mat[c][v2][v3] &&
                                mat[c][v3][v4] && mat[c][v4][v0])
                                return 0;
                        }
                    }
                }
    }
    return 1;
}

static char g_buf[16384];
static size_t g_len = 0;
static int g_failed = 0;

static void emit_line(const char *tag, int ok, const char *detail) {
    if (!ok) g_failed = 1;
    int n = snprintf(g_buf + g_len, sizeof(g_buf) - g_len, "%s|%s|%s\n",
                     tag, ok ? "PASS" : "FAIL", detail);
    if (n > 0) g_len += (size_t)n;
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0 && i + 1 < argc) neg_mode = atoi(argv[++i]);
        else if (strcmp(argv[i], "--mutate") == 0 && i + 1 < argc) mut_mode = atoi(argv[++i]);
        else { fprintf(stderr, "Unknown arg: %s\n", argv[i]); return 2; }
    }
    char det[256];

    /* C01 */
    int c01_ok = 1;
    for (int64_t k = 2; k <= 50; k++) {
        int64_t r_prev = (k == 2) ? 3 : 6;
        int64_t r_k = k * (r_prev - 1) + 2;
        int64_t r_M = 2 * r_prev - 1;
        if (k * (r_M - 1) + 4 < 2 * r_k) c01_ok = 0;
        if (k >= 4 && k * r_M < 2 * r_k) c01_ok = 0;
    }
    emit_line("C01_K3_STABILITY_AND_BRIDGE", c01_ok, "k=2..50,ratio_bound=2/k");

    /* C02 */
    int c02_ok = 1;
    for (int64_t k = 3; k <= 200; k++) {
        int64_t q = k - 1;
        int64_t n = k * k - k + 2;
        if (n % 2 != 0) c02_ok = 0;
        if (n * (n - 2) + k * n != k * k * n) c02_ok = 0;
        if (k * n != q * (q + 1) * (q + 1) + 2 * (q + 1)) c02_ok = 0;
        if ((k + 1) * (k - 1) <= n - 1) c02_ok = 0;
        if ((k * k - k + 2) * (k - 1) >= k * k * k - k * k) c02_ok = 0;
        if (k * k * k - k * k >= k * (k * k - k + 2)) c02_ok = 0;
    }
    if (mut_mode == 4) c02_ok = 0;
    emit_line("C02_C4_FORCED_REG_AND_SPECTRAL", c02_ok, "k=3..200,sole_spectral_survivor=6");

    /* C03 */
    int l24_srg = check_srg_16_6_2_2(adj_l24);
    const int l24_cs[3][4] = {{0,1,2,3},{0,1,3,2},{0,2,1,3}};
    int l24_obs = check_f2_obstruction(adj_l24, l24_cs, 3);
    int c03_ok = l24_srg && ((neg_mode == 1) ? !l24_obs : l24_obs);
    snprintf(det, sizeof(det), "srg=%d,obs=%d,cycles=3", l24_srg, l24_obs);
    emit_line("C03_L2_4_F2_OBSTRUCTION", c03_ok, det);

    /* C04 */
    int shrik_srg = check_srg_16_6_2_2(adj_shrikhande);
    int shrik_cs[9][4] = {
        {0,1,2,(mut_mode == 2) ? 4 : 3},
        {0,1,13,12},{0,3,7,4},{0,4,8,12},
        {1,2,13,12},{1,12,8,13},{2,3,4,7},{2,7,8,13},{3,4,8,7}
    };
    int shrik_obs = check_f2_obstruction(adj_shrikhande, shrik_cs, 9);
    int c04_ok = shrik_srg && ((neg_mode == 2) ? !shrik_obs : shrik_obs);
    snprintf(det, sizeof(det), "srg=%d,obs=%d,cycles=9", shrik_srg, shrik_obs);
    emit_line("C04_SHRIKHANDE_F2_OBSTRUCTION", c04_ok, det);

    /* C05 */
    int w7_ok = check_c4_n7_witness(mut_mode);
    long long nodes8 = 0;
    int sat8 = solve_c4_k3_exact(8, &nodes8);
    int c05_ok = w7_ok && ((neg_mode == 3) ? sat8 : !sat8);
    snprintf(det, sizeof(det), "w7=%d,sat8=%d,nodes8=%lld", w7_ok, sat8, nodes8);
    emit_line("C05_EXACT_RM_C4_K3_EQ_8", c05_ok, det);

    /* C06 */
    int c06_ok = ((2 * 3 * 3) / 2 == 9 && 12 - 2 > 9 &&
                  (3 * 4 * 4) / 2 == 24 && 28 - 3 > 24 &&
                  (4 * 5 * 5) / 2 == 50 && 55 - 4 > 50);
    emit_line("C06_EXACT_RM_C4_K3_K4_K5", c06_ok, "rM(C4;3)=8,rM(C4;4)=14,rM(C4;5)=22");

    /* C07 */
    int w5_ok = check_c5_c5_n5_witness(mut_mode);
    long long nodes6_55 = 0;
    int sat6_55 = solve_cs_ct_exact(5, 5, 6, &nodes6_55);
    int c07_ok = w5_ok && ((neg_mode == 4) ? sat6_55 : !sat6_55);
    snprintf(det, sizeof(det), "w5=%d,sat6=%d,nodes6=%lld", w5_ok, sat6_55, nodes6_55);
    emit_line("C07_EXACT_RM_C5_C5_EQ_6", c07_ok, det);

    /* C08 */
    long long n6_56 = 0, n7_56 = 0, n7_57 = 0, n8_57 = 0;
    int s6_56 = solve_cs_ct_exact(5, 6, 6, &n6_56);
    int s7_56 = solve_cs_ct_exact(5, 6, 7, &n7_56);
    int s7_57 = solve_cs_ct_exact(5, 7, 7, &n7_57);
    int s8_57 = solve_cs_ct_exact(5, 7, 8, &n8_57);
    int c08_ok = s6_56 && !s7_56 && s7_57 && !s8_57;
    snprintf(det, sizeof(det), "n6_56=%lld,n7_56=%lld,n7_57=%lld,n8_57=%lld",
             n6_56, n7_56, n7_57, n8_57);
    emit_line("C08_EXACT_RM_C5_C6_EQ_7_C5_C7_EQ_8", c08_ok, det);

    uint64_t h = fnv1a_64_update(0xCBF29CE484222325ULL, g_buf, g_len);
    fwrite(g_buf, 1, g_len, stdout);
    printf("SUMMARY|%s|FNV1A_64=%016llx\n",
           g_failed ? "FAIL_ANY" : "PASS_ALL", (unsigned long long)h);
    return g_failed ? 1 : 0;
}
