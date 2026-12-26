/*
 * Pure integer C99 verifier:
 * Exact Two-Round m'-to-(Delta+1) Color Reduction Threshold for All Delta >= 4
 * (Question of Kashyap, Huszar, Kerber, and Maus, arXiv:2612.21141v1, Section 7).
 *
 * Strictly zero non-integer types or library calls.
 * Byte-identical stdout and FNV-1a 64-bit hash to the Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

#define DELTA_SWEEP_MAX 20
#define DELTA4_EXPECTED_MULTISETS 2640
#define DELTA5_EXPECTED_MULTISETS 11583

typedef struct {
    int n_sets;
    int sets[4];
} Coll;

typedef struct {
    int n_cols;
    Coll cols[3];
} Label;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (val & 0xFFULL);
        h *= FNV_PRIME;
        val >>= 8;
    }
    return h;
}

static int popcnt(int x) {
    int c = 0;
    while (x) {
        c += (x & 1);
        x >>= 1;
    }
    return c;
}

static int fact12_wmin(int delta, int k, int d) {
    if (d >= delta - k + 1) {
        return 1;
    }
    return delta - d;
}

static int fact12_profile_ok(int delta, int k, const int *tup) {
    int sum = 0;
    int i, j;
    for (i = 0; i < k; i++) {
        sum += tup[i];
    }
    if (sum > delta + 1) {
        return 0;
    }
    for (i = 0; i < k; i++) {
        int wi = fact12_wmin(delta, k, tup[i]);
        for (j = i + 1; j < k; j++) {
            int wj = fact12_wmin(delta, k, tup[j]);
            if (wi + wj > delta + 1) {
                return 0;
            }
        }
    }
    return 1;
}

typedef struct {
    int count;
    int first[8];
} SweepRes;

static void bt_fact12(int delta, int k, int idx, int rem, int mx, int *cur, SweepRes *res) {
    int lim, v, i, ok, wv;
    if (idx == k) {
        if (res->count == 0) {
            for (i = 0; i < k; i++) {
                res->first[i] = cur[i];
            }
        }
        res->count++;
        return;
    }
    lim = (rem < mx) ? rem : mx;
    for (v = lim; v >= 0; v--) {
        wv = fact12_wmin(delta, k, v);
        ok = 1;
        for (i = 0; i < idx; i++) {
            if (fact12_wmin(delta, k, cur[i]) + wv > delta + 1) {
                ok = 0;
                break;
            }
        }
        if (ok) {
            cur[idx] = v;
            bt_fact12(delta, k, idx + 1, rem - v, v, cur, res);
        }
    }
}

static SweepRes count_fact12_profiles(int delta, int k) {
    SweepRes res;
    int cur[8];
    memset(&res, 0, sizeof(res));
    bt_fact12(delta, k, 0, delta + 1, delta + 1, cur, &res);
    return res;
}

static int edge_ok(const Label *y1, const Label *y2) {
    int i, j, a, b;
    for (i = 0; i < y1->n_cols; i++) {
        for (j = 0; j < y2->n_cols; j++) {
            int found = 0;
            for (a = 0; a < y1->cols[i].n_sets; a++) {
                for (b = 0; b < y2->cols[j].n_sets; b++) {
                    if ((y1->cols[i].sets[a] & y2->cols[j].sets[b]) == 0) {
                        found = 1;
                        break;
                    }
                }
                if (found) break;
            }
            if (!found) return 0;
        }
    }
    return 1;
}

static int inter_nonempty(const Coll *const *cols, int n, int idx, int mask) {
    int i;
    if (mask == 0) return 0;
    if (idx == n) return 1;
    for (i = 0; i < cols[idx]->n_sets; i++) {
        if (!inter_nonempty(cols, n, idx + 1, mask & cols[idx]->sets[i])) {
            return 0;
        }
    }
    return 1;
}

static int find_witness_dfs(const Label *const *ys, int n, int pos, int full_mask, const Coll **chosen) {
    int i;
    if (pos == n) {
        return inter_nonempty(chosen, n, 0, full_mask);
    }
    for (i = 0; i < ys[pos]->n_cols; i++) {
        chosen[pos] = &ys[pos]->cols[i];
        if (find_witness_dfs(ys, n, pos + 1, full_mask, chosen)) {
            return 1;
        }
    }
    return 0;
}

static void set_one_col(Label *y, int s0) {
    y->n_cols = 1;
    y->cols[0].n_sets = 1;
    y->cols[0].sets[0] = s0;
}

static void build_o4(Label o[9][9], int corrupt_neg1) {
    int u, v;
    memset(o, 0, sizeof(Label) * 81);
    for (u = 0; u < 8; u++) {
        for (v = 0; v < 8; v++) {
            if (u == v) continue;
            if (u < 5) {
                set_one_col(&o[u][v], 1 << u);
            } else if (v < 5) {
                set_one_col(&o[u][v], 31 ^ (1 << v));
            }
        }
    }
    /* (5,6): {1}, {2}, {20,24} */
    o[5][6].n_cols = 3;
    o[5][6].cols[0].n_sets = 1; o[5][6].cols[0].sets[0] = 1;
    o[5][6].cols[1].n_sets = 1; o[5][6].cols[1].sets[0] = 2;
    o[5][6].cols[2].n_sets = 2; o[5][6].cols[2].sets[0] = 20; o[5][6].cols[2].sets[1] = 24;

    /* (6,5) */
    o[6][5].n_cols = 3;
    o[6][5].cols[0].n_sets = 1; o[6][5].cols[0].sets[0] = 4;
    o[6][5].cols[1].n_sets = 1; o[6][5].cols[1].sets[0] = 8;
    if (corrupt_neg1) {
        o[6][5].cols[2].n_sets = 4;
        o[6][5].cols[2].sets[0] = 7;  o[6][5].cols[2].sets[1] = 11;
        o[6][5].cols[2].sets[2] = 13; o[6][5].cols[2].sets[3] = 14;
    } else {
        o[6][5].cols[2].n_sets = 3;
        o[6][5].cols[2].sets[0] = 11; o[6][5].cols[2].sets[1] = 29; o[6][5].cols[2].sets[2] = 30;
    }

    /* (5,7) */
    o[5][7].n_cols = 3;
    o[5][7].cols[0].n_sets = 1; o[5][7].cols[0].sets[0] = 1;
    o[5][7].cols[1].n_sets = 1; o[5][7].cols[1].sets[0] = 2;
    o[5][7].cols[2].n_sets = 2; o[5][7].cols[2].sets[0] = 12; o[5][7].cols[2].sets[1] = 20;

    /* (7,5) */
    o[7][5].n_cols = 2;
    o[7][5].cols[0].n_sets = 1; o[7][5].cols[0].sets[0] = 16;
    o[7][5].cols[1].n_sets = 4;
    o[7][5].cols[1].sets[0] = 7;  o[7][5].cols[1].sets[1] = 11;
    o[7][5].cols[1].sets[2] = 13; o[7][5].cols[1].sets[3] = 14;

    /* (6,7) */
    o[6][7].n_cols = 3;
    o[6][7].cols[0].n_sets = 1; o[6][7].cols[0].sets[0] = 4;
    o[6][7].cols[1].n_sets = 1; o[6][7].cols[1].sets[0] = 8;
    o[6][7].cols[2].n_sets = 2; o[6][7].cols[2].sets[0] = 3; o[6][7].cols[2].sets[1] = 17;

    /* (7,6) */
    o[7][6] = o[7][5];
}

