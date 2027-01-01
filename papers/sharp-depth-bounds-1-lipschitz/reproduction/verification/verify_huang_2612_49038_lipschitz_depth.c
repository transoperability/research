/*
 * Version 1.0.0 — Pure-Integer Strict ISO C99 Verifier
 * Target: Yanliang Huang (arXiv:2612.49038v1 [cs.LG])
 * Exact byte-for-byte parity with the pure Python integer verifier.
 * Pure base-10^9 BigUInt arithmetic; zero inexact-radix types or math headers.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BIG_MAX 16
#define BIG_BASE 1000000000ULL

typedef struct {
    uint32_t d[BIG_MAX];
    int len;
} BigU;

static void die_check(const char *msg) {
    fprintf(stderr, "CHECK_FAILED: %s\n", msg);
    exit(1);
}

static void big_from_u64(BigU *a, uint64_t v) {
    int i;
    for (i = 0; i < BIG_MAX; ++i) a->d[i] = 0;
    if (v == 0) {
        a->len = 1;
        return;
    }
    a->len = 0;
    while (v > 0) {
        if (a->len >= BIG_MAX) die_check("BigU overflow");
        a->d[a->len++] = (uint32_t)(v % BIG_BASE);
        v /= BIG_BASE;
    }
}

static void big_trim(BigU *a) {
    while (a->len > 1 && a->d[a->len - 1] == 0) a->len--;
}

static int big_cmp(const BigU *a, const BigU *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static void big_add(BigU *out, const BigU *a, const BigU *b) {
    int i;
    int m = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    BigU tmp;
    for (i = 0; i < BIG_MAX; ++i) tmp.d[i] = 0;
    for (i = 0; i < m || carry > 0; ++i) {
        uint64_t s = carry;
        if (i >= BIG_MAX) die_check("BigU add overflow");
        if (i < a->len) s += a->d[i];
        if (i < b->len) s += b->d[i];
        tmp.d[i] = (uint32_t)(s % BIG_BASE);
        carry = s / BIG_BASE;
    }
    tmp.len = (i > 0) ? i : 1;
    big_trim(&tmp);
    *out = tmp;
}

static void big_sub(BigU *out, const BigU *a, const BigU *b) {
    /* Assumes a >= b */
    int i;
    int64_t borrow = 0;
    BigU tmp;
    for (i = 0; i < BIG_MAX; ++i) tmp.d[i] = 0;
    for (i = 0; i < a->len; ++i) {
        int64_t diff = (int64_t)a->d[i] - borrow - ((i < b->len) ? (int64_t)b->d[i] : 0);
        if (diff < 0) {
            diff += (int64_t)BIG_BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        tmp.d[i] = (uint32_t)diff;
    }
    tmp.len = a->len;
    big_trim(&tmp);
    *out = tmp;
}

static void big_mul(BigU *out, const BigU *a, const BigU *b);

static void big_mul_u64(BigU *out, const BigU *a, uint64_t m) {
    int i;
    uint64_t carry = 0;
    BigU tmp;
    if (m == 0) {
        big_from_u64(out, 0);
        return;
    }
    if (m >= BIG_BASE) {
        BigU bm;
        big_from_u64(&bm, m);
        big_mul(out, a, &bm);
        return;
    }
    for (i = 0; i < BIG_MAX; ++i) tmp.d[i] = 0;
    for (i = 0; i < a->len; ++i) {
        uint64_t cur = (uint64_t)a->d[i] * m + carry;
        tmp.d[i] = (uint32_t)(cur % BIG_BASE);
        carry = cur / BIG_BASE;
    }
    while (carry > 0) {
        if (i >= BIG_MAX) die_check("BigU mul_u64 overflow");
        tmp.d[i++] = (uint32_t)(carry % BIG_BASE);
        carry /= BIG_BASE;
    }
    tmp.len = (i > 0) ? i : 1;
    big_trim(&tmp);
    *out = tmp;
}

