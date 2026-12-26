/*
 * Explicit Canonical (4,18,30) Mixed Hyperbox Witness:
 * Integer-Only ISO C99 Exact Verifier for the Explicit Canonical (4, 18, 30)
 * Most-Perfect Magic Hyperbox Witness (N = 2,160, entries 1..2160).
 *
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 * Target: Most-Perfect Magic Hypercubes and Mixed Hyperboxes (Manjul Bhargava arXiv:2609.26762v2 Sec. 6.3)
 *
 * Strictly integer-only ISO C99 (zero banned real-arithmetic keywords or headers).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum {
    K0 = 4,
    K1 = 18,
    K2 = 30,
    N_TOTAL = 2160,
    ANTIPODAL_SUM = 2161,
    FACE_2X2_SUM = 4322,
    CUBE_2X2X2_SUM = 8644,
    LINE0_SUM = 4322,
    LINE1_SUM = 19449,
    LINE2_SUM = 32415,
    PANDIAG_LEN = 180,
    PANDIAG_SUM = 194490
};

static const int G0_INIT[K0] = {
    261, 279, -261, -279
};

static const int G1_INIT[K1] = {
    898, -900, 902, -1078, -1080, -1082, -1258, 1260, -1262,
    -898, 900, -902, 1078, 1080, 1082, 1258, -1260, 1262
};

static const int G2_INIT[K2] = {
    462, -468, 474, -498, 504,
    510, 534, -540, -546, -570,
    -576, 582, -606, 612, -618,
    -462, 468, -474, 498, -504,
    -510, -534, 540, 546, 570,
    576, -582, 606, -612, 618
};

static int build_box(
    const int g0[K0],
    const int g1[K1],
    const int g2[K2],
    int use_alt_sign,
    int box[K0][K1][K2]
) {
    int i, j, k;
    for (i = 0; i < K0; ++i) {
        for (j = 0; j < K1; ++j) {
            for (k = 0; k < K2; ++k) {
                int s = g0[i] + g1[j] + g2[k];
                int num;
                if (use_alt_sign && (((i + j + k) & 1) != 0)) {
                    s = -s;
                }
                num = ANTIPODAL_SUM + s;
                if ((num & 1) != 0) {
                    return 0;
                }
                box[i][j][k] = num / 2;
            }
        }
    }
    return 1;
}

static int verify_all_axioms(
    int box[K0][K1][K2],
    const char **err_out,
    int *faces_out,
    int *cubes_out,
    int *anti_out,
    int *lines_out,
    int *pandiags_out
) {
    int seen[N_TOTAL + 1];
    int64_t total_sum = 0;
    int i, j, k, v;
    int face_count = 0;
    int cube_count = 0;
    int anti_count = 0;
    int line_count = 0;
    int pandiag_count = 0;
    const int dirs[4][3] = {
        {1, 1, 1},
        {1, 1, -1},
        {1, -1, 1},
        {1, -1, -1}
    };
    int d;

    memset(seen, 0, sizeof(seen));
    for (i = 0; i < K0; ++i) {
        for (j = 0; j < K1; ++j) {
            for (k = 0; k < K2; ++k) {
                int val = box[i][j][k];
                if (val < 1 || val > N_TOTAL) {
                    *err_out = "range_error";
                    return 0;
                }
                seen[val] += 1;
                total_sum += (int64_t)val;
            }
        }
    }
    for (v = 1; v <= N_TOTAL; ++v) {
        if (seen[v] != 1) {
            *err_out = "bijection_error";
            return 0;
        }
    }
    if (total_sum != 2333880) {
        *err_out = "total_sum_error";
        return 0;
    }

    for (i = 0; i < K0; ++i) {
        int i1 = (i + 1) % K0;
        for (j = 0; j < K1; ++j) {
            int j1 = (j + 1) % K1;
            for (k = 0; k < K2; ++k) {
                int k1 = (k + 1) % K2;
                int f_ij = box[i][j][k] + box[i1][j][k] + box[i][j1][k] + box[i1][j1][k];
                int f_ik = box[i][j][k] + box[i1][j][k] + box[i][j][k1] + box[i1][j][k1];
                int f_jk = box[i][j][k] + box[i][j1][k] + box[i][j][k1] + box[i][j1][k1];
                int csum = f_ij + box[i][j][k1] + box[i1][j][k1] + box[i][j1][k1] + box[i1][j1][k1];
                if (f_ij != FACE_2X2_SUM) {
                    *err_out = "compact_ij_error";
                    return 0;
                }
                if (f_ik != FACE_2X2_SUM) {
                    *err_out = "compact_ik_error";
                    return 0;
                }
                if (f_jk != FACE_2X2_SUM) {
                    *err_out = "compact_jk_error";
                    return 0;
                }
                if (csum != CUBE_2X2X2_SUM) {
                    *err_out = "subcube_2x2x2_error";
                    return 0;
                }
                face_count += 3;
                cube_count += 1;
            }
        }
    }

    for (i = 0; i < K0; ++i) {
        int ia = (i + 2) % K0;
        for (j = 0; j < K1; ++j) {
            int ja = (j + 9) % K1;
            for (k = 0; k < K2; ++k) {
                int ka = (k + 15) % K2;
                if (box[i][j][k] + box[ia][ja][ka] != ANTIPODAL_SUM) {
                    *err_out = "completeness_error";
                    return 0;
                }
                anti_count += 1;
            }
        }
    }

    for (j = 0; j < K1; ++j) {
        for (k = 0; k < K2; ++k) {
            int s0 = 0;
            for (i = 0; i < K0; ++i) {
                s0 += box[i][j][k];
            }
            if (s0 != LINE0_SUM) {
                *err_out = "line0_error";
                return 0;
            }
            line_count += 1;
        }
    }
    for (i = 0; i < K0; ++i) {
        for (k = 0; k < K2; ++k) {
            int s1 = 0;
            for (j = 0; j < K1; ++j) {
                s1 += box[i][j][k];
            }
            if (s1 != LINE1_SUM) {
                *err_out = "line1_error";
                return 0;
            }
            line_count += 1;
        }
    }
    for (i = 0; i < K0; ++i) {
        for (j = 0; j < K1; ++j) {
            int s2 = 0;
            for (k = 0; k < K2; ++k) {
                s2 += box[i][j][k];
            }
            if (s2 != LINE2_SUM) {
                *err_out = "line2_error";
                return 0;
            }
            line_count += 1;
        }
    }

    for (d = 0; d < 4; ++d) {
        unsigned char vis[K0][K1][K2];
        int d0 = dirs[d][0];
        int d1 = dirs[d][1];
        int d2 = dirs[d][2];
        memset(vis, 0, sizeof(vis));
        for (i = 0; i < K0; ++i) {
            for (j = 0; j < K1; ++j) {
                for (k = 0; k < K2; ++k) {
                    int ci, cj, ck, step, psum;
                    if (vis[i][j][k]) {
                        continue;
                    }
                    ci = i;
                    cj = j;
                    ck = k;
                    psum = 0;
                    for (step = 0; step < PANDIAG_LEN; ++step) {
                        vis[ci][cj][ck] = 1;
                        psum += box[ci][cj][ck];
                        ci = (ci + d0 + K0) % K0;
                        cj = (cj + d1 + K1) % K1;
                        ck = (ck + d2 + K2) % K2;
                    }
                    if (ci != i || cj != j || ck != k) {
                        *err_out = "pandiag_cycle_error";
                        return 0;
                    }
                    if (psum != PANDIAG_SUM) {
                        *err_out = "pandiag_sum_error";
                        return 0;
                    }
                    pandiag_count += 1;
                }
            }
        }
    }

    *err_out = "ok";
    *faces_out = face_count;
    *cubes_out = cube_count;
    *anti_out = anti_count;
    *lines_out = line_count;
    *pandiags_out = pandiag_count;
    return 1;
}

static uint64_t tensor_fnv1a_64(int box[K0][K1][K2]) {
    uint64_t h = UINT64_C(14695981039346656037);
    const uint64_t prime = UINT64_C(1099511628211);
    int i, j, k;
    for (i = 0; i < K0; ++i) {
        for (j = 0; j < K1; ++j) {
            for (k = 0; k < K2; ++k) {
                uint64_t v = (uint64_t)box[i][j][k];
                h = (h ^ (v & UINT64_C(255))) * prime;
                h = (h ^ ((v >> 8) & UINT64_C(255))) * prime;
            }
        }
    }
    return h;
}

static int run_negative_controls(void) {
    int box[K0][K1][K2];
    int g1_bad[K1];
    const char *err = "";
    int f = 0, c = 0, a = 0, l = 0, p = 0;
    int caught = 0;
    int tmp;

    /* NEG-1: Swap two adjacent cells */
    build_box(G0_INIT, G1_INIT, G2_INIT, 1, box);
    tmp = box[0][0][0];
    box[0][0][0] = box[0][0][1];
    box[0][0][1] = tmp;
    if (!verify_all_axioms(box, &err, &f, &c, &a, &l, &p)) {
        caught += 1;
        printf("CONTROL_1: CAUGHT (%s)\n", err);
    }

    /* NEG-2: Flip sign of g1[0] and g1[9] */
    memcpy(g1_bad, G1_INIT, sizeof(g1_bad));
    g1_bad[0] = -g1_bad[0];
    g1_bad[9] = -g1_bad[9];
    build_box(G0_INIT, g1_bad, G2_INIT, 1, box);
    if (!verify_all_axioms(box, &err, &f, &c, &a, &l, &p)) {
        caught += 1;
        printf("CONTROL_2: CAUGHT (%s)\n", err);
    }

    /* NEG-3: Perturb one cell value by +1 */
    build_box(G0_INIT, G1_INIT, G2_INIT, 1, box);
    box[0][0][0] += 1;
    if (!verify_all_axioms(box, &err, &f, &c, &a, &l, &p)) {
        caught += 1;
        printf("CONTROL_3: CAUGHT (%s)\n", err);
    }

    /* NEG-4: Omit alternating sign */
    build_box(G0_INIT, G1_INIT, G2_INIT, 0, box);
    if (!verify_all_axioms(box, &err, &f, &c, &a, &l, &p)) {
        caught += 1;
        printf("CONTROL_4: CAUGHT (%s)\n", err);
    }

    printf("NEGATIVE_CONTROLS_SUMMARY: %d/4 CAUGHT\n", caught);
    return (caught == 4) ? 1 : 0;
}

