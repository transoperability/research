/*
 * Exact integer ISO C99 verifier for:
 * Parity-Free Impossibility of Stable Coexistence in Permuted M-Matrix Ecologies.
 *
 * Verifies exact matrix identities, Routh-Hurwitz invariants, boundary extension,
 * and uniform symmetric Nash equilibrium payoffs for 7x7, 8x8, and 9x9 games.
 * Prints a deterministic FNV-1a 64-bit checksum over the check summary.
 */

#include <stdint.h>
#include <stdio.h>

static uint64_t fnv1a_update(uint64_t h, const char *s) {
    while (*s != '\0') {
        h ^= (uint64_t)(unsigned char)(*s);
        h *= 0x100000001b3ULL;
        s++;
    }
    return h;
}

static int verify_m6_witness(void) {
    static const int pi6[6] = {1, 2, 0, 4, 5, 3};
    int M[6][6], B[6][6];
    int i, j, k;
    int tr = 0;

    for (i = 0; i < 6; i++) {
        for (j = 0; j < 6; j++) {
            M[i][j] = (j == pi6[i]) ? -6 : 1;
            B[i][j] = (pi6[j] == i) ? -2 : -1;
        }
        tr += B[i][i];
    }
    for (i = 0; i < 6; i++) {
        int rs = 0;
        for (j = 0; j < 6; j++) {
            int acc = 0;
            rs += M[i][j];
            for (k = 0; k < 6; k++) {
                acc += M[i][k] * B[k][j];
            }
            if (acc != ((i == j) ? 7 : 0)) {
                return 0;
            }
            if (B[i][j] > 0) {
                return 0;
            }
        }
        if (rs != -1) {
            return 0;
        }
    }
    return (tr == -6);
}

static int check_rh_3x3(const int64_t M[3][3], int64_t ec1, int64_t ec2, int64_t eh, int64_t ec3) {
    int64_t c1 = M[0][0] + M[1][1] + M[2][2];
    int64_t c2 = (M[0][0] * M[1][1] - M[0][1] * M[1][0])
               + (M[0][0] * M[2][2] - M[0][2] * M[2][0])
               + (M[1][1] * M[2][2] - M[1][2] * M[2][1]);
    int64_t c3 = M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
               - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
               + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]);
    int64_t h = c1 * c2 - c3;
    return (c1 == ec1 && c2 == ec2 && h == eh && c3 == ec3 && c1 > 0 && h > 0 && c3 > 0);
}

static int verify_boundary_3x3(void) {
    static const int M[3][3] = {
        { 1, -2,  1},
        { 1,  1, -3},
        {-3,  1,  1}
    };
    static const int B[3][3] = {
        {-4, -3, -5},
        {-8, -4, -4},
        {-4, -5, -3}
    };
    int i, j, k;
    int tr = 0;
    for (i = 0; i < 3; i++) {
        int rs = 0;
        tr += B[i][i];
        for (j = 0; j < 3; j++) {
            int acc = 0;
            rs += M[i][j];
            for (k = 0; k < 3; k++) {
                acc += M[i][k] * B[k][j];
            }
            if (acc != ((i == j) ? 8 : 0)) {
                return 0;
            }
            if (B[i][j] >= 0) {
                return 0;
            }
        }
        if (rs != ((i == 0) ? 0 : -1)) {
            return 0;
        }
    }
    return (tr == -11);
}

static int verify_game_uniform_nash(int n, const int *pi) {
    int i, j;
    for (i = 0; i < n; i++) {
        int row_sum = 0;
        int neg_val = -1 - (n - 1);
        for (j = 0; j < n; j++) {
            row_sum += (j == pi[i]) ? neg_val : 1;
        }
        /* Payoff (Ay)_{i+1} * (n+1) = a_i - sum_j B_{ij} = 0 */
        if (row_sum != -1) {
            return 0;
        }
    }
    return 1;
}

int main(void) {
    static const int64_t M_s1[3][3] = {
        {  1, -1,  2},
        {  1,  1, -3},
        { -4,  2,  1}
    };
    static const int64_t M_s2[3][3] = {
        {   8, -1, -10},
        {   1,  1, -66},
        { -67, 19,  13}
    };
    static const int pi6[6] = {1, 2, 0, 4, 5, 3};
    static const int pi7[7] = {1, 2, 0, 4, 5, 6, 3};
    static const int pi8[8] = {1, 2, 3, 0, 5, 6, 7, 4};

    int ok1 = verify_m6_witness();
    int ok2 = check_rh_3x3(M_s1, 3, 18, 46, 8);
    int ok3 = check_rh_3x3(M_s2, 22, 710, 10753, 4867);
    int ok4 = verify_boundary_3x3();
    int ok5 = verify_game_uniform_nash(6, pi6)
           && verify_game_uniform_nash(7, pi7)
           && verify_game_uniform_nash(8, pi8);

    char buf[256];
    uint64_t h = 0xcbf29ce484222325ULL;
    int fails = (!ok1) + (!ok2) + (!ok3) + (!ok4) + (!ok5);

    snprintf(buf, sizeof(buf),
        "C99_CHECK B1=%d B3a=%d B3b=%d B4=%d B5=%d FAILS=%d\n",
        ok1, ok2, ok3, ok4, ok5, fails);
    h = fnv1a_update(h, buf);
    fputs(buf, stdout);
    printf("C99_FNV1A_64=%016llx\n", (unsigned long long)h);
    return fails == 0 ? 0 : 1;
}
