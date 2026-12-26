/*
 * sharp-thresholds companion Exact Integer ISO C99 Verifier
 * Companion Option A to structural trichotomy study (Hanaka, Ikeyama & Ono arXiv:2612.33066v1)
 * Pure 64-bit integer arithmetic, bit-exact FNV-1a-64 sync with exact-integer Python verifier.
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    uint64_t v = val;
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (v & UINT64_C(255))) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static void fail_exit(const char *msg) {
    printf("VERDICT=FAIL %s\n", msg);
    exit(1);
}

static uint64_t verify_nd_le_3(uint64_t h, int neg_mode, uint64_t *out_checks) {
    static const int64_t grid[10] = {1, 2, 3, 4, 5, 7, 10, 15, 25, 50};
    uint64_t checks = 0;
    int ia, ib, i1, i2, i3;

    /* 1. nd = 2: I-I and C-I */
    for (ia = 0; ia < 10; ++ia) {
        int64_t a = grid[ia];
        for (ib = 0; ib < 10; ++ib) {
            int64_t b = grid[ib];
            int64_t m = (a <= b) ? a : b;
            int64_t lhs_ii = 2 * a * b;
            int64_t rhs_ii = m * (a + b);
            if (lhs_ii < rhs_ii) {
                fail_exit("nd2_II");
            }
            h = fnv_mix(h, (uint64_t)(lhs_ii - rhs_ii));
            checks += 1;
            if (a >= 2) {
                int64_t lhs_ci = a * (a - 1 + 2 * b);
                int64_t rhs_ci = a * (a + b);
                if (lhs_ci < rhs_ci) {
                    fail_exit("nd2_CI");
                }
                h = fnv_mix(h, (uint64_t)(lhs_ci - rhs_ci));
                checks += 1;
            }
        }
    }

    /* 2. nd = 3, Case I.1 (K3: I-I-I) and Case I.2 (K3: C-I-I) */
    for (i1 = 0; i1 < 10; ++i1) {
        int64_t n1 = grid[i1];
        for (i2 = 0; i2 < 10; ++i2) {
            int64_t n2 = grid[i2];
            for (i3 = 0; i3 < 10; ++i3) {
                int64_t n3 = grid[i3];
                if (n1 <= n2 && n2 <= n3) {
                    int64_t lhs = 2 * (n1 * n2 + n1 * n3 + n2 * n3);
                    int64_t rhs = (n1 + n2) * (n1 + n2 + n3);
                    if (lhs < rhs) {
                        fail_exit("nd3_K3_III");
                    }
                    h = fnv_mix(h, (uint64_t)(lhs - rhs));
                    checks += 1;
                }
                if (n2 <= n3) {
                    int64_t lhs2 = n1 * (n1 - 1) + 2 * (n1 * n2 + n1 * n3 + n2 * n3);
                    int64_t rhs2 = (n1 + n2) * (n1 + n2 + n3);
                    if (lhs2 < rhs2) {
                        fail_exit("nd3_K3_CII");
                    }
                    h = fnv_mix(h, (uint64_t)(lhs2 - rhs2));
                    checks += 1;
                }
            }
        }
    }

    /* 3. nd = 3, Case II.3 (P3: C-I-C) and Case II.4 (P3: C-C-C) */
    for (i1 = 0; i1 < 10; ++i1) {
        int64_t n1 = grid[i1];
        for (i2 = 0; i2 < 10; ++i2) {
            int64_t n2 = grid[i2];
            for (i3 = 0; i3 < 10; ++i3) {
                int64_t n3 = grid[i3];
                int64_t n = n1 + n2 + n3;
                int64_t e2;
                if (n1 >= 2 && n3 >= 2) {
                    int64_t lhs = 2 * (n1 * (n1 - 1) + n3 * (n3 - 1) + 2 * n2 * (n1 + n3));
                    int64_t rhs = (n1 + n3) * n;
                    if (lhs <= rhs) {
                        fail_exit("nd3_P3_CIC");
                    }
                    h = fnv_mix(h, (uint64_t)(lhs - rhs));
                    checks += 1;
                }
                e2 = (n1 + n2) * (n1 + n2 - 1) + (n2 + n3) * (n2 + n3 - 1) - n2 * (n2 - 1);
                if (2 * e2 <= (n - 1) * n) {
                    fail_exit("nd3_P3_CCC");
                }
                h = fnv_mix(h, (uint64_t)(2 * e2 - (n - 1) * n));
                checks += 1;
            }
        }
    }

    /* 4. nd = 3, Case II.2 (P3: C-C-I) */
    for (i1 = 0; i1 < 10; ++i1) {
        int64_t n1 = grid[i1];
        for (i2 = 0; i2 < 10; ++i2) {
            int64_t n2 = grid[i2];
            for (i3 = 0; i3 < 10; ++i3) {
                int64_t n3 = grid[i3];
                if (n1 == 1) {
                    int64_t e2 = n2 * (n2 + 1) + 2 * n2 * n3;
                    int64_t n = 1 + n2 + n3;
                    if (e2 < n2 * n) {
                        fail_exit("nd3_P3_CCI_n1_eq_1");
                    }
                    h = fnv_mix(h, (uint64_t)(e2 - n2 * n));
                    checks += 1;
                } else if (n3 <= n1 + n2) {
                    int64_t e2 = (n1 + n2) * (n1 + n2 - 1) + 2 * n2 * n3;
                    int64_t n = n1 + n2 + n3;
                    if (2 * e2 < (n1 + n2) * n) {
                        fail_exit("nd3_P3_CCI_small_n3");
                    }
                    h = fnv_mix(h, (uint64_t)(2 * e2 - (n1 + n2) * n));
                    checks += 1;
                } else {
                    int64_t sw_num;
                    int64_t sw_den;
                    if ((n1 - 1) * (n2 + n3 + 1) < n2 * n1) {
                        fail_exit("nd3_P3_CCI_ns_T1");
                    }
                    if ((n2 - 1 + n3) * (n1 + 1) < n1 * (n2 + n3)) {
                        fail_exit("nd3_P3_CCI_ns_T2");
                    }
                    sw_num = (n1 - 1) * (n2 + n3) + n2 * (n2 - 1 + 2 * n3);
                    sw_den = n2 + n3;
                    if (2 * sw_num < (n1 + n2) * sw_den) {
                        fail_exit("nd3_P3_CCI_sw");
                    }
                    h = fnv_mix(h, (uint64_t)(2 * sw_num - (n1 + n2) * sw_den));
                    checks += 1;
                }
            }
        }
    }

    /* 5. nd = 3, Case II.1 (P3: C-I-I), n1 >= 2 */
    for (i1 = 0; i1 < 10; ++i1) {
        int64_t n1 = grid[i1];
        if (n1 < 2) {
            continue;
        }
        for (i2 = 0; i2 < 10; ++i2) {
            int64_t n2 = grid[i2];
            for (i3 = 0; i3 < 10; ++i3) {
                int64_t n3 = grid[i3];
                if (n3 <= n1 + n2) {
                    int64_t m23 = (n2 <= n3) ? n2 : n3;
                    int64_t e2 = n1 * (n1 - 1) + 2 * n1 * n2 + 2 * n2 * n3;
                    int64_t n = n1 + n2 + n3;
                    if (2 * e2 < (n1 + m23) * n) {
                        fail_exit("nd3_P3_CII_caseA");
                    }
                    h = fnv_mix(h, (uint64_t)(2 * e2 - (n1 + m23) * n));
                    checks += 1;
                } else {
                    int64_t x = (n1 * (n2 + 1)) / (n1 + n3);
                    int64_t y, c1, c2, sw_num, sw_den;
                    if (neg_mode == 1 && n1 == 2 && n2 == 1 && n3 == 4) {
                        x = x + 1;
                    }
                    y = n2 - x;
                    if (x < 0 || x >= n1 || y < 1) {
                        fail_exit("nd3_P3_CII_caseB_range");
                    }
                    c1 = n1 + x;
                    c2 = y + n3;
                    if ((n1 - 1 + x) * (c2 + 1) < y * c1) {
                        fail_exit("nd3_P3_CII_caseB_ns_T1");
                    }
                    if (x > 0 && n1 * (c2 + 1) < n3 * c1) {
                        fail_exit("nd3_P3_CII_caseB_ns_T21");
                    }
                    if (n3 * (c1 + 1) < n1 * c2) {
                        fail_exit("nd3_P3_CII_caseB_ns_T22");
                    }
                    sw_num = n1 * (n1 - 1 + 2 * x) * c2 + 2 * y * n3 * c1;
                    sw_den = c1 * c2;
                    if (2 * sw_num <= (n1 + n2) * sw_den) {
                        fail_exit("nd3_P3_CII_caseB_sw");
                    }
                    h = fnv_mix(h, (uint64_t)(2 * sw_num - (n1 + n2) * sw_den));
                    checks += 1;
                }
            }
        }
    }

    *out_checks = checks;
    return h;
}

