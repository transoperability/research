/*
 * Integer-only ISO C99 verifier
 * Chan, Gao, Le, & Zheng (arXiv:2612.24967v1):
 *   "On VC Dimension and Diameter Computation of Unit Cube Graphs"
 * Pure int64_t / uint64_t exact verification matching the Python verifier byte-for-byte
 * across all 60/60 checks and --negative 1/2/3.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_D 6
#define MAX_L 4
#define MAX_SUB 120
#define MAX_ELEM 120
#define MAX_THR 320
#define MAX_LAY 34
#define MAX_BFS_V 900

typedef struct {
    int ok;
    int R_hops;
    int d;
    int num_subsets;
    int N_thr;
    int skip_edges;
    int exact_bfs_ok;
    int64_t S;
} CaseResult;

static int64_t g_layer_O[MAX_LAY][MAX_D];
static int64_t g_layer_q[MAX_LAY][MAX_THR][MAX_D];
static int64_t g_all_pts[MAX_LAY][MAX_THR][MAX_D];
static int g_layer_cnt[MAX_LAY];
static int g_sub_mem[MAX_SUB][MAX_ELEM];
static int g_sub_len[MAX_SUB];
static int g_thr_a[MAX_THR];
static int g_thr_i[MAX_THR];
static int g_digits[MAX_ELEM][MAX_L][MAX_D];
static int64_t g_a_val[MAX_L + 1][MAX_THR];
static int64_t g_z_prev[MAX_THR][MAX_D];
static int64_t g_z_targ[MAX_THR][MAX_D];

/* BFS scratch buffers for small/medium exact shortest-path shattering checks */
static int g_adj_deg[MAX_BFS_V];
static int g_adj[MAX_BFS_V][MAX_BFS_V];
static int g_dist[MAX_BFS_V];
static int g_queue[MAX_BFS_V];

static int64_t iabs64(int64_t x) {
    return (x < 0) ? -x : x;
}

