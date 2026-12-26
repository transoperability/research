/*
 * Exact Integer / BigRat ISO C99 Verifier
 * Target: Lajos Loczi and David I. Ketcheson (KAUST), arXiv:2612.25594v1 (15 Dec 2026),
 *   Conjecture 11.14, Remark 13.5, Proposition 13.4,
 *   Proposition 13.3, and Remark 11.13.
 *
 * Pure ISO C99, arbitrary-precision BigInt (base 10^9 limbs) and exact GCD-reduced BigRat.
 * Produces byte-identical stdout and FNV-1a 64-bit digest with the Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BASE 1000000000U
#define MAX_LIMBS 128

typedef struct {
    int sign; /* -1, 0, +1 */
    int len;
    uint32_t d[MAX_LIMBS];
} BigInt;

typedef struct {
    BigInt num;
    BigInt den; /* always > 0, gcd(|num|, den) = 1 */
} BigRat;

static void bi_zero(BigInt *a) {
    a->sign = 0;
    a->len = 0;
}

static void bi_trim(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
    if (a->len == 0) {
        a->sign = 0;
    }
}

static BigInt bi_from_i64(int64_t v) {
    BigInt a;
    bi_zero(&a);
    if (v == 0) {
        return a;
    }
    uint64_t uv;
    if (v < 0) {
        a.sign = -1;
        uv = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        a.sign = 1;
        uv = (uint64_t)v;
    }
    while (uv > 0) {
        a.d[a.len++] = (uint32_t)(uv % BASE);
        uv /= BASE;
    }
    return a;
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    if (a->len != b->len) {
        return a->len < b->len ? -1 : 1;
    }
    for (int i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) {
            return a->d[i] < b->d[i] ? -1 : 1;
        }
    }
    return 0;
}

static int bi_cmp(const BigInt *a, const BigInt *b) {
    if (a->sign != b->sign) {
        return a->sign < b->sign ? -1 : 1;
    }
    if (a->sign == 0) {
        return 0;
    }
    return a->sign * bi_cmp_abs(a, b);
}

static BigInt bi_neg(BigInt a) {
    a.sign = -a.sign;
    return a;
}

static BigInt bi_abs(BigInt a) {
    if (a.sign < 0) {
        a.sign = 1;
    }
    return a;
}

static BigInt bi_add_abs(const BigInt *a, const BigInt *b) {
    BigInt r;
    bi_zero(&r);
    int n = a->len > b->len ? a->len : b->len;
    uint64_t carry = 0;
    for (int i = 0; i < n || carry; i++) {
        if (i >= MAX_LIMBS) {
            fprintf(stderr, "BigInt overflow in add\n");
            exit(3);
        }
        uint64_t sum = carry;
        if (i < a->len) sum += a->d[i];
        if (i < b->len) sum += b->d[i];
        r.d[i] = (uint32_t)(sum % BASE);
        carry = sum / BASE;
        r.len = i + 1;
    }
    r.sign = r.len > 0 ? 1 : 0;
    return r;
}