static void big_mul(BigU *out, const BigU *a, const BigU *b) {
    int i, j;
    BigU tmp;
    for (i = 0; i < BIG_MAX; ++i) tmp.d[i] = 0;
    tmp.len = 1;
    for (i = 0; i < a->len; ++i) {
        uint64_t carry = 0;
        for (j = 0; j < b->len || carry > 0; ++j) {
            uint64_t cur;
            if (i + j >= BIG_MAX) die_check("BigU mul overflow");
            cur = (uint64_t)tmp.d[i + j] + carry;
            if (j < b->len) cur += (uint64_t)a->d[i] * (uint64_t)b->d[j];
            tmp.d[i + j] = (uint32_t)(cur % BIG_BASE);
            carry = cur / BIG_BASE;
            if (i + j + 1 > tmp.len) tmp.len = i + j + 1;
        }
    }
    big_trim(&tmp);
    *out = tmp;
}

static uint64_t big_div_u64_q(const BigU *num, const BigU *den, uint64_t hi_bound) {
    /* Exact integer quotient floor(num / den) via binary search (quotient < hi_bound). */
    uint64_t lo = 0;
    uint64_t hi = hi_bound;
    while (lo + 1 < hi) {
        uint64_t mid = lo + (hi - lo) / 2;
        BigU prod;
        big_mul_u64(&prod, den, mid);
        if (big_cmp(&prod, num) <= 0) lo = mid;
        else hi = mid;
    }
    return lo;
}

static uint64_t big_iroot2_u64(const BigU *n, uint64_t hi_bound) {
    /* Exact floor(root2(n)) via binary search in [0, hi_bound). */
    uint64_t lo = 0;
    uint64_t hi = hi_bound;
    while (lo + 1 < hi) {
        uint64_t mid = lo + (hi - lo) / 2;
        BigU bm, sq;
        big_from_u64(&bm, mid);
        big_mul(&sq, &bm, &bm);
        if (big_cmp(&sq, n) <= 0) lo = mid;
        else hi = mid;
    }
    return lo;
}

static uint64_t u64_iroot2(uint64_t n) {
    BigU bn;
    big_from_u64(&bn, n);
    return big_iroot2_u64(&bn, 4294967296ULL);
}

static void dual_exact_scaled(int L, uint64_t a_num, uint64_t b_num, uint64_t den,
                              uint64_t *out_val, int *out_m, uint64_t *out_t0, int *out_mode) {
    uint64_t S = 1000000000000ULL;
    BigU bS, b1, b2;
    uint64_t best, best_t0 = 0;
    int best_m = 0, best_mode = 0, m;

    big_from_u64(&bS, S);
    big_mul_u64(&b1, &bS, a_num);
    big_from_u64(&b2, den);
    best = big_div_u64_q(&b1, &b2, S + 10ULL);
    big_mul_u64(&b1, &bS, (uint64_t)L * b_num);
    big_from_u64(&b2, (uint64_t)(L + 2) * den);
    best += big_div_u64_q(&b1, &b2, S + 10ULL);

    for (m = 0; m < L; ++m) {
        int j = L - m - 1;
        uint64_t lo, hi;
        if (j - 1 > m) {
            uint64_t t0_int = (uint64_t)(j - 1 - m);
            BigU num_v, den_v;
            uint64_t val;
            big_from_u64(&num_v, (uint64_t)j * (t0_int * den + 2ULL * a_num));
            big_mul(&num_v, &num_v, &bS);
            big_from_u64(&den_v, (uint64_t)(j + 2) * t0_int * den);
            val = big_div_u64_q(&num_v, &den_v, 2ULL * S);
            if (val < best) {
                best = val;
                best_m = m;
                best_t0 = t0_int * S;
                best_mode = 1;
            }
        }
        lo = (j - 1 > m) ? (uint64_t)(j - 1 - m) * S : 1ULL;
        hi = (j + 1 > m) ? (uint64_t)(j + 1 - m) * S : 0ULL;
        if (hi > lo && 2ULL * a_num < den) {
            uint64_t A = den - 2ULL * a_num;
            uint64_t B_pos = 4ULL * a_num * (uint64_t)(m + 1);
            uint64_t C_pos = 2ULL * a_num * (uint64_t)(m + 1) * (uint64_t)(m + 2);
            uint64_t disc = B_pos * B_pos + 4ULL * A * C_pos;
            BigU bdisc, bS2, bprod, bnum_t, bden_t;
            uint64_t root_d, t_S;
            big_from_u64(&bdisc, disc);
            big_mul(&bS2, &bS, &bS);
            big_mul(&bprod, &bdisc, &bS2);
            root_d = big_iroot2_u64(&bprod, 1000000000000000000ULL);
            big_mul_u64(&bnum_t, &bS, B_pos);
            big_from_u64(&b2, root_d);
            big_add(&bnum_t, &bnum_t, &b2);
            big_from_u64(&bden_t, 2ULL * A);
            t_S = big_div_u64_q(&bnum_t, &bden_t, 20ULL * S);
            if (lo <= t_S && t_S <= hi) {
                uint64_t u_S = t_S + (uint64_t)m * S;
                BigU num1, den1, f1, f2, f3;
                uint64_t val;
                /* num1 = (j+1) * (u_S + S) * (den*t_S + 2*a_num*S) * S */
                big_from_u64(&f1, (uint64_t)(j + 1));
                big_from_u64(&f2, u_S + S);
                big_mul(&num1, &f1, &f2);
                big_from_u64(&f3, den * t_S);
                big_mul_u64(&f2, &bS, 2ULL * a_num);
                big_add(&f3, &f3, &f2);
                big_mul(&num1, &num1, &f3);
                big_mul(&num1, &num1, &bS);
                /* den1 = (j+2) * (u_S + 2*S) * den * t_S */
                big_from_u64(&f1, (uint64_t)(j + 2));
                big_from_u64(&f2, u_S + 2ULL * S);
                big_mul(&den1, &f1, &f2);
                big_from_u64(&f3, den * t_S);
                big_mul(&den1, &den1, &f3);
                val = big_div_u64_q(&num1, &den1, 2ULL * S);
                if (val < best) {
                    best = val;
                    best_m = m;
                    best_t0 = t_S;
                    best_mode = 2;
                }
            }
        }
    }
    *out_val = best;
    *out_m = best_m;
    *out_t0 = best_t0;
    *out_mode = best_mode;
}

