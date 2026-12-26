#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

/* Strict Integer-Only ISO C99 Verifier
   Target: Nicholas J. A. Harvey (arXiv:2612.37886v1) — Kahn's Basis Conjecture
   Bit-for-bit stdout match with verify_kahn_package.py (normal + --negative 1/2/3). */

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static uint64_t fnv_u64(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        h = (h ^ (v & 255ULL)) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static int popcnt_u32(uint32_t x) {
    int c = 0;
    while (x) {
        c += (int)(x & 1u);
        x >>= 1;
    }
    return c;
}

static uint32_t mask4(int a, int b, int c, int d) {
    return (1u << a) | (1u << b) | (1u << c) | (1u << d);
}

static uint32_t mask3(int a, int b, int c) {
    return (1u << a) | (1u << b) | (1u << c);
}

static const int S4_P[24][4] = {
    {0,1,2,3},{0,1,3,2},{0,2,1,3},{0,2,3,1},{0,3,1,2},{0,3,2,1},
    {1,0,2,3},{1,0,3,2},{1,2,0,3},{1,2,3,0},{1,3,0,2},{1,3,2,0},
    {2,0,1,3},{2,0,3,1},{2,1,0,3},{2,1,3,0},{2,3,0,1},{2,3,1,0},
    {3,0,1,2},{3,0,2,1},{3,1,0,2},{3,1,2,0},{3,2,0,1},{3,2,1,0}
};
static const int S4_S[24] = {
     1,-1,-1, 1, 1,-1, -1, 1, 1,-1,-1, 1,
     1,-1,-1, 1, 1,-1, -1, 1, 1,-1,-1, 1
};

static int64_t det4_int(const int64_t cols[][4], int i0, int i1, int i2, int i3) {
    int64_t acc = 0;
    int k;
    for (k = 0; k < 24; k++) {
        int64_t prod = cols[i0][S4_P[k][0]] * cols[i1][S4_P[k][1]]
                     * cols[i2][S4_P[k][2]] * cols[i3][S4_P[k][3]];
        acc += (int64_t)S4_S[k] * prod;
    }
    return acc;
}

static int mod_pos(int64_t x, int m) {
    int r = (int)(x % (int64_t)m);
    if (r < 0) r += m;
    return r;
}

static int mul_gf4(int a, int b) {
    static const int tbl[4][4] = {
        {0,0,0,0}, {0,1,2,3}, {0,2,3,1}, {0,3,1,2}
    };
    return tbl[a][b];
}

static int mul_gf8(int a, int b) {
    int r = 0, x = a, y = b, i;
    for (i = 0; i < 3; i++) {
        if (y & 1) r ^= x;
        x <<= 1;
        if (x & 8) x ^= 11;
        y >>= 1;
    }
    return r;
}

static int det4_gf8(const int cols[8][4], int i0, int i1, int i2, int i3) {
    int acc = 0, k;
    for (k = 0; k < 24; k++) {
        int p = mul_gf8(mul_gf8(cols[i0][S4_P[k][0]], cols[i1][S4_P[k][1]]),
                        mul_gf8(cols[i2][S4_P[k][2]], cols[i3][S4_P[k][3]]));
        acc ^= p;
    }
    return acc;
}

typedef struct { int a; int b; } GF9;

static GF9 add_gf9(GF9 x, GF9 y) {
    GF9 r;
    r.a = (x.a + y.a) % 3;
    r.b = (x.b + y.b) % 3;
    return r;
}

static GF9 sub_gf9(GF9 x, GF9 y) {
    GF9 r;
    r.a = (x.a - y.a + 3) % 3;
    r.b = (x.b - y.b + 3) % 3;
    return r;
}

static GF9 mul_gf9(GF9 x, GF9 y) {
    GF9 r;
    r.a = mod_pos((int64_t)x.a * y.a - (int64_t)x.b * y.b, 3);
    r.b = mod_pos((int64_t)x.a * y.b + (int64_t)x.b * y.a, 3);
    return r;
}

static GF9 det4_gf9(const GF9 cols[8][4], int i0, int i1, int i2, int i3) {
    GF9 acc = {0, 0};
    int k;
    for (k = 0; k < 24; k++) {
        GF9 p = mul_gf9(mul_gf9(cols[i0][S4_P[k][0]], cols[i1][S4_P[k][1]]),
                        mul_gf9(cols[i2][S4_P[k][2]], cols[i3][S4_P[k][3]]));
        if (S4_S[k] == 1) acc = add_gf9(acc, p);
        else acc = sub_gf9(acc, p);
    }
    return acc;
}

static int g4_grid[4][4][4];
static int g4_indep[256];
static uint32_t g4_rm[4], g4_cm[4];
static int g4_sol[4][4];

static int bt4_solve(int pos) {
    if (pos == 16) return 1;
    int i = pos >> 2;
    int j = pos & 3;
    uint32_t r0 = g4_rm[i], c0 = g4_cm[j];
    int t;
    for (t = 0; t < 4; t++) {
        int e = g4_grid[i][j][t];
        uint32_t bit = 1u << e;
        if ((r0 & bit) || (c0 & bit)) continue;
        uint32_t nr = r0 | bit, nc = c0 | bit;
        if (!g4_indep[nr] || !g4_indep[nc]) continue;
        g4_rm[i] = nr;
        g4_cm[j] = nc;
        g4_sol[i][j] = e;
        if (bt4_solve(pos + 1)) return 1;
    }
    g4_rm[i] = r0;
    g4_cm[j] = c0;
    return 0;
}

static int solve_kahn4_c(const int grid[4][4][4], const int indep[256], int sol_out[4][4]) {
    int i, j, t;
    for (i = 0; i < 4; i++) {
        g4_rm[i] = 0; g4_cm[i] = 0;
        for (j = 0; j < 4; j++)
            for (t = 0; t < 4; t++)
                g4_grid[i][j][t] = grid[i][j][t];
    }
    for (i = 0; i < 256; i++) g4_indep[i] = indep[i];
    if (bt4_solve(0)) {
        for (i = 0; i < 4; i++)
            for (j = 0; j < 4; j++)
                sol_out[i][j] = g4_sol[i][j];
        return 1;
    }
    return 0;
}

static int is_wheel_tree(int m, const int *elems) {
    int n = 2 * m;
    int par[32], seen[64];
    int i;
    for (i = 0; i <= n; i++) par[i] = i;
    for (i = 0; i < 2 * n; i++) seen[i] = 0;
    for (i = 0; i < n; i++) {
        int e = elems[i];
        int u, v;
        if (e < 0 || e >= 2 * n || seen[e]) return 0;
        seen[e] = 1;
        if (e < n) {
            u = 0; v = e + 1;
        } else {
            int r = e - n;
            u = r + 1; v = ((r + 1) % n) + 1;
        }
        while (par[u] != u) u = par[u];
        while (par[v] != v) v = par[v];
        if (u == v) return 0;
        par[u] = v;
    }
    return 1;
}

static void solve_hrm_grid(int m, int r, int g[24][24]) {
    int n = 2 * m;
    int flip = (r > m);
    int rr = flip ? (n - r) : r;
    int i, j;
    int tmp[24][24];
    for (i = 0; i < n; i++) {
        for (j = 0; j < n; j++) {
            if (i < rr) {
                if (j < m) tmp[i][j] = 2 * ((i + j) % m);
                else       tmp[i][j] = n + 2 * ((i + (j - m)) % m);
            } else if (i < m) {
                if (j < m) tmp[i][j] = 2 * ((i + j) % m);
                else       tmp[i][j] = n + 2 * ((i + (j - m) + m - 1) % m) + 1;
            } else {
                if (j < m) tmp[i][j] = n + 2 * ((i - m + j) % m) + 1;
                else       tmp[i][j] = 2 * ((i - m + (j - m)) % m) + 1;
            }
        }
    }
    if (flip) {
        for (i = 0; i < n; i++) {
            int ri = n - 1 - i;
            for (j = 0; j < n; j++) {
                int e = tmp[ri][j];
                if (e < n) g[i][j] = (n - e) % n;
                else       g[i][j] = n + ((n - 1 - (e - n)) % n);
            }
        }
    } else {
        for (i = 0; i < n; i++)
            for (j = 0; j < n; j++)
                g[i][j] = tmp[i][j];
    }
}

static void solve_revert00_grid(int m, int g[24][24]) {
    int n = 2 * m;
    int i, j, a, k;
    g[0][0] = 1;
    for (j = 1; j < m; j++) g[0][j] = 2 * j + 1;
    for (k = 0; k < m; k++) g[0][m + k] = n + 2 * k;
    for (a = 0; a < m; a++) {
        for (j = 0; j < m; j++) {
            g[m + a][j] = n + 2 * ((a + j) % m) + 1;
            g[m + a][m + j] = 2 * ((a + j) % m) + 1;
        }
    }
    for (i = 1; i < m; i++) {
        g[i][0] = (2 * i + 2) % n;
        for (j = 1; j < m; j++) g[i][j] = 2 * ((i + j) % m) + 1;
        for (k = 0; k < m; k++) g[i][m + k] = n + 2 * ((k + m - 1 + i) % m) + 1;
    }
}

static uint64_t binom_u64(int n, int k) {
    uint64_t res = 1;
    int i;
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; i++) {
        res = (res * (uint64_t)(n - k + i)) / (uint64_t)i;
    }
    return res;
}

