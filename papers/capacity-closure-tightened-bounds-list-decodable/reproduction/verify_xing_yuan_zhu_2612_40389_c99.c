#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int64_t gcd_i64(int64_t a, int64_t b) {
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int64_t lcm_i64(int64_t a, int64_t b) {
    return (a / gcd_i64(a, b)) * b;
}

static int64_t binom_i64(int64_t n, int64_t k) {
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    int64_t res = 1;
    for (int64_t i = 1; i <= k; i++) {
        res = (res * (n - k + i)) / i;
    }
    return res;
}

static int64_t ipow_i64(int64_t base, int pw) {
    int64_t res = 1;
    int64_t b = base;
    int e = pw;
    while (e > 0) {
        if (e % 2 == 1) res *= b;
        b *= b;
        e /= 2;
    }
    return res;
}

static int64_t ipow_mod(int64_t base, int64_t pw, int64_t mod) {
    int64_t res = 1 % mod;
    int64_t b = base % mod;
    int64_t e = pw;
    while (e > 0) {
        if (e % 2 == 1) res = (res * b) % mod;
        b = (b * b) % mod;
        e /= 2;
    }
    return res;
}

static int64_t mult_order(int64_t p, int64_t q_prime) {
    int64_t phi = q_prime - 1;
    int64_t ord_v = phi;
    int64_t d = 2;
    int64_t tmp = phi;
    while (d * d <= tmp) {
        while (tmp % d == 0) {
            if (ipow_mod(p, ord_v / d, q_prime) == 1) ord_v /= d;
            tmp /= d;
        }
        d++;
    }
    if (tmp > 1) {
        if (ipow_mod(p, ord_v / tmp, q_prime) == 1) ord_v /= tmp;
    }
    return ord_v;
}

static int is_prime(int64_t n) {
    if (n < 2) return 0;
    for (int64_t d = 2; d * d <= n; d++) {
        if (n % d == 0) return 0;
    }
    return 1;
}

static int64_t cdiv_i64(int64_t a, int64_t b) {
    return (a + b - 1) / b;
}

