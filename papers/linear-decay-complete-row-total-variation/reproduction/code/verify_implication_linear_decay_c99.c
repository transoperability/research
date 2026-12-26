/*
 * Float-Free ISO C99 Verifier:
 * Linear-in-delta Complete-Row Total-Variation Decay for the Implication Gate
 * on the Noisy Two-Dimensional Triangular Grid (linear-in-delta scaling for
 * implication, beyond the 1-2*delta^2 bound of Fritschek & Schaefer,
 * arXiv:2612.34641v1; abstract-level attribution).
 *
 * Pure integer arithmetic (exact 64-bit/128-bit and arbitrary-precision scaled rational arithmetic)
 * with bit-exact parity against verify_implication_linear_decay_exact.py (CROSS_LANG_XDIFF=0).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check(int cond, const char *msg) {
    if (!cond) {
        fail_msg(msg);
    }
}

static uint64_t fnv_mix_u64(uint64_t h, uint64_t x) {
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (x & 255ULL)) * FNV_PRIME;
        x >>= 8;
    }
    return h;
}

static int64_t iabs64(int64_t x) {
    return (x < 0) ? -x : x;
}

static int64_t gcd64(int64_t a, int64_t b) {
    a = iabs64(a);
    b = iabs64(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return (a == 0) ? 1 : a;
}

typedef struct {
    int64_t n;
    int64_t d;
} Frac;

static Frac f_mk(int64_t n, int64_t d) {
    Frac r;
    int64_t g;
    check(d != 0, "zero denom");
    if (d < 0) {
        n = -n;
        d = -d;
    }
    g = gcd64(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Frac f_add(Frac a, Frac b) {
    int64_t g = gcd64(a.d, b.d);
    int64_t ad = a.d / g;
    int64_t bd = b.d / g;
    return f_mk(a.n * bd + b.n * ad, ad * b.d);
}

static Frac f_sub(Frac a, Frac b) {
    int64_t g = gcd64(a.d, b.d);
    int64_t ad = a.d / g;
    int64_t bd = b.d / g;
    return f_mk(a.n * bd - b.n * ad, ad * b.d);
}

static Frac f_mul(Frac a, Frac b) {
    int64_t g1 = gcd64(a.n, b.d);
    int64_t g2 = gcd64(b.n, a.d);
    return f_mk((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Frac f_div(Frac a, Frac b) {
    check(b.n != 0, "f_div zero");
    return f_mul(a, f_mk(b.d, b.n));
}

static int f_cmp(Frac a, Frac b) {
    /* Compare via exact 128-bit cross product */
    __int128 lhs = (__int128)a.n * (__int128)b.d;
    __int128 rhs = (__int128)b.n * (__int128)a.d;
    if (lhs < rhs) return -1;
    if (lhs > rhs) return 1;
    return 0;
}

/* ---- Arbitrary-precision unsigned big integer for Suite C exact TV evolution ---- */
#define MAX_LIMBS 32

typedef struct {
    int len;
    uint32_t d[MAX_LIMBS];
} BigU;

static void big_zero(BigU *a) { a->len = 0; }

static void big_from_u64(BigU *a, uint64_t v) {
    a->len = 0;
    while (v > 0) {
        a->d[a->len++] = (uint32_t)(v & 0xFFFFFFFFULL);
        v >>= 32;
    }
}

static uint64_t big_low64(const BigU *a) {
    uint64_t lo = (a->len >= 1) ? (uint64_t)a->d[0] : 0ULL;
    uint64_t hi = (a->len >= 2) ? (uint64_t)a->d[1] : 0ULL;
    return lo | (hi << 32);
}

