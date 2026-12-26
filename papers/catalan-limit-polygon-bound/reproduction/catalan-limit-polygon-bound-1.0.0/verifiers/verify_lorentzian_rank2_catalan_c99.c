/*
 * Integer-only ISO C99 verifier
 * Target: Tang & Wang (arXiv:2612.38194v1) & Huang-Huh-Soskin-Wang Conjecture 1.10 / Footnote 3
 *
 * Strict ISO C99 hygiene:
 *   - No floating-point types or headers, no __int128.
 *   - Exact base-10^6 BigInt for arbitrary-precision integer certification.
 *   - Byte-for-byte identical stdout & OUTPUT_DIGEST_64 digest with Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BASE 1000000ULL
#define MAX_LIMBS 2600

typedef struct {
    int len;
    uint32_t d[MAX_LIMBS];
} BigU;

static void bu_zero(BigU *a) {
    a->len = 0;
}

static void bu_trim(BigU *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
}

static void bu_from_u64(BigU *a, uint64_t v) {
    a->len = 0;
    while (v > 0) {
        a->d[a->len++] = (uint32_t)(v % BASE);
        v /= BASE;
    }
}

static int bu_cmp(const BigU *a, const BigU *b) {
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (int i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static void bu_mul_u64(BigU *out, const BigU *a, uint64_t m) {
    if (a->len == 0 || m == 0) {
        bu_zero(out);
        return;
    }
    if (m >= BASE) {
        /* Split m into base-10^6 limbs */
        BigU bm, tmp;
        bu_from_u64(&bm, m);
        bu_zero(&tmp);
        for (int i = 0; i < a->len; i++) {
            uint64_t carry = 0;
            for (int j = 0; j < bm.len; j++) {
                uint64_t cur = (uint64_t)a->d[i] * (uint64_t)bm.d[j] + carry + ((i + j < tmp.len) ? tmp.d[i + j] : 0ULL);
                if (i + j >= tmp.len) tmp.len = i + j + 1;
                tmp.d[i + j] = (uint32_t)(cur % BASE);
                carry = cur / BASE;
            }
            int k = i + bm.len;
            while (carry > 0) {
                uint64_t cur = carry + ((k < tmp.len) ? tmp.d[k] : 0ULL);
                if (k >= tmp.len) tmp.len = k + 1;
                tmp.d[k] = (uint32_t)(cur % BASE);
                carry = cur / BASE;
                k++;
            }
        }
        bu_trim(&tmp);
        *out = tmp;
        return;
    }
    uint64_t carry = 0;
    for (int i = 0; i < a->len; i++) {
        uint64_t cur = (uint64_t)a->d[i] * m + carry;
        out->d[i] = (uint32_t)(cur % BASE);
        carry = cur / BASE;
    }
    out->len = a->len;
    while (carry > 0) {
        out->d[out->len++] = (uint32_t)(carry % BASE);
        carry /= BASE;
    }
}

