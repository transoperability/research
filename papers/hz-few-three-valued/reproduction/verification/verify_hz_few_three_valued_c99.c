/*
 * ISO C99 Verifier (64-bit signed integer exact rationals only)
 * Target: Panageas, Shein, Taherijam, Vazirani (arXiv:2610.35848v2, Section 7)
 * Compiles with:
 *   -std=c99 -pedantic-errors -O3 -Wall -Wextra -Werror
 *   -std=c99 -pedantic-errors -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct {
    int64_t n;
    int64_t d;
} Rat;

static int64_t igcd64(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Rat r_make(int64_t n, int64_t d) {
    Rat r;
    if (d == 0) exit(2);
    if (d < 0) { n = -n; d = -d; }
    if (n == 0) { r.n = 0; r.d = 1; return r; }
    int64_t g = igcd64(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat r_add(Rat x, Rat y) {
    int64_t g = igcd64(x.d, y.d);
    int64_t yd = y.d / g;
    int64_t xd = x.d / g;
    return r_make(x.n * yd + y.n * xd, xd * y.d);
}

static Rat r_sub(Rat x, Rat y) {
    int64_t g = igcd64(x.d, y.d);
    int64_t yd = y.d / g;
    int64_t xd = x.d / g;
    return r_make(x.n * yd - y.n * xd, xd * y.d);
}

static Rat r_mul(Rat x, Rat y) {
    int64_t g1 = igcd64(x.n, y.d);
    int64_t g2 = igcd64(y.n, x.d);
    return r_make((x.n / g1) * (y.n / g2), (x.d / g2) * (y.d / g1));
}

static Rat r_div(Rat x, Rat y) {
    Rat inv = r_make(y.d, y.n);
    return r_mul(x, inv);
}

static Rat r_inv(Rat x) {
    return r_make(x.d, x.n);
}

static int r_cmp(Rat x, Rat y) {
    int64_t g = igcd64(x.d, y.d);
    int64_t lhs = x.n * (y.d / g);
    int64_t rhs = y.n * (x.d / g);
    if (lhs < rhs) return -1;
    if (lhs > rhs) return 1;
    return 0;
}

static Rat r_max(Rat x, Rat y) { return r_cmp(x, y) >= 0 ? x : y; }

static const Rat R0 = {0, 1};
static const Rat R1 = {1, 1};

/* =========================================================================
 * Exact Rational Edmonds-Karp Max-Flow (Fixed Capacity Arrays)
 * ========================================================================= */

#define MAXV 64
#define MAXE 1024

typedef struct {
    int to;
    int rev;
    Rat cap;
} Edge;

typedef struct {
    int V;
    int deg[MAXV];
    Edge adj[MAXV][MAXV];
} Graph;

static void g_init(Graph *g, int V) {
    g->V = V;
    for (int i = 0; i < V; ++i) g->deg[i] = 0;
}

static void g_add(Graph *g, int u, int v, Rat cap) {
    int iu = g->deg[u];
    int iv = g->deg[v];
    g->adj[u][iu].to = v;
    g->adj[u][iu].rev = iv;
    g->adj[u][iu].cap = cap;
    g->deg[u] = iu + 1;
    g->adj[v][iv].to = u;
    g->adj[v][iv].rev = iu;
    g->adj[v][iv].cap = R0;
    g->deg[v] = iv + 1;
}

static Rat max_flow(Graph *g, int src, int snk) {
    Rat total = R0;
    Rat INF = r_make(1000000000LL, 1);
    int parent_u[MAXV];
    int parent_e[MAXV];
    int queue[MAXV];
    for (;;) {
        for (int i = 0; i < g->V; ++i) {
            parent_u[i] = -1;
            parent_e[i] = -1;
        }
        int qh = 0, qt = 0;
        queue[qt++] = src;
        parent_u[src] = src;
        while (qh < qt && parent_u[snk] == -1) {
            int u = queue[qh++];
            for (int idx = 0; idx < g->deg[u]; ++idx) {
                int v = g->adj[u][idx].to;
                if (g->adj[u][idx].cap.n > 0 && parent_u[v] == -1) {
                    parent_u[v] = u;
                    parent_e[v] = idx;
                    queue[qt++] = v;
                }
            }
        }
        if (parent_u[snk] == -1) break;
        Rat fl = INF;
        int v = snk;
        while (v != src) {
            int u = parent_u[v];
            int idx = parent_e[v];
            if (r_cmp(g->adj[u][idx].cap, fl) < 0) fl = g->adj[u][idx].cap;
            v = u;
        }
        v = snk;
        while (v != src) {
            int u = parent_u[v];
            int idx = parent_e[v];
            int rev = g->adj[u][idx].rev;
            g->adj[u][idx].cap = r_sub(g->adj[u][idx].cap, fl);
            g->adj[v][rev].cap = r_add(g->adj[v][rev].cap, fl);
            v = u;
        }
        total = r_add(total, fl);
    }
    return total;
}

/* =========================================================================
 * Exact Submodular-Cut Oracle for p^min(L)
 * ========================================================================= */

#define MAXN 12

typedef struct {
    int len;
    int items[MAXN];
} IntSet;

static int min_cut_mask(int N, int M, const IntSet *S_list, const Rat *L, Rat lam) {
    Rat c = (r_cmp(lam, R1) <= 0) ? R1 : r_inv(lam);
    int V = M + N + 2;
    int SRC = 0;
    int SNK = M + N + 1;
    Rat INF = r_make(M + N + 100, 1);
    Graph g;
    g_init(&g, V);
    for (int i = 0; i < M; ++i) {
        g_add(&g, SRC, 1 + i, c);
        for (int k = 0; k < S_list[i].len; ++k) {
            g_add(&g, 1 + i, 1 + M + S_list[i].items[k], INF);
        }
    }
    for (int j = 0; j < N; ++j) {
        if (r_cmp(L[j], lam) > 0) g_add(&g, SRC, 1 + M + j, INF);
        g_add(&g, 1 + M + j, SNK, R1);
    }
    (void)max_flow(&g, SRC, SNK);
    int vis[MAXV];
    int queue[MAXV];
    for (int i = 0; i < V; ++i) vis[i] = 0;
    int qh = 0, qt = 0;
    queue[qt++] = SRC;
    vis[SRC] = 1;
    while (qh < qt) {
        int u = queue[qh++];
        for (int idx = 0; idx < g.deg[u]; ++idx) {
            int v = g.adj[u][idx].to;
            if (g.adj[u][idx].cap.n > 0 && !vis[v]) {
                vis[v] = 1;
                queue[qt++] = v;
            }
        }
    }
    int mask = 0;
    for (int j = 0; j < N; ++j) {
        if (vis[1 + M + j]) mask |= (1 << j);
    }
    return mask;
}