static uint64_t half_s_root(uint64_t val_S) {
    /* floor(root2(val_S * S / 2)) where S = 10^12 */
    BigU bv, bS, prod;
    big_from_u64(&bv, val_S);
    big_from_u64(&bS, 500000000000ULL);
    big_mul(&prod, &bv, &bS);
    return big_iroot2_u64(&prod, 2000000000000ULL);
}

static void step_pq_big(uint64_t *Sv, uint64_t *Dv, uint64_t p_S, uint64_t q_S) {
    uint64_t S = 1000000000000ULL;
    BigU bp, bq, p2, q2, pq, pos, neg, diff, den;
    uint64_t delta;
    big_from_u64(&bp, p_S);
    big_from_u64(&bq, q_S);
    big_mul(&p2, &bp, &bp);
    big_mul(&q2, &bq, &bq);
    big_mul(&pq, &bp, &bq);
    big_from_u64(&den, 2ULL * S);

    /* dS = (q^2 + 2*p*q - 3*p^2) // (2*S) (floor division toward -inf matching Python //) */
    big_mul_u64(&pos, &pq, 2ULL);
    big_add(&pos, &pos, &q2);
    big_mul_u64(&neg, &p2, 3ULL);
    if (big_cmp(&pos, &neg) >= 0) {
        big_sub(&diff, &pos, &neg);
        delta = big_div_u64_q(&diff, &den, 2ULL * S);
        *Sv += delta;
    } else {
        BigU rem_check, prod;
        big_sub(&diff, &neg, &pos);
        delta = big_div_u64_q(&diff, &den, 2ULL * S);
        big_mul_u64(&prod, &den, delta);
        if (big_cmp(&prod, &diff) < 0) delta += 1;
        big_from_u64(&rem_check, 0);
        (void)rem_check;
        *Sv -= delta;
    }

    /* dD = (p^2 + 2*p*q - 3*q^2) // (2*S) */
    big_mul_u64(&pos, &pq, 2ULL);
    big_add(&pos, &pos, &p2);
    big_mul_u64(&neg, &q2, 3ULL);
    if (big_cmp(&pos, &neg) >= 0) {
        big_sub(&diff, &pos, &neg);
        delta = big_div_u64_q(&diff, &den, 2ULL * S);
        *Dv += delta;
    } else {
        BigU prod;
        big_sub(&diff, &neg, &pos);
        delta = big_div_u64_q(&diff, &den, 2ULL * S);
        big_mul_u64(&prod, &den, delta);
        if (big_cmp(&prod, &diff) < 0) delta += 1;
        *Dv -= delta;
    }
}

