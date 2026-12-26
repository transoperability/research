/*
 * Pure-integer C99 exact search for Sakander Hayat & Murad ul Islam Khan
 * arXiv:2612.32925v1 Problem 5.1 (Section 5, p. 14).
 *
 * Exhaustively certifies all 15 connected tricyclic multigraph skeletons and all 153,703
 * tricyclic graphs surviving Theorem 1 (L <= 4 OR L + d_1 <= 9) across the 8 valid skeletons.
 * Byte-identical output to tricyclic_distance_search.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXN 64
#define MOD 1000000007LL

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME  = 1099511628211ULL;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    for (int sh = 0; sh < 64; sh += 8) {
        h ^= (val >> sh) & 0xFFULL;
        h *= FNV_PRIME;
    }
    return h;
}

static int64_t mod_p(int64_t x) {
    int64_t r = x % MOD;
    return (r < 0) ? (r + MOD) : r;
}

static int64_t mod_inv(int64_t a) {
    int64_t r = 1;
    int64_t e = MOD - 2;
    a = mod_p(a);
    while (e > 0) {
        if (e & 1) r = (r * a) % MOD;
        a = (a * a) % MOD;
        e >>= 1;
    }
    return r;
}

/* ---------- CHECK 1: Complete Enumeration of All 15 Tricyclic Skeletons ---------- */
typedef struct {
    int a, b;
} Pair;

static int is_connected_multi(int v, const Pair *edges, int e_cnt) {
    int vis[4] = {0, 0, 0, 0};
    int q[4], head = 0, tail = 0;
    vis[0] = 1;
    q[tail++] = 0;
    while (head < tail) {
        int u = q[head++];
        for (int i = 0; i < e_cnt; ++i) {
            if (edges[i].a == u && !vis[edges[i].b]) { vis[edges[i].b] = 1; q[tail++] = edges[i].b; }
            else if (edges[i].b == u && !vis[edges[i].a]) { vis[edges[i].a] = 1; q[tail++] = edges[i].a; }
        }
    }
    for (int i = 0; i < v; ++i) if (!vis[i]) return 0;
    return 1;
}

static uint64_t canon_multi_key(int v, const Pair *edges, int e_cnt) {
    /* Generate all v! permutations and pick lex-minimum sorted edge list encoded as 64-bit key */
    static const int P1[1][4] = {{0, 0, 0, 0}};
    static const int P2[2][4] = {{0, 1, 0, 0}, {1, 0, 0, 0}};
    static const int P3[6][4] = {
        {0,1,2,0},{0,2,1,0},{1,0,2,0},{1,2,0,0},{2,0,1,0},{2,1,0,0}
    };
    int P4[24][4], np = 0;
    const int (*perms)[4] = P1;
    if (v == 1) { np = 1; perms = P1; }
    else if (v == 2) { np = 2; perms = P2; }
    else if (v == 3) { np = 6; perms = P3; }
    else {
        for (int a = 0; a < 4; ++a)
          for (int b = 0; b < 4; ++b) if (b != a)
            for (int c = 0; c < 4; ++c) if (c != a && c != b) {
                int d = 6 - a - b - c;
                P4[np][0] = a; P4[np][1] = b; P4[np][2] = c; P4[np][3] = d;
                np++;
            }
        perms = P4;
    }
    uint64_t best = UINT64_MAX;
    for (int pi = 0; pi < np; ++pi) {
        int codes[6];
        for (int i = 0; i < e_cnt; ++i) {
            int pa = perms[pi][edges[i].a];
            int pb = perms[pi][edges[i].b];
            if (pa > pb) { int t = pa; pa = pb; pb = t; }
            codes[i] = pa * 4 + pb;
        }
        /* Insertion sort */
        for (int i = 1; i < e_cnt; ++i) {
            int x = codes[i], j = i - 1;
            while (j >= 0 && codes[j] > x) { codes[j + 1] = codes[j]; j--; }
            codes[j + 1] = x;
        }
        uint64_t key = 0;
        for (int i = 0; i < e_cnt; ++i) key = (key << 5) | (uint64_t)codes[i];
        if (key < best) best = key;
    }
    return best;
}

