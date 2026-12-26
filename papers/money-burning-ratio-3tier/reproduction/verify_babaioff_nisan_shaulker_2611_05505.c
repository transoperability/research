/*
 * Pure-Integer ISO C99 Verifier for Babaioff-Nisan-Shaulker (arXiv:2611.05505v1)
 * Table 1 Open Problem: Independent Bilateral Trade Money-Burning Ratio.
 *
 * Exact arbitrary-precision unsigned integer arithmetic (base 10^9) with
 * zero floating-point types or transcendental math functions anywhere.
 * Produces byte-for-byte identical output and TOTAL_FNV1A_64 digest to Python.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)
#define BU_BASE    UINT32_C(1000000000)
#define BU_LIMBS   16

typedef struct {
    uint32_t d[BU_LIMBS];
    int len;
} BigU;

static void bu_zero(BigU *a) {
    memset(a->d, 0, sizeof(a->d));
    a->len = 0;
}

static void bu_norm(BigU *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
}

static void bu_from_u64(BigU *a, uint64_t v) {
    bu_zero(a);
    while (v > 0) {
        a->d[a->len++] = (uint32_t)(v % BU_BASE);
        v /= BU_BASE;
    }
}

static int bu_cmp(const BigU *a, const BigU *b) {
    if (a->len != b->len) {
        return (a->len < b->len) ? -1 : 1;
    }
    for (int i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) {
            return (a->d[i] < b->d[i]) ? -1 : 1;
        }
    }
    return 0;
}

static void bu_add(BigU *out, const BigU *a, const BigU *b) {
    BigU r;
    bu_zero(&r);
    int n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    for (int i = 0; i < n || carry > 0; i++) {
        uint64_t s = carry;
        if (i < a->len) s += a->d[i];
        if (i < b->len) s += b->d[i];
        r.d[i] = (uint32_t)(s % BU_BASE);
        carry = s / BU_BASE;
        r.len = i + 1;
    }
    bu_norm(&r);
    *out = r;
}

static void bu_sub(BigU *out, const BigU *a, const BigU *b) {
    BigU r;
    bu_zero(&r);
    int64_t borrow = 0;
    for (int i = 0; i < a->len; i++) {
        int64_t diff = (int64_t)a->d[i] - (i < b->len ? (int64_t)b->d[i] : 0) - borrow;
        if (diff < 0) {
            diff += (int64_t)BU_BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        r.d[i] = (uint32_t)diff;
    }
    r.len = a->len;
    bu_norm(&r);
    *out = r;
}

static void bu_mul_u64(BigU *out, const BigU *a, uint64_t m) {
    BigU mb;
    bu_from_u64(&mb, m);
    BigU r;
    bu_zero(&r);
    if (a->len == 0 || mb.len == 0) {
        *out = r;
        return;
    }
    for (int i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        for (int j = 0; j < mb.len || carry > 0; j++) {
            uint64_t cur = (uint64_t)r.d[i + j] + carry;
            if (j < mb.len) {
                cur += (uint64_t)a->d[i] * (uint64_t)mb.d[j];
            }
            r.d[i + j] = (uint32_t)(cur % BU_BASE);
            carry = cur / BU_BASE;
            if (i + j + 1 > r.len) r.len = i + j + 1;
        }
    }
    bu_norm(&r);
    *out = r;
}

static void bu_mul(BigU *out, const BigU *a, const BigU *b) {
    BigU r;
    bu_zero(&r);
    if (a->len == 0 || b->len == 0) {
        *out = r;
        return;
    }
    for (int i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        for (int j = 0; j < b->len || carry > 0; j++) {
            uint64_t cur = (uint64_t)r.d[i + j] + carry;
            if (j < b->len) {
                cur += (uint64_t)a->d[i] * (uint64_t)b->d[j];
            }
            r.d[i + j] = (uint32_t)(cur % BU_BASE);
            carry = cur / BU_BASE;
            if (i + j + 1 > r.len) r.len = i + j + 1;
        }
    }
    bu_norm(&r);
    *out = r;
}

/* Exact quotient q = (num * 1000000) / den via binary search (exact for q < 10^9). */
static uint64_t bu_ratio_1e6(const BigU *num, const BigU *den) {
    BigU scaled;
    bu_mul_u64(&scaled, num, UINT64_C(1000000));
    uint64_t lo = 0;
    uint64_t hi = UINT64_C(10000000);
    while (lo < hi) {
        uint64_t mid = lo + (hi - lo + 1) / 2;
        BigU prod;
        bu_mul_u64(&prod, den, mid);
        if (bu_cmp(&prod, &scaled) <= 0) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    return lo;
}

static uint64_t fnv_u64(uint64_t h, uint64_t v) {
    for (int i = 0; i < 8; i++) {
        h = (h ^ (v & UINT64_C(255))) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static int check_two_by_two_amgm(int neg_mode, int *out_checked, uint64_t *out_max_r, uint64_t *out_digest) {
    int64_t D = 12;
    int checked = 0;
    int64_t max_num = 0;
    int64_t max_den = 1;
    uint64_t digest = FNV_OFFSET;
    for (int64_t p = 1; p < D; p++) {
        for (int64_t q = 1; q < D; q++) {
            for (int64_t b0 = 1; b0 < D - 1; b0++) {
                for (int64_t s1 = b0 + 1; s1 < D; s1++) {
                    int64_t X = p * q * b0 * D;
                    int64_t Y = (D - p) * (D - q) * (D - s1) * D;
                    int64_t Z = ((D - p) * s1 + p * (D - q)) * (D * D);
                    int64_t mn = (X <= Y) ? X : Y;
                    int64_t fb = X + Y + Z;
                    int64_t sbb = fb - mn;
                    if (4 * X * Y > Z * Z) return 0;
                    if (4 * mn > fb) return 0;
                    if (fb * 3 > sbb * 4) return 0;
                    if (fb * max_den > max_num * sbb) {
                        max_num = fb;
                        max_den = sbb;
                    }
                    digest = fnv_u64(digest, ((uint64_t)fb) ^ ((uint64_t)sbb));
                    checked++;
                }
            }
        }
    }
    if (neg_mode == 2) {
        if (max_num * 3 <= max_den * 4) return 0;
    }
    *out_checked = checked;
    *out_max_r = (uint64_t)((max_num * 1000000) / max_den);
    *out_digest = digest;
    return 1;
}

static void eval_3block_point(int64_t b, int64_t s, int64_t t, int64_t s_p, int64_t b_p,
                              int64_t bump_x, int64_t *al, int64_t *ub, int64_t *us) {
    int64_t mx = t + s - 2 * b;
    int64_t nx = (t - b) + bump_x;
    if (s_p <= b && t <= b_p) {
        *al = mx;
        *ub = (t - b) * nx + (b_p - t) * mx;
        *us = (b - s_p) * mx + (s - b) * nx;
    } else if (s_p <= b && b <= b_p && b_p < t) {
        *al = nx;
        *ub = (b_p - b) * nx;
        *us = (b - s_p) * nx;
    } else if (b < s_p && s_p <= s && t <= b_p) {
        *al = nx;
        *ub = (b_p - t) * nx;
        *us = (s - s_p) * nx;
    } else {
        *al = 0;
        *ub = 0;
        *us = 0;
    }
}

typedef struct {
    uint64_t M;
    uint64_t r_m;
    uint64_t rB_m;
    uint64_t rS_m;
} Row2;

static int check_2x2_three_block_sequence(int neg_mode, int *out_pts, Row2 rows[4], uint64_t *out_digest) {
    uint64_t digest = FNV_OFFSET;
    int64_t bump_x = (neg_mode == 1) ? 1 : 0;
    int64_t D_g = 100000000;
    int64_t b_g = 99999;
    int64_t s_g = 100001;
    int64_t t_g = 101001;
    int64_t pts[13] = {0, 50000, b_g - 1, b_g, b_g + 1, s_g - 1, s_g, s_g + 1,
                       t_g - 1, t_g, t_g + 1, 50000000, D_g};
    int wbb_pts = 0;
    for (int i = 0; i < 13; i++) {
        for (int j = 0; j < 13; j++) {
            if (pts[i] <= pts[j]) {
                int64_t al, ub, us;
                eval_3block_point(b_g, s_g, t_g, pts[i], pts[j], bump_x, &al, &ub, &us);
                if (ub + us > (pts[j] - pts[i]) * al) return 0;
                if (pts[i] <= b_g && b_g <= pts[j]) {
                    if (ub + us != (pts[j] - pts[i]) * al) return 0;
                }
                wbb_pts++;
            }
        }
    }
    for (int i = 0; i < 13; i++) {
        for (int j = 0; j < 13; j++) {
            int64_t al, u1, u2;
            eval_3block_point(b_g, s_g, t_g, pts[i], pts[j], 0, &al, &u1, &u2);
            if (i + 1 < 13) {
                int64_t aln;
                eval_3block_point(b_g, s_g, t_g, pts[i + 1], pts[j], 0, &aln, &u1, &u2);
                if (aln > al) return 0;
            }
            if (j + 1 < 13) {
                int64_t aln;
                eval_3block_point(b_g, s_g, t_g, pts[i], pts[j + 1], 0, &aln, &u1, &u2);
                if (aln < al) return 0;
            }
        }
    }
    uint64_t Ms[4] = {10, 100, 1000, 10000};
    for (int k = 0; k < 4; k++) {
        uint64_t M = Ms[k];
        uint64_t D = M * UINT64_C(100000);
        uint64_t b = 99999;
        uint64_t s = 100001;
        uint64_t t = 101001;
        uint64_t nx = t - b;
        uint64_t mx = t + s - 2 * b;
        BigU ES, uB_w, uS_w, TU_w, uB_b, uS_b, TU_b, uB_s, uS_s, TU_s, TU_sbb, tmp, tmp2;
        bu_from_u64(&ES, M); bu_mul_u64(&ES, &ES, s); bu_mul_u64(&ES, &ES, mx);
        /* uB_w = (t-b)*nx + (D-t)*mx + (D-t)*nx */
        bu_from_u64(&uB_w, (t - b) * nx);
        bu_from_u64(&tmp, D - t); bu_mul_u64(&tmp, &tmp, mx); bu_add(&uB_w, &uB_w, &tmp);
        bu_from_u64(&tmp, D - t); bu_mul_u64(&tmp, &tmp, nx); bu_add(&uB_w, &uB_w, &tmp);
        /* uS_w = ES + (M-1)*b*nx + b*mx + (s-b)*nx */
        uS_w = ES;
        bu_from_u64(&tmp, M - 1); bu_mul_u64(&tmp, &tmp, b); bu_mul_u64(&tmp, &tmp, nx); bu_add(&uS_w, &uS_w, &tmp);
        bu_from_u64(&tmp, b * mx + (s - b) * nx); bu_add(&uS_w, &uS_w, &tmp);
        bu_add(&TU_w, &uB_w, &uS_w);

        bu_from_u64(&uB_b, D - b); bu_mul_u64(&uB_b, &uB_b, mx);
        bu_from_u64(&tmp, M); bu_mul_u64(&tmp, &tmp, b); bu_mul_u64(&tmp, &tmp, mx);
        bu_add(&uS_b, &ES, &tmp);
        bu_add(&TU_b, &uB_b, &uS_b);

        bu_from_u64(&uB_s, D - s); bu_mul_u64(&uB_s, &uB_s, 2 * mx);
        bu_from_u64(&tmp, s * mx); bu_add(&uS_s, &ES, &tmp);
        bu_add(&TU_s, &uB_s, &uS_s);

        TU_sbb = (bu_cmp(&TU_b, &TU_s) >= 0) ? TU_b : TU_s;
        uint64_t r_m = bu_ratio_1e6(&TU_w, &TU_sbb);
        bu_mul_u64(&tmp, &uB_w, 2); bu_add(&tmp2, &uB_b, &uB_s);
        uint64_t rB_m = bu_ratio_1e6(&tmp, &tmp2);
        bu_mul_u64(&tmp, &uS_w, 2); bu_add(&tmp2, &uS_b, &uS_s);
        uint64_t rS_m = bu_ratio_1e6(&tmp, &tmp2);

        rows[k].M = M; rows[k].r_m = r_m; rows[k].rB_m = rB_m; rows[k].rS_m = rS_m;
        digest = fnv_u64(digest, r_m);
        digest = fnv_u64(digest, rB_m);
        digest = fnv_u64(digest, rS_m);
    }
    if (rows[2].r_m <= 1330000) return 0;
    *out_pts = wbb_pts;
    *out_digest = digest;
    return 1;
}

static void eval_3tier_point(uint64_t b1, uint64_t s1, uint64_t t1, uint64_t s2, uint64_t t2,
                             uint64_t s_p, uint64_t b_p, BigU *al, BigU *ub, BigU *us) {
    BigU K, kx1, kx2, tmp, tmp2;
    bu_from_u64(&K, t1 - b1); bu_mul_u64(&K, &K, t2 - s1);
    bu_from_u64(&kx1, t1 - s1); bu_mul_u64(&kx1, &kx1, t2 - s2);
    bu_from_u64(&kx2, t1 - b1); bu_mul_u64(&kx2, &kx2, t2 - s2);
    bu_zero(al); bu_zero(ub); bu_zero(us);
    if (s_p <= s2 && t2 <= b_p) {
        *al = K;
        bu_mul_u64(us, &K, s2 - s_p);
        if (s_p <= b1) {
            bu_mul_u64(&tmp, &kx1, t1 - b1);
            bu_mul_u64(&tmp2, &kx2, t2 - t1);
            bu_add(ub, &tmp, &tmp2);
            bu_mul_u64(&tmp, &K, b_p - t2);
            bu_add(ub, ub, &tmp);
        } else if (s_p <= s1) {
            bu_mul_u64(&tmp, &kx2, t2 - t1);
            bu_mul_u64(&tmp2, &K, b_p - t2);
            bu_add(ub, &tmp, &tmp2);
        } else {
            bu_mul_u64(ub, &K, b_p - t2);
        }
    } else if (s_p <= s1 && t1 <= b_p && b_p < t2) {
        *al = kx2;
        bu_mul_u64(us, &kx2, s1 - s_p);
        if (s_p <= b1) {
            bu_mul_u64(&tmp, &kx1, t1 - b1);
            bu_mul_u64(&tmp2, &kx2, b_p - t1);
            bu_add(ub, &tmp, &tmp2);
        } else {
            bu_mul_u64(ub, &kx2, b_p - t1);
        }
    } else if (s_p <= b1 && b1 <= b_p && b_p < t1) {
        *al = kx1;
        bu_mul_u64(us, &kx1, b1 - s_p);
        bu_mul_u64(ub, &kx1, b_p - b1);
    }
}

typedef struct {
    uint64_t M;
    uint64_t r_m;
    uint64_t wf_m;
    uint64_t sf_m;
    uint64_t rB_m;
    uint64_t rS_m;
} Row3;

static void bu_add_prod3(BigU *acc, uint64_t a, uint64_t b, const BigU *c) {
    BigU t;
    bu_mul_u64(&t, c, a);
    bu_mul_u64(&t, &t, b);
    bu_add(acc, acc, &t);
}

static int check_3x3_continuum_and_limits(int neg_mode, int *out_pts, uint64_t *out_lim1,
                                          uint64_t *out_lim2, Row3 rows[5], uint64_t *out_digest) {
    uint64_t digest = FNV_OFFSET;
    /* 1. Exact rational limit 1: (3/2, 4/11, 8/7) */
    uint64_t p0 = 4488, p1 = 2156, p2 = 2485, P = 9129;
    uint64_t q1 = 7, q2 = 4, Q = 11, y1 = 154, y2 = 231, As = 176;
    uint64_t ES1 = (p1 * y1 + p2 * y2) * Q;
    uint64_t g0_1 = p0 * (q1 * y1 + q2 * y2 + Q * As);
    uint64_t g1_1 = p0 * (q2 * y2 + Q * As) + p1 * (q2 * (y2 - y1) + Q * As);
    uint64_t g2_1 = P * Q * As;
    uint64_t FB_gft1 = P * Q * As + p0 * (q1 * y1 + q2 * y2) + p1 * q2 * (y2 - y1);
    if (p0 + p1 + p2 != P || g0_1 != g2_1 || g1_1 != g2_1) return 0;
    BigU lhs1, rhs1;
    bu_from_u64(&lhs1, ES1 + FB_gft1); bu_mul_u64(&lhs1, &lhs1, 228433);
    bu_from_u64(&rhs1, ES1 + g2_1); bu_mul_u64(&rhs1, &rhs1, 308177);
    if (bu_cmp(&lhs1, &rhs1) != 0) return 0;
    uint64_t lim1_m = (UINT64_C(308177) * UINT64_C(1000000)) / UINT64_C(228433);
    digest = fnv_u64(digest, lim1_m);

    /* 2. Exact rational limit 2: (151/100, 363/1000, 57/50) */
    uint64_t p0e = UINT64_C(114000) * UINT64_C(132513);
    uint64_t p1e = UINT64_C(114000) * UINT64_C(63700);
    uint64_t Pe  = UINT64_C(232513) * UINT64_C(132513);
    uint64_t p2e = Pe - p0e - p1e;
    uint64_t q1e = 637, q2e = 363, Qe = 1000, y1e = 100, y2e = 151, Ase = 114;
    BigU ES2, g0_2, g1_2, g2_2, FB2, tA, tB;
    bu_from_u64(&tA, p1e); bu_mul_u64(&tA, &tA, y1e);
    bu_from_u64(&tB, p2e); bu_mul_u64(&tB, &tB, y2e);
    bu_add(&ES2, &tA, &tB); bu_mul_u64(&ES2, &ES2, Qe);

    bu_from_u64(&g0_2, p0e); bu_mul_u64(&g0_2, &g0_2, q1e * y1e + q2e * y2e + Qe * Ase);
    bu_from_u64(&tA, p0e); bu_mul_u64(&tA, &tA, q2e * y2e + Qe * Ase);
    bu_from_u64(&tB, p1e); bu_mul_u64(&tB, &tB, q2e * (y2e - y1e) + Qe * Ase);
    bu_add(&g1_2, &tA, &tB);
    bu_from_u64(&g2_2, Pe); bu_mul_u64(&g2_2, &g2_2, Qe * Ase);
    if (bu_cmp(&g0_2, &g2_2) != 0 || bu_cmp(&g1_2, &g2_2) != 0) return 0;

    FB2 = g2_2;
    bu_from_u64(&tA, p0e); bu_mul_u64(&tA, &tA, q1e * y1e + q2e * y2e); bu_add(&FB2, &FB2, &tA);
    bu_from_u64(&tB, p1e); bu_mul_u64(&tB, &tB, q2e * (y2e - y1e)); bu_add(&FB2, &FB2, &tB);
    BigU num2, den2, L2, R2;
    bu_add(&num2, &ES2, &FB2);
    bu_add(&den2, &ES2, &g2_2);
    bu_mul_u64(&L2, &num2, UINT64_C(1837827712595));
    bu_mul_u64(&R2, &den2, UINT64_C(2479411780817));
    if (bu_cmp(&L2, &R2) != 0) return 0;
    BigU bnum2, bden2;
    bu_from_u64(&bnum2, UINT64_C(2479411780817));
    bu_from_u64(&bden2, UINT64_C(1837827712595));
    uint64_t lim2_m = bu_ratio_1e6(&bnum2, &bden2);
    digest = fnv_u64(digest, lim2_m);

    /* 3. Grid check of 3-tier continuum WBB + monotonicity on concrete M = 10^10 */
    uint64_t D_c  = UINT64_C(2000000000000000000);
    uint64_t b1_c = UINT64_C(199999998);
    uint64_t s1_c = UINT64_C(200000002);
    uint64_t t1_c = UINT64_C(200020002);
    uint64_t b2_c = UINT64_C(299999998);
    uint64_t s2_c = UINT64_C(300000002);
    uint64_t t2_c = UINT64_C(20000300000002);
    uint64_t pts3[22] = {
        0, UINT64_C(100000000), b1_c - 1, b1_c, b1_c + 1, s1_c - 1, s1_c, s1_c + 1,
        t1_c - 1, t1_c, t1_c + 1, b2_c - 1, b2_c, b2_c + 1, s2_c - 1, s2_c, s2_c + 1,
        t2_c - 1, t2_c, t2_c + 1, UINT64_C(1000000000000000000), D_c
    };
    int wbb3_checked = 0;
    for (int i = 0; i < 22; i++) {
        for (int j = 0; j < 22; j++) {
            if (pts3[i] <= pts3[j]) {
                BigU al, ub, us, lhs, rhs;
                eval_3tier_point(b1_c, s1_c, t1_c, s2_c, t2_c, pts3[i], pts3[j], &al, &ub, &us);
                bu_add(&lhs, &ub, &us);
                bu_mul_u64(&rhs, &al, pts3[j] - pts3[i]);
                if (bu_cmp(&lhs, &rhs) > 0) return 0;
                if (pts3[i] <= b1_c && b1_c <= pts3[j]) {
                    if (bu_cmp(&lhs, &rhs) != 0) return 0;
                }
                wbb3_checked++;
            }
        }
    }
    for (int i = 0; i < 22; i++) {
        for (int j = 0; j < 22; j++) {
            BigU al, u1, u2, aln;
            eval_3tier_point(b1_c, s1_c, t1_c, s2_c, t2_c, pts3[i], pts3[j], &al, &u1, &u2);
            if (i + 1 < 22) {
                eval_3tier_point(b1_c, s1_c, t1_c, s2_c, t2_c, pts3[i + 1], pts3[j], &aln, &u1, &u2);
                if (bu_cmp(&aln, &al) > 0) return 0;
            }
            if (j + 1 < 22) {
                eval_3tier_point(b1_c, s1_c, t1_c, s2_c, t2_c, pts3[i], pts3[j + 1], &aln, &u1, &u2);
                if (bu_cmp(&aln, &al) < 0) return 0;
            }
        }
    }

    /* 4. Concrete finite rational 3x3 witnesses across M = 10^4 .. 10^12 */
    uint64_t Ms[5] = {
        UINT64_C(10000), UINT64_C(1000000), UINT64_C(100000000),
        UINT64_C(10000000000), UINT64_C(1000000000000)
    };
    uint64_t sqMs[5] = {100, 1000, 10000, 100000, 1000000};
    for (int k = 0; k < 5; k++) {
        uint64_t M = Ms[k];
        uint64_t sqrtM = sqMs[k];
        /* Use BigU for D = 2 * M * 10^8 (at M = 10^12, D = 2*10^20 > uint64 max!) */
        BigU D, D2, t2, t2_m_s1, t2_m_s2, t2_m_t1, D_m_t2, K, kx1, kx2;
        uint64_t b1 = 199999998, s1 = 200000002, t1 = 200020002;
        uint64_t b2 = 299999998, s2 = 300000002;
        bu_from_u64(&D, 2 * M); bu_mul_u64(&D, &D, UINT64_C(100000000));
        bu_from_u64(&D2, (2 * M) / sqrtM); bu_mul_u64(&D2, &D2, UINT64_C(100000000));
        BigU bs2, bs1, bt1, tmp, tmp2;
        bu_from_u64(&bs2, s2); bu_from_u64(&bs1, s1); bu_from_u64(&bt1, t1);
        bu_add(&t2, &bs2, &D2);
        bu_sub(&t2_m_s1, &t2, &bs1);
        bu_sub(&t2_m_s2, &t2, &bs2);
        bu_sub(&t2_m_t1, &t2, &bt1);
        bu_sub(&D_m_t2, &D, &t2);
        bu_mul_u64(&K, &t2_m_s1, t1 - b1);
        bu_mul_u64(&kx1, &t2_m_s2, t1 - s1);
        bu_mul_u64(&kx2, &t2_m_s2, t1 - b1);

        uint64_t PB = 77 * M;
        uint64_t pb0 = 7 * (7 * M - 8);
        uint64_t pb1 = 4 * (7 * M - 8);
        uint64_t pb2 = 88;

        /* ES = (p1*s1 + p2*s2) * PB * K */
        BigU ES;
        bu_mul_u64(&ES, &K, p1 * s1 + p2 * s2);
        bu_mul_u64(&ES, &ES, PB);

        /* uB_w */
        BigU uB_w, term;
        bu_zero(&uB_w);
        /* p0*pb1 * ((t1-b1)*kx1 + (b2-t1)*kx2) */
        bu_mul_u64(&tmp, &kx1, t1 - b1); bu_mul_u64(&tmp2, &kx2, b2 - t1); bu_add(&term, &tmp, &tmp2);
        bu_add_prod3(&uB_w, p0, pb1, &term);
        /* p0*pb2 * ((t1-b1)*kx1 + (t2-t1)*kx2 + (D-t2)*K) */
        bu_mul_u64(&tmp, &kx1, t1 - b1); bu_mul(&tmp2, &t2_m_t1, &kx2); bu_add(&term, &tmp, &tmp2);
        bu_mul(&tmp, &D_m_t2, &K); bu_add(&term, &term, &tmp);
        bu_add_prod3(&uB_w, p0, pb2, &term);
        /* p1*pb1 * (b2-t1)*kx2 */
        bu_mul_u64(&term, &kx2, b2 - t1);
        bu_add_prod3(&uB_w, p1, pb1, &term);
        /* p1*pb2 * ((t2-t1)*kx2 + (D-t2)*K) */
        bu_mul(&tmp, &t2_m_t1, &kx2); bu_mul(&tmp2, &D_m_t2, &K); bu_add(&term, &tmp, &tmp2);
        bu_add_prod3(&uB_w, p1, pb2, &term);
        /* p2*pb2 * (D-t2)*K */
        bu_mul(&term, &D_m_t2, &K);
        bu_add_prod3(&uB_w, p2, pb2, &term);

        /* uS_w */
        BigU uS_w = ES;
        bu_mul_u64(&term, &kx1, b1); bu_add_prod3(&uS_w, p0, pb0, &term);
        bu_mul_u64(&term, &kx2, s1); bu_add_prod3(&uS_w, p0, pb1, &term);
        bu_mul_u64(&term, &K, s2);   bu_add_prod3(&uS_w, p0, pb2, &term);
        bu_mul_u64(&term, &K, s2 - s1); bu_add_prod3(&uS_w, p1, pb2, &term);

        BigU TU_w;
        bu_add(&TU_w, &uB_w, &uS_w);

        /* FB */
        BigU FB = ES, D_m_s1, D_m_s2;
        bu_sub(&D_m_s1, &D, &bs1);
        bu_sub(&D_m_s2, &D, &bs2);
        bu_mul_u64(&term, &K, b1); bu_add_prod3(&FB, p0, pb0, &term);
        bu_mul_u64(&term, &K, b2); bu_add_prod3(&FB, p0, pb1, &term);
        bu_mul(&term, &D, &K);     bu_add_prod3(&FB, p0, pb2, &term);
        bu_mul_u64(&term, &K, b2 - s1); bu_add_prod3(&FB, p1, pb1, &term);
        bu_mul(&term, &D_m_s1, &K);     bu_add_prod3(&FB, p1, pb2, &term);
        bu_mul(&term, &D_m_s2, &K);     bu_add_prod3(&FB, p2, pb2, &term);

        /* Evaluate ALL 6 candidate SBB posted prices q in {0, b1, s1, b2, s2, D} */
        BigU S_v[3], B_v[3], q_cands[6];
        uint64_t pS_v[3] = {p0, p1, p2};
        uint64_t pB_v[3] = {pb0, pb1, pb2};
        bu_from_u64(&S_v[0], 0);  bu_from_u64(&S_v[1], s1); bu_from_u64(&S_v[2], s2);
        bu_from_u64(&B_v[0], b1); bu_from_u64(&B_v[1], b2); B_v[2] = D;
        q_cands[0] = S_v[0]; q_cands[1] = B_v[0]; q_cands[2] = S_v[1];
        q_cands[3] = B_v[1]; q_cands[4] = S_v[2]; q_cands[5] = B_v[2];

        BigU TU_sbb, uB_q0, uS_q0, uB_q2, uS_q2;
        bu_zero(&TU_sbb); bu_zero(&uB_q0); bu_zero(&uS_q0); bu_zero(&uB_q2); bu_zero(&uS_q2);
        for (int qc = 0; qc < 6; qc++) {
            BigU ub_q, us_q, tu_q;
            bu_zero(&ub_q);
            us_q = ES;
            for (int a = 0; a < 3; a++) {
                for (int b_idx = 0; b_idx < 3; b_idx++) {
                    if (bu_cmp(&S_v[a], &q_cands[qc]) <= 0 && bu_cmp(&q_cands[qc], &B_v[b_idx]) <= 0) {
                        BigU diffB, diffS;
                        bu_sub(&diffB, &B_v[b_idx], &q_cands[qc]);
                        bu_sub(&diffS, &q_cands[qc], &S_v[a]);
                        bu_mul(&term, &diffB, &K); bu_add_prod3(&ub_q, pS_v[a], pB_v[b_idx], &term);
                        bu_mul(&term, &diffS, &K); bu_add_prod3(&us_q, pS_v[a], pB_v[b_idx], &term);
                    }
                }
            }
            bu_add(&tu_q, &ub_q, &us_q);
            if (bu_cmp(&tu_q, &TU_sbb) > 0) TU_sbb = tu_q;
            if (qc == 1) { uB_q0 = ub_q; uS_q0 = us_q; }
            if (qc == 4) { uB_q2 = ub_q; uS_q2 = us_q; }
        }

        uint64_t r_m  = bu_ratio_1e6(&TU_w, &TU_sbb);
        uint64_t wf_m = bu_ratio_1e6(&TU_w, &FB);
        uint64_t sf_m = bu_ratio_1e6(&TU_sbb, &FB);
        bu_mul_u64(&tmp, &uB_w, 2); bu_add(&tmp2, &uB_q0, &uB_q2);
        uint64_t rB_m = bu_ratio_1e6(&tmp, &tmp2);
        bu_mul_u64(&tmp, &uS_w, 2); bu_add(&tmp2, &uS_q0, &uS_q2);
        uint64_t rS_m = bu_ratio_1e6(&tmp, &tmp2);

        rows[k].M = M; rows[k].r_m = r_m; rows[k].wf_m = wf_m;
        rows[k].sf_m = sf_m; rows[k].rB_m = rB_m; rows[k].rS_m = rS_m;
        digest = fnv_u64(digest, r_m);
        digest = fnv_u64(digest, wf_m);
        digest = fnv_u64(digest, sf_m);
        digest = fnv_u64(digest, rB_m);
        digest = fnv_u64(digest, rS_m);

        if (M == UINT64_C(10000000000)) {
            bu_mul_u64(&tmp, &TU_w, 1000);
            bu_mul_u64(&tmp2, &TU_sbb, 1349);
            if (bu_cmp(&tmp, &tmp2) <= 0) return 0;
            if (neg_mode == 3) {
                bu_mul_u64(&tmp, &TU_w, 228433);
                bu_mul_u64(&tmp2, &TU_sbb, 308177);
                if (bu_cmp(&tmp, &tmp2) <= 0) return 0;
            }
        }
    }
    *out_pts = wbb3_checked;
    *out_lim1 = lim1_m;
    *out_lim2 = lim2_m;
    *out_digest = digest;
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else {
            fprintf(stderr, "INVALID_NEGATIVE_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        fprintf(stderr, "USAGE: verify_babaioff_nisan_shaulker_2611_05505 [--negative 1|2|3]\n");
        return 2;
    }

    int n_amgm = 0, n_wbb2 = 0, n_wbb3 = 0;
    uint64_t max_r2 = 0, lim1_m = 0, lim2_m = 0, d1 = 0, d2 = 0, d3 = 0;
    Row2 rows2[4];
    Row3 rows3[5];

    if (!check_two_by_two_amgm(neg_mode, &n_amgm, &max_r2, &d1)) {
        fprintf(stderr, "FAIL_STAGE1_AMGM_2X2\n");
        return 1;
    }
    if (!check_2x2_three_block_sequence(neg_mode, &n_wbb2, rows2, &d2)) {
        fprintf(stderr, "FAIL_STAGE2_3BLOCK_2X2\n");
        return 1;
    }
    if (!check_3x3_continuum_and_limits(neg_mode, &n_wbb3, &lim1_m, &lim2_m, rows3, &d3)) {
        fprintf(stderr, "FAIL_STAGE3_3TIER_3X3\n");
        return 1;
    }

    uint64_t total_hash = FNV_OFFSET;
    total_hash = fnv_u64(total_hash, d1);
    total_hash = fnv_u64(total_hash, d2);
    total_hash = fnv_u64(total_hash, d3);

    printf("BABAIOFF_NISAN_SHAULKER_2611_05505_VERIFIER\n");
    printf("STAGE1_2X2_AMGM_CHECKED=%d MAX_GRID_RATIO_1E6=%llu\n",
           n_amgm, (unsigned long long)max_r2);
    printf("STAGE2_2X2_3BLOCK_WBB_PTS=%d\n", n_wbb2);
    for (int i = 0; i < 4; i++) {
        printf("  2X2_M=%llu WBB_TU_OVER_SBB_1E6=%llu BUYER_SYM_1E6=%llu SELLER_SYM_1E6=%llu\n",
               (unsigned long long)rows2[i].M, (unsigned long long)rows2[i].r_m,
               (unsigned long long)rows2[i].rB_m, (unsigned long long)rows2[i].rS_m);
    }
    printf("STAGE3_3X3_3TIER_WBB_PTS=%d LIMIT_CLEAN_1E6=%llu LIMIT_SHARP_1E6=%llu\n",
           n_wbb3, (unsigned long long)lim1_m, (unsigned long long)lim2_m);
    for (int i = 0; i < 5; i++) {
        printf("  3X3_M=%llu WBB_TU_OVER_SBB_1E6=%llu WBB_OVER_FB_1E6=%llu SBB_OVER_FB_1E6=%llu BUYER_SYM_1E6=%llu SELLER_SYM_1E6=%llu\n",
               (unsigned long long)rows3[i].M, (unsigned long long)rows3[i].r_m,
               (unsigned long long)rows3[i].wf_m, (unsigned long long)rows3[i].sf_m,
               (unsigned long long)rows3[i].rB_m, (unsigned long long)rows3[i].rS_m);
    }
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)total_hash);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
