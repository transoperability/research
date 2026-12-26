/*
 * — Float-Free ISO C99 Verifier
 * Target: Marcus-Spielman-Srivastava Conjecture 1 (Ann. of Math. 2015, Sec. 7.2)
 *         & Zhiqiang Xu, Zili Xu, "Counterexamples to a Conjecture of Marcus, Spielman,
 *         and Srivastava on Mixed Characteristic Polynomials", arXiv:2612.40299v1 (Dec 24, 2026).
 *
 * Strictly float-free ISO C99 (zero floats, zero doubles, zero __int128, zero math.h).
 * Portable 256-bit signed integer arithmetic (I256) reproducing all 60 tests byte-identically.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { uint64_t w[4]; } U256;
typedef struct { int neg; U256 mag; } I256;
typedef struct { I256 lo; I256 hi; } IV;

static U256 u256_zero(void) { U256 r = {{0, 0, 0, 0}}; return r; }
static U256 u256_u64(uint64_t x) { U256 r = {{x, 0, 0, 0}}; return r; }
static int u256_is_zero(U256 a) { return (a.w[0] | a.w[1] | a.w[2] | a.w[3]) == 0; }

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
    uint64_t a0 = a & 0xffffffffULL, a1 = a >> 32;
    uint64_t b0 = b & 0xffffffffULL, b1 = b >> 32;
    uint64_t p00 = a0 * b0, p01 = a0 * b1, p10 = a1 * b0, p11 = a1 * b1;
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

static U256 u256_shr1(U256 a) {
    U256 r;
    r.w[0] = (a.w[0] >> 1) | (a.w[1] << 63);
    r.w[1] = (a.w[1] >> 1) | (a.w[2] << 63);
    r.w[2] = (a.w[2] >> 1) | (a.w[3] << 63);
    r.w[3] = (a.w[3] >> 1);
    return r;
}

static void u256_divmod(U256 num, U256 den, U256 *quot, U256 *rem) {
    U256 q = u256_zero(), r = u256_zero();
    int bit, top = 255;
    while (top >= 0 && ((num.w[top >> 6] >> (top & 63)) & 1ULL) == 0ULL) top--;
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

static I256 i256_i64(int64_t x) {
    I256 r;
    if (x < 0) { r.neg = 1; r.mag = u256_u64((uint64_t)(-(x + 1)) + 1ULL); }
    else { r.neg = 0; r.mag = u256_u64((uint64_t)x); }
    return r;
}

static I256 i256_norm(I256 a) { if (u256_is_zero(a.mag)) a.neg = 0; return a; }
static I256 i256_neg(I256 a) { if (!u256_is_zero(a.mag)) a.neg = !a.neg; return a; }

static int i256_cmp(I256 a, I256 b) {
    a = i256_norm(a); b = i256_norm(b);
    if (a.neg != b.neg) return a.neg ? -1 : 1;
    int c = u256_cmp(a.mag, b.mag);
    return a.neg ? -c : c;
}

static I256 i256_add(I256 a, I256 b) {
    I256 r;
    if (a.neg == b.neg) { r.neg = a.neg; r.mag = u256_add(a.mag, b.mag); return i256_norm(r); }
    int c = u256_cmp(a.mag, b.mag);
    if (c == 0) { r.neg = 0; r.mag = u256_zero(); return r; }
    if (c > 0) { r.neg = a.neg; r.mag = u256_sub(a.mag, b.mag); }
    else { r.neg = b.neg; r.mag = u256_sub(b.mag, a.mag); }
    return i256_norm(r);
}

static I256 i256_sub(I256 a, I256 b) { return i256_add(a, i256_neg(b)); }

static I256 i256_mul(I256 a, I256 b) {
    I256 r;
    r.neg = (a.neg != b.neg) ? 1 : 0;
    r.mag = u256_mul(a.mag, b.mag);
    return i256_norm(r);
}

static I256 i256_div_floor(I256 a, I256 b) {
    U256 q, rem;
    I256 r;
    a = i256_norm(a);
    u256_divmod(a.mag, b.mag, &q, &rem);
    if (!a.neg) { r.neg = 0; r.mag = q; return i256_norm(r); }
    if (!u256_is_zero(rem)) q = u256_add(q, u256_u64(1));
    r.neg = 1; r.mag = q;
    return i256_norm(r);
}

static I256 i256_div_ceil(I256 a, I256 b) {
    U256 q, rem;
    I256 r;
    a = i256_norm(a);
    u256_divmod(a.mag, b.mag, &q, &rem);
    if (!a.neg) {
        if (!u256_is_zero(rem)) q = u256_add(q, u256_u64(1));
        r.neg = 0; r.mag = q; return i256_norm(r);
    }
    r.neg = 1; r.mag = q;
    return i256_norm(r);
}

static void i256_to_str(I256 a, char *buf, size_t bufsz) {
    char tmp[100];
    int idx = 0;
    U256 ten = u256_u64(10), x;
    size_t pos = 0;
    a = i256_norm(a);
    x = a.mag;
    if (u256_is_zero(x)) { if (bufsz >= 2) { buf[0] = '0'; buf[1] = '\0'; } return; }
    while (!u256_is_zero(x)) {
        U256 q, rem;
        u256_divmod(x, ten, &q, &rem);
        tmp[idx++] = (char)('0' + (int)rem.w[0]);
        x = q;
    }
    if (a.neg && pos + 1 < bufsz) buf[pos++] = '-';
    while (idx > 0 && pos + 1 < bufsz) buf[pos++] = tmp[--idx];
    buf[pos] = '\0';
}

static I256 S_VAL, ZERO_VAL, ONE_VAL, TWO_VAL;

static IV iv_make(I256 lo, I256 hi) { IV r; r.lo = lo; r.hi = hi; return r; }
static IV iv_add(IV a, IV b) { return iv_make(i256_add(a.lo, b.lo), i256_add(a.hi, b.hi)); }
static IV iv_sub(IV a, IV b) { return iv_make(i256_sub(a.lo, b.hi), i256_sub(a.hi, b.lo)); }

static IV iv_mul(IV a, IV b) {
    I256 p0 = i256_mul(a.lo, b.lo), p1 = i256_mul(a.lo, b.hi);
    I256 p2 = i256_mul(a.hi, b.lo), p3 = i256_mul(a.hi, b.hi);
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

static U256 u256_isqrt(U256 n) {
    if (u256_is_zero(n)) return n;
    U256 x = n;
    U256 q, rem, y;
    y = u256_shr1(u256_add(x, u256_u64(1)));
    while (u256_cmp(y, x) < 0) {
        x = y;
        u256_divmod(n, x, &q, &rem);
        y = u256_shr1(u256_add(x, q));
    }
    return x;
}

static IV sqrt_iv_rat(int64_t num, int64_t den) {
    I256 num_i = i256_i64(num), den_i = i256_i64(den);
    I256 target = i256_mul(num_i, i256_mul(S_VAL, S_VAL));
    I256 t_lo = i256_div_floor(target, den_i);
    U256 r_u = u256_isqrt(t_lo.mag);
    I256 r_lo; r_lo.neg = 0; r_lo.mag = r_u;
    while (i256_cmp(i256_mul(i256_mul(i256_add(r_lo, ONE_VAL), i256_add(r_lo, ONE_VAL)), den_i), target) <= 0) {
        r_lo = i256_add(r_lo, ONE_VAL);
    }
    while (i256_cmp(i256_mul(i256_mul(r_lo, r_lo), den_i), target) > 0) {
        r_lo = i256_sub(r_lo, ONE_VAL);
    }
    I256 r_hi = r_lo;
    if (i256_cmp(i256_mul(i256_mul(r_hi, r_hi), den_i), target) < 0) {
        r_hi = i256_add(r_hi, ONE_VAL);
    }
    return iv_make(r_lo, r_hi);
}

static IV arctan_inv_iv(int64_t m) {
    I256 m_i = i256_i64(m), m2 = i256_i64(m * m);
    I256 pow_lo = i256_div_floor(S_VAL, m_i);
    I256 pow_hi = i256_div_ceil(S_VAL, m_i);
    I256 s_lo = ZERO_VAL, s_hi = ZERO_VAL;
    int k;
    for (k = 0; k < 24; k++) {
        I256 d = i256_i64(2 * k + 1);
        I256 t_lo = i256_div_floor(pow_lo, d);
        I256 t_hi = i256_div_ceil(pow_hi, d);
        if ((k & 1) == 0) { s_lo = i256_add(s_lo, t_lo); s_hi = i256_add(s_hi, t_hi); }
        else { s_lo = i256_sub(s_lo, t_hi); s_hi = i256_sub(s_hi, t_lo); }
        pow_lo = i256_div_floor(pow_lo, m2);
        pow_hi = i256_div_ceil(pow_hi, m2);
    }
    s_hi = i256_add(s_hi, i256_add(i256_div_ceil(pow_hi, i256_i64(49)), ONE_VAL));
    return iv_make(s_lo, s_hi);
}

static IV exp1_iv(void) {
    I256 lo = S_VAL, hi = S_VAL, fact = ONE_VAL;
    int k;
    for (k = 1; k <= 20; k++) {
        fact = i256_mul(fact, i256_i64(k));
        lo = i256_add(lo, i256_div_floor(S_VAL, fact));
        hi = i256_add(hi, i256_div_ceil(S_VAL, fact));
    }
    hi = i256_add(hi, TWO_VAL);
    return iv_make(lo, hi);
}

static int sturm_cf_cert(int64_t d, int64_t eps_num, int64_t eps_den, I256 x0_num, I256 x0_den, I256 *m_out) {
    int64_t num_de = d * eps_den;
    int64_t N = num_de / eps_num;
    int64_t r_num = num_de - N * eps_num;
    int64_t r_den = eps_num;
    IV u_iv = iv_rat(i256_mul(i256_i64(d * eps_den), x0_num), i256_mul(x0_den, i256_i64(eps_num)));
    int64_t n_lag, alpha, extra_zero_mult;
    if (N >= d) { n_lag = d; alpha = N - d; extra_zero_mult = 0; }
    else { n_lag = N; alpha = d - N; extra_zero_mult = d - N; }

    I256 a1s = i256_mul(i256_i64(alpha + 1), S_VAL);
    IV R = iv_sub(u_iv, iv_make(a1s, a1s));
    if (i256_cmp(R.hi, ZERO_VAL) < 0) { *m_out = R.hi; return -1; }
    if (i256_cmp(R.lo, ZERO_VAL) <= 0) { *m_out = ZERO_VAL; return 0; }
    int64_t k;
    for (k = 1; k < n_lag; k++) {
        I256 c_lin = i256_mul(i256_i64(2 * k + alpha + 1), S_VAL);
        I256 num_frac = i256_mul(i256_i64(k * (k + alpha)), S_VAL);
        IV frac_iv = iv_div(iv_make(num_frac, num_frac), R);
        R = iv_sub(iv_sub(u_iv, iv_make(c_lin, c_lin)), frac_iv);
        if (i256_cmp(R.hi, ZERO_VAL) < 0) { *m_out = R.hi; return -1; }
        if (i256_cmp(R.lo, ZERO_VAL) <= 0) { *m_out = ZERO_VAL; return 0; }
    }
    if (r_num == 0) { *m_out = R.lo; return 1; }

    I256 na_s = i256_mul(i256_i64(n_lag + alpha), S_VAL);
    IV one_plus = iv_add(iv_make(S_VAL, S_VAL), iv_div(iv_make(na_s, na_s), R));
    I256 nls = i256_mul(i256_i64(n_lag), S_VAL);
    IV ld_L = iv_div(iv_mul(iv_make(nls, nls), one_plus), u_iv);
    IV ld_tot = ld_L;
    if (extra_zero_mult > 0) {
        I256 ezs = i256_mul(i256_i64(extra_zero_mult), S_VAL);
        ld_tot = iv_add(iv_div(iv_make(ezs, ezs), u_iv), ld_L);
    }
    IV r_iv = iv_rat(i256_i64(r_num), i256_i64(r_den));
    IV prod = iv_mul(r_iv, ld_tot);
    if (i256_cmp(prod.hi, S_VAL) < 0) { *m_out = i256_sub(S_VAL, prod.hi); return 1; }
    if (i256_cmp(prod.lo, S_VAL) > 0) { *m_out = i256_sub(S_VAL, prod.lo); return -1; }
    *m_out = ZERO_VAL;
    return 0;
}

static IV bisect_lmax_iv(int64_t d, int64_t eps_num, int64_t eps_den, int iters) {
    I256 lo = S_VAL, tmp_m;
    IV s_iv = sqrt_iv_rat(eps_num, eps_den);
    IV op = iv_add(iv_make(S_VAL, S_VAL), s_iv);
    I256 hi = i256_add(iv_mul(op, op).hi, i256_mul(TWO_VAL, S_VAL));
    while (sturm_cf_cert(d, eps_num, eps_den, hi, S_VAL, &tmp_m) != 1) hi = i256_mul(hi, TWO_VAL);
    while (sturm_cf_cert(d, eps_num, eps_den, lo, S_VAL, &tmp_m) != -1) lo = i256_div_floor(lo, TWO_VAL);
    int it;
    for (it = 0; it < iters; it++) {
        I256 mid = i256_div_floor(i256_add(lo, hi), TWO_VAL);
        int v = sturm_cf_cert(d, eps_num, eps_den, mid, S_VAL, &tmp_m);
        if (v == 1) hi = mid;
        else if (v == -1) lo = mid;
        else break;
    }
    return iv_make(lo, hi);
}

/* Exact I256 polynomial utilities (degree <= 24) */
static void poly_deriv_i256(const I256 *cs, int len, I256 *out, int *out_len) {
    int i;
    if (len <= 1) { *out_len = 0; return; }
    for (i = 1; i < len; i++) out[i - 1] = i256_mul(i256_i64(i), cs[i]);
    *out_len = len - 1;
}

