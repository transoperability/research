/*
 * Integer-Only ISO C99 Verifier for this study:
 * Uniform Osborne-Kats Conjecture Resolution for 4-Player (Strong) and 5-Player (Weak)
 * Sequential Electoral Competition (Correa & Osborne, arXiv:2612.23214v1).
 *
 * Uses exact 64-bit integer arithmetic exclusively.
 * Dual-compile verified: -std=c99 -O3 -Wall -Wextra -Werror vs -O1 -g -fsanitize=undefined.
 * Negative-control flag: --negative (must exit with code 1).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void check_cond(int ok, const char *msg) {
    if (!ok) {
        fprintf(stderr, "VERIFICATION_FAILURE: %s\n", msg);
        exit(1);
    }
}

static void eval_uniform_shares(const int64_t *pos, int n, int64_t D, int64_t *shares) {
    int64_t uniq[8];
    int mult[8];
    int k = 0;
    for (int i = 0; i < n; ++i) {
        shares[i] = 0;
        if (pos[i] < 0) continue;
        int found = 0;
        for (int j = 0; j < k; ++j) {
            if (uniq[j] == pos[i]) {
                mult[j] += 1;
                found = 1;
                break;
            }
        }
        if (!found) {
            uniq[k] = pos[i];
            mult[k] = 1;
            k += 1;
        }
    }
    /* insertion sort uniq and mult together */
    for (int i = 1; i < k; ++i) {
        int64_t key = uniq[i];
        int km = mult[i];
        int j = i - 1;
        while (j >= 0 && uniq[j] > key) {
            uniq[j + 1] = uniq[j];
            mult[j + 1] = mult[j];
            j -= 1;
        }
        uniq[j + 1] = key;
        mult[j + 1] = km;
    }
    for (int j = 0; j < k; ++j) {
        int64_t l2 = (j == 0) ? 0 : (uniq[j - 1] + uniq[j]);
        int64_t r2 = (j == k - 1) ? (2 * D) : (uniq[j] + uniq[j + 1]);
        int64_t sh = (r2 - l2) * (60 / mult[j]);
        for (int i = 0; i < n; ++i) {
            if (pos[i] == uniq[j]) shares[i] = sh;
        }
    }
}

static int eval_winners_mask(const int64_t *pos, int n, int64_t D) {
    int64_t sh[8];
    eval_uniform_shares(pos, n, D, sh);
    int64_t mx = -1;
    for (int i = 0; i < n; ++i) {
        if (pos[i] >= 0 && sh[i] > mx) mx = sh[i];
    }
    if (mx < 0) return 0;
    int mask = 0;
    for (int i = 0; i < n; ++i) {
        if (pos[i] >= 0 && sh[i] == mx) mask |= (1 << i);
    }
    return mask;
}

static int popcount_small(int mask) {
    int c = 0;
    while (mask > 0) {
        c += (mask & 1);
        mask >>= 1;
    }
    return c;
}

/* Exact continuous-action last-player oracle on [0, D], returning best payoff * 60
 * and bitwise OR of all winner masks achievable by optimal last-player actions. */
