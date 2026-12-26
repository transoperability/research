/*
 * Integer-Only ISO C99 Verifier
 * Target: Wenxin Jiang, "Statistical Views on Average Precision: Confidence
 * Intervals and Test-Set Sizes", arXiv:2612.21154v1 (Dec 13, 2026),
 * Conjecture 3.4: Psi_1(P) < 0.40.
 *
 * Strictly integer-only ISO C99: zero floating-point types, zero 128-bit
 * extensions, zero external libraries. Byte-identical stdout and FNV1A_64
 * digest to verify_ap_variance.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int s;
    for (s = 0; s < 64; s += 8) {
        h ^= (v >> s) & UINT64_C(255);
        h *= FNV_PRIME;
    }
    return h;
}

static int64_t binom_i64(int n, int k) {
    int64_t r = 1;
    int i;
    if (k < 0 || k > n) {
        return 0;
    }
    for (i = 1; i <= k; ++i) {
        r = (r * (int64_t)(n - i + 1)) / (int64_t)i;
    }
    return r;
}

static int check_quad_r2(
    int64_t a, int64_t b, int64_t c, int64_t d, int64_t e, int64_t f,
    int64_t expected_det, int64_t expected_k1, int64_t expected_rem,
    int64_t *out_det, int64_t *out_rem
) {
    int64_t det = 4 * a * c - b * b;
    int64_t k1 = 2 * a * e - b * d;
    int64_t rem = 4 * a * det * f - det * d * d - k1 * k1;
    *out_det = det;
    *out_rem = rem;
    if (a <= 0 || det <= 0 || rem <= 0) {
        return 0;
    }
    if (det != expected_det || k1 != expected_k1 || rem != expected_rem) {
        return 0;
    }
    /* Verify exact coefficient-by-coefficient identity:
       4*a*det*(a*x^2 + b*x*y + c*y^2 + d*x + e*y + f)
       == det*(2*a*x + b*y + d)^2 + (det*y + k1)^2 + rem */
    if (4 * a * det * a != det * (2 * a) * (2 * a)) return 0;
    if (4 * a * det * b != det * 2 * (2 * a) * b) return 0;
    if (4 * a * det * c != det * b * b + det * det) return 0;
    if (4 * a * det * d != det * 2 * (2 * a) * d) return 0;
    if (4 * a * det * e != det * 2 * b * d + 2 * det * k1) return 0;
    if (4 * a * det * f != det * d * d + k1 * k1 + rem) return 0;
    return 1;
}

typedef struct {
    uint64_t lo;
    uint64_t hi;
} u128_t;

static u128_t u128_from_i64(int64_t x) {
    u128_t r;
    r.lo = (uint64_t)x;
    r.hi = (x < 0) ? (~UINT64_C(0)) : UINT64_C(0);
    return r;
}

static u128_t u128_add(u128_t a, u128_t b) {
    u128_t r;
    r.lo = a.lo + b.lo;
    r.hi = a.hi + b.hi + ((r.lo < a.lo) ? UINT64_C(1) : UINT64_C(0));
    return r;
}

static u128_t u128_neg(u128_t a) {
    u128_t r;
    r.lo = (~a.lo) + UINT64_C(1);
    r.hi = (~a.hi) + ((r.lo == UINT64_C(0)) ? UINT64_C(1) : UINT64_C(0));
    return r;
}

static u128_t u128_mul_u64(uint64_t a, uint64_t b) {
    uint64_t a_lo = a & UINT64_C(0xffffffff);
    uint64_t a_hi = a >> 32;
    uint64_t b_lo = b & UINT64_C(0xffffffff);
    uint64_t b_hi = b >> 32;
    uint64_t p0 = a_lo * b_lo;
    uint64_t p1 = a_lo * b_hi;
    uint64_t p2 = a_hi * b_lo;
    uint64_t p3 = a_hi * b_hi;
    uint64_t mid = (p0 >> 32) + (p1 & UINT64_C(0xffffffff)) + (p2 & UINT64_C(0xffffffff));
    u128_t r;
    r.lo = (p0 & UINT64_C(0xffffffff)) | (mid << 32);
    r.hi = p3 + (p1 >> 32) + (p2 >> 32) + (mid >> 32);
    return r;
}

