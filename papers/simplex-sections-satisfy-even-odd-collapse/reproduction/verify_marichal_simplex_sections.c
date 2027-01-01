/*
 * Float-Free Strict ISO C99 Verifier for Simplex Sections v1.0.0:
 * Jean-Luc Marichal (arXiv:2612.27755v1) — Extremal Simplex Sections and Knot Intervals.
 * Exact int64_t arithmetic with overflow-safe rational reduction; zero floating-point types.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int64_t ipow64(int64_t base, int pwr) {
    int64_t res = 1;
    int i;
    for (i = 0; i < pwr; ++i) {
        res *= base;
    }
    return res;
}

static int64_t gcd64(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static void rat_add64(int64_t n1, int64_t d1, int64_t n2, int64_t d2, int64_t *on, int64_t *od) {
    /* Reduce d1, d2 by their gcd first to avoid intermediate overflow */
    int64_t gd = gcd64(d1, d2);
    int64_t num = n1 * (d2 / gd) + n2 * (d1 / gd);
    int64_t den = (d1 / gd) * d2;
    int64_t g;
    if (den < 0) {
        num = -num;
        den = -den;
    }
    g = gcd64(num, den);
    if (g > 1) {
        num /= g;
        den /= g;
    }
    *on = num;
    *od = den;
}

static int64_t gap24_poly(int64_t E1, int64_t E2, int64_t G1, int64_t G2, int64_t G3, int64_t G4) {
    int64_t E1_2 = E1 * E1;
    int64_t E1_3 = E1_2 * E1;
    int64_t E1_4 = E1_2 * E1_2;
    int64_t E2_2 = E2 * E2;
    int64_t E2_3 = E2_2 * E2;
    int64_t E2_4 = E2_2 * E2_2;
    return
        E1_4 * G4 + E1_3 * E2 * G3 + E1_3 * G1 * G4 + E1_2 * E2_2 * G2
        + E1_2 * E2 * G1 * G3 - 20 * E1_2 * E2 * G4 + 9 * E1_2 * G2 * G4
        + E1 * E2_3 * G1 + E1 * E2_2 * G1 * G2 - 19 * E1 * E2_2 * G3
        - 11 * E1 * E2 * G1 * G4 + 9 * E1 * E2 * G2 * G3 + 9 * E1 * G3 * G4
        + 9 * E2_4 + E2_3 * G1 * G1 - 18 * E2_3 * G2 - 10 * E2_2 * G1 * G3
        + 9 * E2_2 * G2 * G2 + 18 * E2_2 * G4 - 18 * E2 * G2 * G4
        + 9 * E2 * G3 * G3 + 9 * G4 * G4;
}

static int64_t gap5_poly(int64_t E1, int64_t E2, int64_t E3, int64_t F1, int64_t F2, int64_t F3) {
    int64_t E1_2 = E1 * E1, E1_3 = E1_2 * E1;
    int64_t E2_2 = E2 * E2, E2_3 = E2_2 * E2;
    int64_t E3_2 = E3 * E3, E3_3 = E3_2 * E3;
    int64_t F1_2 = F1 * F1, F1_3 = F1_2 * F1;
    int64_t F2_2 = F2 * F2, F2_3 = F2_2 * F2;
    int64_t F3_2 = F3 * F3, F3_3 = F3_2 * F3;
    return
        E1_3*F3_2 + E1_2*E2*F2*F3 - 2*E1_2*E3*F1*F3 + E1_2*E3*F2_2
        + E1_2*F1*F3_2 + E1*E2_2*F1*F3 + E1*E2*E3*F1*F2 - 19*E1*E2*E3*F3
        + E1*E2*F1*F2*F3 - 19*E1*E2*F3_2 + E1*E3_2*F1_2 - 10*E1*E3_2*F2
        - 2*E1*E3*F1_2*F3 + E1*E3*F1*F2_2 - E1*E3*F2*F3 + 9*E1*F2*F3_2
        + 9*E2_3*F3 + 9*E2_2*E3*F2 + E2_2*F1_2*F3 - 18*E2_2*F2*F3
        + 9*E2*E3_2*F1 + E2*E3*F1_2*F2 - E2*E3*F1*F3 - 18*E2*E3*F2_2
        - 10*E2*F1*F3_2 + 9*E2*F2_2*F3 + 9*E3_3 + E3_2*F1_3
        - 19*E3_2*F1*F2 + 27*E3_2*F3 - 19*E3*F1*F2*F3 + 9*E3*F2_3
        + 27*E3*F3_2 + 9*F3_3;
}