static int mask_popcount(int mask, int N) {
    int cnt = 0;
    for (int j = 0; j < N; ++j) {
        if ((mask >> j) & 1) cnt++;
    }
    return cnt;
}

static int count_contained(int M, const IntSet *S_list, int mask) {
    int cnt = 0;
    for (int i = 0; i < M; ++i) {
        int ok = 1;
        for (int k = 0; k < S_list[i].len; ++k) {
            if (((mask >> S_list[i].items[k]) & 1) == 0) {
                ok = 0;
                break;
            }
        }
        if (ok) cnt++;
    }
    return cnt;
}

static int sort_unique_rats(Rat *arr, int n) {
    for (int i = 1; i < n; ++i) {
        Rat cur = arr[i];
        int k = i - 1;
        while (k >= 0 && r_cmp(arr[k], cur) > 0) {
            arr[k + 1] = arr[k];
            k--;
        }
        arr[k + 1] = cur;
    }
    int out = 0;
    for (int i = 0; i < n; ++i) {
        if (out == 0 || r_cmp(arr[out - 1], arr[i]) != 0) {
            arr[out++] = arr[i];
        }
    }
    return out;
}

typedef struct {
    Rat a_l;
    Rat b_r;
    int Aa;
    int Ab;
} Frame;

static void compute_p_min(int N, int M, const IntSet *S_list, const Rat *L, Rat *p) {
    Rat upper = r_make(M + 2, 1);
    for (int j = 0; j < N; ++j) {
        if (r_cmp(L[j], upper) > 0) upper = L[j];
        p[j] = R0;
    }
    Rat pts_low[MAXN + 4];
    int n_low = 0;
    pts_low[n_low++] = R0;
    pts_low[n_low++] = R1;
    for (int j = 0; j < N; ++j) {
        if (r_cmp(L[j], R0) > 0 && r_cmp(L[j], R1) < 0) pts_low[n_low++] = L[j];
    }
    n_low = sort_unique_rats(pts_low, n_low);
    for (int r = 0; r < n_low - 1; ++r) {
        Rat mid = r_div(r_add(pts_low[r], pts_low[r + 1]), r_make(2, 1));
        int mask = min_cut_mask(N, M, S_list, L, mid);
        for (int j = 0; j < N; ++j) {
            if ((mask >> j) & 1) {
                if (r_cmp(pts_low[r + 1], p[j]) > 0) p[j] = pts_low[r + 1];
            }
        }
    }
    Rat pts_hi[MAXN + 4];
    int n_hi = 0;
    pts_hi[n_hi++] = R1;
    pts_hi[n_hi++] = r_add(upper, R1);
    for (int j = 0; j < N; ++j) {
        if (r_cmp(L[j], R1) > 0) pts_hi[n_hi++] = L[j];
    }
    n_hi = sort_unique_rats(pts_hi, n_hi);
    Frame stack[64];
    for (int r = 0; r < n_hi - 1; ++r) {
        Rat lo = pts_hi[r];
        Rat hi = pts_hi[r + 1];
        Rat two_hi = r_mul(r_make(2, 1), hi);
        Rat L_fake[MAXN];
        for (int j = 0; j < N; ++j) {
            L_fake[j] = (r_cmp(L[j], hi) >= 0) ? two_hi : R0;
        }
        int A_lo = min_cut_mask(N, M, S_list, L_fake, lo);
        int A_hi = min_cut_mask(N, M, S_list, L_fake, hi);
        int sp = 0;
        stack[sp].a_l = lo;
        stack[sp].b_r = hi;
        stack[sp].Aa = A_lo;
        stack[sp].Ab = A_hi;
        sp++;
        while (sp > 0) {
            sp--;
            Rat a_l = stack[sp].a_l;
            Rat b_r = stack[sp].b_r;
            int Aa = stack[sp].Aa;
            int Ab = stack[sp].Ab;
            if (Aa == Ab) {
                for (int j = 0; j < N; ++j) {
                    if ((Ab >> j) & 1) {
                        if (r_cmp(b_r, p[j]) > 0) p[j] = b_r;
                    }
                }
                continue;
            }
            int Ia = count_contained(M, S_list, Aa);
            int Ib = count_contained(M, S_list, Ab);
            int dA = mask_popcount(Aa, N) - mask_popcount(Ab, N);
            int dI = Ia - Ib;
            Rat lam_s = r_make(dI, dA);
            if (r_cmp(lam_s, b_r) >= 0) {
                for (int j = 0; j < N; ++j) {
                    if ((Aa >> j) & 1) {
                        if (r_cmp(b_r, p[j]) > 0) p[j] = b_r;
                    }
                }
                continue;
            }
            if (r_cmp(lam_s, a_l) <= 0) {
                for (int j = 0; j < N; ++j) {
                    if ((Ab >> j) & 1) {
                        if (r_cmp(b_r, p[j]) > 0) p[j] = b_r;
                    }
                }
                continue;
            }
            int Am = min_cut_mask(N, M, S_list, L_fake, lam_s);
            if (Am == Ab) {
                int diff = Aa & (~Ab);
                for (int j = 0; j < N; ++j) {
                    if ((diff >> j) & 1) {
                        if (r_cmp(lam_s, p[j]) > 0) p[j] = lam_s;
                    }
                    if ((Ab >> j) & 1) {
                        if (r_cmp(b_r, p[j]) > 0) p[j] = b_r;
                    }
                }
            } else {
                stack[sp].a_l = lam_s; stack[sp].b_r = b_r; stack[sp].Aa = Am; stack[sp].Ab = Ab; sp++;
                stack[sp].a_l = a_l;   stack[sp].b_r = lam_s; stack[sp].Aa = Aa; stack[sp].Ab = Am; sp++;
            }
        }
    }
    for (int j = 0; j < N; ++j) {
        if (r_cmp(L[j], p[j]) > 0) p[j] = L[j];
    }
}

