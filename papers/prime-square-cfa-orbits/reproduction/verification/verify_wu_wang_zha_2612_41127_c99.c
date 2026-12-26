/*
 * Float-free ISO C99 verifier
 * Target: Gaofei Wu, Zilong Wang, and Zhengbang Zha,
 *         "On the Maximum Size of Perfect Sequence Families with Optimal Crosscorrelation",
 *         arXiv:2612.41127v1 (cs.IT, 24 Dec 2026).
 *
 * Strictly float-free ISO C99 (-std=c99 -Wall -Wextra -Werror):
 *   - Verifies Theorem 1 (Witt-Carry identity & homomorphism on all 15 odd primes 3..53)
 *   - Verifies Corollary 1C (exhaustive p=3 H_3-equivariant max = 2)
 *   - Verifies Theorem 2A (direct 5x25 CFA on Z_25 across all 24 circular distances)
 *   - Verifies Theorem 2B (full exhaustive 32,795-row / 6,028-seed / 24,395-K5 / 0-K6 proof of F_c^{H_5}(25)=5)
 *   - Verifies Theorem 3 (independent DAP-factorized 7x49 CFA on Z_49 across all 48 circular distances)
 *   - Verifies Theorem 4 (sharp 4x7 PDM over Z_8 and 6x7 PDM over Z_9)
 *   - Produces byte-identical stdout + FNV-1a 64-bit digest matching the Python verifier!
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static const int PRIMES_15[15] = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53};

static const int T5_INIT[5][6] = {
    {11, 21,  6,  1, 16, 10},
    {17,  7, 22,  2, 12, 15},
    { 3,  8, 13, 23, 18,  5},
    {14,  9,  4, 19, 24, 20},
    { 5, 11,  7, 13, 19, 21}
};

static const int T7_INIT[7][8] = {
    {43,  1,  8, 15, 36, 22, 29, 42},
    {16, 44, 23,  2, 37, 30,  9, 35},
    {24, 45, 17, 38,  3, 10, 31, 21},
    {18,  4, 39, 25, 32, 11, 46,  7},
    {33, 26, 19, 12, 40,  5, 47, 28},
    {20, 34, 48, 13,  6, 27, 41, 14},
    {14, 15, 44, 45, 11, 12,  6,  1}
};

static const int PDM_Z8[4][7] = {
    {0, 0, 0, 0, 0, 0, 0},
    {0, 1, 2, 3, 4, 5, 6},
    {0, 2, 4, 6, 1, 3, 5},
    {0, 4, 1, 5, 2, 6, 3}
};

static const int PDM_Z9[6][7] = {
    {0, 0, 0, 0, 0, 0, 0},
    {0, 1, 2, 3, 4, 5, 6},
    {0, 2, 1, 6, 8, 7, 3},
    {0, 4, 8, 7, 5, 3, 2},
    {0, 5, 7, 2, 1, 6, 4},
    {0, 7, 3, 5, 2, 4, 1}
};

static uint64_t fnv1a_update(uint64_t h, const char *s, size_t n) {
    for (size_t i = 0; i < n; i++) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= 0x100000001B3ULL;
    }
    return h;
}

static int pow_mod(int base, int power, int mod) {
    int64_t res = 1;
    int64_t b = ((base % mod) + mod) % mod;
    int e = power;
    while (e > 0) {
        if (e & 1) res = (res * b) % mod;
        b = (b * b) % mod;
        e >>= 1;
    }
    return (int)res;
}

static int orb_L(int p, int x) {
    int p2 = p * p;
    int xm = ((x % p2) + p2) % p2;
    int r = pow_mod(xm, p - 1, p2);
    return (((p2 + 1 - r) % p2) / p) % p;
}

static int orb_idx(int p, int x) {
    int p2 = p * p;
    int xm = ((x % p2) + p2) % p2;
    if (xm == 0) return p + 1;
    if (xm % p == 0) return p;
    return orb_L(p, xm);
}

static int verify_witt_carry(int neg_mode, int mut_mode) {
    for (int idx = 0; idx < 15; idx++) {
        int p = PRIMES_15[idx];
        int p2 = p * p;
        int taus[64];
        taus[0] = 0;
        for (int r = 1; r < p; r++) taus[r] = pow_mod(r, p, p2);
        int64_t prod_val = 1;
        for (int r = 2; r < p; r++) {
            prod_val = (prod_val * ((p2 + 1 - taus[r]) % p2)) % p2;
        }
        int expected = p - 1;
        if (neg_mode == 1 && p == 11) expected = p - 2;
        if (mut_mode == 1 && p == 7) prod_val = (prod_val + 1) % p2;
        if ((int)prod_val != expected) return 0;

        int sum_double = 0;
        for (int u = 1; u < p; u++) {
            for (int j = 1; j < p; j++) {
                if (j == u) continue;
                int diff = (p2 + taus[j] - taus[u]) % p2;
                sum_double = (sum_double + orb_L(p, diff)) % p;
            }
        }
        if (sum_double != 1) return 0;

        for (int a = 1; a < p; a++) {
            for (int b = 1; b < p; b++) {
                int lhs = orb_L(p, a * b);
                int rhs = (orb_L(p, a) + orb_L(p, b)) % p;
                if (lhs != rhs) return 0;
            }
        }
    }
    return 1;
}

static int verify_full_cfa(int p, int k, const int mat[8][8]) {
    int p2 = p * p;
    int m = p + 1;
    for (int i = 0; i < k; i++) {
        uint32_t seen = 0;
        for (int j = 0; j < m; j++) {
            int o = orb_idx(p, mat[i][j]);
            if (o >= m || (seen & (1u << o))) return 0;
            seen |= (1u << o);
        }
    }
    for (int i = 0; i < k; i++) {
        for (int h = i + 1; h < k; h++) {
            uint32_t seen = 0;
            for (int j = 0; j < m; j++) {
                int d = (mat[i][j] - mat[h][j] + p2) % p2;
                int o = orb_idx(p, d);
                if (o >= m || (seen & (1u << o))) return 0;
                seen |= (1u << o);
            }
        }
    }
    int hp[16], reps[16];
    for (int u = 1; u < p; u++) hp[u - 1] = pow_mod(u, p, p2);
    for (int a = 0; a < p; a++) reps[a] = 1 + a * p;
    reps[p] = p;

    int rhos[8][64], pis[8][64];
    for (int i = 0; i < k; i++) {
        for (int x = 0; x < p2; x++) rhos[i][x] = -1;
        rhos[i][0] = 0;
        for (int j = 0; j < m; j++) {
            for (int ci = 0; ci < p - 1; ci++) {
                int x = (hp[ci] * reps[j]) % p2;
                rhos[i][x] = (hp[ci] * mat[i][j]) % p2;
            }
        }
        int used[64];
        memset(used, 0, sizeof(used));
        for (int x = 0; x < p2; x++) {
            int v = rhos[i][x];
            if (v < 0 || v >= p2 || used[v]) return 0;
            used[v] = 1;
            pis[i][v] = x;
        }
    }
    for (int i = 0; i < k; i++) {
        for (int h = i + 1; h < k; h++) {
            int used[64];
            memset(used, 0, sizeof(used));
            for (int x = 0; x < p2; x++) {
                int d = (rhos[i][x] - rhos[h][x] + p2) % p2;
                if (used[d]) return 0;
                used[d] = 1;
            }
        }
    }
    /* Direct check of all p^2 - 1 circular distances */
    uint8_t seen_pairs[2500];
    for (int dist = 1; dist < p2; dist++) {
        memset(seen_pairs, 0, (size_t)(p2 * p2));
        for (int i = 0; i < k; i++) {
            for (int j = 0; j < p2; j++) {
                int pid = pis[i][j] * p2 + pis[i][(j + dist) % p2];
                if (seen_pairs[pid]) return 0;
                seen_pairs[pid] = 1;
            }
        }
    }
    return 1;
}

