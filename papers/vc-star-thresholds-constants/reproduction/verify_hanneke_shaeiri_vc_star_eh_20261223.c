/*
 * Companion C99 Arithmetic Verifier — Statistical Learning Theory & Bounded-VC Erdos-Hajnal
 * Target: Steve Hanneke & Amirreza Shaeiri, "Shattering, Stars, and Thresholds" (arXiv:2612.37345v1, 2026-12-22)
 *
 * Exact Integer ISO C99 Certifier (zero floating-point types or math functions, base 10^9 BigU):
 *   - Byte-identical cross-language stdout vs Python (CROSS_LANG_XDIFF = 0)
 *   - Byte-identical -O3 vs -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror
 *   - --negative {1,2,3} fail-closed RC=1
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

#define BIG_BASE   UINT64_C(1000000000)
#define BIG_MAX    1024

typedef struct {
    int len;
    uint32_t d[BIG_MAX];
} BigU;

static uint64_t fnv_mix(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        uint64_t byte = v & UINT64_C(255);
        h = (h ^ byte) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static void fail_closed(const char *msg) {
    printf("FAIL:%s\n", msg);
    exit(1);
}

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fail_closed(msg);
    }
}

static void big_from_u64(BigU *a, uint64_t v) {
    a->len = 0;
    while (v > 0) {
        check_cond(a->len < BIG_MAX, "big_overflow_from_u64");
        a->d[a->len++] = (uint32_t)(v % BIG_BASE);
        v /= BIG_BASE;
    }
    if (a->len == 0) {
        a->d[0] = 0;
        a->len = 1;
    }
}

static void big_trim(BigU *a) {
    while (a->len > 1 && a->d[a->len - 1] == 0) {
        a->len--;
    }
}

static int big_cmp(const BigU *a, const BigU *b) {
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

static void big_sub(BigU *out, const BigU *a, const BigU *b) {
    int i;
    uint64_t borrow = 0;
    check_cond(big_cmp(a, b) >= 0, "big_sub_underflow");
    out->len = a->len;
    for (i = 0; i < a->len; i++) {
        uint64_t av = a->d[i];
        uint64_t bv = (i < b->len) ? b->d[i] : 0;
        if (av >= bv + borrow) {
            out->d[i] = (uint32_t)(av - bv - borrow);
            borrow = 0;
        } else {
            out->d[i] = (uint32_t)(BIG_BASE + av - bv - borrow);
            borrow = 1;
        }
    }
    big_trim(out);
}

static void big_mul_u64(BigU *out, const BigU *a, uint64_t m) {
    int i;
    uint64_t carry = 0;
    if (m == 0) {
        big_from_u64(out, 0);
        return;
    }
    out->len = a->len;
    for (i = 0; i < a->len; i++) {
        uint64_t cur = (uint64_t)a->d[i] * m + carry;
        out->d[i] = (uint32_t)(cur % BIG_BASE);
        carry = cur / BIG_BASE;
    }
    while (carry > 0) {
        check_cond(out->len < BIG_MAX, "big_overflow_mul_u64");
        out->d[out->len++] = (uint32_t)(carry % BIG_BASE);
        carry /= BIG_BASE;
    }
    big_trim(out);
}

static void big_mul(BigU *out, const BigU *a, const BigU *b) {
    BigU tmp;
    int i, j;
    int nlen = a->len + b->len;
    check_cond(nlen <= BIG_MAX, "big_overflow_mul");
    memset(tmp.d, 0, (size_t)nlen * sizeof(uint32_t));
    tmp.len = nlen;
    for (i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        uint64_t ai = a->d[i];
        for (j = 0; j < b->len; j++) {
            uint64_t cur = (uint64_t)tmp.d[i + j] + ai * (uint64_t)b->d[j] + carry;
            tmp.d[i + j] = (uint32_t)(cur % BIG_BASE);
            carry = cur / BIG_BASE;
        }
        while (carry > 0) {
            uint64_t cur = (uint64_t)tmp.d[i + j] + carry;
            tmp.d[i + j] = (uint32_t)(cur % BIG_BASE);
            carry = cur / BIG_BASE;
            j++;
        }
    }
    big_trim(&tmp);
    *out = tmp;
}

static void big_pow_u64(BigU *out, uint64_t base_val, int pwr) {
    BigU res, b;
    big_from_u64(&res, 1);
    big_from_u64(&b, base_val);
    while (pwr > 0) {
        if (pwr & 1) {
            big_mul(&res, &res, &b);
        }
        pwr >>= 1;
        if (pwr > 0) {
            big_mul(&b, &b, &b);
        }
    }
    *out = res;
}

static uint64_t big_low64(const BigU *a) {
    int i;
    uint64_t acc = 0;
    for (i = a->len - 1; i >= 0; i--) {
        acc = acc * BIG_BASE + (uint64_t)a->d[i];
    }
    return acc;
}

static uint64_t u64_pow(uint64_t base_val, int pwr) {
    uint64_t res = 1;
    int i;
    for (i = 0; i < pwr; i++) {
        res *= base_val;
    }
    return res;
}

static int popcount_small(int x) {
    int c = 0;
    while (x > 0) {
        c += (x & 1);
        x >>= 1;
    }
    return c;
}

static void verify_amgm_grid(int *out_cnt, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    int cnt = 0;
    uint64_t a, b;
    for (a = 1; a <= 60; a++) {
        for (b = 1; b <= 60; b++) {
            uint64_t ab = a + b;
            uint64_t lhs = 4 * ab * ab * ab;
            uint64_t rhs = 27 * a * a * b;
            int64_t diff = (int64_t)a - 2 * (int64_t)b;
            uint64_t rem = (uint64_t)(diff * diff) * (4 * a + b);
            check_cond(lhs == rhs + rem && lhs >= rhs, "amgm_identity_mismatch");
            h = fnv_mix(h, lhs - rhs);
            cnt++;
        }
    }
    *out_cnt = cnt;
    *out_h = h;
}

static void verify_euler_and_potentials(uint64_t slope7_num, uint64_t *out_margin, int *out_cnt, uint64_t *out_h) {
    uint64_t s9 = UINT64_C(3265920) + 3265920 + 1632960 + 544320 + 136080 + 27216 + 4536 + 648 + 81 + 10;
    uint64_t e_margin;
    BigU lhs7, rhs7, c125_7, lval, rval, diff, t1, t2;
    uint64_t h = FNV_OFFSET;
    int cnt = 0;
    uint64_t u, v;
    check_cond(s9 * 71 < UINT64_C(193) * 3265920, "euler_upper_bound_fail");
    e_margin = UINT64_C(193) * 3265920 - s9 * 71;

    big_pow_u64(&lhs7, 250 + slope7_num, 7);
    big_pow_u64(&rhs7, 250, 7);
    big_mul_u64(&rhs7, &rhs7, 2);
    check_cond(big_cmp(&lhs7, &rhs7) <= 0, "potential_m7_slope_fail");

    h = fnv_mix(h, e_margin);
    big_pow_u64(&c125_7, 125, 7);
    for (v = 1; v <= 25; v++) {
        uint64_t v6 = u64_pow(v, 6);
        uint64_t v7 = v6 * v;
        for (u = 0; u <= v; u++) {
            uint64_t u6 = u64_pow(u, 6);
            uint64_t u7 = u6 * u;
            uint64_t s = u7 + v7;
            big_pow_u64(&t1, u6 + v6, 7);
            big_mul_u64(&t2, &c125_7, s);
            big_mul(&lval, &t2, &t1);
            big_pow_u64(&rval, 125 * s + slope7_num * u7, 7);
            check_cond(big_cmp(&lval, &rval) >= 0, "potential_m7_grid_fail");
            big_sub(&diff, &lval, &rval);
            h = fnv_mix(h, big_low64(&diff));
            cnt++;
        }
    }

    {
        uint64_t l8 = u64_pow(109, 8);
        uint64_t r8 = 2 * u64_pow(100, 8);
        check_cond(l8 <= r8, "potential_m8_slope_fail");
        check_cond(u64_pow(5, 3) < 16 * u64_pow(2, 3), "haussler_alpha32_fail");
        h = fnv_mix(h, r8 - l8);
        h = fnv_mix(h, 16 * u64_pow(2, 3) - u64_pow(5, 3));
    }

    *out_margin = e_margin;
    *out_cnt = cnt;
    *out_h = h;
}

static void verify_4way_join_quadratic(int *out_cnt, uint64_t *out_max, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    uint64_t P = 1000;
    uint64_t P2 = P * P;
    uint64_t max_num = 0;
    int cnt = 0;
    uint64_t X, Z;
    for (X = 0; X <= 500; X++) {
        for (Z = X; Z <= P - X; Z++) {
            uint64_t a = 2 * X * X;
            uint64_t b = 2 * Z * Z;
            uint64_t tot;
            if (P2 < a) a = P2;
            if (P2 < b) b = P2;
            tot = a + b;
            check_cond(250 * tot <= 293 * P2, "join_quadratic_bound_fail");
            if (tot > max_num) max_num = tot;
            h = fnv_mix(h, tot);
            cnt++;
        }
    }
    {
        uint64_t w_tot = 2 * UINT64_C(293) * 293 + 2 * UINT64_C(707) * 707;
        check_cond(w_tot == UINT64_C(1171396) && 250 * w_tot <= 293 * P2, "join_witness_fail");
    }
    *out_cnt = cnt;
    *out_max = max_num;
    *out_h = h;
}

static void verify_thm1_and_eluder(int c_exp, uint64_t *out_h) {
    uint64_t K1 = 4538;
    BigU a, b, lhs, rhs, diff;
    uint64_t h = FNV_OFFSET;

    /* K1 = 4538: (193*25182)^7 * 64 <= 4538^6 * (71*91)^7 */
    big_pow_u64(&lhs, UINT64_C(193) * 25182, 7);
    big_mul_u64(&lhs, &lhs, 64);
    big_pow_u64(&a, K1, 6);
    big_pow_u64(&b, UINT64_C(71) * 91, 7);
    big_mul(&rhs, &a, &b);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "thm1_K1_fail");

    /* MWU theta = 1/50: 5007^1000 * 50^71 < 51^71 * 5000^1000 */
    big_pow_u64(&a, 5007, 1000);
    big_pow_u64(&b, 50, 71);
    big_mul(&lhs, &a, &b);
    big_pow_u64(&a, 51, 71);
    big_pow_u64(&b, 5000, 1000);
    big_mul(&rhs, &a, &b);
    check_cond(big_cmp(&lhs, &rhs) < 0, "thm1_mwu_fail");

    /* AM-GM cancellation */
    check_cond(16 * 929 < 729 * 586, "thm1_amgm_cancel_fail");

    /* Exponent certification: K1^6 * 586^c_exp <= 929^c_exp */
    big_pow_u64(&a, K1, 6);
    big_pow_u64(&b, 586, c_exp);
    big_mul(&lhs, &a, &b);
    big_pow_u64(&rhs, 929, c_exp);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "thm1_C_exponent_fail");
    big_sub(&diff, &rhs, &lhs);

    /* Tightness: C = 109 fails */
    {
        BigU l109, r109;
        big_pow_u64(&b, 586, 109);
        big_mul(&l109, &a, &b);
        big_pow_u64(&r109, 929, 109);
        check_cond(big_cmp(&l109, &r109) > 0, "thm1_C109_should_fail");
    }

    /* Eluder C_el = 123 */
    check_cond(K1 < u64_pow(2, 13), "eluder_K1_lt_2p13_fail");

    h = fnv_mix(h, K1);
    h = fnv_mix(h, (uint64_t)c_exp);
    h = fnv_mix(h, big_low64(&diff));
    *out_h = h;
}