static void build_o5(Label o[9][9], int corrupt_neg2) {
    int u, v;
    memset(o, 0, sizeof(Label) * 81);
    for (u = 0; u < 9; u++) {
        for (v = 0; v < 9; v++) {
            if (u == v) continue;
            if (u < 6) {
                set_one_col(&o[u][v], 1 << u);
            } else if (v < 6) {
                set_one_col(&o[u][v], 63 ^ (1 << v));
            }
        }
    }
    /* (6,7) and (6,8) */
    o[6][8].n_cols = 3;
    o[6][8].cols[0].n_sets = 1; o[6][8].cols[0].sets[0] = 1;
    o[6][8].cols[1].n_sets = 1; o[6][8].cols[1].sets[0] = 2;
    o[6][8].cols[2].n_sets = 4;
    o[6][8].cols[2].sets[0] = 28; o[6][8].cols[2].sets[1] = 44;
    o[6][8].cols[2].sets[2] = 52; o[6][8].cols[2].sets[3] = 56;
    o[6][7] = o[6][8];
    if (corrupt_neg2) {
        o[6][7].cols[2].n_sets = 3;
        o[6][7].cols[2].sets[0] = 28; o[6][7].cols[2].sets[1] = 44;
        o[6][7].cols[2].sets[2] = 52;
    }

    /* (7,6) and (7,8) */
    o[7][6].n_cols = 3;
    o[7][6].cols[0].n_sets = 1; o[7][6].cols[0].sets[0] = 4;
    o[7][6].cols[1].n_sets = 1; o[7][6].cols[1].sets[0] = 8;
    o[7][6].cols[2].n_sets = 4;
    o[7][6].cols[2].sets[0] = 19; o[7][6].cols[2].sets[1] = 35;
    o[7][6].cols[2].sets[2] = 49; o[7][6].cols[2].sets[3] = 50;
    o[7][8] = o[7][6];

    /* (8,6) and (8,7) */
    o[8][6].n_cols = 3;
    o[8][6].cols[0].n_sets = 1; o[8][6].cols[0].sets[0] = 16;
    o[8][6].cols[1].n_sets = 1; o[8][6].cols[1].sets[0] = 32;
    o[8][6].cols[2].n_sets = 4;
    o[8][6].cols[2].sets[0] = 7;  o[8][6].cols[2].sets[1] = 11;
    o[8][6].cols[2].sets[2] = 13; o[8][6].cols[2].sets[3] = 14;
    o[8][7] = o[8][6];
}

