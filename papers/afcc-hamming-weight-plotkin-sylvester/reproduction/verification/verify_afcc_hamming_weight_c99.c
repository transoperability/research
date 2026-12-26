/*
 * Integer-Only ISO C99 Verifier:
 *   Exact Closed-Form Refined Plotkin Lower Bound (2t -> 3t - O(t^{1/2})) and Universal O(t)
 *   Explicit Sylvester-Hadamard AFCC Construction (superlinear -> <= 5t) for the Hamming Weight Function
 *   over Binary Asymmetric Channels (Hareesh K. & B. Sundar Rajan, arXiv:2612.37558v1, 22 Dec 2026).
 *
 * Integer-only ISO C99, zero floating-point operations or math headers.
 * Byte-for-byte identical output (identical stdout) to verify_afcc_hamming_weight.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static uint64_t fnv_mix_u64(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        uint64_t b = (v >> (8 * i)) & 255ULL;
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fail_msg(msg);
    }
}

static int64_t iabs64(int64_t x) {
    return (x < 0) ? -x : x;
}

static int64_t ceil_div64(int64_t a, int64_t b) {
    int64_t q, r;
    check_cond(b > 0, "ceil_div non-positive denominator");
    q = a / b;
    r = a % b;
    if (r < 0) {
        r += b;
        q -= 1;
    }
    if (r != 0) {
        return q + 1;
    }
    return q;
}

static int64_t c_ij(int64_t d, int64_t T, int64_t gap) {
    int64_t d1 = 2 * T - d;
    int64_t rem = T - gap;
    int64_t d2, m, ad;
    if (rem < 0) {
        rem = 0;
    }
    d2 = 2 * rem + d;
    m = (d1 < d2) ? d1 : d2;
    ad = iabs64(d);
    return (ad > m) ? ad : m;
}

static int64_t phi_T(int64_t T, int64_t u) {
    int64_t au = iabs64(u);
    int64_t b = 2 * T - au;
    return (au > b) ? au : b;
}

static int64_t S_star(int64_t M, int64_t t) {
    int64_t a_num = 3 * M * M - 4 * M + ((M & 1) ? 1 : 0);
    int64_t aM = a_num / 4;
    int64_t bM = (M * (M - 1) * (M + 1)) / 6;
    return aM * (t + 1) - bM;
}

static int64_t eval_S(const int64_t *w, int M, int64_t t) {
    int64_t T = t + 1;
    int64_t tot = 0;
    int i, j;
    for (i = 0; i < M; i++) {
        for (j = i + 1; j < M; j++) {
            tot += c_ij(w[i] - w[j], T, (int64_t)(j - i));
        }
    }
    return tot;
}

static int64_t eval_phi_shifted(const int64_t *w, int M, int64_t t) {
    int64_t T = t + 1;
    int64_t tot = 0;
    int i, j;
    for (i = 0; i < M; i++) {
        for (j = i + 1; j < M; j++) {
            int64_t xi = w[i] + (int64_t)i;
            int64_t xj = w[j] + (int64_t)j;
            tot += phi_T(T, xi - xj) - (int64_t)(j - i);
        }
    }
    return tot;
}

static void run_suite_a(int neg_mode, int *out_w, int *out_r, int *out_e, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    int witness_checks = 0;
    int rand_checks = 0;
    int exh_checks = 0;
    int M, t, i, trial;
    int64_t w[16];
    uint64_t state = 123456789ULL;
    int64_t w1, w2, w3;

    for (M = 2; M <= 12; M++) {
        int half = M / 2;
        for (t = M - 1; t <= 20; t++) {
            int64_t val, target;
            for (i = 0; i < M; i++) {
                w[i] = (i < half) ? -(int64_t)i : ((int64_t)(t + 1 - i));
            }
            val = eval_S(w, M, (int64_t)t);
            target = S_star((int64_t)M, (int64_t)t) + ((neg_mode == 1) ? 1 : 0);
            check_cond(val == target, "two-cluster witness != S*(M, t)");
            h = fnv_mix_u64(h, (uint64_t)val);
            witness_checks++;
        }
    }

    for (trial = 0; trial < 10000; trial++) {
        int64_t T, span, val, sh, lb;
        M = 3 + (trial % 6);
        t = M - 1 + ((trial / 6) % 12);
        T = (int64_t)(t + 1);
        span = 4 * T + 1;
        w[0] = 0;
        for (i = 1; i < M; i++) {
            state = state * 6364136223846793005ULL + 1442695040888963407ULL;
            w[i] = (int64_t)((state >> 16) % (uint64_t)span) - 2 * T;
        }
        val = eval_S(w, M, (int64_t)t);
        sh = eval_phi_shifted(w, M, (int64_t)t);
        lb = S_star((int64_t)M, (int64_t)t);
        check_cond(val >= sh, "shift-symmetry reduction violated");
        check_cond(sh >= lb, "parity-cut lower bound violated");
        if (trial % 500 == 0) {
            h = fnv_mix_u64(h, (uint64_t)val);
            h = fnv_mix_u64(h, (uint64_t)sh);
        }
        rand_checks++;
    }

    for (t = 2; t <= 5; t++) {
        int64_t T = (int64_t)(t + 1);
        int64_t lo = -2 * T;
        int64_t hi = 2 * T;
        int64_t best = 1000000000LL;
        w[0] = 0;
        for (w1 = lo; w1 <= hi; w1++) {
            w[1] = w1;
            for (w2 = lo; w2 <= hi; w2++) {
                int64_t v;
                w[2] = w2;
                v = eval_S(w, 3, (int64_t)t);
                if (v < best) {
                    best = v;
                }
                exh_checks++;
            }
        }
        check_cond(best == S_star(3, (int64_t)t), "exhaustive M=3 minimum != S*(3, t)");
        h = fnv_mix_u64(h, (uint64_t)best);
    }

    {
        int64_t best4 = 1000000000LL;
        w[0] = 0;
        for (w1 = -6; w1 <= 6; w1++) {
            w[1] = w1;
            for (w2 = -6; w2 <= 6; w2++) {
                w[2] = w2;
                for (w3 = -6; w3 <= 6; w3++) {
                    int64_t v;
                    w[3] = w3;
                    v = eval_S(w, 4, 3);
                    if (v < best4) {
                        best4 = v;
                    }
                    exh_checks++;
                }
            }
        }
        check_cond(best4 == S_star(4, 3), "exhaustive M=4, t=3 minimum != 22");
        h = fnv_mix_u64(h, (uint64_t)best4);
    }

    *out_w = witness_checks;
    *out_r = rand_checks;
    *out_e = exh_checks;
    *out_h = h;
}

static int parity_int(int x) {
    int p = 0;
    int v = x;
    while (v > 0) {
        p ^= (v & 1);
        v >>= 1;
    }
    return p;
}

static int64_t comb_int(int n, int k) {
    int kk, i;
    int64_t res = 1;
    if (k < 0 || k > n) {
        return 0;
    }
    kk = (k < n - k) ? k : (n - k);
    for (i = 0; i < kk; i++) {
        res = (res * (int64_t)(n - i)) / (int64_t)(i + 1);
    }
    return res;
}

static int64_t rajan_n_lambda(int64_t lam) {
    int n = 1;
    while (comb_int(n, n / 2) < lam) {
        n++;
    }
    return (int64_t)n;
}

static void run_suite_b(int neg_mode, int *out_t, int *out_pairs, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    int total_pairs = 0;
    int t;
    /* Max T = 33, max r <= 5*32 = 160 */
    uint8_t vecs[36][200];
    uint8_t pool[70][36];

    for (t = 1; t <= 32; t++) {
        int T = t + 1;
        int r, i, j, pos;
        if (t == 1) {
            r = 2;
            vecs[0][0] = 0; vecs[0][1] = 0;
            vecs[1][0] = 1; vecs[1][1] = 1;
        } else {
            int m = 4;
            int q, p_idx = 0, c, k;
            while (2 * m - 2 < T) {
                m *= 2;
            }
            for (i = 1; i < m; i++) {
                for (j = 0; j < m; j++) {
                    uint8_t b = (uint8_t)parity_int(i & j);
                    pool[p_idx][j] = b;
                    pool[p_idx + 1][j] = (uint8_t)(1U - b);
                }
                p_idx += 2;
            }
            q = (int)ceil_div64((int64_t)(4 * t), (int64_t)m);
            if (neg_mode == 2 && t == 3) {
                q -= 1;
            }
            r = q * m;
            check_cond(r <= 200, "buffer overflow in Suite B");
            for (i = 0; i < T; i++) {
                for (c = 0; c < q; c++) {
                    for (k = 0; k < m; k++) {
                        vecs[i][c * m + k] = pool[i][k];
                    }
                }
            }
        }

        check_cond(r <= 5 * t, "Sylvester AFCC length exceeded 5t");
        if (t >= 3) {
            int64_t rajan_ub = rajan_n_lambda((int64_t)(2 * t + 1)) * (int64_t)t;
            check_cond((int64_t)r < rajan_ub, "Sylvester AFCC did not strictly beat Rajan Corollary");
        }
        for (i = 0; i < T; i++) {
            for (j = 0; j < T; j++) {
                if (i != j) {
                    int delta = (j - i) % T;
                    int d10 = 0, d01 = 0, phi;
                    if (delta < 0) {
                        delta += T;
                    }
                    for (pos = 0; pos < r; pos++) {
                        uint8_t a = vecs[i][pos];
                        uint8_t b = vecs[j][pos];
                        if (a == 1U && b == 0U) {
                            d10++;
                        } else if (a == 0U && b == 1U) {
                            d01++;
                        }
                    }
                    phi = (d10 > (delta + d01)) ? d10 : (delta + d01);
                    check_cond(phi >= T, "AFCC base condition Phi(i,j) >= T violated");
                    total_pairs++;
                }
            }
        }
        h = fnv_mix_u64(h, (uint64_t)r);
    }

    *out_t = 32;
    *out_pairs = total_pairs;
    *out_h = h;
}