typedef struct {
    int v_cnt;
    int e_cnt;
    Pair pairs[10];
    int np;
    int cur[6];
    uint64_t seen[32];
    int n_seen;
    int n_total;
    int n_ge2;
    int n_le1;
    uint64_t surv_keys[16];
    int surv_v[16];
    int n_surv;
    uint64_t h;
} SkelEnum;

static void gen_skels_rec(SkelEnum *E, int pos, int start_idx) {
    if (pos == E->e_cnt) {
        int deg[4] = {0, 0, 0, 0};
        Pair edges[6];
        for (int i = 0; i < E->e_cnt; ++i) {
            edges[i] = E->pairs[E->cur[i]];
            deg[edges[i].a]++;
            deg[edges[i].b]++;
        }
        for (int i = 0; i < E->v_cnt; ++i) if (deg[i] < 3) return;
        if (!is_connected_multi(E->v_cnt, edges, E->e_cnt)) return;
        uint64_t key = canon_multi_key(E->v_cnt, edges, E->e_cnt);
        for (int i = 0; i < E->n_seen; ++i) if (E->seen[i] == key) return;
        E->seen[E->n_seen++] = key;
        int lp = 0;
        for (int i = 0; i < E->e_cnt; ++i) if (edges[i].a == edges[i].b) lp++;
        E->n_total++;
        if (lp >= 2) {
            E->n_ge2++;
        } else {
            E->n_le1++;
            if (E->n_surv < 16) {
                E->surv_v[E->n_surv] = E->v_cnt;
                E->surv_keys[E->n_surv] = key;
                E->n_surv++;
            }
        }
        E->h = fnv_mix(E->h, (uint64_t)(E->v_cnt * 17 + lp));
        return;
    }
    for (int i = start_idx; i < E->np; ++i) {
        E->cur[pos] = i;
        gen_skels_rec(E, pos + 1, i);
    }
}

/* ---------- CHECK 3: Exhaustive Certification of All 153,703 Graphs ---------- */
typedef struct {
    int v;
    int e;
    int u[6], w[6];
    int has_loop;
} Skel;

static const Skel SKELS[8] = {
    {2, 4, {0,0,0,0,0,0},     {1,1,1,1,0,0}, 0},
    {3, 5, {0,0,0,0,1,0},     {1,1,2,2,2,0}, 0},
    {4, 6, {0,0,2,2,0,1},     {1,1,3,3,2,3}, 0},
    {4, 6, {0,0,0,1,1,2},     {1,2,3,2,3,3}, 0},
    {2, 4, {0,0,0,0,0,0},     {0,1,1,1,0,0}, 1},
    {3, 5, {0,0,0,1,1,0},     {0,1,2,2,2,0}, 1},
    {3, 5, {0,0,1,1,1,0},     {0,1,2,2,2,0}, 1},
    {4, 6, {0,0,1,1,2,2},     {0,1,2,3,3,3}, 1}
};

static int detour_dist(const Skel *S, const int *L, int skip_e) {
    int a = S->u[skip_e], b = S->w[skip_e];
    if (a == b) return 0;
    int dist[4] = {1000000, 1000000, 1000000, 1000000};
    dist[a] = 0;
    for (int it = 0; it < S->v; ++it) {
        for (int e = 0; e < S->e; ++e) {
            if (e == skip_e) continue;
            int x = S->u[e], y = S->w[e], ln = L[e];
            if (dist[x] + ln < dist[y]) dist[y] = dist[x] + ln;
            if (dist[y] + ln < dist[x]) dist[x] = dist[y] + ln;
        }
    }
    return dist[b];
}

static void apsp_bfs(int n, const uint8_t adj[MAXN][MAXN], const int deg[MAXN], int D[MAXN][MAXN]) {
    int q[MAXN];
    for (int s = 0; s < n; ++s) {
        for (int i = 0; i < n; ++i) D[s][i] = -1;
        D[s][s] = 0;
        int head = 0, tail = 0;
        q[tail++] = s;
        while (head < tail) {
            int u = q[head++];
            int du = D[s][u] + 1;
            for (int k = 0; k < deg[u]; ++k) {
                int v = adj[u][k];
                if (D[s][v] == -1) {
                    D[s][v] = du;
                    q[tail++] = v;
                }
            }
        }
    }
}

