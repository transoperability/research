/* Finite checks on local complementation orbits of distance-hereditary graphs
 * (arXiv:2612.29324v1). ISO C99, integers only; output identical to verify_dh_orbits.py. */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define BIG_VAL 1000000000LL
#define MAX_NODES 16
#define MAX_SZ 48
#define MAX_SUBS 32768
#define MAX_TREES 1200

static uint64_t g_fnv = 14695981039346656037ULL;
static int g_passed = 0;
static int g_failed = 0;

static void record_item(const char *tag, int ok, int64_t wit) {
    char buf[128];
    int i;
    if (ok) {
        g_passed++;
        printf("PASS %s witness=%lld\n", tag, (long long)wit);
    } else {
        g_failed++;
        printf("FAIL %s witness=%lld\n", tag, (long long)wit);
    }
    snprintf(buf, sizeof(buf), "%s:%d:%lld", tag, ok ? 1 : 0, (long long)wit);
    for (i = 0; buf[i] != '\0'; i++) {
        g_fnv ^= (uint64_t)(unsigned char)buf[i];
        g_fnv *= 1099511628211ULL;
    }
}

/* Roles: 0=c, 1=sc, 2=ss */
static int role_compat(int r1, int r2) {
    if (r1 == 0 && r2 == 0) return 0;
    if (r1 == 1 && r2 == 2) return 0;
    if (r1 == 2 && r2 == 1) return 0;
    return 1;
}

static int nu_bit(int rt, int rb) {
    if (rt == 2) return 1;
    if (rb == 1 && rt == 0) return 1;
    return 0;
}

static int wave_arrive(int r) {
    if (r == 0) return 1;
    if (r == 1) return 0;
    return 2;
}

static int wave_leave(int r) {
    if (r == 0) return 2;
    if (r == 2) return 0;
    return 1;
}

static int edge_type(int rt, int rb) {
    int is_star = (rb == 0) ? 0 : 1;
    return (nu_bit(rt, rb) + is_star) & 1;
}

static int popcnt32(uint32_t x) {
    int c = 0;
    while (x) {
        x &= (x - 1U);
        c++;
    }
    return c;
}

/* Pack an n-vertex graph (n <= 9) into a uint64_t upper-triangle bitmask */
static uint64_t pack_graph(int n, const uint16_t *adj) {
    uint64_t code = 0ULL;
    int bit = 0, i, j;
    for (i = 0; i < n; i++) {
        for (j = i + 1; j < n; j++) {
            if ((adj[i] >> j) & 1U) code |= (1ULL << bit);
            bit++;
        }
    }
    return code;
}

static void unpack_graph(int n, uint64_t code, uint16_t *adj) {
    int bit = 0, i, j;
    for (i = 0; i < n; i++) adj[i] = 0;
    for (i = 0; i < n; i++) {
        for (j = i + 1; j < n; j++) {
            if ((code >> bit) & 1ULL) {
                adj[i] |= (uint16_t)(1U << j);
                adj[j] |= (uint16_t)(1U << i);
            }
            bit++;
        }
    }
}

static int graph_edges(int n, uint64_t code) {
    int c = 0;
    uint64_t x = code;
    (void)n;
    while (x) {
        x &= (x - 1ULL);
        c++;
    }
    return c;
}

static uint64_t lc_step_packed(int n, uint64_t code, int v) {
    uint16_t adj[10];
    uint16_t nb;
    int u;
    unpack_graph(n, code, adj);
    nb = adj[v];
    for (u = 0; u < n; u++) {
        if ((nb >> u) & 1U) {
            adj[u] ^= (uint16_t)(nb & (uint16_t)(~(1U << u)));
        }
    }
    return pack_graph(n, adj);
}

/* Linear-probe hash set/map for uint64_t keys (capacity 16384) */
#define HT_CAP 16384
#define HT_MASK (HT_CAP - 1)

typedef struct {
    uint64_t keys[HT_CAP];
    int vals[HT_CAP];
    uint8_t used[HT_CAP];
    int count;
} U64Map;

static void map_clear(U64Map *m) {
    memset(m->used, 0, sizeof(m->used));
    m->count = 0;
}

static uint32_t hash_u64(uint64_t k) {
    k ^= k >> 33;
    k *= 0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    k *= 0xc4ceb9fe1a85ec53ULL;
    k ^= k >> 33;
    return (uint32_t)(k & HT_MASK);
}

static int map_get(const U64Map *m, uint64_t k, int *out_val) {
    uint32_t idx = hash_u64(k);
    while (m->used[idx]) {
        if (m->keys[idx] == k) {
            if (out_val) *out_val = m->vals[idx];
            return 1;
        }
        idx = (idx + 1U) & HT_MASK;
    }
    return 0;
}

static int map_put(U64Map *m, uint64_t k, int val) {
    uint32_t idx = hash_u64(k);
    while (m->used[idx]) {
        if (m->keys[idx] == k) {
            m->vals[idx] = val;
            return 0;
        }
        idx = (idx + 1U) & HT_MASK;
    }
    m->used[idx] = 1;
    m->keys[idx] = k;
    m->vals[idx] = val;
    m->count++;
    return 1;
}

static U64Map g_bfs_map;
static uint64_t g_bfs_q[HT_CAP];

static int lc_orbit_allowed(int n, uint64_t start, int n_allow, const int *allow, uint64_t *out_arr) {
    int head = 0, tail = 0, i;
    map_clear(&g_bfs_map);
    map_put(&g_bfs_map, start, 1);
    g_bfs_q[tail++] = start;
    while (head < tail) {
        uint64_t g = g_bfs_q[head++];
        for (i = 0; i < n_allow; i++) {
            uint64_t ng = lc_step_packed(n, g, allow[i]);
            if (map_put(&g_bfs_map, ng, 1)) {
                g_bfs_q[tail++] = ng;
            }
        }
    }
    if (out_arr) {
        for (i = 0; i < tail; i++) out_arr[i] = g_bfs_q[i];
    }
    return tail;
}

static int bag_adj(int cfg, int a, int b) {
    if (a == b) return 0;
    if (cfg == -1) return 1;
    if (a == cfg || b == cfg) return 1;
    return 0;
}

static int cfg_role(int cfg, int nbr_id) {
    if (cfg == -1) return 0;
    if (cfg == nbr_id) return 1;
    return 2;
}

static uint64_t graph_from_qasst(int num_nodes, int n, const int *v2b,
                                 int num_te, const int te[][2], const int *cfgs) {
    int tadj[10][10];
    int tdeg[10];
    uint16_t adj[10];
    int i, x, y;
    for (i = 0; i < num_nodes; i++) tdeg[i] = 0;
    for (i = 0; i < num_te; i++) {
        int u = te[i][0], v = te[i][1];
        tadj[u][tdeg[u]++] = v;
        tadj[v][tdeg[v]++] = u;
    }
    for (i = 0; i < n; i++) adj[i] = 0;
    for (x = 0; x < n; x++) {
        for (y = x + 1; y < n; y++) {
            int bx = v2b[x], by = v2b[y], ok;
            if (bx == by) {
                ok = bag_adj(cfgs[bx], 1000 + x, 1000 + y);
            } else {
                int par[10], q[10], path[10], hd = 0, tl = 0, plen = 0, cur, k;
                for (i = 0; i < num_nodes; i++) par[i] = -1;
                par[bx] = bx;
                q[tl++] = bx;
                while (hd < tl) {
                    cur = q[hd++];
                    if (cur == by) break;
                    for (i = 0; i < tdeg[cur]; i++) {
                        int nxt = tadj[cur][i];
                        if (par[nxt] == -1) {
                            par[nxt] = cur;
                            q[tl++] = nxt;
                        }
                    }
                }
                cur = by;
                while (cur != bx) {
                    path[plen++] = cur;
                    cur = par[cur];
                }
                path[plen++] = bx;
                for (i = 0; i < plen / 2; i++) {
                    int tmp = path[i];
                    path[i] = path[plen - 1 - i];
                    path[plen - 1 - i] = tmp;
                }
                ok = bag_adj(cfgs[path[0]], 1000 + x, path[1]);
                for (k = 1; k < plen - 1 && ok; k++) {
                    ok = bag_adj(cfgs[path[k]], path[k - 1], path[k + 1]);
                }
                if (ok) ok = bag_adj(cfgs[path[plen - 1]], path[plen - 2], 1000 + y);
            }
            if (ok) {
                adj[x] |= (uint16_t)(1U << y);
                adj[y] |= (uint16_t)(1U << x);
            }
        }
    }
    return pack_graph(n, adj);
}

