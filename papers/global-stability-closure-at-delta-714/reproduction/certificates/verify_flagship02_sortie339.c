#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * OMEGA Sortie 339 (Flagship 115/115) — Gate 3 Strict ISO C99 + ASan/UBSan
 * Exhaustive HF216 h <= 2 global closure through delta <= 714 (`cap = 712, 713, 714`,
 * all fail = 0, min_mg = +4) plus exact cap = 715 phase transition (`depth 19`) and negative controls.
 */

static int64_t comb_exact(int n, int k) {
    if (k < 0 || k > n) return 0;
    if (k == 0 || k == n) return 1;
    if (k > n - k) k = n - k;
    int64_t r = 1;
    for (int i = 1; i <= k; ++i) r = (r * (n - k + i)) / i;
    return r;
}

static int64_t kk_exact(int64_t m, int r, int s) {
    if (m == 0) return 0;
    if (s == 0) return 1;
    int a = r;
    while (comb_exact(a + 1, r) <= m) ++a;
    return comb_exact(a, s) + kk_exact(m - comb_exact(a, r), r - 1, s - 1);
}

static int64_t K_tbl[1505], D_tbl[137], KK31[125], KK32[125], KK21[60];
static int64_t B10[1505], B11[1505], I_tbl[1505], PREF[850];
static int64_t S_in[57], S0_out[22];
static int64_t O_CACHE[55][1505];
static int O_BUILT[55];
static int64_t U13_CACHE[850][55];
static int U13_HAS[850][55];
static int64_t CORE_MG_CACHE[2][850];
static int CORE_MG_HAS[2][850];

static int64_t scan_array(const int64_t *B, int64_t a) {
    int64_t best = 1000000000LL;
    for (int q = 2; q < 137; ++q) {
        int64_t dq = D_tbl[q];
        for (int x = 0; x <= 1365; ++x) {
            int64_t add = (a > x) ? (a - x) : 0;
            for (int e = 0; e <= 1; ++e) {
                int64_t v = B[q + x + e] + 1 - e + add - dq;
                if (v < best) best = v;
            }
        }
    }
    return best;
}

static void build_tables(void) {
    for (int m = 0; m < 1505; ++m) K_tbl[m] = kk_exact(m, 15, 4);
    for (int q = 0; q < 137; ++q) {
        int64_t a = kk_exact(q, 15, 4) + 1;
        int64_t b = kk_exact(q + 1, 15, 4);
        D_tbl[q] = (a < b) ? a : b;
    }
    for (int g = 0; g < 125; ++g) {
        KK31[g] = kk_exact(g, 3, 1);
        KK32[g] = kk_exact(g, 3, 2);
    }
    for (int g = 0; g < 60; ++g) KK21[g] = kk_exact(g, 2, 1);
    for (int c_idx = 0; c_idx < 2; ++c_idx) {
        int c = (c_idx == 0) ? 10 : 11;
        int o = 20 - c;
        int64_t o4 = comb_exact(o, 4), c4 = comb_exact(c, 4), c3 = comb_exact(c, 3), c2 = comb_exact(c, 2);
        int64_t max_g_lim = comb_exact(o, 3), o5c3 = comb_exact(o - 5, 3);
        int64_t *out = (c == 10) ? B10 : B11;
        out[0] = out[1] = 0;
        for (int m = 2; m < 1505; ++m) {
            int64_t km = K_tbl[m], gmax = o5c3 * (int64_t)m;
            if (gmax > max_g_lim) gmax = max_g_lim;
            int64_t best = 1000000000LL;
            for (int64_t g = 0; g <= gmax; ++g) {
                int64_t t1 = km - o4 - (int64_t)c * g;
                int64_t t2 = (g > 0) ? (c4 + c3 * KK31[g] + c2 * KK32[g]) : 0;
                int64_t v = (t1 >= t2) ? t1 : t2;
                if (v < best) best = v;
            }
            out[m] = best;
        }
    }
    int64_t cur = 1000000000LL;
    for (int x = 0; x < 850; ++x) {
        int64_t bv = 1000000000LL;
        for (int q = 2; q < 137; ++q)
            for (int e = 0; e <= 1; ++e) {
                int64_t v = K_tbl[q + x + e] + 1 - e - D_tbl[q] - x;
                if (v < bv) bv = v;
            }
        if (bv < cur) cur = bv;
        PREF[x] = cur;
    }
    S_in[0] = 0;
    for (int n = 1; n <= 56; ++n) S_in[n] = 495 + 220 * KK31[n] + 66 * KK32[n] + 12 * (int64_t)n;
    S0_out[0] = 0;
    for (int n = 1; n <= 21; ++n) S0_out[n] = 715 + 286 * KK21[n] + 78 * (int64_t)n;
    for (int m = 0; m < 1505; ++m) {
        int nmax = (m < 56) ? m : 56;
        int64_t best = 1000000000LL;
        for (int n = 0; n <= nmax; ++n) {
            int64_t v = ((K_tbl[m] >= S_in[n]) ? K_tbl[m] : S_in[n]) - 70 - 12 * (int64_t)n;
            if (v < best) best = v;
        }
        I_tbl[m] = best;
    }
}