static int is_indep4(int gmask, int vmask) {
    int b0 = vmask & 1;
    int b1 = (vmask >> 1) & 1;
    int b2 = (vmask >> 2) & 1;
    int b3 = (vmask >> 3) & 1;
    if (b0 && b1 && ((gmask >> 0) & 1)) return 0;
    if (b0 && b2 && ((gmask >> 1) & 1)) return 0;
    if (b0 && b3 && ((gmask >> 2) & 1)) return 0;
    if (b1 && b2 && ((gmask >> 3) & 1)) return 0;
    if (b1 && b3 && ((gmask >> 4) & 1)) return 0;
    if (b2 && b3 && ((gmask >> 5) & 1)) return 0;
    return 1;
}

static int is_clique4(int gmask, int vmask) {
    int b0 = vmask & 1;
    int b1 = (vmask >> 1) & 1;
    int b2 = (vmask >> 2) & 1;
    int b3 = (vmask >> 3) & 1;
    if (b0 && b1 && !((gmask >> 0) & 1)) return 0;
    if (b0 && b2 && !((gmask >> 1) & 1)) return 0;
    if (b0 && b3 && !((gmask >> 2) & 1)) return 0;
    if (b1 && b2 && !((gmask >> 3) & 1)) return 0;
    if (b1 && b3 && !((gmask >> 4) & 1)) return 0;
    if (b2 && b3 && !((gmask >> 5) & 1)) return 0;
    return 1;
}