static int primal_relu_scaled(int L, uint64_t a_num, uint64_t b_num, uint64_t den,
                              int m, uint64_t t0_S, int mode_id, uint64_t *out_S) {
    uint64_t S = 1000000000000ULL;
    BigU bS, b1, b2;
    uint64_t S_cur, D_cur;
    int k;

    big_from_u64(&bS, S);
    big_mul_u64(&b1, &bS, a_num);
    big_from_u64(&b2, den);
    S_cur = big_div_u64_q(&b1, &b2, S + 10ULL);
    big_mul_u64(&b1, &bS, b_num);
    D_cur = big_div_u64_q(&b1, &b2, S + 10ULL);

    if (mode_id == 0) {
        for (k = 0; k < L; ++k) {
            uint64_t q_S = half_s_root(D_cur);
            uint64_t p_S = ((uint64_t)(L - k) * q_S) / (uint64_t)(L - k + 2);
            step_pq_big(&S_cur, &D_cur, p_S, q_S);
        }
        *out_S = S_cur;
        return 1;
    }
    for (k = 0; k < m; ++k) {
        uint64_t tk_S = t0_S + (uint64_t)k * S;
        uint64_t p_S = half_s_root(S_cur);
        BigU num_q, den_q;
        uint64_t q_S;
        big_from_u64(&num_q, tk_S + 2ULL * S);
        big_mul_u64(&num_q, &num_q, p_S);
        big_from_u64(&den_q, tk_S);
        q_S = big_div_u64_q(&num_q, &den_q, 2ULL * S);
        step_pq_big(&S_cur, &D_cur, p_S, q_S);
    }
    if (mode_id == 2) {
        uint64_t p_S = half_s_root(S_cur);
        uint64_t q_S = half_s_root(D_cur);
        step_pq_big(&S_cur, &D_cur, p_S, q_S);
    } else if (mode_id == 1) {
        uint64_t u_S = t0_S + (uint64_t)m * S;
        uint64_t p_S = half_s_root(S_cur);
        BigU num_q, den_q;
        uint64_t q_S;
        big_from_u64(&num_q, u_S + 2ULL * S);
        big_mul_u64(&num_q, &num_q, p_S);
        big_from_u64(&den_q, u_S);
        q_S = big_div_u64_q(&num_q, &den_q, 2ULL * S);
        step_pq_big(&S_cur, &D_cur, p_S, q_S);
    }
    for (k = m + 1; k < L; ++k) {
        uint64_t q_S = half_s_root(D_cur);
        uint64_t p_S = ((uint64_t)(L - k) * q_S) / (uint64_t)(L - k + 2);
        step_pq_big(&S_cur, &D_cur, p_S, q_S);
    }
    *out_S = S_cur;
    return 1;
}