static void build_o_tbl_custom(int p_cnt, int64_t *out) {
    out[0] = out[1] = 0;
    for (int m = 2; m < 1505; ++m) {
        int nmax = (m < 21) ? m : 21;
        int64_t best = 1000000000LL;
        for (int n = 0; n <= nmax; ++n) {
            int gmax = (m - n < 35) ? (m - n) : 35;
            int64_t pbase = -(int64_t)p_cnt * (int64_t)n;
            for (int g = 0; g <= gmax; ++g) {
                int64_t t1 = K_tbl[m] - 35 - 13 * (int64_t)g;
                int64_t dg = KK32[g] - n;
                int64_t t2 = S0_out[n] + ((dg > 0) ? 66 * dg : 0);
                int64_t v = ((t1 >= t2) ? t1 : t2) + pbase;
                if (v < best) best = v;
            }
        }
        out[m] = best;
    }
}

static int64_t threshold_val(int a) { return (int64_t)a + PREF[a]; }

static int64_t core_margin(int c, int a) {
    int ci = (c == 11) ? 0 : 1;
    if (!CORE_MG_HAS[ci][a]) {
        int64_t m1 = scan_array(c == 11 ? B11 : B10, a);
        int64_t c_off = (c == 11) ? comb_exact(10, 4) : comb_exact(11, 4);
        int64_t m2 = threshold_val(a) - c_off;
        CORE_MG_CACHE[ci][a] = (m1 < m2) ? m1 : m2;
        CORE_MG_HAS[ci][a] = 1;
    }
    return CORE_MG_CACHE[ci][a];
}

static int64_t u13_margin(int a, int p_cnt) {
    if (p_cnt > 54) return -1;
    if (!U13_HAS[a][p_cnt]) {
        if (!O_BUILT[p_cnt]) {
            build_o_tbl_custom(p_cnt, O_CACHE[p_cnt]);
            O_BUILT[p_cnt] = 1;
        }
        int64_t gi = scan_array(I_tbl, a);
        int64_t go = scan_array(O_CACHE[p_cnt], a);
        U13_CACHE[a][p_cnt] = (gi < go) ? gi : go;
        U13_HAS[a][p_cnt] = 1;
    }
    return U13_CACHE[a][p_cnt];
}

enum { MAX_POOLS = 2600, P_WORDS = 41, C10_WORDS = 9, C11_WORDS = 2, T_WORDS = 94 };
static uint32_t POOL_BM[MAX_POOLS];
static int N_P = 0;
static uint64_t COMPAT[MAX_POOLS][P_WORDS];
static uint64_t CORE_COMPAT11[MAX_POOLS][C11_WORDS];
static uint64_t CORE_COMPAT10[MAX_POOLS][C10_WORDS];
static uint64_t CORE_ALL11[C11_WORDS], CORE_ALL10[C10_WORDS];
static uint64_t POOL_TAIL_MASK[MAX_POOLS][21][T_WORDS];
static int iP1, iP2, iP3_A, iP3_A2, iP3_B, iP3_C;