static void bu_mul(BigU *out, const BigU *a, const BigU *b) {
    if (a->len == 0 || b->len == 0) {
        bu_zero(out);
        return;
    }
    static BigU tmp;
    int new_len = a->len + b->len;
    for (int i = 0; i < new_len; i++) tmp.d[i] = 0;
    tmp.len = new_len;
    for (int i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        uint64_t ai = a->d[i];
        for (int j = 0; j < b->len; j++) {
            uint64_t cur = ai * (uint64_t)b->d[j] + (uint64_t)tmp.d[i + j] + carry;
            tmp.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
        int k = i + b->len;
        while (carry > 0) {
            uint64_t cur = (uint64_t)tmp.d[k] + carry;
            tmp.d[k] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
            k++;
        }
    }
    bu_trim(&tmp);
    *out = tmp;
}

static void bu_pow_u64(BigU *out, uint64_t base_v, int exp_v) {
    BigU res, b;
    bu_from_u64(&res, 1ULL);
    bu_from_u64(&b, base_v);
    int e = exp_v;
    while (e > 0) {
        if (e & 1) bu_mul(&res, &res, &b);
        e >>= 1;
        if (e > 0) bu_mul(&b, &b, &b);
    }
    *out = res;
}

static uint64_t bu_div_big_small_quot(const BigU *num, const BigU *den) {
    /* Binary search exact floor(num / den) when quotient < 10^15 */
    uint64_t lo = 0, hi = 1000000000000000ULL;
    BigU prod;
    while (lo < hi) {
        uint64_t mid = lo + (hi - lo + 1) / 2;
        bu_mul_u64(&prod, den, mid);
        if (bu_cmp(&prod, num) <= 0) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    return lo;
}

static uint64_t digest_64(const char *s, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    for (size_t i = 0; i < n; i++) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= 1099511628211ULL;
    }
    return h;
}

static int verify_mod1(int *minor_c, int *bern_c, int *line_c) {
    int mc = 0;
    for (int a1 = 1; a1 <= 8; a1++) {
        for (int b1 = 1; b1 <= 8; b1++) {
            for (int a2 = 1; a2 <= 8; a2++) {
                for (int b2 = 1; b2 <= 8; b2++) {
                    int64_t p11 = 2LL * a1 * b1;
                    int64_t p22 = 2LL * a2 * b2;
                    int64_t p12 = (int64_t)a1 * b2 + (int64_t)b1 * a2;
                    int64_t diff = p12 * p12 - p11 * p22;
                    int64_t t = (int64_t)a1 * b2 - (int64_t)b1 * a2;
                    if (diff != t * t || diff < 0) return 0;
                    mc++;
                }
            }
        }
    }

    int bc = 0;
    const int64_t Q = 10;
    const int p_lens[5] = {3, 4, 5, 6, 7};
    const int p_data[5][7] = {
        {2, 5, 8, 0, 0, 0, 0},
        {1, 3, 6, 9, 0, 0, 0},
        {1, 2, 5, 7, 9, 0, 0},
        {1, 2, 4, 6, 8, 9, 0},
        {1, 2, 3, 5, 6, 8, 9}
    };
    for (int idx = 0; idx < 5; idx++) {
        int n = p_lens[idx];
        int64_t q_pow = 1;
        for (int k = 0; k < n - 2; k++) q_pow *= Q;
        int64_t lhs[7][7];
        memset(lhs, 0, sizeof(lhs));
        int masks = 1 << n;
        for (int mask = 0; mask < masks; mask++) {
            int64_t w = 1;
            for (int i = 0; i < n; i++) {
                w *= ((mask >> i) & 1) ? p_data[idx][i] : (Q - p_data[idx][i]);
            }
            for (int i = 0; i < n; i++) {
                int bi = (mask >> i) & 1;
                for (int j = i + 1; j < n; j++) {
                    int bj = (mask >> j) & 1;
                    if (bi != bj) lhs[i][j] += w;
                }
            }
        }
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int64_t pi = p_data[idx][i], pj = p_data[idx][j];
                int64_t rhs = q_pow * (pi * (Q - pj) + (Q - pi) * pj);
                if (lhs[i][j] != rhs) return 0;
                bc++;
            }
        }
    }

    int lc = 0;
    const int w5[5][2] = {{0,2},{0,3},{1,3},{1,4},{2,4}};
    for (int seed = 1; seed <= 200; seed++) {
        int z[7];
        for (int i = 0; i < 7; i++) {
            z[i] = (seed * (i + 3) * (i + 7) + 11 * i) % 97;
        }
        int cw_val = 0;
        for (int e = 0; e < 5; e++) cw_val += abs(z[w5[e][0]] - z[w5[e][1]]);
        cw_val += abs(z[5] - z[6]);
        for (int i = 0; i < 5; i++) {
            cw_val -= abs(z[i] - z[5]);
            cw_val -= abs(z[i] - z[6]);
        }
        if (cw_val > 0) return 0;
        int u3_val = 0;
        for (int i = 0; i < 4; i++)
            for (int j = i + 1; j < 4; j++) u3_val += abs(z[i] - z[j]);
        for (int i = 4; i < 7; i++)
            for (int j = i + 1; j < 7; j++) u3_val += abs(z[i] - z[j]);
        for (int i = 0; i < 4; i++)
            for (int j = 4; j < 7; j++) u3_val -= abs(z[i] - z[j]);
        if (u3_val > 0) return 0;
        lc += 2;
    }

    *minor_c = mc;
    *bern_c = bc;
    *line_c = lc;
    return 1;
}

