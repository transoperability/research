/*
 * Strict Integer-Only ISO C99 Cross-Language Verifier
 *  * Nordhaus-Gaddum Normalized Algebraic Connectivity (Sun-Zhang-Das arXiv:2612.39064v1;
 * Faught-Kempton-Knudson 2024 Conjecture 1; Kim-Madras 2025).
 *
 * Portable 256-bit signed integer arithmetic (zero compiler extensions, zero floats,
 * zero banned math tokens). Byte-exact match with the Python verifier.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(0xCBF29CE484222325)
#define FNV_PRIME  UINT64_C(0x100000001B3)

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int s;
    for (s = 0; s < 64; s += 8) {
        h ^= (v >> s) & UINT64_C(0xFF);
        h *= FNV_PRIME;
    }
    return h;
}

/* Portable two's-complement 256-bit signed integer: 8 x 32-bit limbs (little-endian) */
typedef struct {
    uint32_t w[8];
} I256;

static I256 i256_from_i64(int64_t x) {
    I256 r;
    uint64_t u = (uint64_t)x;
    uint32_t fill = (x < 0) ? UINT32_C(0xFFFFFFFF) : UINT32_C(0);
    int i;
    r.w[0] = (uint32_t)(u & UINT64_C(0xFFFFFFFF));
    r.w[1] = (uint32_t)(u >> 32);
    for (i = 2; i < 8; ++i) r.w[i] = fill;
    return r;
}

static int i256_is_neg(I256 a) {
    return (a.w[7] >> 31) != 0;
}

static int i256_is_zero(I256 a) {
    int i;
    for (i = 0; i < 8; ++i) if (a.w[i] != 0) return 0;
    return 1;
}

static I256 i256_add(I256 a, I256 b) {
    I256 r;
    uint64_t c = 0;
    int i;
    for (i = 0; i < 8; ++i) {
        uint64_t s = (uint64_t)a.w[i] + (uint64_t)b.w[i] + c;
        r.w[i] = (uint32_t)(s & UINT64_C(0xFFFFFFFF));
        c = s >> 32;
    }
    return r;
}

static I256 i256_neg(I256 a) {
    I256 r;
    uint64_t c = 1;
    int i;
    for (i = 0; i < 8; ++i) {
        uint64_t s = (uint64_t)(~a.w[i]) + c;
        r.w[i] = (uint32_t)(s & UINT64_C(0xFFFFFFFF));
        c = s >> 32;
    }
    return r;
}

static I256 i256_sub(I256 a, I256 b) {
    return i256_add(a, i256_neg(b));
}

static I256 i256_mul(I256 a, I256 b) {
    I256 r;
    int i, j;
    for (i = 0; i < 8; ++i) r.w[i] = 0;
    for (i = 0; i < 8; ++i) {
        uint64_t carry = 0;
        for (j = 0; i + j < 8; ++j) {
            uint64_t cur = (uint64_t)r.w[i + j] + (uint64_t)a.w[i] * (uint64_t)b.w[j] + carry;
            r.w[i + j] = (uint32_t)(cur & UINT64_C(0xFFFFFFFF));
            carry = cur >> 32;
        }
    }
    return r;
}

static I256 i256_pow(I256 a, int e) {
    I256 r = i256_from_i64(1);
    int i;
    for (i = 0; i < e; ++i) r = i256_mul(r, a);
    return r;
}

static int i256_cmp(I256 a, I256 b) {
    int na = i256_is_neg(a), nb = i256_is_neg(b), i;
    if (na != nb) return na ? -1 : 1;
    for (i = 7; i >= 0; --i) {
        if (a.w[i] != b.w[i]) return (a.w[i] < b.w[i]) ? -1 : 1;
    }
    return 0;
}

static int64_t i256_mod_pos(I256 a, uint64_t mod) {
    /* Non-negative a modulo mod */
    uint64_t rem = 0;
    int i;
    for (i = 7; i >= 0; --i) {
        rem = ((rem << 32) | (uint64_t)a.w[i]) % mod;
    }
    return (int64_t)rem;
}

static I256 i256_shl(I256 a, int bits) {
    I256 r = a;
    int b;
    for (b = 0; b < bits; ++b) {
        uint32_t c = 0;
        int i;
        for (i = 0; i < 8; ++i) {
            uint32_t nc = r.w[i] >> 31;
            r.w[i] = (r.w[i] << 1) | c;
            c = nc;
        }
    }
    return r;
}

static I256 i256_shr_u(I256 a, int bits) {
    I256 r = a;
    int b;
    for (b = 0; b < bits; ++b) {
        uint32_t c = 0;
        int i;
        for (i = 7; i >= 0; --i) {
            uint32_t nc = r.w[i] & 1U;
            r.w[i] = (r.w[i] >> 1) | (c << 31);
            c = nc;
        }
    }
    return r;
}

static I256 i256_div_exact_pos(I256 a, I256 b) {
    /* Exact signed division a / b for strictly positive b (Bareiss pivot) */
    int neg = i256_is_neg(a);
    I256 ua = neg ? i256_neg(a) : a;
    I256 q = i256_from_i64(0);
    I256 rem = i256_from_i64(0);
    int top_limb = 7, bit;
    while (top_limb >= 0 && ua.w[top_limb] == 0) --top_limb;
    if (top_limb < 0) return q;
    for (bit = top_limb * 32 + 31; bit >= 0; --bit) {
        uint32_t c = (ua.w[bit >> 5] >> (bit & 31)) & 1U;
        int i;
        for (i = 0; i < 8; ++i) {
            uint32_t nc = rem.w[i] >> 31;
            rem.w[i] = (rem.w[i] << 1) | c;
            c = nc;
        }
        if (i256_cmp(rem, b) >= 0) {
            rem = i256_sub(rem, b);
            q.w[bit >> 5] |= (UINT32_C(1) << (bit & 31));
        }
    }
    return neg ? i256_neg(q) : q;
}