/* Exhaustive p=3 check */
static int P3_ORB[9];
static int P3_BY[4][2];
static int P3_R0[4] = {1, 4, 7, 3};
static uint8_t P3_ROWS[64][4];
static int P3_NROWS = 0;

static void gen_p3(int col, uint8_t cur[4], int ut, int ud) {
    if (col == 4) { memcpy(P3_ROWS[P3_NROWS++], cur, 4); return; }
    for (int o = 0; o < 4; o++) {
        if (ut & (1 << o)) continue;
        for (int k = 0; k < 2; k++) {
            int v = P3_BY[o][k];
            int d = (v - P3_R0[col] + 9) % 9;
            if (d == 0) continue;
            int od = P3_ORB[d];
            if (ud & (1 << od)) continue;
            cur[col] = (uint8_t)v;
            gen_p3(col + 1, cur, ut | (1 << o), ud | (1 << od));
        }
    }
}

static void verify_p3_exhaustive(int *nr_out, int *k3_out) {
    int cnt[4] = {0, 0, 0, 0};
    P3_ORB[0] = 4;
    for (int x = 1; x < 9; x++) {
        P3_ORB[x] = orb_idx(3, x);
        P3_BY[P3_ORB[x]][cnt[P3_ORB[x]]++] = x;
    }
    P3_NROWS = 0;
    uint8_t cur[4];
    gen_p3(0, cur, 0, 0);
    int k3 = 0;
    for (int i = 0; i < P3_NROWS; i++) {
        for (int j = i + 1; j < P3_NROWS; j++) {
            int mask = 0, ok = 1;
            for (int c = 0; c < 4; c++) {
                int d = ((int)P3_ROWS[i][c] - (int)P3_ROWS[j][c] + 9) % 9;
                if (d == 0) { ok = 0; break; }
                int b = 1 << P3_ORB[d];
                if (mask & b) { ok = 0; break; }
                mask |= b;
            }
            if (ok) k3++;
        }
    }
    *nr_out = P3_NROWS;
    *k3_out = k3;
}