static int supp_mask(const Label *y, int full_mask) {
    int res = 0;
    int i, j;
    for (i = 0; i < y->n_cols; i++) {
        int inter = full_mask;
        for (j = 0; j < y->cols[i].n_sets; j++) {
            inter &= y->cols[i].sets[j];
        }
        res |= inter;
    }
    return res;
}

static int half_edge_width(const Label *y) {
    int best = 0;
    int i, j;
    for (i = 0; i < y->n_cols; i++) {
        int mn = 999;
        for (j = 0; j < y->cols[i].n_sets; j++) {
            int pc = popcnt(y->cols[i].sets[j]);
            if (pc < mn) mn = pc;
        }
        if (mn > best) best = mn;
    }
    return best;
}

static int gen_multisets_verify(
    int x, int d, int pos, int start, int n_nbr, const int *nbrs,
    int *tup, Label o[9][9], int full_mask, int *ms_cnt
) {
    int idx;
    if (pos == d) {
        const Label *ys[6] = {0};
        const Coll *chosen[6];
        (*ms_cnt)++;
        for (idx = 0; idx < d; idx++) {
            ys[idx] = &o[x][tup[idx]];
        }
        return find_witness_dfs(ys, d, 0, full_mask, chosen);
    }
    for (idx = start; idx < n_nbr; idx++) {
        tup[pos] = nbrs[idx];
        if (!gen_multisets_verify(x, d, pos + 1, idx, n_nbr, nbrs, tup, o, full_mask, ms_cnt)) {
            return 0;
        }
    }
    return 1;
}

static int verify_pi15(
    int delta, int m, int m_prime, Label o[9][9], int expected_ms,
    int *edge_out, int *ms_out
) {
    int full_mask = (1 << m) - 1;
    int u, v, d, x, y;
    int edge_cnt = 0;
    int ms_cnt = 0;
    for (u = 0; u < m_prime; u++) {
        for (v = u + 1; v < m_prime; v++) {
            edge_cnt++;
            if (!edge_ok(&o[u][v], &o[v][u])) {
                *edge_out = edge_cnt;
                *ms_out = 0;
                return 0;
            }
        }
    }
    for (d = 0; d <= delta; d++) {
        for (x = 0; x < m_prime; x++) {
            int nbrs[9];
            int n_nbr = 0;
            int tup[6];
            for (y = 0; y < m_prime; y++) {
                if (y != x) nbrs[n_nbr++] = y;
            }
            if (!gen_multisets_verify(x, d, 0, 0, n_nbr, nbrs, tup, o, full_mask, &ms_cnt)) {
                *edge_out = edge_cnt;
                *ms_out = ms_cnt;
                return 0;
            }
        }
    }
    *edge_out = edge_cnt;
    *ms_out = ms_cnt;
    return (ms_cnt == expected_ms);
}

#define MAX_N 40
#define MAX_DEG 6