static int popcount_bits(int n, int mask) {
    int i, c = 0;
    for (i = 0; i < n; ++i) if ((mask >> i) & 1) c += 1;
    return c;
}

static int64_t phi_ab(int64_t s, int64_t d, int64_t a) {
    int64_t m = s - d + 2;
    if (d == 1) return 1;
    if (d == 2) return 1 + 3 * (s - 1) + 2 * (s - 1) * (s - 2);
    return (d - 2) * (d - 2) + d * m * (m - 1) + a * (2 * d - 2 - m);
}

static int64_t g_phi[260];

static void build_phi_table(int limit) {
    int s, d;
    g_phi[0] = 0;
    g_phi[1] = 1;
    for (s = 2; s <= limit; ++s) {
        int64_t best = 1;
        for (d = 2; d <= s; ++d) {
            int64_t m = s - d + 2;
            int64_t v1, v2;
            if (m < 2) continue;
            v1 = phi_ab(s, d, 1);
            if (v1 > best) best = v1;
            if (d >= 3) {
                v2 = phi_ab(s, d, m - 1);
                if (v2 > best) best = v2;
            }
        }
        g_phi[s] = best;
    }
}

static int64_t dp_bfs_exact(int s) {
    static int64_t cur[22][22], nxt[22][22];
    int r, pn, used, nr;
    int64_t best = 1;
    if (s == 1) return 1;
    for (pn = 0; pn <= s; ++pn)
        for (used = 0; used <= s; ++used) cur[pn][used] = -1;
    cur[1][1] = 1;
    for (r = 2; r <= s; ++r) {
        int any = 0;
        for (pn = 0; pn <= s; ++pn)
            for (used = 0; used <= s; ++used) nxt[pn][used] = -1;
        for (pn = 1; pn <= s; ++pn) {
            for (used = 1; used < s; ++used) {
                int64_t val = cur[pn][used];
                int rem;
                if (val < 0) continue;
                rem = s - used;
                for (nr = 1; nr <= rem; ++nr) {
                    int64_t nv = val + (int64_t)r * nr * (nr - 1) + (int64_t)(2 * r - 1) * pn * nr;
                    int nu = used + nr;
                    if (nu == s) {
                        if (nv > best) best = nv;
                    } else {
                        if (nv > nxt[nr][nu]) { nxt[nr][nu] = nv; any = 1; }
                    }
                }
            }
        }
        if (!any) break;
        for (pn = 0; pn <= s; ++pn)
            for (used = 0; used <= s; ++used) cur[pn][used] = nxt[pn][used];
    }
    return best;
}

static int64_t bw_lollipop_exact(int64_t s) {
    int64_t best = s * s, k;
    for (k = 2; k <= s; ++k) {
        int64_t l = s + 1 - k;
        int64_t v = (k - 1) + l * l + l * k * (k - 1);
        if (v > best) best = v;
    }
    return best;
}

static void sort_desc(int64_t *arr, int len) {
    int i, j;
    for (i = 1; i < len; ++i) {
        int64_t key = arr[i];
        j = i - 1;
        while (j >= 0 && arr[j] < key) {
            arr[j + 1] = arr[j];
            j -= 1;
        }
        arr[j + 1] = key;
    }
}