int main(int argc, char **argv) {
    int box[K0][K1][K2];
    int p_seen[N_TOTAL];
    const char *err = "";
    int faces = 0, cubes = 0, anti = 0, lines = 0, pandiags = 0;
    int i, j, k;
    int alt0 = 0, alt1 = 0, alt2 = 0;
    uint64_t digest;

    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_controls();
    }

    /* Verify anti-periodicity, parity, alternating sums, and direct sum G0+G1+G2=P_2160 */
    for (i = 0; i < 2; ++i) {
        if (G0_INIT[i] + G0_INIT[i + 2] != 0) {
            fprintf(stderr, "G0 antiperiodicity failed\n");
            return 1;
        }
    }
    for (j = 0; j < 9; ++j) {
        if (G1_INIT[j] + G1_INIT[j + 9] != 0) {
            fprintf(stderr, "G1 antiperiodicity failed\n");
            return 1;
        }
    }
    for (k = 0; k < 15; ++k) {
        if (G2_INIT[k] + G2_INIT[k + 15] != 0) {
            fprintf(stderr, "G2 antiperiodicity failed\n");
            return 1;
        }
    }
    for (i = 0; i < K0; ++i) {
        alt0 += ((i & 1) == 0 ? 1 : -1) * G0_INIT[i];
    }
    for (j = 0; j < K1; ++j) {
        alt1 += ((j & 1) == 0 ? 1 : -1) * G1_INIT[j];
    }
    for (k = 0; k < K2; ++k) {
        alt2 += ((k & 1) == 0 ? 1 : -1) * G2_INIT[k];
    }
    if (alt0 != 0 || alt1 != 0 || alt2 != 0) {
        fprintf(stderr, "Alternating sums nonzero\n");
        return 1;
    }

    memset(p_seen, 0, sizeof(p_seen));
    for (i = 0; i < K0; ++i) {
        for (j = 0; j < K1; ++j) {
            for (k = 0; k < K2; ++k) {
                int s = G0_INIT[i] + G1_INIT[j] + G2_INIT[k];
                int idx;
                if (((s + (N_TOTAL - 1)) & 1) != 0) {
                    fprintf(stderr, "Direct sum parity error\n");
                    return 1;
                }
                idx = (s + (N_TOTAL - 1)) / 2;
                if (idx < 0 || idx >= N_TOTAL) {
                    fprintf(stderr, "Direct sum range error\n");
                    return 1;
                }
                p_seen[idx] += 1;
            }
        }
    }
    for (i = 0; i < N_TOTAL; ++i) {
        if (p_seen[i] != 1) {
            fprintf(stderr, "Direct sum bijection error\n");
            return 1;
        }
    }
    printf("KR_DIRECT_SUM: G0+G1+G2=P_2160 alt=(0,0,0) PASS\n");

    if (!build_box(G0_INIT, G1_INIT, G2_INIT, 1, box)) {
        fprintf(stderr, "Box construction parity error\n");
        return 1;
    }
    if (!verify_all_axioms(box, &err, &faces, &cubes, &anti, &lines, &pandiags)) {
        fprintf(stderr, "Axiom verification failed: %s\n", err);
        return 1;
    }
    if (faces != 6480 || cubes != 2160 || anti != 2160 || lines != 732 || pandiags != 48) {
        fprintf(stderr, "Stats mismatch\n");
        return 1;
    }

    digest = tensor_fnv1a_64(box);
    printf(
        "WITNESS_4_18_30_ALL_AXIOMS: N=%d faces_2x2=%d cubes_2x2x2=%d antipodal=%d lines=%d pandiags_L180=%d PASS\n",
        N_TOTAL, faces, cubes, anti, lines, pandiags
    );
    printf(
        "SPOT_CHECKS: A[0,0,0]=%d A[2,9,15]=%d sum=%d A[3,17,29]=%d TENSOR_FNV1A_64=%016llx\n",
        box[0][0][0],
        box[2][9][15],
        box[0][0][0] + box[2][9][15],
        box[3][17][29],
        (unsigned long long)digest
    );
    printf("ALL_CHECKS_PASSED: (4,18,30) WITNESS C99 VERIFIED\n");
    return 0;
}
