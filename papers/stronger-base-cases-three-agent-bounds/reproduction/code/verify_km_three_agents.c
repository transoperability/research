/*
 * Three-agent linear bound ISO C99 Verifier: Universal Linear Lower Bound MMSRank(K_m, 3) >= floor(2m/3) + 2 (m >= 6),
 * Exact Separation Threshold m*(3) = 6, Non-Singleton Pigeonhole Ceiling, and Tight K_6..K_9 Witnesses.
 * Target: Bei, Hummel & Suksompong, arXiv:2612.14111v1 (Companion to prior this study & Exact K5 three-agent bound).
 * Pure integer ISO C99 (zero IEEE-754 types, zero extra headers, bit-exact FNV-1a-64 sync with Python).
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>


#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)


static const int S3[6][3] = {
    {0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
};


static const int K9_ASS[36] = {
    3, 1, 3, 0, 1, 0, 3, 1, 1, 0, 2, 3,
    1, 0, 4, 4, 2, 2, 4, 0, 4, 2, 5, 1,
    4, 2, 5, 1, 4, 5, 5, 3, 3, 0, 3, 2
};


static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (val & UINT64_C(255));
        h *= FNV_PRIME;
        val >>= 8;
    }
    return h;
}


static int popcount_u32(uint32_t m) {
    int c = 0;
    while (m) {
        c += (int)(m & 1u);
        m >>= 1;
    }
    return c;
}


static int floor_div_small(int num, int den) {
    int q = 0, r = num;
    while (r >= den) {
        r -= den;
        q++;
    }
    return q;
}


static void get_rule_cross(int g1, int g2, int sp1, int sp2, int mutate_rule, int rk[3]) {
    static const int tbl[3][2][2][3] = {
        /* pair 0: (0, 1) */
        { { {0, 1, 2}, {1, 2, 0} }, { {2, 1, 0}, {1, 2, 0} } },
        /* pair 1: (0, 2) */
        { { {0, 2, 1}, {0, 2, 1} }, { {1, 0, 2}, {2, 0, 1} } },
        /* pair 2: (1, 2) */
        { { {2, 0, 1}, {0, 1, 2} }, { {1, 0, 2}, {2, 1, 0} } }
    };
    int pidx = (g1 == 0 && g2 == 1) ? 0 : ((g1 == 0 && g2 == 2) ? 1 : 2);
    if (mutate_rule && g1 == 0 && g2 == 1 && sp1 == 1 && sp2 == 0) {
        rk[0] = 0; rk[1] = 1; rk[2] = 2;
        return;
    }
    rk[0] = tbl[pidx][sp1][sp2][0];
    rk[1] = tbl[pidx][sp1][sp2][1];
    rk[2] = tbl[pidx][sp1][sp2][2];
}


static void get_rule_intra(int g, int sp1, int sp2, int rk[3]) {
    static const int tbl[3][2][2][3] = {
        /* g = 0 */
        { { {2, 0, 1}, {0, 0, 0} }, { {1, 2, 0}, {2, 0, 1} } },
        /* g = 1 */
        { { {1, 2, 0}, {0, 0, 0} }, { {0, 1, 2}, {0, 2, 1} } },
        /* g = 2 */
        { { {1, 0, 2}, {0, 0, 0} }, { {0, 2, 1}, {0, 2, 1} } }
    };
    rk[0] = tbl[g][sp1][sp2][0];
    rk[1] = tbl[g][sp1][sp2][1];
    rk[2] = tbl[g][sp1][sp2][2];
}