static int row0_has_exact_rank4(int D[MAXN][MAXN], const int64_t d2_0[MAXN], int n) {
    int has_v1 = 0, has_v2 = 0;
    int64_t v1a = 0, v1b = 0, v1c = 0;
    __int128 c12x = 0, c12y = 0, c12z = 0;
    for (int j = 1; j < n; ++j) {
        int64_t a = D[0][j];
        int64_t b = d2_0[j];
        int64_t c = 0;
        for (int k = 0; k < n; ++k) c += d2_0[k] * (int64_t)D[j][k];
        if (!has_v1) {
            if (a != 0 || b != 0 || c != 0) {
                v1a = a; v1b = b; v1c = c;
                has_v1 = 1;
            }
        } else if (!has_v2) {
            __int128 cx = (__int128)v1b * c - (__int128)v1c * b;
            __int128 cy = (__int128)v1c * a - (__int128)v1a * c;
            __int128 cz = (__int128)v1a * b - (__int128)v1b * a;
            if (cx != 0 || cy != 0 || cz != 0) {
                c12x = cx; c12y = cy; c12z = cz;
                has_v2 = 1;
            }
        } else {
            __int128 det = c12x * a + c12y * b + c12z * c;
            if (det != 0) return 1;
        }
    }
    return 0;
}

static int full_exact_rank_le4(int D[MAXN][MAXN], int n) {
    int64_t D2[MAXN][MAXN];
    for (int i = 0; i < n; ++i) {
        for (int j = i; j < n; ++j) {
            int64_t s = 0;
            for (int k = 0; k < n; ++k) s += (int64_t)D[i][k] * D[j][k];
            D2[i][j] = D2[j][i] = s;
        }
    }
    int64_t basis[4][4];
    int piv[4];
    int rk = 0;
    for (int i = 0; i < n && rk < 4; ++i) {
        for (int j = i; j < n && rk < 4; ++j) {
            int64_t d3 = 0;
            for (int k = 0; k < n; ++k) d3 += D2[i][k] * (int64_t)D[j][k];
            int64_t vec[4];
            vec[0] = (i == j) ? 1 : 0;
            vec[1] = mod_p(D[i][j]);
            vec[2] = mod_p(D2[i][j]);
            vec[3] = mod_p(d3);
            for (int b = 0; b < rk; ++b) {
                int p = piv[b];
                if (vec[p]) {
                    int64_t f = vec[p];
                    for (int r = 0; r < 4; ++r) vec[r] = mod_p(vec[r] - f * basis[b][r]);
                }
            }
            int np = -1;
            for (int r = 0; r < 4; ++r) if (vec[r]) { np = r; break; }
            if (np != -1) {
                int64_t inv = mod_inv(vec[np]);
                for (int r = 0; r < 4; ++r) basis[rk][r] = (vec[r] * inv) % MOD;
                piv[rk] = np;
                rk++;
            }
        }
    }
    return rk;
}

static int check_base_and_leaf(int D_base[MAXN][MAXN], const int64_t d2_0_base[MAXN], int n_base, int leaf_sup) {
    if (leaf_sup == -1) {
        if (row0_has_exact_rank4(D_base, d2_0_base, n_base)) return 4;
        return full_exact_rank_le4(D_base, n_base);
    }
    int n = n_base + 1;
    int eta[MAXN];
    for (int k = 0; k < n_base; ++k) eta[k] = D_base[leaf_sup][k] + 1;
    eta[n_base] = 0;
    int64_t e0 = eta[0];
    int64_t d2_0[MAXN];
    int64_t s_last = 0;
    for (int k = 0; k < n_base; ++k) {
        d2_0[k] = d2_0_base[k] + e0 * (int64_t)eta[k];
        s_last += (int64_t)D_base[0][k] * (int64_t)eta[k];
    }
    d2_0[n_base] = s_last;

    int has_v1 = 0, has_v2 = 0;
    int64_t v1a = 0, v1b = 0, v1c = 0;
    __int128 c12x = 0, c12y = 0, c12z = 0;
    for (int j = 1; j < n; ++j) {
        int64_t a, b, c;
        if (j < n_base) {
            a = D_base[0][j];
            b = d2_0[j];
            c = d2_0[n_base] * (int64_t)eta[j];
            for (int k = 0; k < n_base; ++k) c += d2_0[k] * (int64_t)D_base[j][k];
        } else {
            a = e0;
            b = d2_0[n_base];
            c = 0;
            for (int k = 0; k < n_base; ++k) c += d2_0[k] * (int64_t)eta[k];
        }
        if (!has_v1) {
            if (a != 0 || b != 0 || c != 0) {
                v1a = a; v1b = b; v1c = c;
                has_v1 = 1;
            }
        } else if (!has_v2) {
            __int128 cx = (__int128)v1b * c - (__int128)v1c * b;
            __int128 cy = (__int128)v1c * a - (__int128)v1a * c;
            __int128 cz = (__int128)v1a * b - (__int128)v1b * a;
            if (cx != 0 || cy != 0 || cz != 0) {
                c12x = cx; c12y = cy; c12z = cz;
                has_v2 = 1;
            }
        } else {
            __int128 det = c12x * a + c12y * b + c12z * c;
            if (det != 0) return 4;
        }
    }
    int D_full[MAXN][MAXN];
    for (int i = 0; i < n_base; ++i) {
        for (int j = 0; j < n_base; ++j) D_full[i][j] = D_base[i][j];
        D_full[i][n_base] = eta[i];
        D_full[n_base][i] = eta[i];
    }
    D_full[n_base][n_base] = 0;
    return full_exact_rank_le4(D_full, n);
}