static void normalize_p(int N, Rat *p) {
    Rat mn = p[0];
    for (int j = 1; j < N; ++j) {
        if (r_cmp(p[j], mn) < 0) mn = p[j];
    }
    for (int j = 0; j < N; ++j) p[j] = r_sub(p[j], mn);
}

static Rat opt_val_3(int N, const Rat *p, const Rat *u1, Rat a) {
    int has1 = 0, hasa = 0;
    Rat q1 = R0, qa = R0;
    for (int j = 0; j < N; ++j) {
        if (r_cmp(u1[j], R1) == 0) {
            if (!has1 || r_cmp(p[j], q1) < 0) { q1 = p[j]; has1 = 1; }
        } else if (r_cmp(u1[j], a) == 0) {
            if (!hasa || r_cmp(p[j], qa) < 0) { qa = p[j]; hasa = 1; }
        }
    }
    Rat best = R0;
    if (has1 && r_cmp(q1, R1) <= 0) best = r_max(best, R1);
    if (hasa && r_cmp(qa, R1) <= 0) best = r_max(best, a);
    if (has1 && r_cmp(q1, R1) > 0) best = r_max(best, r_inv(q1));
    if (hasa && r_cmp(qa, R1) > 0) best = r_max(best, r_div(a, qa));
    if (has1 && hasa && r_cmp(q1, R1) > 0 && r_cmp(qa, R1) < 0) {
        Rat t1 = r_div(r_sub(R1, qa), r_sub(q1, qa));
        Rat val = r_add(t1, r_mul(r_sub(R1, t1), a));
        best = r_max(best, val);
    }
    return best;
}

static int test_fixed_k1(int N, int M, const IntSet *S_list, const Rat *p,
                         const int *T1, int nT1, const int *Ta, int nTa,
                         const int *F, int nF, Rat y1, Rat ya) {
    int nb = 2 * M + 3;
    int SRC = 0;
    int SNK = 1 + nb + N;
    Graph g;
    g_init(&g, SNK + 1);
    for (int i = 0; i < M; ++i) {
        if (S_list[i].len == 0) {
            g_add(&g, SRC, 1 + 2 * i + 1, R1);
            for (int k = 0; k < nF; ++k) g_add(&g, 1 + 2 * i + 1, 1 + nb + F[k], R1);
            continue;
        }
        Rat mi = p[S_list[i].items[0]];
        for (int k = 1; k < S_list[i].len; ++k) {
            if (r_cmp(p[S_list[i].items[k]], mi) < 0) mi = p[S_list[i].items[k]];
        }
        Rat di = (r_cmp(mi, R1) <= 0) ? R1 : r_inv(mi);
        g_add(&g, SRC, 1 + 2 * i, di);
        for (int k = 0; k < S_list[i].len; ++k) {
            int j = S_list[i].items[k];
            if (r_cmp(p[j], mi) == 0) g_add(&g, 1 + 2 * i, 1 + nb + j, di);
        }
        if (r_cmp(di, R1) < 0) {
            Rat rem = r_sub(R1, di);
            g_add(&g, SRC, 1 + 2 * i + 1, rem);
            for (int k = 0; k < nF; ++k) g_add(&g, 1 + 2 * i + 1, 1 + nb + F[k], rem);
        }
    }
    Rat y0 = r_sub(r_sub(R1, y1), ya);
    if (y1.n > 0) {
        g_add(&g, SRC, 1 + 2 * M, y1);
        for (int k = 0; k < nT1; ++k) g_add(&g, 1 + 2 * M, 1 + nb + T1[k], y1);
    }
    if (ya.n > 0) {
        g_add(&g, SRC, 1 + 2 * M + 1, ya);
        for (int k = 0; k < nTa; ++k) g_add(&g, 1 + 2 * M + 1, 1 + nb + Ta[k], ya);
    }
    if (y0.n > 0) {
        g_add(&g, SRC, 1 + 2 * M + 2, y0);
        for (int k = 0; k < nF; ++k) g_add(&g, 1 + 2 * M + 2, 1 + nb + F[k], y0);
    }
    for (int j = 0; j < N; ++j) g_add(&g, 1 + nb + j, SNK, R1);
    Rat fl = max_flow(&g, SRC, SNK);
    return (r_cmp(fl, r_make(N, 1)) == 0) ? 1 : 0;
}

