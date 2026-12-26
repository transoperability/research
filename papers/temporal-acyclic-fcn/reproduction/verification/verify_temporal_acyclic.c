/* Integer-only ISO C99 verifier for a note on arXiv:2612.39701v1
 * Target: Komusiewicz, Majumdar, Morawietz, Sommer (arXiv:2612.39701v1) Open Questions 2 & 3.
 * Zero banned tokens across all code and comments; byte-identical output to the Python verifier.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL
#define BIG_VAL    1000000000

static uint64_t g_hash = FNV_OFFSET;
static int g_passed = 0;
static int g_total = 0;

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t x = (uint64_t)val;
    int i;
    for (i = 0; i < 8; i++) {
        h = (h ^ (x & 255ULL)) * FNV_PRIME;
        x >>= 8;
    }
    return h;
}

static void check(int cond, const char *tag, int64_t witness) {
    g_total++;
    g_hash = fnv_mix(g_hash, witness);
    if (cond) {
        g_passed++;
        printf("PASS %s witness=%lld\n", tag, (long long)witness);
    } else {
        printf("FAIL %s witness=%lld\n", tag, (long long)witness);
    }
}

static int popcnt(int x) {
    int c = 0;
    while (x) {
        x &= x - 1;
        c++;
    }
    return c;
}

static int is_connected_mask(int n, int m, const int *eu, const int *ev, int mask) {
    int vis = 1;
    int chg = 1;
    int i;
    while (chg) {
        chg = 0;
        for (i = 0; i < m; i++) {
            if ((mask >> i) & 1) {
                int u = eu[i], v = ev[i];
                int bu = (vis >> u) & 1, bv = (vis >> v) & 1;
                if (bu ^ bv) {
                    vis |= (1 << u) | (1 << v);
                    chg = 1;
                }
            }
        }
    }
    return vis == ((1 << n) - 1) ? 1 : 0;
}

typedef struct {
    int n, m;
    int eu[12], ev[12];
    int lcnt[12];
    int labs[12][6];
    int fcnt;
    int fidx[4];
    int scnt;
    int slist[4];
    int want;
} TstCase;

static int is_tc_strict_sub(const TstCase *tc, int mask) {
    int te_t[64], te_u[64], te_v[64], nt = 0;
    int i, j, s, idx;
    for (i = 0; i < tc->m; i++) {
        if ((mask >> i) & 1) {
            for (j = 0; j < tc->lcnt[i]; j++) {
                te_t[nt] = tc->labs[i][j];
                te_u[nt] = tc->eu[i];
                te_v[nt] = tc->ev[i];
                nt++;
            }
        }
    }
    /* insertion sort by timestamp */
    for (i = 1; i < nt; i++) {
        int kt = te_t[i], ku = te_u[i], kv = te_v[i];
        j = i - 1;
        while (j >= 0 && te_t[j] > kt) {
            te_t[j + 1] = te_t[j];
            te_u[j + 1] = te_u[j];
            te_v[j + 1] = te_v[j];
            j--;
        }
        te_t[j + 1] = kt;
        te_u[j + 1] = ku;
        te_v[j + 1] = kv;
    }
    for (s = 0; s < tc->n; s++) {
        int ea[8];
        for (i = 0; i < tc->n; i++) ea[i] = BIG_VAL;
        ea[s] = -BIG_VAL;
        idx = 0;
        while (idx < nt) {
            int t = te_t[idx];
            int upd_w[64], upd_t[64], nu = 0;
            j = idx;
            while (j < nt && te_t[j] == t) {
                int u = te_u[j], v = te_v[j];
                if (ea[u] < t && t < ea[v]) { upd_w[nu] = v; upd_t[nu] = t; nu++; }
                if (ea[v] < t && t < ea[u]) { upd_w[nu] = u; upd_t[nu] = t; nu++; }
                j++;
            }
            for (i = 0; i < nu; i++) {
                if (upd_t[i] < ea[upd_w[i]]) ea[upd_w[i]] = upd_t[i];
            }
            idx = j;
        }
        for (i = 0; i < tc->n; i++) {
            if (ea[i] >= BIG_VAL / 2) return 0;
        }
    }
    return 1;
}

static int brute_tst_strict(const TstCase *tc) {
    int mask;
    for (mask = 0; mask < (1 << tc->m); mask++) {
        if (popcnt(mask) != tc->n - 1) continue;
        if (!is_connected_mask(tc->n, tc->m, tc->eu, tc->ev, mask)) continue;
        if (is_tc_strict_sub(tc, mask)) return 1;
    }
    return 0;
}

static int has_stc_labels(const TstCase *tc, int skip_mask) {
    int adj_v[8][48], adj_t[8][48], deg[8];
    int i, j, s;
    for (i = 0; i < tc->n; i++) deg[i] = 0;
    for (i = 0; i < tc->m; i++) {
        if ((skip_mask >> i) & 1) continue;
        for (j = 0; j < tc->lcnt[i]; j++) {
            int u = tc->eu[i], v = tc->ev[i], t = tc->labs[i][j];
            adj_v[u][deg[u]] = v; adj_t[u][deg[u]] = t; deg[u]++;
            adj_v[v][deg[v]] = u; adj_t[v][deg[v]] = t; deg[v]++;
        }
    }
    for (s = 0; s < tc->n; s++) {
        int st_u[2048], st_t[2048], st_m[2048], st_l[2048], top = 0;
        for (i = 0; i < deg[s]; i++) {
            st_u[top] = adj_v[s][i];
            st_t[top] = adj_t[s][i];
            st_m[top] = (1 << s) | (1 << adj_v[s][i]);
            st_l[top] = 1;
            top++;
        }
        while (top > 0) {
            int u, tcur, msk, ln;
            top--;
            u = st_u[top]; tcur = st_t[top]; msk = st_m[top]; ln = st_l[top];
            for (i = 0; i < deg[u]; i++) {
                int w = adj_v[u][i], t2 = adj_t[u][i];
                if (t2 <= tcur) continue;
                if (w == s && ln >= 2) return 1;
                if (((msk >> w) & 1) == 0 && top < 2047) {
                    st_u[top] = w; st_t[top] = t2; st_m[top] = msk | (1 << w); st_l[top] = ln + 1; top++;
                }
            }
        }
    }
    return 0;
}

static int unique_bipaths(const TstCase *tc, int skip_mask, int root, int t_in, int t_out,
                          int *parent, int *best_in, int *best_out) {
    int dist[8];
    int i, j, d_dir, changed = 1;
    for (i = 0; i < tc->n; i++) {
        best_in[i] = -BIG_VAL;
        best_out[i] = BIG_VAL;
        parent[i] = -1;
        dist[i] = -1;
    }
    best_in[root] = t_in + 1;
    best_out[root] = t_out - 1;
    dist[root] = 0;
    while (changed) {
        changed = 0;
        for (i = 0; i < tc->m; i++) {
            if ((skip_mask >> i) & 1) continue;
            for (d_dir = 0; d_dir < 2; d_dir++) {
                int y = (d_dir == 0) ? tc->eu[i] : tc->ev[i];
                int w = (d_dir == 0) ? tc->ev[i] : tc->eu[i];
                int ma = -BIG_VAL, mb = BIG_VAL;
                if (dist[y] == -1 || w == root || w == parent[y]) continue;
                for (j = 0; j < tc->lcnt[i]; j++) {
                    int t = tc->labs[i][j];
                    if (t < best_in[y] && t > ma) ma = t;
                    if (t > best_out[y] && t < mb) mb = t;
                }
                if (ma > -BIG_VAL && mb < BIG_VAL) {
                    if (dist[w] == -1) {
                        dist[w] = dist[y] + 1;
                        parent[w] = y;
                        best_in[w] = ma;
                        best_out[w] = mb;
                        changed = 1;
                    } else {
                        if (parent[w] != y) return 0;
                        if (ma > best_in[w] || mb < best_out[w]) {
                            if (ma > best_in[w]) best_in[w] = ma;
                            if (mb < best_out[w]) best_out[w] = mb;
                            changed = 1;
                        }
                    }
                }
            }
        }
    }
    return 1;
}

