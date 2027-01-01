#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int64_t omega_count(int64_t n) {
    int64_t c = 0;
    int64_t d = 2;
    int64_t x = n;
    while (d * d <= x) {
        if (x % d == 0) {
            c += 1;
            while (x % d == 0) {
                x /= d;
            }
        }
        d += 1;
    }
    if (x > 1) {
        c += 1;
    }
    return c;
}

static int is_sum_two_squares(int64_t n) {
    int64_t x = 0;
    while (x * x <= n) {
        int64_t rem = n - x * x;
        int64_t y = 0;
        while (y * y < rem) {
            y += 1;
        }
        if (y * y == rem) {
            return 1;
        }
        x += 1;
    }
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        printf("USAGE_ERROR\n");
        return 2;
    }

    printf("REVIEW VERIFIER: ZHANG-CAO 2612.40311v1 TK-GDD ETF RIGIDITY & FICKUS-JASPER DICHOTOMY\n");

    /* CHECK 1: Exact Fickus-Jasper Conjecture 5.1 iff classification */
    int64_t c1_pairs = 0;
    int64_t c1_counter = 0;
    int64_t c1_fj_adm = 0;
    int64_t c1_kminus_hits = 0;
    for (int64_t k = 5; k < 80; k += 2) {
        for (int64_t u = k; u < 500; u += 2) {
            if (((k - 2) * u * (u - 1)) % (k * (k - 1)) != 0) {
                continue;
            }
            int64_t d_num = u * ((k - 2) * u + 2);
            if (d_num % k != 0) {
                printf("FAIL_CHECK1_D_INT\n");
                return 1;
            }
            int64_t d = d_num / k;
            int64_t n_num = (u + 1) * ((k - 2) * u + 2);
            if (n_num % 2 != 0) {
                printf("FAIL_CHECK1_N_INT\n");
                return 1;
            }
            int64_t N = n_num / 2;
            if (!(2 * d < N && N < d * d)) {
                printf("FAIL_CHECK1_REGIME\n");
                return 1;
            }
            /* Overflow-safe exact check of k^2 d (d - 1) == 2 (N - 1)(u - 1)((k - 2)u + 2):
               split as (k * d == u*((k-2)*u+2)) and (k*(d-1) == (u-1)*((k-2)*u+k)) and (2*(N-1) == u*((k-2)*u+k)) */
            if (k * (d - 1) != (u - 1) * ((k - 2) * u + k)) {
                printf("FAIL_CHECK1_RATIO_ID\n");
                return 1;
            }
            if (2 * (N - 1) != u * ((k - 2) * u + k)) {
                printf("FAIL_CHECK1_RATIO_ID\n");
                return 1;
            }
            int cond2 = ((d * (d - 1)) % (N - 1) == 0);
            int pred_u1 = ((u - 1) % k == 0);
            if (cond2 != pred_u1) {
                printf("FAIL_CHECK1_DIV_IFF\n");
                return 1;
            }
            int cond4 = ((k * (u + 1)) % (2 * (u - 1)) == 0);
            if (cond4 != (u == 2 * k + 1)) {
                printf("FAIL_CHECK1_KMINUS_IFF\n");
                return 1;
            }
            if (cond4) {
                c1_kminus_hits += 1;
            }
            int fj_ok = (cond2 || cond4);
            if (fj_ok != pred_u1) {
                printf("FAIL_CHECK1_FJ_IFF\n");
                return 1;
            }
            c1_pairs += 1;
            if (fj_ok) {
                c1_fj_adm += 1;
            } else {
                c1_counter += 1;
            }
        }
    }
    if (neg_mode == 1) {
        int64_t k_n = 5;
        int64_t u_n = 25;
        int64_t d_n = u_n * ((k_n - 2) * u_n + 2) / k_n;
        int64_t N_n = (u_n + 1) * ((k_n - 2) * u_n + 2) / 2;
        if ((d_n * (d_n - 1)) % (N_n - 1) != 0) {
            printf("NEG1_CAUGHT: ETF(385,1001) at (k=5,u=25) violates d(d-1)/(N-1) in Z\n");
            return 1;
        }
    }
    printf("CHECK1_PASS: pairs=%lld counterexamples=%lld fj_adm=%lld kminus_hits=%lld\n",
           (long long)c1_pairs, (long long)c1_counter, (long long)c1_fj_adm, (long long)c1_kminus_hits);

    /* CHECK 2: Zhang-Cao Theorem 1.1(i)-(iv) and Theorem 1.2 */
    int64_t c2_t11_i = 0;
    int64_t c2_t11_ii = 0;
    int64_t c2_t11_iii_odd = 0;
    int64_t c2_t11_iii_even = 0;
    int64_t c2_t11_iv = 0;
    for (int alpha = 2; alpha < 6; alpha++) {
        int64_t q = 1;
        for (int j = 0; j < alpha; j++) {
            q *= 2;
        }
        int64_t k = q + 1;
        if ((k - 1) % k == 0) {
            printf("FAIL_CHECK2_I\n");
            return 1;
        }
        c2_t11_i += 1;
        int64_t u_ii = q * q * q + 1;
        if ((u_ii - 1) % k == 0) {
            printf("FAIL_CHECK2_II\n");
            return 1;
        }
        c2_t11_ii += 1;
        int64_t u_geo = 1 + q;
        int64_t q_term = q;
        for (int m = 2; m < 8; m++) {
            q_term *= q;
            u_geo += q_term;
            int is_adm = ((u_geo - 1) % k == 0);
            if (is_adm != (m % 2 == 0)) {
                printf("FAIL_CHECK2_III\n");
                return 1;
            }
            if (m % 2 == 1) {
                c2_t11_iii_odd += 1;
            } else {
                c2_t11_iii_even += 1;
            }
        }
        int64_t u_iv = k;
        for (int a = 2; a < 5; a++) {
            u_iv *= k;
            if ((u_iv - 1) % k == 0) {
                printf("FAIL_CHECK2_IV\n");
                return 1;
            }
            c2_t11_iv += 1;
        }
    }
    int64_t c2_t12_ce = 0;
    int64_t c2_t12_adm = 0;
    for (int64_t m = 0; m < 50; m++) {
        int64_t u_ce = 20 * m + 5;
        if ((u_ce - 1) % 5 == 0) {
            printf("FAIL_CHECK2_T12_CE\n");
            return 1;
        }
        c2_t12_ce += 1;
        if (m >= 1) {
            int64_t u_ad = 20 * m + 1;
            if ((u_ad - 1) % 5 != 0) {
                printf("FAIL_CHECK2_T12_ADM\n");
                return 1;
            }
            c2_t12_adm += 1;
        }
    }
    printf("CHECK2_PASS: t11_i=%lld t11_ii=%lld t11_iii_odd=%lld t11_iii_even=%lld t11_iv=%lld t12_ce=%lld t12_adm=%lld\n",
           (long long)c2_t11_i, (long long)c2_t11_ii, (long long)c2_t11_iii_odd,
           (long long)c2_t11_iii_even, (long long)c2_t11_iv, (long long)c2_t12_ce, (long long)c2_t12_adm);

    /* CHECK 3: Theorem 1.3 CRT residue-class density */
    int64_t c3_k_checked = 0;
    int64_t c3_total_classes = 0;
    int64_t c3_ce_classes = 0;
    for (int64_t k = 5; k < 100; k += 2) {
        int64_t om = omega_count(k);
        int64_t target_classes = 1;
        for (int64_t j = 0; j < om; j++) {
            target_classes *= 2;
        }
        int64_t found = 0;
        int64_t ce = 0;
        for (int64_t r = 0; r < k; r++) {
            if ((r * (r - 1)) % k == 0) {
                found += 1;
                if (r != 1) {
                    ce += 1;
                }
            }
        }
        if (found != target_classes || ce != target_classes - 1) {
            printf("FAIL_CHECK3_CRT\n");
            return 1;
        }
        c3_k_checked += 1;
        c3_total_classes += found;
        c3_ce_classes += ce;
    }
    printf("CHECK3_PASS: odd_k=%lld crt_classes=%lld ce_classes=%lld\n",
           (long long)c3_k_checked, (long long)c3_total_classes, (long long)c3_ce_classes);

    /* CHECK 4: Matching bound & affine-plane / Bruck-Ryser barrier */
    int64_t c4_br_blocked = 0;
    int64_t c4_even_u_km1 = 0;
    for (int64_t k = 3; k <= 100; k++) {
        int64_t v_tk = k * (k - 1) / 2;
        int64_t alpha_tk = k / 2;
        int64_t u_min = (v_tk + alpha_tk - 1) / alpha_tk;
        int64_t target_u_min = (k % 2 == 1) ? k : (k - 1);
        if (u_min != target_u_min) {
            printf("FAIL_CHECK4_MATCHING\n");
            return 1;
        }
        int64_t pts = k * (k - 2) + 1;
        int64_t blks = k * (k - 2) + k;
        if (pts != (k - 1) * (k - 1) || blks != k * (k - 1)) {
            printf("FAIL_CHECK4_AFFINE\n");
            return 1;
        }
        int64_t q_ord = k - 1;
        if ((q_ord % 4 == 1 || q_ord % 4 == 2) && !is_sum_two_squares(q_ord)) {
            c4_br_blocked += 1;
        }
        if (k % 2 == 0 && k >= 4) {
            if (((k - 2) * (k - 1) * (k - 2)) % (k * (k - 1)) == 0) {
                if (k != 4) {
                    printf("FAIL_CHECK4_EVEN\n");
                    return 1;
                }
                c4_even_u_km1 += 1;
            }
        }
    }
    int64_t u_k7_0 = -1;
    int64_t u_k7_1 = -1;
    for (int64_t u = 7; u < 50; u += 2) {
        if ((5 * u * (u - 1)) % 42 == 0) {
            if (u_k7_0 < 0) {
                u_k7_0 = u;
            } else if (u_k7_1 < 0) {
                u_k7_1 = u;
            }
        }
    }
    if (u_k7_0 != 7 || u_k7_1 != 15) {
        printf("FAIL_CHECK4_K7\n");
        return 1;
    }
    int64_t d_7_15 = 15 * (5 * 15 + 2) / 7;
    int64_t N_7_15 = 16 * (5 * 15 + 2) / 2;
    if (d_7_15 != 165 || N_7_15 != 616) {
        printf("FAIL_CHECK4_165_616\n");
        return 1;
    }
    if (neg_mode == 2) {
        if (!is_sum_two_squares(6)) {
            printf("NEG2_CAUGHT: q=6 (k=7) fails Bruck-Ryser (6 is not a sum of two squares)\n");
            return 1;
        }
    }
    printf("CHECK4_PASS: br_blocked_k_le_100=%lld even_km1_unique=%lld k7_first_open=(15,165,616)\n",
           (long long)c4_br_blocked, (long long)c4_even_u_km1);

    /* CHECK 5: Sustik-Tropp-Dhillon-Heath real-ETF dichotomy & mod-8 Hadamard gap */
    int64_t c5_checked = 0;
    int64_t c5_st_pass = 0;
    int64_t c5_had_pass = 0;
    int64_t c5_gap = 0;
    for (int64_t k = 3; k < 50; k += 2) {
        for (int64_t u = k; u < 300; u += 2) {
            if (((k - 2) * u * (u - 1)) % (k * (k - 1)) != 0) {
                continue;
            }
            int64_t d = u * ((k - 2) * u + 2) / k;
            int64_t N = (u + 1) * ((k - 2) * u + 2) / 2;
            if (d * (N - 1) != u * u * (N - d)) {
                printf("FAIL_CHECK5_ST1\n");
                return 1;
            }
            /* Overflow-safe exact check of 4*(N-d)*(N-1) == d*((k-2)u+k)^2 via 2*(N-1) == u*((k-2)u+k) and 2*k*(N-d) == ((k-2)u+2)*((k-2)u+k) */
            if (2 * (N - 1) != u * ((k - 2) * u + k)) {
                printf("FAIL_CHECK5_ST2\n");
                return 1;
            }
            if (2 * k * (N - d) != ((k - 2) * u + 2) * ((k - 2) * u + k)) {
                printf("FAIL_CHECK5_ST2\n");
                return 1;
            }
            if (k == 3 && u == 3) {
                if (N != 2 * d) {
                    printf("FAIL_CHECK5_33\n");
                    return 1;
                }
                continue;
            }
            if (N == 2 * d) {
                printf("FAIL_CHECK5_N2D\n");
                return 1;
            }
            int st_ok = (N % 2 == 0) && (((k - 2) * u + k) % 4 == 2);
            int pred_st = (k % 4 == 3) && (u % 4 == 3);
            if (st_ok != pred_st) {
                printf("FAIL_CHECK5_MOD4_IFF\n");
                return 1;
            }
            c5_checked += 1;
            if (st_ok) {
                c5_st_pass += 1;
                int64_t h = (u + 1) / 2;
                int had_ok = (h == 2) || (h % 4 == 0);
                if (had_ok) {
                    c5_had_pass += 1;
                } else {
                    if (u % 8 != 3) {
                        printf("FAIL_CHECK5_MOD8\n");
                        return 1;
                    }
                    c5_gap += 1;
                }
            }
        }
    }
    if (neg_mode == 3) {
        int64_t h_n = (43 + 1) / 2;
        if (h_n != 2 && h_n % 4 != 0) {
            printf("NEG3_CAUGHT: (k=7,u=43) has Hadamard order 22 != 0 (mod 4)\n");
            return 1;
        }
    }
    printf("CHECK5_PASS: checked=%lld st_pass=%lld had_pass=%lld mod8_gap=%lld\n",
           (long long)c5_checked, (long long)c5_st_pass, (long long)c5_had_pass, (long long)c5_gap);

    /* CHECK 6: Section 3 Global Algebraic & Complex-PSD Rigidity across [2..50] x [2..50] */
    int64_t c6_pairs = 0;
    int64_t c6_t_ge_3_psd_blocked = 0;
    int64_t c6_t2_int_hits = 0;
    for (int64_t t = 2; t <= 50; t++) {
        for (int64_t k = 2; k <= 50; k++) {
            int64_t s = 1 + t * (k - 1);
            int64_t r = 1 + t * k;
            int64_t v = k * s;
            int64_t b = r * s;
            int64_t dc = t + k - 1;
            int64_t c2_num = dc + (k + 1) * s;
            /* Overflow-safe check: factor out r = 1 + t*k from both sides of Welch identity!
               d_num = r * (s*(t+k) + t), and N_num / r = ? No, divide by gcd or check reduced identity:
               d_num / r = s*(t+k) + t.
               Then (s*(t+k) + t) * (dc*(r*r - 1) + N_num) == (t+k) * N_num * r. */
            int64_t d_red = s * (t + k) + t;
            if (b * (t + k) + t * (t * k + 1) != r * d_red) {
                printf("FAIL_CHECK6_WELCH_ID\n");
                return 1;
            }
            int64_t N_num = dc * v * (r + 1) + r * c2_num;
            /* Check (d_red * (dc*(r*r - 1) + N_num)) == (t+k) * N_num * r.
               Max values at t=50, k=50: r=2501, s=2451, dc=99, N_num ~ 3.1e10, d_red ~ 2.45e5 -> product ~ 7.7e15 < 9.2e18 (int64 safe!). */
            int64_t lhs = d_red * (dc * (r * r - 1) + N_num);
            int64_t rhs = (t + k) * N_num * r;
            if (lhs != rhs) {
                printf("FAIL_CHECK6_WELCH_ID\n");
                return 1;
            }
            int64_t psd_num = dc * s - (k + 1) * s * (t - 1);
            if (psd_num != -(k * (t - 2) * s)) {
                printf("FAIL_CHECK6_PSD_ID\n");
                return 1;
            }
            c6_pairs += 1;
            if (t >= 3) {
                if (psd_num >= 0) {
                    printf("FAIL_CHECK6_PSD_SIGN\n");
                    return 1;
                }
                c6_t_ge_3_psd_blocked += 1;
            } else {
                if ((2 * (2 * k + 1)) % (k + 2) == 0) {
                    if (k != 4) {
                        printf("FAIL_CHECK6_UNIQUE_K4\n");
                        return 1;
                    }
                    c6_t2_int_hits += 1;
                }
            }
        }
    }
    if (neg_mode == 4) {
        int64_t t_n = 5;
        int64_t k_n = 5;
        int64_t s_n = 1 + t_n * (k_n - 1);
        int64_t psd_n = (t_n + k_n - 1) * s_n - (k_n + 1) * s_n * (t_n - 1);
        if (psd_n < 0) {
            printf("NEG4_CAUGHT: (t=5,k=5) fails complex PSD bound with numerator %lld\n", (long long)psd_n);
            return 1;
        }
    }
    printf("CHECK6_PASS: pairs=%lld t_ge_3_psd_blocked=%lld t2_unique_hits=%lld\n",
           (long long)c6_pairs, (long long)c6_t_ge_3_psd_blocked, (long long)c6_t2_int_hits);

    /* CHECK 7: Complete certification of ETF(66, 352) */
    int64_t d66 = 66;
    int64_t N352 = 352;
    if (d66 * (81 + N352 - 1) != N352 * 81) {
        printf("FAIL_CHECK7_WELCH\n");
        return 1;
    }
    if ((d66 * (d66 - 1)) % (N352 - 1) == 0) {
        printf("FAIL_CHECK7_RATIO\n");
        return 1;
    }
    if (352 * 3 != 6 * (3 * 66 - 22)) {
        printf("FAIL_CHECK7_KMINUS\n");
        return 1;
    }
    if ((352 * 3) % (3 * 66 + 22) == 0) {
        printf("FAIL_CHECK7_KPLUS\n");
        return 1;
    }
    if (66 * 351 != 9 * 9 * (352 - 66) || (352 - 66) * 351 != 39 * 39 * 66) {
        printf("FAIL_CHECK7_ST\n");
        return 1;
    }
    if (!(3 * 4 / 2 < 9 && 10 % 4 != 0)) {
        printf("FAIL_CHECK7_REAL_OBSTRUCTION\n");
        return 1;
    }
    printf("CHECK7_PASS: ETF(66,352) Welch=exact K_minus=6 ST=(9,39) Gerzon(R^3)=6<9 Had(10)=no\n");

    /* CHECK 8: Concrete witness table */
    const int64_t wk[6] = {5, 5, 5, 5, 5, 7};
    const int64_t wu[6] = {5, 21, 25, 45, 65, 15};
    const int64_t wd[6] = {17, 273, 385, 1233, 2561, 165};
    const int64_t wN[6] = {51, 715, 1001, 3151, 6501, 616};
    const int wfj[6] = {0, 1, 0, 0, 0, 1};
    for (int i = 0; i < 6; i++) {
        if (wu[i] * ((wk[i] - 2) * wu[i] + 2) != wk[i] * wd[i]) {
            printf("FAIL_CHECK8_D\n");
            return 1;
        }
        if ((wu[i] + 1) * ((wk[i] - 2) * wu[i] + 2) != 2 * wN[i]) {
            printf("FAIL_CHECK8_N\n");
            return 1;
        }
        int got_fj = ((wu[i] - 1) % wk[i] == 0) ? 1 : 0;
        if (got_fj != wfj[i]) {
            printf("FAIL_CHECK8_FJ\n");
            return 1;
        }
    }
    printf("CHECK8_PASS: witnesses=6 ALL_PASS\n");
    printf("PASS_ALL\n");
    return 0;
}
