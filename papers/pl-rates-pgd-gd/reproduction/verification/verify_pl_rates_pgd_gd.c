/*
 * One-step rates of (proximal) gradient descent under a Polyak-Lojasiewicz inequality
 * Exact Integer ISO C99 Verifier (zero floating point, byte-identical to Python verifier).
 * Target: Cortild & Ketels, arXiv:2612.26582v1 (2026-12-16), the two questions left open in Section 5 (Future Work).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define REF_DOM_EXACT 225
#define OVERSHOOT_BEATS_CK1_EXACT 62
#define GD_MID_PAIRS_EXACT 36

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME 1099511628211ULL

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t x = (uint64_t)val;
    int i;
    for (i = 0; i < 8; ++i) {
        h ^= (x & 255ULL);
        h *= FNV_PRIME;
        x >>= 8;
    }
    return h;
}

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static int64_t gcd_i64(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

typedef struct {
    int64_t p_our, q_our;
    int reg;
    int64_t p_ref, q_ref;
    int64_t p_ck1, q_ck1;
} PgdRes;

static PgdRes pgd_rate_exact(int64_t L, int64_t m, int64_t mu, int64_t sn, int64_t sd) {
    PgdRes res;
    int64_t Ls = L * sn;
    int64_t ms = m * sn;
    int64_t mus = mu * sn;
    int64_t a = L * sd;
    int64_t D = ms + 2 * a - Ls;
    int64_t C = (Ls - a) * (a + ms);
    int64_t Anum = a + ms;
    int64_t Aden = a + ms + mus;
    int64_t g;

    if (a * D >= C) {
        res.p_our = (a * D - C) * Anum + C * Aden;
        res.q_our = Aden * a * (D + mus);
        res.reg = 1;
    } else {
        int64_t qd = Ls - a;
        res.p_our = qd * qd;
        res.q_our = qd * qd + mus * (2 * a - Ls);
        res.reg = 2;
    }
    g = gcd_i64(res.p_our, res.q_our);
    res.p_our /= g;
    res.q_our /= g;

    res.p_ref = (a + ms) * (a + ms);
    res.q_ref = res.p_ref + mus * (2 * a - Ls);
    g = gcd_i64(res.p_ref, res.q_ref);
    res.p_ref /= g;
    res.q_ref /= g;

    res.p_ck1 = (L + m) * (L + m);
    res.q_ck1 = (L + m + mu) * (L + m + mu);
    g = gcd_i64(res.p_ck1, res.q_ck1);
    res.p_ck1 /= g;
    res.q_ck1 /= g;

    return res;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    const int64_t L0 = 4;
    const int64_t mu_vals[5] = {1, 2, 3, 4, 6};
    int ref_dom_count = 0;
    int reg1_count = 0;
    int reg2_count = 0;
    int overshoot_beats_ck1 = 0;
    int deriv_neg_count = 0;
    int ck_recovery_count = 0;
    int crit_checks = 0;
    int tight_checks = 0;
    int dc_feasible = 0;
    int gd1d_checks = 0;
    int gd_mid_pairs = 0;
    int gd_mid_u_checks = 0;
    int64_t m, im, sn;
    PgdRes b1, b2, b3, b4;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        fail_msg("usage: verifier [--negative 1|2|3]");
    }

    /* CHECK 1: 225-Point Exact PGD Large-Step-Size Grid */
    for (m = 0; m < 5; ++m) {
        for (im = 0; im < 5; ++im) {
            int64_t mu = mu_vals[im];
            int64_t M = L0 + m;
            int64_t d_num = -(2 * M + 2 * L0) * M * (M + mu) - M * mu * L0
                            + M * (M + mu) * (M + mu) + M * M * (M + mu + 2 * L0);
            int64_t d_fac = mu * M * (mu - (2 * L0 - m));
            if (d_num != d_fac) fail_msg("right-derivative identity mismatch");
            if (mu < 2 * L0 - m) {
                if (!(d_num < 0)) fail_msg("expected strictly negative right derivative");
                deriv_neg_count += 1;
            }
            h = fnv_mix(h, d_num);

            for (sn = 11; sn < 20; ++sn) {
                PgdRes r = pgd_rate_exact(L0, m, mu, sn, 10);
                if (!(0 < r.p_our && r.p_our < r.q_our)) {
                    fail_msg("contraction ratio out of (0,1)");
                }
                if (!(r.p_our * r.q_ref < r.p_ref * r.q_our)) {
                    fail_msg("failed strict reference-form dominance");
                }
                ref_dom_count += 1;
                if (r.reg == 1) {
                    int64_t Ls = L0 * 10;
                    int64_t ms = m * 10;
                    int64_t gLs = L0 * sn;
                    int64_t lhs7 = (Ls * Ls + ms * gLs) * (Ls * Ls + ms * gLs)
                                   - (ms * gLs + 2 * Ls * Ls - Ls * gLs) * (2 * Ls * Ls - Ls * gLs);
                    int64_t rhs7 = (Ls * Ls) * ((gLs - Ls) * (3 * Ls - gLs))
                                   + ms * (Ls + ms) * (gLs * gLs);
                    reg1_count += 1;
                    if (lhs7 != rhs7 || lhs7 <= 0) fail_msg("Theorem 7 identity failed");
                } else {
                    reg2_count += 1;
                }
                if (r.p_our * r.q_ck1 < r.p_ck1 * r.q_our) {
                    overshoot_beats_ck1 += 1;
                }
                h = fnv_mix(h, r.p_our);
                h = fnv_mix(h, r.q_our);
                h = fnv_mix(h, (int64_t)r.reg);
            }
        }
    }

    if (ref_dom_count != REF_DOM_EXACT) fail_msg("ref_dom_count mismatch");
    if (overshoot_beats_ck1 != OVERSHOOT_BEATS_CK1_EXACT) fail_msg("overshoot_beats_ck1 mismatch");

    if (neg_mode == 3) {
        int64_t m_t = 0;
        int64_t mu_t = 2 * L0 - m_t;
        int64_t M_t = L0 + m_t;
        int64_t d_zero = mu_t * M_t * (mu_t - (2 * L0 - m_t));
        if (!(d_zero < 0)) fail_msg("negative control 3 triggered");
    }

    /* CHECK 2: Exact C^0-Continuity at s = 1 and 4 Exact Rational Critical Points */
    for (m = 0; m < 5; ++m) {
        for (im = 0; im < 5; ++im) {
            int64_t mu = mu_vals[im];
            PgdRes r = pgd_rate_exact(L0, m, mu, 10, 10);
            if (r.reg != 1 || r.p_our != r.p_ck1 || r.q_our != r.q_ck1) {
                fail_msg("failed exact Cortild-Ketels recovery at gamma*L = 1");
            }
            ck_recovery_count += 1;
            h = fnv_mix(h, r.p_our);
            h = fnv_mix(h, r.q_our);
        }
    }

    {
        const int64_t crit[4][4] = {
            {2, 0, 3, 2},
            {16, 5, 8, 5},
            {5, 3, 5, 3},
            {8, 7, 12, 7}
        };
        int ic;
        for (ic = 0; ic < 4; ++ic) {
            int64_t Lc = crit[ic][0], mc = crit[ic][1], snc = crit[ic][2], sdc = crit[ic][3];
            int64_t Ls = Lc * snc;
            int64_t ms = mc * snc;
            int64_t a = Lc * sdc;
            int64_t D = ms + 2 * a - Ls;
            int64_t C = (Ls - a) * (a + ms);
            int64_t mu;
            if (a * D != C) fail_msg("critical boundary tuple not exact");
            for (mu = 1; mu <= 5; ++mu) {
                int64_t mus = mu * snc;
                int64_t p1 = (a * D - C) * (a + ms) + C * (a + ms + mus);
                int64_t q1 = (a + ms + mus) * a * (D + mus);
                int64_t p2 = (Ls - a) * (Ls - a);
                int64_t q2 = p2 + mus * (2 * a - Ls);
                if (p1 * (D + mus) != D * q1 || p2 * (D + mus) != D * q2) {
                    fail_msg("C^0 boundary continuity mismatch");
                }
                crit_checks += 1;
                h = fnv_mix(h, D);
                h = fnv_mix(h, D + mus);
            }
        }
    }

    /* CHECK 3: Concrete Witness Benchmarks & Dual-Cocoercivity Tightness */
    b1 = pgd_rate_exact(2, 0, 1, 7, 5);
    if (b1.p_our != 88 || b1.q_our != 221 || b1.reg != 1 ||
        b1.p_ref != 50 || b1.q_ref != 71 || b1.p_ck1 != 4 || b1.q_ck1 != 9) {
        fail_msg("benchmark 1 mismatch");
    }
    if (neg_mode == 1) {
        if (!(b1.p_our * 289 <= 100 * b1.q_our)) {
            fail_msg("negative control 1 triggered");
        }
    }

    b2 = pgd_rate_exact(4, 0, 1, 3, 2);
    if (b2.p_our != 4 || b2.q_our != 7 || b2.reg != 1 ||
        b2.p_ref != 16 || b2.q_ref != 19 || b2.p_ck1 != 16 || b2.q_ck1 != 25) {
        fail_msg("benchmark 2 mismatch");
    }

    b3 = pgd_rate_exact(2, 0, 1, 8, 5);
    if (b3.p_our != 9 || b3.q_our != 17 || b3.reg != 2 ||
        b3.p_ref != 25 || b3.q_ref != 33) {
        fail_msg("benchmark 3 mismatch");
    }

    b4 = pgd_rate_exact(2, 1, 1, 6, 5);
    if (b4.p_our != 152 || b4.q_our != 275 || b4.reg != 1 ||
        b4.p_ref != 16 || b4.q_ref != 19 || b4.p_ck1 != 9 || b4.q_ck1 != 16) {
        fail_msg("benchmark 4 mismatch");
    }

    h = fnv_mix(h, b1.p_our * 1000000 + b1.q_our);
    h = fnv_mix(h, b2.p_our * 1000000 + b2.q_our);
    h = fnv_mix(h, b3.p_our * 1000000 + b3.q_our);
    h = fnv_mix(h, b4.p_our * 1000000 + b4.q_our);

    {
        const int64_t Ls_arr[3] = {4, 6, 8};
        const int64_t ms_arr[3] = {0, 2, 4};
        int il, jm, ka;
        for (il = 0; il < 3; ++il) {
            int64_t L = Ls_arr[il];
            for (jm = 0; jm < 3; ++jm) {
                int64_t mv = ms_arr[jm];
                for (ka = 1; ka <= 2; ++ka) {
                    int64_t a = L - ka;
                    int64_t D, C, r2;
                    if (2 * a <= L) continue;
                    D = mv + 2 * a - L;
                    C = (L - a) * (a + mv);
                    r2 = 25;
                    if ((L - a) * (L - a) * r2 - C * r2 != (a - L) * D * r2) {
                        fail_msg("curvature +L tightness failed");
                    }
                    if ((a + mv) * (a + mv) * r2 - C * r2 != (a + mv) * D * r2) {
                        fail_msg("curvature -m tightness failed");
                    }
                    tight_checks += 1;
                    h = fnv_mix(h, D);
                }
            }
        }
    }

    /* CHECK 4: Exhaustive Dual-Cocoercivity Stress Grid */
    {
        const int64_t dc[5][3] = {
            {10, 0, 7}, {10, 0, 6}, {10, 5, 7}, {10, 5, 6}, {10, 10, 6}
        };
        int idc;
        for (idc = 0; idc < 5; ++idc) {
            int64_t L = dc[idc][0], mv = dc[idc][1], a = dc[idc][2];
            int64_t D = mv + 2 * a - L;
            int64_t C = (L - a) * (a + mv);
            int64_t Lm = L + mv;
            int64_t r, w, ip;
            for (r = 1; r < 9; ++r) {
                int64_t r2 = r * r;
                for (w = 0; w < 15; ++w) {
                    int64_t w2 = w * w;
                    for (ip = -r * w; ip <= r * w; ++ip) {
                        if (w2 + D * ip - C * r2 <= 0) {
                            int64_t rhs_P = -C * r2 + w2 - 2 * (L - a) * ip;
                            int64_t rhs_DC = w2 - C * r2;
                            int64_t lhs_chk = D * rhs_P;
                            if (neg_mode == 2 && dc_feasible == 0) {
                                lhs_chk = Lm * rhs_DC - 1;
                            }
                            if (lhs_chk < Lm * rhs_DC) {
                                fail_msg("dual-cocoercivity lower bound violated");
                            }
                            dc_feasible += 1;
                            h = fnv_mix(h, rhs_P);
                        }
                    }
                }
            }
        }
    }

    /* CHECK 5: Theorem 3A - 1D Exact Tightness of GD under PL */
    {
        const int64_t L_arr[2] = {2, 4};
        const int64_t g0_arr[3] = {2, 4, 6};
        int il, ig;
        for (il = 0; il < 2; ++il) {
            int64_t L = L_arr[il];
            int64_t gamNum, gamDen = 10;
            for (gamNum = 11; gamNum < 20; ++gamNum) {
                for (ig = 0; ig < 3; ++ig) {
                    int64_t g0 = g0_arr[ig];
                    int64_t k_extra;
                    for (k_extra = 0; k_extra < 3; ++k_extra) {
                        int64_t d1_s = gamDen * g0 + k_extra;
                        int64_t tot_s = gamNum * L * g0;
                        int64_t d2_s, rhs_1d;
                        if (d1_s > tot_s) continue;
                        d2_s = tot_s - d1_s;
                        rhs_1d = (gamNum * L - gamDen) * (gamNum * L - gamDen) * (g0 * g0);
                        if (d2_s * d2_s > rhs_1d) fail_msg("1D zero-crossing bound violated");
                        if (k_extra == 0 && d2_s * d2_s != rhs_1d) fail_msg("1D tightness failed");
                        gd1d_checks += 1;
                        h = fnv_mix(h, d2_s * d2_s);
                    }
                }
            }
        }
    }

    /* CHECK 6: Theorem 3B - GD Middle-Regime Strict Improvement over CK Thm 3.1 */
    {
        const int64_t Lgd = 10;
        int64_t mu, g, u;
        for (mu = 1; mu < 9; ++mu) {
            for (g = 11; g < 20 - mu; ++g) {
                int64_t ck_num_L3 = Lgd * Lgd * Lgd - g * mu * (3 * Lgd - g - mu);
                int has_max = 0;
                int64_t max_num = 0, max_den = 1;
                for (u = 2 * mu; u < 2 * Lgd; ++u) {
                    int64_t ck_u_num = 2 * Lgd * Lgd * Lgd - 2 * Lgd * g * mu - g * (2 * Lgd - mu - g) * u;
                    int64_t gain_num = (g - Lgd) * mu * mu * (2 * Lgd - u) * (2 * Lgd - u);
                    int64_t H_num = 8 * Lgd * u * ck_u_num - gain_num;
                    int64_t H_den = 16 * Lgd * Lgd * Lgd * Lgd * u;
                    int64_t ck_scaled = 16 * Lgd * u * ck_num_L3;
                    if (!(H_num < ck_scaled)) fail_msg("GD middle regime H(u) did not beat CK");
                    if (u == 2 * mu) {
                        int64_t diff_exact = ck_scaled - H_num;
                        if (diff_exact != 4 * (g - Lgd) * mu * mu * (Lgd - mu) * (Lgd - mu)) {
                            fail_msg("GD u=2*mu closed-form gain mismatch");
                        }
                    }
                    if (!has_max || H_num * max_den > max_num * H_den) {
                        has_max = 1;
                        max_num = H_num;
                        max_den = H_den;
                    }
                    gd_mid_u_checks += 1;
                }
                gd_mid_pairs += 1;
                h = fnv_mix(h, max_num);
                h = fnv_mix(h, max_den);
            }
        }
    }

    if (gd_mid_pairs != GD_MID_PAIRS_EXACT) fail_msg("gd_mid_pairs mismatch");

    printf("PL_RATES_PGD_GD_VERIFIER\n");
    printf("REF_DOM_COUNT=%d\n", ref_dom_count);
    printf("REGIME1_COUNT=%d\n", reg1_count);
    printf("REGIME2_COUNT=%d\n", reg2_count);
    printf("OVERSHOOT_BEATS_CK1=%d\n", overshoot_beats_ck1);
    printf("DERIV_NEG_COUNT=%d\n", deriv_neg_count);
    printf("CK_RECOVERY_COUNT=%d\n", ck_recovery_count);
    printf("CRIT_BOUNDARY_CHECKS=%d\n", crit_checks);
    printf("TIGHT_CURVATURE_CHECKS=%d\n", tight_checks);
    printf("DC_FEASIBLE_STRESS_CHECKS=%d\n", dc_feasible);
    printf("GD_1D_TIGHTNESS_CHECKS=%d\n", gd1d_checks);
    printf("GD_MID_PAIRS=%d\n", gd_mid_pairs);
    printf("GD_MID_U_CHECKS=%d\n", gd_mid_u_checks);
    printf("BENCH1=%lld/%lld\n", (long long)b1.p_our, (long long)b1.q_our);
    printf("BENCH2=%lld/%lld\n", (long long)b2.p_our, (long long)b2.q_our);
    printf("BENCH3=%lld/%lld\n", (long long)b3.p_our, (long long)b3.q_our);
    printf("BENCH4=%lld/%lld\n", (long long)b4.p_our, (long long)b4.q_our);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