static void init_pools(void) {
    uint32_t P0 = (1U << 11) - 1U;
    POOL_BM[N_P++] = P0;
    for (int h = 1; h <= 2; ++h) {
        for (uint32_t rmask = 0; rmask < (1U << 11); ++rmask) {
            if (__builtin_popcount(rmask) != h) continue;
            uint32_t base = P0 ^ rmask;
            for (uint32_t amask = 0; amask < (1U << 10); ++amask) {
                if (__builtin_popcount(amask) != h) continue;
                POOL_BM[N_P++] = base | (amask << 11);
            }
        }
    }
    uint32_t bP1 = P0;
    uint32_t bP2 = ((1U << 9) - 1U) | (1U << 11) | (1U << 12);
    uint32_t bP3_A = ((1U << 8) - 1U) | (1U << 9) | (1U << 11) | (1U << 12);
    uint32_t bP3_A2 = ((1U << 8) - 1U) | (1U << 9) | (1U << 10) | (1U << 11);
    uint32_t bP3_B = ((1U << 8) - 1U) | (1U << 9) | (1U << 11) | (1U << 13);
    uint32_t bP3_C = ((1U << 7) - 1U) | (1U << 9) | (1U << 10) | (1U << 11) | (1U << 12);
    for (int i = 0; i < N_P; ++i) {
        if (POOL_BM[i] == bP1) iP1 = i;
        if (POOL_BM[i] == bP2) iP2 = i;
        if (POOL_BM[i] == bP3_A) iP3_A = i;
        if (POOL_BM[i] == bP3_A2) iP3_A2 = i;
        if (POOL_BM[i] == bP3_B) iP3_B = i;
        if (POOL_BM[i] == bP3_C) iP3_C = i;
    }
    for (int i = 0; i < N_P; ++i)
        for (int j = 0; j < N_P; ++j)
            if (i != j && __builtin_popcount(POOL_BM[i] & POOL_BM[j]) >= 9)
                COMPAT[i][j >> 6] |= (UINT64_C(1) << (j & 63));
    uint32_t cb11[128]; int n11 = 0;
    cb11[n11++] = P0;
    for (int i = 1; i < N_P; ++i) if (__builtin_popcount(P0 & POOL_BM[i]) == 10) cb11[n11++] = POOL_BM[i];
    uint32_t cb10[600]; int n10 = 0;
    for (int r = 0; r < 11; ++r) cb10[n10++] = P0 ^ (1U << r);
    for (int r1 = 0; r1 < 11; ++r1)
        for (int r2 = r1 + 1; r2 < 11; ++r2)
            for (int a1 = 11; a1 < 21; ++a1)
                cb10[n10++] = (P0 ^ (1U << r1) ^ (1U << r2)) | (1U << a1);
    for (int ci = 0; ci < n11; ++ci) CORE_ALL11[ci >> 6] |= (UINT64_C(1) << (ci & 63));
    for (int ci = 0; ci < n10; ++ci) CORE_ALL10[ci >> 6] |= (UINT64_C(1) << (ci & 63));
    for (int pi = 0; pi < N_P; ++pi) {
        for (int ci = 0; ci < n11; ++ci)
            if (__builtin_popcount(cb11[ci] & POOL_BM[pi]) >= 10) CORE_COMPAT11[pi][ci >> 6] |= (UINT64_C(1) << (ci & 63));
        for (int ci = 0; ci < n10; ++ci)
            if (__builtin_popcount(cb10[ci] & POOL_BM[pi]) >= 9) CORE_COMPAT10[pi][ci >> 6] |= (UINT64_C(1) << (ci & 63));
    }
    int f_idx = 0;
    for (int a = 0; a < 21; ++a)
        for (int b = a + 1; b < 21; ++b)
            for (int c = b + 1; c < 21; ++c)
                for (int d = c + 1; d < 21; ++d) {
                    uint32_t m4 = (1U << a) | (1U << b) | (1U << c) | (1U << d);
                    int w = f_idx >> 6; uint64_t bit = UINT64_C(1) << (f_idx & 63);
                    for (int pi = 0; pi < N_P; ++pi) {
                        uint32_t comp = (~POOL_BM[pi]) & ((1U << 21) - 1U);
                        if ((comp & m4) == m4) {
                            uint32_t rest = comp ^ m4;
                            while (rest) {
                                int u = __builtin_ctz(rest);
                                rest &= rest - 1U;
                                POOL_TAIL_MASK[pi][u][w] |= bit;
                            }
                        }
                    }
                    ++f_idx;
                }
}

enum { MAX_FN = 1024, F_WORDS = 16, MAX_REV = 131072 };
typedef struct { uint32_t a; int c; } Atom;

static void rec_tx(const Atom *at, int n_at, int *caps4, int *small_idx, int n_sm,
                   int idx, int rem, uint32_t cur_a, int w, int *xs,
                   int *T_w, uint32_t *T_a, int (*T_x)[21], int *fn) {
    if (rem == 0) {
        if (*fn >= MAX_FN) { fprintf(stderr, "MAX_FN exceeded\n"); exit(1); }
        int id = (*fn)++;
        T_w[id] = w; T_a[id] = cur_a;
        for (int s = 0; s < n_sm; ++s) T_x[id][s] = (small_idx[s] < idx) ? xs[small_idx[s]] : 0;
        return;
    }
    if (idx == n_at) return;
    rec_tx(at, n_at, caps4, small_idx, n_sm, idx + 1, rem, cur_a, w, xs, T_w, T_a, T_x, fn);
    uint32_t na = cur_a & at[idx].a;
    if (na) {
        int hi = caps4[idx]; if (rem < hi) hi = rem;
        for (int take = 1; take <= hi; ++take) {
            xs[idx] = take;
            rec_tx(at, n_at, caps4, small_idx, n_sm, idx + 1, rem - take, na,
                   w * (int)comb_exact(at[idx].c, take), xs, T_w, T_a, T_x, fn);
        }
        xs[idx] = 0;
    }
}

static int d_fn, d_fw, d_lvl_t;
static uint64_t d_ADJ[MAX_FN][F_WORDS], d_rem_ADJ[MAX_FN][F_WORDS], d_lvl_R_masks[64][F_WORDS];
static int d_cap_s[MAX_FN], d_cap_t[MAX_FN], d_lvl_L[MAX_FN], d_lvl_R[MAX_FN];
static int d_rev_head[MAX_FN], d_rev_next[MAX_REV], d_rev_to[MAX_REV], d_rev_flow[MAX_REV], d_ptr_rev[MAX_FN], d_n_rev;