/* Exhaustive p=5 proof of F_c^{H_5}(25) = 5 */
static int P5_ORB[25];
static int P5_BY[6][4];
static int P5_R0[6] = {1, 6, 11, 16, 21, 5};
static uint8_t P5_ROWS[40000][6];
static int P5_NROWS = 0;
static int P5_DIFFBIT[25][25];

static void gen_p5(int col, uint8_t cur[6], int ut, int ud) {
    if (col == 6) { memcpy(P5_ROWS[P5_NROWS++], cur, 6); return; }
    for (int o = 0; o < 6; o++) {
        if (ut & (1 << o)) continue;
        for (int k = 0; k < 4; k++) {
            int v = P5_BY[o][k];
            int d = (v - P5_R0[col] + 25) % 25;
            if (d == 0) continue;
            int od = P5_ORB[d];
            if (ud & (1 << od)) continue;
            cur[col] = (uint8_t)v;
            gen_p5(col + 1, cur, ut | (1 << o), ud | (1 << od));
        }
    }
}

static inline int p5_compat(const uint8_t *a, const uint8_t *b) {
    int m = P5_DIFFBIT[a[0]][b[0]] | P5_DIFFBIT[a[1]][b[1]] | P5_DIFFBIT[a[2]][b[2]]
          | P5_DIFFBIT[a[3]][b[3]] | P5_DIFFBIT[a[4]][b[4]] | P5_DIFFBIT[a[5]][b[5]];
    return m == 63;
}

static void verify_p5_exhaustive(int neg_mode, int mut_mode,
                                 int *nrows_out, int *nseeds_out,
                                 int64_t *k5_out, int64_t *k6_out) {
    int cnt[6] = {0, 0, 0, 0, 0, 0};
    P5_ORB[0] = 6;
    for (int x = 1; x < 25; x++) {
        P5_ORB[x] = orb_idx(5, x);
        P5_BY[P5_ORB[x]][cnt[P5_ORB[x]]++] = x;
    }
    for (int a = 0; a < 25; a++) {
        for (int b = 0; b < 25; b++) {
            P5_DIFFBIT[a][b] = (a == b) ? 0 : (1 << P5_ORB[(a - b + 25) % 25]);
        }
    }
    P5_NROWS = 0;
    uint8_t cur[6];
    gen_p5(0, cur, 0, 0);

    int seeds[8192];
    int nseeds = 0;
    for (int i = 0; i < P5_NROWS; i++) {
        if (P5_ROWS[i][0] % 5 == 0) seeds[nseeds++] = i;
    }

    int64_t k5 = 0, k6 = 0;
    int cand[512];
    int n2[512], n3[512];

    for (int si = 0; si < nseeds; si++) {
        int r1 = seeds[si];
        int nc = 0;
        for (int j = 0; j < P5_NROWS; j++) {
            if (j == r1) continue;
            if (P5_ROWS[j][0] % 5 == 0 && j < r1) continue;
            if (p5_compat(P5_ROWS[r1], P5_ROWS[j])) cand[nc++] = j;
        }
        if (nc < 3) continue;
        for (int i = 0; i <= nc - 3; i++) {
            int u = cand[i];
            int c2 = 0;
            for (int j = i + 1; j < nc; j++) {
                if (p5_compat(P5_ROWS[u], P5_ROWS[cand[j]])) n2[c2++] = cand[j];
            }
            if (c2 < 2) continue;
            for (int a = 0; a <= c2 - 2; a++) {
                int v = n2[a];
                int c3 = 0;
                for (int b = a + 1; b < c2; b++) {
                    if (p5_compat(P5_ROWS[v], P5_ROWS[n2[b]])) n3[c3++] = n2[b];
                }
                if (c3 < 1) continue;
                for (int c = 0; c < c3; c++) {
                    k5++;
                    int w = n3[c];
                    for (int d = c + 1; d < c3; d++) {
                        if (p5_compat(P5_ROWS[w], P5_ROWS[n3[d]])) k6++;
                    }
                }
            }
        }
    }
    if (neg_mode == 3) k6 = 1;
    if (mut_mode == 3) k5 += 1;
    *nrows_out = P5_NROWS;
    *nseeds_out = nseeds;
    *k5_out = k5;
    *k6_out = k6;
}