/* Assumes |a| >= |b| */
static BigInt bi_sub_abs(const BigInt *a, const BigInt *b) {
    BigInt r;
    bi_zero(&r);
    int64_t borrow = 0;
    for (int i = 0; i < a->len; i++) {
        int64_t diff = (int64_t)a->d[i] - borrow - (i < b->len ? (int64_t)b->d[i] : 0);
        if (diff < 0) {
            diff += BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        r.d[i] = (uint32_t)diff;
    }
    r.len = a->len;
    r.sign = 1;
    bi_trim(&r);
    return r;
}

static BigInt bi_add(const BigInt *a, const BigInt *b) {
    if (a->sign == 0) return *b;
    if (b->sign == 0) return *a;
    if (a->sign == b->sign) {
        BigInt r = bi_add_abs(a, b);
        r.sign = a->sign;
        return r;
    }
    int c = bi_cmp_abs(a, b);
    if (c == 0) {
        BigInt z;
        bi_zero(&z);
        return z;
    }
    if (c > 0) {
        BigInt r = bi_sub_abs(a, b);
        r.sign = a->sign;
        return r;
    } else {
        BigInt r = bi_sub_abs(b, a);
        r.sign = b->sign;
        return r;
    }
}

static BigInt bi_mul(const BigInt *a, const BigInt *b) {
    BigInt r;
    bi_zero(&r);
    if (a->sign == 0 || b->sign == 0) {
        return r;
    }
    if (a->len + b->len > MAX_LIMBS) {
        fprintf(stderr, "BigInt overflow in mul (%d + %d)\n", a->len, b->len);
        exit(3);
    }
    for (int i = 0; i < a->len + b->len; i++) {
        r.d[i] = 0;
    }
    for (int i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        uint64_t ai = a->d[i];
        for (int j = 0; j < b->len || carry; j++) {
            uint64_t cur = r.d[i + j] + carry;
            if (j < b->len) {
                cur += ai * (uint64_t)b->d[j];
            }
            r.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
    }
    r.len = a->len + b->len;
    r.sign = a->sign * b->sign;
    bi_trim(&r);
    return r;
}

/* Exact non-negative divmod: a = q * b + rem, b > 0, a >= 0 */
static void bi_divmod_abs(const BigInt *a, const BigInt *b, BigInt *q_out, BigInt *r_out) {
    BigInt q, r;
    bi_zero(&q);
    bi_zero(&r);
    if (b->sign == 0) {
        fprintf(stderr, "Division by zero\n");
        exit(3);
    }
    if (bi_cmp_abs(a, b) < 0) {
        if (q_out) *q_out = q;
        if (r_out) *r_out = bi_abs(*a);
        return;
    }
    BigInt b_abs = bi_abs(*b);
    /* Fast single-limb divisor path */
    if (b_abs.len == 1) {
        uint64_t bv = b_abs.d[0];
        uint64_t rem = 0;
        q.len = a->len;
        q.sign = 1;
        for (int i = a->len - 1; i >= 0; i--) {
            uint64_t cur = rem * BASE + a->d[i];
            q.d[i] = (uint32_t)(cur / bv);
            rem = cur % bv;
        }
        bi_trim(&q);
        r = bi_from_i64((int64_t)rem);
        if (q_out) *q_out = q;
        if (r_out) *r_out = r;
        return;
    }
    /* Knuth/binary-search per base-10^9 limb */
    q.len = a->len;
    for (int i = 0; i < q.len; i++) q.d[i] = 0;
    for (int i = a->len - 1; i >= 0; i--) {
        /* r = r * BASE + a->d[i] */
        if (r.len > 0) {
            if (r.len >= MAX_LIMBS) {
                fprintf(stderr, "BigInt overflow in divmod\n");
                exit(3);
            }
            for (int j = r.len; j > 0; j--) r.d[j] = r.d[j - 1];
            r.d[0] = a->d[i];
            r.len++;
        } else if (a->d[i] > 0) {
            r.d[0] = a->d[i];
            r.len = 1;
            r.sign = 1;
        }
        if (bi_cmp_abs(&r, &b_abs) < 0) {
            q.d[i] = 0;
        } else {
            uint32_t lo = 1, hi = BASE - 1, best = 0;
            while (lo <= hi) {
                uint32_t mid = lo + ((hi - lo) >> 1);
                BigInt m_bi = bi_from_i64((int64_t)mid);
                BigInt prod = bi_mul(&b_abs, &m_bi);
                int cmp = bi_cmp_abs(&prod, &r);
                if (cmp <= 0) {
                    best = mid;
                    lo = mid + 1;
                } else {
                    if (mid == 0) break;
                    hi = mid - 1;
                }
            }
            q.d[i] = best;
            BigInt b_bi = bi_from_i64((int64_t)best);
            BigInt prod = bi_mul(&b_abs, &b_bi);
            r = bi_sub_abs(&r, &prod);
        }
    }
    q.sign = 1;
    bi_trim(&q);
    if (q_out) *q_out = q;
    if (r_out) *r_out = r;
}

static BigInt bi_gcd(BigInt a, BigInt b) {
    a = bi_abs(a);
    b = bi_abs(b);
    while (b.sign != 0) {
        BigInt r;
        bi_divmod_abs(&a, &b, NULL, &r);
        a = b;
        b = r;
    }
    return a;
}

static void bi_to_str(const BigInt *a, char *buf, size_t cap) {
    if (a->sign == 0) {
        snprintf(buf, cap, "0");
        return;
    }
    size_t pos = 0;
    if (a->sign < 0) {
        buf[pos++] = '-';
    }
    pos += (size_t)snprintf(buf + pos, cap - pos, "%u", a->d[a->len - 1]);
    for (int i = a->len - 2; i >= 0; i--) {
        pos += (size_t)snprintf(buf + pos, cap - pos, "%09u", a->d[i]);
    }
}

static BigRat br_make(BigInt n, BigInt d) {
    BigRat r;
    if (d.sign == 0) {
        fprintf(stderr, "Zero denominator in BigRat\n");
        exit(3);
    }
    if (d.sign < 0) {
        n = bi_neg(n);
        d = bi_neg(d);
    }
    if (n.sign == 0) {
        r.num = bi_from_i64(0);
        r.den = bi_from_i64(1);
        return r;
    }
    BigInt g = bi_gcd(n, d);
    if (g.len > 1 || g.d[0] > 1) {
        BigInt nq, dq;
        int ns = n.sign;
        bi_divmod_abs(&n, &g, &nq, NULL);
        bi_divmod_abs(&d, &g, &dq, NULL);
        nq.sign = ns;
        r.num = nq;
        r.den = dq;
    } else {
        r.num = n;
        r.den = d;
    }
    return r;
}

static BigRat br_i64(int64_t n, int64_t d) {
    return br_make(bi_from_i64(n), bi_from_i64(d));
}

static BigRat br_neg(BigRat a) {
    a.num = bi_neg(a.num);
    return a;
}

static BigRat br_add(const BigRat *a, const BigRat *b) {
    BigInt t1 = bi_mul(&a->num, &b->den);
    BigInt t2 = bi_mul(&b->num, &a->den);
    BigInt n = bi_add(&t1, &t2);
    BigInt d = bi_mul(&a->den, &b->den);
    return br_make(n, d);
}

static BigRat br_sub(const BigRat *a, const BigRat *b) {
    BigRat nb = br_neg(*b);
    return br_add(a, &nb);
}

static BigRat br_mul(const BigRat *a, const BigRat *b) {
    /* Pre-cancel cross GCDs to keep limb lengths tiny */
    if (a->num.sign == 0 || b->num.sign == 0) {
        return br_i64(0, 1);
    }
    BigInt g1 = bi_gcd(a->num, b->den);
    BigInt g2 = bi_gcd(b->num, a->den);
    BigInt an, bd, bn, ad;
    bi_divmod_abs(&a->num, &g1, &an, NULL);
    an.sign = a->num.sign;
    bi_divmod_abs(&b->den, &g1, &bd, NULL);
    bi_divmod_abs(&b->num, &g2, &bn, NULL);
    bn.sign = b->num.sign;
    bi_divmod_abs(&a->den, &g2, &ad, NULL);
    BigInt n = bi_mul(&an, &bn);
    BigInt d = bi_mul(&ad, &bd);
    BigRat r;
    r.num = n;
    r.den = d;
    return r;
}

static BigRat br_div(const BigRat *a, const BigRat *b) {
    if (b->num.sign == 0) {
        fprintf(stderr, "BigRat division by zero\n");
        exit(3);
    }
    BigRat inv;
    if (b->num.sign < 0) {
        inv.num = bi_neg(b->den);
        inv.den = bi_neg(b->num);
    } else {
        inv.num = b->den;
        inv.den = b->num;
    }
    return br_mul(a, &inv);
}

static int br_cmp(const BigRat *a, const BigRat *b) {
    BigInt lhs = bi_mul(&a->num, &b->den);
    BigInt rhs = bi_mul(&b->num, &a->den);
    return bi_cmp(&lhs, &rhs);
}

static int br_eq(const BigRat *a, const BigRat *b) {
    return bi_cmp(&a->num, &b->num) == 0 && bi_cmp(&a->den, &b->den) == 0;
}

static int br_is_zero(const BigRat *a) {
    return a->num.sign == 0;
}

static void br_to_str(const BigRat *q, char *buf, size_t cap) {
    char nb[1200], db[1200];
    bi_to_str(&q->num, nb, sizeof(nb));
    if (q->den.len == 1 && q->den.d[0] == 1) {
        snprintf(buf, cap, "%s", nb);
    } else {
        bi_to_str(&q->den, db, sizeof(db));
        snprintf(buf, cap, "%s/%s", nb, db);
    }
}

/* Output buffer and FNV-1a 64-bit accumulator */
static uint64_t g_fnv = 14695981039346656037ULL;

static void emit_line(const char *s) {
    const unsigned char *p = (const unsigned char *)s;
    while (*p) {
        g_fnv ^= (uint64_t)(*p);
        g_fnv *= 1099511628211ULL;
        p++;
    }
    g_fnv ^= (uint64_t)'\n';
    g_fnv *= 1099511628211ULL;
    fputs(s, stdout);
    fputc('\n', stdout);
}

/* Polynomials of degree <= 3 */
typedef struct {
    BigRat c[4];
} Poly3;

typedef struct {
    Poly3 e[2][2];
} Mat2P3;

static Poly3 poly3_zero(void) {
    Poly3 p;
    for (int i = 0; i < 4; i++) p.c[i] = br_i64(0, 1);
    return p;
}

static Poly3 poly3_mul(const Poly3 *a, const Poly3 *b) {
    Poly3 r = poly3_zero();
    for (int i = 0; i <= 3; i++) {
        if (!br_is_zero(&a->c[i])) {
            for (int j = 0; j <= 3 - i; j++) {
                if (!br_is_zero(&b->c[j])) {
                    BigRat prod = br_mul(&a->c[i], &b->c[j]);
                    r.c[i + j] = br_add(&r.c[i + j], &prod);
                }
            }
        }
    }
    return r;
}

static Poly3 poly3_add(const Poly3 *a, const Poly3 *b) {
    Poly3 r;
    for (int i = 0; i <= 3; i++) r.c[i] = br_add(&a->c[i], &b->c[i]);
    return r;
}

static Mat2P3 mat2_mul(const Mat2P3 *m1, const Mat2P3 *m2) {
    Mat2P3 r;
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 2; j++) {
            Poly3 p0 = poly3_mul(&m1->e[i][0], &m2->e[0][j]);
            Poly3 p1 = poly3_mul(&m1->e[i][1], &m2->e[1][j]);
            r.e[i][j] = poly3_add(&p0, &p1);
        }
    }
    return r;
}