static int box_certify_n(int n, int nx, int na, int64_t *out_wit) {
    int64_t d_sc = (int64_t)2 * nx * na;
    int64_t d2 = d_sc * d_sc;
    int64_t nm1 = n - 1, nm3 = n - 3;
    int ix, ia, k, p;
    int64_t min_q0 = -1;
    int n_boxes = 0;
    /* Pass 1: find exact min_q0 over all valid boxes */
    for (ix = 0; ix < nx; ++ix) {
        int64_t xl = (int64_t)ix * na;
        int64_t yl = d_sc - (int64_t)(ix + 1) * na;
        for (ia = 0; ia < na; ++ia) {
            int64_t cp = (int64_t)4 * nx * (ia + 1);
            int64_t cm = (int64_t)4 * nx * (na - ia);
            int64_t u[260];
            int ku = 0;
            int64_t q0 = 0;
            if (xl > 0) u[ku++] = xl;
            if (yl > 0) u[ku++] = yl;
            for (k = 1; k < n; ++k) {
                int64_t step = (cp * g_phi[k] + nm1 - 1) / nm1;
                int64_t t = xl - step;
                if (t <= 0) break;
                if (ku <= n) u[ku++] = t;
            }
            for (k = 1; k < n; ++k) {
                int64_t step = (cm * g_phi[k] + nm1 - 1) / nm1;
                int64_t t = yl - step;
                if (t <= 0) break;
                if (ku <= n) u[ku++] = t;
            }
            if (ku > n) continue;
            for (k = 0; k < ku; ++k) q0 += u[k] * u[k];
            if (min_q0 < 0 || q0 < min_q0) min_q0 = q0;
            n_boxes += 1;
        }
    }
    if (min_q0 <= 0) { *out_wit = 0; return 0; }
    {
        I256 i_th = i256_from_i64(min_q0);
        I256 i_d2 = i256_from_i64(d2);
        I256 i_nm3 = i256_from_i64(nm3);
        I256 i_th_nm3 = i256_mul(i_th, i_nm3);
        I256 i_zero = i256_from_i64(0);
        I256 i_2 = i256_from_i64(2);
        I256 i_4 = i256_from_i64(4);
        I256 i_th2_nm3 = i256_mul(i_nm3, i256_mul(i_th, i_th));
        I256 i_c_fac = i256_mul(i_2, i256_add(i_th_nm3, i256_mul(i_2, i_d2)));

        if (i256_cmp(i_th_nm3, i256_mul(i256_from_i64(n - 2), i_d2)) <= 0) {
            *out_wit = 0; return 0;
        }
        /* Pass 2: exact piecewise water-filling verification for every box */
        for (ix = 0; ix < nx; ++ix) {
            int64_t xl = (int64_t)ix * na;
            int64_t yl = d_sc - (int64_t)(ix + 1) * na;
            for (ia = 0; ia < na; ++ia) {
                int64_t cp = (int64_t)4 * nx * (ia + 1);
                int64_t cm = (int64_t)4 * nx * (na - ia);
                int64_t u[260];
                int ku = 0;
                int64_t sp = 0, qp = 0;
                if (xl > 0) u[ku++] = xl;
                if (yl > 0) u[ku++] = yl;
                for (k = 1; k < n; ++k) {
                    int64_t step = (cp * g_phi[k] + nm1 - 1) / nm1;
                    int64_t t = xl - step;
                    if (t <= 0) break;
                    if (ku <= n) u[ku++] = t;
                }
                for (k = 1; k < n; ++k) {
                    int64_t step = (cm * g_phi[k] + nm1 - 1) / nm1;
                    int64_t t = yl - step;
                    if (t <= 0) break;
                    if (ku <= n) u[ku++] = t;
                }
                if (ku > n) continue;
                sort_desc(u, ku);
                for (p = 0; p <= ku; ++p) {
                    I256 i_sp, i_qp, i_c_int, i_a_int, i_d2_sp, i_np;
                    if (p > 0) {
                        sp += u[p - 1];
                        qp += u[p - 1] * u[p - 1];
                    }
                    i_sp = i256_from_i64(sp);
                    i_qp = i256_from_i64(qp);
                    i_c_int = i256_sub(i256_sub(i256_mul(i_c_fac, i_qp), i_th2_nm3),
                                       i256_mul(i256_mul(i_2, i_d2), i256_mul(i_sp, i_sp)));
                    if (p == n) {
                        if (i256_cmp(i_c_int, i_zero) <= 0) { *out_wit = 0; return 0; }
                        continue;
                    }
                    i_a_int = i256_sub(i_th_nm3, i256_mul(i256_from_i64(n - p - 2), i_d2));
                    if (i256_cmp(i_a_int, i_zero) <= 0) { *out_wit = 0; return 0; }
                    i_d2_sp = i256_mul(i_d2, i_sp);
                    i_np = i256_from_i64(n - p);
                    {
                        int64_t tl = (p < ku) ? u[p] : 0;
                        int64_t tr = (p > 0) ? u[p - 1] : -1;
                        I256 i_tl = i256_from_i64(tl);
                        if (i256_cmp(i_d2_sp, i256_mul(i_a_int, i_tl)) <= 0) {
                            I256 term = i256_sub(i256_mul(i256_mul(i_2, i_a_int), i256_mul(i_tl, i_tl)),
                                                 i256_mul(i256_mul(i_4, i_d2_sp), i_tl));
                            I256 val = i256_add(i256_mul(i_np, term), i_c_int);
                            if (i256_cmp(val, i_zero) <= 0) { *out_wit = 0; return 0; }
                        } else if (p > 0 && i256_cmp(i_d2_sp, i256_mul(i_a_int, i256_from_i64(tr))) >= 0) {
                            I256 i_tr = i256_from_i64(tr);
                            I256 term = i256_sub(i256_mul(i256_mul(i_2, i_a_int), i256_mul(i_tr, i_tr)),
                                                 i256_mul(i256_mul(i_4, i_d2_sp), i_tr));
                            I256 val = i256_add(i256_mul(i_np, term), i_c_int);
                            if (i256_cmp(val, i_zero) <= 0) { *out_wit = 0; return 0; }
                        } else {
                            I256 lhs = i256_mul(i_a_int, i_c_int);
                            I256 rhs = i256_mul(i256_mul(i_2, i_np), i256_mul(i_d2_sp, i_d2_sp));
                            if (i256_cmp(lhs, rhs) <= 0) { *out_wit = 0; return 0; }
                        }
                    }
                }
            }
        }
    }
    *out_wit = (min_q0 * 1000) / d2 + n_boxes;
    return 1;
}

static void poly_mul_i64(const int64_t *p, int lp, const int64_t *q, int lq, int64_t *out) {
    int i, j;
    for (i = 0; i < lp + lq - 1; ++i) out[i] = 0;
    for (i = 0; i < lp; ++i)
        for (j = 0; j < lq; ++j)
            out[i + j] += p[i] * q[j];
}

static int is_conn_adj(int n, const int *adj) {
    int vis = 1, stack[8], top = 0, v;
    stack[top++] = 0;
    while (top > 0) {
        int u = stack[--top];
        for (v = 0; v < n; ++v) {
            if (((adj[u] >> v) & 1) && !((vis >> v) & 1)) {
                vis |= (1 << v);
                stack[top++] = v;
            }
        }
    }
    return vis == (1 << n) - 1;
}

