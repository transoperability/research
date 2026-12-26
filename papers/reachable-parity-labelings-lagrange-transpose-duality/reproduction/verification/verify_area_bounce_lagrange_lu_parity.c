/*
 * Float-free ISO C99 verifier
 * Target: Einar Steingrimsson, arXiv:2612.37690v1 (2026-12-22)
 * Bit-for-bit cross-language synchronized with verify_area_bounce_lagrange_lu_parity.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define GL3_RIGID_COUNT 48
#define GL4_MAX_B_COUNT 16
#define INV_N6_EXACT 196608

static uint64_t fnv1a_state = 14695981039346656037ULL;

static void emit_line(const char *line) {
    puts(line);
    for (const unsigned char *p = (const unsigned char *)line; *p; ++p) {
        fnv1a_state ^= (uint64_t)(*p);
        fnv1a_state *= 1099511628211ULL;
    }
    fnv1a_state ^= (uint64_t)'\n';
    fnv1a_state *= 1099511628211ULL;
}

static void fail_exit(const char *msg) {
    fprintf(stderr, "VERIFY_FAIL: %s\n", msg);
    exit(1);
}

static int popcnt_u32(unsigned int x) {
    int c = 0;
    while (x) {
        x &= x - 1U;
        c++;
    }
    return c;
}

static int ctz_u32(unsigned int x) {
    int c = 0;
    while ((x & 1U) == 0U) {
        x >>= 1U;
        c++;
    }
    return c;
}

static int det_f2(const unsigned int *rows, int k) {
    unsigned int a[8];
    for (int i = 0; i < k; ++i) a[i] = rows[i];
    for (int col = 0; col < k; ++col) {
        int piv = -1;
        for (int r = col; r < k; ++r) {
            if ((a[r] >> col) & 1U) {
                piv = r;
                break;
            }
        }
        if (piv < 0) return 0;
        if (piv != col) {
            unsigned int t = a[col];
            a[col] = a[piv];
            a[piv] = t;
        }
        for (int r = col + 1; r < k; ++r) {
            if ((a[r] >> col) & 1U) a[r] ^= a[col];
        }
    }
    return 1;
}

static void lu_count_and_supp(const unsigned int *C, int m, int *out_b, int *out_s) {
    int full = 1 << m;
    int memo_b[64];
    int memo_s[64];
    for (int i = 0; i < full; ++i) {
        memo_b[i] = 0;
        memo_s[i] = 0;
    }
    memo_b[0] = 1;
    memo_s[0] = 1;
    for (int j = 1; j <= m; ++j) {
        unsigned int col_mask = (1U << (j - 1)) - 1U;
        for (int mask = 1; mask < full; ++mask) {
            if (popcnt_u32((unsigned int)mask) != j) continue;
            int rows[8];
            int nr = 0;
            for (int i = 0; i < m; ++i) {
                if ((mask >> i) & 1) rows[nr++] = i;
            }
            int tb = 0, ts = 0;
            for (int ir = 0; ir < j; ++ir) {
                int r = rows[ir];
                int ok = 1;
                if (j > 1) {
                    unsigned int sub[8];
                    int ns = 0;
                    for (int ii = 0; ii < j; ++ii) {
                        if (ii != ir) sub[ns++] = C[rows[ii]] & col_mask;
                    }
                    ok = det_f2(sub, j - 1);
                }
                if (ok) {
                    int sm = mask ^ (1 << r);
                    tb += memo_b[sm];
                    if ((C[r] >> (j - 1)) & 1U) ts += memo_s[sm];
                }
            }
            memo_b[mask] = tb;
            memo_s[mask] = ts;
        }
    }
    *out_b = memo_b[full - 1];
    *out_s = memo_s[full - 1];
}

/* Partition table for degrees d = 0..15 (partitions of d <= 8 used in Gate 1, up to d=15 for n=6) */
typedef struct {
    int len;
    int parts[16];
} Part;

static int part_cmp_desc(const Part *a, const Part *b) {
    int ml = a->len < b->len ? a->len : b->len;
    for (int i = 0; i < ml; ++i) {
        if (a->parts[i] != b->parts[i]) return (a->parts[i] > b->parts[i]) ? -1 : 1;
    }
    if (a->len != b->len) return (a->len > b->len) ? -1 : 1;
    return 0;
}

static Part part_merge(const Part *a, const Part *b) {
    Part r;
    int i = 0, j = 0, k = 0;
    while (i < a->len && j < b->len) {
        if (a->parts[i] >= b->parts[j]) r.parts[k++] = a->parts[i++];
        else r.parts[k++] = b->parts[j++];
    }
    while (i < a->len) r.parts[k++] = a->parts[i++];
    while (j < b->len) r.parts[k++] = b->parts[j++];
    r.len = k;
    return r;
}

