/*
 * Amdeberhan, Shareshian & Richard P. Stanley (arXiv:2605.27828v1) Addendum:
 * arXiv:2605.27828v1): Integer-Only ISO C99 Verifier.
 *
 * Verifies in pure 64-bit integer arithmetic:
 *   1. Exact recurrence M_n = sum_{k=1}^n C(2n-1, 2k-1) E_{2k-1} M_{n-k} Psi_k
 *      in S_beta and R_beta bases for n = 1..8 (all 255 compositions), confirming
 *      S-integrality, R-integrality, and [R_(n)] M_n = E_{2n}.
 *   2. Sharp n = 8 noncommutative 4^(n - l(beta)) divisibility phase transition:
 *      0/127 failures for n = 1..7; exact 4/128 failures at n = 8 at (1,7), (3,5),
 *      (5,3), (7,1) (each v_2 = 11 < 12), with commutative pairs restoring v_2 = 14.
 *   3. Exact rational (num, den) verification of the Phi_alpha-lift at n = 1..4:
 *      S-integral and S-positive for n = 1..3, failing both at n = 4
 *      ([S_(1,2,1)] = -88/3, [S_(1,1,2)] = [S_(2,1,1)] = 80/3).
 *   4. Cross-check of exact closed forms c33(n, k) and c4(n, k) against direct
 *      chi(M_n) for n = 4..8 (13/13 exact matches).
 *   5. Exact verification of universal Z[j, m] polynomial identities Poly33 and
 *      Poly4 over (j, m) in [0..15] x [2..15] (224/224 each).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t comb64(int n, int k) {
    int64_t res = 1;
    int i;
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; ++i) {
        res = (res * (int64_t)(n - k + i)) / (int64_t)i;
    }
    return res;
}

static int64_t fact64(int n) {
    int64_t r = 1;
    int i;
    for (i = 2; i <= n; ++i) r *= (int64_t)i;
    return r;
}

static int64_t gcd64(int64_t a, int64_t b) {
    int64_t t;
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        t = a % b;
        a = b;
        b = t;
    }
    return a;
}

typedef struct {
    int64_t num;
    int64_t den;
} Rat64;

static Rat64 rat_make(int64_t num, int64_t den) {
    Rat64 r;
    int64_t g;
    if (den < 0) {
        num = -num;
        den = -den;
    }
    if (num == 0) {
        r.num = 0;
        r.den = 1;
        return r;
    }
    g = gcd64(num, den);
    r.num = num / g;
    r.den = den / g;
    return r;
}

static Rat64 rat_add(Rat64 a, Rat64 b) {
    int64_t g = gcd64(a.den, b.den);
    int64_t na = a.num * (b.den / g);
    int64_t nb = b.num * (a.den / g);
    return rat_make(na + nb, (a.den / g) * b.den);
}

static Rat64 rat_mul(Rat64 a, Rat64 b) {
    int64_t g1 = gcd64(a.num, b.den);
    int64_t g2 = gcd64(b.num, a.den);
    return rat_make((a.num / g1) * (b.num / g2), (a.den / g2) * (b.den / g1));
}

static int popcount_u32(unsigned int x) {
    int c = 0;
    while (x != 0U) {
        c += (int)(x & 1U);
        x >>= 1U;
    }
    return c;
}

static int v2_i64(int64_t x) {
    int c = 0;
    if (x == 0) return 999;
    if (x < 0) x = -x;
    while ((x & 1LL) == 0LL) {
        x >>= 1;
        c++;
    }
    return c;
}

/*
 * Encode composition of n (n >= 1) as bitmask m in [0, 2^(n-1) - 1],
 * where bit i (0 <= i < n-1) is 1 iff there is a cut after position i+1.
 * Length l(comp) = popcount(m) + 1.
 * Last part = distance from highest set bit to n.
 * Concatenation of comp1 (len n1, mask m1) and comp2 (len n2, mask m2):
 *   if n1 == 0: mask = m2;
 *   else: mask = m1 | (1 << (n1 - 1)) | (m2 << n1).
 */
static int last_part_of_mask(int n, unsigned int mask) {
    int pos = n - 2;
    while (pos >= 0) {
        if ((mask >> (unsigned int)pos) & 1U) {
            return n - 1 - pos;
        }
        pos--;
    }
    return n;
}

