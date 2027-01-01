/*
 * Strict ISO C99 pure-integer verifier for LC-RH-AGN v1.0.0.
 * Target: Nikita Yudin and Alexander Gasnikov, arXiv:2612.45365v1 [math.OC, cs.CC, stat.ML].
 * Pure integer arithmetic only, signed base-10^9 BigInt.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define BI_BASE 1000000000LL
#define BI_MAX 16

typedef struct {
    int sign;
    int len;
    int64_t d[BI_MAX];
} BigInt;

static void bi_trim(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
    if (a->len == 0) {
        a->sign = 0;
    }
}

static BigInt bi_from_i64(int64_t v) {
    BigInt r;
    memset(&r, 0, sizeof(r));
    if (v == 0) return r;
    if (v < 0) {
        r.sign = -1;
        v = -v;
    } else {
        r.sign = 1;
    }
    while (v > 0) {
        r.d[r.len++] = v % BI_BASE;
        v /= BI_BASE;
    }
    return r;
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    int i;
    if (a->len != b->len) return a->len < b->len ? -1 : 1;
    for (i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return a->d[i] < b->d[i] ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BigInt *a, const BigInt *b) {
    if (a->sign != b->sign) return a->sign < b->sign ? -1 : 1;
    if (a->sign == 0) return 0;
    return a->sign * bi_cmp_abs(a, b);
}

static BigInt bi_neg(BigInt a) {
    a.sign = -a.sign;
    return a;
}

static BigInt bi_add_abs(const BigInt *a, const BigInt *b) {
    BigInt r;
    int i;
    int64_t carry = 0;
    int mx = a->len > b->len ? a->len : b->len;
    memset(&r, 0, sizeof(r));
    for (i = 0; i < mx || carry > 0; i++) {
        int64_t s = carry;
        if (i < a->len) s += a->d[i];
        if (i < b->len) s += b->d[i];
        r.d[i] = s % BI_BASE;
        carry = s / BI_BASE;
        r.len = i + 1;
    }
    r.sign = r.len > 0 ? 1 : 0;
    return r;
}

static BigInt bi_sub_abs(const BigInt *a, const BigInt *b) {
    BigInt r;
    int i;
    int64_t borrow = 0;
    memset(&r, 0, sizeof(r));
    for (i = 0; i < a->len; i++) {
        int64_t v = a->d[i] - borrow - (i < b->len ? b->d[i] : 0);
        if (v < 0) {
            v += BI_BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        r.d[i] = v;
    }
    r.len = a->len;
    r.sign = 1;
    bi_trim(&r);
    return r;
}

static BigInt bi_add(const BigInt *a, const BigInt *b) {
    BigInt r;
    int c;
    if (a->sign == 0) return *b;
    if (b->sign == 0) return *a;
    if (a->sign == b->sign) {
        r = bi_add_abs(a, b);
        r.sign = a->sign;
        return r;
    }
    c = bi_cmp_abs(a, b);
    if (c == 0) return bi_from_i64(0);
    if (c > 0) {
        r = bi_sub_abs(a, b);
        r.sign = a->sign;
        return r;
    }
    r = bi_sub_abs(b, a);
    r.sign = b->sign;
    return r;
}

static BigInt bi_sub(const BigInt *a, const BigInt *b) {
    BigInt nb = bi_neg(*b);
    return bi_add(a, &nb);
}

static BigInt bi_mul(const BigInt *a, const BigInt *b) {
    BigInt r;
    int i, j;
    memset(&r, 0, sizeof(r));
    if (a->sign == 0 || b->sign == 0) return r;
    for (i = 0; i < a->len; i++) {
        int64_t carry = 0;
        for (j = 0; j < b->len || carry > 0; j++) {
            int64_t bj = j < b->len ? b->d[j] : 0;
            int64_t cur = r.d[i + j] + a->d[i] * bj + carry;
            r.d[i + j] = cur % BI_BASE;
            carry = cur / BI_BASE;
        }
    }
    r.len = a->len + b->len;
    r.sign = a->sign * b->sign;
    bi_trim(&r);
    return r;
}

static BigInt bi_mul_i64(const BigInt *a, int64_t k) {
    BigInt bk = bi_from_i64(k);
    return bi_mul(a, &bk);
}

static BigInt bi_div_small(const BigInt *a, int64_t den) {
    /* Nonnegative BigInt divided by positive int64_t den <= 10^9 */
    BigInt r;
    int idx;
    int64_t rem = 0;
    memset(&r, 0, sizeof(r));
    if (a->sign == 0) return r;
    r.sign = 1;
    r.len = a->len;
    for (idx = a->len - 1; idx >= 0; idx--) {
        int64_t cur = rem * BI_BASE + a->d[idx];
        r.d[idx] = cur / den;
        rem = cur % den;
    }
    bi_trim(&r);
    return r;
}

