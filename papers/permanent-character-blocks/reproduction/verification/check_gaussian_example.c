/*
 * verify_lavi_gen_quad.c — Strict C99 Exact Gaussian-Integer Z[i] Verifier (0 floats)
 * Compile: clang -O3 -std=c99 -Wall -Wextra -Werror verify_lavi_gen_quad.c -o /tmp/verify_lavi_gen_quad
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct {
    int64_t re;
    int64_t im;
} zi;

static zi zi_add(zi a, zi b) { zi r = {a.re + b.re, a.im + b.im}; return r; }
static zi zi_mul(zi a, zi b) {
    zi r = {a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re};
    return r;
}
static zi zi_conj(zi a) { zi r = {a.re, -a.im}; return r; }
static int64_t zi_norm2(zi a) { return a.re * a.re + a.im * a.im; }

/* Permutation table generation */
static void gen_perms(int n, int perms[][6], int *count) {
    int p[6] = {0,1,2,3,4,5};
    int c[6] = {0,0,0,0,0,0};
    int idx = 0;
    for (int k = 0; k < n; k++) perms[idx][k] = p[k];
    idx++;
    int i = 0;
    while (i < n) {
        if (c[i] < i) {
            int swap_i = (i % 2 == 0) ? 0 : c[i];
            int tmp = p[swap_i]; p[swap_i] = p[i]; p[i] = tmp;
            for (int k = 0; k < n; k++) perms[idx][k] = p[k];
            idx++;
            c[i]++;
            i = 0;
        } else {
            c[i] = 0;
            i++;
        }
    }
    *count = idx;
}

static int find_perm(int n, int perms[][6], int N, const int *q) {
    for (int i = 0; i < N; i++) {
        int ok = 1;
        for (int k = 0; k < n; k++) if (perms[i][k] != q[k]) { ok = 0; break; }
        if (ok) return i;
    }
    return -1;
}

static int parity_perm(int n, const int *p) {
    int vis[6] = {0};
    int cyc = 0;
    for (int i = 0; i < n; i++) {
        if (!vis[i]) {
            int j = i, len = 0;
            while (!vis[j]) { vis[j] = 1; j = p[j]; len++; }
            cyc += (len - 1);
        }
    }
    return cyc % 2;
}