static u128_t s128_mul_i64(int64_t a, int64_t b) {
    int neg = 0;
    uint64_t ua, ub;
    u128_t p;
    if (a < 0) {
        neg ^= 1;
        ua = (uint64_t)(-(a + 1)) + UINT64_C(1);
    } else {
        ua = (uint64_t)a;
    }
    if (b < 0) {
        neg ^= 1;
        ub = (uint64_t)(-(b + 1)) + UINT64_C(1);
    } else {
        ub = (uint64_t)b;
    }
    p = u128_mul_u64(ua, ub);
    return neg ? u128_neg(p) : p;
}

static int s128_to_i64(u128_t a, int64_t *out) {
    int64_t v = (int64_t)a.lo;
    uint64_t exp_hi = (v < 0) ? (~UINT64_C(0)) : UINT64_C(0);
    if (a.hi != exp_hi) {
        return 0;
    }
    *out = v;
    return 1;
}

static int eval_disc0_bernstein(
    const int64_t disc0[7], int64_t p_num, int64_t q_num, int64_t weights[7]
) {
    int64_t span = q_num - p_num;
    int64_t pow100[7];
    u128_t mono128[7];
    int64_t mono[7];
    int64_t recon[7];
    int k, j, i;
    pow100[0] = 1;
    for (k = 1; k <= 6; ++k) {
        pow100[k] = pow100[k - 1] * 100;
    }
    for (k = 0; k < 7; ++k) {
        mono128[k] = u128_from_i64(0);
        mono[k] = 0;
        weights[k] = 0;
        recon[k] = 0;
    }
    for (k = 0; k < 7; ++k) {
        int64_t p_pows[7];
        int64_t s_pows[7];
        int64_t ck = disc0[k] * pow100[6 - k];
        p_pows[0] = 1;
        s_pows[0] = 1;
        for (j = 1; j <= k; ++j) {
            p_pows[j] = p_pows[j - 1] * p_num;
            s_pows[j] = s_pows[j - 1] * span;
        }
        for (j = 0; j <= k; ++j) {
            int64_t factor = binom_i64(k, j) * p_pows[k - j] * s_pows[j];
            mono128[j] = u128_add(mono128[j], s128_mul_i64(ck, factor));
        }
    }
    for (k = 0; k < 7; ++k) {
        if (!s128_to_i64(mono128[k], &mono[k])) {
            return 0;
        }
    }
    for (k = 0; k < 7; ++k) {
        for (j = 0; j <= 6 - k; ++j) {
            weights[k + j] += mono[k] * binom_i64(6 - k, j);
        }
    }
    for (i = 0; i < 7; ++i) {
        int m = 6 - i;
        for (j = 0; j <= m; ++j) {
            int64_t sgn = (j & 1) ? -1 : 1;
            recon[i + j] += weights[i] * sgn * binom_i64(m, j);
        }
    }
    for (k = 0; k < 7; ++k) {
        if (recon[k] != mono[k]) {
            return 0;
        }
    }
    return 1;
}

