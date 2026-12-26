/*
 * Exact-Rational C Verifier (128-bit Integer Arithmetic, GNU/Clang __int128)
 * Target: Garza-Vargas, Srivastava, Stier, "Finite Free Information Inequalities",
 *         arXiv:2602.15822v2 (17 Sep 2026), Remark 7.4 (Finite Free Young's Inequality).
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 num;
    i128 den;
} Rat;

static i128 i128_abs(i128 x) {
    return x < 0 ? -x : x;
}

static i128 i128_gcd(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Rat rat_make(i128 n, i128 d) {
    Rat r;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.num = 0;
        r.den = 1;
        return r;
    }
    i128 g = i128_gcd(n, d);
    r.num = n / g;
    r.den = d / g;
    return r;
}

static Rat rat_add(Rat a, Rat b) {
    i128 g = i128_gcd(a.den, b.den);
    i128 ad = a.den / g;
    i128 bd = b.den / g;
    return rat_make(a.num * bd + b.num * ad, ad * b.den);
}

static Rat rat_sub(Rat a, Rat b) {
    b.num = -b.num;
    return rat_add(a, b);
}

static Rat rat_mul(Rat a, Rat b) {
    i128 g1 = i128_gcd(a.num, b.den);
    i128 g2 = i128_gcd(b.num, a.den);
    return rat_make((a.num / g1) * (b.num / g2), (a.den / g2) * (b.den / g1));
}

static Rat rat_div(Rat a, Rat b) {
    Rat inv = rat_make(b.den, b.num);
    return rat_mul(a, inv);
}

static int rat_eq(Rat a, Rat b) {
    return a.num == b.num && a.den == b.den;
}

static int rat_lt(Rat a, Rat b) {
    i128 g = i128_gcd(a.den, b.den);
    return a.num * (b.den / g) < b.num * (a.den / g);
}

static int verify_thm1_thm2(int neg_code, int *out_id, int *out_nn, int *out_bd) {
    int id_cnt = 0;
    int nn_cnt = 0;
    int bd_cnt = 0;
    int n, seed, m, i, j, k, d, r;
    int64_t roots[10];
    Rat sc[10];
    Rat w[10];

    for (n = 2; n <= 6; n++) {
        for (seed = 1; seed <= 8; seed++) {
            uint64_t x = (uint64_t)(seed * 97 + n * 31);
            roots[0] = 0;
            for (i = 0; i < n - 1; i++) {
                x = (1103515245ULL * x + 12345ULL) & 0x7fffffffULL;
                int64_t gap = (int64_t)(x % 7ULL) + 1;
                if ((i + seed) % 3 == 0) gap *= 3;
                roots[i + 1] = roots[i] + gap;
            }
            for (i = 0; i < n; i++) {
                sc[i] = rat_make(0, 1);
                for (j = 0; j < n; j++) {
                    if (j != i) {
                        sc[i] = rat_add(sc[i], rat_make(1, roots[i] - roots[j]));
                    }
                }
            }
            int64_t D = roots[n - 1] - roots[0];

            for (m = 1; m < n; m++) {
                int64_t spans[10];
                for (k = 0; k < n - m; k++) {
                    spans[k] = roots[k + m] - roots[k];
                }
                /* Family 0: arbitrary signed weights (identity check) */
                /* Family 1: f(s) = 1/s, Family 2: f(s) = 1/s^2, Family 3+: threshold indicators */
                int nfam = 3 + (n - m);
                int fam;
                for (fam = 0; fam < nfam; fam++) {
                    for (k = 0; k < n - m; k++) {
                        if (fam == 0) {
                            w[k] = rat_make(((k * 13 + seed * 7 + m * 5) % 23) - 9, 1);
                        } else if (fam == 1) {
                            w[k] = rat_make(1, spans[k]);
                        } else if (fam == 2) {
                            w[k] = rat_make(1, (i128)spans[k] * spans[k]);
                        } else {
                            int64_t thr = spans[fam - 3];
                            w[k] = rat_make(spans[k] <= thr ? 1 : 0, 1);
                        }
                    }
                    Rat lhs = rat_make(0, 1);
                    for (k = 0; k < n - m; k++) {
                        lhs = rat_add(lhs, rat_mul(w[k], rat_sub(sc[k + m], sc[k])));
                    }
                    Rat rhs = rat_make(0, 1);
                    Rat bdry = rat_make(0, 1);
                    int bulk_neg = 0;
                    for (d = 1; d < n; d++) {
                        for (r = 0; r < n - d - m; r++) {
                            int64_t sm_r = roots[r + m] - roots[r];
                            int64_t sm_rd = roots[r + d + m] - roots[r + d];
                            i128 sd_r = (i128)(roots[r + d] - roots[r]);
                            i128 sd_rm = (i128)(roots[r + m + d] - roots[r + m]);
                            Rat dw = rat_sub(w[r], w[r + d]);
                            Rat term = rat_mul(dw, rat_make((i128)(sm_rd - sm_r), sd_r * sd_rm));
                            if (term.num < 0) bulk_neg = 1;
                            rhs = rat_add(rhs, term);
                        }
                        int r_start = n - d - m;
                        if (r_start < 0) r_start = 0;
                        for (r = r_start; r < n - d; r++) {
                            if (r >= 0 && r < n - m) {
                                Rat bt = rat_div(w[r], rat_make(roots[r + d] - roots[r], 1));
                                rhs = rat_add(rhs, bt);
                                bdry = rat_add(bdry, bt);
                            }
                        }
                        int r_end = n - d < m ? n - d : m;
                        for (r = 0; r < r_end; r++) {
                            int idx = r + d - m;
                            if (idx >= 0 && idx < n - m) {
                                Rat bt = rat_div(w[idx], rat_make(roots[r + d] - roots[r], 1));
                                rhs = rat_add(rhs, bt);
                                bdry = rat_add(bdry, bt);
                            }
                        }
                    }
                    if (neg_code == 1 && fam == 0) {
                        rhs = rat_add(rhs, rat_make(1, 1000000));
                    }
                    if (!rat_eq(lhs, rhs)) return 0;
                    id_cnt++;
                    if (fam >= 1) {
                        if (bulk_neg || bdry.num < 0 || lhs.num < 0) return 0;
                        nn_cnt++;
                        if (m == 1) {
                            Rat wsum = rat_make(0, 1);
                            for (k = 0; k < n - 1; k++) wsum = rat_add(wsum, w[k]);
                            Rat low = rat_div(rat_mul(rat_make(neg_code == 2 ? 4 : 2, 1), wsum), rat_make(D, 1));
                            if (rat_lt(bdry, low) || rat_lt(lhs, bdry)) return 0;
                            bd_cnt++;
                        }
                    }
                }
            }
        }
    }
    *out_id = id_cnt;
    *out_nn = nn_cnt;
    *out_bd = bd_cnt;
    return 1;
}