static int64_t p_last_oracle(const int64_t *prev, int n_prev, int64_t D, int *union_win_mask) {
    const int64_t S = 24000;
    int64_t Ds = D * S;
    int64_t pos[8];
    int64_t uniq[8];
    int mult[8];
    int k = 0;

    for (int i = 0; i < n_prev; ++i) {
        pos[i] = (prev[i] < 0) ? -1 : (prev[i] * S);
        if (pos[i] < 0) continue;
        int found = 0;
        for (int j = 0; j < k; ++j) {
            if (uniq[j] == pos[i]) { mult[j] += 1; found = 1; break; }
        }
        if (!found) { uniq[k] = pos[i]; mult[k] = 1; k += 1; }
    }
    for (int i = 1; i < k; ++i) {
        int64_t key = uniq[i]; int km = mult[i]; int j = i - 1;
        while (j >= 0 && uniq[j] > key) {
            uniq[j + 1] = uniq[j]; mult[j + 1] = mult[j]; j -= 1;
        }
        uniq[j + 1] = key; mult[j + 1] = km;
    }

    int64_t cands[128];
    int nc = 0;
    cands[nc++] = -1;
    for (int j = 0; j < k; ++j) cands[nc++] = uniq[j];
    if (k > 0 && uniq[0] > 0) cands[nc++] = uniq[0] - 1;
    if (k > 0 && uniq[k - 1] < Ds) cands[nc++] = uniq[k - 1] + 1;

    for (int j = 0; j < k - 1; ++j) {
        int64_t u = uniq[j], v = uniq[j + 1];
        int64_t mu = mult[j], mv = mult[j + 1];
        int64_t left_u2 = (j == 0) ? 0 : (uniq[j - 1] + u);
        int64_t right_v2 = (j + 1 == k - 1) ? (2 * Ds) : (v + uniq[j + 2]);
        int64_t wu = mu * (v - u) + left_u2 - u;
        int64_t wv = right_v2 - v - mv * (v - u);
        int64_t num_eq = mu * (right_v2 - v) - mv * (u - left_u2);
        int64_t den_eq = mu + mv;
        int64_t weq = num_eq / den_eq;
        int64_t crits[10];
        int ncr = 0;
        crits[ncr++] = u;
        crits[ncr++] = v;
        if (wu > u && wu < v) crits[ncr++] = wu;
        if (wv > u && wv < v) crits[ncr++] = wv;
        if (weq > u && weq < v) {
            crits[ncr++] = weq;
            if (weq + 1 < v) crits[ncr++] = weq + 1;
        }
        for (int a = 1; a < ncr; ++a) {
            int64_t key = crits[a]; int b = a - 1;
            while (b >= 0 && crits[b] > key) { crits[b + 1] = crits[b]; b -= 1; }
            crits[b + 1] = key;
        }
        for (int a = 0; a < ncr; ++a) {
            if (crits[a] > u && crits[a] < v) cands[nc++] = crits[a];
            if (a + 1 < ncr) {
                int64_t mid = (crits[a] + crits[a + 1]) / 2;
                if (mid > u && mid < v) cands[nc++] = mid;
            }
        }
    }

    int64_t best_pay = -60;
    int umask = 0;
    for (int ci = 0; ci < nc; ++ci) {
        pos[n_prev] = cands[ci];
        int mask = eval_winners_mask(pos, n_prev + 1, Ds);
        int64_t pay = 0;
        if (cands[ci] < 0) {
            pay = 0;
        } else if (mask & (1 << n_prev)) {
            pay = 60 / popcount_small(mask);
        } else {
            pay = -60;
        }
        if (pay > best_pay) {
            best_pay = pay;
            umask = mask;
        } else if (pay == best_pay) {
            umask |= mask;
        }
    }
    *union_win_mask = umask;
    return best_pay;
}

