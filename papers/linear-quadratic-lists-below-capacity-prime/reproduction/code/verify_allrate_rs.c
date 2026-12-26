/*
 * verify_guruswami_allrate_rs.c
 * Exact integer-only ISO C99 verifier for this work:
 * Alrabiah, Goyal & Guruswami (arXiv:2611.07607v1, Section 4)
 * All-Rate Coset-Union Linear Lists (Theorem 1) & Zero-Overlap Iterated Shifted
 * q-th Power Quadratic Lists (Theorem 2) below capacity over prime fields.
 *
 * Dual-compile check:
 *   clang -std=c99 -O3 -Wall -Wextra -Werror verify_guruswami_allrate_rs.c -o /tmp/v48_o3
 *   clang -std=c99 -O1 -g -Wall -Wextra -Werror -fsanitize=undefined verify_guruswami_allrate_rs.c -o /tmp/v48_ub
 *   diff <(/tmp/v48_o3) <(/tmp/v48_ub)   (must be 0 bytes)
 *   /tmp/v48_o3 --negative               (must exit 1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void fail_exit(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static int64_t mod_pos(int64_t x, int64_t p) {
    int64_t r = x % p;
    return (r < 0) ? (r + p) : r;
}

static int64_t pow_mod(int64_t base, int64_t exp, int64_t p) {
    int64_t res = 1;
    int64_t b = mod_pos(base, p);
    int64_t e = exp;
    while (e > 0) {
        if ((e & 1) != 0) {
            res = (res * b) % p;
        }
        b = (b * b) % p;
        e >>= 1;
    }
    return res;
}

static int64_t gcd64(int64_t a, int64_t b) {
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int is_prime64(int64_t n) {
    if (n < 2) return 0;
    for (int64_t d = 2; d * d <= n; ++d) {
        if (n % d == 0) return 0;
    }
    return 1;
}

static int64_t primitive_root(int64_t p) {
    int64_t phi = p - 1;
    int64_t factors[32];
    int nfac = 0;
    int64_t tmp = phi;
    for (int64_t d = 2; d * d <= tmp; ++d) {
        if (tmp % d == 0) {
            factors[nfac++] = d;
            while (tmp % d == 0) tmp /= d;
        }
    }
    if (tmp > 1) factors[nfac++] = tmp;
    for (int64_t g = 2; g < p; ++g) {
        int ok = 1;
        for (int i = 0; i < nfac; ++i) {
            if (pow_mod(g, phi / factors[i], p) == 1) {
                ok = 0;
                break;
            }
        }
        if (ok) return g;
    }
    fail_exit("no primitive root found");
    return -1;
}

/* Compute monic poly prod_{i=0}^{len-1} (X - roots[i]) mod p; returns deg(X^len - Q). */
static int poly_deg_diff(const int64_t *roots, int len, int64_t p, int64_t *out_poly) {
    for (int i = 0; i <= len; ++i) out_poly[i] = 0;
    out_poly[0] = 1;
    for (int r_idx = 0; r_idx < len; ++r_idx) {
        int64_t neg_r = mod_pos(-roots[r_idx], p);
        for (int j = r_idx + 1; j >= 1; --j) {
            out_poly[j] = (out_poly[j - 1] + out_poly[j] * neg_r) % p;
        }
        out_poly[0] = (out_poly[0] * neg_r) % p;
    }
    if (out_poly[len] != 1) fail_exit("poly not monic");
    for (int j = len - 1; j >= 0; --j) {
        if (out_poly[j] != 0) return j;
    }
    return -1;
}