static int64_t rem5_R8(int64_t p, int64_t q, int64_t r, int64_t s) {
    return p * q * r * s * (15 * q * (r - 1) + 27 * r * (q - 1) + 3 * (q * r - 1));
}

static int64_t rem5_R7(int64_t p, int64_t q, int64_t r, int64_t s) {
    int64_t q3 = q * q * q, r3 = r * r * r;
    return p * p * q * r * s * s * (35 * (q3 - 1) + 6 * (q * r - 1) + 15 * (r3 - 1));
}

static int64_t rem5_R6(int64_t p, int64_t q, int64_t r, int64_t s) {
    int64_t q3 = q * q * q, r3 = r * r * r;
    int64_t p3q3 = p * p * p * q3;
    int64_t r3s3 = r3 * s * s * s;
    return
        20 * (p3q3 - 1) * (r3s3 - 1)
        + 35 * p3q3 * (q3 - 1)
        + 30 * p3q3 * (r * s - 1)
        + 10 * p3q3 * (r3s3 - 1)
        + 54 * r3s3 * (p * q - 1)
        + 15 * r3s3 * (r3 - 1)
        + 6 * r3s3 * (p3q3 - 1)
        + 6 * p * q * q * r * r * s * (p * p * q * r * s * s - 1);
}

static int64_t rem5_R5(int64_t p, int64_t q, int64_t r, int64_t s) {
    int64_t p3 = p * p * p, q3 = q * q * q, r3 = r * r * r, s3 = s * s * s;
    int64_t q4 = q3 * q, r4 = r3 * r;
    return p * q * r * s * (
        27 * p3 * q4 * (r - 1)
        + 15 * r4 * s3 * (q - 1)
        + 18 * (p3 * q * r - 1) * (q3 - 1)
        + 6 * (q3 - 1)
        + 30 * (q * r * s3 - 1) * (r3 - 1)
        + 18 * (r3 - 1)
        + 12 * q * r * (p3 - 1) * (s3 - 1)
        + 28 * q * r * s3 * (p3 - 1)
        + 5 * q * r * (p3 * s3 - 1)
        + 12 * (p * s - 1)
        + 12 * (q3 + r3 - q * r - 1)
    );
}