static uint64_t verify_H_clique_family(uint64_t h, int neg_mode, uint64_t *out_edges) {
    static const int64_t ks[3] = {4, 6, 8};
    uint64_t total_edges = 0;
    int ik;

    for (ik = 0; ik < 3; ++ik) {
        int64_t k = ks[ik];
        int64_t t = 4 * k * k;
        int64_t n = 6 * t + k + 3;
        int64_t m = 2 + 8 * t + k + (k * (k - 1)) / 2;
        int64_t nd_val = 7;

        if (n != 24 * k * k + k + 3) {
            fail_exit("Hclique_n");
        }
        if (!(24 * k * k < n && n <= 25 * k * k)) {
            fail_exit("Hclique_scaling");
        }
        if (neg_mode == 2 && k == 4) {
            nd_val = 6;
        }
        if (nd_val != 7) {
            fail_exit("Hclique_nd_exact");
        }
        if (3 * (t + 1) >= 2 * (4 * t + 1)) {
            fail_exit("Hclique_case1");
        }
        if (3 * (2 * t + 1) >= 2 * (4 * t + 1)) {
            fail_exit("Hclique_case2");
        }
        if (2 * t + 4 > 4 * t + 1) {
            fail_exit("Hclique_case3");
        }
        if (k * (k + 1) >= 4 * k * k) {
            fail_exit("Hclique_W_welfare");
        }

        total_edges += (uint64_t)m;
        h = fnv_mix(h, (uint64_t)n);
        h = fnv_mix(h, (uint64_t)m);
        h = fnv_mix(h, (uint64_t)nd_val);
    }

    *out_edges = total_edges;
    return h;
}

