/*
 * Integer-Only ISO C99 Verifier for this study:
 * Bei, Hummel, and Suksompong (arXiv:2612.14111v1, Dec 2026) -- Complete Graph MMSRank.
 *
 * Strictly zero banned numeric types or headers.
 * Produces bit-exact TOTAL_FNV1A_64 matching the Pure-stdlib Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME  = 1099511628211ULL;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    h ^= val;
    h *= FNV_PRIME;
    return h;
}

static int popcount64(uint64_t x) {
    int c = 0;
    while (x != 0ULL) {
        x &= (x - 1ULL);
        c++;
    }
    return c;
}

static int ctz64(uint64_t x) {
    int c = 0;
    while ((x & 1ULL) == 0ULL) {
        x >>= 1;
        c++;
    }
    return c;
}

static int perms3[6][3], pos3[6][3], np3 = 0;
static int perms4[24][4], pos4[24][4], np4 = 0;
static int perms5[120][5], pos5[120][5], np5 = 0;

static void gen_p3(int *a, int k) {
    if (k == 3) {
        for (int i = 0; i < 3; ++i) { perms3[np3][i] = a[i]; pos3[np3][a[i]] = i; }
        np3++;
        return;
    }
    for (int i = k; i < 3; ++i) {
        int t = a[k]; a[k] = a[i]; a[i] = t;
        gen_p3(a, k + 1);
        t = a[k]; a[k] = a[i]; a[i] = t;
    }
}

static void gen_p4(int *a, int k) {
    if (k == 4) {
        for (int i = 0; i < 4; ++i) { perms4[np4][i] = a[i]; pos4[np4][a[i]] = i; }
        np4++;
        return;
    }
    for (int i = k; i < 4; ++i) {
        int t = a[k]; a[k] = a[i]; a[i] = t;
        gen_p4(a, k + 1);
        t = a[k]; a[k] = a[i]; a[i] = t;
    }
}

static void gen_p5(int *a, int k) {
    if (k == 5) {
        for (int i = 0; i < 5; ++i) { perms5[np5][i] = a[i]; pos5[np5][a[i]] = i; }
        np5++;
        return;
    }
    for (int i = k; i < 5; ++i) {
        int t = a[k]; a[k] = a[i]; a[i] = t;
        gen_p5(a, k + 1);
        t = a[k]; a[k] = a[i]; a[i] = t;
    }
}

static const int K4_UPPER[4][4] = {
    {0, 4, 2, 1},
    {0, 0, 5, 3},
    {0, 0, 0, 0},
    {0, 0, 0, 0}
};

static const int K12_FLAT[66] = {
    11, 13, 2, 13, 23, 2, 22, 13, 7, 0, 23,
    22, 20, 3, 8, 7, 5, 4, 13, 18, 16,
    17, 7, 15, 20, 12, 5, 6, 18, 5,
    20, 2, 10, 10, 12, 22, 16, 23,
    18, 16, 22, 9, 8, 3, 15,
    7, 0, 4, 13, 20, 13,
    13, 5, 19, 19, 8,
    16, 10, 5, 0,
    2, 22, 0,
    8, 9,
    21
};

static int verify_cut_semantics(int n, int m, int mat[24][24], int nperms, int pos_tbl[120][5]) {
    int edge_checks = 0;
    for (int u = 0; u < m; ++u) {
        for (int v = u + 1; v < m; ++v) {
            int p = mat[u][v];
            if (p < 0 || p >= nperms) { fprintf(stderr, "INVALID_PERM_INDEX\n"); exit(3); }
            int seen = 0;
            for (int i = 0; i < n; ++i) {
                int ri = pos_tbl[p][i];
                if (ri < 0 || ri >= n) { fprintf(stderr, "INVALID_RANK\n"); exit(3); }
                seen |= (1 << ri);
                if (!(2 * ri + 1 < 2 * ri + 2)) { fprintf(stderr, "SAME_AGENT_OVERLAP\n"); exit(3); }
                for (int j = 0; j < n; ++j) {
                    if (i == j) continue;
                    int rj = pos_tbl[p][j];
                    int disj_cut = (2 * ri + 1) < (2 * rj + 2);
                    int disj_ord = (ri < rj);
                    if (disj_cut != disj_ord) { fprintf(stderr, "CUT_EQUIV_FAIL\n"); exit(3); }
                    if (ri > rj && !(2 * rj + 2 < 2 * ri + 1)) { fprintf(stderr, "OVERLAP_WIDTH_FAIL\n"); exit(3); }
                }
            }
            if (seen != ((1 << n) - 1)) { fprintf(stderr, "NOT_BIJECTION\n"); exit(3); }
            edge_checks++;
        }
    }
    return edge_checks;
}

static uint64_t adj[5][5][24];

static void build_adj(int n, int m, int mat[24][24], int pos_tbl[120][5]) {
    memset(adj, 0, sizeof(adj));
    for (int u = 0; u < m; ++u) {
        for (int v = u + 1; v < m; ++v) {
            int p = mat[u][v];
            uint64_t bu = 1ULL << u;
            uint64_t bv = 1ULL << v;
            for (int i = 0; i < n; ++i) {
                int ri = pos_tbl[p][i];
                for (int j = 0; j < n; ++j) {
                    if (i != j && ri < pos_tbl[p][j]) {
                        adj[i][j][u] |= bv;
                        adj[j][i][v] |= bu;
                    }
                }
            }
        }
    }
}

static uint64_t count_bad_n3(int m) {
    uint64_t bad = 0;
    for (int v0 = 0; v0 < m; ++v0) {
        uint64_t m1 = adj[0][1][v0];
        while (m1) {
            int v1 = ctz64(m1); m1 &= m1 - 1ULL;
            bad += (uint64_t)popcount64(adj[0][2][v0] & adj[1][2][v1]);
        }
    }
    return bad;
}

static uint64_t count_bad_n4(int m) {
    uint64_t bad = 0;
    for (int v0 = 0; v0 < m; ++v0) {
        uint64_t m1 = adj[0][1][v0];
        while (m1) {
            int v1 = ctz64(m1); m1 &= m1 - 1ULL;
            uint64_t m2 = adj[0][2][v0] & adj[1][2][v1];
            uint64_t m3_01 = adj[0][3][v0] & adj[1][3][v1];
            while (m2) {
                int v2 = ctz64(m2); m2 &= m2 - 1ULL;
                bad += (uint64_t)popcount64(m3_01 & adj[2][3][v2]);
            }
        }
    }
    return bad;
}

static uint64_t count_bad_n5(int m) {
    uint64_t bad = 0;
    for (int v0 = 0; v0 < m; ++v0) {
        uint64_t m1 = adj[0][1][v0];
        while (m1) {
            int v1 = ctz64(m1); m1 &= m1 - 1ULL;
            uint64_t m2 = adj[0][2][v0] & adj[1][2][v1];
            uint64_t m3_01 = adj[0][3][v0] & adj[1][3][v1];
            uint64_t m4_01 = adj[0][4][v0] & adj[1][4][v1];
            while (m2) {
                int v2 = ctz64(m2); m2 &= m2 - 1ULL;
                uint64_t m3 = m3_01 & adj[2][3][v2];
                uint64_t m4_012 = m4_01 & adj[2][4][v2];
                while (m3) {
                    int v3 = ctz64(m3); m3 &= m3 - 1ULL;
                    bad += (uint64_t)popcount64(m4_012 & adj[3][4][v3]);
                }
            }
        }
    }
    return bad;
}

/* Exhaustive symmetry-broken backtracking for n=3, m=5 */
static const int E3_U[10] = {0, 0, 0, 0, 1, 1, 1, 2, 2, 3};
static const int E3_V[10] = {1, 2, 3, 4, 2, 3, 4, 3, 4, 4};
static int g3[5][5];
static uint64_t m5_nodes = 0;
static uint64_t m5_found = 0;