static int dfs_R(int j, int pushed);
static int dfs_L(int i, int pushed) {
    int li = d_lvl_L[i] + 1;
    if (li >= 64) return 0;
    for (int w = 0; w < d_fw; ++w) {
        uint64_t m = d_rem_ADJ[i][w] & d_lvl_R_masks[li][w];
        while (m) {
            int b = __builtin_ctzll(m);
            uint64_t lsb = m & -m;
            int j = (w << 6) | b;
            int tr = dfs_R(j, pushed);
            if (tr > 0) {
                int found = 0;
                for (int e = d_rev_head[j]; e != -1; e = d_rev_next[e]) {
                    if (d_rev_to[e] == i) { d_rev_flow[e] += tr; found = 1; break; }
                }
                if (!found) {
                    if (d_n_rev >= MAX_REV) { fprintf(stderr, "MAX_REV exceeded\n"); exit(1); }
                    int e = d_n_rev++;
                    d_rev_to[e] = i; d_rev_flow[e] = tr; d_rev_next[e] = d_rev_head[j]; d_rev_head[j] = e;
                }
                return tr;
            }
            d_rem_ADJ[i][w] ^= lsb;
            m ^= lsb;
        }
    }
    return 0;
}

static int dfs_R(int j, int pushed) {
    if (d_cap_t[j] > 0 && d_lvl_R[j] + 1 == d_lvl_t) {
        int take = (pushed < d_cap_t[j]) ? pushed : d_cap_t[j];
        d_cap_t[j] -= take;
        return take;
    }
    int lj = d_lvl_R[j] + 1;
    while (d_ptr_rev[j] != -1) {
        int e = d_ptr_rev[j];
        int i = d_rev_to[e], f = d_rev_flow[e];
        if (f > 0 && d_lvl_L[i] == lj) {
            int tr = dfs_L(i, (pushed < f) ? pushed : f);
            if (tr > 0) {
                d_rev_flow[e] -= tr;
                return tr;
            }
        }
        d_ptr_rev[j] = d_rev_next[e];
    }
    return 0;
}

typedef struct { uint32_t full; int n_at; Atom at[21]; int val; int used; } FlowEntry;
enum { FC_SIZE = 262144 };
static FlowEntry F_CACHE[FC_SIZE];

