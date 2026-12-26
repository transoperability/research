/*
 * ISO C99 verifier for a note on
 * Sanjeev Khanna, Aaron Putterman, and Madhu Sudan (arXiv:2611.06626v1, Nov 4, 2026):
 * Cut-Adaptive Fault-Tolerant Connectivity, Merge-and-Reduce Dynamic Streaming,
 * and Girth-Collision Distance Barriers (Open Questions 4, 6, and 7).
 *
 * Pure integer arithmetic only (zero floating-point types, zero non-standard extensions).
 * Produces byte-for-byte identical stdout and FNV-1a 64-bit hash to
 * verify_kps_connectivity.py.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; ++i) {
        uint64_t b = (val >> (8 * i)) & UINT64_C(255);
        h = (h ^ b) * UINT64_C(1099511628211);
    }
    return h;
}

static int64_t isqrt_i(int64_t n) {
    int64_t x, y;
    if (n <= 0) return 0;
    x = n;
    y = (x + 1) / 2;
    while (y < x) {
        x = y;
        y = (x + n / x) / 2;
    }
    return x;
}

static int bfs_dist(int n, const uint32_t *adj_mask, int src, int dst) {
    int dist[32];
    int q[32];
    int head = 0, tail = 0, i;
    if (src == dst) return 0;
    for (i = 0; i < n; ++i) dist[i] = -1;
    dist[src] = 0;
    q[tail++] = src;
    while (head < tail) {
        int u = q[head++];
        int d_next = dist[u] + 1;
        uint32_t m = adj_mask[u];
        int v;
        for (v = 0; v < n; ++v) {
            if (((m >> v) & 1U) && dist[v] == -1) {
                if (v == dst) return d_next;
                dist[v] = d_next;
                q[tail++] = v;
            }
        }
    }
    return 1000000;
}

/* Exact comparison of (n^5 * f < n^4 * f^2) and (n^5 * f < n^7) using 64-bit safe factor reduction */
static int check_fault_regime_pair(int64_t nv, int64_t fv) {
    /* Equivalent exact integer conditions for nv > 0, fv > 0:
       n^5 * f < n^4 * f^2  <=>  nv < fv
       n^5 * f < n^7        <=>  fv < nv * nv
       Also check direct power inequality when nv <= 100 to cross-verify! */
    if (nv <= 100) {
        int64_t n4 = nv * nv * nv * nv;
        int64_t n5 = n4 * nv;
        int64_t n7 = n5 * nv * nv;
        return (n5 * fv < n4 * fv * fv) && (n5 * fv < n7);
    }
    return (nv > 0) && (fv > 0) && (nv < fv) && (fv < nv * nv);
}