static Mat2P3 layer_transfer_mat(const BigRat *h, const BigRat *w) {
    BigRat h2 = br_mul(h, h);
    BigRat h2w = br_mul(&h2, w);
    BigRat h4w2 = br_mul(&h2w, &h2w);
    BigRat h6w3 = br_mul(&h4w2, &h2w);
    BigRat hw = br_mul(h, w);

    BigRat r2 = br_i64(2, 1);
    BigRat r6 = br_i64(6, 1);
    BigRat r24 = br_i64(24, 1);
    BigRat r120 = br_i64(120, 1);
    BigRat r720 = br_i64(720, 1);
    BigRat r5040 = br_i64(5040, 1);

    Poly3 cp, s1, s2;
    cp.c[0] = br_i64(1, 1);
    cp.c[1] = br_neg(br_div(&h2w, &r2));
    cp.c[2] = br_div(&h4w2, &r24);
    cp.c[3] = br_neg(br_div(&h6w3, &r720));

    BigRat hh2w = br_mul(h, &h2w);
    BigRat hh4w2 = br_mul(h, &h4w2);
    BigRat hh6w3 = br_mul(h, &h6w3);
    s1.c[0] = *h;
    s1.c[1] = br_neg(br_div(&hh2w, &r6));
    s1.c[2] = br_div(&hh4w2, &r120);
    s1.c[3] = br_neg(br_div(&hh6w3, &r5040));

    BigRat hwh2w = br_mul(&hw, &h2w);
    BigRat hwh4w2 = br_mul(&hw, &h4w2);
    s2.c[0] = br_i64(0, 1);
    s2.c[1] = br_neg(hw);
    s2.c[2] = br_div(&hwh2w, &r6);
    s2.c[3] = br_neg(br_div(&hwh4w2, &r120));

    Mat2P3 m;
    m.e[0][0] = cp;
    m.e[0][1] = s1;
    m.e[1][0] = s2;
    m.e[1][1] = cp;
    return m;
}

typedef struct {
    BigRat h;
    BigRat w;
} Layer;

static void hill_dispersion(const Layer *layers, int n_lay, BigRat *d1_out, BigRat *r1_out, BigRat *r2_out) {
    Mat2P3 m;
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 2; j++) {
            m.e[i][j] = poly3_zero();
        }
    }
    m.e[0][0].c[0] = br_i64(1, 1);
    m.e[1][1].c[0] = br_i64(1, 1);
    for (int k = 0; k < n_lay; k++) {
        Mat2P3 mk = layer_transfer_mat(&layers[k].h, &layers[k].w);
        m = mat2_mul(&mk, &m);
    }
    BigRat tr1 = br_add(&m.e[0][0].c[1], &m.e[1][1].c[1]);
    BigRat tr2 = br_add(&m.e[0][0].c[2], &m.e[1][1].c[2]);
    BigRat tr3 = br_add(&m.e[0][0].c[3], &m.e[1][1].c[3]);
    BigRat d1 = br_neg(tr1);
    BigRat d2 = br_neg(tr2);
    BigRat d3 = br_neg(tr3);
    BigRat m1_12 = br_i64(-1, 12);
    BigRat r1 = br_sub(&m1_12, &d2);
    BigRat c1_360 = br_i64(1, 360);
    BigRat two = br_i64(2, 1);
    BigRat t_r1d2 = br_mul(&r1, &d2);
    BigRat two_r1d2 = br_mul(&two, &t_r1d2);
    BigRat tmp = br_sub(&c1_360, &two_r1d2);
    BigRat r2 = br_sub(&tmp, &d3);
    *d1_out = d1;
    *r1_out = r1;
    *r2_out = r2;
}

static BigRat pow_br(const BigRat *x, int p) {
    BigRat r = br_i64(1, 1);
    for (int i = 0; i < p; i++) r = br_mul(&r, x);
    return r;
}

static BigRat integrate_quad_seg(const BigRat *c0, const BigRat *c1, const BigRat *c2,
                                 const BigRat *t0, const BigRat *t1) {
    BigRat dt1 = br_sub(t1, t0);
    BigRat t1_2 = pow_br(t1, 2), t0_2 = pow_br(t0, 2);
    BigRat dt2 = br_sub(&t1_2, &t0_2);
    BigRat t1_3 = pow_br(t1, 3), t0_3 = pow_br(t0, 3);
    BigRat dt3 = br_sub(&t1_3, &t0_3);
    BigRat r2 = br_i64(2, 1), r3 = br_i64(3, 1);
    BigRat a0 = br_mul(c0, &dt1);
    BigRat a1t = br_mul(c1, &dt2), a1 = br_div(&a1t, &r2);
    BigRat a2t = br_mul(c2, &dt3), a2 = br_div(&a2t, &r3);
    BigRat s01 = br_add(&a0, &a1);
    return br_add(&s01, &a2);
}

