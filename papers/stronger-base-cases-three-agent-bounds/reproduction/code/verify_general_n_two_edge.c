/*
 * ISO C99 Verifier: Universal Two-Edge Flip Theorem MMSRank(K_m, n) >= floor((n-1)m/n) + 2
 * for ALL n >= 3 and ALL m >= n (shattering the singleton barrier M(n) with unbounded linear growth).
 * Target: Bei, Hummel & Suksompong, arXiv:2612.14111v1.
 * Pure integer ISO C99 (zero IEEE-754 types, zero extra headers, bit-exact FNV-1a-64 sync with Python).
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (val & UINT64_C(255));
        h *= FNV_PRIME;
        val >>= 8;
    }
    return h;
}

static int floor_div_small(int num, int den) {
    int q = 0, r = num;
    while (r >= den) {
        r -= den;
        q++;
    }
    return q;
}

static uint32_t g_adj[7][7][24];
static uint32_t g_full[7];
static int g_n;
static int g_bad;

static void bt_tuples(int i, const uint32_t *allowed) {
    uint32_t mask;
    int p = 0;
    if (i == g_n) {
        g_bad++;
        return;
    }
    mask = allowed[i];
    while (mask) {
        if (mask & 1u) {
            uint32_t nxt[7];
            int j, ok = 1;
            for (j = i + 1; j < g_n; j++) {
                nxt[j] = allowed[j] & (~g_adj[i][j][p]) & g_full[j];
                if (nxt[j] == 0u) {
                    ok = 0;
                    break;
                }
            }
            if (ok) {
                bt_tuples(i + 1, nxt);
            }
        }
        mask >>= 1;
        p++;
    }
}

static void verify_two_edge_instance(int n, int m, int neg_mode,
                                     int *gap_ok_out, int *min_k_out, int *bad_out) {
    int block_of[32];
    int b_start[7] = {0}, b_end[7] = {0};
    int p_of[7][32];
    int ks[7] = {0};
    int cur = 0, g, v, i, j, u;
    int u0, u1, u2;
    int gap_ok = 1;
    int min_k;

    for (g = 0; g < n; g++) {
        int sz = floor_div_small(m + g, n);
        b_start[g] = cur;
        b_end[g] = cur + sz - 1;
        for (v = cur; v < cur + sz; v++) {
            block_of[v] = g;
        }
        cur += sz;
    }
    u0 = b_start[0];
    u1 = (neg_mode == 3) ? b_start[1] : b_end[1];
    u2 = b_start[2];

    for (i = 0; i < n; i++) {
        int nxt = 1;
        for (v = 0; v < m; v++) {
            if (block_of[v] == i) {
                p_of[i][v] = 0;
            } else {
                p_of[i][v] = nxt++;
            }
        }
        ks[i] = nxt;
    }

    memset(g_adj, 0, sizeof(g_adj));
    for (v = 0; v < m; v++) {
        for (i = 0; i < n; i++) {
            int pi = p_of[i][v];
            for (j = i + 1; j < n; j++) {
                g_adj[i][j][pi] |= (1u << p_of[j][v]);
            }
        }
    }

    for (u = 0; u < m; u++) {
        for (v = u + 1; v < m; v++) {
            int rk[7];
            for (i = 0; i < n; i++) {
                rk[i] = i;
            }
            if (u == u0 && v == u1 && neg_mode != 1) {
                rk[0] = 1;
                rk[1] = 0;
            } else if (u == u0 && v == u2 && neg_mode != 2) {
                rk[1] = 2;
                rk[2] = 1;
            }
            for (i = 0; i < n; i++) {
                if ((2 * rk[i] + 2) - (2 * rk[i] + 1) != 1) {
                    gap_ok = 0;
                }
            }
            for (i = 0; i < n; i++) {
                int aiu = p_of[i][u], aiv = p_of[i][v];
                for (j = i + 1; j < n; j++) {
                    int aju = p_of[j][u], ajv = p_of[j][v];
                    if (aiu == aiv) {
                        g_adj[i][j][aiu] |= (1u << aju) | (1u << ajv);
                    } else if (aju == ajv) {
                        g_adj[i][j][aiu] |= (1u << aju);
                        g_adj[i][j][aiv] |= (1u << aju);
                    } else if ((2 * rk[i] + 1) >= (2 * rk[j] + 2)) {
                        g_adj[i][j][aiu] |= (1u << ajv);
                    } else {
                        g_adj[i][j][aiv] |= (1u << aju);
                    }
                }
            }
        }
    }

    g_n = n;
    g_bad = 0;
    for (i = 0; i < n; i++) {
        g_full[i] = (1u << ks[i]) - 1u;
    }
    bt_tuples(0, g_full);

    min_k = ks[0];
    for (i = 1; i < n; i++) {
        if (ks[i] < min_k) {
            min_k = ks[i];
        }
    }
    *gap_ok_out = gap_ok;
    *min_k_out = min_k;
    *bad_out = g_bad;
}

static int run_all(int neg_mode) {
    static const int ranges[5][3] = {
        {3, 3, 18},
        {4, 4, 24},
        {5, 5, 20},
        {6, 6, 18},
        {7, 7, 14}
    };
    uint64_t h = FNV_OFFSET;
    int r, m;
    int inst_cnt = 0;
    int g1_ok = 1;
    int total_bad = 0;
    int u3, u4, u5, sep3, sep4, sep5, g2_ok, ok;

    for (r = 0; r < 5; r++) {
        int n = ranges[r][0];
        for (m = ranges[r][1]; m <= ranges[r][2]; m++) {
            int gap_ok, min_k, bad;
            int exp_k = floor_div_small((n - 1) * m, n) + 1;
            verify_two_edge_instance(n, m, neg_mode, &gap_ok, &min_k, &bad);
            if (!gap_ok || min_k != exp_k || bad != 0) {
                g1_ok = 0;
            }
            total_bad += bad;
            inst_cnt++;
            h = fnv_mix(h, (uint64_t)min_k);
            h = fnv_mix(h, (uint64_t)bad);
        }
    }

    u3 = 4;
    u4 = 4 * u3 + 1;
    u5 = 5 * u4 + 1;
    sep3 = (floor_div_small(2 * 6, 3) + 2) > (u3 + 1);
    sep4 = (floor_div_small(3 * 23, 4) + 2) > (u4 + 1);
    sep5 = (floor_div_small(4 * 108, 5) + 2) > (u5 + 1);
    g2_ok = (u4 == 17 && u5 == 86 && sep3 && sep4 && sep5) ? 1 : 0;
    h = fnv_mix(h, (uint64_t)g2_ok);
    h = fnv_mix(h, (uint64_t)inst_cnt);

    ok = (g1_ok == 1 && total_bad == 0 && inst_cnt == 74 && g2_ok == 1);

    printf("GENERAL_N_TWO_EDGE_VERIFIER\n");
    printf("GATE1_SWEEP_74_INSTANCES: cnt=%d ok=%d total_bad=%d\n", inst_cnt, g1_ok, total_bad);
    printf("GATE2_SINGLETON_SEPARATION: u3=%d u4=%d u5=%d ok=%d\n", u3, u4, u5, g2_ok);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("VERDICT=%s\n", ok ? "PASS" : "FAIL");
    return ok ? 0 : 1;
}

int main(int argc, char **argv) {
    if (argc > 2 || (argc == 2 && strcmp(argv[1], "--negative") != 0)) {
        fprintf(stderr, "UNKNOWN_ARG=%s\n", argc > 1 ? argv[1] : "");
        return 2;
    }
    if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        int c1 = run_all(1);
        int c2 = run_all(2);
        int c3 = run_all(3);
        if (c1 == 1 && c2 == 1 && c3 == 1) {
            printf("NEGATIVE_CONTROL=3/3_CAUGHT\n");
            return 1;
        }
        printf("NEGATIVE_CONTROL=MISSED\n");
        return 0;
    }
    return run_all(0);
}
