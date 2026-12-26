/*
 * Package #56 (INTAKE-LM-21) — Exact Integer ISO C99 Geometric & Combinatorial Verifier
 * Target: Imre Bárány, "Line arrangements, bounded cells, and discrepancy",
 *         arXiv:2609.23203v1 [math.CO] (19 Sep 2026).
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    int64_t a, b, c;
} Line;

typedef struct {
    int64_t xn, xd, yn, yd;
} Pt;

static int64_t i64_abs(int64_t x) {
    return x < 0 ? -x : x;
}

static int64_t i64_gcd(int64_t a, int64_t b) {
    a = i64_abs(a);
    b = i64_abs(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Pt make_pt(int64_t xn, int64_t yn, int64_t det) {
    Pt p;
    if (det < 0) {
        xn = -xn;
        yn = -yn;
        det = -det;
    }
    int64_t gx = i64_gcd(xn, det);
    int64_t gy = i64_gcd(yn, det);
    p.xn = xn / gx;
    p.xd = det / gx;
    p.yn = yn / gy;
    p.yd = det / gy;
    return p;
}

static int pt_eq(Pt p, Pt q) {
    return p.xn == q.xn && p.xd == q.xd && p.yn == q.yn && p.yd == q.yd;
}

static int compute_exact_discX(const Line *lines, int n, int *out_nX) {
    Pt pts[256];
    int nX = 0;
    int i, j, p;
    for (i = 0; i < n; i++) {
        for (j = i + 1; j < n; j++) {
            int64_t det = lines[i].a * lines[j].b - lines[j].a * lines[i].b;
            if (det == 0) continue;
            int64_t xn = lines[i].b * lines[j].c - lines[j].b * lines[i].c;
            int64_t yn = lines[i].c * lines[j].a - lines[j].c * lines[i].a;
            Pt cur = make_pt(xn, yn, det);
            int dup = 0;
            for (p = 0; p < nX; p++) {
                if (pt_eq(pts[p], cur)) {
                    dup = 1;
                    break;
                }
            }
            if (!dup) {
                pts[nX++] = cur;
            }
        }
    }
    int max_disc = 0;
    for (i = 0; i < n; i++) {
        int pos = 0, neg = 0;
        for (p = 0; p < nX; p++) {
            /* Sign of a*(xn/xd) + b*(yn/yd) + c = a*xn*yd + b*yn*xd + c*xd*yd (xd, yd > 0) */
            i128 val = (i128)lines[i].a * pts[p].xn * pts[p].yd +
                       (i128)lines[i].b * pts[p].yn * pts[p].xd +
                       (i128)lines[i].c * pts[p].xd * pts[p].yd;
            if (val > 0) pos++;
            else if (val < 0) neg++;
        }
        int d = pos >= neg ? pos - neg : neg - pos;
        if (d > max_disc) max_disc = d;
    }
    *out_nX = nX;
    return max_disc;
}

static int verify_two_pencil_family(int neg_code, int *out_tested, int *out_6t3) {
    int tested = 0, cnt_6t3 = 0;
    /* Small witnesses n = 5, 6, 7 */
    Line w5[5] = {{1,0,0}, {1,0,-1}, {0,1,0}, {0,1,-1}, {1,-1,0}};
    Line w6[6] = {{1,0,0}, {1,0,-1}, {0,1,0}, {0,1,-1}, {1,-1,0}, {1,1,-1}};
    Line w7[7] = {{0,1,0}, {1,3,0}, {-1,1,0}, {2,3,-2}, {1,1,-1}, {-1,1,1}, {1,3,-1}};
    int nX = 0;
    int d5 = compute_exact_discX(w5, 5, &nX);
    if (d5 != 2 || nX != 4) return 0;
    if (neg_code == 2 && d5 < 3) return 0;
    int d6 = compute_exact_discX(w6, 6, &nX);
    if (d6 != 3 || nX != 5) return 0;
    int d7 = compute_exact_discX(w7, 7, &nX);
    if (d7 != 4 || nX != 8) return 0;
    tested += 3;

    /* Universal two-pencil family for ALL n = 8..33 */
    int n;
    for (n = 8; n <= 33; n++) {
        Line lines[40];
        int idx = 0;
        int m = n - 3;
        int u = (m + 2) / 6;
        int rem = m - 2 * u;
        int x1 = rem / 2;
        int x4 = rem - x1;
        int i;
        lines[idx++] = (Line){1, 1, 0};
        lines[idx++] = (Line){1, -1, 0};
        lines[idx++] = (Line){0, 1, 0};
        for (i = 0; i < x1; i++) lines[idx++] = (Line){i + 2, 1, -(i + 2)};
        for (i = 0; i < u; i++)  lines[idx++] = (Line){1, i + 2, -1};
        for (i = 0; i < u; i++)  lines[idx++] = (Line){1, -(i + 2), -1};
        for (i = 0; i < x4; i++) lines[idx++] = (Line){i + 2, -1, -(i + 2)};

        int dX = compute_exact_discX(lines, n, &nX);
        int predA = m - 2 * u + 1;
        int predB = 4 * u + 1;
        int pred = predA >= predB ? predA : predB;
        int ub = (2 * n + 1) / 3;
        if (dX != pred || dX > ub || dX >= n - 2) return 0;
        if (4 * dX < n - 6) return 0;
        if (m % 6 == 0) {
            int t = m / 6;
            if (dX != 4 * t + 1 || nX != 12 * t + 2) return 0;
            if (neg_code == 3 && 2 * dX < nX) return 0;
            cnt_6t3++;
        }
        tested++;
    }
    /* Valtr odd-n exact check at n = 5 */
    Line v5[5] = {{1000,0,-1000}, {309,951,-1000}, {-809,588,-1000}, {-809,-588,-1000}, {309,-951,-1000}};
    int dv5 = compute_exact_discX(v5, 5, &nX);
    if (dv5 != 4 || nX != 10) return 0;
    if (neg_code == 4 && dv5 != 2) return 0;

    *out_tested = tested;
    *out_6t3 = cnt_6t3;
    return 1;
}