static int verify_mod2(int *cw7_c, int *u3_c, uint64_t *cw7_max_x10000) {
    const int w5[5][2] = {{0,2},{0,3},{1,3},{1,4},{2,4}};
    const uint64_t vals4[4] = {1, 3, 11, 41};
    const uint64_t b_pairs[6][2] = {{1,1},{1,3},{1,11},{3,11},{3,41},{11,41}};
    int c1 = 0;
    BigU max_num, max_den;
    bu_from_u64(&max_num, 0);
    bu_from_u64(&max_den, 1);

    for (int i0 = 0; i0 < 4; i0++)
    for (int i1 = 0; i1 < 4; i1++)
    for (int i2 = 0; i2 < 4; i2++)
    for (int i3 = 0; i3 < 4; i3++)
    for (int i4 = 0; i4 < 4; i4++) {
        uint64_t ta[5] = {vals4[i0], vals4[i1], vals4[i2], vals4[i3], vals4[i4]};
        for (int bp = 0; bp < 6; bp++) {
            uint64_t t5 = b_pairs[bp][0], t6 = b_pairs[bp][1];
            BigU num, den, den16, lhs, rhs;
            bu_from_u64(&num, 4ULL * t5 * t5);
            bu_mul_u64(&num, &num, 4ULL * t6 * t6);
            bu_mul_u64(&num, &num, t5 + t6);
            for (int e = 0; e < 5; e++) {
                bu_mul_u64(&num, &num, ta[w5[e][0]] + ta[w5[e][1]]);
            }
            bu_from_u64(&den, 1ULL);
            for (int i = 0; i < 5; i++) {
                bu_mul_u64(&den, &den, (ta[i] + t5) * (ta[i] + t6));
            }
            bu_mul_u64(&den16, &den, 16ULL);
            if (bu_cmp(&num, &den16) > 0) return 0;
            bu_mul(&lhs, &num, &max_den);
            bu_mul(&rhs, &max_num, &den);
            if (bu_cmp(&lhs, &rhs) > 0) {
                max_num = num;
                max_den = den;
            }
            c1++;
        }
    }

    const uint64_t vals3[3] = {1, 7, 47};
    int c2 = 0;
    for (int a0 = 0; a0 < 3; a0++)
    for (int a1 = 0; a1 < 3; a1++)
    for (int a2 = 0; a2 < 3; a2++)
    for (int a3 = 0; a3 < 3; a3++) {
        uint64_t A[4] = {vals3[a0], vals3[a1], vals3[a2], vals3[a3]};
        for (int b0 = 0; b0 < 3; b0++)
        for (int b1 = 0; b1 < 3; b1++)
        for (int b2 = 0; b2 < 3; b2++) {
            uint64_t B[3] = {vals3[b0], vals3[b1], vals3[b2]};
            BigU num, den, den8;
            bu_from_u64(&num, 8ULL * B[0] * B[1] * B[2]);
            for (int i = 0; i < 4; i++)
                for (int j = i + 1; j < 4; j++)
                    bu_mul_u64(&num, &num, A[i] + A[j]);
            for (int i = 0; i < 3; i++)
                for (int j = i + 1; j < 3; j++)
                    bu_mul_u64(&num, &num, B[i] + B[j]);
            bu_from_u64(&den, 1ULL);
            for (int i = 0; i < 4; i++)
                for (int j = 0; j < 3; j++)
                    bu_mul_u64(&den, &den, A[i] + B[j]);
            bu_mul_u64(&den8, &den, 8ULL);
            if (bu_cmp(&num, &den8) > 0) return 0;
            c2++;
        }
    }

    /* Rank-3 pentagram contrast: Theta_lo^5 > 19.37 > 16 */
    uint64_t s5_lo = 2236067ULL, s5_hi = 2236068ULL;
    if (s5_lo * s5_lo >= 5000000000000ULL) return 0;
    if (s5_hi * s5_hi <= 5000000000000ULL) return 0;
    BigU th5, den5, lhs, rhs;
    bu_pow_u64(&th5, 5000000ULL + s5_lo, 5);
    bu_pow_u64(&den5, 4000000ULL, 5);
    bu_mul_u64(&lhs, &th5, 100ULL);
    bu_mul_u64(&rhs, &den5, 1937ULL);
    if (bu_cmp(&lhs, &rhs) <= 0) return 0;
    bu_mul_u64(&rhs, &den5, 16ULL);
    if (bu_cmp(&th5, &rhs) <= 0) return 0;

    BigU scaled_max;
    bu_mul_u64(&scaled_max, &max_num, 10000ULL);
    *cw7_max_x10000 = bu_div_big_small_quot(&scaled_max, &max_den);
    *cw7_c = c1;
    *u3_c = c2;
    return 1;
}