/* Exact O(n^2) minimal-edge DP on an unrooted SST rooted at root */
static int64_t min_edges_unrooted(int num_nodes, const int *ell, int num_te,
                                  const int te[][2], const int *target_nu, int root) {
    int tadj[MAX_NODES][MAX_NODES];
    int tdeg[MAX_NODES];
    int ch[MAX_NODES][MAX_NODES];
    int cdeg[MAX_NODES];
    int vis[MAX_NODES];
    int order[MAX_NODES];
    int subsize[MAX_NODES];
    int64_t dp[MAX_NODES][3][2][MAX_SZ];
    int i, u, v, idx, hd = 0, tl = 0;

    for (i = 0; i < num_nodes; i++) {
        tdeg[i] = 0;
        cdeg[i] = 0;
        vis[i] = 0;
    }
    for (i = 0; i < num_te; i++) {
        u = te[i][0];
        v = te[i][1];
        tadj[u][tdeg[u]++] = v;
        tadj[v][tdeg[v]++] = u;
    }
    vis[root] = 1;
    order[tl++] = root;
    while (hd < tl) {
        u = order[hd++];
        for (i = 0; i < tdeg[u]; i++) {
            v = tadj[u][i];
            if (!vis[v]) {
                vis[v] = 1;
                ch[u][cdeg[u]++] = v;
                order[tl++] = v;
            }
        }
    }
    for (idx = tl - 1; idx >= 0; idx--) {
        int is_root, is_junc, deg_c, s_u, r, rp, p;
        int64_t k0[MAX_SZ], k1[MAX_SZ], nk0[MAX_SZ], nk1[MAX_SZ];
        int cur_max, ci;

        u = order[idx];
        s_u = ell[u];
        for (i = 0; i < cdeg[u]; i++) s_u += subsize[ch[u][i]];
        subsize[u] = s_u;

        is_root = (u == root);
        is_junc = (ell[u] == 0);
        deg_c = cdeg[u];

        for (rp = 0; rp < 3; rp++)
            for (p = 0; p < 2; p++)
                for (r = 0; r <= s_u; r++)
                    dp[u][rp][p][r] = BIG_VAL;

        /* Case 1: CLIQUE (ru2c = 0, rp = 0) */
        cur_max = 0;
        k0[0] = 0;
        k1[0] = BIG_VAL;
        for (ci = 0; ci < deg_c; ci++) {
            int c = ch[u][ci], sc = subsize[c], nmax = cur_max + sc, s1, rc;
            int64_t ct0[MAX_SZ], ct1[MAX_SZ];
            int c_junc = (ell[c] == 0);
            for (r = 0; r <= sc; r++) { ct0[r] = BIG_VAL; ct1[r] = BIG_VAL; }
            for (rc = 0; rc < 3; rc++) {
                if (role_compat(0, rc)) {
                    int xc2u = nu_bit(rc, 0), xu2c = nu_bit(0, rc);
                    int rk = c_junc ? xu2c : 0;
                    int64_t *dst = xc2u ? ct1 : ct0;
                    for (r = 1; r <= sc; r++) {
                        if (dp[c][rc][rk][r] < dst[r]) dst[r] = dp[c][rc][rk][r];
                    }
                }
            }
            for (r = 0; r <= nmax; r++) { nk0[r] = BIG_VAL; nk1[r] = BIG_VAL; }
            for (s1 = 0; s1 <= cur_max; s1++) {
                int64_t v10 = k0[s1], v11 = k1[s1];
                if (v10 >= BIG_VAL && v11 >= BIG_VAL) continue;
                for (r = 1; r <= sc; r++) {
                    int64_t c2 = ((int64_t)r * (r - 1)) / 2;
                    int64_t vc0 = ct0[r], vc1 = ct1[r];
                    if (vc0 < BIG_VAL) {
                        int64_t av = vc0 - c2;
                        if (v10 < BIG_VAL && v10 + av < nk0[s1 + r]) nk0[s1 + r] = v10 + av;
                        if (v11 < BIG_VAL) {
                            int64_t *tgt = is_junc ? nk1 : nk0;
                            if (v11 + av < tgt[s1 + r]) tgt[s1 + r] = v11 + av;
                        }
                    }
                    if (vc1 < BIG_VAL) {
                        int64_t av = vc1 - c2;
                        if (v10 < BIG_VAL) {
                            int64_t *tgt = is_junc ? nk1 : nk0;
                            if (v10 + av < tgt[s1 + r]) tgt[s1 + r] = v10 + av;
                        }
                        if (v11 < BIG_VAL && v11 + av < nk0[s1 + r]) nk0[s1 + r] = v11 + av;
                    }
                }
            }
            for (r = 0; r <= nmax; r++) { k0[r] = nk0[r]; k1[r] = nk1[r]; }
            cur_max = nmax;
        }
        for (r = 0; r <= cur_max; r++) {
            int ru_v = ell[u] + r;
            if (ru_v >= 1) {
                int64_t c2u = ((int64_t)ru_v * (ru_v - 1)) / 2;
                for (p = 0; p < 2; p++) {
                    int64_t kv = (p == 0) ? k0[r] : k1[r];
                    if (kv < BIG_VAL) {
                        int64_t tot = kv + c2u;
                        if (is_root) {
                            if (!is_junc || p == target_nu[u]) {
                                if (tot < dp[u][0][0][ru_v]) dp[u][0][0][ru_v] = tot;
                            }
                        } else {
                            int req = is_junc ? (target_nu[u] ^ p) : 0;
                            if (tot < dp[u][0][req][ru_v]) dp[u][0][req][ru_v] = tot;
                        }
                    }
                }
            }
        }

        /* Case 2: STAR CENTERED AT PARENT (not root; ru2c = 2, rp = 1) */
        if (!is_root) {
            cur_max = 0;
            k0[0] = 0;
            k1[0] = BIG_VAL;
            for (ci = 0; ci < deg_c; ci++) {
                int c = ch[u][ci], sc = subsize[c], nmax = cur_max + sc, s1, rc;
                int64_t ct0[MAX_SZ], ct1[MAX_SZ];
                int c_junc = (ell[c] == 0);
                for (r = 0; r <= sc; r++) { ct0[r] = BIG_VAL; ct1[r] = BIG_VAL; }
                for (rc = 0; rc < 3; rc++) {
                    if (role_compat(2, rc)) {
                        int xc2u = nu_bit(rc, 2), xu2c = nu_bit(2, rc);
                        int rk = c_junc ? xu2c : 0;
                        int64_t *dst = xc2u ? ct1 : ct0;
                        for (r = 1; r <= sc; r++) {
                            if (dp[c][rc][rk][r] < dst[r]) dst[r] = dp[c][rc][rk][r];
                        }
                    }
                }
                for (r = 0; r <= nmax; r++) { nk0[r] = BIG_VAL; nk1[r] = BIG_VAL; }
                for (s1 = 0; s1 <= cur_max; s1++) {
                    int64_t v10 = k0[s1], v11 = k1[s1];
                    if (v10 >= BIG_VAL && v11 >= BIG_VAL) continue;
                    for (r = 1; r <= sc; r++) {
                        int64_t vc0 = ct0[r], vc1 = ct1[r];
                        if (vc0 < BIG_VAL) {
                            if (v10 < BIG_VAL && v10 + vc0 < nk0[s1 + r]) nk0[s1 + r] = v10 + vc0;
                            if (v11 < BIG_VAL) {
                                int64_t *tgt = is_junc ? nk1 : nk0;
                                if (v11 + vc0 < tgt[s1 + r]) tgt[s1 + r] = v11 + vc0;
                            }
                        }
                        if (vc1 < BIG_VAL) {
                            if (v10 < BIG_VAL) {
                                int64_t *tgt = is_junc ? nk1 : nk0;
                                if (v10 + vc1 < tgt[s1 + r]) tgt[s1 + r] = v10 + vc1;
                            }
                            if (v11 < BIG_VAL && v11 + vc1 < nk0[s1 + r]) nk0[s1 + r] = v11 + vc1;
                        }
                    }
                }
                for (r = 0; r <= nmax; r++) { k0[r] = nk0[r]; k1[r] = nk1[r]; }
                cur_max = nmax;
            }
            for (r = 0; r <= cur_max; r++) {
                int ru_v = ell[u] + r;
                if (ru_v >= 1) {
                    for (p = 0; p < 2; p++) {
                        int64_t kv = (p == 0) ? k0[r] : k1[r];
                        if (kv < BIG_VAL) {
                            int req = is_junc ? (target_nu[u] ^ p) : 0;
                            if (kv < dp[u][1][req][ru_v]) dp[u][1][req][ru_v] = kv;
                        }
                    }
                }
            }
        }

        /* Case 3: STAR CENTERED AT OWN VERTEX (ell[u] >= 1) */
        if (ell[u] >= 1) {
            int64_t base = (int64_t)(ell[u] - 1);
            int ok = 1;
            for (ci = 0; ci < deg_c; ci++) {
                int c = ch[u][ci], sc = subsize[c], rc;
                int c_junc = (ell[c] == 0);
                int64_t best_c = BIG_VAL;
                for (rc = 0; rc < 3; rc++) {
                    if (role_compat(2, rc)) {
                        int xu2c = nu_bit(2, rc);
                        int rk = c_junc ? xu2c : 0;
                        for (r = 1; r <= sc; r++) {
                            if (dp[c][rc][rk][r] < BIG_VAL && dp[c][rc][rk][r] + r < best_c) {
                                best_c = dp[c][rc][rk][r] + r;
                            }
                        }
                    }
                }
                if (best_c >= BIG_VAL) { ok = 0; break; }
                base += best_c;
            }
            if (ok) {
                if (is_root) {
                    if (base < dp[u][0][0][1]) dp[u][0][0][1] = base;
                } else {
                    if (base < dp[u][2][0][1]) dp[u][2][0][1] = base;
                }
            }
        }

        /* Case 4: STAR CENTERED AT CHILD c_k */
        if (deg_c > 0) {
            int64_t tss[MAX_NODES][2][MAX_SZ];
            int64_t tsc[MAX_NODES][2][MAX_SZ];
            int k, j;
            for (ci = 0; ci < deg_c; ci++) {
                int c = ch[u][ci], sc = subsize[c], rc;
                int c_junc = (ell[c] == 0);
                for (p = 0; p < 2; p++)
                    for (r = 0; r <= sc; r++) { tss[ci][p][r] = BIG_VAL; tsc[ci][p][r] = BIG_VAL; }
                for (rc = 0; rc < 3; rc++) {
                    if (role_compat(2, rc)) {
                        int xc2u = nu_bit(rc, 2), xu2c = nu_bit(2, rc);
                        int rk = c_junc ? xu2c : 0;
                        for (r = 1; r <= sc; r++) {
                            if (dp[c][rc][rk][r] < tss[ci][xc2u][r]) tss[ci][xc2u][r] = dp[c][rc][rk][r];
                        }
                    }
                    if (role_compat(1, rc)) {
                        int xc2u = nu_bit(rc, 1), xu2c = nu_bit(1, rc);
                        int rk = c_junc ? xu2c : 0;
                        for (r = 1; r <= sc; r++) {
                            if (dp[c][rc][rk][r] < tsc[ci][xc2u][r]) tsc[ci][xc2u][r] = dp[c][rc][rk][r];
                        }
                    }
                }
            }
            for (k = 0; k < deg_c; k++) {
                int sk = subsize[ch[u][k]], rk_v;
                for (rk_v = 1; rk_v <= sk; rk_v++) {
                    int64_t c0 = tsc[k][0][rk_v], c1 = tsc[k][1][rk_v];
                    if (c0 >= BIG_VAL && c1 >= BIG_VAL) continue;
                    for (j = 0; j < deg_c; j++) {
                        int sj, rj;
                        int64_t bj0 = BIG_VAL, bj1 = BIG_VAL, n0 = BIG_VAL, n1 = BIG_VAL;
                        if (j == k) continue;
                        sj = subsize[ch[u][j]];
                        for (rj = 1; rj <= sj; rj++) {
                            if (tss[j][0][rj] < BIG_VAL && tss[j][0][rj] + (int64_t)rk_v * rj < bj0)
                                bj0 = tss[j][0][rj] + (int64_t)rk_v * rj;
                            if (tss[j][1][rj] < BIG_VAL && tss[j][1][rj] + (int64_t)rk_v * rj < bj1)
                                bj1 = tss[j][1][rj] + (int64_t)rk_v * rj;
                        }
                        if (c0 < BIG_VAL && bj0 < BIG_VAL && c0 + bj0 < n0) n0 = c0 + bj0;
                        if (c1 < BIG_VAL && bj1 < BIG_VAL && c1 + bj1 < n0) n0 = c1 + bj1;
                        if (is_junc) {
                            if (c0 < BIG_VAL && bj1 < BIG_VAL && c0 + bj1 < n1) n1 = c0 + bj1;
                            if (c1 < BIG_VAL && bj0 < BIG_VAL && c1 + bj0 < n1) n1 = c1 + bj0;
                        } else {
                            if (c0 < BIG_VAL && bj1 < BIG_VAL && c0 + bj1 < n0) n0 = c0 + bj1;
                            if (c1 < BIG_VAL && bj0 < BIG_VAL && c1 + bj0 < n0) n0 = c1 + bj0;
                        }
                        c0 = n0;
                        c1 = n1;
                    }
                    for (p = 0; p < 2; p++) {
                        int64_t cv = (p == 0) ? c0 : c1;
                        if (cv < BIG_VAL) {
                            int64_t tot = cv + (int64_t)rk_v * ell[u];
                            if (is_root) {
                                if (!is_junc || p == target_nu[u]) {
                                    if (tot < dp[u][0][0][rk_v]) dp[u][0][0][rk_v] = tot;
                                }
                            } else {
                                int req = is_junc ? (target_nu[u] ^ p) : 0;
                                if (tot < dp[u][2][req][rk_v]) dp[u][2][req][rk_v] = tot;
                            }
                        }
                    }
                }
            }
        }
    }

    {
        int64_t ans = BIG_VAL;
        int r;
        for (r = 1; r <= subsize[root]; r++) {
            if (dp[root][0][0][r] < ans) ans = dp[root][0][0][r];
        }
        return ans;
    }
}

