/*
 * verify_quantum_capacity_2612_27233_floatfree.c
 * Strict ISO C99 integer-only independent verifier for Package #39.
 * Uses only exact 64-bit / 128-bit integer arithmetic.
 * Build: cc -std=c99 -O3 -Wall -Wextra -Werror ...
 * Sanitizer: cc -std=c99 -O1 -g -fsanitize=undefined -fno-sanitize-recover=all ...
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

static void check(int cond, const char *msg) {
    if (!cond) {
        fprintf(stderr, "FAIL: %s\n", msg);
        exit(1);
    }
}

static int popcount(uint32_t x) {
    int c = 0;
    while (x) {
        c += (int)(x & 1u);
        x >>= 1;
    }
    return c;
}

static int log2_exact(int v) {
    int k = 0;
    check(v > 0 && (v & (v - 1)) == 0, "not power of 2");
    while ((1 << k) < v) k++;
    return k;
}

/* Single-qubit Pauli symplectic pairing on F_2^2 = {0=I,1=X,2=Z,3=Y} */
static int pauli_symp(int a, int b) {
    int ax = a & 1, az = (a >> 1) & 1;
    int bx = b & 1, bz = (b >> 1) & 1;
    return (ax & bz) ^ (az & bx);
}

static int lift_L(int e) {
    int b1 = e & 1, b2 = (e >> 1) & 1, b3 = (e >> 2) & 1;
    int x = b1 ^ b2;
    int z = b2 ^ b3;
    return x | (z << 1);
}

static int dual_Lstar(int u) {
    static const int map[4] = {0, 6, 3, 5};
    return map[u & 3];
}

static int chi4(int alpha, int a) {
    int ax = a & 1, az = (a >> 1) & 1;
    int lx = alpha & 1, lz = (alpha >> 1) & 1;
    return ((ax & lx) ^ (az & lz)) ? -1 : 1;
}

