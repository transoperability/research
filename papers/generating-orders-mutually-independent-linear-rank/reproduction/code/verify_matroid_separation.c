/*
 * Exact Matroid Rigidity & Helgason-Lovasz Dichotomy for
 * Generating-Order Linear Rank Inequalities (arXiv:2507.10709v2, Package #57)
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 * Standard: Float-Free ISO C99 (-std=c99 -O3 -Wall -Wextra -Werror -pedantic
 *           == -O1 -g -fsanitize=undefined, DIFF=0, --negative 4/4 CAUGHT RC=1).
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static const int PSI1_7[128] = {
    0, 2, 0, 2, 3, 5, 3, 5, 3, 5, 3, 5, 5, 7, 5, 7,
    3, 5, 3, 5, 6, 7, 6, 7, 6, 7, 6, 7, 8, 8, 8, 8,
    2, 3, 2, 3, 5, 6, 5, 6, 5, 6, 5, 6, 7, 8, 7, 8,
    5, 6, 5, 6, 7, 8, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8,
    3, 4, 3, 4, 5, 6, 5, 6, 5, 5, 5, 5, 7, 7, 7, 7,
    5, 6, 5, 6, 7, 8, 7, 8, 7, 7, 7, 7, 8, 8, 8, 8,
    4, 5, 4, 5, 6, 7, 6, 7, 6, 6, 6, 6, 8, 8, 8, 8,
    6, 7, 6, 7, 7, 8, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8
};

static const int PSI2_7[128] = {
    0, 2, 2, 3, 2, 3, 3, 4, 2, 4, 4, 5, 4, 5, 4, 5,
    2, 3, 3, 4, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5,
    2, 4, 4, 4, 4, 5, 5, 5, 4, 6, 6, 6, 6, 6, 6, 6,
    4, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6,
    2, 4, 4, 5, 4, 5, 5, 5, 4, 5, 6, 6, 6, 6, 6, 6,
    4, 5, 4, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6,
    4, 6, 6, 6, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6,
    6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6
};

static int popcnt_u32(uint32_t x) {
    int c = 0;
    while (x != 0U) {
        c += (int)(x & 1U);
        x >>= 1U;
    }
    return c;
}

static int m7(const char *s) {
    int res = 0;
    while (*s != '\0') {
        res |= 1 << (*s - '1');
        s++;
    }
    return res;
}

static int eval_new_fano_7(const int *r) {
    return r[m7("4")] + r[m7("6")] + r[m7("234")] + r[m7("135")] + r[m7("126")]
         + r[m7("367")] + r[m7("147")] + r[m7("257")]
         - r[m7("36")] - r[m7("14")] - r[m7("27")] - r[m7("456")]
         - r[m7("12357")] - r[m7("123467")];
}

static int eval_new_fano_decomp_7(const int *r) {
    return (r[m7("135")] + r[m7("257")] - r[m7("5")] - r[m7("12357")])
         + (r[m7("367")] + r[m7("12346")] - r[m7("36")] - r[m7("123467")])
         + (r[m7("126")] + r[m7("234")] - r[m7("2")] - r[m7("12346")])
         + (r[m7("4")] + r[m7("5")] + r[m7("6")] - r[m7("456")])
         + (r[m7("147")] - r[m7("14")])
         + (r[m7("2")] - r[m7("27")]);
}

static int eval_eq_fano_7(const int *r) {
    return r[m7("4")] + r[m7("6")] + r[m7("234")] + r[m7("135")] + r[m7("126")]
         + r[m7("367")] + r[m7("147")] + r[m7("257")]
         - r[m7("36")] - r[m7("14")] - r[m7("27")] - r[m7("456")]
         - r[m7("12347")] - r[m7("123567")];
}

static int eval_eq_fano_decomp_7(const int *r) {
    return (r[m7("234")] + r[m7("147")] - r[m7("4")] - r[m7("12347")])
         + (r[m7("135")] + r[m7("126")] - r[m7("1")] - r[m7("12356")])
         + (r[m7("367")] + r[m7("12356")] - r[m7("36")] - r[m7("123567")])
         + (r[m7("257")] - r[m7("27")])
         + (r[m7("1")] + r[m7("4")] - r[m7("14")])
         + (r[m7("4")] + r[m7("6")] - r[m7("456")]);
}

static int mk10_3(int a, int b, int c) { return (1 << a) | (1 << b) | (1 << c); }
static int mk10_2(int a, int b) { return (1 << a) | (1 << b); }
static int mk10_4(int a, int b, int c, int d) { return (1 << a) | (1 << b) | (1 << c) | (1 << d); }
static int mk10_5(int a, int b, int c, int d, int e) { return (1 << a) | (1 << b) | (1 << c) | (1 << d) | (1 << e); }

static void eval_10_all(const int *r, int *o0, int *o0d, int *nl, int *nld) {
    static const int As[3] = {0, 1, 2};
    static const int Bs[3] = {3, 4, 5};
    static const int Cs[3] = {6, 7, 8};
    int D = 9;
    int common = 4 * r[1 << D];
    int deltas = 0;
    int us = 0;
    int i;
    for (i = 0; i < 3; i++) {
        int i1 = (i + 1) % 3;
        int i2 = (i + 2) % 3;
        int a12c = r[mk10_3(As[i1], As[i2], Cs[i])];
        int b12c = r[mk10_3(Bs[i1], Bs[i2], Cs[i])];
        int abd = r[mk10_3(As[i], Bs[i], D)];
        int s5 = r[mk10_5(As[i1], As[i2], Bs[i1], Bs[i2], Cs[i])];
        int ad = r[mk10_2(As[i], D)];
        int bd = r[mk10_2(Bs[i], D)];
        int ci = r[1 << Cs[i]];
        common += 2 * a12c + 2 * b12c + 2 * abd - 2 * s5 - ad - bd - ci;
        deltas += a12c + b12c - ci - s5;
        us += abd + r[1 << D] - ad - bd;
    }
    *o0 = common - r[mk10_2(0, 3)] - r[mk10_4(1, 2, 4, 5)] - r[mk10_3(6, 7, 8)];
    *nl = common + r[mk10_2(6, 7)] - r[1 << 7] - r[mk10_3(2, 5, 6)]
        - r[mk10_4(0, 1, 3, 4)] - r[mk10_3(6, 7, 8)];

    {
        int mu_c = r[1 << 6] + r[1 << 7] + r[1 << 8] - r[mk10_3(6, 7, 8)];
        int t1 = r[mk10_3(0, 3, 9)] - r[mk10_2(0, 3)];
        int t23 = r[mk10_3(1, 4, 9)] + r[mk10_3(2, 5, 9)] - r[1 << 9] - r[mk10_4(1, 2, 4, 5)];
        *o0d = 2 * deltas + mu_c + t1 + t23 + 2 * r[1 << 9] + us;
    }
    {
        int c_sub = r[mk10_2(6, 7)] + r[1 << 8] - r[mk10_3(6, 7, 8)];
        int t3 = r[mk10_3(2, 5, 9)] - r[mk10_2(2, 5)];
        int s3 = r[mk10_2(2, 5)] + r[1 << 6] - r[mk10_3(2, 5, 6)];
        int t12 = r[mk10_3(0, 3, 9)] + r[mk10_3(1, 4, 9)] - r[1 << 9] - r[mk10_4(0, 1, 3, 4)];
        *nld = 2 * deltas + c_sub + t3 + s3 + t12 + 2 * r[1 << 9] + us;
    }
}

static int verify_part1_identities(int tamper) {
    uint32_t seed = 20261223U;
    int t, k;
    int r7[128];
    int r10[1024];
    for (t = 0; t < 16; t++) {
        for (k = 0; k < 128; k++) {
            seed = (seed * 1103515245U + 12345U) & 0x7FFFFFFFU;
            r7[k] = (int)(seed & 63U);
        }
        int nf = eval_new_fano_7(r7);
        int nfd = eval_new_fano_decomp_7(r7) + (tamper ? 1 : 0);
        int ef = eval_eq_fano_7(r7);
        int efd = eval_eq_fano_decomp_7(r7);
        if (nf != nfd || ef != efd) return 0;
    }
    for (t = 0; t < 8; t++) {
        int o0, o0d, nl, nld;
        for (k = 0; k < 1024; k++) {
            seed = (seed * 1103515245U + 12345U) & 0x7FFFFFFFU;
            r10[k] = (int)(seed & 63U);
        }
        eval_10_all(r10, &o0, &o0d, &nl, &nld);
        if (o0 != o0d || nl != nld) return 0;
    }
    return 1;
}

typedef struct {
    int cnt;
    uint16_t lines[16];
} LineSet;

static void close_lineset(LineSet *ls) {
    int changed = 1;
    int i, j;
    while (changed) {
        changed = 0;
        for (i = 0; i < ls->cnt; i++) {
            for (j = i + 1; j < ls->cnt; j++) {
                if (popcnt_u32((uint32_t)(ls->lines[i] & ls->lines[j])) >= 2) {
                    ls->lines[i] = (uint16_t)(ls->lines[i] | ls->lines[j]);
                    ls->lines[j] = ls->lines[ls->cnt - 1];
                    ls->cnt--;
                    changed = 1;
                    break;
                }
            }
            if (changed) break;
        }
    }
    /* insertion sort */
    for (i = 1; i < ls->cnt; i++) {
        uint16_t key = ls->lines[i];
        j = i - 1;
        while (j >= 0 && ls->lines[j] > key) {
            ls->lines[j + 1] = ls->lines[j];
            j--;
        }
        ls->lines[j + 1] = key;
    }
}

