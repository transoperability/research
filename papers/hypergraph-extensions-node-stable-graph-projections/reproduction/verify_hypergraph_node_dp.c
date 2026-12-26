/* Replay verifier (ISO C99) for hypergraph extensions of node-stable projections and
 * the sorted-greedy Lipschitz extension of arXiv:2611.33672v1 (Aden-Ali, Sealfon, Smith,
 * Steinke, Ullman), footnote 1, p. 2. Integer arithmetic only.
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME UINT64_C(1099511628211)

#define MAX_V 2048
#define MAX_E 1024
#define MAX_R 8
#define MAX_L 8

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; ++i) {
        uint64_t b = (val >> (8 * i)) & UINT64_C(255);
        h = (h ^ b) * FNV_PRIME;
    }
    return h;
}

static uint64_t pow_u64(uint64_t base, uint64_t exp) {
    uint64_t res = 1;
    uint64_t i;
    for (i = 0; i < exp; ++i) {
        res = res * base;
    }
    return res;
}

typedef struct {
    int num_v;
    int num_e;
    int r;
    int edges[MAX_E][MAX_R];
    int edge_kind[MAX_E];
    int edge_lvl[MAX_E];
    int edge_owner[MAX_E];
    int lvl_start[MAX_L];
    int lvl_len[MAX_L];
} HyperTree;

static void build_hypertree(HyperTree *ht, int r, int D, int L) {
    int next_v = 1;
    int lvl, i, vi, di, b, k, pi;
    ht->r = r;
    ht->num_e = 0;
    ht->lvl_start[0] = 0;
    ht->lvl_len[0] = 1;
    for (lvl = 1; lvl <= L + 1; ++lvl) {
        int cnt = (lvl == 1) ? (D * (r - 1)) : (ht->lvl_len[lvl - 1] * (r - 1));
        ht->lvl_start[lvl] = next_v;
        ht->lvl_len[lvl] = cnt;
        next_v += cnt;
    }
    for (lvl = 1; lvl <= L; ++lvl) {
        for (vi = 0; vi < ht->lvl_len[lvl]; ++vi) {
            int u = ht->lvl_start[lvl] + vi;
            for (di = 0; di < D - 1; ++di) {
                int ei = ht->num_e++;
                ht->edges[ei][0] = u;
                for (k = 0; k < r - 1; ++k) {
                    ht->edges[ei][k + 1] = next_v++;
                }
                ht->edge_kind[ei] = 0;
                ht->edge_lvl[ei] = lvl;
                ht->edge_owner[ei] = u;
            }
        }
    }
    for (b = 0; b < D; ++b) {
        int ei = ht->num_e++;
        ht->edges[ei][0] = 0;
        for (k = 0; k < r - 1; ++k) {
            ht->edges[ei][k + 1] = ht->lvl_start[1] + b * (r - 1) + k;
        }
        ht->edge_kind[ei] = 1;
        ht->edge_lvl[ei] = 0;
        ht->edge_owner[ei] = 0;
    }
    for (lvl = 1; lvl <= L; ++lvl) {
        for (pi = 0; pi < ht->lvl_len[lvl]; ++pi) {
            int ei = ht->num_e++;
            int parent_v = ht->lvl_start[lvl] + pi;
            ht->edges[ei][0] = parent_v;
            for (k = 0; k < r - 1; ++k) {
                ht->edges[ei][k + 1] = ht->lvl_start[lvl + 1] + pi * (r - 1) + k;
            }
            ht->edge_kind[ei] = 1;
            ht->edge_lvl[ei] = lvl;
            ht->edge_owner[ei] = parent_v;
        }
    }
    ht->num_v = next_v;
    (void)i;
}

static int run_sorted_greedy(const HyperTree *ht, int D, int skip_root) {
    int deg[MAX_V];
    int kept = 0;
    int ei, vi;
    memset(deg, 0, (size_t)ht->num_v * sizeof(int));
    for (ei = 0; ei < ht->num_e; ++ei) {
        int has_root = 0;
        int can_add = 1;
        for (vi = 0; vi < ht->r; ++vi) {
            int v = ht->edges[ei][vi];
            if (skip_root && v == 0) has_root = 1;
            if (deg[v] >= D) can_add = 0;
        }
        if (!has_root && can_add) {
            for (vi = 0; vi < ht->r; ++vi) {
                deg[ht->edges[ei][vi]] += 1;
            }
            kept += 1;
        }
    }
    return kept;
}

static int check_linear_edges(const int edges[][MAX_R], int num_e, int r) {
    int i, j, a, b;
    for (i = 0; i < num_e; ++i) {
        for (j = i + 1; j < num_e; ++j) {
            int inter = 0;
            for (a = 0; a < r; ++a) {
                for (b = 0; b < r; ++b) {
                    if (edges[i][a] == edges[j][b]) inter += 1;
                }
            }
            if (inter >= 2) return 0;
        }
    }
    return 1;
}

static int run_suite1(int neg_mode, uint64_t *h) {
    static const int cases[10][3] = {
        {3, 1, 2}, {3, 1, 3}, {3, 1, 4}, {3, 1, 5}, {3, 2, 2},
        {3, 2, 3}, {3, 3, 2}, {4, 1, 2}, {4, 1, 3}, {5, 1, 2}
    };
    static HyperTree ht;
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        int r = cases[ci][0];
        int D = cases[ci][1];
        int L = cases[ci][2];
        int is_lin, c_with, c_without;
        int64_t diff, abs_diff, sign, rhs_signed;
        int ok_id, ok_blowup;
        build_hypertree(&ht, r, D, L);
        is_lin = check_linear_edges(ht.edges, ht.num_e, r);
        c_with = run_sorted_greedy(&ht, D, 0);
        c_without = run_sorted_greedy(&ht, D, 1);
        diff = (int64_t)c_with - (int64_t)c_without;
        abs_diff = (diff >= 0) ? diff : -diff;
        sign = (L % 2 == 0) ? 1 : -1;
        rhs_signed = (int64_t)D * (1 + sign * (int64_t)pow_u64((uint64_t)(r - 1), (uint64_t)(L + 1)));
        ok_id = ((int64_t)r * diff == rhs_signed);
        ok_blowup = (neg_mode == 1)
                        ? (abs_diff <= (int64_t)D)
                        : ((L % 2 == 0) ? (abs_diff >= 3 * (int64_t)D) : (abs_diff > (int64_t)D));
        if (is_lin && ok_id && ok_blowup) passed += 1;
        *h = fnv1a_update(*h, (uint64_t)abs_diff * UINT64_C(1009) + (uint64_t)ht.num_v * UINT64_C(17) + (uint64_t)c_with);
    }
    printf("SUITE1_SORTED_GREEDY_BLOWUP: %d/10\n", passed);
    return passed;
}

static int run_suite2(uint64_t *h) {
    static const int cases[10][4] = {
        {3, 2, 4, 3}, {3, 2, 5, 4}, {3, 3, 5, 5}, {3, 3, 6, 4}, {4, 2, 4, 3},
        {4, 2, 5, 4}, {4, 3, 6, 4}, {5, 2, 4, 3}, {5, 2, 5, 4}, {5, 3, 6, 4}
    };
    int edges[MAX_E][MAX_R];
    int petals[256];
    int tau[MAX_V];
    int deg1[MAX_V];
    int deg0[MAX_V];
    int diff_per_u[MAX_V];
    int deg_star[MAX_V];
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        int r = cases[ci][0];
        int D = cases[ci][1];
        int D_hat = cases[ci][2];
        int root_deg = cases[ci][3];
        int num_e = 0;
        int next_v = 1;
        int n_pet = 0;
        int p, k, c_idx, v, ei, vi, u;
        int num_cross = D_hat + 2;
        int is_lin, kept1_cnt = 0, max_per_u = 0, tot_diff = 0, e_star_cnt = 0;
        int ok_sparse, ok_max, ok_deg_cap = 1;
        for (p = 0; p < root_deg; ++p) {
            int idx = num_e++;
            edges[idx][0] = 0;
            for (k = 0; k < r - 1; ++k) {
                edges[idx][k + 1] = next_v;
                petals[n_pet++] = next_v;
                next_v += 1;
            }
        }
        for (c_idx = 0; c_idx < num_cross; ++c_idx) {
            int idx = num_e++;
            int pu = petals[(c_idx * 3 + 1) % n_pet];
            edges[idx][0] = pu;
            for (k = 0; k < r - 1; ++k) {
                edges[idx][k + 1] = next_v++;
            }
        }
        is_lin = check_linear_edges(edges, num_e, r);
        for (v = 0; v < next_v; ++v) {
            tau[v] = D + ((v * 7 + ci * 3) % (D_hat - D + 1));
            deg1[v] = 0;
            deg0[v] = 0;
            diff_per_u[v] = 0;
            deg_star[v] = 0;
        }
        for (ei = 0; ei < num_e; ++ei) {
            int has_root = 0;
            int ok1 = 1;
            for (vi = 0; vi < r; ++vi) {
                int vu = edges[ei][vi];
                if (vu == 0) has_root = 1;
                if (deg1[vu] >= tau[vu]) ok1 = 0;
            }
            if (has_root) {
                if (ok1) {
                    kept1_cnt += 1;
                    for (vi = 0; vi < r; ++vi) {
                        int vu = edges[ei][vi];
                        deg1[vu] += 1;
                        if (vu != 0) diff_per_u[vu] += 1;
                    }
                }
            } else {
                int ok0 = 1;
                if (ok1) {
                    kept1_cnt += 1;
                    for (vi = 0; vi < r; ++vi) deg1[edges[ei][vi]] += 1;
                }
                for (vi = 0; vi < r; ++vi) {
                    if (deg0[edges[ei][vi]] >= tau[edges[ei][vi]]) ok0 = 0;
                }
                if (ok0) {
                    for (vi = 0; vi < r; ++vi) deg0[edges[ei][vi]] += 1;
                }
            }
        }
        for (u = 1; u < next_v; ++u) {
            if (diff_per_u[u] > max_per_u) max_per_u = diff_per_u[u];
            tot_diff += diff_per_u[u];
        }
        for (ei = 0; ei < num_e; ++ei) {
            int can_s = 1;
            for (vi = 0; vi < r; ++vi) {
                if (deg_star[edges[ei][vi]] >= D) can_s = 0;
            }
            if (can_s) {
                for (vi = 0; vi < r; ++vi) deg_star[edges[ei][vi]] += 1;
                e_star_cnt += 1;
            }
        }
        ok_sparse = (max_per_u <= 1) && (tot_diff <= (r - 1) * D_hat);
        ok_max = (e_star_cnt <= r * kept1_cnt);
        for (u = 0; u < next_v; ++u) {
            if (deg1[u] > D_hat) ok_deg_cap = 0;
        }
        if (is_lin && ok_sparse && ok_max && ok_deg_cap) passed += 1;
        *h = fnv1a_update(*h, (uint64_t)tot_diff * UINT64_C(997) + (uint64_t)kept1_cnt * UINT64_C(31) + (uint64_t)e_star_cnt);
    }
    printf("SUITE2_LINEAR_PROJECTION: %d/10\n", passed);
    return passed;
}

static int run_suite3(int neg_mode, uint64_t *h) {
    static const int cases[10][4] = {
        {3, 2, 2, 5}, {3, 3, 2, 5}, {3, 4, 2, 6}, {3, 4, 4, 5}, {3, 5, 3, 6},
        {3, 6, 6, 5}, {4, 3, 3, 5}, {4, 4, 2, 7}, {4, 5, 5, 6}, {5, 4, 4, 5}
    };
    int edges[MAX_E][MAX_R];
    int deg[MAX_V];
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        int r = cases[ci][0];
        int D = cases[ci][1];
        int c = cases[ci][2];
        int K = cases[ci][3];
        int next_v = K + 1;
        int num_e = 0;
        int bg, k, p, j, u, v, ei, bi;
        int max_codeg = 0;
        int all_D_bounded = 1;
        int need_num, min_slack, d_hat, m_max;
        int ok_gp, ok_slack, ok_cnt;
        for (bg = 0; bg < D - c; ++bg) {
            int idx = num_e++;
            edges[idx][0] = 0;
            for (k = 0; k < r - 1; ++k) edges[idx][k + 1] = next_v++;
        }
        for (p = 1; p <= K; ++p) {
            for (j = 0; j < c; ++j) {
                int idx = num_e++;
                edges[idx][0] = 0;
                edges[idx][1] = p;
                for (k = 0; k < r - 2; ++k) edges[idx][k + 2] = next_v++;
            }
        }
        for (u = 0; u <= K; ++u) {
            for (v = u + 1; v <= K; ++v) {
                int cnt = 0;
                for (ei = 0; ei < num_e; ++ei) {
                    int hu = 0, hv = 0;
                    for (bi = 0; bi < r; ++bi) {
                        if (edges[ei][bi] == u) hu = 1;
                        if (edges[ei][bi] == v) hv = 1;
                    }
                    if (hu && hv) cnt += 1;
                }
                if (cnt > max_codeg) max_codeg = cnt;
            }
        }
        for (p = 1; p <= K; ++p) {
            int max_d = 0;
            memset(deg, 0, (size_t)next_v * sizeof(int));
            for (ei = 0; ei < num_e; ++ei) {
                int skip = 0;
                for (bi = 0; bi < r; ++bi) {
                    if (edges[ei][bi] >= 1 && edges[ei][bi] <= K && edges[ei][bi] != p) skip = 1;
                }
                if (!skip) {
                    for (bi = 0; bi < r; ++bi) deg[edges[ei][bi]] += 1;
                }
            }
            for (v = 0; v < next_v; ++v) {
                if (deg[v] > max_d) max_d = deg[v];
            }
            if (max_d != D) all_D_bounded = 0;
        }
        need_num = (3 * K - 8) * c;
        min_slack = (need_num + 7) / 8;
        d_hat = (neg_mode == 2) ? (D + min_slack - 1) : (D + min_slack);
        ok_gp = (4 * c * K <= 8 * (d_hat - D + c) + c * K);
        ok_slack = (8 * (d_hat - D) >= (3 * K - 8) * c);
        m_max = (d_hat - (D - c)) / c;
        ok_cnt = (m_max * c <= d_hat - D + c);
        if ((max_codeg == c) && all_D_bounded && ok_gp && ok_slack && ok_cnt) passed += 1;
        *h = fnv1a_update(*h, (uint64_t)d_hat * UINT64_C(1009) + (uint64_t)max_codeg * UINT64_C(37) + (uint64_t)num_e);
    }
    printf("SUITE3_SUNFLOWER_BARRIER: %d/10\n", passed);
    return passed;
}

static int run_suite4(uint64_t *h) {
    static const uint64_t cases[10][3] = {
        {8, 16, 1}, {8, 16, 16}, {10, 20, 10}, {12, 30, 30}, {16, 40, 20},
        {20, 50, 50}, {24, 64, 64}, {32, 100, 100}, {64, 250, 250}, {100, 1000, 1000}
    };
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        uint64_t inv_eps = cases[ci][0];
        uint64_t D = cases[ci][1];
        uint64_t c = cases[ci][2];
        uint64_t K = (inv_eps / 2) + 1;
        uint64_t t = K - 1;
        int ok_teps = (2 * t <= inv_eps);
        uint64_t need_num = (3 * K - 8) * c;
        uint64_t min_slack = (need_num + 7) / 8;
        uint64_t d_hat_min = D + min_slack;
        int ok_asymp = (16 * (d_hat_min - D) > c * inv_eps);
        int ok_mult = 1;
        if (c == D) {
            ok_mult = (16 * d_hat_min > D * (16 + inv_eps));
        }
        if (ok_teps && ok_asymp && ok_mult) passed += 1;
        *h = fnv1a_update(*h, d_hat_min * UINT64_C(65537) + K * UINT64_C(13) + c);
    }
    printf("SUITE4_GROUP_PRIVACY_LADDER: %d/10\n", passed);
    return passed;
}

static void solve_hypertree_lp_exact(const HyperTree *ht, int D, int L, int skip_root, int corrupt_dual,
                                     int *pf_out, int *df_out, int *po_out, int *do_out) {
    int in_s_dual[MAX_V];
    int deg_p[MAX_V];
    int lvl, vi, ei, bi, v;
    int primal_obj = 0;
    int dual_z_sum = 0;
    int dual_y_sum = 0;
    int dual_feas = 1;
    int primal_feas = 1;
    memset(in_s_dual, 0, (size_t)ht->num_v * sizeof(int));
    memset(deg_p, 0, (size_t)ht->num_v * sizeof(int));
    for (lvl = L; lvl >= 1; lvl -= 2) {
        for (vi = 0; vi < ht->lvl_len[lvl]; ++vi) {
            in_s_dual[ht->lvl_start[lvl] + vi] = 1;
        }
    }
    if (corrupt_dual) {
        in_s_dual[ht->lvl_start[L]] = 0;
    }
    for (ei = 0; ei < ht->num_e; ++ei) {
        int kind = ht->edge_kind[ei];
        int el = ht->edge_lvl[ei];
        int we, ze, y_sum;
        if (skip_root && kind == 1 && el == 0) continue;
        if (kind == 0) we = 1;
        else we = ((L - el) % 2 == 0) ? 1 : 0;
        primal_obj += we;
        if (we == 1) {
            for (bi = 0; bi < ht->r; ++bi) deg_p[ht->edges[ei][bi]] += 1;
        }
        if (kind == 0) {
            ze = (in_s_dual[ht->edge_owner[ei]] == 1) ? 0 : 1;
        } else {
            ze = (el == 0 && (L % 2 == 0)) ? 1 : 0;
        }
        dual_z_sum += ze;
        y_sum = ze;
        for (bi = 0; bi < ht->r; ++bi) y_sum += in_s_dual[ht->edges[ei][bi]];
        if (y_sum < 1) dual_feas = 0;
    }
    for (v = 0; v < ht->num_v; ++v) {
        if (deg_p[v] > D) primal_feas = 0;
        dual_y_sum += in_s_dual[v];
    }
    *pf_out = primal_feas;
    *df_out = dual_feas;
    *po_out = primal_obj;
    *do_out = D * dual_y_sum + dual_z_sum;
}

static int run_suite5(int neg_mode, uint64_t *h) {
    static const int cases[10][3] = {
        {3, 1, 2}, {3, 1, 3}, {3, 1, 4}, {3, 1, 5}, {3, 2, 2},
        {3, 2, 3}, {3, 3, 2}, {4, 1, 2}, {4, 1, 3}, {5, 1, 2}
    };
    static HyperTree ht;
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        int r = cases[ci][0];
        int D = cases[ci][1];
        int L = cases[ci][2];
        int pf1, df1, po1, do1, pf0, df0, po0, do0, lp_diff, exp_diff;
        build_hypertree(&ht, r, D, L);
        solve_hypertree_lp_exact(&ht, D, L, 0, neg_mode == 3, &pf1, &df1, &po1, &do1);
        solve_hypertree_lp_exact(&ht, D, L, 1, 0, &pf0, &df0, &po0, &do0);
        lp_diff = po1 - po0;
        exp_diff = (L % 2 == 0) ? D : 0;
        if (pf1 && df1 && (po1 == do1) && pf0 && df0 && (po0 == do0) &&
            (lp_diff == exp_diff) && (lp_diff >= 0) && (lp_diff <= D)) {
            passed += 1;
        }
        *h = fnv1a_update(*h, (uint64_t)po1 * UINT64_C(1009) + (uint64_t)po0 * UINT64_C(17) + (uint64_t)lp_diff);
    }
    printf("SUITE5_LP_PRIMAL_DUAL: %d/10\n", passed);
    return passed;
}

typedef struct {
    uint64_t c;
    int n_ks;
    uint64_t ks[6];
    uint64_t r;
    uint64_t D;
    uint64_t B;
    uint64_t Ld;
    uint64_t eps_s;
} ProfCfg;

static int run_suite6(uint64_t *h) {
    static const ProfCfg profiles[10] = {
        {1, 6, {1, 1, 1, 1, 1, 1}, 3, 10, 40, 6, 100},
        {2, 5, {2, 2, 2, 1, 1, 0}, 3, 12, 50, 8, 120},
        {3, 5, {3, 3, 3, 2, 1, 0}, 3, 16, 60, 10, 150},
        {4, 4, {4, 4, 4, 4, 0, 0}, 4, 20, 80, 10, 200},
        {5, 6, {5, 5, 3, 2, 1, 1}, 4, 25, 100, 12, 250},
        {6, 5, {6, 6, 6, 0, 2, 0}, 4, 30, 120, 12, 300},
        {8, 5, {8, 8, 4, 4, 2, 0}, 5, 40, 150, 15, 400},
        {10, 4, {10, 10, 10, 10, 0, 0}, 5, 50, 200, 15, 500},
        {12, 5, {12, 9, 6, 3, 1, 0}, 6, 64, 250, 16, 600},
        {16, 5, {16, 16, 16, 8, 4, 0}, 6, 80, 300, 20, 800}
    };
    int passed = 0;
    int ci;
    for (ci = 0; ci < 10; ++ci) {
        uint64_t c = profiles[ci].c;
        uint64_t r = profiles[ci].r;
        uint64_t D = profiles[ci].D;
        uint64_t B = profiles[ci].B;
        uint64_t Ld = profiles[ci].Ld;
        uint64_t eps = profiles[ci].eps_s * UINT64_C(1000);
        uint64_t eps2 = eps * eps;
        uint64_t s1 = 0, s2 = 0, max_k = 0;
        uint64_t denom_b, et_b, denom_d, q_d, lo, hi, et_d, et;
        int i, ok_conv, ok_budget;
        for (i = 0; i < profiles[ci].n_ks; ++i) {
            uint64_t kv = profiles[ci].ks[i];
            s1 += kv;
            s2 += kv * kv;
            if (kv > max_k) max_k = kv;
        }
        ok_conv = (max_k <= c) && (s2 <= c * s1);
        denom_b = 8 * (r - 1) * B * Ld;
        et_b = eps2 / denom_b;
        denom_d = 8 * (r - 1) * D * Ld;
        q_d = eps2 / denom_d;
        lo = 0;
        hi = eps;
        while (lo < hi) {
            uint64_t mid = (lo + hi + 1) / 2;
            if (mid * mid <= q_d) lo = mid;
            else hi = mid - 1;
        }
        et_d = lo;
        et = (et_b < et_d) ? et_b : et_d;
        ok_budget = (et > 0) && (4 * (r - 1) * (D * et + B) * Ld * et <= eps2);
        if (ok_conv && ok_budget) passed += 1;
        *h = fnv1a_update(*h, s2 * UINT64_C(10007) + et * UINT64_C(131) + s1);
    }
    printf("SUITE6_CONVEXITY_AND_BUDGET: %d/10\n", passed);
    return passed;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    int p1, p2, p3, p4, p5, p6, tot;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    p1 = run_suite1(neg_mode, &h);
    p2 = run_suite2(&h);
    p3 = run_suite3(neg_mode, &h);
    p4 = run_suite4(&h);
    p5 = run_suite5(neg_mode, &h);
    p6 = run_suite6(&h);
    tot = p1 + p2 + p3 + p4 + p5 + p6;
    printf("TOTAL: %d/60\n", tot);
    printf("FNV1A_64: %016" PRIx64 "\n", h);
    if (tot == 60) {
        printf("STATUS: PASS_ALL\n");
        return 0;
    }
    printf("STATUS: FAIL\n");
    return 1;
}