static void comp_parts_from_mask(int n, unsigned int mask, int *parts, int *len_out) {
    int cur = 1;
    int idx = 0;
    int i;
    for (i = 1; i < n; ++i) {
        if ((mask >> (unsigned int)(i - 1)) & 1U) {
            parts[idx++] = cur;
            cur = 1;
        } else {
            cur++;
        }
    }
    parts[idx++] = cur;
    *len_out = idx;
}

static void sort_desc(int *arr, int len) {
    int i, j, tmp;
    for (i = 0; i < len; ++i) {
        for (j = i + 1; j < len; ++j) {
            if (arr[j] > arr[i]) {
                tmp = arr[i];
                arr[i] = arr[j];
                arr[j] = tmp;
            }
        }
    }
}

static int64_t pow4_i64(int e) {
    int64_t r = 1;
    int i;
    for (i = 0; i < e; ++i) r *= 4LL;
    return r;
}

static int64_t c33_closed(int n, int k) {
    if (k < 0 || 2 * k + 6 > n) return 0;
    return pow4_i64(k + 4) * 2LL * comb64(k + 3, 3) * (int64_t)n * comb64(n + 1, 2 * k + 7);
}

static int64_t c4_closed(int n, int k) {
    int64_t num, den;
    if (k < 0 || 2 * k + 4 > n) return 0;
    num = (int64_t)(k + 1) * (int64_t)(k + 2)
        * (8LL * (int64_t)(k + 3) * (int64_t)n * (int64_t)n
           - 4LL * (int64_t)(4 * k + 9) * (int64_t)n
           + 3LL * (int64_t)(2 * k + 5))
        * comb64(n, 2 * k + 4);
    den = 6LL * (int64_t)(2 * k + 5);
    if (num % den != 0) {
        fprintf(stderr, "ERROR: c4 inexact division\n");
        exit(2);
    }
    return pow4_i64(k + 3) * (num / den);
}

static void compute_euler(int64_t *E, int max_n) {
    int n, k;
    E[0] = 1;
    for (n = 0; n < max_n; ++n) {
        int64_t s = 0;
        for (k = 0; k <= n; ++k) {
            s += comb64(n, k) * E[k] * E[n - k];
        }
        E[n + 1] = (n == 0) ? 1 : (s / 2LL);
    }
}

/* Compute M[n][mask] for n = 1..8 via exact recurrence */
static void compute_M(int64_t M[9][128], const int64_t *E) {
    int n, k;
    unsigned int m1, m2, mk;
    memset(M, 0, sizeof(int64_t) * 9 * 128);
    M[0][0] = 1;
    for (n = 1; n <= 8; ++n) {
        for (k = 1; k <= n; ++k) {
            int64_t w = comb64(2 * n - 1, 2 * k - 1) * E[2 * k - 1];
            int n1 = n - k;
            unsigned int lim1 = (n1 == 0) ? 1U : (1U << (unsigned int)(n1 - 1));
            unsigned int lim2 = 1U << (unsigned int)(k - 1);
            for (m2 = 0; m2 < lim2; ++m2) {
                int len2 = popcount_u32(m2) + 1;
                int sign = (len2 % 2 == 1) ? 1 : -1;
                int64_t psi_coeff = (int64_t)(sign * last_part_of_mask(k, m2));
                int64_t wp = w * psi_coeff;
                for (m1 = 0; m1 < lim1; ++m1) {
                    int64_t v1 = M[n1][m1];
                    if (v1 == 0) continue;
                    if (n1 == 0) {
                        mk = m2;
                    } else {
                        mk = m1 | (1U << (unsigned int)(n1 - 1)) | (m2 << (unsigned int)n1);
                    }
                    M[n][mk] += v1 * wp;
                }
            }
        }
    }
}