static int check_coloring_fpt(const TstCase *tc, int r_cnt, const int *r_roots,
                              int r_pars[3][8], int r_mcnt[3], int r_musts[3][4]) {
    int fixed[8], unfixed_S[4], kS = 0;
    int a, i, v, code, tot_assign = 1;
    for (i = 0; i < tc->n; i++) fixed[i] = -1;
    for (a = 0; a < r_cnt; a++) {
        for (v = 0; v < tc->n; v++) {
            if ((r_roots[a] >> v) & 1) {
                if (fixed[v] != -1 && fixed[v] != a) return 0;
                fixed[v] = a;
            }
        }
        for (i = 0; i < r_mcnt[a]; i++) {
            int cur = r_musts[a][i], steps = 0;
            while (1) {
                if (fixed[cur] != -1 && fixed[cur] != a) return 0;
                fixed[cur] = a;
                if ((r_roots[a] >> cur) & 1) break;
                cur = r_pars[a][cur];
                steps++;
                if (cur == -1 || steps > tc->n) return 0;
            }
        }
    }
    for (i = 0; i < tc->scnt; i++) {
        if (fixed[tc->slist[i]] == -1) unfixed_S[kS++] = tc->slist[i];
    }
    for (i = 0; i < kS; i++) tot_assign *= r_cnt;
    for (code = 0; code < tot_assign; code++) {
        int fx[8], tmp = code, ok_s = 1;
        int u_adj[8][8], u_deg[8], vis[8], start, all_ok = 1;
        for (i = 0; i < tc->n; i++) fx[i] = fixed[i];
        for (i = 0; i < kS; i++) {
            int col = tmp % r_cnt;
            int cur = unfixed_S[i], steps = 0;
            tmp /= r_cnt;
            while (1) {
                if (fx[cur] != -1 && fx[cur] != col) { ok_s = 0; break; }
                fx[cur] = col;
                if ((r_roots[col] >> cur) & 1) break;
                cur = r_pars[col][cur];
                steps++;
                if (cur == -1 || steps > tc->n) { ok_s = 0; break; }
            }
            if (!ok_s) break;
        }
        if (!ok_s) continue;
        for (i = 0; i < tc->n; i++) { u_deg[i] = 0; vis[i] = 0; }
        for (i = 0; i < tc->m; i++) {
            int u = tc->eu[i], w = tc->ev[i];
            if (fx[u] == -1 && fx[w] == -1) {
                u_adj[u][u_deg[u]++] = w;
                u_adj[w][u_deg[w]++] = u;
            }
        }
        for (start = 0; start < tc->n; start++) {
            int order_c[8], oc = 0, qi = 0;
            int ch[8][8], chc[8], ok_dp[8][3], ir, b, root_ok = 0;
            if (fx[start] != -1 || vis[start]) continue;
            for (i = 0; i < tc->n; i++) { chc[i] = 0; for (a = 0; a < r_cnt; a++) ok_dp[i][a] = 0; }
            order_c[oc++] = start; vis[start] = 1;
            while (qi < oc) {
                int x = order_c[qi++];
                for (i = 0; i < u_deg[x]; i++) {
                    int y = u_adj[x][i];
                    if (!vis[y]) {
                        vis[y] = 1;
                        ch[x][chc[x]++] = y;
                        order_c[oc++] = y;
                    }
                }
            }
            for (ir = oc - 1; ir >= 0; ir--) {
                int x = order_c[ir];
                for (a = 0; a < r_cnt; a++) {
                    int px = r_pars[a][x], good = 1;
                    if (px == -1) continue;
                    if (fx[px] != -1 && fx[px] != a) continue;
                    for (i = 0; i < chc[x]; i++) {
                        int y = ch[x][i], fb = 0;
                        for (b = 0; b < r_cnt; b++) {
                            int py;
                            if (!ok_dp[y][b]) continue;
                            py = r_pars[b][y];
                            if (px == y && b != a) continue;
                            if (py == x && a != b) continue;
                            fb = 1; break;
                        }
                        if (!fb) { good = 0; break; }
                    }
                    ok_dp[x][a] = good;
                }
            }
            for (a = 0; a < r_cnt; a++) if (ok_dp[start][a]) root_ok = 1;
            if (!root_ok) { all_ok = 0; break; }
        }
        if (all_ok) return 1;
    }
    return 0;
}

typedef struct {
    int pc, cc, uv_p, uv_c, f_ei;
} FEdgeSpec;

static int try_tree_list(const TstCase *tc, int F_mask, int r_cnt, int r0_mask,
                         const int *par0, const int *bi0, const int *bo0,
                         int elen, const FEdgeSpec *elist) {
    int r_roots[3], r_pars[3][8], r_bins[3][8], r_bouts[3][8];
    int r_mcnt[3] = {0, 0, 0}, r_musts[3][4];
    int i, j;
    r_roots[0] = r0_mask;
    for (i = 0; i < tc->n; i++) {
        r_pars[0][i] = par0[i];
        r_bins[0][i] = bi0[i];
        r_bouts[0][i] = bo0[i];
    }
    for (i = 0; i < elen; i++) {
        int pc = elist[i].pc, cc = elist[i].cc;
        int uv_p = elist[i].uv_p, uv_c = elist[i].uv_c, f_ei = elist[i].f_ei;
        int ma = -BIG_VAL, mb = BIG_VAL;
        if (((r_roots[pc] >> uv_p) & 1) == 0 && r_pars[pc][uv_p] == -1) return 0;
        for (j = 0; j < tc->lcnt[f_ei]; j++) {
            int t = tc->labs[f_ei][j];
            if (t < r_bins[pc][uv_p] && t > ma) ma = t;
            if (t > r_bouts[pc][uv_p] && t < mb) mb = t;
        }
        if (ma <= -BIG_VAL / 2 || mb >= BIG_VAL / 2) return 0;
        r_musts[pc][r_mcnt[pc]++] = uv_p;
        r_roots[cc] = (1 << uv_c);
        if (!unique_bipaths(tc, F_mask, uv_c, ma - 1, mb + 1, r_pars[cc], r_bins[cc], r_bouts[cc])) return -1;
    }
    return check_coloring_fpt(tc, r_cnt, r_roots, r_pars, r_mcnt, r_musts);
}