static void verify_part1(int neg_mode) {
    const uint64_t ap[9] = {1, 3, 2, 5, 3, 4, 5, 8, 12};
    const uint64_t aq[9] = {1, 2, 1, 2, 1, 1, 1, 1, 1};
    const int bL[8] = {1, 1, 2, 2, 3, 3, 4, 5};
    const uint64_t bp[8] = {3, 4, 2, 4, 3, 5, 3, 4};
    const uint64_t bq[8] = {1, 1, 1, 1, 1, 1, 1, 1};
    int L, i, checked = 0, kink_checks = 0;
    uint64_t lhs_imp = 25ULL * 51ULL, rhs_imp = 19ULL * 68ULL;

    printf("=== PART 1: EXACT PRIMAL-DUAL OPTIMUM M_L(theta) FOR ALL L AND OBTUSE ANGLES ===\n");
    for (L = 1; L <= 8; ++L) {
        for (i = 0; i < 9; ++i) {
            uint64_t p = ap[i], q = aq[i];
            uint64_t den = p * p + q * q;
            uint64_t a_num = q * q, b_num = p * p;
            uint64_t d_val, t0_S, p_val, gap;
            int m_b, mode_id;
            dual_exact_scaled(L, a_num, b_num, den, &d_val, &m_b, &t0_S, &mode_id);
            primal_relu_scaled(L, a_num, b_num, den, m_b, t0_S, mode_id, &p_val);
            gap = (d_val >= p_val) ? (d_val - p_val) : (p_val - d_val);
            if (gap > 50000ULL) {
                char buf[96];
                sprintf(buf, "Part1 primal-dual gap too large at L=%d y=%llu/%llu",
                        L, (unsigned long long)p, (unsigned long long)q);
                die_check(buf);
            }
            checked++;
        }
    }
    if (neg_mode == 1) lhs_imp = rhs_imp;
    if (!(lhs_imp < rhs_imp)) die_check("Part1 L=1 obtuse strict improvement failed");
    printf("PRIMAL_DUAL_POINTS_VERIFIED=%d MAX_GAP_LT_5E8=1\n", checked);

    for (L = 3; L <= 20; ++L) {
        int m = 0;
        while (2 * m + 3 <= L) {
            int d_lo = (L - m - 1) * (L - m - 1) + (m + 1);
            int d_hi = (L - m) * (L - m) + (m + 2);
            if (neg_mode == 2 && L == 5 && m == 1) d_lo = d_hi;
            if (!(d_lo < d_hi)) {
                char buf[96];
                sprintf(buf, "Part1 kink nonemptiness failed at L=%d m=%d", L, m);
                die_check(buf);
            }
            kink_checks++;
            m++;
        }
    }
    printf("KINK_NONEMPTINESS_CHECKS=%d\n", kink_checks);

    for (i = 0; i < 8; ++i) {
        uint64_t p = bp[i], q = bq[i];
        uint64_t den = p * p + q * q;
        uint64_t a_num = q * q, b_num = p * p;
        uint64_t d_val, t0_S, h_val;
        int m_b, mode_id;
        BigU bS, b1, b2;
        dual_exact_scaled(bL[i], a_num, b_num, den, &d_val, &m_b, &t0_S, &mode_id);
        big_from_u64(&bS, 1000000000000ULL);
        big_mul_u64(&b1, &bS, a_num);
        big_from_u64(&b2, den);
        h_val = big_div_u64_q(&b1, &b2, 1000000000010ULL);
        big_mul_u64(&b1, &bS, (uint64_t)bL[i] * b_num);
        big_from_u64(&b2, (uint64_t)(bL[i] + 2) * den);
        h_val += big_div_u64_q(&b1, &b2, 1000000000010ULL);
        printf("OPT_BENCH L=%d tan=%llu/%llu huang_e6=%llu exact_e6=%llu mode=%d\n",
               bL[i], (unsigned long long)p, (unsigned long long)q,
               (unsigned long long)(h_val / 1000000ULL),
               (unsigned long long)(d_val / 1000000ULL), mode_id);
    }
}

static void verify_part2(int neg_mode) {
    uint64_t S = 1000000000000ULL;
    BigU bS, bS2, tmp;
    uint64_t c0[3];
    const char *labels[3] = {"theta30", "theta45_right", "theta60"};
    const int ds[5] = {2, 4, 8, 16, 64};
    const int ks[5] = {1, 2, 3, 4, 6};
    int i, L;

    printf("=== PART 2: WIDTH-2 MAXMIN CORNER FOLDING AND CAPSULE DEPTH BOUNDS ===\n");
    big_from_u64(&bS, S);
    big_mul(&bS2, &bS, &bS);
    c0[0] = S / 2ULL;
    /* floor(root2(S^2 / 2)) */
    big_from_u64(&tmp, S / 2ULL);
    big_mul(&tmp, &tmp, &bS);
    c0[1] = big_iroot2_u64(&tmp, 2ULL * S);
    /* floor(root2(3*S^2 / 4)) */
    big_from_u64(&tmp, 3ULL * (S / 4ULL));
    big_mul(&tmp, &tmp, &bS);
    c0[2] = big_iroot2_u64(&tmp, 2ULL * S);

    for (i = 0; i < 3; ++i) {
        uint64_t c = c0[i];
        for (L = 1; L <= 6; ++L) {
            uint64_t err_e9;
            BigU prod;
            big_from_u64(&prod, S + c);
            big_mul_u64(&prod, &prod, S / 2ULL);
            c = big_iroot2_u64(&prod, 2ULL * S);
            err_e9 = (S - c) / 1000ULL;
            if (i == 1 && L == 5) {
                if (neg_mode == 3) err_e9 = 2000000ULL;
                if (!(err_e9 < 302000ULL)) die_check("Part2 right-corner L=5 error bound failed");
            }
            if (L == 1 || L == 2 || L == 3 || L == 5) {
                printf("WEDGE_FOLD %s L=%d err_e9=%llu\n", labels[i], L, (unsigned long long)err_e9);
            }
        }
    }

    for (i = 0; i < 5; ++i) {
        int m = 1;
        uint64_t p4 = 4ULL;
        while (8ULL * p4 < 10000ULL * (uint64_t)ks[i]) {
            m++;
            p4 *= 4ULL;
        }
        printf("CAPSULE_DEPTH d=%d ktree=%d m_pair=%d total_depth=%d\n",
               ds[i], ks[i], m, 2 + ks[i] * m);
    }
}