static BigRat integrate_quad_sq_seg(const BigRat *c0, const BigRat *c1, const BigRat *c2,
                                    const BigRat *t0, const BigRat *t1) {
    BigRat two = br_i64(2, 1);
    BigRat d0 = br_mul(c0, c0);
    BigRat c0c1 = br_mul(c0, c1);
    BigRat d1 = br_mul(&two, &c0c1);
    BigRat c1sq = br_mul(c1, c1);
    BigRat c0c2 = br_mul(c0, c2);
    BigRat two_c0c2 = br_mul(&two, &c0c2);
    BigRat d2 = br_add(&c1sq, &two_c0c2);
    BigRat c1c2 = br_mul(c1, c2);
    BigRat d3 = br_mul(&two, &c1c2);
    BigRat d4 = br_mul(c2, c2);

    BigRat p1 = br_sub(t1, t0);
    BigRat t1_2 = pow_br(t1, 2), t0_2 = pow_br(t0, 2), p2 = br_sub(&t1_2, &t0_2);
    BigRat t1_3 = pow_br(t1, 3), t0_3 = pow_br(t0, 3), p3 = br_sub(&t1_3, &t0_3);
    BigRat t1_4 = pow_br(t1, 4), t0_4 = pow_br(t0, 4), p4 = br_sub(&t1_4, &t0_4);
    BigRat t1_5 = pow_br(t1, 5), t0_5 = pow_br(t0, 5), p5 = br_sub(&t1_5, &t0_5);

    BigRat r2 = br_i64(2, 1), r3 = br_i64(3, 1), r4 = br_i64(4, 1), r5 = br_i64(5, 1);
    BigRat term = br_mul(&d0, &p1);
    BigRat t;
    t = br_mul(&d1, &p2); t = br_div(&t, &r2); term = br_add(&term, &t);
    t = br_mul(&d2, &p3); t = br_div(&t, &r3); term = br_add(&term, &t);
    t = br_mul(&d3, &p4); t = br_div(&t, &r4); term = br_add(&term, &t);
    t = br_mul(&d4, &p5); t = br_div(&t, &r5); term = br_add(&term, &t);
    return term;
}

static BigRat integrate_lin_sq_seg(const BigRat *b0, const BigRat *b1,
                                   const BigRat *t0, const BigRat *t1) {
    BigRat two = br_i64(2, 1), r2 = br_i64(2, 1), r3 = br_i64(3, 1);
    BigRat d0 = br_mul(b0, b0);
    BigRat b0b1 = br_mul(b0, b1);
    BigRat d1 = br_mul(&two, &b0b1);
    BigRat d2 = br_mul(b1, b1);
    BigRat p1 = br_sub(t1, t0);
    BigRat t1_2 = pow_br(t1, 2), t0_2 = pow_br(t0, 2), p2 = br_sub(&t1_2, &t0_2);
    BigRat t1_3 = pow_br(t1, 3), t0_3 = pow_br(t0, 3), p3 = br_sub(&t1_3, &t0_3);
    BigRat term = br_mul(&d0, &p1);
    BigRat t;
    t = br_mul(&d1, &p2); t = br_div(&t, &r2); term = br_add(&term, &t);
    t = br_mul(&d2, &p3); t = br_div(&t, &r3); term = br_add(&term, &t);
    return term;
}

typedef struct {
    int sgn;
    BigRat ell;
    BigRat aj;
    BigRat v1;
    BigRat v2;
} Piece;

typedef struct {
    BigRat A;
    BigRat B;
    BigRat C;
    BigRat w_var;
    int n_mono;
    BigRat mono_ell[32];
    BigRat mono_aj[32];
    BigRat mono_bj[32];
} MediumSol;

