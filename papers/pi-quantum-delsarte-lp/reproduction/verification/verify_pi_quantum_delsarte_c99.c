/*
 * Float-Free ISO C99 Verifier:
 *   Strict Asymptotic & Finite-t Breakthrough Beyond Alexander Barg's Hamming Bound
 *   for Permutation-Invariant Quantum Codes (arXiv:2612.37222v1, 22 Dec 2026).
 *
 * Zero floating-point types or math headers (C_BANNED = 0).
 * Exact signed base-2^30 arbitrary-precision integer & rational arithmetic.
 * Byte-for-byte identical output (CROSS_LANG_XDIFF = 0) to verify_pi_quantum_delsarte.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

#define BASE_BITS 30
#define BASE      (1ULL << BASE_BITS)
#define BASE_MASK (BASE - 1ULL)
#define MAX_LIMBS 128

static uint64_t fnv_mix_u64(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        uint64_t b = (v >> (8 * i)) & 255ULL;
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fail_msg(msg);
    }
}

/* ==================== Exact Signed Base-2^30 BigInt ==================== */

typedef struct {
    int sign; /* 0 if zero, +1 if positive, -1 if negative */
    int len;
    uint32_t d[MAX_LIMBS];
} BigI;

static void bi_zero(BigI *x) {
    x->sign = 0;
    x->len = 0;
    x->d[0] = 0U;
}

static void bi_trim(BigI *x) {
    while (x->len > 0 && x->d[x->len - 1] == 0U) {
        x->len--;
    }
    if (x->len == 0) {
        x->sign = 0;
    }
}

static void bi_from_i64(BigI *x, int64_t v) {
    uint64_t mag;
    bi_zero(x);
    if (v == 0) {
        return;
    }
    if (v < 0) {
        x->sign = -1;
        mag = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        x->sign = 1;
        mag = (uint64_t)v;
    }
    while (mag > 0ULL) {
        check_cond(x->len < MAX_LIMBS, "BigI overflow in from_i64");
        x->d[x->len++] = (uint32_t)(mag & BASE_MASK);
        mag >>= BASE_BITS;
    }
}

static int bi_cmp_abs(const BigI *a, const BigI *b) {
    int i;
    if (a->len != b->len) {
        return (a->len < b->len) ? -1 : 1;
    }
    for (i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) {
            return (a->d[i] < b->d[i]) ? -1 : 1;
        }
    }
    return 0;
}

static int bi_cmp(const BigI *a, const BigI *b) {
    int c;
    if (a->sign != b->sign) {
        return (a->sign < b->sign) ? -1 : 1;
    }
    if (a->sign == 0) {
        return 0;
    }
    c = bi_cmp_abs(a, b);
    return (a->sign > 0) ? c : -c;
}

static void bi_add_abs(BigI *out, const BigI *a, const BigI *b) {
    int n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0ULL;
    int i;
    BigI res;
    bi_zero(&res);
    for (i = 0; i < n || carry > 0ULL; i++) {
        uint64_t s = carry;
        check_cond(i < MAX_LIMBS, "BigI overflow in add_abs");
        if (i < a->len) {
            s += (uint64_t)a->d[i];
        }
        if (i < b->len) {
            s += (uint64_t)b->d[i];
        }
        res.d[i] = (uint32_t)(s & BASE_MASK);
        carry = s >> BASE_BITS;
        res.len = i + 1;
    }
    res.sign = (res.len > 0) ? 1 : 0;
    *out = res;
}