static int verify_mod3(int neg_mode, int64_t *p_lo_out, int64_t *p_hi_out) {
    const int64_t D = 100000LL;
    const int64_t c_lo = 93969LL;
    const int64_t c_hi = 93970LL;
    int64_t p_lo = 8LL * c_lo * c_lo * c_lo - 6LL * c_lo * D * D - D * D * D;
    int64_t p_hi = 8LL * c_hi * c_hi * c_hi - 6LL * c_hi * D * D - D * D * D;
    if (!(p_lo < 0 && p_hi > 0)) return 0;
    if (24LL * c_lo * c_lo <= 6LL * D * D) return 0;

    BigU a1, a2, lhs_lo, rhs_lo, lhs_hi, rhs_hi, rhs_neg;
    bu_pow_u64(&a1, (uint64_t)(3 * (D + c_lo)), 9);
    bu_pow_u64(&a2, 10000ULL, 12);
    bu_mul(&lhs_lo, &a1, &a2);

    bu_pow_u64(&a1, (uint64_t)(2 * D), 9);
    bu_pow_u64(&a2, 22277ULL, 12);
    bu_mul(&rhs_lo, &a1, &a2);
    if (bu_cmp(&lhs_lo, &rhs_lo) <= 0) return 0;

    bu_pow_u64(&a1, (uint64_t)(3 * (D + c_hi)), 9);
    bu_pow_u64(&a2, 10000ULL, 12);
    bu_mul(&lhs_hi, &a1, &a2);

    bu_pow_u64(&a1, (uint64_t)(2 * D), 9);
    bu_pow_u64(&a2, 22278ULL, 12);
    bu_mul(&rhs_hi, &a1, &a2);
    if (bu_cmp(&lhs_hi, &rhs_hi) >= 0) return 0;

    /* Strict beat over CW_7^1 */
    BigU b1, b2, c1, c2;
    bu_pow_u64(&b1, 22277ULL, 4);
    bu_pow_u64(&b2, 4000000ULL, 5);
    bu_mul(&c1, &b1, &b2);
    bu_pow_u64(&b1, 10000ULL, 4);
    bu_pow_u64(&b2, 7236068ULL, 5);
    bu_mul(&c2, &b1, &b2);
    if (bu_cmp(&c1, &c2) <= 0) return 0;

    if (neg_mode == 1) {
        bu_pow_u64(&a1, (uint64_t)(2 * D), 9);
        bu_pow_u64(&a2, 22300ULL, 12);
        bu_mul(&rhs_neg, &a1, &a2);
        if (bu_cmp(&lhs_hi, &rhs_neg) > 0) {
            *p_lo_out = p_lo;
            *p_hi_out = p_hi;
            return 1;
        }
        return 0;
    }

    *p_lo_out = p_lo;
    *p_hi_out = p_hi;
    return 1;
}

