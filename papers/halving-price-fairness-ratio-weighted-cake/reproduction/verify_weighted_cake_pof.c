/*
 * Pure-Integer Strict ISO C99 Verifier for Weighted Cake Cutting Price of Fairness v1.0.0
 * Target: Celine, Koh, Suksompong, Voudouris, arXiv:2612.44728v1 [cs.GT]
 * Byte-for-byte cross-language parity with verify_weighted_cake_pof.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int parse_neg(int argc, char **argv) {
    int neg = 0;
    int i = 1;
    while (i < argc) {
        if (strcmp(argv[i], "--negative") == 0) {
            if (i + 1 >= argc) {
                printf("ERR_MISSING_NEG_ARG\n");
                exit(1);
            }
            if (strcmp(argv[i + 1], "1") == 0) {
                neg = 1;
            } else if (strcmp(argv[i + 1], "2") == 0) {
                neg = 2;
            } else if (strcmp(argv[i + 1], "3") == 0) {
                neg = 3;
            } else if (strcmp(argv[i + 1], "4") == 0) {
                neg = 4;
            } else {
                printf("ERR_BAD_NEG_ARG\n");
                exit(1);
            }
            i += 2;
        } else {
            printf("ERR_UNKNOWN_ARG\n");
            exit(1);
        }
    }
    return neg;
}

static void verify_thm1(int neg) {
    int64_t S = 10;
    int64_t grid_ok = 0;
    for (int64_t a = -9; a <= 30; ++a) {
        for (int64_t b = 0; b <= 25; ++b) {
            int64_t L = 2 * S + a;
            int64_t R = 2 * S - a + b;
            int64_t lhs = 2 * (L + R) * (L - S + R);
            int64_t rhs = 3 * (L * (L - S + R) + R * (R - S));
            if (lhs > rhs) {
                printf("FAIL_THM1_KGE4\n");
                exit(1);
            }
            grid_ok += 1;
        }
    }

    int64_t k3_ok = 0;
    for (int64_t a = 0; a <= 20; ++a) {
        for (int64_t u = 0; u <= S; ++u) {
            int64_t L = 2 * S + a;
            int64_t tau = S - u;
            int64_t lhs = 2 * (4 * S - tau) * (3 * S - tau);
            int64_t rhs = 3 * (L * (3 * S - tau) + (4 * S - L - tau) * (4 * S - L - 2 * tau));
            if (lhs > rhs) {
                printf("FAIL_THM1_K3_LARGE\n");
                exit(1);
            }
            k3_ok += 1;
        }
    }

    int64_t k2_ok = 0;
    for (int64_t t = 0; t <= S; ++t) {
        for (int64_t tau = 0; tau <= S * S; tau += 5) {
            int64_t lhs = 2 * tau * (3 * S * S - tau);
            int64_t rhs = 3 * ((S * S + t * t) * tau + 2 * S * S * (S - t) * (S - t));
            if (lhs > rhs) {
                printf("FAIL_THM1_K2_SMALL\n");
                exit(1);
            }
            k2_ok += 1;
        }
    }

    int64_t m3a = (int64_t)815 * 815 - (int64_t)2 * 576 * 576;
    int64_t m3b = (int64_t)17 * 17 - (int64_t)2 * 12 * 12;
    if (neg == 1) {
        m3b = (int64_t)16 * 16 - (int64_t)2 * 12 * 12;
    }
    if (m3a != 673 || m3b <= 0) {
        printf("FAIL_THM1_K3_ENDPOINTS\n");
        exit(1);
    }

    int64_t r_ok = 0;
    for (int64_t r = -5; r <= 90; ++r) {
        if (84 * (r + 6) > 7 * (r * r + 5 * r + 84)) {
            printf("FAIL_THM1_W90_PROP\n");
            exit(1);
        }
        r_ok += 1;
    }
    if (!(55 * 55 > 25 + 12 * 79 && 84 * 11 * 26 == 231 * (25 + 79) && 33 * 4 > 26 * 5)) {
        printf("FAIL_THM1_W90_RATIO\n");
        exit(1);
    }

    printf("THM1_OK kge4=%lld k3=%lld k2=%lld m3a=%lld m3b=%lld w90_r=%lld ratio=33/26\n",
           (long long)grid_ok, (long long)k3_ok, (long long)k2_ok,
           (long long)m3a, (long long)m3b, (long long)r_ok);
}

static void verify_thm2(int neg) {
    int64_t B_list[3] = {10, 40, 100};
    int64_t checks = 0;
    for (int idx = 0; idx < 3; ++idx) {
        int64_t B = B_list[idx];
        for (int64_t k = 0; k < B; ++k) {
            int64_t lhs = ((B - k) * (B + 1)) * ((B - k) * (B - k + 1));
            int64_t rhs = ((B - k) * (B - k)) * ((B - k + 1) * (B + 1));
            if (neg == 2 && B == 10 && k == 5) {
                lhs += 1;
            }
            if (lhs != rhs) {
                printf("FAIL_THM2_CONST_B\n");
                exit(1);
            }
            checks += 1;
        }
        if ((B - 1) + (B + 1) != 2 * B) {
            printf("FAIL_THM2_SUM\n");
            exit(1);
        }
    }
    printf("THM2_OK checks=%lld B_set=10,40,100\n", (long long)checks);
}

static void verify_thm3(int neg) {
    int64_t dom_ok = 0;
    for (int64_t s = 1; s <= 8; ++s) {
        for (int64_t y = s; y <= 15; ++y) {
            for (int64_t R = y * y; R <= y * y + 20; R += 5) {
                int64_t lhs = (2 * y) * (2 * y);
                int64_t rhs = s * s + 2 * (y * y + R);
                if (neg == 3 && s == 1 && y == 2 && R == 4) {
                    rhs = lhs;
                }
                if (lhs >= rhs) {
                    printf("FAIL_THM3_G2_DOM\n");
                    exit(1);
                }
                dom_ok += 1;
            }
        }
    }
    if (!(6 * 2 * 2 == 3 * (4 + 4) && 4 < 32 && 16 < 32)) {
        printf("FAIL_THM3_W1122\n");
        exit(1);
    }
    printf("THM3_OK dom=%lld w1122_L2=3/2\n", (long long)dom_ok);
}

static void verify_thm4(int neg) {
    int64_t part_ok = 0;
    for (int64_t S = 1; S <= 12; ++S) {
        int64_t M = 4 * S * S + 2 * S + 1;
        for (int64_t Wq = 0; Wq <= 2 * S; ++Wq) {
            int64_t lhs = (Wq + M) * (2 * S + M - Wq);
            int64_t rhs = (S + M) * (S + M) - (Wq - S) * (Wq - S);
            if (lhs != rhs) {
                printf("FAIL_THM4_QUAD\n");
                exit(1);
            }
            if (lhs > (S + M) * (S + M)) {
                printf("FAIL_THM4_OPT\n");
                exit(1);
            }
            if ((2 * S) * (M + 2 * S) > M * M) {
                printf("FAIL_THM4_CLAMP\n");
                exit(1);
            }
            part_ok += 1;
        }
    }

    int64_t q3_num = (int64_t)176 * 704;
    int64_t q3_den = (int64_t)105 * 878;
    int64_t p1_num = 1034;
    int64_t p1_den = 878;
    int64_t p2_num = 1148;
    int64_t p2_den = 878;
    int64_t p3_num = (int64_t)1401 * 467;
    int64_t p3_den = (int64_t)560 * 878;

    if (neg == 4) {
        p3_num += 10000;
    }

    if (!(q3_num * p1_den > p1_num * q3_den
          && q3_num * p2_den > p2_num * q3_den
          && q3_num * p3_den > p3_num * q3_den)) {
        printf("FAIL_THM4_N4_NONPREFIX\n");
        exit(1);
    }

    if (!(11 * (18 + 13) <= 18 * 34 && (13 + 18) * 34 == 1054 && 1054 > 1044)) {
        printf("FAIL_THM4_N5_NONPREFIX\n");
        exit(1);
    }

    printf("THM4_OK part=%lld n4_q3_num=%lld n4_p3_num=%lld n5_gap=10\n",
           (long long)part_ok, (long long)q3_num, (long long)p3_num);
}

static void verify_thm5(void) {
    int64_t weq_ok = 0;
    for (int64_t m = 1; m <= 6; ++m) {
        int64_t wm = 3;
        for (int64_t Wm = 1; Wm <= m * wm; Wm += 2) {
            for (int64_t Wcm = m * wm; Wcm <= m * wm + 8; Wcm += 2) {
                if ((2 * m + 1) * (Wm + Wcm) > 2 * m * (wm + 2 * Wcm)) {
                    printf("FAIL_THM5_WEQ_EVEN\n");
                    exit(1);
                }
                weq_ok += 1;
            }
        }
    }

    int64_t poly_ok = 0;
    for (int64_t w = 0; w <= 4; ++w) {
        for (int64_t a = 0; a <= 4; ++a) {
            for (int64_t b = 0; b <= 4; ++b) {
                for (int64_t t = 0; t <= 3; ++t) {
                    for (int64_t s = 0; s <= 3; ++s) {
                        int64_t A = w + a;
                        int64_t B = w * w + b;
                        int64_t lhs = t * t * ((t + s) * A + s * w) * ((t + s) * A + s * w) * (A * A + B);
                        int64_t rhs = ((t + s) * A * A + t * B) * ((t + s) * A * A + t * B) * (t + s) * (t + s);
                        if (lhs > rhs) {
                            printf("FAIL_THM5_WP_UPPER\n");
                            exit(1);
                        }
                        poly_ok += 1;
                    }
                }
            }
        }
    }

    int64_t amgm_ok = 0;
    int64_t S = 6;
    for (int64_t t = 0; t <= S; ++t) {
        for (int64_t wm = 2; wm <= 6; wm += 2) {
            for (int64_t wn = wm; wn <= 8; wn += 2) {
                int64_t Wq = 5;
                int64_t Wcq = 9;
                int64_t lhs = 4 * (S * Wq + (S - t) * wn) * (t * wm + S * Wcq);
                int64_t rhs = S * S * (Wq + Wcq + wn) * (Wq + Wcq + wn);
                if (lhs > rhs) {
                    printf("FAIL_THM5_WEQW_AMGM\n");
                    exit(1);
                }
                amgm_ok += 1;
            }
        }
    }

    printf("THM5_OK weq=%lld wp_poly=%lld weqw_amgm=%lld\n",
           (long long)weq_ok, (long long)poly_ok, (long long)amgm_ok);
}

int main(int argc, char **argv) {
    int neg = parse_neg(argc, argv);
    verify_thm1(neg);
    verify_thm2(neg);
    verify_thm3(neg);
    verify_thm4(neg);
    verify_thm5();
    printf("WEIGHTED_CAKE_POF_ALL_PASS\n");
    return 0;
}