static int lineset_eq(const LineSet *a, const LineSet *b) {
    int i;
    if (a->cnt != b->cnt) return 0;
    for (i = 0; i < a->cnt; i++) {
        if (a->lines[i] != b->lines[i]) return 0;
    }
    return 1;
}

static int verify_part2_nd9_bfs(int tamper, int *out_total, int *out_viol, int *out_sep) {
    static LineSet states[512];
    int n_states = 0;
    int head = 0;
    int a, b, c, i, s_idx;
    uint16_t triples[120];
    int n_triples = 0;
    int r10[1024];

    for (a = 0; a < 10; a++) {
        for (b = a + 1; b < 10; b++) {
            for (c = b + 1; c < 10; c++) {
                triples[n_triples++] = (uint16_t)((1U << a) | (1U << b) | (1U << c));
            }
        }
    }

    states[0].cnt = 9;
    states[0].lines[0] = (uint16_t)mk10_3(9, 0, 3);
    states[0].lines[1] = (uint16_t)mk10_3(9, 1, 4);
    states[0].lines[2] = (uint16_t)mk10_3(9, 2, 5);
    states[0].lines[3] = (uint16_t)mk10_3(0, 1, 8);
    states[0].lines[4] = (uint16_t)mk10_3(0, 2, 7);
    states[0].lines[5] = (uint16_t)mk10_3(1, 2, 6);
    states[0].lines[6] = (uint16_t)mk10_3(3, 4, 8);
    states[0].lines[7] = (uint16_t)mk10_3(3, 5, 7);
    states[0].lines[8] = (uint16_t)mk10_3(4, 5, 6);
    close_lineset(&states[0]);
    n_states = 1;

    while (head < n_states) {
        LineSet cur = states[head++];
        for (i = 0; i < n_triples; i++) {
            uint16_t t = triples[i];
            int covered = 0;
            int k;
            for (k = 0; k < cur.cnt; k++) {
                if ((cur.lines[k] & t) == t) { covered = 1; break; }
            }
            if (covered) continue;
            LineSet nxt = cur;
            nxt.lines[nxt.cnt++] = t;
            close_lineset(&nxt);
            int full = 0;
            for (k = 0; k < nxt.cnt; k++) {
                if (nxt.lines[k] == 1023U) { full = 1; break; }
            }
            if (full) continue;
            int dup = 0;
            for (k = 0; k < n_states; k++) {
                if (lineset_eq(&states[k], &nxt)) { dup = 1; break; }
            }
            if (!dup && n_states < 512) {
                states[n_states++] = nxt;
            }
        }
    }

    *out_total = n_states;
    *out_viol = 0;
    *out_sep = 0;

    for (s_idx = 0; s_idx < n_states; s_idx++) {
        int S, k, o0, o0d, nl, nld;
        r10[0] = 0;
        for (S = 1; S < 1024; S++) {
            int bc = popcnt_u32((uint32_t)S);
            if (bc <= 2) {
                r10[S] = bc;
            } else {
                int in_l = 0;
                for (k = 0; k < states[s_idx].cnt; k++) {
                    if ((states[s_idx].lines[k] & (uint16_t)S) == (uint16_t)S) {
                        in_l = 1;
                        break;
                    }
                }
                r10[S] = in_l ? 2 : 3;
            }
        }
        eval_10_all(r10, &o0, &o0d, &nl, &nld);
        if (o0 != o0d || nl != nld) return 0;
        if (tamper && s_idx == 0) nl = 0;
        if (o0 < 0 && nl < 0) (*out_viol)++;
        if ((o0 < 0) != (nl < 0)) (*out_sep)++;
    }
    return (*out_total == 226 && *out_viol == 139 && *out_sep == 0);
}

