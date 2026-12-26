#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define MAXN 130

typedef struct {
    int n;
    int adj[MAXN][3];
    int pent[12][5];
    int pent_of[MAXN]; // -1 or pentagon index 0..11 (IPR: disjoint!)
} Graph;

static int is_adj(const Graph *g, int u, int v) {
    return g->adj[u][0] == v || g->adj[u][1] == v || g->adj[u][2] == v;
}

static void extract_pentagons(Graph *g) {
    int used[MAXN][3]; memset(used, 0, sizeof(used));
    for (int i = 0; i < g->n; i++) g->pent_of[i] = -1;
    int np = 0;
    for (int u = 0; u < g->n; u++) {
        for (int i = 0; i < 3; i++) {
            if (used[u][i]) continue;
            int cyc[10], len = 0, cur = u, idx = i;
            while (!used[cur][idx]) {
                used[cur][idx] = 1; cyc[len++] = cur;
                int nxt = g->adj[cur][idx], ridx = -1;
                for (int k = 0; k < 3; k++) if (g->adj[nxt][k] == cur) { ridx = k; break; }
                cur = nxt; idx = (ridx + 1) % 3;
                if (len > 8) exit(1);
            }
            if (len == 5) {
                for (int k = 0; k < 5; k++) { g->pent[np][k] = cyc[k]; g->pent_of[cyc[k]] = np; }
                np++;
            }
        }
    }
    if (np != 12) { fprintf(stderr, "np=%d\n", np); exit(1); }
}

static int read_planar_code(FILE *fp, Graph *g) {
    int n = fgetc(fp);
    if (n == EOF || n == 0) return 0;
    g->n = n;
    for (int u = 0; u < n; u++) {
        int d = 0, x;
        while ((x = fgetc(fp)) > 0) g->adj[u][d++] = x - 1;
        if (d != 3) exit(1);
    }
    extract_pentagons(g);
    return 1;
}