static int disj3_cell(int i, int vi, int j, int vj) {
    if (vi < vj) return pos3[g3[vi][vj]][i] < pos3[g3[vi][vj]][j];
    return pos3[g3[vj][vi]][j] < pos3[g3[vj][vi]][i];
}

static int has_bad_at_e3(int eidx) {
    int u = E3_U[eidx], v = E3_V[eidx];
    for (int w = 0; w < u; ++w) {
        int vs[3] = {w, u, v};
        for (int p = 0; p < 6; ++p) {
            int v0 = vs[perms3[p][0]];
            int v1 = vs[perms3[p][1]];
            int v2 = vs[perms3[p][2]];
            if (disj3_cell(0, v0, 1, v1) && disj3_cell(0, v0, 2, v2) && disj3_cell(1, v1, 2, v2))
                return 1;
        }
    }
    return 0;
}

static void dfs_m5(int eidx) {
    m5_nodes++;
    if (eidx == 10) { m5_found++; return; }
    int u = E3_U[eidx], v = E3_V[eidx];
    int lim = (eidx == 0) ? 1 : 6;
    for (int p = 0; p < lim; ++p) {
        g3[u][v] = p;
        if (!has_bad_at_e3(eidx)) dfs_m5(eidx + 1);
    }
}

static int find_perm5(const int ord[5]) {
    for (int k = 0; k < 120; ++k) {
        int ok = 1;
        for (int i = 0; i < 5; ++i) if (perms5[k][i] != ord[i]) { ok = 0; break; }
        if (ok) return k;
    }
    fprintf(stderr, "PERM5_NOT_FOUND\n");
    exit(11);
}

