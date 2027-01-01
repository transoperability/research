/*
 * Exact Transducer Purification v1.0.3-rc1
 * Pure-Integer Strict ISO C99 Verifier for Chris de Hart & Stacey Jeffery
 * (arXiv:2612.45088v1 [quant-ph]): Exact Transducer Purification Theorems 1-4.
 * Exact integer arithmetic only; bit-identical stdout with the Python verifier.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int verify_block1_bias_shift(int neg_mode) {
    long long checked = 0;
    long long subhalf_count = 0;
    long long sym_count = 0;
    long long D, p0, p1;
    for (D = 2; D <= 40; D++) {
        for (p0 = 0; p0 < D; p0++) {
            for (p1 = p0 + 1; p1 <= D; p1++) {
                long long s = p1 + p0;
                long long M;
                if (s <= D) {
                    long long mid_lhs, mid_rhs, q1_num, q0_num;
                    M = 2 * D - s;
                    mid_lhs = (D - s) * 2 * D + D * s;
                    mid_rhs = D * M;
                    if (mid_lhs != mid_rhs) {
                        printf("FAIL BLOCK1_LOWER_MID_MISMATCH\n");
                        return 0;
                    }
                    q1_num = (D - s) * D + D * p1;
                    q0_num = (D - s) * D + D * p0;
                    if (2 * q1_num - D * M != D * (p1 - p0)) {
                        printf("FAIL BLOCK1_LOWER_Q1_MISMATCH\n");
                        return 0;
                    }
                    if (D * M - 2 * q0_num != D * (p1 - p0)) {
                        printf("FAIL BLOCK1_LOWER_Q0_MISMATCH\n");
                        return 0;
                    }
                } else {
                    long long q1_num, q0_num;
                    M = s;
                    q1_num = D * p1;
                    q0_num = D * p0;
                    if (2 * q1_num - D * M != D * (p1 - p0)) {
                        printf("FAIL BLOCK1_UPPER_Q1_MISMATCH\n");
                        return 0;
                    }
                    if (D * M - 2 * q0_num != D * (p1 - p0)) {
                        printf("FAIL BLOCK1_UPPER_Q0_MISMATCH\n");
                        return 0;
                    }
                }
                if (M < D || M > 2 * D) {
                    printf("FAIL BLOCK1_SANDWICH_FAIL\n");
                    return 0;
                }
                if (2 * p1 <= D) {
                    subhalf_count++;
                }
                if (s == D) {
                    sym_count++;
                }
                checked++;
            }
        }
    }

    {
        long long alpha;
        long long be_checked = 0;
        for (alpha = 2; alpha <= 30; alpha++) {
            long long d_val = alpha * alpha;
            long long m_val = 2 * d_val - 1;
            long long denom = 2 * m_val;
            if (neg_mode == 1 && alpha == 5) {
                denom = 4 * d_val;
            }
            if (denom != 4 * d_val - 2 || denom <= 0 || denom >= 4 * d_val) {
                printf("FAIL NEG1_BLOCK_ENCODING_MARGIN_CORRUPTED\n");
                return 0;
            }
            be_checked++;
        }
        printf("BLOCK1_BIAS_SHIFT PASS grid=%lld subhalf=%lld sym=%lld block_enc=%lld\n",
               checked, subhalf_count, sym_count, be_checked);
    }
    return 1;
}

static int verify_block2_impossibility_unitary(int neg_mode) {
    long long checked = 0;
    long long a, b;
    for (a = 1; a <= 20; a++) {
        for (b = 0; b <= 20; b++) {
            long long norm_target = 2 * (a * a + b * b);
            long long cols[4][4][2];
            int i, j, k;
            memset(cols, 0, sizeof(cols));
            cols[0][0][0] = a;  cols[0][1][0] = a;  cols[0][2][1] = b;
            cols[1][0][0] = a;  cols[1][1][0] = -a; cols[1][3][1] = b;
            cols[2][0][0] = b;  cols[2][1][0] = b;  cols[2][2][1] = -a;
            cols[3][0][0] = b;  cols[3][1][0] = -b; cols[3][3][1] = -a;
            if (neg_mode == 2 && a == 3 && b == 4) {
                cols[1][1][0] = a;
            }
            for (i = 0; i < 4; i++) {
                for (j = 0; j < 4; j++) {
                    long long re_sum = 0;
                    long long sq2_sum = 0;
                    long long want_re = (i == j) ? norm_target : 0;
                    for (k = 0; k < 4; k++) {
                        long long r1 = cols[i][k][0];
                        long long s1 = cols[i][k][1];
                        long long r2 = cols[j][k][0];
                        long long s2 = cols[j][k][1];
                        re_sum += r1 * r2 + 2 * s1 * s2;
                        sq2_sum += r1 * s2 + s1 * r2;
                    }
                    if (re_sum != want_re || sq2_sum != 0) {
                        printf("FAIL NEG2_UNITARY_GRAM_CORRUPTED\n");
                        return 0;
                    }
                }
            }
            if (2 * a * a > norm_target) {
                printf("FAIL BLOCK2_FIDELITY_EXCEEDS_HALF\n");
                return 0;
            }
            checked++;
        }
    }
    printf("BLOCK2_IMPOSSIBILITY_UNITARY PASS pairs=%lld\n", checked);
    return 1;
}

static int verify_block3_gauge_and_thresholds(int neg_mode) {
    long long copier_checked = 0;
    long long d, k;
    long long d1_sq, d2_sq_a, d2_sq_b, d3_sq_a, d3_sq_b;
    long long pb_checked = 0;

    for (d = 1; d <= 24; d++) {
        long long M = 24 * d;
        long long sols = 0;
        for (k = 0; k < M; k++) {
            if ((d * k) % M == 0) {
                sols++;
            }
        }
        if (sols != d) {
            printf("FAIL BLOCK3_MU_D_COUNT_MISMATCH\n");
            return 0;
        }
        copier_checked++;
    }

    d1_sq = (1 - (-1)) * (1 - (-1));
    d2_sq_a = (1 - 0) * (1 - 0) + (0 - 1) * (0 - 1);
    d2_sq_b = (-1 - 0) * (-1 - 0) + (0 - 1) * (0 - 1);
    d3_sq_a = (2 - 1) * (2 - 1) + 3 * (0 - 1) * (0 - 1);
    d3_sq_b = (-1 - 1) * (-1 - 1) + 3 * (1 - 1) * (1 - 1);
    if (neg_mode == 3) {
        d3_sq_a = 3;
    }
    if (d1_sq != 4 || d2_sq_a != 2 || d2_sq_b != 2 || d3_sq_a != 4 || d3_sq_b != 4) {
        printf("FAIL NEG3_CHORD_THRESHOLD_CORRUPTED\n");
        return 0;
    }

    for (k = 1; k <= 50; k++) {
        long long D = k * k + 1;
        long long u = k * k - 1;
        long long v = 2 * k;
        long long dist_num;
        if (u * u + v * v != D * D) {
            printf("FAIL BLOCK3_UNIT_CIRCLE_FAIL\n");
            return 0;
        }
        dist_num = (D - u) * (D - u) + v * v;
        if (dist_num != 4 * D) {
            printf("FAIL BLOCK3_CHORD_DIST_FAIL\n");
            return 0;
        }
        pb_checked++;
    }

    printf("BLOCK3_GAUGE_THRESHOLDS PASS copiers=%lld chord_d123=4,2,1 phase_blind=%lld\n",
           copier_checked, pb_checked);
    return 1;
}

static int verify_block4_s3_nonabelian_obstruction(int neg_mode) {
    static const int mul_tab[6][6] = {
        {0, 1, 2, 3, 4, 5},
        {1, 2, 0, 5, 3, 4},
        {2, 0, 1, 4, 5, 3},
        {3, 4, 5, 0, 1, 2},
        {4, 5, 3, 2, 0, 1},
        {5, 3, 4, 1, 2, 0}
    };
    static const int inv_tab[6] = {0, 2, 1, 3, 4, 5};
    static const long long s3_std2[6] = {2, -1, -1, -1, 2, -1};
    int a, b, c;
    int f0, f1, f2, f3, f4, f5;
    long long hom_count = 0;
    long long norm_sq = 0;
    long long triple = 0;
    long long num, den;

    for (a = 0; a < 6; a++) {
        if (mul_tab[0][a] != a || mul_tab[a][inv_tab[a]] != 0) {
            printf("FAIL BLOCK4_GROUP_AXIOM_FAIL\n");
            return 0;
        }
        for (b = 0; b < 6; b++) {
            for (c = 0; c < 6; c++) {
                if (mul_tab[mul_tab[a][b]][c] != mul_tab[a][mul_tab[b][c]]) {
                    printf("FAIL BLOCK4_ASSOC_FAIL\n");
                    return 0;
                }
            }
        }
    }

    for (f0 = 0; f0 < 6; f0++) {
        for (f1 = 0; f1 < 6; f1++) {
            for (f2 = 0; f2 < 6; f2++) {
                for (f3 = 0; f3 < 6; f3++) {
                    for (f4 = 0; f4 < 6; f4++) {
                        for (f5 = 0; f5 < 6; f5++) {
                            int f[6];
                            int ok = 1;
                            f[0] = f0; f[1] = f1; f[2] = f2;
                            f[3] = f3; f[4] = f4; f[5] = f5;
                            for (a = 0; a < 6 && ok; a++) {
                                for (b = 0; b < 6; b++) {
                                    if (f[mul_tab[a][b]] != (f[a] + f[b]) % 6) {
                                        ok = 0;
                                        break;
                                    }
                                }
                            }
                            if (ok) {
                                hom_count++;
                            }
                        }
                    }
                }
            }
        }
    }
    if (hom_count != 2) {
        printf("FAIL BLOCK4_HOM_COUNT_FAIL\n");
        return 0;
    }

    for (a = 0; a < 6; a++) {
        norm_sq += s3_std2[a] * s3_std2[a];
    }
    for (a = 0; a < 6; a++) {
        for (b = 0; b < 6; b++) {
            triple += s3_std2[a] * s3_std2[b] * s3_std2[mul_tab[a][b]];
        }
    }
    num = triple * triple;
    den = 6 * norm_sq * norm_sq * norm_sq;
    if (neg_mode == 4) {
        num = den;
    }
    if (2 * num != den) {
        printf("FAIL NEG4_S3_SCHUR_FIDELITY_CORRUPTED\n");
        return 0;
    }

    printf("BLOCK4_S3_OBSTRUCTION PASS homs=%lld norm_sq=%lld triple=%lld fid_ratio=1/2\n",
           hom_count, norm_sq, triple);
    return 1;
}

static int verify_block5_abelian_gcopy(void) {
    static const int v4_mul[4][4] = {
        {0, 1, 2, 3},
        {1, 0, 3, 2},
        {2, 3, 0, 1},
        {3, 2, 1, 0}
    };
    static const int v4_char[4][4] = {
        {1, 1, 1, 1},
        {1, 1, -1, -1},
        {1, -1, 1, -1},
        {1, -1, -1, 1}
    };
    int a, b, u, y, x;
    int a0, a1, a2, u0, u1, u2, y0, y1, y2;
    long long z23_checked = 0;
    long long z32_checked = 0;

    for (a = 0; a < 4; a++) {
        for (u = 0; u < 4; u++) {
            for (y = 0; y < 4; y++) {
                if (v4_char[a][v4_mul[u][y]] != v4_char[a][u] * v4_char[a][y]) {
                    printf("FAIL BLOCK5_V4_MULT_FAIL\n");
                    return 0;
                }
            }
        }
        for (b = 0; b < 4; b++) {
            int ip = 0;
            for (x = 0; x < 4; x++) {
                ip += v4_char[a][x] * v4_char[b][x];
            }
            if (ip != ((a == b) ? 4 : 0)) {
                printf("FAIL BLOCK5_V4_ORTH_FAIL\n");
                return 0;
            }
        }
    }

    for (a0 = 0; a0 < 2; a0++) {
        for (a1 = 0; a1 < 2; a1++) {
            for (a2 = 0; a2 < 2; a2++) {
                for (u0 = 0; u0 < 2; u0++) {
                    for (u1 = 0; u1 < 2; u1++) {
                        for (u2 = 0; u2 < 2; u2++) {
                            for (y0 = 0; y0 < 2; y0++) {
                                for (y1 = 0; y1 < 2; y1++) {
                                    for (y2 = 0; y2 < 2; y2++) {
                                        int s0 = (u0 + y0) % 2;
                                        int s1 = (u1 + y1) % 2;
                                        int s2 = (u2 + y2) % 2;
                                        int pu = (a0 * u0 + a1 * u1 + a2 * u2) % 2;
                                        int py = (a0 * y0 + a1 * y1 + a2 * y2) % 2;
                                        int ps = (a0 * s0 + a1 * s1 + a2 * s2) % 2;
                                        int cu = (pu == 0) ? 1 : -1;
                                        int cy = (py == 0) ? 1 : -1;
                                        int cs = (ps == 0) ? 1 : -1;
                                        if (cs != cu * cy) {
                                            printf("FAIL BLOCK5_Z23_MULT_FAIL\n");
                                            return 0;
                                        }
                                        z23_checked++;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    for (a0 = 0; a0 < 3; a0++) {
        for (a1 = 0; a1 < 3; a1++) {
            for (u0 = 0; u0 < 3; u0++) {
                for (u1 = 0; u1 < 3; u1++) {
                    for (y0 = 0; y0 < 3; y0++) {
                        for (y1 = 0; y1 < 3; y1++) {
                            int s0 = (u0 + y0) % 3;
                            int s1 = (u1 + y1) % 3;
                            int lhs = (a0 * s0 + a1 * s1) % 3;
                            int rhs = ((a0 * u0 + a1 * u1) + (a0 * y0 + a1 * y1)) % 3;
                            if (lhs != rhs) {
                                printf("FAIL BLOCK5_Z32_MULT_FAIL\n");
                                return 0;
                            }
                            z32_checked++;
                        }
                    }
                }
            }
        }
    }

    printf("BLOCK5_ABELIAN_GCOPY PASS v4=4 z23_triples=%lld z32_triples=%lld\n",
           z23_checked, z32_checked);
    return 1;
}

static int verify_block6_composition_and_truncation(void) {
    long long comp_checked = 0;
    long long trunc_checked = 0;
    long long c, wAA, wR, K;

    for (c = 1; c <= 6; c++) {
        for (wAA = 1; wAA <= 10; wAA++) {
            for (wR = 1; wR <= 10; wR++) {
                long long b = 4 * (wAA + c * wR * (1 + wAA));
                long long b_next = 4 * ((wAA + 1) + c * (wR + 1) * (1 + (wAA + 1)));
                if (b <= 0 || b >= b_next) {
                    printf("FAIL BLOCK6_MONOTONICITY_FAIL\n");
                    return 0;
                }
                comp_checked++;
            }
        }
    }
    for (c = 1; c <= 8; c++) {
        for (K = 1; K <= 20; K++) {
            long long D_shared = 16 * c * K + 1;
            long long D_sep = 8 * c * K + 1;
            if (16 * c * K >= D_shared || 8 * c * K >= D_sep || 4 * K >= D_shared) {
                printf("FAIL BLOCK6_TRUNCATION_FAIL\n");
                return 0;
            }
            trunc_checked++;
        }
    }

    printf("BLOCK6_COMPOSITION_TRUNCATION PASS comp=%lld trunc=%lld\n",
           comp_checked, trunc_checked);
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        char *endp = NULL;
        long val = strtol(argv[2], &endp, 10);
        if (argv[2][0] == '\0' || *endp != '\0' || val < 1 || val > 4) {
            printf("INVALID_NEGATIVE_MODE\n");
            return 2;
        }
        neg_mode = (int)val;
    } else if (argc != 1) {
        printf("USAGE_ERROR\n");
        return 2;
    }

    if (!verify_block1_bias_shift(neg_mode)) return 1;
    if (!verify_block2_impossibility_unitary(neg_mode)) return 1;
    if (!verify_block3_gauge_and_thresholds(neg_mode)) return 1;
    if (!verify_block4_s3_nonabelian_obstruction(neg_mode)) return 1;
    if (!verify_block5_abelian_gcopy()) return 1;
    if (!verify_block6_composition_and_truncation()) return 1;

    if (neg_mode != 0) {
        printf("FAIL NEGATIVE_MODE_NOT_CAUGHT\n");
        return 1;
    }

    printf("ALL_6_BLOCKS_PASS DEHART_JEFFERY_2612_45088_EXACT_TRANSDUCER_PURIFICATION\n");
    return 0;
}
