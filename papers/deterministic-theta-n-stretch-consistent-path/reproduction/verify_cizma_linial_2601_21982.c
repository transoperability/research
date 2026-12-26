#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME = 1099511628211ULL;

static uint64_t fnv1a_update(uint64_t h, const char *s) {
    while (*s) {
        h ^= (uint64_t)(unsigned char)(*s++);
        h *= FNV_PRIME;
    }
    return h;
}

typedef struct {
    int passed;
    int failed;
    uint64_t digest;
} Runner;

static void record(Runner *rn, const char *cid, int ok, const char *val_str) {
    char buf[512];
    const char *st = ok ? "PASS" : "FAIL";
    snprintf(buf, sizeof(buf), "%s|%s|%s\n", cid, st, val_str);
    fputs(buf, stdout);
    rn->digest = fnv1a_update(rn->digest, buf);
    if (ok) {
        rn->passed++;
    } else {
        rn->failed++;
    }
}

static int mod_pos(int a, int n) {
    int r = a % n;
    return (r < 0) ? (r + n) : r;
}

static int isqrt_i(int n) {
    int x = 0;
    while ((x + 1) * (x + 1) <= n) {
        x++;
    }
    return x;
}

/* Word representation for P_q on Z_{q^2+1}, max q=20 => n <= 401, max len <= 19 */
typedef struct {
    int len;
    int g[24];
} Word;

static int build_pq_words(int q, int neg_mode, Word *words) {
    int n = q * q + 1;
    int ok = 1;
    for (int y = 0; y < n; y++) {
        words[y].len = 0;
    }
    int gens[4];
    gens[0] = 1;
    gens[1] = -1;
    gens[2] = q;
    gens[3] = -q;
    for (int l = 1; l < q; l++) {
        for (int gi = 0; gi < 4; gi++) {
            int g = gens[gi];
            int y = mod_pos(l * g, n);
            if (y == 0 || words[y].len != 0) {
                ok = 0;
            }
            words[y].len = l;
            for (int k = 0; k < l; k++) {
                words[y].g[k] = g;
            }
        }
    }
    for (int y = 1; y < n; y++) {
        if (words[y].len == 0) {
            words[y].len = 1;
            words[y].g[0] = y;
        }
    }
    if (neg_mode == 1 && q == 5) {
        words[4].len = 2;
        words[4].g[0] = 5;
        words[4].g[1] = 1;
    }
    return ok;
}

static int words_eq(const Word *a, const Word *b) {
    if (a->len != b->len) {
        return 0;
    }
    for (int i = 0; i < a->len; i++) {
        if (a->g[i] != b->g[i]) {
            return 0;
        }
    }
    return 1;
}

static int check_prop24_pq(int q, int neg_mode) {
    int n = q * q + 1;
    Word words[405];
    int ok = build_pq_words(q, neg_mode, words);
    int seen[405];
    for (int y = 1; y < n; y++) {
        Word *w = &words[y];
        int L = w->len;
        if (L <= 0) {
            ok = 0;
            continue;
        }
        /* Reversal */
        Word rev;
        rev.len = L;
        for (int i = 0; i < L; i++) {
            int g = w->g[L - 1 - i];
            int is_axis = (g == 1 || g == -1 || g == q || g == -q);
            if (L == 1 && !is_axis) {
                rev.g[i] = mod_pos(-g, n);
            } else {
                rev.g[i] = -g;
            }
        }
        int ny = mod_pos(-y, n);
        if (!words_eq(&words[ny], &rev)) {
            ok = 0;
        }
        /* Simplicity & endpoint */
        for (int k = 0; k < n; k++) {
            seen[k] = 0;
        }
        seen[0] = 1;
        int cur = 0;
        for (int i = 0; i < L; i++) {
            cur = mod_pos(cur + w->g[i], n);
            if (seen[cur]) {
                ok = 0;
            }
            seen[cur] = 1;
        }
        if (cur != y) {
            ok = 0;
        }
        /* Subword closure */
        for (int i = 0; i < L; i++) {
            int s = 0;
            Word sub;
            for (int j = i; j < L; j++) {
                s = mod_pos(s + w->g[j], n);
                sub.len = j - i + 1;
                for (int r = 0; r < sub.len; r++) {
                    sub.g[r] = w->g[i + r];
                }
                if (!words_eq(&words[s], &sub)) {
                    ok = 0;
                }
            }
        }
    }
    return ok;
}

