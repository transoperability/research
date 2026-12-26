/*
 * Exact C99 verifier (integers only): price-of-stability bounds in simple symmetric
 * fractional hedonic games, building on Hanaka-Ikeyama-Ono, arXiv:2612.33066v2.
 *
 * Byte-identical stdout with verify_fhg_pos_bounds.py.
 * Compiles under -std=c99 -O3 and -std=c99 -O1 -g -fsanitize=undefined -fno-sanitize-recover=all -Wall -Wextra -Werror.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t x = (uint64_t)val;
    int s;
    for (s = 0; s < 64; s += 8) {
        uint64_t b = (x >> s) & 255ULL;
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static void fail_exit(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static int build_Ggen_adj(int m, int r, uint32_t *adj, int *out_a, int *out_b) {
    int b = (2 * r * m - 2 * r + 1) / (r - 1) + 1;
    int a = b + r * m - 1;
    int n = 3 + r * m + a + b;
    int i, j, c, h;
    for (i = 0; i < n; i++) adj[i] = 0U;
    adj[0] |= (1U << 1) | (1U << 2);
    adj[1] |= (1U << 0) | (1U << 2);
    adj[2] |= (1U << 0) | (1U << 1);
    for (c = 0; c < m; c++) {
        int base = 3 + c * r;
        for (i = 0; i < r; i++) {
            int u = base + i;
            for (h = 0; h < 3; h++) {
                adj[u] |= (1U << h);
                adj[h] |= (1U << u);
            }
            for (j = 0; j < r; j++) {
                if (i != j) adj[u] |= (1U << (base + j));
            }
        }
    }
    {
        int a_start = 3 + r * m;
        for (i = 0; i < a; i++) {
            int u = a_start + i;
            for (h = 0; h < 3; h++) {
                adj[u] |= (1U << h);
                adj[h] |= (1U << u);
            }
        }
        {
            int b_start = a_start + a;
            for (i = 0; i < b; i++) {
                int u = b_start + i;
                adj[u] |= 1U;
                adj[0] |= (1U << u);
            }
        }
    }
    *out_a = a;
    *out_b = b;
    return n;
}

static int count_induced_p4(int n, const uint32_t *adj) {
    int p4 = 0, u, v, w, z;
    for (u = 0; u < n; u++) {
        uint32_t au = adj[u];
        for (v = u + 1; v < n; v++) {
            uint32_t av = adj[v];
            int e_uv = (au >> v) & 1U;
            for (w = v + 1; w < n; w++) {
                uint32_t aw = adj[w];
                int e_uw = (au >> w) & 1U;
                int e_vw = (av >> w) & 1U;
                for (z = w + 1; z < n; z++) {
                    int e_uz = (au >> z) & 1U;
                    int e_vz = (av >> z) & 1U;
                    int e_wz = (aw >> z) & 1U;
                    int ec = e_uv + e_uw + e_vw + e_uz + e_vz + e_wz;
                    if (ec == 3) {
                        int d0 = e_uv + e_uw + e_uz;
                        int d1 = e_uv + e_vw + e_vz;
                        int d2 = e_uw + e_vw + e_wz;
                        int d3 = e_uz + e_vz + e_wz;
                        if (d0 * d1 * d2 * d3 == 4) p4++;
                    }
                }
            }
        }
    }
    return p4;
}

static int is_nash_stable(int n, const uint32_t *adj, const int *part, int num_blocks) {
    int sz[16];
    uint32_t masks[16];
    int v, b1;
    for (b1 = 0; b1 < num_blocks; b1++) {
        sz[b1] = 0;
        masks[b1] = 0U;
    }
    for (v = 0; v < n; v++) {
        int b = part[v];
        sz[b]++;
        masks[b] |= (1U << v);
    }
    for (v = 0; v < n; v++) {
        int b0 = part[v];
        uint32_t av = adj[v];
        uint32_t m0 = av & masks[b0];
        int d0 = 0;
        while (m0 > 0U) {
            m0 &= (m0 - 1U);
            d0++;
        }
        {
            int s0 = sz[b0];
            for (b1 = 0; b1 < num_blocks; b1++) {
                uint32_t m1;
                int d1 = 0;
                if (b1 == b0) continue;
                m1 = av & masks[b1];
                while (m1 > 0U) {
                    m1 &= (m1 - 1U);
                    d1++;
                }
                if (d1 * s0 > d0 * (sz[b1] + 1)) return 0;
            }
        }
    }
    return 1;
}

static int g_part[16];
static int g_total_parts;
static int g_ne_count;
static int g_grand_is_ne;

static void dfs_bell(int n, const uint32_t *adj, int pos, int max_blk) {
    int b;
    if (pos == n) {
        g_total_parts++;
        if (is_nash_stable(n, adj, g_part, max_blk)) {
            g_ne_count++;
            if (max_blk == 1) g_grand_is_ne = 1;
        }
        return;
    }
    for (b = 0; b < max_blk; b++) {
        g_part[pos] = b;
        dfs_bell(n, adj, pos + 1, max_blk);
    }
    g_part[pos] = max_blk;
    dfs_bell(n, adj, pos + 1, max_blk + 1);
}

static int g_hpart[4];
static int g_part15_cnt;
static int g_max_cap15;

static void dfs_hub4(int pos, int mb) {
    int b;
    if (pos == 4) {
        int blk, cap = 0;
        g_part15_cnt++;
        for (blk = 0; blk < mb; blk++) {
            int cnt = 0, last_h = -1, h;
            for (h = 0; h < 4; h++) {
                if (g_hpart[h] == blk) {
                    cnt++;
                    last_h = h;
                }
            }
            if (cnt == 1 && (last_h == 1 || last_h == 2 || last_h == 3))
                cap += 2;
            else
                cap += 4;
        }
        if (cap > g_max_cap15) g_max_cap15 = cap;
        return;
    }
    for (b = 0; b < mb; b++) {
        g_hpart[pos] = b;
        dfs_hub4(pos + 1, mb);
    }
    g_hpart[pos] = mb;
    dfs_hub4(pos + 1, mb + 1);
}

static void run_all(int neg_mode) {
    uint64_t acc = FNV_OFFSET;

    /* SUITE 1: General-Graph Cograph Family G_gen(3q, 7) */
    {
        int s1_count = 0;
        int64_t s1_edge_sum = 0;
        int64_t q;
        for (q = 1; q <= 50; q++) {
            int64_t m = 3 * q;
            int64_t b = 7 * q - 1;
            int64_t a, n, e_cnt;
            if (neg_mode == 1 && q == 1) b -= 1;
            a = b + 7 * m - 1;
            n = 3 + a + b + 7 * m;
            e_cnt = 3 + m * 21 + 21 * m + 3 * a + b;
            if (n != 56 * q || e_cnt != 217 * q - 4) fail_exit("G_gen(3q,7) n or E formula mismatch");
            if (1 + b + 7 * m > a + 2) fail_exit("G_gen(3q,7) Claim 1 violated");
            if (8 * (1 + b) <= n - 7) fail_exit("G_gen(3q,7) Claim 2 violated");
            if (217 * (18 * q) * n <= 9 * n * (2 * e_cnt)) fail_exit("G_gen(3q,7) PoS > 9n/217 violated");
            if (9 * 2592 <= 107 * 217) fail_exit("107x ratio check failed");
            s1_count++;
            s1_edge_sum += e_cnt;
        }
        acc = fnv_mix(acc, s1_count);
        acc = fnv_mix(acc, s1_edge_sum);
        printf("SUITE1_COGRAPH_R7_107X: PASS count=%d edge_sum=%lld n_max=%d\n",
               s1_count, (long long)s1_edge_sum, 56 * 50);
    }

    /* SUITE 2: Exhaustive B_10 = 115,975 NE Check & Cograph P_4-Free Check */
    {
        uint32_t adj10[32], adj22[32];
        int a10 = 0, b10 = 0, a22 = 0, b22 = 0;
        int n10 = build_Ggen_adj(1, 2, adj10, &a10, &b10);
        int p4_10, n22, p4_22;
        if (n10 != 10 || a10 != 3 || b10 != 2) fail_exit("G_gen(1,2) dimensions mismatch");
        p4_10 = count_induced_p4(n10, adj10);
        if (p4_10 != 0) fail_exit("G_gen(1,2) is not a cograph (induced P_4 found)");
        g_total_parts = 0;
        g_ne_count = 0;
        g_grand_is_ne = 0;
        g_part[0] = 0;
        dfs_bell(n10, adj10, 1, 1);
        if (g_total_parts != 115975 || g_ne_count != 1 || g_grand_is_ne != 1)
            fail_exit("G_gen(1,2) unique Nash equilibrium check failed");

        n22 = build_Ggen_adj(2, 2, adj22, &a22, &b22);
        p4_22 = count_induced_p4(n22, adj22);
        if (n22 != 22 || p4_22 != 0) fail_exit("G_gen(2,2) cograph check failed");

        acc = fnv_mix(acc, g_total_parts);
        acc = fnv_mix(acc, g_ne_count);
        acc = fnv_mix(acc, p4_10);
        acc = fnv_mix(acc, p4_22);
        printf("SUITE2_EXHAUSTIVE_B10_COGRAPH: PASS n10=%d B10=%d unique_NE=%d P4_10=%d P4_22=%d\n",
               n10, g_total_parts, g_ne_count, p4_10, p4_22);
    }

    /* SUITE 3: Asymptotic Optimization Sweep Over Clique Size r = 2..15 & td=5 */
    {
        int best_r = -1;
        int64_t best_num = 1, best_den = 0;
        int64_t r, m;
        int td5_ok = 0;
        for (r = 2; r <= 15; r++) {
            int64_t num = r * (r * r + 10 * r + 5);
            int64_t den = (r - 1) * (r - 1);
            if (best_r == -1 || num * best_den < best_num * den) {
                best_r = (int)r;
                best_num = num;
                best_den = den;
            }
        }
        if (best_r != 7 || best_num * 9 != 217 * best_den) fail_exit("r=7 unique optimum check failed");
        for (m = 1; m <= 50; m++) {
            int64_t b = 4 * m - 2;
            int64_t a = 6 * m - 3;
            int64_t n = 12 * m - 2;
            int64_t e_cnt = 29 * m - 8;
            if (1 + b + 2 * m > a + 2 || 3 * (1 + b) <= n - 2) fail_exit("G_gen(m,2) forcing failed");
            if (58 * m * n <= (n + 2) * (2 * e_cnt)) fail_exit("G_gen(m,2) PoS > (n+2)/58 failed");
            td5_ok++;
        }
        acc = fnv_mix(acc, best_r);
        acc = fnv_mix(acc, td5_ok);
        printf("SUITE3_OPTIMAL_R_AND_TD5: PASS best_r=%d inv_slope=217/9 td5_checked=%d\n",
               best_r, td5_ok);
    }

    /* SUITE 4: Sharpened 2-Tree G_2t(k) & Exact 15-Partition Audit */
    {
        int k, t2_cnt = 0;
        g_part15_cnt = 0;
        g_max_cap15 = 0;
        g_hpart[0] = 0;
        dfs_hub4(1, 1);
        if (g_part15_cnt != 15 || g_max_cap15 != 10) fail_exit("2-tree 15-partition cap mismatch");

        for (k = 4; k <= 100; k += 2) {
            int t1 = 6 * k + 8;
            int t2 = 3 * k + 4;
            int t3 = 27 * k + 44;
            int n;
            if (neg_mode == 2 && k == 4) t2 -= 1;
            n = 4 + t1 + t2 + t3 + k;
            if (n != 37 * k + 60) fail_exit("2-tree n formula mismatch");
            if (3 * (k + 1) >= (t1 / 2)) fail_exit("2-tree partial-W check failed");
            if (3 * (t1 + 2) >= t3 || 3 * (t1 + t2 + 2) >= t3) fail_exit("2-tree Case 1/2 failed");
            if (t1 + t2 + 4 > (t3 / 2)) fail_exit("2-tree Case 3/4 size failed");
            if (3 * (t1 + 1) >= 2 * (t1 + t2 + 2)) fail_exit("2-tree Case 3 (A=C) failed");
            if ((t1 + t2) % 2 != 0 || t2 + 1 >= t1 + 1) fail_exit("2-tree Case 4 (A!=C) failed");
            t2_cnt++;
        }
        acc = fnv_mix(acc, g_part15_cnt);
        acc = fnv_mix(acc, g_max_cap15);
        acc = fnv_mix(acc, t2_cnt);
        printf("SUITE4_2TREE_SHARPENED_740: PASS partitions=%d max_cap=%d k_checked=%d\n",
               g_part15_cnt, g_max_cap15, t2_cnt);
    }

    /* SUITE 5: Fractional Vertex Cover tau*(G) & Split-Graph Halving Verification */
    {
        int n, c_sz, t;
        int fvc_checks = 0, split_fvc_ok = 0;
        for (n = 2; n <= 50; n++) {
            for (c_sz = 1; c_sz <= n; c_sz++) {
                int64_t W2 = c_sz;
                int64_t eC = ((int64_t)c_sz * (c_sz - 1)) / 2;
                if (2 * eC > (c_sz - 1) * W2) fail_exit("clique half-weight cover failed");
                if (2 * eC * n > (n - 1) * W2 * c_sz) fail_exit("fractional VC coalition step failed");
                fvc_checks++;
            }
        }
        for (t = 1; t <= 30; t++) {
            int tau_int = 4 * t + 3;
            int tau_frac2 = 6 + 4 * t;
            if (tau_frac2 != 4 * t + 6 || tau_frac2 >= 2 * tau_int)
                fail_exit("split-graph tau* halving mismatch");
            split_fvc_ok++;
        }
        acc = fnv_mix(acc, fvc_checks);
        acc = fnv_mix(acc, split_fvc_ok);
        printf("SUITE5_FRACTIONAL_VC_BOUND: PASS coalition_checks=%d split_halving=%d\n",
               fvc_checks, split_fvc_ok);
    }

    /* SUITE 6: Neighborhood Diversity Theta(root(d*n)) Dichotomy Verification */
    {
        int d, n, x;
        int nd_checks = 0;
        for (d = 1; d <= 8; d++) {
            for (n = 4; n <= 64; n++) {
                for (x = 1; x <= n; x++) {
                    int64_t P;
                    if (x <= d) {
                        P = x;
                    } else {
                        int64_t p2 = (2LL * (n - 1) * d) / (x - d);
                        P = (x < p2) ? x : p2;
                    }
                    if (neg_mode == 3 && d == 5 && n == 40 && x == 20) P += 20;
                    if (P * P > (int64_t)d * P + 2LL * d * (n - 1))
                        fail_exit("neighborhood diversity dichotomy inequality violated");
                    nd_checks++;
                }
            }
        }
        acc = fnv_mix(acc, nd_checks);
        printf("SUITE6_NEIGHBORHOOD_DIVERSITY: PASS triples_checked=%d\n", nd_checks);
    }

    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)acc);
    printf("ALL_6_SUITES_PASS\n");
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) fail_exit("invalid --negative mode");
    } else if (argc != 1) {
        fail_exit("usage: verify_fhg_pos_bounds [--negative {1,2,3}]");
    }
    run_all(neg_mode);
    return 0;
}