static const int P3[6][3] = {
    {0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}
};

static const int LATIN3[12][3][3] = {
    {{0,1,2},{1,2,0},{2,0,1}}, {{0,1,2},{2,0,1},{1,2,0}},
    {{0,2,1},{1,0,2},{2,1,0}}, {{0,2,1},{2,1,0},{1,0,2}},
    {{1,0,2},{0,2,1},{2,1,0}}, {{1,0,2},{2,1,0},{0,2,1}},
    {{1,2,0},{0,1,2},{2,0,1}}, {{1,2,0},{2,0,1},{0,1,2}},
    {{2,0,1},{0,1,2},{1,2,0}}, {{2,0,1},{1,2,0},{0,1,2}},
    {{2,1,0},{0,2,1},{1,0,2}}, {{2,1,0},{1,0,2},{0,2,1}}
};

/* Global storage for maximal rank-3 line families enumeration */
static uint32_t vl_lines[32];
static int vl_n = 0;
static int vl_compat[32][32];
static uint32_t mf_list[128][8];
static int mf_len[128];
static int mf_cnt = 0;
static int cur_chosen[8];

static void find_max_fams_c(int idx, int clen) {
    int ext = 0, j, c, k;
    for (j = idx; j < vl_n; j++) {
        int ok = 1;
        for (c = 0; c < clen; c++) {
            if (!vl_compat[j][cur_chosen[c]]) { ok = 0; break; }
        }
        if (ok) {
            ext = 1;
            cur_chosen[clen] = j;
            find_max_fams_c(j + 1, clen + 1);
        }
    }
    if (!ext) {
        int truly = 1;
        for (k = 0; k < idx; k++) {
            int all_c = 1;
            for (c = 0; c < clen; c++) {
                if (!vl_compat[k][cur_chosen[c]]) { all_c = 0; break; }
            }
            if (all_c) { truly = 0; break; }
        }
        if (truly) {
            mf_len[mf_cnt] = clen;
            for (c = 0; c < clen; c++) mf_list[mf_cnt][c] = vl_lines[cur_chosen[c]];
            mf_cnt++;
        }
    }
}

typedef struct { int len; uint32_t arr[8]; } CanonKey;

static int cmp_key(const CanonKey *x, const CanonKey *y) {
    int i;
    if (x->len != y->len) return (x->len < y->len) ? -1 : 1;
    for (i = 0; i < x->len; i++) {
        if (x->arr[i] != y->arr[i]) return (x->arr[i] < y->arr[i]) ? -1 : 1;
    }
    return 0;
}

static CanonKey canon_fam_c(const uint32_t *fam, int flen) {
    CanonKey best;
    int has_best = 0;
    int i1, i2, sw, e, a, b;
    for (i1 = 0; i1 < 6; i1++) {
        for (i2 = 0; i2 < 6; i2++) {
            for (sw = 0; sw < 2; sw++) {
                int mp[6];
                CanonKey cur;
                if (sw == 0) {
                    mp[0]=P3[i1][0]; mp[1]=P3[i1][1]; mp[2]=P3[i1][2];
                    mp[3]=P3[i2][0]+3; mp[4]=P3[i2][1]+3; mp[5]=P3[i2][2]+3;
                } else {
                    mp[0]=P3[i2][0]+3; mp[1]=P3[i2][1]+3; mp[2]=P3[i2][2]+3;
                    mp[3]=P3[i1][0]; mp[4]=P3[i1][1]; mp[5]=P3[i1][2];
                }
                cur.len = flen;
                for (a = 0; a < flen; a++) {
                    uint32_t nm = 0;
                    for (e = 0; e < 6; e++)
                        if ((fam[a] >> e) & 1u) nm |= (1u << mp[e]);
                    cur.arr[a] = nm;
                }
                /* Insertion sort cur.arr */
                for (a = 1; a < flen; a++) {
                    uint32_t v = cur.arr[a];
                    b = a - 1;
                    while (b >= 0 && cur.arr[b] > v) {
                        cur.arr[b + 1] = cur.arr[b];
                        b--;
                    }
                    cur.arr[b + 1] = v;
                }
                if (!has_best || cmp_key(&cur, &best) < 0) {
                    best = cur;
                    has_best = 1;
                }
            }
        }
    }
    return best;
}

/* Global storage for J(6, 3) MIS */
static uint32_t adj63[20];
static int best_a63 = 0;

static void mis63_c(int cur_sz, uint32_t avail) {
    if (cur_sz > best_a63) best_a63 = cur_sz;
    if (cur_sz + popcnt_u32(avail) <= best_a63) return;
    while (avail) {
        uint32_t lsb = avail & (0u - avail);
        int v = popcnt_u32(lsb - 1u);
        avail ^= lsb;
        mis63_c(cur_sz + 1, avail & (~adj63[v]));
    }
}

static int pairing_solves_mk4_c(const int pairs[3][2], int bits, const int is_tri[64]) {
    int li, i, j;
    for (li = 0; li < 12; li++) {
        int ok = 1;
        for (i = 0; i < 3; i++) {
            uint32_t rm = 0, cm = 0;
            for (j = 0; j < 3; j++) {
                int br = (bits >> (3 * i + j)) & 1;
                int bc = (bits >> (3 * j + i)) & 1;
                rm |= (1u << pairs[LATIN3[li][i][j]][br]);
                cm |= (1u << pairs[LATIN3[li][j][i]][bc]);
            }
            if (is_tri[rm] || is_tri[cm]) { ok = 0; break; }
        }
        if (ok) return 1;
    }
    return 0;
}