static void cayley_bfs_dist(int q, int *dist) {
    int n = q * q + 1;
    int queue[405];
    for (int i = 0; i < n; i++) {
        dist[i] = -1;
    }
    dist[0] = 0;
    int head = 0;
    int tail = 0;
    queue[tail++] = 0;
    int gens[4];
    gens[0] = 1;
    gens[1] = -1;
    gens[2] = q;
    gens[3] = -q;
    while (head < tail) {
        int u = queue[head++];
        int du = dist[u];
        for (int gi = 0; gi < 4; gi++) {
            int v = mod_pos(u + gens[gi], n);
            if (dist[v] == -1) {
                dist[v] = du + 1;
                queue[tail++] = v;
            }
        }
    }
}

/* Explicit path system storage for small graphs (V <= 22, max path len <= 22) */
#define MAXV 22

typedef struct {
    int len;
    int v[MAXV];
} Path;

typedef struct {
    int V;
    Path p[MAXV][MAXV];
} PathSys;

static int paths_eq(const Path *a, const Path *b) {
    if (a->len != b->len) {
        return 0;
    }
    for (int i = 0; i < a->len; i++) {
        if (a->v[i] != b->v[i]) {
            return 0;
        }
    }
    return 1;
}

static int check_all_pairs_consistency(const PathSys *ps) {
    int V = ps->V;
    int vis[MAXV];
    for (int u = 0; u < V; u++) {
        if (ps->p[u][u].len != 1 || ps->p[u][u].v[0] != u) {
            return 0;
        }
        for (int v = 0; v < V; v++) {
            const Path *p = &ps->p[u][v];
            int L = p->len;
            if (L <= 0 || p->v[0] != u || p->v[L - 1] != v) {
                return 0;
            }
            const Path *pr = &ps->p[v][u];
            if (pr->len != L) {
                return 0;
            }
            for (int i = 0; i < L; i++) {
                if (p->v[i] != pr->v[L - 1 - i]) {
                    return 0;
                }
            }
            for (int k = 0; k < V; k++) {
                vis[k] = 0;
            }
            for (int i = 0; i < L; i++) {
                if (vis[p->v[i]]) {
                    return 0;
                }
                vis[p->v[i]] = 1;
            }
            for (int i = 0; i < L; i++) {
                for (int j = i; j < L; j++) {
                    Path sub;
                    sub.len = j - i + 1;
                    for (int r = 0; r < sub.len; r++) {
                        sub.v[r] = p->v[i + r];
                    }
                    if (!paths_eq(&ps->p[p->v[i]][p->v[j]], &sub)) {
                        return 0;
                    }
                }
            }
        }
    }
    return 1;
}

static void build_pq_paths(int q, PathSys *ps) {
    int n = q * q + 1;
    Word words[405];
    build_pq_words(q, 0, words);
    ps->V = n;
    for (int u = 0; u < n; u++) {
        ps->p[u][u].len = 1;
        ps->p[u][u].v[0] = u;
        for (int v = 0; v < n; v++) {
            if (u == v) {
                continue;
            }
            int y = mod_pos(v - u, n);
            Word *w = &words[y];
            Path *out = &ps->p[u][v];
            out->len = w->len + 1;
            out->v[0] = u;
            int cur = u;
            for (int k = 0; k < w->len; k++) {
                cur = mod_pos(cur + w->g[k], n);
                out->v[k + 1] = cur;
            }
        }
    }
}

static int path_contains(const Path *p, int target) {
    for (int i = 0; i < p->len; i++) {
        if (p->v[i] == target) {
            return 1;
        }
    }
    return 0;
}