/* Requires |a| >= |b| */
static void bi_sub_abs(BigI *out, const BigI *a, const BigI *b) {
    int64_t borrow = 0;
    int i;
    BigI res;
    bi_zero(&res);
    for (i = 0; i < a->len; i++) {
        int64_t diff = (int64_t)a->d[i] - borrow;
        if (i < b->len) {
            diff -= (int64_t)b->d[i];
        }
        if (diff < 0) {
            diff += (int64_t)BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        res.d[i] = (uint32_t)diff;
    }
    res.len = a->len;
    res.sign = 1;
    bi_trim(&res);
    *out = res;
}

static void bi_add(BigI *out, const BigI *a, const BigI *b) {
    int c;
    if (a->sign == 0) {
        *out = *b;
        return;
    }
    if (b->sign == 0) {
        *out = *a;
        return;
    }
    if (a->sign == b->sign) {
        int sg = a->sign;
        bi_add_abs(out, a, b);
        if (out->sign != 0) {
            out->sign = sg;
        }
        return;
    }
    c = bi_cmp_abs(a, b);
    if (c == 0) {
        bi_zero(out);
    } else if (c > 0) {
        int sg = a->sign;
        bi_sub_abs(out, a, b);
        out->sign = sg;
    } else {
        int sg = b->sign;
        bi_sub_abs(out, b, a);
        out->sign = sg;
    }
}

static void bi_sub(BigI *out, const BigI *a, const BigI *b) {
    BigI nb = *b;
    nb.sign = -nb.sign;
    bi_add(out, a, &nb);
}

static void bi_mul(BigI *out, const BigI *a, const BigI *b) {
    uint64_t tmp[MAX_LIMBS];
    int i, j;
    BigI res;
    if (a->sign == 0 || b->sign == 0) {
        bi_zero(out);
        return;
    }
    check_cond(a->len + b->len <= MAX_LIMBS, "BigI overflow in mul");
    memset(tmp, 0, sizeof(tmp));
    for (i = 0; i < a->len; i++) {
        uint64_t ai = (uint64_t)a->d[i];
        uint64_t carry = 0ULL;
        for (j = 0; j < b->len; j++) {
            uint64_t cur = tmp[i + j] + ai * (uint64_t)b->d[j] + carry;
            tmp[i + j] = cur & BASE_MASK;
            carry = cur >> BASE_BITS;
        }
        j = i + b->len;
        while (carry > 0ULL) {
            uint64_t cur = tmp[j] + carry;
            check_cond(j < MAX_LIMBS, "BigI carry overflow in mul");
            tmp[j] = cur & BASE_MASK;
            carry = cur >> BASE_BITS;
            j++;
        }
    }
    bi_zero(&res);
    res.len = a->len + b->len;
    for (i = 0; i < res.len; i++) {
        res.d[i] = (uint32_t)tmp[i];
    }
    res.sign = a->sign * b->sign;
    bi_trim(&res);
    *out = res;
}

static void bi_mul_i64(BigI *out, const BigI *a, int64_t v) {
    BigI bv;
    bi_from_i64(&bv, v);
    bi_mul(out, a, &bv);
}

static void bi_ipow_i64(BigI *out, int64_t base, int deg) {
    BigI res, b;
    int e = deg;
    bi_from_i64(&res, 1);
    bi_from_i64(&b, base);
    while (e > 0) {
        if ((e & 1) == 1) {
            bi_mul(&res, &res, &b);
        }
        e >>= 1;
        if (e > 0) {
            bi_mul(&b, &b, &b);
        }
    }
    *out = res;
}

static uint64_t bi_low64(const BigI *x) {
    uint64_t mag = 0ULL;
    if (x->sign == 0) {
        return 0ULL;
    }
    if (x->len >= 1) {
        mag |= (uint64_t)x->d[0];
    }
    if (x->len >= 2) {
        mag |= ((uint64_t)x->d[1]) << 30;
    }
    if (x->len >= 3) {
        mag |= ((uint64_t)(x->d[2] & 15U)) << 60;
    }
    if (x->sign < 0) {
        return 0ULL - mag;
    }
    return mag;
}

/* Shift right by 1 bit (on non-negative BigI) */
static void bi_shr1(BigI *x) {
    int i;
    uint32_t carry = 0U;
    for (i = x->len - 1; i >= 0; i--) {
        uint32_t cur = x->d[i];
        x->d[i] = (cur >> 1) | (carry << (BASE_BITS - 1));
        carry = cur & 1U;
    }
    bi_trim(x);
}

/* Shift left by 1 bit and add bit (0 or 1) */
static void bi_shl1_add(BigI *x, uint32_t bit) {
    int i;
    uint32_t carry = bit;
    for (i = 0; i < x->len; i++) {
        uint64_t cur = (((uint64_t)x->d[i]) << 1) | (uint64_t)carry;
        x->d[i] = (uint32_t)(cur & BASE_MASK);
        carry = (uint32_t)(cur >> BASE_BITS);
    }
    if (carry != 0U) {
        check_cond(x->len < MAX_LIMBS, "BigI overflow in shl1");
        x->d[x->len++] = carry;
    }
    if (x->len > 0) {
        x->sign = 1;
    }
}

static int bi_bitlen(const BigI *x) {
    uint32_t top;
    int bits;
    if (x->sign == 0) {
        return 0;
    }
    top = x->d[x->len - 1];
    bits = (x->len - 1) * BASE_BITS;
    while (top > 0U) {
        bits++;
        top >>= 1;
    }
    return bits;
}

static uint32_t bi_get_bit(const BigI *x, int pos) {
    int limb = pos / BASE_BITS;
    int off = pos % BASE_BITS;
    if (limb >= x->len) {
        return 0U;
    }
    return (x->d[limb] >> off) & 1U;
}

/* Exact non-negative division: q = |a| / |b|, r = |a| % |b| */
static void bi_divmod_abs(BigI *q, BigI *r, const BigI *a, const BigI *b) {
    int bl = bi_bitlen(a);
    int i;
    BigI rem, quo;
    check_cond(b->sign != 0, "BigI division by zero");
    bi_zero(&rem);
    bi_zero(&quo);
    for (i = bl - 1; i >= 0; i--) {
        bi_shl1_add(&rem, bi_get_bit(a, i));
        bi_shl1_add(&quo, 0U);
        if (bi_cmp_abs(&rem, b) >= 0) {
            bi_sub_abs(&rem, &rem, b);
            if (quo.len == 0) {
                quo.d[0] = 1U;
                quo.len = 1;
            } else {
                quo.d[0] |= 1U;
            }
            quo.sign = 1;
        }
    }
    bi_trim(&quo);
    bi_trim(&rem);
    if (q != NULL) {
        *q = quo;
    }
    if (r != NULL) {
        *r = rem;
    }
}

/* Exact Stein binary GCD of |a| and |b| */
static void bi_gcd_abs(BigI *out, const BigI *a, const BigI *b) {
    BigI u = *a;
    BigI v = *b;
    int shift = 0;
    int k;
    u.sign = (u.len > 0) ? 1 : 0;
    v.sign = (v.len > 0) ? 1 : 0;
    if (u.sign == 0) {
        *out = v;
        return;
    }
    if (v.sign == 0) {
        *out = u;
        return;
    }
    while ((u.d[0] & 1U) == 0U && (v.d[0] & 1U) == 0U) {
        bi_shr1(&u);
        bi_shr1(&v);
        shift++;
    }
    while ((u.d[0] & 1U) == 0U) {
        bi_shr1(&u);
    }
    while (v.sign != 0) {
        while ((v.d[0] & 1U) == 0U) {
            bi_shr1(&v);
        }
        if (bi_cmp_abs(&u, &v) > 0) {
            BigI tmp = u;
            u = v;
            v = tmp;
        }
        bi_sub_abs(&v, &v, &u);
    }
    for (k = 0; k < shift; k++) {
        bi_shl1_add(&u, 0U);
    }
    *out = u;
}

/* ==================== Exact BigFrac ==================== */

typedef struct {
    BigI num;
    BigI den;
} BigF;

static void bf_norm(BigF *x) {
    BigI g, qn, qd, rem;
    check_cond(x->den.sign != 0, "BigF zero denominator");
    if (x->num.sign == 0) {
        bi_from_i64(&x->den, 1);
        return;
    }
    if (x->den.sign < 0) {
        x->num.sign = -x->num.sign;
        x->den.sign = 1;
    }
    bi_gcd_abs(&g, &x->num, &x->den);
    if (g.len > 1 || g.d[0] > 1U) {
        int sg = x->num.sign;
        bi_divmod_abs(&qn, &rem, &x->num, &g);
        check_cond(rem.sign == 0, "BigF gcd num remainder nonzero");
        bi_divmod_abs(&qd, &rem, &x->den, &g);
        check_cond(rem.sign == 0, "BigF gcd den remainder nonzero");
        qn.sign = sg;
        x->num = qn;
        x->den = qd;
    }
}

static void bf_from_i64(BigF *x, int64_t n, int64_t d) {
    bi_from_i64(&x->num, n);
    bi_from_i64(&x->den, d);
    bf_norm(x);
}

static void bf_add(BigF *out, const BigF *a, const BigF *b) {
    BigI t1, t2;
    BigF res;
    bi_mul(&t1, &a->num, &b->den);
    bi_mul(&t2, &b->num, &a->den);
    bi_add(&res.num, &t1, &t2);
    bi_mul(&res.den, &a->den, &b->den);
    bf_norm(&res);
    *out = res;
}

static void bf_mul(BigF *out, const BigF *a, const BigF *b) {
    BigF res;
    bi_mul(&res.num, &a->num, &b->num);
    bi_mul(&res.den, &a->den, &b->den);
    bf_norm(&res);
    *out = res;
}

static void bf_div(BigF *out, const BigF *a, const BigF *b) {
    BigF res;
    check_cond(b->num.sign != 0, "BigF div by zero");
    bi_mul(&res.num, &a->num, &b->den);
    bi_mul(&res.den, &a->den, &b->num);
    bf_norm(&res);
    *out = res;
}

static int bf_cmp(const BigF *a, const BigF *b) {
    BigI lhs, rhs;
    bi_mul(&lhs, &a->num, &b->den);
    bi_mul(&rhs, &b->num, &a->den);
    return bi_cmp(&lhs, &rhs);
}

/* ==================== Suite A: Exact Integer Bernstein Certificates ==================== */

static int64_t pascal_tri[33][33];

static void build_pascal(void) {
    int n, k;
    for (n = 0; n <= 32; n++) {
        pascal_tri[n][0] = 1;
        pascal_tri[n][n] = 1;
        for (k = 1; k < n; k++) {
            pascal_tri[n][k] = pascal_tri[n - 1][k - 1] + pascal_tri[n - 1][k];
        }
    }
}

static void bernstein_scaled_int(BigI *out, const int64_t *coeffs, int D, int64_t a, int64_t b, int64_t den) {
    int k, i, r;
    for (i = 0; i <= D; i++) {
        bi_zero(&out[i]);
    }
    for (k = 0; k <= D; k++) {
        int64_t ck = coeffs[k];
        if (ck != 0) {
            BigI den_p;
            bi_ipow_i64(&den_p, den, D - k);
            for (i = 0; i <= k; i++) {
                BigI ap, bp, t1;
                bi_ipow_i64(&ap, a, k - i);
                bi_ipow_i64(&bp, b, i);
                bi_from_i64(&t1, ck);
                bi_mul_i64(&t1, &t1, pascal_tri[k][i]);
                bi_mul(&t1, &t1, &ap);
                bi_mul(&t1, &t1, &bp);
                bi_mul(&t1, &t1, &den_p);
                for (r = 0; r <= D - k; r++) {
                    BigI contrib;
                    bi_mul_i64(&contrib, &t1, pascal_tri[D - k][r]);
                    bi_add(&out[i + r], &out[i + r], &contrib);
                }
            }
        }
    }
}

typedef struct {
    int64_t K;
    int64_t cn;
    int64_t cd;
    int64_t zn;
    int64_t zd;
    int64_t alphas[8];
} AsymCert;

static void run_suite_a(int neg_mode, int *out_certs, int *out_sub, int *out_entries, uint64_t *out_h) {
    static const int p_list[8] = {4, 6, 8, 9, 12, 16, 18, 24};
    static const int q_list[8] = {36, 24, 18, 16, 12, 9, 8, 6};
    AsymCert certs[3] = {
        {2, 219, 100, 8589, 10000, {-100, -827, -5916, 29910, -92683, 227466, -174352, 18535}},
        {3, 159, 50, 4503, 5000, {-1000, 20731, -200659, 285845, -199512, 189187, -94519, 4072}},
        {4, 21, 5, 4619, 5000, {-50, -3341, 37692, -76308, 122062, -250000, 176211, 5}}
    };
    int j, ci, s, bi;
    uint64_t h = FNV_OFFSET;
    int total_sub = 0;
    int total_entries = 0;

    for (j = 0; j < 8; j++) {
        check_cond(p_list[j] * q_list[j] == 144, "p_j * q_j != 144");
    }
    check_cond(p_list[0] * p_list[7] * 16 < 144 * 15, "beta_1 * beta_m >= 15/16");

    if (neg_mode == 1) {
        certs[0].cn = 221;
        certs[0].cd = 100;
        certs[0].zn = 8605;
        certs[0].zd = 10000;
    }

    for (ci = 0; ci < 3; ci++) {
        int64_t K = certs[ci].K;
        int64_t cn = certs[ci].cn;
        int64_t cd = certs[ci].cd;
        int64_t zn = certs[ci].zn;
        int64_t zd = certs[ci].zd;
        int64_t px = cd;
        int64_t qx = 3 * cn;
        BigI qx2, qx3, qx4, px2, px3, px4;
        BigI t1, t2, t3, tay_num, tay_den, lhs, rhs;
        int64_t P_c[31];
        int64_t negQ_c[33];
        BigI bP[31];
        BigI bQ[33];

        check_cond(cn > K * cd, "c_cert does not strictly exceed Barg bound K");
        check_cond(certs[ci].alphas[0] < 0 && certs[ci].alphas[7] > 0, "tail signs violated");
        check_cond(px > 0 && px < qx, "Taylor x not in (0, 1)");

        bi_from_i64(&qx2, qx * qx);
        bi_mul_i64(&qx3, &qx2, qx);
        bi_mul(&qx4, &qx2, &qx2);
        bi_from_i64(&px2, px * px);
        bi_mul_i64(&px3, &px2, px);
        bi_mul(&px4, &px2, &px2);

        bi_mul_i64(&tay_den, &qx4, 24);
        tay_num = tay_den;
        bi_mul_i64(&t1, &qx3, 24 * px);
        bi_sub(&tay_num, &tay_num, &t1);
        bi_mul(&t2, &px2, &qx2);
        bi_mul_i64(&t2, &t2, 12);
        bi_add(&tay_num, &tay_num, &t2);
        bi_mul_i64(&t3, &px3, 4 * qx);
        bi_sub(&tay_num, &tay_num, &t3);
        bi_add(&tay_num, &tay_num, &px4);

        bi_mul_i64(&lhs, &tay_num, zd);
        bi_mul_i64(&rhs, &tay_den, zn);
        check_cond(bi_cmp(&lhs, &rhs) < 0, "Taylor upper bound >= z0");

        memset(P_c, 0, sizeof(P_c));
        memset(negQ_c, 0, sizeof(negQ_c));
        for (j = 0; j < 8; j++) {
            P_c[q_list[j] - 6] += certs[ci].alphas[j] * (int64_t)q_list[j];
            negQ_c[p_list[j] - 4] -= 12 * K * certs[ci].alphas[j];
            negQ_c[q_list[j] - 4] -= certs[ci].alphas[j] * (int64_t)q_list[j];
        }

        for (s = 0; s < 4; s++) {
            bernstein_scaled_int(bP, P_c, 30, (int64_t)s, (int64_t)(s + 1), 4);
            for (bi = 0; bi <= 30; bi++) {
                check_cond(bP[bi].sign > 0, "non-positive Bernstein coeff for P_K");
                h = fnv_mix_u64(h, bi_low64(&bP[bi]));
                total_entries++;
            }
            total_sub++;
        }

        for (s = 0; s < 4; s++) {
            bernstein_scaled_int(bQ, negQ_c, 32, (int64_t)s * zn, (int64_t)(s + 1) * zn, 4 * zd);
            for (bi = 0; bi <= 32; bi++) {
                check_cond(bQ[bi].sign > 0, "non-positive Bernstein coeff for -Q_K");
                h = fnv_mix_u64(h, bi_low64(&bQ[bi]));
                total_entries++;
            }
            total_sub++;
        }
    }

    *out_certs = 3;
    *out_sub = total_sub;
    *out_entries = total_entries;
    *out_h = h;
}

/* ==================== Suite B: Exact Finite-t Discrete Racah Certificates ==================== */

static void racah_val_exact(BigF *out, int n, int r, int a) {
    BigF s, term, ratio;
    int m = (r < a) ? r : a;
    int k;
    bf_from_i64(&s, 1, 1);
    bf_from_i64(&term, 1, 1);
    for (k = 1; k <= m; k++) {
        int j = k - 1;
        int64_t num = -((int64_t)(r * (r + 1) - j * (j + 1)) * (int64_t)(a * (a + 1) - j * (j + 1)));
        int64_t den = (int64_t)(n * (n + 2) - j * (j + 2)) * (int64_t)(k * k);
        bf_from_i64(&ratio, num, den);
        bf_mul(&term, &term, &ratio);
        bf_add(&s, &s, &term);
    }
    *out = s;
}

static void run_suite_b(int neg_mode, int *out_inv, int *out_fin, int *out_modes, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    BigF R11[12][12];
    int r, rp, a, ci;
    int inv_checks = 0;
    int total_modes = 0;

    static const int64_t h_k3_t1[11] = {85, 129, 163, 134, 102, 70, 39, 15, 0, 0, 20};
    static const int64_t h_k2_t2[17] = {190, 293, 278, 284, 266, 150, 66, 48, 0, 0, 0, 0, 54, 60, 3, 0, 0};
    static const int64_t h_k2_t2_neg[18] = {190, 293, 278, 284, 266, 150, 66, 48, 0, 0, 0, 0, 54, 60, 3, 0, 0, 0};
    static const int64_t h_k3_t2[26] = {192, 232, 411, 438, 490, 427, 373, 283, 212, 146, 91, 49, 21, 6, 0, 0, 2, 2, 1, 0, 1, 3, 4, 0, 0, 70};
    static const int64_t h_k2_t3[31] = {141, 244, 324, 392, 412, 410, 371, 282, 202, 135, 70, 24, 0, 0, 5, 0, 0, 3, 12, 19, 17, 7, 0, 0, 0, 0, 9, 11, 4, 0, 0};

    int Ks[4] = {3, 2, 3, 2};
    int ts[4] = {1, 2, 2, 3};
    int ns[4] = {11, 17, 26, 31};
    const int64_t *hs[4] = {h_k3_t1, h_k2_t2, h_k3_t2, h_k2_t3};

    if (neg_mode == 2) {
        ns[1] = 18;
        hs[1] = h_k2_t2_neg;
    }

    for (r = 0; r <= 11; r++) {
        for (a = 0; a <= 11; a++) {
            racah_val_exact(&R11[r][a], 11, r, a);
        }
    }
    for (r = 0; r <= 11; r++) {
        for (rp = 0; rp <= 11; rp++) {
            BigF s, target;
            bf_from_i64(&s, 0, 1);
            for (a = 0; a <= 11; a++) {
                BigF w, p1, p2;
                bf_from_i64(&w, (int64_t)(2 * r + 1) * (int64_t)(2 * a + 1), 144);
                bf_mul(&p1, &R11[r][a], &R11[a][rp]);
                bf_mul(&p2, &w, &p1);
                bf_add(&s, &s, &p2);
            }
            bf_from_i64(&target, (r == rp) ? 1 : 0, 1);
            check_cond(bf_cmp(&s, &target) == 0, "Racah involution T^2 = I failed at n=11");
            inv_checks++;
        }
    }

    for (ci = 0; ci < 4; ci++) {
        int K = Ks[ci];
        int t = ts[ci];
        int n = ns[ci];
        int d = 2 * t + 1;
        int N = n + 1;
        const int64_t *hv = hs[ci];

        check_cond(n >= K * (t + 1) * (t + 1) - 1, "case does not beat nondegenerate Hamming bound");
        for (a = 0; a < n; a++) {
            check_cond(hv[a] >= 0, "negative Farkas coordinate");
        }
        for (r = d; r <= n; r++) {
            BigF val;
            BigI neg_num;
            bf_from_i64(&val, (int64_t)N * hv[r - 1], (int64_t)K);
            for (a = 1; a <= n; a++) {
                int64_t ha = hv[a - 1];
                if (ha != 0) {
                    BigF rv, coef, prod;
                    racah_val_exact(&rv, n, a, r);
                    bf_from_i64(&coef, ha * (int64_t)(2 * a + 1), 1);
                    bf_mul(&prod, &coef, &rv);
                    bf_add(&val, &val, &prod);
                }
            }
            check_cond(val.num.sign < 0, "finite-t Farkas mode >= 0");
            neg_num = val.num;
            neg_num.sign = -neg_num.sign;
            h = fnv_mix_u64(h, bi_low64(&neg_num));
            h = fnv_mix_u64(h, bi_low64(&val.den));
            total_modes++;
        }
    }

    *out_inv = inv_checks;
    *out_fin = 4;
    *out_modes = total_modes;
    *out_h = h;
}

/* ==================== Suite C: Exact Generator Identity & A_2 Ceiling ==================== */

static void phi_falling(BigI *out, int64_t a, int p) {
    BigI res;
    int j;
    bi_from_i64(&res, 1);
    for (j = 0; j < p; j++) {
        int64_t fac = a * (a + 1) - (int64_t)j * (int64_t)(j + 1);
        bi_mul_i64(&res, &res, fac);
    }
    *out = res;
}

static void run_suite_c(int neg_mode, int *out_ids, uint64_t *out_h) {
    static const int64_t N_list[4] = {5, 12, 18, 27};
    uint64_t h = FNV_OFFSET;
    int id_checks = 0;
    int ni, p;
    int64_t a;
    BigF a2_lb, a2_ub, num_lb, den_lb, num_ub, den_ub;
    BigF f219, f159, f21, f2, f3, f4, f99, rhs_tmp, lhs_tmp;

    for (ni = 0; ni < 4; ni++) {
        int64_t N = N_list[ni];
        BigF half_N2;
        bf_from_i64(&half_N2, N * N, 2);
        for (a = 0; a < N; a++) {
            BigF Aa, Ca, sumAC;
            bf_from_i64(&Aa, (a + 1) * (N * N - (a + 1) * (a + 1)), 2 * (2 * a + 1));
            bf_from_i64(&Ca, a * (N * N - a * a), 2 * (2 * a + 1));
            check_cond(Aa.num.sign >= 0 && Ca.num.sign >= 0, "negative birth-death rate");
            bf_add(&sumAC, &Aa, &Ca);
            check_cond(bf_cmp(&sumAC, &half_N2) <= 0, "A_a + C_a > N^2/2");

            for (p = 1; p <= 6; p++) {
                BigI ph_p, ph_ap1, ph_am1, ph_pm1, d_up, d_dn, rhs_i, t1, t2;
                BigF f_up, f_dn, p1, p2, lhs, rhs;
                int64_t p2_coef = (neg_mode == 3) ? ((int64_t)(p * p) + 1) : (int64_t)(p * p);

                phi_falling(&ph_p, a, p);
                phi_falling(&ph_ap1, a + 1, p);
                phi_falling(&ph_am1, a - 1, p);
                phi_falling(&ph_pm1, a, p - 1);

                bi_sub(&d_up, &ph_ap1, &ph_p);
                bi_sub(&d_dn, &ph_am1, &ph_p);
                f_up.num = d_up; bi_from_i64(&f_up.den, 1); bf_norm(&f_up);
                f_dn.num = d_dn; bi_from_i64(&f_dn.den, 1); bf_norm(&f_dn);
                bf_mul(&p1, &Aa, &f_up);
                bf_mul(&p2, &Ca, &f_dn);
                bf_add(&lhs, &p1, &p2);

                bi_mul_i64(&t1, &ph_pm1, p2_coef * (N * N - (int64_t)(p * p)));
                bi_mul_i64(&t2, &ph_p, (int64_t)(p * (p + 1)));
                bi_sub(&rhs_i, &t1, &t2);
                rhs.num = rhs_i; bi_from_i64(&rhs.den, 1); bf_norm(&rhs);

                check_cond(bf_cmp(&lhs, &rhs) == 0, "Racah falling-factorial generator identity failed");
                h = fnv_mix_u64(h, bi_low64(&lhs.num));
                id_checks++;
            }
        }
    }

    check_cond(173205LL * 173205LL < 3LL * 100000LL * 100000LL, "sqrt3 lower bracket failed");
    check_cond(3LL * 100000LL * 100000LL < 173206LL * 173206LL, "sqrt3 upper bracket failed");
    bf_from_i64(&num_lb, 2 * 173205, 100000);
    bf_from_i64(&den_lb, 355, 113);
    bf_div(&a2_lb, &num_lb, &den_lb);
    bf_from_i64(&num_ub, 2 * 173206, 100000);
    bf_from_i64(&den_ub, 333, 106);
    bf_div(&a2_ub, &num_ub, &den_ub);

    bf_from_i64(&f219, 219, 100);
    bf_from_i64(&f159, 159, 50);
    bf_from_i64(&f21, 21, 5);
    bf_from_i64(&f2, 2, 1);
    bf_from_i64(&f3, 3, 1);
    bf_from_i64(&f4, 4, 1);
    bf_from_i64(&f99, 99, 100);

    bf_mul(&rhs_tmp, &f2, &a2_lb);
    check_cond(bf_cmp(&f219, &rhs_tmp) < 0, "K=2 cert >= A_2 ceiling");
    bf_mul(&lhs_tmp, &f99, &f2);
    bf_mul(&rhs_tmp, &lhs_tmp, &a2_ub);
    check_cond(bf_cmp(&f219, &rhs_tmp) > 0, "K=2 cert <= 99% of A_2 ceiling");
    bf_mul(&rhs_tmp, &f3, &a2_lb);
    check_cond(bf_cmp(&f159, &rhs_tmp) < 0, "K=3 cert >= A_2 ceiling");
    bf_mul(&rhs_tmp, &f4, &a2_lb);
    check_cond(bf_cmp(&f21, &rhs_tmp) < 0, "K=4 cert >= A_2 ceiling");

    h = fnv_mix_u64(h, bi_low64(&a2_lb.num));
    h = fnv_mix_u64(h, bi_low64(&a2_ub.num));

    *out_ids = id_checks;
    *out_h = h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int n_certs = 0, n_sub = 0, n_entries = 0;
    int inv_checks = 0, n_fin = 0, total_modes = 0;
    int id_checks = 0;
    uint64_t h_a = 0ULL, h_b = 0ULL, h_c = 0ULL, h_tot = FNV_OFFSET;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) {
            neg_mode = 1;
        } else if (strcmp(argv[2], "2") == 0) {
            neg_mode = 2;
        } else if (strcmp(argv[2], "3") == 0) {
            neg_mode = 3;
        } else {
            fail_msg("unknown --negative mode");
        }
    } else if (argc != 1) {
        fail_msg("invalid CLI arguments");
    }

    build_pascal();
    run_suite_a(neg_mode, &n_certs, &n_sub, &n_entries, &h_a);
    run_suite_b(neg_mode, &inv_checks, &n_fin, &total_modes, &h_b);
    run_suite_c(neg_mode, &id_checks, &h_c);

    h_tot = fnv_mix_u64(h_tot, h_a);
    h_tot = fnv_mix_u64(h_tot, h_b);
    h_tot = fnv_mix_u64(h_tot, h_c);

    if (neg_mode != 0) {
        fail_msg("negative control did not reject");
    }

    printf("SUITE_A_ASYMPTOTIC_CERTS=%d\n", n_certs);
    printf("SUITE_A_SUBINTERVALS_VERIFIED=%d\n", n_sub);
    printf("SUITE_A_BERNSTEIN_ENTRIES_POS=%d\n", n_entries);
    printf("SUITE_A_FNV1A_64=%016llx\n", (unsigned long long)h_a);
    printf("SUITE_B_INVOLUTION_N11_CHECKS=%d\n", inv_checks);
    printf("SUITE_B_FINITE_T_CASES_CERTIFIED=%d\n", n_fin);
    printf("SUITE_B_FINITE_T_MODES_NEG=%d\n", total_modes);
    printf("SUITE_B_FNV1A_64=%016llx\n", (unsigned long long)h_b);
    printf("SUITE_C_GENERATOR_ID_CHECKS=%d\n", id_checks);
    printf("SUITE_C_FNV1A_64=%016llx\n", (unsigned long long)h_c);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h_tot);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