static void atan_inv_bracket(uint64_t m, int terms, uint64_t *lo_out, uint64_t *hi_out) {
    /* Scale S = 10^12 using BigU for m^(2k+1) so ZERO overflow! */
    BigU S_big, mpow, denom, q_fl, rem_bu;
    bu_from_u64(&S_big, 1000000000000ULL);
    bu_from_u64(&mpow, m);
    int64_t lo = 0, hi = 0;

    for (int k = 0; k < terms; k++) {
        bu_mul_u64(&denom, &mpow, (uint64_t)(2 * k + 1));
        uint64_t fl = bu_div_big_small_quot(&S_big, &denom);
        /* Check exactness for ceil */
        bu_mul_u64(&q_fl, &denom, fl);
        uint64_t ce = (bu_cmp(&q_fl, &S_big) == 0) ? fl : (fl + 1);
        if (k % 2 == 0) {
            lo += (int64_t)fl;
            hi += (int64_t)ce;
        } else {
            lo -= (int64_t)ce;
            hi -= (int64_t)fl;
        }
        bu_mul_u64(&mpow, &mpow, m * m);
    }
    bu_mul_u64(&denom, &mpow, (uint64_t)(2 * terms + 1));
    uint64_t fl = bu_div_big_small_quot(&S_big, &denom);
    bu_mul_u64(&rem_bu, &denom, fl);
    uint64_t rem_ce = (bu_cmp(&rem_bu, &S_big) == 0) ? fl : (fl + 1);
    if (terms % 2 == 0) {
        hi += (int64_t)rem_ce;
    } else {
        lo -= (int64_t)rem_ce;
    }
    *lo_out = (uint64_t)lo;
    *hi_out = (uint64_t)hi;
}

static uint64_t mul_div_floor_e12(uint64_t a, uint64_t b, uint64_t d) {
    /* Compute floor(a * b / d) where a, b, d <= 10^14 via BigU */
    BigU ba, bb, prod, bd;
    bu_from_u64(&ba, a);
    bu_from_u64(&bb, b);
    bu_mul(&prod, &ba, &bb);
    bu_from_u64(&bd, d);
    return bu_div_big_small_quot(&prod, &bd);
}

static uint64_t mul_div_ceil_e12(uint64_t a, uint64_t b, uint64_t d) {
    BigU ba, bb, prod, bd, check;
    bu_from_u64(&ba, a);
    bu_from_u64(&bb, b);
    bu_mul(&prod, &ba, &bb);
    bu_from_u64(&bd, d);
    uint64_t q = bu_div_big_small_quot(&prod, &bd);
    bu_mul_u64(&check, &bd, q);
    return (bu_cmp(&check, &prod) == 0) ? q : (q + 1);
}