static int verify_helgason_full_bitmask(const int *psi, int check_m1, int tamper,
                                        int *out_E, uint64_t *out_mono, uint64_t *out_subm) {
    int sizes[7];
    uint32_t block_mask[7];
    uint32_t union_mask[128];
    int E = 0;
    int i, j, J;
    for (i = 0; i < 7; i++) {
        sizes[i] = psi[1 << i];
        block_mask[i] = (((1U << sizes[i]) - 1U) << E);
        E += sizes[i];
    }
    *out_E = E;
    for (J = 0; J < 128; J++) {
        uint32_t um = 0U;
        for (i = 0; i < 7; i++) {
            if (J & (1 << i)) um |= block_mask[i];
        }
        union_mask[J] = um;
    }

    uint32_t N = 1U << E;
    uint8_t *rM = (uint8_t *)malloc((size_t)N);
    if (rM == NULL) return 0;

    uint32_t X;
    for (X = 0U; X < N; X++) {
        int best = E + 1;
        for (J = 0; J < 128; J++) {
            int val = psi[J] + popcnt_u32(X & (~union_mask[J]));
            if (val < best) best = val;
        }
        rM[X] = (uint8_t)best;
    }
    if (tamper) {
        rM[N - 1U] = (uint8_t)(rM[N - 1U] + 1U);
    }

    /* 1. Exact restriction on all 128 block unions */
    for (J = 0; J < 128; J++) {
        if ((int)rM[union_mask[J]] != psi[J]) {
            free(rM);
            return 0;
        }
    }
    if (rM[0] != 0) { free(rM); return 0; }

    /* 2. Direct full-bitmask 0/1 matroid axioms across ALL 2^E subsets */
    uint64_t mono_cnt = 0ULL;
    uint64_t subm_cnt = 0ULL;
    for (X = 0U; X < N; X++) {
        int rx = (int)rM[X];
        for (i = 0; i < E; i++) {
            if ((X & (1U << i)) != 0U) continue;
            int rxi = (int)rM[X | (1U << i)];
            int d = rxi - rx;
            mono_cnt++;
            if (d < 0 || d > 1) { free(rM); return 0; }
            for (j = i + 1; j < E; j++) {
                if ((X & (1U << j)) != 0U) continue;
                int rxj = (int)rM[X | (1U << j)];
                int rxij = (int)rM[X | (1U << i) | (1U << j)];
                subm_cnt++;
                if (rxi + rxj < rx + rxij) { free(rM); return 0; }
            }
        }
    }
    free(rM);
    *out_mono = mono_cnt;
    *out_subm = subm_cnt;

    /* 3. Verify target violation (-1) and all 5,040 S_7-permutations of opposite */
    int p[7] = {0, 1, 2, 3, 4, 5, 6};
    int target_val = check_m1 ? eval_new_fano_7(psi) : eval_eq_fano_7(psi);
    if (target_val != -1) return 0;

    for (;;) {
        int perm_psi[128];
        int m;
        for (m = 0; m < 128; m++) {
            int pm = 0;
            for (i = 0; i < 7; i++) {
                if (m & (1 << i)) pm |= (1 << p[i]);
            }
            perm_psi[m] = psi[pm];
        }
        int opp = check_m1 ? eval_eq_fano_7(perm_psi) : eval_new_fano_7(perm_psi);
        if (opp < 0) return 0;

        /* next_permutation on p[0..6] */
        int k = 5;
        while (k >= 0 && p[k] >= p[k + 1]) k--;
        if (k < 0) break;
        int l = 6;
        while (p[l] <= p[k]) l--;
        int tmp = p[k]; p[k] = p[l]; p[l] = tmp;
        int lo = k + 1, hi = 6;
        while (lo < hi) {
            tmp = p[lo]; p[lo] = p[hi]; p[hi] = tmp;
            lo++; hi--;
        }
    }
    return 1;
}

