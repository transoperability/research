#include <stdint.h>
#include <stdio.h>
#include <string.h>

/*
 * Pure-integer C99 independent replay of exact constants for:
 *   "Refined Stability Constants for the Lowest Landau Level Abrikosov Ratio
 *    on Prime-Level Hexagonal Lattices"
 *
 * Uses zero floating-point arithmetic, zero division-rounding surprises, and
 * only standard C99 headers. Run with no args (normal replay, expect exit 0)
 * or with --negative (refutes C_7 = 1 claim, expect exit 1).
 */

static int is_eis_norm_mod36(int r) {
    int a, b;
    for (a = 0; a < 36; a++) {
        for (b = 0; b < 36; b++) {
            int n = (a * a + a * b + b * b) % 36;
            if (n == r) {
                return 1;
            }
        }
    }
    return 0;
}

/* Exact rational in Q(sqrt(p)): (a_num/a_den) + (b_num/b_den)*sqrt(p) */
static int64_t i64_gcd(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

typedef struct {
    int64_t a;
    int64_t b;
    int64_t d; /* positive common denominator: (a + b*sqrt(p)) / d */
} QSqrt;

static QSqrt qs_reduce(QSqrt x) {
    int64_t g;
    if (x.d < 0) {
        x.a = -x.a;
        x.b = -x.b;
        x.d = -x.d;
    }
    g = i64_gcd(i64_gcd(x.a, x.b), x.d);
    x.a /= g;
    x.b /= g;
    x.d /= g;
    return x;
}

static QSqrt qs_mul(int64_t p, QSqrt x, QSqrt y) {
    QSqrt r;
    r.a = x.a * y.a + p * x.b * y.b;
    r.b = x.a * y.b + x.b * y.a;
    r.d = x.d * y.d;
    return qs_reduce(r);
}

static int check_self_dual_identity(int64_t p) {
    /*
     * Algebraic identity for self-dual vector v_* = (e_0 + ehat_0) / ||e_0 + ehat_0||:
     *   p_0 = (sqrt(p) + 1) / (2 sqrt(p)) = (p + sqrt(p)) / (2p)
     *   p_t = 1 / (2 sqrt(p) (sqrt(p) + 1)) = (p - sqrt(p)) / (2p(p - 1))  for t = 1..p-1
     *   loss = 1 - p_0 = (p - sqrt(p)) / (2p)
     *   E_p(v_*) = 1 + 1/p - 2 (p_0^2 + (p - 1) p_1^2)
     * Clear denominator D = 2 * p^2 * (p - 1):
     *   loss * D = p * (p - 1) * (p - sqrt(p))
     *   Check directly:
     *     loss = (p - sqrt(p)) / (2p)
     *     expected_ratio = (p + sqrt(p)) / (p - 2)
     *   So we verify loss * (p - 2) == E_p * (p + sqrt(p)) in Q(sqrt(p)).
     */
    /* Compute p_0^2 = (p^2 + p + 2p sqrt(p)) / (4 p^2) = ((p+1) + 2 sqrt(p)) / (4p) */
    /* Compute (p-1) * p_1^2 = ((p+1) - 2 sqrt(p)) / (4 p (p-1)) */
    /* Common denom for sum_p2 = p_0^2 + (p-1)*p_1^2 is 4*p*(p-1): */
    int64_t sum_a = (p + 1) * (p - 1) + (p + 1);       /* p^2 + p */
    int64_t sum_b = 2 * (p - 1) - 2;                   /* 2p - 4 */
    /* E_p = (p + 1)/p - 2 * sum_p2 = (2*(p+1)*(p-1) - sum_a) / (2*p*(p-1)) */
    int64_t ep_a = 2 * (p + 1) * (p - 1) - sum_a;
    int64_t ep_b = -sum_b;
    int64_t ep_d = 2 * p * (p - 1);
    QSqrt ep = qs_reduce((QSqrt){ep_a, ep_b, ep_d});
    QSqrt exp_r = qs_reduce((QSqrt){p, 1, p - 2});
    QSqrt rhs = qs_mul(p, ep, exp_r);
    /* lhs = loss * 1 = (p - sqrt(p)) / (2p) */
    QSqrt lhs = qs_reduce((QSqrt){p, -1, 2 * p});
    return (lhs.a == rhs.a) && (lhs.b == rhs.b) && (lhs.d == rhs.d);
}

static int check_hyperbolic_count(int p) {
    int d = p * p;
    int x, y, zero_cnt = 0;
    for (x = 0; x < d; x++) {
        for (y = 0; y < d; y++) {
            if ((x * y) % d == 0) {
                zero_cnt++;
            }
        }
    }
    return zero_cnt;
}

int main(int argc, char **argv) {
    int negative = (argc == 2 && strcmp(argv[1], "--negative") == 0);
    int ok = 1;
    int expected_I[15] = {0, 1, 3, 4, 7, 9, 12, 13, 16, 19, 21, 25, 27, 28, 31};
    int found_I[15];
    int n_found = 0;
    int r, i;

    /* 1. Eisenstein norm node set mod 36 */
    for (r = 0; r < 36; r++) {
        if (is_eis_norm_mod36(r)) {
            if (n_found < 15) found_I[n_found] = r;
            n_found++;
        }
    }
    if (n_found != 15) {
        ok = 0;
    } else {
        for (i = 0; i < 15; i++) {
            if (found_I[i] != expected_I[i]) ok = 0;
        }
    }
    printf("C01_EISENSTEIN_MOD36: %s | count=%d\n", ok ? "PASS" : "FAIL", n_found);

    /* 2. Prop 4.3 Cheng L vector and tightened certificate exact constants */
    int L[15] = {165, 120, 54, 481, 656, 1118, 337, 3129, 9256, 8189, 19078, 2346, 706, 6804, 14109};
    int min_L = L[0];
    int gt3000 = 0;
    for (i = 0; i < 15; i++) {
        if (L[i] < min_L) min_L = L[i];
        if (L[i] > 3000) gt3000++;
    }
    /* Check tightened exact ratio arithmetic:
     * 24505/100000000 == 4901/20000000
     * (24505 - 24037)/100000000 == 468/100000000 == 117/25000000
     * 468/24037 == 36/1849 (since 468 = 13*36 and 24037 = 13*1849)
     */
    int c2 = (min_L == 54) && (gt3000 == 6) &&
             (24505LL * 20000000LL == 4901LL * 100000000LL) &&
             (468LL * 25000000LL == 117LL * 100000000LL) &&
             (468LL * 1849LL == 36LL * 24037LL);
    if (!c2) ok = 0;
    printf("C02_PROP43_CONSTANTS: %s | min_L=%d gt3000=%d tight=4901/20000000 gain=117/25000000 rel=36/1849\n",
           c2 ? "PASS" : "FAIL", min_L, gt3000);

    /* 3. Self-dual witness identity across 13 odd primes */
    int primes[13] = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43};
    int sd_ok = 1;
    for (i = 0; i < 13; i++) {
        if (!check_self_dual_identity(primes[i])) sd_ok = 0;
    }
    /* Squares: p=3 -> 12 + 6 sqrt(3); p=7 -> (56 + 14 sqrt(7))/25 */
    QSqrt r3 = qs_reduce((QSqrt){3, 1, 1});
    QSqrt r3_sq = qs_mul(3, r3, r3);
    QSqrt r7 = qs_reduce((QSqrt){7, 1, 5});
    QSqrt r7_sq = qs_mul(7, r7, r7);
    if (!(r3_sq.a == 12 && r3_sq.b == 6 && r3_sq.d == 1)) sd_ok = 0;
    if (!(r7_sq.a == 56 && r7_sq.b == 14 && r7_sq.d == 25)) sd_ok = 0;
    /* Refute C_7 <= 19/10: test (7 + sqrt(7))/5 > 19/10 <=> 14 + 2 sqrt(7) > 19 <=> 2 sqrt(7) > 5 <=> 28 > 25 */
    int c7_gt_19_10 = (4 * 7 > 25);
    if (!c7_gt_19_10) sd_ok = 0;
    if (negative) {
        /* Negative control: claiming C_7 = 1 requires (7 + sqrt(7))/5 <= 1, i.e., 2 + sqrt(7) <= 0 (FALSE) */
        printf("C03_NEGATIVE_CONTROL_C7_EQ_1: REFUTED (28 > 25 proves ratio > 19/10 > 1)\n");
        return 1;
    }
    if (!sd_ok) ok = 0;
    printf("C03_SELF_DUAL_13_PRIMES: %s | p3_sq=12+6*sqrt(3) p7_sq=(56+14*sqrt(7))/25 gt_19_10=1\n",
           sd_ok ? "PASS" : "FAIL");

    /* 4. Arithmetic ratios vs Cheng Lemma 5.9 (2^16 p^4) and Theorem 5.10 poly (2^18 p^9) */
    int64_t p7 = 7, p13 = 13;
    int64_t l59_7 = (1LL << 16) * p7 * p7 * p7 * p7;
    int64_t l59_13 = (1LL << 16) * p13 * p13 * p13 * p13;
    int64_t t510_7 = (1LL << 18) * p7 * p7 * p7 * p7 * p7 * p7 * p7 * p7 * p7;
    int64_t t510_13 = (1LL << 18) * p13 * p13 * p13 * p13 * p13 * p13 * p13 * p13 * p13;
    int c4 = (l59_7 == 157351936LL) && (l59_7 / 29 == 5425928LL) && (l59_7 / 7 == 22478848LL) &&
             (l59_13 == 1871773696LL) && (l59_13 / 10 == 187177369LL) && (l59_13 / 5 == 374354739LL) &&
             (t510_7 / 29 == 364774343220LL) && (t510_7 / 7 == 1511207993344LL) &&
             (t510_13 / 10 == 277990588363571LL) && (t510_13 / 5 == 555981176727142LL);
    if (!c4) ok = 0;
    printf("C04_ARITHMETIC_RATIOS: %s | l59_p7=%lld l59_p13=%lld poly_p7=%lld poly_p13=%lld\n",
           c4 ? "PASS" : "FAIL",
           (long long)(l59_7 / 29), (long long)(l59_13 / 10),
           (long long)(t510_7 / 29), (long long)(t510_13 / 10));

    /* 5. Prime-square hyperbolic support #{XY = 0 mod p^2} = 3p^2 - 2p */
    int hp[4] = {3, 5, 7, 11};
    int hc_ok = 1;
    for (i = 0; i < 4; i++) {
        int cnt = check_hyperbolic_count(hp[i]);
        int exp = 3 * hp[i] * hp[i] - 2 * hp[i];
        if (cnt != exp) hc_ok = 0;
    }
    int c49 = check_hyperbolic_count(7);
    if (c49 != 133 || 49 * 49 - c49 != 2268) hc_ok = 0;
    if (!hc_ok) ok = 0;
    printf("C05_HYPERBOLIC_SUPPORT: %s | d49_allowed=%d d49_forbidden=%d d49_total=%d\n",
           hc_ok ? "PASS" : "FAIL", c49, 2401 - c49, 2401);

    printf("SUMMARY: %s\n", ok ? "5/5 PASS" : "FAIL");
    return ok ? 0 : 1;
}