/* Check 1: Exact n=5 Complex Rank-2 POT Violation in Z[i] */
static int check_n5_rank2_pot_obstruction(void) {
    int perms5[120][6];
    int N5 = 0;
    gen_perms(5, perms5, &N5);
    int mul5[120][120];
    int inv5[120];
    for (int i = 0; i < N5; i++) {
        int ip[6] = {0};
        for (int k = 0; k < 5; k++) ip[perms5[i][k]] = k;
        inv5[i] = find_perm(5, perms5, N5, ip);
        for (int j = 0; j < N5; j++) {
            int pq[6];
            for (int k = 0; k < 5; k++) pq[k] = perms5[i][perms5[j][k]];
            mul5[i][j] = find_perm(5, perms5, N5, pq);
        }
    }
    /* Wait: gen_perms(5) uses Heap's order, whereas Python itertools uses lex order!
     * To match the lexicographic vr witness, sort perms5 lexicographically! */
    for (int i = 0; i < N5; i++) {
        for (int j = i + 1; j < N5; j++) {
            int cmp = 0;
            for (int k = 0; k < 5; k++) {
                if (perms5[i][k] != perms5[j][k]) { cmp = (perms5[i][k] > perms5[j][k]) ? 1 : -1; break; }
            }
            if (cmp > 0) {
                for (int k = 0; k < 5; k++) { int t = perms5[i][k]; perms5[i][k] = perms5[j][k]; perms5[j][k] = t; }
            }
        }
    }
    for (int i = 0; i < N5; i++) {
        int ip[6] = {0};
        for (int k = 0; k < 5; k++) ip[perms5[i][k]] = k;
        inv5[i] = find_perm(5, perms5, N5, ip);
        for (int j = 0; j < N5; j++) {
            int pq[6];
            for (int k = 0; k < 5; k++) pq[k] = perms5[i][perms5[j][k]];
            mul5[i][j] = find_perm(5, perms5, N5, pq);
        }
    }

    zi Xr[5][2] = {
        {{-5, -1}, {-2,  1}},
        {{-4,  1}, { 3,  3}},
        {{-2,  2}, { 0,  6}},
        {{-3,  0}, { 4, -2}},
        {{ 1, -5}, { 4,  0}}
    };
    zi A[5][5];
    for (int i = 0; i < 5; i++) {
        for (int j = 0; j < 5; j++) {
            zi s = {0, 0};
            for (int r = 0; r < 2; r++) s = zi_add(s, zi_mul(Xr[i][r], zi_conj(Xr[j][r])));
            A[i][j] = s;
        }
    }
    zi a[120];
    zi perA = {0, 0};
    for (int s = 0; s < 120; s++) {
        zi prod = {1, 0};
        for (int i = 0; i < 5; i++) prod = zi_mul(prod, A[i][perms5[s][i]]);
        a[s] = prod;
        perA = zi_add(perA, prod);
    }
    static const int64_t vr_re[120] = {
        0, 0, 1, -3, 1, -3, 1, -1, 2, -4, 0, -3, -1, 0, -1, 1, 0, 1, -1, 3,
        0, 2, 3, 1, 1, 0, 2, -3, 0, -3, 0, 1, 1, -3, 2, -3, -1, 3, -1, 1,
        3, 1, -2, 1, -2, 2, 1, 1, 1, 0, 2, -3, 0, -3, -1, 3, 0, -2, 3, -3,
        -2, 3, -2, 1, 3, 0, -2, 0, -2, 2, 0, 2, 0, 0, 0, 0, -1, 0, -1, 3,
        0, 1, 2, 0, 0, 2, 0, 0, 2, 0, -1, -3, -1, -1, -2, -1, 1, 2, 1, 2,
        1, 2, 0, 0, 0, 1, -1, 1, -1, 1, -1, 1, -1, 1, -2, -1, -3, -1, -2, -1
    };
    static const int64_t vr_im[120] = {
        0, 1, 0, -1, 1, -1, 1, -1, 1, -2, -1, -1, 1, -2, 1, 0, 0, 1, 1, 0,
        1, -1, 1, 0, -1, 2, -1, 0, 1, -1, 1, 0, 0, -1, 0, -1, 1, -1, 1, 1,
        0, 2, 0, -1, 1, -2, 1, -1, 0, 0, -1, -1, -1, -1, 1, 0, 0, -1, 0, 0,
        1, -1, 1, -2, 0, 0, 1, 0, 2, 0, 2, 1, -1, 1, -2, 3, -1, 2, -1, 1,
        -1, 2, 0, 2, -1, 1, -1, 0, 0, -1, -1, -1, 0, -2, -1, -2, -1, 2, -1, 1,
        1, 0, -2, 1, -2, 1, 0, 0, 0, 2, -1, 3, 0, 2, -1, -1, -1, -1, -2, 0
    };
    int64_t v_norm2 = 0;
    zi rq = {0, 0};
    for (int i = 0; i < 120; i++) {
        zi vi = {vr_re[i], vr_im[i]};
        v_norm2 += zi_norm2(vi);
        zi row = {0, 0};
        for (int j = 0; j < 120; j++) {
            zi vj = {vr_re[j], vr_im[j]};
            int idx = mul5[i][inv5[j]];
            row = zi_add(row, zi_mul(a[idx], vj));
        }
        rq = zi_add(rq, zi_mul(zi_conj(vi), row));
    }
    int64_t rhs = v_norm2 * perA.re;
    int ok = (perA.im == 0 && perA.re == 399667104 && v_norm2 == 510 &&
              rq.im == 0 && rq.re == 203974392992 && rq.re > rhs);
    printf("C_CHECK_1_N5_RANK2_POT_OBSTRUCTION=%s perA=%lld v_norm2=%lld rq=%lld rhs=%lld gap=%lld\n",
           ok ? "PASS" : "FAIL", (long long)perA.re, (long long)v_norm2,
           (long long)rq.re, (long long)rhs, (long long)(rq.re - rhs));
    return ok;
}

