/*
 * Exact Rational Certificates for Lennard-Jones Clusters (arXiv:2611.37098v1 prior art):
 *   - N=6 Regular Octahedron uniform-scaling SOS (-3267/257)
 *   - N=13 Mackay Icosahedron (-287282/6481) vs. FCC Cuboctahedron (-736997334/18026329)
 *     under uniform radial scaling (does NOT prove global optimality over Omega_13)
 *   - 3D Centered Gram Trace Identity & Tangent Lower / Bernstein Secant Upper Supports
 *
 * Strict ISO C99 (-std=c99 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined):
 *   - 0 __int128 extensions, 0 float/double, 0 UB, 0 warnings
 *
 * Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
 * Date: 2026-12-15
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fprintf(stderr, "FAIL: %s\n", msg);
        exit(1);
    }
}

static int verify_lj6_octahedron(void) {
    int count = 0;
    int64_t tn;
    int64_t td = 10;
    for (tn = 1; tn <= 30; ++tn) {
        int64_t e6_num = 3 * (257 * tn * tn - 528 * tn * td);
        int64_t shifted = 257 * e6_num + 64 * 3267 * td * td;
        int64_t rhs = 3 * (257 * tn - 264 * td) * (257 * tn - 264 * td);
        check_cond(shifted == rhs && shifted >= 0, "LJ6 octahedron SOS failed");
        count++;
    }
    check_cond(257 * 12 - 3267 == -183, "LJ6 diagonal gain check failed");
    count++;
    return count;
}

static int verify_lj13_icosahedron(void) {
    int count = 0;
    int64_t tn;
    int64_t td = 5;

    /* Q(sqrt(5)) conjugate cancellation integer checks */
    check_cond(2 * (125 + 3 * 5 * 5) == 400, "pow3 cancellation failed");
    check_cond(2 * (15625 + 15 * 625 * 5 + 15 * 25 * 25 + 125) == 144000, "pow6 cancellation failed");
    check_cond(512 * 25 == 32 * 400 && 262144 * 1125 == 2048 * 144000, "a_adj+a_next identity failed");
    count += 3;

    for (tn = 1; tn <= 20; ++tn) {
        int64_t e13_num = 58329 * tn * tn - 145536 * tn * td;
        int64_t shifted = 58329 * e13_num + 2048LL * 9LL * 287282LL * td * td;
        int64_t diff = 58329 * tn - 72768 * td;
        int64_t rhs = diff * diff;
        check_cond(shifted == rhs && shifted >= 0, "LJ13 icosahedron SOS failed");
        count++;
    }

    {
        int64_t gap_num = (-736997334LL) * 6481LL - (-287282LL) * 18026329LL;
        check_cond(gap_num == 402160126124LL && gap_num > 0, "LJ13 cuboct-icos gap failed");
        count++;
    }
    return count;
}

static int verify_gram_and_bernstein(void) {
    int count = 0;
    /* Centered 3D Gram trace identity on N=6 octahedron and N=13 cuboctahedron */
    {
        const int64_t oct[6][3] = {{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};
        int64_t s1[3] = {0,0,0}, s2[3] = {0,0,0}, pair_tot = 0;
        int i, j, c;
        for (i = 0; i < 6; ++i) {
            for (c = 0; c < 3; ++c) {
                s1[c] += oct[i][c];
                s2[c] += oct[i][c] * oct[i][c];
            }
            for (j = i + 1; j < 6; ++j) {
                for (c = 0; c < 3; ++c) {
                    int64_t d = oct[i][c] - oct[j][c];
                    pair_tot += d * d;
                }
            }
        }
        int64_t trace_lhs = 6 * (s2[0] + s2[1] + s2[2]) - (s1[0]*s1[0] + s1[1]*s1[1] + s1[2]*s1[2]);
        check_cond(trace_lhs == pair_tot && pair_tot == 36, "Octahedron Gram trace failed");
        count++;
    }
    {
        int64_t cubo[13][3];
        int idx = 1, s1_s, s2_s;
        int64_t s1[3] = {0,0,0}, s2[3] = {0,0,0}, pair_tot = 0;
        int i, j, c;
        cubo[0][0] = 0; cubo[0][1] = 0; cubo[0][2] = 0;
        for (s1_s = -1; s1_s <= 1; s1_s += 2) {
            for (s2_s = -1; s2_s <= 1; s2_s += 2) {
                cubo[idx][0] = s1_s; cubo[idx][1] = s2_s; cubo[idx][2] = 0; idx++;
                cubo[idx][0] = s1_s; cubo[idx][1] = 0; cubo[idx][2] = s2_s; idx++;
                cubo[idx][0] = 0; cubo[idx][1] = s1_s; cubo[idx][2] = s2_s; idx++;
            }
        }
        for (i = 0; i < 13; ++i) {
            for (c = 0; c < 3; ++c) {
                s1[c] += cubo[i][c];
                s2[c] += cubo[i][c] * cubo[i][c];
            }
            for (j = i + 1; j < 13; ++j) {
                for (c = 0; c < 3; ++c) {
                    int64_t d = cubo[i][c] - cubo[j][c];
                    pair_tot += d * d;
                }
            }
        }
        int64_t trace_lhs = 13 * (s2[0] + s2[1] + s2[2]) - (s1[0]*s1[0] + s1[1]*s1[1] + s1[2]*s1[2]);
        check_cond(trace_lhs == pair_tot && pair_tot == 312, "Cuboctahedron Gram trace failed");
        count++;
    }

    /* Tangent lower support and Bernstein secant upper support on [t0, t1] */
    {
        int64_t t0 = 5, t1 = 25, t;
        for (t = t0; t <= t1; ++t) {
            int64_t val = t * t - 2 * t;
            int64_t tan_v = (t0 * t0 - 2 * t0) + (2 * t0 - 2) * (t - t0);
            int64_t sec_v = (t0 * t0 - 2 * t0) + (t0 + t1 - 2) * (t - t0);
            check_cond(val - tan_v == (t - t0) * (t - t0) && val >= tan_v, "Tangent support failed");
            check_cond(sec_v - val == (t1 - t) * (t - t0) && sec_v >= val, "Bernstein secant failed");
            count++;
        }
    }
    return count;
}

int main(void) {
    int c1 = verify_lj6_octahedron();
    int c2 = verify_lj13_icosahedron();
    int c3 = verify_gram_and_bernstein();
    int total = c1 + c2 + c3;

    check_cond(c1 == 31, "c1 mismatch");
    check_cond(c2 == 24, "c2 mismatch");
    check_cond(c3 == 23, "c3 mismatch");
    check_cond(total == 78, "total mismatch");

    printf("C99 UBSan VERIFY: LJ6Oct=%d LJ13Icos=%d GramBernstein=%d | total=%d ALL_PASS\n",
           c1, c2, c3, total);
    return 0;
}