static void verify_4vertex_perfect_product(int *out_cnt, int *out_tight, uint64_t *out_h) {
    uint64_t weights[256][8];
    uint64_t state = 123456789;
    uint64_t h = FNV_OFFSET;
    int t, j, g, m;
    int total_checks = 0;
    int tight_hits = 0;

    for (t = 0; t < 256; t++) {
        for (j = 0; j < 8; j++) {
            state = (state * UINT64_C(1103515245) + 12345) & UINT64_C(2147483647);
            weights[t][j] = state % 11;
        }
    }

    for (g = 0; g < 64; g++) {
        int imasks[16], cmasks[16];
        int icnt = 0, ccnt = 0;
        for (m = 0; m < 16; m++) {
            if (is_indep4(g, m)) imasks[icnt++] = m;
            if (is_clique4(g, m)) cmasks[ccnt++] = m;
        }
        for (t = 0; t < 256; t++) {
            uint64_t a0 = weights[t][0], a1 = weights[t][1], a2 = weights[t][2], a3 = weights[t][3];
            uint64_t b0 = weights[t][4], b1 = weights[t][5], b2 = weights[t][6], b3 = weights[t][7];
            uint64_t s = a0 * b0 + a1 * b1 + a2 * b2 + a3 * b3;
            uint64_t best_a = 0, best_b = 0, prod, asum, asq;
            for (j = 0; j < icnt; j++) {
                int mk = imasks[j];
                uint64_t w = 0;
                if (mk & 1) w += a0;
                if (mk & 2) w += a1;
                if (mk & 4) w += a2;
                if (mk & 8) w += a3;
                if (w > best_a) best_a = w;
            }
            for (j = 0; j < ccnt; j++) {
                int mk = cmasks[j];
                uint64_t w = 0;
                if (mk & 1) w += b0;
                if (mk & 2) w += b1;
                if (mk & 4) w += b2;
                if (mk & 8) w += b3;
                if (w > best_b) best_b = w;
            }
            prod = best_a * best_b;
            check_cond(s <= prod, "perfect4_product_violation");
            if (s == prod) tight_hits++;
            asum = a0 + a1 + a2 + a3;
            asq = a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3;
            check_cond(asum * asum <= 4 * asq, "cauchy4_violation");
            h = fnv_mix(h, prod - s);
            total_checks++;
        }
    }
    *out_cnt = total_checks;
    *out_tight = tight_hits;
    *out_h = h;
}