/* Check 2: Order-6 H-Automorphism Parseval Equality & Pinching Inequality (C_4 in S_6 on Z[i]) */
static int check_n6_pinching_and_c4_aut(void) {
    int perms6[720][6];
    int N6 = 0;
    gen_perms(6, perms6, &N6);
    static int mul6[720][720];
    int inv6[720];
    for (int i = 0; i < N6; i++) {
        int ip[6] = {0};
        for (int k = 0; k < 6; k++) ip[perms6[i][k]] = k;
        inv6[i] = find_perm(6, perms6, N6, ip);
        for (int j = 0; j < N6; j++) {
            int pq[6];
            for (int k = 0; k < 6; k++) pq[k] = perms6[i][perms6[j][k]];
            mul6[i][j] = find_perm(6, perms6, N6, pq);
        }
    }
    /* C_4 embedded on {0,1,2,3}, fixing 4,5 */
    int c4_elems[4];
    int g0[6] = {0,1,2,3,4,5}, g1[6] = {1,2,3,0,4,5}, g2[6] = {2,3,0,1,4,5}, g3[6] = {3,0,1,2,4,5};
    c4_elems[0] = find_perm(6, perms6, N6, g0);
    c4_elems[1] = find_perm(6, perms6, N6, g1);
    c4_elems[2] = find_perm(6, perms6, N6, g2);
    c4_elems[3] = find_perm(6, perms6, N6, g3);

    /* Characters of C_4: chi_k(g^m) = i^(k*m) */
    zi chi[4][4];
    zi pow_i[4] = {{1,0},{0,1},{-1,0},{0,-1}};
    for (int k = 0; k < 4; k++)
        for (int m = 0; m < 4; m++)
            chi[k][m] = pow_i[(k * m) % 4];

    /* Build C_4-invariant integer PSD matrix A_inv (4x4 circulant block + 2x2 PSD block):
     * Top-left 4x4 circulant with [3, 1, 0, 1] (evals: 5, 3, 1, 3 >= 0)
     * Bottom-right 2x2 [[2, 1], [1, 2]] (evals: 3, 1 >= 0) */
    zi A_inv[6][6] = {{{0,0}}};
    int c4row[4] = {3, 1, 0, 1};
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            A_inv[i][j].re = c4row[(j - i + 4) % 4];
    A_inv[4][4].re = 2; A_inv[4][5].re = 1;
    A_inv[5][4].re = 1; A_inv[5][5].re = 2;

    zi a_inv[720];
    int64_t chol_inv = 0;
    for (int s = 0; s < 720; s++) {
        zi p = {1, 0};
        for (int i = 0; i < 6; i++) p = zi_mul(p, A_inv[i][perms6[s][i]]);
        a_inv[s] = p;
        chol_inv += zi_norm2(p);
    }
    /* Compute sum_k (1^2 / 4) * C_{C4, chi_k}(A_inv) * 16 (multiply by |H|^2=16 so exact integers!) */
    int64_t sum_scaled = 0;
    for (int k = 0; k < 4; k++) {
        zi L[720], R[720];
        for (int t = 0; t < 720; t++) {
            zi s = {0,0};
            for (int u = 0; u < 4; u++) s = zi_add(s, zi_mul(zi_conj(chi[k][u]), a_inv[mul6[c4_elems[u]][t]]));
            L[t] = s;
        }
        for (int t = 0; t < 720; t++) {
            zi s = {0,0};
            for (int v = 0; v < 4; v++) s = zi_add(s, zi_mul(zi_conj(chi[k][v]), L[mul6[t][c4_elems[v]]]));
            R[t] = s;
        }
        zi tot = {0,0};
        for (int s = 0; s < 720; s++) tot = zi_add(tot, zi_mul(a_inv[s], R[inv6[s]]));
        /* (1/4) * C = tot / 16 */
        sum_scaled += tot.re;
    }
    int eq_ok = (sum_scaled == 16 * chol_inv);

    /* Non-invariant integer PSD matrix A_gen = X X^* breaking C_4 invariance */
    zi Xg[6][2] = {{{2,0},{0,1}}, {{1,1},{1,0}}, {{0,2},{1,-1}}, {{1,0},{2,0}}, {{1,-1},{0,1}}, {{2,1},{1,1}}};
    zi A_gen[6][6];
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++) {
            zi s = {0,0};
            for (int r = 0; r < 2; r++) s = zi_add(s, zi_mul(Xg[i][r], zi_conj(Xg[j][r])));
            A_gen[i][j] = s;
        }
    zi a_gen[720];
    int64_t chol_gen = 0;
    for (int s = 0; s < 720; s++) {
        zi p = {1,0};
        for (int i = 0; i < 6; i++) p = zi_mul(p, A_gen[i][perms6[s][i]]);
        a_gen[s] = p;
        chol_gen += zi_norm2(p);
    }
    int64_t sum_gen_scaled = 0;
    for (int k = 0; k < 4; k++) {
        zi L[720], R[720];
        for (int t = 0; t < 720; t++) {
            zi s = {0,0};
            for (int u = 0; u < 4; u++) s = zi_add(s, zi_mul(zi_conj(chi[k][u]), a_gen[mul6[c4_elems[u]][t]]));
            L[t] = s;
        }
        for (int t = 0; t < 720; t++) {
            zi s = {0,0};
            for (int v = 0; v < 4; v++) s = zi_add(s, zi_mul(zi_conj(chi[k][v]), L[mul6[t][c4_elems[v]]]));
            R[t] = s;
        }
        zi tot = {0,0};
        for (int s = 0; s < 720; s++) tot = zi_add(tot, zi_mul(a_gen[s], R[inv6[s]]));
        sum_gen_scaled += tot.re;
    }
    int strict_ok = (sum_gen_scaled < 16 * chol_gen && sum_gen_scaled > 0);
    printf("C_CHECK_2_N6_PINCHING=%s eq_ok=%d strict_ok=%d inv_chol=%lld gen_gap=%lld\n",
           (eq_ok && strict_ok) ? "PASS" : "FAIL", eq_ok, strict_ok,
           (long long)chol_inv, (long long)(16 * chol_gen - sum_gen_scaled));
    return eq_ok && strict_ok;
}

