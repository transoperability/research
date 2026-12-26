/*
 * Float-free ISO C99 verifier for reversible planar chemical limit cycle
 * tropical-polygon certificates (T4, T5, T6) and Harnack jump identities.
 * Uses only exact 64-bit integer arithmetic (no floating-point, no libm).
 *
 * Build & run:
 *   cc -std=c99 -O2 -Wall -Wextra -o verify_reversible_limit_cycles verify_reversible_limit_cycles.c
 *   ./verify_reversible_limit_cycles
 *   ./verify_reversible_limit_cycles --negative
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct { int64_t i, j, nu; } Monom;
typedef struct { int64_t u, v; } Pt;
typedef struct { int i, j; int64_t wx, wy; } Sep;

static int64_t harnack_number(int64_t n) {
    int64_t base = ((n - 1) * (n - 2)) / 2;
    return (n % 2 == 0) ? (base + 1) : base;
}

static int64_t eval_exp(int64_t denom_scale, Monom m, Pt p) {
    return m.i * p.u + m.j * p.v - denom_scale * m.nu;
}

typedef struct {
    const char *name;
    int deg;
    int64_t denom_scale, min_cgap, min_egap;
    int nB, nR, nSeps;
    const Monom *B;
    const Monom *R;
    const Pt *centers;
    const int *poly_lens;
    const Pt * const *polys;
    const int * const *edge_doms;
    const Sep *seps;
} Cert;

static int verify_cert(const Cert *c, int mutate_neg) {
    if (c->nB != 3 * c->deg) return 1;
    for (int a = 0; a < c->nB; ++a) {
        Monom m = c->B[a];
        if (m.i < 0 || m.j < 0 || m.i + m.j > c->deg) return 2;
        if (!(m.i == 0 || m.j == 0 || m.i + m.j == c->deg)) return 3;
        for (int b = a + 1; b < c->nB; ++b) {
            if (c->B[b].i == m.i && c->B[b].j == m.j) return 4;
        }
    }
    for (int k = 0; k < c->nR; ++k) {
        Monom r = c->R[k];
        if (r.i < 1 || r.j < 1 || r.i + r.j > c->deg - 1) return 5;
        for (int l = k + 1; l < c->nR; ++l) {
            if (c->R[l].i == r.i && c->R[l].j == r.j) return 6;
        }
    }
    int64_t min_cg = 1000000000LL;
    for (int k = 0; k < c->nR; ++k) {
        Monom r = c->R[k];
        if (mutate_neg && k == 0) r.nu += 50;
        Pt ctr = c->centers[k];
        int64_t vr = eval_exp(c->denom_scale, r, ctr);
        for (int a = 0; a < c->nB; ++a) {
            int64_t gap = vr - eval_exp(c->denom_scale, c->B[a], ctr);
            if (gap < min_cg) min_cg = gap;
            if (gap < c->min_cgap) return 7;
        }
        for (int l = 0; l < c->nR; ++l) {
            if (l == k) continue;
            Monom r2 = c->R[l];
            if (mutate_neg && l == 0) r2.nu += 50;
            int64_t gap = vr - eval_exp(c->denom_scale, r2, ctr);
            if (gap < min_cg) min_cg = gap;
            if (gap < c->min_cgap) return 8;
        }
    }
    int total_edges = 0;
    int64_t min_eg = 1000000000LL;
    for (int k = 0; k < c->nR; ++k) {
        int m = c->poly_lens[k];
        if (m < 3) return 9;
        Pt ctr = c->centers[k];
        int sign0 = 0;
        for (int e = 0; e < m; ++e) {
            total_edges++;
            Pt a = c->polys[k][e];
            Pt b = c->polys[k][(e + 1) % m];
            int64_t cr = (b.u - a.u) * (ctr.v - a.v) - (b.v - a.v) * (ctr.u - a.u);
            if (cr == 0) return 10;
            int s = (cr > 0) ? 1 : -1;
            if (sign0 == 0) sign0 = s;
            else if (sign0 != s) return 11;

            int bidx = c->edge_doms[k][e];
            if (bidx < 0 || bidx >= c->nB) return 12;
            Monom v = c->B[bidx];
            for (int l = 0; l < c->nR; ++l) {
                Monom r = c->R[l];
                if (mutate_neg && l == 0) r.nu += 50;
                int64_t gA = eval_exp(c->denom_scale, v, a) - eval_exp(c->denom_scale, r, a);
                int64_t gB = eval_exp(c->denom_scale, v, b) - eval_exp(c->denom_scale, r, b);
                int64_t g = (gA < gB) ? gA : gB;
                if (g < min_eg) min_eg = g;
                if (g < c->min_egap) return 13;
            }
        }
    }
    if (min_cg <= 0 || min_eg <= 0) return 14;
    int64_t cg_cap = (min_cg > 50) ? 50 : min_cg;
    int64_t eg_cap = (min_eg > 50) ? 50 : min_eg;
    if (!((1LL << cg_cap) > c->nB && (1LL << eg_cap) > c->nR)) return 15;

    if (c->nSeps != (c->nR * (c->nR - 1)) / 2) return 16;
    for (int s = 0; s < c->nSeps; ++s) {
        Sep sp = c->seps[s];
        if (!(0 <= sp.i && sp.i < sp.j && sp.j < c->nR)) return 17;
        for (int p = 0; p < c->poly_lens[sp.i]; ++p) {
            int64_t di = sp.wx * c->polys[sp.i][p].u + sp.wy * c->polys[sp.i][p].v;
            for (int q = 0; q < c->poly_lens[sp.j]; ++q) {
                int64_t dj = sp.wx * c->polys[sp.j][q].u + sp.wy * c->polys[sp.j][q].v;
                if (!(di < dj)) return 18;
            }
        }
    }
    printf("C99_%s: PASS |B|=%d K=%d EDGES=%d SEPS=%d MIN_CGAP=%lld MIN_EGAP=%lld\n",
           c->name, c->nB, c->nR, total_edges, c->nSeps,
           (long long)min_cg, (long long)min_eg);
    return 0;
}

static const Monom T4_B[12] = {
    {0,0,2},{0,1,3},{0,2,12},{0,3,21},{0,4,30},{1,0,0},{1,3,15},
    {2,0,6},{2,2,0},{3,0,12},{3,1,9},{4,0,18}
};
static const Monom T4_R[3] = {{1,1,0},{1,2,5},{2,1,2}};
static const Pt T4_C[3] = {{-24,12},{-68,104},{68,-32}};
static const Pt T4_P0[4] = {{-39,42},{-39,12},{-24,-3},{6,-3}};
static const Pt T4_P1[3] = {{-57,123},{-87,108},{-57,78}};
static const Pt T4_P2[3] = {{87,-21},{42,-21},{72,-51}};
static const int T4_PL[3] = {4,3,3};
static const Pt * const T4_PS[3] = {T4_P0, T4_P1, T4_P2};
static const int T4_D0[4] = {1,0,5,8};
static const int T4_D1[3] = {4,1,8};
static const int T4_D2[3] = {8,5,11};
static const int * const T4_DS[3] = {T4_D0, T4_D1, T4_D2};
static const Sep T4_S[3] = {{0,1,0,1},{0,2,1,0},{1,2,1,-1}};

static const Monom T5_B[15] = {
    {0,0,5},{0,1,28},{0,2,51},{0,3,98},{0,4,145},{0,5,192},{1,0,28},{1,4,96},
    {2,0,51},{2,3,0},{3,0,98},{3,2,0},{4,0,145},{4,1,96},{5,0,192}
};
static const Monom T5_R[5] = {{1,1,0},{1,2,11},{1,3,46},{2,1,11},{3,1,46}};
static const Pt T5_C[5] = {{-20,-20},{-432,276},{-576,552},{276,-432},{552,-576}};
static const Pt T5_P0[3] = {{-147,78},{78,-147},{3,3}};
static const Pt T5_P1[3] = {{-489,366},{-489,276},{-309,186}};
static const Pt T5_P2[3] = {{-543,609},{-633,564},{-543,474}};
static const Pt T5_P3[3] = {{186,-309},{276,-489},{366,-489}};
static const Pt T5_P4[3] = {{609,-543},{474,-543},{564,-633}};
static const int T5_PL[5] = {3,3,3,3,3};
static const Pt * const T5_PS[5] = {T5_P0, T5_P1, T5_P2, T5_P3, T5_P4};
static const int T5_D0[3] = {0,11,9};
static const int T5_D1[3] = {2,0,9};
static const int T5_D2[3] = {5,2,9};
static const int T5_D3[3] = {0,8,11};
static const int T5_D4[3] = {11,8,14};
static const int * const T5_DS[5] = {T5_D0, T5_D1, T5_D2, T5_D3, T5_D4};
static const Sep T5_S[10] = {
    {0,1,0,1},{0,2,0,1},{0,3,1,0},{0,4,1,0},{1,2,0,1},
    {1,3,1,-1},{1,4,2,-1},{2,3,1,-2},{2,4,1,-1},{3,4,1,0}
};

static const Monom T6_B[18] = {
    {0,0,45},{0,1,0},{0,2,51},{0,3,102},{0,4,177},{0,5,252},{0,6,327},{1,0,60},
    {1,5,186},{2,0,91},{2,4,45},{3,0,122},{3,3,0},{4,0,177},{4,2,15},{5,0,232},
    {5,1,151},{6,0,287}
};
static const Monom T6_R[7] = {
    {1,1,12},{1,2,6},{1,3,45},{1,4,108},{2,2,0},{3,1,50},{4,1,93}
};
static const Pt T6_C[7] = {
    {336,-1044},{-448,632},{-1272,1224},{-1560,1776},{120,-180},{744,-1632},{1296,-1920}
};
static const Pt T6_P0[4] = {{270,-720},{270,-1080},{360,-1170},{420,-1170}};
static const Pt T6_P1[3] = {{-702,828},{-252,378},{-402,678}};
static const Pt T6_P2[3] = {{-1386,1404},{-1386,1224},{-1026,1044}};
static const Pt T6_P3[3] = {{-1494,1890},{-1674,1800},{-1494,1620}};
static const Pt T6_P4[3] = {{-36,54},{189,-396},{189,-171}};
static const Pt T6_P5[3] = {{564,-1386},{744,-1746},{924,-1746}};
static const Pt T6_P6[3] = {{1410,-1854},{1140,-1854},{1320,-2034}};
static const int T6_PL[7] = {4,3,3,3,3,3,3};
static const Pt * const T6_PS[7] = {T6_P0, T6_P1, T6_P2, T6_P3, T6_P4, T6_P5, T6_P6};
static const int T6_D0[4] = {1,0,7,14};
static const int T6_D1[3] = {1,12,10};
static const int T6_D2[3] = {3,1,10};
static const int T6_D3[3] = {6,3,10};
static const int T6_D4[3] = {1,14,12};
static const int T6_D5[3] = {7,11,14};
static const int T6_D6[3] = {14,11,17};
static const int * const T6_DS[7] = {T6_D0, T6_D1, T6_D2, T6_D3, T6_D4, T6_D5, T6_D6};
static const Sep T6_S[21] = {
    {0,1,0,1},{0,2,0,1},{0,3,0,1},{0,4,1,1},{0,5,1,0},{0,6,1,0},{1,2,0,1},
    {1,3,0,1},{1,4,1,0},{1,5,2,-1},{1,6,3,-1},{2,3,0,1},{2,4,1,-1},{2,5,1,-1},
    {2,6,3,-2},{3,4,1,-2},{3,5,2,-3},{3,6,1,-1},{4,5,1,-1},{4,6,2,-1},{5,6,1,0}
};

int main(int argc, char **argv) {
    int neg = 0;
    for (int a = 1; a < argc; ++a) {
        if (strcmp(argv[a], "--negative") == 0) neg = 1;
    }

    for (int64_t n = 4; n <= 1000; ++n) {
        int64_t m2 = harnack_number(n - 2);
        int64_t m3 = (n >= 5) ? harnack_number(n - 3) : 0;
        if (n >= 6 && !(m2 > m3)) { fprintf(stderr, "FAIL M jump at %lld\n", (long long)n); return 1; }
        if (n >= 5 && (n % 2 == 1) && m2 != m3 + (n - 5)) return 1;
        if (n >= 6 && (n % 2 == 0) && m2 != m3 + (n - 3)) return 1;
    }
    printf("C99_HARNACK_JUMPS_4_TO_1000: PASS (997/997)\n");

    const Cert certs[3] = {
        {"T4", 4, 12, 8, 3, 12, 3, 3, T4_B, T4_R, T4_C, T4_PL, T4_PS, T4_DS, T4_S},
        {"T5", 5, 12, 20, 9, 15, 5, 10, T5_B, T5_R, T5_C, T5_PL, T5_PS, T5_DS, T5_S},
        {"T6", 6, 24, 40, 18, 18, 7, 21, T6_B, T6_R, T6_C, T6_PL, T6_PS, T6_DS, T6_S},
    };
    for (int idx = 0; idx < 3; ++idx) {
        int rc = verify_cert(&certs[idx], (neg && idx == 0));
        if (rc != 0) {
            fprintf(stderr, "C99_%s: FAIL rc=%d\n", certs[idx].name, rc);
            return 1;
        }
    }
    printf("C99_ALL_PASS\n");
    return 0;
}