/* Compute Phi-lift for n = 1..4 in exact Rat64 */
static void compute_phi_lift(int n, Rat64 *out_S, const int64_t *E) {
    unsigned int alpha_mask;
    unsigned int lim = 1U << (unsigned int)(n - 1);
    unsigned int i;
    for (i = 0; i < lim; ++i) {
        out_S[i] = rat_make(0, 1);
    }
    for (alpha_mask = 0; alpha_mask < lim; ++alpha_mask) {
        int parts[8];
        int len = 0;
        Rat64 coeff;
        Rat64 cur[16];
        Rat64 nxt[16];
        int cur_n = 0;
        int p_idx;
        comp_parts_from_mask(n, alpha_mask, parts, &len);
        coeff = rat_make(fact64(2 * n), fact64(len));
        for (p_idx = 0; p_idx < len; ++p_idx) {
            coeff = rat_mul(coeff, rat_make(E[2 * parts[p_idx] - 1], fact64(2 * parts[p_idx])));
        }
        cur[0] = rat_make(1, 1);
        for (p_idx = 0; p_idx < len; ++p_idx) {
            int k = parts[p_idx];
            unsigned int lim1 = (cur_n == 0) ? 1U : (1U << (unsigned int)(cur_n - 1));
            unsigned int lim2 = 1U << (unsigned int)(k - 1);
            unsigned int lim_new = 1U << (unsigned int)(cur_n + k - 1);
            unsigned int m1, m2, mk;
            for (i = 0; i < lim_new; ++i) nxt[i] = rat_make(0, 1);
            for (m2 = 0; m2 < lim2; ++m2) {
                int len2 = popcount_u32(m2) + 1;
                int sign = (len2 % 2 == 1) ? 1 : -1;
                Rat64 phi_c = rat_make((int64_t)(sign * k), (int64_t)len2);
                for (m1 = 0; m1 < lim1; ++m1) {
                    if (cur[m1].num == 0) continue;
                    if (cur_n == 0) {
                        mk = m2;
                    } else {
                        mk = m1 | (1U << (unsigned int)(cur_n - 1)) | (m2 << (unsigned int)cur_n);
                    }
                    nxt[mk] = rat_add(nxt[mk], rat_mul(cur[m1], phi_c));
                }
            }
            for (i = 0; i < lim_new; ++i) cur[i] = nxt[i];
            cur_n += k;
        }
        for (i = 0; i < lim; ++i) {
            if (cur[i].num != 0) {
                out_S[i] = rat_add(out_S[i], rat_mul(coeff, cur[i]));
            }
        }
    }
}

static int run_negative_tests(int64_t M[9][128], const int64_t *E) {
    int caught = 0;
    Rat64 phi4[8];
    int64_t j = 1, m = 2, n_val = 4;
    int64_t lhs4, rhs4_bad;

    /* Neg 1: Falsified S-positivity at n=4: composition (1,2,1) has cuts at 1,3 -> mask 1|4 = 5 */
    if (M[4][5] < 0) caught++;

    /* Neg 2: Falsified universal 4^(n - l(beta)) divisibility at n=8: (1,7) has cut at 1 -> mask 1 */
    if (M[8][1] % 4096LL != 0LL) caught++;

    /* Neg 3: Falsified Phi-lift S-integrality at n=4: mask 5 is (1,2,1) */
    compute_phi_lift(4, phi4, E);
    if (phi4[5].den != 1) caught++;

    /* Neg 4: Perturbed Poly4 at j=1, m=2 */
    lhs4 = 3LL * (2LL * n_val - 1LL) * (2LL * n_val - 3LL)
         * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL) * (2LL * j + 1LL);
    rhs4_bad = 48LL * (j + 2LL) * (j + 1LL) * (m - 2LL) * (m - 3LL)
             + 12LL * (j + 1LL) * (2LL * m - 3LL) * (2LL * j + 4LL) * (2LL * j + 3LL)
             + 3LL * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL) * (2LL * j + 1LL)
             + 48LL * (2LL * j + 1LL) * (j + 1LL) * n_val * (2LL * j + 4LL) * (m - 2LL)
             + 24LL * j * n_val * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL)
             + 32LL * (j + 1LL) * j * (j - 1LL) * n_val * (n_val + 1LL) * (2LL * j + 4LL)
             + 8LL * j * (j + 1LL) * (2LL * j + 4LL)
               * (8LL * (j + 2LL) * n_val * n_val - 4LL * (4LL * j + 5LL) * n_val + 3LL * (2LL * j + 3LL) + 1LL);
    if (lhs4 != rhs4_bad) caught++;

    printf("NEGATIVE_TESTS_CAUGHT=%d/4\n", caught);
    return (caught == 4) ? 1 : 2;
}