/* Indexed partition tables for d = 0..15 (max p(15) = 176 <= 256) */
static Part g_parts[16][256];
static int g_part_cnt[16];

static void gen_parts_rec(int d, int rem, int max_p, int *cur, int clen) {
    if (rem == 0) {
        int idx = g_part_cnt[d]++;
        g_parts[d][idx].len = clen;
        for (int i = 0; i < clen; ++i) g_parts[d][idx].parts[i] = cur[i];
        return;
    }
    int hi = rem < max_p ? rem : max_p;
    for (int p = hi; p >= 1; --p) {
        cur[clen] = p;
        gen_parts_rec(d, rem - p, p, cur, clen + 1);
    }
}

static void init_partitions(void) {
    int cur[16];
    for (int d = 0; d <= 15; ++d) {
        g_part_cnt[d] = 0;
        gen_parts_rec(d, d, d, cur, 0);
    }
}

static int find_part(int d, const Part *p) {
    int lo = 0, hi = g_part_cnt[d] - 1;
    while (lo <= hi) {
        int mid = (lo + hi) >> 1;
        int cmp = part_cmp_desc(&g_parts[d][mid], p);
        if (cmp == 0) return mid;
        if (cmp < 0) lo = mid + 1;
        else hi = mid - 1;
    }
    fail_exit("partition not found");
    return -1;
}

/* Fixed-size 256-bit polynomial bitset over partitions of degree d (d <= 15 => <= 176 bits) */
typedef struct {
    uint64_t w[3];
} Poly256;

static Poly256 poly_zero(void) {
    Poly256 z;
    z.w[0] = 0ULL; z.w[1] = 0ULL; z.w[2] = 0ULL;
    return z;
}

static int poly_is_zero(Poly256 p) {
    return (p.w[0] | p.w[1] | p.w[2]) == 0ULL;
}

static int poly_eq(Poly256 a, Poly256 b) {
    return a.w[0] == b.w[0] && a.w[1] == b.w[1] && a.w[2] == b.w[2];
}

static Poly256 poly_xor(Poly256 a, Poly256 b) {
    Poly256 r;
    r.w[0] = a.w[0] ^ b.w[0];
    r.w[1] = a.w[1] ^ b.w[1];
    r.w[2] = a.w[2] ^ b.w[2];
    return r;
}

static void poly_flip(Poly256 *p, int bit) {
    p->w[bit >> 6] ^= (1ULL << (bit & 63));
}

static int poly_get(Poly256 p, int bit) {
    return (int)((p.w[bit >> 6] >> (bit & 63)) & 1ULL);
}

static int poly_lead_bit(Poly256 p) {
    for (int k = 0; k < 3; ++k) {
        if (p.w[k] != 0ULL) {
            uint64_t x = p.w[k];
            int c = 0;
            while ((x & 1ULL) == 0ULL) {
                x >>= 1U;
                c++;
            }
            return (k << 6) + c;
        }
    }
    return -1;
}

static int poly_popcount(Poly256 p) {
    int c = 0;
    for (int k = 0; k < 3; ++k) {
        uint64_t x = p.w[k];
        while (x) {
            x &= x - 1ULL;
            c++;
        }
    }
    return c;
}

/* Multiply two homogeneous polynomials of degrees d1 and d2 (d1 + d2 <= 15) */
static Poly256 poly_mul_hom(Poly256 a, int d1, Poly256 b, int d2) {
    Poly256 r = poly_zero();
    if (poly_is_zero(a) || poly_is_zero(b)) return r;
    int d = d1 + d2;
    int n1 = g_part_cnt[d1];
    int n2 = g_part_cnt[d2];
    for (int i = 0; i < n1; ++i) {
        if (!poly_get(a, i)) continue;
        for (int j = 0; j < n2; ++j) {
            if (!poly_get(b, j)) continue;
            Part m = part_merge(&g_parts[d1][i], &g_parts[d2][j]);
            int idx = find_part(d, &m);
            poly_flip(&r, idx);
        }
    }
    return r;
}

/* Lagrange inversion tz[1..10] where tz[k] is homogeneous of degree k */
static Poly256 g_tz[11];