/* Check 3: Rank-1 exact scaling & Nonnegative-Product Closure on n=6 (triv/sign on C_4 and S_3xS_3) */
static int check_n6_rank1_and_nonneg(void) {
    int perms6[720][6];
    int N6 = 0;
    gen_perms(6, perms6, &N6);
    static int mul6[720][720];
    int inv6[720];
    for (int i = 0; i < N6; i++) {
        int ip[6] = {0};
        for (int k = 0; k < 6; k++) ip[perms6[i][k]] = k;
        inv6[i] = find_perm(6, perms6, N6, ip);
        for (int j = 0; j < N6; j++) {
            int pq[6];
            for (int k = 0; k < 6; k++) pq[k] = perms6[i][perms6[j][k]];
            mul6[i][j] = find_perm(6, perms6, N6, pq);
        }
    }
    /* Rank-1: v = (1, 1+i, 1, 1-i, 1, 1), A = v v^* */
    zi v[6] = {{1,0},{1,1},{1,0},{1,-1},{1,0},{1,0}};
    zi A1[6][6];
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++)
            A1[i][j] = zi_mul(v[i], zi_conj(v[j]));
    zi a1[720];
    int64_t per1 = 0;
    for (int s = 0; s < 720; s++) {
        zi p = {1,0};
        for (int i = 0; i < 6; i++) p = zi_mul(p, A1[i][perms6[s][i]]);
        a1[s] = p;
        per1 += p.re;
    }
    /* Subgroup H = S_3 x S_3 (size 36), trivial & sgn characters */
    int H36[36], hc = 0;
    for (int s = 0; s < 720; s++) {
        int ok = 1;
        for (int i = 0; i < 3; i++) if (perms6[s][i] >= 3) ok = 0;
        for (int i = 3; i < 6; i++) if (perms6[s][i] < 3) ok = 0;
        if (ok) H36[hc++] = s;
    }
    int64_t tot_triv = 0, tot_sgn = 0;
    for (int s = 0; s < 720; s++) {
        zi sum_u_t = {0,0};
        zi sum_u_s = {0,0};
        for (int ui = 0; ui < 36; ui++) {
            int sg = parity_perm(6, perms6[H36[ui]]) ? -1 : 1;
            for (int vi = 0; vi < 36; vi++) {
                int sgv = parity_perm(6, perms6[H36[vi]]) ? -1 : 1;
                int w = mul6[mul6[H36[ui]][inv6[s]]][H36[vi]];
                zi term = zi_mul(a1[s], a1[w]);
                sum_u_t = zi_add(sum_u_t, term);
                sum_u_s.re += sg * sgv * term.re;
            }
        }
        tot_triv += sum_u_t.re;
        tot_sgn += sum_u_s.re;
    }
    /* Rank-1 law: 36 * C_{H,triv} == (per1)^2 * (36^2 / 720)? No: C_{H,triv} = (|H|/720) per^2, and 36*C = tot_triv!
     * Check: tot_triv * 720 == 36 * 36 * per1 * per1 */
    int r1_ok = (hc == 36 && tot_triv * 720 == 36LL * 36LL * per1 * per1 && tot_sgn == 0);

    /* Nonnegative PSD matrix A_nn = Y Y^T with Y nonnegative integers */
    int64_t Y[6][2] = {{2,1},{1,2},{1,1},{2,0},{0,2},{1,3}};
    int64_t Ann[6][6];
    for (int i = 0; i < 6; i++)
        for (int j = 0; j < 6; j++)
            Ann[i][j] = Y[i][0]*Y[j][0] + Y[i][1]*Y[j][1];
    int64_t ann[720], per_nn = 0;
    for (int s = 0; s < 720; s++) {
        int64_t p = 1;
        for (int i = 0; i < 6; i++) p *= Ann[i][perms6[s][i]];
        ann[s] = p;
        per_nn += p;
    }
    int64_t nn_triv = 0, nn_sgn = 0;
    for (int s = 0; s < 720; s++) {
        for (int ui = 0; ui < 36; ui++) {
            int sgu = parity_perm(6, perms6[H36[ui]]) ? -1 : 1;
            for (int vi = 0; vi < 36; vi++) {
                int sgv = parity_perm(6, perms6[H36[vi]]) ? -1 : 1;
                int w = mul6[mul6[H36[ui]][inv6[s]]][H36[vi]];
                int64_t prod = ann[s] * ann[w];
                nn_triv += prod;
                nn_sgn += sgu * sgv * prod;
            }
        }
    }
    int nn_ok = (nn_triv >= 0 && nn_triv <= 36LL * per_nn * per_nn &&
                 nn_sgn >= 0 && nn_sgn <= 36LL * per_nn * per_nn);
    printf("C_CHECK_3_RANK1_AND_NONNEG=%s r1_ok=%d nn_ok=%d per1=%lld per_nn=%lld\n",
           (r1_ok && nn_ok) ? "PASS" : "FAIL", r1_ok, nn_ok, (long long)per1, (long long)per_nn);
    return r1_ok && nn_ok;
}

