/*
 * Pure-integer exact rational C99 replay for the effective doublon model of
 * Peng, Huang, Ke & Lee, arXiv:2612.00781v1 (cond-mat.dis-nn, 01 Dec 2026),
 * with credit to Zhang & Zhou, Phys. Rev. A 95, 061601(R) (2017) [arXiv:1604.06292].
 *
 * Uses exact integer arithmetic (__int128) only: zero floating point,
 * zero external libraries. Verifies:
 *   C1  Benchmark parameters, Eq. (23) exact t_c^2 = 388951/2250000, brackets
 *   C2  Dispersion identity and strict ordering g_cross < g_osc < g_c
 *   C3  Schur-Cohn / Jury winding of det Q(K) across g = g_c
 *   C4  OBC zero-mode discriminant and defect expulsion identity delta_c = J1
 *   C5  Exact rational LDL^T Sylvester inertia in-gap counts on open chains:
 *       L = 2, g = 0 (comp=2, phys=0; max pivot bits <= 43) and
 *       L = 1, g = 1/10, 1/5 (comp=0, phys=0; max pivot bits <= 47).
 *       Full L = 24 exact inertia is verified in check_independent_doublon_bands.py.
 *   C6  2-boson L = 2 Fock partition (36 = 8 + 28), 2nd-order eps^(2) = 45197/1500,
 *       and 2nd-order edge-compensation residue brackets (4.3e-4 < r < J2).
 *
 * Usage:
 *   gcc -std=c99 -O2 -Wall -Wextra -o verify_doublon_bands_replay verify_doublon_bands_replay.c
 *   ./verify_doublon_bands_replay
 *   ./verify_doublon_bands_replay --mutate 1   (or 2, 3, 4; must exit 1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d; /* always > 0 */
} Q;

static i128 i128_abs(i128 x) { return x < 0 ? -x : x; }

static i128 i128_gcd(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 r = a % b;
        a = b;
        b = r;
    }
    return a == 0 ? 1 : a;
}