static MediumSol solve_piecewise_medium(const Layer *layers, int n_lay) {
    BigRat one = br_i64(1, 1);
    BigRat two = br_i64(2, 1);
    BigRat zero = br_i64(0, 1);

    BigRat p0[16], c1[16], c2[16], q0[16], c0[16];
    BigRat cur_p = zero, mean_p = zero;
    for (int k = 0; k < n_lay; k++) {
        BigRat h = layers[k].h;
        BigRat w = layers[k].w;
        BigRat slope = br_sub(&one, &w);
        p0[k] = cur_p;
        BigRat t1 = br_mul(&cur_p, &h);
        BigRat h2 = br_mul(&h, &h);
        BigRat t2 = br_mul(&slope, &h2);
        t2 = br_div(&t2, &two);
        BigRat addm = br_add(&t1, &t2);
        mean_p = br_add(&mean_p, &addm);
        BigRat dp = br_mul(&slope, &h);
        cur_p = br_add(&cur_p, &dp);
    }
    for (int k = 0; k < n_lay; k++) {
        BigRat slope = br_sub(&one, &layers[k].w);
        c1[k] = br_sub(&p0[k], &mean_p);
        c2[k] = br_div(&slope, &two);
    }

    BigRat cur_q = zero, mean_q = zero;
    for (int k = 0; k < n_lay; k++) {
        BigRat h = layers[k].h;
        q0[k] = cur_q;
        BigRat iq = integrate_quad_seg(&cur_q, &c1[k], &c2[k], &zero, &h);
        mean_q = br_add(&mean_q, &iq);
        BigRat t1 = br_mul(&c1[k], &h);
        BigRat h2 = br_mul(&h, &h);
        BigRat t2 = br_mul(&c2[k], &h2);
        BigRat dq = br_add(&t1, &t2);
        cur_q = br_add(&cur_q, &dq);
    }
    for (int k = 0; k < n_lay; k++) {
        c0[k] = br_sub(&q0[k], &mean_q);
    }

    MediumSol sol;
    sol.A = zero;
    sol.B = zero;
    sol.C = zero;
    sol.w_var = zero;

    Piece pieces[64];
    int n_pieces = 0;

    for (int k = 0; k < n_lay; k++) {
        BigRat h = layers[k].h;
        BigRat w = layers[k].w;
        BigRat b1 = br_sub(&one, &w);
        BigRat a_seg = integrate_lin_sq_seg(&c1[k], &b1, &zero, &h);
        BigRat b_seg = integrate_quad_sq_seg(&c0[k], &c1[k], &c2[k], &zero, &h);
        BigRat c_seg = br_mul(&w, &b_seg);
        BigRat wm1 = br_sub(&w, &one);
        BigRat wm1sq = br_mul(&wm1, &wm1);
        BigRat wv_seg = br_mul(&h, &wm1sq);

        sol.A = br_add(&sol.A, &a_seg);
        sol.B = br_add(&sol.B, &b_seg);
        sol.C = br_add(&sol.C, &c_seg);
        sol.w_var = br_add(&sol.w_var, &wv_seg);

        BigRat cuts[3];
        int n_cuts = 0;
        cuts[n_cuts++] = zero;
        if (!br_is_zero(&b1)) {
            BigRat nc1 = br_neg(c1[k]);
            BigRat t_root = br_div(&nc1, &b1);
            if (br_cmp(&t_root, &zero) > 0 && br_cmp(&t_root, &h) < 0) {
                cuts[n_cuts++] = t_root;
            }
        }
        cuts[n_cuts++] = h;
        for (int i = 0; i < n_cuts - 1; i++) {
            BigRat t0 = cuts[i];
            BigRat t1 = cuts[i + 1];
            BigRat tsum = br_add(&t0, &t1);
            BigRat tmid = br_div(&tsum, &two);
            BigRat b1tm = br_mul(&b1, &tmid);
            BigRat vpmid = br_add(&c1[k], &b1tm);
            int sgn = br_cmp(&vpmid, &zero);
            Piece p;
            p.sgn = sgn > 0 ? 1 : (sgn < 0 ? -1 : 0);
            p.ell = br_sub(&t1, &t0);
            p.aj = integrate_lin_sq_seg(&c1[k], &b1, &t0, &t1);
            p.v1 = integrate_quad_seg(&c0[k], &c1[k], &c2[k], &t0, &t1);
            p.v2 = integrate_quad_sq_seg(&c0[k], &c1[k], &c2[k], &t0, &t1);
            pieces[n_pieces++] = p;
        }
    }

    Piece intervals[64];
    int n_int = 0;
    for (int i = 0; i < n_pieces; i++) {
        if (n_int > 0 && intervals[n_int - 1].sgn == pieces[i].sgn) {
            Piece *prev = &intervals[n_int - 1];
            prev->ell = br_add(&prev->ell, &pieces[i].ell);
            prev->aj = br_add(&prev->aj, &pieces[i].aj);
            prev->v1 = br_add(&prev->v1, &pieces[i].v1);
            prev->v2 = br_add(&prev->v2, &pieces[i].v2);
        } else {
            intervals[n_int++] = pieces[i];
        }
    }
    if (n_int > 1 && intervals[0].sgn == intervals[n_int - 1].sgn) {
        Piece last = intervals[--n_int];
        intervals[0].ell = br_add(&intervals[0].ell, &last.ell);
        intervals[0].aj = br_add(&intervals[0].aj, &last.aj);
        intervals[0].v1 = br_add(&intervals[0].v1, &last.v1);
        intervals[0].v2 = br_add(&intervals[0].v2, &last.v2);
    }

    sol.n_mono = 0;
    for (int i = 0; i < n_int; i++) {
        if (intervals[i].sgn != 0) {
            BigRat vbar = br_div(&intervals[i].v1, &intervals[i].ell);
            BigRat vbar2 = br_mul(&vbar, &vbar);
            BigRat ev2 = br_mul(&intervals[i].ell, &vbar2);
            BigRat bj = br_sub(&intervals[i].v2, &ev2);
            sol.mono_ell[sol.n_mono] = intervals[i].ell;
            sol.mono_aj[sol.n_mono] = intervals[i].aj;
            sol.mono_bj[sol.n_mono] = bj;
            sol.n_mono++;
        }
    }
    return sol;
}

/* Smooth trigonometric density Fourier table indexed by n in [-MAX_F, +MAX_F] */
#define MAX_F 24
#define F_OFF 24

typedef struct {
    BigRat w[2 * MAX_F + 1];
} TrigCoeffs;

static TrigCoeffs tc_zero(void) {
    TrigCoeffs t;
    for (int i = 0; i < 2 * MAX_F + 1; i++) t.w[i] = br_i64(0, 1);
    return t;
}

static TrigCoeffs smooth_trig_power(int k_pow, BigRat eps_frac) {
    TrigCoeffs poly = tc_zero();
    poly.w[F_OFF] = br_i64(1, 1);
    BigRat half = br_i64(1, 2);
    BigRat one = br_i64(1, 1);
    for (int step = 0; step < k_pow; step++) {
        TrigCoeffs nxt = tc_zero();
        for (int n = -k_pow; n <= k_pow; n++) {
            BigRat v = poly.w[n + F_OFF];
            if (!br_is_zero(&v)) {
                BigRat vh = br_mul(&v, &half);
                BigRat v1 = br_mul(&v, &one);
                nxt.w[n - 1 + F_OFF] = br_add(&nxt.w[n - 1 + F_OFF], &vh);
                nxt.w[n + F_OFF] = br_add(&nxt.w[n + F_OFF], &v1);
                nxt.w[n + 1 + F_OFF] = br_add(&nxt.w[n + 1 + F_OFF], &vh);
            }
        }
        poly = nxt;
    }
    poly.w[F_OFF] = br_add(&poly.w[F_OFF], &eps_frac);
    BigRat z_norm = poly.w[F_OFF];
    for (int n = -k_pow; n <= k_pow; n++) {
        poly.w[n + F_OFF] = br_div(&poly.w[n + F_OFF], &z_norm);
    }
    return poly;
}

static TrigCoeffs smooth_fejer_kernel(int n_ord, BigRat eps_frac) {
    TrigCoeffs out = tc_zero();
    BigRat one = br_i64(1, 1);
    BigRat z_norm = br_add(&one, &eps_frac);
    out.w[F_OFF] = one;
    for (int n = 1; n < n_ord; n++) {
        BigRat raw = br_i64((int64_t)(n_ord - n), (int64_t)n_ord);
        BigRat c = br_div(&raw, &z_norm);
        out.w[n + F_OFF] = c;
        out.w[-n + F_OFF] = c;
    }
    return out;
}

static TrigCoeffs smooth_trig_scale(const TrigCoeffs *in, int freq_m) {
    TrigCoeffs out = tc_zero();
    for (int n = -MAX_F; n <= MAX_F; n++) {
        if (!br_is_zero(&in->w[n + F_OFF])) {
            out.w[n * freq_m + F_OFF] = in->w[n + F_OFF];
        }
    }
    return out;
}