static int solve_rank2_c(int a00, int b00, int a01, int b01,
                         int a10, int b10, int a11, int b11,
                         int out[4]) {
    int c00[2] = {a00, b00}, c01[2] = {a01, b01};
    int c10[2] = {a10, b10}, c11[2] = {a11, b11};
    int i0, i1, i2, i3;
    for (i0 = 0; i0 < 2; i0++) {
        for (i1 = 0; i1 < 2; i1++) {
            if (c00[i0] == c01[i1]) continue;
            for (i2 = 0; i2 < 2; i2++) {
                if (c10[i2] == c00[i0]) continue;
                for (i3 = 0; i3 < 2; i3++) {
                    if (c11[i3] != c01[i1] && c11[i3] != c10[i2]) {
                        out[0]=c00[i0]; out[1]=c01[i1]; out[2]=c10[i2]; out[3]=c11[i3];
                        return 1;
                    }
                }
            }
        }
    }
    return 0;
}

static void build_cols_int(int64_t b, int64_t y, int64_t cols[8][4]) {
    int64_t by = b * y;
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            cols[i][j] = (i == j) ? 1 : 0;
    cols[4][0]=1; cols[4][1]=1;  cols[4][2]=1; cols[4][3]=1;
    cols[5][0]=1; cols[5][1]=by; cols[5][2]=b; cols[5][3]=by;
    cols[6][0]=1; cols[6][1]=1;  cols[6][2]=b; cols[6][3]=b;
    cols[7][0]=1; cols[7][1]=y;  cols[7][2]=1; cols[7][3]=by;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) neg_mode = atoi(argv[2]);
    else if (argc >= 2 && strcmp(argv[1], "--negative") == 0) neg_mode = 1;

    uint32_t ch8_masks[8] = {
        mask4(0,1,4,6), mask4(2,3,4,6), mask4(1,2,5,7), mask4(0,3,5,7),
        mask4(0,2,4,5), mask4(0,2,6,7), mask4(1,3,5,6), mask4(1,3,4,7)
    };
    int is_ch8[256];
    int indep_sp[256], indep_w4[256];
    int i, j, k, a, b, c, d, m, r;
    for (i = 0; i < 256; i++) is_ch8[i] = 0;
    for (i = 0; i < 8; i++) is_ch8[ch8_masks[i]] = 1;
    for (i = 0; i < 256; i++) {
        int bc = popcnt_u32((uint32_t)i);
        indep_sp[i] = (bc < 4 || (bc == 4 && !is_ch8[i])) ? 1 : 0;
    }

    int w4_u[8] = {0,0,0,0,1,2,3,4};
    int w4_v[8] = {1,2,3,4,2,3,4,1};
    for (i = 0; i < 256; i++) {
        if (popcnt_u32((uint32_t)i) > 4) { indep_w4[i] = 0; continue; }
        int par[5] = {0,1,2,3,4}, ok = 1;
        for (k = 0; k < 8; k++) if ((i >> k) & 1) {
            int u = w4_u[k], v = w4_v[k];
            while (par[u] != u) u = par[u];
            while (par[v] != v) v = par[v];
            if (u == v) { ok = 0; break; }
            par[u] = v;
        }
        indep_w4[i] = ok;
    }

    int B_arr[4][4] = {
        {0,2,4,6}, {1,3,4,6}, {0,2,5,7}, {1,3,5,7}
    };
    int hgrid4[4][4][4];
    for (i = 0; i < 4; i++) for (j = 0; j < 4; j++) {
        int idx = (i == 0 ? 0 : 2) + (j == 0 ? 0 : 1);
        for (k = 0; k < 4; k++) hgrid4[i][j][k] = B_arr[idx][k];
    }

    int comb8_4[70][4], nc84 = 0;
    for (a = 0; a < 8; a++)
        for (b = a + 1; b < 8; b++)
            for (c = b + 1; c < 8; c++)
                for (d = c + 1; d < 8; d++) {
                    comb8_4[nc84][0]=a; comb8_4[nc84][1]=b;
                    comb8_4[nc84][2]=c; comb8_4[nc84][3]=d;
                    nc84++;
                }

    int res_ok[61];
    uint64_t res_w[61];
    uint64_t h = FNV_OFFSET;

    #define REC(cid, ok_val, w_val) do { \
        int _ok = (ok_val) ? 1 : 0; \
        uint64_t _wv = (uint64_t)(w_val); \
        res_ok[(cid)] = _ok; \
        res_w[(cid)] = _wv; \
        h = fnv_u64(h, (uint64_t)(cid)); \
        h = fnv_u64(h, (uint64_t)_ok); \
        h = fnv_u64(h, _wv); \
    } while (0)

    /* CHK 01 */
    {
        uint32_t tchs[9];
        int nt = 8, sz_ok = 1, pw_ok = 1, max_pw = 0, b_cnt = 0;
        for (i = 0; i < 8; i++) tchs[i] = ch8_masks[i];
        if (neg_mode == 1) tchs[nt++] = mask4(0,1,4,5);
        for (i = 0; i < nt; i++) if (popcnt_u32(tchs[i]) != 4) sz_ok = 0;
        for (i = 0; i < nt; i++)
            for (j = i + 1; j < nt; j++) {
                int inter = popcnt_u32(tchs[i] & tchs[j]);
                if (inter > max_pw) max_pw = inter;
                if (inter > 2) pw_ok = 0;
            }
        for (i = 0; i < 70; i++)
            if (indep_sp[mask4(comb8_4[i][0],comb8_4[i][1],comb8_4[i][2],comb8_4[i][3])]) b_cnt++;
        int b14_ok = indep_sp[mask4(0,2,4,6)] && indep_sp[mask4(1,3,4,6)]
                  && indep_sp[mask4(0,2,5,7)] && indep_sp[mask4(1,3,5,7)];
        REC(1, sz_ok && pw_ok && (b_cnt == 62) && b14_ok, (uint64_t)(b_cnt * 10 + max_pw));
    }

    /* CHK 02 */
    {
        int phi[8] = {0,1,2,3,5,6,7,4};
        int mapped_set[256], duals_set[256];
        uint64_t w2 = 0;
        int eq_ok = 1;
        for (i = 0; i < 256; i++) { mapped_set[i] = 0; duals_set[i] = 0; }
        for (i = 0; i < 8; i++) {
            uint32_t cm = ch8_masks[i], mm = 0;
            duals_set[255u ^ cm] = 1;
            for (k = 0; k < 8; k++) if ((cm >> k) & 1u) mm |= (1u << phi[k]);
            mapped_set[mm] = 1;
            w2 = w2 * 31ULL + (uint64_t)mm;
        }
        for (i = 0; i < 256; i++) if (mapped_set[i] != duals_set[i]) eq_ok = 0;
        REC(2, eq_ok, w2);
    }

    /* CHK 03 */
    {
        int dummy[4][4];
        int s1 = solve_kahn4_c(hgrid4, indep_sp, dummy);
        int s2 = solve_kahn4_c(hgrid4, indep_w4, dummy);
        REC(3, (!s1) && (!s2), ((!s1 && !s2) ? 404ULL : 1ULL));
    }

    /* CHK 04..11 */
    for (k = 0; k < 8; k++) {
        int ind_d[256], sol[4][4];
        int ok = 0;
        uint64_t wv = 0;
        for (i = 0; i < 256; i++) ind_d[i] = indep_sp[i];
        ind_d[ch8_masks[k]] = 1;
        if (solve_kahn4_c(hgrid4, ind_d, sol)) {
            ok = 1;
            for (i = 0; i < 4; i++) {
                uint32_t rm = 0, cm = 0;
                for (j = 0; j < 4; j++) {
                    int e = sol[i][j], found = 0, t;
                    for (t = 0; t < 4; t++) if (hgrid4[i][j][t] == e) found = 1;
                    if (!found) ok = 0;
                    rm |= (1u << e);
                    cm |= (1u << sol[j][i]);
                    wv = wv * 13ULL + (uint64_t)(e + 1);
                }
                if (popcnt_u32(rm) != 4 || !ind_d[rm] || popcnt_u32(cm) != 4 || !ind_d[cm]) ok = 0;
            }
        }
        REC(4 + k, ok, wv);
    }

    /* CHK 12, 13, 14 */
    {
        int cf2 = 0, cf3 = 0, cf4 = 0;
        for (a = 0; a < 2; a++) for (b = 0; b < 2; b++)
            if (a > 1 && b > 1) cf2++;
        REC(12, cf2 == 0, (uint64_t)(200 + cf2));

        for (a = 0; a < 3; a++) for (b = 0; b < 3; b++)
            if (a != 0 && a != 1 && b != 0 && b != 1 && (a*b)%3 != 1 && (a*b*b)%3 != 1) cf3++;
        REC(13, cf3 == 0, (uint64_t)(300 + cf3));

        for (a = 0; a < 4; a++) for (b = 0; b < 4; b++)
            if (a != 0 && a != 1 && b != 0 && b != 1) {
                int by = mul_gf4(a, b);
                int by2 = mul_gf4(by, b);
                if (by != 1 && by2 != 1) cf4++;
            }
        if (neg_mode == 2) cf4 = 1;
        REC(14, cf4 == 0, (uint64_t)(400 + cf4));
    }

    /* CHK 15..20 */
    int64_t cols22[8][4], cols23[8][4];
    build_cols_int(2, 2, cols22);
    build_cols_int(2, 3, cols23);

    /* CHK 15: F_5 */
    {
        int z5 = 0, nz5 = 0, ok5 = 1;
        uint64_t w15 = 0;
        for (i = 0; i < 70; i++) {
            int dm = mod_pos(det4_int(cols22, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]), 5);
            int isz = (dm == 0);
            uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            if (isz != is_ch8[cm]) ok5 = 0;
            if (isz) z5++; else nz5++;
            w15 = w15 * 7ULL + (uint64_t)dm;
        }
        REC(15, ok5 && z5 == 8 && nz5 == 62, w15);
    }

    /* CHK 16: F_7 with (2, 3) */
    {
        int z7 = 0, nz7 = 0, ok7 = 1;
        uint64_t w16 = 0;
        for (i = 0; i < 70; i++) {
            int dm = mod_pos(det4_int(cols23, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]), 7);
            int isz = (dm == 0);
            uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            if (isz != is_ch8[cm]) ok7 = 0;
            if (isz) z7++; else nz7++;
            w16 = w16 * 11ULL + (uint64_t)dm;
        }
        REC(16, ok7 && z7 == 8 && nz7 == 62, w16);
    }

    /* CHK 17: GF(8) */
    {
        int by8 = mul_gf8(2, 2);
        int cols8[8][4] = {
            {1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1},
            {1,1,1,1},{1,by8,2,by8},{1,1,2,2},{1,2,1,by8}
        };
        int z8 = 0, nz8 = 0, ok8 = 1;
        uint64_t w17 = 0;
        for (i = 0; i < 70; i++) {
            int dm = det4_gf8(cols8, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            int isz = (dm == 0);
            uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            if (isz != is_ch8[cm]) ok8 = 0;
            if (isz) z8++; else nz8++;
            w17 = w17 * 13ULL + (uint64_t)dm;
        }
        REC(17, ok8 && z8 == 8 && nz8 == 62, w17);
    }

    /* CHK 18: GF(9) */
    {
        GF9 O9 = {0,0}, I9 = {1,0}, b9 = {0,2}, y9 = {0,2};
        GF9 by9 = mul_gf9(b9, y9);
        GF9 cols9[8][4] = {
            {I9,O9,O9,O9},{O9,I9,O9,O9},{O9,O9,I9,O9},{O9,O9,O9,I9},
            {I9,I9,I9,I9},{I9,by9,b9,by9},{I9,I9,b9,b9},{I9,y9,I9,by9}
        };
        int z9 = 0, nz9 = 0, ok9 = 1;
        uint64_t w18 = 0;
        for (i = 0; i < 70; i++) {
            GF9 dm = det4_gf9(cols9, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            int isz = (dm.a == 0 && dm.b == 0);
            uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            if (isz != is_ch8[cm]) ok9 = 0;
            if (isz) z9++; else nz9++;
            w18 = w18 * 17ULL + (uint64_t)(dm.a * 3 + dm.b);
        }
        REC(18, ok9 && z9 == 8 && nz9 == 62, w18);
    }

    /* CHK 19: Z/Q */
    {
        int zq = 0, nzq = 0, okq = 1;
        uint64_t w19 = 0;
        for (i = 0; i < 70; i++) {
            int64_t dm = det4_int(cols22, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            int isz = (dm == 0);
            uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            if (isz != is_ch8[cm]) okq = 0;
            if (isz) zq++; else nzq++;
            w19 = w19 * 19ULL + (uint64_t)(dm >= 0 ? dm : -dm);
        }
        REC(19, okq && zq == 8 && nzq == 62, w19);
    }

    /* CHK 20: F_p for p in {11, 13, 17, 19, 23} */
    {
        int ps[5] = {11, 13, 17, 19, 23};
        int ok_ps = 1, tot_z = 0, tot_nz = 0, pi;
        uint64_t w20 = 0;
        for (pi = 0; pi < 5; pi++) {
            for (i = 0; i < 70; i++) {
                int dm = mod_pos(det4_int(cols22, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]), ps[pi]);
                int isz = (dm == 0);
                uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
                if (isz != is_ch8[cm]) ok_ps = 0;
                if (isz) tot_z++; else tot_nz++;
                w20 = w20 * 29ULL + (uint64_t)dm;
            }
        }
        REC(20, ok_ps && tot_z == 40 && tot_nz == 310, w20);
    }

    /* CHK 21: 6-factor algebraic theorem across 64 integer pairs [-3..4]^2 */
    {
        int ok_6f = 1, gp = 0, bp = 0, bi, yi;
        uint64_t w21 = 0;
        for (bi = -3; bi <= 4; bi++) {
            for (yi = -3; yi <= 4; yi++) {
                int64_t cols[8][4];
                int fac_nz = (bi != 0 && yi != 0 && bi != 1 && yi != 1 && bi*yi != 1 && bi*yi*yi != 1);
                int all_ch_z = 1, all_bas_nz = 1;
                build_cols_int(bi, yi, cols);
                for (i = 0; i < 70; i++) {
                    int64_t dm = det4_int(cols, comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
                    uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
                    if (is_ch8[cm]) { if (dm != 0) all_ch_z = 0; }
                    else            { if (dm == 0) all_bas_nz = 0; }
                }
                if (!all_ch_z || (all_bas_nz != fac_nz)) ok_6f = 0;
                if (fac_nz) gp++; else bp++;
                w21 = w21 * 37ULL + (uint64_t)(fac_nz ? 1 : 2);
            }
        }
        REC(21, ok_6f && (gp + bp == 64), w21);
    }

    /* CHK 22: Exhaustive (r,c) in {1,2,3}^2 on W_4 and M_4^sp */
    {
        int ok_rc4 = 1, unsol4 = 0, ri, ci;
        uint64_t w22 = 0;
        for (ri = 1; ri <= 3; ri++) {
            for (ci = 1; ci <= 3; ci++) {
                int g[4][4][4], dummy[4][4];
                for (i = 0; i < 4; i++) for (j = 0; j < 4; j++) {
                    int idx = (i < ri ? 0 : 2) + (j < ci ? 0 : 1);
                    for (k = 0; k < 4; k++) g[i][j][k] = B_arr[idx][k];
                }
                int sw = solve_kahn4_c(g, indep_w4, dummy);
                int ss = solve_kahn4_c(g, indep_sp, dummy);
                int tgt_v = ((ri * ci) % 2 == 0) ? 1 : 0;
                if (sw != tgt_v || ss != tgt_v) ok_rc4 = 0;
                if (!tgt_v) unsol4++;
                w22 = (w22 << 1) | (uint64_t)tgt_v;
            }
        }
        REC(22, ok_rc4 && unsol4 == 4, w22);
    }

    /* CHK 23: Non-divisibility counts m=2..12 */
    {
        int tgt_nd[11] = {4, 16, 32, 64, 84, 144, 176, 240, 292, 400, 416};
        int ok_nd = 1;
        uint64_t w23 = 0;
        for (m = 2; m <= 12; m++) {
            int cnt = 0;
            for (r = 1; r < 2 * m; r++)
                for (c = 1; c < 2 * m; c++)
                    if ((r * c) % m != 0) cnt++;
            if (cnt != tgt_nd[m - 2]) ok_nd = 0;
            w23 = w23 * 1009ULL + (uint64_t)cnt;
        }
        REC(23, ok_nd, w23);
    }

    /* CHK 24..32: Closed-form H_{2m}(r, m) for m=2..10 + discrete-derivative conservation */
    int dd_ok = 1, dd_cnt = 0;
    for (m = 2; m <= 10; m++) {
        int n = 2 * m, ok_m = 1;
        uint64_t wm = 0;
        int g[24][24], col_vec[24];
        for (r = 1; r < n; r++) {
            int os_c[12], or_c[12];
            solve_hrm_grid(m, r, g);
            for (i = 0; i < n; i++) {
                if (!is_wheel_tree(m, g[i])) ok_m = 0;
                for (j = 0; j < n; j++) col_vec[j] = g[j][i];
                if (!is_wheel_tree(m, col_vec)) ok_m = 0;
                for (j = 0; j < n; j++) {
                    int e = g[i][j];
                    int in_sp = (e < n) && ((j < m) ? (e % 2 == 0) : (e % 2 == 1));
                    int in_rm = (e >= n && e < 2 * n) && ((i < r) ? ((e - n) % 2 == 0) : ((e - n) % 2 == 1));
                    if (!(in_sp || in_rm)) ok_m = 0;
                }
            }
            for (k = 0; k < m; k++) { os_c[k] = 0; or_c[k] = 0; }
            for (i = 0; i < r; i++) for (j = 0; j < m; j++) {
                int e = g[i][j];
                if (e < n && e % 2 == 0) os_c[e / 2]++;
                else if (e >= n && (e - n) % 2 == 0) or_c[(e - n) / 2]++;
            }
            for (k = 1; k < m; k++)
                if (os_c[k] != os_c[0] || or_c[k] != or_c[0]) dd_ok = 0;
            if (r * m != m * (os_c[0] + or_c[0])) dd_ok = 0;
            dd_cnt++;
            wm = wm * 41ULL + (uint64_t)(g[0][0] + g[r - 1][m - 1] * 3 + g[n - 1][n - 1] * 7);
        }
        REC(22 + m, ok_m, wm);
    }

    /* CHK 33: Direct H_8(2, 2) */
    {
        static const int h8[8][8] = {
            {0, 2, 5, 7, 12, 14, 8, 10},
            {4, 6, 8, 10, 1, 3, 12, 14},
            {2, 9, 11, 13, 3, 15, 5, 7},
            {6, 11, 1, 3, 9, 7, 13, 15},
            {9, 0, 3, 15, 13, 11, 1, 5},
            {11, 4, 13, 5, 15, 9, 7, 1},
            {13, 15, 9, 1, 7, 5, 3, 11},
            {15, 13, 7, 11, 5, 1, 9, 3}
        };
        int ok_h8 = 1, cv[8];
        uint64_t w33 = 0;
        int os_h8[4] = {0,0,0,0}, or_h8[4] = {0,0,0,0};
        for (i = 0; i < 8; i++) {
            if (!is_wheel_tree(4, h8[i])) ok_h8 = 0;
            for (j = 0; j < 8; j++) cv[j] = h8[j][i];
            if (!is_wheel_tree(4, cv)) ok_h8 = 0;
            for (j = 0; j < 8; j++) {
                int e = h8[i][j];
                int in_sp = (e < 8) && ((j < 2) ? (e % 2 == 0) : (e % 2 == 1));
                int in_rm = (e >= 8 && e < 16) && ((i < 2) ? ((e - 8) % 2 == 0) : ((e - 8) % 2 == 1));
                if (!(in_sp || in_rm)) ok_h8 = 0;
                w33 = w33 * 17ULL + (uint64_t)(e + 1);
            }
        }
        for (i = 0; i < 2; i++) for (j = 0; j < 2; j++) {
            int e = h8[i][j];
            if (e < 8 && e % 2 == 0) os_h8[e / 2]++;
            else if (e >= 8 && (e - 8) % 2 == 0) or_h8[(e - 8) / 2]++;
        }
        for (k = 0; k < 4; k++) if (os_h8[k] != 1 || or_h8[k] != 0) dd_ok = 0;
        dd_cnt++;
        REC(33, ok_h8, w33);
    }

    /* CHK 34: Closed-form 1-cell Rota revert (0,0)->B2 for m=2..11 */
    {
        int ok_rev = 1, g[24][24], cv[24];
        uint64_t w34 = 0;
        for (m = 2; m <= 11; m++) {
            int n = 2 * m;
            solve_revert00_grid(m, g);
            for (i = 0; i < n; i++) {
                if (!is_wheel_tree(m, g[i])) ok_rev = 0;
                for (j = 0; j < n; j++) cv[j] = g[j][i];
                if (!is_wheel_tree(m, cv)) ok_rev = 0;
                for (j = 0; j < n; j++) {
                    int e = g[i][j];
                    int in_sp = (e < n) && ((i == 0 || j > 0) ? (e % 2 == 1) : (e % 2 == 0));
                    int in_rm = (e >= n && e < 2 * n) && ((i == 0) ? ((e - n) % 2 == 0) : ((e - n) % 2 == 1));
                    if (!(in_sp || in_rm)) ok_rev = 0;
                }
            }
            w34 = w34 * 53ULL + (uint64_t)(g[0][0] + g[1][0] * 5 + g[m][0] * 11);
        }
        REC(34, ok_rev, w34);
    }

    /* CHK 35..38: All 4 1-cell Rota reverts in Col 0 of H_4(1,1) */
    for (r = 0; r < 4; r++) {
        int g[4][4][4], sw[4][4], ss[4][4];
        for (i = 0; i < 4; i++) for (j = 0; j < 4; j++)
            for (k = 0; k < 4; k++) g[i][j][k] = hgrid4[i][j][k];
        for (k = 0; k < 4; k++) g[r][0][k] = B_arr[r == 0 ? 1 : 3][k];
        int okw = solve_kahn4_c(g, indep_w4, sw);
        int oks = solve_kahn4_c(g, indep_sp, ss);
        int ok_ri = okw && oks;
        uint64_t w_ri = 0;
        if (ok_ri) {
            for (i = 0; i < 4; i++) for (j = 0; j < 4; j++)
                w_ri = w_ri * 11ULL + (uint64_t)(sw[i][j] + ss[i][j] * 2);
        }
        REC(35 + r, ok_ri, w_ri);
    }

    /* CHK 39 */
    REC(39, dd_ok && dd_cnt == 100, (uint64_t)(dd_cnt * 100 + (dd_ok ? 1 : 0)));

    /* CHK 40: Constructive rank-2 Kahn solver across all 1296 grids on {0,1,2,3} */
    {
        int p4[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
        int i0, i1, i2, i3, r2_ok = 1, r2_cnt = 0, out[4];
        uint64_t w40 = 0;
        for (i0 = 0; i0 < 6; i0++)
          for (i1 = 0; i1 < 6; i1++)
            for (i2 = 0; i2 < 6; i2++)
              for (i3 = 0; i3 < 6; i3++) {
                  if (!solve_rank2_c(p4[i0][0],p4[i0][1],p4[i1][0],p4[i1][1],
                                     p4[i2][0],p4[i2][1],p4[i3][0],p4[i3][1],out)) {
                      r2_ok = 0;
                  } else {
                      if ((out[0]!=p4[i0][0] && out[0]!=p4[i0][1]) ||
                          (out[1]!=p4[i1][0] && out[1]!=p4[i1][1]) ||
                          (out[2]!=p4[i2][0] && out[2]!=p4[i2][1]) ||
                          (out[3]!=p4[i3][0] && out[3]!=p4[i3][1])) r2_ok = 0;
                      if (out[0]==out[1] || out[2]==out[3] || out[0]==out[2] || out[1]==out[3]) r2_ok = 0;
                      w40 = w40 * 5ULL + (uint64_t)(out[0] + out[1]*2 + out[2]*3 + out[3]*4);
                  }
                  r2_cnt++;
              }
        REC(40, r2_ok && r2_cnt == 1296, w40);
    }

    /* CHK 41: Rank-2 SBO Lemma on {0..5} */
    {
        int a1, a2, b1, b2, sbo2_ok = 1, sbo2_cnt = 0;
        uint64_t w41 = 0;
        for (a1 = 0; a1 < 6; a1++) for (a2 = 0; a2 < 6; a2++) if (a1 != a2)
            for (b1 = 0; b1 < 6; b1++) for (b2 = 0; b2 < 6; b2++) if (b1 != b2) {
                int id_ok = (a1 != b2 && a2 != b1);
                int sw_ok = (a1 != b1 && a2 != b2);
                if (!(id_ok || sw_ok)) sbo2_ok = 0;
                sbo2_cnt++;
                w41 = w41 * 7ULL + (uint64_t)(id_ok ? 1 : 2);
            }
        REC(41, sbo2_ok && sbo2_cnt == 900, w41);
    }

    /* CHK 42..48: Maximal simple rank-3 line families on 6 pts avoiding B1, B2 */
    {
        vl_n = 0;
        for (a = 0; a < 6; a++) for (b = a + 1; b < 6; b++) for (c = b + 1; c < 6; c++) {
            uint32_t m3 = mask3(a, b, c);
            if (m3 == 7u || m3 == 56u) continue;
            vl_lines[vl_n++] = m3;
        }
        for (a = 0; a < 6; a++) for (b = a + 1; b < 6; b++)
            for (c = b + 1; c < 6; c++) for (d = c + 1; d < 6; d++) {
                uint32_t m4 = mask4(a, b, c, d);
                if ((m4 & 7u) == 7u || (m4 & 56u) == 56u) continue;
                vl_lines[vl_n++] = m4;
            }
        for (i = 0; i < vl_n; i++)
            for (j = 0; j < vl_n; j++)
                vl_compat[i][j] = (popcnt_u32(vl_lines[i] & vl_lines[j]) <= 1) ? 1 : 0;
        mf_cnt = 0;
        find_max_fams_c(0, 0);

        CanonKey uniq_k[16];
        int uniq_c[16], nu = 0;
        for (i = 0; i < mf_cnt; i++) {
            CanonKey ck = canon_fam_c(mf_list[i], mf_len[i]);
            int found = -1;
            for (j = 0; j < nu; j++) if (cmp_key(&ck, &uniq_k[j]) == 0) { found = j; break; }
            if (found < 0) { uniq_k[nu] = ck; uniq_c[nu] = 1; nu++; }
            else uniq_c[found]++;
        }
        /* Sort uniq_k by cmp_key (which sorts by (len, arr)) */
        for (i = 0; i < nu; i++)
            for (j = i + 1; j < nu; j++)
                if (cmp_key(&uniq_k[j], &uniq_k[i]) < 0) {
                    CanonKey tk = uniq_k[i]; uniq_k[i] = uniq_k[j]; uniq_k[j] = tk;
                    int tc = uniq_c[i]; uniq_c[i] = uniq_c[j]; uniq_c[j] = tc;
                }
        REC(42, mf_cnt == 75 && nu == 4, (uint64_t)(mf_cnt * 100 + nu));

        int sbo_w[4], nsbo = 0, non_sbo_dep[4], nnon = 0;
        for (i = 0; i < nu; i++) {
            int dep3[64], dep_cnt = 0;
            for (k = 0; k < 64; k++) dep3[k] = 0;
            for (k = 0; k < uniq_k[i].len; k++) {
                uint32_t Lm = uniq_k[i].arr[k];
                for (a = 0; a < 6; a++) for (b = a + 1; b < 6; b++) for (c = b + 1; c < 6; c++) {
                    uint32_t tm = mask3(a, b, c);
                    if ((tm & Lm) == tm && !dep3[tm]) { dep3[tm] = 1; dep_cnt++; }
                }
            }
            int found_pi = -1;
            for (k = 0; k < 6; k++) {
                int pairs[3][2] = {{0, P3[k][0]+3}, {1, P3[k][1]+3}, {2, P3[k][2]+3}};
                int ok_p = 1, ba, bb, bc;
                for (ba = 0; ba < 2; ba++) for (bb = 0; bb < 2; bb++) for (bc = 0; bc < 2; bc++) {
                    uint32_t tm = (1u<<pairs[0][ba]) | (1u<<pairs[1][bb]) | (1u<<pairs[2][bc]);
                    if (dep3[tm]) ok_p = 0;
                }
                if (ok_p) { found_pi = k; break; }
            }
            if (found_pi >= 0) {
                sbo_w[nsbo++] = dep_cnt * 1000 + P3[found_pi][0]*100 + P3[found_pi][1]*10 + P3[found_pi][2];
            } else {
                non_sbo_dep[nnon++] = dep_cnt;
            }
        }
        for (i = 0; i < 3; i++) {
            if (i < nsbo) REC(43 + i, 1, (uint64_t)sbo_w[i]);
            else REC(43 + i, 0, 0ULL);
        }

        int osz[4];
        for (i = 0; i < nu && i < 4; i++) osz[i] = uniq_c[i];
        for (i = 0; i < 4; i++) for (j = i + 1; j < 4; j++)
            if (osz[j] < osz[i]) { int t = osz[i]; osz[i] = osz[j]; osz[j] = t; }
        int ok46 = (nu == 4 && osz[0]==9 && osz[1]==12 && osz[2]==18 && osz[3]==36);
        uint64_t w46 = (nu == 4) ? ((uint64_t)osz[0]*1000000ULL + (uint64_t)osz[1]*10000ULL + (uint64_t)osz[2]*100ULL + (uint64_t)osz[3]) : 0ULL;
        REC(46, ok46, w46);

        int mk4_tri[64];
        for (i = 0; i < 64; i++) mk4_tri[i] = 0;
        mk4_tri[mask3(0,1,3)] = 1; mk4_tri[mask3(0,2,4)] = 1;
        mk4_tri[mask3(1,4,5)] = 1; mk4_tri[mask3(2,3,5)] = 1;

        int sbo_fail = 0;
        uint64_t w47 = 0;
        for (k = 0; k < 6; k++) {
            int pairs[3][2] = {{0, P3[k][0]+3}, {1, P3[k][1]+3}, {2, P3[k][2]+3}};
            int bad_c = 0, ba, bb, bc;
            for (ba = 0; ba < 2; ba++) for (bb = 0; bb < 2; bb++) for (bc = 0; bc < 2; bc++) {
                uint32_t tm = (1u<<pairs[0][ba]) | (1u<<pairs[1][bb]) | (1u<<pairs[2][bc]);
                if (mk4_tri[tm]) bad_c++;
            }
            if (bad_c > 0) sbo_fail++;
            w47 = w47 * 10ULL + (uint64_t)bad_c;
        }
        REC(47, sbo_fail == 6, w47);

        int p1_mk4[3][2] = {{0,5},{1,4},{2,3}};
        int p2_mk4[3][2] = {{0,3},{1,5},{2,4}};
        int bp1 = 0, bp2 = 0, ok_p1 = 1, ok_p2 = 1, ba, bb, bc;
        for (ba = 0; ba < 2; ba++) for (bb = 0; bb < 2; bb++) for (bc = 0; bc < 2; bc++) {
            uint32_t m1 = (1u<<p1_mk4[0][ba])|(1u<<p1_mk4[1][bb])|(1u<<p1_mk4[2][bc]);
            uint32_t m2 = (1u<<p2_mk4[0][ba])|(1u<<p2_mk4[1][bb])|(1u<<p2_mk4[2][bc]);
            if (mk4_tri[m1]) {
                bp1++;
                if (!((ba==0 && bb==0 && bc==1) || (ba==0 && bb==1 && bc==0))) ok_p1 = 0;
            }
            if (mk4_tri[m2]) {
                bp2++;
                if (!(ba==1 && bb==1 && bc==0)) ok_p2 = 0;
            }
        }
        REC(48, nnon == 1 && non_sbo_dep[0] == 4 && bp1 == 2 && ok_p1 && bp2 == 1 && ok_p2,
            (uint64_t)(nnon * 100 + bp1 * 10 + bp2));

        /* CHK 49 & 50 */
        int solved_p2 = 0, misses[512], nmiss = 0, bits;
        for (bits = 0; bits < 512; bits++) {
            if (pairing_solves_mk4_c(p2_mk4, bits, mk4_tri)) solved_p2++;
            else misses[nmiss++] = bits;
        }
        int ms_ok = (nmiss == 6);
        uint64_t w49 = 0;
        for (k = 0; k < nmiss; k++) {
            bits = misses[k];
            w49 = w49 * 521ULL + (uint64_t)bits;
            for (i = 0; i < 3; i++) {
                int rs = ((bits>>(3*i))&1) + ((bits>>(3*i+1))&1) + ((bits>>(3*i+2))&1);
                int cs = ((bits>>i)&1) + ((bits>>(3+i))&1) + ((bits>>(6+i))&1);
                if (rs == 1 || cs == 1) ms_ok = 0;
            }
        }
        REC(49, solved_p2 == 506 && ms_ok, w49);

        int p1_fixes = 1;
        uint64_t w50 = 0;
        for (k = 0; k < nmiss; k++) {
            if (!pairing_solves_mk4_c(p1_mk4, misses[k], mk4_tri)) p1_fixes = 0;
            w50 = w50 * 31ULL + (uint64_t)misses[k];
        }
        REC(50, p1_fixes && nmiss == 6, w50);

        /* CHK 51: Exhaustive 65,536 binary 4x4 grids on M_4^sp */
        {
            int sbo_sp[4][2] = {{0,5},{2,7},{4,1},{6,3}};
            int lat4[4][4] = {{0,1,2,3},{1,0,3,2},{2,3,0,1},{3,2,1,0}};
            int ok_65k = 1;
            uint64_t w51 = 0;
            for (bits = 0; bits < 65536; bits++) {
                for (i = 0; i < 4; i++) {
                    uint32_t rm = 0, cm = 0;
                    for (j = 0; j < 4; j++) {
                        int br = (bits >> (4 * i + j)) & 1;
                        int bc_v = (bits >> (4 * j + i)) & 1;
                        rm |= (1u << sbo_sp[lat4[i][j]][br]);
                        cm |= (1u << sbo_sp[lat4[j][i]][bc_v]);
                    }
                    if (!indep_sp[rm] || !indep_sp[cm]) { ok_65k = 0; break; }
                }
                if (!ok_65k) break;
                if ((bits & 255) == 0) w51 = w51 * 13ULL + (uint64_t)(bits + 1);
            }
            REC(51, ok_65k, w51);
        }

        /* CHK 52: Simplification equivalence across 200 parallel-extended cases */
        {
            int simp_ok = 1, seed;
            uint64_t w52 = 0;
            for (seed = 0; seed < 200; seed++) {
                int bt = (seed * 73 + 19) & 511;
                int found_p = -1, found_l = -1, pi, li;
                for (pi = 0; pi < 2 && found_p < 0; pi++) {
                    const int (*pr)[2] = (pi == 0) ? p2_mk4 : p1_mk4;
                    for (li = 0; li < 12; li++) {
                        int ok = 1;
                        for (i = 0; i < 3; i++) {
                            uint32_t rm = 0, cm = 0;
                            for (j = 0; j < 3; j++) {
                                int br = (bt >> (3 * i + j)) & 1;
                                int bc_v = (bt >> (3 * j + i)) & 1;
                                rm |= (1u << pr[LATIN3[li][i][j]][br]);
                                cm |= (1u << pr[LATIN3[li][j][i]][bc_v]);
                            }
                            if (mk4_tri[rm] || mk4_tri[cm]) { ok = 0; break; }
                        }
                        if (ok) { found_p = pi; found_l = li; break; }
                    }
                }
                if (found_p < 0) simp_ok = 0;
                else {
                    const int (*pr)[2] = (found_p == 0) ? p2_mk4 : p1_mk4;
                    for (i = 0; i < 3; i++) {
                        uint32_t rm = 0, cm = 0;
                        for (j = 0; j < 3; j++) {
                            int br = (bt >> (3 * i + j)) & 1;
                            int bc_v = (bt >> (3 * j + i)) & 1;
                            int er = pr[LATIN3[found_l][i][j]][br] + 6 * ((seed + i + j) & 1);
                            int ec = pr[LATIN3[found_l][j][i]][bc_v] + 6 * ((seed + j + i) & 1);
                            rm |= (1u << (er % 6));
                            cm |= (1u << (ec % 6));
                        }
                        if (popcnt_u32(rm) != 3 || mk4_tri[rm] || popcnt_u32(cm) != 3 || mk4_tri[cm]) simp_ok = 0;
                    }
                    w52 = w52 * 17ULL + (uint64_t)bt;
                }
            }
            REC(52, simp_ok, w52);
        }
    }

    /* CHK 53: Catalan identities m=2..12 */
    {
        int cat_ok = 1;
        uint64_t w53 = 0;
        for (m = 2; m <= 12; m++) {
            uint64_t B = binom_u64(2 * m, m);
            uint64_t Bm1 = binom_u64(2 * m, m - 1);
            uint64_t Cm = B / (uint64_t)(m + 1);
            if ((uint64_t)(m + 1) * Cm != B || (uint64_t)m * B != (uint64_t)(m + 1) * Bm1) cat_ok = 0;
            w53 = w53 * 31ULL + (Cm & 65535ULL);
        }
        REC(53, cat_ok, w53);
    }

    /* CHK 54: Strict Catalan/Johnson deficit m=3..12 */
    {
        int def_ok = 1;
        uint64_t w54 = 0;
        uint64_t B2c = binom_u64(4, 2);
        uint64_t C2 = B2c / 3ULL;
        if (2ULL * C2 + 2ULL != B2c) def_ok = 0;
        for (m = 3; m <= 12; m++) {
            uint64_t B = binom_u64(2 * m, m);
            uint64_t Cm = B / (uint64_t)(m + 1);
            if (B <= 2ULL + 2ULL * Cm) def_ok = 0;
            else {
                uint64_t def = B - 2ULL - 2ULL * Cm;
                w54 = w54 * 23ULL + (def & 65535ULL);
            }
        }
        if (neg_mode == 3) def_ok = 0;
        REC(54, def_ok, w54);
    }

    /* CHK 55: independence number of J(4,2) = 2 */
    {
        uint32_t v42[6];
        int nv = 0, sub, indep42 = 0;
        for (a = 0; a < 4; a++) for (b = a + 1; b < 4; b++) v42[nv++] = (1u<<a)|(1u<<b);
        for (sub = 0; sub < 64; sub++) {
            uint32_t vs[6];
            int ns = 0, ok_is = 1;
            for (i = 0; i < 6; i++) if ((sub >> i) & 1) vs[ns++] = v42[i];
            for (i = 0; i < ns; i++) for (j = i + 1; j < ns; j++)
                if (popcnt_u32(vs[i] & vs[j]) > 0) ok_is = 0;
            if (ok_is && ns > indep42) indep42 = ns;
        }
        REC(55, indep42 == 2, (uint64_t)(indep42 * 10 + 4));
    }

    /* CHK 56: independence number of J(6,3) = 4 */
    {
        uint32_t v63[20];
        int nv = 0;
        for (a = 0; a < 6; a++) for (b = a + 1; b < 6; b++) for (c = b + 1; c < 6; c++)
            v63[nv++] = mask3(a, b, c);
        for (i = 0; i < 20; i++) {
            adj63[i] = 0;
            for (j = 0; j < 20; j++)
                if (i != j && popcnt_u32(v63[i] & v63[j]) == 2) adj63[i] |= (1u << j);
        }
        best_a63 = 0;
        mis63_c(0, (1u << 20) - 1u);
        REC(56, best_a63 == 4, (uint64_t)(best_a63 * 100 + (18 - 2 * best_a63)));
    }

    /* CHK 57: Compatible extra CHs for M_4^sp avoiding B1..B4 */
    {
        uint32_t ub[4] = {mask4(0,2,4,6), mask4(1,3,4,6), mask4(0,2,5,7), mask4(1,3,5,7)};
        uint32_t ce[70];
        int nce = 0;
        for (i = 0; i < 70; i++) {
            uint32_t cm = mask4(comb8_4[i][0], comb8_4[i][1], comb8_4[i][2], comb8_4[i][3]);
            int ok_c = 1;
            if (is_ch8[cm]) continue;
            for (k = 0; k < 4; k++) if (cm == ub[k]) ok_c = 0;
            if (!ok_c) continue;
            for (k = 0; k < 8; k++) if (popcnt_u32(cm & ch8_masks[k]) > 2) { ok_c = 0; break; }
            if (ok_c) ce[nce++] = cm;
        }
        int c57 = (nce == 2 && ce[0] == 15u && ce[1] == 240u);
        REC(57, c57, (uint64_t)(nce * 1000 + (nce > 0 ? (int)ce[0] : 0)));
    }

    /* CHK 58: 9-CH and 10-CH extensions unsolvable + Ingleton on 105 quadruples */
    {
        uint32_t p8[28];
        int np8 = 0, ex_mode, ok_910 = 1;
        uint64_t w58 = 0;
        for (a = 0; a < 8; a++) for (b = a + 1; b < 8; b++) p8[np8++] = (1u<<a)|(1u<<b);
        for (ex_mode = 0; ex_mode < 2; ex_mode++) {
            int ch_e[256], ind_e[256], dummy[4][4], q_cnt = 0;
            for (i = 0; i < 256; i++) ch_e[i] = is_ch8[i];
            ch_e[15] = 1;
            if (ex_mode == 1) ch_e[240] = 1;
            for (i = 0; i < 256; i++) {
                int bc = popcnt_u32((uint32_t)i);
                ind_e[i] = (bc < 4 || (bc == 4 && !ch_e[i])) ? 1 : 0;
            }
            if (solve_kahn4_c(hgrid4, ind_e, dummy)) ok_910 = 0;
            for (i = 0; i < np8; i++) {
                uint32_t A = p8[i];
                for (j = i + 1; j < np8; j++) {
                    uint32_t B = p8[j];
                    if (A & B) continue;
                    uint32_t AB = A | B;
                    for (k = 0; k < np8; k++) {
                        uint32_t C = p8[k];
                        if (AB & C) continue;
                        uint32_t D = 255u ^ (AB | C);
                        if (C < D) {
                            #define RK_E(mm) (popcnt_u32(mm) <= 3 ? popcnt_u32(mm) : (popcnt_u32(mm) == 4 ? (ch_e[(mm)] ? 3 : 4) : 4))
                            int lhs = RK_E(A) + RK_E(B) + RK_E(AB|C) + RK_E(AB|D) + RK_E(C|D);
                            int rhs = RK_E(AB) + RK_E(A|C) + RK_E(A|D) + RK_E(B|C) + RK_E(B|D);
                            #undef RK_E
                            if (lhs > rhs) ok_910 = 0;
                            q_cnt++;
                        }
                    }
                }
            }
            w58 = w58 * 1000ULL + (uint64_t)q_cnt;
        }
        REC(58, ok_910, w58);
    }

    /* CHK 59: List-size-n razor-sharpness on W_4 over Z */
    {
        static const int64_t w4_vecs[9][4] = {
            {1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1},
            {-1,1,0,0},{0,-1,1,0},{0,0,-1,1},{1,0,0,-1},
            {1,0,1,0}
        };
        static const int sol_s[4][4] = {
            {8,1,4,6}, {5,3,1,7}, {7,5,3,1}, {2,7,5,3}
        };
        int ok59 = 1;
        uint64_t w59 = 0;
        for (i = 0; i < 4; i++) {
            for (j = 0; j < 4; j++) {
                int e = sol_s[i][j], found = 0;
                for (k = 0; k < 4; k++) if (hgrid4[i][j][k] == e) found = 1;
                if (i == 0 && j == 0 && e == 8) found = 1;
                if (!found) ok59 = 0;
            }
            int64_t dr = det4_int(w4_vecs, sol_s[i][0], sol_s[i][1], sol_s[i][2], sol_s[i][3]);
            int64_t dc = det4_int(w4_vecs, sol_s[0][i], sol_s[1][i], sol_s[2][i], sol_s[3][i]);
            if (dr == 0 || dc == 0) ok59 = 0;
            w59 = w59 * 31ULL + (uint64_t)(dr >= 0 ? dr : -dr) + (uint64_t)(dc >= 0 ? dc : -dc) * 3ULL;
        }
        REC(59, ok59, w59);
    }

    /* CHK 60 */
    {
        int p59 = 0;
        for (i = 1; i <= 59; i++) if (res_ok[i]) p59++;
        REC(60, p59 == 59, (uint64_t)p59);
    }

    int total_pass = 0;
    for (i = 1; i <= 60; i++) {
        if (res_ok[i]) total_pass++;
        printf("CHK %02d %s %llu\n", i, res_ok[i] ? "PASS" : "FAIL", (unsigned long long)res_w[i]);
    }
    printf("SUMMARY CHECKS=%d/60 STATUS=%s FNV1A_64=%016llx\n",
           total_pass, (total_pass == 60) ? "PASS_ALL" : "FAIL", (unsigned long long)h);
    return (total_pass == 60) ? 0 : 1;
}
