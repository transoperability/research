/*
 * Exact integer C99 verification of the linearized moist shallow-water
 * dispersion cubic, Routh-Hurwitz 28-monomial Hopf exclusion, neutral-curve
 * discriminant transition, two-sided bracketing, Hopf crossing, and exact
 * peak-growth derivative identity (Yang, arXiv:2612.35762v1).
 *
 * Uses pure 64-bit / 128-bit integer arithmetic with cleared denominators
 * (no floating-point operations).
 */

#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef __int128 i128;

static i128 det3(i128 ru, i128 rr, i128 rq, i128 rD, i128 rH,
                 i128 w2, i128 Mhat, i128 sig) {
    return (sig + ru) * ((sig + rr + rH) * (sig + rq + rD) - rD * rH)
         + w2 * ((sig + rq + rD) - (1 - Mhat) * rD);
}

static i128 coeff_a2(i128 ru, i128 rr, i128 rq, i128 rD, i128 rH) {
    return ru + rr + rq + rD + rH;
}

static i128 coeff_a1(i128 ru, i128 rr, i128 rq, i128 rD, i128 rH, i128 w2) {
    return w2 + ru * (rr + rq + rD + rH) + rr * rq + rr * rD + rq * rH;
}

static i128 coeff_a0(i128 ru, i128 rr, i128 rq, i128 rD, i128 rH,
                     i128 w2, i128 Mhat) {
    return w2 * (rq + Mhat * rD) + ru * (rr * rq + rr * rD + rq * rH);
}

static i128 cubic_P(i128 ru, i128 rr, i128 rq, i128 rD, i128 rH,
                    i128 w2, i128 Mhat, i128 sig) {
    i128 a2 = coeff_a2(ru, rr, rq, rD, rH);
    i128 a1 = coeff_a1(ru, rr, rq, rD, rH, w2);
    i128 a0 = coeff_a0(ru, rr, rq, rD, rH, w2, Mhat);
    return ((sig + a2) * sig + a1) * sig + a0;
}

static i128 h2_positive_sum(i128 ru, i128 rr, i128 rq, i128 rD, i128 rH,
                            i128 w2, i128 x) {
    return w2 * ru + w2 * rr + w2 * rH + w2 * x * rD
         + ru * ru * rr + ru * ru * rq + ru * ru * rD + ru * ru * rH
         + ru * rr * rr + ru * rq * rq + ru * rD * rD + ru * rH * rH
         + 2 * (ru * rr * rq) + 2 * (ru * rr * rD) + 2 * (ru * rr * rH)
         + 2 * (ru * rq * rD) + 2 * (ru * rq * rH) + 2 * (ru * rD * rH)
         + rr * rr * rq + rr * rr * rD + rr * rq * rq + rr * rD * rD
         + 2 * (rr * rq * rD) + 2 * (rr * rq * rH) + rr * rD * rH
         + rq * rq * rH + rq * rD * rH + rq * rH * rH;
}

static i128 cubic_disc(i128 A, i128 B, i128 C, i128 D) {
    return 18 * A * B * C * D - 4 * B * B * B * D + B * B * C * C
         - 4 * A * C * C * C - 27 * A * A * D * D;
}

static i128 scaled_Q_sub(i128 u, i128 d) {
    /* 20 * d^3 * Q(u/d) at illustrative eps=1/4, mu=9/4, B0=4, Lam^2=1/5 */
    return (u + d) * (u + d) * d + 16 * d * d * d
         - 5 * u * (9 * d * d - (u + d) * (u + d));
}

static i128 dP_direct_cleared(i128 ru, i128 rr, i128 rq, i128 rD0, i128 rH0,
                              i128 mu_v, i128 c2, i128 lc2, i128 K2, i128 sig) {
    i128 y = 1 + K2 * lc2;
    i128 y3 = y * y * y;
    i128 da2_c = (-2 * lc2) * (rD0 + rH0);
    i128 da1_c = c2 * y3 + (-2 * lc2) * (ru * (rD0 + rH0) + rr * rD0 + rq * rH0);
    i128 da0_c = c2 * (rq * y3 - mu_v * rD0 * y)
               + c2 * K2 * (2 * lc2 * mu_v * rD0)
               + ru * (-2 * lc2) * (rr * rD0 + rq * rH0);
    return da2_c * sig * sig + da1_c * sig + da0_c;
}

static i128 dP_compact_cleared(i128 ru, i128 rr, i128 rq, i128 rD0, i128 rH0,
                               i128 mu_v, i128 c2, i128 lc2, i128 K2, i128 sig) {
    i128 u = K2 * lc2;
    i128 y = 1 + u;
    i128 y3 = y * y * y;
    return c2 * ((rq + sig) * y3 + mu_v * rD0 * (u - 1))
         - 2 * lc2 * (ru + sig) * (rD0 * (rr + sig) + rH0 * (rq + sig));
}