static int run_all(int neg_mode) {
    if (neg_mode == 1) {
        int64_t zero_chg = (16 * 4) / 9 + 1;
        if (zero_chg > 5) {
            printf("NEGATIVE_1_REJECTED: zero-change XYZ bound is %lld > 5 at R=1/2 eps=1/10\n", (long long)zero_chg);
            return 1;
        }
        return 0;
    }
    if (neg_mode == 2) {
        int64_t exact_s = 0;
        for (int64_t t = 1; t <= 3; t++) exact_s += t * binom_i64(4, t + 1);
        if (16 < exact_s) {
            printf("NEGATIVE_2_REJECTED: undercounted exceptional-set sum 16 < %lld for L=3\n", (long long)exact_s);
            return 1;
        }
        return 0;
    }
    if (neg_mode == 3) {
        int64_t phi = (2 - 1) * (3 - 1);
        int64_t lam = lcm_i64(2 - 1, 3 - 1);
        if (2 * lam > phi) {
            printf("NEGATIVE_3_REJECTED: even prime p1=2 breaks 2^(a-1)*lambda <= phi (%lld > %lld)\n",
                   (long long)(2 * lam), (long long)phi);
            return 1;
        }
        return 0;
    }
    if (neg_mode == 4) {
        if (4 * 13 * 145 > 4 * 12 * 144) {
            printf("NEGATIVE_4_REJECTED: tightened genus constant 1885/432 exceeds 4 (%d > %d)\n",
                   4 * 13 * 145, 4 * 12 * 144);
            return 1;
        }
        return 0;
    }

    printf("AG-LIST-DECODING VERIFIER: XING_YUAN_ZHU_2612_40389_AG_LIST_DECODING_CAPACITY\n");

    /* CHECK 1 */
    int64_t rns[13] = {50, 50, 50, 25, 25, 75, 20, 30, 40, 60, 10, 33, 90};
    int64_t ens[13] = {10,  5,  1, 10,  5,  5, 10,  7, 11,  9, 13,  7, 10};
    int c1_ok = 0, nonint_exact = 0;
    for (int i = 0; i < 13; i++) {
        int64_t rn = rns[i], en = ens[i];
        int64_t rem = 100 - rn;
        int64_t x_num = rem - en;
        int64_t xyz_l = (2 * rem) / en;
        int64_t zc_l = (16 * x_num) / (9 * en) + 1;
        int64_t uni_l = (11 * x_num) / (10 * en) + 1;
        int64_t l_star = cdiv_i64(x_num, en);
        if (!(zc_l <= xyz_l - 1 && uni_l <= zc_l && uni_l >= l_star)) return 1;
        if (x_num % en != 0) {
            int64_t t_den = 2 * l_star * en;
            int64_t t_num = 1;
            if (!((t_den - t_num) * l_star * en > t_den * x_num)) return 1;
            int64_t hit_l = (t_den * x_num) / ((t_den - t_num) * en) + 1;
            if (hit_l != l_star) return 1;
            nonint_exact++;
        }
        c1_ok++;
    }
    printf("CHECK_1_SINGLETON_CLOSURE: PASS (cases=%d/13, nonint_exact_Lstar=%d/5, all_ordered=True)\n", c1_ok, nonint_exact);

    /* CHECK 2 */
    int c2_ok = 0;
    for (int lv = 1; lv <= 20; lv++) {
        int64_t s_val = 0;
        for (int t = 1; t <= lv; t++) s_val += (int64_t)t * binom_i64(lv + 1, t + 1);
        int64_t expected = (int64_t)(lv - 1) * ipow_i64(2, lv) + 1;
        if (s_val != expected) return 1;
        c2_ok++;
    }
    int64_t d_exact = 16 * ((3 - 1) * 8 + 1);
    int64_t d_xyz_d3 = 24 * binom_i64(513, 4);
    if (!(d_exact == 272 && d_xyz_d3 == INT64_C(68450780160))) return 1;
    printf("CHECK_2_EXCEPTIONAL_SET_D_TERM: PASS (identities=%d/20, eta=1/4: 272 vs xyz_d3=68450780160)\n", c2_ok);

    /* CHECK 3 */
    int64_t primes64[32];
    int np64 = 0;
    for (int64_t x = 65; x <= 128; x++) {
        if (is_prime(x)) primes64[np64++] = x;
    }
    int64_t ps_base[3] = {2, 3, 5};
    int c3_ok = 0;
    for (int pi = 0; pi < 3; pi++) {
        int64_t p = ps_base[pi];
        for (int a = 1; a <= 5; a++) {
            int64_t phi = 1, lam = 1, ord_m = 1;
            for (int j = 0; j < a; j++) {
                int64_t qv = primes64[j];
                phi *= (qv - 1);
                lam = lcm_i64(lam, qv - 1);
                ord_m = lcm_i64(ord_m, mult_order(p, qv));
            }
            if (phi % (ipow_i64(2, a - 1) * lam) != 0) return 1;
            if (lam % ord_m != 0) return 1;
            for (int j = 0; j < a; j++) {
                if (ipow_mod(p, ord_m, primes64[j]) != 1) return 1;
            }
            c3_ok++;
        }
    }
    int64_t phi4 = 66LL * 70LL * 72LL * 78LL;
    int64_t lam4 = lcm_i64(lcm_i64(66, 70), lcm_i64(72, 78));
    int64_t ord4 = lcm_i64(lcm_i64(mult_order(2, 67), mult_order(2, 71)),
                           lcm_i64(mult_order(2, 73), mult_order(2, 79)));
    if (!(phi4 == 25945920LL && lam4 == 360360LL && ord4 == 90090LL)) return 1;
    printf("CHECK_3_CARMICHAEL_ORDER_COLLAPSE: PASS (tuples=%d/15, p=2 a=4: 72x lam, 288x ord)\n", c3_ok);

    /* CHECK 4 */
    int64_t rhos[6] = {12, 16, 32, 64, 128, 256};
    int c4_ok = 0;
    for (int i = 0; i < 6; i++) {
        if (!(12 * (rhos[i] + 1) <= 13 * rhos[i])) return 1;
        c4_ok++;
    }
    if (!(4 * 13 * 145 < 5 * 12 * 144 && 5 * 12 * 144 < 16 * 12 * 144)) return 1;
    int64_t dvs[4] = {64, 128, 256, 512};
    int64_t ams[4] = {1, 2, 3, 3};
    int rs_ok = 0;
    for (int i = 0; i < 4; i++) {
        int64_t pcnt = 0;
        for (int64_t x = dvs[i] + 1; x <= 2 * dvs[i]; x++) {
            if (is_prime(x)) pcnt++;
        }
        if (pcnt < ams[i] + 1) return 1;
        rs_ok++;
    }
    printf("CHECK_4_HURWITZ_GENUS_AND_PRIMES: PASS (rho=%d/6, 1885/432<5 vs 16, rs_intervals=%d/4)\n", c4_ok, rs_ok);

    /* CHECK 5 */
    int64_t tn[10] = {1, 1, 1,  1,  1,  1,  1,  1,  3,  7};
    int64_t td[10] = {2, 3, 5, 10, 20,  4,  8, 16, 10, 16};
    int64_t en[10] = {1, 1, 1,  1,  1,  1,  1,  1,  1,  1};
    int64_t ed[10] = {10,10,10,10, 10, 20, 20, 20,  5,  8};
    int c5_ok = 0;
    for (int i = 0; i < 10; i++) {
        int64_t r_val = cdiv_i64(td[i] * ed[i], (td[i] - tn[i]) * en[i]) + 1;
        if (!(r_val * (td[i] - tn[i]) * en[i] > td[i] * ed[i])) return 1;
        c5_ok++;
    }
    printf("CHECK_5_DECOUPLED_THM31_POLE: PASS (pairs=%d/10, strict pole margin verified)\n", c5_ok);
    printf("ALL_CHECKS_PASSED\n");
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strlen(argv[2]) != 1 || argv[2][0] < '1' || argv[2][0] > '4') {
            fprintf(stderr, "USAGE: verify [--negative 1|2|3|4]\n");
            return 2;
        }
        neg_mode = argv[2][0] - '0';
    } else if (argc != 1) {
        fprintf(stderr, "USAGE: verify [--negative 1|2|3|4]\n");
        return 2;
    }
    return run_all(neg_mode);
}