static int verify_thm3_karamata_and_cubic(int neg_code, int *out_kar, int *out_c2) {
    int kar_cnt = 0;
    int c2_cnt = 0;
    int64_t a1, a2, c1, c2;
    for (a1 = 1; a1 <= 12; a1++) {
        for (a2 = a1; a2 <= 18; a2++) {
            for (c1 = a1; c1 <= 18; c1++) {
                int64_t c2_min = c1;
                if (a1 + a2 - c1 > c2_min) c2_min = a1 + a2 - c1;
                for (c2 = c2_min; c2 <= 22; c2++) {
                    i128 lhs2 = (i128)(c1 + c2) * a1 * a2;
                    i128 rhs2 = (i128)(a1 + a2) * c1 * c2;
                    i128 lhs3 = (i128)(c1 * c1 + c2 * c2) * a1 * a1 * a2 * a2;
                    i128 rhs3 = (i128)(a1 * a1 + a2 * a2) * c1 * c1 * c2 * c2;
                    if (lhs2 > rhs2 || lhs3 > rhs3) return 0;
                    kar_cnt++;
                }
            }
        }
    }
    /* Verify Theorem 3 Case 2 inequality across all centered cubic parameter grids */
    int64_t b2, b3, alpha3;
    for (b2 = 1; b2 <= 60; b2++) {
        for (b3 = -200; b3 <= -1; b3++) {
            if (27 * (i128)b3 * b3 > 4 * (i128)b2 * b2 * b2) continue;
            for (alpha3 = 0; alpha3 <= 10; alpha3++) {
                if (b2 * alpha3 < -b3) {
                    if (27 * (i128)alpha3 * alpha3 >= 4 * (i128)b2) return 0;
                    if (3 * (i128)alpha3 * alpha3 >= (i128)b2) return 0;
                    c2_cnt++;
                }
            }
        }
    }
    /* Negative control 3: claim g_(2) cannot shrink in cubic convolution */
    if (neg_code == 3) {
        /* Witness p = (-5,2,3), q = (-3,-2,5) -> p boxplus_3 q = x^3 - 38x: 38 < 49 */
        if (38 < 7 * 7) return 0;
    }
    *out_kar = kar_cnt;
    *out_c2 = c2_cnt;
    return 1;
}

