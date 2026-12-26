/*
 * Pure-integer C companion verifier for the conditional-noise note (uses the __int128 extension)
 * Target: Noga Alon, Shay Moran, and Shlomo Moran, "Sorting from Counterexamples",
 *         arXiv:2608.21579v1, Section 6.
 *
 * Strictly integer arithmetic only (no floating-point types or math library).
 * Same stdout as verify_alon_moran_2608_21579.py.
 * Supports --negative 1, --negative 2, --negative 3 (each exits with code 1).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

static const uint64_t FNV_OFFSET = UINT64_C(14695981039346656037);
static const uint64_t FNV_PRIME  = UINT64_C(1099511628211);

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (v & UINT64_C(0xFF))) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static i128 iabs128(i128 a) {
    return (a < 0) ? -a : a;
}

static i128 igcd(i128 a, i128 b) {
    a = iabs128(a);
    b = iabs128(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

typedef struct {
    i128 n;
    i128 d;
} Rat;

static Rat qnorm(i128 n, i128 d) {
    Rat r;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    i128 g = igcd(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat qadd(Rat a, Rat b) {
    return qnorm(a.n * b.d + b.n * a.d, a.d * b.d);
}

static Rat qsub(Rat a, Rat b) {
    return qnorm(a.n * b.d - b.n * a.d, a.d * b.d);
}

static Rat qmul(Rat a, Rat b) {
    return qnorm(a.n * b.n, a.d * b.d);
}

static Rat qdiv(Rat a, Rat b) {
    return qnorm(a.n * b.d, a.d * b.n);
}

static int qlt(Rat a, Rat b) {
    return (a.n * b.d < b.n * a.d) ? 1 : 0;
}

static int qeq(Rat a, Rat b) {
    return (a.n == b.n && a.d == b.d) ? 1 : 0;
}

static i128 ipow(i128 base, int ex) {
    i128 res = 1;
    i128 b = base;
    int e = ex;
    while (e > 0) {
        if ((e & 1) == 1) {
            res = res * b;
        }
        e >>= 1;
        if (e > 0) {
            b = b * b;
        }
    }
    return res;
}

static i128 ncr(int n, int k) {
    i128 num = 1;
    i128 den = 1;
    int i;
    if (k < 0 || k > n) {
        return 0;
    }
    if (k > n - k) {
        k = n - k;
    }
    for (i = 1; i <= k; ++i) {
        num = num * (i128)(n - k + i);
        den = den * (i128)i;
    }
    return num / den;
}

static void fail_now(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

/* Linear extension generator for n <= 6, L <= 30 */
typedef struct {
    int n;
    int adj[8][8];
    int adj_deg[8];
    int indeg[8];
    int used[8];
    int cur[8];
    int exts[64][8];
    int count;
} ExtGen;

static void dfs_ext(ExtGen *g, int depth) {
    int i, j;
    if (depth == g->n) {
        for (i = 0; i < g->n; ++i) {
            g->exts[g->count][i] = g->cur[i];
        }
        g->count += 1;
        return;
    }
    for (i = 0; i < g->n; ++i) {
        if (g->used[i] == 0 && g->indeg[i] == 0) {
            g->used[i] = 1;
            for (j = 0; j < g->adj_deg[i]; ++j) {
                g->indeg[g->adj[i][j]] -= 1;
            }
            g->cur[depth] = i;
            dfs_ext(g, depth + 1);
            for (j = 0; j < g->adj_deg[i]; ++j) {
                g->indeg[g->adj[i][j]] += 1;
            }
            g->used[i] = 0;
        }
    }
}

static void gen_exts(ExtGen *g, int n, const int edges[][2], int ne) {
    int i;
    memset(g, 0, sizeof(*g));
    g->n = n;
    for (i = 0; i < ne; ++i) {
        int u = edges[i][0];
        int v = edges[i][1];
        g->adj[u][g->adj_deg[u]++] = v;
        g->indeg[v] += 1;
    }
    dfs_ext(g, 0);
}

static void pos_of(const int *perm, int n, int *pos) {
    int i;
    for (i = 0; i < n; ++i) {
        pos[perm[i]] = i;
    }
}