static int run_negative_controls(void) {
    int caught = 0;
    int tot, viol, sep, E;
    uint64_t mono, subm;
    if (!verify_part1_identities(1)) {
        caught++;
        printf("NEG1 CAUGHT: tampered 7-var decomposition identity rejected\n");
    }
    if (!verify_part2_nd9_bfs(1, &tot, &viol, &sep)) {
        caught++;
        printf("NEG2 CAUGHT: tampered ND9 eq:newlinrank=0 breaks 139-violator coincidence\n");
    }
    if (!verify_helgason_full_bitmask(PSI1_7, 1, 1, &E, &mono, &subm)) {
        caught++;
        printf("NEG3 CAUGHT: tampered M1 full-bitmask rank breaks restriction/submodularity\n");
    }
    if (!verify_helgason_full_bitmask(PSI2_7, 0, 1, &E, &mono, &subm)) {
        caught++;
        printf("NEG4 CAUGHT: tampered M2 full-bitmask rank breaks restriction/submodularity\n");
    }
    printf("NEGATIVE_CONTROLS: %d/4 CAUGHT\n", caught);
    return (caught == 4) ? 1 : 2;
}

int main(int argc, char **argv) {
    int tot, viol, sep, E1, E2;
    uint64_t mono1, subm1, mono2, subm2;
    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_controls();
    }
    int ok1 = verify_part1_identities(0);
    printf("PART1_IDENTITIES: ok=%d\n", ok1);
    int ok2 = verify_part2_nd9_bfs(0, &tot, &viol, &sep);
    printf("PART2_ND9_R3_BFS: ok=%d total=%d viol_both=%d sep=%d\n", ok2, tot, viol, sep);
    int ok3 = verify_helgason_full_bitmask(PSI1_7, 1, 0, &E1, &mono1, &subm1);
    printf("PART3_HELGASON_M1_FULL: ok=%d E=%d subsets=%u mono=%llu subm=%llu\n",
           ok3, E1, 1U << E1, (unsigned long long)mono1, (unsigned long long)subm1);
    int ok4 = verify_helgason_full_bitmask(PSI2_7, 0, 0, &E2, &mono2, &subm2);
    printf("PART4_HELGASON_M2_FULL: ok=%d E=%d subsets=%u mono=%llu subm=%llu\n",
           ok4, E2, 1U << E2, (unsigned long long)mono2, (unsigned long long)subm2);

    if (ok1 && ok2 && ok3 && ok4) {
        printf("ALL_PASS: FLOAT-FREE C99 VERIFIER COMPLETE\n");
        return 0;
    }
    return 1;
}