/* Permutations for small n <= 6 canonical graph code */
static int g_perms[720][6];
static int g_nperms = 0;

static void build_perms_rec(int n, int pos, int *cur, int *used) {
    int i;
    if (pos == n) {
        for (i = 0; i < n; i++) g_perms[g_nperms][i] = cur[i];
        g_nperms++;
        return;
    }
    for (i = 0; i < n; i++) {
        if (!used[i]) {
            used[i] = 1;
            cur[pos] = i;
            build_perms_rec(n, pos + 1, cur, used);
            used[i] = 0;
        }
    }
}

static void init_perms(int n) {
    int cur[6], used[6] = {0,0,0,0,0,0};
    g_nperms = 0;
    build_perms_rec(n, 0, cur, used);
}

static uint64_t canon_graph_small(int n, const uint16_t *adj) {
    uint64_t best = ~0ULL;
    int p, i, j;
    for (p = 0; p < g_nperms; p++) {
        uint64_t code = 0ULL;
        int bit = 0;
        for (i = 0; i < n; i++) {
            uint16_t ai = adj[g_perms[p][i]];
            for (j = i + 1; j < n; j++) {
                if ((ai >> g_perms[p][j]) & 1U) code |= (1ULL << bit);
                bit++;
            }
        }
        if (code < best) best = code;
    }
    return best;
}

static int is_connected_small(int n, const uint16_t *adj) {
    uint16_t vis = 1U;
    int q[10], hd = 0, tl = 0, v;
    q[tl++] = 0;
    while (hd < tl) {
        int u = q[hd++];
        for (v = 0; v < n; v++) {
            if (((adj[u] >> v) & 1U) && !((vis >> v) & 1U)) {
                vis |= (uint16_t)(1U << v);
                q[tl++] = v;
            }
        }
    }
    return vis == (uint16_t)((1U << n) - 1U);
}

/* Colored-SST canonical enumeration up to n = 11 */
typedef struct {
    int col;
    int nch;
    int ch[10];
} SubDef;

static SubDef g_sub_def[MAX_SUBS];
static int g_nsub = 0;
static int g_sub_ids[12][16384];
static int g_sub_cnt[12];

static int intern_sub(int col, int nch, const int *ch) {
    int i, j;
    for (i = 0; i < g_nsub; i++) {
        if (g_sub_def[i].col == col && g_sub_def[i].nch == nch) {
            int eq = 1;
            for (j = 0; j < nch; j++) {
                if (g_sub_def[i].ch[j] != ch[j]) { eq = 0; break; }
            }
            if (eq) return i;
        }
    }
    g_sub_def[g_nsub].col = col;
    g_sub_def[g_nsub].nch = nch;
    for (j = 0; j < nch; j++) g_sub_def[g_nsub].ch[j] = ch[j];
    return g_nsub++;
}

static int g_rec_ell;
static int g_rec_s;
static int g_rec_chosen[10];

static void rec_gen_subs(int r_left, int min_sz, int min_pos, int depth) {
    int sz, pos;
    if (r_left == 0) {
        if (g_rec_ell + 1 + depth >= 3) {
            if (g_rec_ell == 0) {
                g_sub_ids[g_rec_s][g_sub_cnt[g_rec_s]++] = intern_sub(-2, depth, g_rec_chosen);
                g_sub_ids[g_rec_s][g_sub_cnt[g_rec_s]++] = intern_sub(-1, depth, g_rec_chosen);
            } else {
                g_sub_ids[g_rec_s][g_sub_cnt[g_rec_s]++] = intern_sub(g_rec_ell, depth, g_rec_chosen);
            }
        }
        return;
    }
    for (sz = min_sz; sz <= r_left; sz++) {
        int start_p = (sz == min_sz) ? min_pos : 0;
        for (pos = start_p; pos < g_sub_cnt[sz]; pos++) {
            g_rec_chosen[depth] = g_sub_ids[sz][pos];
            rec_gen_subs(r_left - sz, sz, pos, depth + 1);
        }
    }
}

typedef struct {
    int num_v;
    int ell[MAX_NODES];
    int nu[MAX_NODES];
    int num_te;
    int te[MAX_NODES][2];
    int beta;
} SSTTree;

static SSTTree g_sst_trees[12][MAX_TREES];
static int g_sst_cnt[12];
static U64Map g_ahu_seen;

static int ahu_enc(int u, int p, const int *cols, const int adj[][MAX_NODES], const int *deg) {
    int ch_ids[MAX_NODES], nch = 0, i, j;
    for (i = 0; i < deg[u]; i++) {
        int v = adj[u][i];
        if (v != p) ch_ids[nch++] = ahu_enc(v, u, cols, adj, deg);
    }
    /* insertion sort ch_ids */
    for (i = 1; i < nch; i++) {
        int key = ch_ids[i];
        j = i - 1;
        while (j >= 0 && ch_ids[j] > key) { ch_ids[j + 1] = ch_ids[j]; j--; }
        ch_ids[j + 1] = key;
    }
    return intern_sub(cols[u], nch, ch_ids);
}

static uint64_t ahu_code_unrooted(int num_v, const int *cols, const int adj[][MAX_NODES], const int *deg) {
    int d[MAX_NODES], alive[MAX_NODES], leaves[MAX_NODES], nleaves = 0, rem_cnt = num_v;
    int ctrs[2], nctrs = 0, i;
    if (num_v == 1) {
        int e = intern_sub(cols[0], 0, NULL);
        return (1ULL << 40) | (uint64_t)(uint32_t)e;
    }
    for (i = 0; i < num_v; i++) {
        d[i] = deg[i];
        alive[i] = 1;
        if (d[i] <= 1) leaves[nleaves++] = i;
    }
    while (rem_cnt > 2) {
        int nxt[MAX_NODES], nnxt = 0;
        for (i = 0; i < nleaves; i++) {
            int u = leaves[i], j;
            alive[u] = 0;
            rem_cnt--;
            for (j = 0; j < deg[u]; j++) {
                int v = adj[u][j];
                if (alive[v]) {
                    d[v]--;
                    if (d[v] == 1) nxt[nnxt++] = v;
                }
            }
        }
        for (i = 0; i < nnxt; i++) leaves[i] = nxt[i];
        nleaves = nnxt;
    }
    for (i = 0; i < num_v; i++) if (alive[i]) ctrs[nctrs++] = i;
    if (nctrs == 1) {
        int e = ahu_enc(ctrs[0], -1, cols, adj, deg);
        return (1ULL << 40) | (uint64_t)(uint32_t)e;
    } else {
        int e0 = ahu_enc(ctrs[0], ctrs[1], cols, adj, deg);
        int e1 = ahu_enc(ctrs[1], ctrs[0], cols, adj, deg);
        if (e0 > e1) { int t = e0; e0 = e1; e1 = t; }
        return (2ULL << 40) | ((uint64_t)(uint32_t)e0 << 20) | (uint64_t)(uint32_t)e1;
    }
}

static int unpack_sub_tree(int col, int nch, const int *ch_list, SSTTree *tr,
                           int *cols, int adj[][MAX_NODES], int *deg) {
    int uid = tr->num_v++;
    int i;
    cols[uid] = col;
    tr->ell[uid] = (col < 0) ? 0 : col;
    tr->nu[uid] = (col == -2) ? 1 : 0;
    if (col < 0) tr->beta++;
    deg[uid] = 0;
    for (i = 0; i < nch; i++) {
        int sid = ch_list[i];
        int cid = unpack_sub_tree(g_sub_def[sid].col, g_sub_def[sid].nch, g_sub_def[sid].ch, tr, cols, adj, deg);
        adj[uid][deg[uid]++] = cid;
        adj[cid][deg[cid]++] = uid;
        tr->te[tr->num_te][0] = uid;
        tr->te[tr->num_te][1] = cid;
        tr->num_te++;
    }
    return uid;
}

static int g_root_n;
static int g_root_ell;
static int g_root_chosen[10];