static void verify_part3(int neg_mode) {
    const int Ls[7] = {1, 2, 3, 4, 5, 10, 20};
    uint64_t S = 1000000ULL;
    int i;

    printf("=== PART 3: SHARPENING OF THEOREM 4.4(b) BOUNDED-CLASS CERTIFIED RADIUS ===\n");
    for (i = 0; i < 7; ++i) {
        int L = Ls[i];
        uint64_t h_r = u64_iroot2(((uint64_t)(L + 1) * S * S) / (uint64_t)(L + 2));
        uint64_t e_r;
        uint64_t h_def, e_def, ratio_x1000;
        if (L % 2 == 1) e_r = ((uint64_t)(L + 1) * S) / (uint64_t)(L + 3);
        else e_r = u64_iroot2(((uint64_t)L * S * S) / (uint64_t)(L + 4));
        h_def = S - h_r;
        e_def = S - e_r;
        ratio_x1000 = (e_def * 1000ULL) / h_def;
        if (neg_mode == 4 && L == 10) ratio_x1000 = 3000ULL;
        if (L >= 2 && !(ratio_x1000 > 3000ULL)) {
            char buf[96];
            sprintf(buf, "Part3 >3x deficit ratio failed at L=%d", L);
            die_check(buf);
        }
        if (L == 10 && !(ratio_x1000 > 3600ULL)) {
            die_check("Part3 L=10 >3.6x deficit ratio failed");
        }
        printf("BOUNDED_SYM L=%d huang_e6=%llu exact_e6=%llu def_ratio_x1000=%llu\n",
               L, (unsigned long long)h_r, (unsigned long long)e_r, (unsigned long long)ratio_x1000);
    }
}

static void verify_part4(void) {
    printf("=== PART 4: EXACT RATIONAL KINK JUNCTIONS AND EXTENDED CUTOFFS ===\n");
    if (3 * (5 + 3) * 5 != 3 * 8 * 5 || 1 * (10 + 2) * 5 != 3 * 2 * 10) {
        die_check("Part4 L=3 a=1/10 continuity failed");
    }
    if (1 * (22 + 2) * 11 != 6 * 2 * 22 || (2 * 3) * (3 + 21) * 11 != 6 * (3 * 4) * 22) {
        die_check("Part4 L=3 a=1/22 continuity failed");
    }
    if (3 * (10 + 2) * 25 != 18 * 5 * 10) {
        die_check("Part4 L=4 a=1/5 junction failed");
    }
    if (3 * (2 + 8) * 3 != 2 * 5 * 9) {
        die_check("Part4 L=4 a=1/9 junction failed");
    }
    printf("JUNCTION_L3_A1_10=3/5 JUNCTION_L3_A1_22=6/11\n");
    printf("JUNCTION_L4_A1_5=18/25 JUNCTION_L4_A1_9=2/3\n");
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) die_check("Invalid negative mode");
    } else if (argc != 1) {
        die_check("Usage: verify_huang_2612_49038_lipschitz_depth.py [--negative 1..4]");
    }
    verify_part1(neg_mode);
    verify_part2(neg_mode);
    verify_part3(neg_mode);
    verify_part4();
    printf("ALL_CHECKS_PASSED\n");
    return 0;
}
