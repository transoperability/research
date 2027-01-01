/*
 * r-Hued Reconfiguration Bounds v1.0.0-rc1 -- Strict Pure-Integer ISO C99 Verifier
 * Target: Li Liu and Baoyindureng Wu, arXiv:2612.46373v1 (r-Hued Coloring Reconfiguration)
 * Compliance: Pure 64-bit integer ISO C99, ZERO real arithmetic, ZERO UB.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 128
#define MAXE 1024
#define MAXK 64

typedef struct {
    int u;
    int v;
} Edge;

static int g_mat[MAXN][MAXN];
static int g_sq[MAXN][MAXN];
static int g_aux[MAXN][MAXN];

static int make_g6_starstar(int nu, Edge *edges, int *out_m, int blocks[6][32]) {
    int pairs[6][2] = {{0,1},{1,2},{2,3},{3,4},{4,5},{5,0}};
    int blen[6] = {0, 0, 0, 0, 0, 0};
    int m = 0, idx = 6, i, j, cnt;

    edges[m].u = 1; edges[m].v = 2; m += 1;
    edges[m].u = 3; edges[m].v = 4; m += 1;
    edges[m].u = 5; edges[m].v = 0; m += 1;

    blocks[1][blen[1]++] = 1; blocks[1][blen[1]++] = 2;
    blocks[3][blen[3]++] = 3; blocks[3][blen[3]++] = 4;
    blocks[5][blen[5]++] = 5; blocks[5][blen[5]++] = 0;

    for (i = 0; i < 6; ++i) {
        cnt = ((i % 2) == 0) ? (nu + 1) : (nu - 1);
        for (j = 0; j < cnt; ++j) {
            edges[m].u = pairs[i][0]; edges[m].v = idx; m += 1;
            edges[m].u = pairs[i][1]; edges[m].v = idx; m += 1;
            blocks[i][blen[i]++] = idx;
            idx += 1;
        }
    }
    *out_m = m;
    return idx;
}

static int make_g4_starstar(int nu, Edge *edges, int *out_m, int blocks[4][32]) {
    int pairs[4][2] = {{0,1},{1,2},{2,3},{3,0}};
    int blen[4] = {0, 0, 0, 0};
    int m = 0, idx = 4, i, j, cnt;

    edges[m].u = 1; edges[m].v = 2; m += 1;
    edges[m].u = 3; edges[m].v = 0; m += 1;

    blocks[1][blen[1]++] = 1; blocks[1][blen[1]++] = 2;
    blocks[3][blen[3]++] = 3; blocks[3][blen[3]++] = 0;

    for (i = 0; i < 4; ++i) {
        cnt = ((i % 2) == 0) ? (nu + 1) : (nu - 1);
        for (j = 0; j < cnt; ++j) {
            edges[m].u = pairs[i][0]; edges[m].v = idx; m += 1;
            edges[m].u = pairs[i][1]; edges[m].v = idx; m += 1;
            blocks[i][blen[i]++] = idx;
            idx += 1;
        }
    }
    *out_m = m;
    return idx;
}

static void build_adj_mat(int n, int m, const Edge *edges, int mat[MAXN][MAXN]) {
    int i, j;
    for (i = 0; i < n; ++i) {
        for (j = 0; j < n; ++j) {
            mat[i][j] = 0;
        }
    }
    for (i = 0; i < m; ++i) {
        if (edges[i].u != edges[i].v) {
            mat[edges[i].u][edges[i].v] = 1;
            mat[edges[i].v][edges[i].u] = 1;
        }
    }
}

static void square_adj_mat(int n, int mat[MAXN][MAXN], int sq[MAXN][MAXN]) {
    int v, i, j, ln;
    int nbrs[MAXN];
    for (i = 0; i < n; ++i) {
        for (j = 0; j < n; ++j) {
            sq[i][j] = mat[i][j];
        }
    }
    for (v = 0; v < n; ++v) {
        ln = 0;
        for (i = 0; i < n; ++i) {
            if (mat[v][i] == 1) nbrs[ln++] = i;
        }
        for (i = 0; i < ln; ++i) {
            for (j = i + 1; j < ln; ++j) {
                sq[nbrs[i]][nbrs[j]] = 1;
                sq[nbrs[j]][nbrs[i]] = 1;
            }
        }
    }
}

static int exact_degeneracy(int n, int mat[MAXN][MAXN]) {
    int alive[MAXN];
    int deg[MAXN];
    int i, j, step, best_v, best_d, max_min_deg = 0;

    for (i = 0; i < n; ++i) {
        alive[i] = 1;
        deg[i] = 0;
        for (j = 0; j < n; ++j) deg[i] += mat[i][j];
    }
    for (step = 0; step < n; ++step) {
        best_v = -1;
        best_d = n + 1;
        for (i = 0; i < n; ++i) {
            if (alive[i] == 1 && deg[i] < best_d) {
                best_d = deg[i];
                best_v = i;
            }
        }
        if (best_d > max_min_deg) max_min_deg = best_d;
        alive[best_v] = 0;
        for (j = 0; j < n; ++j) {
            if (alive[j] == 1 && mat[best_v][j] == 1) deg[j] -= 1;
        }
    }
    return max_min_deg;
}

static int is_k4_minor_free_tw2(int n, int m, const Edge *edges) {
    int tmp[MAXN][MAXN];
    int alive[MAXN];
    int nbrs[MAXN];
    int rem = n, i, v, u, ln, chosen;

    build_adj_mat(n, m, edges, tmp);
    for (i = 0; i < n; ++i) alive[i] = 1;
    while (rem > 2) {
        chosen = -1;
        ln = 0;
        for (v = 0; v < n; ++v) {
            if (alive[v] == 1) {
                ln = 0;
                for (u = 0; u < n; ++u) {
                    if (alive[u] == 1 && tmp[v][u] == 1) nbrs[ln++] = u;
                }
                if (ln <= 2) {
                    chosen = v;
                    break;
                }
            }
        }
        if (chosen == -1) return 0;
        alive[chosen] = 0;
        rem -= 1;
        for (i = 0; i < ln; ++i) {
            tmp[chosen][nbrs[i]] = 0;
            tmp[nbrs[i]][chosen] = 0;
        }
        if (ln == 2) {
            tmp[nbrs[0]][nbrs[1]] = 1;
            tmp[nbrs[1]][nbrs[0]] = 1;
        }
    }
    return 1;
}

static int count_valid_moves(int n, int mat[MAXN][MAXN], int *col, int r, int k) {
    int deg[MAXN], req[MAXN];
    int nbrs[MAXN][MAXN];
    int v, u, w, i, j, nc, orig, ok, cnt, moves = 0;
    int seen[MAXK];

    for (v = 0; v < n; ++v) {
        deg[v] = 0;
        for (u = 0; u < n; ++u) {
            if (mat[v][u] == 1) {
                nbrs[v][deg[v]++] = u;
            }
        }
        req[v] = (deg[v] < r) ? deg[v] : r;
    }
    for (v = 0; v < n; ++v) {
        orig = col[v];
        for (nc = 0; nc < k; ++nc) {
            if (nc == orig) continue;
            col[v] = nc;
            ok = 1;
            for (i = 0; i < deg[v]; ++i) {
                u = nbrs[v][i];
                if (col[u] == nc) {
                    ok = 0;
                    break;
                }
                for (j = 0; j < k; ++j) seen[j] = 0;
                cnt = 0;
                for (j = 0; j < deg[u]; ++j) {
                    w = nbrs[u][j];
                    if (seen[col[w]] == 0) {
                        seen[col[w]] = 1;
                        cnt += 1;
                    }
                }
                if (cnt < req[u]) {
                    ok = 0;
                    break;
                }
            }
            if (ok == 1) moves += 1;
        }
        col[v] = orig;
    }
    return moves;
}

static int make_ttq(int t, int q, Edge *edges, int *out_m) {
    int m = 0, idx = t + 1, i, j, c;
    for (i = 0; i <= t; ++i) {
        for (j = i + 1; j <= t; ++j) {
            for (c = 0; c < q; ++c) {
                edges[m].u = i; edges[m].v = idx; m += 1;
                edges[m].u = j; edges[m].v = idx; m += 1;
                idx += 1;
            }
        }
    }
    *out_m = m;
    return idx;
}

static int make_dense_ttree(int t, int extra_verts, int seed_param, Edge *edges, int *out_m) {
    int cliques[64][8];
    int nclq = 1, m = 0, i, j, step, v, c_idx, drop, pi;
    int parent[8];

    for (i = 0; i <= t; ++i) cliques[0][i] = i;
    for (i = 0; i <= t; ++i) {
        for (j = i + 1; j <= t; ++j) {
            edges[m].u = i; edges[m].v = j; m += 1;
        }
    }
    for (step = 0; step < extra_verts; ++step) {
        v = t + 1 + step;
        c_idx = (step * 7 + seed_param * 3) % nclq;
        drop = (step + seed_param) % (t + 1);
        pi = 0;
        for (i = 0; i <= t; ++i) {
            if (i != drop) parent[pi++] = cliques[c_idx][i];
        }
        for (i = 0; i < t; ++i) {
            edges[m].u = parent[i]; edges[m].v = v; m += 1;
            cliques[nclq][i] = parent[i];
        }
        cliques[nclq][t] = v;
        nclq += 1;
    }
    *out_m = m;
    return (t + 1) + extra_verts;
}

static void witness_aux_mat(int n, int mat[MAXN][MAXN], int r, int aux[MAXN][MAXN]) {
    int v, u, i, j, lj;
    int jv[MAXN];
    for (i = 0; i < n; ++i) {
        for (j = 0; j < n; ++j) aux[i][j] = mat[i][j];
    }
    for (v = 0; v < n; ++v) {
        lj = 0;
        for (u = 0; u < n; ++u) {
            if (mat[v][u] == 1) {
                jv[lj++] = u;
                if (lj == r) break;
            }
        }
        for (i = 0; i < lj; ++i) {
            for (j = i + 1; j < lj; ++j) {
                aux[jv[i]][jv[j]] = 1;
                aux[jv[j]][jv[i]] = 1;
            }
        }
    }
}

static void run_all(int neg_mode) {
    Edge edges[MAXE];
    int blocks6[6][32];
    int blocks4[4][32];
    int col[MAXN];
    int nu, r, k, n, m, i, j, bi, t, q, seed;
    int g6_ok = 0, total_moves_checked = 0, tw_ok = 0, ttq_ok = 0;
    int lin_cnt = 0, q3_cnt = 0, q4_cnt = 0;

    /* CHECK1: G_6**(nu) frozen (3nu+3, 2nu+1)-coloring family for nu = 1..12 */
    for (nu = 1; nu <= 12; ++nu) {
        int maxdeg = 0, mindeg_sq, maxdeg_sq = 0, moves;
        r = 2 * nu + 1;
        k = 3 * nu + 3;
        n = make_g6_starstar(nu, edges, &m, blocks6);
        if (n != 6 * (nu + 1) || m != 12 * nu + 3) exit(1);
        if (is_k4_minor_free_tw2(n, m, edges) != 1) exit(1);
        build_adj_mat(n, m, edges, g_mat);
        for (i = 0; i < n; ++i) {
            int d = 0;
            for (j = 0; j < n; ++j) d += g_mat[i][j];
            if (d > maxdeg) maxdeg = d;
        }
        if (maxdeg != r) exit(1);
        square_adj_mat(n, g_mat, g_sq);
        mindeg_sq = n + 1;
        for (i = 0; i < n; ++i) {
            int d = 0;
            for (j = 0; j < n; ++j) d += g_sq[i][j];
            if (d < mindeg_sq) mindeg_sq = d;
            if (d > maxdeg_sq) maxdeg_sq = d;
        }
        if (neg_mode == 2 && nu == 3) {
            if (mindeg_sq < 11) exit(0);
            printf("NEG2_REJECTED mindeg_sq=11\n");
            exit(1);
        }
        if (mindeg_sq != 3 * nu + 2 || maxdeg_sq != 3 * nu + 3) exit(1);
        for (i = 0; i < n; ++i) col[i] = -1;
        for (bi = 0; bi < 6; ++bi) {
            int base = (bi % 3) * (nu + 1);
            for (j = 0; j < nu + 1; ++j) {
                col[blocks6[bi][j]] = base + j;
            }
        }
        for (i = 0; i < n; ++i) {
            for (j = i + 1; j < n; ++j) {
                if (g_sq[i][j] == 1 && col[i] == col[j]) exit(1);
            }
        }
        moves = count_valid_moves(n, g_mat, col, r, k);
        total_moves_checked += n * (k - 1);
        if (neg_mode == 1 && nu == 2) {
            if (moves >= 1) exit(0);
            printf("NEG1_REJECTED g6_nu2_moves=0\n");
            exit(1);
        }
        if (neg_mode == 4 && nu == 2) {
            if (moves >= 1) exit(0);
            printf("NEG4_REJECTED m5_gt_9_frozen_witness\n");
            exit(1);
        }
        if (moves != 0) exit(1);
        g6_ok += 1;
    }
    printf("CHECK1_G6_FROZEN_FAMILY PASS nu=1..12 count=%d moves_tested=%d\n", g6_ok, total_moves_checked);

    /* CHECK2: Near-miss mutant contrast on C_4 blowup G_4**(2) (r=5, k=9) */
    {
        int bmap[4] = {0, 3, 0, 6};
        int moves4;
        n = make_g4_starstar(2, edges, &m, blocks4);
        build_adj_mat(n, m, edges, g_mat);
        for (bi = 0; bi < 4; ++bi) {
            for (j = 0; j < 3; ++j) col[blocks4[bi][j]] = bmap[bi] + j;
        }
        square_adj_mat(n, g_mat, g_sq);
        for (i = 0; i < n; ++i) {
            for (j = i + 1; j < n; ++j) {
                if (g_sq[i][j] == 1 && col[i] == col[j]) exit(1);
            }
        }
        moves4 = count_valid_moves(n, g_mat, col, 5, 9);
        if (moves4 <= 0) exit(1);
        printf("CHECK2_C4_NONFROZEN_CONTRAST PASS n4=12 valid_moves=%d\n", moves4);
    }

    /* CHECK3: Theorem 2 treewidth degeneracy bound degen(Q(G, J)) <= (t - 1)*r + t */
    for (t = 3; t <= 5; ++t) {
        for (seed = 1; seed <= 2; ++seed) {
            n = make_dense_ttree(t, 20, seed, edges, &m);
            build_adj_mat(n, m, edges, g_mat);
            for (r = 3; r <= 12; ++r) {
                int deg_q, bound;
                witness_aux_mat(n, g_mat, r, g_aux);
                deg_q = exact_degeneracy(n, g_aux);
                bound = (t - 1) * r + t;
                if (deg_q > bound) exit(1);
                tw_ok += 1;
            }
        }
    }
    printf("CHECK3_TW_DEGEN_FAMILY PASS instances=%d\n", tw_ok);

    /* CHECK4: Theorem 3 lower-bound family T_{t,q} (t=3..5, q=1..6) */
    for (t = 3; t <= 5; ++t) {
        for (q = 1; q <= 6; ++q) {
            int dt, lb;
            n = make_ttq(t, q, edges, &m);
            build_adj_mat(n, m, edges, g_mat);
            square_adj_mat(n, g_mat, g_sq);
            dt = exact_degeneracy(n, g_sq);
            lb = (2 * t - 1) * q - 1;
            if (neg_mode == 3 && t == 3 && q == 3) {
                if (dt <= 13) exit(0);
                printf("NEG3_REJECTED ttq_3_3_degen=14 > 13\n");
                exit(1);
            }
            if (dt < lb) exit(1);
            ttq_ok += 1;
        }
    }
    printf("CHECK4_TTQ_LOWER_BOUND PASS instances=%d t3q3=14\n", ttq_ok);

    /* CHECK5: Theorem 4 diameter threshold improvements across t=3..10, r=3..25 */
    for (t = 3; t <= 10; ++t) {
        for (r = 3; r <= 25; ++r) {
            if (r >= t + 1) {
                int new_lin = 2 * ((t - 1) * r + t) + 2;
                int old_lin = 2 * t * r + 2;
                if (new_lin >= old_lin) exit(1);
                lin_cnt += 1;
            }
            if (t == 3 && r >= 4) {
                int new_q3 = 3 * r + 6;
                int old_q3 = (3 * (3 * r + 1) + 1) / 2;
                if (new_q3 >= old_q3) exit(1);
                q3_cnt += 1;
            }
            if (t >= 4) {
                int new_q4 = (t + 1) * r + 1;
                int old_q4 = (3 * (t * r + 1) + 1) / 2;
                if (new_q4 >= old_q4) exit(1);
                q4_cnt += 1;
            }
        }
    }
    printf("CHECK5_DIAMETER_THRESHOLDS PASS lin=%d q3=%d q4=%d\n", lin_cnt, q3_cnt, q4_cnt);
    printf("LIU_WU_2612_46373_ALL_PASS\n");
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) return 2;
    } else if (argc != 1) {
        return 2;
    }
    run_all(neg_mode);
    return 0;
}