static int run_2round_decoder(
    int delta, int m, Label o[9][9], int n,
    int deg[MAX_N], int adj[MAX_N][MAX_DEG], const int col[MAX_N], int out[MAX_N]
) {
    int full_mask = (1 << m) - 1;
    const Coll *chosen[MAX_N][MAX_DEG];
    int s_edge[MAX_N][MAX_DEG];
    int v, i, j, k;

    for (v = 0; v < n; v++) {
        const Label *ys[MAX_DEG];
        if (deg[v] > delta) return 0;
        for (i = 0; i < deg[v]; i++) {
            ys[i] = &o[col[v]][col[adj[v][i]]];
        }
        if (!find_witness_dfs(ys, deg[v], 0, full_mask, chosen[v])) {
            return 0;
        }
    }

    for (v = 0; v < n; v++) {
        for (i = 0; i < deg[v]; i++) {
            int u = adj[v][i];
            if (col[v] < col[u]) {
                int u_idx = -1;
                const Coll *cv = chosen[v][i];
                const Coll *cu;
                int a, b, found = 0;
                for (k = 0; k < deg[u]; k++) {
                    if (adj[u][k] == v) {
                        u_idx = k;
                        break;
                    }
                }
                if (u_idx < 0) return 0;
                cu = chosen[u][u_idx];
                for (a = 0; a < cv->n_sets; a++) {
                    for (b = 0; b < cu->n_sets; b++) {
                        if ((cv->sets[a] & cu->sets[b]) == 0) {
                            s_edge[v][i] = cv->sets[a];
                            s_edge[u][u_idx] = cu->sets[b];
                            found = 1;
                            break;
                        }
                    }
                    if (found) break;
                }
                if (!found) return 0;
            }
        }
    }

    for (v = 0; v < n; v++) {
        int mask = full_mask;
        int c = 0;
        for (i = 0; i < deg[v]; i++) {
            mask &= s_edge[v][i];
        }
        if (mask == 0) return 0;
        while ((mask & (1 << c)) == 0) c++;
        out[v] = c;
    }

    for (v = 0; v < n; v++) {
        if (out[v] < 0 || out[v] >= m) return 0;
        for (j = 0; j < deg[v]; j++) {
            if (out[v] == out[adj[v][j]]) return 0;
        }
    }
    return 1;
}

static int has_nbr(int adj[MAX_N][MAX_DEG], const int deg[MAX_N], int u, int v) {
    int i;
    for (i = 0; i < deg[u]; i++) {
        if (adj[u][i] == v) return 1;
    }
    return 0;
}