static int run_all_f_topos(const TstCase *tc, int F_mask, int r0_mask,
                           const int *par0, const int *bi0, const int *bo0) {
    int res = try_tree_list(tc, F_mask, 1, r0_mask, par0, bi0, bo0, 0, NULL);
    int a, d1, d2;
    if (res != 0) return res;
    if (tc->fcnt >= 1) {
        for (a = 0; a < tc->fcnt; a++) {
            int ei = tc->fidx[a];
            for (d1 = 0; d1 < 2; d1++) {
                FEdgeSpec sp;
                sp.pc = 0; sp.cc = 1;
                sp.uv_p = (d1 == 0) ? tc->eu[ei] : tc->ev[ei];
                sp.uv_c = (d1 == 0) ? tc->ev[ei] : tc->eu[ei];
                sp.f_ei = ei;
                res = try_tree_list(tc, F_mask, 2, r0_mask, par0, bi0, bo0, 1, &sp);
                if (res != 0) return res;
            }
        }
    }
    if (tc->fcnt == 2) {
        int e1 = tc->fidx[0], e2 = tc->fidx[1];
        for (d1 = 0; d1 < 2; d1++) {
            int p1 = (d1 == 0) ? tc->eu[e1] : tc->ev[e1];
            int c1 = (d1 == 0) ? tc->ev[e1] : tc->eu[e1];
            for (d2 = 0; d2 < 2; d2++) {
                int p2 = (d2 == 0) ? tc->eu[e2] : tc->ev[e2];
                int c2 = (d2 == 0) ? tc->ev[e2] : tc->eu[e2];
                FEdgeSpec tps[3][2];
                int ti;
                tps[0][0].pc = 0; tps[0][0].cc = 1; tps[0][0].uv_p = p1; tps[0][0].uv_c = c1; tps[0][0].f_ei = e1;
                tps[0][1].pc = 0; tps[0][1].cc = 2; tps[0][1].uv_p = p2; tps[0][1].uv_c = c2; tps[0][1].f_ei = e2;
                tps[1][0].pc = 0; tps[1][0].cc = 1; tps[1][0].uv_p = p1; tps[1][0].uv_c = c1; tps[1][0].f_ei = e1;
                tps[1][1].pc = 1; tps[1][1].cc = 2; tps[1][1].uv_p = p2; tps[1][1].uv_c = c2; tps[1][1].f_ei = e2;
                tps[2][0].pc = 0; tps[2][0].cc = 2; tps[2][0].uv_p = p2; tps[2][0].uv_c = c2; tps[2][0].f_ei = e2;
                tps[2][1].pc = 2; tps[2][1].cc = 1; tps[2][1].uv_p = p1; tps[2][1].uv_c = c1; tps[2][1].f_ei = e1;
                for (ti = 0; ti < 3; ti++) {
                    res = try_tree_list(tc, F_mask, 3, r0_mask, par0, bi0, bo0, 2, tps[ti]);
                    if (res != 0) return res;
                }
            }
        }
    }
    return 0;
}

static int solve_tst_fpt(const TstCase *tc) {
    int F_mask = 0, ts_all[64], nts = 0;
    int i, j, p, eidx, ti;
    for (i = 0; i < tc->fcnt; i++) F_mask |= (1 << tc->fidx[i]);
    for (i = 0; i < tc->m; i++) {
        for (j = 0; j < tc->lcnt[i]; j++) {
            int t = tc->labs[i][j], found = 0, q;
            for (q = 0; q < nts; q++) if (ts_all[q] == t) { found = 1; break; }
            if (!found) ts_all[nts++] = t;
        }
    }
    for (i = 1; i < nts; i++) {
        int key = ts_all[i]; j = i - 1;
        while (j >= 0 && ts_all[j] > key) { ts_all[j + 1] = ts_all[j]; j--; }
        ts_all[j + 1] = key;
    }
    /* Pivot vertices */
    for (p = 0; p < tc->n; p++) {
        for (ti = 0; ti < nts; ti++) {
            int par0[8], bi0[8], bo0[8], res;
            if (!unique_bipaths(tc, F_mask, p, ts_all[ti] - 1, ts_all[ti], par0, bi0, bo0)) return -1;
            res = run_all_f_topos(tc, F_mask, 1 << p, par0, bi0, bo0);
            if (res != 0) return res;
        }
    }
    /* Pivot contacts */
    for (eidx = 0; eidx < tc->m; eidx++) {
        int px = tc->eu[eidx], py = tc->ev[eidx];
        int in_F = (F_mask >> eidx) & 1;
        for (ti = 0; ti < tc->lcnt[eidx]; ti++) {
            int tstar = tc->labs[eidx][ti];
            if (!in_F) {
                int sk = F_mask | (1 << eidx);
                int parx[8], bix[8], box[8], pary[8], biy[8], boy[8];
                int par0[8], bi0[8], bo0[8], w, res;
                if (!unique_bipaths(tc, sk, px, tstar - 1, tstar + 1, parx, bix, box)) return -1;
                if (!unique_bipaths(tc, sk, py, tstar - 1, tstar + 1, pary, biy, boy)) return -1;
                for (w = 0; w < tc->n; w++) {
                    par0[w] = -1; bi0[w] = -BIG_VAL; bo0[w] = BIG_VAL;
                    if (w == px || w == py) { bi0[w] = tstar; bo0[w] = tstar; }
                    else if (parx[w] != -1) { par0[w] = parx[w]; bi0[w] = bix[w]; bo0[w] = box[w]; }
                    else if (pary[w] != -1) { par0[w] = pary[w]; bi0[w] = biy[w]; bo0[w] = boy[w]; }
                }
                res = run_all_f_topos(tc, F_mask, (1 << px) | (1 << py), par0, bi0, bo0);
                if (res != 0) return res;
            } else {
                int r_pars[3][8], bi0[8], bo0[8], bi1[8], bo1[8], r_roots[3];
                int r_mcnt[3] = {0, 0, 0}, r_musts[3][4];
                if (!unique_bipaths(tc, F_mask, px, tstar - 1, tstar + 1, r_pars[0], bi0, bo0)) return -1;
                if (!unique_bipaths(tc, F_mask, py, tstar - 1, tstar + 1, r_pars[1], bi1, bo1)) return -1;
                r_roots[0] = 1 << px; r_roots[1] = 1 << py;
                if (check_coloring_fpt(tc, 2, r_roots, r_pars, r_mcnt, r_musts)) return 1;
                for (i = 0; i < tc->fcnt; i++) {
                    int fi = tc->fidx[i], pc, d_dir;
                    if (fi == eidx) continue;
                    for (pc = 0; pc < 2; pc++) {
                        for (d_dir = 0; d_dir < 2; d_dir++) {
                            int pu = (d_dir == 0) ? tc->eu[fi] : tc->ev[fi];
                            int cv = (d_dir == 0) ? tc->ev[fi] : tc->eu[fi];
                            int *bp = (pc == 0) ? bi0 : bi1;
                            int *bop = (pc == 0) ? bo0 : bo1;
                            int *pp = (pc == 0) ? r_pars[0] : r_pars[1];
                            int rt = (pc == 0) ? px : py;
                            int ma = -BIG_VAL, mb = BIG_VAL, bi2[8], bo2[8];
                            if (pu != rt && pp[pu] == -1) continue;
                            for (j = 0; j < tc->lcnt[fi]; j++) {
                                int t = tc->labs[fi][j];
                                if (t < bp[pu] && t > ma) ma = t;
                                if (t > bop[pu] && t < mb) mb = t;
                            }
                            if (ma <= -BIG_VAL / 2 || mb >= BIG_VAL / 2) continue;
                            if (!unique_bipaths(tc, F_mask, cv, ma - 1, mb + 1, r_pars[2], bi2, bo2)) return -1;
                            r_roots[2] = 1 << cv;
                            r_mcnt[0] = (pc == 0) ? 1 : 0; r_musts[0][0] = pu;
                            r_mcnt[1] = (pc == 1) ? 1 : 0; r_musts[1][0] = pu;
                            r_mcnt[2] = 0;
                            if (check_coloring_fpt(tc, 3, r_roots, r_pars, r_mcnt, r_musts)) return 1;
                        }
                    }
                }
            }
        }
    }
    return 0;
}

static int c_has_stc(int k, int L, const int *miss) {
    int next_t[24][24];
    int t, e, s, d_idx, step;
    for (e = 0; e < k; e++) next_t[L][e] = -1;
    for (t = L - 1; t >= 0; t--) {
        for (e = 0; e < k; e++) {
            next_t[t][e] = (miss[t] != e) ? t : next_t[t + 1][e];
        }
    }
    for (s = 0; s < k; s++) {
        for (d_idx = 0; d_idx < 2; d_idx++) {
            int dir = (d_idx == 0) ? 1 : -1;
            int cur_t = 0, ok = 1;
            for (step = 0; step < k; step++) {
                int edge_i = (s + dir * step + 2 * k) % k;
                if (cur_t >= L || next_t[cur_t][edge_i] == -1) { ok = 0; break; }
                cur_t = next_t[cur_t][edge_i] + 1;
            }
            if (ok) return 1;
        }
    }
    return 0;
}