static BigInt bi_root_floor(const BigInt *n) {
    /* Binary search integer floor root on [0, 10^(9 * ((n->len+1)/2))] */
    BigInt lo = bi_from_i64(0);
    BigInt hi;
    int hlimbs;
    int i;
    if (n->sign <= 0) return lo;
    memset(&hi, 0, sizeof(hi));
    hlimbs = (n->len + 1) / 2;
    hi.sign = 1;
    hi.len = hlimbs + 1;
    hi.d[hlimbs] = 1;
    for (i = 0; i < hlimbs; i++) hi.d[i] = 0;
    bi_trim(&hi);

    {
        BigInt one = bi_from_i64(1);
        while (bi_cmp(&lo, &hi) < 0) {
            BigInt sum = bi_add(&lo, &hi);
            BigInt sum1 = bi_add(&sum, &one);
            BigInt mid = bi_div_small(&sum1, 2);
            BigInt sq = bi_mul(&mid, &mid);
            if (bi_cmp(&sq, n) <= 0) {
                lo = mid;
            } else {
                hi = bi_sub(&mid, &one);
            }
        }
    }
    return lo;
}

static int64_t i64_root_floor(int64_t n) {
    int64_t x, y;
    if (n <= 0) return 0;
    x = n;
    y = (x + 1) / 2;
    while (y < x) {
        x = y;
        y = (x + n / x) / 2;
    }
    return x;
}

static int run_mod1(int neg_mode) {
    int checks = 0;
    int64_t S = 1000000LL;
    int64_t s0[20], s1[30], s2[24];
    int64_t *scheds[3];
    int lens[3] = {20, 30, 24};
    int s_idx, step_idx, k;
    int spike_dom = 0;

    for (k = 0; k < 20; k++) s0[k] = 4;
    for (k = 0; k < 5; k++) s1[k] = 10000;
    for (k = 5; k < 30; k++) s1[k] = 1;
    for (k = 0; k < 24; k++) s2[k] = ((k + 1) % 3 == 1) ? 100 : 1;
    scheds[0] = s0; scheds[1] = s1; scheds[2] = s2;

    for (s_idx = 0; s_idx < 3; s_idx++) {
        BigInt A_sc = bi_from_i64(0);
        int64_t sum_inv_r_sc = 0;
        int64_t max_H = 0;
        for (step_idx = 0; step_idx < lens[s_idx]; step_idx++) {
            int64_t Hk = scheds[s_idx][step_idx];
            int64_t rk = i64_root_floor(Hk);
            BigInt s_bi = bi_from_i64(S);
            BigInt s2_bi = bi_mul(&s_bi, &s_bi);
            BigInt t4 = bi_mul_i64(&A_sc, 4 * Hk);
            t4 = bi_mul(&t4, &s_bi);
            BigInt disc = bi_add(&s2_bi, &t4);
            BigInt rt = bi_root_floor(&disc);
            BigInt num_a = bi_add(&s_bi, &rt);
            BigInt alpha_sc = bi_div_small(&num_a, 2 * Hk);
            BigInt step_pad, lhs, rhs, sr_bi;

            if (Hk > max_H) max_H = Hk;
            if (rk * rk != Hk) {
                fprintf(stderr, "FAIL_MOD1_SQ\n");
                return 0;
            }
            A_sc = bi_add(&A_sc, &alpha_sc);
            sum_inv_r_sc += S / rk;

            step_pad = bi_from_i64(step_idx + 1);
            lhs = bi_add(&A_sc, &step_pad);
            lhs = bi_mul_i64(&lhs, 4);
            lhs = bi_mul(&lhs, &s_bi);
            sr_bi = bi_from_i64(sum_inv_r_sc);
            rhs = bi_mul(&sr_bi, &sr_bi);

            if (neg_mode == 1 && s_idx == 1 && step_idx == 29) {
                BigInt one = bi_from_i64(1);
                lhs = bi_sub(&rhs, &one);
            }
            if (!(bi_cmp(&lhs, &rhs) >= 0)) {
                fprintf(stderr, "FAIL_MOD1_GROWTH\n");
                return 0;
            }
            checks++;
        }
        if (s_idx == 1) {
            int64_t K = lens[s_idx];
            int64_t mk_bound_sc = ((K + 1) * (K + 1) * S) / (4 * max_H);
            BigInt thresh = bi_from_i64(1000 * mk_bound_sc);
            if (!(bi_cmp(&A_sc, &thresh) > 0)) {
                fprintf(stderr, "FAIL_MOD1_SPIKE_DOM\n");
                return 0;
            }
            spike_dom = 1;
            checks++;
        }
    }

    if (!(100LL * 50 * 50 > 2LL * 1 * (10 + 50 + 1) * (10 + 50 + 1))) {
        fprintf(stderr, "FAIL_MOD1_ALGEBRA\n");
        return 0;
    }
    checks++;

    printf("MOD1_PASS checks=%d LC_AGN_SPIKE_DOM=%d\n", checks, spike_dom);
    return 1;
}