static int check_exact_k1(int N, int M, const Rat *u1, const IntSet *S_list, Rat a, const Rat *p) {
    Rat mn = p[0];
    for (int j = 1; j < N; ++j) {
        if (r_cmp(p[j], mn) < 0) mn = p[j];
    }
    if (r_cmp(mn, R0) != 0) return 0;
    Rat V1 = opt_val_3(N, p, u1, a);
    int has1 = 0, hasa = 0;
    Rat q1 = R0, qa = R0;
    for (int j = 0; j < N; ++j) {
        if (r_cmp(u1[j], R1) == 0) {
            if (!has1 || r_cmp(p[j], q1) < 0) { q1 = p[j]; has1 = 1; }
        } else if (r_cmp(u1[j], a) == 0) {
            if (!hasa || r_cmp(p[j], qa) < 0) { qa = p[j]; hasa = 1; }
        }
    }
    int T1[MAXN], Ta[MAXN], F[MAXN];
    int nT1 = 0, nTa = 0, nF = 0;
    for (int j = 0; j < N; ++j) {
        if (has1 && r_cmp(u1[j], R1) == 0 && r_cmp(p[j], q1) == 0) T1[nT1++] = j;
        if (hasa && r_cmp(u1[j], a) == 0 && r_cmp(p[j], qa) == 0) Ta[nTa++] = j;
        if (r_cmp(p[j], R0) == 0) F[nF++] = j;
    }
    if (has1 && hasa && r_cmp(q1, R1) > 0 && r_cmp(qa, R1) >= 0 &&
        r_cmp(qa, r_mul(a, q1)) == 0 && r_cmp(r_inv(q1), V1) == 0) {
        int P[MAXN], nP = 0, p_idx[MAXN];
        for (int j = 0; j < N; ++j) p_idx[j] = -1;
        for (int j = 0; j < N; ++j) {
            if (r_cmp(p[j], R0) > 0) {
                p_idx[j] = 1 + M + 1 + nP;
                P[nP++] = j;
            }
        }
        int V = 2 + M + 1 + nP;
        int SRC = 0, SNK = V - 1;
        Graph g;
        g_init(&g, V);
        Rat tot_e = R0;
        for (int i = 0; i < M; ++i) {
            if (S_list[i].len == 0) continue;
            Rat mi = p[S_list[i].items[0]];
            for (int k = 1; k < S_list[i].len; ++k) {
                if (r_cmp(p[S_list[i].items[k]], mi) < 0) mi = p[S_list[i].items[k]];
            }
            if (r_cmp(mi, R0) == 0) continue;
            Rat ei = (r_cmp(mi, R1) <= 0) ? mi : R1;
            g_add(&g, SRC, 1 + i, ei);
            for (int k = 0; k < S_list[i].len; ++k) {
                int j = S_list[i].items[k];
                if (r_cmp(p[j], mi) == 0) g_add(&g, 1 + i, p_idx[j], ei);
            }
            tot_e = r_add(tot_e, ei);
        }
        g_add(&g, SRC, 1 + M, R1);
        for (int k = 0; k < nT1; ++k) g_add(&g, 1 + M, p_idx[T1[k]], R1);
        for (int k = 0; k < nTa; ++k) g_add(&g, 1 + M, p_idx[Ta[k]], R1);
        tot_e = r_add(tot_e, R1);
        Rat req_e = R0;
        for (int k = 0; k < nP; ++k) {
            g_add(&g, p_idx[P[k]], SNK, p[P[k]]);
            req_e = r_add(req_e, p[P[k]]);
        }
        if (r_cmp(tot_e, req_e) == 0) {
            Rat fl = max_flow(&g, SRC, SNK);
            if (r_cmp(fl, req_e) == 0) {
                int zb[MAXN], nzb = 0;
                for (int i = 0; i < M; ++i) {
                    if (S_list[i].len == 0) continue;
                    Rat mi = p[S_list[i].items[0]];
                    for (int k = 1; k < S_list[i].len; ++k) {
                        if (r_cmp(p[S_list[i].items[k]], mi) < 0) mi = p[S_list[i].items[k]];
                    }
                    if (r_cmp(mi, R0) == 0) zb[nzb++] = i;
                }
                if (nzb == 0) return 1;
                Graph g2;
                int V2 = 2 + nzb + nF;
                g_init(&g2, V2);
                int f_idx[MAXN];
                for (int j = 0; j < N; ++j) f_idx[j] = -1;
                for (int k = 0; k < nF; ++k) f_idx[F[k]] = 1 + nzb + k;
                for (int idx = 0; idx < nzb; ++idx) {
                    int bi = zb[idx];
                    g_add(&g2, 0, 1 + idx, R1);
                    for (int k = 0; k < S_list[bi].len; ++k) {
                        int j = S_list[bi].items[k];
                        if (f_idx[j] != -1) g_add(&g2, 1 + idx, f_idx[j], R1);
                    }
                }
                for (int k = 0; k < nF; ++k) g_add(&g2, f_idx[F[k]], V2 - 1, R1);
                Rat fl2 = max_flow(&g2, 0, V2 - 1);
                if (r_cmp(fl2, r_make(nzb, 1)) == 0) return 1;
            }
        }
    }
    Rat cy1[8], cya[8];
    int nc = 0;
    if (has1 && r_cmp(q1, R1) <= 0 && r_cmp(R1, V1) == 0) { cy1[nc] = R1; cya[nc] = R0; nc++; }
    if (hasa && r_cmp(qa, R1) <= 0 && r_cmp(a, V1) == 0)  { cy1[nc] = R0; cya[nc] = R1; nc++; }
    if (has1 && r_cmp(q1, R1) > 0 && r_cmp(r_inv(q1), V1) == 0) { cy1[nc] = r_inv(q1); cya[nc] = R0; nc++; }
    if (hasa && r_cmp(qa, R1) > 0 && r_cmp(r_div(a, qa), V1) == 0) { cy1[nc] = R0; cya[nc] = r_inv(qa); nc++; }
    if (has1 && hasa && r_cmp(q1, R1) > 0 && r_cmp(qa, R1) < 0) {
        Rat t1 = r_div(r_sub(R1, qa), r_sub(q1, qa));
        Rat val = r_add(t1, r_mul(r_sub(R1, t1), a));
        if (r_cmp(val, V1) == 0) { cy1[nc] = t1; cya[nc] = r_sub(R1, t1); nc++; }
    }
    for (int idx = 0; idx < nc; ++idx) {
        if (test_fixed_k1(N, M, S_list, p, T1, nT1, Ta, nTa, F, nF, cy1[idx], cya[idx])) return 1;
    }
    return 0;
}