int main(int argc, char **argv) {
    int negative_mode = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) negative_mode = 1;
    }

    /* 1. Theorem 2: 4P uniform on D4 = 480, a = 4*k for k in 21..59, y = (3*D4 - 2*a)/4 */
    const int64_t D4 = 480;
    int64_t thm2_checks = 0;
    for (int k = 21; k <= 59; ++k) {
        int64_t a = 4 * k;
        int64_t y = (3 * D4 - 2 * a) / 4;
        int um = 0;
        int64_t p_out[3] = {a, y, -1};
        int64_t bp = p_last_oracle(p_out, 3, D4, &um);
        check_cond(bp == 0 && um == (1 << 1), "Thm2 D0 fail");

        int64_t x_list[64];
        int nx = 0;
        for (int s = 0; s <= 40; ++s) x_list[nx++] = s * 12;
        x_list[nx++] = a;
        x_list[nx++] = y;
        x_list[nx++] = (a + y) / 2;
        x_list[nx++] = D4 - a;
        x_list[nx++] = D4 - y;
        int64_t xcrit = 2 * D4 + a - 2 * y;
        if (xcrit >= 0 && xcrit <= D4) x_list[nx++] = xcrit;

        for (int xi = 0; xi < nx; ++xi) {
            int64_t x = x_list[xi];
            int64_t p3[3] = {a, y, x};
            int um3 = 0;
            (void)p_last_oracle(p3, 3, D4, &um3);
            check_cond((um3 & (1 << 2)) == 0, "Thm2 P3 won");
            if (x <= a) {
                int64_t W8 = (10 * k <= 360) ? (600 + 2 * k) : (960 - 8 * k);
                int64_t pk[4] = {8 * k, 2 * y, 2 * x, W8};
                check_cond(eval_winners_mask(pk, 4, 960) == (1 << 3), "Thm2 w*(a) fail");
            }
            thm2_checks += 1;
        }
    }

    /* 2. Theorem 1 Case 1: 5P uniform on D5 = 240, b = 2*k for k in 0..19, c = 180 + k */
    const int64_t D5 = 240, M5 = 120;
    int64_t thm1_c1_checks = 0;
    for (int k = 0; k <= 19; ++k) {
        int64_t b = 2 * k;
        int64_t c = 180 + k;
        int um = 0;
        int64_t p_out[4] = {M5, b, c, -1};
        int64_t bp = p_last_oracle(p_out, 4, D5, &um);
        check_cond(bp == 0 && um == ((1 << 0) | (1 << 2)), "Thm1 C1 OUT fail");
        int64_t d_list[64];
        int nd = 0;
        for (int s = 0; s <= 40; ++s) d_list[nd++] = s * 6;
        d_list[nd++] = b;
        d_list[nd++] = M5;
        d_list[nd++] = c;
        d_list[nd++] = D5 - b;
        d_list[nd++] = D5 - c;
        if (360 + b - c >= 0 && 360 + b - c <= D5) d_list[nd++] = 360 + b - c;
        for (int di = 0; di < nd; ++di) {
            int64_t p4[4] = {M5, b, c, d_list[di]};
            int um4 = 0;
            (void)p_last_oracle(p4, 4, D5, &um4);
            check_cond((um4 & (1 << 3)) == 0, "Thm1 C1 P4 won");
            thm1_c1_checks += 1;
        }
    }

    /* 3. Theorem 1 Case 2: 5P uniform on D5B = 960, b = 8*k for k in 20..59, c = (7*D5B - 6*b)/8 */
    const int64_t D5B = 960, M5B = 480;
    int64_t thm1_c2_checks = 0;
    for (int k = 20; k <= 59; ++k) {
        int64_t b = 8 * k;
        int64_t c = (7 * D5B - 6 * b) / 8;
        int um = 0;
        int64_t p_out[4] = {M5B, b, c, -1};
        int64_t bp = p_last_oracle(p_out, 4, D5B, &um);
        check_cond(bp == 0 && um == (1 << 2), "Thm1 C2 OUT fail");
        int64_t d_list[64];
        int nd = 0;
        for (int s = 0; s <= 40; ++s) d_list[nd++] = s * 24;
        d_list[nd++] = b;
        d_list[nd++] = M5B;
        d_list[nd++] = c;
        d_list[nd++] = D5B - b;
        d_list[nd++] = D5B - c;
        for (int di = 0; di < nd; ++di) {
            int64_t d = d_list[di];
            int64_t p4[4] = {M5B, b, c, d};
            int um4 = 0;
            (void)p_last_oracle(p4, 4, D5B, &um4);
            check_cond((um4 & (1 << 3)) == 0, "Thm1 C2 P4 won");
            if (k >= 24 && d <= b) {
                int64_t W16 = (14 * k <= 360) ? (1080 + 14 * k)
                            : ((4 * k <= 120) ? 1440 : (1920 - 16 * k));
                int64_t pk[5] = {960, 2 * b, 2 * c, 2 * d, W16};
                check_cond(eval_winners_mask(pk, 5, 1920) == (1 << 4), "Thm1 C2 w*(b) fail");
            }
            thm1_c2_checks += 1;
        }
    }

    /* 4. Theorem 1 Case 3: b = 1/2 */
    int64_t thm1_c3_checks = 0;
    for (int k = 61; k <= 120; ++k) {
        int64_t c = 8 * k;
        int64_t d = (7 * D5B - 6 * c) / 8;
        int um = 0;
        int64_t p4[4] = {M5B, M5B, c, d};
        int64_t bp = p_last_oracle(p4, 4, D5B, &um);
        check_cond(bp == 0 && um == (1 << 3), "Thm1 C3a fail");
        int64_t pk[5] = {M5B, M5B, M5B, c, d};
        check_cond(eval_winners_mask(pk, 5, D5B) == (1 << 4), "Thm1 C3b fail");
        thm1_c3_checks += 1;
    }
    int64_t p3b_out[5] = {M5B, M5B, M5B, -1, 720};
    int64_t p3b_mid[5] = {M5B, M5B, M5B, M5B, 720};
    check_cond(eval_winners_mask(p3b_out, 5, D5B) == (1 << 4), "Thm1 C3b OUT fail");
    check_cond(eval_winners_mask(p3b_mid, 5, D5B) == (1 << 4), "Thm1 C3b mid fail");

    /* 5. Negative control: falsely claim uniform (10, 2, 18, 8, 12) gives 4-way tie of P2..P5 */
    int64_t u_prof[5] = {10, 2, 18, 8, 12};
    int64_t u_sh[5];
    eval_uniform_shares(u_prof, 5, 20, u_sh);
    check_cond(u_sh[0] == 240 && u_sh[1] == 600 && u_sh[2] == 600 && u_sh[3] == 480 && u_sh[4] == 480,
               "Uniform contrast fail");
    if (negative_mode) {
        check_cond(u_sh[3] == u_sh[1], "NEGATIVE_CONTROL: uniform (10,2,18,8,12) is NOT a 4-way tie");
    }

    printf("OSBORNE_CORREA_2612_23214_UNIFORM_SPE_C99: PASS_ALL\n");
    printf("THM2_4P_CHECKS=%lld\n", (long long)thm2_checks);
    printf("THM1_5P_C1_CHECKS=%lld\n", (long long)thm1_c1_checks);
    printf("THM1_5P_C2_CHECKS=%lld\n", (long long)thm1_c2_checks);
    printf("THM1_5P_C3_CHECKS=%lld\n", (long long)thm1_c3_checks);
    printf("UNIFORM_CONTRAST=%lld,%lld,%lld,%lld,%lld\n",
           (long long)u_sh[0], (long long)u_sh[1], (long long)u_sh[2],
           (long long)u_sh[3], (long long)u_sh[4]);
    return 0;
}