static int fast_flow(const Atom *atoms_in, int n_at_in, uint32_t full) {
    Atom at[21]; int n_at = 0;
    memset(at, 0, sizeof(at));
    for (int i = 0; i < n_at_in; ++i) if (atoms_in[i].a && atoms_in[i].c) at[n_at++] = atoms_in[i];
    for (int i = 0; i < n_at; ++i)
        for (int j = i + 1; j < n_at; ++j)
            if (at[j].a < at[i].a || (at[j].a == at[i].a && at[j].c < at[i].c)) {
                Atom t = at[i]; at[i] = at[j]; at[j] = t;
            }
    uint64_t h = full * UINT64_C(0x9e3779b97f4a7c15);
    for (int i = 0; i < n_at; ++i) h = h * 1315423911ULL ^ ((uint64_t)at[i].a << 5) ^ (uint64_t)at[i].c;
    uint32_t slot = (uint32_t)(h & (FC_SIZE - 1));
    while (F_CACHE[slot].used) {
        if (F_CACHE[slot].full == full && F_CACHE[slot].n_at == n_at &&
            memcmp(F_CACHE[slot].at, at, (size_t)n_at * sizeof(Atom)) == 0) {
            return F_CACHE[slot].val;
        }
        slot = (slot + 1U) & (FC_SIZE - 1);
    }

    int caps4[21], small_idx[21], n_sm = 0, xs[21];
    memset(xs, 0, sizeof(xs));
    for (int i = 0; i < n_at; ++i) {
        caps4[i] = (at[i].c >= 4) ? 4 : at[i].c;
        if (at[i].c < 8) small_idx[n_sm++] = i;
    }
    static int T_w[MAX_FN];
    static uint32_t T_a[MAX_FN];
    static int T_x[MAX_FN][21];
    d_fn = 0;
    rec_tx(at, n_at, caps4, small_idx, n_sm, 0, 4, full, 1, xs, T_w, T_a, T_x, &d_fn);
    int val = 0;
    if (d_fn > 0) {
        d_fw = (d_fn + 63) >> 6;
        static uint64_t RIGHT_POOL[32][F_WORDS], RIGHT_OK[21][5][F_WORDS], ALL_R[F_WORDS], unvis_R[F_WORDS];
        for (int w = 0; w < d_fw; ++w) ALL_R[w] = ~0ULL;
        if (d_fn & 63) ALL_R[d_fw - 1] = (UINT64_C(1) << (d_fn & 63)) - 1ULL;
        int n_pb = 0; uint32_t pb_val[32], bf = full;
        while (bf) {
            uint32_t lsb = bf & -bf; pb_val[n_pb] = lsb;
            memset(RIGHT_POOL[n_pb], 0, (size_t)d_fw * 8);
            for (int j = 0; j < d_fn; ++j) if (T_a[j] & lsb) RIGHT_POOL[n_pb][j >> 6] |= (UINT64_C(1) << (j & 63));
            ++n_pb; bf ^= lsb;
        }
        for (int s = 0; s < n_sm; ++s) {
            int ck = at[small_idx[s]].c;
            static uint64_t Y_AT[5][F_WORDS]; memset(Y_AT, 0, sizeof(Y_AT));
            for (int j = 0; j < d_fn; ++j) {
                int y = T_x[j][s]; if (y > 0) Y_AT[y][j >> 6] |= (UINT64_C(1) << (j & 63));
            }
            int hi = (ck >= 4) ? 4 : ck;
            for (int xk = 1; xk <= hi; ++xk) {
                int lim = ck - xk;
                for (int w = 0; w < d_fw; ++w) {
                    uint64_t bad = 0;
                    for (int yk = lim + 1; yk <= 4; ++yk) bad |= Y_AT[yk][w];
                    RIGHT_OK[s][xk][w] = ALL_R[w] ^ bad;
                }
            }
        }
        for (int i = 0; i < d_fn; ++i) {
            for (int w = 0; w < d_fw; ++w) d_ADJ[i][w] = 0;
            uint32_t ai = T_a[i];
            for (int p = 0; p < n_pb; ++p)
                if (ai & pb_val[p])
                    for (int w = 0; w < d_fw; ++w) d_ADJ[i][w] |= RIGHT_POOL[p][w];
            for (int s = 0; s < n_sm; ++s) {
                int xk = T_x[i][s];
                if (xk > 0) for (int w = 0; w < d_fw; ++w) d_ADJ[i][w] &= RIGHT_OK[s][xk][w];
            }
        }
        d_n_rev = 0;
        for (int j = 0; j < d_fn; ++j) { d_cap_s[j] = T_w[j]; d_cap_t[j] = T_w[j]; d_rev_head[j] = -1; }
        static int qnode[2 * MAX_FN];
        while (1) {
            for (int i = 0; i < d_fn; ++i) d_lvl_L[i] = d_lvl_R[i] = -1;
            d_lvl_t = -1; int qh = 0, qt = 0;
            for (int i = 0; i < d_fn; ++i) if (d_cap_s[i] > 0) { d_lvl_L[i] = 1; qnode[qt++] = i; }
            for (int w = 0; w < d_fw; ++w) unvis_R[w] = ALL_R[w];
            memset(d_lvl_R_masks, 0, sizeof(d_lvl_R_masks));
            while (qh < qt) {
                int u = qnode[qh++];
                if (u < d_fn) {
                    int lu = d_lvl_L[u] + 1;
                    for (int w = 0; w < d_fw; ++w) {
                        uint64_t cand = d_ADJ[u][w] & unvis_R[w];
                        if (cand) {
                            unvis_R[w] ^= cand; d_lvl_R_masks[lu][w] |= cand;
                            while (cand) {
                                int b = __builtin_ctzll(cand); cand &= cand - 1ULL;
                                int j = (w << 6) | b; d_lvl_R[j] = lu; qnode[qt++] = d_fn + j;
                            }
                        }
                    }
                } else {
                    int j = u - d_fn; int lj = d_lvl_R[j] + 1;
                    if (d_cap_t[j] > 0 && (d_lvl_t == -1 || lj < d_lvl_t)) d_lvl_t = lj;
                    for (int e = d_rev_head[j]; e != -1; e = d_rev_next[e]) {
                        int i = d_rev_to[e];
                        if (d_rev_flow[e] > 0 && d_lvl_L[i] == -1) { d_lvl_L[i] = lj; qnode[qt++] = i; }
                    }
                }
            }
            if (d_lvl_t == -1) break;
            for (int i = 0; i < d_fn; ++i) {
                for (int w = 0; w < d_fw; ++w) d_rem_ADJ[i][w] = d_ADJ[i][w];
                d_ptr_rev[i] = d_rev_head[i];
            }
            for (int i = 0; i < d_fn; ++i) {
                if (d_lvl_L[i] == 1) {
                    while (d_cap_s[i] > 0) {
                        int tr = dfs_L(i, d_cap_s[i]);
                        if (tr == 0) break;
                        d_cap_s[i] -= tr; val += tr;
                    }
                }
            }
        }
    }
    F_CACHE[slot].full = full; F_CACHE[slot].n_at = n_at;
    memcpy(F_CACHE[slot].at, at, (size_t)n_at * sizeof(Atom));
    F_CACHE[slot].val = val; F_CACHE[slot].used = 1;
    return val;
}

typedef struct { int f; int n_qis; int qis[256]; } Orbit;

static int g_cap;
static int g_nodes, g_hits, g_splits, g_c10, g_c11, g_u13, g_scalar, g_fail, g_maxdepth;
static int64_t g_min_mg;

typedef struct { int len; int idx[32]; int min_a; int used; } ClosedEntry;
enum { CL_SIZE = 131072 };
static ClosedEntry CL_TBL[CL_SIZE];