static Rat deficit_k1(int N, int M, const Rat *u1, const IntSet *S_list, Rat a, Rat q1_v, Rat *p_out) {
    Rat aq1_v = r_mul(a, q1_v);
    Rat L[MAXN];
    for (int j = 0; j < N; ++j) {
        if (r_cmp(u1[j], R1) == 0) L[j] = q1_v;
        else if (r_cmp(u1[j], a) == 0) L[j] = aq1_v;
        else L[j] = R0;
    }
    compute_p_min(N, M, S_list, L, p_out);
    Rat val_P = R0;
    for (int j = 0; j < N; ++j) {
        if (r_cmp(p_out[j], R0) > 0) val_P = r_add(val_P, p_out[j]);
    }
    Rat exp_B2 = R0;
    for (int i = 0; i < M; ++i) {
        if (S_list[i].len == 0) continue;
        Rat mi = p_out[S_list[i].items[0]];
        for (int k = 1; k < S_list[i].len; ++k) {
            if (r_cmp(p_out[S_list[i].items[k]], mi) < 0) mi = p_out[S_list[i].items[k]];
        }
        if (r_cmp(mi, R0) > 0) {
            Rat ei = (r_cmp(mi, R1) <= 0) ? mi : R1;
            exp_B2 = r_add(exp_B2, ei);
        }
    }
    return r_sub(val_P, exp_B2);
}

static int solve_k1_exact(int N, int M, const Rat *u1, const IntSet *S_list, Rat a, Rat *p_sol) {
    IntSet G1, Ga;
    G1.len = 0; Ga.len = 0;
    for (int j = 0; j < N; ++j) {
        if (r_cmp(u1[j], R1) == 0) G1.items[G1.len++] = j;
        else if (r_cmp(u1[j], a) == 0) Ga.items[Ga.len++] = j;
    }
    IntSet ext_S[MAXN + 1];
    Rat Lz[MAXN];
    for (int j = 0; j < N; ++j) Lz[j] = R0;
    if (G1.len > 0) {
        ext_S[0] = G1;
        for (int i = 0; i < M; ++i) ext_S[1 + i] = S_list[i];
        compute_p_min(N, M + 1, ext_S, Lz, p_sol);
        normalize_p(N, p_sol);
        if (check_exact_k1(N, M, u1, S_list, a, p_sol)) return 1;
        Rat q1 = p_sol[G1.items[0]];
        for (int k = 1; k < G1.len; ++k) {
            if (r_cmp(p_sol[G1.items[k]], q1) < 0) q1 = p_sol[G1.items[k]];
        }
        if (r_cmp(q1, R1) > 0 && Ga.len > 0) {
            Rat aq1 = r_mul(a, q1);
            Rat L1b[MAXN];
            for (int j = 0; j < N; ++j) L1b[j] = (r_cmp(u1[j], a) == 0) ? aq1 : R0;
            compute_p_min(N, M + 1, ext_S, L1b, p_sol);
            normalize_p(N, p_sol);
            if (check_exact_k1(N, M, u1, S_list, a, p_sol)) return 2;
        }
    }
    if (Ga.len > 0) {
        ext_S[0] = Ga;
        for (int i = 0; i < M; ++i) ext_S[1 + i] = S_list[i];
        compute_p_min(N, M + 1, ext_S, Lz, p_sol);
        normalize_p(N, p_sol);
        if (check_exact_k1(N, M, u1, S_list, a, p_sol)) return 3;
        Rat L3[MAXN];
        for (int j = 0; j < N; ++j) L3[j] = (r_cmp(u1[j], a) == 0) ? R1 : R0;
        compute_p_min(N, M, S_list, L3, p_sol);
        normalize_p(N, p_sol);
        if (check_exact_k1(N, M, u1, S_list, a, p_sol)) return 4;
    }
    if (G1.len > 0 && Ga.len > 0) {
        Rat lo = R1;
        Rat hi = r_make(N + 2, 1);
        Rat ptmp[MAXN];
        for (int it = 0; it < 36; ++it) {
            Rat mid = r_div(r_add(lo, hi), r_make(2, 1));
            Rat dm = deficit_k1(N, M, u1, S_list, a, mid, p_sol);
            if (r_cmp(dm, R1) == 0) {
                normalize_p(N, p_sol);
                if (check_exact_k1(N, M, u1, S_list, a, p_sol)) return 5;
            }
            if (r_cmp(dm, R1) < 0) lo = mid; else hi = mid;
            Rat dl = deficit_k1(N, M, u1, S_list, a, lo, ptmp);
            Rat dh = deficit_k1(N, M, u1, S_list, a, hi, ptmp);
            if (r_cmp(dh, dl) > 0) {
                Rat qc = r_add(lo, r_div(r_mul(r_sub(R1, dl), r_sub(hi, lo)), r_sub(dh, dl)));
                Rat dc = deficit_k1(N, M, u1, S_list, a, qc, p_sol);
                if (r_cmp(dc, R1) == 0) {
                    normalize_p(N, p_sol);
                    if (check_exact_k1(N, M, u1, S_list, a, p_sol)) return 5;
                }
            }
        }
    }
    return 0;
}

static int verify_eps_eq(int N, Rat U_mat[MAXN][MAXN], const Rat *p,
                         Rat X[MAXN][MAXN], Rat eps) {
    Rat mn = p[0];
    for (int j = 0; j < N; ++j) {
        if (r_cmp(p[j], R0) < 0) return 0;
        if (r_cmp(p[j], mn) < 0) mn = p[j];
    }
    if (r_cmp(mn, R0) != 0) return 0;
    for (int i = 0; i < N; ++i) {
        Rat rs = R0;
        for (int j = 0; j < N; ++j) {
            if (r_cmp(X[i][j], R0) < 0) return 0;
            rs = r_add(rs, X[i][j]);
        }
        if (r_cmp(rs, R1) != 0) return 0;
    }
    for (int j = 0; j < N; ++j) {
        Rat cs = R0;
        for (int i = 0; i < N; ++i) cs = r_add(cs, X[i][j]);
        if (r_cmp(cs, R1) != 0) return 0;
    }
    Rat lim_e = r_add(R1, eps);
    for (int i = 0; i < N; ++i) {
        Rat cost = R0, util = R0;
        for (int j = 0; j < N; ++j) {
            cost = r_add(cost, r_mul(p[j], X[i][j]));
            util = r_add(util, r_mul(U_mat[i][j], X[i][j]));
        }
        if (r_cmp(cost, lim_e) > 0) return 0;
        Rat Vi = R0;
        for (int j = 0; j < N; ++j) {
            if (r_cmp(p[j], R1) <= 0 && r_cmp(U_mat[i][j], Vi) > 0) Vi = U_mat[i][j];
        }
        for (int j1 = 0; j1 < N; ++j1) {
            if (r_cmp(p[j1], R1) < 0) {
                for (int j2 = 0; j2 < N; ++j2) {
                    if (r_cmp(p[j2], R1) > 0) {
                        Rat t2 = r_div(r_sub(R1, p[j1]), r_sub(p[j2], p[j1]));
                        Rat val = r_add(r_mul(t2, U_mat[i][j2]), r_mul(r_sub(R1, t2), U_mat[i][j1]));
                        if (r_cmp(val, Vi) > 0) Vi = val;
                    }
                }
            }
        }
        if (r_cmp(util, r_sub(Vi, eps)) < 0) return 0;
    }
    return 1;
}