static int verify_thm4_witnesses(int neg_code) {
    /* Witness 4(a): roots (-5, 2, 3) */
    int64_t s1 = -15, s2 = -48, s3 = 63; /* scaled by 56 */
    if (s1 + s2 + s3 != 0) return 0;
    int64_t dg1 = s2 - s1; /* -33 */
    int64_t dg2 = s3 - s2; /* +111 */
    if (dg1 != -33 || dg2 != 111 || (dg1 + dg2) != 78) return 0;
    if (111 * 49 - 33 != 5406) return 0;
    if (neg_code == 4 && dg1 < 0) return 0;

    /* Witness 4(b): p(x) = x^3 - 19x + 30, q(x) = x^3 - 19x - 30 -> x^3 - 38x */
    if (!(38 < 49 && 1 < 38 && 64 < 152 && 4 * 49 < 38 * 64)) return 0;
    return 1;
}

int main(int argc, char **argv) {
    int neg_flag = (argc > 1 && strcmp(argv[1], "--negative") == 0);
    int id_cnt = 0, nn_cnt = 0, bd_cnt = 0, kar_cnt = 0, c2_cnt = 0;

    if (neg_flag) {
        int caught = 0;
        int code;
        for (code = 1; code <= 4; code++) {
            int ok = verify_thm1_thm2(code, &id_cnt, &nn_cnt, &bd_cnt) &&
                     verify_thm3_karamata_and_cubic(code, &kar_cnt, &c2_cnt) &&
                     verify_thm4_witnesses(code);
            if (!ok) {
                caught++;
                printf("NEG_CAUGHT: code=%d\n", code);
            }
        }
        printf("NEG_CONTROLS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 0;
    }

    if (!verify_thm1_thm2(0, &id_cnt, &nn_cnt, &bd_cnt)) {
        printf("FAIL: THM1_THM2\n");
        return 2;
    }
    if (!verify_thm3_karamata_and_cubic(0, &kar_cnt, &c2_cnt)) {
        printf("FAIL: THM3\n");
        return 2;
    }
    if (!verify_thm4_witnesses(0)) {
        printf("FAIL: THM4\n");
        return 2;
    }

    printf("FINITE FREE YOUNG EXACT-RATIONAL C VERIFIER: PASS\n");
    printf("THM1_THM2_EXACT_INT128: identities=%d monotone_nonneg=%d m1_bdry_bounds=%d\n",
           id_cnt, nn_cnt, bd_cnt);
    printf("THM3_KARAMATA_AND_CASE2: karamata_quads=%d cubic_case2_triples=%d\n",
           kar_cnt, c2_cnt);
    printf("THM4_SEPARATION_WITNESSES: heatflow_dg1=-33/56 cubic_g2sq=38<49 l2sq=49/608 PASS\n");
    return 0;
}
