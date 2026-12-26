#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME UINT64_C(1099511628211)

static uint64_t fnv_mix_u64(uint64_t h, uint64_t x) {
    uint64_t v = x;
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (v & UINT64_C(255))) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static uint64_t isqrt_ceil_u64(uint64_t x) {
    uint64_t lo = 0;
    uint64_t hi = 1;
    if (x == 0) return 0;
    while (hi * hi < x) {
        hi <<= 1;
    }
    while (lo + 1 < hi) {
        uint64_t mid = (lo + hi) >> 1;
        if (mid * mid >= x) {
            hi = mid;
        } else {
            lo = mid;
        }
    }
    return hi;
}

static void fail_msg(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

static void block_bounds(int m, int n, int *starts, int *sizes) {
    int cur = 0;
    int g;
    for (g = 0; g < n; ++g) {
        int sz = (m + g) / n;
        starts[g] = cur;
        sizes[g] = sz;
        cur += sz;
    }
}

static int vertex_block(int v, const int *starts, int n) {
    int g = 0;
    while (g + 1 < n && v >= starts[g + 1]) {
        g += 1;
    }
    return g;
}

static int edge_rank(int agent, int u, int v, int u0, int u1, int u2) {
    if (u == u0 && v == u1) {
        if (agent == 0) return 1;
        if (agent == 1) return 0;
        return agent;
    }
    if (u == u0 && v == u2) {
        if (agent == 1) return 2;
        if (agent == 2) return 1;
        return agent;
    }
    return agent;
}

typedef struct {
    int len;
    int verts[16];
} piece_t;

static int pieces_disjoint_on_graph(
    int i, const piece_t *pi, int j, const piece_t *pj,
    int adj[16][16], int u0, int u1, int u2, int drop_flip
) {
    int a, b;
    for (a = 0; a < pi->len; ++a) {
        for (b = 0; b < pj->len; ++b) {
            if (pi->verts[a] == pj->verts[b]) return 0;
        }
    }
    for (a = 0; a < pi->len; ++a) {
        int u = pi->verts[a];
        for (b = 0; b < pj->len; ++b) {
            int v = pj->verts[b];
            if (adj[u][v] != 0) {
                if (u < v) {
                    int ri = (drop_flip == 1 && u == u0 && v == u1) ? i : edge_rank(i, u, v, u0, u1, u2);
                    int rj = (drop_flip == 1 && u == u0 && v == u1) ? j : edge_rank(j, u, v, u0, u1, u2);
                    if (ri > rj) return 0;
                } else {
                    int rj = (drop_flip == 1 && v == u0 && u == u1) ? j : edge_rank(j, v, u, u0, u1, u2);
                    int ri = (drop_flip == 1 && v == u0 && u == u1) ? i : edge_rank(i, v, u, u0, u1, u2);
                    if (rj > ri) return 0;
                }
            }
        }
    }
    return 1;
}

static void build_pieces(
    int m, int n, const int *starts, const int *sizes, int extra_tail_m,
    piece_t pieces[6][16], int piece_cnt[6]
) {
    int i, v;
    for (i = 0; i < n; ++i) {
        int cnt = 0;
        piece_t *blk = &pieces[i][cnt++];
        blk->len = 0;
        for (v = starts[i]; v < starts[i] + sizes[i]; ++v) {
            blk->verts[blk->len++] = v;
        }
        if (i == 0) {
            for (v = m; v < extra_tail_m; ++v) {
                blk->verts[blk->len++] = v;
            }
        }
        for (v = 0; v < m; ++v) {
            if (v < starts[i] || v >= starts[i] + sizes[i]) {
                piece_t *sg = &pieces[i][cnt++];
                sg->len = 1;
                sg->verts[0] = v;
            }
        }
        piece_cnt[i] = cnt;
    }
}

static int count_disjoint_rec(
    int agent, int n, piece_t pieces[6][16], const int piece_cnt[6],
    int chosen[6], int adj[16][16], int u0, int u1, int u2, int drop_flip
) {
    int pidx, prev, total = 0;
    if (agent == n) return 1;
    for (pidx = 0; pidx < piece_cnt[agent]; ++pidx) {
        int ok = 1;
        for (prev = 0; prev < agent; ++prev) {
            if (!pieces_disjoint_on_graph(
                    prev, &pieces[prev][chosen[prev]],
                    agent, &pieces[agent][pidx],
                    adj, u0, u1, u2, drop_flip)) {
                ok = 0;
                break;
            }
        }
        if (ok) {
            chosen[agent] = pidx;
            total += count_disjoint_rec(agent + 1, n, pieces, piece_cnt, chosen, adj, u0, u1, u2, drop_flip);
        }
    }
    return total;
}

static uint64_t run_suite_a(uint64_t h, int neg_mode) {
    const uint64_t m_vals[5] = {4, 10, 20, 40, 60};
    uint64_t checked = 0;
    uint64_t n;
    int mi, ei;
    for (n = 2; n <= 8; ++n) {
        for (mi = 0; mi < 5; ++mi) {
            uint64_t m = m_vals[mi];
            uint64_t max_e = (m * (m - 1)) / 2;
            uint64_t m_list[4];
            m_list[0] = m - 1;
            m_list[1] = 2 * m;
            m_list[2] = 4 * m;
            m_list[3] = max_e;
            for (ei = 0; ei < 4; ++ei) {
                uint64_t M = m_list[ei];
                uint64_t S, t0, k, cur_k, r;
                if (M > max_e) continue;
                S = 2 * M + m;
                t0 = isqrt_ceil_u64(2 * (n - 1) * S + 1);
                if (neg_mode == 2 && n == 4 && m == 20 && M == 40) {
                    t0 = t0 - 1;
                }
                if (t0 * t0 < 2 * (n - 1) * S + 1) fail_msg("suite_a_init_potential");
                k = t0 + 2 * (n - 1);
                cur_k = k;
                for (r = 0; r < n - 1; ++r) {
                    uint64_t rem = n - 1 - r;
                    uint64_t cur_t = cur_k - 2 * rem;
                    uint64_t delta;
                    if (cur_t < 1 || cur_t * cur_t < 2 * rem * S + 1) {
                        fail_msg("suite_a_invariant");
                    }
                    delta = S / cur_k;
                    cur_k = cur_k - delta;
                }
                if (cur_k < 1) fail_msg("suite_a_final");
                h = fnv_mix_u64(h, cur_k);
                checked += 1;
            }
        }
    }
    h = fnv_mix_u64(h, checked);
    printf("SUITE_A PASS: potential_checks=%llu\n", (unsigned long long)checked);
    return h;
}

static uint64_t run_suite_b(uint64_t h, int neg_mode) {
    const int cases[11][2] = {
        {3, 3}, {3, 4}, {3, 5}, {3, 6}, {3, 7}, {3, 8}, {3, 9},
        {4, 4}, {4, 5}, {4, 6}, {4, 7}
    };
    int idx;
    uint64_t cnt = 0;
    for (idx = 0; idx < 11; ++idx) {
        int n = cases[idx][0];
        int m = cases[idx][1];
        int starts[6] = {0}, sizes[6] = {0};
        int adj[16][16];
        piece_t pieces[6][16];
        int piece_cnt[6], chosen[6];
        int u, v, g, edges = 0, saved = 0, km_edges, drop_flip, bad;
        int u0, u1, u2;

        block_bounds(m, n, starts, sizes);
        u0 = starts[0];
        u1 = starts[1] + sizes[1] - 1;
        u2 = starts[2];
        memset(adj, 0, sizeof(adj));
        for (u = 0; u < m; ++u) {
            int gu = vertex_block(u, starts, n);
            for (v = u + 1; v < m; ++v) {
                int gv = vertex_block(v, starts, n);
                if (gu != gv || (gu == 0 && u == u0) || (gu == 1 && v == u1) || (gu >= 2 && v == u + 1)) {
                    adj[u][v] = 1;
                    adj[v][u] = 1;
                    edges += 1;
                }
            }
        }
        for (g = 0; g < n; ++g) {
            int sg = sizes[g];
            if (sg >= 2) {
                saved += ((sg - 1) * (sg - 2)) / 2;
            }
        }
        km_edges = (m * (m - 1)) / 2;
        if (edges + saved != km_edges) fail_msg("suite_b_edge_formula");
        build_pieces(m, n, starts, sizes, m, pieces, piece_cnt);
        drop_flip = (neg_mode == 1 && n == 3 && m == 6) ? 1 : 0;
        bad = count_disjoint_rec(0, n, pieces, piece_cnt, chosen, adj, u0, u1, u2, drop_flip);
        if (bad != 0) fail_msg("suite_b_disjoint_tuple_found");
        h = fnv_mix_u64(h, (uint64_t)n);
        h = fnv_mix_u64(h, (uint64_t)m);
        h = fnv_mix_u64(h, (uint64_t)edges);
        h = fnv_mix_u64(h, (uint64_t)saved);
        cnt += 1;
    }
    printf("SUITE_B PASS: b_n_m_exhaustive=%llu\n", (unsigned long long)cnt);
    return h;
}

static uint64_t run_suite_c(uint64_t h, int neg_mode) {
    const int cases[7][3] = {
        {3, 4, 6}, {3, 5, 8}, {3, 6, 10}, {3, 7, 12},
        {4, 4, 6}, {4, 5, 8}, {4, 6, 9}
    };
    int idx;
    uint64_t cnt = 0;
    for (idx = 0; idx < 7; ++idx) {
        int n = cases[idx][0];
        int r = cases[idx][1];
        int m = cases[idx][2];
        int starts[6] = {0}, sizes[6] = {0};
        int adj[16][16];
        piece_t pieces[6][16];
        int piece_cnt[6], chosen[6];
        int u, v, prev, edges = 0, expected_edges, drop_flip, bad;
        int u0, u1, u2;
        uint64_t lb, ub;

        block_bounds(r, n, starts, sizes);
        u0 = starts[0];
        u1 = starts[1] + sizes[1] - 1;
        u2 = starts[2];
        memset(adj, 0, sizeof(adj));
        for (u = 0; u < r; ++u) {
            for (v = u + 1; v < r; ++v) {
                adj[u][v] = 1;
                adj[v][u] = 1;
                edges += 1;
            }
        }
        prev = u0;
        for (v = r; v < m; ++v) {
            adj[prev][v] = 1;
            adj[v][prev] = 1;
            edges += 1;
            prev = v;
        }
        expected_edges = (r * (r - 1)) / 2 + (m - r);
        if (edges != expected_edges) fail_msg("suite_c_edge_count");
        build_pieces(r, n, starts, sizes, m, pieces, piece_cnt);
        drop_flip = (neg_mode == 3 && n == 3 && r == 5 && m == 8) ? 1 : 0;
        bad = count_disjoint_rec(0, n, pieces, piece_cnt, chosen, adj, u0, u1, u2, drop_flip);
        if (bad != 0) fail_msg("suite_c_disjoint_tuple_found");
        lb = (uint64_t)(((n - 1) * r) / n + 2);
        ub = isqrt_ceil_u64(2 * (uint64_t)(n - 1) * (2 * (uint64_t)edges + (uint64_t)m) + 1) + 2 * (uint64_t)(n - 1);
        if (lb > ub) fail_msg("suite_c_sandwich");
        h = fnv_mix_u64(h, (uint64_t)n);
        h = fnv_mix_u64(h, (uint64_t)r);
        h = fnv_mix_u64(h, (uint64_t)m);
        h = fnv_mix_u64(h, (uint64_t)edges);
        h = fnv_mix_u64(h, lb);
        h = fnv_mix_u64(h, ub);
        cnt += 1;
    }
    printf("SUITE_C PASS: sparse_clique_tail=%llu\n", (unsigned long long)cnt);
    return h;
}

static uint64_t run_suite_d(uint64_t h) {
    uint64_t cnt = 0;
    uint64_t n, r;
    for (n = 3; n <= 7; ++n) {
        for (r = n; r < 25; ++r) {
            uint64_t lb = ((n - 1) * r) / n + 2;
            uint64_t tw_ub = (n - 1) * r + 1;
            uint64_t fvs_ub = n + (r - 2);
            if (lb > tw_ub || lb > fvs_ub) fail_msg("suite_d_barrier_consistency");
            h = fnv_mix_u64(h, lb);
            h = fnv_mix_u64(h, tw_ub);
            h = fnv_mix_u64(h, fvs_ub);
            cnt += 1;
        }
    }
    printf("SUITE_D PASS: barrier_checks=%llu\n", (unsigned long long)cnt);
    return h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    if (argc > 1) {
        if (strcmp(argv[1], "--negative") == 0) {
            neg_mode = 1;
        } else if (strcmp(argv[1], "--negative2") == 0) {
            neg_mode = 2;
        } else if (strcmp(argv[1], "--negative3") == 0) {
            neg_mode = 3;
        } else {
            fail_msg("unknown_arg");
        }
    }
    h = run_suite_a(h, neg_mode);
    h = run_suite_b(h, neg_mode);
    h = run_suite_c(h, neg_mode);
    h = run_suite_d(h);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("ALL_SUITES_PASS\n");
    return 0;
}