int main(int argc, char **argv) {
    int64_t E[20];
    int64_t M[9][128];
    int n, k;
    int total_comps = 0;
    int fails_1_7 = 0;
    int fails_8 = 0;
    int chi_cross = 0;
    int poly_checks = 0;
    int64_t j, m;
    Rat64 phi_buf[8];

    compute_euler(E, 18);
    compute_M(M, E);

    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_tests(M, E);
    }

    /* 1. Verify S-integrality, R-integrality ([R_(n)] = E_{2n}), and 4^(n-l) phase transition */
    for (n = 1; n <= 8; ++n) {
        unsigned int lim = 1U << (unsigned int)(n - 1);
        unsigned int mask;
        int64_t r_single = 0;
        for (mask = 0; mask < lim; ++mask) {
            int len = popcount_u32(mask) + 1;
            int64_t p4 = pow4_i64(n - len);
            total_comps++;
            /* R_(n) = sum_{I |= n} [S_I] M_n because (n) coarsens every I */
            r_single += M[n][mask];
            if (M[n][mask] % p4 != 0) {
                if (n <= 7) {
                    fails_1_7++;
                } else {
                    fails_8++;
                }
            }
        }
        if (r_single != E[2 * n]) {
            fprintf(stderr, "ERROR: [R_(n)] != E_{2n} at n=%d\n", n);
            return 2;
        }
    }

    if (fails_1_7 != 0 || fails_8 != 4) {
        fprintf(stderr, "ERROR: unexpected 4^(n-l) failures: 1..7=%d, 8=%d\n", fails_1_7, fails_8);
        return 2;
    }

    /* Verify exact 4 witnesses at n=8: masks 1=(1,7), 4=(3,5), 16=(5,3), 64=(7,1) */
    if (M[8][1] != 3114366976LL || M[8][4] != 13936640LL
        || M[8][16] != 8361984LL || M[8][64] != 444909568LL) {
        fprintf(stderr, "ERROR: n=8 witness mismatch\n");
        return 2;
    }
    if (v2_i64(M[8][1]) != 11 || v2_i64(M[8][4]) != 11
        || v2_i64(M[8][16]) != 11 || v2_i64(M[8][64]) != 11) {
        fprintf(stderr, "ERROR: n=8 v2 mismatch\n");
        return 2;
    }
    if (v2_i64(M[8][1] + M[8][64]) != 14 || v2_i64(M[8][4] + M[8][16]) != 14) {
        fprintf(stderr, "ERROR: commutative pair restore v2 mismatch\n");
        return 2;
    }
    printf("THM1_S_R_INTEGRALITY: n=1..8 total_compositions=%d [R_(n)]=E_2n=OK\n", total_comps);
    printf("THM1B_NC_4DIV_PHASE_TRANSITION: n=1..7 fails=0/127; n=8 fails=4/128 v2_all=11 pair_restore_v2=14\n");

    /* 2. Verify Phi-lift for n = 1..4 */
    for (n = 1; n <= 4; ++n) {
        unsigned int lim = 1U << (unsigned int)(n - 1);
        unsigned int mask;
        int all_int = 1, all_pos = 1;
        compute_phi_lift(n, phi_buf, E);
        for (mask = 0; mask < lim; ++mask) {
            if (phi_buf[mask].den != 1) all_int = 0;
            if (phi_buf[mask].num < 0) all_pos = 0;
        }
        if (n <= 3 && (!all_int || !all_pos)) {
            fprintf(stderr, "ERROR: Phi-lift unexpectedly failed at n=%d\n", n);
            return 2;
        }
        if (n == 4) {
            /* mask 5=(1,2,1), mask 3=(1,1,2), mask 6=(2,1,1) */
            if (phi_buf[5].num != -88 || phi_buf[5].den != 3
                || phi_buf[3].num != 80 || phi_buf[3].den != 3
                || phi_buf[6].num != 80 || phi_buf[6].den != 3) {
                fprintf(stderr, "ERROR: Phi-lift n=4 witness mismatch\n");
                return 2;
            }
        }
    }
    printf("THM1C_PHI_LIFT_OBSTRUCTION: n=1..3 S_int_pos=OK; n=4 [S_(1,2,1)]=-88/3 [S_(1,1,2)]=80/3 [S_(2,1,1)]=80/3\n");

    /* 3. Cross-check c4 and c33 against direct chi(M_n) for n = 4..8 */
    for (n = 4; n <= 8; ++n) {
        unsigned int lim = 1U << (unsigned int)(n - 1);
        for (k = 0; 2 * k + 4 <= n; ++k) {
            int target[8];
            int tlen = 1 + k + (n - 2 * k - 4);
            int idx = 0, r;
            unsigned int mask;
            int64_t sum_h = 0;
            target[idx++] = 4;
            for (r = 0; r < k; ++r) target[idx++] = 2;
            for (r = 0; r < n - 2 * k - 4; ++r) target[idx++] = 1;
            for (mask = 0; mask < lim; ++mask) {
                int parts[8];
                int plen = 0;
                int eq = 1;
                comp_parts_from_mask(n, mask, parts, &plen);
                if (plen != tlen) continue;
                sort_desc(parts, plen);
                for (r = 0; r < plen; ++r) {
                    if (parts[r] != target[r]) { eq = 0; break; }
                }
                if (eq) sum_h += M[n][mask];
            }
            if (sum_h != c4_closed(n, k)) {
                fprintf(stderr, "ERROR: chi(M_%d) != c4(%d,%d)\n", n, n, k);
                return 2;
            }
            chi_cross++;
        }
        for (k = 0; 2 * k + 6 <= n; ++k) {
            int target[8];
            int tlen = 2 + k + (n - 2 * k - 6);
            int idx = 0, r;
            unsigned int mask;
            int64_t sum_h = 0;
            target[idx++] = 3;
            target[idx++] = 3;
            for (r = 0; r < k; ++r) target[idx++] = 2;
            for (r = 0; r < n - 2 * k - 6; ++r) target[idx++] = 1;
            for (mask = 0; mask < lim; ++mask) {
                int parts[8];
                int plen = 0;
                int eq = 1;
                comp_parts_from_mask(n, mask, parts, &plen);
                if (plen != tlen) continue;
                sort_desc(parts, plen);
                for (r = 0; r < plen; ++r) {
                    if (parts[r] != target[r]) { eq = 0; break; }
                }
                if (eq) sum_h += M[n][mask];
            }
            if (sum_h != c33_closed(n, k)) {
                fprintf(stderr, "ERROR: chi(M_%d) != c33(%d,%d)\n", n, n, k);
                return 2;
            }
            chi_cross++;
        }
    }
    printf("THM2_THM3_CHI_CROSS_N4_8: exact_matches=%d/%d\n", chi_cross, chi_cross);

    /* 4. Verify Poly33 and Poly4 over (j, m) in [0..15] x [2..15] */
    for (j = 0; j < 16; ++j) {
        for (m = 2; m < 16; ++m) {
            int64_t nv = 2LL * j + m;
            int64_t lhs33 = (2LL * nv - 1LL) * (2LL * nv - 3LL)
                          * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL) * (2LL * j + 1LL);
            int64_t rhs33 = 48LL * (j + 2LL) * (j + 1LL) * (m - 2LL) * (m - 3LL)
                          + 24LL * (j + 1LL) * (m - 2LL) * (2LL * j + 4LL) * (2LL * j + 3LL)
                          + 3LL * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL) * (2LL * j + 1LL)
                          + 96LL * j * (j + 1LL) * nv * (2LL * j + 4LL) * (m - 2LL)
                          + 24LL * j * nv * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL)
                          + 32LL * (j + 1LL) * j * (j - 1LL) * nv * (nv + 1LL) * (2LL * j + 4LL);
            int64_t lhs4 = 3LL * lhs33;
            int64_t rhs4 = 48LL * (j + 2LL) * (j + 1LL) * (m - 2LL) * (m - 3LL)
                         + 12LL * (j + 1LL) * (2LL * m - 3LL) * (2LL * j + 4LL) * (2LL * j + 3LL)
                         + 3LL * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL) * (2LL * j + 1LL)
                         + 48LL * (2LL * j + 1LL) * (j + 1LL) * nv * (2LL * j + 4LL) * (m - 2LL)
                         + 24LL * j * nv * (2LL * j + 4LL) * (2LL * j + 3LL) * (2LL * j + 2LL)
                         + 32LL * (j + 1LL) * j * (j - 1LL) * nv * (nv + 1LL) * (2LL * j + 4LL)
                         + 8LL * j * (j + 1LL) * (2LL * j + 4LL)
                           * (8LL * (j + 2LL) * nv * nv - 4LL * (4LL * j + 5LL) * nv + 3LL * (2LL * j + 3LL));
            if (lhs33 != rhs33 || lhs4 != rhs4) {
                fprintf(stderr, "ERROR: Poly identity failed\n");
                return 2;
            }
            poly_checks++;
        }
    }
    printf("POLY_IDENTITIES_Z_JM: Poly33=%d/%d Poly4=%d/%d\n", poly_checks, poly_checks, poly_checks, poly_checks);
    printf("SPROUT_ADDENDUM_C99: ALL_PASSED\n");
    return 0;
}