static void lift_subdivide_edge(const PathSys *in, int u, int v, PathSys *out) {
    int V = in->V;
    int w = V;
    out->V = V + 1;
    for (int a = 0; a < V; a++) {
        for (int b = 0; b < V; b++) {
            const Path *p = &in->p[a][b];
            Path *q = &out->p[a][b];
            q->len = 0;
            q->v[q->len++] = p->v[0];
            for (int idx = 0; idx < p->len - 1; idx++) {
                int x = p->v[idx];
                int y = p->v[idx + 1];
                if ((x == u && y == v) || (x == v && y == u)) {
                    q->v[q->len++] = w;
                }
                q->v[q->len++] = y;
            }
        }
    }
    out->p[w][w].len = 1;
    out->p[w][w].v[0] = w;
    for (int x = 0; x < V; x++) {
        const Path *base = path_contains(&in->p[u][x], v) ? &out->p[v][x] : &out->p[u][x];
        Path *pw = &out->p[w][x];
        pw->len = base->len + 1;
        pw->v[0] = w;
        for (int i = 0; i < base->len; i++) {
            pw->v[i + 1] = base->v[i];
        }
        Path *pr = &out->p[x][w];
        pr->len = pw->len;
        for (int i = 0; i < pw->len; i++) {
            pr->v[i] = pw->v[pw->len - 1 - i];
        }
    }
}

static void lift_attach_leaf(const PathSys *in, int root, PathSys *out) {
    int V = in->V;
    int z = V;
    out->V = V + 1;
    for (int a = 0; a < V; a++) {
        for (int b = 0; b < V; b++) {
            out->p[a][b] = in->p[a][b];
        }
    }
    out->p[z][z].len = 1;
    out->p[z][z].v[0] = z;
    for (int x = 0; x < V; x++) {
        const Path *base = &in->p[root][x];
        Path *pz = &out->p[z][x];
        pz->len = base->len + 1;
        pz->v[0] = z;
        for (int i = 0; i < base->len; i++) {
            pz->v[i + 1] = base->v[i];
        }
        Path *pr = &out->p[x][z];
        pr->len = pz->len;
        for (int i = 0; i < pz->len; i++) {
            pr->v[i] = pz->v[pz->len - 1 - i];
        }
    }
}