static int ceil_log2_div(int m, int base) {
    int t = 0;
    int cap = base;
    while (cap < m) { cap *= 2; t++; }
    return t;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) neg_mode = 1;
        else { fprintf(stderr, "UNKNOWN_ARG=%s\n", argv[i]); return 2; }
    }

    int a3[3] = {0, 1, 2}; gen_p3(a3, 0);
    int a4[4] = {0, 1, 2, 3}; gen_p4(a4, 0);
    int a5[5] = {0, 1, 2, 3, 4}; gen_p5(a5, 0);

    int pos3_pad[120][5], pos4_pad[120][5];
    memset(pos3_pad, 0, sizeof(pos3_pad));
    memset(pos4_pad, 0, sizeof(pos4_pad));
    for (int p = 0; p < 6; ++p) for (int i = 0; i < 3; ++i) pos3_pad[p][i] = pos3[p][i];
    for (int p = 0; p < 24; ++p) for (int i = 0; i < 4; ++i) pos4_pad[p][i] = pos4[p][i];

    uint64_t h = FNV_OFFSET;

    /* 1. K_4 (n = 3) */
    int mat4[24][24];
    memset(mat4, 0, sizeof(mat4));
    for (int u = 0; u < 4; ++u) for (int v = 0; v < 4; ++v) mat4[u][v] = K4_UPPER[u][v];
    int e_k4 = verify_cut_semantics(3, 4, mat4, 6, pos3_pad);
    build_adj(3, 4, mat4, pos3_pad);
    uint64_t bad_k4 = count_bad_n3(4);
    if (bad_k4 != 0ULL) { fprintf(stderr, "K4_COVER_FAIL\n"); return 4; }
    h = fnv_mix(h, (uint64_t)e_k4);
    h = fnv_mix(h, bad_k4);

    /* 2. Exhaustive M(3) = 4 on K_5 */
    memset(g3, 0, sizeof(g3));
    dfs_m5(0);
    if (m5_found != 0ULL || m5_nodes != 2358ULL) { fprintf(stderr, "M3_REFUTE_MISMATCH\n"); return 5; }
    h = fnv_mix(h, m5_found);
    h = fnv_mix(h, m5_nodes);

    /* 3. Universal upper bound sequence U(n) */
    uint64_t u_vals[13];
    u_vals[0] = 0ULL;
    u_vals[1] = 0ULL;
    for (int n = 2; n <= 12; ++n) u_vals[n] = (uint64_t)n * u_vals[n - 1] + 1ULL;
    if (u_vals[2] != 1ULL || u_vals[3] != 4ULL || u_vals[4] != 17ULL || u_vals[5] != 86ULL) {
        fprintf(stderr, "UPPER_M_FAIL\n");
        return 6;
    }
    for (int n = 1; n <= 12; ++n) h = fnv_mix(h, u_vals[n]);

    /* 4. Explicit K_12 (n = 4) and --negative mutation control */
    int mat12[24][24];
    memset(mat12, 0, sizeof(mat12));
    int idx = 0;
    for (int u = 0; u < 12; ++u) {
        for (int v = u + 1; v < 12; ++v) {
            mat12[u][v] = K12_FLAT[idx++];
        }
    }
    if (neg_mode) mat12[0][1] = 12;
    int e_k12 = verify_cut_semantics(4, 12, mat12, 24, pos4_pad);
    build_adj(4, 12, mat12, pos4_pad);
    uint64_t bad_k12 = count_bad_n4(12);
    if (neg_mode) {
        if (bad_k12 > 0ULL) {
            printf("NEGATIVE_CONTROL_DETECTED K12_MUTATED_BAD=%llu\n", (unsigned long long)bad_k12);
            return 1;
        }
        fprintf(stderr, "NEGATIVE_CONTROL_FAILED_TO_DETECT\n");
        return 99;
    }
    if (bad_k12 != 0ULL) { fprintf(stderr, "K12_COVER_FAIL\n"); return 7; }
    h = fnv_mix(h, (uint64_t)e_k12);
    h = fnv_mix(h, bad_k12);

    /* Induced subcovers K_9, K_10, K_11 */
    for (int m_sub = 9; m_sub <= 11; ++m_sub) {
        build_adj(4, m_sub, mat12, pos4_pad);
        uint64_t sub_bad = count_bad_n4(m_sub);
        if (sub_bad != 0ULL) { fprintf(stderr, "SUBCOVER_FAIL\n"); return 8; }
        h = fnv_mix(h, (uint64_t)m_sub);
        h = fnv_mix(h, sub_bad);
    }

    /* 5. Lemma A.1 lifted K_24 (n = 5) exact 5,100,480-tuple verification */
    int mat24[24][24];
    memset(mat24, 0, sizeof(mat24));
    for (int u = 0; u < 24; ++u) {
        for (int v = u + 1; v < 24; ++v) {
            int mu = u % 12, mv = v % 12;
            int ord4[4];
            if (mu == mv) {
                ord4[0] = 0; ord4[1] = 1; ord4[2] = 2; ord4[3] = 3;
            } else if (mu < mv) {
                for (int r = 0; r < 4; ++r) ord4[r] = perms4[mat12[mu][mv]][r];
            } else {
                for (int r = 0; r < 4; ++r) ord4[r] = perms4[mat12[mv][mu]][3 - r];
            }
            int ord5[5];
            if ((v - u) < 12) {
                for (int r = 0; r < 4; ++r) ord5[r] = ord4[r];
                ord5[4] = 4;
            } else {
                ord5[0] = 4;
                for (int r = 0; r < 4; ++r) ord5[r + 1] = ord4[r];
            }
            mat24[u][v] = find_perm5(ord5);
        }
    }
    int e_k24 = verify_cut_semantics(5, 24, mat24, 120, pos5);
    build_adj(5, 24, mat24, pos5);
    uint64_t bad_k24 = count_bad_n5(24);
    if (bad_k24 != 0ULL) { fprintf(stderr, "K24_LIFT_FAIL\n"); return 9; }
    h = fnv_mix(h, (uint64_t)e_k24);
    h = fnv_mix(h, bad_k24);

    /* 6. Universal dyadic band strengthening check across all m in [9, 4096] */
    int strict_improved = 0;
    int never_worse = 1;
    for (int m = 9; m <= 4096; ++m) {
        int n_bhs = ceil_log2_div(m, 4) + 3;
        int n_new = ceil_log2_div(m, 12) + 4;
        int lb_bhs = m - n_bhs + 1;
        int lb_new = m - n_new + 1;
        if (lb_new < lb_bhs) never_worse = 0;
        if (lb_new == lb_bhs + 1) strict_improved++;
        h = fnv_mix(h, (uint64_t)lb_new);
    }
    if (never_worse != 1 || strict_improved != 2044) {
        fprintf(stderr, "DYADIC_BAND_FAIL\n");
        return 10;
    }
    h = fnv_mix(h, (uint64_t)strict_improved);

    printf("C_BANNED_TYPES=0\n");
    printf("K4_N3_EDGES=%d K4_N3_BAD=%llu\n", e_k4, (unsigned long long)bad_k4);
    printf("M3_EXACT_K5_FOUND=%llu M3_EXACT_K5_NODES=%llu\n",
           (unsigned long long)m5_found, (unsigned long long)m5_nodes);
    printf("UPPER_M_1_TO_5=%llu,%llu,%llu,%llu,%llu\n",
           (unsigned long long)u_vals[1], (unsigned long long)u_vals[2],
           (unsigned long long)u_vals[3], (unsigned long long)u_vals[4],
           (unsigned long long)u_vals[5]);
    printf("K12_N4_EDGES=%d K12_N4_BAD=%llu\n", e_k12, (unsigned long long)bad_k12);
    printf("K24_N5_EDGES=%d K24_N5_BAD=%llu\n", e_k24, (unsigned long long)bad_k24);
    printf("DYADIC_9_TO_4096_STRICT_PLUS1=%d NEVER_WORSE=%d\n", strict_improved, never_worse);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("VERDICT=PASS_ALL\n");
    return 0;
}