static void compute_lagrange_inv_c(int max_k) {
    Poly256 U[12];
    for (int i = 0; i <= max_k + 1; ++i) U[i] = poly_zero();
    poly_flip(&U[1], 0); /* degree 0: empty partition at index 0 */
    for (int m = 1; m <= max_k; ++m) {
        Poly256 acc = poly_zero();
        Poly256 P[12];
        for (int i = 0; i <= m + 1; ++i) P[i] = poly_zero();
        poly_flip(&P[0], 0);
        for (int r = 1; r <= m + 1; ++r) {
            Poly256 Pn[12];
            for (int i = 0; i <= m + 1; ++i) Pn[i] = poly_zero();
            /* Note: P[a] is homogeneous of degree (a - (r - 1)) when a >= r - 1; U[b] of degree b - 1 */
            for (int a = r - 1; a <= m + 1; ++a) {
                if (poly_is_zero(P[a])) continue;
                int da = a - (r - 1);
                for (int b = 1; b <= m + 1 - a; ++b) {
                    if (poly_is_zero(U[b])) continue;
                    int db = b - 1;
                    Poly256 pr = poly_mul_hom(P[a], da, U[b], db);
                    Pn[a + b] = poly_xor(Pn[a + b], pr);
                }
            }
            for (int i = 0; i <= m + 1; ++i) P[i] = Pn[i];
            if (r >= 2) {
                int k = r - 1;
                if (k <= m && !poly_is_zero(P[m + 1])) {
                    /* P[m + 1] has degree (m + 1) - r = m - k */
                    Poly256 zk = poly_zero();
                    Part pk; pk.len = 1; pk.parts[0] = k;
                    poly_flip(&zk, find_part(k, &pk));
                    Poly256 term = poly_mul_hom(zk, k, P[m + 1], m - k);
                    acc = poly_xor(acc, term);
                }
            }
        }
        U[m + 1] = acc;
        g_tz[m] = acc;
    }
}

static Poly256 phi_mon_c(int d, int pidx) {
    Poly256 res = poly_zero();
    poly_flip(&res, 0);
    int cur_d = 0;
    const Part *p = &g_parts[d][pidx];
    for (int i = 0; i < p->len; ++i) {
        int k = p->parts[i];
        res = poly_mul_hom(res, cur_d, g_tz[k], k);
        cur_d += k;
    }
    return res;
}

static Poly256 phi_poly_c(Poly256 S, int d) {
    Poly256 out = poly_zero();
    int np = g_part_cnt[d];
    for (int i = 0; i < np; ++i) {
        if (poly_get(S, i)) {
            out = poly_xor(out, phi_mon_c(d, i));
        }
    }
    return out;
}

/* Local odd partitions cache for y = 0..6, t = 0..15 */
static Poly256 g_loc[7][16];

static void loc_bt(int ry, int rt, int *cur, int clen, int orig_t, Poly256 *dst) {
    if (ry == 1) {
        Part p;
        int arr[16];
        int k = clen;
        for (int i = 0; i < clen; ++i) arr[i] = cur[i];
        if (rt > 0) arr[k++] = rt;
        /* insertion sort desc */
        for (int i = 1; i < k; ++i) {
            int v = arr[i], j = i - 1;
            while (j >= 0 && arr[j] < v) { arr[j + 1] = arr[j]; j--; }
            arr[j + 1] = v;
        }
        p.len = k;
        for (int i = 0; i < k; ++i) p.parts[i] = arr[i];
        poly_flip(dst, find_part(orig_t, &p));
        return;
    }
    for (int v = 0; v <= rt; ++v) {
        if (v > 0) cur[clen] = v;
        loc_bt(ry - 1, rt - v, cur, v > 0 ? clen + 1 : clen, orig_t, dst);
    }
}

static void init_local_cache(void) {
    int cur[16];
    for (int y = 0; y <= 6; ++y) {
        for (int t = 0; t <= 15; ++t) {
            g_loc[y][t] = poly_zero();
            if (y == 0) {
                if (t == 0) poly_flip(&g_loc[y][t], 0);
            } else {
                loc_bt(y, t, cur, 0, t, &g_loc[y][t]);
            }
        }
    }
}

/* Compute J(pts, n) as Poly256 of degree d = n*(n-1)/2 - A - B */
typedef struct {
    int x, y;
} Pt;

static void J_bt(int i, int m, int used, const int *px, const int *py, const int *pstart,
                 const int *avail, Poly256 cur_poly, int cur_d, Poly256 *acc) {
    if (i == m) {
        *acc = poly_xor(*acc, cur_poly);
        return;
    }
    for (int j = 0; j < m; ++j) {
        if ((used >> j) & 1) continue;
        int s = avail[j];
        if (s < pstart[i]) continue;
        int t = s - pstart[i];
        Poly256 lp = g_loc[py[i]][t];
        if (poly_is_zero(lp)) continue;
        Poly256 nxt = poly_mul_hom(cur_poly, cur_d, lp, t);
        J_bt(i + 1, m, used | (1 << j), px, py, pstart, avail, nxt, cur_d + t, acc);
    }
}