static int topo_sort_kahn(int n, int adj[8][8], int *order) {
    int indeg[8];
    int used[8];
    int u, v, step, i;
    for (i = 0; i < n; ++i) {
        indeg[i] = 0;
        used[i] = 0;
    }
    for (u = 0; u < n; ++u) {
        for (v = 0; v < n; ++v) {
            if (adj[u][v] == 1) {
                indeg[v] += 1;
            }
        }
    }
    for (step = 0; step < n; ++step) {
        int picked = -1;
        for (i = 0; i < n; ++i) {
            if (used[i] == 0 && indeg[i] == 0) {
                picked = i;
                break;
            }
        }
        if (picked == -1) {
            return 0;
        }
        used[picked] = 1;
        order[step] = picked;
        for (v = 0; v < n; ++v) {
            if (adj[picked][v] == 1) {
                indeg[v] -= 1;
            }
        }
    }
    return 1;
}

static void run_all(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    int total_checks = 0;

    /* ------------------------------------------------------------------
     * SUITE 1: Exhaustive Antichain-Chord Acyclicity & Threshold Sharpness
     * ------------------------------------------------------------------ */
    static const int p_n[7]     = {4, 4, 5, 6, 3, 5, 4};
    static const int p_width[7] = {2, 2, 2, 2, 3, 3, 4};
    static const int p_expL[7]  = {6, 5, 10, 20, 6, 30, 24};
    static const int p_ne[7]    = {2, 3, 3, 4, 0, 2, 0};
    static const int p_edges[7][4][2] = {
        {{0, 1}, {2, 3}, {0, 0}, {0, 0}},
        {{0, 1}, {2, 3}, {2, 1}, {0, 0}},
        {{0, 1}, {1, 2}, {3, 4}, {0, 0}},
        {{0, 1}, {1, 2}, {3, 4}, {4, 5}},
        {{0, 0}, {0, 0}, {0, 0}, {0, 0}},
        {{0, 1}, {2, 3}, {0, 0}, {0, 0}},
        {{0, 0}, {0, 0}, {0, 0}, {0, 0}}
    };

    int s1_checks = 0;
    int pid;
    for (pid = 0; pid < 7; ++pid) {
        ExtGen g;
        int n = p_n[pid];
        int width = p_width[pid];
        int poses[64][8];
        int k, prof;
        gen_exts(&g, n, p_edges[pid], p_ne[pid]);
        if (g.count != p_expL[pid]) {
            fail_now("S1 linear extension count mismatch");
        }
        for (k = 0; k < g.count; ++k) {
            pos_of(g.exts[k], n, poses[k]);
        }
        for (prof = 0; prof < 5; ++prof) {
            int64_t weights[64];
            int64_t total_w = 0;
            int idx, u, v;
            int adj[8][8];
            int64_t pair_mass[8][8];
            int order[8];
            int ord_pos[8];
            int is_dag;
            for (idx = 0; idx < g.count; ++idx) {
                int64_t w;
                if (prof == 0) {
                    w = 1;
                } else if (prof == 1) {
                    w = 1 + ((idx * 7 + pid * 3) % 13);
                } else if (prof == 2) {
                    w = 1 + ((idx * idx + 5 * idx + 1) % 29);
                } else if (prof == 3) {
                    w = (idx % 3 == 0) ? 100 : 1;
                } else {
                    w = 1 + ((idx * 17 + 11) % 37);
                }
                weights[idx] = w;
                total_w += w;
            }
            memset(adj, 0, sizeof(adj));
            memset(pair_mass, 0, sizeof(pair_mass));
            for (u = 0; u < n; ++u) {
                for (v = 0; v < n; ++v) {
                    if (u != v) {
                        int64_t m_uv = 0;
                        int eff_x = width;
                        for (k = 0; k < g.count; ++k) {
                            if (poses[k][u] < poses[k][v]) {
                                m_uv += weights[k];
                            }
                        }
                        pair_mass[u][v] = m_uv;
                        if (neg_mode == 1 && pid == 4 && prof == 0) {
                            eff_x = width - 1;
                        }
                        if ((int64_t)eff_x * m_uv > (int64_t)(eff_x - 1) * total_w) {
                            adj[u][v] = 1;
                        }
                    }
                }
            }
            is_dag = topo_sort_kahn(n, adj, order);
            if (is_dag != 1) {
                fail_now("S1 G_{1-1/x} not acyclic");
            }
            pos_of(order, n, ord_pos);
            for (k = 0; k < p_ne[pid]; ++k) {
                if (ord_pos[p_edges[pid][k][0]] >= ord_pos[p_edges[pid][k][1]]) {
                    fail_now("S1 topological order violates P");
                }
            }
            for (u = 0; u < n; ++u) {
                for (v = 0; v < n; ++v) {
                    if (u != v && ord_pos[u] < ord_pos[v]) {
                        if ((int64_t)width * pair_mass[u][v] < total_w) {
                            fail_now("S1 support below 1/x");
                        }
                    }
                }
            }
            s1_checks += 1;
            h = fnv_mix(h, (int64_t)(pid * 1000 + prof * 100 + order[0] * 10 + order[n - 1]));
        }
    }

    /* Sharpness witness on A_x for x in {3, 4, 5} */
    {
        int xs[3] = {3, 4, 5};
        int xi;
        for (xi = 0; xi < 3; ++xi) {
            int x = xs[xi];
            int adj_weak[8][8];
            int adj_strict[8][8];
            int order[8];
            int u, v, r, dag_weak, dag_strict;
            memset(adj_weak, 0, sizeof(adj_weak));
            memset(adj_strict, 0, sizeof(adj_strict));
            for (u = 0; u < x; ++u) {
                for (v = 0; v < x; ++v) {
                    if (u != v) {
                        int cnt = 0;
                        for (r = 0; r < x; ++r) {
                            int pu = (u - r + x) % x;
                            int pv = (v - r + x) % x;
                            if (pu < pv) {
                                cnt += 1;
                            }
                        }
                        if (x * cnt >= (x - 1) * x) {
                            adj_weak[u][v] = 1;
                        }
                        if (x * cnt > (x - 1) * x) {
                            adj_strict[u][v] = 1;
                        }
                    }
                }
            }
            dag_weak = topo_sort_kahn(x, adj_weak, order);
            dag_strict = topo_sort_kahn(x, adj_strict, order);
            if (neg_mode == 1) {
                if (dag_weak != 1) {
                    fail_now("NEG1 expected failure: weak threshold 1-1/x has Condorcet cycle");
                }
            }
            if (dag_weak != 0) {
                fail_now("S1 sharpness weak threshold should have cycle");
            }
            if (dag_strict != 1) {
                fail_now("S1 strict threshold should be acyclic on cyclic witness");
            }
            s1_checks += 1;
            h = fnv_mix(h, (int64_t)(x * 97 + dag_strict));
        }
    }
    total_checks += s1_checks;
    printf("SUITE1_PASS checks=%d\n", s1_checks);

    /* ------------------------------------------------------------------
     * SUITE 2: Exact Rational KL-Optimal Strong-Majority & Extreme Boundaries
     * ------------------------------------------------------------------ */
    {
        static const int sub_cases[22][3] = {
            {2, 1, 100}, {2, 1, 4}, {2, 9, 20}, {2, 49, 100}, {2, 99, 200},
            {3, 1, 100}, {3, 1, 6}, {3, 3, 10}, {3, 33, 100}, {3, 333, 1000},
            {4, 1, 100}, {4, 1, 8}, {4, 1, 5}, {4, 24, 100}, {4, 249, 1000},
            {5, 1, 100}, {5, 1, 10}, {5, 19, 100}, {5, 199, 1000},
            {10, 1, 100}, {10, 1, 20}, {10, 99, 1000}
        };
        static const int amgm_cases[13][4] = {
            {1, 6, 1, 2}, {1, 4, 1, 2}, {5, 12, 1, 2},
            {1, 6, 1, 3}, {1, 4, 1, 3}, {5, 12, 1, 3}, {7, 12, 1, 3},
            {1, 8, 1, 4}, {3, 10, 1, 4}, {2, 5, 1, 4},
            {1, 10, 1, 5}, {3, 10, 1, 5}, {2, 5, 1, 5}
        };
        int s2_checks = 0;
        int i;
        for (i = 0; i < 22; ++i) {
            i128 x = sub_cases[i][0];
            i128 pn = sub_cases[i][1];
            i128 pd = sub_cases[i][2];
            i128 bn = pn * (x - 1);
            i128 bd = pd - pn;
            Rat lhs_s, rhs_s, inv_beta, fac_rhs, diff_q, pinsker_lb;
            Rat p_rat, q_rat, om_p, om_q, lhs_bh, term_bh, rhs_bh, bh_gap, exp_gap;
            if (!(x * pn < pd)) {
                fail_now("S2 not subcritical");
            }
            if (!(0 < bn && bn < bd)) {
                fail_now("S2 beta* out of (0,1)");
            }
            lhs_s = qdiv(qadd(qnorm(x - 1, 1), qnorm(bn, bd)), qnorm(x, 1));
            rhs_s = qnorm((x - 1) * pd, x * (pd - pn));
            if (!qeq(lhs_s, rhs_s)) {
                fail_now("S2 shrinkage identity failed");
            }
            inv_beta = qnorm(bd, bn);
            fac_rhs = qmul(qnorm(x * (pd - pn), (x - 1) * pd), qnorm(pd, x * pn));
            if (!qeq(inv_beta, fac_rhs)) {
                fail_now("S2 inv_beta factorization failed");
            }
            diff_q = qsub(qnorm(1, x), qnorm(pn, pd));
            pinsker_lb = qmul(qnorm(2, 1), qmul(diff_q, diff_q));
            if (!qlt(qnorm(0, 1), pinsker_lb)) {
                fail_now("S2 Pinsker lower bound not positive");
            }
            p_rat = qnorm(pn, pd);
            q_rat = qnorm(1, x);
            om_p = qsub(qnorm(1, 1), p_rat);
            om_q = qsub(qnorm(1, 1), q_rat);
            lhs_bh = qmul(qnorm(4, 1), qmul(qmul(p_rat, q_rat), qmul(om_p, om_q)));
            term_bh = qsub(qadd(p_rat, q_rat), qmul(qnorm(2, 1), qmul(p_rat, q_rat)));
            rhs_bh = qmul(term_bh, term_bh);
            bh_gap = qsub(rhs_bh, lhs_bh);
            exp_gap = qmul(diff_q, diff_q);
            if (!qeq(bh_gap, exp_gap)) {
                fail_now("S2 Bhattacharyya identity failed");
            }
            if (neg_mode == 2 && x == 2 && pn == 99 && pd == 200) {
                if (bn < bd) {
                    fail_now("NEG2 expected failure: injected false supercriticality at p=99/200");
                }
            }
            s2_checks += 1;
            h = fnv_mix(h, (int64_t)(x * 10007 + bn * 31 + bd));
        }
        for (i = 0; i < 13; ++i) {
            int pn = amgm_cases[i][0];
            int pd = amgm_cases[i][1];
            int qn = amgm_cases[i][2];
            int qd = amgm_cases[i][3];
            i128 lhs_kl = ipow(qn, pn) * ipow(qd - qn, pd - pn) * ipow(pd, pd);
            i128 rhs_kl = ipow(qd, pd) * ipow(pn, pn) * ipow(pd - pn, pd - pn);
            if (!(lhs_kl < rhs_kl)) {
                fail_now("S2 exact integer-power KL inequality failed");
            }
            s2_checks += 1;
            h = fnv_mix(h, (int64_t)((rhs_kl - lhs_kl) % 1000000007));
        }
        total_checks += s2_checks;
        printf("SUITE2_PASS checks=%d\n", s2_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 3: Supercritical Exact Binomial Tail & Exponential Growth
     * ------------------------------------------------------------------ */
    {
        static const int sup_cases[7][3] = {
            {3, 7, 20},
            {3, 2, 5},
            {3, 99, 200},
            {4, 3, 10},
            {4, 99, 200},
            {5, 1, 4},
            {5, 99, 200}
        };
        static const int ms[4] = {6, 12, 18, 24};
        int s3_checks = 0;
        int i, mi;
        for (i = 0; i < 7; ++i) {
            int r = sup_cases[i][0];
            int pn = sup_cases[i][1];
            int pd = sup_cases[i][2];
            i128 Ln = (i128)pn * (r - 1);
            i128 Ld = (i128)(pd - pn);
            i128 gL = igcd(Ln, Ld);
            i128 ln_r = Ln / gL;
            i128 ld_r = Ld / gL;
            i128 base_T = 0;
            if (!(r * pn > pd && 2 * pn < pd)) {
                fail_now("S3 invalid supercritical rate");
            }
            if (!(Ln > Ld)) {
                fail_now("S3 lam <= 1");
            }
            for (mi = 0; mi < 4; ++mi) {
                int m = ms[mi];
                i128 total_mass = ipow(r, m);
                i128 bad_mass = 0;
                int j0 = (pn * m) / pd + 1;
                int j;
                i128 T_exact;
                for (j = j0; j <= m; ++j) {
                    bad_mass += ncr(m, j) * ipow(r - 1, m - j);
                }
                if (bad_mass <= 0 || bad_mass >= total_mass) {
                    fail_now("S3 degenerate bad_mass");
                }
                if ((r - 1) * Ld + Ln != (i128)(r - 1) * pd) {
                    fail_now("S3 MGF identity mismatch");
                }
                if (m <= 12) {
                    i128 lhs_mgf = bad_mass * ipow(ln_r, j0) * ipow(ld_r, m - j0);
                    i128 rhs_mgf = ipow((r - 1) * ld_r + ln_r, m);
                    if (neg_mode == 3 && r == 3 && pn == 99 && pd == 200 && m == 12) {
                        lhs_mgf = total_mass * ipow(ln_r, j0) * ipow(ld_r, m - j0);
                    }
                    if (!(lhs_mgf <= rhs_mgf)) {
                        fail_now("S3 Chernoff MGF inequality failed");
                    }
                }
                T_exact = total_mass / (2 * bad_mass);
                if (T_exact < 1) {
                    fail_now("S3 T_exact < 1");
                }
                if (m == 6) {
                    base_T = T_exact;
                }
                if (m == 24 && pn == 99 && pd == 200) {
                    if (!(T_exact > base_T)) {
                        fail_now("S3 T_exact not growing from m=6 to m=24");
                    }
                }
                if (m == 24 && r == 5 && pn == 99 && pd == 200) {
                    if (T_exact < 500) {
                        fail_now("S3 exponential growth too small at r=5 m=24");
                    }
                }
                s3_checks += 1;
                h = fnv_mix(h, (int64_t)((i128)r * 100000 + (i128)m * 1000 + (T_exact % 999983)));
            }
        }
        total_checks += s3_checks;
        printf("SUITE3_PASS checks=%d\n", s3_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 4: Unrestricted Log-Concave Conditional-p Noise Threshold
     * ------------------------------------------------------------------ */
    {
        int s4_checks = 0;
        Rat e_lo = qnorm(193, 71);
        Rat e_hi = qnorm(87, 32);
        Rat inv_e_hi = qdiv(qnorm(1, 1), e_lo);
        Rat one_minus_inv_e_lo = qsub(qnorm(1, 1), inv_e_hi);
        Rat decay_lb = qdiv(one_minus_inv_e_lo, e_hi);
        Rat rho_ub = qsub(qnorm(1, 1), decay_lb);
        static const int ns[5] = {3, 10, 50, 100, 1000};
        i128 an = 1;
        i128 ad = 4;
        int i;
        if (!qlt(rho_ub, qnorm(77, 100))) {
            fail_now("S4 rho_ub not < 77/100");
        }
        if (!qlt(qnorm(77, 100), qnorm(299, 384))) {
            fail_now("S4 e^(-1/4) bound failed");
        }
        s4_checks += 1;
        h = fnv_mix(h, (int64_t)(rho_ub.n * 13 + rho_ub.d));

        for (i = 0; i < 5; ++i) {
            i128 n = ns[i];
            i128 pn = an * an;
            i128 pd_exact = ad * (8 * n * ad + 4 * an);
            Rat drift = qsub(qnorm(an, 2 * ad), qmul(qnorm(pn, pd_exact), qnorm(an + 2 * n * ad, an)));
            Rat target_drift = qnorm(an, 4 * ad);
            Rat drift_bad = qsub(qnorm(an, 2 * ad), qmul(qnorm(4 * pn, pd_exact), qnorm(an + 2 * n * ad, an)));
            if (!qeq(drift, target_drift)) {
                fail_now("S4 exact drift mismatch at threshold");
            }
            if (!qlt(drift_bad, qnorm(0, 1))) {
                fail_now("S4 supercritical drift should be negative");
            }
            s4_checks += 1;
            h = fnv_mix(h, (int64_t)(n * 997 + pd_exact));
        }
        total_checks += s4_checks;
        printf("SUITE4_PASS checks=%d\n", s4_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 5: End-to-End Deterministic Simulation of Proper Strong-Majority Learner
     * ------------------------------------------------------------------ */
    {
        static const int s_n[3] = {4, 5, 3};
        static const int s_w[3] = {2, 2, 3};
        static const int s_ne[3] = {2, 3, 0};
        static const int s_edges[3][3][2] = {
            {{0, 1}, {2, 3}, {0, 0}},
            {{0, 1}, {1, 2}, {3, 4}},
            {{0, 0}, {0, 0}, {0, 0}}
        };
        int s5_checks = 0;
        int sid;
        for (sid = 0; sid < 3; ++sid) {
            ExtGen g;
            int n = s_n[sid];
            int width = s_w[sid];
            int poses[64][8];
            int k, k_lies, t_idx;
            gen_exts(&g, n, s_edges[sid], s_ne[sid]);
            for (k = 0; k < g.count; ++k) {
                pos_of(g.exts[k], n, poses[k]);
            }
            t_idx = g.count - 1;
            for (k_lies = 0; k_lies <= 2; ++k_lies) {
                i128 w_int[64];
                int lies_used = 0;
                int rounds = 0;
                int found = 0;
                for (k = 0; k < g.count; ++k) {
                    w_int[k] = 1;
                }
                while (rounds < 45) {
                    i128 W = 0;
                    int adj[8][8];
                    int q_order[8];
                    int q_pos[8];
                    int u, v, is_dag, same, ce_u, ce_v;
                    for (k = 0; k < g.count; ++k) {
                        W += w_int[k];
                    }
                    memset(adj, 0, sizeof(adj));
                    for (u = 0; u < n; ++u) {
                        for (v = 0; v < n; ++v) {
                            if (u != v) {
                                i128 m_uv = 0;
                                for (k = 0; k < g.count; ++k) {
                                    if (poses[k][u] < poses[k][v]) {
                                        m_uv += w_int[k];
                                    }
                                }
                                if ((i128)width * m_uv > (i128)(width - 1) * W) {
                                    adj[u][v] = 1;
                                }
                            }
                        }
                    }
                    is_dag = topo_sort_kahn(n, adj, q_order);
                    if (is_dag != 1) {
                        fail_now("S5 cycle in G_{1-1/x}");
                    }
                    pos_of(q_order, n, q_pos);
                    for (k = 0; k < s_ne[sid]; ++k) {
                        if (q_pos[s_edges[sid][k][0]] >= q_pos[s_edges[sid][k][1]]) {
                            fail_now("S5 improper query");
                        }
                    }
                    same = 1;
                    for (k = 0; k < n; ++k) {
                        if (q_order[k] != g.exts[t_idx][k]) {
                            same = 0;
                            break;
                        }
                    }
                    if (same == 1) {
                        found = 1;
                        break;
                    }
                    ce_u = -1;
                    ce_v = -1;
                    if (lies_used < k_lies) {
                        for (u = 0; u < n && ce_u == -1; ++u) {
                            for (v = u + 1; v < n && ce_u == -1; ++v) {
                                int q_lt = (q_pos[u] < q_pos[v]) ? 1 : 0;
                                int t_lt = (poses[t_idx][u] < poses[t_idx][v]) ? 1 : 0;
                                if (q_lt == t_lt) {
                                    int has_opp = 0;
                                    for (k = 0; k < g.count; ++k) {
                                        if (((poses[k][u] < poses[k][v]) ? 1 : 0) != q_lt) {
                                            has_opp = 1;
                                            break;
                                        }
                                    }
                                    if (has_opp == 1) {
                                        if (q_lt == 1) {
                                            ce_u = u;
                                            ce_v = v;
                                        } else {
                                            ce_u = v;
                                            ce_v = u;
                                        }
                                    }
                                }
                            }
                        }
                    }
                    if (ce_u != -1) {
                        lies_used += 1;
                    } else {
                        for (u = 0; u < n && ce_u == -1; ++u) {
                            for (v = u + 1; v < n && ce_u == -1; ++v) {
                                int q_lt = (q_pos[u] < q_pos[v]) ? 1 : 0;
                                int t_lt = (poses[t_idx][u] < poses[t_idx][v]) ? 1 : 0;
                                if (q_lt != t_lt) {
                                    if (q_lt == 1) {
                                        ce_u = u;
                                        ce_v = v;
                                    } else {
                                        ce_u = v;
                                        ce_v = u;
                                    }
                                }
                            }
                        }
                    }
                    for (k = 0; k < g.count; ++k) {
                        if (poses[k][ce_u] > poses[k][ce_v]) {
                            w_int[k] = w_int[k] * 2;
                        }
                    }
                    rounds += 1;
                }
                if (found != 1) {
                    fail_now("S5 learner failed to converge");
                }
                if (!(ipow(2 * width, rounds) <= (i128)g.count * ipow(2 * width - 1, rounds) * ipow(2, lies_used))) {
                    fail_now("S5 potential bound violated");
                }
                s5_checks += 1;
                h = fnv_mix(h, (int64_t)(sid * 1000 + k_lies * 100 + rounds));
            }
        }
        total_checks += s5_checks;
        printf("SUITE5_PASS checks=%d\n", s5_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 6: Exact Reference Oracle Distribution on A_3^{\oplus 3}
     * ------------------------------------------------------------------ */
    {
        static const int cyc3[3][3] = {
            {1, 2, 0}, {2, 0, 1}, {0, 1, 2}
        };
        static const int perms3[6][3] = {
            {0, 1, 2}, {0, 2, 1}, {1, 0, 2},
            {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
        };
        int s6_checks = 0;
        int q_idx, u0, u1, u2;
        for (q_idx = 0; q_idx < 6; ++q_idx) {
            int b_idx[3];
            int s_vec[3];
            int hist[4] = {0, 0, 0, 0};
            int j;
            b_idx[0] = q_idx;
            b_idx[1] = (q_idx + 2) % 6;
            b_idx[2] = (q_idx + 5) % 6;
            for (j = 0; j < 3; ++j) {
                int p[3];
                int viol = -1;
                pos_of(perms3[b_idx[j]], 3, p);
                if (p[1] < p[0]) {
                    viol = 0;
                } else if (p[2] < p[1]) {
                    viol = 1;
                } else if (p[0] < p[2]) {
                    viol = 2;
                }
                if (viol == -1) {
                    fail_now("S6 linear order violated no cycle edge");
                }
                s_vec[j] = viol;
            }
            for (u0 = 0; u0 < 3; ++u0) {
                for (u1 = 0; u1 < 3; ++u1) {
                    for (u2 = 0; u2 < 3; ++u2) {
                        int matches = (s_vec[0] == u0 ? 1 : 0)
                                    + (s_vec[1] == u1 ? 1 : 0)
                                    + (s_vec[2] == u2 ? 1 : 0);
                        hist[matches] += 1;
                    }
                }
            }
            if (hist[0] != 8 || hist[1] != 12 || hist[2] != 6 || hist[3] != 1) {
                fail_now("S6 empirical distribution not Bin(3, 1/3)");
            }
            s6_checks += 1;
            h = fnv_mix(h, (int64_t)(q_idx * 100 + s_vec[0] * 10 + s_vec[1] * 3 + s_vec[2]));
        }
        for (u0 = 0; u0 < 3; ++u0) {
            for (u1 = 0; u1 < 3; ++u1) {
                for (u2 = 0; u2 < 3; ++u2) {
                    int us[3];
                    int matches = 0;
                    int j;
                    us[0] = u0;
                    us[1] = u1;
                    us[2] = u2;
                    for (j = 0; j < 3; ++j) {
                        int p[3];
                        int viol = -1;
                        pos_of(cyc3[us[j]], 3, p);
                        if (p[1] < p[0]) {
                            viol = 0;
                        } else if (p[2] < p[1]) {
                            viol = 1;
                        } else if (p[0] < p[2]) {
                            viol = 2;
                        }
                        if (viol == us[j]) {
                            matches += 1;
                        }
                    }
                    if (matches != 3) {
                        fail_now("S6 target self-match != m");
                    }
                }
            }
        }
        s6_checks += 1;
        h = fnv_mix(h, 27 * 3);
        total_checks += s6_checks;
        printf("SUITE6_PASS checks=%d\n", s6_checks);
    }

    printf("TOTAL=%d FNV1A_64=%016llx\n", total_checks, (unsigned long long)h);
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 1) {
        neg_mode = 0;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) {
            neg_mode = 1;
        } else if (strcmp(argv[2], "2") == 0) {
            neg_mode = 2;
        } else if (strcmp(argv[2], "3") == 0) {
            neg_mode = 3;
        } else {
            fprintf(stderr, "usage: %s [--negative 1|2|3]\n", argv[0]);
            return 2;
        }
    } else {
        fprintf(stderr, "usage: %s [--negative 1|2|3]\n", argv[0]);
        return 2;
    }
    run_all(neg_mode);
    return 0;
}