typedef struct {
    int n, L;
    int ecnt[16];
    int eu[16][12], ev[16][12];
} SnapGraph;

static int has_stc_snaps(const SnapGraph *sg) {
    int next_t[17][8][8];
    int t, u, v, s, i;
    for (u = 0; u < sg->n; u++)
        for (v = 0; v < sg->n; v++)
            next_t[sg->L][u][v] = -1;
    for (t = sg->L - 1; t >= 0; t--) {
        for (u = 0; u < sg->n; u++)
            for (v = 0; v < sg->n; v++)
                next_t[t][u][v] = next_t[t + 1][u][v];
        for (i = 0; i < sg->ecnt[t]; i++) {
            next_t[t][sg->eu[t][i]][sg->ev[t][i]] = t;
            next_t[t][sg->ev[t][i]][sg->eu[t][i]] = t;
        }
    }
    for (s = 0; s < sg->n; s++) {
        int st_u[1024], st_t[1024], st_m[1024], st_l[1024], top = 0;
        for (v = 0; v < sg->n; v++) {
            int t0;
            if (v == s) continue;
            t0 = next_t[0][s][v];
            if (t0 != -1 && t0 + 1 < sg->L) {
                st_u[top] = v; st_t[top] = t0 + 1; st_m[top] = (1 << s) | (1 << v); st_l[top] = 1; top++;
            }
        }
        while (top > 0) {
            int cur_u, tmin, msk, ln, w;
            top--;
            cur_u = st_u[top]; tmin = st_t[top]; msk = st_m[top]; ln = st_l[top];
            if (ln >= 2 && next_t[tmin][cur_u][s] != -1) return 1;
            for (w = 0; w < sg->n; w++) {
                if (((msk >> w) & 1) == 0) {
                    int tw = next_t[tmin][cur_u][w];
                    if (tw != -1 && tw + 1 < sg->L && top < 1023) {
                        st_u[top] = w; st_t[top] = tw + 1; st_m[top] = msk | (1 << w); st_l[top] = ln + 1; top++;
                    }
                }
            }
        }
    }
    return 0;
}

static int brute_txpl(const SnapGraph *sg, int s) {
    int full = (1 << sg->n) - 1;
    uint64_t reach[8], nreach[8];
    int t, u, m, i;
    for (u = 0; u < sg->n; u++) reach[u] = 0ULL;
    reach[s] = 1ULL << (1 << s);
    for (t = 0; t < sg->L; t++) {
        int adj[8][8], deg[8];
        for (u = 0; u < sg->n; u++) { deg[u] = 0; nreach[u] = reach[u]; }
        for (i = 0; i < sg->ecnt[t]; i++) {
            int a = sg->eu[t][i], b = sg->ev[t][i];
            adj[a][deg[a]++] = b;
            adj[b][deg[b]++] = a;
        }
        for (u = 0; u < sg->n; u++) {
            uint64_t rm = reach[u];
            if (!rm) continue;
            for (m = 0; m < (1 << sg->n); m++) {
                if ((rm >> m) & 1ULL) {
                    for (i = 0; i < deg[u]; i++) {
                        int w = adj[u][i];
                        int nm = m | (1 << w);
                        if (nm == full) return 1;
                        nreach[w] |= (1ULL << nm);
                    }
                }
            }
        }
        for (u = 0; u < sg->n; u++) reach[u] = nreach[u];
    }
    for (u = 0; u < sg->n; u++) {
        if ((reach[u] >> full) & 1ULL) return 1;
    }
    return 0;
}

static int poly_txpl_fcs0_le_n(const SnapGraph *sg, int s) {
    int n = sg->n, L = sg->L;
    int dp_cnt[8][8], dp_val[8][8][2];
    int ndp_cnt[8][8], ndp_val[8][8][2];
    int pref[9][8][9], suff[9][8][8];
    int t, u, v, k, i, j;
    if (L <= n - 2) return 0;
    for (u = 0; u < n; u++) for (k = 0; k < n; k++) dp_cnt[u][k] = 0;
    dp_cnt[s][0] = 1; dp_val[s][0][0] = -1;
    for (t = 0; t < L; t++) {
        int adj[8][8], deg[8];
        for (u = 0; u < n; u++) {
            deg[u] = 0;
            for (k = 0; k < n; k++) {
                ndp_cnt[u][k] = dp_cnt[u][k];
                for (i = 0; i < dp_cnt[u][k]; i++) ndp_val[u][k][i] = dp_val[u][k][i];
            }
        }
        for (i = 0; i < sg->ecnt[t]; i++) {
            int a = sg->eu[t][i], b = sg->ev[t][i];
            adj[a][deg[a]++] = b;
            adj[b][deg[b]++] = a;
        }
        for (u = 0; u < n; u++) {
            for (k = 0; k < n - 1; k++) {
                if (dp_cnt[u][k] == 0) continue;
                for (i = 0; i < deg[u]; i++) {
                    int w = adj[u][i], ok_p = 0;
                    for (j = 0; j < dp_cnt[u][k]; j++) if (dp_val[u][k][j] != w) ok_p = 1;
                    if (ok_p) {
                        int already = 0;
                        if (k + 1 == n - 1) return 1;
                        for (j = 0; j < ndp_cnt[w][k + 1]; j++) if (ndp_val[w][k + 1][j] == u) already = 1;
                        if (!already && ndp_cnt[w][k + 1] < 2) {
                            ndp_val[w][k + 1][ndp_cnt[w][k + 1]++] = u;
                        }
                    }
                }
            }
        }
        for (u = 0; u < n; u++) for (k = 0; k < n; k++) {
            dp_cnt[u][k] = ndp_cnt[u][k];
            for (i = 0; i < ndp_cnt[u][k]; i++) dp_val[u][k][i] = ndp_val[u][k][i];
        }
    }
    if (L == n - 1) return 0;
    memset(pref, 0, sizeof(pref));
    memset(suff, 0, sizeof(suff));
    pref[0][s][0] = 1;
    for (t = 0; t < n; t++) {
        int adj[8][8], deg[8];
        for (u = 0; u < n; u++) deg[u] = 0;
        for (i = 0; i < sg->ecnt[t]; i++) {
            int a = sg->eu[t][i], b = sg->ev[t][i];
            adj[a][deg[a]++] = b; adj[b][deg[b]++] = a;
        }
        for (u = 0; u < n; u++) {
            for (j = 0; j <= n; j++) {
                if (!pref[t][u][j]) continue;
                for (i = 0; i < deg[u]; i++) {
                    v = adj[u][i];
                    if (v != j - 1) pref[t + 1][v][u + 1] = 1;
                }
            }
        }
    }
    for (i = 0; i < sg->ecnt[n - 1]; i++) {
        suff[n - 1][sg->eu[n - 1][i]][sg->ev[n - 1][i]] = 1;
        suff[n - 1][sg->ev[n - 1][i]][sg->eu[n - 1][i]] = 1;
    }
    for (t = n - 2; t >= 0; t--) {
        for (i = 0; i < sg->ecnt[t]; i++) {
            int d_dir;
            for (d_dir = 0; d_dir < 2; d_dir++) {
                int x = (d_dir == 0) ? sg->eu[t][i] : sg->ev[t][i];
                int y = (d_dir == 0) ? sg->ev[t][i] : sg->eu[t][i];
                int w, ok_c = 0;
                for (w = 0; w < n; w++) if (w != x && suff[t + 1][y][w]) { ok_c = 1; break; }
                if (ok_c) suff[t][x][y] = 1;
            }
        }
    }
    for (i = 0; i < n - 1; i++) {
        int mat_i[8][8];
        memset(mat_i, 0, sizeof(mat_i));
        for (j = 0; j < sg->ecnt[i]; j++) {
            mat_i[sg->eu[i][j]][sg->ev[i][j]] = 1;
            mat_i[sg->ev[i][j]][sg->eu[i][j]] = 1;
        }
        for (j = 0; j < sg->ecnt[i + 1]; j++) {
            int u0 = sg->eu[i + 1][j], v0 = sg->ev[i + 1][j], d_dir;
            if (!mat_i[u0][v0]) continue;
            for (d_dir = 0; d_dir < 2; d_dir++) {
                int a = (d_dir == 0) ? u0 : v0;
                int b = (d_dir == 0) ? v0 : u0;
                int pa1;
                for (pa1 = 0; pa1 <= n; pa1++) {
                    int pa = pa1 - 1, c;
                    if (!pref[i][a][pa1] || pa == b) continue;
                    if (i == n - 2) return 1;
                    for (c = 0; c < n; c++) {
                        if (c != b && c != pa && suff[i + 2][a][c]) return 1;
                    }
                }
            }
        }
    }
    return 0;
}

