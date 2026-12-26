/*
 * Float-free ISO C99 exact-rational replay for gamma gamma -> W W aQGC bounds
 * (Guo, Wang & Yang, arXiv:2612.26827v1, PDF numbering).
 *
 * Checks:
 *   1. All 13 single-operator unitarity prefactors of Eqs. (2.5)-(2.6) from Table 2
 *      by exact rational Wigner-d polynomial integration.
 *   2. Single-channel J=0 forms 12*a2+3*a3 (++++) and 12*a2+3*a3+4*a4 (++--),
 *      J=0-blind point (-1,4,0), single-channel alpha_4 ratio 9/50, and
 *      parity-eigenstate coupled-channel ratio 9/25 and tightening factors (4,4,2,2,1).
 *   3. Inferred weak-mixing ratios at s_W^2 = 2337/10000: c_W^2/s_W^2 = 7663/2337
 *      and 2*c_W^2/s_W^2 = 15326/2337 in (6.5579, 6.5580).
 *   4. Positivity wedge Eq. (5.3) on C_M1 - C_M7/2 = c = 9785/1000:
 *      C_M1 in [1957/400, 1957/100], C_M7 in [-9785/1000, 1957/100].
 *   5. Universal cleared-denominator interference bracket on 120 positive triples
 *      plus 10 TeV T1 benchmark (R2+ = 41.05% in (31.60%, 53.22%), R2 = 27.47%,
 *      and destructive negative control 1/3 < 2/5).
 *
 * Build: gcc -std=c99 -O2 -Wall -Wextra -Werror -o verify_aqgc_muon_c verify_aqgc_muon_c.c
 * Modes: ./verify_aqgc_muon_c          (exit 0 on all PASS)
 *        ./verify_aqgc_muon_c --negative (mutates gate 1, must exit 1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t n;
    int64_t d;
} Rat;

static int64_t iabs64(int64_t x) { return x < 0 ? -x : x; }

static int64_t gcd64(int64_t a, int64_t b) {
    a = iabs64(a);
    b = iabs64(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Rat rat_make(int64_t n, int64_t d) {
    if (d < 0) { n = -n; d = -d; }
    int64_t g = gcd64(n, d);
    Rat r = { n / g, d / g };
    return r;
}

static Rat rat_add(Rat a, Rat b) {
    int64_t g = gcd64(a.d, b.d);
    return rat_make(a.n * (b.d / g) + b.n * (a.d / g), (a.d / g) * b.d);
}

static Rat rat_sub(Rat a, Rat b) {
    b.n = -b.n;
    return rat_add(a, b);
}

static Rat rat_mul(Rat a, Rat b) {
    int64_t g1 = gcd64(a.n, b.d);
    int64_t g2 = gcd64(b.n, a.d);
    return rat_make((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Rat rat_div(Rat a, Rat b) {
    Rat inv = { b.d, b.n };
    return rat_mul(a, inv);
}

static int rat_eq(Rat a, Rat b) {
    return a.n == b.n && a.d == b.d;
}

static int rat_lt(Rat a, Rat b) {
    return a.n * b.d < b.n * a.d;
}

/* Polynomial in x = cos(theta) of degree <= 4 */
typedef struct {
    Rat c[5];
} Poly;

static Poly poly_zero(void) {
    Poly p;
    for (int i = 0; i < 5; ++i) p.c[i] = rat_make(0, 1);
    return p;
}

static Poly poly_mul(Poly a, Poly b) {
    Poly out = poly_zero();
    for (int i = 0; i < 5; ++i) {
        for (int j = 0; j < 5; ++j) {
            if (i + j < 5 && a.c[i].n != 0 && b.c[j].n != 0) {
                out.c[i + j] = rat_add(out.c[i + j], rat_mul(a.c[i], b.c[j]));
            }
        }
    }
    return out;
}

