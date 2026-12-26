/*
 * Finite-buffer overprovisioning in strategic queuing: replay file
 * Pure-Integer ISO C99 Verifier for:
 *   Cristian Palma Foster & Eva Tardos,
 *   "Learning in Strategic Queuing with Geometric Recharge: From Bandits to Systems"
 *   (arXiv:2610.19179v1, Section 6 Open Problem on Finite Buffer Scaling)
 *
 * Exact pure-integer rational arithmetic using 128-bit signed integers (zero floating-point).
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

static int qle(Rat a, Rat b) {
    return a.n * b.d <= b.n * a.d;
}

static int qlt(Rat a, Rat b) {
    return a.n * b.d < b.n * a.d;
}

static int qeq(Rat a, Rat b) {
    return a.n * b.d == b.n * a.d;
}

static Rat qpow(Rat a, int ex) {
    Rat r = {1, 1};
    for (int i = 0; i < ex; ++i) {
        r = qmul(r, a);
    }
    return r;
}

static i128 ipow(i128 base, int ex) {
    i128 r = 1;
    for (int i = 0; i < ex; ++i) {
        r *= base;
    }
    return r;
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
    Rat one = {1, 1};
    Rat zero = {0, 1};

    /* SUITE 1: Exact B-Buffer Birth-Death Markov Chain */
    int markov_checks = 0;
    const Rat p_list[4] = {{1, 5}, {1, 4}, {1, 3}, {1, 2}};
    const Rat mu_list[4] = {{1, 5}, {1, 3}, {1, 2}, {2, 3}};

    for (int B = 1; B <= 5; ++B) {
        for (int ip = 0; ip < 4; ++ip) {
            Rat p = p_list[ip];
            for (int imu = 0; imu < 4; ++imu) {
                Rat mu = mu_list[imu];
                Rat rho = qdiv(mu, qsub(one, mu));
                Rat r = qdiv(qmul(p, qsub(one, mu)), qmul(qsub(one, p), mu));
                Rat raw[8], pi[8], nxt[8];
                Rat Z = zero;
                for (int k = 0; k < B; ++k) {
                    raw[k] = qpow(r, k);
                    Z = qadd(Z, raw[k]);
                }
                raw[B] = qmul(qsub(one, p), qpow(r, B));
                Z = qadd(Z, raw[B]);
                for (int k = 0; k <= B; ++k) {
                    pi[k] = qdiv(raw[k], Z);
                    nxt[k] = zero;
                }
                for (int k = 0; k <= B; ++k) {
                    if (k == 0) {
                        Rat t_up = qmul(p, qsub(one, mu));
                        nxt[1] = qadd(nxt[1], qmul(pi[0], t_up));
                        nxt[0] = qadd(nxt[0], qmul(pi[0], qsub(one, t_up)));
                    } else if (k < B) {
                        Rat t_up = qmul(p, qsub(one, mu));
                        Rat t_dn = qmul(qsub(one, p), mu);
                        Rat t_st = qsub(one, qadd(t_up, t_dn));
                        nxt[k + 1] = qadd(nxt[k + 1], qmul(pi[k], t_up));
                        nxt[k - 1] = qadd(nxt[k - 1], qmul(pi[k], t_dn));
                        nxt[k] = qadd(nxt[k], qmul(pi[k], t_st));
                    } else {
                        nxt[B - 1] = qadd(nxt[B - 1], qmul(pi[B], mu));
                        nxt[B] = qadd(nxt[B], qmul(pi[B], qsub(one, mu)));
                    }
                }
                for (int k = 0; k <= B; ++k) {
                    if (!qeq(nxt[k], pi[k])) fail("SUITE1_STATIONARY_MISMATCH");
                }
                Rat inv_piB = one;
                for (int k = 1; k <= B; ++k) {
                    Rat term = qdiv(qmul(qpow(qsub(one, p), k - 1), qpow(rho, k)), qpow(p, k));
                    inv_piB = qadd(inv_piB, term);
                }
                Rat piB_formula = qdiv(one, inv_piB);
                if (neg_mode == 1 && B == 2 && ip == 0 && imu == 0) {
                    Rat eps = {1, 1000};
                    piB_formula = qadd(piB_formula, eps);
                }
                if (!qeq(pi[B], piB_formula)) fail("SUITE1_RECIPROCAL_FORMULA_FAIL");
                Rat acc = qmul(p, qsub(one, pi[B]));
                Rat srv = qmul(mu, qsub(one, qmul(qsub(one, p), pi[0])));
                if (!qeq(acc, srv)) fail("SUITE1_FLOW_CONSERVATION_FAIL");
                markov_checks += 1;
                digest = fnv1a_step(digest, pi[B].n ^ pi[B].d);
            }
        }
    }
    total_checks += markov_checks;

    /* SUITE 2: Exact Two-Sided Exponential Sandwich */
    int sandwich_checks = 0;
    const Rat lams[5] = {{1, 4}, {1, 3}, {1, 2}, {2, 3}, {3, 4}};
    for (int il = 0; il < 5; ++il) {
        Rat lam = lams[il];
        Rat one_m_lam = qsub(one, lam);
        Rat target = qdiv(one, one_m_lam);
        for (int B = 1; B <= 5; ++B) {
            Rat lam_B = qpow(lam, B);
            Rat x_lo = qmul(lam, qadd(one, qmul(one_m_lam, lam_B)));
            Rat P_lo = zero;
            for (int k = 0; k <= B; ++k) P_lo = qadd(P_lo, qpow(x_lo, k));
            if (!qlt(P_lo, target)) fail("SUITE2_EXPONENTIAL_LB_FAIL");
            Rat coef = {4 * (B + 1), 1};
            Rat cond_lhs = qmul(coef, qmul(one_m_lam, lam_B));
            if (qle(cond_lhs, one)) {
                Rat two = {2, 1};
                Rat x_hi = qmul(lam, qadd(one, qmul(two, qmul(one_m_lam, lam_B))));
                Rat P_hi = zero;
                for (int k = 0; k <= B; ++k) P_hi = qadd(P_hi, qpow(x_hi, k));
                if (neg_mode == 2 && il == 2 && B == 5) {
                    Rat half = {1, 2};
                    P_hi = qsub(P_hi, half);
                }
                if (qlt(P_hi, target)) fail("SUITE2_EXPONENTIAL_UB_FAIL");
                digest = fnv1a_step(digest, (i128)B * 100 + lam.n * 10 + lam.d);
            }
            sandwich_checks += 1;
        }
    }
    total_checks += sandwich_checks;

    /* SUITE 3: Golden-Ratio B=2 Bracket & Exact Theta(B) Separation */
    int sep_checks = 0;
    Rat x_lo_gr = {6180339, 10000000};
    Rat x_hi_gr = {6180340, 10000000};
    Rat p_lo_gr = qadd(qmul(x_lo_gr, x_lo_gr), x_lo_gr);
    Rat p_hi_gr = qadd(qmul(x_hi_gr, x_hi_gr), x_hi_gr);
    if (!qlt(p_lo_gr, one) || !qlt(one, p_hi_gr)) fail("SUITE3A_GOLDEN_RATIO_BRACKET_FAIL");
    sep_checks += 1;

    for (int B = 1; B <= 15; ++B) {
        Rat lam = {B, B + 1};
        Rat alpha_stat = {B + 1, B};
        Rat alpha_multi = {B + 1, 1};
        Rat alpha_rand = {B + 2, 2};
        Rat two = {2, 1};
        if (!qeq(alpha_multi, qdiv(one, qsub(one, lam)))) fail("SUITE3B_MULTI_FORMULA_FAIL");
        if (!qeq(alpha_rand, qdiv(qsub(two, lam), qmul(two, qsub(one, lam))))) fail("SUITE3B_RAND_FORMULA_FAIL");
        Rat Br = {B, 1};
        if (!qeq(qdiv(alpha_multi, alpha_stat), Br)) fail("SUITE3B_RATIO_MULTI_FAIL");
        if (B >= 2) {
            if (!qlt(alpha_stat, alpha_rand) || !qlt(alpha_rand, alpha_multi)) fail("SUITE3B_STRICT_ORDERING_FAIL");
        }
        sep_checks += 1;
        digest = fnv1a_step(digest, (i128)B * 17 + alpha_stat.n);
    }
    total_checks += sep_checks;

    /* SUITE 4: Concrete Multi-Queue Fixed-Epoch Buffer-Invariance Witnesses */
    int multi_checks = 0;
    const int64_t B_vals[6] = {1, 2, 5, 10, 50, 100};
    const int64_t lam_nums[3] = {1, 1, 3};
    const int64_t lam_dens[3] = {4, 2, 4};

    for (int ib = 0; ib < 6; ++ib) {
        i128 B = B_vals[ib];
        for (int il = 0; il < 3; ++il) {
            i128 lam_n = lam_nums[il];
            i128 lam_d = lam_dens[il];
            i128 D = 1000 * lam_d;
            i128 L = 1000 * lam_n;
            i128 eta = 5;
            i128 one_m_mu_num = D - L + eta;
            i128 num_e = 8 * D * D * B;
            i128 den_e = eta * one_m_mu_num;
            i128 E = (num_e + den_e - 1) / den_e + 1;

            if (!((L - eta) * E + D * B < L * E)) fail("SUITE4A_INSTAB_FAIL");
            i128 lhs_reg = (L - 2 * eta) * one_m_mu_num * E + D * D * B;
            i128 rhs_reg = (L - eta) * one_m_mu_num * E;
            if (neg_mode == 3 && B == 10 && lam_n == 1 && lam_d == 2) {
                lhs_reg = rhs_reg + 1;
            }
            if (!(lhs_reg < rhs_reg)) fail("SUITE4A_NEG_REGRET_FAIL");

            Rat alpha_arb = qnorm(D * (L - eta), L * (D - L + 2 * eta));
            Rat r95 = {95, 100};
            Rat r_base = {D, D - L};
            Rat target_arb = qmul(r95, r_base);
            if (!qlt(target_arb, alpha_arb)) fail("SUITE4A_OVERPROV_FAIL");

            Rat mu_q = qnorm(L - eta, D);
            Rat half = {1, 2};
            Rat f0_q = qdiv(qsub(one, mu_q), qsub(one, qmul(half, mu_q)));
            Rat eta_q = qnorm(eta, D);
            Rat f_rand = qadd(f0_q, eta_q);
            if (!qlt(f_rand, one)) fail("SUITE4B_FRAND_GE1_FAIL");
            Rat Br = {B, 1};
            Rat Er = {E, 1};
            Rat fill_q = qdiv(Br, qmul(qsub(one, mu_q), Er));
            Rat hind_q = qadd(qadd(qsub(one, f_rand), qmul(f_rand, qmul(half, mu_q))), fill_q);
            if (!qlt(hind_q, mu_q)) fail("SUITE4B_RAND_NEG_REGRET_FAIL");
            Rat lam_q = {lam_n, lam_d};
            Rat alpha_r = qdiv(mu_q, qmul(f_rand, lam_q));
            Rat two = {2, 1};
            Rat target_r = qmul(r95, qdiv(qsub(two, lam_q), qmul(two, qsub(one, lam_q))));
            if (!qlt(target_r, alpha_r)) fail("SUITE4B_RAND_OVERPROV_FAIL");

            multi_checks += 1;
            digest = fnv1a_step(digest, E ^ (B * 13 + lam_n));
        }
    }
    total_checks += multi_checks;

    /* SUITE 5: Pure-Algebraic Bernoulli Power Bound */
    int bern_checks = 0;
    const i128 d_vals[3] = {20, 40, 100};
    for (int m = 1; m <= 9; ++m) {
        for (int id = 0; id < 3; ++id) {
            i128 d = d_vals[id];
            i128 a_max = d / (2 * m);
            i128 a_vals[3] = {0, 1, a_max};
            for (int ia = 0; ia < 3; ++ia) {
                i128 a = a_vals[ia];
                if (ipow(d + a, m) > 2 * ipow(d, m)) fail("SUITE5_BERNOULLI_POWER_FAIL");
                bern_checks += 1;
                digest = fnv1a_step(digest, (i128)m * 1000 + d * 10 + a);
            }
        }
    }
    total_checks += bern_checks;
    digest = fnv1a_step(digest, (i128)total_checks);

    printf(
        "PASS TARDOS_2610_19179_FINITE_BUFFER"
        " MARKOV=%d SANDWICH=%d SEP=%d MULTI=%d BERN=%d TOTAL=%d FNV1A_64=%016llx\n",
        markov_checks, sandwich_checks, sep_checks, multi_checks, bern_checks, total_checks,
        (unsigned long long)digest
    );
    return 0;
}