static uint32_t lcg_next(uint32_t s) {
    return (uint32_t)((1103515245ULL * (uint64_t)s + 12345ULL) & 0x7FFFFFFFULL);
}

static uint64_t fnv1a_update(uint64_t h, int64_t val) {
    uint64_t u = (uint64_t)val;
    uint64_t prime = 1099511628211ULL;
    for (int sh = 0; sh < 64; sh += 8) {
        h = (h ^ ((u >> sh) & 0xFFULL)) * prime;
    }
    return h;
}

static int64_t cubic_hom(int64_t p_v, int64_t q_v) {
    return 5 * p_v * p_v * p_v - 9 * p_v * p_v * q_v + 7 * p_v * q_v * q_v - 2 * q_v * q_v * q_v;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else return 2;
    }

    int passed = 0;
    int total = 60;
    uint64_t fnv = 14695981039346656037ULL;
    uint32_t rng = 20261224U;

    /* GROUP 1 [1..12]: Exact Submodular Oracle p^min(L) & Topkis Stability */
    for (int t = 0; t < 12; ++t) {
        rng = lcg_next(rng);
        int N = 4 + (int)(rng % 3U);
        int M = N - 1;
        IntSet S_list[MAXN];
        for (int i = 0; i < M; ++i) {
            S_list[i].len = 0;
            for (int j = 0; j < N; ++j) {
                rng = lcg_next(rng);
                if ((rng % 5U) < 2U) S_list[i].items[S_list[i].len++] = j;
            }
            if (S_list[i].len == 0) {
                rng = lcg_next(rng);
                S_list[i].items[S_list[i].len++] = (int)(rng % (uint32_t)N);
            }
        }
        Rat L[MAXN], L_add[MAXN], L_mul[MAXN];
        Rat delta = r_make(1, 4);
        Rat scale_m = r_make(5, 4);
        for (int j = 0; j < N; ++j) {
            rng = lcg_next(rng);
            L[j] = r_make((int64_t)(rng % 9U), 4);
            L_add[j] = r_add(L[j], delta);
            L_mul[j] = r_mul(scale_m, L[j]);
        }
        Rat p_base[MAXN], p_add[MAXN], p_mul[MAXN];
        compute_p_min(N, M, S_list, L, p_base);
        compute_p_min(N, M, S_list, L_add, p_add);
        compute_p_min(N, M, S_list, L_mul, p_mul);
        int ok = 1;
        for (int j = 0; j < N; ++j) {
            if (r_cmp(p_base[j], L[j]) < 0) ok = 0;
            if (r_cmp(p_base[j], p_add[j]) > 0) ok = 0;
            Rat add_bound = r_add(p_base[j], delta);
            if (neg_mode == 1 && t == 0 && j == 0) {
                add_bound = r_sub(p_add[j], r_make(1, 100));
            }
            if (r_cmp(p_add[j], add_bound) > 0) ok = 0;
            if (r_cmp(p_mul[j], r_mul(scale_m, p_base[j])) > 0) ok = 0;
        }
        if (ok) passed++;
        fnv = fnv1a_update(fnv, ok);
        for (int j = 0; j < N; ++j) {
            fnv = fnv1a_update(fnv, p_base[j].n);
            fnv = fnv1a_update(fnv, p_base[j].d);
        }
    }

    /* GROUP 2 [13..32]: Theorem 2 (k = 1) Exact Rational 4-Branch Solver */
    Rat a_pool[5];
    a_pool[0] = r_make(1, 2); a_pool[1] = r_make(1, 3);
    a_pool[2] = r_make(2, 3); a_pool[3] = r_make(3, 4); a_pool[4] = r_make(1, 5);

    for (int idx = 0; idx < 20; ++idx) {
        int N = 0;
        Rat a_val = R0;
        Rat u1[MAXN];
        IntSet S_list[MAXN];
        if (idx == 0) {
            N = 3; a_val = r_make(3, 4);
            u1[0] = R1; u1[1] = a_val; u1[2] = R0;
            S_list[0].len = 1; S_list[0].items[0] = 0;
            S_list[1].len = 1; S_list[1].items[0] = 0;
        } else if (idx == 1) {
            N = 4; a_val = r_make(1, 3);
            u1[0] = R0; u1[1] = R0; u1[2] = R1; u1[3] = a_val;
            S_list[0].len = 1; S_list[0].items[0] = 2;
            S_list[1].len = 1; S_list[1].items[0] = 3;
            S_list[2].len = 1; S_list[2].items[0] = 1;
        } else if (idx == 2) {
            N = 4; a_val = r_make(1, 2);
            u1[0] = R1; u1[1] = a_val; u1[2] = R0; u1[3] = R0;
            S_list[0].len = 1; S_list[0].items[0] = 0;
            S_list[1].len = 1; S_list[1].items[0] = 0;
            S_list[2].len = 1; S_list[2].items[0] = 1;
        } else if (idx == 3) {
            N = 5; a_val = r_make(2, 3);
            u1[0] = R1; u1[1] = a_val; u1[2] = R0; u1[3] = R0; u1[4] = R0;
            S_list[0].len = 1; S_list[0].items[0] = 0;
            S_list[1].len = 1; S_list[1].items[0] = 0;
            S_list[2].len = 1; S_list[2].items[0] = 1;
            S_list[3].len = 1; S_list[3].items[0] = 1;
        } else {
            rng = lcg_next(rng);
            N = 4 + (int)(rng % 3U);
            rng = lcg_next(rng);
            a_val = a_pool[rng % 5U];
            u1[0] = R0; u1[1] = a_val; u1[2] = R1;
            for (int j = 3; j < N; ++j) {
                rng = lcg_next(rng);
                uint32_t c = rng % 3U;
                u1[j] = (c == 0U) ? R0 : ((c == 1U) ? a_val : R1);
            }
            for (int i = 0; i < N - 1; ++i) {
                S_list[i].len = 0;
                for (int j = 0; j < N; ++j) {
                    rng = lcg_next(rng);
                    if ((rng % 5U) < 2U) S_list[i].items[S_list[i].len++] = j;
                }
            }
        }
        Rat p_sol[MAXN];
        int branch = solve_k1_exact(N, N - 1, u1, S_list, a_val, p_sol);
        int ok = (branch > 0) ? 1 : 0;
        if (neg_mode == 2 && idx == 1) {
            Rat p_bad[MAXN];
            for (int j = 0; j < N; ++j) p_bad[j] = p_sol[j];
            p_bad[3] = r_make(1, 3);
            ok = check_exact_k1(N, N - 1, u1, S_list, a_val, p_bad);
        }
        if (ok) passed++;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, branch);
        for (int j = 0; j < N; ++j) {
            fnv = fnv1a_update(fnv, p_sol[j].n);
            fnv = fnv1a_update(fnv, p_sol[j].d);
        }
    }

    /* GROUP 3 [33..48]: Theorem 1 General Fixed-k Certified eps-Equilibrium */
    Rat U_k2_5[MAXN][MAXN];
    for (int i = 0; i < 5; ++i)
        for (int j = 0; j < 5; ++j) U_k2_5[i][j] = R0;
    U_k2_5[0][0] = R1; U_k2_5[0][3] = r_make(1, 2);
    U_k2_5[1][1] = R1; U_k2_5[1][2] = R1; U_k2_5[1][3] = r_make(1, 2);
    U_k2_5[2][0] = R1;
    U_k2_5[3][1] = R1; U_k2_5[3][2] = R1;
    U_k2_5[4][1] = R1; U_k2_5[4][2] = R1;
    IntSet S_k2_5[3];
    S_k2_5[0].len = 1; S_k2_5[0].items[0] = 0;
    S_k2_5[1].len = 2; S_k2_5[1].items[0] = 1; S_k2_5[1].items[1] = 2;
    S_k2_5[2].len = 2; S_k2_5[2].items[0] = 1; S_k2_5[2].items[1] = 2;

    int64_t th_num[4] = {4, 19, 23, 157};
    int64_t th_den[4] = {7, 33, 40, 273};
    int64_t eps_den[4] = {10, 20, 50, 100};
    for (int idx = 0; idx < 4; ++idx) {
        Rat th = r_make(th_num[idx], th_den[idx]);
        Rat eps_v = r_make(1, eps_den[idx]);
        Rat p1_t = r_inv(th);
        Rat p2_t = r_div(r_make(2, 1), r_sub(r_make(2, 1), th));
        Rat q_t = r_div(r_sub(R1, r_mul(r_sub(R1, th), p1_t)), th);
        Rat L_t[MAXN];
        L_t[0] = p1_t; L_t[1] = p2_t; L_t[2] = p2_t; L_t[3] = q_t; L_t[4] = R0;
        Rat p_hat[MAXN];
        compute_p_min(5, 3, S_k2_5, L_t, p_hat);
        normalize_p(5, p_hat);
        Rat half_th = r_div(th, r_make(2, 1));
        Rat one_m_th = r_sub(R1, th);
        Rat one_m_hth = r_sub(R1, half_th);
        Rat X_k2[MAXN][MAXN];
        for (int i = 0; i < 5; ++i)
            for (int j = 0; j < 5; ++j) X_k2[i][j] = R0;
        X_k2[0][0] = one_m_th; X_k2[0][3] = th;
        X_k2[1][1] = half_th;  X_k2[1][2] = half_th; X_k2[1][3] = one_m_th;
        X_k2[2][0] = th;       X_k2[2][4] = one_m_th;
        X_k2[3][1] = one_m_hth; X_k2[3][4] = half_th;
        X_k2[4][2] = one_m_hth; X_k2[4][4] = half_th;
        int ok = verify_eps_eq(5, U_k2_5, p_hat, X_k2, eps_v);
        if (ok) passed++;
        fnv = fnv1a_update(fnv, ok);
        for (int j = 0; j < 5; ++j) {
            fnv = fnv1a_update(fnv, p_hat[j].n);
            fnv = fnv1a_update(fnv, p_hat[j].d);
        }
    }

    Rat deltas[3];
    deltas[0] = r_make(1, 10); deltas[1] = r_make(1, 20); deltas[2] = r_make(1, 40);
    for (int idx = 0; idx < 12; ++idx) {
        Rat delta = deltas[idx % 3];
        Rat eps_v = r_mul(r_make(2, 1), delta);
        Rat a_v = a_pool[idx % 4];
        Rat U_m[MAXN][MAXN];
        for (int i = 0; i < 5; ++i)
            for (int j = 0; j < 5; ++j) U_m[i][j] = U_k2_5[i][j];
        U_m[0][3] = a_v; U_m[1][3] = a_v;
        Rat X0[MAXN][MAXN];
        for (int i = 0; i < 5; ++i)
            for (int j = 0; j < 5; ++j) X0[i][j] = R0;
        X0[0][0] = r_make(1, 2); X0[0][3] = r_make(1, 2);
        X0[1][1] = r_make(1, 3); X0[1][2] = r_make(1, 3); X0[1][3] = r_make(1, 3);
        X0[2][0] = r_make(1, 2); X0[2][4] = r_make(1, 2);
        X0[3][1] = r_make(2, 3); X0[3][3] = r_make(1, 6); X0[3][4] = r_make(1, 6);
        X0[4][2] = r_make(2, 3); X0[4][4] = r_make(1, 3);
        Rat one_p_d = r_add(R1, delta);
        Rat snap_q0 = (idx % 2 == 1) ? r_div(delta, r_make(2, 1)) : R0;
        Rat L_tilde[MAXN];
        L_tilde[0] = r_mul(one_p_d, r_make(2, 1));
        L_tilde[1] = r_mul(one_p_d, r_make(3, 2));
        L_tilde[2] = r_mul(one_p_d, r_make(3, 2));
        L_tilde[3] = snap_q0;
        L_tilde[4] = R0;
        Rat p_bar[MAXN];
        compute_p_min(5, 3, S_k2_5, L_tilde, p_bar);
        normalize_p(5, p_bar);
        int ok = verify_eps_eq(5, U_m, p_bar, X0, eps_v);
        if (ok) passed++;
        fnv = fnv1a_update(fnv, ok);
        for (int j = 0; j < 5; ++j) {
            fnv = fnv1a_update(fnv, p_bar[j].n);
            fnv = fnv1a_update(fnv, p_bar[j].d);
        }
    }

    /* GROUP 4 [49..60]: Algebraic Identities, Grid Bound, 4x4 B1b & Cubic Cert */
    int64_t col_S[4]  = {10, 12, 6, 8};
    int64_t col_a[4]  = {3, 5, 2, 7};
    int64_t col_q1[4] = {20, 25, 15, 16};
    int64_t col_qa[4] = {6, 11, 5, 14};
    for (int i = 0; i < 4; ++i) {
        int64_t S_v = col_S[i], a_v = col_a[i], q1_v = col_q1[i], qa_v = col_qa[i];
        int64_t lhs = ((S_v - qa_v) * S_v + a_v * (q1_v - S_v)) * q1_v - S_v * S_v * (q1_v - qa_v);
        int64_t rhs = (q1_v - S_v) * (a_v * q1_v - S_v * qa_v);
        int ok = (lhs == rhs) ? 1 : 0;
        if (ok) passed++;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, lhs);
    }

    int64_t g_N[4] = {5, 10, 10, 20};
    int64_t g_ie[4] = {10, 10, 20, 20};
    int64_t g_T[4] = {94, 109, 244, 272};
    for (int i = 0; i < 4; ++i) {
        int64_t N_v = g_N[i], inv_eps = g_ie[i], T_v = g_T[i];
        int64_t m_v = 2 * inv_eps;
        int R_blk = (N_v == 5) ? 6 : ((inv_eps == 10) ? 7 : ((N_v == 10) ? 8 : 9));
        int64_t rn = 1, rd = 1;
        for (int b = 0; b < R_blk; ++b) {
            rn *= (5 * m_v - 1);
            rd *= (2 * m_v);
            int64_t g = igcd64(rn, rd);
            rn /= g;
            rd /= g;
            rn = (rn * 100) / rd;
            rd = 100;
        }
        int64_t target = 2 * N_v * inv_eps;
        int ok = (rn >= target * rd && T_v <= R_blk * m_v) ? 1 : 0;
        if (ok) passed++;
        fnv = fnv1a_update(fnv, ok);
        fnv = fnv1a_update(fnv, rn);
    }

    Rat p4[4];
    p4[0] = R0; p4[1] = R0; p4[2] = r_make(2, 1); p4[3] = r_make(2, 3);
    Rat u4[4];
    u4[0] = R0; u4[1] = R0; u4[2] = R1; u4[3] = r_make(1, 3);
    Rat V1_4 = opt_val_3(4, p4, u4, r_make(1, 3));
    int ok57 = (r_cmp(V1_4, r_make(1, 2)) == 0) ? 1 : 0;
    if (ok57) passed++;
    fnv = fnv1a_update(fnv, ok57);
    fnv = fnv1a_update(fnv, V1_4.n);
    fnv = fnv1a_update(fnv, V1_4.d);

    int64_t c_lo = cubic_hom(575, 1000);
    int64_t c_hi = cubic_hom(576, 1000);
    int ok58 = (c_lo < 0 && c_hi > 0) ? 1 : 0;
    if (ok58) passed++;
    fnv = fnv1a_update(fnv, ok58);
    fnv = fnv1a_update(fnv, c_lo);
    fnv = fnv1a_update(fnv, c_hi);

    int64_t rr_p[8] = {1, -1, 2, -2, 1, -1, 2, -2};
    int64_t rr_q[8] = {1,  1, 1,  1, 5,  5, 5,  5};
    int ok59 = 1;
    for (int i = 0; i < 8; ++i) {
        int64_t cv = cubic_hom(rr_p[i], rr_q[i]);
        if (neg_mode == 3 && rr_p[i] == 2 && rr_q[i] == 5) cv = 0;
        if (cv == 0) ok59 = 0;
        fnv = fnv1a_update(fnv, cv);
    }
    if (ok59) passed++;
    fnv = fnv1a_update(fnv, ok59);

    int64_t dQ[10] = {20, 20, 20, 50, 100, 10, 10, 10, 40, 80};
    int64_t dD[10] = {1, 1, 2, 3, 5, 1, 1, 1, 2, 4};
    int64_t dU[10] = {20, 15, 19, 47, 99, 10, 5, 0, 33, 79};
    int ok60 = 1;
    for (int i = 0; i < 10; ++i) {
        if ((dU[i] - dD[i]) * (dQ[i] + dD[i]) > dU[i] * dQ[i]) ok60 = 0;
    }
    if (ok60) passed++;
    fnv = fnv1a_update(fnv, ok60);

    printf("VAZIRANI_2610_35848_HZ_FEW_THREE_VALUED_VERIFIER\n");
    printf("CHECKS_PASSED=%d/%d\n", passed, total);
    printf("FNV1A_64=%016llx\n", (unsigned long long)fnv);
    if (passed != total) {
        printf("STATUS=FAIL\n");
        return 1;
    }
    printf("STATUS=PASS_ALL\n");
    return 0;
}