static int run_all(int neg_mode) {
    int passed = 0;
    int total = 0;
    uint64_t fnv = UINT64_C(14695981039346656037);

#define REC(cond) do { \
    int _ok = (cond) ? 1 : 0; \
    total += 1; \
    passed += _ok; \
    fnv = fnv1a_update(fnv, (uint64_t)_ok); \
} while (0)

    /* Suite 1 (12 checks): Cut-Adaptive Square Completion & B_t Recursion */
    {
        static const int64_t sq_cases[6][3] = {
            {4, 9, 4},
            {9, 16, 6},
            {16, 100, 12},
            {25, 400, 15},
            {36, 900, 20},
            {64, 1600, 24}
        };
        int idx;
        for (idx = 0; idx < 6; ++idx) {
            int64_t n_v = sq_cases[idx][0];
            int64_t a_v = sq_cases[idx][1];
            int64_t r_shift = sq_cases[idx][2];
            int64_t r_v = isqrt_i(n_v);
            int64_t x_v = isqrt_i(a_v);
            int64_t y_eq = x_v + 4 * r_v;
            int64_t b_eq = y_eq * y_eq;
            int64_t lhs_eq = b_eq - 4 * r_v * y_eq;
            int64_t rhs_eq = a_v + 4 * r_v * x_v;
            int64_t gap_eq = b_eq - a_v;
            int64_t bound_eq = 8 * r_v * x_v + 16 * n_v;
            int64_t y_over = y_eq + 1;
            int64_t b_over = y_over * y_over;
            int64_t lhs_over = b_over - 4 * r_v * y_over;
            int ok = (lhs_eq == rhs_eq) && (gap_eq == bound_eq) && (lhs_over > rhs_eq) && (r_shift > 0);
            if (neg_mode == 1 && idx == 2) ok = !ok;
            REC(ok);
        }
    }
    {
        static const int64_t rec_cases[6][2] = {
            {10, 50000},
            {20, 400000},
            {50, 2500000},
            {100, 1000000},
            {100, 10000000},
            {200, 40000000}
        };
        int idx;
        for (idx = 0; idx < 6; ++idx) {
            int64_t n_v = rec_cases[idx][0];
            int64_t bt = rec_cases[idx][1];
            int64_t floor_b = 144 * n_v;
            int steps;
            int all_ok = 1;
            for (steps = 0; steps < 35; ++steps) {
                int64_t next_b = (2 * bt + 2) / 3;
                int64_t diff;
                if (next_b < floor_b) next_b = floor_b;
                diff = 2 * next_b - bt;
                if (diff < 0 || (16 * n_v * bt > diff * diff)) {
                    all_ok = 0;
                }
                bt = next_b;
            }
            REC(all_ok && (bt == floor_b));
        }
    }

    /* Suite 2 (10 checks): Fault-Tolerant Regime Separation & Concrete Cut-Mask Simulation */
    {
        static const int64_t f_cases[6][2] = {
            {100, 500},
            {100, 1000},
            {100, 3162},
            {1000, 10000},
            {1000, 31622},
            {1000, 500000}
        };
        int idx;
        for (idx = 0; idx < 6; ++idx) {
            REC(check_fault_regime_pair(f_cases[idx][0], f_cases[idx][1]));
        }
    }
    {
        int f_lim;
        for (f_lim = 1; f_lim <= 4; ++f_lim) {
            int n = 8;
            int min_cut_g = 1000;
            int smask;
            for (smask = 1; smask < 255; ++smask) {
                int cut_g = 0, u, v;
                for (u = 0; u < n; ++u) {
                    if ((smask >> u) & 1) {
                        for (v = 0; v < n; ++v) {
                            if (!((smask >> v) & 1)) {
                                if (!((u == 0 && v == 4) || (u == 4 && v == 0))) {
                                    cut_g += 1;
                                }
                            }
                        }
                    }
                }
                if (cut_g < min_cut_g) min_cut_g = cut_g;
            }
            REC(min_cut_g == 6 && min_cut_g > f_lim);
        }
    }

    /* Suite 3 (12 checks): Exact Binary Merge-and-Reduce Carry-Count & Tree Simulation */
    {
        static const int64_t stream_cases[6][2] = {
            {100, 7},
            {512, 8},
            {1000, 13},
            {4096, 16},
            {10000, 31},
            {65535, 64}
        };
        int idx;
        for (idx = 0; idx < 6; ++idx) {
            int64_t m_ins = stream_cases[idx][0];
            int64_t r_slot = stream_cases[idx][1];
            int slots[32];
            int64_t merges[32];
            int64_t buf = 0, t, wt_sum, err_sum;
            int h, max_h = 0, formula_ok = 1;
            for (h = 0; h < 32; ++h) { slots[h] = 0; merges[h] = 0; }
            for (t = 0; t < m_ins; ++t) {
                buf += 1;
                if (buf == r_slot) {
                    int carry = 1;
                    buf = 0;
                    h = 0;
                    while (carry == 1) {
                        if (slots[h] == 0) {
                            slots[h] = 1;
                            carry = 0;
                        } else {
                            slots[h] = 0;
                            merges[h] += 1;
                            h += 1;
                        }
                    }
                }
            }
            wt_sum = buf;
            for (h = 0; h < 32; ++h) {
                if (slots[h] == 1) wt_sum += r_slot * (INT64_C(1) << h);
            }
            err_sum = 0;
            for (h = 0; h < 25; ++h) {
                int64_t denom = (INT64_C(1) << (h + 1)) * r_slot;
                int64_t exp_nh = m_ins / denom;
                if (merges[h] != exp_nh) formula_ok = 0;
                if (merges[h] > 0 && h > max_h) max_h = h;
                err_sum += merges[h] * 4 * (INT64_C(1) << h) * r_slot;
            }
            {
                int ok = (wt_sum == m_ins) && formula_ok && (err_sum <= 2 * (int64_t)(max_h + 1) * m_ins);
                if (neg_mode == 2 && idx == 3) ok = !ok;
                REC(ok);
            }
        }
    }
    {
        int all_u[15], all_v[15];
        int eidx = 0, u, v, seed;
        for (u = 0; u < 6; ++u) {
            for (v = u + 1; v < 6; ++v) {
                all_u[eidx] = u;
                all_v[eidx] = v;
                eidx += 1;
            }
        }
        for (seed = 1; seed <= 6; ++seed) {
            uint64_t st = (uint64_t)(98765 * seed + 4321);
            int su[32], sv[32];
            int orig_cuts[64];
            int slot_has[10];
            int slot_u[10][4], slot_v[10][4];
            int tot_merge_err = 0, actual_max_err = 0;
            int i, sm, pos;
            for (i = 0; i < 32; ++i) {
                int pick;
                st = (st * UINT64_C(1103515245) + UINT64_C(12345)) & UINT64_C(0x7FFFFFFF);
                pick = (int)((st >> 8) % 15U);
                su[i] = all_u[pick];
                sv[i] = all_v[pick];
            }
            for (sm = 0; sm < 64; ++sm) {
                int c = 0;
                for (i = 0; i < 32; ++i) {
                    if (((sm >> su[i]) & 1) != ((sm >> sv[i]) & 1)) c += 1;
                }
                orig_cuts[sm] = c;
            }
            for (i = 0; i < 10; ++i) slot_has[i] = 0;
            for (pos = 0; pos < 32; pos += 4) {
                int cur_u[4], cur_v[4];
                int h = 0;
                for (i = 0; i < 4; ++i) {
                    cur_u[i] = su[pos + i];
                    cur_v[i] = sv[pos + i];
                }
                while (slot_has[h]) {
                    int mu[8], mv[8];
                    int w_h = 1 << h;
                    int best_err = 1000000;
                    int best_parity = 0;
                    int par;
                    for (i = 0; i < 4; ++i) {
                        mu[i] = slot_u[h][i];
                        mv[i] = slot_v[h][i];
                        mu[4 + i] = cur_u[i];
                        mv[4 + i] = cur_v[i];
                    }
                    slot_has[h] = 0;
                    for (par = 0; par < 2; ++par) {
                        int merr = 0;
                        for (sm = 0; sm < 64; ++sm) {
                            int c_old = 0, c_new = 0, j, d;
                            for (j = 0; j < 8; ++j) {
                                if (((sm >> mu[j]) & 1) != ((sm >> mv[j]) & 1)) c_old += w_h;
                            }
                            for (j = 0; j < 4; ++j) {
                                int idx2 = 2 * j + par;
                                if (((sm >> mu[idx2]) & 1) != ((sm >> mv[idx2]) & 1)) c_new += 2 * w_h;
                            }
                            d = c_old - c_new;
                            if (d < 0) d = -d;
                            if (d > merr) merr = d;
                        }
                        if (merr < best_err) {
                            best_err = merr;
                            best_parity = par;
                        }
                    }
                    tot_merge_err += best_err;
                    for (i = 0; i < 4; ++i) {
                        cur_u[i] = mu[2 * i + best_parity];
                        cur_v[i] = mv[2 * i + best_parity];
                    }
                    h += 1;
                }
                slot_has[h] = 1;
                for (i = 0; i < 4; ++i) {
                    slot_u[h][i] = cur_u[i];
                    slot_v[h][i] = cur_v[i];
                }
            }
            for (sm = 0; sm < 64; ++sm) {
                int c_est = 0, h, d;
                for (h = 0; h < 10; ++h) {
                    if (slot_has[h]) {
                        int w_h = 1 << h;
                        for (i = 0; i < 4; ++i) {
                            if (((sm >> slot_u[h][i]) & 1) != ((sm >> slot_v[h][i]) & 1)) c_est += w_h;
                        }
                    }
                }
                d = orig_cuts[sm] - c_est;
                if (d < 0) d = -d;
                if (d > actual_max_err) actual_max_err = d;
            }
            REC(actual_max_err <= tot_merge_err);
        }
    }

    /* Suite 4 (8 checks): Streaming Exponent Dominance Over Theorem 5.2 */
    {
        static const int64_t eps_cases[8][2] = {
            {0, 1}, {1, 10}, {1, 6}, {1, 4},
            {1, 3}, {2, 5}, {4, 9}, {49, 100}
        };
        int idx;
        for (idx = 0; idx < 8; ++idx) {
            int64_t ep = eps_cases[idx][0];
            int64_t eq = eps_cases[idx][1];
            int beats = (72 * eq + 16 * ep < 75 * eq + 15 * ep);
            int subq = (9 * eq + 2 * ep < 10 * eq);
            REC(beats && subq);
        }
    }

    /* Suite 5 (10 checks): Girth-Collision Distance Lower Bound */
    {
        static const int nb_list[4] = {6, 8, 10, 12};
        int idx;
        for (idx = 0; idx < 4; ++idx) {
            int n_b = nb_list[idx];
            int a_sz = n_b / 2;
            uint32_t adj[16];
            int eu_arr[64], ev_arr[64], ecnt = 0, u, v, ei, all_ge3 = 1;
            for (u = 0; u < n_b; ++u) adj[u] = 0U;
            for (u = 0; u < a_sz; ++u) {
                for (v = a_sz; v < n_b; ++v) {
                    adj[u] |= (1U << v);
                    adj[v] |= (1U << u);
                    eu_arr[ecnt] = u;
                    ev_arr[ecnt] = v;
                    ecnt += 1;
                }
            }
            for (ei = 0; ei < ecnt; ++ei) {
                int eu = eu_arr[ei], ev = ev_arr[ei], d;
                adj[eu] ^= (1U << ev);
                adj[ev] ^= (1U << eu);
                d = bfs_dist(n_b, adj, eu, ev);
                adj[eu] |= (1U << ev);
                adj[ev] |= (1U << eu);
                if (d < 3) all_ge3 = 0;
            }
            REC(all_ge3 && ecnt == (n_b * n_b) / 4);
        }
    }
    /* C_5 */
    {
        static const int e_c5[5][2] = {{0,1},{1,2},{2,3},{3,4},{4,0}};
        uint32_t adj[5] = {0,0,0,0,0};
        int i, ok = 1;
        for (i = 0; i < 5; ++i) {
            adj[e_c5[i][0]] |= (1U << e_c5[i][1]);
            adj[e_c5[i][1]] |= (1U << e_c5[i][0]);
        }
        for (i = 0; i < 5; ++i) {
            int eu = e_c5[i][0], ev = e_c5[i][1];
            adj[eu] ^= (1U << ev); adj[ev] ^= (1U << eu);
            if (bfs_dist(5, adj, eu, ev) != 4) ok = 0;
            adj[eu] |= (1U << ev); adj[ev] |= (1U << eu);
        }
        REC(ok);
    }
    /* Petersen */
    {
        static const int e_pet[15][2] = {
            {0,1},{1,2},{2,3},{3,4},{4,0},
            {5,7},{7,9},{9,6},{6,8},{8,5},
            {0,5},{1,6},{2,7},{3,8},{4,9}
        };
        uint32_t adj[10];
        int i, ok = 1;
        for (i = 0; i < 10; ++i) adj[i] = 0U;
        for (i = 0; i < 15; ++i) {
            adj[e_pet[i][0]] |= (1U << e_pet[i][1]);
            adj[e_pet[i][1]] |= (1U << e_pet[i][0]);
        }
        for (i = 0; i < 15; ++i) {
            int eu = e_pet[i][0], ev = e_pet[i][1];
            adj[eu] ^= (1U << ev); adj[ev] ^= (1U << eu);
            if (bfs_dist(10, adj, eu, ev) != 4) ok = 0;
            adj[eu] |= (1U << ev); adj[ev] |= (1U << eu);
        }
        REC(ok);
    }
    /* Heawood */
    {
        static const int offs[3] = {0, 1, 3};
        int eu_arr[21], ev_arr[21], ecnt = 0, l, j, ok = 1;
        uint32_t adj[14];
        for (j = 0; j < 14; ++j) adj[j] = 0U;
        for (l = 0; l < 7; ++l) {
            for (j = 0; j < 3; ++j) {
                int eu = (l + offs[j]) % 7;
                int ev = 7 + l;
                eu_arr[ecnt] = eu;
                ev_arr[ecnt] = ev;
                adj[eu] |= (1U << ev);
                adj[ev] |= (1U << eu);
                ecnt += 1;
            }
        }
        for (j = 0; j < 21; ++j) {
            int eu = eu_arr[j], ev = ev_arr[j];
            adj[eu] ^= (1U << ev); adj[ev] ^= (1U << eu);
            if (bfs_dist(14, adj, eu, ev) != 5) ok = 0;
            adj[eu] |= (1U << ev); adj[ev] |= (1U << eu);
        }
        REC(ok && ecnt == 21);
    }
    /* PG(2, q) scaling */
    {
        static const int64_t qs[3] = {2, 3, 5};
        int i;
        for (i = 0; i < 3; ++i) {
            int64_t qv = qs[i];
            int64_t pts = qv * qv + qv + 1;
            int64_t n_pg = 2 * pts;
            int64_t m_pg = (qv + 1) * pts;
            REC(m_pg * m_pg * 8 > n_pg * n_pg * n_pg);
        }
    }

    /* Suite 6 (8 checks): Stretch-3 Clique-Barrier Witness */
    {
        int t_val;
        for (t_val = 2; t_val <= 5; ++t_val) {
            int m_side = 2 * t_val;
            int n_tot = 2 * m_side;
            uint32_t adj1[24], adj2[24];
            int e1_cnt = 0, e2_cnt = 0, u, v, i, disj_ok, dist_ok = 1;
            for (i = 0; i < n_tot; ++i) { adj1[i] = 0U; adj2[i] = 0U; }
            for (u = 0; u < m_side; ++u) {
                for (v = 0; v < m_side; ++v) {
                    int diff = (v - u + m_side) % m_side;
                    int rv = m_side + v;
                    if (diff < t_val) {
                        adj1[u] |= (1U << rv);
                        adj1[rv] |= (1U << u);
                        e1_cnt += 1;
                    } else {
                        adj2[u] |= (1U << rv);
                        adj2[rv] |= (1U << u);
                        e2_cnt += 1;
                    }
                }
            }
            disj_ok = (e1_cnt == 2 * t_val * t_val) && (e2_cnt == 2 * t_val * t_val);
            for (i = 0; i < n_tot; ++i) {
                if ((adj1[i] & adj2[i]) != 0U) disj_ok = 0;
            }
            REC(disj_ok);
            for (u = 0; u < m_side; ++u) {
                for (v = 0; v < m_side; ++v) {
                    int rv = m_side + v;
                    if ((adj1[u] >> rv) & 1U) {
                        if (bfs_dist(n_tot, adj2, u, rv) != 3) dist_ok = 0;
                    } else {
                        if (bfs_dist(n_tot, adj1, u, rv) != 3) dist_ok = 0;
                    }
                }
            }
            if (neg_mode == 3 && t_val == 3) dist_ok = !dist_ok;
            REC(dist_ok);
        }
    }

    printf("KPS_2611_06626_FAULT_STREAM_DIST_VERIFIER\n");
    printf("CHECKS_PASSED=%d/%d\n", passed, total);
    printf("FNV1A_64=%016llx\n", (unsigned long long)fnv);
    if (passed == total && total == 60) {
        printf("STATUS=PASS_ALL\n");
        return 0;
    }
    printf("STATUS=FAIL\n");
    return 1;
#undef REC
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    }
    return run_all(neg);
}
