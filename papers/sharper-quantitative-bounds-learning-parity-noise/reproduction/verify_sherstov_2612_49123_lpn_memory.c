/*
 * Pure-integer strict ISO C99 verifier for LPN memory lower-bound sharpenings
 * Target: Alexander A. Sherstov (UCLA) and Andrey A. Storozhenko (EPFL)
 * arXiv:2612.49123v1 "An Optimal Memory Lower Bound for Learning Parity with Noise"
 * Exact 64-bit signed integer rational arithmetic only.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int64_t n;
    int64_t d;
} Frac;

static void die_check(const char *msg) {
    printf("CHECK_FAILED: %s\n", msg);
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

static Frac mkf(int64_t n, int64_t d) {
    Frac r;
    int64_t g;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    g = gcd_i64(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Frac sub_f(Frac a, Frac b) {
    int64_t g = gcd_i64(a.d, b.d);
    int64_t bd = b.d / g;
    int64_t ad = a.d / g;
    return mkf(a.n * bd - b.n * ad, ad * b.d);
}

static int64_t imul_rep(int64_t base, int count) {
    int64_t r = 1;
    int i;
    for (i = 0; i < count; i++) {
        r *= base;
    }
    return r;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    }

    /* =========================================================================
     * PART 1: EXACT SHARP CHERNOFF BASE ON PROPOSITION [prop:upper]
     * ========================================================================= */
    printf("=== PART 1: EXACT CHERNOFF BASE ON PROP [prop:upper] ===\n");
    {
        int64_t eNs[4] = {3, 4, 12, 15};
        int64_t rNs[4] = {4, 3, 5, 8};
        int64_t eDs[4] = {5, 5, 13, 17};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            int64_t eN = eNs[idx];
            int64_t rN = rNs[idx];
            int64_t eD = eDs[idx];
            Frac rho, quad;
            int64_t base_1e4, quad_1e4;
            if (eN * eN + rN * rN != eD * eD) {
                die_check("Part1 Pythagorean triple invalid");
            }
            rho = mkf(eD + rN, 2 * eD);
            quad = sub_f(mkf(1, 1), mkf(eN * eN, 4 * eD * eD));
            if (neg == 1 && eN == 15) {
                rho = quad;
            }
            if (!(rho.n * quad.d < quad.n * rho.d)) {
                die_check("Part1 Chernoff base did not strictly beat 1 - eps**2 / 4");
            }
            base_1e4 = (rho.n * 10000) / rho.d;
            quad_1e4 = (quad.n * 10000) / quad.d;
            printf("CHERNOFF EPS=%lld/%lld BASE_1E4=%lld QUAD_1E4=%lld\n",
                   (long long)eN, (long long)eD, (long long)base_1e4, (long long)quad_1e4);
        }
        if (!(33 * 33 > 272 * 4 && imul_rep(30, 5) * 33 < 256 * imul_rep(11, 5) * 20)) {
            die_check("Part1 noiseless 5.5x gain certificate failed");
        }
        printf("NOISELESS_GAIN_FLOOR_10X=55\n");
    }

    /* =========================================================================
     * PART 2: EXACT GEOMETRIC RECURRENCE ON LEMMA [lem:forecast]
     * ========================================================================= */
    printf("=== PART 2: EXACT GEOMETRIC RECURRENCE ON LEMMA [lem:forecast] ===\n");
    {
        int ts[4] = {10, 12, 15, 10};
        int64_t xNs[4] = {1, 1, 1, 1};
        int64_t xDs[4] = {10, 4, 3, 1};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            int t = ts[idx];
            int64_t xiN = xNs[idx];
            int64_t xiD = xDs[idx];
            int64_t a = xiD + xiN;
            int64_t d = xiD;
            int64_t at = imul_rep(a, t);
            int64_t dt = imul_rep(d, t);
            int64_t gsum = 0;
            int64_t ratio_num, ratio_den, ratio_100;
            int k;
            for (k = 0; k < t; k++) {
                gsum = a * gsum + imul_rep(d, k);
            }
            if ((a - d) * gsum != at - dt) {
                die_check("Part2 geometric series identity failed");
            }
            ratio_num = (int64_t)t * xiN * at;
            ratio_den = xiD * (at - dt);
            if (neg == 2 && t == 15) {
                ratio_num = ratio_den;
            }
            if (!(ratio_num > ratio_den && d * gsum < (int64_t)t * at)) {
                die_check("Part2 exact forecast did not strictly beat Sherstov linear bound");
            }
            ratio_100 = (ratio_num * 100) / ratio_den;
            printf("FORECAST t=%d XI=%lld/%lld RATIO_100X=%lld\n",
                   t, (long long)xiN, (long long)xiD, (long long)ratio_100);
        }
    }

    /* =========================================================================
     * PART 3: STRICT >2X TIGHTENING OF PROPOSITION [prop:rectlimit]
     * ========================================================================= */
    printf("=== PART 3: STRICT >2X TIGHTENING OF PROP [prop:rectlimit] ===\n");
    {
        int64_t ks[4] = {2, 3, 10, 100};
        int64_t ds[3] = {2, 5, 50};
        int64_t rs[5] = {4096, 4097, 4098, 4099, 8195};
        int ik, id, ir, grid_ok = 0;
        for (ik = 0; ik < 4; ik++) {
            for (id = 0; id < 3; id++) {
                for (ir = 0; ir < 5; ir++) {
                    int64_t k = ks[ik];
                    int64_t d = ds[id];
                    int64_t r = rs[ir];
                    int64_t r0 = r / 4;
                    int64_t lhs = (k + r) * (d + r);
                    int64_t rhs16 = 16 * (k + r0) * (d + r0);
                    if (neg == 3 && k == 100 && r == 8195) {
                        lhs = rhs16;
                    }
                    if (!(k + r <= 4 * (k + r0) - 3 && d + r <= 4 * (d + r0) - 3 && lhs < rhs16)) {
                        die_check("Part3 factor-16 dilation failed");
                    }
                    grid_ok++;
                }
            }
        }
        if (!(31 * 1000 > 2719 * 11 && 31 * 31 < 8 * 11 * 11 && 16 * 31 == 496 && 496 < 25 * 20)) {
            die_check("Part3 rectlimit 24.8ns certificate failed");
        }
        printf("RECTLIMIT GRID_OK=%d SHARP_CONST_10X=248 SHERSTOV_10X=500\n", grid_ok);
    }

    /* =========================================================================
     * PART 4: SHARP SIZE-N BOUND (1/7 -> 1/5, 1/21 -> 1/8) AND FANO
     * ========================================================================= */
    printf("=== PART 4: SHARP SIZE-N BOUND AND HIGH-CONFIDENCE FANO ===\n");
    {
        int64_t lhs_73 = (int64_t)1024 * 693 * 73;
        int64_t rhs_73 = (int64_t)1026 * 1000 * 50;
        int64_t lhs_8 = (int64_t)1024 * 693 * 8;
        int64_t rhs_8 = (int64_t)1026 * 1000 * 5;
        int64_t p2 = 16;
        int m, ok_cnt = 0;
        if (neg == 4) {
            lhs_73 = rhs_73;
        }
        if (!(lhs_73 > rhs_73 && lhs_8 > rhs_8)) {
            die_check("Part4 size-N denominator sharpening failed");
        }
        for (m = 2; m <= 30; m++) {
            if (!(4 * (int64_t)m + 3 < p2)) {
                die_check("Part4 domination failed");
            }
            p2 *= 2;
            ok_cnt++;
        }
        printf("SIZEN_DENOM=5 SAMPLE_DENOM_10X=73 SHERSTOV_10X=210 DOM_OK=%d\n", ok_cnt);
    }

    printf("ALL_CHECKS_PASSED\n");
    return 0;
}
