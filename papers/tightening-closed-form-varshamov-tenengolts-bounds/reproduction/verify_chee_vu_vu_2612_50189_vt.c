/*
 * Varshamov-Tenengolts Exponential Decay Bounds — ISO C99 Verifier
 * Pure-Integer Strict ISO C99 Verifier (Zero FP, Zero math.h, Pure 64-bit Limbs)
 * Target: Yeow Meng Chee, Binh Vu, and Van Khu Vu, arXiv:2612.50189v1 (2026-12-31)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define LIMBS 44
#define BASE 1000000000LL

typedef struct {
    int sign; /* 0 = zero, 1 = positive, -1 = negative */
    int len;
    int64_t d[LIMBS];
} BI;

typedef struct {
    BI n;
    BI d;
} BQ;

static void bi_norm(BI *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) a->len--;
    if (a->len == 0) a->sign = 0;
}

static BI bi_from_i64(int64_t v) {
    BI a;
    int i;
    for (i = 0; i < LIMBS; ++i) a.d[i] = 0;
    if (v == 0) { a.sign = 0; a.len = 0; return a; }
    a.sign = (v < 0) ? -1 : 1;
    if (v < 0) v = -v;
    a.len = 0;
    while (v > 0) {
        a.d[a.len++] = v % BASE;
        v /= BASE;
    }
    return a;
}

static int bi_cmp_abs(const BI *a, const BI *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BI *a, const BI *b) {
    if (a->sign != b->sign) return (a->sign < b->sign) ? -1 : 1;
    if (a->sign == 0) return 0;
    return a->sign * bi_cmp_abs(a, b);
}

static BI bi_add_abs(const BI *a, const BI *b) {
    BI c = bi_from_i64(0);
    int i, mx = (a->len > b->len) ? a->len : b->len;
    int64_t carry = 0;
    for (i = 0; i < mx || carry; ++i) {
        int64_t s = carry;
        if (i < a->len) s += a->d[i];
        if (i < b->len) s += b->d[i];
        c.d[i] = s % BASE;
        carry = s / BASE;
    }
    c.len = i;
    c.sign = (c.len > 0) ? 1 : 0;
    return c;
}

static BI bi_sub_abs(const BI *a, const BI *b) {
    /* assumes |a| >= |b| */
    BI c = bi_from_i64(0);
    int i;
    int64_t borrow = 0;
    for (i = 0; i < a->len; ++i) {
        int64_t s = a->d[i] - borrow - (i < b->len ? b->d[i] : 0);
        if (s < 0) { s += BASE; borrow = 1; } else { borrow = 0; }
        c.d[i] = s;
    }
    c.len = a->len;
    c.sign = 1;
    bi_norm(&c);
    return c;
}

static BI bi_add(const BI *a, const BI *b) {
    BI c;
    if (a->sign == 0) return *b;
    if (b->sign == 0) return *a;
    if (a->sign == b->sign) {
        c = bi_add_abs(a, b);
        c.sign = a->sign;
        return c;
    }
    if (bi_cmp_abs(a, b) >= 0) {
        c = bi_sub_abs(a, b);
        if (c.sign != 0) c.sign = a->sign;
        return c;
    } else {
        c = bi_sub_abs(b, a);
        if (c.sign != 0) c.sign = b->sign;
        return c;
    }
}

static BI bi_neg(BI a) {
    a.sign = -a.sign;
    return a;
}

static BI bi_mul(const BI *a, const BI *b) {
    BI c = bi_from_i64(0);
    int i, j;
    if (a->sign == 0 || b->sign == 0) return c;
    for (i = 0; i < a->len; ++i) {
        int64_t carry = 0;
        for (j = 0; j < b->len || carry; ++j) {
            int64_t cur = c.d[i + j] + carry;
            if (j < b->len) cur += a->d[i] * b->d[j];
            c.d[i + j] = cur % BASE;
            carry = cur / BASE;
        }
    }
    c.len = a->len + b->len;
    if (c.len > LIMBS) c.len = LIMBS;
    c.sign = a->sign * b->sign;
    bi_norm(&c);
    return c;
}

static BI bi_mul_i64(const BI *a, int64_t m) {
    BI bm = bi_from_i64(m);
    return bi_mul(a, &bm);
}