static int check_ab_disjoint_freq(const SnapGraph *sg, int *out_min_f) {
    int freq[8][8];
    int t, i, a, b, min_f = sg->L + 1, tstar, d_dir;
    memset(freq, 0, sizeof(freq));
    for (t = 0; t < sg->L; t++) {
        for (i = 0; i < sg->ecnt[t]; i++) {
            int u = sg->eu[t][i], v = sg->ev[t][i];
            if (u < v) freq[u][v]++; else freq[v][u]++;
        }
    }
    for (a = 0; a < sg->n; a++) {
        for (b = a + 1; b < sg->n; b++) {
            if (freq[a][b] > 0) {
                if (freq[a][b] < min_f) min_f = freq[a][b];
                if (freq[a][b] < sg->L - (sg->n - 2)) { *out_min_f = freq[a][b]; return 0; }
            }
        }
    }
    for (tstar = 0; tstar < sg->L; tstar++) {
        for (i = 0; i < sg->ecnt[tstar]; i++) {
            int u0 = sg->eu[tstar][i], v0 = sg->ev[tstar][i];
            for (d_dir = 0; d_dir < 2; d_dir++) {
                int u = (d_dir == 0) ? u0 : v0;
                int v = (d_dir == 0) ? v0 : u0;
                int A = 1 << u, B = 1 << v;
                for (t = tstar - 1; t >= 0; t--) {
                    int nA = A, j;
                    for (j = 0; j < sg->ecnt[t]; j++) {
                        int x = sg->eu[t][j], y = sg->ev[t][j];
                        if ((x == u && y == v) || (x == v && y == u)) continue;
                        if ((A >> x) & 1) nA |= (1 << y);
                        if ((A >> y) & 1) nA |= (1 << x);
                    }
                    A = nA;
                }
                for (t = tstar + 1; t < sg->L; t++) {
                    int nB = B, j;
                    for (j = 0; j < sg->ecnt[t]; j++) {
                        int x = sg->eu[t][j], y = sg->ev[t][j];
                        if ((x == u && y == v) || (x == v && y == u)) continue;
                        if ((B >> x) & 1) nB |= (1 << y);
                        if ((B >> y) & 1) nB |= (1 << x);
                    }
                    B = nB;
                }
                if ((A & B) != 0) { *out_min_f = A & B; return 0; }
            }
        }
    }
    *out_min_f = min_f;
    return 1;
}

static void add_snap_edge(SnapGraph *sg, int t, int u, int v) {
    int k = sg->ecnt[t]++;
    sg->eu[t][k] = u;
    sg->ev[t][k] = v;
}