static void eval_smooth_trig(const TrigCoeffs *tc, BigRat *At_out, BigRat *Bt_out,
                             BigRat *Ct_out, BigRat *wvar_out) {
    BigRat At = br_i64(0, 1);
    BigRat Bt = br_i64(0, 1);
    BigRat Ct = br_i64(0, 1);
    BigRat wv = br_i64(0, 1);
    BigRat vh[2 * MAX_F + 1];
    for (int i = 0; i < 2 * MAX_F + 1; i++) vh[i] = br_i64(0, 1);

    for (int n = -MAX_F; n <= MAX_F; n++) {
        if (n != 0 && !br_is_zero(&tc->w[n + F_OFF])) {
            BigRat wn = tc->w[n + F_OFF];
            BigRat wn2 = br_mul(&wn, &wn);
            BigRat n2 = br_i64((int64_t)(n * n), 1);
            BigRat n4 = br_mul(&n2, &n2);
            BigRat at_t = br_div(&wn2, &n2);
            BigRat bt_t = br_div(&wn2, &n4);
            wv = br_add(&wv, &wn2);
            At = br_add(&At, &at_t);
            Bt = br_add(&Bt, &bt_t);
            vh[n + F_OFF] = br_div(&wn, &n2);
        }
    }
    for (int n = -MAX_F; n <= MAX_F; n++) {
        if (n != 0 && !br_is_zero(&vh[n + F_OFF])) {
            for (int k = -MAX_F; k <= MAX_F; k++) {
                if (k != 0 && !br_is_zero(&vh[k + F_OFF])) {
                    int diff = n - k;
                    if (diff >= -MAX_F && diff <= MAX_F && !br_is_zero(&tc->w[diff + F_OFF])) {
                        BigRat p1 = br_mul(&tc->w[diff + F_OFF], &vh[k + F_OFF]);
                        BigRat p2 = br_mul(&p1, &vh[n + F_OFF]);
                        Ct = br_add(&Ct, &p2);
                    }
                }
            }
        }
    }
    *At_out = At;
    *Bt_out = Bt;
    *Ct_out = Ct;
    *wvar_out = wv;
}