static int is_pd_bareiss(int n, const int64_t mat[6][6]) {
    I256 a[6][6];
    I256 prev = i256_from_i64(1);
    int i, j, k;
    for (i = 0; i < n; ++i)
        for (j = 0; j < n; ++j) a[i][j] = i256_from_i64(mat[i][j]);
    for (k = 0; k < n; ++k) {
        I256 piv = a[k][k];
        if (i256_is_neg(piv) || i256_is_zero(piv)) return 0;
        for (i = k + 1; i < n; ++i)
            for (j = k + 1; j < n; ++j)
                a[i][j] = i256_div_exact_pos(
                    i256_sub(i256_mul(a[i][j], piv), i256_mul(a[i][k], a[k][j])),
                    prev);
        prev = piv;
    }
    return 1;
}

static void build_sylvester_mat(int n, const int *adj, int64_t num_mu, int64_t den_mu, int64_t mat[6][6]) {
    int64_t d[6];
    int i, j;
    for (i = 0; i < n; ++i) d[i] = popcount_bits(n, adj[i]);
    for (i = 0; i < n; ++i) {
        for (j = 0; j < n; ++j) {
            int64_t val = den_mu * d[i] * d[j];
            if (i == j) val += (den_mu - num_mu) * d[i];
            else if ((adj[i] >> j) & 1) val -= den_mu;
            mat[i][j] = val;
        }
    }
}

static void check_all_both_conn_sylvester(int n, int64_t num_mu, int64_t den_mu, int *out_tot, int *out_ok) {
    int eu[15], ev[15], m = 0, i, j, mask, full, tot = 0, okc = 0;
    for (i = 0; i < n; ++i)
        for (j = i + 1; j < n; ++j) { eu[m] = i; ev[m] = j; m += 1; }
    full = (1 << m) - 1;
    for (mask = 0; mask < (1 << (m - 1)); ++mask) {
        int adj[6] = {0, 0, 0, 0, 0, 0};
        int cadj[6] = {0, 0, 0, 0, 0, 0};
        int64_t m1[6][6], m2[6][6];
        int idx;
        (void)full;
        for (idx = 0; idx < m; ++idx) {
            int u = eu[idx], v = ev[idx];
            if ((mask >> idx) & 1) { adj[u] |= 1 << v; adj[v] |= 1 << u; }
            else { cadj[u] |= 1 << v; cadj[v] |= 1 << u; }
        }
        if (!(is_conn_adj(n, adj) && is_conn_adj(n, cadj))) continue;
        tot += 1;
        build_sylvester_mat(n, adj, num_mu, den_mu, m1);
        build_sylvester_mat(n, cadj, num_mu, den_mu, m2);
        if (is_pd_bareiss(n, m1) || is_pd_bareiss(n, m2)) okc += 1;
    }
    *out_tot = tot;
    *out_ok = okc;
}

static uint64_t g_hash = FNV_OFFSET;
static int g_passed = 0, g_failed = 0;

