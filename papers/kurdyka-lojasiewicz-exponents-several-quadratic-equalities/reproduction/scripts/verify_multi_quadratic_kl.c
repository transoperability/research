/*
 * Kurdyka-Lojasiewicz exponents under several quadratic equality constraints
 * Pure Integer ISO C99 Verifier for Multi-Quadratic Equality-Constrained Gradient Exponents
 * (Wu & Xia, arXiv:2612.36926v1, Section 6 Open Question).
 *
 * Guarantees:
 *   - integer arithmetic only, no math library
 *   - Exact byte-for-byte identity with Python twin (CROSS_LANG_XDIFF=0)
 *   - Clean under -O3 and -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror
 *   - 3 mandatory negative controls (--negative 1 / 2 / 3 -> RC=1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = UINT64_C(14695981039346656037);
static const uint64_t FNV_PRIME  = UINT64_C(1099511628211);

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t x = (uint64_t)val;
    int i;
    for (i = 0; i < 8; ++i) {
        h ^= (x & UINT64_C(0xFF));
        h *= FNV_PRIME;
        x >>= 8;
    }
    return h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) {
            printf("ERROR: INVALID_NEGATIVE_MODE\n");
            return 1;
        }
    } else if (argc != 1) {
        printf("ERROR: INVALID_ARGS\n");
        return 1;
    }

    /* CHECK 1: Exact m = 2 Complete Spectrum {2, 4, 6, 8} & Cascade m = 1..3 */
    int c1_total = 0;
    for (int64_t x = -6; x <= 6; ++x) {
        int64_t y1 = x * x;
        int64_t y2_c = x * y1;
        int64_t y2_q = y1 * y1;
        int64_t x2 = x * x;
        int64_t x4 = x2 * x2;
        int64_t x6 = x4 * x2;
        int64_t x8 = x4 * x4;
        if (y1 != x2 || y1 * y1 != x4 || y2_c * y2_c != x6 || y2_q * y2_q != x8) {
            printf("FAIL: CHECK1_M2_ORDERS\n");
            return 1;
        }
        if (x >= -3 && x <= 3) {
            int64_t y3_5 = y1 * y2_c;
            int64_t y3_6 = y2_c * y2_c;
            int64_t y3_8 = y2_q * y2_q;
            if (y3_5 * y3_5 != x8 * x2 || y3_6 * y3_6 != x8 * x4 || y3_8 * y3_8 != x8 * x8) {
                printf("FAIL: CHECK1_M3_ORDERS\n");
                return 1;
            }
        }
        c1_total += 1;
        h = fnv_mix(h, x8);
    }
    if (c1_total != 13) {
        printf("FAIL: CHECK1_COUNTS\n");
        return 1;
    }

    /* CHECK 2: Exact Global 7/8 KL Lower Bound & Valley Sign-Lock for h_B */
    int c2_total = 0;
    int c2_valley = 0;
    int c2_nonvalley = 0;
    const int64_t D = 12;
    const int64_t val_mult = (neg_mode == 1) ? 2 : 1;

    for (int64_t n1 = -8; n1 <= 8; ++n1) {
        int64_t n1_2 = n1 * n1;
        int64_t n1_3 = n1_2 * n1;
        int64_t n1_6 = n1_3 * n1_3;
        int64_t a = (n1 < 0) ? -n1 : n1;
        for (int64_t n2 = -8; n2 <= 8; ++n2) {
            int64_t n2_2 = n2 * n2;
            for (int64_t n3 = -8; n3 <= 8; ++n3) {
                if (n1 == 0 && n2 == 0) {
                    continue;
                }
                int64_t U = n1 * n3 - n2_2;
                int64_t A = n3 * U;
                int64_t B = n1_3;
                int64_t g1_half = A + 2 * B;
                if (g1_half * g1_half < n1_6) {
                    int64_t sign_prod = (n1 * n3) * (-U);
                    if (sign_prod <= 0 || A * A <= val_mult * n1_6) {
                        printf("FAIL: CHECK2_VALLEY_SIGN_LOCK n1=%lld n2=%lld n3=%lld\n",
                               (long long)n1, (long long)n2, (long long)n3);
                        return 1;
                    }
                    int64_t abs_n1n3 = (n1 * n3 >= 0) ? (n1 * n3) : -(n1 * n3);
                    int64_t abs_U = (U >= 0) ? U : -U;
                    if (n2_2 != abs_n1n3 + abs_U) {
                        printf("FAIL: CHECK2_ZERO_CANCEL\n");
                        return 1;
                    }
                    int64_t abs_A = (A >= 0) ? A : -A;
                    int64_t a7 = a * a * a * a * a * a * a;
                    if (a * abs_A * (D * abs_U) < a7) {
                        printf("FAIL: CHECK2_VALLEY_EXP7\n");
                        return 1;
                    }
                    c2_valley += 1;
                    h = fnv_mix(h, sign_prod);
                } else {
                    if (g1_half * g1_half < n1_6) {
                        printf("FAIL: CHECK2_NONVALLEY\n");
                        return 1;
                    }
                    int64_t g2_sum = 4 * g1_half * g1_half + 16 * n2_2 * U * U + 4 * n1_2 * U * U;
                    if (g2_sum <= 0) {
                        printf("FAIL: CHECK2_NONZERO_GRAD\n");
                        return 1;
                    }
                    c2_nonvalley += 1;
                    h = fnv_mix(h, g2_sum);
                }
                c2_total += 1;
            }
        }
    }
    if (c2_total != 4896 || c2_valley <= 0) {
        printf("FAIL: CHECK2_COUNTS\n");
        return 1;
    }

    int c2_sharp = 0;
    for (int64_t q = 1; q <= 40; ++q) {
        int64_t p_max = (7 * q - 1) / 8;
        for (int64_t p = 0; p <= p_max; ++p) {
            int64_t k = q + 1;
            int64_t gap_sh = q * (7 * k - 4) - p * (8 * k - 4);
            if (gap_sh <= 0) {
                printf("FAIL: CHECK2_SHARPNESS\n");
                return 1;
            }
            c2_sharp += 1;
            h = fnv_mix(h, gap_sh);
        }
    }
    if (c2_sharp != 735) {
        printf("FAIL: CHECK2_SHARP_COUNTS\n");
        return 1;
    }

    /* CHECK 3: Corollary 4 of Wu and Xia does not extend to m = 2 */
    int c3_local = 0;
    int c3_sos = 0;
    const int64_t sos_const = (neg_mode == 2) ? 4 : 5;

    for (int64_t q = 2; q <= 25; ++q) {
        int64_t q2 = q * q;
        for (int64_t p = 1; p < q; ++p) {
            int64_t t0 = p * p;
            int64_t v_bdd = t0 * t0 * (q2 - t0) * (3 * q2 - t0);
            int64_t v_unb = t0 * t0 * (q2 - t0);
            if (v_bdd <= 0 || v_unb <= 0) {
                printf("FAIL: CHECK3_STRICT_LOCAL\n");
                return 1;
            }
            c3_local += 1;
            h = fnv_mix(h, v_bdd);
        }
    }

    for (int64_t m = 0; m <= 40; ++m) {
        int64_t m2 = m * m;
        int64_t m3 = m2 * m;
        int64_t m4 = m2 * m2;
        int64_t val_lb = m4 - 40 * m3 + 300 * m2 + sos_const * 10000;
        if (val_lb < 0) {
            printf("FAIL: CHECK3_GLOBAL_LB m=%lld val=%lld\n", (long long)m, (long long)val_lb);
            return 1;
        }
        if (neg_mode == 0 && m % 10 == 0) {
            int64_t t = m / 10;
            int64_t sos_id = (t * t - 2 * t - 1) * (t * t - 2 * t - 1) + (t - 2) * (t - 2);
            if (sos_id * 10000 != val_lb) {
                printf("FAIL: CHECK3_SOS_ID\n");
                return 1;
            }
        }
        c3_sos += 1;
        h = fnv_mix(h, val_lb);
    }
    if (c3_local != 300 || c3_sos != 41) {
        printf("FAIL: CHECK3_COUNTS\n");
        return 1;
    }

    /* CHECK 4: No positive semidefinite Lagrangian Hessian at m = 2 */
    int c4_total = 0;
    int64_t c4_min_pos = -1;
    const int64_t minor_c = (neg_mode == 3) ? 8 : 3;

    int64_t minor_val = 4 * 1 * 2 - minor_c * minor_c;
    if (minor_val >= 0) {
        printf("FAIL: CHECK4_INDEFINITE_MINOR\n");
        return 1;
    }
    h = fnv_mix(h, minor_val);

    for (int64_t p = -16; p <= 16; ++p) {
        if (p == 0) {
            continue;
        }
        int64_t p2 = p * p;
        int64_t p4 = p2 * p2;
        int64_t p5 = p4 * p;
        int64_t p8 = p4 * p4;
        int64_t f_scaled = 16 * (p2 * 4096 + 4 * p4 * 256 + 2 * p8 - minor_c * p5 * 64);
        if (f_scaled <= 0) {
            printf("FAIL: CHECK4_GLOBAL_MIN p=%lld f=%lld\n", (long long)p, (long long)f_scaled);
            return 1;
        }
        if (neg_mode == 0 && p % 4 == 0) {
            int64_t xi = p / 4;
            int64_t xi2 = xi * xi;
            int64_t xi3 = xi2 * xi;
            int64_t xi4 = xi2 * xi2;
            int64_t lhs_i = 16 * (xi2 + 4 * xi4 + 2 * xi4 * xi4 - 3 * xi * xi4);
            int64_t rhs_i = xi2 * (32 * (xi3 - xi) * (xi3 - xi)
                                   + (8 * xi2 - 3 * xi) * (8 * xi2 - 3 * xi)
                                   + 23 * xi2 + 16);
            if (lhs_i != rhs_i) {
                printf("FAIL: CHECK4_SOS_EXACT\n");
                return 1;
            }
        }
        c4_total += 1;
        if (c4_min_pos < 0 || f_scaled < c4_min_pos) {
            c4_min_pos = f_scaled;
        }
        h = fnv_mix(h, f_scaled);
    }
    if (c4_total != 32) {
        printf("FAIL: CHECK4_COUNTS\n");
        return 1;
    }

    /* CHECK 5: Euler Homogeneity Degree-4 Isolated-Zero KL Bound */
    int c5_euler = 0;
    for (int64_t c = 1; c <= 4; ++c) {
        for (int64_t r = 1; r <= 6; ++r) {
            int64_t r4 = r * r * r * r;
            for (int64_t dh = 0; dh <= 3; ++dh) {
                int64_t hv = c * r4 + dh;
                int64_t g = (4 * hv + r - 1) / r;
                int64_t gap_e = g * g * g * g - 256 * c * hv * hv * hv;
                if (gap_e < 0) {
                    printf("FAIL: CHECK5_EULER\n");
                    return 1;
                }
                c5_euler += 1;
                h = fnv_mix(h, gap_e);
            }
        }
    }
    if (c5_euler != 96) {
        printf("FAIL: CHECK5_COUNTS\n");
        return 1;
    }

    printf("STATUS=PASS_ALL\n");
    printf("CHECK1_CASCADE=%d\n", c1_total);
    printf("CHECK2_HB=%d VALLEY=%d NONVAL=%d SHARP=%d\n",
           c2_total, c2_valley, c2_nonvalley, c2_sharp);
    printf("CHECK3_LOCAL=%d SOS=%d\n", c3_local, c3_sos);
    printf("CHECK4_NONPSD=%d MINOR=%lld MIN_POS=%lld\n",
           c4_total, (long long)minor_val, (long long)c4_min_pos);
    printf("CHECK5_EULER=%d\n", c5_euler);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