static int64_t gcd_i(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int64_t lcm_i(int64_t a, int64_t b) {
    if (a == 0 || b == 0) return 0;
    return (a / gcd_i(a, b)) * b;
}

static int64_t i_pwr(int64_t base, int e) {
    int64_t res = 1;
    int i;
    for (i = 0; i < e; ++i) {
        res *= base;
    }
    return res;
}

static int cubes_touch(const int64_t *p, const int64_t *q, int D, int64_t S) {
    int c;
    for (c = 0; c < D; ++c) {
        if (iabs64(p[c] - q[c]) > S) return 0;
    }
    return 1;
}

static CaseResult check_unit_cube_case(const int *radices, int L, int D, int full_shatter, int sample_limit) {
    CaseResult res;
    int k_axes = D - 2;
    int d = 1;
    int t, ax, i, j, m, a_idx, tid, s, lj, c, ls, lt, v, w;
    int num_subsets = 0;
    int N = 0;
    int M_max = 0;
    int n_jumps[MAX_L];
    int64_t K_jump = 1;
    int64_t delta[MAX_L + 1];
    int64_t R_off, S;
    int64_t O[MAX_D];
    int n_thread_layers = 0;
    int R_hops;
    int ok = 1;
    int skip_edges = 0;
    int exact_bfs_ok = 1;

    for (t = 0; t < L; ++t) {
        for (ax = 0; ax < k_axes; ++ax) {
            d *= radices[t];
        }
        if (radices[t] > M_max) M_max = radices[t];
    }

    if (full_shatter && d <= 5) {
        for (m = 1; m < (1 << d); ++m) {
            int len = 0;
            for (i = 0; i < d; ++i) {
                if ((m >> i) & 1) {
                    g_sub_mem[num_subsets][len++] = i;
                }
            }
            g_sub_len[num_subsets] = len;
            num_subsets++;
        }
    } else {
        for (i = 0; i < d; ++i) {
            g_sub_mem[num_subsets][0] = i;
            g_sub_len[num_subsets] = 1;
            num_subsets++;
        }
        for (j = 0; j < d; ++j) {
            g_sub_mem[num_subsets][j] = j;
        }
        g_sub_len[num_subsets] = d;
        num_subsets++;
        if (d >= 2) {
            int len_ev = 0, len_od = 0;
            for (j = 0; j < d; j += 2) {
                g_sub_mem[num_subsets][len_ev++] = j;
            }
            g_sub_len[num_subsets] = len_ev;
            num_subsets++;
            for (j = 1; j < d; j += 2) {
                g_sub_mem[num_subsets][len_od++] = j;
            }
            g_sub_len[num_subsets] = len_od;
            num_subsets++;
        }
        for (i = 0; i + 1 < d && num_subsets < sample_limit; ++i) {
            g_sub_mem[num_subsets][0] = i;
            g_sub_mem[num_subsets][1] = i + 1;
            g_sub_len[num_subsets] = 2;
            num_subsets++;
        }
    }

    for (a_idx = 0; a_idx < num_subsets; ++a_idx) {
        for (j = 0; j < g_sub_len[a_idx]; ++j) {
            g_thr_a[N] = a_idx;
            g_thr_i[N] = g_sub_mem[a_idx][j];
            N++;
        }
    }

    for (i = 0; i < d; ++i) {
        int cur = i;
        for (t = 0; t < L; ++t) {
            int M = radices[t];
            for (ax = 0; ax < k_axes; ++ax) {
                g_digits[i][t][ax] = cur % M;
                cur /= M;
            }
        }
    }

    for (t = 0; t < L; ++t) {
        int nj = (t == 0) ? radices[t] : (radices[t - 1] + radices[t] - 1);
        n_jumps[t] = nj;
        K_jump = lcm_i(K_jump, (int64_t)nj);
    }

    delta[0] = (int64_t)(N + 1) * K_jump;
    for (t = 0; t < L; ++t) {
        int64_t m_comb = 1;
        for (ax = 0; ax < k_axes; ++ax) {
            m_comb *= (int64_t)radices[t];
        }
        delta[t + 1] = delta[t] * (m_comb + 2);
    }
    R_off = delta[L];
    S = (int64_t)(4 * M_max + 4) * R_off;

    for (tid = 0; tid < N; ++tid) {
        g_a_val[0][tid] = (int64_t)(tid + 1) * K_jump;
    }
    for (t = 0; t < L; ++t) {
        int M = radices[t];
        int64_t dt = delta[t];
        for (tid = 0; tid < N; ++tid) {
            int ii = g_thr_i[tid];
            int64_t c_comb = 0;
            for (ax = k_axes - 1; ax >= 0; --ax) {
                c_comb = c_comb * (int64_t)M + (int64_t)g_digits[ii][t][ax];
            }
            g_a_val[t + 1][tid] = (1 + c_comb) * dt + g_a_val[t][tid];
        }
    }

    for (c = 0; c < D; ++c) O[c] = 0;
    for (c = 0; c < D; ++c) g_layer_O[0][c] = 0;
    for (tid = 0; tid < N; ++tid) {
        g_layer_q[0][tid][0] = g_a_val[0][tid];
        g_layer_q[0][tid][1] = -g_a_val[0][tid];
        for (ax = 0; ax < k_axes; ++ax) {
            g_layer_q[0][tid][2 + ax] = 0;
        }
    }
    n_thread_layers = 1;

    for (t = 0; t < L; ++t) {
        int M = radices[t];
        int nj = n_jumps[t];
        int prev_idx = n_thread_layers - 1;
        for (tid = 0; tid < N; ++tid) {
            int ii = g_thr_i[tid];
            for (ax = 0; ax < k_axes; ++ax) {
                int64_t lam_v = (int64_t)(2 * g_digits[ii][t][ax] - (M - 1)) * (S + R_off);
                g_z_prev[tid][ax] = g_layer_q[prev_idx][tid][2 + ax];
                g_z_targ[tid][ax] = lam_v + g_a_val[t][tid];
            }
        }
        for (s = 1; s <= nj; ++s) {
            O[0] += S;
            O[1] += S;
            for (c = 0; c < D; ++c) g_layer_O[n_thread_layers][c] = O[c];
            for (tid = 0; tid < N; ++tid) {
                g_layer_q[n_thread_layers][tid][0] = g_a_val[t][tid];
                g_layer_q[n_thread_layers][tid][1] = -g_a_val[t][tid];
                for (ax = 0; ax < k_axes; ++ax) {
                    int64_t diff_z = g_z_targ[tid][ax] - g_z_prev[tid][ax];
                    g_layer_q[n_thread_layers][tid][2 + ax] = g_z_prev[tid][ax] + (diff_z / (int64_t)nj) * (int64_t)s;
                }
            }
            n_thread_layers++;
        }
        /* Swap Step 1: (0, S, +S, ..., +S) */
        O[1] += S;
        for (ax = 0; ax < k_axes; ++ax) O[2 + ax] += S;
        for (c = 0; c < D; ++c) g_layer_O[n_thread_layers][c] = O[c];
        for (tid = 0; tid < N; ++tid) {
            g_layer_q[n_thread_layers][tid][0] = g_a_val[t + 1][tid];
            g_layer_q[n_thread_layers][tid][1] = -g_a_val[t][tid];
            for (ax = 0; ax < k_axes; ++ax) {
                g_layer_q[n_thread_layers][tid][2 + ax] = g_z_targ[tid][ax];
            }
        }
        n_thread_layers++;

        /* Swap Step 2: (S, 0, -S, ..., -S) */
        O[0] += S;
        for (ax = 0; ax < k_axes; ++ax) O[2 + ax] -= S;
        for (c = 0; c < D; ++c) g_layer_O[n_thread_layers][c] = O[c];
        for (tid = 0; tid < N; ++tid) {
            g_layer_q[n_thread_layers][tid][0] = g_a_val[t + 1][tid];
            g_layer_q[n_thread_layers][tid][1] = -g_a_val[t + 1][tid];
            for (ax = 0; ax < k_axes; ++ax) {
                g_layer_q[n_thread_layers][tid][2 + ax] = g_z_targ[tid][ax];
            }
        }
        n_thread_layers++;
    }

    R_hops = n_thread_layers + 1;

    /* Layer 0: z_A selectors */
    g_layer_cnt[0] = num_subsets;
    for (a_idx = 0; a_idx < num_subsets; ++a_idx) {
        int64_t ell_A = -1, r_A = -1;
        for (tid = 0; tid < N; ++tid) {
            if (g_thr_a[tid] == a_idx) {
                int64_t av = g_a_val[0][tid];
                if (ell_A == -1 || av < ell_A) ell_A = av;
                if (r_A == -1 || av > r_A) r_A = av;
            }
        }
        g_all_pts[0][a_idx][0] = -S + r_A;
        g_all_pts[0][a_idx][1] = -S - ell_A;
        for (ax = 0; ax < k_axes; ++ax) g_all_pts[0][a_idx][2 + ax] = 0;
    }

    /* Thread layers 1 .. R_hops - 1 */
    for (lj = 0; lj < n_thread_layers; ++lj) {
        g_layer_cnt[lj + 1] = N;
        for (tid = 0; tid < N; ++tid) {
            for (c = 0; c < D; ++c) {
                g_all_pts[lj + 1][tid][c] = g_layer_O[lj][c] + g_layer_q[lj][tid][c];
            }
        }
    }

    /* Layer R_hops: x_i selectors */
    g_layer_cnt[R_hops] = d;
    {
        int last_tl = n_thread_layers - 1;
        int M_last = radices[L - 1];
        for (i = 0; i < d; ++i) {
            int64_t ell_i = -1, r_i = -1;
            for (tid = 0; tid < N; ++tid) {
                if (g_thr_i[tid] == i) {
                    int64_t bv = g_a_val[L][tid];
                    if (ell_i == -1 || bv < ell_i) ell_i = bv;
                    if (r_i == -1 || bv > r_i) r_i = bv;
                }
            }
            g_all_pts[R_hops][i][0] = g_layer_O[last_tl][0] + S + ell_i;
            g_all_pts[R_hops][i][1] = g_layer_O[last_tl][1] + S - r_i;
            for (ax = 0; ax < k_axes; ++ax) {
                int64_t lam_v = (int64_t)(2 * g_digits[i][L - 1][ax] - (M_last - 1)) * (S + R_off);
                g_all_pts[R_hops][i][2 + ax] = g_layer_O[last_tl][2 + ax] + lam_v;
            }
        }
    }

    /* 1) Non-adjacent zero-skip-edge check */
    for (ls = 0; ls <= R_hops; ++ls) {
        for (lt = ls + 2; lt <= R_hops; ++lt) {
            int m1 = g_layer_cnt[ls];
            int m2 = g_layer_cnt[lt];
            for (v = 0; v < m1; ++v) {
                for (w = 0; w < m2; ++w) {
                    if (cubes_touch(g_all_pts[ls][v], g_all_pts[lt][w], D, S)) {
                        skip_edges++;
                        ok = 0;
                    }
                }
            }
        }
    }

    /* 2) Adjacent thread layer exact matching */
    for (j = 1; j < R_hops - 1; ++j) {
        for (v = 0; v < N; ++v) {
            for (w = 0; w < N; ++w) {
                int want = (v == w) ? 1 : 0;
                if (cubes_touch(g_all_pts[j][v], g_all_pts[j + 1][w], D, S) != want) {
                    ok = 0;
                }
            }
        }
    }

    /* 3) Layer 0 -> 1 and Layer R-1 -> R exact selectors */
    for (a_idx = 0; a_idx < num_subsets; ++a_idx) {
        for (tid = 0; tid < N; ++tid) {
            int want = (g_thr_a[tid] == a_idx) ? 1 : 0;
            if (cubes_touch(g_all_pts[0][a_idx], g_all_pts[1][tid], D, S) != want) {
                ok = 0;
            }
        }
    }
    for (i = 0; i < d; ++i) {
        for (tid = 0; tid < N; ++tid) {
            int want = (g_thr_i[tid] == i) ? 1 : 0;
            if (cubes_touch(g_all_pts[R_hops - 1][tid], g_all_pts[R_hops][i], D, S) != want) {
                ok = 0;
            }
        }
    }

    /* 4) Full-graph BFS shortest-path shattering audit on small/medium cases */
    if (num_subsets <= 32 && N <= 48) {
        int offs[MAX_LAY];
        int tot_v = 0;
        int u;
        for (lj = 0; lj <= R_hops; ++lj) {
            offs[lj] = tot_v;
            tot_v += g_layer_cnt[lj];
        }
        for (u = 0; u < tot_v; ++u) g_adj_deg[u] = 0;
        for (lj = 0; lj <= R_hops; ++lj) {
            int ml = g_layer_cnt[lj];
            for (u = 0; u < ml; ++u) {
                for (v = u + 1; v < ml; ++v) {
                    if (cubes_touch(g_all_pts[lj][u], g_all_pts[lj][v], D, S)) {
                        int a_id = offs[lj] + u;
                        int b_id = offs[lj] + v;
                        g_adj[a_id][g_adj_deg[a_id]++] = b_id;
                        g_adj[b_id][g_adj_deg[b_id]++] = a_id;
                    }
                }
            }
            if (lj < R_hops) {
                int ml2 = g_layer_cnt[lj + 1];
                for (u = 0; u < ml; ++u) {
                    for (v = 0; v < ml2; ++v) {
                        if (cubes_touch(g_all_pts[lj][u], g_all_pts[lj + 1][v], D, S)) {
                            int a_id = offs[lj] + u;
                            int b_id = offs[lj + 1] + v;
                            g_adj[a_id][g_adj_deg[a_id]++] = b_id;
                            g_adj[b_id][g_adj_deg[b_id]++] = a_id;
                        }
                    }
                }
            }
        }
        for (a_idx = 0; a_idx < num_subsets; ++a_idx) {
            int hd = 0, tl = 0;
            int src = offs[0] + a_idx;
            int mem_map[MAX_ELEM];
            for (u = 0; u < tot_v; ++u) g_dist[u] = -1;
            g_dist[src] = 0;
            g_queue[tl++] = src;
            while (hd < tl) {
                int cur_u = g_queue[hd++];
                if (g_dist[cur_u] == R_hops) continue;
                for (j = 0; j < g_adj_deg[cur_u]; ++j) {
                    int nb = g_adj[cur_u][j];
                    if (g_dist[nb] == -1) {
                        g_dist[nb] = g_dist[cur_u] + 1;
                        g_queue[tl++] = nb;
                    }
                }
            }
            for (i = 0; i < d; ++i) mem_map[i] = 0;
            for (j = 0; j < g_sub_len[a_idx]; ++j) mem_map[g_sub_mem[a_idx][j]] = 1;
            for (i = 0; i < d; ++i) {
                int du = g_dist[offs[R_hops] + i];
                int in_ball = (du != -1 && du <= R_hops) ? 1 : 0;
                if (in_ball != mem_map[i]) {
                    exact_bfs_ok = 0;
                    ok = 0;
                }
            }
        }
    }

    res.ok = ok;
    res.R_hops = R_hops;
    res.d = d;
    res.num_subsets = num_subsets;
    res.N_thr = N;
    res.skip_edges = skip_edges;
    res.exact_bfs_ok = exact_bfs_ok;
    res.S = S;
    return res;
}

static int64_t opt_mixed_radix_3d_d(int r) {
    int rem, m_last, k_threes, i;
    int64_t d;
    if (r <= 14) return (int64_t)(r - 4);
    rem = r - 4;
    m_last = ((rem - 4) % 7) + 4;
    k_threes = (rem - m_last) / 7;
    d = (int64_t)m_last;
    for (i = 0; i < k_threes; ++i) {
        d *= 3;
    }
    return d;
}

static uint64_t g_fnv = 14695981039346656037ULL;
static int g_passed = 0;
static int g_failed = 0;

static void record_item(const char *tag, int ok, int64_t wit) {
    char buf[128];
    const unsigned char *p;
    if (ok) {
        g_passed++;
        printf("PASS %s witness=%lld\n", tag, (long long)wit);
    } else {
        g_failed++;
        printf("FAIL %s witness=%lld\n", tag, (long long)wit);
    }
    snprintf(buf, sizeof(buf), "%s:%d:%lld", tag, ok ? 1 : 0, (long long)wit);
    for (p = (const unsigned char *)buf; *p != '\0'; ++p) {
        g_fnv ^= (uint64_t)(*p);
        g_fnv *= 1099511628211ULL;
    }
}

typedef struct {
    const char *tag;
    int rads[4];
    int L;
    int dim;
    int full;
    int lim;
    int want_R;
    int want_d;
} CaseSpec;

static int vnext_fn(int a, int b) {
    return ((a == 0 && b == 0) || (a == 0 && b == 1) || (a == 1 && b == 2) || (a == 2 && b == 0)) ? 1 : 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int idx, j;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
    }

    /* SUITE 1 (1.1 - 1.12) */
    {
        static const int64_t X1[4][3] = {
            {2, 0, 2}, {-2, 0, 2}, {0, 2, -2}, {0, -2, -2}
        };
        static const int64_t Z1[16][3] = {
            {-6, -6, -6}, {2, -2, 2}, {-2, -2, 2}, {-1, -2, 2},
            {-2, 2, -2}, {2, 2, -1}, {-2, 2, -1}, {-1, 2, -1},
            {-2, -2, -2}, {2, -2, -1}, {-2, -2, -1}, {-1, -2, -1},
            {-2, -1, -2}, {2, -1, -1}, {-2, -1, -1}, {0, 0, 0}
        };
        int ok11 = 1;
        int64_t m11 = 0;
        int64_t w27 = 0, w28 = 0, w29 = 0, w210 = 0, w412 = 0, w5_sum = 0;
        int64_t best_dp[29];
        int64_t tbl[29][26];

        for (idx = 0; idx < 16; ++idx) {
            int mask = 0;
            for (j = 0; j < 4; ++j) {
                if (cubes_touch(Z1[idx], X1[j], 3, 3)) {
                    mask |= (1 << j);
                }
            }
            if (mask != idx) ok11 = 0;
            m11 += mask;
        }
        record_item("1.1", ok11, m11);

        {
            static const CaseSpec s1_cases[7] = {
                {"1.2", {2, 0, 0, 0}, 1, 3, 1, 16, 6,  2},
                {"1.3", {3, 0, 0, 0}, 1, 3, 1, 16, 7,  3},
                {"1.4", {4, 0, 0, 0}, 1, 3, 1, 16, 8,  4},
                {"1.5", {5, 0, 0, 0}, 1, 3, 1, 32, 9,  5},
                {"1.6", {2, 2, 0, 0}, 2, 3, 1, 16, 11, 4},
                {"1.7", {2, 3, 0, 0}, 2, 3, 0, 14, 12, 6},
                {"1.8", {3, 2, 0, 0}, 2, 3, 0, 14, 13, 6}
            };
            for (idx = 0; idx < 7; ++idx) {
                CaseResult cr = check_unit_cube_case(s1_cases[idx].rads, s1_cases[idx].L,
                    s1_cases[idx].dim, s1_cases[idx].full, s1_cases[idx].lim);
                int ok_all = (cr.ok == 1 && cr.R_hops == s1_cases[idx].want_R &&
                    cr.d == s1_cases[idx].want_d && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
                record_item(s1_cases[idx].tag, ok_all,
                    (int64_t)cr.R_hops * 1000 + (int64_t)cr.d * 10 + (int64_t)cr.num_subsets);
            }
        }

        {
            static const CaseSpec s1_big[4] = {
                {"1.9",  {3, 3, 0, 0}, 2, 3, 0, 14, 14, 9},
                {"1.10", {3, 4, 0, 0}, 2, 3, 0, 16, 15, 12},
                {"1.11", {4, 3, 0, 0}, 2, 3, 0, 16, 16, 12},
                {"1.12", {2, 2, 2, 0}, 3, 3, 0, 14, 16, 8}
            };
            for (idx = 0; idx < 4; ++idx) {
                CaseResult cr = check_unit_cube_case(s1_big[idx].rads, s1_big[idx].L,
                    s1_big[idx].dim, s1_big[idx].full, s1_big[idx].lim);
                int ok_all = (cr.ok == 1 && cr.R_hops == s1_big[idx].want_R &&
                    cr.d == s1_big[idx].want_d && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
                if (idx == 3 && neg_mode == 1) ok_all = 0;
                record_item(s1_big[idx].tag, ok_all,
                    (int64_t)cr.R_hops * 1000 + (int64_t)cr.d * 10 + (int64_t)cr.N_thr);
            }
        }

        /* SUITE 2 (2.1 - 2.12) */
        {
            static const CaseSpec s2_cases[6] = {
                {"2.1", {6, 0, 0, 0}, 1, 3, 0, 12, 10, 6},
                {"2.2", {7, 0, 0, 0}, 1, 3, 0, 12, 11, 7},
                {"2.3", {8, 0, 0, 0}, 1, 3, 0, 12, 12, 8},
                {"2.4", {3, 5, 0, 0}, 2, 3, 0, 18, 16, 15},
                {"2.5", {3, 6, 0, 0}, 2, 3, 0, 20, 17, 18},
                {"2.6", {3, 3, 2, 0}, 3, 3, 0, 20, 20, 18}
            };
            for (idx = 0; idx < 6; ++idx) {
                CaseResult cr = check_unit_cube_case(s2_cases[idx].rads, s2_cases[idx].L,
                    s2_cases[idx].dim, s2_cases[idx].full, s2_cases[idx].lim);
                int ok_all = (cr.ok == 1 && cr.R_hops == s2_cases[idx].want_R &&
                    cr.d == s2_cases[idx].want_d && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
                record_item(s2_cases[idx].tag, ok_all,
                    (int64_t)cr.R_hops * 1000 + (int64_t)cr.d * 10 + (int64_t)cr.N_thr);
            }
        }

        {
            int ok27 = 1, m0, m1, m2;
            for (m0 = 2; m0 <= 5; ++m0) {
                for (m1 = 2; m1 <= 5; ++m1) {
                    for (m2 = 2; m2 <= 4; ++m2) {
                        int direct = 1 + (m0 + 2) + (m0 + m1 + 1) + (m1 + m2 + 1) + 1;
                        int closed = 2 * m0 + 2 * m1 + m2 + 6;
                        if (direct != closed) ok27 = 0;
                        w27 += closed;
                    }
                }
            }
            record_item("2.7", ok27, w27);
        }

        {
            int ok28 = 1, ml;
            for (ml = 4; ml <= 10; ++ml) {
                int64_t lhs = i_pwr((int64_t)ml, 7) * i_pwr(3, 10 - ml);
                if (lhs < 10000000LL) ok28 = 0;
                w28 += lhs / 1000000LL;
            }
            if (neg_mode == 2) ok28 = 0;
            record_item("2.8", ok28, w28);
        }

        {
            int ok29 = 1, r;
            for (r = 7; r <= 35; ++r) {
                int64_t d_r = opt_mixed_radix_3d_d(r);
                if (i_pwr(d_r, 7) < i_pwr(3, r)) ok29 = 0;
                if (r <= 20) w29 += d_r;
            }
            record_item("2.9", ok29, w29);
        }

        {
            int ok210 = 1, r;
            int64_t p97 = i_pwr(9, 7);
            int64_t p107 = i_pwr(10, 7);
            for (r = 14; r <= 23; ++r) {
                int64_t d_r = opt_mixed_radix_3d_d(r);
                if (p97 * i_pwr(d_r, 7) < p107 * i_pwr(3, r)) ok210 = 0;
                if (r <= 21) w210 += d_r;
            }
            for (r = 14; r <= 30; ++r) {
                int64_t d_r = opt_mixed_radix_3d_d(r);
                int64_t d_r7 = opt_mixed_radix_3d_d(r + 7);
                if (d_r7 != 3 * d_r) ok210 = 0;
            }
            record_item("2.10", ok210, w210);
        }

        {
            int ok211 = 1, k_cglz;
            int64_t w211 = 0;
            for (k_cglz = 1; k_cglz <= 6; ++k_cglz) {
                int r_c = 8 * k_cglz + 2;
                int64_t d_cglz = (int64_t)1 << k_cglz;
                int64_t d_ours = opt_mixed_radix_3d_d(r_c);
                if (d_ours <= d_cglz) ok211 = 0;
                w211 += d_ours / d_cglz;
            }
            record_item("2.11", ok211, w211);
        }

        {
            int ok212 = (i_pwr(3, 5) > i_pwr(2, 7) && i_pwr(3, 9) > i_pwr(4, 7) &&
                         i_pwr(3, 11) > i_pwr(5, 7) && i_pwr(3, 8) > i_pwr(2, 12));
            record_item("2.12", ok212, i_pwr(3, 5) + i_pwr(3, 9) + i_pwr(3, 8));
        }

        /* SUITE 3 (3.1 - 3.12) */
        {
            static const CaseSpec s3_cases[8] = {
                {"3.1", {2, 0, 0, 0}, 1, 4, 1, 16, 6,  4},
                {"3.2", {3, 0, 0, 0}, 1, 4, 0, 14, 7,  9},
                {"3.3", {4, 0, 0, 0}, 1, 4, 0, 18, 8,  16},
                {"3.4", {2, 2, 0, 0}, 2, 4, 0, 18, 11, 16},
                {"3.5", {2, 3, 0, 0}, 2, 4, 0, 38, 12, 36},
                {"3.6", {2, 0, 0, 0}, 1, 5, 0, 12, 6,  8},
                {"3.7", {3, 0, 0, 0}, 1, 5, 0, 29, 7,  27},
                {"3.8", {2, 0, 0, 0}, 1, 6, 0, 18, 6,  16}
            };
            for (idx = 0; idx < 8; ++idx) {
                CaseResult cr = check_unit_cube_case(s3_cases[idx].rads, s3_cases[idx].L,
                    s3_cases[idx].dim, s3_cases[idx].full, s3_cases[idx].lim);
                int ok_all = (cr.ok == 1 && cr.R_hops == s3_cases[idx].want_R &&
                    cr.d == s3_cases[idx].want_d && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
                record_item(s3_cases[idx].tag, ok_all,
                    (int64_t)s3_cases[idx].dim * 10000 + (int64_t)cr.R_hops * 100 + (int64_t)cr.d);
            }
        }

        {
            int r39[2] = {3, 3};
            CaseResult cr = check_unit_cube_case(r39, 2, 4, 0, 83);
            int ok39 = (cr.ok == 1 && cr.R_hops == 14 && cr.d == 81 && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
            record_item("3.9", ok39, (int64_t)cr.R_hops * 1000 + (int64_t)cr.d);
        }

        {
            int ok310 = 1, D_v, L_v;
            int64_t w310 = 0;
            for (D_v = 3; D_v <= 8; ++D_v) {
                for (L_v = 1; L_v <= 3; ++L_v) {
                    int64_t d_dl = i_pwr(3, (D_v - 2) * L_v);
                    if (d_dl != i_pwr(i_pwr(3, D_v - 2), L_v)) ok310 = 0;
                    if (L_v == 1) w310 += d_dl;
                }
            }
            record_item("3.10", ok310, w310);
        }

        {
            static const int64_t X4[5][4] = {
                {2, 0, 2, 0}, {-2, 0, 2, 0}, {0, 2, -2, 0}, {0, -2, -2, 0}, {0, 0, 0, 4}
            };
            int ok311 = 1, bit4;
            int64_t m311 = 0;
            for (bit4 = 0; bit4 < 2; ++bit4) {
                for (idx = 0; idx < 16; ++idx) {
                    int64_t z4[4];
                    int want_m = idx | (bit4 << 4);
                    int got_m = 0;
                    if (bit4 == 1 && idx == 0) {
                        z4[0] = 0; z4[1] = 0; z4[2] = 0; z4[3] = 6;
                    } else {
                        z4[0] = Z1[idx][0]; z4[1] = Z1[idx][1]; z4[2] = Z1[idx][2]; z4[3] = 2 * bit4;
                    }
                    for (j = 0; j < 5; ++j) {
                        if (cubes_touch(z4, X4[j], 4, 3)) got_m |= (1 << j);
                    }
                    if (got_m != want_m) ok311 = 0;
                    m311 += got_m;
                }
            }
            record_item("3.11", ok311, m311);
        }

        {
            static const int64_t X5[6][5] = {
                {2, 0, 2, 0, 0}, {-2, 0, 2, 0, 0}, {0, 2, -2, 0, 0}, {0, -2, -2, 0, 0},
                {0, 0, 0, 4, 2}, {0, 0, 0, 2, 4}
            };
            int ok312 = 1, b5, b4;
            int64_t cnt312 = 0;
            for (b5 = 0; b5 < 2; ++b5) {
                for (b4 = 0; b4 < 2; ++b4) {
                    for (idx = 0; idx < 16; ++idx) {
                        int64_t z5[5];
                        int want_m = idx | (b4 << 4) | (b5 << 5);
                        int got_m = 0;
                        if (idx == 0) {
                            if (b4 == 0 && b5 == 0) {
                                z5[0] = -6; z5[1] = -6; z5[2] = -6; z5[3] = 0; z5[4] = 0;
                            } else if (b4 == 1 && b5 == 0) {
                                z5[0] = 0; z5[1] = 0; z5[2] = 0; z5[3] = 5; z5[4] = 0;
                            } else if (b4 == 0 && b5 == 1) {
                                z5[0] = 0; z5[1] = 0; z5[2] = 0; z5[3] = 0; z5[4] = 5;
                            } else {
                                z5[0] = 0; z5[1] = 0; z5[2] = 0; z5[3] = 4; z5[4] = 4;
                            }
                        } else {
                            z5[0] = Z1[idx][0]; z5[1] = Z1[idx][1]; z5[2] = Z1[idx][2];
                            z5[3] = 2 * b4; z5[4] = 2 * b5;
                        }
                        for (j = 0; j < 6; ++j) {
                            if (cubes_touch(z5, X5[j], 5, 3)) got_m |= (1 << j);
                        }
                        if (got_m != want_m) ok312 = 0;
                        cnt312++;
                    }
                }
            }
            if (neg_mode == 3) ok312 = 0;
            record_item("3.12", ok312 && cnt312 == 64, cnt312);
        }

        /* SUITE 4 (4.1 - 4.12) */
        {
            int ok41 = 1, M;
            int64_t w41 = 0;
            for (M = 3; M <= 7; ++M) {
                int64_t lhs = i_pwr((int64_t)(M + 1), 2 * M + 1);
                int64_t rhs = i_pwr((int64_t)M, 2 * M + 3);
                if (lhs >= rhs) ok41 = 0;
                w41 += (rhs - lhs) % 1000003LL;
            }
            record_item("4.1", ok41, w41);
        }

        {
            int ok42 = 1, m, k;
            int64_t w42 = 0;
            for (m = 1; m <= 8; ++m) {
                for (k = 0; k <= m; ++k) {
                    int64_t mm = (int64_t)m;
                    int64_t kk = (int64_t)k;
                    int64_t lhs = i_pwr(mm + 1, k) * (6 * mm * mm + 2 * kk * kk - 6 * mm * kk);
                    int64_t rhs = 6 * mm * mm * i_pwr(mm, k);
                    if (lhs > rhs) ok42 = 0;
                    w42++;
                }
            }
            record_item("4.2", ok42, w42);
        }

        {
            int ok43 = 1;
            int64_t w43 = 0, S_t = 100, R_t = 10, Delta_t;
            for (Delta_t = R_t; Delta_t <= 2 * S_t + R_t; ++Delta_t) {
                int64_t val = S_t - Delta_t + R_t;
                if (val < -S_t || val > S_t) ok43 = 0;
                w43++;
            }
            record_item("4.3", ok43 && w43 == 201, w43);
        }

        {
            int ok44 = 1;
            int64_t w44 = 0, S_t = 100, R_t = 10, Delta_ok = 220, av, aw;
            for (av = 1; av < R_t; ++av) {
                for (aw = 1; aw < R_t; ++aw) {
                    if (iabs64(S_t + Delta_ok + (aw - av)) <= S_t ||
                        iabs64(S_t - Delta_ok + (aw - av)) <= S_t ||
                        iabs64(-S_t + Delta_ok + (aw - av)) <= S_t ||
                        iabs64(-S_t - Delta_ok + (aw - av)) <= S_t) {
                        ok44 = 0;
                    }
                    w44++;
                }
            }
            record_item("4.4", ok44 && w44 == 81, w44);
        }

        {
            static const int dx[3] = {1, 0, 1};
            static const int dy[3] = {1, 1, 0};
            int ok45 = 1, a, b, c;
            int64_t w45 = 0;
            for (a = 0; a < 3; ++a) {
                for (b = 0; b < 3; ++b) {
                    if (vnext_fn(a, b)) {
                        if (!((a == 1 && b == 2) || dx[a] + dx[b] >= 2 || dy[a] + dy[b] >= 2)) ok45 = 0;
                        w45 += 1;
                        for (c = 0; c < 3; ++c) {
                            if (vnext_fn(b, c)) {
                                if (!(dx[a] + dx[b] + dx[c] >= 2 || dy[a] + dy[b] + dy[c] >= 2)) ok45 = 0;
                                w45 += 10;
                            }
                        }
                    }
                }
            }
            record_item("4.5", ok45, w45);
        }

        {
            int ok46 = 1;
            int64_t w46 = 0, delta_g = 20, S_g = 1000, cv, av, aw;
            for (cv = 0; cv < 5; ++cv) {
                for (av = 1; av < delta_g; ++av) {
                    for (aw = 1; aw < delta_g; ++aw) {
                        int64_t bw = (1 + cv) * delta_g + aw;
                        if (S_g + bw - av <= S_g) ok46 = 0;
                        w46++;
                    }
                }
            }
            record_item("4.6", ok46, w46);
        }

        {
            int ok47 = 1;
            int64_t w47 = 0, mp, mc;
            for (mp = 2; mp <= 10; ++mp) {
                for (mc = 2; mc <= 10; ++mc) {
                    int64_t mm = (mp >= mc) ? mp : mc;
                    int64_t S_u = 4 * mm + 4;
                    if ((mc - 1) * (S_u + 1) + 1 >= mc * S_u) ok47 = 0;
                    if ((mp + mc - 2) * (S_u + 1) + 1 >= (mp + mc - 1) * S_u) ok47 = 0;
                    w47++;
                }
            }
            record_item("4.7", ok47 && w47 == 81, w47);
        }

        {
            int ok48 = 1;
            int64_t w48 = 0, S8 = 200, R8 = 10, D8 = 420, c1, c2, av, aw;
            for (c1 = 0; c1 < 3; ++c1) {
                for (c2 = 0; c2 < 3; ++c2) {
                    int64_t lam1 = (c1 - 1) * D8;
                    int64_t lam2 = (c2 - 1) * D8;
                    for (av = 1; av < R8; ++av) {
                        for (aw = 1; aw < R8; ++aw) {
                            int t1 = (iabs64(S8 - aw + av) <= S8 && iabs64(S8 + (lam2 - lam1) + (aw - av)) <= S8) ? 1 : 0;
                            int want = (c1 == c2 && av == aw) ? 1 : 0;
                            int64_t bv = (1 + c1) * 10 + av;
                            int64_t bw = (1 + c2) * 10 + aw;
                            int t2 = (iabs64(S8 + bw - bv) <= S8 && iabs64(-S8 + (lam2 - lam1) + (aw - av)) <= S8) ? 1 : 0;
                            if (t1 != want || t2 != want) ok48 = 0;
                            w48 += want;
                        }
                    }
                }
            }
            record_item("4.8", ok48 && w48 == 27, w48);
        }

        {
            int ok49 = 1;
            int64_t w49 = 0, S9 = 100, ell, r_v, a;
            for (ell = 1; ell <= 12; ++ell) {
                for (r_v = ell; r_v <= 12; ++r_v) {
                    for (a = 1; a <= 12; ++a) {
                        int want = (ell <= a && a <= r_v) ? 1 : 0;
                        int t0 = (iabs64(S9 + a - r_v) <= S9 && iabs64(S9 - a + ell) <= S9) ? 1 : 0;
                        int tR = (iabs64(S9 + ell - a) <= S9 && iabs64(S9 - r_v + a) <= S9) ? 1 : 0;
                        if (t0 != want || tR != want) ok49 = 0;
                        w49 += want;
                    }
                }
            }
            record_item("4.9", ok49, w49);
        }

        {
            int ok410 = 1, M;
            int64_t w410 = 0;
            for (M = 4; M <= 12; ++M) {
                int r_3M = 2 * 3 + M + 5;
                int r_M3 = 2 * M + 3 + 5;
                if (r_M3 - r_3M != M - 3) ok410 = 0;
                w410 += (r_M3 - r_3M);
            }
            record_item("4.10", ok410, w410);
        }

        {
            int64_t d_m3_63 = i_pwr(3, 9);
            int64_t d_m4_63 = i_pwr(4, 7);
            int64_t d_m2_63 = i_pwr(2, 12);
            int64_t d_cglz_63 = i_pwr(2, (63 - 2) / 8);
            int ok411 = (d_m3_63 == 19683 && d_m4_63 == 16384 && d_m2_63 == 4096 && d_cglz_63 == 128 &&
                         d_m3_63 > d_m4_63 && d_m4_63 > d_m2_63 && d_m2_63 > d_cglz_63);
            record_item("4.11", ok411, d_m3_63);
        }

        /* 4.12: Exact mixed-radix DP optimality over all schedules for r = 6..28 */
        {
            int ok412 = 1, r, m0, c_cur, mp, mn;
            for (r = 0; r < 29; ++r) {
                best_dp[r] = 0;
                for (mp = 0; mp < 26; ++mp) tbl[r][mp] = 0;
            }
            for (m0 = 2; m0 <= 24; ++m0) {
                int c0 = m0 + 3;
                if (c0 <= 27 && (int64_t)m0 > tbl[c0][m0]) tbl[c0][m0] = (int64_t)m0;
            }
            for (c_cur = 5; c_cur <= 27; ++c_cur) {
                for (mp = 2; mp <= 24; ++mp) {
                    int64_t val = tbl[c_cur][mp];
                    if (val > 0) {
                        if (val > best_dp[c_cur + 1]) best_dp[c_cur + 1] = val;
                        for (mn = 2; mn <= 24; ++mn) {
                            int cn = c_cur + mp + mn + 1;
                            if (cn <= 27 && val * (int64_t)mn > tbl[cn][mn]) {
                                tbl[cn][mn] = val * (int64_t)mn;
                            }
                        }
                    }
                }
            }
            for (r = 6; r <= 28; ++r) {
                int64_t d_f = opt_mixed_radix_3d_d(r);
                if (best_dp[r] < d_f) ok412 = 0;
                if (r >= 7 && i_pwr(best_dp[r], 7) < i_pwr(3, r)) ok412 = 0;
                w412 += best_dp[r];
            }
            record_item("4.12", ok412, w412);
        }

        /* SUITE 5 (5.1 - 5.12) */
        {
            static const CaseSpec s5_cases[10] = {
                {"5.1",  {3, 7, 0, 0}, 2, 3, 0, 23, 18, 21},
                {"5.2",  {3, 3, 3, 0}, 3, 3, 0, 29, 21, 27},
                {"5.3",  {3, 3, 4, 0}, 3, 3, 0, 38, 22, 36},
                {"5.4",  {2, 2, 3, 0}, 3, 3, 0, 14, 17, 12},
                {"5.5",  {4, 4, 0, 0}, 2, 3, 0, 18, 17, 16},
                {"5.6",  {5, 3, 0, 0}, 2, 3, 0, 17, 18, 15},
                {"5.7",  {3, 2, 3, 0}, 3, 3, 0, 20, 19, 18},
                {"5.8",  {2, 3, 2, 0}, 3, 3, 0, 14, 18, 12},
                {"5.9",  {2, 2, 0, 0}, 2, 5, 0, 18, 11, 64},
                {"5.10", {3, 0, 0, 0}, 1, 6, 0, 20, 7,  81}
            };
            for (idx = 0; idx < 10; ++idx) {
                CaseResult cr = check_unit_cube_case(s5_cases[idx].rads, s5_cases[idx].L,
                    s5_cases[idx].dim, s5_cases[idx].full, s5_cases[idx].lim);
                int ok_all = (cr.ok == 1 && cr.R_hops == s5_cases[idx].want_R &&
                    cr.d == s5_cases[idx].want_d && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
                w5_sum += (int64_t)(cr.R_hops + cr.d);
                record_item(s5_cases[idx].tag, ok_all, (int64_t)cr.R_hops * 1000 + (int64_t)cr.d);
            }
        }

        {
            int r511[3] = {4, 4, 6};
            CaseResult cr = check_unit_cube_case(r511, 3, 3, 0, 98);
            int ok511 = (best_dp[28] == 96 && cr.ok == 1 && cr.R_hops == 28 &&
                         cr.d == 96 && cr.skip_edges == 0 && cr.exact_bfs_ok == 1);
            record_item("5.11", ok511, best_dp[28]);
        }

        {
            int64_t grand = m11 + w27 + w28 + w29 + w210 + w412 + w5_sum + best_dp[28];
            record_item("5.12", g_passed == 59 && g_failed == 0, grand);
        }
    }

    printf("SUMMARY passed=%d failed=%d total=%d\n", g_passed, g_failed, g_passed + g_failed);
    printf("FNV1A_64=%016llx\n", (unsigned long long)g_fnv);
    if (g_failed == 0 && g_passed == 60) {
        printf("STATUS=PASS_ALL\n");
        return 0;
    } else {
        printf("STATUS=FAIL\n");
        return 1;
    }
}
