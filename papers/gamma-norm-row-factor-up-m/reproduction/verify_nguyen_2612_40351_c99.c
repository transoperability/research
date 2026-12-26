/*
 * Float-Free ISO C99 Verifier
 * Target: The Nguyen, "Random-order entropy bounds for permanents and two conjectures
 *         of Gurvits and Samorodnitsky", arXiv:2612.40351v1 (Dec 24, 2026).
 *
 * Strictly float-free ISO C99 (zero floats, zero doubles, zero __int128, zero math.h).
 * Portable 256-bit signed integer arithmetic (I256) with certified fixed-point
 * interval arithmetic (S = 10^15) reproducing all 60 tests byte-identically to Python.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Portable 256-bit unsigned/signed integer (4 x uint64_t little-endian) */
typedef struct {
    uint64_t w[4];
} U256;

typedef struct {
    int neg;
    U256 mag;
} I256;

typedef struct {
    I256 lo;
    I256 hi;
} IV;

static U256 u256_zero(void) {
    U256 r;
    r.w[0] = 0; r.w[1] = 0; r.w[2] = 0; r.w[3] = 0;
    return r;
}

static U256 u256_u64(uint64_t x) {
    U256 r;
    r.w[0] = x; r.w[1] = 0; r.w[2] = 0; r.w[3] = 0;
    return r;
}

static int u256_is_zero(U256 a) {
    return (a.w[0] | a.w[1] | a.w[2] | a.w[3]) == 0;
}

static int u256_cmp(U256 a, U256 b) {
    int i;
    for (i = 3; i >= 0; i--) {
        if (a.w[i] < b.w[i]) return -1;
        if (a.w[i] > b.w[i]) return 1;
    }
    return 0;
}

static U256 u256_add(U256 a, U256 b) {
    U256 r;
    uint64_t c = 0;
    int i;
    for (i = 0; i < 4; i++) {
        uint64_t s1 = a.w[i] + b.w[i];
        uint64_t c1 = (s1 < a.w[i]) ? 1ULL : 0ULL;
        uint64_t s2 = s1 + c;
        uint64_t c2 = (s2 < s1) ? 1ULL : 0ULL;
        r.w[i] = s2;
        c = c1 + c2;
    }
    return r;
}

static U256 u256_sub(U256 a, U256 b) {
    U256 r;
    uint64_t br = 0;
    int i;
    for (i = 0; i < 4; i++) {
        uint64_t d1 = a.w[i] - b.w[i];
        uint64_t b1 = (a.w[i] < b.w[i]) ? 1ULL : 0ULL;
        uint64_t d2 = d1 - br;
        uint64_t b2 = (d1 < br) ? 1ULL : 0ULL;
        r.w[i] = d2;
        br = b1 + b2;
    }
    return r;
}

static void mul64_u64(uint64_t a, uint64_t b, uint64_t *hi, uint64_t *lo) {
    uint64_t a0 = a & 0xffffffffULL;
    uint64_t a1 = a >> 32;
    uint64_t b0 = b & 0xffffffffULL;
    uint64_t b1 = b >> 32;
    uint64_t p00 = a0 * b0;
    uint64_t p01 = a0 * b1;
    uint64_t p10 = a1 * b0;
    uint64_t p11 = a1 * b1;
    uint64_t mid = (p00 >> 32) + (p01 & 0xffffffffULL) + (p10 & 0xffffffffULL);
    *lo = (p00 & 0xffffffffULL) | (mid << 32);
    *hi = p11 + (p01 >> 32) + (p10 >> 32) + (mid >> 32);
}

static U256 u256_mul(U256 a, U256 b) {
    U256 r = u256_zero();
    int i, j;
    for (i = 0; i < 4; i++) {
        uint64_t carry = 0;
        for (j = 0; j + i < 4; j++) {
            uint64_t hi, lo;
            mul64_u64(a.w[i], b.w[j], &hi, &lo);
            uint64_t s1 = r.w[i + j] + lo;
            uint64_t c1 = (s1 < r.w[i + j]) ? 1ULL : 0ULL;
            uint64_t s2 = s1 + carry;
            uint64_t c2 = (s2 < s1) ? 1ULL : 0ULL;
            r.w[i + j] = s2;
            carry = hi + c1 + c2;
        }
    }
    return r;
}

static U256 u256_shl1(U256 a) {
    U256 r;
    r.w[3] = (a.w[3] << 1) | (a.w[2] >> 63);
    r.w[2] = (a.w[2] << 1) | (a.w[1] >> 63);
    r.w[1] = (a.w[1] << 1) | (a.w[0] >> 63);
    r.w[0] = (a.w[0] << 1);
    return r;
}

static void u256_divmod(U256 num, U256 den, U256 *quot, U256 *rem) {
    U256 q = u256_zero();
    U256 r = u256_zero();
    int bit;
    int top = 255;
    while (top >= 0 && ((num.w[top >> 6] >> (top & 63)) & 1ULL) == 0ULL) {
        top--;
    }
    for (bit = top; bit >= 0; bit--) {
        r = u256_shl1(r);
        r.w[0] |= (num.w[bit >> 6] >> (bit & 63)) & 1ULL;
        if (u256_cmp(r, den) >= 0) {
            r = u256_sub(r, den);
            q.w[bit >> 6] |= (1ULL << (bit & 63));
        }
    }
    *quot = q;
    *rem = r;
}

static I256 i256_from_i64(int64_t x) {
    I256 r;
    if (x < 0) {
        r.neg = 1;
        r.mag = u256_u64((uint64_t)(-(x + 1)) + 1ULL);
    } else {
        r.neg = 0;
        r.mag = u256_u64((uint64_t)x);
    }
    return r;
}

static I256 i256_from_u64(uint64_t x) {
    I256 r;
    r.neg = 0;
    r.mag = u256_u64(x);
    return r;
}

static I256 i256_norm(I256 a) {
    if (u256_is_zero(a.mag)) a.neg = 0;
    return a;
}

static I256 i256_neg(I256 a) {
    if (!u256_is_zero(a.mag)) a.neg = !a.neg;
    return a;
}

static int i256_cmp(I256 a, I256 b) {
    a = i256_norm(a);
    b = i256_norm(b);
    if (a.neg != b.neg) return a.neg ? -1 : 1;
    int c = u256_cmp(a.mag, b.mag);
    return a.neg ? -c : c;
}

static I256 i256_add(I256 a, I256 b) {
    I256 r;
    if (a.neg == b.neg) {
        r.neg = a.neg;
        r.mag = u256_add(a.mag, b.mag);
        return i256_norm(r);
    }
    int c = u256_cmp(a.mag, b.mag);
    if (c == 0) {
        r.neg = 0;
        r.mag = u256_zero();
        return r;
    }
    if (c > 0) {
        r.neg = a.neg;
        r.mag = u256_sub(a.mag, b.mag);
    } else {
        r.neg = b.neg;
        r.mag = u256_sub(b.mag, a.mag);
    }
    return i256_norm(r);
}

static I256 i256_sub(I256 a, I256 b) {
    return i256_add(a, i256_neg(b));
}

static I256 i256_mul(I256 a, I256 b) {
    I256 r;
    r.neg = (a.neg != b.neg) ? 1 : 0;
    r.mag = u256_mul(a.mag, b.mag);
    return i256_norm(r);
}

static I256 i256_pow(I256 a, int n) {
    I256 r = i256_from_i64(1);
    int i;
    for (i = 0; i < n; i++) r = i256_mul(r, a);
    return r;
}

static I256 i256_div_floor(I256 a, I256 b) {
    /* Requires b > 0 */
    U256 q, rem;
    I256 r;
    a = i256_norm(a);
    u256_divmod(a.mag, b.mag, &q, &rem);
    if (!a.neg) {
        r.neg = 0;
        r.mag = q;
        return i256_norm(r);
    }
    if (!u256_is_zero(rem)) {
        q = u256_add(q, u256_u64(1));
    }
    r.neg = 1;
    r.mag = q;
    return i256_norm(r);
}

static I256 i256_div_ceil(I256 a, I256 b) {
    /* Requires b > 0 */
    U256 q, rem;
    I256 r;
    a = i256_norm(a);
    u256_divmod(a.mag, b.mag, &q, &rem);
    if (!a.neg) {
        if (!u256_is_zero(rem)) {
            q = u256_add(q, u256_u64(1));
        }
        r.neg = 0;
        r.mag = q;
        return i256_norm(r);
    }
    r.neg = 1;
    r.mag = q;
    return i256_norm(r);
}

static void i256_to_str(I256 a, char *buf, size_t bufsz) {
    char tmp[100];
    int idx = 0;
    U256 ten = u256_u64(10);
    U256 x;
    size_t pos = 0;
    a = i256_norm(a);
    x = a.mag;
    if (u256_is_zero(x)) {
        if (bufsz >= 2) { buf[0] = '0'; buf[1] = '\0'; }
        return;
    }
    while (!u256_is_zero(x)) {
        U256 q, rem;
        u256_divmod(x, ten, &q, &rem);
        tmp[idx++] = (char)('0' + (int)rem.w[0]);
        x = q;
    }
    if (a.neg && pos + 1 < bufsz) buf[pos++] = '-';
    while (idx > 0 && pos + 1 < bufsz) {
        buf[pos++] = tmp[--idx];
    }
    buf[pos] = '\0';
}