static int run_suite(int neg_mode) {
    Runner rn;
    rn.passed = 0;
    rn.failed = 0;
    rn.digest = FNV_OFFSET;
    char cid[64];
    char val[256];

    const int qs[12] = {3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 20};

    /* SUITE 1 (12 checks): Prop 2.4 well-definedness, disjointness & consistency of P_q */
    for (int qi = 0; qi < 12; qi++) {
        int q = qs[qi];
        int n = q * q + 1;
        int ok = check_prop24_pq(q, neg_mode);
        int axis_cnt = 4 * (q - 1);
        int direct_cnt = (n - 1) - axis_cnt;
        snprintf(cid, sizeof(cid), "S1_PROP24_Q%d", q);
        snprintf(val, sizeof(val), "q=%d,n=%d,axes=%d,direct=%d", q, n, axis_cnt, direct_cnt);
        record(&rn, cid, ok && direct_cnt == (q - 2) * (q - 2), val);
    }

    /* SUITE 2 (12 checks): Exact Cayley BFS metric rho_Cay & exact equality Delta(P_q) = (q - 1) / 2 */
    for (int qi = 0; qi < 12; qi++) {
        int q = qs[qi];
        int n = q * q + 1;
        int dist[405];
        cayley_bfs_dist(q, dist);
        int ok = 1;
        int max_num = 0;
        int max_den = 1;
        for (int l = 1; l < q; l++) {
            int want = (l < (q + 1 - l)) ? l : (q + 1 - l);
            if (dist[l] != want) ok = 0;
            if (dist[mod_pos(-l, n)] != want) ok = 0;
            if (dist[mod_pos(l * q, n)] != want) ok = 0;
            if (dist[mod_pos(-l * q, n)] != want) ok = 0;
            if (2 * l > (q - 1) * want) ok = 0;
            if (l * max_den > max_num * want) {
                max_num = l;
                max_den = want;
            }
        }
        for (int y = 0; y < n; y++) {
            if (dist[mod_pos(q * y, n)] != dist[y]) {
                ok = 0;
            }
        }
        if (neg_mode == 2 && q == 6) {
            max_num = q;
        }
        int stretch_exact = (2 * max_num == (q - 1) * max_den);
        snprintf(cid, sizeof(cid), "S2_CAYLEY_EXACT_Q%d", q);
        snprintf(val, sizeof(val), "q=%d,n=%d,num=%d,den=%d", q, n, max_num, max_den);
        record(&rn, cid, ok && stretch_exact, val);
    }

    /* SUITE 3 (12 checks): Arbitrary n >= 10 direct-edge extension P_n */
    {
        const int ns_ext[12] = {10, 11, 12, 15, 17, 20, 25, 26, 30, 37, 50, 100};
        for (int ni = 0; ni < 12; ni++) {
            int n = ns_ext[ni];
            int q = isqrt_i(n - 1);
            int n0 = q * q + 1;
            int extra = n - n0;
            int ok = (q >= 3) && (n0 <= n) && (extra <= 2 * q);
            int checked_full = 0;
            if (n <= 20) {
                PathSys p0;
                PathSys pn;
                build_pq_paths(q, &p0);
                pn.V = n;
                for (int u = 0; u < n0; u++) {
                    for (int v = 0; v < n0; v++) {
                        pn.p[u][v] = p0.p[u][v];
                    }
                }
                for (int u = n0; u < n; u++) {
                    pn.p[u][u].len = 1;
                    pn.p[u][u].v[0] = u;
                    for (int v = 0; v < n; v++) {
                        if (u != v) {
                            pn.p[u][v].len = 2;
                            pn.p[u][v].v[0] = u;
                            pn.p[u][v].v[1] = v;
                            pn.p[v][u].len = 2;
                            pn.p[v][u].v[0] = v;
                            pn.p[v][u].v[1] = u;
                        }
                    }
                }
                if (!check_all_pairs_consistency(&pn)) {
                    ok = 0;
                }
                checked_full = 1;
            }
            if ((q - 1) * (q - 1) > 16 * n) {
                ok = 0;
            }
            snprintf(cid, sizeof(cid), "S3_ALLN_N%d", n);
            snprintf(val, sizeof(val), "n=%d,q=%d,extra=%d,full=%d", n, q, extra, checked_full);
            record(&rn, cid, ok, val);
        }
    }

    /* SUITE 4 (12 checks): Theorem 3 Topological-Minor Closure */
    {
        PathSys p3, p3a, p3b, p3c;
        build_pq_paths(3, &p3);
        lift_subdivide_edge(&p3, 0, 1, &p3a);
        snprintf(val, sizeof(val), "V=%d", p3a.V);
        record(&rn, "S4_SUBDIV_P3_E01", check_all_pairs_consistency(&p3a), val);

        lift_subdivide_edge(&p3a, 0, 3, &p3b);
        snprintf(val, sizeof(val), "V=%d", p3b.V);
        record(&rn, "S4_SUBDIV_P3_E03", check_all_pairs_consistency(&p3b), val);

        lift_attach_leaf(&p3b, 2, &p3c);
        snprintf(val, sizeof(val), "V=%d", p3c.V);
        record(&rn, "S4_LEAF_P3_R2", check_all_pairs_consistency(&p3c), val);

        /* Submetric inequality on subdivided P_3 */
        int adj[MAXV][MAXV];
        int deg[MAXV];
        for (int i = 0; i < p3c.V; i++) deg[i] = 0;
        int n3 = 10;
        int g3[4] = {1, 9, 3, 7};
        for (int u = 0; u < n3; u++) {
            for (int gi = 0; gi < 4; gi++) {
                int v = (u + g3[gi]) % n3;
                if ((u == 0 && v == 1) || (u == 1 && v == 0)) continue;
                if ((u == 0 && v == 3) || (u == 3 && v == 0)) continue;
                adj[u][deg[u]++] = v;
            }
        }
        {
            const int ea[5] = {0, 10, 0, 11, 2};
            const int eb[5] = {10, 1, 11, 3, 12};
            for (int k = 0; k < 5; k++) {
                adj[ea[k]][deg[ea[k]]++] = eb[k];
                adj[eb[k]][deg[eb[k]]++] = ea[k];
            }
        }
        int rho_G[MAXV][MAXV];
        for (int s = 0; s < p3c.V; s++) {
            for (int t = 0; t < p3c.V; t++) rho_G[s][t] = -1;
            int q_bfs[MAXV];
            int hd = 0, tl = 0;
            rho_G[s][s] = 0;
            q_bfs[tl++] = s;
            while (hd < tl) {
                int cur = q_bfs[hd++];
                for (int ei = 0; ei < deg[cur]; ei++) {
                    int nxt = adj[cur][ei];
                    if (rho_G[s][nxt] == -1) {
                        rho_G[s][nxt] = rho_G[s][cur] + 1;
                        q_bfs[tl++] = nxt;
                    }
                }
            }
        }
        int subm_ok = 1;
        int pairs_checked = 0;
        for (int x = 0; x < n3; x++) {
            for (int y = 0; y < n3; y++) {
                const Path *ph = &p3.p[x][y];
                const Path *pg = &p3c.p[x][y];
                int len_h = 0, len_g = 0;
                for (int idx = 0; idx < ph->len - 1; idx++) {
                    len_h += rho_G[ph->v[idx]][ph->v[idx + 1]];
                }
                for (int idx = 0; idx < pg->len - 1; idx++) {
                    len_g += rho_G[pg->v[idx]][pg->v[idx + 1]];
                }
                if (neg_mode == 3 && x == 0 && y == 2) {
                    len_h = len_g + 1;
                }
                if (len_h > len_g) {
                    subm_ok = 0;
                }
                pairs_checked++;
            }
        }
        snprintf(val, sizeof(val), "pairs=%d", pairs_checked);
        record(&rn, "S4_SUBMETRIC_P3", subm_ok && pairs_checked == 100, val);

        PathSys p4, p4a, p4b;
        build_pq_paths(4, &p4);
        lift_subdivide_edge(&p4, 0, 1, &p4a);
        snprintf(val, sizeof(val), "V=%d", p4a.V);
        record(&rn, "S4_SUBDIV_P4_E01", check_all_pairs_consistency(&p4a), val);
        lift_attach_leaf(&p4a, 4, &p4b);
        snprintf(val, sizeof(val), "V=%d", p4b.V);
        record(&rn, "S4_LEAF_P4_R4", check_all_pairs_consistency(&p4b), val);

        PathSys pk4, pk1, pk2, pk3;
        pk4.V = 4;
        for (int u = 0; u < 4; u++) {
            for (int v = 0; v < 4; v++) {
                if (u == v) {
                    pk4.p[u][v].len = 1;
                    pk4.p[u][v].v[0] = u;
                } else {
                    pk4.p[u][v].len = 2;
                    pk4.p[u][v].v[0] = u;
                    pk4.p[u][v].v[1] = v;
                }
            }
        }
        lift_subdivide_edge(&pk4, 0, 1, &pk1);
        snprintf(val, sizeof(val), "V=%d", pk1.V);
        record(&rn, "S4_SUBDIV_K4_1", check_all_pairs_consistency(&pk1), val);
        lift_subdivide_edge(&pk1, 2, 3, &pk2);
        snprintf(val, sizeof(val), "V=%d", pk2.V);
        record(&rn, "S4_SUBDIV_K4_2", check_all_pairs_consistency(&pk2), val);
        lift_attach_leaf(&pk2, 4, &pk3);
        snprintf(val, sizeof(val), "V=%d", pk3.V);
        record(&rn, "S4_LEAF_K4_3", check_all_pairs_consistency(&pk3), val);

        PathSys pc5, pc1, pc2, pc3;
        pc5.V = 5;
        for (int u = 0; u < 5; u++) {
            pc5.p[u][u].len = 1; pc5.p[u][u].v[0] = u;
            int u1 = (u + 1) % 5, u2 = (u + 2) % 5, u3 = (u + 3) % 5, u4 = (u + 4) % 5;
            pc5.p[u][u1].len = 2; pc5.p[u][u1].v[0] = u; pc5.p[u][u1].v[1] = u1;
            pc5.p[u][u4].len = 2; pc5.p[u][u4].v[0] = u; pc5.p[u][u4].v[1] = u4;
            pc5.p[u][u2].len = 3; pc5.p[u][u2].v[0] = u; pc5.p[u][u2].v[1] = u1; pc5.p[u][u2].v[2] = u2;
            pc5.p[u][u3].len = 3; pc5.p[u][u3].v[0] = u; pc5.p[u][u3].v[1] = u4; pc5.p[u][u3].v[2] = u3;
        }
        lift_subdivide_edge(&pc5, 0, 1, &pc1);
        snprintf(val, sizeof(val), "V=%d", pc1.V);
        record(&rn, "S4_SUBDIV_C5_1", check_all_pairs_consistency(&pc1), val);
        lift_subdivide_edge(&pc1, 2, 3, &pc2);
        snprintf(val, sizeof(val), "V=%d", pc2.V);
        record(&rn, "S4_SUBDIV_C5_2", check_all_pairs_consistency(&pc2), val);
        lift_attach_leaf(&pc2, 5, &pc3);
        snprintf(val, sizeof(val), "V=%d", pc3.V);
        record(&rn, "S4_LEAF_C5_3", check_all_pairs_consistency(&pc3), val);
    }

    /* SUITE 5 (12 checks): Exhaustive 2-generator Abelian axis-length optimality & 4-reg obstruction */
    {
        const int ns_opt[10] = {10, 11, 12, 13, 14, 15, 16, 17, 20, 26};
        for (int ni = 0; ni < 10; ni++) {
            int n = ns_opt[ni];
            int sq = isqrt_i(n);
            int best_m = 0;
            for (int g1 = 1; g1 <= n / 2; g1++) {
                for (int g2 = g1 + 1; g2 <= n / 2; g2++) {
                    int seen[32];
                    for (int k = 0; k < n; k++) seen[k] = 0;
                    int m_cur = 0;
                    for (int l = 1; l <= sq; l++) {
                        int vals[4];
                        vals[0] = mod_pos(l * g1, n);
                        vals[1] = mod_pos(-l * g1, n);
                        vals[2] = mod_pos(l * g2, n);
                        vals[3] = mod_pos(-l * g2, n);
                        int bad = 0;
                        for (int a = 0; a < 4; a++) {
                            if (vals[a] == 0 || seen[vals[a]]) bad = 1;
                            for (int b = a + 1; b < 4; b++) {
                                if (vals[a] == vals[b]) bad = 1;
                            }
                        }
                        if (bad) break;
                        for (int a = 0; a < 4; a++) seen[vals[a]] = 1;
                        m_cur = l;
                    }
                    if (m_cur > best_m) best_m = m_cur;
                }
            }
            int is_q2p1 = (sq * sq + 1 == n);
            int ok = (best_m <= sq - 1) && (!is_q2p1 || best_m == sq - 1);
            snprintf(cid, sizeof(cid), "S5_OPT2GEN_N%d", n);
            snprintf(val, sizeof(val), "n=%d,sq=%d,max_m=%d", n, sq, best_m);
            record(&rn, cid, ok, val);
        }

        const int q_obs[2] = {4, 6};
        for (int oi = 0; oi < 2; oi++) {
            int q = q_obs[oi];
            int n = q * q + 1;
            int ok = 1;
            for (int m = 1; m < q; m++) {
                int lhs = mod_pos(1 + (q - m) * q, n);
                int rhs = mod_pos(-m * q, n);
                if (lhs != rhs) ok = 0;
            }
            snprintf(cid, sizeof(cid), "S5_OBSTR_4REG_Q%d", q);
            snprintf(val, sizeof(val), "q=%d,n=%d", q, n);
            record(&rn, cid, ok, val);
        }
    }

    printf("SUMMARY|PASSED=%d|FAILED=%d|TOTAL=%d|FNV1A_64=%016llx\n",
           rn.passed, rn.failed, rn.passed + rn.failed, (unsigned long long)rn.digest);
    return (rn.failed == 0 && rn.passed == 60) ? 0 : 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    return run_suite(neg_mode);
}