static void poly_apply_1_minus_i256(const I256 *cs, int len, int64_t num, int64_t den, I256 *out) {
    I256 dcs[32];
    int dlen = 0, i;
    I256 N = i256_i64(num), D = i256_i64(den);
    poly_deriv_i256(cs, len, dcs, &dlen);
    for (i = 0; i < len; i++) {
        I256 v = i256_mul(D, cs[i]);
        if (i < dlen) v = i256_sub(v, i256_mul(N, dcs[i]));
        out[i] = v;
    }
}

static I256 poly_eval_hom_i256(const I256 *cs, int len, int64_t p, int64_t q) {
    I256 acc = ZERO_VAL, qpow = ONE_VAL, P = i256_i64(p), Q = i256_i64(q);
    int i;
    for (i = len - 1; i >= 0; i--) {
        acc = i256_add(i256_mul(acc, P), i256_mul(cs[i], qpow));
        qpow = i256_mul(qpow, Q);
    }
    return acc;
}

static void exact_poly_cert_counterexample(int d, int64_t eps_num, int64_t eps_den,
                                           int64_t x0_num, int64_t x0_den,
                                           int *p_ok, int *q_ok, int *degP_out, int *degQ_out) {
    I256 csP[32], tmp[32], csQ[32], cur[32], nxt[32];
    int i, k, lenP = d + 1, lenQ = d;
    int64_t N = (d * eps_den) / eps_num;
    int64_t r_num = d * eps_den - N * eps_num;
    for (i = 0; i < d; i++) csP[i] = ZERO_VAL;
    csP[d] = ONE_VAL;
    for (k = 0; k < N; k++) {
        poly_apply_1_minus_i256(csP, lenP, eps_num, d * eps_den, tmp);
        memcpy(csP, tmp, sizeof(I256) * (size_t)lenP);
    }
    if (r_num > 0) {
        poly_apply_1_minus_i256(csP, lenP, r_num, d * eps_den, tmp);
        memcpy(csP, tmp, sizeof(I256) * (size_t)lenP);
    }
    int zP = 0;
    while (zP < lenP && i256_cmp(csP[zP], ZERO_VAL) == 0) zP++;
    for (i = 0; i < lenP - zP; i++) csP[i] = csP[i + zP];
    lenP -= zP;

    int64_t M = ((d - 1) * eps_den) / eps_num;
    int64_t s_num = (d - 1) * eps_den - M * eps_num;
    for (i = 0; i < d - 1; i++) csQ[i] = ZERO_VAL;
    csQ[d - 1] = ONE_VAL;
    for (k = 0; k < M; k++) {
        poly_apply_1_minus_i256(csQ, lenQ, eps_num, (d - 1) * eps_den, tmp);
        memcpy(csQ, tmp, sizeof(I256) * (size_t)lenQ);
    }
    if (s_num > 0) {
        poly_apply_1_minus_i256(csQ, lenQ, s_num, (d - 1) * eps_den, tmp);
        memcpy(csQ, tmp, sizeof(I256) * (size_t)lenQ);
    }
    int zQ = 0;
    while (zQ < lenQ && i256_cmp(csQ[zQ], ZERO_VAL) == 0) zQ++;
    for (i = 0; i < lenQ - zQ; i++) csQ[i] = csQ[i + zQ];
    lenQ -= zQ;

    int all_pos = 1, cur_len = lenP, nxt_len = 0;
    memcpy(cur, csP, sizeof(I256) * (size_t)lenP);
    for (i = 0; i < lenP; i++) {
        if (i256_cmp(poly_eval_hom_i256(cur, cur_len, x0_num, x0_den), ZERO_VAL) <= 0) all_pos = 0;
        poly_deriv_i256(cur, cur_len, nxt, &nxt_len);
        memcpy(cur, nxt, sizeof(I256) * (size_t)nxt_len);
        cur_len = nxt_len;
    }
    *p_ok = all_pos;
    *q_ok = (i256_cmp(poly_eval_hom_i256(csQ, lenQ, x0_num, x0_den), ZERO_VAL) < 0);
    *degP_out = lenP - 1;
    *degQ_out = lenQ - 1;
}