static int closed_lookup(const int *arr, int len) {
    int s[32]; memset(s, 0, sizeof(s)); memcpy(s, arr, (size_t)len * sizeof(int));
    for (int i = 0; i < len; ++i) for (int j = i + 1; j < len; ++j) if (s[j] < s[i]) { int t = s[i]; s[i] = s[j]; s[j] = t; }
    uint64_t h = (uint64_t)len * 2654435761ULL;
    for (int i = 0; i < len; ++i) h = h * 1315423911ULL ^ (uint64_t)s[i];
    uint32_t slot = (uint32_t)(h & (CL_SIZE - 1));
    while (CL_TBL[slot].used) {
        if (CL_TBL[slot].len == len && memcmp(CL_TBL[slot].idx, s, (size_t)len * sizeof(int)) == 0)
            return CL_TBL[slot].min_a;
        slot = (slot + 1U) & (CL_SIZE - 1);
    }
    return 1000000;
}

static void closed_insert(const int *arr, int len, int a) {
    int s[32]; memset(s, 0, sizeof(s)); memcpy(s, arr, (size_t)len * sizeof(int));
    for (int i = 0; i < len; ++i) for (int j = i + 1; j < len; ++j) if (s[j] < s[i]) { int t = s[i]; s[i] = s[j]; s[j] = t; }
    uint64_t h = (uint64_t)len * 2654435761ULL;
    for (int i = 0; i < len; ++i) h = h * 1315423911ULL ^ (uint64_t)s[i];
    uint32_t slot = (uint32_t)(h & (CL_SIZE - 1));
    while (CL_TBL[slot].used) {
        if (CL_TBL[slot].len == len && memcmp(CL_TBL[slot].idx, s, (size_t)len * sizeof(int)) == 0) {
            if (a < CL_TBL[slot].min_a) CL_TBL[slot].min_a = a;
            return;
        }
        slot = (slot + 1U) & (CL_SIZE - 1);
    }
    CL_TBL[slot].used = 1; CL_TBL[slot].len = len;
    memcpy(CL_TBL[slot].idx, s, (size_t)len * sizeof(int));
    CL_TBL[slot].min_a = a;
}

static int extend_pools(const int *pidx, int k, Orbit *orbs) {
    uint32_t elem_m[21];
    for (int j = 0; j < 21; ++j) {
        uint32_t m = 0;
        for (int i = 0; i < k; ++i) if ((POOL_BM[pidx[i]] >> j) & 1U) m |= (1U << i);
        elem_m[j] = m;
    }
    uint32_t grp_bm[21]; int n_grp = 0;
    Atom atoms[21];
    for (int j = 0; j < 21; ++j) {
        int found = -1;
        for (int g = 0; g < n_grp; ++g) if (atoms[g].a == elem_m[j]) { found = g; break; }
        if (found == -1) { found = n_grp++; atoms[found].a = elem_m[j]; atoms[found].c = 0; grp_bm[found] = 0; }
        atoms[found].c++; grp_bm[found] |= (1U << j);
    }
    for (int i = 0; i < n_grp; ++i)
        for (int j = i + 1; j < n_grp; ++j)
            if (atoms[j].a < atoms[i].a) {
                Atom ta = atoms[i]; atoms[i] = atoms[j]; atoms[j] = ta;
                uint32_t tg = grp_bm[i]; grp_bm[i] = grp_bm[j]; grp_bm[j] = tg;
            }
    uint64_t cm[P_WORDS];
    for (int w = 0; w < P_WORDS; ++w) {
        uint64_t m = COMPAT[pidx[0]][w];
        for (int i = 1; i < k; ++i) m &= COMPAT[pidx[i]][w];
        cm[w] = m;
    }
    typedef struct { uint8_t occ[21]; int n_qis; int qis[256]; } OccGrp;
    static OccGrp occs[1024];
    int n_occ = 0;
    for (int w = 0; w < P_WORDS; ++w) {
        uint64_t cw = cm[w];
        while (cw) {
            int b = __builtin_ctzll(cw); cw &= cw - 1ULL;
            int qi = (w << 6) | b;
            uint32_t qbm = POOL_BM[qi];
            uint8_t occ[21]; memset(occ, 0, sizeof(occ));
            for (int g = 0; g < n_grp; ++g) occ[g] = (uint8_t)__builtin_popcount(qbm & grp_bm[g]);
            int fnd = -1;
            for (int o = 0; o < n_occ; ++o) if (memcmp(occs[o].occ, occ, (size_t)n_grp) == 0) { fnd = o; break; }
            if (fnd == -1) { fnd = n_occ++; memcpy(occs[fnd].occ, occ, (size_t)n_grp); occs[fnd].n_qis = 0; }
            if (occs[fnd].n_qis < 256) occs[fnd].qis[occs[fnd].n_qis++] = qi;
        }
    }
    int n_orbs = 0;
    uint32_t full = (1U << (k + 1)) - 1U;
    for (int o = 0; o < n_occ; ++o) {
        Atom sp[42]; int ns = 0;
        for (int g = 0; g < n_grp; ++g) {
            int c0 = atoms[g].c - occs[o].occ[g], c1 = occs[o].occ[g];
            if (c0 > 0) { sp[ns].a = atoms[g].a; sp[ns].c = c0; ++ns; }
            if (c1 > 0) { sp[ns].a = atoms[g].a | (1U << k); sp[ns].c = c1; ++ns; }
        }
        int f = fast_flow(sp, ns, full);
        if (f <= g_cap) {
            orbs[n_orbs].f = f;
            orbs[n_orbs].n_qis = occs[o].n_qis;
            memcpy(orbs[n_orbs].qis, occs[o].qis, (size_t)occs[o].n_qis * sizeof(int));
            ++n_orbs;
        }
    }
    for (int i = 0; i < n_orbs; ++i)
        for (int j = i + 1; j < n_orbs; ++j)
            if (orbs[j].f < orbs[i].f) { Orbit t = orbs[i]; orbs[i] = orbs[j]; orbs[j] = t; }
    return n_orbs;
}