int main(int argc, char **argv) {
    const char *mode_kind = "normal";
    int mode_id = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        mode_kind = "negative";
        mode_id = atoi(argv[2]);
    } else if (argc == 3 && strcmp(argv[1], "--mutate") == 0) {
        mode_kind = "mutate";
        mode_id = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: %s [--negative N | --mutate N]\n", argv[0]);
        return 2;
    }

    BigRat c5_bound = br_i64(5, 1);
    BigRat r2_bound = br_i64(2, 5);
    BigRat g2_bound = br_i64(7, 40);
    BigRat c_coef = br_i64(1, 1);

    if (strcmp(mode_kind, "negative") == 0 || strcmp(mode_kind, "mutate") == 0) {
        if (mode_id == 1) {
            c5_bound = br_i64(4999, 1000);
        } else if (mode_id == 2) {
            r2_bound = br_i64(3999, 10000);
        } else if (mode_id == 3) {
            g2_bound = br_i64(1751, 10000);
        } else if (mode_id == 4) {
            c_coef = br_i64(999, 1000);
        } else {
            fprintf(stderr, "Invalid mode_id\n");
            return 2;
        }
    }

    int failed = 0;
    char line[8192];
    emit_line("LOCZI_KETCHESON_R2_CONJECTURE_VERIFIER v1.0.0");
    snprintf(line, sizeof(line), "MODE=%s:%d", mode_kind, mode_id);
    emit_line(line);

    BigRat zero = br_i64(0, 1);
    BigRat one = br_i64(1, 1);
    BigRat two = br_i64(2, 1);
    BigRat three = br_i64(3, 1);
    BigRat five = br_i64(5, 1);
    BigRat ten = br_i64(10, 1);
    BigRat eleven = br_i64(11, 1);
    BigRat c3_8 = br_i64(3, 8);
    BigRat c1_2 = br_i64(1, 2);
    BigRat c2_5 = br_i64(2, 5);
    BigRat cm1_48 = br_i64(-1, 48);
    BigRat c1_12 = br_i64(1, 12);
    BigRat c1_180 = br_i64(1, 180);

    /* CHECK 1: Exact Dirac m-comb equality (m = 1..8) */
    int comb_ok = 1;
    for (int m = 1; m <= 8; m++) {
        int64_t m2 = (int64_t)m * m;
        int64_t m4 = m2 * m2;
        BigRat A = br_i64(1, 12 * m2);
        BigRat B = br_i64(1, 720 * m4);
        BigRat C = br_i64(1, 144 * m4);
        BigRat r1 = br_neg(A);
        BigRat A2 = br_mul(&A, &A);
        BigRat t2A2 = br_mul(&two, &A2);
        BigRat t3B = br_mul(&three, &B);
        BigRat tcC = br_mul(&c_coef, &C);
        BigRat r2 = br_sub(&t2A2, &t3B);
        r2 = br_sub(&r2, &tcC);
        BigRat r1_2 = br_mul(&r1, &r1);
        BigRat g2_a = br_mul(&c3_8, &r1_2);
        BigRat g2_b = br_mul(&c1_2, &r2);
        BigRat g2 = br_sub(&g2_a, &g2_b);

        BigRat c5B = br_mul(&c5_bound, &B);
        BigRat r2_lim = br_mul(&r2_bound, &r1_2);
        BigRat g2_lim = br_mul(&g2_bound, &r1_2);
        BigRat fiveB = br_mul(&five, &B);
        int ok_m = (
            br_cmp(&A2, &c5B) <= 0
            && br_cmp(&A2, &C) <= 0
            && br_cmp(&r2, &r2_lim) <= 0
            && br_cmp(&g2, &g2_lim) >= 0
            && br_eq(&fiveB, &A2)
            && br_eq(&C, &A2)
        );
        if (!ok_m) comb_ok = 0;

        char sA[512], sB[512], sr2[512], sg2[512];
        br_to_str(&A, sA, sizeof(sA));
        br_to_str(&B, sB, sizeof(sB));
        br_to_str(&r2, sr2, sizeof(sr2));
        br_to_str(&g2, sg2, sizeof(sg2));
        snprintf(line, sizeof(line), "COMB m=%d A=%s B=%s r2=%s g2=%s ok=%d",
                 m, sA, sB, sr2, sg2, ok_m);
        emit_line(line);
    }
    if (!comb_ok) failed = 1;

    /* CHECK 2 & 3: 6 Exact Rational Multi-Layer Periodic Media */
    const char *m_names[6] = {
        "M0_2LAYER_HIGH",
        "M1_3LAYER_ASYM",
        "M2_3LAYER_UNBOUNDED_NEG",
        "M3_4LAYER_TWO_SPIKE",
        "M4_6LAYER_THREE_SPIKE",
        "M5_6LAYER_UNBOUNDED_R2POS"
    };
    int m_counts[6] = {2, 3, 3, 4, 6, 6};
    Layer m_layers[6][6];

    /* M0 */
    m_layers[0][0] = (Layer){br_i64(1, 10), br_i64(9, 1)};
    m_layers[0][1] = (Layer){br_i64(9, 10), br_i64(1, 9)};
    /* M1 */
    m_layers[1][0] = (Layer){br_i64(1, 25), br_i64(15, 1)};
    m_layers[1][1] = (Layer){br_i64(12, 25), br_i64(1, 4)};
    m_layers[1][2] = (Layer){br_i64(12, 25), br_i64(7, 12)};
    /* M2 */
    m_layers[2][0] = (Layer){br_i64(1, 50), br_i64(21, 1)};
    m_layers[2][1] = (Layer){br_i64(12, 25), br_i64(1, 2)};
    m_layers[2][2] = (Layer){br_i64(1, 2), br_i64(17, 25)};
    /* M3 */
    m_layers[3][0] = (Layer){br_i64(1, 40), br_i64(18, 1)};
    m_layers[3][1] = (Layer){br_i64(17, 40), br_i64(1, 17)};
    m_layers[3][2] = (Layer){br_i64(1, 40), br_i64(18, 1)};
    m_layers[3][3] = (Layer){br_i64(21, 40), br_i64(1, 7)};
    /* M4 */
    m_layers[4][0] = (Layer){br_i64(1, 60), br_i64(18, 1)};
    m_layers[4][1] = (Layer){br_i64(17, 60), br_i64(2, 17)};
    m_layers[4][2] = (Layer){br_i64(1, 60), br_i64(18, 1)};
    m_layers[4][3] = (Layer){br_i64(19, 60), br_i64(2, 19)};
    m_layers[4][4] = (Layer){br_i64(1, 60), br_i64(18, 1)};
    m_layers[4][5] = (Layer){br_i64(7, 20), br_i64(2, 21)};
    /* M5 */
    m_layers[5][0] = (Layer){br_i64(1, 150), br_i64(49, 1)};
    m_layers[5][1] = (Layer){br_i64(48, 150), br_i64(1, 48)};
    m_layers[5][2] = (Layer){br_i64(1, 150), br_i64(49, 1)};
    m_layers[5][3] = (Layer){br_i64(49, 150), br_i64(1, 49)};
    m_layers[5][4] = (Layer){br_i64(1, 150), br_i64(49, 1)};
    m_layers[5][5] = (Layer){br_i64(50, 150), br_i64(1, 50)};

    int media_ok = 1;
    for (int idx = 0; idx < 6; idx++) {
        BigRat d1, r1_h, r2_h;
        hill_dispersion(m_layers[idx], m_counts[idx], &d1, &r1_h, &r2_h);
        MediumSol sol = solve_piecewise_medium(m_layers[idx], m_counts[idx]);
        BigRat A = sol.A, B = sol.B, C = sol.C, w_var = sol.w_var;
        BigRat r1_s = br_neg(A);
        BigRat A2 = br_mul(&A, &A);
        BigRat t2A2 = br_mul(&two, &A2);
        BigRat t3B = br_mul(&three, &B);
        BigRat tcC = br_mul(&c_coef, &C);
        BigRat r2_s = br_sub(&t2A2, &t3B);
        r2_s = br_sub(&r2_s, &tcC);

        BigRat r1_2 = br_mul(&r1_s, &r1_s);
        BigRat g2_a = br_mul(&c3_8, &r1_2);
        BigRat g2_b = br_mul(&c1_2, &r2_s);
        BigRat g2 = br_sub(&g2_a, &g2_b);

        BigRat a_spec = br_add(&c1_12, &r1_s);
        BigRat a_spec2 = br_mul(&a_spec, &a_spec);
        BigRat two_r2 = br_mul(&two, &r2_s);
        BigRat a_div3 = br_div(&a_spec, &three);
        BigRat three_a2 = br_mul(&three, &a_spec2);
        BigRat s2_spec = br_sub(&two_r2, &c1_180);
        s2_spec = br_add(&s2_spec, &a_div3);
        s2_spec = br_sub(&s2_spec, &three_a2);

        BigRat el_a2 = br_mul(&eleven, &a_spec2);
        BigRat five_s2 = br_mul(&five, &s2_spec);
        BigRat spec_gap = br_sub(&a_spec, &el_a2);
        spec_gap = br_sub(&spec_gap, &five_s2);

        BigRat c25_r1sq = br_mul(&c2_5, &r1_2);
        BigRat r2_gap = br_sub(&c25_r1sq, &r2_s);
        BigRat ten_r2_gap = br_mul(&ten, &r2_gap);

        int open_regime = (br_cmp(&r1_s, &cm1_48) > 0) && (br_cmp(&w_var, &five) > 0);
        int r2_pos = (br_cmp(&r2_s, &zero) > 0);

        BigRat sum_ell = zero, sum_aj = zero, sum_bj = zero;
        int mono_ok = 1;
        for (int j = 0; j < sol.n_mono; j++) {
            sum_ell = br_add(&sum_ell, &sol.mono_ell[j]);
            sum_aj = br_add(&sum_aj, &sol.mono_aj[j]);
            sum_bj = br_add(&sum_bj, &sol.mono_bj[j]);
            BigRat aj2 = br_mul(&sol.mono_aj[j], &sol.mono_aj[j]);
            BigRat cl = br_mul(&c5_bound, &sol.mono_ell[j]);
            BigRat rhs = br_mul(&cl, &sol.mono_bj[j]);
            if (br_cmp(&aj2, &rhs) >= 0) mono_ok = 0;
        }
        if (!(br_eq(&sum_ell, &one) && br_eq(&sum_aj, &A) && br_cmp(&sum_bj, &B) <= 0)) {
            mono_ok = 0;
        }

        BigRat c5B = br_mul(&c5_bound, &B);
        BigRat r2_lim = br_mul(&r2_bound, &r1_2);
        BigRat g2_lim = br_mul(&g2_bound, &r1_2);
        int hill_match = (br_eq(&r1_h, &r1_s) && br_eq(&r2_h, &r2_s));
        int ok_med = (
            br_eq(&d1, &one)
            && hill_match
            && br_cmp(&A2, &c5B) < 0
            && br_cmp(&A2, &C) <= 0
            && br_cmp(&r2_s, &r2_lim) < 0
            && br_cmp(&g2, &g2_lim) > 0
            && br_eq(&spec_gap, &ten_r2_gap)
            && br_cmp(&spec_gap, &zero) > 0
            && mono_ok
        );
        if (!ok_med) media_ok = 0;

        char sr1[1600], sr2[1600], swv[1600];
        br_to_str(&r1_s, sr1, sizeof(sr1));
        br_to_str(&r2_s, sr2, sizeof(sr2));
        br_to_str(&w_var, swv, sizeof(swv));
        snprintf(line, sizeof(line),
                 "MEDIUM %s hill_match=%d open=%d r2_pos=%d n_mono=%d r1=%s r2=%s w_var=%s ok=%d",
                 m_names[idx], hill_match, open_regime, r2_pos, sol.n_mono, sr1, sr2, swv, ok_med);
        emit_line(line);
    }
    if (!media_ok) failed = 1;

    /* CHECK 4: Smooth Trigonometric Periodic Densities (exact pi-free rational Fourier arithmetic) */
    const char *s_names[4] = {"S0_COS1", "S1_COS12", "S2_FEJER4", "S3_FEJER10_UNBOUNDED_M2"};
    TrigCoeffs s_tc[4];
    s_tc[0] = tc_zero();
    s_tc[0].w[-1 + F_OFF] = br_i64(2, 5);
    s_tc[0].w[0 + F_OFF] = br_i64(1, 1);
    s_tc[0].w[1 + F_OFF] = br_i64(2, 5);

    s_tc[1] = tc_zero();
    s_tc[1].w[-2 + F_OFF] = br_i64(1, 6);
    s_tc[1].w[-1 + F_OFF] = br_i64(1, 4);
    s_tc[1].w[0 + F_OFF] = br_i64(1, 1);
    s_tc[1].w[1 + F_OFF] = br_i64(1, 4);
    s_tc[1].w[2 + F_OFF] = br_i64(1, 6);

    s_tc[2] = smooth_trig_power(4, br_i64(1, 100));
    TrigCoeffs s3_base = smooth_fejer_kernel(10, br_i64(1, 100));
    s_tc[3] = smooth_trig_scale(&s3_base, 2);

    BigRat r1200 = br_i64(1200, 1);
    BigRat r986 = br_i64(986, 1);
    int smooth_ok = 1;
    for (int idx = 0; idx < 4; idx++) {
        BigRat At, Bt, Ct, w_var;
        eval_smooth_trig(&s_tc[idx], &At, &Bt, &Ct, &w_var);
        BigRat At2 = br_mul(&At, &At);
        BigRat t2At2 = br_mul(&two, &At2);
        BigRat t3Bt = br_mul(&three, &Bt);
        BigRat tcCt = br_mul(&c_coef, &Ct);
        BigRat r2t = br_sub(&t2At2, &t3Bt);
        r2t = br_sub(&r2t, &tcCt);
        BigRat g2t_a = br_mul(&c3_8, &At2);
        BigRat g2t_b = br_mul(&c1_2, &r2t);
        BigRat g2t = br_sub(&g2t_a, &g2t_b);

        BigRat lhs_weak = br_mul(&At, &r1200);
        int weak_cert = br_cmp(&lhs_weak, &r986) < 0;
        int open_smooth = weak_cert && (br_cmp(&w_var, &five) > 0);

        BigRat c5Bt = br_mul(&c5_bound, &Bt);
        BigRat r2_lim = br_mul(&r2_bound, &At2);
        BigRat g2_lim = br_mul(&g2_bound, &At2);
        int ok_s = (
            br_cmp(&At2, &c5Bt) < 0
            && br_cmp(&At2, &Ct) <= 0
            && br_cmp(&r2t, &r2_lim) < 0
            && br_cmp(&g2t, &g2_lim) > 0
        );
        if (!ok_s) smooth_ok = 0;

        char swv[1600], sAt[1600], sBt[1600], sCt[1600];
        br_to_str(&w_var, swv, sizeof(swv));
        br_to_str(&At, sAt, sizeof(sAt));
        br_to_str(&Bt, sBt, sizeof(sBt));
        br_to_str(&Ct, sCt, sizeof(sCt));
        snprintf(line, sizeof(line),
                 "SMOOTH %s open=%d w_var=%s At=%s Bt=%s Ct=%s ok=%d",
                 s_names[idx], open_smooth, swv, sAt, sBt, sCt, ok_s);
        emit_line(line);
    }
    if (!smooth_ok) failed = 1;

    /* CHECK 5: Two-Layer Exact Formula Sharpness */
    int64_t mu_list[8] = {2, 5, 7, 8, 20, 100, 1000, 30000};
    BigRat x_list[3] = {br_i64(1, 3), br_i64(1, 1), br_i64(2, 1)};
    BigRat six = br_i64(6, 1);
    int twolayer_ok = 1;
    for (int i = 0; i < 8; i++) {
        BigRat mu = br_i64(mu_list[i], 1);
        BigRat mu2 = br_mul(&mu, &mu);
        BigRat mu2m1 = br_sub(&mu2, &one);
        for (int j = 0; j < 3; j++) {
            BigRat x = x_list[j];
            BigRat x2 = br_mul(&x, &x);
            BigRat x4 = br_mul(&x2, &x2);
            BigRat ten_x2 = br_mul(&ten, &x2);
            BigRat one_p_x2 = br_add(&one, &x2);
            BigRat six_mu = br_mul(&six, &mu);
            BigRat six_mu_x = br_mul(&six_mu, &x);
            BigRat t_cross = br_mul(&six_mu_x, &one_p_x2);

            BigRat num = br_add(&x4, &ten_x2);
            num = br_add(&num, &one);
            num = br_add(&num, &t_cross);

            BigRat five_x2 = br_mul(&five, &x2);
            BigRat den = br_mul(&five_x2, &mu2m1);
            BigRat frac = br_div(&num, &den);
            BigRat ratio = br_sub(&c2_5, &frac);
            BigRat half_r = br_div(&ratio, &two);
            BigRat g2_ratio = br_sub(&c3_8, &half_r);

            int ok_tl = (br_cmp(&ratio, &r2_bound) < 0) && (br_cmp(&g2_ratio, &g2_bound) > 0);
            if (j == 1 && mu_list[i] == 7 && !br_is_zero(&ratio)) ok_tl = 0;
            if (j == 1 && mu_list[i] > 7 && br_cmp(&ratio, &zero) <= 0) ok_tl = 0;
            if (!ok_tl) twolayer_ok = 0;
        }
    }
    snprintf(line, sizeof(line), "TWOLAYER_SHARPNESS pairs=24 ok=%d", twolayer_ok);
    emit_line(line);
    if (!twolayer_ok) failed = 1;

    snprintf(line, sizeof(line), "SUMMARY status=%s", failed ? "FAIL_DETECTED" : "PASS_ALL");
    emit_line(line);

    printf("FNV1A_64=%016llx\n", (unsigned long long)g_fnv);
    return failed ? 1 : 0;
}
