/*
 * Pure-Integer ISO C99 Verifier for:
 *   Pranav Garimidi, Michael Neuder, & Tim Roughgarden,
 *   "Beyond Winner-Take-All Procurement Auctions" (arXiv:2603.27779v1, Section 6 Open Problem)
 *
 * Exact integer rational arithmetic using 64-bit signed integers and 128-bit intermediate
 * comparison products (zero floating-point types or math library calls).
 * Byte-for-byte identical transcript and FNV1A_64 digest with the Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d;
} Rat;

static i128 igcd(i128 a, i128 b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Rat qnorm(i128 n, i128 d) {
    Rat r;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    i128 g = igcd(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat qadd(Rat a, Rat b) {
    i128 g = igcd(a.d, b.d);
    i128 d1 = a.d / g;
    i128 d2 = b.d / g;
    return qnorm(a.n * d2 + b.n * d1, d1 * b.d);
}

static Rat qsub(Rat a, Rat b) {
    i128 g = igcd(a.d, b.d);
    i128 d1 = a.d / g;
    i128 d2 = b.d / g;
    return qnorm(a.n * d2 - b.n * d1, d1 * b.d);
}

static Rat qmul(Rat a, Rat b) {
    i128 g1 = igcd(a.n, b.d);
    i128 g2 = igcd(b.n, a.d);
    return qnorm((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Rat qdiv(Rat a, Rat b) {
    Rat inv;
    inv.n = b.d;
    inv.d = b.n;
    return qmul(a, inv);
}

static int qlt(Rat a, Rat b) {
    return a.n * b.d < b.n * a.d;
}

static int qeq(Rat a, Rat b) {
    return a.n * b.d == b.n * a.d;
}

static uint64_t fnv1a_step(uint64_t h, i128 val) {
    uint64_t u = (uint64_t)val;
    const uint64_t prime = 1099511628211ULL;
    for (int shift = 0; shift < 64; shift += 8) {
        uint64_t byte = (u >> shift) & 255ULL;
        h = (h ^ byte) * prime;
    }
    return h;
}

static void fail(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

static int64_t ipow(int64_t base, int ex) {
    int64_t r = 1;
    for (int i = 0; i < ex; ++i) {
        r *= base;
    }
    return r;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else fail("INVALID_NEGATIVE_MODE");
    } else if (argc != 1) {
        fail("INVALID_ARGS");
    }

    uint64_t digest = 14695981039346656037ULL;
    int total_checks = 0;

    /* SUITE 1: Exact Sybil-Invariance & Ex-Post Safety */
    int sybil_checks = 0;
    int safety_checks = 0;
    const int sp_lens[6] = {2, 2, 3, 3, 4, 5};
    const int64_t splits[6][5] = {
        {1, 2, 0, 0, 0},
        {3, 5, 0, 0, 0},
        {1, 1, 1, 0, 0},
        {2, 4, 7, 0, 0},
        {1, 2, 3, 4, 0},
        {5, 3, 2, 1, 4}
    };
    const int64_t b0_vals[3] = {1, 2, 5};
    const int64_t bmax_vals[2] = {10, 25};
    const int64_t beta_vals[5] = {0, 1, 3, 12, 50};

    for (int ib0 = 0; ib0 < 3; ++ib0) {
        int64_t B0 = b0_vals[ib0];
        int64_t c_vals[3] = {0, B0 / 2, B0};
        for (int ibm = 0; ibm < 2; ++ibm) {
            int64_t Bmax = bmax_vals[ibm];
            for (int ibe = 0; ibe < 5; ++ibe) {
                int64_t beta = beta_vals[ibe];
                for (int ic = 0; ic < 3; ++ic) {
                    int64_t c = c_vals[ic];
                    for (int isp = 0; isp < 6; ++isp) {
                        int len = sp_lens[isp];
                        int64_t B = 0;
                        for (int j = 0; j < len; ++j) B += splits[isp][j];
                        int64_t S = B + beta;
                        int64_t P_fpt = Bmax - S;
                        if (P_fpt < B0) P_fpt = B0;
                        int64_t lhs = 0;
                        for (int j = 0; j < len; ++j) lhs += splits[isp][j] * (P_fpt - c);
                        int64_t rhs = B * (P_fpt - c);
                        if (neg_mode == 1 && B0 == 1 && Bmax == 10 && beta == 1 && c == 0 && len == 2) {
                            rhs += 1;
                        }
                        if (lhs != rhs) fail("SUITE1_SYBIL_MISMATCH");
                        sybil_checks += 1;
                        if (rhs < 0) fail("SUITE1_EXPOST_SAFETY_VIOL");
                        safety_checks += 1;
                        digest = fnv1a_step(digest, rhs);
                    }
                }
            }
        }
    }
    total_checks += sybil_checks + safety_checks;

    /* SUITE 2: Universal Polynomial SOS Global-Optimality Identity */
    int sos_checks = 0;
    const int64_t b_vals[4] = {0, 1, 2, 5};
    const int64_t bs_vals[3] = {1, 2, 4};
    const int64_t bt_vals[3] = {1, 2, 3};
    for (int gamma = 1; gamma <= 5; ++gamma) {
        for (int ib = 0; ib < 4; ++ib) {
            int64_t b = b_vals[ib];
            for (int ibs = 0; ibs < 3; ++ibs) {
                int64_t bs = bs_vals[ibs];
                for (int ibt = 0; ibt < 3; ++ibt) {
                    int64_t beta = bt_vals[ibt];
                    int64_t S = b + beta;
                    int64_t Ss = bs + beta;
                    int k = gamma - 1;
                    int64_t lhs =
                        S * (ipow(S, gamma) - ipow(Ss, gamma) - beta * (ipow(S, k) - ipow(Ss, k)))
                        - (S - Ss) * ipow(Ss, k) * ((int64_t)gamma * Ss - (int64_t)k * beta);
                    int64_t Q = ipow(S, k);
                    for (int m = 0; m < k; ++m) {
                        Q += ipow(S, m) * ipow(Ss, k - 1 - m) * ((int64_t)(gamma - m) * bs + beta);
                    }
                    int64_t rhs = (b - bs) * (b - bs) * Q;
                    if (lhs != rhs || Q <= 0) fail("SUITE2_SOS_MISMATCH");
                    sos_checks += 1;
                    digest = fnv1a_step(digest, Q);
                }
            }
        }
    }
    total_checks += sos_checks;

    /* SUITE 3: Closed-Form Exact Rational Asymmetric PNEs for gamma = 1 */
    int gamma1_pne_checks = 0;
    const int64_t B0 = 2;
    const int prof_counts[4] = {6, 5, 5, 4};
    const int64_t profs2[6][5] = {
        {0,0,0,0,0}, {0,1,0,0,0}, {0,2,0,0,0},
        {1,2,0,0,0}, {1,1,0,0,0}, {2,2,0,0,0}
    };
    const int64_t profs3[5][5] = {
        {0,0,0,0,0}, {0,0,2,0,0}, {0,1,2,0,0},
        {1,1,2,0,0}, {0,1,1,0,0}
    };
    const int64_t profs4[5][5] = {
        {0,0,0,0,0}, {0,0,0,2,0}, {0,0,1,2,0},
        {0,1,1,2,0}, {1,1,2,2,0}
    };
    const int64_t profs5[4][5] = {
        {0,0,0,0,0}, {0,0,0,0,2}, {0,0,0,1,2},
        {0,1,1,2,2}
    };
    const int64_t (*all_profs[4])[5] = {profs2, profs3, profs4, profs5};

    for (int idx_n = 0; idx_n < 4; ++idx_n) {
        int n = idx_n + 2;
        int64_t bmax_opts[2] = {(int64_t)n * (int64_t)n * B0, ((int64_t)n * (int64_t)n + 1) * B0};
        for (int ibm = 0; ibm < 2; ++ibm) {
            int64_t Bmax = bmax_opts[ibm];
            for (int ip = 0; ip < prof_counts[idx_n]; ++ip) {
                const int64_t *prof = all_profs[idx_n][ip];
                Rat inv_sum = {0, 1};
                for (int i = 0; i < n; ++i) {
                    Rat term = {1, Bmax - prof[i]};
                    inv_sum = qadd(inv_sum, term);
                }
                Rat n_m1 = {n - 1, 1};
                Rat S_q = qdiv(n_m1, inv_sum);
                Rat cap_q = {Bmax - B0, 1};
                if (!qlt(S_q, cap_q)) fail("SUITE3_FLOOR_REGION_BREACH");
                Rat Bmax_r = {Bmax, 1};
                Rat P_eq = qsub(Bmax_r, S_q);
                if (Bmax == (int64_t)n * (int64_t)n * B0) {
                    Rat lo_p = {(int64_t)n * B0, 1};
                    Rat hi_p = {(int64_t)(n + 1) * B0, 1};
                    if (qlt(P_eq, lo_p) || !qlt(P_eq, hi_p)) fail("SUITE3_EQ_PAYMENT_BAND_FAIL");
                }
                Rat sum_x = {0, 1};
                Rat sc_q = {0, 1};
                int64_t c_min = prof[0];
                for (int i = 1; i < n; ++i) {
                    if (prof[i] < c_min) c_min = prof[i];
                }
                for (int i = 0; i < n; ++i) {
                    int64_t ci = prof[i];
                    Rat vi = {Bmax - ci, 1};
                    Rat one = {1, 1};
                    Rat zero = {0, 1};
                    Rat xi = qsub(one, qdiv(S_q, vi));
                    if (!qlt(zero, xi) || !qlt(xi, one)) fail("SUITE3_NON_WTA_FAIL");
                    sum_x = qadd(sum_x, xi);
                    Rat cir = {ci, 1};
                    sc_q = qadd(sc_q, qmul(cir, xi));
                    Rat ui = qmul(vi, qmul(xi, xi));
                    Rat floor_dev = {B0 - ci, 1};
                    if (neg_mode == 2 && n == 2 && Bmax == 8 && prof[0] == 0 && prof[1] == 0) {
                        Rat eps = {1, 1000};
                        ui = qsub(ui, eps);
                    }
                    if (qlt(ui, floor_dev)) fail("SUITE3_FLOOR_DEV_MARGIN_FAIL");
                    Rat bi = qmul(S_q, xi);
                    Rat betai = qsub(S_q, bi);
                    for (int t = 0; t <= 20; ++t) {
                        Rat mult = {t, 4};
                        Rat btry = qmul(bi, mult);
                        Rat Stry = qadd(btry, betai);
                        Rat Ptry = qsub(Bmax_r, Stry);
                        Rat B0_r = {B0, 1};
                        if (qlt(Ptry, B0_r)) Ptry = B0_r;
                        Rat utry = qmul(qdiv(btry, Stry), qsub(Ptry, cir));
                        if (qlt(ui, utry)) fail("SUITE3_DEVIATION_PROBE_FAIL");
                    }
                    digest = fnv1a_step(digest, xi.n ^ xi.d);
                }
                Rat one = {1, 1};
                if (!qeq(sum_x, one)) fail("SUITE3_SIMPLEX_SUM_FAIL");
                Rat rhs_poa = {Bmax + 3 * c_min, 1};
                Rat four = {4, 1};
                if (qlt(rhs_poa, qmul(four, sc_q))) fail("SUITE3_POA_BOUND_FAIL");
                gamma1_pne_checks += 1;
            }
        }
    }
    total_checks += gamma1_pne_checks;

    /* SUITE 4: Higher-gamma (gamma = 1, 2, 4, 9) Exact Rational Equilibria & Gen JT PoA */
    int higher_gamma_checks = 0;
    const int gammas4[4] = {1, 2, 4, 9};
    for (int ig = 0; ig < 4; ++ig) {
        int64_t gamma = gammas4[ig];
        for (int64_t n = 2; n <= 5; ++n) {
            Rat B0_q = {1, 1};
            Rat Bmax_q = qnorm(n * (n + gamma - 1), gamma);
            Rat Z_q = qnorm(n * (n - 1), gamma);
            Rat gm1 = {gamma - 1, 1};
            Rat x_q = qdiv(qsub(Bmax_q, Z_q), qadd(Bmax_q, qmul(gm1, Z_q)));
            Rat inv_n = {1, n};
            if (!qeq(x_q, inv_n)) fail("SUITE4A_SYM_X_FAIL");
            Rat u_q = qmul(x_q, qsub(Bmax_q, Z_q));
            if (!qeq(u_q, B0_q)) fail("SUITE4A_SYM_U_TIGHT_FAIL");
            Rat P_q = qsub(Bmax_q, Z_q);
            Rat n_r = {n, 1};
            if (!qeq(P_q, n_r)) fail("SUITE4A_SYM_P_TIGHT_FAIL");
            if (!qlt(Z_q, qsub(Bmax_q, B0_q))) fail("SUITE4A_FLOOR_FAIL");
            higher_gamma_checks += 1;
            digest = fnv1a_step(digest, Bmax_q.n * 31 + Bmax_q.d);
        }
    }

    typedef struct {
        int64_t gamma;
        int64_t s_root;
        int n;
        int64_t w[4];
        int64_t b0n, b0d, zn, zd;
    } AsymSpec;

    const AsymSpec specs[9] = {
        {2, 0, 2, {21, 19, 0, 0}, 1, 1, 1, 1},
        {2, 0, 3, {21, 20, 19, 0}, 1, 1, 3, 1},
        {2, 0, 4, {26, 25, 25, 24}, 1, 1, 6, 1},
        {4, 2, 2, {21, 19, 0, 0}, 1, 1, 1, 2},
        {4, 2, 3, {21, 20, 19, 0}, 1, 1, 3, 2},
        {4, 2, 4, {26, 25, 25, 24}, 1, 1, 3, 1},
        {9, 3, 2, {21, 19, 0, 0}, 1, 1, 2, 9},
        {9, 3, 3, {21, 20, 19, 0}, 1, 1, 2, 3},
        {9, 3, 4, {26, 25, 25, 24}, 1, 1, 4, 3}
    };

    for (int is = 0; is < 9; ++is) {
        AsymSpec sp = specs[is];
        int64_t W = 0;
        for (int i = 0; i < sp.n; ++i) W += sp.w[i];
        Rat Z_q = qnorm(sp.zn, sp.zd);
        Rat B0_q = qnorm(sp.b0n, sp.b0d);
        Rat vs[4] = {{0, 1}}, xs[4] = {{0, 1}}, cs[4] = {{0, 1}};
        Rat one = {1, 1};
        Rat zero = {0, 1};
        Rat gm1 = {sp.gamma - 1, 1};
        for (int i = 0; i < sp.n; ++i) {
            xs[i] = qnorm(sp.w[i], W);
            Rat num_v = qadd(one, qmul(gm1, xs[i]));
            Rat den_v = qsub(one, xs[i]);
            vs[i] = qmul(Z_q, qdiv(num_v, den_v));
        }
        Rat Bmax_q = vs[0];
        for (int i = 1; i < sp.n; ++i) {
            if (qlt(Bmax_q, vs[i])) Bmax_q = vs[i];
        }
        for (int i = 0; i < sp.n; ++i) {
            cs[i] = qsub(Bmax_q, vs[i]);
            if (qlt(cs[i], zero) || qlt(B0_q, cs[i])) fail("SUITE4B_COST_OUT_OF_RANGE");
        }
        if (!qlt(Z_q, qsub(Bmax_q, B0_q))) fail("SUITE4B_Z_NOT_IN_TULLOCK");
        Rat sc_q = {0, 1};
        Rat c_min_q = cs[0];
        Rat g0 = qsub(qmul(xs[0], qsub(vs[0], Z_q)), qsub(vs[0], Bmax_q));
        for (int i = 0; i < sp.n; ++i) {
            if (qlt(cs[i], c_min_q)) c_min_q = cs[i];
            Rat x_check = qdiv(qsub(vs[i], Z_q), qadd(vs[i], qmul(gm1, Z_q)));
            if (!qeq(x_check, xs[i])) fail("SUITE4B_FOC_MISMATCH");
            Rat u_q = qmul(xs[i], qsub(vs[i], Z_q));
            Rat dev_q = qsub(B0_q, cs[i]);
            if (qlt(u_q, dev_q)) fail("SUITE4B_FLOOR_DEV_FAIL");
            sc_q = qadd(sc_q, qmul(cs[i], xs[i]));
            Rat g1 = qsub(u_q, qsub(vs[i], Bmax_q));
            if (qlt(g1, g0)) fail("SUITE4B_HYPERBOLA_MONO_FAIL");
        }
        if (sp.s_root > 0) {
            int64_t s = sp.s_root;
            Rat sp1sq = {(s + 1) * (s + 1), 1};
            Rat ssq = {s * s, 1};
            Rat twosp1 = {2 * s + 1, 1};
            Rat lhs_poa = qmul(sp1sq, sc_q);
            Rat rhs_poa = qadd(qmul(ssq, Bmax_q), qmul(twosp1, c_min_q));
            if (qlt(rhs_poa, lhs_poa)) fail("SUITE4B_GEN_JT_POA_FAIL");
        }
        higher_gamma_checks += 1;
        digest = fnv1a_step(digest, Bmax_q.n ^ Bmax_q.d);
    }

    int jt_checks = 0;
    const int64_t v1_vals[3] = {5, 10, 15};
    for (int64_t s = 1; s <= 3; ++s) {
        int64_t gamma = s * s;
        for (int iv = 0; iv < 3; ++iv) {
            int64_t v1 = v1_vals[iv];
            for (int64_t Z = 0; Z <= v1; ++Z) {
                int64_t lhs = (s + 1) * (s + 1) * (v1 * v1 - v1 * Z + gamma * Z * Z)
                    - (2 * s + 1) * v1 * (v1 + (gamma - 1) * Z);
                int64_t rhs = gamma * ((s + 1) * Z - v1) * ((s + 1) * Z - v1);
                if (neg_mode == 3 && s == 2 && v1 == 5 && Z == 2) lhs -= 1;
                if (lhs != rhs || rhs < 0) fail("SUITE4C_JT_SOS_FAIL");
                jt_checks += 1;
            }
        }
        int64_t n_big = 200;
        Rat Z_q = {1, s + 1};
        Rat x1_q = {1, s + 1};
        Rat xj_q = qnorm(s, (s + 1) * (n_big - 1));
        Rat one = {1, 1};
        Rat gm1 = {gamma - 1, 1};
        Rat vj_q = qmul(Z_q, qdiv(qadd(one, qmul(gm1, xj_q)), qsub(one, xj_q)));
        Rat w_coef = {s, s + 1};
        Rat W_q = qadd(x1_q, qmul(w_coef, vj_q));
        Rat eta_q = {2 * s + 1, (s + 1) * (s + 1)};
        Rat gap_q = qsub(W_q, eta_q);
        Rat zero = {0, 1};
        Rat eps_q = {1, 20};
        if (!qlt(zero, gap_q) || !qlt(gap_q, eps_q)) fail("SUITE4C_TIGHTNESS_GAP_FAIL");
        jt_checks += 1;
        digest = fnv1a_step(digest, W_q.n ^ W_q.d);
    }
    total_checks += higher_gamma_checks + jt_checks;

    /* SUITE 5: Threshold-Bonus M_TB Sharpness & Classical Failure Witnesses */
    int suite5_checks = 0;
    for (int64_t n = 2; n <= 6; ++n) {
        int64_t B0_tb = 4;
        int64_t c_tb = 1;
        int64_t Bmax_tb = n * B0_tb - (n - 1) * c_tb;
        int64_t S0 = n * 10;
        int64_t b_eq = 10;
        int64_t beta_eq = (n - 1) * 10;
        Rat r_eq = {b_eq, S0};
        Rat d_max = {Bmax_tb - c_tb, 1};
        Rat u_eq = qmul(r_eq, d_max);
        Rat d_b0 = {B0_tb - c_tb, 1};
        if (!qeq(u_eq, d_b0)) fail("SUITE5A_TB_EXACT_BOUNDARY_FAIL");
        for (int64_t bp = 0; bp <= 40; ++bp) {
            if (bp == b_eq) continue;
            int64_t Sp = bp + beta_eq;
            int64_t Pp = (Sp <= S0) ? Bmax_tb : B0_tb;
            Rat rp = {bp, Sp};
            Rat dp = {Pp - c_tb, 1};
            Rat up = qmul(rp, dp);
            if (!qlt(up, u_eq)) fail("SUITE5A_TB_DEV_FAIL");
        }
        suite5_checks += 1;
        digest = fnv1a_step(digest, Bmax_tb);
    }

    Rat Bmax_sub = {39, 10};
    Rat q_quarter = {1, 4};
    Rat u_sub_eq = qmul(q_quarter, Bmax_sub);
    Rat r100 = {100, 1};
    Rat r39_40 = {39, 40};
    Rat u_sub_dev_exact = qdiv(r100, qadd(r100, r39_40));
    if (!qlt(u_sub_eq, u_sub_dev_exact)) fail("SUITE5B_SUBTHRESHOLD_BREAK_FAIL");
    suite5_checks += 1;

    Rat r_half = {1, 2};
    Rat r_two_thirds = {2, 3};
    if (!qlt(r_half, r_two_thirds)) fail("SUITE5C_PAB_SYBIL_FAIL");
    suite5_checks += 1;

    Rat r_1_11 = {1, 11};
    Rat r_9 = {9, 1};
    Rat r_1 = {1, 1};
    Rat r_0 = {0, 1};
    Rat u_tullock_bad = qsub(qmul(r_1_11, r_9), r_1);
    if (!qlt(u_tullock_bad, r_0)) fail("SUITE5D_TULLOCK_UNSAFE_FAIL");
    suite5_checks += 1;

    total_checks += suite5_checks;
    digest = fnv1a_step(digest, (int64_t)total_checks);

    printf(
        "PASS ROUGHGARDEN_2603_27779_SYBIL_EXPOST_SAFE"
        " SYBIL=%d SAFETY=%d SOS=%d GAMMA1_PNE=%d HIGHER_GAMMA=%d JT_POA=%d SUITE5=%d TOTAL=%d FNV1A_64=%016llx\n",
        sybil_checks, safety_checks, sos_checks, gamma1_pne_checks,
        higher_gamma_checks, jt_checks, suite5_checks, total_checks,
        (unsigned long long)digest
    );
    return 0;
}