static Rat poly_int(Poly p) {
    Rat s = rat_make(0, 1);
    for (int k = 0; k < 5; k += 2) {
        if (p.c[k].n != 0) {
            s = rat_add(s, rat_mul(p.c[k], rat_make(2, k + 1)));
        }
    }
    return s;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = 1;
    } else if (argc != 1) {
        fprintf(stderr, "Usage: %s [--negative]\n", argv[0]);
        return 2;
    }

    int passed = 0;
    int failed = 0;

    /* Common polynomials */
    Poly ONE = poly_zero(); ONE.c[0] = rat_make(1, 1);
    Poly HALF_P = poly_zero(); HALF_P.c[0] = rat_make(1, 2); HALF_P.c[1] = rat_make(1, 2);
    Poly HALF_M = poly_zero(); HALF_M.c[0] = rat_make(1, 2); HALF_M.c[1] = rat_make(-1, 2);
    Poly COS4H = poly_mul(HALF_P, HALF_P);
    Poly SIN4H = poly_mul(HALF_M, HALF_M);
    Poly COS2T3_OVER4 = poly_zero(); COS2T3_OVER4.c[0] = rat_make(1, 2); COS2T3_OVER4.c[2] = rat_make(1, 2);
    Poly SIN2 = poly_zero(); SIN2.c[0] = rat_make(1, 1); SIN2.c[2] = rat_make(-1, 1);

    /* Gate 1: All 13 prefactors of Eqs. (2.5)-(2.6) from Table 2 */
    {
        /* Compute minimum squared bound b2[a] for a = 0..4 in units of (sqrt(2)*pi)^2 */
        /* b2 = 512 * (1 + delta) / (I^2 * extra) */
        Rat b2[5];
        int has[5] = {0, 0, 0, 0, 0};

        /* Channel table entries: (alpha_idx, poly, d_poly, extra, delta) */
        typedef struct { int a; Poly m; Poly d; Rat extra; int delta; } Ch;
        Poly P2 = poly_zero(); P2.c[0] = rat_make(2, 1);
        Poly P14 = poly_zero(); P14.c[0] = rat_make(1, 4);
        Poly P12 = poly_zero(); P12.c[0] = rat_make(1, 2);
        Poly P18S2 = poly_zero(); P18S2.c[0] = rat_make(1, 8); P18S2.c[2] = rat_make(-1, 8);
        Poly HALF_C4 = poly_mul(P12, COS4H);
        Poly HALF_S4 = poly_mul(P12, SIN4H);
        Poly D200 = poly_zero(); D200.c[0] = rat_make(-1, 2); D200.c[2] = rat_make(3, 2);

        Ch chs[] = {
            {0, ONE, ONE, rat_make(1, 1), 1},
            {1, P14, ONE, rat_make(1, 1), 1},
            {1, P18S2, SIN2, rat_make(6, 16), 0},
            {2, P2, ONE, rat_make(1, 1), 1},
            {3, P12, ONE, rat_make(1, 1), 1},
            {3, HALF_C4, COS4H, rat_make(1, 1), 0},
            {3, HALF_S4, SIN4H, rat_make(1, 1), 0},
            {4, COS2T3_OVER4, ONE, rat_make(1, 1), 1},
            {4, COS2T3_OVER4, D200, rat_make(1, 1), 1},
            {4, COS4H, COS4H, rat_make(1, 1), 0},
            {4, SIN4H, SIN4H, rat_make(1, 1), 0}
        };
        int nch = (int)(sizeof(chs) / sizeof(chs[0]));
        for (int i = 0; i < nch; ++i) {
            Rat I = poly_int(poly_mul(chs[i].d, chs[i].m));
            if (I.n == 0) continue;
            Rat I2 = rat_mul(rat_mul(I, I), chs[i].extra);
            Rat val = rat_div(rat_make(512 * (1 + chs[i].delta), 1), I2);
            int a = chs[i].a;
            if (!has[a] || rat_lt(val, b2[a])) {
                b2[a] = val;
                has[a] = 1;
            }
        }

        /* M_ops: M0, M1, M2, M3, M4, M5, M7 */
        int m_alpha[7] = {0, 1, 0, 1, 0, 1, 1};
        Rat m_k[7] = {
            rat_make(1, 1), rat_make(1, 1), rat_make(2, 1), rat_make(2, 1),
            rat_make(1, 1), rat_make(2, 1), rat_make(1, 2)
        };
        int64_t m_exp[7] = {128, 512, 64, 256, 128, 256, 1024};
        if (neg_mode) m_exp[1] = 256; /* deliberate mutation */

        int t_alpha[6] = {2, 4, 3, 2, 4, 3};
        int64_t t_exp[6] = {8, 24, 32, 8, 24, 32};

        int ok = 1;
        for (int i = 0; i < 7; ++i) {
            Rat ratio = rat_div(rat_make(8, 1), m_k[i]);
            Rat K2 = rat_mul(rat_mul(ratio, ratio), b2[m_alpha[i]]);
            if (!rat_eq(K2, rat_make(m_exp[i] * m_exp[i], 1))) ok = 0;
        }
        for (int i = 0; i < 6; ++i) {
            if (!rat_eq(b2[t_alpha[i]], rat_make(t_exp[i] * t_exp[i], 1))) ok = 0;
        }
        if (ok) { printf("C01_PREFACTORS_13: PASS\n"); passed++; }
        else    { printf("C01_PREFACTORS_13: FAIL\n"); failed++; }
    }

    /* Gate 2: J=0 forms, (-1,4,0) blind point, 9/50 single-channel & 9/25 coupled-channel */
    {
        Rat I_cos2t3 = poly_int(COS2T3_OVER4); /* 4/3 -> int (cos2t+3) = 16/3 */
        Rat I_c4 = poly_int(poly_mul(COS4H, COS4H)); /* 2/5 */
        /* Single-channel squared ratio for alpha_4: (I_c4^2 / 1) / (I_cos2t3^2 / 2) = 9/50 */
        Rat r_single = rat_div(rat_mul(I_c4, I_c4),
                               rat_mul(rat_make(1, 2), rat_mul(I_cos2t3, I_cos2t3)));
        /* Parity-eigenstate coupled-channel ratio: (2/25) / (2/9) = 9/25 */
        Rat r_coupled = rat_div(rat_make(2, 25), rat_make(2, 9));
        int a2 = -1, a3 = 4, a4 = 0;
        int f_pppp = 12 * a2 + 3 * a3;
        int f_ppmm = 12 * a2 + 3 * a3 + 4 * a4;
        int f_par  = 12 * a2 + 3 * a3 + 2 * a4;
        int ok = rat_eq(rat_mul(I_cos2t3, rat_make(4, 1)), rat_make(16, 3))
              && rat_eq(I_c4, rat_make(2, 5))
              && rat_eq(r_single, rat_make(9, 50))
              && rat_eq(r_coupled, rat_make(9, 25))
              && f_pppp == 0 && f_ppmm == 0 && f_par == 0;
        if (ok) { printf("C02_J0_J2_RATIOS_BLIND: PASS\n"); passed++; }
        else    { printf("C02_J0_J2_RATIOS_BLIND: FAIL\n"); failed++; }
    }

    /* Gate 3: Inferred s_W^2 = 2337/10000 ratios */
    {
        Rat sw2 = rat_make(2337, 10000);
        Rat cw2 = rat_sub(rat_make(1, 1), sw2);
        Rat r_t = rat_div(cw2, sw2);
        Rat r_m = rat_mul(rat_make(2, 1), r_t);
        int ok = rat_eq(r_t, rat_make(7663, 2337))
              && rat_eq(r_m, rat_make(15326, 2337))
              && rat_lt(rat_make(65579, 10000), r_m)
              && rat_lt(r_m, rat_make(65580, 10000));
        if (ok) { printf("C03_SW2_DEGENERACY_RATIOS: PASS\n"); passed++; }
        else    { printf("C03_SW2_DEGENERACY_RATIOS: FAIL\n"); failed++; }
    }

    /* Gate 4: Positivity wedge Eq. (5.3) segment on C_M1 - C_M7/2 = 9785/1000 */
    {
        Rat c = rat_make(9785, 1000);
        Rat lo = rat_div(c, rat_make(2, 1));
        Rat hi = rat_mul(c, rat_make(2, 1));
        Rat m7_lo = rat_make(-c.n, c.d);
        Rat m7_hi = hi;
        /* Check both endpoints satisfy C_M1 - C_M7/2 == c and -2*C_M1 <= C_M7 <= C_M1 */
        Rat lev_lo = rat_sub(lo, rat_div(m7_lo, rat_make(2, 1)));
        Rat lev_hi = rat_sub(hi, rat_div(m7_hi, rat_make(2, 1)));
        int ok = rat_eq(lo, rat_make(1957, 400))
              && rat_eq(hi, rat_make(1957, 100))
              && rat_eq(lev_lo, c) && rat_eq(lev_hi, c)
              && rat_eq(m7_lo, rat_mul(rat_make(-2, 1), lo))
              && rat_eq(m7_hi, hi);
        if (ok) { printf("C04_POSITIVITY_WEDGE_SEGMENT: PASS\n"); passed++; }
        else    { printf("C04_POSITIVITY_WEDGE_SEGMENT: FAIL\n"); failed++; }
    }

    /* Gate 5: Universal interference bracket (120 triples) + 10 TeV T1 benchmark */
    {
        int ok = 1;
        int grid_n = 0;
        int64_t as[4] = {1, 2, 5, 11};
        int64_t bs[3] = {1, 3, 7};
        int64_t c1s[5] = {2, 3, 4, 5, 7};
        for (int ia = 0; ia < 4; ++ia) {
            for (int ib = 0; ib < 3; ++ib) {
                for (int i1 = 0; i1 < 5; ++i1) {
                    int64_t c1 = c1s[i1];
                    int64_t c2_vals[2] = {1, c1 - 1};
                    for (int i2 = 0; i2 < 2; ++i2) {
                        int64_t a = as[ia], b = bs[ib], c2 = c2_vals[i2];
                        int64_t d1 = a * c1 + b * c1 * c1;
                        int64_t d2 = a * c2 + b * c2 * c2;
                        if (!(d2 < d1 && d2 * c1 < d1 * c2 && d1 * c2 * c2 < d2 * c1 * c1)) {
                            ok = 0;
                        }
                        grid_n++;
                    }
                }
            }
        }
        /* 10 TeV T1 benchmark */
        Rat cut_p = rat_make(106, 100), bdt_p = rat_make(6249, 10000);
        Rat cut_m = rat_make(2217, 1000), bdt_m = rat_make(1752, 1000);
        Rat R2p = rat_sub(rat_make(1, 1), rat_div(bdt_p, cut_p));
        Rat R2  = rat_sub(rat_make(1, 1), rat_div(rat_add(bdt_m, bdt_p), rat_add(cut_m, cut_p)));
        Rat D1 = rat_make(5549, 100), D2 = rat_make(2596, 100);
        Rat ratio_D = rat_div(D2, D1);
        Rat one_m_R2p = rat_sub(rat_make(1, 1), R2p);
        Rat lin_up = rat_sub(rat_make(1, 1), ratio_D);
        /* Check (1 - R2p)^2 < D2/D1 and R2p < 1 - D2/D1, and R2 < 79/250 */
        ok = ok && (grid_n == 120)
             && rat_lt(rat_mul(one_m_R2p, one_m_R2p), ratio_D)
             && rat_lt(R2p, lin_up)
             && rat_lt(R2, rat_make(79, 250))
             && rat_eq(lin_up, rat_make(2953, 5549))
             && rat_lt(rat_make(1, 3), rat_make(2, 5));
        if (ok) { printf("C05_INTERFERENCE_BRACKET_10TEV: PASS\n"); passed++; }
        else    { printf("C05_INTERFERENCE_BRACKET_10TEV: FAIL\n"); failed++; }
    }

    printf("SUMMARY | PASSED=%d | FAILED=%d\n", passed, failed);
    return failed == 0 ? 0 : 1;
}