static int verify_mod4(int neg_mode, uint64_t *pi_lo_o, uint64_t *pi_hi_o,
                       uint64_t *ln2_lo_o, uint64_t *G_lo_o, uint64_t *g_lo_o, uint64_t *exp_lo_o) {
    const uint64_t S = 1000000000000ULL;
    uint64_t a5_lo, a5_hi, a239_lo, a239_hi;
    atan_inv_bracket(5, 12, &a5_lo, &a5_hi);
    atan_inv_bracket(239, 5, &a239_lo, &a239_hi);
    uint64_t pi_lo = 16ULL * a5_lo - 4ULL * a239_hi;
    uint64_t pi_hi = 16ULL * a5_hi - 4ULL * a239_lo;
    if (!(3141592650000ULL < pi_lo && pi_hi < 3141592660000ULL)) return 0;

    /* ln(2) = 2 * sum_{k=0}^{19} 1/((2k+1)*3^{2k+1}) */
    BigU twoS, p3, denom, check;
    bu_from_u64(&twoS, 2ULL * S);
    bu_from_u64(&p3, 3ULL);
    uint64_t ln2_lo = 0, ln2_hi = 0;
    for (int k = 0; k < 20; k++) {
        bu_mul_u64(&denom, &p3, (uint64_t)(2 * k + 1));
        uint64_t fl = bu_div_big_small_quot(&twoS, &denom);
        bu_mul_u64(&check, &denom, fl);
        uint64_t ce = (bu_cmp(&check, &twoS) == 0) ? fl : (fl + 1);
        ln2_lo += fl;
        ln2_hi += ce;
        bu_mul_u64(&p3, &p3, 9ULL);
    }
    BigU tail_num, tail_den;
    bu_from_u64(&tail_num, 18ULL * S);
    bu_mul_u64(&tail_den, &p3, 41ULL * 8ULL);
    uint64_t tfl = bu_div_big_small_quot(&tail_num, &tail_den);
    bu_mul_u64(&check, &tail_den, tfl);
    ln2_hi += (bu_cmp(&check, &tail_num) == 0) ? tfl : (tfl + 1);
    if (!(693147180000ULL < ln2_lo && ln2_hi < 693147181000ULL)) return 0;

    /* Catalan's constant G: 2500 terms */
    int64_t G_lo_s = 0, G_hi_s = 0;
    const int N_cat = 2500;
    for (int k = 0; k < N_cat; k++) {
        uint64_t d = (uint64_t)(2 * k + 1) * (uint64_t)(2 * k + 1);
        uint64_t fl = S / d;
        uint64_t ce = (S + d - 1ULL) / d;
        if (k % 2 == 0) {
            G_lo_s += (int64_t)fl;
            G_hi_s += (int64_t)ce;
        } else {
            G_lo_s -= (int64_t)ce;
            G_hi_s -= (int64_t)fl;
        }
    }
    uint64_t d_next = (uint64_t)(2 * N_cat + 1) * (uint64_t)(2 * N_cat + 1);
    G_hi_s += (int64_t)((S + d_next - 1ULL) / d_next);
    uint64_t G_lo = (uint64_t)G_lo_s;
    uint64_t G_hi = (uint64_t)G_hi_s;
    if (!(915965500000ULL < G_lo && G_hi < 915965700000ULL)) return 0;

    /* g(1/4) = 8*G/pi - 2*ln(2) */
    uint64_t g_lo = mul_div_floor_e12(8ULL * G_lo, S, pi_hi) - 2ULL * ln2_hi;
    uint64_t g_hi = mul_div_ceil_e12(8ULL * G_hi, S, pi_lo) - 2ULL * ln2_lo;
    if (!(946192000000ULL < g_lo && g_hi < 946194000000ULL)) return 0;

    if (neg_mode == 3) {
        if (4ULL * g_lo >= 2ULL * pi_hi) {
            *pi_lo_o = pi_lo; *pi_hi_o = pi_hi; *ln2_lo_o = ln2_lo;
            *G_lo_o = G_lo; *g_lo_o = g_lo; *exp_lo_o = 0;
            return 1;
        }
        return 0;
    }
    if (4ULL * g_hi >= 2ULL * pi_lo) return 0;

    /* exp(g(1/4)) via 15-term Taylor */
    uint64_t exp_lo = S, exp_hi = S;
    uint64_t term_lo = S, term_hi = S;
    for (uint64_t k = 1; k <= 15; k++) {
        term_lo = mul_div_floor_e12(term_lo, g_lo, k * S);
        term_hi = mul_div_ceil_e12(term_hi, g_hi, k * S);
        exp_lo += term_lo;
        exp_hi += term_hi;
    }
    exp_hi += (2ULL * term_hi + 15ULL) / 16ULL;

    if (neg_mode == 4) {
        if (exp_lo >= 2580000000000ULL) {
            *pi_lo_o = pi_lo; *pi_hi_o = pi_hi; *ln2_lo_o = ln2_lo;
            *G_lo_o = G_lo; *g_lo_o = g_lo; *exp_lo_o = exp_lo;
            return 1;
        }
        return 0;
    }
    if (!(2575880000000ULL < exp_lo && exp_hi < 2575890000000ULL)) return 0;

    *pi_lo_o = pi_lo;
    *pi_hi_o = pi_hi;
    *ln2_lo_o = ln2_lo;
    *G_lo_o = G_lo;
    *g_lo_o = g_lo;
    *exp_lo_o = exp_lo;
    return 1;
}