static Poly256 J_of_points_c(const Pt *pts, int n, int *out_d) {
    unsigned int row0 = 0U;
    int px[8], py[8], pstart[8];
    int m = 0;
    int sum_xy = 0;
    for (int i = 0; i < n; ++i) {
        sum_xy += pts[i].x + pts[i].y;
        if (pts[i].y == 0) {
            if (pts[i].x >= n || ((row0 >> pts[i].x) & 1U)) {
                *out_d = -1;
                return poly_zero();
            }
            row0 |= (1U << pts[i].x);
        } else {
            px[m] = pts[i].x;
            py[m] = pts[i].y;
            pstart[m] = pts[i].x + pts[i].y;
            m++;
        }
    }
    int d = (n * (n - 1)) / 2 - sum_xy;
    *out_d = d;
    if (d < 0) return poly_zero();
    int avail[8], na = 0;
    for (int s = 0; s < n; ++s) {
        if (((row0 >> s) & 1U) == 0U) avail[na++] = s;
    }
    if (na != m) return poly_zero();
    Poly256 one = poly_zero();
    poly_flip(&one, 0);
    Poly256 acc = poly_zero();
    J_bt(0, m, 0, px, py, pstart, avail, one, 0, &acc);
    return acc;
}

/* Dyck path generation */
typedef struct {
    int e[8];
    int A, B, d, tne;
    Poly256 J;
} DyckItem;

static DyckItem g_dyck[200];
static int g_dyck_cnt;

static void gen_dyck_rec(int n, int idx, int prev, int *cur) {
    if (idx == n) {
        DyckItem *it = &g_dyck[g_dyck_cnt++];
        int A = 0;
        for (int j = 0; j < n; ++j) {
            it->e[j] = cur[j];
            A += cur[j] - (j + 1);
        }
        int qs[10]; int nq = 1; qs[0] = n;
        while (qs[nq - 1] > 0) {
            int q = qs[nq - 1], cnt = 0;
            for (int j = 0; j < n; ++j) if (cur[j] < q) cnt++;
            qs[nq++] = cnt;
        }
        int B = 0;
        for (int i = 1; i < nq - 1; ++i) B += qs[i];
        Pt pts[8]; int np = 0;
        for (int i = 0; i < nq - 1; ++i) {
            int qi = qs[i], qn = qs[i + 1], hi = qi - qn;
            for (int r = 1; r <= hi; ++r) {
                pts[np].x = cur[qn + r - 1] - qi + r - 1;
                pts[np].y = i;
                np++;
            }
        }
        /* trailing NE count */
        int word[20], wl = 0, y = 0;
        for (int j = 0; j < n; ++j) {
            while (y < cur[j]) { word[wl++] = 1; y++; }
            word[wl++] = 0;
        }
        int tne = 0;
        while (wl >= 2 && word[wl - 2] == 1 && word[wl - 1] == 0) { tne++; wl -= 2; }
        it->A = A; it->B = B; it->tne = tne;
        it->J = J_of_points_c(pts, n, &it->d);
        return;
    }
    int start = (idx == n - 1) ? n : (prev >= idx + 1 ? prev : idx + 1);
    for (int v = start; v <= n; ++v) {
        cur[idx] = v;
        gen_dyck_rec(n, idx + 1, v, cur);
    }
}

/* RREF basis of a list of Poly256 vectors */
typedef struct {
    int rank;
    int piv_cols[16];
    Poly256 basis[16];
} RRef;

static RRef compute_rref(const Poly256 *vecs, int nv) {
    RRef R;
    R.rank = 0;
    int piv_col[16];
    Poly256 piv_vec[16];
    int np = 0;
    for (int i = 0; i < nv; ++i) {
        Poly256 cur = vecs[i];
        while (!poly_is_zero(cur)) {
            int c = poly_lead_bit(cur);
            int found = -1;
            for (int k = 0; k < np; ++k) {
                if (piv_col[k] == c) { found = k; break; }
            }
            if (found < 0) {
                piv_col[np] = c;
                piv_vec[np] = cur;
                np++;
                break;
            }
            cur = poly_xor(cur, piv_vec[found]);
        }
    }
    /* sort by piv_col ascending */
    for (int i = 0; i < np; ++i) {
        for (int j = i + 1; j < np; ++j) {
            if (piv_col[j] < piv_col[i]) {
                int tc = piv_col[i]; piv_col[i] = piv_col[j]; piv_col[j] = tc;
                Poly256 tv = piv_vec[i]; piv_vec[i] = piv_vec[j]; piv_vec[j] = tv;
            }
        }
    }
    /* back-substitute to canonical RREF */
    for (int i = np - 1; i >= 0; --i) {
        for (int j = 0; j < i; ++j) {
            if (poly_get(piv_vec[j], piv_col[i])) {
                piv_vec[j] = poly_xor(piv_vec[j], piv_vec[i]);
            }
        }
    }
    R.rank = np;
    for (int i = 0; i < np; ++i) {
        R.piv_cols[i] = piv_col[i];
        R.basis[i] = piv_vec[i];
    }
    return R;
}