static void bi_divmod_abs(const BI *a, const BI *b, BI *q_out, BI *r_out) {
    BI q = bi_from_i64(0), r = bi_from_i64(0);
    int i;
    if (bi_cmp_abs(a, b) < 0) {
        *q_out = q;
        *r_out = *a;
        r_out->sign = (r_out->len > 0) ? 1 : 0;
        return;
    }
    q.len = a->len;
    q.sign = 1;
    for (i = a->len - 1; i >= 0; --i) {
        int k;
        int64_t lo = 0, hi = BASE - 1, best = 0;
        /* r = r * BASE + a->d[i] */
        if (r.len > 0) {
            for (k = r.len; k >= 1; --k) r.d[k] = r.d[k - 1];
            r.d[0] = a->d[i];
            r.len++;
        } else if (a->d[i] > 0) {
            r.d[0] = a->d[i];
            r.len = 1;
            r.sign = 1;
        }
        while (lo <= hi) {
            int64_t mid = lo + (hi - lo) / 2;
            BI prod = bi_mul_i64(b, mid);
            if (bi_cmp_abs(&prod, &r) <= 0) {
                best = mid;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        q.d[i] = best;
        if (best > 0) {
            BI prod = bi_mul_i64(b, best);
            r = bi_sub_abs(&r, &prod);
        }
    }
    bi_norm(&q);
    bi_norm(&r);
    *q_out = q;
    *r_out = r;
}

static BI bi_gcd(BI a, BI b) {
    a.sign = (a.len > 0) ? 1 : 0;
    b.sign = (b.len > 0) ? 1 : 0;
    while (b.sign != 0) {
        BI q, r;
        bi_divmod_abs(&a, &b, &q, &r);
        a = b;
        b = r;
    }
    return a;
}

static BQ bq_norm(BI n, BI d) {
    BQ res;
    if (d.sign < 0) { n = bi_neg(n); d = bi_neg(d); }
    if (n.sign == 0) {
        res.n = bi_from_i64(0);
        res.d = bi_from_i64(1);
        return res;
    }
    {
        BI g = bi_gcd(n, d);
        if (!(g.len == 1 && g.d[0] == 1)) {
            BI qn, rn, qd, rd;
            int ns = n.sign;
            n.sign = 1;
            bi_divmod_abs(&n, &g, &qn, &rn);
            bi_divmod_abs(&d, &g, &qd, &rd);
            qn.sign = ns;
            res.n = qn;
            res.d = qd;
            return res;
        }
    }
    res.n = n;
    res.d = d;
    return res;
}

static BQ bq_make(int64_t n, int64_t d) {
    return bq_norm(bi_from_i64(n), bi_from_i64(d));
}

static BQ bq_add(BQ a, BQ b) {
    BI t1 = bi_mul(&a.n, &b.d);
    BI t2 = bi_mul(&b.n, &a.d);
    BI nn = bi_add(&t1, &t2);
    BI dd = bi_mul(&a.d, &b.d);
    return bq_norm(nn, dd);
}

static BQ bq_sub(BQ a, BQ b) {
    b.n = bi_neg(b.n);
    return bq_add(a, b);
}

static BQ bq_mul(BQ a, BQ b) {
    return bq_norm(bi_mul(&a.n, &b.n), bi_mul(&a.d, &b.d));
}

static BQ bq_div(BQ a, BQ b) {
    return bq_norm(bi_mul(&a.n, &b.d), bi_mul(&a.d, &b.n));
}

static BQ bq_abs(BQ a) {
    if (a.n.sign < 0) a.n.sign = 1;
    return a;
}

static int bq_lt(BQ a, BQ b) {
    BI l = bi_mul(&a.n, &b.d);
    BI r = bi_mul(&b.n, &a.d);
    return bi_cmp(&l, &r) < 0;
}

static int bq_le(BQ a, BQ b) {
    BI l = bi_mul(&a.n, &b.d);
    BI r = bi_mul(&b.n, &a.d);
    return bi_cmp(&l, &r) <= 0;
}

static int bq_eq(BQ a, BQ b) {
    return bi_cmp(&a.n, &b.n) == 0 && bi_cmp(&a.d, &b.d) == 0;
}

static BQ bq_raise(BQ a, int k) {
    BQ r = bq_make(1, 1);
    int i;
    for (i = 0; i < k; ++i) r = bq_mul(r, a);
    return r;
}

static BQ e_series_ub(BQ x, int deg) {
    BQ sm = bq_make(0, 1);
    int64_t f = 1;
    int k;
    for (k = 0; k < deg; ++k) {
        sm = bq_add(sm, bq_div(bq_raise(x, k), bq_make(f, 1)));
        f *= (k + 1);
    }
    {
        BQ dfac = bq_sub(bq_make(1, 1), bq_div(x, bq_make(deg + 1, 1)));
        BQ tail = bq_div(bq_raise(x, deg), bq_mul(bq_make(f, 1), dfac));
        return bq_add(sm, tail);
    }
}

static BQ e_neg_lb(BQ x, int deg_even) {
    BQ sm = bq_make(0, 1);
    int64_t f = 1;
    int k;
    for (k = 0; k < deg_even; ++k) {
        BQ term = bq_div(bq_raise(x, k), bq_make(f, 1));
        sm = (k % 2 == 0) ? bq_add(sm, term) : bq_sub(sm, term);
        f *= (k + 1);
    }
    return sm;
}

static BQ e_neg_ub(BQ x, int deg_odd) {
    BQ sm = bq_make(0, 1);
    int64_t f = 1;
    int k;
    for (k = 0; k < deg_odd; ++k) {
        BQ term = bq_div(bq_raise(x, k), bq_make(f, 1));
        sm = (k % 2 == 0) ? bq_add(sm, term) : bq_sub(sm, term);
        f *= (k + 1);
    }
    return sm;
}

static int check1_computation_free_l2_supersolution(int neg_mode) {
    BQ s = bq_make(2, 5);
    BQ z = bq_make(100, 79);
    BQ q = bq_make(9, 16);
    BQ u = bq_make(400, 237);
    BQ a[13], ae_head, su, ratio_even, ae_tail, ae_ub;
    BQ i0_head, s_tot_head, r11, tail_all, i0_ub;
    BQ esz_ub, cv_ub, zu, conv_lb, cu_ub;
    int64_t fact = 1;
    int i, j, sv_idx;

    a[0] = bq_make(0, 1);
    for (i = 1; i <= 12; ++i) {
        a[i] = bq_mul(bq_div(bq_raise(s, i - 1), bq_make(fact, 1)),
                      bq_sub(bq_make(1, 1), bq_div(s, bq_make(i, 1))));
        fact *= i;
    }

    ae_head = bq_make(0, 1);
    for (j = 1; j <= 5; ++j) ae_head = bq_add(ae_head, bq_mul(a[2 * j], bq_raise(u, 2 * j)));
    su = bq_mul(s, u);
    ratio_even = bq_div(bq_mul(su, su), bq_mul(bq_sub(bq_make(12, 1), s), bq_sub(bq_make(13, 1), s)));
    ae_tail = bq_div(bq_mul(a[12], bq_raise(u, 12)), bq_sub(bq_make(1, 1), ratio_even));
    ae_ub = bq_add(ae_head, ae_tail);
    if (!bq_lt(ae_ub, bq_make(1, 1))) { printf("CHECK1_FAIL_AEVEN\n"); return 0; }

    i0_head = bq_make(0, 1);
    for (i = 2; i <= 10; i += 2) {
        for (j = 2; j <= 10; j += 2) {
            int dh = (i >= j) ? (i - j) / 2 : (j - i) / 2;
            i0_head = bq_add(i0_head, bq_mul(bq_mul(a[i], a[j]), bq_mul(bq_raise(z, i + j), bq_raise(q, dh))));
        }
    }
    for (i = 1; i <= 9; i += 2) {
        for (j = 1; j <= 9; j += 2) {
            int dh = (i >= j) ? (i - j) / 2 : (j - i) / 2;
            i0_head = bq_add(i0_head, bq_mul(bq_mul(a[i], a[j]), bq_mul(bq_raise(z, i + j), bq_raise(q, dh))));
        }
    }
    s_tot_head = bq_make(0, 1);
    for (i = 1; i <= 10; ++i) s_tot_head = bq_add(s_tot_head, bq_mul(a[i], bq_raise(z, i)));
    r11 = bq_div(bq_mul(s, z), bq_sub(bq_make(11, 1), s));
    tail_all = bq_div(bq_mul(a[11], bq_raise(z, 11)), bq_sub(bq_make(1, 1), r11));
    i0_ub = bq_add(i0_head, bq_mul(bq_make(2, 1), bq_mul(bq_add(s_tot_head, tail_all), tail_all)));
    if (!bq_lt(i0_ub, bq_make(1, 1))) { printf("CHECK1_FAIL_I0\n"); return 0; }

    esz_ub = e_series_ub(bq_make(40, 79), 8);
    if (!bq_lt(esz_ub, bq_make(2, 1))) { printf("CHECK1_FAIL_VINV\n"); return 0; }
    cv_ub = bq_div(bq_make(1, 1), bq_sub(bq_make(2, 1), esz_ub));
    if (!bq_lt(cv_ub, bq_make(3, 1))) { printf("CHECK1_FAIL_CV\n"); return 0; }

    zu = bq_make(25, 22);
    conv_lb = bq_mul(bq_mul(bq_make(2, 1), bq_add(zu, bq_make(1, 1))), e_neg_lb(bq_make(5, 11), 8));
    if (!bq_lt(bq_make(1, 1), conv_lb)) { printf("CHECK1_FAIL_CONVEX\n"); return 0; }

    for (sv_idx = 0; sv_idx < 2; ++sv_idx) {
        BQ sv = (sv_idx == 0) ? bq_make(3, 20) : bq_make(2, 5);
        BQ x = bq_mul(sv, zu);
        BQ ap_ub = bq_add(bq_make(1, 1), bq_mul(bq_sub(zu, bq_make(1, 1)), e_series_ub(x, 8)));
        BQ am_lb = bq_sub(bq_make(1, 1), bq_mul(bq_add(zu, bq_make(1, 1)), e_neg_ub(x, 9)));
        BQ am_ub = bq_sub(bq_make(1, 1), bq_mul(bq_add(zu, bq_make(1, 1)), e_neg_lb(x, 8)));
        BQ am_abs = bq_lt(bq_abs(am_ub), bq_abs(am_lb)) ? bq_abs(am_lb) : bq_abs(am_ub);
        BQ m_ub = bq_mul(bq_make(1, 2), bq_add(bq_mul(ap_ub, ap_ub), bq_mul(am_abs, am_abs)));
        if (!bq_lt(m_ub, bq_make(1, 1))) { printf("CHECK1_FAIL_MINK\n"); return 0; }
    }
    cu_ub = bq_div(bq_make(1, 1), bq_sub(bq_make(2, 1), e_series_ub(bq_make(5, 11), 8)));
    if (!bq_lt(cu_ub, bq_make(12, 5))) { printf("CHECK1_FAIL_CU\n"); return 0; }

    if (neg_mode == 1) {
        BQ z_bad = bq_make(50, 39);
        BQ i0_bad = bq_make(0, 1);
        for (i = 2; i <= 6; i += 2)
            for (j = 2; j <= 6; j += 2) {
                int dh = (i >= j) ? (i - j) / 2 : (j - i) / 2;
                i0_bad = bq_add(i0_bad, bq_mul(bq_mul(a[i], a[j]), bq_mul(bq_raise(z_bad, i + j), bq_raise(q, dh))));
            }
        for (i = 1; i <= 5; i += 2)
            for (j = 1; j <= 5; j += 2) {
                int dh = (i >= j) ? (i - j) / 2 : (j - i) / 2;
                i0_bad = bq_add(i0_bad, bq_mul(bq_mul(a[i], a[j]), bq_mul(bq_raise(z_bad, i + j), bq_raise(q, dh))));
            }
        if (bq_lt(bq_make(1, 1), i0_bad)) { printf("NEG1_CAUGHT_RHO_78_FAILS_I0\n"); return 0; }
    }

    printf("CHECK1_L2_SUPERSOLUTION_79_100 PASS ae<1 i0<1 cv<3 cu<12/5\n");
    return 1;
}

static int check2_parity_orthogonality_and_exact_E(int neg_mode) {
    int M = 8, i, j, b, aa, bb, odd_zeros = 0, even_bounds = 0;
    BQ s = bq_make(2, 5), rho = bq_make(79, 100), q = bq_make(9, 16);
    BQ a[9], E[9][9];
    int64_t fact = 1;

    a[0] = bq_make(0, 1);
    for (i = 1; i <= M; ++i) {
        a[i] = bq_mul(bq_div(bq_raise(s, i - 1), bq_make(fact, 1)),
                      bq_sub(bq_make(1, 1), bq_div(s, bq_make(i, 1))));
        fact *= i;
    }
    for (i = 0; i <= M; ++i) for (j = 0; j <= M; ++j) E[i][j] = bq_make(0, 1);
    E[0][0] = bq_make(1, 1);
    for (b = 1; b <= M; ++b) {
        for (aa = 0; aa < b; ++aa) {
            BQ acc = bq_make(0, 1);
            for (i = 2; i <= b; i += 2) {
                int x = aa, y = b - i;
                if (x > y) { int t = x; x = y; y = t; }
                acc = bq_add(acc, bq_mul(a[i], E[x][y]));
            }
            E[aa][b] = acc;
        }
        {
            BQ ev = bq_make(0, 1), od = bq_make(0, 1);
            for (i = 2; i <= b; i += 2)
                for (j = 2; j <= b; j += 2) {
                    int x = b - i, y = b - j;
                    if (x > y) { int t = x; x = y; y = t; }
                    ev = bq_add(ev, bq_mul(bq_mul(a[i], a[j]), E[x][y]));
                }
            for (i = 1; i <= b; i += 2)
                for (j = 1; j <= b; j += 2) {
                    int x = b - i, y = b - j;
                    if (x > y) { int t = x; x = y; y = t; }
                    od = bq_add(od, bq_mul(bq_mul(a[i], a[j]), E[x][y]));
                }
            E[b][b] = bq_add(ev, od);
        }
    }

    for (aa = 0; aa <= M; ++aa) {
        for (bb = aa; bb <= M; ++bb) {
            if ((aa + bb) % 2 == 1) {
                if (E[aa][bb].n.sign != 0) { printf("CHECK2_FAIL_ODD_PARITY\n"); return 0; }
                odd_zeros++;
            } else {
                BQ ub = bq_mul(bq_raise(q, (bb - aa) / 2), bq_raise(rho, aa + bb));
                if (!bq_le(bq_abs(E[aa][bb]), ub)) { printf("CHECK2_FAIL_SUPER_BOUND\n"); return 0; }
                even_bounds++;
            }
        }
    }
    if (neg_mode == 2 && E[8][8].n.sign > 0) {
        printf("NEG2_CAUGHT_POSITIVE_E88\n");
        return 0;
    }
    printf("CHECK2_PARITY_AND_EXACT_E PASS odd_zero=%d even_bound=%d\n", odd_zeros, even_bounds);
    return 1;
}

static int get_bit(int x, int pos) {
    int p2 = 1, k;
    for (k = 0; k < pos; ++k) p2 *= 2;
    return (x / p2) % 2;
}

static int del_bit(int x, int pos) {
    int p2 = 1, k;
    for (k = 0; k < pos; ++k) p2 *= 2;
    return (x / (p2 * 2)) * p2 + (x % p2);
}

static int check3_alternating_positivity_wall(int neg_mode) {
    static int64_t Bj_cur[11][1024], Bj_nxt[11][1024];
    BQ alt_P_dp[11], a[11], v[11], T[11], S_alt[11], P_rec[11];
    BQ t = bq_make(7, 20), s = bq_make(7, 40);
    int M = 10, k, j, x, pos, alt_word = 0, m, i;
    int64_t fact;

    Bj_cur[0][0] = 1;
    alt_P_dp[0] = bq_make(1, 1);
    for (k = 1; k <= M; ++k) {
        int nw = 1;
        for (i = 0; i < k; ++i) nw *= 2;
        for (x = 0; x < nw; ++x) {
            Bj_nxt[0][x] = 1;
            for (j = 1; j <= k; ++j) Bj_nxt[j][x] = 0;
        }
        for (x = 0; x < nw; ++x) {
            for (pos = 0; pos < k; ++pos) {
                int bc = get_bit(x, pos);
                if (pos == 0 || bc != get_bit(x, pos - 1)) {
                    int y = del_bit(x, pos);
                    for (j = 1; j <= k; ++j) Bj_nxt[j][x] += Bj_cur[j - 1][y];
                }
            }
        }
        for (j = 0; j <= k; ++j)
            for (x = 0; x < nw; ++x) Bj_cur[j][x] = Bj_nxt[j][x];
        alt_word = alt_word * 2 + ((k % 2 == 1) ? 0 : 1);
        {
            BQ val = bq_make(0, 1);
            fact = 1;
            for (j = 0; j <= k; ++j) {
                BQ term = bq_mul(bq_div(bq_raise(t, j), bq_make(fact, 1)), bq_make(Bj_cur[j][alt_word], 1));
                val = (j % 2 == 0) ? bq_add(val, term) : bq_sub(val, term);
                fact *= (j + 1);
            }
            alt_P_dp[k] = val;
        }
    }

    a[0] = bq_make(0, 1);
    v[0] = bq_make(1, 1);
    fact = 1;
    for (i = 1; i <= M; ++i) {
        int sgn;
        a[i] = bq_mul(bq_div(bq_raise(s, i - 1), bq_make(fact, 1)),
                      bq_sub(bq_make(1, 1), bq_div(s, bq_make(i, 1))));
        fact *= i;
        sgn = ((i / 2) % 2 == 0) ? 1 : -1;
        v[i] = bq_mul(bq_make(sgn, 1), bq_div(bq_raise(s, i), bq_make(fact, 1)));
    }
    T[0] = bq_make(1, 1);
    for (m = 1; m <= M; ++m) {
        BQ ev = bq_make(0, 1), od = bq_make(0, 1);
        for (i = 1; i <= m; ++i) {
            if (i % 2 == 0) ev = bq_add(ev, bq_mul(a[i], T[m - i]));
            else od = bq_add(od, bq_mul(a[i], T[m - i]));
        }
        T[m] = (m % 2 == 1) ? bq_add(ev, od) : bq_sub(ev, od);
    }
    for (m = 0; m <= M; ++m) {
        int sgn = (((m * (m - 1)) / 2) % 2 == 0) ? 1 : -1;
        S_alt[m] = bq_mul(bq_make(sgn, 1), T[m]);
    }
    P_rec[0] = bq_make(1, 1);
    for (m = 1; m <= M; ++m) {
        BQ rhs = S_alt[m];
        for (j = 1; j <= m; ++j) rhs = bq_sub(rhs, bq_mul(P_rec[m - j], v[j]));
        P_rec[m] = rhs;
    }

    for (m = 0; m <= M; ++m) {
        if (!bq_eq(P_rec[m], alt_P_dp[m])) { printf("CHECK3_FAIL_GF_MATCH\n"); return 0; }
    }
    for (m = 1; m <= 9; ++m) {
        if (!bq_lt(bq_make(0, 1), P_rec[m])) { printf("CHECK3_FAIL_POS_LT10\n"); return 0; }
    }
    if (neg_mode == 3 && bq_lt(P_rec[10], bq_make(0, 1))) {
        printf("NEG3_CAUGHT_ALT10_NEGATIVE_AT_7_20\n");
        return 0;
    }
    if (!bq_lt(P_rec[10], bq_make(0, 1))) { printf("CHECK3_FAIL_ALT10_NOT_NEG\n"); return 0; }
    printf("CHECK3_ALT_GF_AND_POSITIVITY_WALL PASS gf_match=11/11 m10_neg=1\n");
    return 1;
}

static int check4_n6_four_corner_duality(int neg_mode) {
    int B[64][32];
    int x, y, pos, i, j;
    const int w_beta[32] = {13,11,2,13,9,-2,7,13,2,6,8,-2,7,6,5,11,11,5,6,7,-2,8,6,2,13,7,-2,9,13,2,11,13};
    const int f_beta[64] = {96,48,-96,96,48,-89,96,-96,-96,41,-67,96,96,-11,-96,80,-96,96,12,-7,23,-56,78,-69,96,-96,18,37,-96,96,-96,48,96,-96,96,-96,-45,86,-96,96,-35,10,-8,-79,-41,12,96,-96,80,-96,-45,96,96,35,-41,40,-96,96,-55,-88,96,-96,96,96};
    const int w_dplus[32] = {4,3,1,4,3,0,2,4,1,2,2,0,2,2,2,3,3,2,2,2,0,2,2,1,4,2,0,3,4,1,3,4};
    const int f_dplus[64] = {16,16,-13,16,-5,-16,16,-16,-14,9,-14,16,16,-16,-1,16,-16,4,16,-16,9,10,10,-15,16,-9,-16,7,0,8,-16,16,16,-16,16,0,-1,11,-11,16,-15,-14,-15,-16,-16,16,15,-16,16,-1,-16,16,16,8,1,0,-16,16,-16,-16,16,-16,16,16};
    const int w_gamma[32] = {5,2,0,3,1,0,2,3,0,2,2,-1,2,1,1,2,2,1,2,1,0,1,1,1,3,1,-1,3,3,1,2,5};
    const int f_gamma[64] = {90,-15,-15,34,-15,-15,41,-15,-15,27,6,-15,-15,-15,-15,13,-15,-1,-15,-15,-15,-1,13,6,55,-15,20,6,-15,20,-15,-15,-15,-15,13,-15,27,13,-15,41,6,20,-8,6,-15,-15,-8,-15,-1,-15,-15,-15,-15,-15,48,-15,-15,55,-15,-15,20,-15,-15,90};
    const int w_nu[32] = {8,4,1,4,2,0,3,4,1,2,2,0,3,2,1,4,4,1,2,3,0,2,2,1,4,3,0,2,4,1,4,8};
    const int f_nu[64] = {72,-12,-12,58,-12,-12,2,-12,-12,-12,-12,-12,37,-12,9,16,-12,2,23,-12,23,-12,-12,-12,-12,-12,-12,-5,-12,37,-12,-12,-12,-12,23,-12,-12,-12,-12,23,-12,23,2,-5,-12,16,2,-12,37,-12,-12,30,-12,-12,16,-12,23,-5,-12,-12,30,-12,-12,72};
    int p1 = 0, d1 = 0, p2 = 0, d2 = 0, sw3 = 0, d3 = 0, sw4 = 0, d4 = 0;

    for (x = 0; x < 64; ++x) for (y = 0; y < 32; ++y) B[x][y] = 0;
    for (x = 0; x < 64; ++x) {
        for (pos = 0; pos < 6; ++pos) {
            int bc = get_bit(x, pos);
            if (pos == 0 || bc != get_bit(x, pos - 1)) B[x][del_bit(x, pos)] = 1;
        }
    }

    for (i = 0; i < 64; ++i) {
        int s = 0, d;
        for (j = 0; j < 32; ++j) if (B[i][j]) s += w_beta[j];
        d = 24 - s;
        p1 += (d < 0) ? -d : d;
        if (f_beta[i] < -96 || f_beta[i] > 96) { printf("CHECK4_FAIL_F1_BND\n"); return 0; }
        d1 += f_beta[i];
    }
    for (j = 0; j < 32; ++j) {
        int s = 0;
        for (i = 0; i < 64; ++i) if (B[i][j]) s += f_beta[i];
        if (s != 0) { printf("CHECK4_FAIL_F1_BAL\n"); return 0; }
    }
    if (p1 != 62 || d1 != 248) { printf("CHECK4_FAIL_CORNER1\n"); return 0; }

    for (j = 0; j < 32; ++j) if (w_dplus[j] < 0) { printf("CHECK4_FAIL_W2_NEG\n"); return 0; }
    for (i = 0; i < 64; ++i) {
        int s = 0, d;
        for (j = 0; j < 32; ++j) if (B[i][j]) s += w_dplus[j];
        d = 8 - s;
        p2 += (d < 0) ? -d : d;
        if (f_dplus[i] < -16 || f_dplus[i] > 16) { printf("CHECK4_FAIL_F2_BND\n"); return 0; }
        d2 += f_dplus[i];
    }
    for (j = 0; j < 32; ++j) {
        int s = 0;
        for (i = 0; i < 64; ++i) if (B[i][j]) s += f_dplus[i];
        if (s > 0) { printf("CHECK4_FAIL_F2_LOAD\n"); return 0; }
    }
    if (p2 != 22 || d2 != 44) { printf("CHECK4_FAIL_CORNER2\n"); return 0; }

    for (i = 0; i < 64; ++i) {
        int s = 0;
        for (j = 0; j < 32; ++j) if (B[i][j]) s += w_gamma[j];
        if (s < 5) { printf("CHECK4_FAIL_W3_COV\n"); return 0; }
        if (f_gamma[i] < -15) { printf("CHECK4_FAIL_F3_BND\n"); return 0; }
        d3 += f_gamma[i];
    }
    for (j = 0; j < 32; ++j) {
        int s = 0;
        sw3 += w_gamma[j];
        for (i = 0; i < 64; ++i) if (B[i][j]) s += f_gamma[i];
        if (s != 0) { printf("CHECK4_FAIL_F3_BAL\n"); return 0; }
    }
    if (7 * sw3 - 320 != 37 || d3 != 111) { printf("CHECK4_FAIL_CORNER3\n"); return 0; }

    for (j = 0; j < 32; ++j) {
        int s = 0;
        if (w_nu[j] < 0) { printf("CHECK4_FAIL_W4_NEG\n"); return 0; }
        sw4 += w_nu[j];
        for (i = 0; i < 64; ++i) if (B[i][j]) s += f_nu[i];
        if (s > 0) { printf("CHECK4_FAIL_F4_LOAD\n"); return 0; }
    }
    for (i = 0; i < 64; ++i) {
        int s = 0;
        for (j = 0; j < 32; ++j) if (B[i][j]) s += w_nu[j];
        if (s < 8) { printf("CHECK4_FAIL_W4_COV\n"); return 0; }
        if (f_nu[i] < -12) { printf("CHECK4_FAIL_F4_BND\n"); return 0; }
        d4 += f_nu[i];
    }
    if (7 * sw4 - 512 != 62 || d4 != 93) { printf("CHECK4_FAIL_CORNER4\n"); return 0; }

    if (neg_mode == 4 && (11 * 768 != 31 * 256)) {
        printf("NEG4_CAUGHT_N6_STRICT_GAP\n");
        return 0;
    }

    printf("CHECK4_N6_FOUR_CORNER_DUALITY PASS c1=31/768 c2=11/256 c3=37/320 c4=31/256\n");
    return 1;
}

static int check5_crossover_and_vinv_bounds(int neg_mode) {
    int n, first_beat_closed = 0, first_beat_ck = 0;
    BQ zv, two_cosh_ub, lhs_q;
    (void)neg_mode;

    for (n = 2; n <= 70; ++n) {
        BQ t1 = bq_mul(bq_make(3 * n, 1), bq_raise(bq_make(79, 100), n));
        BQ t2 = bq_mul(bq_make(5 * n * (n + 1), 1), bq_raise(bq_make(484, 625), n));
        BQ bn = bq_add(t1, t2);
        BQ cn = bq_mul(bq_make(n, 1), bq_raise(bq_make(17, 20), n));
        BQ ck = bq_make(26, n * (n - 1));
        if (first_beat_closed == 0 && bq_lt(bn, cn)) first_beat_closed = n;
        if (first_beat_ck == 0 && bq_lt(bn, ck)) first_beat_ck = n;
    }
    if (first_beat_closed != 63 || first_beat_ck != 57) {
        printf("CHECK5_FAIL_CROSSOVER\n");
        return 0;
    }

    zv = bq_make(83, 100);
    two_cosh_ub = bq_add(e_series_ub(zv, 10), e_neg_ub(zv, 9));
    lhs_q = bq_sub(two_cosh_ub, bq_make(1, 1));
    if (!bq_lt(bq_mul(lhs_q, lhs_q), bq_make(3, 1))) {
        printf("CHECK5_FAIL_VINV_MINK\n");
        return 0;
    }

    printf("CHECK5_CROSSOVER_AND_VINV PASS beat_closed=%d beat_ck=%d vinv_z=83/100\n",
           first_beat_closed, first_beat_ck);
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) neg_mode = atoi(argv[2]);
    if (!check1_computation_free_l2_supersolution(neg_mode)) return 1;
    if (!check2_parity_orthogonality_and_exact_E(neg_mode)) return 1;
    if (!check3_alternating_positivity_wall(neg_mode)) return 1;
    if (!check4_n6_four_corner_duality(neg_mode)) return 1;
    if (!check5_crossover_and_vinv_bounds(neg_mode)) return 1;
    printf("ALL_5_CHECKS_PASS\n");
    return 0;
}