static void check_thm1_case(int64_t q, int64_t p, int64_t m, int64_t c, const char *label, int neg_break) {
    if (!is_prime64(p) || !is_prime64(q)) fail_exit("non-prime in thm1");
    if ((p - 1) % m != 0) fail_exit("m does not divide p-1");
    int64_t t = (p - 1) / m;
    if ((t + 1) % q != 0 || gcd64(q, p - 1) != 1) fail_exit("q divisibility failure");
    int64_t r1 = (t + 1) / q;
    if (r1 < 2) fail_exit("r1 < 2");

    int64_t g = primitive_root(p);
    int64_t zeta = pow_mod(g, t, p);
    int len = (int)(c * t);
    int64_t U[256];
    int64_t img[256];
    int64_t Q[257];
    int pos = 0;
    int64_t sigma_U = 0;
    for (int64_t j = 0; j < c; ++j) {
        int64_t gj = pow_mod(g, j, p);
        sigma_U = (sigma_U + pow_mod(zeta, j, p)) % p;
        for (int64_t i = 0; i < t; ++i) {
            U[pos++] = (gj * pow_mod(g, m * i, p)) % p;
        }
    }
    if (sigma_U == 0) fail_exit("sigma_U == 0");

    int64_t slope = (((t + 1) % p) * (t % p) % p) * sigma_U % p;
    if (slope == 0) fail_exit("slope == 0");

    int64_t k_dim = c * t - r1 + 1;
    int deg_bound = (int)(k_dim - 1) - (neg_break ? 1 : 0);
    int max_deg = -1;
    int seen_mom[256];
    memset(seen_mom, 0, sizeof(seen_mom));

    for (int64_t a = 0; a < p; ++a) {
        int64_t aq = pow_mod(a, q, p);
        int64_t mom = 0;
        int seen_img[256];
        memset(seen_img, 0, sizeof(seen_img));
        for (int i = 0; i < len; ++i) {
            int64_t v = mod_pos(pow_mod(U[i] + a, q, p) - aq, p);
            if (seen_img[v]) fail_exit("non-injective f_a");
            seen_img[v] = 1;
            img[i] = v;
            mom = (mom + pow_mod(v, r1, p)) % p;
        }
        int64_t exp_mom = (slope * a) % p;
        if (mom != exp_mom) fail_exit("thm1 moment mismatch");
        if (seen_mom[mom]) fail_exit("thm1 duplicate moment");
        seen_mom[mom] = 1;

        int dd = poly_deg_diff(img, len, p, Q);
        if (dd > deg_bound) fail_exit("thm1 degree bound exceeded");
        if (dd > max_deg) max_deg = dd;
    }

    printf("THM1 %s q=%lld p=%lld m=%lld c=%lld t=%lld k=%lld max_deg=%d/%d distinct=%lld/%lld gap_num=%lld\n",
           label, (long long)q, (long long)p, (long long)m, (long long)c,
           (long long)t, (long long)k_dim, max_deg, deg_bound,
           (long long)p, (long long)p, (long long)(r1 - 1));
}