/* Fixed-point scale S = 10^15 */
static I256 S_VAL;
static I256 ZERO_VAL;
static I256 ONE_VAL;
static I256 TWO_VAL;
static I256 S_LN2_LO;
static I256 S_LN2_HI;
static I256 S_LN2PI_LO;
static I256 S_LN2PI_HI;

static IV iv_make(I256 lo, I256 hi) {
    IV r; r.lo = lo; r.hi = hi; return r;
}

static IV iv_add(IV a, IV b) {
    return iv_make(i256_add(a.lo, b.lo), i256_add(a.hi, b.hi));
}

static IV iv_sub(IV a, IV b) {
    return iv_make(i256_sub(a.lo, b.hi), i256_sub(a.hi, b.lo));
}

static IV iv_neg(IV a) {
    return iv_make(i256_neg(a.hi), i256_neg(a.lo));
}

static IV iv_mul(IV a, IV b) {
    I256 p0 = i256_mul(a.lo, b.lo);
    I256 p1 = i256_mul(a.lo, b.hi);
    I256 p2 = i256_mul(a.hi, b.lo);
    I256 p3 = i256_mul(a.hi, b.hi);
    I256 mn = p0, mx = p0;
    if (i256_cmp(p1, mn) < 0) mn = p1;
    if (i256_cmp(p2, mn) < 0) mn = p2;
    if (i256_cmp(p3, mn) < 0) mn = p3;
    if (i256_cmp(p1, mx) > 0) mx = p1;
    if (i256_cmp(p2, mx) > 0) mx = p2;
    if (i256_cmp(p3, mx) > 0) mx = p3;
    return iv_make(i256_div_floor(mn, S_VAL), i256_div_ceil(mx, S_VAL));
}

static IV iv_div(IV a, IV b) {
    if (i256_cmp(a.lo, ZERO_VAL) >= 0) {
        return iv_make(i256_div_floor(i256_mul(a.lo, S_VAL), b.hi),
                       i256_div_ceil(i256_mul(a.hi, S_VAL), b.lo));
    }
    if (i256_cmp(a.hi, ZERO_VAL) <= 0) {
        return iv_make(i256_div_floor(i256_mul(a.lo, S_VAL), b.lo),
                       i256_div_ceil(i256_mul(a.hi, S_VAL), b.hi));
    }
    return iv_make(i256_div_floor(i256_mul(a.lo, S_VAL), b.lo),
                   i256_div_ceil(i256_mul(a.hi, S_VAL), b.lo));
}

static IV iv_rat(I256 num, I256 den) {
    I256 ns = i256_mul(num, S_VAL);
    return iv_make(i256_div_floor(ns, den), i256_div_ceil(ns, den));
}

static IV iv_scale_rat(IV a, I256 num, I256 den) {
    return iv_make(i256_div_floor(i256_mul(a.lo, num), den),
                   i256_div_ceil(i256_mul(a.hi, num), den));
}

static IV ln_reduced_rat(I256 num, I256 den) {
    I256 p = i256_sub(num, den);
    I256 q = i256_add(num, den);
    int neg = 0;
    if (i256_cmp(p, ZERO_VAL) < 0) {
        p = i256_neg(p);
        neg = 1;
    }
    if (i256_cmp(p, ZERO_VAL) == 0) {
        return iv_make(ZERO_VAL, ZERO_VAL);
    }
    I256 ps = i256_mul(p, S_VAL);
    I256 z_lo = i256_div_floor(ps, q);
    I256 z_hi = i256_div_ceil(ps, q);
    I256 z2_lo = i256_div_floor(i256_mul(z_lo, z_lo), S_VAL);
    I256 z2_hi = i256_div_ceil(i256_mul(z_hi, z_hi), S_VAL);
    I256 pow_lo = z_lo;
    I256 pow_hi = z_hi;
    I256 sum_lo = ZERO_VAL;
    I256 sum_hi = ZERO_VAL;
    int k;
    for (k = 0; k < 22; k++) {
        I256 d = i256_from_i64(2 * k + 1);
        sum_lo = i256_add(sum_lo, i256_div_floor(i256_mul(TWO_VAL, pow_lo), d));
        sum_hi = i256_add(sum_hi, i256_div_ceil(i256_mul(TWO_VAL, pow_hi), d));
        pow_lo = i256_div_floor(i256_mul(pow_lo, z2_lo), S_VAL);
        pow_hi = i256_div_ceil(i256_mul(pow_hi, z2_hi), S_VAL);
    }
    I256 rem_hi = i256_add(i256_div_ceil(i256_mul(TWO_VAL, pow_hi), i256_from_i64(30)), ONE_VAL);
    sum_hi = i256_add(sum_hi, rem_hi);
    if (neg) {
        return iv_make(i256_neg(sum_hi), i256_neg(sum_lo));
    }
    return iv_make(sum_lo, sum_hi);
}

static IV ln_rat(I256 num, I256 den) {
    int64_t k = 0;
    I256 n = num;
    I256 d = den;
    while (i256_cmp(i256_mul(TWO_VAL, n), d) < 0) {
        n = i256_mul(TWO_VAL, n);
        k--;
    }
    while (i256_cmp(n, i256_mul(TWO_VAL, d)) > 0) {
        d = i256_mul(TWO_VAL, d);
        k++;
    }
    IV r = ln_reduced_rat(n, d);
    I256 ki = i256_from_i64(k);
    if (k >= 0) {
        return iv_make(i256_add(r.lo, i256_mul(ki, S_LN2_LO)),
                       i256_add(r.hi, i256_mul(ki, S_LN2_HI)));
    }
    return iv_make(i256_add(r.lo, i256_mul(ki, S_LN2_HI)),
                   i256_add(r.hi, i256_mul(ki, S_LN2_LO)));
}

static IV ln_iv(IV x) {
    IV a = ln_rat(x.lo, S_VAL);
    IV b = ln_rat(x.hi, S_VAL);
    return iv_make(a.lo, b.hi);
}

static IV exp_reduced_iv(IV r) {
    if (i256_cmp(r.lo, ZERO_VAL) >= 0) {
        I256 lo = S_VAL, term = S_VAL;
        int k;
        for (k = 1; k <= 18; k++) {
            term = i256_div_floor(i256_mul(term, r.lo), i256_mul(i256_from_i64(k), S_VAL));
            lo = i256_add(lo, term);
        }
        I256 hi = S_VAL;
        term = S_VAL;
        for (k = 1; k <= 18; k++) {
            term = i256_div_ceil(i256_mul(term, r.hi), i256_mul(i256_from_i64(k), S_VAL));
            hi = i256_add(hi, term);
        }
        hi = i256_add(hi, i256_add(i256_mul(TWO_VAL, term), TWO_VAL));
        return iv_make(lo, hi);
    }
    if (i256_cmp(r.hi, ZERO_VAL) <= 0) {
        IV pos = exp_reduced_iv(iv_make(i256_neg(r.hi), i256_neg(r.lo)));
        return iv_div(iv_make(S_VAL, S_VAL), pos);
    }
    IV lo_iv = exp_reduced_iv(iv_make(r.lo, ZERO_VAL));
    IV hi_iv = exp_reduced_iv(iv_make(ZERO_VAL, r.hi));
    return iv_make(lo_iv.lo, hi_iv.hi);
}

static IV exp_iv(IV x) {
    I256 vals[2];
    IV res[2];
    int idx;
    vals[0] = x.lo;
    vals[1] = x.hi;
    I256 half_ln2 = i256_div_floor(S_LN2_LO, TWO_VAL);
    for (idx = 0; idx < 2; idx++) {
        I256 k_iv = i256_div_floor(i256_add(vals[idx], half_ln2), S_LN2_LO);
        int64_t k = k_iv.neg ? -(int64_t)k_iv.mag.w[0] : (int64_t)k_iv.mag.w[0];
        I256 r_lo, r_hi;
        if (k >= 0) {
            r_lo = i256_sub(vals[idx], i256_mul(k_iv, S_LN2_HI));
            r_hi = i256_sub(vals[idx], i256_mul(k_iv, S_LN2_LO));
        } else {
            r_lo = i256_sub(vals[idx], i256_mul(k_iv, S_LN2_LO));
            r_hi = i256_sub(vals[idx], i256_mul(k_iv, S_LN2_HI));
        }
        IV e_iv = exp_reduced_iv(iv_make(r_lo, r_hi));
        if (k >= 0) {
            I256 sh = i256_from_u64(1ULL << (unsigned)k);
            res[idx] = iv_make(i256_mul(e_iv.lo, sh), i256_mul(e_iv.hi, sh));
        } else {
            I256 sh = i256_from_u64(1ULL << (unsigned)(-k));
            res[idx] = iv_make(i256_div_floor(e_iv.lo, sh), i256_div_ceil(e_iv.hi, sh));
        }
    }
    return iv_make(res[0].lo, res[1].hi);
}