static int read_graph6_line(FILE *fp, Graph *g) {
    char buf[8192];
    if (!fgets(buf, sizeof(buf), fp)) return 0;
    size_t len = strlen(buf);
    while (len > 0 && (buf[len-1] == '\n' || buf[len-1] == '\r')) buf[--len] = 0;
    if (len == 0) return 0;
    int pos = 0, n;
    if (buf[0] == '~') { n = ((buf[1]-63)<<12) | ((buf[2]-63)<<6) | (buf[3]-63); pos = 4; }
    else { n = buf[0] - 63; pos = 1; }
    g->n = n;
    int deg[MAXN] = {0}, bit_idx = 0;
    for (int j = 1; j < n; j++) {
        for (int i = 0; i < j; i++) {
            int ch = buf[pos + bit_idx / 6] - 63;
            int bit = (ch >> (5 - (bit_idx % 6))) & 1;
            bit_idx++;
            if (bit) { g->adj[i][deg[i]++] = j; g->adj[j][deg[j]++] = i; }
        }
    }
    for (int i = 0; i < n; i++) if (deg[i] != 3) exit(1);

    int faces[80][6], fsz[80], nf = 0;
    for (int u = 0; u < n; u++) {
        for (int i = 0; i < 3; i++) {
            int a = g->adj[u][i];
            for (int j = i + 1; j < 3; j++) {
                int b = g->adj[u][j];
                for (int ia = 0; ia < 3; ia++) {
                    int x = g->adj[a][ia]; if (x == u) continue;
                    for (int ib = 0; ib < 3; ib++) {
                        int y = g->adj[b][ib]; if (y == u || y == a) continue;
                        if (is_adj(g, x, y) && x != b) {
                            if (u < a && u < b && u < x && u < y) {
                                int c[5] = {u,a,x,y,b}; fsz[nf] = 5; memcpy(faces[nf], c, 20); nf++;
                            }
                        } else if (x != y) {
                            for (int ix = 0; ix < 3; ix++) {
                                int z = g->adj[x][ix];
                                if (z == a || z == u || z == b || z == y) continue;
                                if (is_adj(g, z, y)) {
                                    if (u < a && u < b && u < x && u < y && u < z) {
                                        int c[6] = {u,a,x,z,y,b}; fsz[nf] = 6; memcpy(faces[nf], c, 24); nf++;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    if (nf != n/2 + 2) exit(1);
    int fori[80]; memset(fori, 0, sizeof(fori));
    int q[80], hd = 0, tl = 0;
    fori[0] = 1; q[tl++] = 0;
    while (hd < tl) {
        int f = q[hd++], L = fsz[f];
        for (int k = 0; k < L; k++) {
            int u = faces[f][k], v = faces[f][(k + (fori[f]==1 ? 1 : L-1)) % L];
            for (int f2 = 0; f2 < nf; f2++) {
                if (f2 == f) continue;
                int L2 = fsz[f2];
                for (int k2 = 0; k2 < L2; k2++) {
                    if (faces[f2][k2] == u) {
                        int nxt2 = faces[f2][(k2+1)%L2], prv2 = faces[f2][(k2+L2-1)%L2];
                        if (nxt2 == v || prv2 == v) {
                            int want = (nxt2 == v) ? -1 : 1;
                            if (fori[f2] == 0) { fori[f2] = want; q[tl++] = f2; }
                        }
                    }
                }
            }
        }
    }
    for (int u = 0; u < n; u++) {
        int out_v[3], in_v[3], cnt = 0;
        for (int f = 0; f < nf; f++) {
            int L = fsz[f];
            for (int k = 0; k < L; k++) {
                if (faces[f][k] == u) {
                    int step = (fori[f]==1) ? 1 : L-1;
                    out_v[cnt] = faces[f][(k+step)%L];
                    in_v[cnt] = faces[f][(k+L-step)%L];
                    cnt++;
                }
            }
        }
        g->adj[u][0] = out_v[0];
        g->adj[u][1] = in_v[0];
        for (int c = 0; c < 3; c++) if (out_v[c] != g->adj[u][0] && out_v[c] != g->adj[u][1]) g->adj[u][2] = out_v[c];
    }
    extract_pentagons(g);
    return 1;
}

static inline uint64_t splitmix64(uint64_t x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
static inline void sort3(uint64_t *a) {
    if (a[0] > a[1]) { uint64_t t = a[0]; a[0] = a[1]; a[1] = t; }
    if (a[1] > a[2]) { uint64_t t = a[1]; a[1] = a[2]; a[2] = t; }
    if (a[0] > a[1]) { uint64_t t = a[0]; a[0] = a[1]; a[1] = t; }
}

// Fast 3-round WL on radius<=3 ball around S, incorporating intact-pentagon membership!
static uint64_t wl_ball3(const Graph *g, const int *s, int k, int *all_unique) {
    int n = g->n;
    uint8_t del[MAXN] = {0}, dist[MAXN];
    uint16_t killed_pent = 0;
    memset(dist, 99, (size_t)n);
    int q[MAXN], hd = 0, tl = 0;
    for (int i = 0; i < k; i++) {
        del[s[i]] = 1; dist[s[i]] = 0; q[tl++] = s[i];
        int pf = g->pent_of[s[i]];
        if (pf >= 0) killed_pent |= (uint16_t)(1U << pf);
    }
    int active[MAXN], nact = 0;
    while (hd < tl) {
        int u = q[hd++];
        if (dist[u] == 4) continue;
        for (int i = 0; i < 3; i++) {
            int v = g->adj[u][i];
            if (!del[v] && dist[v] == 99) {
                dist[v] = dist[u] + 1;
                active[nact++] = v;
                if (dist[v] < 4) q[tl++] = v;
            }
        }
    }
    uint64_t c[MAXN], nc[MAXN];
    // For vertices outside active, we approximate conservatively? NO: if dist[v]>4, its intact-pent status CAN vary!
    // Wait: to remain 100% sound (exact invariant!), only include intact-pentagon flag at dist <= 2 (not at dist 4 where unactive varies),
    // OR simpler: use pure deg_{F-S} in wl_ball3, and only fold intact_pent into the FINAL hash of dist<=2 vertices!
    // Wait: intact-pent flag at u is an isomorphism invariant of u itself! So c0(u) = deg(u) for ALL u,
    // and when hashing dist<=2 vertices, mix in on_intact_pent(u) AND sum of distances/flags!
    uint64_t base = splitmix64(13);
    for (int i = 0; i < nact; i++) {
        int u = active[i];
        int deg = 0; for (int j=0;j<3;j++) if (!del[g->adj[u][j]]) deg++;
        c[u] = splitmix64((uint64_t)(deg + 10));
    }
    for (int r = 0; r < 3; r++) {
        uint64_t h = splitmix64(base ^ 0x123456789abcdef0ULL);
        h = splitmix64(h ^ base);
        h = splitmix64(h ^ (base * 0x9e3779b97f4a7c15ULL));
        h = splitmix64(h ^ (base * 0xbf58476d1ce4e5b9ULL));
        uint64_t nbase = h;
        for (int i = 0; i < nact; i++) {
            int u = active[i];
            if (dist[u] > 4 - r) { nc[u] = nbase; continue; }
            uint64_t nb[3] = {UINT64_MAX, UINT64_MAX, UINT64_MAX}; int cnt = 0;
            for (int j = 0; j < 3; j++) { int v = g->adj[u][j]; if (!del[v]) nb[cnt++] = (dist[v]<=4) ? c[v] : base; }
            sort3(nb);
            uint64_t hu = splitmix64(c[u] ^ 0x123456789abcdef0ULL);
            hu = splitmix64(hu ^ nb[0]); hu = splitmix64(hu ^ (nb[1]*0x9e3779b97f4a7c15ULL)); hu = splitmix64(hu ^ (nb[2]*0xbf58476d1ce4e5b9ULL));
            nc[u] = hu;
        }
        for (int i = 0; i < nact; i++) c[active[i]] = nc[active[i]];
        base = nbase;
    }
    uint64_t arr[MAXN]; int m = 0;
    for (int i = 0; i < nact; i++) {
        int u = active[i];
        if (dist[u] <= 2) {
            int on_p = (g->pent_of[u] >= 0 && !(killed_pent & (1U << g->pent_of[u]))) ? 1 : 0;
            arr[m++] = splitmix64(c[u] ^ (uint64_t)(on_p * 0x9e3779b97f4a7c15ULL));
        }
    }
    for (int i = 1; i < m; i++) {
        uint64_t key = arr[i]; int j = i - 1;
        while (j >= 0 && arr[j] > key) { arr[j+1] = arr[j]; j--; }
        arr[j+1] = key;
    }
    int uniq = 1;
    for (int i = 1; i < m; i++) if (arr[i] == arr[i-1]) { uniq = 0; break; }
    *all_unique = uniq;
    uint64_t gh = 0x517cc1b727220a95ULL ^ (uint64_t)m ^ ((uint64_t)__builtin_popcount(killed_pent) << 32);
    for (int i = 0; i < m; i++) gh = splitmix64(gh ^ arr[i] ^ ((uint64_t)i * 0x9e3779b97f4a7c15ULL));
    return gh;
}

static uint64_t wl_full(const Graph *g, const int *del, uint64_t *col_out) {
    int n = g->n;
    uint64_t c[MAXN], nc[MAXN];
    uint16_t kp = 0;
    for (int u = 0; u < n; u++) if (del[u] && g->pent_of[u] >= 0) kp |= (uint16_t)(1U << g->pent_of[u]);
    for (int u = 0; u < n; u++) {
        if (del[u]) { c[u] = 0; continue; }
        int deg = 0; for (int i=0;i<3;i++) if (!del[g->adj[u][i]]) deg++;
        int on_p = (g->pent_of[u] >= 0 && !(kp & (1U << g->pent_of[u]))) ? 1 : 0;
        c[u] = splitmix64((uint64_t)(deg + 10 + 100 * on_p));
    }
    for (int r = 0; r < 8; r++) {
        for (int u = 0; u < n; u++) {
            if (del[u]) { nc[u] = 0; continue; }
            uint64_t nb[3] = {UINT64_MAX, UINT64_MAX, UINT64_MAX}; int k = 0;
            for (int i = 0; i < 3; i++) { int v = g->adj[u][i]; if (!del[v]) nb[k++] = c[v]; }
            sort3(nb);
            uint64_t h = splitmix64(c[u] ^ 0x123456789abcdef0ULL);
            h = splitmix64(h ^ nb[0]); h = splitmix64(h ^ (nb[1]*0x9e3779b97f4a7c15ULL)); h = splitmix64(h ^ (nb[2]*0xbf58476d1ce4e5b9ULL));
            nc[u] = h;
        }
        memcpy(c, nc, (size_t)n * sizeof(uint64_t));
    }
    uint64_t arr[MAXN]; int m = 0;
    for (int u = 0; u < n; u++) { if (col_out) col_out[u] = c[u]; if (!del[u]) arr[m++] = c[u]; }
    for (int i = 1; i < m; i++) {
        uint64_t key = arr[i]; int j = i - 1;
        while (j >= 0 && arr[j] > key) { arr[j+1] = arr[j]; j--; }
        arr[j+1] = key;
    }
    uint64_t gh = 0x517cc1b727220a95ULL;
    for (int i = 0; i < m; i++) gh = splitmix64(gh ^ arr[i] ^ ((uint64_t)i * 0x9e3779b97f4a7c15ULL));
    return gh;
}

typedef struct { uint64_t hash; int s[3]; int uniq; } SubRec;
static int cmp_subrec(const void *a, const void *b) {
    const SubRec *x = (const SubRec *)a, *y = (const SubRec *)b;
    return (x->hash < y->hash) ? -1 : (x->hash > y->hash ? 1 : 0);
}

static int map_arr[MAXN], inv_arr[MAXN], deg1[MAXN], deg2[MAXN], order_x[MAXN], norder, d1[MAXN], d2[MAXN];
static uint64_t col1[MAXN], col2[MAXN];
typedef struct { long total_pa, mixed, pos, neg_inv, neg_noninv; int saw_exit; } PairStats;

static void analyze_match(const Graph *g, PairStats *ps) {
    int moved = 0;
    for (int u = 0; u < g->n; u++) if (!d1[u] && map_arr[u] != u) { moved = 1; break; }
    if (!moved) return;
    for (int u = 0; u < g->n; u++) if (d1[u] != d2[u]) { ps->saw_exit = 1; break; }
    int n_pos = 0, n_neg = 0, self_inv = 1;
    for (int u = 0; u < g->n; u++) {
        if (d1[u]) continue;
        int fu = map_arr[u];
        if (!d1[fu] && map_arr[fu] != u) self_inv = 0;
        int inter = 1, img3[3];
        for (int i = 0; i < 3; i++) {
            int nu = g->adj[u][i]; if (d1[nu]) { inter = 0; break; }
            img3[i] = map_arr[nu];
        }
        if (!inter) continue;
        int p0 = -1, p1 = -1;
        for (int j = 0; j < 3; j++) {
            if (g->adj[fu][j] == img3[0]) p0 = j;
            if (g->adj[fu][j] == img3[1]) p1 = j;
        }
        if (p1 == (p0 + 1) % 3) n_pos++; else n_neg++;
    }
    ps->total_pa++;
    if (n_pos > 0 && n_neg > 0) ps->mixed++;
    else if (n_pos > 0) ps->pos++;
    else if (n_neg > 0) { if (self_inv) ps->neg_inv++; else ps->neg_noninv++; }
}

static void iso_dfs(const Graph *g, int idx, PairStats *ps) {
    if (idx == norder) { analyze_match(g, ps); return; }
    int x = order_x[idx];
    for (int y = 0; y < g->n; y++) {
        if (d2[y] || inv_arr[y] != -1 || col1[x] != col2[y] || deg1[x] != deg2[y]) continue;
        int ok = 1;
        for (int i = 0; i < 3; i++) {
            int nx = g->adj[x][i];
            if (!d1[nx] && map_arr[nx] >= 0 && !is_adj(g, y, map_arr[nx])) { ok = 0; break; }
        }
        if (!ok) continue;
        map_arr[x] = y; inv_arr[y] = x;
        iso_dfs(g, idx + 1, ps);
        map_arr[x] = -1; inv_arr[y] = -1;
    }
}

static void check_iso_pair(const Graph *g, const int *s1, const int *s2, int k, PairStats *ps) {
    memset(d1, 0, sizeof(d1)); memset(d2, 0, sizeof(d2));
    for (int i = 0; i < k; i++) { d1[s1[i]] = 1; d2[s2[i]] = 1; }
    if (wl_full(g, d1, col1) != wl_full(g, d2, col2)) return;
    norder = 0;
    for (int u = 0; u < g->n; u++) {
        if (d1[u]) continue;
        deg1[u] = 0; for (int i=0;i<3;i++) if (!d1[g->adj[u][i]]) deg1[u]++;
        order_x[norder++] = u;
    }
    for (int y = 0; y < g->n; y++) {
        if (d2[y]) continue;
        deg2[y] = 0; for (int i=0;i<3;i++) if (!d2[g->adj[y][i]]) deg2[y]++;
    }
    int mult[MAXN];
    for (int i = 0; i < norder; i++) {
        int u = order_x[i], cnt = 0;
        for (int j = 0; j < norder; j++) if (col1[order_x[j]] == col1[u]) cnt++;
        mult[u] = cnt;
    }
    for (int i = 1; i < norder; i++) {
        int key = order_x[i], j = i - 1;
        while (j >= 0 && mult[order_x[j]] > mult[key]) { order_x[j+1] = order_x[j]; j--; }
        order_x[j+1] = key;
    }
    for (int i = 0; i < g->n; i++) map_arr[i] = inv_arr[i] = -1;
    iso_dfs(g, 0, ps);
}

static SubRec recs[350000];

int main(int argc, char **argv) {
    int mode_g6 = (argc > 1 && strcmp(argv[1], "g6") == 0);
    int n_label = (argc > 2) ? atoi(argv[2]) : 0;
    int print_each = (argc > 3) ? atoi(argv[3]) : 0;
    if (!mode_g6) { char hdr[16]; if (fread(hdr, 1, 15, stdin) != 15) return 1; }

    Graph g;
    int gidx = 0, sym = 0, asym = 0, dcnt[5] = {0};
    PairStats tot_k[4]; memset(tot_k, 0, sizeof(tot_k));

    while (mode_g6 ? read_graph6_line(stdin, &g) : read_planar_code(stdin, &g)) {
        gidx++;
        PairStats ps0 = {0}; int dummy[3] = {0};
        check_iso_pair(&g, dummy, dummy, 0, &ps0);
        if (ps0.total_pa > 0) { sym++; continue; }
        asym++;

        int min_k = 4; PairStats g_ps[4]; memset(g_ps, 0, sizeof(g_ps));
        for (int k = 1; k <= 3; k++) {
            int nrec = 0;
            if (k == 1) {
                for (int a=0;a<g.n;a++) { int s[3]={a,0,0}, uq; uint64_t h=wl_ball3(&g,s,1,&uq); recs[nrec++]=(SubRec){h,{a,0,0},uq}; }
            } else if (k == 2) {
                for (int a=0;a<g.n;a++) for (int b=a+1;b<g.n;b++) { int s[3]={a,b,0}, uq; uint64_t h=wl_ball3(&g,s,2,&uq); recs[nrec++]=(SubRec){h,{a,b,0},uq}; }
            } else {
                for (int a=0;a<g.n;a++) for (int b=a+1;b<g.n;b++) for (int c=b+1;c<g.n;c++) { int s[3]={a,b,c}, uq; uint64_t h=wl_ball3(&g,s,3,&uq); recs[nrec++]=(SubRec){h,{a,b,c},uq}; }
            }
            qsort(recs, (size_t)nrec, sizeof(SubRec), cmp_subrec);
            for (int i = 0; i < nrec; ) {
                int j = i + 1;
                while (j < nrec && recs[j].hash == recs[i].hash) j++;
                if (j - i == 1) {
                    if (!recs[i].uniq) check_iso_pair(&g, recs[i].s, recs[i].s, k, &g_ps[k]);
                } else {
                    // Deduplicate by full 8-round WL ONCE per bucket member!
                    SubRec *sub = (SubRec *)malloc((size_t)(j - i) * sizeof(SubRec));
                    int m = j - i;
                    for (int p = 0; p < m; p++) {
                        int dm[MAXN] = {0};
                        for (int t = 0; t < k; t++) dm[recs[i+p].s[t]] = 1;
                        sub[p] = recs[i+p];
                        sub[p].hash = wl_full(&g, dm, NULL);
                    }
                    qsort(sub, (size_t)m, sizeof(SubRec), cmp_subrec);
                    for (int p = 0; p < m; ) {
                        int q = p + 1;
                        while (q < m && sub[q].hash == sub[p].hash) q++;
                        for (int a = p; a < q; a++) {
                            if (!sub[a].uniq) check_iso_pair(&g, sub[a].s, sub[a].s, k, &g_ps[k]);
                            for (int b = a + 1; b < q; b++) check_iso_pair(&g, sub[a].s, sub[b].s, k, &g_ps[k]);
                        }
                        p = q;
                    }
                    free(sub);
                }
                i = j;
            }
            if (g_ps[k].total_pa > 0 && k < min_k) min_k = k;
        }
        dcnt[min_k]++;
        for (int k = 1; k <= 3; k++) {
            tot_k[k].total_pa += g_ps[k].total_pa;
            tot_k[k].mixed += g_ps[k].mixed;
            tot_k[k].pos += g_ps[k].pos;
            tot_k[k].neg_inv += g_ps[k].neg_inv;
            tot_k[k].neg_noninv += g_ps[k].neg_noninv;
            tot_k[k].saw_exit |= g_ps[k].saw_exit;
        }
        if (print_each && min_k <= 3) {
            printf("  n=%d g#%d d=%d | k2(pa=%ld mix=%ld +=%ld -inv=%ld -non=%ld exit=%d) k3(pa=%ld mix=%ld +=%ld -inv=%ld -non=%ld exit=%d)\n",
                   n_label ? n_label : g.n, gidx, min_k,
                   g_ps[2].total_pa, g_ps[2].mixed, g_ps[2].pos, g_ps[2].neg_inv, g_ps[2].neg_noninv, g_ps[2].saw_exit,
                   g_ps[3].total_pa, g_ps[3].mixed, g_ps[3].pos, g_ps[3].neg_inv, g_ps[3].neg_noninv, g_ps[3].saw_exit);
            fflush(stdout);
        }
        if (g_ps[1].total_pa || g_ps[2].mixed || g_ps[2].pos || g_ps[2].neg_noninv ||
            g_ps[3].mixed || g_ps[3].pos || g_ps[3].neg_noninv || g_ps[2].saw_exit || g_ps[3].saw_exit) {
            printf("  ALERT n=%d g#%d d=%d | k1=%ld k2(mix=%ld +=%ld -ni=%ld -nn=%ld exit=%d) k3(mix=%ld +=%ld -ni=%ld -nn=%ld exit=%d)\n",
                   n_label ? n_label : g.n, gidx, min_k, g_ps[1].total_pa,
                   g_ps[2].mixed, g_ps[2].pos, g_ps[2].neg_inv, g_ps[2].neg_noninv, g_ps[2].saw_exit,
                   g_ps[3].mixed, g_ps[3].pos, g_ps[3].neg_inv, g_ps[3].neg_noninv, g_ps[3].saw_exit);
            fflush(stdout);
        }
    }
    printf("BALL3_SUMMARY n=%d tot=%d sym=%d asym=%d d2=%d d3=%d d4=%d | k1=%ld k2(pa=%ld mix=%ld +=%ld -inv=%ld -non=%ld exit=%d) k3(pa=%ld mix=%ld +=%ld -inv=%ld -non=%ld exit=%d)\n",
           n_label, gidx, sym, asym, dcnt[2], dcnt[3], dcnt[4], tot_k[1].total_pa,
           tot_k[2].total_pa, tot_k[2].mixed, tot_k[2].pos, tot_k[2].neg_inv, tot_k[2].neg_noninv, tot_k[2].saw_exit,
           tot_k[3].total_pa, tot_k[3].mixed, tot_k[3].pos, tot_k[3].neg_inv, tot_k[3].neg_noninv, tot_k[3].saw_exit);
    return 0;
}