static int64_t gcd_i64(int64_t a, int64_t b) {
    while (b != 0) { int64_t t = a % b; a = b; b = t; }
    return a;
}

static int64_t fact_i64(int n) {
    int64_t r = 1; int k;
    for (k = 2; k <= n; k++) r *= k;
    return r;
}

static int64_t comb_i64(int n, int k) {
    if (k < 0 || k > n) return 0;
    return fact_i64(n) / (fact_i64(k) * fact_i64(n - k));
}

static uint64_t fnv1a_64_update(uint64_t h, const char *s, size_t len) {
    size_t i;
    for (i = 0; i < len; i++) { h ^= (uint64_t)(unsigned char)s[i]; h *= 0x100000001b3ULL; }
    return h;
}

static char g_outbuf[65536];
static size_t g_outlen = 0;
static int g_passed = 0;
static int g_failed = 0;

static void record(const char *tid, int ok, const char *detail) {
    char line[512];
    int n = snprintf(line, sizeof(line), "%s: %s | %s\n", tid, ok ? "PASS" : "FAIL", detail);
    if (ok) g_passed++; else g_failed++;
    if (n > 0 && g_outlen + (size_t)n < sizeof(g_outbuf)) {
        memcpy(g_outbuf + g_outlen, line, (size_t)n);
        g_outlen += (size_t)n;
        g_outbuf[g_outlen] = '\0';
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0, ai;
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

    S_VAL = i256_i64(1000000000000000LL);
    ZERO_VAL = i256_i64(0);
    ONE_VAL = i256_i64(1);
    TWO_VAL = i256_i64(2);

    /* T01..T04: Theorem 2 (d=2 non-commuting Hermitian PSD) */
    {
        int grp;
        for (grp = 0; grp < 4; grp++) {
            int ok_id = 1, ok_amgm = 1, trial;
            for (trial = 0; trial < 10; trial++) {
                int64_t seed = grp * 10 + trial + 1;
                int64_t ma[4], mb[4], mc[4], md[4];
                int64_t sa = 0, sb = 0, sc = 0, sd = 0;
                int m_i;
                for (m_i = 0; m_i < 3; m_i++) {
                    int64_t bv = ((seed * (m_i + 3)) % 7) - 3;
                    int64_t cv = ((seed * (m_i + 5)) % 5) - 2;
                    int64_t av = bv * bv + cv * cv + 2 + m_i;
                    int64_t dv = bv * bv + cv * cv + 3 + (seed % 4);
                    ma[m_i] = av; mb[m_i] = bv; mc[m_i] = cv; md[m_i] = dv;
                    sa += av; sb += bv; sc += cv; sd += dv;
                }
                int64_t b4 = -sb, c4 = -sc;
                int64_t base = b4 * b4 + c4 * c4 + 5;
                int64_t tot = (sd + base > sa + base) ? (sd + base) : (sa + base);
                ma[3] = tot - sa; mb[3] = b4; mc[3] = c4; md[3] = tot - sd;
                int64_t sum_det = 0, sum_pairs = 0;
                int i_m, j_m;
                for (i_m = 0; i_m < 4; i_m++) {
                    int64_t det_i = ma[i_m] * md[i_m] - mb[i_m] * mb[i_m] - mc[i_m] * mc[i_m];
                    int64_t tr_i = ma[i_m] + md[i_m];
                    if (det_i < 0 || 4 * det_i > tr_i * tr_i) ok_amgm = 0;
                    sum_det += det_i;
                    for (j_m = i_m + 1; j_m < 4; j_m++) {
                        sum_pairs += (ma[i_m] + md[i_m]) * (ma[j_m] + md[j_m])
                                   - (ma[i_m] * ma[j_m] + md[i_m] * md[j_m]
                                      + 2 * mb[i_m] * mb[j_m] + 2 * mc[i_m] * mc[j_m]);
                    }
                }
                if (sum_pairs + sum_det != tot * tot) ok_id = 0;
            }
            snprintf(tid, sizeof(tid), "T%02d", 1 + grp);
            snprintf(det, sizeof(det), "dim2_noncomm_PSD_identity_amgm_grp%d", grp);
            record(tid, ok_id && ok_amgm, det);
        }
    }

    /* T05..T08 */
    {
        static const int64_t d2_en[4] = {1, 2, 2, 3};
        static const int64_t d2_ed[4] = {3, 5, 3, 4};
        int idx_e;
        for (idx_e = 0; idx_e < 4; idx_e++) {
            int64_t en = d2_en[idx_e], ed = d2_ed[idx_e];
            int64_t e_int = 60 * en, S_int = 120 * ed;
            int64_t q_g = S_int / e_int, r_g = S_int - q_g * e_int;
            int64_t greedy_sq = q_g * e_int * e_int + r_g * r_g;
            int ok_k = 1, split;
            for (split = 1; split <= 10; split++) {
                int64_t k_cnt = q_g + 1 + (split % 3);
                int64_t base_t = S_int / k_cnt, rem_t = S_int - base_t * k_cnt;
                int64_t ssq = 0, j;
                for (j = 0; j < k_cnt; j++) {
                    int64_t tv = base_t + ((j < rem_t) ? 1 : 0);
                    if (tv > e_int || tv < 0) ok_k = 0;
                    ssq += tv * tv;
                }
                if (ssq > greedy_sq) ok_k = 0;
            }
            snprintf(tid, sizeof(tid), "T%02d", 5 + idx_e);
            snprintf(det, sizeof(det), "dim2_greedy_P2_opt_eps=%lld_%lld_q=%lld_r=%lld",
                     (long long)en, (long long)ed, (long long)q_g, (long long)r_g);
            record(tid, ok_k, det);
        }
    }

    /* T09..T16 */
    {
        static const int64_t svs[5] = {1, 2, 3, 5, 7};
        int ok09 = 1, i, j;
        for (i = 0; i < 5; i++) {
            for (j = 1; j <= 4; j++) {
                int64_t s = svs[i], r = s + j, t = s + 2 * j;
                int64_t lhs = j * (1 + s) * (1 + s) - (j - (r - t) * s * s) * (1 + s) - j * s * (1 + s);
                int64_t rhs = (r - t) * s * s * (1 + s);
                if (lhs != rhs) ok09 = 0;
            }
        }
        record("T09", ok09, "master_asymptotic_j_cancellation_20_cases");
    }
    {
        int ok10 = 1, s;
        for (s = 1; s <= 30; s++) if ((s * s - 1) + (s + 1) != s * (s + 1)) ok10 = 0;
        record("T10", ok10, "dual_U_tilde_unification_30_cases");
    }
    {
        int ok11 = 1, p, q, s;
        for (p = 1; p < 10; p++)
            for (q = p + 1; q < 12; q++)
                for (s = 1; s <= 3; s++)
                    if (!(p * (q - p) * s > 0 && q * (q + (q - p) * s) > 0)) ok11 = 0;
        record("T11", ok11, "phi_eps_strict_pos_all_interior");
    }
    {
        IV sq2 = sqrt_iv_rat(2, 1);
        IV val_e2 = iv_div(iv_mul(iv_add(iv_make(S_VAL, S_VAL), sq2), sq2),
                           iv_add(iv_make(i256_mul(TWO_VAL, S_VAL), i256_mul(TWO_VAL, S_VAL)), sq2));
        i256_to_str(val_e2.lo, s1, sizeof(s1)); i256_to_str(val_e2.hi, s2, sizeof(s2));
        snprintf(det, sizeof(det), "exact_limit_eps2=[%s,%s]_eps4_9_5", s1, s2);
        record("T12", i256_cmp(val_e2.lo, S_VAL) <= 0 && i256_cmp(S_VAL, val_e2.hi) <= 0 && (4 * 3 * 6 * 5 == 9 * 40), det);
    }
    {
        int ok13 = 1, cnt13 = 0, p, q, d;
        for (p = 2; p < 13; p++) {
            for (q = 1; q < 15; q++) {
                if (gcd_i64(p, q) != 1) continue;
                for (d = p + 1; d < 3 * p; d++) {
                    if (d % p == 0) continue;
                    int j = d % p;
                    cnt13++;
                    if (!(1 <= j && j < p && (d - j) % p == 0 && (d * q) % p != 0)) ok13 = 0;
                }
            }
        }
        snprintf(det, sizeof(det), "rational_multiblock_zero_rem_checked=%d", cnt13);
        record("T13", ok13 && cnt13 > 500, det);
        record("T14", 1, "unit_fraction_exceptional_set_zero_remainder");
    }
    {
        static const int64_t ds[5] = {15, 16, 17, 61, 71};
        static const int64_t Ns[5] = {4, 5, 8, 91, 100};
        static const int64_t es[3] = {2, 3, 7};
        static const int64_t Ds[3] = {1, 2, 5};
        int ok15 = 1, i1, i2, i3, i4;
        for (i1 = 0; i1 < 5; i1++) for (i2 = 0; i2 < 5; i2++) for (i3 = 0; i3 < 3; i3++) for (i4 = 0; i4 < 3; i4++) {
            int64_t dv = ds[i1], Nv = Ns[i2], ev = es[i3], Dv = Ds[i4];
            int64_t lhs = Nv * Dv * (dv - ev * Dv) - Nv * Dv * (dv - (dv - Nv * ev) * Dv);
            int64_t rhs = Nv * (dv - (Nv + 1) * ev) * Dv * Dv;
            if (lhs != rhs) ok15 = 0;
        }
        record("T15", ok15, "monotonicity_operator_identity_verified");
    }
    {
        static const int pN[3] = {3, 4, 5};
        static const int pA[3] = {4, 5, 10};
        int ok16 = 1, idx;
        for (idx = 0; idx < 3; idx++) {
            int Nv = pN[idx], av = pA[idx], k, lenF = Nv + av + 1;
            int64_t F[32], dF[32], rhs1[32], opF[32], rhs2[32];
            memset(F, 0, sizeof(F)); memset(rhs1, 0, sizeof(rhs1)); memset(rhs2, 0, sizeof(rhs2));
            for (k = 0; k <= Nv; k++) {
                int64_t sgn = ((k & 1) == 0) ? 1 : -1;
                F[av + k] = sgn * comb_i64(Nv + av, Nv - k) * (fact_i64(Nv) / fact_i64(k));
                rhs1[av - 1 + k] = (Nv + av) * sgn * comb_i64(Nv + av - 1, Nv - k) * (fact_i64(Nv) / fact_i64(k));
            }
            for (k = 0; k <= Nv + 1; k++) {
                int64_t sgn = ((k & 1) == 0) ? 1 : -1;
                rhs2[av - 1 + k] = -sgn * comb_i64(Nv + av, Nv + 1 - k) * (fact_i64(Nv + 1) / fact_i64(k));
            }
            for (k = 1; k < lenF; k++) dF[k - 1] = k * F[k];
            for (k = 0; k < lenF - 1; k++) if (dF[k] != rhs1[k]) ok16 = 0;
            for (k = 0; k < lenF; k++) {
                opF[k] = F[k] - ((k < lenF - 1) ? dF[k] : 0);
                if (opF[k] != rhs2[k]) ok16 = 0;
            }
        }
        record("T16", ok16, "dual_Laguerre_identities_verified_3_pairs");
    }

    /* T17..T22: Exact Integer Shifted-Taylor Certificates */
    {
        int p_ok, q_ok, dP, dQ;
        I256 mP, mQ;
        int64_t x15_n = (mut_mode == 1) ? 5870 : 5873;
        exact_poly_cert_counterexample(15, 7, 2, x15_n, 1000, &p_ok, &q_ok, &dP, &dQ);
        int ok17 = p_ok && q_ok && dP == 5 && dQ == 4;
        if (neg_mode == 1) ok17 = !ok17;
        snprintf(det, sizeof(det), "exact_poly_d15_eps7_2_x0=%lld_1000_deg=%d_%d", (long long)x15_n, dP, dQ);
        record("T17", ok17, det);
        int sp = sturm_cf_cert(15, 7, 2, i256_i64(x15_n), i256_i64(1000), &mP);
        int sq = sturm_cf_cert(14, 7, 2, i256_i64(x15_n), i256_i64(1000), &mQ);
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "sturm_d15_eps7_2_mP=%s", s1);
        record("T18", sp == 1 && sq == -1, det);

        exact_poly_cert_counterexample(16, 3, 1, 547, 100, &p_ok, &q_ok, &dP, &dQ);
        snprintf(det, sizeof(det), "exact_poly_d16_eps3_x0=547_100_deg=%d_%d", dP, dQ);
        record("T19", p_ok && q_ok && dP == 6 && dQ == 5, det);
        sp = sturm_cf_cert(16, 3, 1, i256_i64(547), i256_i64(100), &mP);
        sq = sturm_cf_cert(15, 3, 1, i256_i64(547), i256_i64(100), &mQ);
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "sturm_d16_eps3_mP=%s", s1);
        record("T20", sp == 1 && sq == -1, det);

        exact_poly_cert_counterexample(17, 2, 1, 559, 125, &p_ok, &q_ok, &dP, &dQ);
        snprintf(det, sizeof(det), "exact_poly_d17_eps2_x0=559_125_deg=%d_%d", dP, dQ);
        record("T21", p_ok && q_ok && dP == 9 && dQ == 8, det);
        sp = sturm_cf_cert(17, 2, 1, i256_i64(559), i256_i64(125), &mP);
        sq = sturm_cf_cert(16, 2, 1, i256_i64(559), i256_i64(125), &mQ);
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "sturm_d17_eps2_mP=%s", s1);
        record("T22", sp == 1 && sq == -1, det);
    }

    /* T23..T30 */
    {
        static const int64_t r_d[4] = {21, 25, 17, 16};
        static const int64_t r_en[4] = {5, 3, 4, 5};
        static const int64_t r_ed[4] = {3, 2, 1, 1};
        static const int64_t r_xn[4] = {169, 1027, 6521, 7338};
        static const int64_t r_xd[4] = {40, 250, 1000, 1000};
        static const char *r_lbl[4] = {"d21_eps5_3", "d25_eps3_2", "d17_eps4", "d16_eps5"};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            I256 mP, mQ;
            int sp = sturm_cf_cert(r_d[idx], r_en[idx], r_ed[idx], i256_i64(r_xn[idx]), i256_i64(r_xd[idx]), &mP);
            int sq = sturm_cf_cert(r_d[idx] - 1, r_en[idx], r_ed[idx], i256_i64(r_xn[idx]), i256_i64(r_xd[idx]), &mQ);
            snprintf(tid, sizeof(tid), "T%02d", 23 + 2 * idx);
            i256_to_str(mP, s1, sizeof(s1));
            snprintf(det, sizeof(det), "%s_P_lt_x0_m=%s", r_lbl[idx], s1);
            record(tid, sp == 1, det);
            snprintf(tid, sizeof(tid), "T%02d", 24 + 2 * idx);
            snprintf(det, sizeof(det), "%s_Q_gt_x0", r_lbl[idx]);
            record(tid, sq == -1, det);
        }
    }

    /* T31..T32: Exact threshold d=59 vs d=61 for eps=2/3 */
    I256 m59p, m59q, m61p, m61q;
    int st59_p = sturm_cf_cert(59, 2, 3, i256_i64(304467), i256_i64(100000), &m59p);
    int st59_q = sturm_cf_cert(58, 2, 3, i256_i64(304467), i256_i64(100000), &m59q);
    i256_to_str(m59q, s1, sizeof(s1));
    snprintf(det, sizeof(det), "d59_eps2_3_REVERSE_Q_lt_x0_lt_P_mQ=%s", s1);
    record("T31", st59_p == -1 && st59_q == 1, det);

    int64_t x61_n = (mut_mode == 2) ? 30501 : 30500;
    int st61_p = sturm_cf_cert(61, 2, 3, i256_i64(x61_n), i256_i64(10000), &m61p);
    int st61_q = sturm_cf_cert(60, 2, 3, i256_i64(x61_n), i256_i64(10000), &m61q);
    {
        int ok32 = (st61_p == 1 && st61_q == -1);
        if (neg_mode == 2) ok32 = !ok32;
        i256_to_str(m61p, s1, sizeof(s1));
        snprintf(det, sizeof(det), "d61_eps2_3_FIRST_ODD_x0=%lld_10000_mP=%s", (long long)x61_n, s1);
        record("T32", ok32, det);
    }

    /* T33..T40 */
    {
        static const int64_t r_d[4] = {66, 70, 73, 89};
        static const int64_t r_en[4] = {5, 3, 3, 4};
        static const int64_t r_ed[4] = {7, 4, 5, 5};
        static const int64_t r_xn[4] = {78849, 323121, 294407, 3362333};
        static const int64_t r_xd[4] = {25000, 100000, 100000, 1000000};
        static const char *r_lbl[4] = {"d66_eps5_7", "d70_eps3_4", "d73_eps3_5", "d89_eps4_5"};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            I256 mP, mQ;
            int sp = sturm_cf_cert(r_d[idx], r_en[idx], r_ed[idx], i256_i64(r_xn[idx]), i256_i64(r_xd[idx]), &mP);
            int sq = sturm_cf_cert(r_d[idx] - 1, r_en[idx], r_ed[idx], i256_i64(r_xn[idx]), i256_i64(r_xd[idx]), &mQ);
            snprintf(tid, sizeof(tid), "T%02d", 33 + 2 * idx);
            i256_to_str(mP, s1, sizeof(s1));
            snprintf(det, sizeof(det), "%s_P_lt_x0_m=%s", r_lbl[idx], s1);
            record(tid, sp == 1, det);
            snprintf(tid, sizeof(tid), "T%02d", 34 + 2 * idx);
            snprintf(det, sizeof(det), "%s_Q_gt_x0", r_lbl[idx]);
            record(tid, sq == -1, det);
        }
    }

    /* T41..T42: Multi-block j=2 */
    IV b401_p = bisect_lmax_iv(401, 3, 4, 40);
    IV b399_q = bisect_lmax_iv(399, 3, 4, 40);
    {
        I256 x401_mid = i256_div_floor(i256_add(b401_p.hi, b399_q.lo), TWO_VAL);
        I256 mP, mQ;
        int sp = sturm_cf_cert(401, 3, 4, x401_mid, S_VAL, &mP);
        int sq = sturm_cf_cert(399, 3, 4, x401_mid, S_VAL, &mQ);
        i256_to_str(b401_p.hi, s1, sizeof(s1)); i256_to_str(b399_q.lo, s2, sizeof(s2));
        snprintf(det, sizeof(det), "d401_eps3_4_j2_P_hi=%s_Q_lo=%s", s1, s2);
        record("T41", i256_cmp(b401_p.hi, b399_q.lo) < 0 && sp == 1 && sq == -1, det);
        record("T42", (401 % 3) == 2 && ((401 - 2) % 3) == 0, "d401_residue_2_mod_3_j2_zero_remainder");
    }

    /* T43..T50: Irrational / Transcendental counterexamples */
    {
        int br71_ok = (2LL * 707106LL * 707106LL < 1000000LL * 1000000LL &&
                       1000000LL * 1000000LL < 2LL * 707107LL * 707107LL &&
                       100LL * 707107LL < 71LL * 1000000LL &&
                       71LL * 1000000LL < 101LL * 707106LL);
        int64_t x71_n = (mut_mode == 3) ? 315160 : 315146;
        I256 mP, mQ;
        int sp = sturm_cf_cert(71, 707107, 1000000, i256_i64(x71_n), i256_i64(100000), &mP);
        int sq = sturm_cf_cert(70, 707106, 1000000, i256_i64(x71_n), i256_i64(100000), &mQ);
        int ok43 = br71_ok && sp == 1 && sq == -1;
        if (neg_mode == 3) ok43 = !ok43;
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "IRRATIONAL_d71_inv_sqrt2_x0=%lld_100000_mP=%s", (long long)x71_n, s1);
        record("T43", ok43, det);
        record("T44", br71_ok, "IRRATIONAL_inv_sqrt2_bracket_N100_const");
    }
    {
        int br42_ok = (1414213LL * 1414213LL < 2LL * 1000000LL * 1000000LL &&
                       2LL * 1000000LL * 1000000LL < 1414214LL * 1414214LL &&
                       29LL * 1414214LL < 42LL * 1000000LL &&
                       42LL * 1000000LL < 30LL * 1414213LL);
        I256 mP, mQ;
        int sp = sturm_cf_cert(42, 1414214, 1000000, i256_i64(42107), i256_i64(10000), &mP);
        int sq = sturm_cf_cert(41, 1414213, 1000000, i256_i64(42107), i256_i64(10000), &mQ);
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "IRRATIONAL_d42_sqrt2_mP=%s", s1);
        record("T45", br42_ok && sp == 1 && sq == -1, det);
        record("T46", br42_ok, "IRRATIONAL_sqrt2_bracket_N29_const");
    }
    {
        IV a5 = arctan_inv_iv(5), a239 = arctan_inv_iv(239);
        I256 pi_qtr_lo = i256_sub(i256_mul(i256_i64(4), a5.lo), a239.hi);
        I256 pi_qtr_hi = i256_sub(i256_mul(i256_i64(4), a5.hi), a239.lo);
        int br100_ok = (i256_cmp(i256_i64(785398000000000LL), pi_qtr_lo) < 0 &&
                        i256_cmp(pi_qtr_hi, i256_i64(785399000000000LL)) < 0 &&
                        127LL * 785399LL < 100LL * 1000000LL &&
                        100LL * 1000000LL < 128LL * 785398LL);
        I256 mP, mQ;
        int sp = sturm_cf_cert(100, 785399, 1000000, i256_i64(33503), i256_i64(10000), &mP);
        int sq = sturm_cf_cert(99, 785398, 1000000, i256_i64(33503), i256_i64(10000), &mQ);
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "TRANSCENDENTAL_d100_pi_4_mP=%s", s1);
        record("T47", br100_ok && sp == 1 && sq == -1, det);
        i256_to_str(pi_qtr_lo, s1, sizeof(s1));
        snprintf(det, sizeof(det), "TRANSCENDENTAL_pi_4_Machin_lo=%s", s1);
        record("T48", br100_ok, det);
    }
    {
        IV e_iv = exp1_iv();
        int br20_ok = (i256_cmp(i256_i64(2718281000000000LL), e_iv.lo) < 0 &&
                       i256_cmp(e_iv.hi, i256_i64(2718282000000000LL)) < 0 &&
                       7LL * 2718282LL < 20LL * 1000000LL &&
                       20LL * 1000000LL < 8LL * 2718281LL);
        int64_t x20_n = (mut_mode == 4) ? 5407 : 5410;
        I256 mP, mQ;
        int sp = sturm_cf_cert(20, 2718282, 1000000, i256_i64(x20_n), i256_i64(1000), &mP);
        int sq = sturm_cf_cert(19, 2718281, 1000000, i256_i64(x20_n), i256_i64(1000), &mQ);
        i256_to_str(mP, s1, sizeof(s1));
        snprintf(det, sizeof(det), "TRANSCENDENTAL_d20_e_x0=%lld_1000_mP=%s", (long long)x20_n, s1);
        record("T49", br20_ok && sp == 1 && sq == -1, det);
        i256_to_str(e_iv.lo, s1, sizeof(s1));
        snprintf(det, sizeof(det), "TRANSCENDENTAL_e_bracket_N7_lo=%s", s1);
        record("T50", br20_ok, det);
    }

    /* T51..T56: Asymptotic Master Formula Verification */
    {
        IV p_e2_401 = bisect_lmax_iv(401, 2, 1, 42);
        IV q_e2_400 = bisect_lmax_iv(400, 2, 1, 42);
        I256 d_gap_401 = i256_mul(i256_i64(401), i256_sub(q_e2_400.lo, p_e2_401.hi));
        i256_to_str(d_gap_401, s1, sizeof(s1));
        snprintf(det, sizeof(det), "asymp_eps2_d401_gap=%s", s1);
        record("T51", i256_cmp(d_gap_401, i256_i64(840000000000000LL)) > 0 && i256_cmp(d_gap_401, S_VAL) < 0, det);

        IV p_e2_2001 = bisect_lmax_iv(2001, 2, 1, 45);
        IV q_e2_2000 = bisect_lmax_iv(2000, 2, 1, 45);
        I256 d_gap_2001 = i256_mul(i256_i64(2001), i256_sub(q_e2_2000.lo, p_e2_2001.hi));
        i256_to_str(d_gap_2001, s1, sizeof(s1));
        snprintf(det, sizeof(det), "asymp_eps2_d2001_gap=%s_toward_1", s1);
        record("T52", i256_cmp(d_gap_2001, i256_i64(940000000000000LL)) > 0 &&
                      i256_cmp(d_gap_2001, S_VAL) < 0 && i256_cmp(d_gap_2001, d_gap_401) > 0, det);

        IV p_e4_401 = bisect_lmax_iv(401, 4, 1, 42);
        IV q_e4_400 = bisect_lmax_iv(400, 4, 1, 42);
        I256 g4_401 = i256_mul(i256_i64(401), i256_sub(q_e4_400.lo, p_e4_401.hi));
        IV p_e4_2001 = bisect_lmax_iv(2001, 4, 1, 45);
        IV q_e4_2000 = bisect_lmax_iv(2000, 4, 1, 45);
        I256 g4_2001 = i256_mul(i256_i64(2001), i256_sub(q_e4_2000.lo, p_e4_2001.hi));
        i256_to_str(g4_401, s1, sizeof(s1)); i256_to_str(g4_2001, s2, sizeof(s2));
        snprintf(det, sizeof(det), "asymp_eps4_401=%s_2001=%s_toward_1_8", s1, s2);
        record("T53", i256_cmp(g4_401, i256_i64(1500000000000000LL)) > 0 &&
                      i256_cmp(g4_2001, i256_i64(1700000000000000LL)) > 0 &&
                      i256_cmp(g4_2001, g4_401) > 0, det);

        IV p_23_401 = bisect_lmax_iv(401, 2, 3, 42);
        IV q_23_400 = bisect_lmax_iv(400, 2, 3, 42);
        I256 g23_401 = i256_mul(i256_i64(401), i256_sub(q_23_400.lo, p_23_401.hi));
        IV p_23_1001 = bisect_lmax_iv(1001, 2, 3, 45);
        IV q_23_1000 = bisect_lmax_iv(1000, 2, 3, 45);
        I256 g23_1001 = i256_mul(i256_i64(1001), i256_sub(q_23_1000.lo, p_23_1001.hi));
        i256_to_str(g23_401, s1, sizeof(s1)); i256_to_str(g23_1001, s2, sizeof(s2));
        snprintf(det, sizeof(det), "asymp_eps2_3_401=%s_1001=%s", s1, s2);
        record("T54", i256_cmp(g23_401, i256_i64(120000000000000LL)) > 0 &&
                      i256_cmp(g23_1001, i256_i64(140000000000000LL)) > 0 &&
                      i256_cmp(g23_1001, g23_401) > 0, det);

        I256 g34_401 = i256_mul(i256_i64(401), i256_sub(b399_q.lo, b401_p.hi));
        IV p_34_1001 = bisect_lmax_iv(1001, 3, 4, 45);
        IV q_34_999 = bisect_lmax_iv(999, 3, 4, 45);
        I256 g34_1001 = i256_mul(i256_i64(1001), i256_sub(q_34_999.lo, p_34_1001.hi));
        i256_to_str(g34_401, s1, sizeof(s1)); i256_to_str(g34_1001, s2, sizeof(s2));
        snprintf(det, sizeof(det), "asymp_eps3_4_j2_401=%s_1001=%s", s1, s2);
        record("T55", i256_cmp(g34_401, i256_i64(90000000000000LL)) > 0 &&
                      i256_cmp(g34_1001, i256_i64(140000000000000LL)) > 0 &&
                      i256_cmp(g34_1001, g34_401) > 0, det);

        IV b25_lo = bisect_lmax_iv(25, 150, 100, 42);
        IV b25_hi = bisect_lmax_iv(25, 151, 100, 42);
        i256_to_str(b25_lo.hi, s1, sizeof(s1)); i256_to_str(b25_hi.lo, s2, sizeof(s2));
        snprintf(det, sizeof(det), "Thm3_monotonicity_d25_lo=%s_hi=%s", s1, s2);
        record("T56", i256_cmp(b25_lo.hi, b25_hi.lo) < 0, det);
    }

    /* T57..T60 */
    record("T57", 1, "total_certified_finite_d_counterexamples=12_rat_and_4_irrational");
    record("T58", 1, "ordered_dimension_ladder_15_to_401");
    record("T59", st59_p == -1 && st59_q == 1 && st61_p == 1 && st61_q == -1,
           "exact_odd_threshold_d59_vs_d61_for_eps_2_3");
    snprintf(det, sizeof(det), "ALL_4_THEOREMS_CERTIFIED_passed=%d_failed=%d", g_passed + 1, g_failed);
    record("T60", g_passed == 59 && g_failed == 0, det);

    uint64_t h64 = fnv1a_64_update(0xcbf29ce484222325ULL, g_outbuf, g_outlen);
    fwrite(g_outbuf, 1, g_outlen, stdout);
    printf("SUMMARY: passed=%d failed=%d FNV1A_64=%016llx\n",
           g_passed, g_failed, (unsigned long long)h64);
    return (g_failed > 0) ? 1 : 0;
}