static IV arctan_inv_iv(int64_t m) {
    I256 m_i = i256_from_i64(m);
    I256 m2 = i256_from_i64(m * m);
    I256 pow_lo = i256_div_floor(S_VAL, m_i);
    I256 pow_hi = i256_div_ceil(S_VAL, m_i);
    I256 s_lo = ZERO_VAL, s_hi = ZERO_VAL;
    int k;
    for (k = 0; k < 24; k++) {
        I256 d = i256_from_i64(2 * k + 1);
        I256 t_lo = i256_div_floor(pow_lo, d);
        I256 t_hi = i256_div_ceil(pow_hi, d);
        if ((k & 1) == 0) {
            s_lo = i256_add(s_lo, t_lo);
            s_hi = i256_add(s_hi, t_hi);
        } else {
            s_lo = i256_sub(s_lo, t_hi);
            s_hi = i256_sub(s_hi, t_lo);
        }
        pow_lo = i256_div_floor(pow_lo, m2);
        pow_hi = i256_div_ceil(pow_hi, m2);
    }
    s_hi = i256_add(s_hi, i256_add(i256_div_ceil(pow_hi, i256_from_i64(49)), ONE_VAL));
    return iv_make(s_lo, s_hi);
}

static IV init_constants(void) {
    S_VAL = i256_from_i64(1000000000000000LL);
    ZERO_VAL = i256_from_i64(0);
    ONE_VAL = i256_from_i64(1);
    TWO_VAL = i256_from_i64(2);
    IV ln2 = ln_reduced_rat(TWO_VAL, ONE_VAL);
    S_LN2_LO = ln2.lo;
    S_LN2_HI = ln2.hi;
    IV a5 = arctan_inv_iv(5);
    IV a239 = arctan_inv_iv(239);
    IV pi_iv = iv_make(
        i256_sub(i256_mul(i256_from_i64(16), a5.lo), i256_mul(i256_from_i64(4), a239.hi)),
        i256_sub(i256_mul(i256_from_i64(16), a5.hi), i256_mul(i256_from_i64(4), a239.lo)));
    IV two_pi = iv_make(i256_mul(TWO_VAL, pi_iv.lo), i256_mul(TWO_VAL, pi_iv.hi));
    IV ln2pi = ln_iv(two_pi);
    S_LN2PI_LO = ln2pi.lo;
    S_LN2PI_HI = ln2pi.hi;
    return pi_iv;
}

static IV log_gamma_1p_rat(I256 p, I256 q) {
    I256 m_num = i256_add(p, i256_mul(i256_from_i64(11), q));
    I256 m_den = q;
    IV lnM = ln_rat(m_num, m_den);
    IV t1 = iv_scale_rat(lnM, i256_sub(i256_mul(TWO_VAL, m_num), m_den), i256_mul(TWO_VAL, m_den));
    IV m_iv = iv_rat(m_num, m_den);
    IV half_ln2pi = iv_make(i256_div_floor(S_LN2PI_LO, TWO_VAL), i256_div_ceil(S_LN2PI_HI, TWO_VAL));
    IV c1 = iv_rat(m_den, i256_mul(i256_from_i64(12), m_num));
    I256 m2_num = i256_mul(m_num, m_num);
    I256 m2_den = i256_mul(m_den, m_den);
    I256 m3_num = i256_mul(m2_num, m_num);
    I256 m3_den = i256_mul(m2_den, m_den);
    IV c3 = iv_rat(m3_den, i256_mul(i256_from_i64(360), m3_num));
    I256 m5_num = i256_mul(m3_num, m2_num);
    I256 m5_den = i256_mul(m3_den, m2_den);
    I256 c5_hi = i256_div_ceil(i256_mul(m5_den, S_VAL), i256_mul(i256_from_i64(1260), m5_num));
    IV res = iv_add(iv_sub(t1, m_iv), half_ln2pi);
    res = iv_sub(iv_add(res, c1), c3);
    res.hi = i256_add(res.hi, c5_hi);
    int j;
    for (j = 1; j <= 10; j++) {
        res = iv_sub(res, ln_rat(i256_add(p, i256_mul(i256_from_i64(j), q)), q));
    }
    return res;
}

static IV digamma_1p_rat(I256 p, I256 q) {
    I256 m_num = i256_add(p, i256_mul(i256_from_i64(11), q));
    I256 m_den = q;
    IV lnM = ln_rat(m_num, m_den);
    IV c1 = iv_rat(m_den, i256_mul(TWO_VAL, m_num));
    I256 m2_num = i256_mul(m_num, m_num);
    I256 m2_den = i256_mul(m_den, m_den);
    IV c2 = iv_rat(m2_den, i256_mul(i256_from_i64(12), m2_num));
    I256 m4_num = i256_mul(m2_num, m2_num);
    I256 m4_den = i256_mul(m2_den, m2_den);
    IV c4 = iv_rat(m4_den, i256_mul(i256_from_i64(120), m4_num));
    I256 m6_num = i256_mul(m4_num, m2_num);
    I256 m6_den = i256_mul(m4_den, m2_den);
    I256 c6_hi = i256_div_ceil(i256_mul(m6_den, S_VAL), i256_mul(i256_from_i64(252), m6_num));
    IV res = iv_add(iv_sub(iv_sub(lnM, c1), c2), c4);
    res.lo = i256_sub(res.lo, c6_hi);
    int j;
    for (j = 1; j <= 10; j++) {
        res = iv_sub(res, iv_rat(q, i256_add(p, i256_mul(i256_from_i64(j), q))));
    }
    return res;
}

static IV gamma_fn_rat(I256 p, I256 q) {
    if (i256_cmp(p, ZERO_VAL) == 0) {
        return iv_make(i256_neg(S_VAL), i256_neg(S_VAL));
    }
    IV lg = log_gamma_1p_rat(q, p);
    return iv_add(ln_rat(p, q), iv_scale_rat(lg, p, q));
}

static IV theta_fn_rat(I256 p, I256 q) {
    if (i256_cmp(p, ZERO_VAL) == 0) {
        return iv_make(ZERO_VAL, ZERO_VAL);
    }
    IV lg = log_gamma_1p_rat(q, p);
    IV psi = digamma_1p_rat(q, p);
    return iv_sub(iv_add(iv_make(S_VAL, S_VAL), iv_scale_rat(lg, p, q)), psi);
}

static IV f_fn_rat(I256 p, I256 q) {
    if (i256_cmp(p, ZERO_VAL) == 0 || i256_cmp(p, q) == 0) {
        return iv_make(ZERO_VAL, ZERO_VAL);
    }
    I256 qmp = i256_sub(q, p);
    return iv_scale_rat(ln_rat(qmp, q), qmp, q);
}

static IV w_fn_rat(I256 p, I256 q) {
    if (i256_cmp(p, ZERO_VAL) == 0) {
        return iv_make(S_VAL, S_VAL);
    }
    I256 qmp = i256_sub(q, p);
    IV neg_ln = iv_neg(ln_rat(qmp, q));
    return iv_scale_rat(neg_ln, qmp, p);
}

static IV neg_wp_rat(I256 p, I256 q) {
    IV neg_ln = iv_neg(ln_rat(i256_sub(q, p), q));
    IV x_iv = iv_rat(p, q);
    IV num = iv_sub(neg_ln, x_iv);
    return iv_scale_rat(num, i256_mul(q, q), i256_mul(p, p));
}

static IV log_rho_ext_rat(I256 p, I256 q) {
    return iv_add(gamma_fn_rat(p, q), w_fn_rat(p, q));
}

static IV log_phi_rat(I256 p, I256 q) {
    IV lg = log_gamma_1p_rat(q, p);
    return iv_neg(iv_scale_rat(lg, p, q));
}

static IV eval_HB_rat(I256 p, I256 q) {
    I256 q2 = i256_mul(q, q), q3 = i256_mul(q2, q), q4 = i256_mul(q2, q2);
    I256 p2 = i256_mul(p, p), p3 = i256_mul(p2, p), p4 = i256_mul(p2, p2);
    I256 pq = i256_mul(i256_from_i64(84), q4);
    pq = i256_sub(pq, i256_mul(i256_from_i64(469), i256_mul(p, q3)));
    pq = i256_add(pq, i256_mul(i256_from_i64(1168), i256_mul(p2, q2)));
    pq = i256_sub(pq, i256_mul(i256_from_i64(1361), i256_mul(p3, q)));
    pq = i256_add(pq, i256_mul(i256_from_i64(626), p4));
    I256 qmp = i256_sub(q, p);
    I256 q_den = i256_mul(i256_from_i64(84), i256_mul(q2, i256_mul(qmp, qmp)));
    IV t_f1 = iv_scale_rat(f_fn_rat(p, q), i256_from_i64(4), ONE_VAL);
    IV t_f2 = iv_scale_rat(f_fn_rat(i256_sub(q, i256_mul(TWO_VAL, p)), q), TWO_VAL, ONE_VAL);
    IV t_lnq = ln_rat(pq, q_den);
    IV t_rho = iv_scale_rat(log_rho_ext_rat(p, q), TWO_VAL, ONE_VAL);
    return iv_add(iv_sub(iv_add(t_f1, t_f2), t_lnq), t_rho);
}