static void check_thm2_case(int64_t q, int64_t p, int64_t m, int64_t c, const char *label) {
    if (!is_prime64(p) || !is_prime64(q)) fail_exit("non-prime in thm2");
    int64_t t = (p - 1) / m;
    int64_t q2 = q * q;
    if ((p - 1) % m != 0 || (t + 1) % q2 != 0 || gcd64(q, p - 1) != 1) fail_exit("thm2 param error");
    int64_t r1 = (t + 1) / q2;
    int64_t r2 = r1 + 1;
    if (r1 < 2 || q2 * r2 >= 2 * t) fail_exit("thm2 range error");

    int64_t g = primitive_root(p);
    int64_t zeta = pow_mod(g, t, p);
    int len = (int)(c * t);
    int64_t U[256];
    int64_t img[256];
    int64_t Q[257];
    int pos = 0;
    int64_t sigma_U = 0;
    int64_t sigma_Uq = 0;
    for (int64_t j = 0; j < c; ++j) {
        int64_t gj = pow_mod(g, j, p);
        sigma_U = (sigma_U + pow_mod(zeta, j, p)) % p;
        sigma_Uq = (sigma_Uq + pow_mod(zeta, q * j, p)) % p;
        for (int64_t i = 0; i < t; ++i) {
            U[pos++] = (gj * pow_mod(g, m * i, p)) % p;
        }
    }
    if (sigma_U == 0 || sigma_Uq == 0) fail_exit("thm2 sigma vanished");

    int64_t slope1 = (((t + 1) % p) * (t % p) % p) * sigma_U % p;
    int64_t slope0 = (((t + 1) % p) * (t % p) % p) * sigma_Uq % p;
    int64_t k_dim = c * t - r1 + 1;
    int deg_bound = (int)(k_dim - 1);
    int max_deg = -1;

    /* 1. Degree checks on sample (u1, u2) pairs */
    const int64_t s_u1[6] = {0, 0, 1, 1, 2, p - 1};
    const int64_t s_u2[6] = {0, 1, 0, 1, 3, p - 2};
    for (int s = 0; s < 6; ++s) {
        int64_t u1 = s_u1[s], u2 = s_u2[s];
        int64_t u1q = pow_mod(u1, q, p), u2q = pow_mod(u2, q, p);
        int seen_img[256];
        memset(seen_img, 0, sizeof(seen_img));
        for (int i = 0; i < len; ++i) {
            int64_t h1 = mod_pos(pow_mod(U[i] + u1, q, p) - u1q, p);
            int64_t h2 = mod_pos(pow_mod(h1 + u2, q, p) - u2q, p);
            if (seen_img[h2]) fail_exit("thm2 non-injective");
            seen_img[h2] = 1;
            img[i] = h2;
        }
        int dd = poly_deg_diff(img, len, p, Q);
        if (dd > deg_bound) fail_exit("thm2 degree bound exceeded");
        if (dd > max_deg) max_deg = dd;
    }

    /* 2. u1 = 0 branch: all p distinct via r1' = q * r1 */
    int64_t r1p = q * r1;
    int seen_u0[256];
    memset(seen_u0, 0, sizeof(seen_u0));
    for (int64_t u2 = 0; u2 < p; ++u2) {
        int64_t u2q = pow_mod(u2, q, p);
        int64_t mom0 = 0;
        for (int i = 0; i < len; ++i) {
            int64_t h1 = pow_mod(U[i], q, p);
            int64_t h2 = mod_pos(pow_mod(h1 + u2, q, p) - u2q, p);
            mom0 = (mom0 + pow_mod(h2, r1p, p)) % p;
        }
        if (mom0 != (slope0 * u2) % p) fail_exit("thm2 u1=0 moment mismatch");
        if (seen_u0[mom0]) fail_exit("thm2 u1=0 collision");
        seen_u0[mom0] = 1;
    }

    /* 3. Full (p-1)*p scan over ALL nonzero u1 in 1..p-1 and ALL u2 in 0..p-1! */
    int global_max_fiber = 0;
    int64_t total_distinct = p; /* from u1 = 0 */
    for (int64_t u1 = 1; u1 < p; ++u1) {
        int64_t u1q = pow_mod(u1, q, p);
        int64_t h1_arr[256];
        for (int i = 0; i < len; ++i) {
            h1_arr[i] = mod_pos(pow_mod(U[i] + u1, q, p) - u1q, p);
        }
        int freq[256];
        memset(freq, 0, sizeof(freq));
        int64_t exp_m1 = (slope1 * u1) % p;
        for (int64_t u2 = 0; u2 < p; ++u2) {
            int64_t u2q = pow_mod(u2, q, p);
            int64_t m1 = 0, m2 = 0;
            for (int i = 0; i < len; ++i) {
                int64_t h2 = mod_pos(pow_mod(h1_arr[i] + u2, q, p) - u2q, p);
                m1 = (m1 + pow_mod(h2, r1, p)) % p;
                m2 = (m2 + pow_mod(h2, r2, p)) % p;
            }
            if (m1 != exp_m1) fail_exit("thm2 full-scan M_{r1} mismatch");
            freq[m2] += 1;
        }
        int64_t distinct_this_u1 = 0;
        for (int64_t val = 0; val < p; ++val) {
            if (freq[val] > 0) {
                distinct_this_u1 += 1;
                if (freq[val] > global_max_fiber) global_max_fiber = freq[val];
            }
        }
        if (global_max_fiber > q) fail_exit("thm2 fiber exceeded q");
        total_distinct += distinct_this_u1;
    }

    if (q * total_distinct < p * p + (q - 1) * p) fail_exit("thm2 quadratic lower bound failed");

    printf("THM2 %s q=%lld p=%lld m=%lld c=%lld t=%lld k=%lld max_deg=%d/%d full_scan_pairs=%lld max_fiber=%d L_cert=%lld gap_num=%lld\n",
           label, (long long)q, (long long)p, (long long)m, (long long)c,
           (long long)t, (long long)k_dim, max_deg, deg_bound,
           (long long)(p * p), global_max_fiber, (long long)total_distinct,
           (long long)(r1 - 1));
}

