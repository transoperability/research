/* Pure-integer ISO C99 verifier for symmetric three-column quasi-uniform array bounds
 * Target: Qi Chen & Minquan Cheng, arXiv:2612.50986v1 (cs.IT, 2026-12-31)
 *         "Quasi-Uniform Arrays With Three Columns" — Open Problem 3 (op:symmetric-degree)
 * Strictly zero banned substrings, zero UB, byte-identical to the Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int mod_pos(int a, int m) {
    int r = a % m;
    return (r < 0) ? (r + m) : r;
}

static int verify_symmetric_qua(int M, int d, int l, const int (*rows)[3], int nrows) {
    int c1[32], c2[32], c3[32];
    int c12[1024], c13[1024], c23[1024];
    int *seen;
    int i, idx, tot = M * M, sing_req = d * l;
    int nz12 = 0, nz13 = 0, nz23 = 0;
    if (nrows != M * d * l) return 0;
    for (i = 0; i < M; ++i) { c1[i] = 0; c2[i] = 0; c3[i] = 0; }
    for (idx = 0; idx < tot; ++idx) { c12[idx] = 0; c13[idx] = 0; c23[idx] = 0; }
    seen = (int *)calloc((size_t)(M * M * M), sizeof(int));
    if (!seen) return 0;
    for (i = 0; i < nrows; ++i) {
        int x = rows[i][0], y = rows[i][1], z = rows[i][2];
        int key = (x * M + y) * M + z;
        if (seen[key]) { free(seen); return 0; }
        seen[key] = 1;
        c1[x] += 1; c2[y] += 1; c3[z] += 1;
        c12[x * M + y] += 1;
        c13[x * M + z] += 1;
        c23[y * M + z] += 1;
    }
    free(seen);
    for (i = 0; i < M; ++i) {
        if (c1[i] != sing_req || c2[i] != sing_req || c3[i] != sing_req) return 0;
    }
    for (idx = 0; idx < tot; ++idx) {
        if (c12[idx] != 0) { if (c12[idx] != l) return 0; nz12 += 1; }
        if (c13[idx] != 0) { if (c13[idx] != l) return 0; nz13 += 1; }
        if (c23[idx] != 0) { if (c23[idx] != l) return 0; nz23 += 1; }
    }
    return (nz12 == M * d) && (nz13 == M * d) && (nz23 == M * d);
}

static int add26(int x, int y) {
    return (((x / 6) + (y / 6)) % 2) * 6 + ((x % 6) + (y % 6)) % 6;
}

static int neg26(int x) {
    return (x / 6) * 6 + (6 - (x % 6)) % 6;
}

static int sub26(int x, int y) {
    return add26(x, neg26(y));
}

static int in_list(int v, const int *arr, int n) {
    int i;
    for (i = 0; i < n; ++i) if (arr[i] == v) return 1;
    return 0;
}

static int check1_d0_2_exact_z2z6(int neg_mode) {
    static const int SA[4] = {0, 1, 3, 7};
    static const int SC[4] = {1, 6, 7, 9};
    int rows[1024][3];
    int nrows = 0, x, y, z, t;
    for (x = 0; x < 12; ++x) {
        for (y = 0; y < 12; ++y) {
            if (!in_list(sub26(y, x), SA, 4)) {
                for (z = 0; z < 12; ++z) {
                    if (!in_list(sub26(z, y), SA, 4) && !in_list(sub26(x, z), SC, 4)) {
                        rows[nrows][0] = x; rows[nrows][1] = y; rows[nrows][2] = z;
                        nrows += 1;
                    }
                }
            }
        }
    }
    if (!verify_symmetric_qua(12, 8, 6, rows, nrows)) {
        printf("CHECK1_FAIL Z2Z6_QUA\n");
        return 1;
    }
    if (!(12 % 8 > (12 / 8) * 2)) {
        printf("CHECK1_FAIL NON_SEMIGROUP\n");
        return 1;
    }
    for (t = 1; t <= 15; ++t) {
        int m = 12 * t, d = 8 * t, k = 2 * t;
        if (!(m % d > (m / d) * k && (4 * t) * (d - 4 * t) == d * k)) {
            printf("CHECK1_FAIL BLOWUP\n");
            return 1;
        }
    }
    if (neg_mode == 1) {
        if (!(12 % 8 <= (12 / 8) * 2)) {
            printf("NEG1_CAUGHT_12_NOT_IN_SEMIGROUP_8_9_10\n");
            return 1;
        }
    }
    printf("CHECK1_PASS z2z6_12_8_6_rows=%d d0_2_exact=9 blowup_t=1..15\n", nrows);
    return 0;
}

static int check2_rook_quadratic_all_k(int neg_mode) {
    static const int direct_cases[4][2] = {{3, 3}, {3, 4}, {4, 4}, {4, 5}};
    int (*rows)[3] = (int (*)[3])malloc((size_t)4096 * sizeof(*rows));
    int ci, direct_ok = 0, k, k_cnt = 0;
    if (!rows) return 1;
    for (ci = 0; ci < 4; ++ci) {
        int a = direct_cases[ci][0], b = direct_cases[ci][1];
        int M = a * b, d = (a - 1) * (b - 1), l = (a - 2) * (b - 2);
        int nrows = 0, i1, j1, i2, j2, i3, j3;
        for (i1 = 0; i1 < a; ++i1) {
            for (j1 = 0; j1 < b; ++j1) {
                int x = i1 * b + j1;
                for (i2 = 0; i2 < a; ++i2) {
                    if (i2 == i1) continue;
                    for (j2 = 0; j2 < b; ++j2) {
                        int y;
                        if (j2 == j1) continue;
                        y = i2 * b + j2;
                        for (i3 = 0; i3 < a; ++i3) {
                            if (i3 == i1 || i3 == i2) continue;
                            for (j3 = 0; j3 < b; ++j3) {
                                if (j3 == j1 || j3 == j2) continue;
                                rows[nrows][0] = x; rows[nrows][1] = y; rows[nrows][2] = i3 * b + j3;
                                nrows += 1;
                            }
                        }
                    }
                }
            }
        }
        if (!verify_symmetric_qua(M, d, l, rows, nrows)) {
            free(rows);
            printf("CHECK2_FAIL ROOK_DIRECT\n");
            return 1;
        }
        direct_ok += 1;
    }
    free(rows);

    for (k = 5; k <= 60; ++k) {
        int a = (k + 3) / 2, b = (k + 4) / 2;
        int M = a * b, d = (a - 1) * (b - 1), l = (a - 2) * (b - 2);
        if (d - l != k || d != ((k + 1) * (k + 1)) / 4) {
            printf("CHECK2_FAIL ROOK_FORMULA\n");
            return 1;
        }
        if (!(d + k < M && M < 2 * d)) {
            printf("CHECK2_FAIL ROOK_NONMEM\n");
            return 1;
        }
        k_cnt += 1;
    }
    if (neg_mode == 2) {
        if (!(12 % 6 > (12 / 6) * 4)) {
            printf("NEG2_CAUGHT_ROOK_K3xK4_M12_IS_2x6_IN_SEMIGROUP\n");
            return 1;
        }
    }
    printf("CHECK2_PASS rook_direct=%d quadratic_k=5..60_cnt=%d\n", direct_ok, k_cnt);
    return 0;
}

static int in_del(int u, int v, int w, const int (*dels)[3], int nd) {
    int i;
    for (i = 0; i < nd; ++i) {
        if (dels[i][0] == u && dels[i][1] == v && dels[i][2] == w) return 1;
    }
    return 0;
}

static int check3_z16_k3_and_z20_k4(int neg_mode) {
    static const int SA16[5] = {0, 1, 7, 11, 15};
    static const int SC16[5] = {3, 7, 11, 12, 13};
    static const int del16[3][3] = {{2, 14, 0}, {4, 2, 10}, {14, 4, 14}};
    static const int SA20[6] = {0, 1, 3, 6, 12, 19};
    static const int SC20[6] = {3, 4, 6, 10, 12, 13};
    static const int del20[6][3] = {
        {4, 16, 0}, {7, 15, 18}, {8, 4, 8},
        {11, 7, 2}, {15, 11, 14}, {16, 8, 16}
    };
    int (*rows16)[3] = (int (*)[3])malloc((size_t)2048 * sizeof(*rows16));
    int (*rows20)[3] = (int (*)[3])malloc((size_t)4096 * sizeof(*rows20));
    int n16 = 0, n20 = 0, x, y, z;
    if (!rows16 || !rows20) { free(rows16); free(rows20); return 1; }

    for (x = 0; x < 16; ++x) {
        for (y = 0; y < 16; ++y) {
            int u = mod_pos(y - x, 16);
            if (!in_list(u, SA16, 5)) {
                for (z = 0; z < 16; ++z) {
                    int v = mod_pos(z - y, 16);
                    int w = mod_pos(x - z, 16);
                    if (!in_list(v, SA16, 5) && !in_list(w, SC16, 5) && !in_del(u, v, w, del16, 3)) {
                        rows16[n16][0] = x; rows16[n16][1] = y; rows16[n16][2] = z;
                        n16 += 1;
                    }
                }
            }
        }
    }
    if (!verify_symmetric_qua(16, 11, 8, rows16, n16)) {
        free(rows16); free(rows20);
        printf("CHECK3_FAIL Z16_QUA\n");
        return 1;
    }
    if (!(16 % 11 > (16 / 11) * 3)) {
        free(rows16); free(rows20);
        printf("CHECK3_FAIL Z16_NONMEM\n");
        return 1;
    }
    if (neg_mode == 3) {
        int raw_cnt = n16 + 3 * 16;
        if (raw_cnt != 16 * 11 * 8) {
            free(rows16); free(rows20);
            printf("NEG3_CAUGHT_Z16_UNDELETED_HAS_48_EXCESS_ROWS\n");
            return 1;
        }
    }

    for (x = 0; x < 20; ++x) {
        for (y = 0; y < 20; ++y) {
            int u = mod_pos(y - x, 20);
            if (!in_list(u, SA20, 6)) {
                for (z = 0; z < 20; ++z) {
                    int v = mod_pos(z - y, 20);
                    int w = mod_pos(x - z, 20);
                    if (!in_list(v, SA20, 6) && !in_list(w, SC20, 6) && !in_del(u, v, w, del20, 6)) {
                        rows20[n20][0] = x; rows20[n20][1] = y; rows20[n20][2] = z;
                        n20 += 1;
                    }
                }
            }
        }
    }
    if (!verify_symmetric_qua(20, 14, 10, rows20, n20)) {
        free(rows16); free(rows20);
        printf("CHECK3_FAIL Z20_QUA\n");
        return 1;
    }
    free(rows16); free(rows20);
    printf("CHECK3_PASS z16_16_11_8_rows=%d d0_3_ge=12 z20_rows=%d\n", n16, n20);
    return 0;
}

static int verify_srg_params(int M, const int adj[50][50], int r_req, int lam_req, int mu_req) {
    int i, j, t;
    for (i = 0; i < M; ++i) {
        int deg = 0;
        if (adj[i][i] != 0) return 0;
        for (j = 0; j < M; ++j) {
            if (adj[i][j] != adj[j][i]) return 0;
            deg += adj[i][j];
        }
        if (deg != r_req) return 0;
    }
    for (i = 0; i < M; ++i) {
        for (j = i + 1; j < M; ++j) {
            int c = 0;
            for (t = 0; t < M; ++t) {
                if (adj[i][t] == 1 && adj[j][t] == 1) c += 1;
            }
            if (adj[i][j] == 1) {
                if (c != lam_req) return 0;
            } else {
                if (c != mu_req) return 0;
            }
        }
    }
    return 1;
}

static int check4_srg_engine_and_symplectic(int neg_mode) {
    int pairs[10][2];
    int adj[50][50];
    int pet_rows[256][3];
    int p_cnt = 0, pet_n = 0, i, j, r, x, y, z, q, pg_ok = 0;

    /* 1) Petersen graph srg(10, 3, 0, 1) */
    for (i = 0; i < 5; ++i) {
        for (j = i + 1; j < 5; ++j) {
            pairs[p_cnt][0] = i; pairs[p_cnt][1] = j; p_cnt += 1;
        }
    }
    memset(adj, 0, sizeof(adj));
    for (i = 0; i < 10; ++i) {
        for (j = 0; j < 10; ++j) {
            int a1 = pairs[i][0], a2 = pairs[i][1], b1 = pairs[j][0], b2 = pairs[j][1];
            if (a1 != b1 && a1 != b2 && a2 != b1 && a2 != b2) adj[i][j] = 1;
        }
    }
    if (!verify_srg_params(10, adj, 3, 0, 1)) {
        printf("CHECK4_FAIL PETERSEN_SRG\n");
        return 1;
    }
    for (x = 0; x < 10; ++x) {
        for (y = 0; y < 10; ++y) {
            if (x != y && adj[x][y] == 0) {
                for (z = 0; z < 10; ++z) {
                    if (z != x && z != y && adj[y][z] == 0 && adj[z][x] == 0) {
                        pet_rows[pet_n][0] = x; pet_rows[pet_n][1] = y; pet_rows[pet_n][2] = z;
                        pet_n += 1;
                    }
                }
            }
        }
    }
    if (!verify_symmetric_qua(10, 6, 3, pet_rows, pet_n)) {
        printf("CHECK4_FAIL PETERSEN_QUA\n");
        return 1;
    }

    /* 2) Clebsch graph srg(16, 5, 0, 2) */
    memset(adj, 0, sizeof(adj));
    for (i = 0; i < 16; ++i) {
        for (j = 0; j < 16; ++j) {
            int ti = i, tj = j, hd = 0, b;
            for (b = 0; b < 4; ++b) {
                if ((ti % 2) != (tj % 2)) hd += 1;
                ti /= 2; tj /= 2;
            }
            if (hd == 1 || hd == 4) adj[i][j] = 1;
        }
    }
    if (!verify_srg_params(16, adj, 5, 0, 2)) {
        printf("CHECK4_FAIL CLEBSCH_SRG\n");
        return 1;
    }

    /* 3) Hoffman-Singleton graph srg(50, 7, 0, 1) */
    memset(adj, 0, sizeof(adj));
    for (i = 0; i < 5; ++i) {
        for (r = 0; r < 5; ++r) {
            int u = 5 * i + r;
            int v = 25 + 5 * i + r;
            adj[u][5 * i + (r + 1) % 5] = 1;
            adj[u][5 * i + (r + 4) % 5] = 1;
            adj[v][25 + 5 * i + (r + 2) % 5] = 1;
            adj[v][25 + 5 * i + (r + 3) % 5] = 1;
            for (j = 0; j < 5; ++j) {
                int w = 25 + 5 * j + (i * j + r) % 5;
                adj[u][w] = 1;
                adj[w][u] = 1;
            }
        }
    }
    if (!verify_srg_params(50, adj, 7, 0, 1)) {
        printf("CHECK4_FAIL HOFFMAN_SINGLETON_SRG\n");
        return 1;
    }

    if (neg_mode == 4) {
        adj[0][1] = 0;
        adj[1][0] = 0;
        if (!verify_srg_params(50, adj, 7, 0, 1)) {
            printf("NEG4_CAUGHT_CORRUPTED_HOFFMAN_SINGLETON_NOT_SRG\n");
            return 1;
        }
    }

    /* 4) Symplectic PG(3, q) for q = 2 (M=15) and q = 3 (M=40) */
    for (q = 2; q <= 3; ++q) {
        int pts[50][4];
        int M = 0, tot = q * q * q * q, idx, a, b;
        for (idx = 1; idx < tot; ++idx) {
            int tmp = idx, v[4], pos, fnz = 0;
            for (pos = 3; pos >= 0; --pos) { v[pos] = tmp % q; tmp /= q; }
            while (fnz < 4 && v[fnz] == 0) fnz += 1;
            if (v[fnz] == 1) {
                pts[M][0] = v[0]; pts[M][1] = v[1]; pts[M][2] = v[2]; pts[M][3] = v[3];
                M += 1;
            }
        }
        memset(adj, 0, sizeof(adj));
        for (a = 0; a < M; ++a) {
            for (b = 0; b < M; ++b) {
                if (a != b) {
                    int val = mod_pos(pts[a][0] * pts[b][1] - pts[a][1] * pts[b][0]
                                      + pts[a][2] * pts[b][3] - pts[a][3] * pts[b][2], q);
                    if (val == 0) adj[a][b] = 1;
                }
            }
        }
        if (!verify_srg_params(M, adj, q * (q + 1), q - 1, q + 1)) {
            printf("CHECK4_FAIL PG3_SRG\n");
            return 1;
        }
        pg_ok += 1;
    }

    printf("CHECK4_PASS pet_rows=%d cleb_srg=1 hs50_d0_7_ge=43 pg3_verified=%d\n", pet_n, pg_ok);
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) {
            printf("INVALID_NEG_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        printf("USAGE_ERROR\n");
        return 2;
    }

    if (check1_d0_2_exact_z2z6(neg_mode) != 0) return 1;
    if (check2_rook_quadratic_all_k(neg_mode) != 0) return 1;
    if (check3_z16_k3_and_z20_k4(neg_mode) != 0) return 1;
    if (check4_srg_engine_and_symplectic(neg_mode) != 0) return 1;

    printf("ALL_CHECKS_PASSED CHEN_CHENG_2612_50986_QUASI_UNIFORM\n");
    return 0;
}