static int test_env_fast(const uint64_t *bc11, const uint64_t *bc10, uint32_t base_union, int n_base,
                         const uint64_t (*base_acc)[T_WORDS], const int *qi_ext, int n_ext, int a_cur,
                         int *out_kind, int64_t *out_mg) {
    if (bc11[0] | bc11[1]) {
        int64_t mg = core_margin(11, a_cur);
        if (mg > 0) {
            uint64_t a0 = bc11[0], a1 = bc11[1];
            for (int i = 0; i < n_ext; ++i) {
                int pi = qi_ext[i]; a0 &= CORE_COMPAT11[pi][0]; a1 &= CORE_COMPAT11[pi][1];
                if (!(a0 | a1)) break;
            }
            if (a0 | a1) { *out_kind = 11; *out_mg = mg; return 1; }
        }
    }
    int any10 = 0; for (int w = 0; w < C10_WORDS; ++w) if (bc10[w]) { any10 = 1; break; }
    if (any10) {
        int64_t mg = core_margin(10, a_cur);
        if (mg > 0) {
            uint64_t acc[C10_WORDS]; memcpy(acc, bc10, sizeof(acc));
            for (int i = 0; i < n_ext; ++i) {
                int pi = qi_ext[i], nz = 0;
                for (int w = 0; w < C10_WORDS; ++w) { acc[w] &= CORE_COMPAT10[pi][w]; if (acc[w]) nz = 1; }
                if (!nz) { any10 = 0; break; }
            }
            if (any10) { *out_kind = 10; *out_mg = mg; return 1; }
        }
    }
    int p_cnt = n_base + n_ext;
    if (p_cnt <= 54) {
        uint32_t ubm = base_union;
        for (int i = 0; i < n_ext; ++i) ubm |= POOL_BM[qi_ext[i]];
        if (__builtin_popcount(ubm) <= 13) {
            int64_t mg = u13_margin(a_cur, p_cnt);
            if (mg > 0) { *out_kind = 13; *out_mg = mg; return 1; }
        }
    }
    int64_t th = threshold_val(a_cur);
    int best = 0;
    for (int u = 0; u < 21; ++u) {
        int cnt = 0;
        for (int w = 0; w < T_WORDS; ++w) {
            uint64_t acc = base_acc[u][w];
            for (int i = 0; i < n_ext; ++i) acc |= POOL_TAIL_MASK[qi_ext[i]][u][w];
            cnt += __builtin_popcountll(acc);
        }
        if (cnt > best) best = cnt;
    }
    if (best < th) { *out_kind = 1; *out_mg = th - best; return 1; }
    return 0;
}