static int verify_mod5(uint64_t pi_hi, uint64_t *u_sum_out, uint64_t *b_lo_out) {
    const uint64_t S = 1000000000000ULL;
    const uint64_t p = 73ULL;
    const int r = 18;

    BigU prod_u_hi;
    bu_from_u64(&prod_u_hi, 1ULL);
    uint64_t u_sum_check = 0;

    for (int j = 1; j <= r; j++) {
        uint64_t x_hi = (2ULL * (uint64_t)j * pi_hi + p - 1ULL) / p;
        uint64_t x2_lo = mul_div_floor_e12(x_hi, x_hi, S);
        uint64_t x2_hi = mul_div_ceil_e12(x_hi, x_hi, S);
        uint64_t x4_lo = mul_div_floor_e12(x2_lo, x2_lo, S);
        uint64_t x4_hi = mul_div_ceil_e12(x2_hi, x2_hi, S);
        uint64_t x6_hi = mul_div_ceil_e12(x4_hi, x2_hi, S);
        uint64_t x8_lo = mul_div_floor_e12(x4_lo, x4_lo, S);
        uint64_t x8_hi = mul_div_ceil_e12(x4_hi, x4_hi, S);
        uint64_t x10_hi = mul_div_ceil_e12(x8_hi, x2_hi, S);

        uint64_t u_hi = (x2_hi + 1ULL) / 2ULL
                      - (x4_lo / 24ULL)
                      + (x6_hi + 719ULL) / 720ULL
                      - (x8_lo / 40320ULL)
                      + (x10_hi + 3628799ULL) / 3628800ULL;
        uint64_t u_hi_9 = (u_hi + 999ULL) / 1000ULL;
        bu_mul_u64(&prod_u_hi, &prod_u_hi, u_hi_9);
        u_sum_check += u_hi_9;
    }

    /* denom_base = 2^36 * prod_u_hi; num_base = 73 * 10^168 */
    BigU denom_base, num_base, pow10;
    bu_mul_u64(&denom_base, &prod_u_hi, 1ULL << 36);
    bu_pow_u64(&pow10, 1000000ULL, 28); /* 10^168 */
    bu_mul_u64(&num_base, &pow10, 73ULL);
    uint64_t b_lo = bu_div_big_small_quot(&num_base, &denom_base);

    /* Check b_lo^73 * 2^684 > (10^6)^73 * 5^684 */
    BigU b73, p2, lhs, rhs, p10, p5;
    bu_pow_u64(&b73, b_lo, 73);
    bu_pow_u64(&p2, 2ULL, 684);
    bu_mul(&lhs, &b73, &p2);

    bu_pow_u64(&p10, 1000000ULL, 73);
    bu_pow_u64(&p5, 5ULL, 684);
    bu_mul(&rhs, &p10, &p5);
    if (bu_cmp(&lhs, &rhs) <= 0) return 0;

    /* Check F_{109,18} > 2513 / 1000 */
    BigU p1000, p2513;
    bu_pow_u64(&p1000, 1000ULL, 684);
    bu_mul(&lhs, &b73, &p1000);
    bu_pow_u64(&p2513, 2513ULL, 684);
    bu_mul(&rhs, &p10, &p2513);
    if (bu_cmp(&lhs, &rhs) <= 0) return 0;

    *u_sum_out = u_sum_check;
    *b_lo_out = b_lo;
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) {
            fprintf(stderr, "BAD_NEG_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        fprintf(stderr, "USAGE_ERR\n");
        return 2;
    }

    if (neg_mode == 2) {
        BigU th5, den5, rhs;
        bu_pow_u64(&th5, 5000000ULL + 2236067ULL, 5);
        bu_pow_u64(&den5, 4000000ULL, 5);
        bu_mul_u64(&rhs, &den5, 16ULL);
        if (bu_cmp(&th5, &rhs) <= 0) {
            printf("UNEXPECTED_PASS\n");
            return 0;
        }
        fprintf(stderr, "NEG2_REJECTED: rank-3 pentagram violates R_{7,1} <= 16 (Theta^5 > 19.37)\n");
        return 1;
    }

    int mc = 0, bc = 0, lc = 0;
    if (!verify_mod1(&mc, &bc, &lc)) {
        fprintf(stderr, "MOD1_FAIL\n");
        return 1;
    }

    int cw7_c = 0, u3_c = 0;
    uint64_t cw7_max = 0;
    if (!verify_mod2(&cw7_c, &u3_c, &cw7_max)) {
        fprintf(stderr, "MOD2_FAIL\n");
        return 1;
    }

    int64_t p_lo = 0, p_hi = 0;
    if (!verify_mod3(neg_mode, &p_lo, &p_hi)) {
        fprintf(stderr, "MOD3_FAIL\n");
        return 1;
    }

    uint64_t pi_lo = 0, pi_hi = 0, ln2_lo = 0, G_lo = 0, g_lo = 0, exp_lo = 0;
    if (!verify_mod4(neg_mode, &pi_lo, &pi_hi, &ln2_lo, &G_lo, &g_lo, &exp_lo)) {
        fprintf(stderr, "MOD4_FAIL\n");
        return 1;
    }

    uint64_t u_sum = 0, b_lo = 0;
    if (!verify_mod5(pi_hi, &u_sum, &b_lo)) {
        fprintf(stderr, "MOD5_FAIL\n");
        return 1;
    }

    char buf[2048];
    int n = snprintf(
        buf, sizeof(buf),
        "VERIFICATION=PASS\n"
        "MOD1_RANK2_MINOR_CHECKS=%d\n"
        "MOD1_BERNOULLI_CUT_CHECKS=%d\n"
        "MOD1_LINE_METRIC_CHECKS=%d\n"
        "MOD2_CW7_RANK2_CHECKS=%d\n"
        "MOD2_U3_RANK2_CHECKS=%d\n"
        "MOD2_CW7_RANK2_MAX_X10000=%llu\n"
        "MOD3_CW13_CUBIC_PLO=%lld\n"
        "MOD3_CW13_CUBIC_PHI=%lld\n"
        "MOD4_PI_LO_E12=%llu\n"
        "MOD4_LN2_LO_E12=%llu\n"
        "MOD4_CATALAN_LO_E12=%llu\n"
        "MOD4_G_QUARTER_LO_E12=%llu\n"
        "MOD4_EXP_G_QUARTER_LO_E12=%llu\n"
        "MOD5_CW109_U_SUM_E9=%llu\n"
        "MOD5_CW109_BASE_LO_E6=%llu\n",
        mc, bc, lc, cw7_c, u3_c,
        (unsigned long long)cw7_max,
        (long long)p_lo, (long long)p_hi,
        (unsigned long long)pi_lo, (unsigned long long)ln2_lo,
        (unsigned long long)G_lo, (unsigned long long)g_lo,
        (unsigned long long)exp_lo,
        (unsigned long long)u_sum, (unsigned long long)b_lo
    );
    uint64_t digest = digest_64(buf, (size_t)n);
    printf("%sOUTPUT_DIGEST_64=%016llx\n", buf, (unsigned long long)digest);
    return 0;
}