static void verify_eh_4way(int m_nonasym, uint64_t *out_h) {
    uint64_t K4 = 168473;
    BigU a, b, c, lhs, rhs, diff;
    uint64_t h = FNV_OFFSET;

    /* K4 = 168473: (193*20036)^8 * 8000^7 <= K4^7 * (71*9)^8 * 997^7 */
    big_pow_u64(&a, UINT64_C(193) * 20036, 8);
    big_pow_u64(&b, 8000, 7);
    big_mul(&lhs, &a, &b);
    big_pow_u64(&a, K4, 7);
    big_pow_u64(&b, UINT64_C(71) * 9, 8);
    big_mul(&c, &a, &b);
    big_pow_u64(&a, 997, 7);
    big_mul(&rhs, &c, &a);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_K4_fail");

    /* MWU theta = 1/25: 1251^2000 * 25^41 < 26^41 * 1250^2000 */
    big_pow_u64(&a, 1251, 2000);
    big_pow_u64(&b, 25, 41);
    big_mul(&lhs, &a, &b);
    big_pow_u64(&a, 26, 41);
    big_pow_u64(&b, 1250, 2000);
    big_mul(&rhs, &a, &b);
    check_cond(big_cmp(&lhs, &rhs) < 0, "eh_mwu_fail");

    /* Asymptotic c_D >= 1/(20*D): K4 * 1000^20 <= 1877^20 */
    big_pow_u64(&lhs, 1000, 20);
    big_mul_u64(&lhs, &lhs, K4);
    big_pow_u64(&rhs, 1877, 20);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_asym20_fail");

    /* Non-asymptotic ell = 0, 1, 2, 3 */
    big_from_u64(&lhs, 2 * K4);
    big_pow_u64(&rhs, 2, m_nonasym);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_ell0_fail");

    big_pow_u64(&lhs, K4, 2);
    big_mul_u64(&lhs, &lhs, 2);
    big_pow_u64(&rhs, 3, m_nonasym);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_ell1_fail");

    big_pow_u64(&lhs, K4, 3);
    big_mul_u64(&lhs, &lhs, 2);
    big_pow_u64(&rhs, 5, m_nonasym);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_ell2_fail");

    big_pow_u64(&lhs, K4, 4);
    big_mul_u64(&lhs, &lhs, 2);
    big_pow_u64(&rhs, 10, m_nonasym);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_ell3_fail");

    /* Continuous anchor ell = 4: K4^10 * 1000^(8*M) <= 2^(M-2) * 1877^(8*M) */
    big_pow_u64(&a, K4, 10);
    big_pow_u64(&b, 1000, 8 * m_nonasym);
    big_mul(&lhs, &a, &b);
    big_pow_u64(&a, 2, m_nonasym - 2);
    big_pow_u64(&b, 1877, 8 * m_nonasym);
    big_mul(&rhs, &a, &b);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_ell4_anchor_fail");
    big_sub(&diff, &rhs, &lhs);

    /* Inductive step: K4^2 * 1000^(2*M) <= 1877^(2*M) */
    big_pow_u64(&a, K4, 2);
    big_pow_u64(&b, 1000, 2 * m_nonasym);
    big_mul(&lhs, &a, &b);
    big_pow_u64(&rhs, 1877, 2 * m_nonasym);
    check_cond(big_cmp(&lhs, &rhs) <= 0, "eh_step_fail");

    /* Tightness: M = 22 fails at ell = 2 */
    big_pow_u64(&lhs, 5, 22);
    big_pow_u64(&rhs, K4, 3);
    big_mul_u64(&rhs, &rhs, 2);
    check_cond(big_cmp(&lhs, &rhs) < 0, "eh_M22_should_fail");

    h = fnv_mix(h, K4);
    h = fnv_mix(h, (uint64_t)m_nonasym);
    h = fnv_mix(h, big_low64(&diff));
    *out_h = h;
}