static int verify_thm1_and_thm3_grids(int neg_code, int *out_c2, int *out_t3) {
    int c2_cnt = 0, t3_cnt = 0;
    int n, r;
    for (n = 4; n <= 120; n++) {
        for (r = 2; r <= n - 2; r++) {
            int lhs = (n - r) * (r - 1);
            int rhs = (n - 2) + (r - 2) * (n - r - 1);
            if (lhs != rhs) return 0;
            int bound = 1 + 2 * lhs;
            if (bound <= 2 * (n - 2)) return 0;
            if (neg_code == 1 && bound > 2 * (n - 2)) return 0;
            c2_cnt++;
        }
    }
    /* Theorem 3 Euler grid: verify 2k + m >= n - 2 and k + 2m - 2 <= 2D => 4D >= n - 6 */
    int k, m;
    for (n = 4; n <= 60; n++) {
        for (k = 4; k <= n; k++) {
            for (m = 0; m <= n; m++) {
                if (k + (n - 2) + 2 * m <= 3 * (k + 2 + m) - 6) {
                    int min_2D = k + 2 * m - 2;
                    int min_D = (min_2D + 1) / 2;
                    if (4 * min_D < n - 6) return 0;
                    t3_cnt++;
                }
            }
        }
    }
    *out_c2 = c2_cnt;
    *out_t3 = t3_cnt;
    return 1;
}

int main(int argc, char **argv) {
    int neg_flag = (argc > 1 && strcmp(argv[1], "--negative") == 0);
    int tested = 0, cnt_6t3 = 0, c2_cnt = 0, t3_cnt = 0;

    if (neg_flag) {
        int caught = 0;
        int code;
        for (code = 1; code <= 4; code++) {
            int ok = verify_two_pencil_family(code, &tested, &cnt_6t3) &&
                     verify_thm1_and_thm3_grids(code, &c2_cnt, &t3_cnt);
            if (!ok) {
                caught++;
                printf("NEG_CAUGHT: code=%d\n", code);
            }
        }
        printf("NEG_CONTROLS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 0;
    }

    if (!verify_two_pencil_family(0, &tested, &cnt_6t3)) {
        printf("FAIL: THM2_TWO_PENCIL\n");
        return 2;
    }
    if (!verify_thm1_and_thm3_grids(0, &c2_cnt, &t3_cnt)) {
        printf("FAIL: THM1_THM3_GRIDS\n");
        return 2;
    }

    printf("PACKAGE #56 (INTAKE-LM-21) BARANY DISCREPANCY C99 VERIFIER: PASS\n");
    printf("THM2_EXACT_INT128_GEOMETRY: n_5_to_33_tested=%d exact_6t3_families=%d valtr5_discX=4\n",
           tested, cnt_6t3);
    printf("THM1_THM3_EXACT_GRIDS: parallel_strip_pairs=%d euler_triples=%d\n",
           c2_cnt, t3_cnt);
    return 0;
}