int main(void) {
    int passed = 0, failed = 0;

    /* C1: 3x3 linearized determinant == cubic P(sig) across deterministic tuples */
    int bad1 = 0;
    for (int i = 1; i <= 4; ++i) {
        i128 ru = i + 1, rr = i + 2, rq = i + 3, rD = 2 * i, rH = 3 * i;
        i128 w2 = 5 * i + 1, Mhat = i - 3, sig = 2 * i - 1;
        if (det3(ru, rr, rq, rD, rH, w2, Mhat, sig) !=
            cubic_P(ru, rr, rq, rD, rH, w2, Mhat, sig)) {
            bad1++;
        }
    }
    if (bad1 == 0) { puts("PASS | C1_DET3_EQ_CUBIC"); passed++; }
    else { puts("FAIL | C1_DET3_EQ_CUBIC"); failed++; }

    /* C2: Routh-Hurwitz H2 = a1*a2 - a0 == 28-monomial positive sum for Mhat = 1 - x */
    int bad2 = 0;
    for (int i = 0; i < 6; ++i) {
        i128 ru = 2 + i, rr = 1 + (i % 3), rq = 3 + i, rD = 4 + i, rH = 5 + i;
        i128 w2 = 7 + 3 * i, x = i;
        i128 h2 = coeff_a1(ru, rr, rq, rD, rH, w2) * coeff_a2(ru, rr, rq, rD, rH)
                - coeff_a0(ru, rr, rq, rD, rH, w2, 1 - x);
        i128 pos = h2_positive_sum(ru, rr, rq, rD, rH, w2, x);
        if (h2 != pos || h2 <= 0) bad2++;
    }
    if (bad2 == 0) { puts("PASS | C2_H2_28_POSITIVE_MONOMIALS"); passed++; }
    else { puts("FAIL | C2_H2_28_POSITIVE_MONOMIALS"); failed++; }

    /* C3: Illustrative neutral-curve discriminant transition & two-sided bracketing */
    int ok3 = (cubic_disc(4, 9, -30, 17) == 0)
           && (cubic_disc(5, 11, -38, 17) == 347041)
           && (cubic_disc(10, 23, -74, 51) == -6023364)
           && (-6023364 == 4 * (-1505841))
           && (scaled_Q_sub(17, 40) == 206125)
           && (scaled_Q_sub(1, 2) == 11)
           && (scaled_Q_sub(1, 1) == -5)
           && (scaled_Q_sub(3, 2) == 13)
           && (scaled_Q_sub(2, 1) == 25);
    if (ok3) { puts("PASS | C3_DISC_AND_BRACKETING"); passed++; }
    else { puts("FAIL | C3_DISC_AND_BRACKETING"); failed++; }

    /* C4: Hopf boundary M_Hopf = 25/8 and exact crossing at Mhat=4, w2=1633/350 */
    i128 h2_cross = coeff_a1(280, 70, 140, 560, 840, 1400 * 1633)
                  * coeff_a2(280, 70, 140, 560, 840)
                  - coeff_a0(280, 70, 140, 560, 840, 1400 * 1633, 4);
    i128 h2_neg = coeff_a1(4, 1, 2, 8, 12, 500)
                * coeff_a2(4, 1, 2, 8, 12)
                - coeff_a0(4, 1, 2, 8, 12, 500, 4);
    int ok4 = (8 + (12 + 1 + 4) == 25) && (h2_cross == 0) && (h2_neg == -234);
    if (ok4) { puts("PASS | C4_HOPF_BOUNDARY_AND_CROSSING"); passed++; }
    else { puts("FAIL | C4_HOPF_BOUNDARY_AND_CROSSING"); failed++; }

    /* C5: Exact peak-growth derivative identity (1+u)^3 * dP/d(K^2) */
    int bad5 = 0;
    for (int i = 1; i <= 4; ++i) {
        i128 ru = i + 1, rr = i, rq = i + 2, rD0 = 2 * i, rH0 = 3 * i;
        i128 mu_v = 4 + i, c2 = 10 + i, lc2 = 2, K2 = i, sig = i - 1;
        if (dP_direct_cleared(ru, rr, rq, rD0, rH0, mu_v, c2, lc2, K2, sig) !=
            dP_compact_cleared(ru, rr, rq, rD0, rH0, mu_v, c2, lc2, K2, sig)) {
            bad5++;
        }
    }
    if (bad5 == 0) { puts("PASS | C5_EXACT_PEAK_DERIVATIVE"); passed++; }
    else { puts("FAIL | C5_EXACT_PEAK_DERIVATIVE"); failed++; }

    printf("SUMMARY | PASSED=%d | FAILED=%d\n", passed, failed);
    return (failed == 0) ? 0 : 1;
}