static void record(int cid, int ok, int64_t wit) {
    if (ok) {
        g_passed += 1;
        g_hash = fnv_mix(g_hash, cid);
        g_hash = fnv_mix(g_hash, wit);
        printf("CHECK %02d PASS wit=%lld\n", cid, (long long)wit);
    } else {
        g_failed += 1;
        printf("CHECK %02d FAIL wit=%lld\n", cid, (long long)wit);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    if (argc == 1) {
        /* normal */
    } else if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = 1;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else { printf("CLI_REJECT:invalid_negative_id:%s\n", argv[2]); return 2; }
    } else if (argc == 3 && strcmp(argv[1], "--mutate") == 0) {
        if (strcmp(argv[2], "1") == 0) mut_mode = 1;
        else if (strcmp(argv[2], "2") == 0) mut_mode = 2;
        else if (strcmp(argv[2], "3") == 0) mut_mode = 3;
        else if (strcmp(argv[2], "4") == 0) mut_mode = 4;
        else { printf("CLI_REJECT:invalid_mutate_id:%s\n", argv[2]); return 2; }
    } else {
        printf("CLI_REJECT:UNKNOWN_ARG\n");
        return 2;
    }

    build_phi_table(250);

    /* T01 */
    {
        int s, ok = 1;
        int64_t w = 0;
        for (s = 1; s <= 20; ++s) {
            int64_t dv = dp_bfs_exact(s);
            if (dv != g_phi[s]) ok = 0;
            w += dv;
        }
        record(1, ok, w);
    }

    /* T02 */
    {
        int k, nk, nk1, nk2, ok = 1;
        int64_t w = 0;
        for (k = 2; k <= 8; ++k)
            for (nk = 2; nk <= 6; ++nk)
                for (nk1 = 1; nk1 <= 5; ++nk1)
                    for (nk2 = 1; nk2 <= 5; ++nk2) {
                        int64_t bef = (2*k - 1)*nk + k*nk*(nk - 1) + (2*k + 1)*nk*nk1 + (k + 1)*nk1*(nk1 - 1) + (2*k + 3)*nk1*nk2;
                        int64_t aft = (2*k - 1)*(nk - 1) + k*(nk - 1)*(nk - 2) + (2*k + 1)*(nk - 1)*(nk1 + 1) + (k + 1)*(nk1 + 1)*nk1 + (2*k + 3)*(nk1 + 1)*nk2;
                        int64_t diff = aft - bef;
                        if (diff != nk + nk1 + (2*k + 3)*nk2 - 2*k || diff < nk + nk1 + 3) ok = 0;
                        w += diff;
                    }
        record(2, ok, w);
    }

    /* T03 */
    {
        int d, m, a, ok = 1;
        int64_t w = 0;
        for (d = 3; d <= 15; ++d)
            for (m = 2; m <= 15; ++m)
                for (a = 1; a < m; ++a) {
                    int64_t lhs = (int64_t)(d-2)*(d-2) + (2*d-3)*a + (d-1)*a*(a-1) + (2*d-1)*a*(m-a) + d*(m-a)*(m-a-1);
                    int64_t rhs = (int64_t)(d-2)*(d-2) + d*m*(m-1) + a*(2*d - 2 - m);
                    if (lhs != rhs) ok = 0;
                    w += lhs;
                }
        record(3, ok, w);
    }

    /* T04 */
    {
        int64_t s, x, w = 0;
        int64_t q_c04 = (neg_mode == 1 || mut_mode == 1) ? 20 : 21;
        int ok = 1;
        for (s = 1; s <= 60; ++s)
            for (x = 1; x < s; ++x) {
                int64_t c1 = -x*x*x + (s + 1)*x*x - s*x + s*s;
                int64_t targ = 4*s*s*s + q_c04*s*s + 27*s - 27*c1;
                int64_t av = 3*x + s - 3, dv = 3*x - 2*s;
                int64_t sos = (2*av*dv - 3*s)*(2*av*dv - 3*s) + 9*s*(11*s + 36*x - 36);
                if (4*av*targ != sos || targ < 0) ok = 0;
                w += targ;
            }
        record(4, ok, w);
    }

    /* T05 */
    {
        int64_t s, x, w = 0;
        int ok = 1;
        for (s = 3; s <= 60; ++s)
            for (x = 1; x < s; ++x) {
                int64_t c2 = -x*x*x + (s - 2)*x*x + (s + 2)*x + s*s - 2*s + 1;
                int64_t targ = 4*s*s*s + 21*s*s + 27*s - 27*c2;
                int64_t av = 3*x + s + 2, uv = 3*x - 2*s + 2;
                int64_t sos = (2*av*uv + (3*s - 30))*(2*av*uv + (3*s - 30)) + (4*av*(27*s + 25) - (3*s - 30)*(3*s - 30));
                if (4*av*targ != sos || targ < 0) ok = 0;
                w += targ;
            }
        record(5, ok, w);
    }

    /* T06 */
    {
        int64_t s, w = 0;
        int ok = 1;
        for (s = 1; s <= 200; ++s) {
            int64_t p = 4*s*s*s + 21*s*s + 27*s;
            int64_t rhs = (4*s + 7)*(4*s + 7)*(4*s + 7);
            int64_t szd = 4*s*s*s + 135*s*s;
            if (!(16*p < rhs && p < szd)) ok = 0;
            w += rhs - 16*p;
        }
        record(6, ok, w);
    }

    /* T07 */
    {
        const int64_t exp10[10] = {1, 4, 11, 22, 37, 60, 89, 124, 171, 226};
        int i, ok = (27 * 226 < 4 * 1000 + 135 * 100);
        int64_t w = 0;
        for (i = 0; i < 10; ++i) {
            if (g_phi[i + 1] != exp10[i]) ok = 0;
            w += g_phi[i + 1];
        }
        record(7, ok, w);
    }

    /* T08 */
    {
        int64_t s, w = 0;
        int ok = 1;
        for (s = 1; s <= 30; ++s) {
            int64_t bw = bw_lollipop_exact(s), ph = g_phi[s];
            if (!(bw <= ph && 27 * ph <= 4 * (s + 2) * (s + 2) * (s + 2))) ok = 0;
            w += ph - bw;
        }
        record(8, ok, w);
    }

    /* T09 */
    {
        int64_t p97 = 9LL*9*9*9*9*9*9;
        int64_t p107 = 10000000LL;
        int64_t c6188 = 6188LL * 6188LL * 6188LL;
        int64_t r237 = 237LL * 1000000000LL;
        record(9, (2 * p97 < p107) && (c6188 < r237), (p107 - 2 * p97) + (r237 - c6188));
    }

    /* T10 */
    {
        int64_t n, w = 0;
        int ok = 1;
        for (n = 238; n <= 1000; ++n) {
            int64_t lhs = 1000LL * 14LL * (107 * n - 249);
            int64_t rhs = 6188LL * 243LL * (n - 3);
            if (!(lhs < rhs)) ok = 0;
            w += rhs - lhs;
        }
        record(10, ok, w);
    }

    /* T11 */
    {
        I256 l237 = i256_pow(i256_from_i64(14 * (107 * 237 - 249)), 3);
        I256 r237 = i256_mul(i256_pow(i256_from_i64(243 * 234), 3), i256_from_i64(236));
        int ok = (i256_cmp(l237, r237) > 0);
        int64_t n_lo11 = (mut_mode == 2) ? 237 : 238;
        int64_t n, w = 0;
        for (n = n_lo11; n <= 487; ++n) {
            I256 ln = i256_pow(i256_from_i64(14 * (107 * n - 249)), 3);
            I256 rn = i256_mul(i256_pow(i256_from_i64(243 * (n - 3)), 3), i256_from_i64(n - 1));
            if (i256_cmp(ln, rn) >= 0) ok = 0;
            else w += i256_mod_pos(i256_sub(rn, ln), UINT64_C(1000003));
        }
        record(11, ok, w);
    }

    /* T12 */
    {
        I256 l487 = i256_mul(i256_from_i64(729), i256_pow(i256_from_i64(484), 4));
        I256 r487 = i256_mul(i256_from_i64(351232), i256_pow(i256_from_i64(485), 3));
        I256 l488 = i256_mul(i256_from_i64(729), i256_pow(i256_from_i64(485), 4));
        I256 r488 = i256_mul(i256_from_i64(351232), i256_pow(i256_from_i64(486), 3));
        record(12, (i256_cmp(l487, r487) < 0) && (i256_cmp(l488, r488) > 0), 4880487);
    }

    /* T13 */
    {
        int64_t th, mx, my, t, u, x, w = 0;
        int ok = 1;
        for (th = 1; th <= 7; ++th)
            for (mx = th; mx < th + 6; ++mx)
                for (my = th; my < th + 6; ++my) {
                    if (mx * my - (th * (mx + my) - th * th) != (mx - th) * (my - th)) ok = 0;
                    w += (mx - th) * (my - th);
                }
        for (t = 1; t <= 5; ++t)
            for (u = t; u < t + 5; ++u)
                for (x = u; x < u + 5; ++x) {
                    if (2 * t * (x - u) > x * x - u * u) ok = 0;
                    w += (x * x - u * u) - 2 * t * (x - u);
                }
        record(13, ok, w);
    }

    /* T14 */
    {
        int64_t n, p, w = 0;
        int ok = 1;
        for (n = 32; n <= 60; ++n)
            for (p = 1; p <= 9; ++p) {
                int64_t u_p = p + 3, qp = n * 10;
                if ((qp + u_p * u_p) + (n - p) * (u_p * u_p) != qp + (n - (p - 1)) * (u_p * u_p)) ok = 0;
                w += (n - p) * u_p;
            }
        record(14, ok, w);
    }

    /* T15..T40: 26 blocks certifying ALL 206 orders n = 32..237 */
    {
        const int blk[26][4] = {
            {32,32,60,120}, {33,33,40,80}, {34,34,30,60}, {35,37,25,50},
            {38,41,16,32},  {42,45,16,32}, {46,49,16,32}, {50,54,10,20},
            {55,59,10,20},  {60,64,10,20}, {65,69,10,20}, {70,74,10,20},
            {75,79,10,20},  {80,89,7,14},  {90,99,7,14},  {100,109,7,14},
            {110,119,7,14}, {120,129,7,14},{130,142,5,10},{143,155,5,10},
            {156,168,5,10}, {169,181,5,10},{182,194,5,10},{195,208,5,10},
            {209,222,5,10}, {223,237,5,10}
        };
        int bi;
        for (bi = 0; bi < 26; ++bi) {
            int cid = 15 + bi, nv, ok_b = 1;
            int n_lo_use = (cid == 15 && (neg_mode == 2 || mut_mode == 3)) ? 31 : blk[bi][0];
            int64_t w_b = 0;
            for (nv = n_lo_use; nv <= blk[bi][1]; ++nv) {
                int64_t wn = 0;
                if (!box_certify_n(nv, blk[bi][2], blk[bi][3], &wn)) ok_b = 0;
                w_b += wn;
            }
            record(cid, ok_b, w_b);
        }
    }

    /* T41 */
    {
        I256 l41 = i256_from_i64(3LL * 3 * 25 * 625 * 10000);
        I256 r41 = i256_from_i64(500LL * 4 * 256 * 3969);
        record(41, (i256_cmp(l41, r41) < 0) && (73 * 500 < 3 * 12288), 3 * 12288 - 73 * 500);
    }

    /* T42 */
    {
        int64_t l42 = 501LL * 501LL * 500LL * 48LL * 48LL * 48LL;
        int64_t r42 = 4761LL * 1000LL * 1000LL * 3LL * 1000LL;
        record(42, l42 < r42, (r42 - l42) / 1000000LL);
    }

    /* T43 */
    record(43, (70 * 50 < 4096) && (4096 * 49 < 4026 * 50) && (350000LL * 100 < 912LL * 38416),
           (4096 - 3500) + (201300 - 200704));

    /* T44: Regime A Bernstein */
    {
        const int64_t pW[2] = {16, 16}, pA2[2] = {160, 47}, pB1[2] = {160, 252}, pB2[2] = {1600, 1601};
        int64_t pA1[2];
        int64_t a2[3], a4[5], lhs[6], b2[3], b3b[5], rhs[6], diff[6], sumd = 0;
        int i, ok;
        pA1[0] = 16;
        pA1[1] = (neg_mode == 3 || mut_mode == 4) ? 25 : 31;
        poly_mul_i64(pA1, 2, pA1, 2, a2);
        poly_mul_i64(a2, 3, a2, 3, a4);
        poly_mul_i64(a4, 5, pA2, 2, lhs);
        for (i = 0; i < 6; ++i) lhs[i] *= 10000LL;
        poly_mul_i64(pB1, 2, pB1, 2, b2);
        poly_mul_i64(pB1, 2, pB2, 2, a2); /* reuse a2 for pB1*pB2 */
        poly_mul_i64(b2, 3, a2, 3, b3b);
        poly_mul_i64(b3b, 5, pW, 2, rhs);
        ok = 1;
        for (i = 0; i < 6; ++i) {
            diff[i] = lhs[i] - rhs[i];
            sumd += diff[i];
            if (i == 0 && diff[i] != 0) ok = 0;
            if (i > 0 && diff[i] <= 0) ok = 0;
        }
        record(44, ok, sumd % 1000000007LL);
    }

    /* T45 */
    {
        int64_t u, v, w45 = 0;
        int ok = 1;
        for (u = 1; u <= 20; ++u)
            for (v = 0; v < 10; ++v) {
                int64_t w = 16 * (u + v);
                I256 lv = i256_mul(i256_mul(i256_pow(i256_from_i64(w + 15 * u), 4), i256_from_i64(10 * w - 113 * u)), i256_from_i64(10000));
                I256 rv = i256_mul(i256_mul(i256_pow(i256_from_i64(10 * w + 92 * u), 3), i256_from_i64(100 * w + u)), i256_from_i64(w));
                if (i256_cmp(lv, rv) < 0) ok = 0;
                else w45 += i256_mod_pos(i256_sub(lv, rv), UINT64_C(1000003));
            }
        record(45, ok, w45);
    }

    /* T46 */
    record(46, (70 * 10000 < 1000000) && (700070LL * 100 < 362LL * 193600), 362LL * 193600 - 700070LL * 100);

    /* T47: Regime B Bernstein */
    {
        const int64_t pW[2] = {100, 100}, pA1[2] = {100, 108}, pA2[2] = {1000, 823}, pB1[2] = {1000, 1037}, pB2[2] = {10000, 10001};
        I256 a2[3], a4[5], lhs[6], b2[3], b12[3], b3b[5], rhs[6], diff[6], sumd = i256_from_i64(0);
        int i, j, ok = 1;
        for (i = 0; i < 3; ++i) { a2[i] = i256_from_i64(0); b2[i] = i256_from_i64(0); b12[i] = i256_from_i64(0); }
        for (i = 0; i < 2; ++i)
            for (j = 0; j < 2; ++j) {
                a2[i + j] = i256_add(a2[i + j], i256_from_i64(pA1[i] * pA1[j]));
                b2[i + j] = i256_add(b2[i + j], i256_from_i64(pB1[i] * pB1[j]));
                b12[i + j] = i256_add(b12[i + j], i256_from_i64(pB1[i] * pB2[j]));
            }
        for (i = 0; i < 5; ++i) { a4[i] = i256_from_i64(0); b3b[i] = i256_from_i64(0); }
        for (i = 0; i < 3; ++i)
            for (j = 0; j < 3; ++j) {
                a4[i + j] = i256_add(a4[i + j], i256_mul(a2[i], a2[j]));
                b3b[i + j] = i256_add(b3b[i + j], i256_mul(b2[i], b12[j]));
            }
        for (i = 0; i < 6; ++i) { lhs[i] = i256_from_i64(0); rhs[i] = i256_from_i64(0); }
        for (i = 0; i < 5; ++i)
            for (j = 0; j < 2; ++j) {
                lhs[i + j] = i256_add(lhs[i + j], i256_mul(a4[i], i256_from_i64(pA2[j])));
                rhs[i + j] = i256_add(rhs[i + j], i256_mul(b3b[i], i256_from_i64(pW[j])));
            }
        for (i = 0; i < 6; ++i) {
            lhs[i] = i256_mul(lhs[i], i256_from_i64(10000));
            diff[i] = i256_sub(lhs[i], rhs[i]);
            sumd = i256_add(sumd, diff[i]);
            if (i == 0 && !i256_is_zero(diff[i])) ok = 0;
            if (i > 0 && i256_cmp(diff[i], i256_from_i64(0)) <= 0) ok = 0;
        }
        record(47, ok, i256_mod_pos(sumd, UINT64_C(1000000007)));
    }

    /* T48 */
    {
        int64_t u, v, w48 = 0;
        int ok = 1;
        for (u = 1; u <= 20; ++u)
            for (v = 0; v < 10; ++v) {
                int64_t w = 100 * (u + v);
                I256 lv = i256_mul(i256_mul(i256_pow(i256_from_i64(w + 8 * u), 4), i256_from_i64(10 * w - 177 * u)), i256_from_i64(10000));
                I256 rv = i256_mul(i256_mul(i256_pow(i256_from_i64(10 * w + 37 * u), 3), i256_from_i64(100 * w + u)), i256_from_i64(w));
                if (i256_cmp(lv, rv) < 0) ok = 0;
                else w48 += i256_mod_pos(i256_sub(lv, rv), UINT64_C(1000003));
            }
        record(48, ok, w48);
    }

    /* T49 */
    {
        I256 p10_16 = i256_pow(i256_from_i64(10000), 4);
        I256 p10_48 = i256_pow(p10_16, 3);
        I256 p2_96 = i256_shl(i256_from_i64(1), 96);
        I256 p10_17 = i256_mul(p10_16, i256_from_i64(10));
        I256 rhs = i256_mul(i256_mul(i256_from_i64(126), p10_17), p2_96);
        I256 quot = i256_shr_u(p10_48, 96);
        record(49, (i256_cmp(p10_48, rhs) > 0) && (58 * 4 == 29 * 8), i256_mod_pos(quot, UINT64_C(1000000007)));
    }

    /* T50 */
    {
        const int64_t ls[3] = {10, 20, 50};
        int i, ok = 1;
        int64_t w50 = 0;
        for (i = 0; i < 3; ++i) {
            int64_t lv = ls[i];
            I256 num1 = i256_pow(i256_from_i64(24 * lv * lv * lv * lv), 3);
            I256 den1 = i256_pow(i256_from_i64(4 * lv * lv * lv), 4);
            int64_t num2 = (6 * lv) * (6 * lv) * (6 * lv) * (6 * lv);
            int64_t den2 = 24 * lv * lv * lv * lv;
            if (i256_cmp(num1, i256_mul(i256_from_i64(54), den1)) != 0 || num2 != 54 * den2) ok = 0;
            w50 += lv * 54;
        }
        record(50, ok, w50);
    }

    /* T51 */
    {
        int64_t x0 = 2, x1 = 1, x2 = -1, x3 = -2, d0 = 1, d1 = 2, d2 = 2, d3 = 1;
        int ok = (d0*x0 + d1*x1 + d2*x2 + d3*x3 == 0 && 2*(x0-x1) == d0*x0
                  && 2*(2*x1-x0-x2) == d1*x1 && 2*(2*x2-x1-x3) == d2*x2
                  && 2*(x3-x2) == d3*x3 && 1*3 < 2*2);
        record(51, ok, 1234);
    }

    /* T52..T54 */
    {
        int t4, o4, t5, o5, t6, o6;
        check_all_both_conn_sylvester(4, 2, 3, &t4, &o4);
        record(52, t4 == 6 && o4 == 0, (int64_t)t4 * 100 + o4);
        check_all_both_conn_sylvester(5, 2, 4, &t5, &o5);
        record(53, t5 == 216 && o5 == 216, (int64_t)t5 * 1000 + o5);
        check_all_both_conn_sylvester(6, 2, 5, &t6, &o6);
        record(54, t6 == 10320 && o6 == 10320, (int64_t)t6 * 100000 + o6);
    }

    /* T55 */
    {
        int64_t s, w55 = 0;
        int ok = 1;
        for (s = 1; s <= 20; ++s) {
            int64_t nv = 2 * s + 1, eg = 2 * s, qg = 2 * s * s;
            if (eg * (nv - 1) != 2 * qg) ok = 0;
            w55 += nv;
        }
        record(55, ok, w55);
    }

    /* T56 */
    {
        int64_t nv, w56 = 0;
        int ok = 1;
        for (nv = 5; nv <= 30; ++nv) {
            int64_t vol = 2 * (nv - 1), val = vol * ((nv - 1) * vol - 2);
            if (val <= 0) ok = 0;
            w56 += val;
        }
        record(56, ok, w56);
    }

    /* T57..T60 */
    {
        int t57, o57, t59, o59;
        int adj5[6] = {0,0,0,0,0,0}, cadj5[6] = {0,0,0,0,0,0};
        const int e5[10][2] = {{0,1},{0,2},{0,3},{0,4},{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}};
        int64_t m1[6][6], m2[6][6];
        int i, j, p5l, p5h, p6l, p6h;
        int adj6[6] = {0,0,0,0,0,0}, cadj6[6] = {0,0,0,0,0,0};
        const int e6w[7][2] = {{0,2},{0,3},{0,4},{0,5},{1,4},{1,5},{2,3}};

        check_all_both_conn_sylvester(5, 565, 1000, &t57, &o57);
        record(57, t57 == 216 && o57 == 216, (int64_t)t57 * 1000 + o57);

        for (i = 0; i < 10; ++i) {
            int u = e5[i][0], v = e5[i][1];
            if ((29 >> i) & 1) { adj5[u] |= 1 << v; adj5[v] |= 1 << u; }
            else { cadj5[u] |= 1 << v; cadj5[v] |= 1 << u; }
        }
        build_sylvester_mat(5, adj5, 565, 1000, m1);
        build_sylvester_mat(5, cadj5, 565, 1000, m2);
        p5l = is_pd_bareiss(5, m1) || is_pd_bareiss(5, m2);
        build_sylvester_mat(5, adj5, 566, 1000, m1);
        build_sylvester_mat(5, cadj5, 566, 1000, m2);
        p5h = is_pd_bareiss(5, m1) || is_pd_bareiss(5, m2);
        record(58, is_conn_adj(5, adj5) && is_conn_adj(5, cadj5) && p5l && !p5h, 565566);

        check_all_both_conn_sylvester(6, 479, 1000, &t59, &o59);
        record(59, t59 == 10320 && o59 == 10320, (int64_t)t59 * 100000 + o59);

        for (i = 0; i < 6; ++i)
            for (j = i + 1; j < 6; ++j) {
                int in_e = 0, k;
                for (k = 0; k < 7; ++k) if (e6w[k][0] == i && e6w[k][1] == j) in_e = 1;
                if (in_e) { adj6[i] |= 1 << j; adj6[j] |= 1 << i; }
                else { cadj6[i] |= 1 << j; cadj6[j] |= 1 << i; }
            }
        build_sylvester_mat(6, adj6, 479, 1000, m1);
        build_sylvester_mat(6, cadj6, 479, 1000, m2);
        p6l = is_pd_bareiss(6, m1) || is_pd_bareiss(6, m2);
        build_sylvester_mat(6, adj6, 480, 1000, m1);
        build_sylvester_mat(6, cadj6, 480, 1000, m2);
        p6h = is_pd_bareiss(6, m1) || is_pd_bareiss(6, m2);
        record(60, is_conn_adj(6, adj6) && is_conn_adj(6, cadj6) && p6l && !p6h, 479480);
    }

    printf("SUMMARY passed=%d failed=%d total=60 FNV1A_64=%016llx\n",
           g_passed, g_failed, (unsigned long long)g_hash);
    if (g_failed != 0 || g_passed != 60) {
        printf("VERDICT FAIL\n");
        return 1;
    }
    printf("VERDICT PASS_ALL\n");
    return 0;
}