static int run_all(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    const int64_t b00 = -1;
    const int64_t b10 = -4880;
    const int64_t b01 = 4360;
    const int64_t b20 = 9716;
    const int64_t b11 = -17264;
    const int64_t b02 = 7696;
    int64_t c_num = (neg_mode == 1) ? 198 : 199;
    const int64_t c_den = 500;

    int64_t det1 = 0, rem1 = 0;
    int64_t det2 = 0, rem2 = 0;
    int64_t det3 = 0, rem3 = 0;

    if (!(c_num * 5 < 2 * c_den && c_num * 16 < 9 * c_den)) {
        printf("FAIL C_BOUND\n");
        return 1;
    }
    h = fnv_mix(h, c_num);
    h = fnv_mix(h, c_den);

    if (!check_quad_r2(
            b20 + 2000, b11, b02, b10, b01 - 2000, b00 + 4 * c_num,
            INT64_C(62619648), INT64_C(-28948800), INT64_C(3730344407040),
            &det1, &rem1)) {
        printf("FAIL P1_R2\n");
        return 1;
    }
    h = fnv_mix(h, det1);
    h = fnv_mix(h, rem1);

    const int64_t a_x = (-b11) / 4;
    const int64_t a_y = (-2 * b02) / 4;
    const int64_t a_0 = (-b01) / 4;
    const int64_t d_x = (-2 * b20) / 4;
    const int64_t d_y = (-b11) / 4;
    const int64_t d_0 = (-b10) / 4;
    if (a_x != 4316 || a_y != -3848 || a_0 != -1090 ||
        d_x != -4858 || d_y != 4316 || d_0 != 1220) {
        printf("FAIL AD_DEF\n");
        return 1;
    }

    const int64_t p20_a = b20 - 4000;
    const int64_t p20_b = b11 + 4000;
    const int64_t p20_c = b02;
    const int64_t p20_f = -b00;
    if (!check_quad_r2(
            p20_a, p20_b, p20_c, 0, 0, p20_f,
            INT64_C(27648), INT64_C(0), INT64_C(632143872),
            &det2, &rem2)) {
        printf("FAIL P2_ZERO_R2\n");
        return 1;
    }
    h = fnv_mix(h, det2);
    h = fnv_mix(h, rem2);

    int64_t p21_a = (neg_mode == 2) ? p20_a : (p20_a + 800);
    int64_t p21_e = (neg_mode == 2) ? (4 * (a_y + d_y)) : (4 * (a_y + d_y) - 800);
    if (!check_quad_r2(
            p21_a, p20_b, p20_c, 4 * (a_x + d_x), p21_e, p20_f + 4 * (a_0 + d_0),
            INT64_C(24654848), INT64_C(-14786048), INT64_C(286138515456),
            &det3, &rem3)) {
        printf("FAIL P2_ONE_R2\n");
        return 1;
    }
    h = fnv_mix(h, det3);
    h = fnv_mix(h, rem3);

    /* Exact symbolic expansion of 125000*Disc(x, y) in grid [0..3][0..3] */
    int64_t poly_A[4][4];
    int64_t poly_D[4][4];
    int64_t poly_P20[4][4];
    int64_t disc_125k[4][4];
    int ix, iy, jx, jy, j;
    memset(poly_A, 0, sizeof(poly_A));
    memset(poly_D, 0, sizeof(poly_D));
    memset(poly_P20, 0, sizeof(poly_P20));
    memset(disc_125k, 0, sizeof(disc_125k));
    poly_A[1][0] = a_x; poly_A[0][1] = a_y; poly_A[0][0] = a_0;
    poly_D[1][0] = d_x; poly_D[0][1] = d_y; poly_D[0][0] = d_0;
    poly_P20[2][0] = p20_a; poly_P20[1][1] = p20_b; poly_P20[0][2] = p20_c; poly_P20[0][0] = p20_f;

    for (ix = 0; ix <= 1; ++ix) {
        for (iy = 0; iy <= 1; ++iy) {
            if (poly_A[ix][iy] != 0) {
                for (jx = 0; jx <= 2; ++jx) {
                    for (jy = 0; jy <= 2; ++jy) {
                        if (poly_P20[jx][jy] != 0) {
                            disc_125k[ix + jx][iy + jy] += 4 * poly_A[ix][iy] * poly_P20[jx][jy];
                        }
                    }
                }
            }
            if (poly_D[ix][iy] != 0) {
                for (jx = 0; jx <= 1; ++jx) {
                    for (jy = 0; jy <= 1; ++jy) {
                        if (poly_D[jx][jy] != 0) {
                            disc_125k[ix + jx][iy + jy] -= 4 * poly_D[ix][iy] * poly_D[jx][jy];
                        }
                    }
                }
            }
        }
    }
    for (ix = 0; ix < 4; ++ix) {
        for (iy = 0; iy < 4; ++iy) {
            if ((disc_125k[ix][iy] % 8) != 0) {
                printf("FAIL DISC_DIV8\n");
                return 1;
            }
            disc_125k[ix][iy] /= 8;
        }
    }

    int64_t u_polys[4][7];
    memset(u_polys, 0, sizeof(u_polys));
    for (ix = 0; ix < 4; ++ix) {
        for (iy = 0; iy < 4; ++iy) {
            int64_t coeff = disc_125k[ix][iy];
            if (coeff != 0) {
                for (j = 0; j <= iy; ++j) {
                    int deg_x = ix + 2 * (iy - j);
                    u_polys[j][deg_x] += coeff * binom_i64(iy, j);
                }
            }
        }
    }

    const int64_t c3_val = u_polys[3][0];
    const int64_t a2_pos = -u_polys[2][2];
    const int64_t b2_neg = -u_polys[2][1];
    const int64_t c2_pos = -u_polys[2][0];
    const int64_t rem_c2 = 4 * a2_pos * c2_pos - b2_neg * b2_neg;
    if (c3_val != INT64_C(-14807104) || a2_pos != INT64_C(44421312) ||
        b2_neg != INT64_C(-42127904) || c2_pos != INT64_C(13508248) ||
        rem_c2 != INT64_C(625456100492288)) {
        printf("FAIL CONCAVITY\n");
        return 1;
    }
    h = fnv_mix(h, -c3_val);
    h = fnv_mix(h, rem_c2);

    const int64_t ad_x = 2 * a_x + d_x;
    const int64_t ad_y = 2 * a_y + d_y;
    const int64_t ad_0 = 2 * a_0 + d_0;
    const int64_t v39 = ad_y * 39 * 39 + ad_x * 3900 + ad_0 * 10000;
    const int64_t v56 = ad_y * 56 * 56 + ad_x * 5600 + ad_0 * 10000;
    const int64_t v73 = ad_y * 73 * 73 + ad_x * 7300 + ad_0 * 10000;
    if (ad_y >= 0 || v39 != -22380 || v56 != 934720 || v73 != -61820) {
        printf("FAIL AD_ROOTS\n");
        return 1;
    }
    const int64_t atop_x = 1690 * a_x + a_y * 1887;
    const int64_t atop_0 = -480 * a_y + 1690 * a_0;
    if (atop_x != 32864 || atop_0 != 4940) {
        printf("FAIL A_TOP\n");
        return 1;
    }
    h = fnv_mix(h, atop_x);
    h = fnv_mix(h, atop_0);

    const int64_t exp_disc0[7] = {
        INT64_C(-744745), INT64_C(5928918), INT64_C(-20182746),
        INT64_C(40531136), INT64_C(-53129544), INT64_C(42127904),
        INT64_C(-14807104)
    };
    for (j = 0; j < 7; ++j) {
        if (u_polys[0][j] != exp_disc0[j]) {
            printf("FAIL DISC0_COEFFS\n");
            return 1;
        }
    }

    int64_t splits_ok[4][2] = {{39, 56}, {56, 65}, {65, 68}, {68, 73}};
    int64_t splits_bad[2][2] = {{39, 56}, {56, 73}};
    int n_splits = (neg_mode == 3) ? 2 : 4;
    int64_t bern_min_all = INT64_C(4611686018427387904);
    int bern_count = 0;
    int si;
    for (si = 0; si < n_splits; ++si) {
        int64_t p_i = (neg_mode == 3) ? splits_bad[si][0] : splits_ok[si][0];
        int64_t q_i = (neg_mode == 3) ? splits_bad[si][1] : splits_ok[si][1];
        int64_t ws[7];
        if (!eval_disc0_bernstein(u_polys[0], p_i, q_i, ws)) {
            printf("FAIL BERN_RECON\n");
            return 1;
        }
        for (j = 0; j < 7; ++j) {
            if (ws[j] <= 0) {
                printf("FAIL BERN_NONPOS\n");
                return 1;
            }
            if (ws[j] < bern_min_all) {
                bern_min_all = ws[j];
            }
            h = fnv_mix(h, ws[j]);
            bern_count += 1;
        }
    }

    /* Lower bound 1: 5-term ln(3) = 88583 / 80640 */
    const int64_t l3_den = INT64_C(80640);
    int64_t l3_num = 0;
    for (j = 0; j < 5; ++j) {
        int64_t term_den = (int64_t)(2 * j + 1) * (INT64_C(1) << (2 * j));
        l3_num += l3_den / term_den;
    }
    if (l3_num != INT64_C(88583)) {
        printf("FAIL LN3_SERIES\n");
        return 1;
    }
    const int64_t lb1_lhs = INT64_C(10000) * (
        INT64_C(351) * l3_num * l3_num +
        INT64_C(156) * l3_num * l3_den +
        INT64_C(908) * l3_den * l3_den
    );
    const int64_t lb1_rhs = INT64_C(3888) * INT64_C(3865) * l3_den * l3_den;
    if (!(lb1_lhs > lb1_rhs)) {
        printf("FAIL LB1_BOUND\n");
        return 1;
    }
    h = fnv_mix(h, l3_num);
    h = fnv_mix(h, lb1_lhs - lb1_rhs);

    /* Lower bound 2: 6-term ln(31/9) = 7978034963924663 / 6451200000000000 */
    const int64_t l7_den = INT64_C(6451200000000000);
    int64_t l7_num = 0;
    int64_t pow11 = 11;
    int64_t pow20_even = 1;
    for (j = 0; j < 6; ++j) {
        int64_t odd = 2 * j + 1;
        if (odd == 11) {
            int64_t num_k = pow11 / 11;
            int64_t mult = l7_den / (10 * pow20_even);
            l7_num += num_k * mult;
        } else {
            int64_t mult = l7_den / (odd * 10 * pow20_even);
            l7_num += pow11 * mult;
        }
        if (j < 5) {
            pow11 *= 121;
            pow20_even *= 400;
        }
    }
    if (l7_num != INT64_C(7978034963924663)) {
        printf("FAIL LN31_9_SERIES\n");
        return 1;
    }
    const int64_t l7_trim_num = INT64_C(6183);
    const int64_t l7_trim_den = INT64_C(5000);
    if (!(l7_trim_num * (l7_den / l7_trim_den) < l7_num)) {
        printf("FAIL L7_TRIM\n");
        return 1;
    }
    const int64_t target_lb2 = (neg_mode == 4) ? INT64_C(3874) : INT64_C(3873);
    const int64_t lb2_lhs = INT64_C(10000) * (
        INT64_C(4185) * l7_trim_num * l7_trim_num +
        INT64_C(1740) * l7_trim_num * l7_trim_den +
        INT64_C(12628) * l7_trim_den * l7_trim_den
    );
    const int64_t lb2_rhs = INT64_C(54684) * target_lb2 * l7_trim_den * l7_trim_den;
    if (!(lb2_lhs > lb2_rhs)) {
        printf("FAIL LB2_BOUND\n");
        return 1;
    }
    if (!((56250 - 35374) > 19 * (39800 - 38730))) {
        printf("FAIL RATIO\n");
        return 1;
    }
    h = fnv_mix(h, l7_num);
    h = fnv_mix(h, lb2_lhs - lb2_rhs);

    printf("JIANG_AP_VARIANCE_VERIFIED\n");
    printf("UPPER_BOUND_EXACT=199/500 (<2/5=0.40)\n");
    printf("P1_R2_DET=%lld REM=%lld\n", (long long)det1, (long long)rem1);
    printf("P2_ZERO_R2_DET=%lld REM=%lld\n", (long long)det2, (long long)rem2);
    printf("P2_ONE_SHIFT_R2_DET=%lld REM=%lld\n", (long long)det3, (long long)rem3);
    printf("CONCAVITY_C3=%lld C2_REM=%lld\n", (long long)c3_val, (long long)rem_c2);
    printf("ATOP_NUM_X=%lld ATOP_NUM_0=%lld\n", (long long)atop_x, (long long)atop_0);
    printf("BERNSTEIN_SUBINTERVALS=%d WEIGHTS=%d MIN_W=%lld\n",
           n_splits, bern_count, (long long)bern_min_all);
    printf("LB1_LN3=%lld/%lld MARGIN=%lld\n",
           (long long)l3_num, (long long)l3_den, (long long)(lb1_lhs - lb1_rhs));
    printf("LB2_LN31_9=%lld/%lld MARGIN=%lld\n",
           (long long)l7_num, (long long)l7_den, (long long)(lb2_lhs - lb2_rhs));
    printf("INTERVAL_REDUCTION_NUM=%d DEN=%d (>19.5x)\n",
           56250 - 35374, 39800 - 38730);
    printf("FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        printf("USAGE: verify_ap_variance_c99 [--negative 1|2|3|4]\n");
        return 2;
    }
    return run_all(neg_mode);
}