/* Check 4: Index-2 Alternating Averaging (A_4 <= S_4) & Self-Conjugate (2,2) Identity in Z[i] */
static int check_n4_alternating_exact(void) {
    int perms4[24][6];
    int N4 = 0;
    gen_perms(4, perms4, &N4);
    int mul4[24][24], inv4[24];
    for (int i = 0; i < 24; i++) {
        int ip[6] = {0};
        for (int k = 0; k < 4; k++) ip[perms4[i][k]] = k;
        inv4[i] = find_perm(4, perms4, N4, ip);
        for (int j = 0; j < 24; j++) {
            int pq[6];
            for (int k = 0; k < 4; k++) pq[k] = perms4[i][perms4[j][k]];
            mul4[i][j] = find_perm(4, perms4, N4, pq);
        }
    }
    int A4[12], ac = 0;
    for (int s = 0; s < 24; s++) if (parity_perm(4, perms4[s]) == 0) A4[ac++] = s;

    /* 4x4 PSD integer matrix */
    int64_t X4[4][2] = {{2,1},{1,2},{2,-1},{1,-2}};
    int64_t A[4][4];
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            A[i][j] = X4[i][0]*X4[j][0] + X4[i][1]*X4[j][1];
    int64_t a4[24];
    for (int s = 0; s < 24; s++) {
        int64_t p = 1;
        for (int i = 0; i < 4; i++) p *= A[i][perms4[s][i]];
        a4[s] = p;
    }
    /* Compute C_{A4, triv} vs 0.5 * (C_{S4, triv} + C_{S4, sgn}) */
    int64_t c_a4_triv_x12 = 0;
    for (int s = 0; s < 24; s++)
        for (int u = 0; u < 12; u++)
            for (int v = 0; v < 12; v++)
                c_a4_triv_x12 += a4[s] * a4[mul4[mul4[A4[u]][inv4[s]]][A4[v]]];

    int64_t c_s4_triv_x24 = 0, c_s4_sgn_x24 = 0;
    for (int s = 0; s < 24; s++)
        for (int u = 0; u < 24; u++) {
            int sgu = parity_perm(4, perms4[u]) ? -1 : 1;
            for (int v = 0; v < 24; v++) {
                int sgv = parity_perm(4, perms4[v]) ? -1 : 1;
                int64_t val = a4[s] * a4[mul4[mul4[u][inv4[s]]][v]];
                c_s4_triv_x24 += val;
                c_s4_sgn_x24 += sgu * sgv * val;
            }
        }
    /* Exact identity: 2 * (c_a4_triv_x12 / 12) == (c_s4_triv_x24 + c_s4_sgn_x24) / 24
     * => 4 * c_a4_triv_x12 == c_s4_triv_x24 + c_s4_sgn_x24 */
    int ok = (ac == 12 && 4 * c_a4_triv_x12 == c_s4_triv_x24 + c_s4_sgn_x24);
    printf("C_CHECK_4_A4_EXACT_AVERAGING=%s lhs=%lld rhs=%lld\n",
           ok ? "PASS" : "FAIL", (long long)(4 * c_a4_triv_x12),
           (long long)(c_s4_triv_x24 + c_s4_sgn_x24));
    return ok;
}

int main(void) {
    int c1 = check_n5_rank2_pot_obstruction();
    int c2 = check_n6_pinching_and_c4_aut();
    int c3 = check_n6_rank1_and_nonneg();
    int c4 = check_n4_alternating_exact();
    int total = c1 + c2 + c3 + c4;
    printf("C_VERIFY_STATUS=%s checks=%d/4\n", total == 4 ? "PASS" : "FAIL", total);
    return total == 4 ? 0 : 1;
}
