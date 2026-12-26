/*
 * Exact Integer ISO C99 Verifier for Existential answer to Open Problem 4 within enumerated generating-order classes (Section 8)
 * of Berczi, Geher, Imolay, Lovasz, Padro, and Schwarcz (arXiv:2507.10709v2).
 *
 * Strictly integer-only arithmetic; zero non-integer types or libraries.
 * Independently verifies:
 *   1. Part 2 (F_7, 7 vars): psi1 (rank 8, B_2 loop) and psi2 (rank 6, uniform
 *      singletons=2) against ALL 679 elementary Shannon inequalities, ALL
 *      64,016,001 unordered subset-pair Ingleton inequalities (equivalent to ALL
 *      128^4 = 268,435,456 subset-Ingleton inequalities exhaustively!), and ALL
 *      7! = 5,040 S_7-permutations of the opposite inequality, plus exact slack -1.
 *   2. Part 3 (M(K_4), 10 vars): W1 (rank 7) and W2 (rank 5) against ALL 11,530
 *      elementary Shannon inequalities, ALL 1,260 atomic Ingleton inequalities,
 *      ALL 2,205,225 exhaustive size<=2 subset-Ingleton inequalities, and ALL 6
 *      S_3-symmetries of the opposite inequality, plus exact slack -1.
 *   3. 4 strict negative controls (--negative returns exit code 1).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const int PSI1_ORIG[128] = {
    0, 2, 0, 2, 3, 5, 3, 5, 3, 5, 3, 5, 5, 7, 5, 7,
    3, 5, 3, 5, 6, 7, 6, 7, 6, 7, 6, 7, 8, 8, 8, 8,
    2, 3, 2, 3, 5, 6, 5, 6, 5, 6, 5, 6, 7, 8, 7, 8,
    5, 6, 5, 6, 7, 8, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8,
    3, 4, 3, 4, 5, 6, 5, 6, 5, 5, 5, 5, 7, 7, 7, 7,
    5, 6, 5, 6, 7, 8, 7, 8, 7, 7, 7, 7, 8, 8, 8, 8,
    4, 5, 4, 5, 6, 7, 6, 7, 6, 6, 6, 6, 8, 8, 8, 8,
    6, 7, 6, 7, 7, 8, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8
};

static const int PSI2_ORIG[128] = {
    0, 2, 2, 3, 2, 3, 3, 4, 2, 4, 4, 5, 4, 5, 4, 5,
    2, 3, 3, 4, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5,
    2, 4, 4, 4, 4, 5, 5, 5, 4, 6, 6, 6, 6, 6, 6, 6,
    4, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6,
    2, 4, 4, 5, 4, 5, 5, 5, 4, 5, 6, 6, 6, 6, 6, 6,
    4, 5, 4, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6,
    4, 6, 6, 6, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6,
    6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6
};

static const char W1_STR[1025] =
    "0324244536575767254646664767677725464666476767774667677757676777"
    "1435354547575767355656665767677735565666576767774667677757676777"
    "3546556657677777464666666767777757677777576777776767777767677777"
    "4656666667677777565666666767777767677777676777776767777767677777"
    "3555466657776777577767775777677746664666677767776777677767776777"
    "4666566667776777677767776777677756665666677767776777677767776777"
    "6777777777777777777777777777777777777777777777777777777777777777"
    "7777777777777777777777777777777777777777777777777777777777777777"
    "1435355546676777364656665767677736564666576767775767677757676777"
    "2545455557676777465656665767677746565666576767775767677757676777"
    "4646666667677777464666666767777767677777676777776767777767677777"
    "5656666667677777565666666767777767677777676777776767777767677777"
    "4666466667776777677767776777677746664666677767776777677767776777"
    "5666566667776777677767776777677756665666677767776777677767776777"
    "7777777777777777777777777777777777777777777777777777777777777777"
    "7777777777777777777777777777777777777777777777777777777777777777";

static const char W2_STR[1025] =
    "0123123412342344233433443444444412342344233433443444444444444444"
    "3445454544555555455555555555555545555555555555554555555555555555"
    "2334334434344444334433444444444434344444343444444444444444444444"
    "4555555555555555555555555555555555555555555555555555555555555555"
    "2333344434444444344444443444444434443444444444444444444444444444"
    "4555555555555555555555555555555555555555555555555555555555555555"
    "3444444444444444444444444444444444444444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
    "1234234422443344343444444444444423442344334433444444444444444444"
    "4455555544555555555555555555555555555555555555555555555555555555"
    "3444444444444444444444444444444444444444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
    "3444344444444444444444444444444434443444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
    "4444444444444444444444444444444444444444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555";

static int check_shannon(const int *v, int n, long long *checks_out) {
    int all_m = (1 << n) - 1;
    long long checks = 1;
    if (v[0] != 0) return 0;
    for (int i = 0; i < n; i++) {
        checks++;
        if (v[all_m ^ (1 << i)] > v[all_m]) return 0;
    }
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            int bi = 1 << i, bj = 1 << j, bij = bi | bj;
            for (int x = 0; x < (1 << n); x++) {
                if (x & bij) continue;
                checks++;
                if (v[x | bij] + v[x] > v[x | bi] + v[x | bj]) return 0;
            }
        }
    }
    *checks_out = checks;
    return 1;
}

static int check_exhaustive_subing_7(const int *v, long long *pairs_out) {
    long long checked = 0;
    for (int a = 1; a < 128; a++) {
        for (int b = a + 1; b < 128; b++) {
            int ab = a | b;
            int base = v[ab] - v[a] - v[b];
            for (int c = 1; c < 128; c++) {
                int p = base + v[a | c] + v[b | c] - v[ab | c];
                for (int d = c + 1; d < 128; d++) {
                    checked++;
                    if (p + v[a | d] + v[b | d] - v[c | d] - v[ab | d] < 0) {
                        *pairs_out = checked;
                        return 0;
                    }
                }
            }
        }
    }
    *pairs_out = checked;
    return 1;
}

static int next_perm(int *a, int n) {
    int i = n - 2;
    while (i >= 0 && a[i] >= a[i + 1]) i--;
    if (i < 0) return 0;
    int j = n - 1;
    while (a[j] <= a[i]) j--;
    int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
    int l = i + 1, r = n - 1;
    while (l < r) {
        tmp = a[l]; a[l] = a[r]; a[r] = tmp;
        l++; r--;
    }
    return 1;
}

static int pm7(const int *p, int mask) {
    int out = 0;
    for (int i = 0; i < 7; i++) {
        if ((mask >> i) & 1) out |= (1 << p[i]);
    }
    return out;
}

static int eval_fano_perm(const int *v, const int *p, int is_new) {
    int pos = v[pm7(p, 8)] + v[pm7(p, 32)] + v[pm7(p, 35)] + v[pm7(p, 21)]
            + v[pm7(p, 14)] + v[pm7(p, 100)] + v[pm7(p, 73)] + v[pm7(p, 82)];
    int neg = v[pm7(p, 36)] + v[pm7(p, 9)] + v[pm7(p, 66)] + v[pm7(p, 56)]
            + v[pm7(p, is_new ? 87 : 79)] + v[pm7(p, is_new ? 111 : 119)];
    return pos - neg;
}

static int verify_fano_witnesses(int tamper_psi1, int tamper_psi2,
                                 long long *subing_out, int *perms_out) {
    int psi1[128], psi2[128];
    memcpy(psi1, PSI1_ORIG, sizeof(psi1));
    memcpy(psi2, PSI2_ORIG, sizeof(psi2));
    if (tamper_psi1) psi1[111] = 7;
    if (tamper_psi2) psi2[79] = 4;

    long long sh1 = 0, sh2 = 0, sub1 = 0, sub2 = 0;
    if (!check_shannon(psi1, 7, &sh1)) return 0;
    if (!check_shannon(psi2, 7, &sh2)) return 0;
    if (!check_exhaustive_subing_7(psi1, &sub1)) return 0;
    if (!check_exhaustive_subing_7(psi2, &sub2)) return 0;

    int id7[7] = {0, 1, 2, 3, 4, 5, 6};
    if (eval_fano_perm(psi1, id7, 1) != -1) return 0;
    if (eval_fano_perm(psi2, id7, 0) != -1) return 0;

    int p[7] = {0, 1, 2, 3, 4, 5, 6};
    int cnt = 0;
    do {
        if (eval_fano_perm(psi1, p, 0) < 0) return 0;
        if (eval_fano_perm(psi2, p, 1) < 0) return 0;
        cnt++;
    } while (next_perm(p, 7));

    *subing_out = sub1;
    *perms_out = cnt;
    return (sh1 == 680 && sh2 == 680 && sub1 == 64016001LL && sub2 == 64016001LL && cnt == 5040);
}

static int check_small_le2_subing_10(const int *v, long long *pairs_out) {
    int small[56], nsmall = 0;
    for (int m = 1; m < 1024; m++) {
        int pc = 0;
        for (int b = 0; b < 10; b++) if ((m >> b) & 1) pc++;
        if (pc <= 2) small[nsmall++] = m;
    }
    long long checked = 0;
    for (int i = 0; i < nsmall; i++) {
        int a = small[i];
        for (int j = i + 1; j < nsmall; j++) {
            int b = small[j];
            int ab = a | b;
            int base = v[ab] - v[a] - v[b];
            for (int k = 0; k < nsmall; k++) {
                int c = small[k];
                int p = base + v[a | c] + v[b | c] - v[ab | c];
                for (int l = k + 1; l < nsmall; l++) {
                    int d = small[l];
                    checked++;
                    if (p + v[a | d] + v[b | d] - v[c | d] - v[ab | d] < 0) {
                        *pairs_out = checked;
                        return 0;
                    }
                }
            }
        }
    }
    *pairs_out = checked;
    return 1;
}

static int eval_ub_minus_cap_10(const int *v) {
    const int A[3] = {0, 1, 2};
    const int B[3] = {3, 4, 5};
    const int C[3] = {6, 7, 8};
    const int D = 9;
    int tot = 4 * v[1 << D];
    for (int i = 0; i < 3; i++) {
        int j = (i + 1) % 3, k = (i + 2) % 3;
        int m_ajk_ci = (1 << A[j]) | (1 << A[k]) | (1 << C[i]);
        int m_bjk_ci = (1 << B[j]) | (1 << B[k]) | (1 << C[i]);
        int m_abi_d  = (1 << A[i]) | (1 << B[i]) | (1 << D);
        int m_abjk_ci = m_ajk_ci | m_bjk_ci;
        tot += 2 * v[m_ajk_ci] + 2 * v[m_bjk_ci] + 2 * v[m_abi_d]
             - 2 * v[m_abjk_ci] - v[(1 << B[i]) | (1 << D)]
             - v[(1 << A[i]) | (1 << D)] - v[1 << C[i]];
    }
    return tot;
}

static int eval_lov_10(const int *v, const int *p) {
    const int A[3] = {0, 1, 2}, B[3] = {3, 4, 5}, C[3] = {6, 7, 8};
    int p0 = p[0], p1 = p[1], p2 = p[2];
    int lb = v[1 << C[p1]]
           + v[(1 << A[p2]) | (1 << B[p2]) | (1 << C[p0])]
           + v[(1 << A[p0]) | (1 << A[p1]) | (1 << B[p0]) | (1 << B[p1])]
           + v[(1 << C[p0]) | (1 << C[p1]) | (1 << C[p2])]
           - v[(1 << C[p0]) | (1 << C[p1])];
    return eval_ub_minus_cap_10(v) - lb;
}

static int eval_ord0_10(const int *v, const int *p) {
    const int A[3] = {0, 1, 2}, B[3] = {3, 4, 5}, C[3] = {6, 7, 8};
    int p0 = p[0], p1 = p[1], p2 = p[2];
    int lb = v[(1 << A[p0]) | (1 << B[p0])]
           + v[(1 << A[p1]) | (1 << A[p2]) | (1 << B[p1]) | (1 << B[p2])]
           + v[(1 << C[p0]) | (1 << C[p1]) | (1 << C[p2])];
    return eval_ub_minus_cap_10(v) - lb;
}

static int verify_mk4_witnesses(int tamper_w1, int tamper_w2,
                                long long *sh_out, long long *small_out) {
    int w1[1024], w2[1024];
    for (int i = 0; i < 1024; i++) {
        w1[i] = W1_STR[i] - '0';
        w2[i] = W2_STR[i] - '0';
    }
    if (tamper_w1) w1[1 << 6] = 2;
    if (tamper_w2) w2[(1 << 6) | (1 << 7)] = 3;

    long long sh1 = 0, sh2 = 0, sm1 = 0, sm2 = 0;
    if (!check_shannon(w1, 10, &sh1)) return 0;
    if (!check_shannon(w2, 10, &sh2)) return 0;
    if (!check_small_le2_subing_10(w1, &sm1)) return 0;
    if (!check_small_le2_subing_10(w2, &sm2)) return 0;

    int id3[3] = {0, 1, 2};
    if (eval_ord0_10(w1, id3) != -1) return 0;
    if (eval_lov_10(w2, id3) != -1) return 0;

    int p[3] = {0, 1, 2};
    do {
        if (eval_lov_10(w1, p) < 0) return 0;
        if (eval_ord0_10(w2, p) < 0) return 0;
    } while (next_perm(p, 3));

    *sh_out = sh1;
    *small_out = sm1;
    return (sh1 == 11531 && sh2 == 11531 && sm1 == 2205225LL && sm2 == 2205225LL);
}

int main(int argc, char **argv) {
    int neg = (argc > 1 && strcmp(argv[1], "--negative") == 0);
    if (neg) {
        int caught = 0;
        long long d1 = 0, d2 = 0;
        int p1 = 0;
        if (!verify_fano_witnesses(1, 0, &d1, &p1)) {
            caught++;
            printf("NEG1 CAUGHT: tampered psi1[111]=7 rejected\n");
        }
        if (!verify_fano_witnesses(0, 1, &d1, &p1)) {
            caught++;
            printf("NEG2 CAUGHT: tampered psi2[79]=4 rejected\n");
        }
        if (!verify_mk4_witnesses(1, 0, &d1, &d2)) {
            caught++;
            printf("NEG3 CAUGHT: tampered W1[C1]=2 rejected\n");
        }
        if (!verify_mk4_witnesses(0, 1, &d1, &d2)) {
            caught++;
            printf("NEG4 CAUGHT: tampered W2[C1C2]=3 rejected\n");
        }
        printf("NEG_CONTROLS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 2;
    }

    long long sub7 = 0, sh10 = 0, sm10 = 0;
    int perms7 = 0;
    if (!verify_fano_witnesses(0, 0, &sub7, &perms7)) {
        printf("FAIL: FANO_WITNESSES\n");
        return 2;
    }
    printf("PART2_FANO_C99_PASS: psi1(R=8)=-1 psi2(R=6)=-1 sh=680/680 (679+empty) S7_perms=%d/%d exhaustive_subing=%lld/64016001 (0 viol)\n",
           perms7, perms7, sub7);

    if (!verify_mk4_witnesses(0, 0, &sh10, &sm10)) {
        printf("FAIL: MK4_WITNESSES\n");
        return 2;
    }
    printf("PART3_MK4_C99_PASS: W1(R=7)=-1 W2(R=5)=-1 sh=%lld/11531 (11530+empty) S3_perms=6/6 exhaustive_le2_subing=%lld/2205225 (0 viol)\n",
           sh10, sm10);

    printf("ALL PASS\n");
    return 0;
}