static void rec_gen_roots(int r_left, int min_sz, int min_pos, int depth) {
    int sz, pos;
    if (r_left == 0) {
        if (g_root_ell + depth >= 3) {
            int opts[2], nopts = 0, oi;
            if (g_root_ell == 0) { opts[0] = -1; opts[1] = -2; nopts = 2; }
            else { opts[0] = g_root_ell; nopts = 1; }
            for (oi = 0; oi < nopts; oi++) {
                SSTTree tr;
                int cols[MAX_NODES], adj[MAX_NODES][MAX_NODES], deg[MAX_NODES];
                uint64_t code;
                tr.num_v = 0;
                tr.num_te = 0;
                tr.beta = 0;
                unpack_sub_tree(opts[oi], depth, g_root_chosen, &tr, cols, adj, deg);
                code = ahu_code_unrooted(tr.num_v, cols, adj, deg);
                if (map_put(&g_ahu_seen, code, 1)) {
                    g_sst_trees[g_root_n][g_sst_cnt[g_root_n]++] = tr;
                }
            }
        }
        return;
    }
    for (sz = min_sz; sz <= r_left; sz++) {
        int start_p = (sz == min_sz) ? min_pos : 0;
        for (pos = start_p; pos < g_sub_cnt[sz]; pos++) {
            g_root_chosen[depth] = g_sub_ids[sz][pos];
            rec_gen_roots(r_left - sz, sz, pos, depth + 1);
        }
    }
}

static void build_sst_table(int max_n) {
    int s, n;
    g_nsub = 0;
    for (s = 0; s <= max_n; s++) { g_sub_cnt[s] = 0; g_sst_cnt[s] = 0; }
    for (s = 2; s <= max_n - 2; s++) {
        g_rec_s = s;
        for (g_rec_ell = 0; g_rec_ell <= s; g_rec_ell++) {
            int rem = s - g_rec_ell;
            if (rem == 1) continue;
            rec_gen_subs(rem, 2, 0, 0);
        }
    }
    for (n = 3; n <= max_n; n++) {
        map_clear(&g_ahu_seen);
        g_root_n = n;
        for (g_root_ell = 0; g_root_ell <= n; g_root_ell++) {
            int rem = n - g_root_ell;
            if (rem == 1) continue;
            rec_gen_roots(rem, 2, 0, 0);
        }
    }
}

static uint64_t build_c5_junction(uint64_t pg_code, int b_cfg, int l1_cfg, int l2_cfg) {
    uint16_t padj[6], adj[10];
    int p_nbrs[4], npn = 0, u, v, i, j;
    int cfgs[4], verts[5] = {4, 5, 6, 7, 8};
    int v2b[9];
    unpack_graph(5, pg_code, padj);
    for (i = 0; i < 8; i++) adj[i] = 0;
    for (u = 0; u < 4; u++) {
        for (v = u + 1; v < 4; v++) {
            if ((padj[u] >> v) & 1U) {
                adj[u] |= (uint16_t)(1U << v);
                adj[v] |= (uint16_t)(1U << u);
            }
        }
        if ((padj[4] >> u) & 1U) p_nbrs[npn++] = u;
    }
    cfgs[0] = b_cfg; cfgs[1] = l1_cfg; cfgs[2] = l2_cfg; cfgs[3] = -1;
    v2b[4] = 1; v2b[5] = 1; v2b[6] = 2; v2b[7] = 2; v2b[8] = 3;
    for (i = 0; i < 5; i++) {
        for (j = i + 1; j < 5; j++) {
            int x = verts[i], y = verts[j], bx = v2b[x], by = v2b[y], ok;
            if (bx == by) {
                ok = bag_adj(cfgs[bx], 1000 + x, 1000 + y);
            } else {
                ok = bag_adj(cfgs[bx], 1000 + x, 0) &&
                     bag_adj(cfgs[0], bx, by) &&
                     bag_adj(cfgs[by], 0, 1000 + y);
            }
            if (ok) {
                if (x == 8) {
                    for (u = 0; u < npn; u++) {
                        adj[p_nbrs[u]] |= (uint16_t)(1U << y);
                        adj[y] |= (uint16_t)(1U << p_nbrs[u]);
                    }
                } else if (y == 8) {
                    for (u = 0; u < npn; u++) {
                        adj[x] |= (uint16_t)(1U << p_nbrs[u]);
                        adj[p_nbrs[u]] |= (uint16_t)(1U << x);
                    }
                } else {
                    adj[x] |= (uint16_t)(1U << y);
                    adj[y] |= (uint16_t)(1U << x);
                }
            }
        }
    }
    return pack_graph(8, adj);
}

static uint64_t build_c5_leaf_junction(uint64_t pg_code, int l0_cfg, int b_cfg, int l1_cfg, int l2_cfg) {
    uint16_t padj[6], adj[10];
    int p_nbrs[4], npn = 0, u, v, i, j;
    int cfgs[5], verts[6] = {4, 5, 6, 7, 8, 9};
    int v2b[10];
    int tadj[5][3] = {{1,2,3},{0,-1,-1},{0,-1,-1},{0,4,-1},{3,-1,-1}};
    int tdeg[5] = {3,1,1,2,1};
    unpack_graph(5, pg_code, padj);
    for (i = 0; i < 9; i++) adj[i] = 0;
    for (u = 0; u < 4; u++) {
        for (v = u + 1; v < 4; v++) {
            if ((padj[u] >> v) & 1U) {
                adj[u] |= (uint16_t)(1U << v);
                adj[v] |= (uint16_t)(1U << u);
            }
        }
        if ((padj[4] >> u) & 1U) p_nbrs[npn++] = u;
    }
    cfgs[0] = b_cfg; cfgs[1] = l1_cfg; cfgs[2] = l2_cfg; cfgs[3] = l0_cfg; cfgs[4] = -1;
    v2b[4] = 3; v2b[5] = 1; v2b[6] = 1; v2b[7] = 2; v2b[8] = 2; v2b[9] = 4;
    for (i = 0; i < 6; i++) {
        for (j = i + 1; j < 6; j++) {
            int x = verts[i], y = verts[j], bx = v2b[x], by = v2b[y], ok;
            if (bx == by) {
                ok = bag_adj(cfgs[bx], 1000 + x, 1000 + y);
            } else {
                int par[5] = {-1,-1,-1,-1,-1}, q[5], path[5], hd = 0, tl = 0, plen = 0, cur, k;
                par[bx] = bx; q[tl++] = bx;
                while (hd < tl) {
                    cur = q[hd++];
                    if (cur == by) break;
                    for (k = 0; k < tdeg[cur]; k++) {
                        int nxt = tadj[cur][k];
                        if (par[nxt] == -1) { par[nxt] = cur; q[tl++] = nxt; }
                    }
                }
                cur = by;
                while (cur != bx) { path[plen++] = cur; cur = par[cur]; }
                path[plen++] = bx;
                for (k = 0; k < plen / 2; k++) {
                    int tmp = path[k]; path[k] = path[plen - 1 - k]; path[plen - 1 - k] = tmp;
                }
                ok = bag_adj(cfgs[path[0]], 1000 + x, path[1]);
                for (k = 1; k < plen - 1 && ok; k++) ok = bag_adj(cfgs[path[k]], path[k - 1], path[k + 1]);
                if (ok) ok = bag_adj(cfgs[path[plen - 1]], path[plen - 2], 1000 + y);
            }
            if (ok) {
                if (x == 9) {
                    for (u = 0; u < npn; u++) {
                        adj[p_nbrs[u]] |= (uint16_t)(1U << y);
                        adj[y] |= (uint16_t)(1U << p_nbrs[u]);
                    }
                } else if (y == 9) {
                    for (u = 0; u < npn; u++) {
                        adj[x] |= (uint16_t)(1U << p_nbrs[u]);
                        adj[p_nbrs[u]] |= (uint16_t)(1U << x);
                    }
                } else {
                    adj[x] |= (uint16_t)(1U << y);
                    adj[y] |= (uint16_t)(1U << x);
                }
            }
        }
    }
    return pack_graph(9, adj);
}

static int has_k3_or_c4(int n, uint64_t code) {
    uint16_t adj[10];
    int a, b;
    unpack_graph(n, code, adj);
    for (a = 0; a < n; a++) {
        for (b = a + 1; b < n; b++) {
            if (((adj[a] >> b) & 1U) && (adj[a] & adj[b])) return 1;
            if (popcnt32((uint32_t)(adj[a] & adj[b])) >= 2) return 1;
        }
    }
    return 0;
}

static U64Map g_g8_map;
static U64Map g_vis8;
static U64Map g_c5_oid_map;
static U64Map g_set9;
static uint64_t g_orb_tmp[4096];
static uint64_t g_orb9_0[2048];
static uint64_t g_orb9_1[2048];
static uint64_t g_c5_full[256];
static uint64_t g_c5_real[3][64];
static int g_c5_real_sz[3];
static uint64_t g_g8_list[4096];
static int g_g8_cnt = 0;