static int rref_eq(const RRef *a, const RRef *b) {
    if (a->rank != b->rank) return 0;
    for (int i = 0; i < a->rank; ++i) {
        if (a->piv_cols[i] != b->piv_cols[i]) return 0;
        if (!poly_eq(a->basis[i], b->basis[i])) return 0;
    }
    return 1;
}

/* Enumerate LU-admissible inv_sigs for m <= 4 */
static int g_invsigs[24][4];
static int g_n_invsigs;

static void enum_lu_bt(const unsigned int *C, int m, int mask, int j, int *buf) {
    if (j == 0) {
        for (int i = 0; i < m; ++i) g_invsigs[g_n_invsigs][i] = buf[i];
        g_n_invsigs++;
        return;
    }
    int rows[4], nr = 0;
    for (int i = 0; i < m; ++i) if ((mask >> i) & 1) rows[nr++] = i;
    unsigned int col_mask = (1U << (j - 1)) - 1U;
    for (int ir = 0; ir < j; ++ir) {
        int r = rows[ir];
        int ok = 1;
        if (j > 1) {
            unsigned int sub[4]; int ns = 0;
            for (int ii = 0; ii < j; ++ii) if (ii != ir) sub[ns++] = C[rows[ii]] & col_mask;
            ok = det_f2(sub, j - 1);
        }
        if (ok) {
            buf[j - 1] = r;
            enum_lu_bt(C, m, mask ^ (1 << r), j - 1, buf);
        }
    }
}

/* Gate 4 helper: all n-point diagrams for n = 2..5 */
static Poly256 g_all_v[16][16][400];
static int g_all_cnt[16][16];
static Pt g_grid[20];
static int g_G;

static void gen_sub_c(int n, int start, Pt *chosen, int clen) {
    if (clen == n) {
        int A = 0, B = 0;
        for (int i = 0; i < n; ++i) { A += chosen[i].x; B += chosen[i].y; }
        int d = 0;
        Poly256 J = J_of_points_c(chosen, n, &d);
        if (!poly_is_zero(J)) {
            int c = g_all_cnt[A][B];
            if (c < 400) {
                g_all_v[A][B][c] = J;
                g_all_cnt[A][B] = c + 1;
            }
        }
        return;
    }
    int rem = n - clen;
    for (int idx = start; idx <= g_G - rem; ++idx) {
        chosen[clen] = g_grid[idx];
        gen_sub_c(n, idx + 1, chosen, clen + 1);
    }
}

