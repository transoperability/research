/*
 * verify_rate_weight_bound.c
 * Exact integer-only ISO C99 verifier for this note:
 * Sharpened universal check-weight vs. rate ceiling for d >= 3 binary stabilizer codes:
 *   (6w + 1)(n - k) >= 18n + 1
 *
 * Dual-compile check:
 *   clang -std=c99 -O3 -Wall -Wextra -Werror verify_rate_weight_bound.c -o /tmp/v49_o3
 *   clang -std=c99 -O1 -g -Wall -Wextra -Werror -fsanitize=undefined verify_rate_weight_bound.c -o /tmp/v49_ub
 *   diff <(/tmp/v49_o3) <(/tmp/v49_ub)   (0 bytes)
 *   /tmp/v49_o3 --negative               (RC=1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void fail_exit(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static int symp(int a, int b) {
    return ((a & 1) * ((b >> 1) & 1)) ^ (((a >> 1) & 1) * (b & 1));
}

static void check_all_column_patterns(int *out_tot, int *out_nonmono, int *out_r4_2p) {
    int tot = 0, non_mono = 0, r4_2p = 0;
    for (int r = 2; r <= 6; ++r) {
        int limit = 1;
        for (int k = 0; k < r; ++k) limit *= 3;
        for (int code = 0; code < limit; ++code) {
            int tup[6];
            int counts[3] = {0, 0, 0};
            int tmp = code;
            for (int i = 0; i < r; ++i) {
                tup[i] = (tmp % 3) + 1;
                counts[tup[i] - 1] += 1;
                tmp /= 3;
            }
            tot += 1;
            int max_c = counts[0];
            if (counts[1] > max_c) max_c = counts[1];
            if (counts[2] > max_c) max_c = counts[2];
            if (max_c == r) continue;
            non_mono += 1;

            int odd = 0;
            for (int i = 0; i < r; ++i) {
                int mu = counts[tup[i] - 1];
                if (((r - mu) & 1) != 0) odd += 1;
            }
            int is_u34 = ((r == 3 || r == 4) && max_c == r - 1) ? 1 : 0;
            if (r == 2) {
                if (odd != 2) fail_exit("r=2 odd != 2");
            } else {
                if (odd > 2 * (r - 3) + 2 * is_u34) fail_exit("odd parity bound failed");
            }
            if (is_u34) {
                int maj_p = (counts[0] == r - 1) ? 1 : ((counts[1] == r - 1) ? 2 : 3);
                int ssum = 0;
                for (int i = 0; i < r; ++i) ssum += symp(maj_p, tup[i]);
                if (ssum != 1) fail_exit("unit syndrome check failed");
            }
            if (r == 4 && tup[0] != tup[1] && tup[2] != tup[3]) {
                r4_2p += 1;
                int n_zero = (counts[0] == 0) + (counts[1] == 0) + (counts[2] == 0);
                if (n_zero == 1) {
                    if (odd != 0) fail_exit("r=4 2+2 odd != 0");
                } else if (n_zero == 0) {
                    if (odd != 2) fail_exit("r=4 2+1+1 odd != 2");
                    int rep_p = (counts[0] == 2) ? 1 : ((counts[1] == 2) ? 2 : 3);
                    int s0 = -1, s1 = -1;
                    for (int i = 0; i < 4; ++i) {
                        if (tup[i] != rep_p) {
                            if (s0 < 0) s0 = i; else s1 = i;
                        }
                    }
                    if (s0 < 0 || s1 < 0 || symp(tup[s0], tup[s1]) != 1) {
                        fail_exit("2+1+1 singleton anticomm fail");
                    }
                    int mask_sing = (1 << s0) | (1 << s1);
                    int mask_rep = 0;
                    for (int i = 0; i < 4; ++i) {
                        if (symp(rep_p, tup[i])) mask_rep |= (1 << i);
                    }
                    if (mask_rep != mask_sing) fail_exit("2+1+1 syndrome mismatch");
                } else {
                    fail_exit("impossible r=4 2-pair multiplicity");
                }
            }
        }
    }
    *out_tot = tot;
    *out_nonmono = non_mono;
    *out_r4_2p = r4_2p;
}

static int qidx_torus(int i, int j, int W, int H, int sub) {
    int ii = ((i % W) + W) % W;
    int jj = ((j % H) + H) % H;
    return (ii * H + jj) * 5 + sub;
}

static int check_banana_2x2(void) {
    /* [[20, 8, 3; w=5]] Banana torus code (W=2, H=2, n=20, m=12) */
    const int W = 2, H = 2, n = 20, m = 12;
    const int X = 1, Z = 2, Y = 3;
    int G[12][20];
    memset(G, 0, sizeof(G));
    int row = 0;
    for (int i = 0; i < W; ++i) {
        for (int j = 0; j < H; ++j) {
            G[row][qidx_torus(i, j, W, H, 0)] = Z;
            G[row][qidx_torus(i - 1, j, W, H, 2)] = X;
            G[row][qidx_torus(i, j + 1, W, H, 4)] = X;
            G[row][qidx_torus(i, j, W, H, 1)] = Y;
            G[row][qidx_torus(i - 1, j, W, H, 3)] = Y;
            row++;

            G[row][qidx_torus(i, j, W, H, 2)] = Z;
            G[row][qidx_torus(i, j, W, H, 4)] = X;
            G[row][qidx_torus(i, j, W, H, 0)] = X;
            G[row][qidx_torus(i, j, W, H, 1)] = Z;
            G[row][qidx_torus(i, j, W, H, 3)] = Z;
            row++;

            G[row][qidx_torus(i, j, W, H, 4)] = Z;
            G[row][qidx_torus(i + 1, j, W, H, 0)] = X;
            G[row][qidx_torus(i, j - 1, W, H, 2)] = X;
            G[row][qidx_torus(i, j - 1, W, H, 1)] = X;
            G[row][qidx_torus(i, j, W, H, 3)] = X;
            row++;
        }
    }
    /* Weight 5 + commutation */
    for (int r = 0; r < m; ++r) {
        int wt = 0;
        for (int c = 0; c < n; ++c) wt += (G[r][c] != 0);
        if (wt != 5) fail_exit("Banana wt != 5");
    }
    for (int r1 = 0; r1 < m; ++r1) {
        for (int r2 = r1 + 1; r2 < m; ++r2) {
            int s = 0;
            for (int c = 0; c < n; ++c) s ^= symp(G[r1][c], G[r2][c]);
            if (s != 0) fail_exit("Banana non-commuting");
        }
    }
    /* Rank over F2 on 40-bit uint64_t */
    uint64_t basis[12];
    int rank = 0;
    for (int r = 0; r < m; ++r) {
        uint64_t v = 0;
        for (int c = 0; c < n; ++c) v |= ((uint64_t)G[r][c]) << (2 * c);
        for (int b = 0; b < rank; ++b) {
            if ((v ^ basis[b]) < v) v ^= basis[b];
        }
        if (v != 0) {
            basis[rank++] = v;
            /* keep sorted descending */
            for (int a = rank - 1; a > 0 && basis[a] > basis[a - 1]; --a) {
                uint64_t t = basis[a]; basis[a] = basis[a - 1]; basis[a - 1] = t;
            }
        }
    }
    if (rank != 12) fail_exit("Banana rank != 12");

    /* All 60 single-qubit syndromes nonzero and distinct */
    int seen[4096];
    memset(seen, 0, sizeof(seen));
    int n_syns = 0;
    for (int c = 0; c < n; ++c) {
        for (int err = 1; err <= 3; ++err) {
            int syn = 0;
            for (int r = 0; r < m; ++r) {
                if (symp(err, G[r][c])) syn |= (1 << r);
            }
            if (syn == 0 || seen[syn]) fail_exit("Banana distance < 3");
            seen[syn] = 1;
            n_syns += 1;
        }
    }
    return n_syns;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) {
            neg_mode = 1;
        } else {
            fail_exit("unknown flag");
        }
    }

    int tot = 0, non_mono = 0, r4_2p = 0;
    check_all_column_patterns(&tot, &non_mono, &r4_2p);
    int b2x2_syns = check_banana_2x2();

    /* Newly excluded counts for n <= 44, w in {4, 5, 6} */
    int excl[3] = {0, 0, 0};
    for (int wi = 0; wi < 3; ++wi) {
        int64_t w = 4 + wi;
        for (int64_t n = 5; n <= 44; ++n) {
            for (int64_t k = 1; k <= n - 4; ++k) {
                int64_t m = n - k;
                int wei_ok = ((4 * w + 1) * m >= 12 * n + 1);
                int new_ok = ((6 * w + 1) * m >= 18 * n + 1);
                if (wei_ok && !new_ok) excl[wi] += 1;
            }
        }
    }

    /* Universal strict improvement across w = 4..1000 */
    for (int64_t w = 4; w <= 1000; ++w) {
        int64_t diff = (4 * w - 11) * (6 * w + 1) - (6 * w - 17) * (4 * w + 1);
        if (diff != 6) fail_exit("universal strict improvement failed");
    }

    if (neg_mode) {
        int64_t w = 5, n = 19, k = 8;
        if ((6 * w + 1) * (n - k) < 18 * n + 1) {
            fail_exit("NEG_CONTROL_TRIGGERED: [[19,8,3;w=5]] fails new bound");
        }
        fail_exit("negative control unexpectedly passed");
    }

    printf("CHECK=RATE_WEIGHT_BOUND_D3_C99\n");
    printf("COLUMN_PATTERNS_R2_TO_R6=%d NON_MONO=%d R4_2PAIR=%d\n", tot, non_mono, r4_2p);
    printf("BANANA_2X2=[[20,8,3;w=5]] SYNS=%d NEW_SLACK=%d\n", b2x2_syns, (6 * 5 + 1) * 12 - 18 * 20);
    printf("NEWLY_EXCLUDED_N_LE_44=w4:%d,w5:%d,w6:%d\n", excl[0], excl[1], excl[2]);
    printf("UNIVERSAL_IMPROVEMENT_W4_TO_1000=997/997_EXACT_GAP_6\n");
    printf("STATUS=ALL_PASS\n");
    return 0;
}