static int check_modular_nonvanishing(void) {
    /* Verify prod_{i=0}^{q-1} (m - 1 + q^2*m - i*q*m) == -1 (mod m) directly in Z/mZ
     * for all odd primes q in {3, 5, 7, 11, 13, 17, 19} and all valid m in 2..100. */
    const int64_t qs[7] = {3, 5, 7, 11, 13, 17, 19};
    int checked = 0;
    for (int qi = 0; qi < 7; ++qi) {
        int64_t q = qs[qi];
        for (int64_t m = 2; m <= 100; ++m) {
            int64_t rm = m % q;
            if (rm == 0 || rm == 1) continue;
            int64_t prod_mod = 1;
            for (int64_t i = 0; i < q; ++i) {
                int64_t fac = mod_pos(m - 1 + q * q * m - i * q * m, m);
                prod_mod = (prod_mod * fac) % m;
            }
            if (prod_mod != m - 1) fail_exit("modular non-vanishing failed");
            checked += 1;
        }
    }
    return checked;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) neg_mode = 1;
    }
    if (neg_mode) {
        check_thm1_case(3, 53, 2, 1, "NEG_DEG_BREAK", 1);
        fail_exit("negative control did not fail");
    }

    printf("VERIFIER=ALLRATE_RS_LIST_C99\n");
    check_thm1_case(3, 53, 2, 1, "ANCHOR_AGG_m2_c1", 0);
    check_thm1_case(3, 41, 5, 4, "THM1_q3_p41_m5_c4", 0);
    check_thm1_case(3, 89, 8, 7, "THM1_q3_p89_m8_c7_HIGHRATE", 0);
    check_thm1_case(3, 101, 5, 4, "THM1_q3_p101_m5_c4", 0);
    check_thm1_case(3, 131, 5, 4, "THM1_q3_p131_m5_c4", 0);
    check_thm1_case(5, 73, 3, 2, "THM1_q5_p73_1mod3_m3_c2", 0);
    check_thm1_case(5, 103, 3, 2, "THM1_q5_p103_1mod3_m3_c2", 0);
    check_thm1_case(5, 97, 4, 3, "THM1_q5_p97_1mod3_m4_c3", 0);

    /* Full p^2 scan over ALL (u1, u2) pairs! */
    check_thm2_case(3, 53, 2, 1, "THM2_q3_p53_m2_c1");
    check_thm2_case(3, 107, 2, 1, "THM2_q3_p107_m2_c1");
    check_thm2_case(3, 131, 5, 4, "THM2_q3_p131_m5_c4_HIGHRATE");

    int m_checked = check_modular_nonvanishing();
    printf("MODULAR_NONVANISHING_CHECKED=%d/%d\n", m_checked, m_checked);
    printf("STATUS=ALL_PASS\n");
    return 0;
}