static int dyck_item_less(const DyckItem *a, const DyckItem *b, int n) {
    if (a->tne != b->tne) return a->tne > b->tne;
    for (int i = 0; i < n; ++i) {
        if (a->e[i] != b->e[i]) return a->e[i] < b->e[i];
    }
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 2 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = (argc >= 3) ? atoi(argv[2]) : 1;
    }

    char buf[256];
    init_partitions();
    compute_lagrange_inv_c(10);
    init_local_cache();

    emit_line("TARGET=arXiv:2612.37690v1");

    /* GATE 1 */
    int inv_checks = 0;
    for (int d = 1; d <= 8; ++d) {
        for (int i = 0; i < g_part_cnt[d]; ++i) {
            Poly256 im = phi_mon_c(d, i);
            if (neg_mode == 1 && d == 3 && i == 0) {
                im = poly_zero();
                poly_flip(&im, 1); /* tamper */
            }
            if (poly_is_zero(im) || poly_lead_bit(im) != i) {
                fail_exit("Phi unitriangularity failed");
            }
            Poly256 im2 = phi_poly_c(im, d);
            Poly256 expected = poly_zero();
            poly_flip(&expected, i);
            if (!poly_eq(im2, expected)) {
                fail_exit("Phi^2 != id");
            }
            inv_checks++;
        }
    }
    /* Section 2.1 exact duality: d = 5 partitions in lex order: 0:5, 1:41, 2:32, 3:311, 4:221, 5:2111, 6:11111 */
    Poly256 JP = poly_zero(), JQ = poly_zero(), JPp = poly_zero(), JQp = poly_zero();
    poly_flip(&JP, 1); poly_flip(&JP, 2); poly_flip(&JP, 3); poly_flip(&JP, 4);
    poly_flip(&JQ, 3);
    poly_flip(&JPp, 1); poly_flip(&JPp, 2); poly_flip(&JPp, 3); poly_flip(&JPp, 4); poly_flip(&JPp, 5); poly_flip(&JPp, 6);
    poly_flip(&JQp, 3); poly_flip(&JQp, 5); poly_flip(&JQp, 6);
    if (!poly_eq(phi_poly_c(JP, 5), JPp) || !poly_eq(phi_poly_c(JQ, 5), JQp)) {
        fail_exit("Section 2.1 Phi exact duality failed");
    }
    snprintf(buf, sizeof(buf),
             "GATE1_LAGRANGE_INVOLUTION checks=%d tz7_terms=%d tz8_terms=%d sec21_exact=1 status=PASS",
             inv_checks, poly_popcount(g_tz[7]), poly_popcount(g_tz[8]));
    emit_line(buf);

    /* GATE 2: Exhaustive GL_3(F_2) + GL_4(F_2) */
    int gl3_cnt = 0, gl3_c1 = 0, gl3_c2 = 0, gl3_c4 = 0;
    for (unsigned int r0 = 1; r0 < 8; ++r0) {
        for (unsigned int r1 = 1; r1 < 8; ++r1) {
            if (r1 == r0) continue;
            for (unsigned int r2 = 1; r2 < 8; ++r2) {
                unsigned int mat[3] = {r0, r1, r2};
                if (!det_f2(mat, 3)) continue;
                gl3_cnt++;
                int b = 0, s = 0;
                lu_count_and_supp(mat, 3, &b, &s);
                int l0 = ctz_u32(r0), l1 = ctz_u32(r1), l2 = ctz_u32(r2);
                int distinct = (l0 != l1 && l0 != l2 && l1 != l2) ? 1 : 0;
                if ((b == 1 ? 1 : 0) != distinct) fail_exit("GL3 rigidity failed");
                if (!(b == 1 || (b >= 2 && (b & 1) == 0))) fail_exit("GL3 even/1 parity failed");
                if ((s & 1) != 1) fail_exit("GL3 odd support parity failed");
                if (b == 1) gl3_c1++;
                else if (b == 2) gl3_c2++;
                else if (b == 4) gl3_c4++;
                else fail_exit("GL3 unexpected |B|");
            }
        }
    }
    int exp_gl3_rigid = GL3_RIGID_COUNT;
    if (neg_mode == 2) exp_gl3_rigid = 49;
    if (!(gl3_cnt == 168 && gl3_c1 == exp_gl3_rigid && gl3_c2 == 72 && gl3_c4 == 48)) {
        fail_exit("GL3 distribution mismatch");
    }

    int gl4_cnt = 0, max_b4 = 0;
    int gl4_hist[32];
    memset(gl4_hist, 0, sizeof(gl4_hist));
    for (unsigned int r0 = 1; r0 < 16; ++r0) {
        for (unsigned int r1 = 1; r1 < 16; ++r1) {
            if (r1 == r0) continue;
            unsigned int x01 = r0 ^ r1;
            for (unsigned int r2 = 1; r2 < 16; ++r2) {
                if (r2 == r0 || r2 == r1 || r2 == x01) continue;
                unsigned int x02 = r0 ^ r2, x12 = r1 ^ r2, x012 = x01 ^ r2;
                for (unsigned int r3 = 1; r3 < 16; ++r3) {
                    if (r3 == r0 || r3 == r1 || r3 == r2 || r3 == x01 || r3 == x02 || r3 == x12 || r3 == x012) continue;
                    unsigned int mat[4] = {r0, r1, r2, r3};
                    gl4_cnt++;
                    int b = 0, s = 0;
                    lu_count_and_supp(mat, 4, &b, &s);
                    int l0 = ctz_u32(r0), l1 = ctz_u32(r1), l2 = ctz_u32(r2), l3 = ctz_u32(r3);
                    int distinct = (l0 != l1 && l0 != l2 && l0 != l3 && l1 != l2 && l1 != l3 && l2 != l3) ? 1 : 0;
                    if ((b == 1 ? 1 : 0) != distinct) fail_exit("GL4 rigidity failed");
                    if (!(b == 1 || (b >= 2 && (b & 1) == 0))) fail_exit("GL4 even/1 parity failed");
                    if ((s & 1) != 1) fail_exit("GL4 odd support parity failed");
                    if (b > max_b4) max_b4 = b;
                    if (b < 32) gl4_hist[b]++;
                }
            }
        }
    }
    if (!(gl4_cnt == 20160 && max_b4 == GL4_MAX_B_COUNT && gl4_hist[1] == 1536 &&
          gl4_hist[2] == 4608 && gl4_hist[4] == 7296 && gl4_hist[8] == 4992 &&
          gl4_hist[10] == 1536 && gl4_hist[16] == 192)) {
        fail_exit("GL4 exhaustive audit mismatch");
    }
    snprintf(buf, sizeof(buf),
             "GATE2_GL3_GL4_EXHAUSTIVE gl3=%d gl4=%d gl3_c1=%d gl4_c10=%d max_b4=%d status=PASS",
             gl3_cnt, gl4_cnt, gl3_c1, gl4_hist[10], max_b4);
    emit_line(buf);

    /* GATE 3: Steingrimsson Dyck Classes n = 1..6 */
    int inv_counts[7] = {0};
    int alien_counts[7] = {0};
    int coll_counts[7] = {0};
    int phi_pairs_ok = 0;

    for (int n = 1; n <= 6; ++n) {
        g_dyck_cnt = 0;
        int cur_e[8];
        gen_dyck_rec(n, 0, 1, cur_e);
        int max_ab = (n * (n - 1)) / 2;
        int alien_c = 0, coll_c = 0;
        /* Group indices by (A, B) */
        int grp[16][16][8];
        int gcnt[16][16];
        memset(gcnt, 0, sizeof(gcnt));
        for (int i = 0; i < g_dyck_cnt; ++i) {
            int A = g_dyck[i].A, B = g_dyck[i].B;
            grp[A][B][gcnt[A][B]++] = i;
        }
        for (int A = 0; A <= max_ab; ++A) {
            for (int B = 0; B <= max_ab; ++B) {
                int m = gcnt[A][B];
                if (m == 0) continue;
                /* Sort items by Steingrimsson order */
                for (int i = 0; i < m; ++i) {
                    for (int j = i + 1; j < m; ++j) {
                        if (dyck_item_less(&g_dyck[grp[A][B][j]], &g_dyck[grp[A][B][i]], n)) {
                            int t = grp[A][B][i]; grp[A][B][i] = grp[A][B][j]; grp[A][B][j] = t;
                        }
                    }
                }
                /* Check max(J) collision */
                int has_coll = 0;
                for (int i = 0; i < m; ++i) {
                    int li = poly_lead_bit(g_dyck[grp[A][B][i]].J);
                    for (int j = i + 1; j < m; ++j) {
                        if (li == poly_lead_bit(g_dyck[grp[A][B][j]].J)) has_coll = 1;
                    }
                }
                if (has_coll) coll_c++;
                /* Steingrimsson elimination & RREF */
                Poly256 vecs[8];
                for (int i = 0; i < m; ++i) vecs[i] = g_dyck[grp[A][B][i]].J;
                RRef R = compute_rref(vecs, m);
                if (R.rank != m) fail_exit("Linear independence failed");
                int saved_col[8];
                Poly256 saved_vec[8];
                int ns = 0;
                for (int i = 0; i < m; ++i) {
                    Poly256 cur = vecs[i];
                    while (!poly_is_zero(cur)) {
                        int c = poly_lead_bit(cur);
                        int found = -1;
                        for (int k = 0; k < ns; ++k) if (saved_col[k] == c) { found = k; break; }
                        if (found < 0) {
                            saved_col[ns] = c;
                            saved_vec[ns] = cur;
                            ns++;
                            if (!poly_get(vecs[i], c)) alien_c++;
                            break;
                        }
                        cur = poly_xor(cur, saved_vec[found]);
                    }
                }
                unsigned int C_mat[8];
                for (int i = 0; i < m; ++i) {
                    unsigned int mask = 0U;
                    for (int k = 0; k < m; ++k) {
                        if (poly_get(vecs[i], R.piv_cols[k])) mask |= (1U << k);
                    }
                    C_mat[i] = mask;
                }
                int b_cnt = 0, s_cnt = 0;
                lu_count_and_supp(C_mat, m, &b_cnt, &s_cnt);
                if ((s_cnt & 1) != 1 || s_cnt < 1) fail_exit("Class odd-support failed");
            }
        }
        int tot_inv = 1;
        for (int A = 0; A <= max_ab; ++A) {
            for (int B = A + 1; B <= max_ab; ++B) {
                int m = gcnt[A][B];
                if (m == 0) continue;
                int d = g_dyck[grp[A][B][0]].d;
                Poly256 v1[8], v2[8], v1p[8];
                for (int i = 0; i < m; ++i) {
                    v1[i] = g_dyck[grp[A][B][i]].J;
                    v2[i] = g_dyck[grp[B][A][i]].J;
                    v1p[i] = phi_poly_c(v1[i], d);
                }
                RRef R1 = compute_rref(v1, m);
                RRef R2 = compute_rref(v2, m);
                RRef R1p = compute_rref(v1p, m);
                if (!rref_eq(&R1p, &R2)) fail_exit("Phi(V(A,B)) != V(B,A)");
                phi_pairs_ok++;
                unsigned int C1[8], C2[8];
                for (int i = 0; i < m; ++i) {
                    unsigned int m1 = 0U, m2 = 0U;
                    for (int k = 0; k < m; ++k) {
                        if (poly_get(v1[i], R1.piv_cols[k])) m1 |= (1U << k);
                        if (poly_get(v2[i], R2.piv_cols[k])) m2 |= (1U << k);
                    }
                    C1[i] = m1; C2[i] = m2;
                }
                int b1_buf[4], b2_buf[4];
                int inv1[24][4], n1;
                int inv2[24][4], n2;
                g_n_invsigs = 0;
                enum_lu_bt(C1, m, (1 << m) - 1, m, b1_buf);
                n1 = g_n_invsigs;
                for (int i = 0; i < n1; ++i) for (int k = 0; k < m; ++k) inv1[i][k] = g_invsigs[i][k];
                g_n_invsigs = 0;
                enum_lu_bt(C2, m, (1 << m) - 1, m, b2_buf);
                n2 = g_n_invsigs;
                for (int i = 0; i < n2; ++i) for (int k = 0; k < m; ++k) inv2[i][k] = g_invsigs[i][k];
                int seen_codes[256];
                memset(seen_codes, 0, sizeof(seen_codes));
                int n_pair = 0;
                for (int i = 0; i < n1; ++i) {
                    for (int j = 0; j < n2; ++j) {
                        int arr[4];
                        for (int c = 0; c < m; ++c) arr[inv1[i][c]] = inv2[j][c];
                        int code = 0;
                        for (int k = 0; k < m; ++k) code = code * 4 + arr[k];
                        if (!seen_codes[code]) {
                            seen_codes[code] = 1;
                            n_pair++;
                        }
                    }
                }
                tot_inv *= n_pair;
            }
        }
        inv_counts[n] = tot_inv;
        alien_counts[n] = alien_c;
        coll_counts[n] = coll_c;
    }
    int exp_inv6 = INV_N6_EXACT;
    if (neg_mode == 3) exp_inv6 = 196607;
    if (!(inv_counts[1] == 1 && inv_counts[2] == 1 && inv_counts[3] == 1 && inv_counts[4] == 1 &&
          inv_counts[5] == 8 && inv_counts[6] == exp_inv6 &&
          alien_counts[5] == 2 && alien_counts[6] == 10 &&
          coll_counts[5] == 4 && coll_counts[6] == 21 && phi_pairs_ok == 61)) {
        fail_exit("n=1..6 Steingrimsson audit mismatch");
    }
    snprintf(buf, sizeof(buf),
             "GATE3_DYCK_N1_TO_6 phi_pairs=%d inv5=%d inv6=%d alien5=%d alien6=%d coll5=%d coll6=%d status=PASS",
             phi_pairs_ok, inv_counts[5], inv_counts[6], alien_counts[5], alien_counts[6], coll_counts[5], coll_counts[6]);
    emit_line(buf);

    /* GATE 4: Span(ALL n-point diagrams) == V(A, B) for n = 2..5 */
    int all_diag_classes = 0;
    for (int n = 2; n <= 5; ++n) {
        g_dyck_cnt = 0;
        int cur_e[8];
        gen_dyck_rec(n, 0, 1, cur_e);
        Poly256 dyck_v[16][16][8];
        int dyck_c[16][16];
        memset(dyck_c, 0, sizeof(dyck_c));
        for (int i = 0; i < g_dyck_cnt; ++i) {
            int A = g_dyck[i].A, B = g_dyck[i].B;
            dyck_v[A][B][dyck_c[A][B]++] = g_dyck[i].J;
        }
        g_G = 0;
        for (int x = 0; x < n; ++x) {
            for (int y = 0; y < n; ++y) {
                if (x + y < n) {
                    g_grid[g_G].x = x;
                    g_grid[g_G].y = y;
                    g_G++;
                }
            }
        }
        memset(g_all_cnt, 0, sizeof(g_all_cnt));
        Pt chosen[8];
        gen_sub_c(n, 0, chosen, 0);
        int max_ab = (n * (n - 1)) / 2;
        for (int A = 0; A <= max_ab; ++A) {
            for (int B = 0; B <= max_ab; ++B) {
                if (dyck_c[A][B] == 0 && g_all_cnt[A][B] == 0) continue;
                RRef Rd = compute_rref(dyck_v[A][B], dyck_c[A][B]);
                RRef Ra = compute_rref(g_all_v[A][B], g_all_cnt[A][B]);
                if (!rref_eq(&Rd, &Ra)) fail_exit("All-diagrams span mismatch");
                all_diag_classes++;
            }
        }
    }
    snprintf(buf, sizeof(buf), "GATE4_ALL_DIAGRAMS_SPAN_N2_TO_5 classes=%d status=PASS", all_diag_classes);
    emit_line(buf);

    emit_line("STATUS=PASS_ALL");
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)fnv1a_state);
    return 0;
}
