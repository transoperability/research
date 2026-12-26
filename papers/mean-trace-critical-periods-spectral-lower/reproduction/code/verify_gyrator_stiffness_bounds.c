/*
 * Exact integer C99 verifier for period bounds of the bounded-stiffness Brownian gyrator, building on
 * Zhao-Xu, arXiv:2612.36089v1 (Eqs. (13), (41)-(42), PDF numbering).
 *
 * Byte-identical stdout with verify_gyrator_stiffness_bounds.py.
 * Clean under -O3 and -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror.
 * --negative 1 / 2 / 3 tamper tests exit with rc 1.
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

    /* CHECK 1: Exact Trace-Metric Area-to-Flux Optimality & Factor-2 Dominance */
    int c1_total = 0;
    int c1_eq = 0;
    int64_t c1_min_slack = -1;
    int c1_dom_total = 0;
    int64_t c1_min_dom_gap = -1;
    const int64_t D1 = 6;
    const int64_t D1_sq = D1 * D1;
    const int64_t bonus_c1 = (neg_mode == 1) ? 1 : 0;

    for (int64_t s1 = 2; s1 <= 12; ++s1) {
        for (int64_t s2 = 1; s2 < s1; ++s2) {
            int64_t t1 = s1 * s1;
            int64_t t2 = s2 * s2;
            int64_t sum_s = s1 + s2;
            int64_t sum_sq = sum_s * sum_s;
            int64_t dom_gap = sum_sq - 4 * s1 * s2;
            if (dom_gap != (s1 - s2) * (s1 - s2) || dom_gap <= 0) {
                printf("FAIL: CHECK1_FACTOR2_DOMINANCE\n");
                return 1;
            }
            c1_dom_total += 1;
            if (c1_min_dom_gap < 0 || dom_gap < c1_min_dom_gap) {
                c1_min_dom_gap = dom_gap;
            }
            h = fnv_mix(h, dom_gap);

            for (int64_t xn = 1; xn <= 12; ++xn) {
                for (int64_t yn = 1; yn <= 12; ++yn) {
                    int64_t r2 = xn * xn + yn * yn;
                    int64_t lhs = (t1 * D1_sq + t2 * r2) * (r2 + D1_sq);
                    int64_t rhs = 2 * xn * yn * D1_sq * (sum_sq + bonus_c1);
                    int64_t slack = lhs - rhs;
                    if (slack < 0) {
                        printf("FAIL: CHECK1_TRACE_RATIO s1=%lld s2=%lld xn=%lld yn=%lld slack=%lld\n",
                               (long long)s1, (long long)s2, (long long)xn, (long long)yn, (long long)slack);
                        return 1;
                    }
                    c1_total += 1;
                    if (slack == 0) {
                        c1_eq += 1;
                    }
                    if (c1_min_slack < 0 || slack < c1_min_slack) {
                        c1_min_slack = slack;
                    }
                    h = fnv_mix(h, slack);
                }
            }
        }
    }
    if (c1_total != 9504 || c1_eq != 8 || c1_min_slack != 0 || c1_dom_total != 66 || c1_min_dom_gap != 1) {
        printf("FAIL: CHECK1_COUNTS\n");
        return 1;
    }

    /* CHECK 2: Uniform Negative Gaussian Curvature of ds_tr^2 */
    int c2_total = 0;
    int64_t c2_min_lap_margin = -1;
    int64_t c2_min_lam_margin = -1;
    const int64_t D2 = 4;
    const int64_t D2_sq = D2 * D2;

    for (int64_t s1 = 2; s1 <= 12; ++s1) {
        for (int64_t s2 = 1; s2 < s1; ++s2) {
            int64_t t1 = s1 * s1;
            int64_t t2 = s2 * s2;
            for (int64_t xn = 1; xn <= 8; ++xn) {
                for (int64_t yn = 1; yn <= 8; ++yn) {
                    int64_t r2 = xn * xn + yn * yn;
                    int64_t rp = r2 + D2_sq;
                    int64_t lap_margin = rp * rp - 4 * yn * yn * D2_sq;
                    int64_t lam_margin = t1 * rp - (t1 * D2_sq + t2 * r2);
                    if (lap_margin < 0 || lam_margin < 0) {
                        printf("FAIL: CHECK2_TRACE_CURVATURE\n");
                        return 1;
                    }
                    c2_total += 1;
                    if (c2_min_lap_margin < 0 || lap_margin < c2_min_lap_margin) {
                        c2_min_lap_margin = lap_margin;
                    }
                    if (c2_min_lam_margin < 0 || lam_margin < c2_min_lam_margin) {
                        c2_min_lam_margin = lam_margin;
                    }
                    h = fnv_mix(h, lap_margin);
                    h = fnv_mix(h, lam_margin);
                }
            }
        }
    }
    if (c2_total != 4224 || c2_min_lap_margin <= 0 || c2_min_lam_margin <= 0) {
        printf("FAIL: CHECK2_COUNTS\n");
        return 1;
    }

    /* CHECK 3: Exact Radial Spectral Metric Curvature K_rad(r) <= -1/2 */
    int c3_total = 0;
    int64_t c3_min_gap = -1;
    const int64_t curv_coeff = (neg_mode == 2) ? 3 : 2;

    for (int64_t q = 2; q <= 60; ++q) {
        int64_t q2 = q * q;
        int64_t q3 = q2 * q;
        int64_t q4 = q2 * q2;
        for (int64_t p = 1; p < q; ++p) {
            int64_t p2 = p * p;
            int64_t p3 = p2 * p;
            int64_t p4 = p2 * p2;
            int64_t lhs = p4 - 2 * p3 * q + 6 * p2 * q2 - 2 * p * q3 + q4;
            int64_t d = q - p;
            int64_t d4 = d * d * d * d;
            int64_t rhs = d4 + curv_coeff * p * q * (p2 + q2);
            if (lhs != rhs) {
                printf("FAIL: CHECK3_RADIAL_CURVATURE_ID p=%lld q=%lld lhs=%lld rhs=%lld\n",
                       (long long)p, (long long)q, (long long)lhs, (long long)rhs);
                return 1;
            }
            int64_t gap = lhs - 2 * p * q * (p2 + q2);
            if (gap <= 0) {
                printf("FAIL: CHECK3_RADIAL_CURVATURE_POS\n");
                return 1;
            }
            c3_total += 1;
            if (c3_min_gap < 0 || gap < c3_min_gap) {
                c3_min_gap = gap;
            }
            h = fnv_mix(h, gap);
        }
    }
    if (c3_total != 1770 || c3_min_gap != 1) {
        printf("FAIL: CHECK3_COUNTS\n");
        return 1;
    }

    /* CHECK 4: Golden-Ratio Global Optimality & Fibonacci Cassini Convergents */
    int c4_total = 0;
    int64_t c4_min_p1 = -1;
    int64_t c4_min_norm = -1;
    const int64_t norm_coeff = (neg_mode == 3) ? 126 : 125;

    for (int64_t p = 1; p <= 30; ++p) {
        int64_t p2 = p * p;
        int64_t p3 = p2 * p;
        int64_t p4 = p2 * p2;
        for (int64_t d = 1; d <= 30; ++d) {
            int64_t q = p + d;
            int64_t q2 = q * q;
            int64_t p1_val = 2 * q2 * (2 * p + d) - 11 * p2 * d;
            int64_t sos_val = 3 * p3 + p * (p - d) * (p - d) + p2 * d + 7 * p * d * d + 2 * d * d * d;
            if (p1_val != sos_val || p1_val <= 0) {
                printf("FAIL: CHECK4_GOLDEN_LINEAR\n");
                return 1;
            }
            int64_t norm_val = p1_val * p1_val - norm_coeff * p4 * d * d;
            int64_t cof = q2 + 4 * p * q - p2;
            int64_t quad = p2 + p * q - q2;
            int64_t expected_norm = 4 * cof * quad * quad;
            if (norm_val < 0 || cof <= 0) {
                printf("FAIL: CHECK4_GOLDEN_NORM_SIGN p=%lld d=%lld norm=%lld\n",
                       (long long)p, (long long)d, (long long)norm_val);
                return 1;
            }
            if (neg_mode == 0 && norm_val != expected_norm) {
                printf("FAIL: CHECK4_GOLDEN_NORM_ID\n");
                return 1;
            }
            c4_total += 1;
            if (c4_min_p1 < 0 || p1_val < c4_min_p1) {
                c4_min_p1 = p1_val;
            }
            if (c4_min_norm < 0 || norm_val < c4_min_norm) {
                c4_min_norm = norm_val;
            }
            h = fnv_mix(h, p1_val);
            h = fnv_mix(h, norm_val);
        }
    }

    int64_t fibs[18];
    fibs[0] = 0;
    fibs[1] = 1;
    for (int i = 2; i < 18; ++i) {
        fibs[i] = fibs[i - 1] + fibs[i - 2];
    }
    int c4_fib_checks = 0;
    for (int n = 2; n <= 14; ++n) {
        int64_t pf = fibs[n];
        int64_t qf = fibs[n + 1];
        int64_t df = qf - pf;
        int64_t cassini = pf * pf + pf * qf - qf * qf;
        if (cassini != 1 && cassini != -1) {
            printf("FAIL: CHECK4_CASSINI\n");
            return 1;
        }
        int64_t p1_f = 2 * qf * qf * (qf + pf) - 11 * pf * pf * df;
        int64_t norm_f = p1_f * p1_f - norm_coeff * pf * pf * pf * pf * df * df;
        if (norm_f <= 0) {
            printf("FAIL: CHECK4_FIB_NORM n=%d norm=%lld\n", n, (long long)norm_f);
            return 1;
        }
        c4_fib_checks += 1;
        h = fnv_mix(h, norm_f);
    }
    if (c4_total != 900 || c4_fib_checks != 13 || c4_min_p1 != 13) {
        printf("FAIL: CHECK4_COUNTS\n");
        return 1;
    }

    /* CHECK 5: Stationary Confining Trap Positive-Definiteness & Crossover Bracket */
    int c5_trace_pd = 0;
    for (int64_t s1 = 2; s1 <= 12; ++s1) {
        for (int64_t s2 = 1; s2 < s1; ++s2) {
            int64_t det4 = (s1 * s1 + s2 * s2) * (s1 + s2) * (s1 + s2);
            if (det4 <= 0) {
                printf("FAIL: CHECK5_TRACE_PD\n");
                return 1;
            }
            c5_trace_pd += 1;
            h = fnv_mix(h, det4);
        }
    }

    int c5_hg_total = 0;
    const int64_t N_hg = 100;
    for (int64_t m = 1; m <= 199; ++m) {
        int64_t lhs_det = 4 * N_hg * N_hg - m * (4 * N_hg - m);
        int64_t rhs_det = (2 * N_hg - m) * (2 * N_hg - m);
        if (lhs_det != rhs_det || lhs_det <= 0) {
            printf("FAIL: CHECK5_HIGH_GRADIENT_DET\n");
            return 1;
        }
        c5_hg_total += 1;
        h = fnv_mix(h, lhs_det);
    }

    int c5_gold_pd = 0;
    const int64_t taus[6] = {2, 3, 4, 10, 100, 1000};
    for (int i = 0; i < 6; ++i) {
        int64_t tau = taus[i];
        int64_t gap_pd = (tau + 1) * (tau + 1) * 233 - 178 * (tau * tau + 1);
        if (gap_pd <= 0) {
            printf("FAIL: CHECK5_GOLDEN_PD\n");
            return 1;
        }
        c5_gold_pd += 1;
        h = fnv_mix(h, gap_pd);
    }

    const int64_t S_cr = 100;
    const int64_t S4 = S_cr * S_cr * S_cr * S_cr;
    const int64_t S8 = S4 * S4;
    const int64_t u_lo = 258;
    const int64_t u_hi = 259;
    const int64_t v_lo = u_lo * u_lo * u_lo * u_lo - 22 * S4;
    const int64_t v_hi = u_hi * u_hi * u_hi * u_hi - 22 * S4;
    const int64_t cr_lo_gap = 500 * S8 - v_lo * v_lo;
    const int64_t cr_hi_gap = v_hi * v_hi - 500 * S8;
    if (v_lo <= 0 || v_hi <= 0 || cr_lo_gap <= 0 || cr_hi_gap <= 0) {
        printf("FAIL: CHECK5_CROSSOVER_BRACKET\n");
        return 1;
    }
    h = fnv_mix(h, cr_lo_gap);
    h = fnv_mix(h, cr_hi_gap);

    if (c5_trace_pd != 66 || c5_hg_total != 199 || c5_gold_pd != 6) {
        printf("FAIL: CHECK5_COUNTS\n");
        return 1;
    }

    /* CHECK 6: LSE Subharmonicity Preservation */
    int c6_total = 0;
    const int64_t dvals[3] = {-3, 0, 3};
    for (int64_t a = 1; a <= 8; ++a) {
        for (int64_t b = 1; b <= 8; ++b) {
            for (int64_t g1 = 1; g1 <= 4; ++g1) {
                for (int64_t g2 = 1; g2 <= 4; ++g2) {
                    for (int di = 0; di < 3; ++di) {
                        int64_t d = dvals[di];
                        int64_t lse = (a + b) * (a * g1 + b * g2) + a * b * d * d;
                        if (lse <= 0) {
                            printf("FAIL: CHECK6_LSE\n");
                            return 1;
                        }
                        c6_total += 1;
                        h = fnv_mix(h, lse);
                    }
                }
            }
        }
    }
    if (c6_total != 3072) {
        printf("FAIL: CHECK6_COUNTS\n");
        return 1;
    }

    printf("STATUS=PASS_ALL\n");
    printf("CHECK1_TRACE_RATIO=%d EQ=%d MIN_SLACK=%lld DOM=%d MIN_DOM=%lld\n",
           c1_total, c1_eq, (long long)c1_min_slack, c1_dom_total, (long long)c1_min_dom_gap);
    printf("CHECK2_TRACE_CURV=%d MIN_LAP=%lld MIN_LAM=%lld\n",
           c2_total, (long long)c2_min_lap_margin, (long long)c2_min_lam_margin);
    printf("CHECK3_RADIAL_CURV=%d MIN_GAP=%lld\n", c3_total, (long long)c3_min_gap);
    printf("CHECK4_GOLDEN=%d FIB=%d MIN_P1=%lld MIN_NORM=%lld\n",
           c4_total, c4_fib_checks, (long long)c4_min_p1, (long long)c4_min_norm);
    printf("CHECK5_TRAPS TRACE_PD=%d HG=%d GOLD_PD=%d CR_LO=%lld CR_HI=%lld\n",
           c5_trace_pd, c5_hg_total, c5_gold_pd, (long long)cr_lo_gap, (long long)cr_hi_gap);
    printf("CHECK6_LSE=%d\n", c6_total);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
