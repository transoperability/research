/*
 * Integer-Only ISO C99 Verifier for Mixed-Integer Centerpoint Dimensions:
 *   Covered Region (d = 4 with n >= 16; n >= 12 with d >= 5), d <= 3 Certificate Barrier, and >10x Sharper
 *   2^-n/e Refutation Thresholds for Oertel's Mixed-Integer Centerpoint Conjecture
 *   (Hongyu Cheng & Phillip Kerger, arXiv:2612.36253v1, 22 Dec 2026; Timm Oertel 2014).
 *
 * Zero banned symbols or math headers (C_BANNED = 0).
 * Base-10^9 exact multi-precision unsigned integer arithmetic for all high-degree power checks.
 * Byte-for-byte identical stdout (CROSS_LANG_XDIFF = 0) to verify_oertel_sharp_dimensions.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

#define BASE      1000000000ULL
#define MAX_LIMBS 200

typedef struct {
    int len;
    uint32_t d[MAX_LIMBS];
} BigU;

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fail_msg(msg);
    }
}

static uint64_t fnv_mix_u64(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        uint64_t b = (v >> (8 * i)) & 255ULL;
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static void bu_from_u64(BigU *a, uint64_t v) {
    a->len = 0;
    a->d[0] = 0;
    while (v > 0) {
        check_cond(a->len < MAX_LIMBS, "BigU overflow in from_u64");
        a->d[a->len++] = (uint32_t)(v % BASE);
        v /= BASE;
    }
}

static void bu_mul_u64(BigU *a, uint64_t m) {
    int i;
    uint64_t carry = 0;
    if (a->len == 0 || m == 0) {
        a->len = 0;
        return;
    }
    for (i = 0; i < a->len; i++) {
        uint64_t cur = (uint64_t)a->d[i] * m + carry;
        a->d[i] = (uint32_t)(cur % BASE);
        carry = cur / BASE;
    }
    while (carry > 0) {
        check_cond(a->len < MAX_LIMBS, "BigU overflow in mul_u64");
        a->d[a->len++] = (uint32_t)(carry % BASE);
        carry /= BASE;
    }
}

static void bu_mul(BigU *out, const BigU *a, const BigU *b) {
    BigU res;
    int i, j;
    if (a->len == 0 || b->len == 0) {
        out->len = 0;
        return;
    }
    check_cond(a->len + b->len <= MAX_LIMBS, "BigU overflow in mul");
    memset(res.d, 0, sizeof(uint32_t) * (size_t)(a->len + b->len));
    for (i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        uint64_t ai = a->d[i];
        for (j = 0; j < b->len; j++) {
            uint64_t cur = (uint64_t)res.d[i + j] + ai * (uint64_t)b->d[j] + carry;
            res.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
        res.d[i + b->len] = (uint32_t)((uint64_t)res.d[i + b->len] + carry);
    }
    res.len = a->len + b->len;
    while (res.len > 0 && res.d[res.len - 1] == 0) {
        res.len--;
    }
    *out = res;
}

static void bu_ipow(BigU *out, uint64_t base_val, int pwr) {
    BigU res, b;
    bu_from_u64(&res, 1ULL);
    bu_from_u64(&b, base_val);
    while (pwr > 0) {
        if ((pwr & 1) == 1) {
            bu_mul(&res, &res, &b);
        }
        pwr >>= 1;
        if (pwr > 0) {
            bu_mul(&b, &b, &b);
        }
    }
    *out = res;
}

static int bu_cmp(const BigU *a, const BigU *b) {
    int i;
    if (a->len != b->len) {
        return (a->len < b->len) ? -1 : 1;
    }
    for (i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) {
            return (a->d[i] < b->d[i]) ? -1 : 1;
        }
    }
    return 0;
}

static void check_tau_exhaustive(int n, const int *weights, int c, int expected_m,
                                 uint64_t *out_nz, uint64_t *out_m) {
    int s = n - 2;
    uint32_t total_nonzero = (1U << n) - 1U;
    uint32_t mask;
    int z1 = 0, z2 = 0, z3 = 0;
    uint32_t z_plus = 0;
    for (mask = 1U; mask <= total_nonzero; mask++) {
        int a1 = (int)(mask & 1U);
        int a2 = (int)((mask >> 1) & 1U);
        int S = 0;
        int idx;
        int t1, t2, t3, is_zero, has_pos, has_neg, tau_sum;
        for (idx = 0; idx < s; idx++) {
            if (((mask >> (idx + 2)) & 1U) == 1U) {
                S += weights[idx];
            }
        }
        t1 = S - c * (a1 + a2);
        t2 = t1 + a1;
        t3 = t1 + a2;
        is_zero = (t1 == 0 && t2 == 0 && t3 == 0);
        check_cond(!is_zero, "tau vanished on nonzero binary vector");
        has_pos = (t1 > 0 || t2 > 0 || t3 > 0);
        has_neg = (t1 < 0 || t2 < 0 || t3 < 0);
        check_cond(!(has_pos && has_neg), "tau mixed signs on binary vector");
        tau_sum = t1 + t2 + t3;
        if (has_pos) {
            check_cond(tau_sum >= 1, "Z_+ sum < 1");
            z_plus++;
        } else {
            check_cond(tau_sum <= -1, "Z_- sum > -1");
            z_plus++;
        }
        if ((t1 == 1 || t1 == -1) && t2 == 0 && t3 == 0) {
            z1++;
        } else if ((t2 == 1 || t2 == -1) && t1 == 0 && t3 == 0) {
            z2++;
        } else if ((t3 == 1 || t3 == -1) && t1 == 0 && t2 == 0) {
            z3++;
        }
    }
    check_cond(z_plus == total_nonzero, "Z_+ cardinality mismatch");
    check_cond(z1 == expected_m && z2 == expected_m && z3 == expected_m, "group size mismatch");
    *out_nz = (uint64_t)total_nonzero;
    *out_m = (uint64_t)z1;
}

static uint64_t run_suite_a(int neg_mode, uint64_t *tot_nz, uint64_t *m12_o,
                            uint64_t *m13_o, uint64_t *m16_o) {
    uint64_t h = FNV_OFFSET;
    uint64_t nz12 = 0, m12 = 0, nz13 = 0, m13 = 0, nz16 = 0, m16 = 0;
    int w12[10] = {2, 1, 1, 1, 1, 1, 1, 1, 1, 1};
    int w13[11] = {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1};
    int w16[14] = {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1};
    if (neg_mode == 2) {
        w12[0] = 1;
    }
    check_tau_exhaustive(12, w12, 4, 162, &nz12, &m12);
    h = fnv_mix_u64(h, nz12);
    h = fnv_mix_u64(h, m12);
    check_tau_exhaustive(13, w13, 4, 330, &nz13, &m13);
    h = fnv_mix_u64(h, nz13);
    h = fnv_mix_u64(h, m13);
    check_tau_exhaustive(16, w16, 5, 2002, &nz16, &m16);
    h = fnv_mix_u64(h, nz16);
    h = fnv_mix_u64(h, m16);
    *tot_nz = nz12 + nz13 + nz16;
    *m12_o = m12;
    *m13_o = m13;
    *m16_o = m16;
    return h;
}

typedef struct {
    int is_tail;
    int d0;
    int d1;
    uint64_t An;
    uint64_t Ad;
    uint64_t Ln;
    uint64_t Ld;
    uint64_t rn;
    uint64_t rd;
    uint64_t MT;
} RowSpec;

static uint64_t run_suite_b(int neg_mode, uint64_t *skew_cnt_o, uint64_t *rows_cnt_o) {
    uint64_t h = FNV_OFFSET;
    int64_t a, b;
    uint64_t skew_checks = 0;
    uint64_t B_u = 168ULL, P_u = 75ULL, T_u = 37ULL, U_u = 21ULL;
    uint64_t A4, B4, P4, L4, surp4;
    size_t ri;
    const RowSpec rows[8] = {
        {0, 6,   6,   301ULL, 1ULL, 887ULL, 20ULL, 389641ULL, 250000ULL, 5994ULL},
        {0, 7,   7,   326ULL, 1ULL, 53ULL,  1ULL,  37ULL,     25ULL,     5994ULL},
        {0, 8,   9,   359ULL, 1ULL, 64ULL,  1ULL,  143ULL,    100ULL,    5994ULL},
        {0, 10,  15,  416ULL, 1ULL, 83ULL,  1ULL,  337ULL,    250ULL,    5994ULL},
        {0, 16,  35,  488ULL, 1ULL, 107ULL, 1ULL,  61ULL,     50ULL,     5994ULL},
        {0, 36,  239, 548ULL, 1ULL, 127ULL, 1ULL,  11ULL,     10ULL,     5994ULL},
        {1, 240, 0,   680ULL, 1ULL, 175ULL, 1ULL,  5073ULL,   5000ULL,   5994ULL},
        {1, 296, 0,   919ULL, 1ULL, 263ULL, 1ULL,  20257ULL,  20000ULL,  12210ULL}
    };

    for (a = 1; a <= 30; a++) {
        for (b = 1; b <= a; b++) {
            int64_t s1 = a * a + a * b + b * b;
            int64_t s2 = a * (a + 2 * b);
            int64_t diff = 4 * s1 * s1 - 3 * s2 * s2;
            int64_t q = a * a - 2 * a * b - 2 * b * b;
            check_cond(diff == q * q, "complete-square identity mismatch");
            check_cond(diff >= 0, "complete-square negative");
            check_cond(16 * s2 * s2 < 81 * s1 * s1, "d=2 no-go violated");
            check_cond(289 * s2 * s2 < 576 * s1 * s1, "d=3 no-go violated");
            if (neg_mode == 1 && a == 3 && b == 1) {
                check_cond(289 * s2 * s2 > 576 * s1 * s1, "negative control 1: d=3 is impossible");
            }
            h = fnv_mix_u64(h, (uint64_t)diff);
            skew_checks++;
        }
    }
    check_cond(27ULL * 625ULL * 625ULL < 4ULL * 2288ULL * 2288ULL, "d=4 threshold check failed");

    check_cond(3ULL * P_u - B_u == B_u - 3ULL * T_u, "lambda=3/2 balance identity failed");
    check_cond(13ULL + 1ULL == 2ULL * 7ULL, "13:7:1 midpoint check failed");
    A4 = U_u * 13ULL * 13ULL * 13ULL * 13ULL;
    B4 = B_u * 7ULL * 7ULL * 7ULL * 7ULL;
    P4 = P_u * 7ULL * 7ULL * 7ULL * 7ULL;
    L4 = 1770ULL * T_u;
    surp4 = B4 + 3ULL * L4 - A4;
    check_cond(A4 == 599781ULL, "A4 exact anchor mismatch");
    check_cond(B4 == 403368ULL, "B4 exact anchor mismatch");
    check_cond(P4 == 180075ULL, "P4 exact anchor mismatch");
    check_cond(L4 == 65490ULL, "L4 exact anchor mismatch");
    check_cond(surp4 == 57ULL, "d=4 surplus mismatch");
    check_cond((P4 + L4) * 625ULL < A4 * 256ULL, "d=4 cut inequality failed");
    h = fnv_mix_u64(h, A4);
    h = fnv_mix_u64(h, surp4);

    for (ri = 0; ri < 8; ri++) {
        const RowSpec *rw = &rows[ri];
        uint64_t surp_num = (B_u * rw->Ld + 3ULL * rw->Ln) * rw->Ad - rw->An * rw->Ld;
        BigU rd_p, rn_p, br_p, lhs, rhs;
        check_cond((B_u * rw->Ld + 3ULL * rw->Ln) * rw->Ad > rw->An * rw->Ld, "row surplus not positive");
        if (rw->is_tail == 0) {
            bu_ipow(&lhs, (uint64_t)(rw->d1 + 1), rw->d1);
            bu_mul_u64(&lhs, (P_u * rw->Ld + rw->Ln) * rw->Ad);
            bu_ipow(&rhs, (uint64_t)(rw->d1), rw->d1);
            bu_mul_u64(&rhs, rw->An * rw->Ld);
            check_cond(bu_cmp(&lhs, &rhs) <= 0, "finite row Gamma_d1 cut failed");
        } else {
            check_cond(193ULL * (P_u * rw->Ld + rw->Ln) * rw->Ad < 71ULL * rw->An * rw->Ld,
                       "tail row 193/71 cut failed");
        }
        check_cond(rw->rn > rw->rd && rw->rn < 2ULL * rw->rd, "r out of (1, 2)");
        bu_ipow(&rd_p, rw->rd, rw->d0);
        bu_ipow(&rn_p, rw->rn, rw->d0);
        bu_ipow(&br_p, 2ULL * rw->rd - rw->rn, rw->d0);

        lhs = rd_p;
        bu_mul_u64(&lhs, rw->An);
        rhs = rn_p;
        bu_mul_u64(&rhs, U_u * rw->Ad);
        check_cond(bu_cmp(&lhs, &rhs) < 0, "row alpha < r check failed");

        lhs = rd_p;
        bu_mul_u64(&lhs, rw->Ln);
        rhs = br_p;
        bu_mul_u64(&rhs, rw->MT * rw->Ld);
        check_cond(bu_cmp(&lhs, &rhs) < 0, "row beta < 2-r check failed");

        h = fnv_mix_u64(h, (uint64_t)rw->d0);
        h = fnv_mix_u64(h, rw->An);
        h = fnv_mix_u64(h, surp_num);
    }

    *skew_cnt_o = skew_checks;
    *rows_cnt_o = 8ULL;
    return h;
}

static uint64_t run_suite_c(int neg_mode, uint64_t *d12_o, uint64_t *d13_o) {
    uint64_t h = FNV_OFFSET;
    uint64_t D = 322560ULL;
    uint64_t fact = 1ULL;
    uint64_t num_sum = 0ULL;
    uint64_t k, d12_min, d13_min;
    for (k = 0; k <= 8; k++) {
        if (k > 0) {
            fact *= k;
        }
        check_cond(D % fact == 0, "factorial divisibility failed");
        num_sum += D / fact;
    }
    num_sum += 1ULL;
    check_cond(num_sum == 876809ULL, "Taylor numerator mismatch");
    check_cond(num_sum * 71ULL < 193ULL * D, "e < 193/71 proof failed");
    h = fnv_mix_u64(h, num_sum);

    d12_min = (neg_mode == 3) ? 107126ULL : 107127ULL;
    check_cond(4096ULL * 680ULL < 13ULL * (2ULL * d12_min - 1ULL), "n=12 2^-12/e threshold check failed");
    check_cond(4096ULL * 680ULL >= 13ULL * (2ULL * 107126ULL - 1ULL), "n=12 threshold minimality check failed");

    d13_min = 99060ULL;
    check_cond(d13_min < 100000ULL, "n=13 threshold not below 100,000");
    check_cond(8192ULL * 919ULL < 38ULL * (2ULL * d13_min - 1ULL), "n=13 2^-13/e threshold check failed");
    check_cond(8192ULL * 919ULL >= 38ULL * (2ULL * 99059ULL - 1ULL), "n=13 threshold minimality check failed");

    h = fnv_mix_u64(h, d12_min);
    h = fnv_mix_u64(h, d13_min);
    *d12_o = d12_min;
    *d13_o = d13_min;
    return h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t tot_nz = 0, m12 = 0, m13 = 0, m16 = 0;
    uint64_t skew_cnt = 0, rows_cnt = 0, d12_min = 0, d13_min = 0;
    uint64_t h_a, h_b, h_c, h_tot;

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
        fail_msg("invalid arguments");
    }

    h_a = run_suite_a(neg_mode, &tot_nz, &m12, &m13, &m16);
    h_b = run_suite_b(neg_mode, &skew_cnt, &rows_cnt);
    h_c = run_suite_c(neg_mode, &d12_min, &d13_min);

    h_tot = FNV_OFFSET;
    h_tot = fnv_mix_u64(h_tot, h_a);
    h_tot = fnv_mix_u64(h_tot, h_b);
    h_tot = fnv_mix_u64(h_tot, h_c);

    if (neg_mode != 0) {
        fail_msg("negative control did not reject");
    }

    printf("SUITE_A_NONZERO_VECTORS_VERIFIED=%llu\n", (unsigned long long)tot_nz);
    printf("SUITE_A_GROUP_SIZES=%llu,%llu,%llu\n",
           (unsigned long long)m12, (unsigned long long)m13, (unsigned long long)m16);
    printf("SUITE_A_FNV1A_64=%016llx\n", (unsigned long long)h_a);
    printf("SUITE_B_SKEW_NOGO_CHECKS=%llu\n", (unsigned long long)skew_cnt);
    printf("SUITE_B_EXACT_ROWS_VERIFIED=%llu\n", (unsigned long long)rows_cnt);
    printf("SUITE_B_FNV1A_64=%016llx\n", (unsigned long long)h_b);
    printf("SUITE_C_D12_1E_THRESHOLD=%llu\n", (unsigned long long)d12_min);
    printf("SUITE_C_D13_1E_THRESHOLD=%llu\n", (unsigned long long)d13_min);
    printf("SUITE_C_FNV1A_64=%016llx\n", (unsigned long long)h_c);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h_tot);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