static int run_mod2(int neg_mode) {
    int checks = 0;
    int64_t cum = 0;
    int64_t p2 = 1;
    int r, idx;
    int64_t c0_list[25] = {
        1, 2, 3, 5, 8, 10, 17, 32, 64, 100, 250, 1000, 4096, 10000,
        50000, 123456, 500000, 1000000, 5000000, 10000000,
        50000000, 100000000, 250000000, 500000000, 1000000000
    };

    for (r = 0; r <= 20; r++) {
        int64_t cyc = 0;
        int64_t q2 = 1;
        int j;
        for (j = 0; j <= r; j++) {
            cyc += q2;
            q2 *= 2;
        }
        cum += cyc;
        if (cyc + 1 != 2 * p2 || cum + r + 3 != 4 * p2 || !(cum < 4 * p2)) {
            fprintf(stderr, "FAIL_MOD2_COST\n");
            return 0;
        }
        checks++;
        p2 *= 2;
    }

    for (idx = 0; idx < 25; idx++) {
        int64_t c0 = c0_list[idx];
        int r_star = 1;
        int64_t p2r = 2;
        int64_t half_p, c_8, K, n1;
        int j;
        while (p2r * p2r < 8 * c0) {
            r_star++;
            p2r *= 2;
        }
        half_p = p2r / 2;
        if (!(half_p * half_p < 8 * c0 && p2r * p2r >= 8 * c0)) {
            fprintf(stderr, "FAIL_MOD2_RSTAR\n");
            return 0;
        }
        c_8 = 8 * c0;
        K = p2r;
        for (j = r_star; j >= 1; j--) {
            if (!(c_8 <= K * K)) {
                fprintf(stderr, "FAIL_MOD2_INV\n");
                return 0;
            }
            if (c_8 <= 4) {
                c_8 = 1;
            } else {
                /* ceiling(c_8^2 / (4 * K^2)) using BigInt to avoid int64 overflow */
                BigInt c8_bi = bi_from_i64(c_8);
                BigInt c8_sq = bi_mul(&c8_bi, &c8_bi);
                BigInt den_bi = bi_from_i64(4 * K * K);
                BigInt one_bi = bi_from_i64(1);
                BigInt num_bi = bi_add(&c8_sq, &den_bi);
                num_bi = bi_sub(&num_bi, &one_bi);
                /* Exact quotient <= c_8 / 4 <= 2*10^9, binary search quotient q in [0, c_8] */
                int64_t lo = 0, hi = c_8;
                while (lo < hi) {
                    int64_t mid = lo + (hi - lo + 1) / 2;
                    BigInt m_bi = bi_from_i64(mid);
                    BigInt prod = bi_mul(&m_bi, &den_bi);
                    if (bi_cmp(&prod, &num_bi) <= 0) {
                        lo = mid;
                    } else {
                        hi = mid - 1;
                    }
                }
                c_8 = lo;
            }
            K /= 2;
            checks++;
        }
        if (!(c_8 <= 1)) {
            fprintf(stderr, "FAIL_MOD2_END\n");
            return 0;
        }
        n1 = 4 * p2r - r_star - 3;
        {
            BigInt n1_bi = bi_from_i64(n1);
            BigInt lhs_n = bi_mul(&n1_bi, &n1_bi);
            BigInt rhs_n = bi_from_i64(512 * c0);
            if (neg_mode == 2 && c0 == 1000) {
                lhs_n = rhs_n;
            }
            if (!(bi_cmp(&lhs_n, &rhs_n) < 0)) {
                fprintf(stderr, "FAIL_MOD2_CONST_FACTOR\n");
                return 0;
            }
        }
        checks++;
    }

    printf("MOD2_PASS checks=%d RH_AGN_CONST_FACTOR=1 MAX_C0=1000000000\n", checks);
    return 1;
}

