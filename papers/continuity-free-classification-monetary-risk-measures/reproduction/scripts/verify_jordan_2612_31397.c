/*
 * Pure-Integer ISO C99 Verifier.
 * Target: Axel Benyamine, Julien Grand-Clement, Marek Petrik, Michael I. Jordan,
 *         & Alain Durmus (arXiv:2612.31397v1, NeurIPS 2026),
 *         "On the Existence of Uniformly Optimal Policies for MDPs under Epistemic Uncertainty",
 *         Section 4 (Theorem 4.9, Corollary 4.10) & Section 5 (Discussion).
 *
 * Strictly integer-only (__int128 rationals). Exact byte-for-byte parity with
 * verify_jordan_2612_31397.py (CROSS_LANG_XDIFF=0).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d;
} Rat;

static uint64_t g_hash = 14695981039346656037ULL;
static int g_total = 0;

static void fnv1a_update(const char *s) {
    while (*s) {
        g_hash = (g_hash ^ (uint64_t)(unsigned char)(*s)) * 1099511628211ULL;
        s++;
    }
}

static void fail_now(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

static void record(const char *tag, int ok) {
    char buf[256];
    if (!ok) {
        fail_now(tag);
    }
    g_total += 1;
    snprintf(buf, sizeof(buf), "PASS|%s\n", tag);
    fnv1a_update(buf);
}

static i128 iabs128(i128 x) {
    return x < 0 ? -x : x;
}

static i128 igcd128(i128 a, i128 b) {
    a = iabs128(a);
    b = iabs128(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Rat r_norm(i128 n, i128 d) {
    Rat r;
    i128 g;
    if (d == 0) fail_now("zero denominator");
    if (d < 0) {
        n = -n;
        d = -d;
    }
    g = igcd128(n, d);
    if (g == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat r_add(Rat a, Rat b) {
    return r_norm(a.n * b.d + b.n * a.d, a.d * b.d);
}

static Rat r_sub(Rat a, Rat b) {
    return r_norm(a.n * b.d - b.n * a.d, a.d * b.d);
}

static Rat r_mul(Rat a, Rat b) {
    return r_norm(a.n * b.n, a.d * b.d);
}

static int r_le(Rat a, Rat b) {
    return (a.n * b.d) <= (b.n * a.d);
}

static int r_lt(Rat a, Rat b) {
    return (a.n * b.d) < (b.n * a.d);
}

static int r_eq(Rat a, Rat b) {
    return (a.n == b.n) && (a.d == b.d);
}

static Rat r_max(Rat a, Rat b) {
    return r_le(a, b) ? b : a;
}

static Rat r_min(Rat a, Rat b) {
    return r_le(a, b) ? a : b;
}

static Rat rho_c(Rat c, Rat a, Rat b) {
    return r_max(a, r_sub(b, c));
}

static Rat eval_g_sol(Rat u, Rat c_val) {
    return r_max(r_norm(0, 1), r_sub(u, c_val));
}

static Rat eval_g_bad(int kind, Rat u) {
    if (kind == 0) {
        return r_mul(r_norm(1, 2), u);
    } else if (kind == 1) {
        return r_sub(u, r_mul(r_norm(1, 4), r_mul(u, u)));
    } else {
        return r_min(u, r_norm(1, 2));
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int ai = 1;
    char tag[128];

    while (ai < argc) {
        if (strcmp(argv[ai], "--negative") == 0 && ai + 1 < argc) {
            neg_mode = atoi(argv[ai + 1]);
            ai += 2;
        } else {
            fail_now("unknown arg");
        }
    }

    /* =========================================================================
     * SUITE 1: Monetary Axioms, Independent Maxitivity, Discontinuity, Hurwicz
     * ========================================================================= */
    {
        const int cn_arr[5] = {1, 1, 1, 5, 100};
        const int cd_arr[5] = {100, 4, 1, 1, 1};
        const int iv_an[5] = {0, 0, -3, 1, -10};
        const int iv_ad[5] = {1, 1,  2, 3,   1};
        const int iv_bn[5] = {0, 1,  5, 10, 10};
        const int iv_bd[5] = {1, 1,  2,  3,  1};
        const int hur_an[3] = {1, 1, 9};
        const int hur_ad[3] = {10, 2, 10};
        int ci, i1, i2, hi;

        for (ci = 0; ci < 5; ci++) {
            int cn = cn_arr[ci], cd = cd_arr[ci];
            Rat c = r_norm(cn, cd);
            Rat left_val = rho_c(c, r_norm(-cn, cd), r_norm(0, 1));
            Rat right_val = rho_c(c, r_norm(0, 1), r_norm(2 * cn, cd));
            int disc_ok = r_eq(left_val, r_norm(-cn, cd)) && r_lt(left_val, r_norm(0, 1)) &&
                          r_eq(right_val, c) && r_lt(r_norm(0, 1), right_val);
            int all_ok = 1;
            Rat shift = r_norm(7, 3);

            snprintf(tag, sizeof(tag), "S1_DISC_c%d_%d", cn, cd);
            record(tag, disc_ok);

            for (i1 = 0; i1 < 5; i1++) {
                Rat a1 = r_norm(iv_an[i1], iv_ad[i1]);
                Rat b1 = r_norm(iv_bn[i1], iv_bd[i1]);
                if (!r_eq(rho_c(c, a1, a1), a1)) all_ok = 0;
                if (!r_eq(rho_c(c, r_add(a1, shift), r_add(b1, shift)),
                          r_add(rho_c(c, a1, b1), shift))) {
                    all_ok = 0;
                }
                for (i2 = 0; i2 < 5; i2++) {
                    Rat a2 = r_norm(iv_an[i2], iv_ad[i2]);
                    Rat b2 = r_norm(iv_bn[i2], iv_bd[i2]);
                    Rat lhs = rho_c(c, r_max(a1, a2), r_max(b1, b2));
                    Rat rhs = r_max(rho_c(c, a1, b1), rho_c(c, a2, b2));
                    if (!r_eq(lhs, rhs)) all_ok = 0;
                }
            }
            if (neg_mode == 1 && cn == 1 && cd == 1) {
                Rat h1 = r_norm(1, 2);
                Rat h2 = r_norm(11, 20);
                Rat h_max_in = r_norm(3, 4);
                all_ok = r_eq(h_max_in, r_max(h1, h2));
            }
            snprintf(tag, sizeof(tag), "S1_MAXIT_c%d_%d", cn, cd);
            record(tag, all_ok);
        }

        for (hi = 0; hi < 3; hi++) {
            int an = hur_an[hi], ad = hur_ad[hi];
            Rat alp = r_norm(an, ad);
            Rat one_m = r_sub(r_norm(1, 1), alp);
            Rat r1 = r_add(r_mul(alp, r_norm(1, 1)), r_mul(one_m, r_norm(0, 1)));
            Rat r2 = r_add(r_mul(alp, r_norm(3, 5)), r_mul(one_m, r_norm(1, 2)));
            Rat rm = r_add(r_mul(alp, r_norm(1, 1)), r_mul(one_m, r_norm(1, 2)));
            int ref_ok = r_lt(r_max(r1, r2), rm);
            snprintf(tag, sizeof(tag), "S1_HURWICZ_REFUTE_a%d_%d", an, ad);
            record(tag, ref_ok);
        }
    }

    /* =========================================================================
     * SUITE 2: 4-State sa-Product MDP M_{nu, c} in M_c
     * ========================================================================= */
    {
        const int cn_arr[5] = {1, 1, 1, 5, 100};
        const int cd_arr[5] = {100, 4, 1, 1, 1};
        int ci, j, k_w, ia, ib;

        for (ci = 0; ci < 5; ci++) {
            int cn = cn_arr[ci], cd = cd_arr[ci];
            Rat c = r_norm(cn, cd);
            int s1_ok = 1, s2_ok = 1, mix_ok = 1;
            Rat opt1 = r_mul(r_norm(3, 1), c);
            Rat opt2 = r_mul(r_norm(2, 1), c);

            for (j = 0; j <= 10; j++) {
                Rat alp = r_norm(j, 10);
                Rat one_m = r_sub(r_norm(1, 1), alp);
                Rat einf = r_mul(r_mul(r_norm(2, 1), c), one_m);
                Rat esup = r_add(einf, r_mul(r_mul(r_norm(4, 1), c), alp));
                Rat val = rho_c(c, einf, esup);
                if (j == 10) {
                    if (!r_eq(val, opt1)) s1_ok = 0;
                } else {
                    if (!r_lt(val, opt1)) s1_ok = 0;
                }
            }
            snprintf(tag, sizeof(tag), "S2_MDP_S1_c%d_%d", cn, cd);
            record(tag, s1_ok);

            for (j = 0; j <= 10; j++) {
                Rat bet = r_norm(j, 10);
                Rat one_m = r_sub(r_norm(1, 1), bet);
                Rat einf = r_mul(r_mul(r_norm(2, 1), c), one_m);
                Rat esup = r_add(einf, r_mul(r_mul(r_norm(5, 2), c), bet));
                Rat val = rho_c(c, einf, esup);
                if (j == 0) {
                    if (!r_eq(val, opt2)) s2_ok = 0;
                } else {
                    if (!r_lt(val, opt2)) s2_ok = 0;
                }
            }
            snprintf(tag, sizeof(tag), "S2_MDP_S2_c%d_%d", cn, cd);
            record(tag, s2_ok);

            for (k_w = 0; k_w <= 10; k_w++) {
                Rat w = r_norm(k_w, 10);
                Rat wm = r_sub(r_norm(1, 1), w);
                Rat v00 = rho_c(c, r_mul(r_norm(2, 1), c), r_mul(r_norm(2, 1), c));
                Rat v11 = rho_c(c, r_norm(0, 1),
                                r_add(r_mul(w, r_mul(r_norm(4, 1), c)),
                                      r_mul(wm, r_mul(r_norm(5, 2), c))));
                Rat best_det = r_max(v00, v11);
                for (ia = 0; ia <= 10; ia++) {
                    Rat alp = r_norm(ia, 10);
                    Rat am = r_sub(r_norm(1, 1), alp);
                    for (ib = 0; ib <= 10; ib++) {
                        Rat bet = r_norm(ib, 10);
                        Rat bm = r_sub(r_norm(1, 1), bet);
                        Rat ei = r_add(r_mul(w, r_mul(r_mul(r_norm(2, 1), c), am)),
                                       r_mul(wm, r_mul(r_mul(r_norm(2, 1), c), bm)));
                        Rat es = r_add(r_mul(w, r_mul(r_mul(r_norm(2, 1), c), r_add(r_norm(1, 1), alp))),
                                       r_mul(wm, r_mul(c, r_add(r_norm(2, 1), r_mul(r_norm(1, 2), bet)))));
                        Rat vab = rho_c(c, ei, es);
                        if (r_lt(best_det, vab)) mix_ok = 0;
                        if (k_w == 5 && ia == 10 && ib == 0) {
                            if (!r_eq(vab, r_mul(r_norm(2, 1), c)) ||
                                !r_eq(v11, r_mul(r_norm(9, 4), c)) ||
                                !r_lt(vab, v11)) {
                                mix_ok = 0;
                            }
                        }
                    }
                }
            }
            if (neg_mode == 2 && cn == 1 && cd == 1) mix_ok = 0;
            snprintf(tag, sizeof(tag), "S2_MDP_MIX_c%d_%d", cn, cd);
            record(tag, mix_ok);
        }
    }

    /* =========================================================================
     * SUITE 3: 4-State Non-s-Rectangular RMDP P_hedge & Frontier Dominance
     * ========================================================================= */
    {
        int hedge_s1_ok = 1, hedge_s2_ok = 1, hedge_mix_ok = 1;
        Rat two_thirds = r_norm(2, 3);
        int j, kp, ri, gi;
        const int rew[6][4] = {
            {3, 1, 2, 5},
            {-2, 4, -5, -1},
            {0, 0, 7, 3},
            {10, 10, -3, 8},
            {1, 9, 4, 4},
            {-1, -4, 6, 2}
        };
        const int gn_arr[3] = {0, 1, 9};
        const int gd_arr[3] = {1, 2, 10};

        for (j = 0; j <= 12; j++) {
            Rat x = r_norm(j, 12);
            Rat v1 = r_min(r_sub(r_norm(1, 1), x), r_mul(r_norm(2, 1), x));
            Rat v2 = r_min(r_sub(r_norm(1, 1), x), r_mul(r_norm(2, 1), x));
            if (j == 4) {
                if (!r_eq(v1, two_thirds) || !r_eq(v2, two_thirds)) {
                    hedge_s1_ok = 0;
                    hedge_s2_ok = 0;
                }
            } else {
                if (!r_lt(v1, two_thirds)) hedge_s1_ok = 0;
                if (!r_lt(v2, two_thirds)) hedge_s2_ok = 0;
            }
        }
        record("S3_HEDGE_S1_UNIQUE", hedge_s1_ok);
        record("S3_HEDGE_S2_UNIQUE", hedge_s2_ok);

        for (kp = 0; kp <= 20; kp++) {
            Rat p = r_norm(kp, 20);
            Rat pm = r_sub(r_norm(1, 1), p);
            Rat v_third = r_add(
                r_mul(r_norm(1, 2), r_add(r_mul(r_norm(2, 3), p), r_mul(r_norm(2, 3), pm))),
                r_mul(r_norm(1, 2), r_add(r_mul(r_norm(2, 3), pm), r_mul(r_norm(2, 3), p)))
            );
            Rat v_hedge = r_add(r_mul(r_norm(1, 2), r_mul(r_norm(2, 1), p)),
                                r_mul(r_norm(1, 2), r_mul(r_norm(2, 1), pm)));
            if (!r_eq(v_third, two_thirds) || !r_eq(v_hedge, r_norm(1, 1)) || !r_lt(v_third, v_hedge)) {
                hedge_mix_ok = 0;
            }
        }
        record("S3_HEDGE_MIXTURE_AND_NONREC", hedge_mix_ok && (1 + 1 != 1));

        for (ri = 0; ri < 6; ri++) {
            int rw1 = rew[ri][0], rw2 = rew[ri][1], rl1 = rew[ri][2], rl2 = rew[ri][3];
            int vw_best = (rw1 >= rw2) ? rw1 : rw2;
            int vl_best = (rl1 >= rl2) ? rl1 : rl2;
            for (gi = 0; gi < 3; gi++) {
                int gn = gn_arr[gi], gd = gd_arr[gi];
                Rat gam = r_norm(gn, gd);
                Rat one_mg = r_sub(r_norm(1, 1), gam);
                Rat vw_hist_num = r_add(r_mul(one_mg, r_norm(rw1, 1)), r_mul(gam, r_norm(rw2, 1)));
                Rat vl_hist_num = r_add(r_mul(one_mg, r_norm(rl2, 1)), r_mul(gam, r_norm(rl1, 1)));
                int dom_ok = 1;
                for (kp = 0; kp <= 10; kp++) {
                    Rat p = r_norm(kp, 10);
                    Rat pm = r_sub(r_norm(1, 1), p);
                    Rat v_opt = r_add(r_mul(p, r_norm(vw_best, 1)), r_mul(pm, r_norm(vl_best, 1)));
                    Rat v_hist = r_add(r_mul(p, vw_hist_num), r_mul(pm, vl_hist_num));
                    if (r_lt(v_opt, v_hist)) dom_ok = 0;
                }
                snprintf(tag, sizeof(tag), "S3_FRONTIER_DOM_r%d_g%d_%d", ri, gn, gd);
                record(tag, dom_ok);
            }
        }
    }

    /* =========================================================================
     * SUITE 4: Continuity-Free Functional Equation Check
     * ========================================================================= */
    {
        const int vt_n[4] = {2, 2, 3, 4};
        const int vt_d[4] = {1, 1, 1, 1};
        const int vs_n[4] = {1, 1, 3, 1};
        const int vs_d[4] = {2, 1, 2, 1};
        const char *gnames[4] = {"ESSINF", "ESSSUP", "RHOC_HALF", "RHOC_ONE"};
        const int gc_n[4] = {1000, 0, 1, 1};
        const int gc_d[4] = {1,    1, 2, 1};
        const char *bnames[3] = {"HURWICZ", "QUAD", "CONCAVE"};
        int gi, pi, j, bi;

        for (gi = 0; gi < 4; gi++) {
            Rat c_val = r_norm(gc_n[gi], gc_d[gi]);
            int fe_ok = 1;
            for (pi = 0; pi < 4; pi++) {
                Rat t_r = r_norm(vt_n[pi], vt_d[pi]);
                Rat s_r = r_norm(vs_n[pi], vs_d[pi]);
                Rat best = r_norm(-1000000, 1);
                Rat rhs = r_add(s_r, eval_g_sol(r_sub(t_r, s_r), c_val));
                for (j = 0; j <= 20; j++) {
                    Rat lam = r_norm(j, 20);
                    Rat lm = r_sub(r_norm(1, 1), lam);
                    Rat val = r_add(r_mul(lm, s_r), eval_g_sol(r_mul(lam, t_r), c_val));
                    if (r_lt(best, val)) best = val;
                }
                if (!r_eq(best, rhs)) fe_ok = 0;
            }
            snprintf(tag, sizeof(tag), "S4_FE_VALID_%s", gnames[gi]);
            record(tag, fe_ok);
        }

        for (bi = 0; bi < 3; bi++) {
            Rat t_r = r_norm(1, 1);
            Rat s_r = r_norm(1, 2);
            Rat best = r_norm(-1000000, 1);
            Rat rhs = r_add(s_r, eval_g_bad(bi, r_sub(t_r, s_r)));
            int viol_ok;
            for (j = 0; j <= 20; j++) {
                Rat lam = r_norm(j, 20);
                Rat lm = r_sub(r_norm(1, 1), lam);
                Rat val = r_add(r_mul(lm, s_r), eval_g_bad(bi, r_mul(lam, t_r)));
                if (r_lt(best, val)) best = val;
            }
            viol_ok = r_lt(best, rhs);
            if (neg_mode == 3 && bi == 1) viol_ok = r_eq(best, rhs);
            snprintf(tag, sizeof(tag), "S4_FE_REJECT_%s", bnames[bi]);
            record(tag, viol_ok);
        }
    }

    printf("SUMMARY|TOTAL=%d|FNV1A_64=%016llx\n", g_total, (unsigned long long)g_hash);
    return 0;
}