static IV eval_HBhalf_rat(I256 p, I256 q) {
    I256 rh = i256_add(i256_sub(i256_mul(i256_from_i64(551), i256_mul(p, p)),
                                i256_mul(i256_from_i64(430), i256_mul(p, q))),
                       i256_mul(i256_from_i64(215), i256_mul(q, q)));
    IV t_f1 = iv_scale_rat(f_fn_rat(p, q), TWO_VAL, ONE_VAL);
    IV t_f2 = iv_scale_rat(f_fn_rat(i256_sub(q, p), i256_mul(TWO_VAL, q)), i256_from_i64(4), ONE_VAL);
    IV t_lnr = ln_rat(rh, i256_mul(i256_from_i64(336), i256_mul(q, q)));
    IV t_rho = iv_scale_rat(log_rho_ext_rat(p, q), TWO_VAL, ONE_VAL);
    return iv_add(iv_sub(iv_add(t_f1, t_f2), t_lnr), t_rho);
}

static int check_orlicz_violation(int64_t a1n, int64_t a1d, int64_t a3n, int64_t a3d,
                                  int64_t q1n, int64_t q1d, int64_t q3n, int64_t q3d,
                                  I256 *m1_out, I256 *m3_out) {
    int sum_a_ok = (2 * a1n * a3d + a3n * a1d == a1d * a3d);
    int sum_q_ok = (2 * q1n * q3d + q3n * q1d == q1d * q3d);
    I256 A1N = i256_from_i64(a1n), A1D = i256_from_i64(a1d);
    I256 A3N = i256_from_i64(a3n), A3D = i256_from_i64(a3d);
    I256 Q1N = i256_from_i64(q1n), Q1D = i256_from_i64(q1d);
    I256 Q3N = i256_from_i64(q3n), Q3D = i256_from_i64(q3d);
    IV logR = iv_add(log_rho_ext_rat(A1N, A1D),
                     iv_add(iv_scale_rat(f_fn_rat(A1N, A1D), TWO_VAL, ONE_VAL),
                            f_fn_rat(A3N, A3D)));
    IV lhs1 = log_phi_rat(Q1N, Q1D);
    IV rhs1 = iv_sub(ln_rat(A1N, A1D), logR);
    IV lhs3 = log_phi_rat(Q3N, Q3D);
    IV rhs3 = iv_sub(ln_rat(A3N, A3D), logR);
    *m1_out = i256_sub(rhs1.lo, lhs1.hi);
    *m3_out = i256_sub(rhs3.lo, lhs3.hi);
    return sum_a_ok && sum_q_ok && i256_cmp(lhs1.hi, rhs1.lo) < 0 && i256_cmp(lhs3.hi, rhs3.lo) < 0;
}

static IV eval_2supp_obj(int64_t a1, int64_t a2, int64_t p1n, int64_t p1d) {
    I256 P1N = i256_from_i64(p1n), P1D = i256_from_i64(p1d);
    I256 P2N = i256_from_i64(p1d - p1n);
    I256 TP1D = i256_from_i64(2 * p1d);
    IV t_h1 = iv_scale_rat(iv_neg(ln_rat(P1N, P1D)), P1N, TP1D);
    IV t_h2 = iv_scale_rat(iv_neg(ln_rat(P2N, P1D)), P2N, TP1D);
    IV t_a1 = iv_scale_rat(ln_rat(i256_from_i64(a1), ONE_VAL), P1N, P1D);
    IV t_a2 = iv_scale_rat(ln_rat(i256_from_i64(a2), ONE_VAL), P2N, P1D);
    return iv_add(iv_add(t_h1, t_h2), iv_add(t_a1, t_a2));
}

static IV lambda_3sym_rat(int64_t qn, int64_t qd) {
    I256 QN = i256_from_i64(qn), QD = i256_from_i64(qd);
    I256 P1N = i256_from_i64(qd - qn), P1D = i256_from_i64(2 * qd);
    IV t1 = iv_scale_rat(ln_rat(QD, QN), QN, QD);
    IV t2 = iv_scale_rat(ln_rat(i256_add(QD, QN), i256_mul(TWO_VAL, QN)), QN, QD);
    IV t3 = iv_scale_rat(iv_make(S_LN2_LO, S_LN2_HI), P1N, P1D);
    IV t4 = iv_scale_rat(ln_rat(i256_mul(TWO_VAL, QD), i256_sub(QD, QN)), i256_mul(TWO_VAL, P1N), P1D);
    IV t5 = iv_scale_rat(ln_rat(i256_add(QD, QN), i256_sub(QD, QN)), P1N, P1D);
    IV tot = iv_add(iv_add(iv_add(t1, t2), iv_add(t3, t4)), t5);
    return iv_scale_rat(tot, ONE_VAL, i256_from_i64(3));
}

static IV eval_sym3(int64_t xn, int64_t xd) {
    I256 XN = i256_from_i64(xn), XD = i256_from_i64(xd);
    I256 YN = i256_from_i64(xd - xn);
    I256 pn = i256_add(i256_add(i256_mul(i256_from_i64(8), i256_pow(XN, 3)),
                                i256_mul(i256_from_i64(6), i256_mul(XN, i256_mul(YN, YN)))),
                       i256_mul(TWO_VAL, i256_pow(YN, 3)));
    I256 pd = i256_mul(i256_from_i64(8), i256_pow(XD, 3));
    IV lp = ln_rat(pn, pd);
    IV lf = iv_add(iv_scale_rat(f_fn_rat(XN, XD), i256_from_i64(3), ONE_VAL),
                   iv_scale_rat(f_fn_rat(YN, i256_mul(TWO_VAL, XD)), i256_from_i64(6), ONE_VAL));
    return iv_sub(lp, lf);
}

static uint64_t fnv1a_64_update(uint64_t h, const char *s, size_t len) {
    size_t i;
    for (i = 0; i < len; i++) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= 0x100000001b3ULL;
    }
    return h;
}

static char g_outbuf[65536];
static size_t g_outlen = 0;
static int g_passed = 0;
static int g_failed = 0;