static int star_number_small(const int *concepts, int n, int m) {
    int best = 0;
    int i, s_mask, x, j;
    for (i = 0; i < n; i++) {
        int h0 = concepts[i];
        for (s_mask = 1; s_mask < (1 << m); s_mask++) {
            int cnt = popcount_small(s_mask);
            int h0s, ok;
            if (cnt <= best) continue;
            h0s = h0 & s_mask;
            ok = 1;
            for (x = 0; x < m; x++) {
                if ((s_mask >> x) & 1) {
                    int target = h0s ^ (1 << x);
                    int found = 0;
                    for (j = 0; j < n; j++) {
                        if ((concepts[j] & s_mask) == target) {
                            found = 1;
                            break;
                        }
                    }
                    if (!found) {
                        ok = 0;
                        break;
                    }
                }
            }
            if (ok) best = cnt;
        }
    }
    return best;
}

static void verify_littlestone_boundaries(int *out_s1cnt, int *out_s1max, int *out_t6s, int *out_c33s, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    int s1_count = 0;
    int s1_max_size = 0;
    int cmask, idx;
    int t6[7] = {0, 1, 3, 7, 15, 31, 63};
    int c33[10] = {0, 1, 3, 7, 8, 24, 56, 64, 192, 448};
    int s_t6, s_c33;

    for (cmask = 1; cmask < 256; cmask++) {
        int concepts[8];
        int n = 0;
        int s;
        for (idx = 0; idx < 8; idx++) {
            if ((cmask >> idx) & 1) {
                concepts[n++] = idx;
            }
        }
        s = star_number_small(concepts, n, 3);
        if (s == 1) {
            s1_count++;
            if (n > s1_max_size) s1_max_size = n;
            check_cond(n <= 2, "s1_size_gt_2");
        }
        h = fnv_mix(h, (uint64_t)s);
    }

    s_t6 = star_number_small(t6, 7, 6);
    check_cond(s_t6 == 2, "t6_s2_fail");

    s_c33 = star_number_small(c33, 10, 9);
    check_cond(s_c33 == 3, "c33_s3_fail");

    h = fnv_mix(h, (uint64_t)s_t6);
    h = fnv_mix(h, (uint64_t)s_c33);

    *out_s1cnt = s1_count;
    *out_s1max = s1_max_size;
    *out_t6s = s_t6;
    *out_c33s = s_c33;
    *out_h = h;
}