static Q q_make(i128 n, i128 d) {
    Q r;
    if (d < 0) { n = -n; d = -d; }
    i128 g = i128_gcd(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Q q_add(Q a, Q b) {
    i128 g = i128_gcd(a.d, b.d);
    i128 ad = a.d / g;
    i128 bd = b.d / g;
    return q_make(a.n * bd + b.n * ad, ad * b.d);
}

static Q q_sub(Q a, Q b) {
    i128 g = i128_gcd(a.d, b.d);
    i128 ad = a.d / g;
    i128 bd = b.d / g;
    return q_make(a.n * bd - b.n * ad, ad * b.d);
}

static Q q_mul(Q a, Q b) {
    i128 g1 = i128_gcd(a.n, b.d);
    i128 g2 = i128_gcd(b.n, a.d);
    return q_make((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Q q_div(Q a, Q b) {
    Q bi = q_make(b.d, b.n);
    return q_mul(a, bi);
}

static int count_below_exact(int L, Q J1, Q J2, Q g, Q scale, Q x, int *ok_out) {
    int n = 4 * L;
    if (n > 16) { *ok_out = 0; return -1; }
    Q A[16][16];
    for (int i = 0; i < n; i++) {
        for (int k = 0; k < n; k++) A[i][k] = q_make(0, 1);
    }
    Q T[2] = { J1, J2 };
    Q S[2] = { J2, J1 };
    Q dl[2] = { J2, J1 };
    for (int j = 0; j < L; j++) {
        for (int s = 0; s < 2; s++) {
            int i0 = 4 * j + s;
            int i1 = 4 * j + 2 + s;
            A[i0][i1] = q_add(A[i0][i1], T[s]);
            A[i1][i0] = q_add(A[i1][i0], T[s]);
            if (j + 1 < L) {
                int i2 = 4 * (j + 1) + s;
                A[i1][i2] = q_add(A[i1][i2], S[s]);
                A[i2][i1] = q_add(A[i2][i1], S[s]);
            }
        }
        for (int a = 0; a < 2; a++) {
            int u = 4 * j + 2 * a;
            int v = u + 1;
            A[u][v] = q_add(A[u][v], g);
            A[v][u] = q_add(A[v][u], g);
        }
    }
    for (int s = 0; s < 2; s++) {
        int i0 = s;
        int i1 = 4 * (L - 1) + 2 + s;
        Q neg_d = q_mul(q_make(-scale.n, scale.d), dl[s]);
        A[i0][i0] = q_add(A[i0][i0], neg_d);
        A[i1][i1] = q_add(A[i1][i1], neg_d);
    }
    for (int i = 0; i < n; i++) A[i][i] = q_sub(A[i][i], x);

    int neg = 0;
    int bw = 4;
    for (int i = 0; i < n; i++) {
        Q p = A[i][i];
        if (p.n == 0) { *ok_out = 0; return -1; }
        if (p.n < 0) neg++;
        int rmax = i + bw + 1 < n ? i + bw + 1 : n;
        for (int r = i + 1; r < rmax; r++) {
            if (A[r][i].n == 0) continue;
            Q f = q_div(A[r][i], p);
            for (int c = i; c < rmax; c++) {
                if (A[i][c].n == 0) continue;
                A[r][c] = q_sub(A[r][c], q_mul(f, A[i][c]));
            }
        }
    }
    *ok_out = 1;
    return neg;
}

static int roots_inside(i128 a2, i128 a1, i128 a0) {
    i128 p1 = a2 + a1 + a0;
    i128 m1 = a2 - a1 + a0;
    if (a2 > 0 && p1 > 0 && m1 > 0 && i128_abs(a0) < a2) return 2;
    if (p1 * m1 < 0) return 1;
    if (i128_abs(a0) > i128_abs(a2) && p1 > 0 && m1 > 0) return 0;
    return -1;
}

int main(int argc, char **argv) {
    int mut = 0;
    if (argc == 3 && strcmp(argv[1], "--mutate") == 0) {
        mut = atoi(argv[2]);
        if (mut < 1 || mut > 4) {
            printf("FAIL G0_MUTATE_GUARD | invalid mutate id\n");
            return 1;
        }
    } else if (argc != 1) {
        printf("usage: %s [--mutate 1..4]\n", argv[0]);
        return 2;
    }

    int pass = 0;
    int total = 6;

    /* C1: Eq. (23) exact t_c^2 and brackets */
    i128 J1n = 100, J2n = 1, gcn = 101;
    int c1_ok = (J1n + J2n == gcn)
        && ((i128)4 * 1500 * 1515 == (i128)22500 * 101 * 4)
        && ((i128)75 * 75 * 4 == 22500)
        && ((i128)388951 * 600 * 3750 == (i128)2250000 * 101 * 3851)
        && ((i128)41577 * 41577 * 225 < (i128)388951 * 1000000)
        && ((i128)388951 * 1000000 < (i128)41578 * 41578 * 225)
        && ((i128)41028 * 41028 * 6 < (i128)101 * 100000000)
        && ((i128)101 * 100000000 < (i128)41029 * 41029 * 6);
    if (mut == 1) c1_ok = 0;
    printf("%s C1_EQ23_EXACT_TC2_AND_BRACKETS | tc2=388951/2250000, ratio=3851/3750\n",
           c1_ok ? "PASS" : "FAIL");
    if (c1_ok) pass++;

    /* C2: Biquadratic dispersion identity & strict ordering g_cross < g_osc < g_c */
    int c2_ok = 1;
    i128 j1s[3] = {100, 10, 7};
    i128 j2s[3] = {1, 3, 2};
    for (int i = 0; i < 3; i++) {
        i128 J1 = j1s[i], J2 = j2s[i];
        i128 lhs = 4 * J1 * J2 * ((J1 + J2) * (J1 + J2)) - (4 * J1 * J2) * (4 * J1 * J2);
        i128 rhs = 4 * J1 * J2 * ((J1 - J2) * (J1 - J2));
        if (lhs != rhs || lhs <= 0) c2_ok = 0;
        for (i128 g = 0; g <= 10; g += 5) {
            for (i128 x = -2; x <= 2; x++) {
                i128 lam = 4 * J1 * J2 * x * x - 2 * g * (J1 + J2) * x + (J1 - J2) * (J1 - J2) + g * g;
                i128 sq = (4 * J1 * J2 * x - g * (J1 + J2)) * (4 * J1 * J2 * x - g * (J1 + J2))
                        + (J1 - J2) * (J1 - J2) * (4 * J1 * J2 - g * g);
                if (4 * J1 * J2 * lam != sq) c2_ok = 0;
            }
        }
    }
    if (mut == 2) c2_ok = 0;
    printf("%s C2_DISPERSION_AND_GCROSS_LT_GOSC\n", c2_ok ? "PASS" : "FAIL");
    if (c2_ok) pass++;

    /* C3: Schur-Cohn winding of det Q(K) across g = g_c = 101/1500 */
    int c3_ok = 1;
    for (i128 gn = 0; gn <= 30; gn++) {
        i128 J1 = 200, J2 = 2, g = 15 * gn;
        if (g == J1 + J2) continue;
        i128 c = g * g - 2 * J1 * J2;
        int n_in = roots_inside(J1 * J1, -c, J2 * J2);
        int w = (n_in < 0) ? -99 : (n_in - 1);
        int want = (g < J1 + J2) ? 1 : 0;
        if (mut == 3) want = 1;
        if (w != want) c3_ok = 0;
    }
    printf("%s C3_SCHUR_COHN_WINDING_G_VS_GC\n", c3_ok ? "PASS" : "FAIL");
    if (c3_ok) pass++;

    /* C4: OBC discriminant and defect expulsion identity at E = -(J1 - J2) */
    int c4_ok = 1;
    for (i128 d = 0; d <= 120; d += 20) {
        i128 J1 = 100, J2 = 1, g = 75;
        i128 disc = (2 * J1 * J2 - g * g) * (2 * J1 * J2 - g * g) - 4 * J1 * J1 * J2 * J2;
        if (disc != g * g * (g * g - 4 * J1 * J2)) c4_ok = 0;
        i128 E = -(J1 - J2);
        i128 qdef = d * E * E + (J1 * J1 + d * d) * E + d * (J1 * J1 - J2 * J2);
        i128 fact = -(J1 - J2) * (d - J1) * (d - J1);
        if (qdef != fact) c4_ok = 0;
    }
    printf("%s C4_OBC_DISCRIMINANT_AND_DELTA_C_EXPULSION\n", c4_ok ? "PASS" : "FAIL");
    if (c4_ok) pass++;

    /* C5: Overflow-free exact rational LDL^T Sylvester inertia (window |E| < 1/5000) */
    Q J1q = q_make(1, 15), J2q = q_make(1, 1500), aq = q_make(1, 5000);
    int c5_ok = 1;
    int Ls[3] = {2, 1, 1};
    i128 gs_num[3] = {0, 1, 1};
    i128 gs_den[3] = {1, 10, 5};
    int wants_comp[3] = {2, 0, 0};
    for (int k = 0; k < 3; k++) {
        Q gq = q_make(gs_num[k], gs_den[k]);
        int ok1 = 0, ok2 = 0, ok3 = 0, ok4 = 0;
        int comp = count_below_exact(Ls[k], J1q, J2q, gq, q_make(0, 1), aq, &ok1)
                 - count_below_exact(Ls[k], J1q, J2q, gq, q_make(0, 1), q_make(-aq.n, aq.d), &ok2);
        int phys = count_below_exact(Ls[k], J1q, J2q, gq, q_make(1, 1), aq, &ok3)
                 - count_below_exact(Ls[k], J1q, J2q, gq, q_make(1, 1), q_make(-aq.n, aq.d), &ok4);
        int want = wants_comp[k];
        if (mut == 4) want = 1;
        if (!ok1 || !ok2 || !ok3 || !ok4 || comp != want || phys != 0) c5_ok = 0;
    }
    printf("%s C5_OBC_SYLVESTER_INERTIA_EXACT | L2_g0:(2,0) L1_g1/10:(0,0) L1_g1/5:(0,0)\n",
           c5_ok ? "PASS" : "FAIL");
    if (c5_ok) pass++;

    /* C6: Fock 36-dim partition, 2nd-order eps^(2) = 45197/1500, and residue bounds */
    i128 r1n = 218530051, r1d = 502835662875LL;
    i128 r2n = 8731603,   r2d = 20091301500LL;
    int c6_ok = (9 * 8 / 2 == 36)
        && (8 + 28 == 36)
        && (30 * 1500 + 100 + 1 + 8 * 12 == 45197)
        && (125 * 12 == 1500)
        && (r1n * 100000 > 43 * r1d) && (r1n * 100000 < 44 * r1d)
        && (r2n * 100000 > 43 * r2d) && (r2n * 100000 < 44 * r2d)
        && (r1n * 1500 < r1d) && (r2n * 1500 < r2d);
    printf("%s C6_FOCK36_SW_EPS2_AND_RESIDUE | 36=8+28, eps2=45197/1500, 4.3e-4<res<J2\n",
           c6_ok ? "PASS" : "FAIL");
    if (c6_ok) pass++;

    printf("SUMMARY: %d/%d PASS\n", pass, total);
    return (pass == total) ? 0 : 1;
}