static int simulate_local_suite(
    int delta, int m, int m_prime, Label o[9][9],
    int *graphs_out, int *edges_out, uint64_t *h_io
) {
    int deg[MAX_N];
    int adj[MAX_N][MAX_DEG];
    int col[MAX_N];
    int out[MAX_N];
    int graphs_ok = 0;
    int total_edges = 0;
    int n1, n2, i, j, trial, step;
    uint32_t seed;

    /* 1. Clique K_{Delta+1} */
    n1 = delta + 1;
    for (i = 0; i < n1; i++) {
        deg[i] = 0;
        for (j = 0; j < n1; j++) {
            if (i != j) adj[i][deg[i]++] = j;
        }
        col[i] = m_prime - n1 + i;
    }
    if (!run_2round_decoder(delta, m, o, n1, deg, adj, col, out)) return 0;
    graphs_ok++;
    total_edges += (n1 * (n1 - 1)) / 2;
    for (i = 0; i < n1; i++) *h_io = fnv_mix(*h_io, (uint64_t)out[i]);

    /* 2. Complete bipartite K_{Delta, Delta} */
    n2 = 2 * delta;
    for (i = 0; i < delta; i++) {
        deg[i] = 0;
        for (j = 0; j < delta; j++) adj[i][deg[i]++] = delta + j;
        col[i] = m_prime - 1 - (i % 3);
    }
    for (i = 0; i < delta; i++) {
        deg[delta + i] = 0;
        for (j = 0; j < delta; j++) adj[delta + i][deg[delta + i]++] = j;
        col[delta + i] = i % m;
    }
    if (!run_2round_decoder(delta, m, o, n2, deg, adj, col, out)) return 0;
    graphs_ok++;
    total_edges += delta * delta;
    for (i = 0; i < n2; i++) *h_io = fnv_mix(*h_io, (uint64_t)out[i]);

    /* 3. 30 deterministic LCG max-degree-Delta graphs (N = 40) */
    seed = (uint32_t)(1234567 + delta * 97) & 0x7FFFFFFFU;
    for (trial = 0; trial < 30; trial++) {
        int n3 = 40;
        int e_cnt = 0;
        for (i = 0; i < n3; i++) {
            deg[i] = 0;
            col[i] = -1;
        }
        for (step = 0; step < n3 * delta * 3; step++) {
            int u, v;
            seed = (seed * 1103515245U + 12345U) & 0x7FFFFFFFU;
            u = (int)(seed % (uint32_t)n3);
            seed = (seed * 1103515245U + 12345U) & 0x7FFFFFFFU;
            v = (int)(seed % (uint32_t)n3);
            if (u != v && !has_nbr(adj, deg, u, v) && deg[u] < delta && deg[v] < delta) {
                adj[u][deg[u]++] = v;
                adj[v][deg[v]++] = u;
                e_cnt++;
            }
        }
        for (i = 0; i < n3; i++) {
            int used = 0;
            int rot = (i + trial) % 3;
            int order[16];
            int idx = 0;
            int picked = -1;
            for (j = 0; j < deg[i]; j++) {
                int u = adj[i][j];
                if (col[u] >= 0) used |= (1 << col[u]);
            }
            for (j = 0; j < 3; j++) {
                order[idx++] = m_prime - 1 - ((rot + j) % 3);
            }
            for (j = m - 1; j >= 0; j--) {
                order[idx++] = j;
            }
            for (j = 0; j < idx; j++) {
                if ((used & (1 << order[j])) == 0) {
                    picked = order[j];
                    break;
                }
            }
            if (picked < 0) return 0;
            col[i] = picked;
        }
        if (!run_2round_decoder(delta, m, o, n3, deg, adj, col, out)) return 0;
        graphs_ok++;
        total_edges += e_cnt;
        for (i = 0; i < n3; i++) *h_io = fnv_mix(*h_io, (uint64_t)out[i]);
    }

    *graphs_out = graphs_ok;
    *edges_out = total_edges;
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    int zero_count_ge6 = 0;
    SweepRes d4_k3, d5_k3, d5_k4;
    int delta;
    Label o4[9][9], o5[9][9];
    int e4, ms4, e5, ms5;
    int int4[3], w4[6], int5[3], w5[6];
    int g4, te4, g5, te5;
    int i;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) {
            fprintf(stderr, "BAD_NEGATIVE_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        fprintf(stderr, "USAGE: verify [--negative 1|2|3]\n");
        return 2;
    }

    if (neg_mode == 3) {
        int bad_tup[3] = {3, 2, 2};
        if (!fact12_profile_ok(6, 3, bad_tup)) {
            printf("NEG3_DETECTED_IMPOSSIBLE_PROFILE_DELTA6_K3\n");
            return 1;
        }
        return 0;
    }

    /* Part 1: Fact 1 + Fact 2 sweep */
    d4_k3 = count_fact12_profiles(4, 3);
    d5_k3 = count_fact12_profiles(5, 3);
    d5_k4 = count_fact12_profiles(5, 4);
    if (d4_k3.count != 3 || d5_k3.count != 2 || d5_k4.count != 1 ||
        d5_k4.first[0] != 2 || d5_k4.first[1] != 2 || d5_k4.first[2] != 2 || d5_k4.first[3] != 0) {
        printf("FAIL_FACT12_BASE\n");
        return 1;
    }
    for (delta = 3; delta <= DELTA_SWEEP_MAX; delta++) {
        int c3 = count_fact12_profiles(delta, 3).count;
        h = fnv_mix(h, (uint64_t)delta);
        h = fnv_mix(h, (uint64_t)c3);
        if (delta >= 6) {
            if (c3 != 0) {
                printf("FAIL_FACT12_DELTA_%d_K3=%d\n", delta, c3);
                return 1;
            }
            zero_count_ge6++;
        }
        if (delta >= 4) {
            int c4 = count_fact12_profiles(delta, 4).count;
            h = fnv_mix(h, (uint64_t)c4);
        }
    }
    if (zero_count_ge6 != 15) {
        printf("FAIL_ZERO_SWEEP_COUNT=%d\n", zero_count_ge6);
        return 1;
    }
    printf("PART1_FACT12_SWEEP: DELTA=3..%d ZERO_K3_GE6=%d/15 D4K3=%d D5K3=%d D5K4=%d PASS\n",
           DELTA_SWEEP_MAX, zero_count_ge6, d4_k3.count, d5_k3.count, d5_k4.count);

    /* Part 2: Delta = 4, 8 -> 5 */
    build_o4(o4, neg_mode == 1);
    if (!verify_pi15(4, 5, 8, o4, DELTA4_EXPECTED_MULTISETS, &e4, &ms4)) {
        printf("FAIL_PI15_D4\n");
        return 1;
    }
    int4[0] = popcnt(supp_mask(&o4[5][6], 31) & supp_mask(&o4[5][7], 31));
    int4[1] = popcnt(supp_mask(&o4[6][5], 31) & supp_mask(&o4[6][7], 31));
    int4[2] = popcnt(supp_mask(&o4[7][5], 31) & supp_mask(&o4[7][6], 31));
    w4[0] = half_edge_width(&o4[5][6]); w4[1] = half_edge_width(&o4[6][5]);
    w4[2] = half_edge_width(&o4[5][7]); w4[3] = half_edge_width(&o4[7][5]);
    w4[4] = half_edge_width(&o4[6][7]); w4[5] = half_edge_width(&o4[7][6]);
    if (int4[0] != 2 || int4[1] != 2 || int4[2] != 1 ||
        w4[0] != 2 || w4[1] != 3 || w4[2] != 2 || w4[3] != 3 || w4[4] != 2 || w4[5] != 3) {
        printf("FAIL_D4_PROFILE_OR_WIDTH\n");
        return 1;
    }
    h = fnv_mix(h, (uint64_t)e4);
    h = fnv_mix(h, (uint64_t)ms4);
    for (i = 0; i < 3; i++) h = fnv_mix(h, (uint64_t)int4[i]);
    for (i = 0; i < 6; i++) h = fnv_mix(h, (uint64_t)w4[i]);
    printf("PART2_PI15_D4_8TO5: EDGES=%d MULTISETS=%d PROFILE=(%d,%d,%d) WIDTHS=(%d,%d,%d,%d,%d,%d) PASS\n",
           e4, ms4, int4[0], int4[1], int4[2], w4[0], w4[1], w4[2], w4[3], w4[4], w4[5]);

    /* Part 3: Delta = 5, 9 -> 6 */
    build_o5(o5, neg_mode == 2);
    if (!verify_pi15(5, 6, 9, o5, DELTA5_EXPECTED_MULTISETS, &e5, &ms5)) {
        printf("FAIL_PI15_D5\n");
        return 1;
    }
    int5[0] = popcnt(supp_mask(&o5[6][7], 63) & supp_mask(&o5[6][8], 63));
    int5[1] = popcnt(supp_mask(&o5[7][6], 63) & supp_mask(&o5[7][8], 63));
    int5[2] = popcnt(supp_mask(&o5[8][6], 63) & supp_mask(&o5[8][7], 63));
    w5[0] = half_edge_width(&o5[6][7]); w5[1] = half_edge_width(&o5[7][6]);
    w5[2] = half_edge_width(&o5[6][8]); w5[3] = half_edge_width(&o5[8][6]);
    w5[4] = half_edge_width(&o5[7][8]); w5[5] = half_edge_width(&o5[8][7]);
    if (int5[0] != 2 || int5[1] != 2 || int5[2] != 2 ||
        w5[0] != 3 || w5[1] != 3 || w5[2] != 3 || w5[3] != 3 || w5[4] != 3 || w5[5] != 3) {
        printf("FAIL_D5_PROFILE_OR_WIDTH\n");
        return 1;
    }
    h = fnv_mix(h, (uint64_t)e5);
    h = fnv_mix(h, (uint64_t)ms5);
    for (i = 0; i < 3; i++) h = fnv_mix(h, (uint64_t)int5[i]);
    for (i = 0; i < 6; i++) h = fnv_mix(h, (uint64_t)w5[i]);
    printf("PART3_PI15_D5_9TO6: EDGES=%d MULTISETS=%d PROFILE=(%d,%d,%d) WIDTHS=(%d,%d,%d,%d,%d,%d) PASS\n",
           e5, ms5, int5[0], int5[1], int5[2], w5[0], w5[1], w5[2], w5[3], w5[4], w5[5]);

    /* Part 4: Direct two-step anonymous LOCAL protocol simulation */
    if (!simulate_local_suite(4, 5, 8, o4, &g4, &te4, &h)) {
        printf("FAIL_SIM_D4\n");
        return 1;
    }
    if (!simulate_local_suite(5, 6, 9, o5, &g5, &te5, &h)) {
        printf("FAIL_SIM_D5\n");
        return 1;
    }
    printf("PART4_LOCAL_2ROUND_SIM: D4_GRAPHS=%d D4_EDGES=%d D5_GRAPHS=%d D5_EDGES=%d PASS\n",
           g4, te4, g5, te5);

    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("ALL_PASS\n");
    return 0;
}