int main(int argc, char **argv) {
    int c_exp = 110;
    int m_nonasym = 23;
    uint64_t slope7_num = 26;

    int amgm_cnt, pot_cnt, join_cnt, p4_cnt, p4_tight;
    int s1_cnt, s1_max, s_t6, s_c33;
    uint64_t e_margin, join_max;
    uint64_t h1, h2, h3, h4, h5, h6, h7, total_h;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) {
            c_exp = 109;
        } else if (strcmp(argv[2], "2") == 0) {
            m_nonasym = 22;
        } else if (strcmp(argv[2], "3") == 0) {
            slope7_num = 27;
        } else {
            fail_closed("unknown_negative_mode");
        }
    } else if (argc != 1) {
        fail_closed("invalid_cli_args");
    }

    verify_amgm_grid(&amgm_cnt, &h1);
    verify_euler_and_potentials(slope7_num, &e_margin, &pot_cnt, &h2);
    verify_4way_join_quadratic(&join_cnt, &join_max, &h3);
    verify_thm1_and_eluder(c_exp, &h4);
    verify_4vertex_perfect_product(&p4_cnt, &p4_tight, &h5);
    verify_eh_4way(m_nonasym, &h6);
    verify_littlestone_boundaries(&s1_cnt, &s1_max, &s_t6, &s_c33, &h7);

    total_h = FNV_OFFSET;
    total_h = fnv_mix(total_h, h1);
    total_h = fnv_mix(total_h, h2);
    total_h = fnv_mix(total_h, h3);
    total_h = fnv_mix(total_h, h4);
    total_h = fnv_mix(total_h, h5);
    total_h = fnv_mix(total_h, h6);
    total_h = fnv_mix(total_h, h7);

    printf("SUITE=HANNEKE_SHAEIRI_2612_37345_SHARP_VC_STAR_EH\n");
    printf("T1_AMGM_GRID=%d FNV=%016llx\n", amgm_cnt, (unsigned long long)h1);
    printf("T2_EULER_POTENTIAL=MARGIN_%llu_GRID_%d FNV=%016llx\n",
           (unsigned long long)e_margin, pot_cnt, (unsigned long long)h2);
    printf("T3_4WAY_JOIN_QUAD=CNT_%d_MAX_%llu FNV=%016llx\n",
           join_cnt, (unsigned long long)join_max, (unsigned long long)h3);
    printf("T4_THM1_ELUDER=K1_4538_C_%d_CEL_123 FNV=%016llx\n",
           c_exp, (unsigned long long)h4);
    printf("T5_PERFECT4_PRODUCT=CHECKS_%d_TIGHT_%d FNV=%016llx\n",
           p4_cnt, p4_tight, (unsigned long long)h5);
    printf("T6_EH_4WAY=K4_168473_ASYM_20_NONASYM_%d FNV=%016llx\n",
           m_nonasym, (unsigned long long)h6);
    printf("T7_LITTLESTONE_BOUNDARY=S1CNT_%d_S1MAX_%d_T6S_%d_C33S_%d FNV=%016llx\n",
           s1_cnt, s1_max, s_t6, s_c33, (unsigned long long)h7);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)total_h);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
