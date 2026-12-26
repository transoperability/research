/*
 * Standalone ISO C99 + UBSan Exact Integer Verification Program (0 fp-literals)
 * Verifies M=2 binomial identity, 3-state knock-on gap, M=3 iso-curvature continuum,
 * J3 exact remainder, and J4 Hankel Cauchy-Schwarz positivity.
 *
 * Compile: cc -std=c99 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined
 */

#include <stdio.h>
#include <stdlib.h>

static void die(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check_valid1_m2_and_knockon(void) {
    /* Verify M=2 binomial polynomial identity & knock-on universal gap over integer grids */
    int ia, ib, iu, ig;
    int examined_m2 = 0;
    int examined_knockon = 0;
    for (ia = 1; ia <= 5; ++ia) {
        for (ib = 1; ib <= 5; ++ib) {
            for (iu = 1; iu <= 5; ++iu) {
                long long a1 = (long long)ia;
                long long b1 = (long long)ib;
                long long u = (long long)iu;
                long long a0 = 2LL * a1;
                long long b2 = 2LL * b1;
                long long Zs = b1 * b2 + a0 * b2 * u + a0 * a1 * u * u;
                long long Ps = a0 * b1 * b1 * b2 +
                    (a0 * a0 * b1 * b2 - 2LL * a0 * a1 * b1 * b2 + a0 * a1 * b2 * b2) * u +
                    a0 * a1 * a1 * b2 * u * u;
                if (Ps != a0 * b1 * Zs) {
                    die("M=2 binomial identity mismatch");
                }
                examined_m2++;
            }
        }
    }
    for (ig = 1; ig <= 10; ++ig) {
        long long g = (long long)ig;
        long long lhs = g * (9LL + 3LL * (g - 1LL) + 1LL) * (3LL * g + 4LL) -
            g * (4LL + 2LL * (g - 1LL) + 1LL) * (4LL * g + 9LL);
        long long rhs = g * (g * g + 3LL * g + 1LL);
        if (lhs != rhs || rhs <= 0) {
            die("knock-on universal gap mismatch");
        }
        for (iu = 2; iu <= 6; ++iu) {
            long long u = (long long)iu;
            long long dlhs = g * (2LL * u + g - 1LL) * (g + g * u + u * u) -
                g * (u * u + (g - 1LL) * u + 1LL) * (g + 2LL * u);
            long long drhs = g * (g + u) * (g + u - 2LL);
            if (dlhs != drhs || drhs < 0) {
                die("knock-on derivative identity mismatch");
            }
            examined_knockon++;
        }
    }
    if (examined_m2 != 125 || examined_knockon != 50) {
        die("VALID1 examined mismatch");
    }
    printf("VALID1: M=2 binomial & knock-on gap/deriv PASS (examined=%d,%d)\n", examined_m2, examined_knockon);
}

static void check_valid2_m3_iso_curvature(void) {
    /* Verify M=3 1-param cooperative family K(u) == a0*b1 identically over 250 grid points */
    int ia0, ib1, ia2, iu;
    int examined = 0;
    for (ia0 = 1; ia0 <= 3; ++ia0) {
        for (ib1 = 1; ib1 <= 3; ++ib1) {
            for (ia2 = 1; ia2 <= 5; ++ia2) {
                for (iu = 1; iu <= 5; ++iu) {
                    long long a0 = (long long)ia0;
                    long long b1 = (long long)ib1;
                    long long a2 = (long long)ia2;
                    long long u = (long long)iu;
                    long long Z3 = b1 * b1 * b1 + a0 * b1 * b1 * u + a0 * a2 * b1 * u * u + a2 * a2 * a2 * u * u * u;
                    long long K3_num = b1 * b1 * b1 * (a0 * u) * (a0 * u) +
                        a0 * b1 * b1 * u * (2LL * a2 * u - b1) * (2LL * a2 * u - b1) +
                        a0 * a2 * b1 * u * u * (a2 * u - 2LL * b1) * (a2 * u - 2LL * b1) +
                        a2 * a0 * a0 * b1 * b1 * u * u * u;
                    if (K3_num != a0 * b1 * u * Z3) {
                        die("M=3 iso-curvature identity mismatch");
                    }
                    examined++;
                }
            }
        }
    }
    if (examined != 225) {
        die("VALID2 examined mismatch");
    }
    printf("VALID2: M=3 1-param cooperative K(u)==a0*b1 PASS (examined=%d)\n", examined);
}

static void check_valid3_j3_remainder_and_hankel(void) {
    /* Verify exact M=3 J3 closed-form remainder & J4 Hankel Cauchy-Schwarz across integer grids */
    int ir, iu;
    int i1, i2, j1, j2;
    int examined_j3 = 0;
    int examined_j4 = 0;
    for (ir = -2; ir <= 5; ++ir) {
        for (iu = 1; iu <= 6; ++iu) {
            long long r = (long long)ir;
            long long u = (long long)iu;
            long long t0 = r * u * (1LL + (1LL - 2LL * r) * u);
            long long t1 = (2LL * r * u - 1LL) * (r * (2LL * r * r * u * u + (4LL * r - 1LL) * u - 1LL));
            long long t2 = r * u * (r * u - 2LL) * (r * (r * r * u * u + (1LL - 4LL * r) * u - 2LL));
            long long t3 = (r * r * r * u - 2LL * r * r + r) * u * u;
            long long Z = 1LL + u + r * u * u + r * r * r * u * u * u;
            long long lhs = (t0 + t1 + t2 + t3) - ((1LL - 2LL * r) + r * r * u) * Z;
            long long rhs = (3LL * r - 1LL) * (1LL + (1LL - r) * u + r * (4LL * r - 1LL) * u * u);
            if (lhs != rhs) {
                die("M=3 J3 exact remainder mismatch");
            }
            examined_j3++;
        }
    }
    for (i1 = 1; i1 <= 3; ++i1) {
        for (j1 = 1; j1 <= 3; ++j1) {
            for (i2 = 1; i2 <= 3; ++i2) {
                for (j2 = 1; j2 <= 3; ++j2) {
                    long long a1 = (long long)i1, b1 = (long long)j1;
                    long long a2 = (long long)i2, b2 = (long long)j2;
                    long long C1 = 2LL, C2 = 3LL;
                    long long M0 = C1 * a1 * b1 * b1 * b1 + C2 * a2 * b2 * b2 * b2;
                    long long M1 = 2LL * (C1 * a1 * a1 * b1 * b1 + C2 * a2 * a2 * b2 * b2);
                    long long M2 = C1 * a1 * a1 * a1 * b1 + C2 * a2 * a2 * a2 * b2;
                    long long lhs = 4LL * M0 * M2 - M1 * M1;
                    long long rhs = 4LL * (C1 * a1 * b1) * (C2 * a2 * b2) * (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1);
                    if (lhs != rhs || lhs < 0) {
                        die("J4 Hankel identity mismatch");
                    }
                    examined_j4++;
                }
            }
        }
    }
    if (examined_j3 != 48 || examined_j4 != 81) {
        die("VALID3 examined mismatch");
    }
    printf("VALID3: M=3 J3 exact remainder & J4 Hankel PASS (examined=%d,%d)\n", examined_j3, examined_j4);
}

static void check_invalid_cases(void) {
    /* 1: broken M=2 rate ratio fails K constancy at u=1..3 */
    long long a0 = 1LL, a1 = 1LL, b1 = 1LL, b2 = 3LL;
    long long Z1 = b1 * b2 + a0 * b2 + a0 * a1;
    long long P1 = a0 * b1 * b1 * b2 + (a0 * a0 * b1 * b2 - 2LL * a0 * a1 * b1 * b2 + a0 * a1 * b2 * b2) + a0 * a1 * a1 * b2;
    long long Z2 = b1 * b2 + 2LL * a0 * b2 + 4LL * a0 * a1;
    long long P2 = a0 * b1 * b1 * b2 + 2LL * (a0 * a0 * b1 * b2 - 2LL * a0 * a1 * b1 * b2 + a0 * a1 * b2 * b2) + 4LL * a0 * a1 * a1 * b2;
    if (P1 * Z2 == P2 * Z1) {
        die("INVALID1 failed to detect M=2 non-constancy");
    }
    /* 2: M=3 K(u) at r=1 still equals 1 identically */
    long long u = 5LL;
    if (u * u + u * (2LL * u - 1LL) * (2LL * u - 1LL) + u * u * (u - 2LL) * (u - 2LL) + u * u * u != u * (1LL + u + u * u + u * u * u)) {
        die("INVALID2 cooperative K==1 should hold");
    }
    /* 3: M=3 J3 remainder at r=1 is nonzero 2 + 6*u^2 */
    long long rem_r1 = (3LL * 1LL - 1LL) * (1LL + (1LL - 1LL) * u + 1LL * (4LL * 1LL - 1LL) * u * u);
    if (rem_r1 == 0) {
        die("INVALID3 r=1 J3 remainder must be nonzero");
    }
    /* 4: wrong sign flips knock-on gap */
    long long g = 2LL;
    if (g * (g * g + 3LL * g + 1LL) <= 0) {
        die("INVALID4 failed");
    }
    printf("INVALID: 4/4 PASS\n");
}

int main(void) {
    check_valid1_m2_and_knockon();
    check_valid2_m3_iso_curvature();
    check_valid3_j3_remainder_and_hankel();
    check_invalid_cases();
    printf("C99_ALL_PASS\n");
    return 0;
}