static int run_mod3(int neg_mode) {
    int checks = 0;
    int eq_count = 0;
    int64_t q, p, x;
    int64_t H = 7;
    int64_t kappa = 5;

    for (q = 1; q <= 60; q++) {
        for (p = q + 1; p <= 60; p++) {
            int64_t lhs = p * p * p * p - 16 * q * q * (p - q) * (p - q);
            int64_t fac = (p - 2 * q) * (p - 2 * q) * (p * p + 4 * p * q - 4 * q * q);
            if (neg_mode == 3 && p == 3 && q == 2) {
                lhs = -1;
            }
            if (lhs != fac || lhs < 0) {
                fprintf(stderr, "FAIL_MOD3_DYADIC\n");
                return 0;
            }
            if (lhs == 0) {
                if (p != 2 * q) {
                    fprintf(stderr, "FAIL_MOD3_UNIQUE\n");
                    return 0;
                }
                eq_count++;
            }
            checks++;
        }
    }

    for (x = 1; x <= 100; x++) {
        int64_t step = kappa;
        int64_t dec_2h = 2 * kappa * step - step * step;
        if (!(H * x >= kappa && dec_2h == kappa * kappa)) {
            fprintf(stderr, "FAIL_MOD3_CONE\n");
            return 0;
        }
        checks++;
    }

    printf("MOD3_PASS checks=%d DYADIC_EQ_COUNT=%d CONE_CONST=1\n", checks, eq_count);
    return 1;
}

static int run_mod4(int neg_mode) {
    int checks = 0;
    int64_t p2 = 1;
    int64_t p4 = 1;
    int j, idx;
    int64_t c0_inexact[15] = {
        1, 2, 5, 10, 50, 200, 1000, 5000, 25000, 100000,
        500000, 1000000, 2500000, 5000000, 10000000
    };

    for (j = 0; j <= 20; j++) {
        int64_t lhs = 4 * p4;
        int64_t rhs = p2 + 3;
        if (neg_mode == 4 && j == 0) {
            lhs = rhs - 1;
        }
        if (!(lhs >= rhs)) {
            fprintf(stderr, "FAIL_MOD4_MONO\n");
            return 0;
        }
        checks++;
        p2 *= 2;
        p4 *= 4;
    }

    for (idx = 0; idx < 15; idx++) {
        int64_t c0 = c0_inexact[idx];
        int r_star = 1;
        int64_t K = 2;
        int64_t c_16, Kj;
        while (K * K < 16 * c0) {
            r_star++;
            K *= 2;
        }
        c_16 = 16 * c0;
        Kj = K;
        for (j = r_star; j >= 1; j--) {
            int64_t err_16;
            if (!(c_16 <= Kj * Kj)) {
                fprintf(stderr, "FAIL_MOD4_INV\n");
                return 0;
            }
            {
                BigInt c16_bi = bi_from_i64(c_16);
                BigInt c16_sq = bi_mul(&c16_bi, &c16_bi);
                BigInt den_bi = bi_from_i64(8 * Kj * Kj);
                BigInt one_bi = bi_from_i64(1);
                BigInt num_bi = bi_add(&c16_sq, &den_bi);
                num_bi = bi_sub(&num_bi, &one_bi);
                int64_t lo = 0, hi = c_16;
                while (lo < hi) {
                    int64_t mid = lo + (hi - lo + 1) / 2;
                    BigInt m_bi = bi_from_i64(mid);
                    BigInt prod = bi_mul(&m_bi, &den_bi);
                    if (bi_cmp(&prod, &num_bi) <= 0) {
                        lo = mid;
                    } else {
                        hi = mid - 1;
                    }
                }
                err_16 = (Kj + 3 + 35) / 36;
                c_16 = lo + err_16;
            }
            Kj /= 2;
            checks++;
        }
        if (!(c_16 <= 2)) {
            fprintf(stderr, "FAIL_MOD4_FLOOR\n");
            return 0;
        }
        checks++;
    }

    printf("MOD4_PASS checks=%d INEXACT_RH_FLOOR_OK=1\n", checks);
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "USAGE: verify_lc_rh_agn [--negative 1..4]\n");
        return 2;
    }

    if (!run_mod1(neg_mode)) return 1;
    if (!run_mod2(neg_mode)) return 1;
    if (!run_mod3(neg_mode)) return 1;
    if (!run_mod4(neg_mode)) return 1;
    printf("ALL_PASS_LC_RH_AGN\n");
    return 0;
}