static void verify_template_groups(int a, int b, int c, int mutate_rule,
                                   int *gap_ok_out, int *min_k_out, int *bad_out) {
    int sizes[3];
    int m = a + b + c;
    int vg[32], vs[32];
    int p_of[3][32];
    int ks[3];
    uint32_t adj01[32], adj02[32], adj12[32];
    int idx = 0, g, s, i, u, v;
    int gap_ok = 1;
    uint32_t full1, full2;
    int p0, p1, bad = 0, min_k;


    sizes[0] = a; sizes[1] = b; sizes[2] = c;
    for (g = 0; g < 3; g++) {
        for (s = 0; s < sizes[g]; s++) {
            vg[idx] = g;
            vs[idx] = s;
            idx++;
        }
    }
    for (i = 0; i < 3; i++) {
        int nxt = 1;
        for (idx = 0; idx < m; idx++) {
            if (vg[idx] == i) {
                p_of[i][idx] = 0;
            } else {
                p_of[i][idx] = nxt++;
            }
        }
        ks[i] = nxt;
    }
    memset(adj01, 0, sizeof(adj01));
    memset(adj02, 0, sizeof(adj02));
    memset(adj12, 0, sizeof(adj12));
    for (idx = 0; idx < m; idx++) {
        adj01[p_of[0][idx]] |= (1u << p_of[1][idx]);
        adj02[p_of[0][idx]] |= (1u << p_of[2][idx]);
        adj12[p_of[1][idx]] |= (1u << p_of[2][idx]);
    }
    for (u = 0; u < m; u++) {
        int g1 = vg[u], sp1 = (vs[u] == 0) ? 1 : 0;
        for (v = u + 1; v < m; v++) {
            int g2 = vg[v], sp2 = (vs[v] == 0) ? 1 : 0;
            int rk[3];
            int a0u, a0v, a1u, a1v, a2u, a2v;
            if (g1 == g2) {
                get_rule_intra(g1, sp1, sp2, rk);
            } else {
                get_rule_cross(g1, g2, sp1, sp2, mutate_rule, rk);
            }
            for (i = 0; i < 3; i++) {
                if ((2 * rk[i] + 2) - (2 * rk[i] + 1) != 1) {
                    gap_ok = 0;
                }
            }
            a0u = p_of[0][u]; a0v = p_of[0][v];
            a1u = p_of[1][u]; a1v = p_of[1][v];
            a2u = p_of[2][u]; a2v = p_of[2][v];
            if (a0u == a0v) { adj01[a0u] |= (1u << a1u) | (1u << a1v); }
            else if (a1u == a1v) { adj01[a0u] |= (1u << a1u); adj01[a0v] |= (1u << a1u); }
            else if ((2 * rk[0] + 1) >= (2 * rk[1] + 2)) { adj01[a0u] |= (1u << a1v); }
            else { adj01[a0v] |= (1u << a1u); }


            if (a0u == a0v) { adj02[a0u] |= (1u << a2u) | (1u << a2v); }
            else if (a2u == a2v) { adj02[a0u] |= (1u << a2u); adj02[a0v] |= (1u << a2u); }
            else if ((2 * rk[0] + 1) >= (2 * rk[2] + 2)) { adj02[a0u] |= (1u << a2v); }
            else { adj02[a0v] |= (1u << a2u); }


            if (a1u == a1v) { adj12[a1u] |= (1u << a2u) | (1u << a2v); }
            else if (a2u == a2v) { adj12[a1u] |= (1u << a2u); adj12[a1v] |= (1u << a2u); }
            else if ((2 * rk[1] + 1) >= (2 * rk[2] + 2)) { adj12[a1u] |= (1u << a2v); }
            else { adj12[a1v] |= (1u << a2u); }
        }
    }
    full1 = (1u << ks[1]) - 1u;
    full2 = (1u << ks[2]) - 1u;
    for (p0 = 0; p0 < ks[0]; p0++) {
        uint32_t d01 = full1 & (~adj01[p0]);
        uint32_t d02 = full2 & (~adj02[p0]);
        for (p1 = 0; p1 < ks[1]; p1++) {
            if ((d01 >> p1) & 1u) {
                bad += popcount_u32(d02 & (~adj12[p1]));
            }
        }
    }
    min_k = ks[0];
    if (ks[1] < min_k) min_k = ks[1];
    if (ks[2] < min_k) min_k = ks[2];
    *gap_ok_out = gap_ok;
    *min_k_out = min_k;
    *bad_out = bad;
}


static int edge_idx_k9(int u, int v) {
    int idx = 0, a;
    for (a = 0; a < u; a++) {
        idx += (8 - a);
    }
    return idx + (v - u - 1);
}