static int big_cmp(const BigU *a, const BigU *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static void big_add(BigU *dst, const BigU *a, const BigU *b) {
    int n = (a->len > b->len) ? a->len : b->len;
    int i;
    uint64_t carry = 0;
    BigU out;
    out.len = 0;
    for (i = 0; i < n || carry > 0; ++i) {
        uint64_t av = (i < a->len) ? (uint64_t)a->d[i] : 0ULL;
        uint64_t bv = (i < b->len) ? (uint64_t)b->d[i] : 0ULL;
        uint64_t s = av + bv + carry;
        check(out.len < MAX_LIMBS, "big_add overflow");
        out.d[out.len++] = (uint32_t)(s & 0xFFFFFFFFULL);
        carry = s >> 32;
    }
    *dst = out;
}

static void big_abs_diff(BigU *dst, const BigU *a, const BigU *b) {
    const BigU *hi = a, *lo = b;
    int i;
    uint64_t borrow = 0;
    BigU out;
    if (big_cmp(a, b) < 0) {
        hi = b;
        lo = a;
    }
    out.len = hi->len;
    for (i = 0; i < hi->len; ++i) {
        uint64_t av = (uint64_t)hi->d[i];
        uint64_t bv = (i < lo->len) ? (uint64_t)lo->d[i] : 0ULL;
        uint64_t sub = bv + borrow;
        if (av >= sub) {
            out.d[i] = (uint32_t)(av - sub);
            borrow = 0;
        } else {
            out.d[i] = (uint32_t)((1ULL << 32) + av - sub);
            borrow = 1;
        }
    }
    while (out.len > 0 && out.d[out.len - 1] == 0) out.len--;
    *dst = out;
}

static void big_mul_u32(BigU *dst, const BigU *a, uint32_t m) {
    int i;
    uint64_t carry = 0;
    BigU out;
    if (m == 0 || a->len == 0) {
        big_zero(dst);
        return;
    }
    out.len = 0;
    for (i = 0; i < a->len; ++i) {
        uint64_t p = (uint64_t)a->d[i] * (uint64_t)m + carry;
        check(out.len < MAX_LIMBS, "big_mul_u32 overflow");
        out.d[out.len++] = (uint32_t)(p & 0xFFFFFFFFULL);
        carry = p >> 32;
    }
    while (carry > 0) {
        check(out.len < MAX_LIMBS, "big_mul_u32 carry overflow");
        out.d[out.len++] = (uint32_t)(carry & 0xFFFFFFFFULL);
        carry >>= 32;
    }
    *dst = out;
}

static void big_div_u32(BigU *q_out, uint32_t *rem_out, const BigU *a, uint32_t d) {
    BigU q;
    int i;
    uint64_t rem = 0;
    memset(&q, 0, sizeof(q));
    q.len = a->len;
    for (i = a->len - 1; i >= 0; --i) {
        uint64_t cur = (rem << 32) | (uint64_t)a->d[i];
        q.d[i] = (uint32_t)(cur / (uint64_t)d);
        rem = cur % (uint64_t)d;
    }
    while (q.len > 0 && q.d[q.len - 1] == 0) q.len--;
    *q_out = q;
    if (rem_out) *rem_out = (uint32_t)rem;
}

static void big_pow_u32(BigU *dst, uint32_t base, int e_in) {
    BigU res;
    int i;
    big_from_u64(&res, 1ULL);
    for (i = 0; i < e_in; ++i) {
        big_mul_u32(&res, &res, base);
    }
    *dst = res;
}

/* ---- Polynomial arithmetic over Frac (max degree 12) ---- */
typedef struct {
    int deg;
    Frac c[14];
} Poly;

static Poly poly_zero(void) {
    Poly p;
    int i;
    p.deg = 0;
    for (i = 0; i < 14; ++i) p.c[i] = f_mk(0, 1);
    return p;
}

static Poly poly_trim(Poly p) {
    while (p.deg > 0 && p.c[p.deg].n == 0) p.deg--;
    return p;
}

static Poly poly_add(Poly a, Poly b) {
    Poly r = poly_zero();
    int i;
    r.deg = (a.deg > b.deg) ? a.deg : b.deg;
    for (i = 0; i <= r.deg; ++i) {
        Frac va = (i <= a.deg) ? a.c[i] : f_mk(0, 1);
        Frac vb = (i <= b.deg) ? b.c[i] : f_mk(0, 1);
        r.c[i] = f_add(va, vb);
    }
    return poly_trim(r);
}

static Poly poly_sub(Poly a, Poly b) {
    Poly r = poly_zero();
    int i;
    r.deg = (a.deg > b.deg) ? a.deg : b.deg;
    for (i = 0; i <= r.deg; ++i) {
        Frac va = (i <= a.deg) ? a.c[i] : f_mk(0, 1);
        Frac vb = (i <= b.deg) ? b.c[i] : f_mk(0, 1);
        r.c[i] = f_sub(va, vb);
    }
    return poly_trim(r);
}

static Poly poly_mul(Poly a, Poly b) {
    Poly r = poly_zero();
    int i, j;
    check(a.deg + b.deg < 14, "poly_mul deg overflow");
    r.deg = a.deg + b.deg;
    for (i = 0; i <= a.deg; ++i) {
        for (j = 0; j <= b.deg; ++j) {
            r.c[i + j] = f_add(r.c[i + j], f_mul(a.c[i], b.c[j]));
        }
    }
    return poly_trim(r);
}

static Frac poly_eval(Poly p, Frac d) {
    Frac acc = f_mk(0, 1);
    int i;
    for (i = p.deg; i >= 0; --i) {
        acc = f_add(f_mul(acc, d), p.c[i]);
    }
    return acc;
}

static Poly p_const(int64_t n, int64_t d) {
    Poly p = poly_zero();
    p.c[0] = f_mk(n, d);
    return p;
}

static Poly p_lin(int64_t a0, int64_t a1, int64_t den) {
    Poly p = poly_zero();
    p.deg = 1;
    p.c[0] = f_mk(a0, den);
    p.c[1] = f_mk(a1, den);
    return poly_trim(p);
}

static Poly gate_stable_p1_poly(int is_and, int a, int b) {
    Poly pa1 = (a == 1) ? p_lin(1, -1, 1) : p_lin(0, 1, 1);
    Poly pb1 = (b == 1) ? p_lin(1, -1, 1) : p_lin(0, 1, 1);
    if (is_and) return poly_mul(pa1, pb1);
    return poly_sub(p_const(1, 1), poly_mul(poly_sub(p_const(1, 1), pa1), poly_sub(p_const(1, 1), pb1)));
}

static void gate_diff_dist_poly(int is_and, int b, int neg_mode, Poly out[3]) {
    Poly d_var = p_lin(0, 1, 1);
    Poly omd = p_lin(1, -1, 1);
    Poly om2d = p_lin(1, -2, 1);
    Poly d2 = poly_mul(d_var, d_var);
    Poly rsum;
    if (is_and && b == 0) {
        out[0] = poly_add(omd, d2);
        out[1] = poly_mul(d_var, om2d);
        out[2] = d2;
    } else if (is_and && b == 1) {
        out[0] = poly_sub(p_lin(0, 2, 1), d2);
        out[1] = poly_mul(omd, om2d);
        if (neg_mode == 3) {
            out[1] = poly_add(out[1], p_const(1, 10));
        }
        out[2] = poly_mul(d_var, omd);
    } else if (!is_and && b == 0) {
        out[0] = poly_mul(d_var, omd);
        out[1] = poly_mul(omd, om2d);
        out[2] = poly_sub(p_lin(0, 2, 1), d2);
    } else {
        out[0] = d2;
        out[1] = poly_mul(d_var, om2d);
        out[2] = poly_add(omd, d2);
    }
    rsum = poly_add(poly_add(out[0], out[1]), out[2]);
    check(rsum.deg == 0 && rsum.c[0].n == 1 && rsum.c[0].d == 1, "Table 2 row sum != 1");
}

static Poly w_poly(int p, int a, int b) {
    if (p == 1) {
        a = 1 - a;
        b = 1 - b;
    }
    if (a == b) return p_lin(2, 3, 1);
    if (a == 0 && b == 1) return p_const(4, 1);
    return p_lin(0, 6, 1);
}

static int g_binom[12][12];

static void init_binom(void) {
    int n, k;
    for (n = 0; n < 12; ++n) {
        g_binom[n][0] = 1;
        g_binom[n][n] = 1;
        for (k = 1; k < n; ++k) g_binom[n][k] = g_binom[n - 1][k - 1] + g_binom[n - 1][k];
    }
}

static void run_suite_a(int neg_mode, int *out_ctx, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    Poly q_poly = (neg_mode == 1) ? p_lin(10, -11, 10) : p_lin(1, -1, 1);
    Frac deltas[7];
    int mask, ctx_count = 0;
    const int qm[3] = {0, 0, 1};
    const int qp[3] = {0, 1, 1};

    deltas[0] = f_mk(1, 1000); deltas[1] = f_mk(1, 100); deltas[2] = f_mk(1, 20);
    deltas[3] = f_mk(1, 10);   deltas[4] = f_mk(1, 4);   deltas[5] = f_mk(2, 5);
    deltas[6] = f_mk(49, 100);

    check(q_poly.c[0].n == 1 && q_poly.c[0].d == 1, "q(0) == 1 guard");

    for (mask = 0; mask < 16; ++mask) {
        int ll = (mask >> 3) & 1;
        int l = (mask >> 2) & 1;
        int r = (mask >> 1) & 1;
        int rr = mask & 1;
        Poly pL[2], pR[2], dL[3], dR[3];
        Poly exp_len = poly_zero();
        Poly src_w, slack;
        int li, ri, qi, qj, di, j, k, has_pos = 0;

        pL[1] = gate_stable_p1_poly(1, ll, l);
        pL[0] = poly_sub(p_const(1, 1), pL[1]);
        pR[1] = gate_stable_p1_poly(0, r, rr);
        pR[0] = poly_sub(p_const(1, 1), pR[1]);
        gate_diff_dist_poly(0, l, neg_mode, dL);
        gate_diff_dist_poly(1, r, neg_mode, dR);

        for (li = 0; li < 2; ++li) {
            for (ri = 0; ri < 2; ++ri) {
                Poly prLR = poly_mul(pL[li], pR[ri]);
                for (qi = 0; qi < 3; ++qi) {
                    for (qj = 0; qj < 3; ++qj) {
                        Poly sw = poly_zero();
                        Poly pr;
                        if (qm[qi] < qp[qi]) sw = poly_add(sw, w_poly(0, li, qm[qj]));
                        if (qm[qj] < qp[qj]) sw = poly_add(sw, w_poly(1, qp[qi], ri));
                        pr = poly_mul(prLR, poly_mul(dL[qi], dR[qj]));
                        exp_len = poly_add(exp_len, poly_mul(pr, sw));
                    }
                }
            }
        }
        src_w = w_poly(0, l, r);
        slack = poly_sub(poly_mul(q_poly, src_w), exp_len);

        for (di = 0; di < 7; ++di) {
            Frac sv = poly_eval(slack, deltas[di]);
            check(sv.n > 0, "interior multiplicative slack <= 0 on (0, 1/2)");
        }
        for (j = 0; j <= slack.deg; ++j) {
            Frac s = f_mk(0, 1);
            for (k = 0; k <= j; ++k) {
                int64_t coeff = (int64_t)g_binom[slack.deg - k][j - k] * (1LL << (slack.deg - k));
                s = f_add(s, f_mul(slack.c[k], f_mk(coeff, 1)));
            }
            check(s.d == 1 && s.n >= 0, "negative or non-integer Bernstein coefficient");
            if (s.n > 0) has_pos = 1;
            h = fnv_mix_u64(h, (uint64_t)s.n);
        }
        check(has_pos, "all Bernstein coefficients zero");
        ctx_count++;
    }
    *out_ctx = ctx_count;
    *out_h = h;
}

static void run_suite_b(int neg_mode, int *out_bdy, int *out_edges, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    Frac deltas[7];
    int di, bdy_checks = 0, edge_checks = 0;
    int row_mask, i;
    const int qm[3] = {0, 0, 1};
    const int qp[3] = {0, 1, 1};
    Frac d10 = f_mk(1, 10);
    Frac M1_10 = f_div(f_mk(4, 1), d10);
    Frac M0_10 = f_div(f_mk(8, 1), f_mul(d10, d10));

    deltas[0] = f_mk(1, 1000); deltas[1] = f_mk(1, 100); deltas[2] = f_mk(1, 20);
    deltas[3] = f_mk(1, 10);   deltas[4] = f_mk(1, 4);   deltas[5] = f_mk(2, 5);
    deltas[6] = f_mk(49, 100);

    for (di = 0; di < 7; ++di) {
        Frac d = deltas[di];
        Frac M1 = f_div(f_mk(neg_mode == 2 ? 1 : 4, 1), d);
        Frac M0 = f_div(f_mk(8, 1), f_mul(d, d));
        Frac w_rev = f_mul(f_mk(6, 1), d);
        Frac w_con = f_add(f_mk(2, 1), f_mul(f_mk(3, 1), d));
        Frac w_fwd = f_mk(4, 1);
        Frac omd = f_sub(f_mk(1, 1), d);
        Frac om2d = f_sub(f_mk(1, 1), f_mul(f_mk(2, 1), d));
        Frac exp_M0, exp_M1, D_d, lhs_C, rhs_C;

        check(w_rev.n > 0 && f_cmp(w_rev, w_con) < 0 && f_cmp(w_con, w_fwd) < 0 &&
              f_cmp(w_fwd, M1) < 0 && f_cmp(M1, M0) < 0, "weight ordering violated");

        exp_M0 = f_add(f_mul(om2d, M0), f_mul(f_mul(omd, om2d), M1));
        check(f_cmp(exp_M0, f_mul(omd, M0)) < 0, "outer boundary M_0 contraction failed");

        exp_M1 = f_add(f_mul(f_mul(omd, om2d), M1), f_mk(4, 1));
        check(f_cmp(exp_M1, f_mul(omd, M1)) < 0, "inner boundary M_1 contraction failed");

        D_d = f_add(f_add(f_mul(f_mk(2, 1), M0), f_mul(f_mk(2, 1), M1)), f_mk(4, 1));
        lhs_C = f_div(D_d, f_mul(f_mk(6, 1), d));
        rhs_C = f_div(f_add(f_add(f_mk(8, 1), f_mul(f_mk(4, 1), d)), f_mul(f_mk(2, 1), f_mul(d, d))),
                      f_mul(f_mk(3, 1), f_mul(d, f_mul(d, d))));
        check(f_cmp(lhs_C, rhs_C) == 0, "diameter constant identity mismatch");
        h = fnv_mix_u64(h, (uint64_t)lhs_C.n);
        h = fnv_mix_u64(h, (uint64_t)lhs_C.d);
        bdy_checks++;
    }

    for (row_mask = 0; row_mask < 32; ++row_mask) {
        for (i = 0; i < 5; ++i) {
            if (((row_mask >> i) & 1) == 0) {
                Frac omd = f_mk(9, 10);
                Frac om2d = f_mk(8, 10);
                Frac src_w, exp_w;
                if (i == 0 || i == 4) {
                    src_w = M0_10;
                    exp_w = f_add(f_mul(om2d, M0_10), f_mul(f_mul(omd, om2d), M1_10));
                } else if (i == 1 || i == 3) {
                    src_w = M1_10;
                    exp_w = f_add(f_mul(f_mul(omd, om2d), M1_10), f_mk(4, 1));
                } else {
                    int ll = (row_mask >> 0) & 1;
                    int l = (row_mask >> 1) & 1;
                    int r = (row_mask >> 3) & 1;
                    int rr = (row_mask >> 4) & 1;
                    Frac pL[2], pR[2], dL[3], dR[3];
                    Poly dLp[3], dRp[3];
                    int li, ri, qi, qj;
                    src_w = poly_eval(w_poly(0, l, r), d10);
                    pL[1] = poly_eval(gate_stable_p1_poly(1, ll, l), d10);
                    pL[0] = f_sub(f_mk(1, 1), pL[1]);
                    pR[1] = poly_eval(gate_stable_p1_poly(0, r, rr), d10);
                    pR[0] = f_sub(f_mk(1, 1), pR[1]);
                    gate_diff_dist_poly(0, l, 0, dLp);
                    gate_diff_dist_poly(1, r, 0, dRp);
                    for (qi = 0; qi < 3; ++qi) {
                        dL[qi] = poly_eval(dLp[qi], d10);
                        dR[qi] = poly_eval(dRp[qi], d10);
                    }
                    exp_w = f_mk(0, 1);
                    for (li = 0; li < 2; ++li) {
                        for (ri = 0; ri < 2; ++ri) {
                            for (qi = 0; qi < 3; ++qi) {
                                for (qj = 0; qj < 3; ++qj) {
                                    Frac sw = f_mk(0, 1);
                                    Frac pr;
                                    if (qm[qi] < qp[qi]) sw = f_add(sw, poly_eval(w_poly(0, li, qm[qj]), d10));
                                    if (qm[qj] < qp[qj]) sw = f_add(sw, poly_eval(w_poly(1, qp[qi], ri), d10));
                                    pr = f_mul(f_mul(pL[li], pR[ri]), f_mul(dL[qi], dR[qj]));
                                    exp_w = f_add(exp_w, f_mul(pr, sw));
                                }
                            }
                        }
                    }
                }
                check(f_cmp(exp_w, f_mul(omd, src_w)) < 0, "n=5 generating edge failed 1-delta contraction");
                edge_checks++;
            }
        }
    }
    h = fnv_mix_u64(h, (uint64_t)bdy_checks);
    h = fnv_mix_u64(h, (uint64_t)edge_checks);
    *out_bdy = bdy_checks;
    *out_edges = edge_checks;
    *out_h = h;
}

static void reduce_by_prime(BigU *num, int *cnt, uint32_t p) {
    while (*cnt > 0 && num->len > 0) {
        BigU q;
        uint32_t rem = 0;
        big_div_u32(&q, &rem, num, p);
        if (rem != 0) break;
        *num = q;
        (*cnt)--;
    }
}

static void run_suite_c(int *out_depths, uint64_t *out_h) {
    /* Exact integer-scaled complete-row evolution at delta = 1/D_den (D_den in {5, 4}):
     * At step k -> k+1 (width w -> w+1), boundary edges scale by D_den (2 of them)
     * and interior gates scale by D_den^2 (w - 1 of them), so total scale factor is D_den^(2*w).
     * Cumulative denominator at depth k is D_den^(sum_{w=1}^k 2*w) = D_den^(k*(k+1))!
     * At k = 6, D_den = 5: 5^42 ~ 2^98 (fits easily in 4 limbs of BigU!). */
    const uint32_t dens[2] = {5U, 4U};
    uint64_t h = FNV_OFFSET;
    int di, depths_verified = 0;

    for (di = 0; di < 2; ++di) {
        uint32_t D = dens[di];
        static BigU p0[128], p1[128], np0[128], np1[128];
        int k;
        /* Initialize k = 0: p0 = [1, 0], p1 = [0, 1], scale = D^0 = 1 */
        big_from_u64(&p0[0], 1ULL); big_zero(&p0[1]);
        big_zero(&p1[0]); big_from_u64(&p1[1], 1ULL);

        for (k = 0; k <= 6; ++k) {
            int w = k + 1;
            int exp_D = k * (k + 1);
            BigU l1, diff, tv_num, tv_den;
            int x;
            big_zero(&l1);
            for (x = 0; x < (1 << w); ++x) {
                big_abs_diff(&diff, &p1[x], &p0[x]);
                big_add(&l1, &l1, &diff);
            }
            /* tv = l1 / (2 * D^exp_D). Check lb = ((D - 2)/D)^k <= tv <= C_d * ((D - 1)/D)^k! */
            {
                BigU lb_num, lb_rhs;
                big_pow_u32(&lb_num, D - 2U, k);
                big_mul_u32(&lb_num, &lb_num, 2U);
                {
                    BigU d_pow;
                    int i;
                    big_from_u64(&d_pow, 1ULL);
                    for (i = 0; i < exp_D - k; ++i) big_mul_u32(&d_pow, &d_pow, D);
                    /* lb_num * D^(exp_D - k) <= l1 */
                    {
                        BigU prod;
                        /* multiply lb_num by D^(exp_D - k) */
                        prod = lb_num;
                        for (i = 0; i < exp_D - k; ++i) big_mul_u32(&prod, &prod, D);
                        check(big_cmp(&l1, &prod) >= 0, "Delta_k < (1 - 2*delta)^k violated");
                    }
                }
                /* Upper bound: C_d = (8*D^2 + 4*D + 2)*D^5 / (3*(D - 1)^4),
                 * tv <= C_d * (D - 1)^k / D^k
                 * <=> l1 * 3 * (D - 1)^4 * D^k <= 2 * D^exp_D * (8*D^2 + 4*D + 2) * D^5 * (D - 1)^k */
                {
                    BigU ul, ur;
                    int i;
                    ul = l1;
                    big_mul_u32(&ul, &ul, 3U);
                    for (i = 0; i < 4; ++i) big_mul_u32(&ul, &ul, D - 1U);
                    for (i = 0; i < k; ++i) big_mul_u32(&ul, &ul, D);

                    big_from_u64(&ur, (uint64_t)(2U * (8U * D * D + 4U * D + 2U)));
                    for (i = 0; i < exp_D + 5; ++i) big_mul_u32(&ur, &ur, D);
                    for (i = 0; i < k; ++i) big_mul_u32(&ur, &ur, D - 1U);
                    check(big_cmp(&ul, &ur) <= 0, "Delta_k > C_delta * (1 - delta)^k violated");
                }
                (void)lb_rhs;
            }
            /* Reduce tv = l1 / (2 * D^exp_D) to match Python Fraction(tv).numerator & denominator */
            tv_num = l1;
            {
                int cnt2 = (D == 4U) ? (1 + 2 * exp_D) : 1;
                int cnt5 = (D == 5U) ? exp_D : 0;
                reduce_by_prime(&tv_num, &cnt2, 2U);
                reduce_by_prime(&tv_num, &cnt5, 5U);
                big_from_u64(&tv_den, 1ULL);
                {
                    int i;
                    for (i = 0; i < cnt2; ++i) big_mul_u32(&tv_den, &tv_den, 2U);
                    for (i = 0; i < cnt5; ++i) big_mul_u32(&tv_den, &tv_den, 5U);
                }
                h = fnv_mix_u64(h, (uint64_t)k);
                h = fnv_mix_u64(h, big_low64(&tv_num));
                h = fnv_mix_u64(h, big_low64(&tv_den));
            }
            depths_verified++;

            if (k < 6) {
                int next_w = k + 2;
                int copy_idx;
                uint32_t imp1[2][2];
                int a, b;
                for (a = 0; a < 2; ++a) {
                    for (b = 0; b < 2; ++b) {
                        uint32_t pa1 = (a == 1) ? (D - 1U) : 1U;
                        uint32_t pb0 = (b == 0) ? (D - 1U) : 1U;
                        imp1[a][b] = D * D - pa1 * pb0;
                    }
                }
                for (copy_idx = 0; copy_idx < 2; ++copy_idx) {
                    BigU *src = (copy_idx == 0) ? p0 : p1;
                    BigU *dst = (copy_idx == 0) ? np0 : np1;
                    int par, c;
                    for (c = 0; c < (1 << next_w); ++c) big_zero(&dst[c]);
                    for (par = 0; par < (1 << w); ++par) {
                        if (src[par].len == 0) continue;
                        static BigU sub[128], nsub[128];
                        int cur_len = 1, j;
                        sub[0] = src[par];
                        for (j = 0; j < next_w; ++j) {
                            uint32_t p_yes, p_no;
                            int s;
                            if (j == 0) {
                                int bit = par & 1;
                                p_yes = (bit == 1) ? (D - 1U) : 1U;
                                p_no = D - p_yes;
                            } else if (j == next_w - 1) {
                                int bit = (par >> (w - 1)) & 1;
                                p_yes = (bit == 1) ? (D - 1U) : 1U;
                                p_no = D - p_yes;
                            } else {
                                int ba = (par >> (j - 1)) & 1;
                                int bb = (par >> j) & 1;
                                p_yes = imp1[ba][bb];
                                p_no = D * D - p_yes;
                            }
                            for (s = 0; s < cur_len; ++s) {
                                big_mul_u32(&nsub[s], &sub[s], p_no);
                                big_mul_u32(&nsub[s + cur_len], &sub[s], p_yes);
                            }
                            cur_len *= 2;
                            for (s = 0; s < cur_len; ++s) sub[s] = nsub[s];
                        }
                        for (c = 0; c < (1 << next_w); ++c) {
                            big_add(&dst[c], &dst[c], &sub[c]);
                        }
                    }
                }
                {
                    int c;
                    for (c = 0; c < (1 << next_w); ++c) {
                        p0[c] = np0[c];
                        p1[c] = np1[c];
                    }
                }
            }
        }
    }
    *out_depths = depths_verified;
    *out_h = h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int ctx_n, bdy_n, edge_n, dep_n;
    uint64_t ha, hb, hc, total;

    if (argc >= 2) {
        if (strcmp(argv[1], "--negative") == 0) {
            neg_mode = (argc >= 3) ? atoi(argv[2]) : 1;
        } else {
            fail_msg("unknown arguments");
        }
    }
    check(neg_mode >= 0 && neg_mode <= 3, "invalid negative mode");

    init_binom();
    run_suite_a(neg_mode, &ctx_n, &ha);
    run_suite_b(neg_mode, &bdy_n, &edge_n, &hb);
    run_suite_c(&dep_n, &hc);

    total = FNV_OFFSET;
    total = fnv_mix_u64(total, ha);
    total = fnv_mix_u64(total, hb);
    total = fnv_mix_u64(total, hc);

    printf("SUITE_A_INTERIOR_CONTEXTS_CERTIFIED=%d\n", ctx_n);
    printf("SUITE_A_FNV1A_64=%016llx\n", (unsigned long long)ha);
    printf("SUITE_B_BOUNDARY_DELTAS_CERTIFIED=%d\n", bdy_n);
    printf("SUITE_B_N5_EDGES_VERIFIED=%d\n", edge_n);
    printf("SUITE_B_FNV1A_64=%016llx\n", (unsigned long long)hb);
    printf("SUITE_C_EXACT_TV_DEPTHS_VERIFIED=%d\n", dep_n);
    printf("SUITE_C_FNV1A_64=%016llx\n", (unsigned long long)hc);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)total);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