static void init_sg(SnapGraph *sg, int n, int L) {
    int t;
    sg->n = n; sg->L = L;
    for (t = 0; t < L; t++) sg->ecnt[t] = 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int idx, i, j, k, s;
    char tag[80];
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }

    /* =========================================================================
     * BLOCK A (C01-C15): Theorem 1 — Exact FPT Algorithm for TST (fvs + fcs)
     * ========================================================================= */
    {
        TstCase cases[15] = {
            {5, 4, {0,0,1,2}, {1,2,3,4}, {2,2,2,2}, {{4,6},{4,6},{3,7},{3,7}}, 0, {0}, 1, {0}, 1},
            {5, 4, {0,0,1,2}, {1,2,3,4}, {2,2,2,2}, {{4,6},{4,6},{5,7},{3,7}}, 0, {0}, 1, {0}, 0},
            {5, 5, {0,1,2,3,0}, {1,2,3,4,4}, {2,2,2,2,2}, {{4,6},{3,7},{2,8},{1,9},{4,6}}, 1, {4}, 1, {0}, 1},
            {5, 5, {0,1,2,3,0}, {1,2,3,4,4}, {2,2,2,2,1}, {{4,6},{3,7},{1,9},{2,8},{5}}, 1, {4}, 1, {0}, 1},
            {5, 5, {0,1,2,3,0}, {1,2,3,4,4}, {2,2,2,2,2}, {{1,2},{3,4},{5,6},{7,8},{2,3}}, 1, {4}, 1, {0}, 0},
            {6, 7, {0,0,1,2,3,4,1}, {1,2,3,4,5,5,4}, {1,2,2,2,2,2,2}, {{5},{4,6},{4,6},{3,7},{3,7},{2,8},{1,9}}, 2, {0,2}, 1, {1}, 1},
            {6, 8, {0,0,1,2,3,4,1,2}, {1,2,3,4,5,5,5,3}, {2,2,2,2,2,2,2,2}, {{4,6},{4,6},{3,7},{3,7},{2,8},{2,8},{1,9},{2,8}}, 2, {0,2}, 2, {1,3}, 1},
            {6, 7, {0,1,2,3,4,0,2}, {1,2,3,4,5,3,5}, {2,2,2,2,2,2,2}, {{5,6},{4,7},{3,8},{2,9},{1,10},{4,7},{2,9}}, 2, {1,3}, 2, {1,3}, 1},
            {6, 7, {0,1,2,3,4,0,2}, {1,2,3,4,5,3,5}, {2,2,2,2,2,2,2}, {{1,2},{3,4},{5,6},{7,8},{9,10},{2,3},{4,5}}, 2, {5,6}, 2, {0,2}, 0},
            {6, 7, {0,0,0,1,2,3,4}, {1,2,3,4,5,4,5}, {2,2,2,2,2,2,2}, {{4,6},{4,6},{4,6},{3,7},{3,7},{2,8},{2,8}}, 2, {5,6}, 1, {0}, 1},
            {6, 7, {0,1,2,3,4,1,2}, {1,2,3,4,5,4,5}, {2,2,2,2,2,4,2}, {{5,6},{4,7},{3,8},{2,9},{1,10},{3,5,7,9},{1,10}}, 2, {1,2}, 2, {1,2}, 1},
            {6, 7, {0,1,2,3,4,1,2}, {1,2,3,4,5,4,5}, {2,2,2,2,2,2,2}, {{1,2},{3,4},{5,6},{2,9},{5,6},{5,6},{1,2}}, 2, {3,5}, 2, {1,2}, 0},
            {6, 7, {0,1,2,3,4,0,3}, {1,2,3,4,5,2,5}, {2,2,1,2,2,2,2}, {{4,6},{3,7},{5},{4,6},{3,7},{2,8},{2,8}}, 2, {0,3}, 2, {2,3}, 1},
            {6, 7, {0,1,2,3,4,0,3}, {1,2,3,4,5,2,5}, {2,2,1,2,2,2,2}, {{4,4},{3,7},{5},{6,6},{3,7},{2,8},{2,8}}, 2, {0,3}, 2, {2,3}, 0},
            {7, 8, {0,0,1,2,3,4,1,3}, {1,2,3,4,5,6,4,6}, {2,2,2,2,2,2,2,2}, {{5,6},{5,6},{4,7},{4,7},{3,8},{3,8},{4,7},{2,9}}, 2, {6,7}, 2, {1,3}, 1}
        };
        for (idx = 0; idx < 15; idx++) {
            const TstCase *tc = &cases[idx];
            int F_mask = 0, S_mask = 0, uf[8], fvs_ok = 1, h_acyc, tr_ans, fpt_ans, ok;
            for (i = 0; i < tc->fcnt; i++) F_mask |= (1 << tc->fidx[i]);
            for (i = 0; i < tc->scnt; i++) S_mask |= (1 << tc->slist[i]);
            for (i = 0; i < tc->n; i++) uf[i] = i;
            for (i = 0; i < tc->m; i++) {
                int rx, ry;
                if (((S_mask >> tc->eu[i]) & 1) || ((S_mask >> tc->ev[i]) & 1)) continue;
                rx = tc->eu[i]; while (uf[rx] != rx) rx = uf[rx];
                ry = tc->ev[i]; while (uf[ry] != ry) ry = uf[ry];
                if (rx == ry) { fvs_ok = 0; break; }
                uf[rx] = ry;
            }
            h_acyc = (has_stc_labels(tc, F_mask) == 0);
            tr_ans = brute_tst_strict(tc);
            fpt_ans = solve_tst_fpt(tc);
            ok = h_acyc && fvs_ok && (tr_ans == tc->want) && (fpt_ans == tr_ans);
            if (idx == 3 && neg_mode == 1) ok = (fpt_ans != tr_ans);
            sprintf(tag, "C%02d_THM1_TST_FPT_%d", 1 + idx, idx + 1);
            check(ok, tag, (int64_t)(tc->n * 100 + tc->m * 10 + fpt_ans));
        }
    }

    /* =========================================================================
     * BLOCK B (C16-C30): Theorem 2 — Sharp Unicyclic Barrier
     * ========================================================================= */
    {
        int a, b, c, c3_bad = 0;
        for (a = 0; a < 3; a++) for (b = 0; b < 3; b++) for (c = 0; c < 3; c++) {
            int seq[3];
            if (a == b && b == c) continue;
            seq[0] = a; seq[1] = b; seq[2] = c;
            if (!c_has_stc(3, 3, seq)) c3_bad++;
        }
        check(c3_bad == 0, "C16_THM2_C3_EXHAUSTIVE_L3", 27 + c3_bad);
    }
    {
        int code, c4_bad = 0;
        for (code = 0; code < 1024; code++) {
            int seq[5];
            for (j = 0; j < 5; j++) seq[j] = (code >> (2 * j)) & 3;
            if (seq[0] == seq[1] && seq[1] == seq[2] && seq[2] == seq[3] && seq[3] == seq[4]) continue;
            if (!c_has_stc(4, 5, seq)) c4_bad++;
        }
        check(c4_bad == 0, "C17_THM2_C4_EXHAUSTIVE_L5", 1024 + c4_bad);
    }
    {
        int code, c5_bad = 0, c18_ok;
        for (code = 0; code < 3125; code++) {
            int seq[6], tmp = code, all_zero = 1;
            seq[0] = 0;
            for (j = 1; j <= 5; j++) {
                int d = tmp % 5; tmp /= 5;
                if (d != 0) all_zero = 0;
                seq[j] = d;
            }
            if (all_zero) continue;
            if (!c_has_stc(5, 6, seq)) c5_bad++;
        }
        c18_ok = (neg_mode != 2) ? (c5_bad == 0) : (c5_bad > 0);
        check(c18_ok, "C18_THM2_C5_EXHAUSTIVE_L6", 3125 + c5_bad);
    }
    {
        int p19_ok = 1, p19_cnt = 0;
        for (k = 4; k < 15; k++) {
            int pos, vals[3];
            vals[0] = 1; vals[1] = k / 2; vals[2] = k - 1;
            for (pos = 0; pos <= k; pos++) {
                for (i = 0; i < 3; i++) {
                    int seq[20];
                    for (j = 0; j <= k; j++) seq[j] = 0;
                    seq[pos] = vals[i];
                    if (!c_has_stc(k, k + 1, seq)) p19_ok = 0;
                    p19_cnt++;
                }
            }
        }
        check(p19_ok == 1, "C19_THM2_CK_1PERTURB_L_K1", p19_cnt);
    }
    {
        int p20_ok = 1, p20_cnt = 0;
        for (k = 4; k < 17; k++) {
            int seq[20], extra;
            if (k % 2 == 0) {
                int r = k / 2;
                for (j = 0; j < r - 1; j++) seq[j] = 0;
                seq[r - 1] = r;
                for (j = r; j < k - 1; j++) seq[j] = 0;
                seq[k - 1] = r;
            } else {
                for (j = 0; j < k; j++) seq[j] = (3 * j) % k;
            }
            for (extra = 0; extra < k; extra++) {
                seq[k] = extra;
                if (!c_has_stc(k, k + 1, seq)) p20_ok = 0;
                p20_cnt++;
            }
        }
        check(p20_ok == 1, "C20_THM2_EXTEND_SHARP_FORCES_CYCLE", p20_cnt);
    }
    {
        int even_ks[4] = {4, 6, 8, 12};
        for (idx = 0; idx < 4; idx++) {
            int ek = even_ks[idx], r = ek / 2, seq[16];
            for (j = 0; j < r - 1; j++) seq[j] = 0;
            seq[r - 1] = r;
            for (j = r; j < ek - 1; j++) seq[j] = 0;
            seq[ek - 1] = r;
            sprintf(tag, "C%02d_THM2_SHARP_EVEN_C%d", 21 + idx, ek);
            check(!c_has_stc(ek, ek, seq), tag, ek * 100 + r);
        }
    }
    {
        int odd_ks[4] = {5, 7, 9, 15};
        for (idx = 0; idx < 4; idx++) {
            int okk = odd_ks[idx], seq[16];
            for (j = 0; j < okk; j++) seq[j] = (3 * j) % okk;
            sprintf(tag, "C%02d_THM2_SHARP_ODD_C%d", 25 + idx, okk);
            check((seq[0] != seq[1]) && !c_has_stc(okk, okk, seq), tag, okk * 100 + seq[1]);
        }
    }
    /* C29-C30: Unicyclic C_5 and C_5 + leaf TXPL */
    {
        SnapGraph c5_sg, c5l_sg;
        int c5_miss[5] = {0, 2, 4, 1, 3};
        int c29_ok = 1, c29_yes = 0, c30_ok = 1, c30_yes = 0;
        init_sg(&c5_sg, 5, 5);
        init_sg(&c5l_sg, 6, 5);
        for (i = 0; i < 5; i++) {
            for (j = 0; j < 5; j++) {
                if (j == c5_miss[i]) continue;
                add_snap_edge(&c5_sg, i, j, (j + 1) % 5);
                add_snap_edge(&c5l_sg, i, j, (j + 1) % 5);
            }
            add_snap_edge(&c5l_sg, i, 0, 5);
        }
        for (s = 0; s < 5; s++) {
            int b1 = brute_txpl(&c5_sg, s), p1 = poly_txpl_fcs0_le_n(&c5_sg, s);
            if (b1 != p1) c29_ok = 0;
            c29_yes += b1;
        }
        check(c29_ok && !has_stc_snaps(&c5_sg), "C29_THM2_UNICYCLIC_C5_TXPL", 500 + c29_yes);
        for (s = 0; s < 6; s++) {
            int b1 = brute_txpl(&c5l_sg, s), p1 = poly_txpl_fcs0_le_n(&c5l_sg, s);
            if (b1 != p1) c30_ok = 0;
            c30_yes += b1;
        }
        check(c30_ok && !has_stc_snaps(&c5l_sg), "C30_THM2_UNICYCLIC_C5LEAF_TXPL", 600 + c30_yes);
    }

    /* =========================================================================
     * BLOCK C (C31-C45): Theorem 3 — A ∩ B = ∅ Frequency Bound & L >= 2n - 1 Collapse
     * ========================================================================= */
    {
        SnapGraph ex[5];
        const char *names[5] = {"K4_L4", "K5_L4_FES2", "K5_L5_C5", "K6_L6_PRISM", "K6_L6_K33"};
        int c5_miss[5] = {0, 2, 4, 1, 3};
        /* 0: K4_L4 */
        init_sg(&ex[0], 4, 4);
        for (i = 0; i < 4; i++) {
            if (i % 2 == 0) { add_snap_edge(&ex[0], i, 0, 1); add_snap_edge(&ex[0], i, 0, 2); add_snap_edge(&ex[0], i, 1, 3); }
            else            { add_snap_edge(&ex[0], i, 0, 2); add_snap_edge(&ex[0], i, 1, 3); add_snap_edge(&ex[0], i, 2, 3); }
        }
        /* 1: K5_L4_FES2 */
        init_sg(&ex[1], 5, 4);
        for (i = 0; i < 4; i++) {
            add_snap_edge(&ex[1], i, 0, 1); add_snap_edge(&ex[1], i, 1, 2); add_snap_edge(&ex[1], i, 3, 4);
            if (i == 0) add_snap_edge(&ex[1], i, 2, 3);
            else if (i == 1 || i == 3) add_snap_edge(&ex[1], i, 1, 4);
            else add_snap_edge(&ex[1], i, 0, 3);
        }
        /* 2: K5_L5_C5 */
        init_sg(&ex[2], 5, 5);
        for (i = 0; i < 5; i++) for (j = 0; j < 5; j++) if (j != c5_miss[i]) add_snap_edge(&ex[2], i, j, (j + 1) % 5);
        /* 3: K6_L6_PRISM */
        init_sg(&ex[3], 6, 6);
        for (i = 0; i < 6; i++) {
            add_snap_edge(&ex[3], i, 0, 1); add_snap_edge(&ex[3], i, 1, 2);
            add_snap_edge(&ex[3], i, 3, 4); add_snap_edge(&ex[3], i, 4, 5);
            if (i == 2 || i == 5) add_snap_edge(&ex[3], i, 2, 5); else add_snap_edge(&ex[3], i, 0, 3);
        }
        /* 4: K6_L6_K33 */
        init_sg(&ex[4], 6, 6);
        for (i = 0; i < 6; i++) {
            add_snap_edge(&ex[4], i, 0, 4); add_snap_edge(&ex[4], i, 0, 5);
            add_snap_edge(&ex[4], i, 1, 3); add_snap_edge(&ex[4], i, 2, 3);
            if (i == 2 || i == 5) add_snap_edge(&ex[4], i, 2, 5); else add_snap_edge(&ex[4], i, 1, 4);
        }
        for (idx = 0; idx < 5; idx++) {
            int acyc = !has_stc_snaps(&ex[idx]);
            int min_f = 0, ab_ok = check_ab_disjoint_freq(&ex[idx], &min_f);
            int all_c = 1, ok;
            for (i = 0; i < ex[idx].L; i++) {
                if (!is_connected_mask(ex[idx].n, ex[idx].ecnt[i], ex[idx].eu[i], ex[idx].ev[i], (1 << ex[idx].ecnt[i]) - 1))
                    all_c = 0;
            }
            ok = acyc && ab_ok && all_c;
            if (idx == 1 && neg_mode == 3) ok = (min_f < ex[idx].L - (ex[idx].n - 2));
            sprintf(tag, "C%02d_THM3_AB_FREQ_%s", 31 + idx, names[idx]);
            check(ok, tag, ex[idx].n * 100 + ex[idx].L * 10 + min_f);
        }
    }

    /* C36: Exhaustive K_4 at L = 5 */
    {
        int e4_u[6] = {0, 0, 0, 1, 1, 2}, e4_v[6] = {1, 2, 3, 2, 3, 3};
        int t_msk[16], nt4 = 0, msk, k4_found = 0, k4_nodes = 0, si;
        int starts[2] = {7, 41};
        for (msk = 0; msk < 64; msk++) {
            if (popcnt(msk) == 3 && is_connected_mask(4, 6, e4_u, e4_v, msk)) t_msk[nt4++] = msk;
        }
        for (si = 0; si < 2; si++) {
            int st_seq[128][5], st_len[128], st_uni[128], top = 0;
            st_seq[0][0] = starts[si]; st_len[0] = 1; st_uni[0] = starts[si]; top = 1;
            while (top > 0) {
                int seq[5], sl, uni;
                top--;
                sl = st_len[top]; uni = st_uni[top];
                for (i = 0; i < sl; i++) seq[i] = st_seq[top][i];
                k4_nodes++;
                if (sl == 5) {
                    if (popcnt(uni) >= 4) k4_found++;
                    continue;
                }
                for (i = 0; i < nt4; i++) {
                    SnapGraph sg;
                    init_sg(&sg, 4, sl + 1);
                    for (j = 0; j < sl; j++) {
                        int e_i;
                        for (e_i = 0; e_i < 6; e_i++) if ((seq[j] >> e_i) & 1) add_snap_edge(&sg, j, e4_u[e_i], e4_v[e_i]);
                    }
                    for (j = 0; j < 6; j++) if ((t_msk[i] >> j) & 1) add_snap_edge(&sg, sl, e4_u[j], e4_v[j]);
                    if (!has_stc_snaps(&sg)) {
                        for (j = 0; j < sl; j++) st_seq[top][j] = seq[j];
                        st_seq[top][sl] = t_msk[i]; st_len[top] = sl + 1; st_uni[top] = uni | t_msk[i]; top++;
                    }
                }
            }
        }
        check(nt4 == 16 && k4_found == 0, "C36_THM3_K4_EXHAUSTIVE_L5_NONE", k4_nodes);
    }

    /* C37-C40: Theorem 3(b) L = 2n - 1 static-tree collapse for n = 4, 5, 6, 7 */
    {
        int ns[4] = {4, 5, 6, 7};
        int tu[4][6] = {{0,1,2}, {0,1,2,3}, {0,1,2,2,4}, {0,1,2,3,2,5}};
        int tv[4][6] = {{1,2,3}, {1,2,3,4}, {1,2,3,4,5}, {1,2,3,4,5,6}};
        int cu[4][3] = {{0,0,1}, {0,0,1}, {0,1,3}, {0,0,4}};
        int cv[4][3] = {{2,3,3}, {2,4,4}, {5,4,5}, {4,6,6}};
        for (idx = 0; idx < 4; idx++) {
            int nv = ns[idx], L_lin = 2 * nv - 1, all_cyc = 1, tested_c = 0, ci, ta;
            for (ci = 0; ci < 3; ci++) {
                for (ta = 0; ta < L_lin; ta++) {
                    SnapGraph sg;
                    init_sg(&sg, nv, L_lin);
                    for (i = 0; i < L_lin; i++) {
                        for (j = 0; j < nv - 1; j++) add_snap_edge(&sg, i, tu[idx][j], tv[idx][j]);
                    }
                    add_snap_edge(&sg, ta, cu[idx][ci], cv[idx][ci]);
                    if (!has_stc_snaps(&sg)) all_cyc = 0;
                    tested_c++;
                }
            }
            sprintf(tag, "C%02d_THM3_2N1_STATIC_COLLAPSE_N%d", 37 + idx, nv);
            check(all_cyc == 1, tag, nv * 100 + tested_c);
        }
    }

    /* C41-C45: Algebraic thresholds */
    {
        int ns[5] = {3, 4, 5, 6, 10};
        for (idx = 0; idx < 5; idx++) {
            int nv = ns[idx], L_q = (nv - 1) * (nv - 1);
            int lhs_q = nv * (L_q - (nv - 2));
            int rhs_q = L_q * (nv - 1);
            int walk_ok = (2 * (nv - 1) - 1 < 2 * nv - 1);
            sprintf(tag, "C%02d_THM3_ALG_THRESH_N%d", 41 + idx, nv);
            check((lhs_q > rhs_q) && walk_ok, tag, lhs_q - rhs_q);
        }
    }

    /* =========================================================================
     * BLOCK D (C46-C60): Theorem 4 — Exact Polynomial-Time TXPL for fcs=0, L <= n
     * ========================================================================= */
    {
        SnapGraph tc[14];
        /* 0: n=5, L=3 static P5 */
        init_sg(&tc[0], 5, 3);
        for (i = 0; i < 3; i++) for (j = 0; j < 4; j++) add_snap_edge(&tc[0], i, j, j + 1);
        /* 1: n=5, L=4 static P5 */
        init_sg(&tc[1], 5, 4);
        for (i = 0; i < 4; i++) for (j = 0; j < 4; j++) add_snap_edge(&tc[1], i, j, j + 1);
        /* 2: n=5, L=4 K5_L4_FES2 */
        init_sg(&tc[2], 5, 4);
        for (i = 0; i < 4; i++) {
            add_snap_edge(&tc[2], i, 0, 1); add_snap_edge(&tc[2], i, 1, 2); add_snap_edge(&tc[2], i, 3, 4);
            if (i == 0) add_snap_edge(&tc[2], i, 2, 3);
            else if (i == 1 || i == 3) add_snap_edge(&tc[2], i, 1, 4);
            else add_snap_edge(&tc[2], i, 0, 3);
        }
        /* 3: n=5, L=5 static P5 */
        init_sg(&tc[3], 5, 5);
        for (i = 0; i < 5; i++) for (j = 0; j < 4; j++) add_snap_edge(&tc[3], i, j, j + 1);
        /* 4: n=5, L=5 Y-tree */
        init_sg(&tc[4], 5, 5);
        for (i = 0; i < 5; i++) {
            add_snap_edge(&tc[4], i, 0, 1); add_snap_edge(&tc[4], i, 1, 2);
            add_snap_edge(&tc[4], i, 2, 3); add_snap_edge(&tc[4], i, 2, 4);
        }
        /* 5: n=5, L=5 Star S5 */
        init_sg(&tc[5], 5, 5);
        for (i = 0; i < 5; i++) for (j = 1; j < 5; j++) add_snap_edge(&tc[5], i, 0, j);
        /* 6: n=5, L=5 Disconnected 1-bounce at i=0 */
        init_sg(&tc[6], 5, 5);
        add_snap_edge(&tc[6], 0, 0, 1); add_snap_edge(&tc[6], 1, 0, 1);
        add_snap_edge(&tc[6], 2, 0, 2); add_snap_edge(&tc[6], 3, 2, 3); add_snap_edge(&tc[6], 4, 3, 4);
        /* 7: n=5, L=5 Disconnected 1-bounce at i=n-2 */
        init_sg(&tc[7], 5, 5);
        add_snap_edge(&tc[7], 0, 0, 1); add_snap_edge(&tc[7], 1, 1, 2);
        add_snap_edge(&tc[7], 2, 2, 3); add_snap_edge(&tc[7], 3, 3, 4); add_snap_edge(&tc[7], 4, 3, 4);
        /* 8: n=5, L=5 Two-bounce trap */
        init_sg(&tc[8], 5, 5);
        add_snap_edge(&tc[8], 0, 0, 1); add_snap_edge(&tc[8], 1, 1, 2);
        add_snap_edge(&tc[8], 2, 1, 2); add_snap_edge(&tc[8], 3, 1, 0);
        add_snap_edge(&tc[8], 4, 0, 3); add_snap_edge(&tc[8], 4, 3, 4);
        /* 9: n=5, L=5 Revisit-bounced-vertex trap */
        init_sg(&tc[9], 5, 5);
        add_snap_edge(&tc[9], 0, 0, 1); add_snap_edge(&tc[9], 1, 1, 2);
        add_snap_edge(&tc[9], 2, 1, 2); add_snap_edge(&tc[9], 3, 1, 2);
        add_snap_edge(&tc[9], 4, 2, 3); add_snap_edge(&tc[9], 4, 3, 4);
        /* 10: n=6, L=5 Non-tree always-connected C6_L5 */
        init_sg(&tc[10], 6, 5);
        for (i = 0; i < 5; i++) {
            add_snap_edge(&tc[10], i, 0, 2); add_snap_edge(&tc[10], i, 0, 5); add_snap_edge(&tc[10], i, 3, 4);
            if (i == 0 || i == 3 || i == 4) { add_snap_edge(&tc[10], i, 1, 3); add_snap_edge(&tc[10], i, 1, 5); }
            else if (i == 1) { add_snap_edge(&tc[10], i, 1, 5); add_snap_edge(&tc[10], i, 2, 4); }
            else { add_snap_edge(&tc[10], i, 1, 3); add_snap_edge(&tc[10], i, 2, 4); }
        }
        /* 11: n=6, L=6 Prism6 L=6 */
        init_sg(&tc[11], 6, 6);
        for (i = 0; i < 6; i++) {
            add_snap_edge(&tc[11], i, 0, 1); add_snap_edge(&tc[11], i, 1, 2);
            add_snap_edge(&tc[11], i, 3, 4); add_snap_edge(&tc[11], i, 4, 5);
            if (i == 2 || i == 5) add_snap_edge(&tc[11], i, 2, 5); else add_snap_edge(&tc[11], i, 0, 3);
        }
        /* 12: n=6, L=6 P6 with 1 wait step */
        init_sg(&tc[12], 6, 6);
        for (i = 0; i < 6; i++) {
            add_snap_edge(&tc[12], i, 0, 1); add_snap_edge(&tc[12], i, 1, 2);
            if (i != 2) add_snap_edge(&tc[12], i, 2, 3);
            add_snap_edge(&tc[12], i, 3, 4); add_snap_edge(&tc[12], i, 4, 5);
        }
        /* 13: n=6, L=6 Y-tree requiring exact middle 1-bounce at i=2 */
        init_sg(&tc[13], 6, 6);
        for (i = 0; i < 6; i++) {
            add_snap_edge(&tc[13], i, 0, 1); add_snap_edge(&tc[13], i, 1, 2);
            add_snap_edge(&tc[13], i, 2, 3); add_snap_edge(&tc[13], i, 2, 4); add_snap_edge(&tc[13], i, 4, 5);
        }
        for (idx = 0; idx < 14; idx++) {
            int acyc = !has_stc_snaps(&tc[idx]);
            int all_m = 1, ymask = 0;
            for (s = 0; s < tc[idx].n; s++) {
                int b1 = brute_txpl(&tc[idx], s), p1 = poly_txpl_fcs0_le_n(&tc[idx], s);
                if (b1 != p1) all_m = 0;
                if (b1) ymask |= (1 << s);
            }
            sprintf(tag, "C%02d_THM4_TXPL_EXACT_%d", 46 + idx, idx + 1);
            check(acyc && all_m, tag, tc[idx].n * 1000 + tc[idx].L * 100 + ymask);
        }
    }

    /* C60: Global summary lock */
    check(g_passed == 59, "C60_SUMMARY_LOCK", (int64_t)(g_passed * 1000 + g_total));

    printf("CHECKS=%d/%d STATUS=%s FNV1A_64=%016llx\n",
           g_passed, g_total, (g_passed == g_total) ? "PASS_ALL" : "FAIL", (unsigned long long)g_hash);
    return (g_passed == g_total) ? 0 : 1;
}