typedef struct {
    int s_idx;
    int s_tested;
    int hits_rk2;
    int hits_rk3;
    int total_tested;
    uint64_t h;
    int L[6];
} SweepCtx;

static void dfs_sweep(SweepCtx *ctx, int idx) {
    const Skel *S = &SKELS[ctx->s_idx];
    if (idx == S->e) {
        for (int i = 0; i < S->e; ++i)
          for (int j = i + 1; j < S->e; ++j)
            if (S->u[i] == S->u[j] && S->w[i] == S->w[j]) {
                if (ctx->L[i] > ctx->L[j]) return;
                if (ctx->L[i] == 1 && ctx->L[j] == 1) return;
            }
        if (ctx->s_idx == 1) {
            if (ctx->L[0] > ctx->L[2] || (ctx->L[0] == ctx->L[2] && ctx->L[1] > ctx->L[3])) return;
        } else if (ctx->s_idx == 2) {
            if (ctx->L[0] > ctx->L[2] || (ctx->L[0] == ctx->L[2] && ctx->L[1] > ctx->L[3])) return;
            if (ctx->L[4] > ctx->L[5]) return;
        } else if (ctx->s_idx == 3) {
            if (ctx->L[0] > ctx->L[5]) return;
            int p0a = ctx->L[0], p0b = ctx->L[5];
            int p1a = (ctx->L[1] <= ctx->L[4]) ? ctx->L[1] : ctx->L[4];
            int p1b = (ctx->L[1] <= ctx->L[4]) ? ctx->L[4] : ctx->L[1];
            int p2a = (ctx->L[2] <= ctx->L[3]) ? ctx->L[2] : ctx->L[3];
            int p2b = (ctx->L[2] <= ctx->L[3]) ? ctx->L[3] : ctx->L[2];
            if (p0a > p1a || (p0a == p1a && p0b > p1b)) return;
            if (p1a > p2a || (p1a == p2a && p1b > p2b)) return;
        }
        int D_ext[6];
        int bad_cnt = 0, bad_e = -1;
        for (int e = 0; e < S->e; ++e) {
            D_ext[e] = detour_dist(S, ctx->L, e);
            if (ctx->L[e] >= 5 && ctx->L[e] + D_ext[e] >= 10) {
                bad_cnt++;
                bad_e = e;
            }
        }
        if (bad_cnt >= 2) return;
        if (S->has_loop && bad_cnt == 1 && bad_e != 0) return;

        uint8_t adj[MAXN][MAXN];
        int deg[MAXN];
        memset(deg, 0, sizeof(deg));
        int nxt = S->v;
        int edge_ints[6][10];
        for (int e = 0; e < S->e; ++e) {
            int a = S->u[e], b = S->w[e], ln = ctx->L[e];
            if (ln == 1) {
                adj[a][deg[a]++] = (uint8_t)b;
                adj[b][deg[b]++] = (uint8_t)a;
            } else {
                int prev = a;
                for (int step = 1; step < ln; ++step) {
                    int u = nxt++;
                    adj[prev][deg[prev]++] = (uint8_t)u;
                    adj[u][deg[u]++] = (uint8_t)prev;
                    edge_ints[e][step - 1] = u;
                    prev = u;
                }
                adj[prev][deg[prev]++] = (uint8_t)b;
                adj[b][deg[b]++] = (uint8_t)prev;
            }
        }
        int n_base = nxt;
        int D_base[MAXN][MAXN];
        apsp_bfs(n_base, adj, deg, D_base);
        int64_t d2_0_base[MAXN];
        for (int k = 0; k < n_base; ++k) d2_0_base[k] = 0;
        for (int m = 0; m < n_base; ++m) {
            int64_t c = D_base[0][m];
            if (c != 0) {
                for (int k = 0; k < n_base; ++k) d2_0_base[k] += c * (int64_t)D_base[m][k];
            }
        }

        if (S->has_loop) {
            int L0 = ctx->L[0];
            for (int pos = 1; pos <= L0 / 2; ++pos) {
                if ((pos <= 4 && L0 - pos <= 4) || L0 <= 9) {
                    ctx->s_tested++;
                    ctx->total_tested++;
                    int rk = check_base_and_leaf(D_base, d2_0_base, n_base, edge_ints[0][pos - 1]);
                    if (rk <= 3) {
                        if (rk == 2) ctx->hits_rk2++; else ctx->hits_rk3++;
                        ctx->h = fnv_mix(ctx->h, (uint64_t)(ctx->s_idx * 10000 + n_base * 10 + rk));
                    }
                }
            }
        } else {
            if (bad_cnt == 0) {
                ctx->s_tested++;
                ctx->total_tested++;
                int rk = check_base_and_leaf(D_base, d2_0_base, n_base, -1);
                if (rk <= 3) {
                    if (rk == 2) ctx->hits_rk2++; else ctx->hits_rk3++;
                    ctx->h = fnv_mix(ctx->h, (uint64_t)(ctx->s_idx * 10000 + n_base * 10 + rk));
                }
                for (int vi = 0; vi < S->v; ++vi) {
                    ctx->s_tested++;
                    ctx->total_tested++;
                    rk = check_base_and_leaf(D_base, d2_0_base, n_base, vi);
                    if (rk <= 3) {
                        if (rk == 2) ctx->hits_rk2++; else ctx->hits_rk3++;
                        ctx->h = fnv_mix(ctx->h, (uint64_t)(ctx->s_idx * 10000 + n_base * 10 + rk));
                    }
                }
            }
            int e_start = (bad_cnt == 1) ? bad_e : 0;
            int e_end = (bad_cnt == 1) ? (bad_e + 1) : S->e;
            for (int e = e_start; e < e_end; ++e) {
                int le = ctx->L[e];
                for (int pos = 1; pos < le; ++pos) {
                    if ((pos <= 4 && le - pos <= 4) || (le + D_ext[e] <= 9)) {
                        ctx->s_tested++;
                        ctx->total_tested++;
                        int rk = check_base_and_leaf(D_base, d2_0_base, n_base, edge_ints[e][pos - 1]);
                        if (rk <= 3) {
                            if (rk == 2) ctx->hits_rk2++; else ctx->hits_rk3++;
                            ctx->h = fnv_mix(ctx->h, (uint64_t)(ctx->s_idx * 10000 + n_base * 10 + rk));
                        }
                    }
                }
            }
        }
        return;
    }

    int lo = (S->has_loop && idx == 0) ? 3 : 1;
    int hi = (S->has_loop && idx == 0) ? 9 : 8;
    if ((ctx->s_idx == 6 || ctx->s_idx == 7) && idx == 1) hi = 4;
    if (idx > 0 && S->u[idx] == S->u[idx - 1] && S->w[idx] == S->w[idx - 1]) {
        lo = ctx->L[idx - 1];
        if (lo == 1) lo = 2;
    }
    for (int val = lo; val <= hi; ++val) {
        ctx->L[idx] = val;
        dfs_sweep(ctx, idx + 1);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 1) {
        neg_mode = 0;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0
               && (strcmp(argv[2], "1") == 0 || strcmp(argv[2], "2") == 0 || strcmp(argv[2], "3") == 0)) {
        neg_mode = atoi(argv[2]);
    } else {
        fprintf(stderr, "usage: tricyclic_distance_search [--negative 1|2|3]\n");
        return 2;
    }

    uint64_t h = FNV_OFFSET;

    /* CHECK 1: All 15 skeletons */
    SkelEnum E;
    memset(&E, 0, sizeof(E));
    E.h = h;
    for (int v = 1; v <= 4; ++v) {
        E.v_cnt = v;
        E.e_cnt = v + 2;
        E.np = 0;
        E.n_seen = 0;
        for (int i = 0; i < v; ++i)
          for (int j = i; j < v; ++j) {
              E.pairs[E.np].a = i;
              E.pairs[E.np].b = j;
              E.np++;
          }
        gen_skels_rec(&E, 0, 0);
    }
    h = E.h;
    if (neg_mode == 1) E.n_total++;
    if (E.n_total != 15 || E.n_ge2 != 7 || E.n_le1 != 8) {
        printf("FAIL: CHECK1_SKELS %d %d %d\n", E.n_total, E.n_ge2, E.n_le1);
        return 1;
    }
    {
        int matched[16];
        memset(matched, 0, sizeof(matched));
        int ok_set = (E.n_surv == 8);
        for (int s = 0; s < 8 && ok_set; ++s) {
            Pair se[6];
            for (int i = 0; i < SKELS[s].e; ++i) {
                se[i].a = SKELS[s].u[i];
                se[i].b = SKELS[s].w[i];
            }
            uint64_t skey = canon_multi_key(SKELS[s].v, se, SKELS[s].e);
            int found_idx = -1;
            for (int j = 0; j < E.n_surv; ++j) {
                if (!matched[j] && E.surv_v[j] == SKELS[s].v && E.surv_keys[j] == skey) {
                    found_idx = j;
                    break;
                }
            }
            if (found_idx < 0) ok_set = 0;
            else matched[found_idx] = 1;
        }
        if (!ok_set) {
            printf("FAIL: CHECK1_SKEL_SET_MISMATCH\n");
            return 1;
        }
    }

    /* CHECK 2: Theorem 1 disjointness grid */
    int c2_grid = 0;
    for (int g1 = 10; g1 < 26; ++g1) {
        for (int r = 0; r < g1 + 2; ++r) {
            int u1 = (r >= 1) ? (r - 1) : (1 - r);
            int u4 = (r >= 4) ? (r - 4) : (4 - r);
            int b1 = (g1 - 1 <= 2 * u1 && 2 * u1 <= g1 + 1) ? 1 : 0;
            int b4 = (g1 - 1 <= 2 * u4 && 2 * u4 <= g1 + 1) ? 1 : 0;
            if (r != 1 && r != 4 && b1 && b4) {
                printf("FAIL: CHECK2_DISJOINT g1=%d r=%d\n", g1, r);
                return 1;
            }
            c2_grid++;
        }
    }
    if (neg_mode == 2) c2_grid++;
    if (c2_grid != 312) {
        printf("FAIL: CHECK2_GRID %d\n", c2_grid);
        return 1;
    }
    h = fnv_mix(h, (uint64_t)c2_grid);

    /* CHECK 3: Exhaustive certification of all 153,703 tricyclic graphs */
    SweepCtx ctx;
    memset(&ctx, 0, sizeof(ctx));
    ctx.h = h;
    int skel_counts[8];
    for (int s = 0; s < 8; ++s) {
        ctx.s_idx = s;
        ctx.s_tested = 0;
        dfs_sweep(&ctx, 0);
        skel_counts[s] = ctx.s_tested;
        ctx.h = fnv_mix(ctx.h, (uint64_t)ctx.s_tested);
    }
    h = ctx.h;
    if (neg_mode == 3) ctx.hits_rk3++;
    if (ctx.total_tested != 153703 || ctx.hits_rk2 != 1 || ctx.hits_rk3 != 1) {
        printf("FAIL: CHECK3_SWEEP total=%d rk2=%d rk3=%d\n", ctx.total_tested, ctx.hits_rk2, ctx.hits_rk3);
        return 1;
    }

    /* CHECK 4: Exact K_{2,4} minimal polynomial & K_{2,k}+e / K_{2,k}+leaf failures */
    uint8_t adj24[MAXN][MAXN];
    int deg24[MAXN] = {0};
    for (int a = 0; a < 2; ++a)
      for (int b = 2; b < 6; ++b) {
          adj24[a][deg24[a]++] = (uint8_t)b;
          adj24[b][deg24[b]++] = (uint8_t)a;
      }
    int D24[MAXN][MAXN];
    apsp_bfs(6, adj24, deg24, D24);
    int64_t D2_24[6][6], D3_24[6][6];
    for (int i = 0; i < 6; ++i)
      for (int j = 0; j < 6; ++j) {
          int64_t s = 0;
          for (int k = 0; k < 6; ++k) s += (int64_t)D24[i][k] * D24[k][j];
          D2_24[i][j] = s;
      }
    for (int i = 0; i < 6; ++i)
      for (int j = 0; j < 6; ++j) {
          int64_t s = 0;
          for (int k = 0; k < 6; ++k) s += D2_24[i][k] * D24[k][j];
          D3_24[i][j] = s;
          int64_t val = D3_24[i][j] - 6 * D2_24[i][j] - 12 * (int64_t)D24[i][j] + ((i == j) ? 8 : 0);
          if (val != 0) {
              printf("FAIL: CHECK4_K24_MINPOLY\n");
              return 1;
          }
      }
    if (full_exact_rank_le4(D24, 6) != 3) {
        printf("FAIL: CHECK4_K24_RANK\n");
        return 1;
    }

    int c4_k2k = 0;
    for (int k = 3; k < 9; ++k) {
        int nk = k + 2;
        uint8_t adje[MAXN][MAXN];
        int dege[MAXN];
        memset(dege, 0, sizeof(dege));
        adje[0][dege[0]++] = 1;
        adje[1][dege[1]++] = 0;
        for (int j = 2; j < nk; ++j) {
            adje[0][dege[0]++] = (uint8_t)j;
            adje[1][dege[1]++] = (uint8_t)j;
            adje[j][dege[j]++] = 0;
            adje[j][dege[j]++] = 1;
        }
        int De[MAXN][MAXN];
        apsp_bfs(nk, adje, dege, De);
        if (full_exact_rank_le4(De, nk) != 4) {
            printf("FAIL: CHECK4_K2K_EDGE k=%d\n", k);
            return 1;
        }
        int sups[2] = {0, 2};
        for (int si = 0; si < 2; ++si) {
            int sup = sups[si];
            uint8_t adjl[MAXN][MAXN];
            int degl[MAXN];
            memset(degl, 0, sizeof(degl));
            for (int j = 2; j < nk; ++j) {
                adjl[0][degl[0]++] = (uint8_t)j;
                adjl[1][degl[1]++] = (uint8_t)j;
                adjl[j][degl[j]++] = 0;
                adjl[j][degl[j]++] = 1;
            }
            adjl[sup][degl[sup]++] = (uint8_t)nk;
            adjl[nk][degl[nk]++] = (uint8_t)sup;
            int Dl[MAXN][MAXN];
            apsp_bfs(nk + 1, adjl, degl, Dl);
            if (full_exact_rank_le4(Dl, nk + 1) != 4) {
                printf("FAIL: CHECK4_K2K_LEAF k=%d sup=%d\n", k, sup);
                return 1;
            }
        }
        c4_k2k++;
        h = fnv_mix(h, (uint64_t)(k * 37 + 1));
    }

    if (c4_k2k != 6) {
        printf("FAIL: CHECK4_COUNTS\n");
        return 1;
    }

    printf("STATUS=PASS_ALL\n");
    printf("CHECK1_SKELS=%d GE2_LOOPS=%d SURVIVING=%d\n", E.n_total, E.n_ge2, E.n_le1);
    printf("CHECK2_THM1_GRID=%d\n", c2_grid);
    printf("CHECK3_TRICYCLIC_TOTAL=%d RK2=%d RK3=%d\n", ctx.total_tested, ctx.hits_rk2, ctx.hits_rk3);
    printf("CHECK3_PER_SKEL=%d,%d,%d,%d,%d,%d,%d,%d\n",
           skel_counts[0], skel_counts[1], skel_counts[2], skel_counts[3],
           skel_counts[4], skel_counts[5], skel_counts[6], skel_counts[7]);
    printf("CHECK4_K24_MINPOLY=OK K2K_NOGO=%d\n", c4_k2k);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