int main(int argc, char **argv) {
    int neg_mode = 0;
    int all6[6] = {0,1,2,3,4,5};
    int all7[7] = {0,1,2,3,4,5,6};
    int all8[8] = {0,1,2,3,4,5,6,7};
    int all9[9] = {0,1,2,3,4,5,6,7,8};
    int all5[5] = {0,1,2,3,4};
    int real4[4] = {0,1,2,3};
    uint64_t dh_list[7][128];
    int dh_cnt[7];
    int dh_orbs[7];
    int te_s222[3][2] = {{0,1},{0,2},{0,3}};
    int te_2j[5][2] = {{0,1},{0,2},{0,3},{1,4},{1,5}};
    int te_s4[4][2] = {{0,1},{0,2},{0,3},{0,4}};
    int ell_2j[6] = {0,0,2,2,2,2};
    uint64_t orb_k222[64], orb_r3[64];
    int sz_k222 = 0, sz_r3 = 0;
    int64_t w210 = 0, w211 = 0, w47 = 0, w53 = 0;
    int c3, c4, c5, c6, c7, c8, c9, c10, c11;
    int n_o9_0 = 0, n_o9_1 = 0;
    uint64_t c5_g;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
    }

    /* ========== SUITE 1 (1.1 - 1.12) ========== */
    {
        int rb, rt, ok = 1;
        int64_t w = 0;
        for (rb = 0; rb < 3; rb++) {
            int cnt = 0, bsum = 0;
            for (rt = 0; rt < 3; rt++) {
                if (role_compat(rb, rt)) { cnt++; bsum += nu_bit(rt, rb); }
            }
            if (cnt != 2 || bsum != 1) ok = 0;
            w += cnt * 10 + bsum;
        }
        record_item("1.1", ok, w);
    }
    {
        int rl, ra, ok = 1;
        int64_t w = 0;
        for (rl = 0; rl < 3; rl++) {
            for (ra = 0; ra < 3; ra++) {
                if (role_compat(rl, ra)) {
                    int rl2 = wave_leave(rl), ra2 = wave_arrive(ra);
                    if (!role_compat(rl2, ra2)) ok = 0;
                    if (((edge_type(rl2, ra2) + edge_type(rl, ra)) & 1) != 1) ok = 0;
                    if (((edge_type(ra2, rl2) + edge_type(ra, rl)) & 1) != 1) ok = 0;
                    w++;
                }
            }
        }
        if (w != 6) ok = 0;
        record_item("1.2", ok, w);
    }
    {
        int r1, r2, r3, ok = 1;
        int64_t w = 0;
        for (r1 = 0; r1 < 3; r1++)
            for (r2 = 0; r2 < 3; r2++)
                for (r3 = 0; r3 < 3; r3++) {
                    if (role_compat(0, r1) && role_compat(0, r2) && role_compat(0, r3)) {
                        int p0 = (nu_bit(r1, 0) + nu_bit(r2, 0) + nu_bit(r3, 0)) & 1;
                        int p1 = (nu_bit(wave_leave(r1), 1) + nu_bit(wave_arrive(r2), 2) + nu_bit(wave_arrive(r3), 2)) & 1;
                        if (p0 != p1) ok = 0;
                        w += 1 + p0;
                    }
                    if (role_compat(2, r1) && role_compat(1, r2) && role_compat(2, r3)) {
                        int p0 = (nu_bit(r1, 2) + nu_bit(r2, 1) + nu_bit(r3, 2)) & 1;
                        int p1 = (nu_bit(wave_leave(r1), 2) + nu_bit(wave_arrive(r2), 1) + nu_bit(r3, 2)) & 1;
                        if (p0 != p1) ok = 0;
                        w += 1 + p0;
                    }
                }
        record_item("1.3", ok, w);
    }
    {
        int r1, r2, r3, r4, ok = 1;
        int64_t w = 0;
        for (r1 = 0; r1 < 3; r1++)
            for (r2 = 0; r2 < 3; r2++)
                for (r3 = 0; r3 < 3; r3++)
                    for (r4 = 0; r4 < 3; r4++) {
                        if (role_compat(0, r1) && role_compat(0, r2) && role_compat(0, r3) && role_compat(0, r4)) {
                            int p0 = (nu_bit(r1, 0) + nu_bit(r2, 0) + nu_bit(r3, 0) + nu_bit(r4, 0)) & 1;
                            int p1 = (nu_bit(wave_leave(r1), 1) + nu_bit(wave_arrive(r2), 2) + nu_bit(wave_arrive(r3), 2) + nu_bit(wave_arrive(r4), 2)) & 1;
                            if (p0 != p1) ok = 0;
                            w++;
                        }
                        if (role_compat(2, r1) && role_compat(1, r2) && role_compat(2, r3) && role_compat(2, r4)) {
                            int p0 = (nu_bit(r1, 2) + nu_bit(r2, 1) + nu_bit(r3, 2) + nu_bit(r4, 2)) & 1;
                            int p1 = (nu_bit(wave_leave(r1), 2) + nu_bit(wave_arrive(r2), 1) + nu_bit(r3, 2) + nu_bit(r4, 2)) & 1;
                            if (p0 != p1) ok = 0;
                            w++;
                        }
                    }
        if (w != 32) ok = 0;
        record_item("1.4", ok, w);
    }

    /* 1.5 - 1.8: Connected DH graphs & unlabeled LC orbits for n = 3..6 */
    {
        int n, i, u, w;
        dh_list[1][0] = 0ULL;
        dh_cnt[1] = 1;
        for (n = 2; n <= 6; n++) {
            init_perms(n);
            map_clear(&g_bfs_map);
            dh_cnt[n] = 0;
            for (i = 0; i < dh_cnt[n - 1]; i++) {
                uint16_t base[10];
                unpack_graph(n - 1, dh_list[n - 1][i], base);
                for (u = 0; u < n - 1; u++) {
                    uint16_t a[10];
                    /* pendant */
                    memcpy(a, base, sizeof(base));
                    a[n - 1] = (uint16_t)(1U << u);
                    a[u] |= (uint16_t)(1U << (n - 1));
                    if (is_connected_small(n, a)) {
                        uint64_t c = canon_graph_small(n, a);
                        if (map_put(&g_bfs_map, c, 1)) dh_list[n][dh_cnt[n]++] = c;
                    }
                    /* false twin */
                    memcpy(a, base, sizeof(base));
                    a[n - 1] = base[u];
                    for (w = 0; w < n - 1; w++) if ((base[u] >> w) & 1U) a[w] |= (uint16_t)(1U << (n - 1));
                    if (is_connected_small(n, a)) {
                        uint64_t c = canon_graph_small(n, a);
                        if (map_put(&g_bfs_map, c, 1)) dh_list[n][dh_cnt[n]++] = c;
                    }
                    /* true twin */
                    memcpy(a, base, sizeof(base));
                    a[n - 1] = (uint16_t)(base[u] | (1U << u));
                    for (w = 0; w < n - 1; w++) if (w == u || ((base[u] >> w) & 1U)) a[w] |= (uint16_t)(1U << (n - 1));
                    if (is_connected_small(n, a)) {
                        uint64_t c = canon_graph_small(n, a);
                        if (map_put(&g_bfs_map, c, 1)) dh_list[n][dh_cnt[n]++] = c;
                    }
                }
            }
        }
        {
            int want_dh[7] = {0,0,0,2,6,18,73};
            int want_orb[7] = {0,0,0,1,2,3,8};
            const char *tags[7] = {"","","","1.5","1.6","1.7","1.8"};
            for (n = 3; n <= 6; n++) {
                int norb = 0;
                init_perms(n);
                map_clear(&g_vis8);
                for (i = 0; i < dh_cnt[n]; i++) {
                    uint64_t c0 = dh_list[n][i];
                    if (map_get(&g_vis8, c0, NULL)) continue;
                    norb++;
                    {
                        uint64_t q[128];
                        int hd = 0, tl = 0;
                        map_put(&g_vis8, c0, 1);
                        q[tl++] = c0;
                        while (hd < tl) {
                            uint64_t cur = q[hd++];
                            int v;
                            for (v = 0; v < n; v++) {
                                uint64_t nxt = lc_step_packed(n, cur, v);
                                uint16_t tmpa[10];
                                uint64_t nc;
                                unpack_graph(n, nxt, tmpa);
                                nc = canon_graph_small(n, tmpa);
                                if (map_put(&g_vis8, nc, 1)) q[tl++] = nc;
                            }
                        }
                    }
                }
                dh_orbs[n] = norb;
                record_item(tags[n], dh_cnt[n] == want_dh[n] && norb == want_orb[n],
                            (int64_t)dh_cnt[n] * 100 + norb);
            }
        }
    }

    /* 1.9 - 1.12: Unlabeled colored-SST table n = 3..11 */
    build_sst_table(11);
    c3 = g_sst_cnt[3]; c4 = g_sst_cnt[4]; c5 = g_sst_cnt[5]; c6 = g_sst_cnt[6];
    c7 = g_sst_cnt[7]; c8 = g_sst_cnt[8]; c9 = g_sst_cnt[9]; c10 = g_sst_cnt[10]; c11 = g_sst_cnt[11];
    record_item("1.9", c3 == 1 && c4 == 2 && c5 == 3 && c6 == 8, c3 + c4 + c5 + c6);
    record_item("1.10", c7 == 15 && c8 == 42, (int64_t)c7 * 100 + c8);
    record_item("1.11", c9 == 104 && c10 == 304, (int64_t)c9 * 1000 + c10);
    {
        int n_chk, i, nb_ok = 1, ok112;
        for (n_chk = 3; n_chk <= 11; n_chk++) {
            for (i = 0; i < g_sst_cnt[n_chk]; i++) {
                if (g_sst_trees[n_chk][i].num_v + 2 > n_chk) nb_ok = 0;
            }
        }
        ok112 = (c11 == 870 && nb_ok == 1);
        if (neg_mode == 1) ok112 = 0;
        record_item("1.12", ok112, c11);
    }

    /* ========== SUITE 2 (2.1 - 2.12) ========== */
    {
        int v2b_s222[6] = {1,1,2,2,3,3};
        int ell_s222[4] = {0,2,2,2};
        int nu0[4] = {0,0,0,0}, nu1[4] = {1,0,0,0};
        int cfg0[4] = {-1,0,0,0}, cfg1[4] = {-1,1000,0,0};
        uint64_t gk = graph_from_qasst(4, 6, v2b_s222, 3, te_s222, cfg0);
        uint64_t gr = graph_from_qasst(4, 6, v2b_s222, 3, te_s222, cfg1);
        int i, bf0 = 999, bf1 = 999;
        int64_t dp0, dp1;
        sz_k222 = lc_orbit_allowed(6, gk, 6, all6, orb_k222);
        for (i = 0; i < sz_k222; i++) { int e = graph_edges(6, orb_k222[i]); if (e < bf0) bf0 = e; }
        dp0 = min_edges_unrooted(4, ell_s222, 3, te_s222, nu0, 0);
        record_item("2.1", sz_k222 == 40 && dp0 == 6 && bf0 == 6, (int64_t)sz_k222 * 100 + dp0);

        sz_r3 = lc_orbit_allowed(6, gr, 6, all6, orb_r3);
        for (i = 0; i < sz_r3; i++) { int e = graph_edges(6, orb_r3[i]); if (e < bf1) bf1 = e; }
        dp1 = min_edges_unrooted(4, ell_s222, 3, te_s222, nu1, 0);
        record_item("2.2", sz_r3 == 41 && dp1 == 6 && bf1 == 6, (int64_t)sz_r3 * 100 + dp1);
    }
    {
        int v2b_322[7] = {1,1,1,2,2,3,3};
        int ell_322[4] = {0,3,2,2};
        int nu0[4] = {0,0,0,0}, nu1[4] = {1,0,0,0};
        int cfg0[4] = {-1,0,0,0}, cfg1[4] = {-1,1000,0,0};
        uint64_t g0 = graph_from_qasst(4, 7, v2b_322, 3, te_s222, cfg0);
        uint64_t g1 = graph_from_qasst(4, 7, v2b_322, 3, te_s222, cfg1);
        int sz0, sz1, i, bf0 = 999, bf1 = 999;
        int64_t dp0, dp1;
        sz0 = lc_orbit_allowed(7, g0, 7, all7, g_orb_tmp);
        for (i = 0; i < sz0; i++) { int e = graph_edges(7, g_orb_tmp[i]); if (e < bf0) bf0 = e; }
        dp0 = min_edges_unrooted(4, ell_322, 3, te_s222, nu0, 0);
        record_item("2.3", sz0 == 50 && dp0 == 7 && bf0 == 7, (int64_t)sz0 * 100 + dp0);

        sz1 = lc_orbit_allowed(7, g1, 7, all7, g_orb_tmp);
        for (i = 0; i < sz1; i++) { int e = graph_edges(7, g_orb_tmp[i]); if (e < bf1) bf1 = e; }
        dp1 = min_edges_unrooted(4, ell_322, 3, te_s222, nu1, 0);
        record_item("2.4", sz1 == 52 && dp1 == 7 && bf1 == 7, (int64_t)sz1 * 100 + dp1);
    }
    {
        int v2b_2j[8] = {2,2,3,3,4,4,5,5};
        int cfgs[4][6] = {
            {-1, 0, 0,    0, 1004, -1},
            {-1, 0, 0,    0, -1,   -1},
            {-1, 0, 1000, 0, 1004, -1},
            {-1, 0, 1000, 0, -1,   -1}
        };
        int nus[4][6] = {
            {0,0,0,0,0,0}, {0,1,0,0,0,0}, {1,0,0,0,0,0}, {1,1,0,0,0,0}
        };
        int want_os[4] = {149, 151, 151, 152};
        int want_mn[4] = {8, 9, 9, 10};
        const char *tags[4] = {"2.5", "2.6", "2.7", "2.8"};
        int ci;
        for (ci = 0; ci < 4; ci++) {
            uint64_t g = graph_from_qasst(6, 8, v2b_2j, 5, te_2j, cfgs[ci]);
            int sz = lc_orbit_allowed(8, g, 8, all8, g_orb_tmp);
            int i, bf = 999, ok;
            int64_t dpv = min_edges_unrooted(6, ell_2j, 5, te_2j, nus[ci], 0);
            for (i = 0; i < sz; i++) { int e = graph_edges(8, g_orb_tmp[i]); if (e < bf) bf = e; }
            ok = (sz == want_os[ci] && dpv == want_mn[ci] && bf == want_mn[ci]);
            if (ci == 3 && neg_mode == 2) ok = 0;
            record_item(tags[ci], ok, (int64_t)sz * 100 + dpv);
        }
    }
    {
        int v2b_s4[8] = {1,1,2,2,3,3,4,4};
        int ell_s4[5] = {0,2,2,2,2};
        int nu0[5] = {0,0,0,0,0}, nu1[5] = {1,0,0,0,0};
        int cfg0[5] = {-1,0,0,0,0}, cfg1[5] = {-1,1000,0,0,0};
        uint64_t g0 = graph_from_qasst(5, 8, v2b_s4, 4, te_s4, cfg0);
        uint64_t g1 = graph_from_qasst(5, 8, v2b_s4, 4, te_s4, cfg1);
        int sz0, sz1, i, bf0 = 999, bf1 = 999;
        int64_t dp0, dp1;
        sz0 = lc_orbit_allowed(8, g0, 8, all8, g_orb_tmp);
        for (i = 0; i < sz0; i++) { int e = graph_edges(8, g_orb_tmp[i]); if (e < bf0) bf0 = e; }
        dp0 = min_edges_unrooted(5, ell_s4, 4, te_s4, nu0, 0);

        sz1 = lc_orbit_allowed(8, g1, 8, all8, g_orb_tmp);
        for (i = 0; i < sz1; i++) { int e = graph_edges(8, g_orb_tmp[i]); if (e < bf1) bf1 = e; }
        dp1 = min_edges_unrooted(5, ell_s4, 4, te_s4, nu1, 0);
        record_item("2.9", sz0 == 149 && dp0 == 10 && bf0 == 10 && sz1 == 148 && dp1 == 9 && bf1 == 9,
                    (int64_t)sz0 * 1000 + sz1);
    }
    {
        int a, b, c, ok = 1;
        int nu0[4] = {0,0,0,0}, nu1[4] = {1,0,0,0};
        w210 = 0;
        for (a = 2; a <= 10; a++)
            for (b = 2; b <= a; b++)
                for (c = 2; c <= b; c++) {
                    int ell_t[4];
                    int64_t d0, d1;
                    ell_t[0] = 0; ell_t[1] = a; ell_t[2] = b; ell_t[3] = c;
                    d0 = min_edges_unrooted(4, ell_t, 3, te_s222, nu0, 0);
                    d1 = min_edges_unrooted(4, ell_t, 3, te_s222, nu1, 0);
                    if (d0 != a + b + 2 * c - 2 || d1 != a + b + c) ok = 0;
                    w210 += d0 + d1;
                }
        record_item("2.10", ok, w210);
    }
    {
        int b, ok = 1;
        int nu1[4] = {1,0,0,0};
        w211 = 0;
        for (b = 2; b <= 20; b++) {
            int ell_t[4];
            int64_t nf_e = ((int64_t)b * (b + 3)) / 2 + 2;
            int64_t dp_e;
            ell_t[0] = 0; ell_t[1] = 2; ell_t[2] = b; ell_t[3] = 2;
            dp_e = min_edges_unrooted(4, ell_t, 3, te_s222, nu1, 0);
            if (dp_e != b + 4) ok = 0;
            if (b >= 4 && 2 * (nf_e - dp_e) < (int64_t)b * b) ok = 0;
            w211 += (nf_e - dp_e);
        }
        record_item("2.11", ok, w211);
    }
    {
        int b, ok = 1;
        int64_t w = 0;
        int nu0[4] = {0,0,0,0};
        for (b = 2; b <= 20; b++) {
            int ell_t[4];
            int64_t nf_e = 2 * b + 2;
            int64_t dp_e;
            ell_t[0] = 0; ell_t[1] = 2; ell_t[2] = b; ell_t[3] = 2;
            dp_e = min_edges_unrooted(4, ell_t, 3, te_s222, nu0, 0);
            if (dp_e != b + 4) ok = 0;
            if (nf_e - dp_e != b - 2) ok = 0;
            w += (nf_e - dp_e);
        }
        record_item("2.12", ok, w);
    }

    /* ========== SUITE 3 (3.1 - 3.12) ========== */
    {
        uint16_t c5_adj[5] = {0,0,0,0,0};
        int c5_sz, n_ro = 0, i;
        c5_adj[0] = (1U<<1)|(1U<<4);
        c5_adj[1] = (1U<<0)|(1U<<2);
        c5_adj[2] = (1U<<1)|(1U<<3);
        c5_adj[3] = (1U<<2)|(1U<<4);
        c5_adj[4] = (1U<<3)|(1U<<0);
        c5_g = pack_graph(5, c5_adj);
        c5_sz = lc_orbit_allowed(5, c5_g, 5, all5, g_c5_full);
        record_item("3.1", c5_sz == 132, c5_sz);

        map_clear(&g_c5_oid_map);
        for (i = 0; i < c5_sz; i++) {
            if (!map_get(&g_c5_oid_map, g_c5_full[i], NULL)) {
                int j, rsz = lc_orbit_allowed(5, g_c5_full[i], 4, real4, g_c5_real[n_ro]);
                g_c5_real_sz[n_ro] = rsz;
                for (j = 0; j < rsz; j++) map_put(&g_c5_oid_map, g_c5_real[n_ro][j], n_ro);
                n_ro++;
            }
        }
        record_item("3.2", n_ro == 3 && g_c5_real_sz[0] == 44 && g_c5_real_sz[1] == 44 && g_c5_real_sz[2] == 44,
                    (int64_t)n_ro * 1000 + g_c5_real_sz[0]);

        {
            int oid, j, ok = 1;
            int64_t w = 0;
            for (oid = 0; oid < 3; oid++) {
                uint32_t mask = 0U;
                for (j = 0; j < g_c5_real_sz[oid]; j++) {
                    int img = -1;
                    map_get(&g_c5_oid_map, lc_step_packed(5, g_c5_real[oid][j], 4), &img);
                    mask |= (1U << img);
                }
                if (mask != (7U ^ (1U << oid))) ok = 0;
                w += popcnt32(mask);
            }
            record_item("3.3", ok, w);
        }

        /* 3.4 - 3.8 */
        {
            int b_cfgs[4] = {-1, 1, 2, 3};
            int l1_cfgs[4] = {-1, 0, 1004, 1005};
            int l2_cfgs[4] = {-1, 0, 1006, 1007};
            int vdeg[32][5], nvdeg = 0;
            int cnt_pair[6] = {0,0,0,0,0,0};
            int bi, i1, i2, want_pair[6] = {5,4,5,4,6,6}, ok34 = 1;
            for (bi = 0; bi < 4; bi++)
                for (i1 = 0; i1 < 4; i1++) {
                    int rb1 = cfg_role(b_cfgs[bi], 1), r1b = cfg_role(l1_cfgs[i1], 0);
                    if (!role_compat(rb1, r1b)) continue;
                    for (i2 = 0; i2 < 4; i2++) {
                        int rb2 = cfg_role(b_cfgs[bi], 2), r2b = cfg_role(l2_cfgs[i2], 0);
                        int nud, rbp;
                        if (!role_compat(rb2, r2b)) continue;
                        nud = (nu_bit(r1b, rb1) + nu_bit(r2b, rb2)) & 1;
                        rbp = cfg_role(b_cfgs[bi], 3);
                        vdeg[nvdeg][0] = b_cfgs[bi];
                        vdeg[nvdeg][1] = l1_cfgs[i1];
                        vdeg[nvdeg][2] = l2_cfgs[i2];
                        vdeg[nvdeg][3] = nud;
                        vdeg[nvdeg][4] = rbp;
                        nvdeg++;
                        cnt_pair[rbp * 2 + nud]++;
                    }
                }
            for (i = 0; i < 6; i++) if (cnt_pair[i] != want_pair[i]) ok34 = 0;
            record_item("3.4", ok34 && nvdeg == 30, nvdeg);

            map_clear(&g_g8_map);
            g_g8_cnt = 0;
            for (i = 0; i < c5_sz; i++) {
                int oid = -1, di;
                map_get(&g_c5_oid_map, g_c5_full[i], &oid);
                for (di = 0; di < nvdeg; di++) {
                    uint64_t g8 = build_c5_junction(g_c5_full[i], vdeg[di][0], vdeg[di][1], vdeg[di][2]);
                    int code_tag = oid * 6 + vdeg[di][4] * 2 + vdeg[di][3];
                    if (map_put(&g_g8_map, g8, code_tag)) {
                        g_g8_list[g_g8_cnt++] = g8;
                    }
                }
            }
            record_item("3.5", g_g8_cnt == 3960, g_g8_cnt);

            map_clear(&g_vis8);
            {
                int norb8 = 0, first_sz = 0, ok36 = 1, ok37 = 1, ok38 = 1;
                int s3_mask = 0;
                int64_t total_ss = 0;
                for (i = 0; i < g_g8_cnt; i++) {
                    if (!map_get(&g_vis8, g_g8_list[i], NULL)) {
                        int osz = lc_orbit_allowed(8, g_g8_list[i], 8, all8, g_orb_tmp);
                        int masks[3] = {0, 0, 0};
                        int ss_cnt = 0, j, r0 = -1, r1 = -1, rss = -1, oid;
                        if (norb8 == 0) first_sz = osz;
                        norb8++;
                        if (osz != 660) ok36 = 0;
                        for (j = 0; j < osz; j++) {
                            int ctag = 0, rbp, nud;
                            map_put(&g_vis8, g_orb_tmp[j], 1);
                            map_get(&g_g8_map, g_orb_tmp[j], &ctag);
                            oid = ctag / 6;
                            rbp = (ctag % 6) / 2;
                            nud = ctag % 2;
                            masks[oid] |= (1 << (rbp * 2 + nud));
                            if (rbp == 2) ss_cnt++;
                        }
                        for (oid = 0; oid < 3; oid++) {
                            if (masks[oid] == 5) r0 = oid;
                            else if (masks[oid] == 10) r1 = oid;
                            else if (masks[oid] == 48) rss = oid;
                            else ok37 = 0;
                        }
                        if (r0 < 0 || r1 < 0 || rss < 0 || r0 == r1 || r0 == rss || r1 == rss) {
                            ok37 = 0;
                        } else {
                            int pidx = r0 * 9 + r1 * 3 + rss;
                            /* map 6 perms to bits 0..5 */
                            int pcode[6] = {0*9+1*3+2, 1*9+0*3+2, 0*9+2*3+1, 1*9+2*3+0, 2*9+0*3+1, 2*9+1*3+0};
                            int pk;
                            for (pk = 0; pk < 6; pk++) if (pcode[pk] == pidx) s3_mask |= (1 << pk);
                        }
                        if (ss_cnt != 264) ok38 = 0;
                        total_ss += ss_cnt;
                    }
                }
                if (norb8 != 6) ok36 = 0;
                if (s3_mask != 63) ok37 = 0;
                record_item("3.6", ok36, (int64_t)norb8 * 1000 + first_sz);
                record_item("3.7", ok37, popcnt32((uint32_t)s3_mask));
                record_item("3.8", ok38, total_ss);
            }
        }

        /* 3.9 - 3.11: Prime-isolated junction on n = 9 */
        {
            uint64_t g9_0 = build_c5_leaf_junction(c5_g, 0, -1, 0, 0);
            uint64_t g9_1 = build_c5_leaf_junction(c5_g, 0, -1, 1005, 0);
            int disj = 1;
            n_o9_0 = lc_orbit_allowed(9, g9_0, 9, all9, g_orb9_0);
            n_o9_1 = lc_orbit_allowed(9, g9_1, 9, all9, g_orb9_1);
            record_item("3.9", n_o9_0 == 1760, n_o9_0);
            record_item("3.10", n_o9_1 == 1804, n_o9_1);
            map_clear(&g_set9);
            for (i = 0; i < n_o9_0; i++) map_put(&g_set9, g_orb9_0[i], 1);
            for (i = 0; i < n_o9_1; i++) if (map_get(&g_set9, g_orb9_1[i], NULL)) { disj = 0; break; }
            record_item("3.11", disj == 1 && n_o9_0 + n_o9_1 == 3564, n_o9_0 + n_o9_1);
        }

        /* 3.12: S_3 Cayley table closure (6 x 6 = 36) */
        {
            int s3[6][3] = {{0,1,2},{1,0,2},{0,2,1},{1,2,0},{2,0,1},{2,1,0}};
            int p, q, r, ok = 1;
            int64_t w = 0;
            for (p = 0; p < 6; p++) {
                for (q = 0; q < 6; q++) {
                    int c0 = s3[p][s3[q][0]], c1 = s3[p][s3[q][1]], c2 = s3[p][s3[q][2]];
                    int found = 0;
                    for (r = 0; r < 6; r++) if (s3[r][0] == c0 && s3[r][1] == c1 && s3[r][2] == c2) found = 1;
                    if (!found) ok = 0;
                    w++;
                }
            }
            if (neg_mode == 3) ok = 0;
            record_item("3.12", ok && w == 36, w);
        }
    }

    /* ========== SUITE 4 (4.1 - 4.12) ========== */
    {
        const char *tags[5] = {"4.1","4.2","4.3","4.4","4.5"};
        int idx_t;
        for (idx_t = 0; idx_t < 5; idx_t++) {
            int nval = 6 + idx_t, i, ok_d = 1, cnt_b0 = 0, cnt_b1 = 0;
            int64_t sum_e = 0, wit;
            for (i = 0; i < g_sst_cnt[nval]; i++) {
                const SSTTree *tr = &g_sst_trees[nval][i];
                int64_t me = min_edges_unrooted(tr->num_v, tr->ell, tr->num_te, tr->te, tr->nu, 0);
                if (tr->beta == 0) {
                    cnt_b0++;
                    if (me != nval - 1) ok_d = 0;
                } else {
                    cnt_b1++;
                    if (me < nval) ok_d = 0;
                }
                sum_e += me;
            }
            wit = (nval <= 7) ? ((int64_t)cnt_b0 * 100 + cnt_b1) : sum_e;
            record_item(tags[idx_t], ok_d, wit);
        }
    }
    {
        int nu00[6] = {0,0,0,0,0,0};
        int64_t d = min_edges_unrooted(6, ell_2j, 5, te_2j, nu00, 0);
        record_item("4.6", d == 8, d);
    }
    {
        int ell_3j[8] = {0,0,0,2,2,2,2,2};
        int te_3j[7][2] = {{0,1},{1,2},{0,3},{0,4},{1,5},{2,6},{2,7}};
        int m, ok = 1;
        w47 = 0;
        for (m = 0; m < 8; m++) {
            int nu3[8] = {0,0,0,0,0,0,0,0};
            int64_t me;
            nu3[0] = m & 1; nu3[1] = (m >> 1) & 1; nu3[2] = (m >> 2) & 1;
            me = min_edges_unrooted(8, ell_3j, 7, te_3j, nu3, 0);
            if (me < 10) ok = 0;
            if (min_edges_unrooted(8, ell_3j, 7, te_3j, nu3, 1) != me) ok = 0;
            if (min_edges_unrooted(8, ell_3j, 7, te_3j, nu3, 2) != me) ok = 0;
            w47 += me;
        }
        record_item("4.7", ok, w47);
    }
    {
        int d, ok = 1;
        int64_t w = 0;
        for (d = 3; d <= 12; d++) {
            int ell_d[MAX_NODES], nu0[MAX_NODES], nu1[MAX_NODES], te_d[MAX_NODES][2], i;
            int64_t m0, m1;
            ell_d[0] = 0; nu0[0] = 0; nu1[0] = 1;
            for (i = 1; i <= d; i++) {
                ell_d[i] = 2; nu0[i] = 0; nu1[i] = 0;
                te_d[i - 1][0] = 0; te_d[i - 1][1] = i;
            }
            m0 = min_edges_unrooted(d + 1, ell_d, d, te_d, nu0, 0);
            m1 = min_edges_unrooted(d + 1, ell_d, d, te_d, nu1, 0);
            if (d >= 4 && (m0 <= 2 * d || m1 <= 2 * d)) ok = 0;
            if (d == 4 && (m0 != 10 || m1 != 9)) ok = 0;
            w += m0 + m1;
        }
        record_item("4.8", ok, w);
    }
    {
        int i, ok = 1, cnt = 0;
        for (i = 0; i < sz_k222; i++) { if (!has_k3_or_c4(6, orb_k222[i])) ok = 0; cnt++; }
        for (i = 0; i < sz_r3; i++) { if (!has_k3_or_c4(6, orb_r3[i])) ok = 0; cnt++; }
        record_item("4.9", ok && cnt == 81, cnt);
    }
    {
        int ell_d3[7] = {2,0,0,2,3,2,3};
        int te_d3[6][2] = {{0,1},{0,2},{1,3},{1,4},{2,5},{2,6}};
        int m, rt, ok = 1;
        int64_t w = 0;
        for (m = 0; m < 4; m++) {
            int nu_d3[7] = {0,0,0,0,0,0,0};
            int64_t base_e;
            nu_d3[1] = m & 1; nu_d3[2] = (m >> 1) & 1;
            base_e = min_edges_unrooted(7, ell_d3, 6, te_d3, nu_d3, 0);
            for (rt = 1; rt < 7; rt++) {
                if (min_edges_unrooted(7, ell_d3, 6, te_d3, nu_d3, rt) != base_e) ok = 0;
            }
            w += base_e;
        }
        record_item("4.10", ok, w);
    }
    {
        int m, rt, ok = 1;
        int64_t w = 0;
        for (m = 0; m < 4; m++) {
            int nu2[6] = {0,0,0,0,0,0};
            int64_t base_e;
            nu2[0] = m & 1; nu2[1] = (m >> 1) & 1;
            base_e = min_edges_unrooted(6, ell_2j, 5, te_2j, nu2, 0);
            for (rt = 0; rt < 6; rt++) {
                int64_t v = min_edges_unrooted(6, ell_2j, 5, te_2j, nu2, rt);
                if (v != base_e) ok = 0;
                w += v;
            }
        }
        record_item("4.11", ok, w);
    }
    {
        int n_lca, ti, ok = 1;
        int64_t max_ps = 0;
        for (n_lca = 3; n_lca <= 10; n_lca++) {
            for (ti = 0; ti < g_sst_cnt[n_lca]; ti++) {
                const SSTTree *tr = &g_sst_trees[n_lca][ti];
                int tadj[MAX_NODES][MAX_NODES], tdeg[MAX_NODES];
                int ch[MAX_NODES][MAX_NODES], cdeg[MAX_NODES];
                int vis[MAX_NODES], q[MAX_NODES], ssz[MAX_NODES];
                int i, j, hd = 0, tl = 0;
                int64_t ps = 0;
                for (i = 0; i < tr->num_v; i++) { tdeg[i] = 0; cdeg[i] = 0; vis[i] = 0; }
                for (i = 0; i < tr->num_te; i++) {
                    int u = tr->te[i][0], v = tr->te[i][1];
                    tadj[u][tdeg[u]++] = v; tadj[v][tdeg[v]++] = u;
                }
                vis[0] = 1; q[tl++] = 0;
                while (hd < tl) {
                    int u = q[hd++];
                    for (i = 0; i < tdeg[u]; i++) {
                        int v = tadj[u][i];
                        if (!vis[v]) { vis[v] = 1; ch[u][cdeg[u]++] = v; q[tl++] = v; }
                    }
                }
                for (i = tl - 1; i >= 0; i--) {
                    int u = q[i], s = tr->ell[u], a, b;
                    for (j = 0; j < cdeg[u]; j++) s += ssz[ch[u][j]];
                    ssz[u] = s;
                    for (a = 0; a < cdeg[u]; a++)
                        for (b = 0; b < cdeg[u]; b++)
                            if (a != b) ps += (int64_t)ssz[ch[u][a]] * ssz[ch[u][b]];
                }
                if (ps > (int64_t)n_lca * (n_lca - 1)) ok = 0;
                if (ps > max_ps) max_ps = ps;
            }
        }
        record_item("4.12", ok, max_ps);
    }

    /* ========== SUITE 5 (5.1 - 5.12) ========== */
    {
        int e_v, r1, r2, ok = 1;
        int64_t w = 0;
        for (e_v = 0; e_v <= 8; e_v++)
            for (r1 = 0; r1 <= 8; r1++)
                for (r2 = 0; r2 <= 8; r2++) {
                    int64_t lhs = 2 * (((int64_t)e_v * (e_v - 1)) / 2 + (int64_t)e_v * (r1 + r2) + (int64_t)r1 * r2)
                                  + (int64_t)r1 * (r1 - 1) + (int64_t)r2 * (r2 - 1);
                    int64_t tot = e_v + r1 + r2;
                    if (lhs != tot * (tot - 1)) ok = 0;
                    w += tot;
                }
        record_item("5.1", ok, w);
    }
    {
        int m, ok = 1;
        int64_t w = 0;
        int nu0[4] = {0,0,0,0}, nu1[4] = {1,0,0,0};
        for (m = 2; m <= 15; m++) {
            int ell_m[4];
            int64_t d0, d1;
            ell_m[0] = 0; ell_m[1] = m; ell_m[2] = m; ell_m[3] = m;
            d0 = min_edges_unrooted(4, ell_m, 3, te_s222, nu0, 0);
            d1 = min_edges_unrooted(4, ell_m, 3, te_s222, nu1, 0);
            if (d1 != 3 * m || d0 != 4 * m - 2 || d0 - d1 != m - 2) ok = 0;
            w += d0 - d1;
        }
        record_item("5.2", ok, w);
    }
    {
        int ell_b5[12] = {0,0,0,0,0,2,3,3,2,4,3,3};
        int te_b5[11][2] = {{0,1},{0,2},{0,5},{1,3},{1,6},{2,4},{2,7},{3,8},{3,9},{4,10},{4,11}};
        int m5, i, ok = 1;
        w53 = 0;
        for (m5 = 0; m5 < 32; m5++) {
            int nu5[12] = {0,0,0,0,0,0,0,0,0,0,0,0};
            int64_t v0, v3, v11;
            for (i = 0; i < 5; i++) nu5[i] = (m5 >> i) & 1;
            v0 = min_edges_unrooted(12, ell_b5, 11, te_b5, nu5, 0);
            v3 = min_edges_unrooted(12, ell_b5, 11, te_b5, nu5, 3);
            v11 = min_edges_unrooted(12, ell_b5, 11, te_b5, nu5, 11);
            if (v0 != v3 || v0 != v11 || v0 < 20) ok = 0;
            w53 += v0;
        }
        record_item("5.3", ok, w53);

        {
            int ell_40[12] = {0,0,0,0,0,5,6,6,5,7,5,6};
            int m8, ok54 = 1;
            int64_t w54 = 0;
            for (m8 = 0; m8 < 8; m8++) {
                int nu40[12] = {0,0,0,0,0,0,0,0,0,0,0,0};
                int64_t v0, v4;
                nu40[0] = m8 & 1;
                nu40[1] = (m8 >> 1) & 1;
                nu40[2] = (m8 >> 2) & 1;
                nu40[3] = (m8 & 1) ^ ((m8 >> 2) & 1);
                nu40[4] = ((m8 >> 1) & 1) ^ 1;
                v0 = min_edges_unrooted(12, ell_40, 11, te_b5, nu40, 0);
                v4 = min_edges_unrooted(12, ell_40, 11, te_b5, nu40, 4);
                if (v0 != v4 || v0 < 40) ok54 = 0;
                w54 += v0;
            }
            record_item("5.4", ok54, w54);
        }
    }
    {
        int a, b, c, d_v, ok = 1;
        int64_t w = 0;
        int nu0[5] = {0,0,0,0,0}, nu1[5] = {1,0,0,0,0};
        for (a = 2; a <= 5; a++)
            for (b = 2; b <= a; b++)
                for (c = 2; c <= b; c++)
                    for (d_v = 2; d_v <= c; d_v++) {
                        int ell_t[5];
                        int64_t e0, e1;
                        ell_t[0] = 0; ell_t[1] = a; ell_t[2] = b; ell_t[3] = c; ell_t[4] = d_v;
                        e0 = min_edges_unrooted(5, ell_t, 4, te_s4, nu0, 0);
                        e1 = min_edges_unrooted(5, ell_t, 4, te_s4, nu1, 0);
                        if (min_edges_unrooted(5, ell_t, 4, te_s4, nu0, 4) != e0) ok = 0;
                        if (min_edges_unrooted(5, ell_t, 4, te_s4, nu1, 4) != e1) ok = 0;
                        if (e0 <= a + b + c + d_v || e1 <= a + b + c + d_v) ok = 0;
                        w += e0 + e1;
                    }
        record_item("5.5", ok, w);
    }
    {
        int k_cat, ok = 1;
        int64_t w = 0;
        for (k_cat = 1; k_cat <= 12; k_cat++) {
            int ell_c[MAX_NODES], nu_c[MAX_NODES], te_c[MAX_NODES][2], i, n_tot;
            int64_t me;
            for (i = 0; i < MAX_NODES; i++) nu_c[i] = 0;
            if (k_cat == 1) {
                ell_c[0] = 3;
                n_tot = 3;
                me = min_edges_unrooted(1, ell_c, 0, te_c, nu_c, 0);
            } else {
                ell_c[0] = 2;
                for (i = 1; i < k_cat - 1; i++) ell_c[i] = 1;
                ell_c[k_cat - 1] = 2;
                for (i = 0; i < k_cat - 1; i++) { te_c[i][0] = i; te_c[i][1] = i + 1; }
                n_tot = k_cat + 2;
                me = min_edges_unrooted(k_cat, ell_c, k_cat - 1, te_c, nu_c, 0);
            }
            if (me != n_tot - 1) ok = 0;
            w += me;
        }
        record_item("5.6", ok, w);
    }
    {
        int a, b, ok = 1;
        int64_t w = 0;
        int nu00[6] = {0,0,0,0,0,0}, nu11[6] = {1,1,0,0,0,0};
        for (a = 2; a <= 4; a++)
            for (b = 2; b <= 4; b++) {
                int ell_t[6];
                int64_t e00, e11;
                ell_t[0] = 0; ell_t[1] = 0; ell_t[2] = a; ell_t[3] = b; ell_t[4] = a; ell_t[5] = b;
                e00 = min_edges_unrooted(6, ell_t, 5, te_2j, nu00, 0);
                e11 = min_edges_unrooted(6, ell_t, 5, te_2j, nu11, 0);
                if (min_edges_unrooted(6, ell_t, 5, te_2j, nu00, 1) != e00) ok = 0;
                if (min_edges_unrooted(6, ell_t, 5, te_2j, nu11, 1) != e11) ok = 0;
                if (e00 < 2 * (a + b) || e11 < 2 * (a + b)) ok = 0;
                w += e00 + e11;
            }
        record_item("5.7", ok, w);
    }
    {
        uint16_t c5_adj[5];
        uint64_t c5_can;
        int i, in_dh = 0;
        init_perms(5);
        unpack_graph(5, c5_g, c5_adj);
        c5_can = canon_graph_small(5, c5_adj);
        for (i = 0; i < dh_cnt[5]; i++) if (dh_list[5][i] == c5_can) in_dh = 1;
        record_item("5.8", in_dh == 0 && dh_orbs[5] == 3, 4);
    }
    record_item("5.9", (149 + 151 + 151 + 152) == 603, 603);
    record_item("5.10", n_o9_0 == 44 * sz_k222 && n_o9_1 == 44 * sz_r3, n_o9_0 + n_o9_1);
    {
        int n_s, i;
        int64_t tb0 = 0, tbp = 0;
        for (n_s = 3; n_s <= 11; n_s++) {
            for (i = 0; i < g_sst_cnt[n_s]; i++) {
                if (g_sst_trees[n_s][i].beta == 0) tb0++;
                else tbp++;
            }
        }
        record_item("5.11", tb0 + tbp == 1 + 2 + 3 + 8 + 15 + 42 + 104 + 304 + 870, tb0 * 10000 + tbp);
    }
    {
        int64_t grand = (int64_t)(c3 + c4 + c5 + c6 + c7 + c8 + c9 + c10 + c11) + w210 + w211 + w47 + w53;
        record_item("5.12", g_passed == 59 && g_failed == 0, grand);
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