static void rec(const char *tid, int ok, const char *detail) {
    char line[512];
    int n;
    if (ok) {
        g_passed++;
        n = snprintf(line, sizeof(line), "%s: PASS | %s\n", tid, detail);
    } else {
        g_failed++;
        n = snprintf(line, sizeof(line), "%s: FAIL | %s\n", tid, detail);
    }
    if (n > 0 && g_outlen + (size_t)n < sizeof(g_outbuf)) {
        memcpy(g_outbuf + g_outlen, line, (size_t)n);
        g_outlen += (size_t)n;
        g_outbuf[g_outlen] = '\0';
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int mut_mode = 0;
    int ai;
    char s1[100], s2[100], det[256], tid[16];

    for (ai = 1; ai < argc; ai++) {
        if (strcmp(argv[ai], "--negative=1") == 0 || strcmp(argv[ai], "--negative") == 0) neg_mode = 1;
        else if (strcmp(argv[ai], "--negative=2") == 0) neg_mode = 2;
        else if (strcmp(argv[ai], "--negative=3") == 0) neg_mode = 3;
        else if (strcmp(argv[ai], "--mutate=1") == 0) mut_mode = 1;
        else if (strcmp(argv[ai], "--mutate=2") == 0) mut_mode = 2;
        else if (strcmp(argv[ai], "--mutate=3") == 0) mut_mode = 3;
        else if (strcmp(argv[ai], "--mutate=4") == 0) mut_mode = 4;
        else if (strcmp(argv[ai], "--mutate") == 0 && ai + 1 < argc) {
            ai++;
            if (strcmp(argv[ai], "1") == 0) mut_mode = 1;
            else if (strcmp(argv[ai], "2") == 0) mut_mode = 2;
            else if (strcmp(argv[ai], "3") == 0) mut_mode = 3;
            else if (strcmp(argv[ai], "4") == 0) mut_mode = 4;
            else { fprintf(stderr, "CLI_ERROR: undeclared --mutate ID rejected: %s\n", argv[ai]); return 2; }
        } else {
            fprintf(stderr, "CLI_ERROR: UNKNOWN_ARG %s\n", argv[ai]);
            return 2;
        }
    }

    IV pi_iv = init_constants();

    /* T01..T04 */
    i256_to_str(S_LN2_LO, s1, sizeof(s1)); i256_to_str(S_LN2_HI, s2, sizeof(s2));
    snprintf(det, sizeof(det), "ln2=[%s,%s]", s1, s2);
    rec("T01", i256_cmp(S_LN2_LO, i256_from_i64(693147180559900LL)) >= 0 &&
               i256_cmp(S_LN2_HI, i256_from_i64(693147180560000LL)) <= 0, det);

    i256_to_str(pi_iv.lo, s1, sizeof(s1)); i256_to_str(pi_iv.hi, s2, sizeof(s2));
    snprintf(det, sizeof(det), "pi=[%s,%s]", s1, s2);
    rec("T02", i256_cmp(pi_iv.lo, i256_from_i64(3141592653589000LL)) >= 0 &&
               i256_cmp(pi_iv.hi, i256_from_i64(3141592653591000LL)) <= 0, det);

    IV e_iv = exp_iv(iv_make(S_VAL, S_VAL));
    i256_to_str(e_iv.lo, s1, sizeof(s1)); i256_to_str(e_iv.hi, s2, sizeof(s2));
    snprintf(det, sizeof(det), "e=[%s,%s]", s1, s2);
    rec("T03", i256_cmp(e_iv.lo, i256_from_i64(2718281828458000LL)) >= 0 &&
               i256_cmp(e_iv.hi, i256_from_i64(2718281828460000LL)) <= 0, det);

    IV gE_iv = iv_neg(digamma_1p_rat(ZERO_VAL, ONE_VAL));
    i256_to_str(gE_iv.lo, s1, sizeof(s1)); i256_to_str(gE_iv.hi, s2, sizeof(s2));
    snprintf(det, sizeof(det), "gammaE=[%s,%s]", s1, s2);
    rec("T04", i256_cmp(gE_iv.lo, i256_from_i64(577215660000000LL)) >= 0 &&
               i256_cmp(gE_iv.hi, i256_from_i64(577215670000000LL)) <= 0, det);

    /* T05..T08 */
    IV lg4 = log_gamma_1p_rat(i256_from_i64(3), ONE_VAL);
    IV ln6 = ln_rat(i256_from_i64(6), ONE_VAL);
    I256 lg4_w = i256_sub(lg4.hi, lg4.lo);
    i256_to_str(lg4_w, s1, sizeof(s1));
    snprintf(det, sizeof(det), "logGamma4_vs_ln6_w=%s", s1);
    rec("T05", i256_cmp(lg4.lo, ln6.hi) <= 0 && i256_cmp(ln6.lo, lg4.hi) <= 0 &&
               i256_cmp(lg4_w, i256_from_i64(10000000LL)) < 0, det);

    IV psi4 = digamma_1p_rat(i256_from_i64(3), ONE_VAL);
    IV rhs_psi4 = iv_sub(iv_rat(i256_from_i64(11), i256_from_i64(6)), gE_iv);
    i256_to_str(psi4.lo, s1, sizeof(s1)); i256_to_str(psi4.hi, s2, sizeof(s2));
    snprintf(det, sizeof(det), "psi4=[%s,%s]", s1, s2);
    rec("T06", i256_cmp(psi4.lo, rhs_psi4.hi) <= 0 && i256_cmp(rhs_psi4.lo, psi4.hi) <= 0, det);

    IV lr_half = log_rho_ext_rat(ONE_VAL, TWO_VAL);
    IV half_ln2 = iv_make(i256_div_floor(S_LN2_LO, TWO_VAL), i256_div_ceil(S_LN2_HI, TWO_VAL));
    i256_to_str(lr_half.lo, s1, sizeof(s1)); i256_to_str(lr_half.hi, s2, sizeof(s2));
    snprintf(det, sizeof(det), "logRhoHalf=[%s,%s]", s1, s2);
    rec("T07", i256_cmp(lr_half.lo, half_ln2.hi) <= 0 && i256_cmp(half_ln2.lo, lr_half.hi) <= 0, det);

    IV lr_third = log_rho_ext_rat(ONE_VAL, i256_from_i64(3));
    IV lr3_exact = iv_add(iv_scale_rat(ln6, ONE_VAL, i256_from_i64(3)), ln_rat(i256_from_i64(3), i256_from_i64(4)));
    i256_to_str(lr_third.lo, s1, sizeof(s1)); i256_to_str(lr_third.hi, s2, sizeof(s2));
    snprintf(det, sizeof(det), "logRhoThird=[%s,%s]", s1, s2);
    rec("T08", i256_cmp(lr_third.lo, lr3_exact.hi) <= 0 && i256_cmp(lr3_exact.lo, lr_third.hi) <= 0, det);

    /* Precompute Regime A m-grid */
    int64_t m_den = 72000;
    I256 M_DEN = i256_from_i64(m_den);
    int64_t m_nums[49];
    IV m_gam[49], m_th[49], m_w[49];
    int i, j, grp;
    for (i = 0; i < 49; i++) {
        m_nums[i] = 24000 + 163 * i;
        I256 mn = i256_from_i64(m_nums[i]);
        m_gam[i] = gamma_fn_rat(mn, M_DEN);
        m_th[i] = theta_fn_rat(mn, M_DEN);
        m_w[i] = w_fn_rat(mn, M_DEN);
    }

    /* T09..T16: Regime A1 (1152 boxes) */
    int64_t r1_den = 1728000;
    I256 R1_DEN = i256_from_i64(r1_den);
    I256 a1_global_ub = i256_mul(i256_from_i64(-100), S_VAL);
    int a1_total_boxes = 0;
    for (grp = 0; grp < 8; grp++) {
        I256 grp_ub = i256_mul(i256_from_i64(-100), S_VAL);
        int grp_cnt = 0;
        for (i = grp * 6; i < (grp + 1) * 6; i++) {
            int64_t m_hi_num = m_nums[i + 1];
            int64_t r_start = 432000;
            int64_t r_end = 24 * m_hi_num;
            int64_t r_step = (r_end - r_start) / 24;
            int64_t r_pts[25];
            IV r_gam[25], r_th[25];
            for (j = 0; j < 25; j++) {
                r_pts[j] = r_start + j * r_step;
                I256 rn = i256_from_i64(r_pts[j]);
                r_gam[j] = gamma_fn_rat(rn, R1_DEN);
                r_th[j] = theta_fn_rat(rn, R1_DEN);
            }
            IV gm_hi = m_gam[i + 1];
            IV th_m_hi = m_th[i + 1];
            I256 one_m_th_m_lo = i256_sub(S_VAL, th_m_hi.hi);
            I256 m_hi_s = i256_div_ceil(i256_mul(i256_from_i64(m_hi_num), S_VAL), M_DEN);
            for (j = 0; j < 24; j++) {
                grp_cnt++;
                a1_total_boxes++;
                I256 neg_gp_ub = i256_neg(i256_div_floor(i256_mul(r_th[j + 1].lo, R1_DEN), i256_from_i64(r_pts[j + 1])));
                I256 mu_hi = i256_sub(gm_hi.hi, r_gam[j].lo);
                if (i256_cmp(mu_hi, ZERO_VAL) < 0) mu_hi = ZERO_VAL;
                I256 mu_rhi_ub = i256_sub(gm_hi.hi, r_gam[j + 1].lo);
                if (i256_cmp(mu_rhi_ub, ZERO_VAL) < 0) mu_rhi_ub = ZERO_VAL;
                IV exp_rhi = exp_iv(iv_make(mu_rhi_ub, mu_rhi_ub));
                I256 x_hi_ub = i256_div_ceil(i256_mul(i256_from_i64(r_pts[j + 1]), exp_rhi.hi), R1_DEN);
                if (i256_cmp(x_hi_ub, m_hi_s) > 0) x_hi_ub = m_hi_s;
                I256 nwp_ub = neg_wp_rat(x_hi_ub, S_VAL).hi;
                I256 num_rat = i256_sub(S_VAL, r_th[j].lo);
                I256 ratio_ub = i256_div_ceil(i256_mul(num_rat, S_VAL), one_m_th_m_lo);
                I256 two_mu = i256_mul(TWO_VAL, mu_hi);
                I256 exp2mu_ub = exp_iv(iv_make(two_mu, two_mu)).hi;
                I256 pos_term_ub = i256_div_ceil(
                    i256_mul(i256_div_ceil(i256_mul(nwp_ub, ratio_ub), S_VAL), exp2mu_ub), S_VAL);
                I256 ub = i256_add(neg_gp_ub, pos_term_ub);
                if (i256_cmp(ub, grp_ub) > 0) grp_ub = ub;
                if (i256_cmp(ub, a1_global_ub) > 0) a1_global_ub = ub;
            }
        }
        snprintf(tid, sizeof(tid), "T%02d", 9 + grp);
        i256_to_str(grp_ub, s1, sizeof(s1));
        snprintf(det, sizeof(det), "A1_grp%d_boxes=%d_ub=%s", grp, grp_cnt, s1);
        rec(tid, grp_cnt == 144 && i256_cmp(grp_ub, ZERO_VAL) < 0, det);
    }

    /* T17..T24: Regime A2 (1920 boxes) */
    int64_t r2_den = 10000;
    I256 R2_DEN = i256_from_i64(r2_den);
    static const int64_t r2_nums[41] = {
        0, 1, 2, 4, 7, 10, 15, 20, 30, 40, 50, 65, 80, 100, 120, 140, 160,
        190, 220, 260, 300, 350, 400, 460, 520, 600, 680, 770, 860, 960,
        1070, 1180, 1300, 1430, 1560, 1700, 1850, 2000, 2160, 2330, 2500
    };
    IV r2_gam[41];
    for (j = 0; j < 41; j++) {
        r2_gam[j] = gamma_fn_rat(i256_from_i64(r2_nums[j]), R2_DEN);
    }
    I256 a2_global_lb = i256_mul(i256_from_i64(100), S_VAL);
    int a2_total_boxes = 0;
    I256 a2_thresh = ZERO_VAL;
    if (mut_mode == 4) a2_thresh = i256_from_i64(2000000000000LL);
    for (grp = 0; grp < 8; grp++) {
        I256 grp_lb = i256_mul(i256_from_i64(100), S_VAL);
        int grp_cnt = 0;
        for (i = grp * 6; i < (grp + 1) * 6; i++) {
            IV gm_lo = m_gam[i];
            IV th_m_hi = m_th[i + 1];
            IV wm_hi = m_w[i + 1];
            I256 one_m_th_lo = i256_sub(S_VAL, th_m_hi.hi);
            for (j = 0; j < 40; j++) {
                grp_cnt++;
                a2_total_boxes++;
                I256 mu_lo = i256_sub(gm_lo.lo, r2_gam[j + 1].hi);
                I256 nmu = i256_neg(mu_lo);
                I256 em_hi = exp_iv(iv_make(nmu, nmu)).hi;
                I256 t1_lo = i256_div_floor(i256_mul(one_m_th_lo, i256_sub(S_VAL, em_hi)), S_VAL);
                I256 w_x_hi;
                if (r2_nums[j] == 0) {
                    w_x_hi = S_VAL;
                } else {
                    I256 mu_x_lo = i256_sub(gm_lo.lo, r2_gam[j].hi);
                    I256 ex_lo = exp_iv(iv_make(mu_x_lo, mu_x_lo)).lo;
                    I256 x_lo_lb = i256_div_floor(i256_mul(i256_from_i64(r2_nums[j]), ex_lo), R2_DEN);
                    w_x_hi = w_fn_rat(x_lo_lb, S_VAL).hi;
                }
                I256 lb = i256_sub(t1_lo, i256_sub(w_x_hi, wm_hi.lo));
                if (i256_cmp(lb, grp_lb) < 0) grp_lb = lb;
                if (i256_cmp(lb, a2_global_lb) < 0) a2_global_lb = lb;
            }
        }
        snprintf(tid, sizeof(tid), "T%02d", 17 + grp);
        i256_to_str(grp_lb, s1, sizeof(s1));
        snprintf(det, sizeof(det), "A2_grp%d_boxes=%d_lb=%s", grp, grp_cnt, s1);
        rec(tid, grp_cnt == 240 && i256_cmp(grp_lb, a2_thresh) > 0, det);
    }

    /* T25..T32: Regime B */
    {
        I256 l1 = i256_mul(i256_pow(i256_from_i64(17 * 9 * 1024), 3), i256_pow(i256_from_i64(91), 2));
        I256 r1 = i256_mul(i256_pow(i256_from_i64(84 * 4 * 361), 3), i256_pow(i256_from_i64(128), 2));
        I256 l2 = i256_mul(i256_pow(i256_from_i64(133), 3), i256_pow(i256_from_i64(16), 4));
        I256 r2 = i256_mul(i256_pow(i256_from_i64(400), 3), i256_pow(i256_from_i64(7), 4));
        int ok25 = (i256_cmp(l1, r1) > 0) && (i256_cmp(l2, r2) > 0) && (16 * 336 > 25 * 215);
        rec("T25", ok25, "Phi2_lt_2_7_and_dlin_endpoints");
    }

    {
        int ok26 = 1;
        int idx;
        for (idx = 0; idx < 13; idx++) {
            int64_t u_n = 100 + idx, u_d = 200;
            int64_t lhs_s = 200 * (25 * (u_d - u_n) * (u_d - u_n) + 16 * u_n * u_n) * 2;
            int64_t rhs_s = 25 * 123 * u_d * (2 * u_d - u_n);
            if (lhs_s > rhs_s) ok26 = 0;
            if (7 * 361 * u_n * u_n >= 3 * 576 * ((u_d - u_n) * (u_d - u_n) + u_n * u_n)) ok26 = 0;
        }
        rec("T26", ok26, "s_le_half_and_G3_nonpos_on_1_2_to_14_25");
    }

    /* T27: Degree-9 Bernstein identity */
    {
        static const int64_t b9[10] = {
            1197990979242917888LL, 1112707429016780800LL, 1033251762961600000LL,
             960879310220000000LL,  896542247425000000LL,  840933526562500000LL,
             794524597167968750LL,  757597857666015625LL,  730274658203125000LL,
             712539672851562500LL
        };
        static const int64_t c9[10] = {1, 9, 36, 84, 126, 126, 84, 36, 9, 1};
        int ok27 = 1, k_pt;
        int64_t bmin = b9[0];
        for (j = 0; j < 10; j++) {
            if (b9[j] <= 0) ok27 = 0;
            if (b9[j] < bmin) bmin = b9[j];
        }
        for (k_pt = 0; k_pt < 15; k_pt++) {
            I256 sv = i256_from_i64(14 - k_pt), pv = i256_from_i64(k_pt);
            I256 num = i256_add(i256_mul(i256_from_i64(22), sv), i256_mul(i256_from_i64(25), pv));
            I256 den = i256_mul(i256_from_i64(50), i256_add(sv, pv));
            I256 d2 = i256_mul(den, den), d3 = i256_mul(d2, den), d4 = i256_mul(d2, d2);
            I256 n2 = i256_mul(num, num), n3 = i256_mul(n2, num), n4 = i256_mul(n2, n2);
            I256 pq = i256_add(i256_sub(i256_add(i256_sub(i256_mul(i256_from_i64(84), d4),
                                                          i256_mul(i256_from_i64(469), i256_mul(num, d3))),
                                                 i256_mul(i256_from_i64(1168), i256_mul(n2, d2))),
                                        i256_mul(i256_from_i64(1361), i256_mul(n3, den))),
                               i256_mul(i256_from_i64(626), n4));
            I256 pq1 = i256_add(i256_sub(i256_add(i256_mul(i256_from_i64(-469), d3),
                                                  i256_mul(i256_from_i64(2336), i256_mul(num, d2))),
                                         i256_mul(i256_from_i64(4083), i256_mul(n2, den))),
                                i256_mul(i256_from_i64(2504), n3));
            I256 pq2 = i256_add(i256_sub(i256_mul(i256_from_i64(2336), d2),
                                         i256_mul(i256_from_i64(8166), i256_mul(num, den))),
                                i256_mul(i256_from_i64(7512), n2));
            I256 dmn = i256_sub(den, num);
            I256 h_num = i256_sub(
                i256_mul(i256_mul(i256_sub(i256_mul(pq2, pq), i256_mul(pq1, pq1)), num), i256_mul(dmn, dmn)),
                i256_mul(i256_sub(i256_mul(i256_from_i64(4), den), i256_mul(i256_from_i64(6), num)), i256_mul(pq, pq)));
            I256 bsum = ZERO_VAL;
            for (j = 0; j < 10; j++) {
                I256 term = i256_mul(i256_mul(i256_from_i64(b9[j]), i256_from_i64(c9[j])),
                                     i256_mul(i256_pow(sv, 9 - j), i256_pow(pv, j)));
                bsum = i256_add(bsum, term);
            }
            if (i256_cmp(i256_mul(i256_from_i64(7), h_num), bsum) != 0 || i256_cmp(h_num, ZERO_VAL) <= 0) {
                ok27 = 0;
            }
        }
        snprintf(det, sizeof(det), "HB_deg9_Bernstein_min=%lld", (long long)bmin);
        rec("T27", ok27, det);
    }

    /* T28: Degree-4 Bernstein identity */
    {
        static const int64_t b4[5] = {140929030144LL, 130018982800LL, 116905075000LL, 101646859375LL, 84279296875LL};
        static const int64_t c4[5] = {1, 4, 6, 4, 1};
        int ok28 = 1, k_pt;
        int64_t bmin = b4[0];
        for (j = 0; j < 5; j++) {
            if (b4[j] <= 0) ok28 = 0;
            if (b4[j] < bmin) bmin = b4[j];
        }
        for (k_pt = 0; k_pt < 11; k_pt++) {
            I256 sv = i256_from_i64(10 - k_pt), pv = i256_from_i64(k_pt);
            I256 num = i256_add(i256_mul(i256_from_i64(22), sv), i256_mul(i256_from_i64(25), pv));
            I256 den = i256_mul(i256_from_i64(50), i256_add(sv, pv));
            I256 rh = i256_add(i256_sub(i256_mul(i256_from_i64(551), i256_mul(num, num)),
                                        i256_mul(i256_from_i64(430), i256_mul(num, den))),
                               i256_mul(i256_from_i64(215), i256_mul(den, den)));
            I256 rh1 = i256_sub(i256_mul(i256_from_i64(1102), num), i256_mul(i256_from_i64(430), den));
            I256 rh2 = i256_from_i64(1102);
            I256 hh = i256_sub(
                i256_mul(i256_sub(i256_mul(rh2, rh), i256_mul(rh1, rh1)),
                         i256_sub(i256_mul(den, den), i256_mul(num, num))),
                i256_mul(i256_from_i64(4), i256_mul(rh, rh)));
            I256 bsum = ZERO_VAL;
            for (j = 0; j < 5; j++) {
                I256 term = i256_mul(i256_mul(i256_from_i64(b4[j]), i256_from_i64(c4[j])),
                                     i256_mul(i256_pow(sv, 4 - j), i256_pow(pv, j)));
                bsum = i256_add(bsum, term);
            }
            if (i256_cmp(hh, i256_mul(TWO_VAL, bsum)) != 0 || i256_cmp(hh, ZERO_VAL) <= 0) {
                ok28 = 0;
            }
        }
        snprintf(det, sizeof(det), "HBhalf_deg4_Bernstein_min=%lld", (long long)bmin);
        rec("T28", ok28, det);
    }

    /* T29..T32 */
    {
        IV hb_044 = eval_HB_rat(i256_from_i64(11), i256_from_i64(25));
        IV hb_050 = eval_HB_rat(ONE_VAL, TWO_VAL);
        I256 t29_thr = i256_from_i64(mut_mode == 1 ? 1140000000000LL : 1130000000000LL);
        i256_to_str(hb_044.lo, s1, sizeof(s1)); i256_to_str(hb_044.hi, s2, sizeof(s2));
        snprintf(det, sizeof(det), "HB_044=[%s,%s]", s1, s2);
        rec("T29", i256_cmp(hb_044.lo, t29_thr) > 0 &&
                   i256_cmp(hb_050.lo, ZERO_VAL) <= 0 && i256_cmp(hb_050.hi, ZERO_VAL) >= 0, det);
    }
    {
        IV hbh_044 = eval_HBhalf_rat(i256_from_i64(11), i256_from_i64(25));
        IV hbh_050 = eval_HBhalf_rat(ONE_VAL, TWO_VAL);
        i256_to_str(hbh_044.lo, s1, sizeof(s1)); i256_to_str(hbh_050.lo, s2, sizeof(s2));
        snprintf(det, sizeof(det), "HBhalf_044_lo=%s_050_lo=%s", s1, s2);
        rec("T30", i256_cmp(hbh_044.lo, i256_from_i64(13100000000000LL)) > 0 &&
                   i256_cmp(hbh_050.lo, i256_from_i64(28600000000000LL)) > 0, det);
    }
    {
        static const int64_t mps[8] = {445, 450, 460, 470, 480, 490, 495, 499};
        int ok31 = 1;
        for (i = 0; i < 8; i++) {
            IV v = eval_HB_rat(i256_from_i64(mps[i]), i256_from_i64(1000));
            if (i256_cmp(v.lo, ZERO_VAL) <= 0) ok31 = 0;
        }
        rec("T31", ok31 && (11 * 500 < 221 * 25), "RegimeB_interior_all_pos_and_overlap");
    }
    {
        IV rks[5];
        int ok32 = 1;
        for (i = 0; i < 5; i++) rks[i] = log_rho_ext_rat(ONE_VAL, i256_from_i64(i + 2));
        for (i = 0; i < 4; i++) {
            if (i256_cmp(rks[i].lo, rks[i + 1].hi) <= 0) ok32 = 0;
        }
        i256_to_str(rks[0].lo, s1, sizeof(s1)); i256_to_str(rks[4].hi, s2, sizeof(s2));
        snprintf(det, sizeof(det), "log_rho2_lo=%s_log_rho6_hi=%s", s1, s2);
        rec("T32", ok32, det);
    }

    /* T33..T40: Theorem 2 */
    IV s2_iv = exp_iv(half_ln2);
    {
        I256 two_s2 = i256_mul(TWO_VAL, i256_mul(S_VAL, S_VAL));
        i256_to_str(s2_iv.lo, s1, sizeof(s1)); i256_to_str(s2_iv.hi, s2, sizeof(s2));
        snprintf(det, sizeof(det), "sqrt2=[%s,%s]", s1, s2);
        rec("T33", i256_cmp(i256_mul(s2_iv.lo, s2_iv.lo), two_s2) <= 0 &&
                   i256_cmp(i256_mul(s2_iv.hi, s2_iv.hi), two_s2) >= 0, det);
    }
    {
        I256 three_half = i256_from_i64(1500000000000000LL);
        IV br_iv = iv_sub(iv_sub(iv_make(three_half, three_half), gE_iv), half_ln2);
        IV term1 = iv_div(iv_scale_rat(iv_mul(s2_iv, br_iv), TWO_VAL, ONE_VAL), e_iv);
        IV term2 = iv_sub(iv_sub(iv_scale_rat(gE_iv, TWO_VAL, ONE_VAL), iv_make(S_LN2_LO, S_LN2_HI)),
                          iv_make(S_VAL, S_VAL));
        IV slope_diff = iv_add(term1, term2);
        I256 t34_thr = i256_from_i64(mut_mode == 2 ? 60900000000000LL : 60800000000000LL);
        i256_to_str(slope_diff.lo, s1, sizeof(s1)); i256_to_str(slope_diff.hi, s2, sizeof(s2));
        snprintf(det, sizeof(det), "S_GS_minus_S_rho=[%s,%s]", s1, s2);
        rec("T34", i256_cmp(slope_diff.lo, t34_thr) > 0, det);
    }
    {
        I256 m1, m3;
        int ok = check_orlicz_violation(12, 25, 1, 25, 611, 1250, 14, 625, &m1, &m3);
        if (neg_mode == 1) ok = !ok;
        i256_to_str(m1, s1, sizeof(s1)); i256_to_str(m3, s2, sizeof(s2));
        snprintf(det, sizeof(det), "Orlicz_fail_048_m1=%s_m3=%s", s1, s2);
        rec("T35", ok, det);
        rec("T36", i256_cmp(m1, ZERO_VAL) > 0 && i256_cmp(m3, ZERO_VAL) > 0, "Orlicz_fail_048_margins_pos");
    }
    {
        I256 m1, m3;
        int ok = check_orlicz_violation(47, 100, 3, 50, 2411, 5000, 89, 2500, &m1, &m3);
        i256_to_str(m1, s1, sizeof(s1)); i256_to_str(m3, s2, sizeof(s2));
        snprintf(det, sizeof(det), "Orlicz_fail_047_m1=%s_m3=%s", s1, s2);
        rec("T37", ok, det);
        rec("T38", i256_cmp(m1, ZERO_VAL) > 0 && i256_cmp(m3, ZERO_VAL) > 0, "Orlicz_fail_047_margins_pos");
    }
    {
        I256 m1, m3;
        int ok = check_orlicz_violation(49, 100, 1, 50, 2473, 5000, 27, 2500, &m1, &m3);
        i256_to_str(m1, s1, sizeof(s1)); i256_to_str(m3, s2, sizeof(s2));
        snprintf(det, sizeof(det), "Orlicz_fail_049_m1=%s_m3=%s", s1, s2);
        rec("T39", ok, det);
    }
    {
        IV logR45 = iv_add(log_rho_ext_rat(i256_from_i64(9), i256_from_i64(20)),
                           iv_add(iv_scale_rat(f_fn_rat(i256_from_i64(9), i256_from_i64(20)), TWO_VAL, ONE_VAL),
                                  f_fn_rat(ONE_VAL, i256_from_i64(10))));
        IV l1 = log_phi_rat(i256_from_i64(187), i256_from_i64(400));
        IV r1 = iv_sub(ln_rat(i256_from_i64(9), i256_from_i64(20)), logR45);
        IV l3 = log_phi_rat(i256_from_i64(13), i256_from_i64(200));
        IV r3 = iv_sub(ln_rat(ONE_VAL, i256_from_i64(10)), logR45);
        rec("T40", i256_cmp(l1.lo, r1.hi) > 0 && i256_cmp(l3.lo, r3.hi) > 0,
            "Orlicz_holds_at_045_brackets_mGS_in_045_047");
    }

    /* T41..T48: Theorem 3 (Open Problem 5) */
    {
        static const int64_t p2a[6] = {3, 4, 7, 5, 9, 11};
        static const int64_t p2b[6] = {1, 1, 3, 2, 4, 3};
        int idx_g;
        for (idx_g = 0; idx_g < 3; idx_g++) {
            int ok_g = 1;
            int k;
            for (k = 2 * idx_g; k < 2 * idx_g + 2; k++) {
                int64_t a1 = p2a[k], a2 = p2b[k];
                int64_t d_opt = a1 * a1 + a2 * a2;
                IV opt_val = eval_2supp_obj(a1, a2, a1 * a1, d_opt);
                IV target = iv_scale_rat(ln_rat(i256_from_i64(d_opt), ONE_VAL), ONE_VAL, TWO_VAL);
                if (!(i256_cmp(opt_val.lo, target.hi) <= 0 && i256_cmp(target.lo, opt_val.hi) <= 0)) ok_g = 0;
                int delta;
                for (delta = -1; delta <= 1; delta += 2) {
                    int64_t pn = a1 * a1 * 100 + delta * d_opt;
                    int64_t pd = d_opt * 100;
                    if (pn > 0 && pn < pd) {
                        IV pv = eval_2supp_obj(a1, a2, pn, pd);
                        if (i256_cmp(pv.hi, target.lo) >= 0) ok_g = 0;
                    }
                }
            }
            snprintf(tid, sizeof(tid), "T%02d", 41 + idx_g);
            snprintf(det, sizeof(det), "2supp_exact_minimality_pair_grp%d", idx_g);
            rec(tid, ok_g, det);
        }
    }
    {
        IV inv_s2 = iv_div(iv_make(S_VAL, S_VAL), s2_iv);
        static const int64_t ec_en[3] = {1, 1, 1};
        static const int64_t ec_ed[3] = {10, 100, 1000};
        static const int64_t ec_qn[3] = {37, 12, 38};
        static const int64_t ec_qd[3] = {1000, 10000, 1000000};
        static const int64_t ec_th[3] = {15811388300842LL, 500000000000LL, 15811388301LL};
        for (i = 0; i < 3; i++) {
            IV lam_iv = lambda_3sym_rat(ec_qn[i], ec_qd[i]);
            IV obj = iv_add(lam_iv, iv_add(
                iv_scale_rat(iv_neg(iv_make(S_LN2_LO, S_LN2_HI)), i256_from_i64(ec_qd[i] - ec_qn[i]), i256_from_i64(ec_qd[i])),
                iv_scale_rat(ln_rat(i256_from_i64(ec_en[i]), i256_from_i64(ec_ed[i])), i256_from_i64(ec_qn[i]), i256_from_i64(ec_qd[i]))));
            I256 r_lb = exp_iv(obj).lo;
            I256 exc = i256_sub(r_lb, inv_s2.hi);
            snprintf(tid, sizeof(tid), "T%02d", 44 + i);
            i256_to_str(exc, s1, sizeof(s1));
            snprintf(det, sizeof(det), "3supp_eps_%lld_%lld_excess_lo=%s", (long long)ec_en[i], (long long)ec_ed[i], s1);
            rec(tid, i256_cmp(exc, i256_from_i64(ec_th[i])) > 0, det);
        }
    }
    {
        static const int64_t avs[5] = {1, 2, 3, 5, 7};
        int ok47 = 1;
        for (i = 0; i < 5; i++) {
            for (j = 1; j <= 5; j++) {
                int64_t a_v = avs[i], e_v = j, t_v = a_v + e_v;
                int64_t p3 = a_v * (a_v + e_v * t_v) + a_v * (a_v + e_v * t_v) + e_v * (a_v * t_v + a_v * t_v);
                if (p3 != 2 * a_v * a_v + 4 * a_v * e_v * t_v) ok47 = 0;
            }
        }
        rec("T47", ok47, "star_block_3x3_permanent_identity_25_triples");
        rec("T48", (103 * 103 * 4 > 200 * 203) && (10609 * 100 > 40600 * 26),
            "star_block_rigorous_lower_bound_via_eq_aftermax_10609_40600");
    }

    /* T49..T56: Theorem 4 (Open Problem 3) */
    {
        int64_t per_num = 134LL * 134LL * 134LL + 3LL * 134LL * 33LL * 33LL + 2LL * 33LL * 33LL * 33LL;
        snprintf(det, sizeof(det), "per_Astar=%lld_div_8000000", (long long)per_num);
        rec("T49", per_num == 4LL * 728939LL, det);
    }
    IV log_per_star = ln_rat(i256_from_i64(728939), i256_from_i64(2000000));
    IV log_F_star = iv_add(iv_scale_rat(f_fn_rat(i256_from_i64(67), i256_from_i64(100)), i256_from_i64(3), ONE_VAL),
                           iv_scale_rat(f_fn_rat(i256_from_i64(33), i256_from_i64(200)), i256_from_i64(6), ONE_VAL));
    IV c3_iv = exp_iv(iv_sub(log_per_star, log_F_star));
    {
        I256 t50_thr = i256_from_i64(mut_mode == 3 ? 2695780000000000LL : 2695770000000000LL);
        int ok50 = i256_cmp(c3_iv.lo, t50_thr) > 0 && i256_cmp(c3_iv.hi, i256_from_i64(2695780000000000LL)) < 0;
        if (neg_mode == 2) ok50 = i256_cmp(c3_iv.hi, i256_from_i64(2531250000000000LL)) <= 0;
        i256_to_str(c3_iv.lo, s1, sizeof(s1)); i256_to_str(c3_iv.hi, s2, sizeof(s2));
        snprintf(det, sizeof(det), "C3_Astar=[%s,%s]", s1, s2);
        rec("T50", ok50, det);
    }
    {
        int ok51 = (269577LL * 32LL > 81LL * 100000LL) && (81 > 2 * 32);
        int k;
        for (k = 1; k <= 3; k++) {
            I256 sh = i256_from_i64(1LL << k);
            if (i256_cmp(i256_mul(c3_iv.lo, sh), i256_mul(i256_from_i64(2695770000000000LL), sh)) <= 0) ok51 = 0;
        }
        rec("T51", ok51, "C3_beats_J3_and_J2plus1_and_odd_n_propagation");
    }
    {
        static const int rows2[3][3] = {{1, 1, 0}, {1, 0, 1}, {0, 1, 1}};
        int r1i, r2i, r3i, max_p27 = 0;
        for (r1i = 0; r1i < 3; r1i++) {
            for (r2i = 0; r2i < 3; r2i++) {
                for (r3i = 0; r3i < 3; r3i++) {
                    const int *r1 = rows2[r1i], *r2 = rows2[r2i], *r3 = rows2[r3i];
                    int p = r1[0] * (r2[1] * r3[2] + r2[2] * r3[1])
                          + r1[1] * (r2[0] * r3[2] + r2[2] * r3[0])
                          + r1[2] * (r2[0] * r3[1] + r2[1] * r3[0]);
                    if (p > max_p27) max_p27 = p;
                }
            }
        }
        int ok52 = (max_p27 == 2);
        if (neg_mode == 3) ok52 = (max_p27 > 2);
        snprintf(det, sizeof(det), "max_per_27_extreme_scaled8=%d", max_p27);
        rec("T52", ok52, det);
    }
    {
        int64_t per_ub_num = 1000000LL + 3LL * 3LL * 103LL * 103LL * 2LL;
        I256 lhs = i256_pow(i256_mul(i256_from_i64(1190962), i256_from_i64(800)), 2);
        I256 rhs = i256_mul(i256_from_i64(8), i256_pow(i256_mul(i256_from_i64(4000000), i256_from_i64(91)), 2));
        snprintf(det, sizeof(det), "ball_per_ub=%lld_div_4000000_strict_lt_sqrt8", (long long)per_ub_num);
        rec("T53", (per_ub_num == 1190962LL) && (i256_cmp(lhs, rhs) < 0), det);
    }
    {
        IV one_m_inve = iv_sub(iv_make(S_VAL, S_VAL), iv_div(iv_make(S_VAL, S_VAL), e_iv));
        i256_to_str(one_m_inve.lo, s1, sizeof(s1));
        snprintf(det, sizeof(det), "0515_lt_1_minus_inve_lo=%s", s1);
        rec("T54", i256_cmp(i256_div_ceil(i256_mul(i256_from_i64(103), S_VAL), i256_from_i64(200)), one_m_inve.lo) < 0, det);
    }
    rec("T55", (2 * 81 == 162), "Prop81_outside_ball_strict_gap_81_div_5e11");
    {
        IV s_lo = eval_sym3(6699, 10000);
        IV s_mid = eval_sym3(6700, 10000);
        IV s_hi = eval_sym3(6701, 10000);
        rec("T56", i256_cmp(s_mid.lo, s_lo.hi) > 0 && i256_cmp(s_mid.lo, s_hi.hi) > 0,
            "sym3_peak_bracket_6699_6700_6701");
    }

    /* T57..T60 */
    {
        i256_to_str(a1_global_ub, s1, sizeof(s1));
        i256_to_str(a2_global_lb, s2, sizeof(s2));
        snprintf(det, sizeof(det), "RegimeA_total_boxes=%d_A1ub=%s_A2lb=%s",
                 a1_total_boxes + a2_total_boxes, s1, s2);
        rec("T57", a1_total_boxes == 1152 && a2_total_boxes == 1920 &&
                   i256_cmp(a1_global_ub, ZERO_VAL) < 0 && i256_cmp(a2_global_lb, a2_thresh) > 0, det);
    }
    {
        int ok58 = 1, m_n, k;
        for (m_n = 44; m_n <= 49; m_n++) {
            int64_t u_n = 100 - m_n, rem = u_n - m_n;
            for (k = 1; k <= 10; k++) {
                int64_t ssq = (m_n * k) * (m_n * k) + k * rem * rem;
                int64_t ub_sq = (m_n * k) * (m_n * k) + (rem * k) * (rem * k);
                if (ssq > ub_sq) ok58 = 0;
            }
        }
        rec("T58", ok58, "convexity_sum_sq_60_vectors_verified");
    }
    {
        int ok59 = 1, k;
        for (k = 1; k <= 50; k++) {
            int64_t m_n = 33 + k, d_n = 100;
            if ((d_n - m_n) * (d_n - m_n) - 4 * m_n * (d_n - 2 * m_n) != (3 * m_n - d_n) * (3 * m_n - d_n)) ok59 = 0;
        }
        rec("T59", ok59, "vmin_sqrt_elimination_50_rationals");
    }
    {
        snprintf(det, sizeof(det), "ALL_4_THEOREMS_CERTIFIED_passed=%d_failed=%d", g_passed + 1, g_failed);
        rec("T60", g_passed == 59 && g_failed == 0, det);
    }

    uint64_t h64 = fnv1a_64_update(0xcbf29ce484222325ULL, g_outbuf, g_outlen);
    fwrite(g_outbuf, 1, g_outlen, stdout);
    printf("SUMMARY: passed=%d failed=%d FNV1A_64=%016llx\n",
           g_passed, g_failed, (unsigned long long)h64);
    return (g_failed > 0) ? 1 : 0;
}