int main(int argc, char **argv) {
    int neg = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg = 1;
    }

    /* 1. Exact algebraic brackets for q_c, q_s, pi_rep, and rho(pi_cert) */
    {
        i128 d = 300000;
        i128 t_hi = d - 4 * 6736;
        i128 t_lo = d - 4 * 6737;
        i128 d2 = d * d;
        i128 d4 = d2 * d2;
        i128 v_hi = (t_hi * t_hi + 2 * d2);
        i128 v_lo = (t_lo * t_lo + 2 * d2);
        check(v_hi * v_hi > 8 * d4, "qc_lower_bracket");
        check(v_lo * v_lo < 8 * d4, "qc_upper_bracket");

        /* New CSS certified threshold q_cert = 13287/100000 > 1.972 * q_c */
        int64_t q_cert_num = neg ? 13280 : 13287;
        check(q_cert_num * 1000 > 1972 * 6737, "css_ratio_gt_1972");

        /* rho(4429/50000) < 56847/100000 */
        i128 piN = 4429, piD = 50000, rN = 56847, rD = 100000;
        check(4 * piN * (piD - piN) * rD * rD < rN * rN * piD * piD, "rho_upper");

        /* Prior all-stabilizer threshold q_s in (6698/100000, 6699/100000) */
        i128 qsD = 100000, qsLo = 6698, qsHi = 6699;
        check(16 * qsLo * qsLo - 16 * qsLo * qsD + qsD * qsD > 0, "qs_lower");
        check(16 * qsHi * qsHi - 16 * qsHi * qsD + qsD * qsD < 0, "qs_upper");

        /* Theorem 2 golden-ratio witness at pi = 27/250: 4*pi*(1-pi) > (1-2*pi)^4 */
        i128 pwN = 27, pwD = 250, lamN = pwD - 2 * pwN;
        i128 lam4 = lamN * lamN * lamN * lamN;
        check(4 * pwN * (pwD - pwN) * pwD * pwD > lam4, "golden_ratio_witness");
    }

    /* 2. Exact 3-bit lift symplectic pairing & weight-2 & depolarizing polynomial */
    for (int e = 0; e < 8; e++) {
        for (int u = 0; u < 4; u++) {
            int lhs = pauli_symp(lift_L(e), u);
            int rhs = popcount((uint32_t)(e & dual_Lstar(u))) & 1;
            check(lhs == rhs, "lift_symp_pairing");
        }
    }
    for (int u = 1; u < 4; u++) {
        check(popcount((uint32_t)dual_Lstar(u)) == 2, "lift_weight_two");
    }
    for (int pN = 0; pN <= 100; pN++) {
        i128 D = 1000, p = pN, q = D - p;
        i128 prI = q * q * q + p * p * p;
        i128 prP = p * q * q + p * p * q;
        check(prI == D * D * D - 3 * p * q * D, "lift_depol_I");
        check(prP == p * q * D, "lift_depol_Pauli");
    }

    /* 3. Exact 4-ary Walsh-Hadamard & Theorem 4B coupled ODE conservation */
    for (int alpha = 1; alpha < 4; alpha++) {
        int s = chi4(alpha, 1) + chi4(alpha, 2) + chi4(alpha, 3);
        check(s == -1, "walsh_sum_nonzero");
    }
    for (int a = 0; a < 4; a++) {
        int s = chi4(1, a) + chi4(2, a) + chi4(3, a);
        check(s == (a == 0 ? 3 : -1), "walsh_orthogonality");
    }
    for (int64_t s = 1; s <= 500; s++) {
        i128 si = s;
        i128 sm1 = si - 1;
        i128 lhs = 4 * si + 6 * si * sm1 + sm1 * sm1 * sm1 * (si + 3);
        i128 rhs = si * si * si * si + 3 + 6 * sm1;
        check(lhs == rhs, "ode_conservation");
        i128 z_inf = 4 * si + 2 * si * sm1;
        i128 z_0 = 2 * (si * si + 1) + 2 * sm1;
        check(z_inf == z_0, "ode_bhat_match");
    }

    /* 4. Exhaustive erasure rank-nullity on [7,4] Hamming / [7,3] Simplex (128 masks) */
    {
        const uint32_t simplex7[8] = {0, 85, 102, 51, 120, 45, 30, 75};
        uint32_t hamming7[16];
        int hcnt = 0;
        for (uint32_t x = 0; x < 128; x++) {
            int ok = 1;
            for (int j = 0; j < 8; j++) {
                if (popcount(x & simplex7[j]) & 1) { ok = 0; break; }
            }
            if (ok) hamming7[hcnt++] = x;
        }
        check(hcnt == 16, "hamming7_size");
        for (uint32_t mask = 0; mask < 128; mask++) {
            int sup = 0;
            uint32_t comp = 127u ^ mask;
            for (int j = 0; j < 8; j++) {
                if ((simplex7[j] & comp) == 0) sup++;
            }
            uint8_t seen[128];
            memset(seen, 0, sizeof(seen));
            int img = 0;
            for (int j = 0; j < 16; j++) {
                uint32_t v = hamming7[j] & mask;
                if (!seen[v]) { seen[v] = 1; img++; }
            }
            check(log2_exact(img) + log2_exact(sup) == popcount(mask), "hamming7_rank_nullity");
        }
    }

    /* 5. Exhaustive symplectic erasure rank-nullity on [[5,1,3]] non-CSS code (32 masks) */
    {
        const uint8_t gens5[4][5] = {
            {1, 2, 2, 1, 0}, {0, 1, 2, 2, 1}, {1, 0, 1, 2, 2}, {2, 1, 0, 1, 2}
        };
        uint8_t S5[16][5];
        for (int m = 0; m < 16; m++) {
            for (int i = 0; i < 5; i++) {
                uint8_t val = 0;
                for (int b = 0; b < 4; b++) {
                    if ((m >> b) & 1) val ^= gens5[b][i];
                }
                S5[m][i] = val;
            }
        }
        /* S5^perp of size 64 */
        uint8_t S5p[64][5];
        int pcnt = 0;
        for (int code = 0; code < 1024; code++) {
            uint8_t v[5];
            int tmp = code;
            for (int i = 0; i < 5; i++) { v[i] = (uint8_t)(tmp & 3); tmp >>= 2; }
            int ok = 1;
            for (int g = 0; g < 4; g++) {
                int acc = 0;
                for (int i = 0; i < 5; i++) acc ^= pauli_symp(v[i], gens5[g][i]);
                if (acc) { ok = 0; break; }
            }
            if (ok) {
                for (int i = 0; i < 5; i++) S5p[pcnt][i] = v[i];
                pcnt++;
            }
        }
        check(pcnt == 64, "S5_perp_size");
        for (uint32_t mask = 0; mask < 32; mask++) {
            int sup = 0;
            for (int m = 0; m < 16; m++) {
                int ok = 1;
                for (int i = 0; i < 5; i++) {
                    if (!((mask >> i) & 1) && S5[m][i] != 0) { ok = 0; break; }
                }
                if (ok) sup++;
            }
            uint8_t seen[1024];
            memset(seen, 0, sizeof(seen));
            int img = 0;
            for (int j = 0; j < 64; j++) {
                int key = 0;
                for (int i = 0; i < 5; i++) {
                    if ((mask >> i) & 1) key = (key << 2) | S5p[j][i];
                }
                if (!seen[key]) { seen[key] = 1; img++; }
            }
            check(log2_exact(img) + log2_exact(sup) == 2 * popcount(mask), "S5_symp_rank_nullity");
        }
    }

    printf("ENTROPY_REACH_C99_FLOATFREE: PASS\n");
    printf("ALGEBRAIC_BRACKETS: q_c in (0.06736,0.06737), q_cert=0.13287 > 1.972*q_c, q_s in (0.06698,0.06699)\n");
    printf("GOLDEN_RATIO_WITNESS: pi=27/250 4*pi*(1-pi) > (1-2*pi)^4 PASS\n");
    printf("THREE_BIT_LIFT: 32/32 pairing, 3/3 wt=2, 101/101 depol polynomial PASS\n");
    printf("FOUR_ARY_ODE: 500/500 conservation & Bhattacharyya match PASS\n");
    printf("ERASURE_RANK_NULLITY: [7,4] Hamming 128/128 PASS | [[5,1,3]] non-CSS 32/32 PASS\n");
    return 0;
}