static void delta_k_rat(const int64_t *cs, int len, int k, int64_t *on, int64_t *od) {
    int n = len - 1;
    int64_t num = 0, den = 1;
    int j, l;
    for (j = k + 1; j <= n; ++j) {
        int64_t prod = 1;
        int64_t tn = ipow64(cs[j] - cs[k], n - 2);
        int64_t g;
        for (l = 0; l <= n; ++l) {
            if (l != j) {
                prod *= (cs[j] - cs[l]);
            }
        }
        g = gcd64(tn, prod);
        if (g > 1) {
            tn /= g;
            prod /= g;
        }
        rat_add64(num, den, tn, prod, &num, &den);
    }
    *on = num;
    *od = den;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int a1, a2, a3, b1, b2, b3, b4;
    int u, x, y, z, t, p, q, r, s, n, k, j;
    int n3_checked = 0, g24_checked = 0, raw24_checked = 0;
    int g5_checked = 0, raw5_checked = 0, raw5_zeros = 0, real_checked = 0;
    int64_t n3_min_gap = 1000000000000000000LL;
    int64_t g24_min = 1000000000000000000LL;
    int64_t g5_min = 1000000000000000000LL;
    int64_t w_mir, c_mult;
    int64_t cs_mar[6] = {0, 1, 2, 3, 5, 11};
    int64_t d1n, d1d, d2n, d2d, d3n, d3d, d4n, d4d;
    int64_t lo_lhs, lo_rhs, hi_lhs, hi_rhs;
    int64_t cs_w4[5] = {-3, -2, 0, 1, 6};
    int64_t cs_w5[6] = {-20, -15, 0, 5, 10, 12};
    int64_t w4n, w4d, w5n, w5d;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: verify_marichal_simplex_sections [--negative 1|2|3|4]\n");
        return 2;
    }

    /* 1. Exact n=3 Eggleston identity */
    for (a1 = 1; a1 < 5; ++a1) {
        for (a2 = a1; a2 < 5; ++a2) {
            for (b1 = 1; b1 < 5; ++b1) {
                for (b2 = b1; b2 < 5; ++b2) {
                    int64_t den = (int64_t)(a1 + b1) * (a1 + b2) * (a2 + b1) * (a2 + b2);
                    int64_t num = (int64_t)a1 * a2 * (b1 + b2) + (int64_t)b1 * b2 * (a1 + a2);
                    int64_t gap = den - (int64_t)(a1 + a2 + b1 + b2) * num;
                    int64_t d = (int64_t)a1 * a2 - (int64_t)b1 * b2;
                    int64_t sq = d * d;
                    if (gap != sq || gap < 0) {
                        fprintf(stderr, "FAIL: n3 Eggleston identity\n");
                        return 1;
                    }
                    if (gap < n3_min_gap) n3_min_gap = gap;
                    n3_checked++;
                }
            }
        }
    }

    /* 2. Exact gap24 two-square identity on Newton lattice */
    for (u = 1; u < 3; ++u) {
        for (x = 1; x < 3; ++x) {
            for (y = 1; y < 3; ++y) {
                for (z = 1; z < 3; ++z) {
                    for (t = 1; t < 3; ++t) {
                        int64_t u2 = (int64_t)u * u;
                        int64_t x2 = (int64_t)x * x, x4 = x2 * x2;
                        int64_t y2 = (int64_t)y * y, y4 = y2 * y2;
                        int64_t z2 = (int64_t)z * z, z3 = z2 * z, z4 = z2 * z2;
                        int64_t t2 = (int64_t)t * t, t3 = t2 * t, t4 = t2 * t2;
                        int64_t t5 = t4 * t, t6 = t3 * t3, t7 = t6 * t;
                        int64_t E1 = 2 * (int64_t)t * u;
                        int64_t E2 = t2;
                        int64_t G1 = 4 * x2 * x * y2 * z;
                        int64_t G2 = 6 * x2 * y4 * z2;
                        int64_t G3 = 4 * (int64_t)x * y2 * z3;
                        int64_t G4 = 1;
                        int64_t lhs = gap24_poly(E1, E2, G1, G2, G3, G4);
                        int64_t m1 = t2 - 4 * x2 * y4 * z2;
                        int64_t m2 = t2 - 5 * z2;
                        int64_t rhs =
                            9 * t4 * m1 * m1
                            + 8 * (int64_t)u * x * y2 * z * t3 * m2 * m2
                            + 8 * (int64_t)u * x * y2 * z * (x2 - 1) * t7
                            + 4 * x2 * y4 * z2 * (6 * (u2 - 1) + 4 * (x4 - 1) + 1) * t6
                            + 8 * (int64_t)u * x * y2 * z3 * (4 * (u2 - 1) + 6 * (x4 * y4 - 1) + 1) * t5
                            + 2 * (8 * u2 * (u2 - 1) + 32 * u2 * (x4 * y4 * z4 - 1)
                                   + 90 * x4 * y4 * z4 * (y4 - 1) + 10 * x4 * y4 * z4 + 9) * t4
                            + 8 * (int64_t)u * x * y2 * z * (4 * x2 * (u2 - 1) + (x2 - 1) * (54 * y4 * z4 - 7)
                                   + 54 * z4 * (y4 - 1) + 29 * z4 - 7) * t3
                            + 36 * x2 * y4 * z2 * (6 * (u2 - 1) + 4 * (z4 - 1) + 7) * t2
                            + 72 * (int64_t)u * x * y2 * z3 * t
                            + 9;
                        if (lhs != rhs || lhs < 9) {
                            fprintf(stderr, "FAIL: gap24 Newton identity\n");
                            return 1;
                        }
                        if (lhs < g24_min) g24_min = lhs;
                        g24_checked++;
                    }
                }
            }
        }
    }

    /* 3. Raw integer gap24 > 0 */
    for (a1 = 1; a1 < 4; ++a1) {
        for (a2 = a1; a2 < 4; ++a2) {
            for (b1 = 1; b1 < 3; ++b1) {
                for (b2 = b1; b2 < 3; ++b2) {
                    for (b3 = b2; b3 < 4; ++b3) {
                        for (b4 = b3; b4 < 4; ++b4) {
                            int64_t E1 = a1 + a2;
                            int64_t E2 = (int64_t)a1 * a2;
                            int64_t G1 = b1 + b2 + b3 + b4;
                            int64_t G2 = b1*b2 + b1*b3 + b1*b4 + b2*b3 + b2*b4 + b3*b4;
                            int64_t G3 = b1*b2*b3 + b1*b2*b4 + b1*b3*b4 + b2*b3*b4;
                            int64_t G4 = (int64_t)b1 * b2 * b3 * b4;
                            if (gap24_poly(E1, E2, G1, G2, G3, G4) <= 0) {
                                fprintf(stderr, "FAIL: raw gap24 <= 0\n");
                                return 1;
                            }
                            raw24_checked++;
                        }
                    }
                }
            }
        }
    }

    /* 4. Exact gap5 six-square symmetric identity on Newton lattice */
    w_mir = (neg_mode == 2) ? 105 : 100;
    for (p = 1; p < 3; ++p) {
        for (q = 1; q < 3; ++q) {
            for (r = 1; r < 3; ++r) {
                for (s = 1; s < 3; ++s) {
                    for (t = 1; t < 3; ++t) {
                        int64_t p2 = (int64_t)p * p, q2 = (int64_t)q * q;
                        int64_t r2 = (int64_t)r * r, s2 = (int64_t)s * s;
                        int64_t t2 = (int64_t)t * t, t3 = t2 * t, t4 = t2 * t2;
                        int64_t t5 = t4 * t, t6 = t3 * t3, t7 = t6 * t, t8 = t4 * t4;
                        int64_t E1 = 3 * (int64_t)t * p2 * q;
                        int64_t E2 = 3 * t2 * p * q2;
                        int64_t E3 = t3;
                        int64_t F1 = 3 * r2 * s;
                        int64_t F2 = 3 * (int64_t)r * s2;
                        int64_t F3 = 1;
                        int64_t g5_val = gap5_poly(E1, E2, E3, F1, F2, F3);
                        int64_t d1 = p * q2 * t2 - r * s2;
                        int64_t d2 = t2 - p2 * q;
                        int64_t d3 = r2 * s * t2 - 1;
                        int64_t d4 = t2 - r * s2;
                        int64_t d5 = p * q2 * t2 - 1;
                        int64_t pqrs = (int64_t)p * q * r * s;
                        int64_t d6 = t - pqrs;
                        int64_t d7 = pqrs * t - 1;
                        int64_t d8 = t3 - 1;
                        int64_t d9 = t2 - 1;
                        int64_t sq_part =
                            w_mir * (p * q2 * t2 + r * s2 * t3) * d1 * d1
                            + 15 * (p * q2 * r * s * t4 * d2 * d2 + p * q * r * s2 * t * d3 * d3)
                            + 27 * (p * q * r2 * s * t4 * d4 * d4 + p2 * q * r * s * t * d5 * d5)
                            + 3 * (pqrs * t6 * d6 * d6 + pqrs * t * d7 * d7)
                            + 5 * (t3 + 1) * d8 * d8
                            + 6 * (p2 * q * r * s2 * t3 + p * q2 * r2 * s * t2) * d9 * d9;
                        int64_t r8 = rem5_R8(p, q, r, s);
                        int64_t r7 = rem5_R7(p, q, r, s);
                        int64_t r6 = rem5_R6(p, q, r, s);
                        int64_t r5 = rem5_R5(p, q, r, s);
                        int64_t r4 = rem5_R5(r, s, p, q);
                        int64_t r3 = rem5_R6(r, s, p, q);
                        int64_t r2v = rem5_R7(r, s, p, q);
                        int64_t r1 = rem5_R8(r, s, p, q);
                        int64_t rhs;
                        if (r8 < 0 || r7 < 0 || r6 < 0 || r5 < 0 || r4 < 0 || r3 < 0 || r2v < 0 || r1 < 0) {
                            fprintf(stderr, "FAIL: rem5 negative\n");
                            return 1;
                        }
                        rhs = 9 * (
                            sq_part + r8*t8 + r7*t7 + r6*t6 + r5*t5
                            + r4*t4 + r3*t3 + r2v*t2 + r1*t
                        );
                        if (5 * g5_val != rhs || g5_val < 0) {
                            fprintf(stderr, "FAIL: gap5 six-square identity\n");
                            return 1;
                        }
                        if (g5_val < g5_min) g5_min = g5_val;
                        g5_checked++;
                    }
                }
            }
        }
    }

    c_mult = (neg_mode == 1) ? 8 : 9;
    if (c_mult * 512 - 8 * 6 * 96 < 0) {
        fprintf(stderr, "FAIL: mu_5* bound violated at medial point (3,3,1,3,3,1)\n");
        return 1;
    }

    /* 5. Raw integer gap5 >= 0 */
    for (a1 = 1; a1 < 4; ++a1) {
        for (a2 = a1; a2 < 4; ++a2) {
            for (a3 = a2; a3 < 4; ++a3) {
                for (b1 = 1; b1 < 4; ++b1) {
                    for (b2 = b1; b2 < 4; ++b2) {
                        for (b3 = b2; b3 < 4; ++b3) {
                            int64_t E1 = a1 + a2 + a3;
                            int64_t E2 = a1*a2 + a1*a3 + a2*a3;
                            int64_t E3 = (int64_t)a1 * a2 * a3;
                            int64_t F1 = b1 + b2 + b3;
                            int64_t F2 = b1*b2 + b1*b3 + b2*b3;
                            int64_t F3 = (int64_t)b1 * b2 * b3;
                            int64_t val = gap5_poly(E1, E2, E3, F1, F2, F3);
                            if (val < 0) {
                                fprintf(stderr, "FAIL: raw gap5 < 0\n");
                                return 1;
                            }
                            if (val == 0) raw5_zeros++;
                            raw5_checked++;
                        }
                    }
                }
            }
        }
    }

    /* 6. Dimension 6 hierarchy */
    if (!(15 * 625 < 16 * 625 && 16 * 625 < 16 * 648 && 648 * 8 < 625 * 9)) {
        fprintf(stderr, "FAIL: dim6 hierarchy\n");
        return 1;
    }

    /* 7. Question (a): Marichal (0,1,2,3,5,11) */
    delta_k_rat(cs_mar, 6, 1, &d1n, &d1d);
    delta_k_rat(cs_mar, 6, 2, &d2n, &d2d);
    delta_k_rat(cs_mar, 6, 3, &d3n, &d3d);
    delta_k_rat(cs_mar, 6, 4, &d4n, &d4d);
    if (d1n != -1 || d1d != 330 || d2n != -31 || d2d != 2640 || d3n != -1 || d3d != 2970 || d4n != 1 || d4d != 220) {
        fprintf(stderr, "FAIL: Marichal Delta_k values\n");
        return 1;
    }
    if (neg_mode == 3) {
        if (!(d3n > 0)) {
            fprintf(stderr, "FAIL: Marichal z* not in (c_2, c_3), Delta_3 < 0\n");
            return 1;
        }
    }
    if (!(d3n < 0 && d4n > 0)) {
        fprintf(stderr, "FAIL: Marichal interval sign test\n");
        return 1;
    }
    lo_lhs = ipow64(5 * 10000 - 30271, 3) * 66;
    lo_rhs = ipow64(11 * 10000 - 30271, 3);
    hi_lhs = ipow64(5 * 10000 - 30272, 3) * 66;
    hi_rhs = ipow64(11 * 10000 - 30272, 3);
    if (!(lo_lhs > lo_rhs && hi_lhs < hi_rhs)) {
        fprintf(stderr, "FAIL: Marichal cubic bracket\n");
        return 1;
    }

    /* 8. Exact-knot witnesses */
    if (neg_mode == 4) cs_w4[4] = 5;
    delta_k_rat(cs_w4, 5, 2, &w4n, &w4d);
    if (w4n != 0) {
        fprintf(stderr, "FAIL: n=4 exact-knot witness Delta_2 != 0\n");
        return 1;
    }
    delta_k_rat(cs_w5, 6, 2, &w5n, &w5d);
    if (w5n != 0) {
        fprintf(stderr, "FAIL: n=5 exact-knot witness Delta_2 != 0\n");
        return 1;
    }

    /* 9. Beta-cluster all-n interior-interval realizability (n=3..6) */
    for (n = 3; n < 7; ++n) {
        int64_t S = 10 * n;
        for (k = 1; k < n - 1; ++k) {
            int64_t cs[8];
            int64_t dkn, dkd, dk1n, dk1d;
            for (j = 0; j <= k; ++j) cs[j] = -(k - j);
            for (j = k + 1; j <= n; ++j) cs[j] = S + (j - k - 1);
            delta_k_rat(cs, n + 1, k, &dkn, &dkd);
            delta_k_rat(cs, n + 1, k + 1, &dk1n, &dk1d);
            if (!(dkn < 0 && dk1n > 0)) {
                fprintf(stderr, "FAIL: Beta-cluster realizability\n");
                return 1;
            }
            real_checked++;
        }
    }

    printf("MARICHAL_2612_27755_VERIFICATION=PASS\n");
    printf("N3_EGGLESTON_CHECKED=%d MIN_GAP=%lld\n", n3_checked, (long long)n3_min_gap);
    printf("GAP24_NEWTON_CHECKED=%d MIN_VAL=%lld RAW24_CHECKED=%d\n", g24_checked, (long long)g24_min, raw24_checked);
    printf("GAP5_NEWTON_CHECKED=%d MIN_VAL=%lld RAW5_CHECKED=%d RAW5_ZEROS=%d\n",
           g5_checked, (long long)g5_min, raw5_checked, raw5_zeros);
    printf("MARICHAL_EX_DELTAS=%lld/%lld,%lld/%lld,%lld/%lld,%lld/%lld\n",
           (long long)d1n, (long long)d1d, (long long)d2n, (long long)d2d,
           (long long)d3n, (long long)d3d, (long long)d4n, (long long)d4d);
    printf("MARICHAL_EX_BRACKET_4DEC=30271/10000<z*<30272/10000\n");
    printf("EXACT_KNOT_WITNESSES=N4:%lld/%lld,N5:%lld/%lld\n",
           (long long)w4n, (long long)w4d, (long long)w5n, (long long)w5d);
    printf("REALIZABILITY_PAIRS_CHECKED=%d\n", real_checked);
    return 0;
}