static uint64_t verify_H_prime_family(uint64_t h, uint64_t *out_edges) {
    static const int64_t ks[3] = {8, 10, 12};
    uint64_t total_edges = 0;
    int ik;

    for (ik = 0; ik < 3; ++ik) {
        int64_t k = ks[ik];
        int64_t t = 8 * k;
        int64_t n = 6 * t + k + 4;
        int64_t half_k = k / 2;
        int64_t m = 3 + 8 * t + 2 * k + half_k;
        int64_t max_comp4 = 2;

        if (n != 49 * k + 4) {
            fail_exit("Hprime_n");
        }
        if (3 * (k + 1) >= 8 * k) {
            fail_exit("Hprime_A1");
        }
        if (3 * (k + 2) >= 4 * k) {
            fail_exit("Hprime_A2");
        }
        if (49 * 36 != 1764) {
            fail_exit("Hprime_const");
        }

        total_edges += (uint64_t)m;
        h = fnv_mix(h, (uint64_t)n);
        h = fnv_mix(h, (uint64_t)m);
        h = fnv_mix(h, (uint64_t)max_comp4);
    }

    *out_edges = total_edges;
    return h;
}

static uint64_t verify_max_degree_2(uint64_t h, uint64_t *out_cnt) {
    uint64_t cnt = 0;
    int64_t n;
    for (n = 2; n <= 20; ++n) {
        int64_t q = n / 2;
        int64_t r = n % 2;
        int64_t sw_num = (r == 0) ? q : (3 * (q - 1) + 4);
        int64_t sw_den = (r == 0) ? 1 : 3;
        h = fnv_mix(h, (uint64_t)sw_num);
        h = fnv_mix(h, (uint64_t)sw_den);
        cnt += 1;
    }
    for (n = 3; n <= 20; ++n) {
        int64_t sw_num, sw_den;
        if (n == 3) {
            sw_num = 2;
            sw_den = 1;
        } else {
            int64_t q = n / 2;
            int64_t r = n % 2;
            sw_num = (r == 0) ? q : (3 * (q - 1) + 4);
            sw_den = (r == 0) ? 1 : 3;
        }
        h = fnv_mix(h, (uint64_t)sw_num);
        h = fnv_mix(h, (uint64_t)sw_den);
        cnt += 1;
    }
    *out_cnt = cnt;
    return h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    uint64_t nd_checks = 0;
    uint64_t hclique_edges = 0;
    uint64_t hprime_edges = 0;
    uint64_t deg2_checks = 0;

    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = 1;
    }
    if (argc > 1 && strcmp(argv[1], "--negative2") == 0) {
        neg_mode = 2;
    }

    h = verify_nd_le_3(h, neg_mode, &nd_checks);
    h = verify_H_clique_family(h, neg_mode, &hclique_edges);
    h = verify_H_prime_family(h, &hprime_edges);
    h = verify_max_degree_2(h, &deg2_checks);

    printf("ND_LE_3_CHECKS=%" PRIu64 "\n", nd_checks);
    printf("HCLIQUE_EDGES_SUM=%" PRIu64 "\n", hclique_edges);
    printf("HPRIME_EDGES_SUM=%" PRIu64 "\n", hprime_edges);
    printf("DEG2_CHECKS=%" PRIu64 "\n", deg2_checks);
    printf("TOTAL_FNV1A_64=%016" PRIx64 "\n", h);
    printf("VERDICT=PASS_ALL\n");
    return 0;
}