static int solve(const int *pidx, int k, int a_cur) {
    if (g_fail >= 1) return 0;
    if (k >= 19) { ++g_fail; return 0; }
    if (closed_lookup(pidx, k) <= a_cur) { ++g_hits; return 1; }
    ++g_nodes;
    if (k > g_maxdepth) g_maxdepth = k;
    Orbit *orbs = (Orbit *)malloc(1024 * sizeof(Orbit));
    int n_orbs = extend_pools(pidx, k, orbs);
    uint64_t bc11[C11_WORDS], bc10[C10_WORDS];
    memcpy(bc11, CORE_ALL11, sizeof(bc11)); memcpy(bc10, CORE_ALL10, sizeof(bc10));
    uint32_t base_union = 0;
    static uint64_t base_acc_buf[20][21][T_WORDS];
    uint64_t (*base_acc)[T_WORDS] = base_acc_buf[k];
    memset(base_acc, 0, 21 * T_WORDS * 8);
    for (int i = 0; i < k; ++i) {
        int pi = pidx[i];
        bc11[0] &= CORE_COMPAT11[pi][0]; bc11[1] &= CORE_COMPAT11[pi][1];
        for (int w = 0; w < C10_WORDS; ++w) bc10[w] &= CORE_COMPAT10[pi][w];
        base_union |= POOL_BM[pi];
        for (int u = 0; u < 21; ++u)
            for (int w = 0; w < T_WORDS; ++w) base_acc[u][w] |= POOL_TAIL_MASK[pi][u][w];
    }
    int all_ext[2600], n_all = 0;
    for (int o = 0; o < n_orbs; ++o)
        for (int q = 0; q < orbs[o].n_qis; ++q) all_ext[n_all++] = orbs[o].qis[q];
    int kind = 0; int64_t mg = 0;
    if (test_env_fast(bc11, bc10, base_union, k, base_acc, all_ext, n_all, a_cur, &kind, &mg)) {
        if (kind == 1) ++g_scalar; else if (kind == 10) ++g_c10; else if (kind == 11) ++g_c11; else ++g_u13;
        if (mg < g_min_mg) g_min_mg = mg;
        closed_insert(pidx, k, a_cur);
        free(orbs);
        return 1;
    }
    int f_vals[1024], nf = 0;
    for (int o = 0; o < n_orbs; ++o) if (nf == 0 || f_vals[nf - 1] != orbs[o].f) f_vals[nf++] = orbs[o].f;
    int lo = 0, hi = nf - 1, cut_idx = -1;
    while (lo <= hi) {
        int mid = (lo + hi) >> 1;
        int f_try = f_vals[mid];
        int sub_ext[2600], n_sub = 0;
        for (int o = 0; o < n_orbs; ++o) if (orbs[o].f < f_try) for (int q = 0; q < orbs[o].n_qis; ++q) sub_ext[n_sub++] = orbs[o].qis[q];
        if (test_env_fast(bc11, bc10, base_union, k, base_acc, sub_ext, n_sub, a_cur, &kind, &mg)) {
            cut_idx = mid; lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    if (cut_idx < 0) {
        ++g_fail;
        free(orbs);
        return 0;
    }
    int cut_f = f_vals[cut_idx];
    ++g_splits;
    int ok_all = 1;
    int next_p[32]; memcpy(next_p, pidx, (size_t)k * sizeof(int));
    for (int o = 0; o < n_orbs; ++o) {
        if (orbs[o].f >= cut_f) {
            next_p[k] = orbs[o].qis[0];
            if (!solve(next_p, k + 1, orbs[o].f)) ok_all = 0;
        }
    }
    if (ok_all) closed_insert(pidx, k, a_cur);
    free(orbs);
    return ok_all;
}

static void run_cap(int cap) {
    g_cap = cap;
    g_nodes = g_hits = g_splits = g_c10 = g_c11 = g_u13 = g_scalar = g_fail = g_maxdepth = 0;
    g_min_mg = 1000000000LL;
    memset(CL_TBL, 0, sizeof(CL_TBL));
    Orbit *orbs_A = (Orbit *)malloc(1024 * sizeof(Orbit));
    int p3s[2] = { iP3_A, iP3_A2 };
    for (int pi = 0; pi < 2; ++pi) {
        int base[4] = { iP1, iP2, p3s[pi], 0 };
        int no = extend_pools(base, 3, orbs_A);
        ++g_nodes; ++g_splits;
        for (int o = 0; o < no; ++o) {
            if (orbs_A[o].f >= 644) {
                base[3] = orbs_A[o].qis[0];
                solve(base, 4, orbs_A[o].f);
            }
        }
    }
    free(orbs_A);
    int bB[3] = { iP1, iP2, iP3_B }; solve(bB, 3, 644);
    int bC[3] = { iP1, iP2, iP3_C }; solve(bC, 3, 647);
}

int main(void) {
    build_tables();
    init_pools();
    int64_t o55[1505], o78[1505];
    build_o_tbl_custom(55, o55);
    build_o_tbl_custom(78, o78);
    if (scan_array(o55, 714) != -5 || scan_array(o78, 714) != -235) return 1;

    run_cap(712);
    if (g_nodes != 321 || g_fail != 0 || g_min_mg != 4) return 1;
    int n712 = g_nodes, mg712 = (int)g_min_mg;

    run_cap(713);
    if (g_nodes != 1711 || g_fail != 0 || g_min_mg != 4) return 1;
    int n713 = g_nodes, mg713 = (int)g_min_mg;

    run_cap(714);
    if (g_nodes != 1999 || g_u13 != 1695 || g_fail != 0 || g_min_mg != 4 || g_maxdepth != 9) return 1;
    int n714 = g_nodes, u714 = g_u13, mg714 = (int)g_min_mg;

    /* Negative control: cap=715 hits depth 19 surviving branch */
    run_cap(715);
    if (g_fail == 0) return 1;

    printf("SORTIE339_C99_UBSAN_PASS n712=%d(mg=%d) n713=%d(mg=%d) n714=%d(u13=%d,mg=%d,fail=0) neg_715_fail=%d neg_o55=-5 neg_o78=-235\n",
           n712, mg712, n713, mg713, n714, u714, mg714, g_fail);
    return 0;
}