static void run_suite_c(int neg_mode, int *out_cnt, uint64_t *out_h) {
    static const int64_t t_list[13] = {1, 2, 3, 4, 5, 6, 8, 10, 20, 50, 100, 400, 1000};
    uint64_t h = FNV_OFFSET;
    int ti;

    for (ti = 0; ti < 13; ti++) {
        int64_t t = t_list[ti];
        int64_t best_lb = 0;
        int64_t best_M = 2;
        int64_t M, m_cap, r_syl;
        m_cap = (t + 1 < 200) ? (t + 1) : 200;
        for (M = 2; M <= m_cap; M++) {
            int64_t den = ((M & 1) == 0) ? (M * M) : (M * M - 1);
            int64_t lb = ceil_div64(4 * S_star(M, t), den);
            if (lb > best_lb) {
                best_lb = lb;
                best_M = M;
            }
        }
        {
            int64_t den_best = ((best_M & 1) == 0) ? (best_M * best_M) : (best_M * best_M - 1);
            check_cond(best_lb == ceil_div64(4 * S_star(best_M, t), den_best), "best_lb inconsistent with best_M");
        }
        if (t == 4) {
            check_cond(best_lb == 9, "t=4 Rajan Table II Ref=9 mismatch");
        }
        if (t >= 4) {
            check_cond(best_lb > 2 * t, "exact closed-form LB did not strictly exceed Rajan 2t");
        }
        if (neg_mode == 3 && t == 10) {
            check_cond(best_lb >= 3 * t, "negative control: 3t without sublinear loss at t=10");
        }
        if (t == 1) {
            r_syl = 2;
        } else {
            int64_t m = 4;
            while (2 * m - 2 < t + 1) {
                m *= 2;
            }
            r_syl = ceil_div64(4 * t, m) * m;
        }
        check_cond(best_lb <= r_syl, "lower bound > upper bound contradiction");
        check_cond(r_syl <= 5 * t, "Sylvester length > 5t");
        if (t >= 3) {
            check_cond(r_syl < rajan_n_lambda(2 * t + 1) * t, "Sylvester length >= Rajan n_lambda*t");
        }
        h = fnv_mix_u64(h, (uint64_t)best_lb);
        h = fnv_mix_u64(h, (uint64_t)best_M);
        h = fnv_mix_u64(h, (uint64_t)r_syl);
    }

    *out_cnt = 13;
    *out_h = h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int w_chk = 0, r_chk = 0, e_chk = 0;
    int t_cnt = 0, p_cnt = 0, s_cnt = 0;
    uint64_t h_a = 0ULL, h_b = 0ULL, h_c = 0ULL, h_tot = FNV_OFFSET;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) {
            neg_mode = 1;
        } else if (strcmp(argv[2], "2") == 0) {
            neg_mode = 2;
        } else if (strcmp(argv[2], "3") == 0) {
            neg_mode = 3;
        } else {
            fail_msg("unknown --negative mode");
        }
    } else if (argc != 1) {
        fail_msg("invalid CLI arguments");
    }

    run_suite_a(neg_mode, &w_chk, &r_chk, &e_chk, &h_a);
    run_suite_b(neg_mode, &t_cnt, &p_cnt, &h_b);
    run_suite_c(neg_mode, &s_cnt, &h_c);

    h_tot = fnv_mix_u64(h_tot, h_a);
    h_tot = fnv_mix_u64(h_tot, h_b);
    h_tot = fnv_mix_u64(h_tot, h_c);

    if (neg_mode != 0) {
        fail_msg("negative control did not reject");
    }

    printf("SUITE_A_WITNESS_CHECKS=%d\n", w_chk);
    printf("SUITE_A_RANDOM_CHECKS=%d\n", r_chk);
    printf("SUITE_A_EXHAUSTIVE_CHECKS=%d\n", e_chk);
    printf("SUITE_A_FNV1A_64=%016llx\n", (unsigned long long)h_a);
    printf("SUITE_B_SYLVESTER_TS_VERIFIED=%d\n", t_cnt);
    printf("SUITE_B_ORDERED_PAIRS_VERIFIED=%d\n", p_cnt);
    printf("SUITE_B_FNV1A_64=%016llx\n", (unsigned long long)h_b);
    printf("SUITE_C_SANDWICH_POINTS_VERIFIED=%d\n", s_cnt);
    printf("SUITE_C_FNV1A_64=%016llx\n", (unsigned long long)h_c);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h_tot);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