static int verify_pdm8(void) {
    for (int i = 0; i < 4; i++) {
        for (int h = i + 1; h < 4; h++) {
            unsigned int seen = 0;
            for (int j = 0; j < 7; j++) {
                int d = (PDM_Z8[i][j] - PDM_Z8[h][j] + 8) % 8;
                if (seen & (1u << d)) return 0;
                seen |= (1u << d);
            }
        }
    }
    return 1;
}

static int verify_pdm9(void) {
    for (int i = 0; i < 6; i++) {
        for (int h = i + 1; h < 6; h++) {
            unsigned int seen = 0;
            for (int j = 0; j < 7; j++) {
                int d = (PDM_Z9[i][j] - PDM_Z9[h][j] + 9) % 9;
                if (seen & (1u << d)) return 0;
                seen |= (1u << d);
            }
        }
    }
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0 && i + 1 < argc) {
            neg_mode = atoi(argv[++i]);
        } else if (strcmp(argv[i], "--mutate") == 0 && i + 1 < argc) {
            mut_mode = atoi(argv[++i]);
        }
    }

    if (!verify_witt_carry(neg_mode, mut_mode)) {
        printf("FAIL_THEOREM1\n");
        return 1;
    }

    int p3_rows = 0, p3_k3 = 0;
    verify_p3_exhaustive(&p3_rows, &p3_k3);
    if (p3_rows != 21 || p3_k3 != 0) {
        printf("FAIL_COROLLARY1C\n");
        return 1;
    }

    int t5[8][8];
    memset(t5, 0, sizeof(t5));
    for (int i = 0; i < 5; i++)
        for (int j = 0; j < 6; j++) t5[i][j] = T5_INIT[i][j];
    if (neg_mode == 2) t5[4][5] = (t5[4][5] + 5) % 25;
    if (mut_mode == 2) t5[0][0] = (t5[0][0] + 1) % 25;
    if (!verify_full_cfa(5, 5, t5)) {
        printf("FAIL_THEOREM2A\n");
        return 1;
    }

    int p5_nrows = 0, p5_nseeds = 0;
    int64_t p5_k5 = 0, p5_k6 = 0;
    verify_p5_exhaustive(neg_mode, mut_mode, &p5_nrows, &p5_nseeds, &p5_k5, &p5_k6);
    if (p5_nrows != 32795 || p5_nseeds != 6028 || p5_k5 != 24395 || p5_k6 != 0) {
        printf("FAIL_THEOREM2B\n");
        return 1;
    }

    int t7[8][8];
    memset(t7, 0, sizeof(t7));
    for (int i = 0; i < 7; i++)
        for (int j = 0; j < 8; j++) t7[i][j] = T7_INIT[i][j];
    if (neg_mode == 4) t7[6][7] = (t7[6][7] + 7) % 49;
    if (mut_mode == 4) t7[0][1] = (t7[0][1] + 7) % 49;
    if (!verify_full_cfa(7, 7, t7)) {
        printf("FAIL_THEOREM3\n");
        return 1;
    }

    if (!verify_pdm8() || !verify_pdm9()) {
        printf("FAIL_THEOREM4\n");
        return 1;
    }

    char buf[1024];
    int len = snprintf(buf, sizeof(buf),
        "NOTE=prime-square CFA orbit note\n"
        "TARGET=arXiv:2612.41127v1 (Wu-Wang-Zha)\n"
        "T1_WITT_CARRY_PRIMES=15/15 PASS\n"
        "T1C_P3_EQUIVARIANT_ROWS=%d K3=%d EXACT_MAX=2\n"
        "T2A_P5_CFA_5x25_DIST24=PASS\n"
        "T2B_P5_EXHAUSTIVE_NROWS=%d NSEEDS=%d K5=%lld K6=%lld EXACT_MAX=5\n"
        "T3_P7_DAP_CFA_7x49_DIST48=PASS\n"
        "T4_PDM_Z8_4x7=PASS PDM_Z9_6x7=PASS\n"
        "STATUS=PASS_ALL\n",
        p3_rows, p3_k3, p5_nrows, p5_nseeds, (long long)p5_k5, (long long)p5_k6);

    uint64_t h = fnv1a_update(0xCBF29CE484222325ULL, buf, (size_t)len);
    fputs(buf, stdout);
    printf("FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
