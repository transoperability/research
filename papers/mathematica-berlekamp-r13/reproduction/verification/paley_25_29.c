/* Exact 2^{n-1} global-sign-reduced Gale-Berlekamp verifier for Paley-28[:25,:25] and Paley-32[:29,:29] */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <time.h>

static void build_paley28(int H[28][28]) {
    int mul[27][27], add[27][27], neg[27], chi[27];
    for (int i = 0; i < 27; i++) {
        int a0 = i % 3, a1 = (i / 3) % 3, a2 = (i / 9) % 3;
        for (int j = 0; j < 27; j++) {
            int b0 = j % 3, b1 = (j / 3) % 3, b2 = (j / 9) % 3;
            add[i][j] = ((a0 + b0) % 3) + 3 * ((a1 + b1) % 3) + 9 * ((a2 + b2) % 3);
            int c0 = a0*b0, c1 = a0*b1 + a1*b0, c2 = a0*b2 + a1*b1 + a2*b0;
            int c3 = a1*b2 + a2*b1, c4 = a2*b2;
            c1 += c3; c0 += 2*c3;
            c2 += c4; c1 += 2*c4;
            mul[i][j] = (c0 % 3) + 3 * (c1 % 3) + 9 * (c2 % 3);
        }
    }
    for (int i = 0; i < 27; i++) chi[i] = -1;
    chi[0] = 0;
    for (int i = 1; i < 27; i++) chi[mul[i][i]] = 1;
    for (int i = 0; i < 27; i++)
        for (int j = 0; j < 27; j++)
            if (add[i][j] == 0) neg[i] = j;
    H[0][0] = 1;
    for (int j = 0; j < 27; j++) { H[0][j+1] = 1; H[j+1][0] = -1; }
    for (int i = 0; i < 27; i++)
        for (int j = 0; j < 27; j++)
            H[i+1][j+1] = (i == j) ? 1 : chi[add[i][neg[j]]];
}

static void build_paley32(int H[32][32]) {
    int chi[31];
    for (int i = 0; i < 31; i++) chi[i] = -1;
    chi[0] = 0;
    for (int i = 1; i < 31; i++) chi[(i * i) % 31] = 1;
    H[0][0] = 1;
    for (int j = 0; j < 31; j++) { H[0][j+1] = 1; H[j+1][0] = -1; }
    for (int i = 0; i < 31; i++)
        for (int j = 0; j < 31; j++)
            H[i+1][j+1] = (i == j) ? 1 : chi[(i - j + 31) % 31];
}

static int check_hadamard(int n, int H[32][32]) {
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            int s = 0;
            for (int k = 0; k < n; k++) s += H[i][k] * H[j][k];
            if (s != 0) return 0;
        }
    return 1;
}

static int exact_eval(int n, int A[32][32]) {
    int col[32], x[32];
    for (int j = 0; j < n; j++) {
        int s = 0;
        for (int i = 0; i < n; i++) s += A[i][j];
        col[j] = s;
    }
    for (int i = 0; i < n; i++) x[i] = 1;
    int max_f = 0;
    for (int j = 0; j < n; j++) max_f += (col[j] < 0 ? -col[j] : col[j]);
    uint32_t prev_g = 0;
    uint32_t limit = 1u << (n - 1);
    for (uint32_t m = 1; m < limit; m++) {
        uint32_t g = m ^ (m >> 1);
        int bit = __builtin_ctz(g ^ prev_g);
        prev_g = g;
        int delta = -2 * x[bit];
        x[bit] = -x[bit];
        int f = 0;
        for (int j = 0; j < n; j++) {
            col[j] += delta * A[bit][j];
            int v = col[j];
            f += (v < 0 ? -v : v);
        }
        if (f > max_f) max_f = f;
    }
    return (n * n - max_f) / 2;
}

int main(void) {
    int H28[28][28], H32[32][32], tmp[32][32];
    build_paley28(H28);
    for (int i = 0; i < 28; i++)
        for (int j = 0; j < 28; j++) tmp[i][j] = H28[i][j];
    if (!check_hadamard(28, tmp)) return 1;
    int r25 = exact_eval(25, tmp);

    build_paley32(H32);
    if (!check_hadamard(32, H32)) return 1;
    int r29 = exact_eval(29, H32);

    printf("PALEY28_25 R25>=%d G25<=%d\n", r25, 625 - 2*r25);
    printf("PALEY32_29 R29>=%d G29<=%d\n", r29, 841 - 2*r29);
    return (r25 == 251 && r29 == 343) ? 0 : 1;
}