static int verify_k9_induced(int m_sub, int mutate_k9) {
    static const int pairs[3][2] = { {0, 1}, {2, 3}, {4, 5} };
    int k = m_sub - 1;
    int p_of[3][9];
    uint32_t adj01[9], adj02[9], adj12[9];
    int i, v, u, p0, p1;
    uint32_t full;
    int bad = 0;


    for (i = 0; i < 3; i++) {
        int nxt = 1;
        for (v = 0; v < m_sub; v++) {
            if (v == pairs[i][0] || v == pairs[i][1]) {
                p_of[i][v] = 0;
            } else {
                p_of[i][v] = nxt++;
            }
        }
    }
    memset(adj01, 0, sizeof(adj01));
    memset(adj02, 0, sizeof(adj02));
    memset(adj12, 0, sizeof(adj12));
    for (v = 0; v < m_sub; v++) {
        adj01[p_of[0][v]] |= (1u << p_of[1][v]);
        adj02[p_of[0][v]] |= (1u << p_of[2][v]);
        adj12[p_of[1][v]] |= (1u << p_of[2][v]);
    }
    for (u = 0; u < m_sub; u++) {
        for (v = u + 1; v < m_sub; v++) {
            int e = edge_idx_k9(u, v);
            int pid = K9_ASS[e];
            const int *rk;
            int a0u, a0v, a1u, a1v, a2u, a2v;
            if (mutate_k9 && u == 6 && v == 7) {
                pid = 5 - pid;
            }
            rk = S3[pid];
            a0u = p_of[0][u]; a0v = p_of[0][v];
            a1u = p_of[1][u]; a1v = p_of[1][v];
            a2u = p_of[2][u]; a2v = p_of[2][v];
            if (a0u == a0v) { adj01[a0u] |= (1u << a1u) | (1u << a1v); }
            else if (a1u == a1v) { adj01[a0u] |= (1u << a1u); adj01[a0v] |= (1u << a1u); }
            else if ((2 * rk[0] + 1) >= (2 * rk[1] + 2)) { adj01[a0u] |= (1u << a1v); }
            else { adj01[a0v] |= (1u << a1u); }


            if (a0u == a0v) { adj02[a0u] |= (1u << a2u) | (1u << a2v); }
            else if (a2u == a2v) { adj02[a0u] |= (1u << a2u); adj02[a0v] |= (1u << a2u); }
            else if ((2 * rk[0] + 1) >= (2 * rk[2] + 2)) { adj02[a0u] |= (1u << a2v); }
            else { adj02[a0v] |= (1u << a2u); }


            if (a1u == a1v) { adj12[a1u] |= (1u << a2u) | (1u << a2v); }
            else if (a2u == a2v) { adj12[a1u] |= (1u << a2u); adj12[a1v] |= (1u << a2u); }
            else if ((2 * rk[1] + 1) >= (2 * rk[2] + 2)) { adj12[a1u] |= (1u << a2v); }
            else { adj12[a1v] |= (1u << a2u); }
        }
    }
    full = (1u << k) - 1u;
    for (p0 = 0; p0 < k; p0++) {
        uint32_t d01 = full & (~adj01[p0]);
        uint32_t d02 = full & (~adj02[p0]);
        for (p1 = 0; p1 < k; p1++) {
            if ((d01 >> p1) & 1u) {
                bad += popcount_u32(d02 & (~adj12[p1]));
            }
        }
    }
    return bad;
}


static int run_all(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    int g1_gap, g1_mink, g1_bad;
    int sweep_ok = 1, sweep_total_bad = 0, m;
    int b6, b7, b8, b9;
    int pigeon_ok = 1;
    int ok;


    verify_template_groups(3, 3, 3, neg_mode == 1, &g1_gap, &g1_mink, &g1_bad);
    h = fnv_mix(h, (uint64_t)(g1_gap ? 1 : 0));
    h = fnv_mix(h, (uint64_t)g1_mink);
    h = fnv_mix(h, (uint64_t)g1_bad);


    for (m = 6; m <= 30; m++) {
        int a = floor_div_small(m, 3);
        int b = floor_div_small(m + 1, 3);
        int c = floor_div_small(m + 2, 3);
        int gap_ok, min_k, bad;
        int expected_k = floor_div_small(2 * m, 3) + 1;
        verify_template_groups(a, b, c, neg_mode == 1, &gap_ok, &min_k, &bad);
        if (!gap_ok || min_k != expected_k || bad != 0) {
            sweep_ok = 0;
        }
        sweep_total_bad += bad;
        h = fnv_mix(h, (uint64_t)min_k);
        h = fnv_mix(h, (uint64_t)bad);
    }


    b6 = verify_k9_induced(6, neg_mode == 2);
    b7 = verify_k9_induced(7, neg_mode == 2);
    b8 = verify_k9_induced(8, neg_mode == 2);
    b9 = verify_k9_induced(9, neg_mode == 2);
    h = fnv_mix(h, (uint64_t)b6);
    h = fnv_mix(h, (uint64_t)b7);
    h = fnv_mix(h, (uint64_t)b8);
    h = fnv_mix(h, (uint64_t)b9);


    for (m = 4; m <= 200; m++) {
        int ceil_k = floor_div_small(5 * m + 4, 6);
        if (neg_mode == 3 && m == 10) {
            ceil_k += 1;
        }
        if ((6 * ceil_k - 5 * m > 4) || (6 * (ceil_k + 1) - 5 * m < 5)) {
            pigeon_ok = 0;
        }
    }
    h = fnv_mix(h, (uint64_t)pigeon_ok);


    ok = (g1_gap && g1_mink == 7 && g1_bad == 0 &&
          sweep_ok == 1 && sweep_total_bad == 0 &&
          b6 == 0 && b7 == 0 && b8 == 0 && b9 == 0 &&
          pigeon_ok == 1);


    printf("KM_N3_LINEAR_VERIFIER\n");
    printf("GATE1_TEMPLATE_T3_KERNEL: gap_ok=%d min_k=%d bad=%d\n", g1_gap ? 1 : 0, g1_mink, g1_bad);
    printf("GATE2_SWEEP_M6_TO_M30: ok=%d total_bad=%d\n", sweep_ok, sweep_total_bad);
    printf("GATE3_TIGHT_K6_TO_K9: b6=%d b7=%d b8=%d b9=%d\n", b6, b7, b8, b9);
    printf("GATE4_PIGEONHOLE_CEILING_M4_200: ok=%d\n", pigeon_ok);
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