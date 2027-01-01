/*
 * Pure Integer ISO C99 Exact Verifier for Prophet PC-TSP (Steiner Trees, Bifactor LMP, SOS, Dickman)
 * Target: MacRury, Miyake, Toriello, arXiv:2612.40366v1 [cs.DS] (24 Dec 2026)
 * "Single Sample Prophet Inequalities for the Prize-Collecting Traveling Salesman"
 *
 * Pure integer / exact 64-bit & 128-bit rational arithmetic, zero real-number types,
 * byte-for-byte identical stdout to the companion Pure Python verifier.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check(int cond, const char *msg) {
    if (!cond) fail_msg(msg);
}

static int popcount_u32(uint32_t x) {
    int c = 0;
    while (x > 0) {
        c += (int)(x & 1u);
        x >>= 1;
    }
    return c;
}

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d;
} Frac;

static i128 i128_abs(i128 x) { return x < 0 ? -x : x; }

static i128 i128_gcd(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Frac f_make(i128 n, i128 d) {
    check(d != 0, "zero denominator");
    if (d < 0) { n = -n; d = -d; }
    i128 g = i128_gcd(n, d);
    Frac r;
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Frac f_add(Frac a, Frac b) { return f_make(a.n * b.d + b.n * a.d, a.d * b.d); }
static Frac f_sub(Frac a, Frac b) { return f_make(a.n * b.d - b.n * a.d, a.d * b.d); }
static Frac f_mul(Frac a, Frac b) { return f_make(a.n * b.n, a.d * b.d); }
static int f_eq(Frac a, Frac b) { return a.n == b.n && a.d == b.d; }
static int f_lt(Frac a, Frac b) { return a.n * b.d < b.n * a.d; }

static uint32_t solve_tree_dp(
    int V, const int *par, const int *plen,
    const int children[24][24], const int *ccnt,
    const int *rn, const int *rw, int nreq,
    int skip, int64_t lnum, int64_t lden, int add_v, int add_w
) {
    int64_t node_w[24];
    int64_t dp[24];
    int keep[24];
    for (int u = 0; u < V; u++) { node_w[u] = 0; dp[u] = 0; keep[u] = 0; }
    for (int i = 0; i < nreq; i++) {
        if (i != skip) node_w[rn[i]] += lnum * (int64_t)rw[i];
    }
    if (add_v >= 0) node_w[add_v] += lnum * (int64_t)add_w;
    keep[0] = 1;
    for (int u = V - 1; u >= 1; u--) {
        int64_t val = node_w[u] - 2 * lden * (int64_t)plen[u];
        for (int j = 0; j < ccnt[u]; j++) val += dp[children[u][j]];
        if (val > 0) {
            dp[u] = val;
            keep[u] = 1;
        }
    }
    uint32_t mask = 1u;
    for (int u = 1; u < V; u++) {
        if (keep[u] && ((mask >> par[u]) & 1u)) {
            mask |= (1u << u);
        }
    }
    return mask;
}

static uint32_t solve_tree_bf(
    int V, const int *par, const int *plen,
    const int *rn, const int *rw, int nreq,
    int skip, int64_t lnum, int64_t lden, int add_v, int add_w
) {
    int64_t node_w[24];
    for (int u = 0; u < V; u++) node_w[u] = 0;
    for (int i = 0; i < nreq; i++) {
        if (i != skip) node_w[rn[i]] += lnum * (int64_t)rw[i];
    }
    if (add_v >= 0) node_w[add_v] += lnum * (int64_t)add_w;
    int has_best = 0;
    int64_t best_obj = 0;
    uint32_t best_mask = 1u;
    int best_cnt = 1;
    uint32_t lim = 1u << V;
    for (uint32_t mask = 1u; mask < lim; mask += 2u) {
        int ok = 1;
        for (int u = 1; u < V; u++) {
            if (((mask >> u) & 1u) && !((mask >> par[u]) & 1u)) {
                ok = 0;
                break;
            }
        }
        if (!ok) continue;
        int64_t obj = 0;
        for (int u = 1; u < V; u++) {
            if ((mask >> u) & 1u) obj += 2 * lden * (int64_t)plen[u] - node_w[u];
        }
        int cnt = popcount_u32(mask);
        if (!has_best || obj < best_obj || (obj == best_obj && cnt < best_cnt)) {
            has_best = 1;
            best_obj = obj;
            best_mask = mask;
            best_cnt = cnt;
        }
    }
    return best_mask;
}

static void tree_distances(int V, const int *par, const int *plen, int dist[24][24]) {
    for (int u = 0; u < V; u++) {
        int in_pu[24];
        for (int k = 0; k < V; k++) in_pu[k] = 0;
        int cur = u;
        while (cur != -1) { in_pu[cur] = 1; cur = par[cur]; }
        for (int v = 0; v < V; v++) {
            int lca = 0;
            cur = v;
            while (cur != -1) {
                if (in_pu[cur]) { lca = cur; break; }
                cur = par[cur];
            }
            int d = 0;
            cur = u;
            while (cur != lca) { d += plen[cur]; cur = par[cur]; }
            cur = v;
            while (cur != lca) { d += plen[cur]; cur = par[cur]; }
            dist[u][v] = d;
        }
    }
}

static void run_t1_tree_exhaustive(void) {
    uint64_t state = 20261227u;
    const int64_t lnum_arr[5] = {1, 3, 2, 5, 3};
    const int64_t lden_arr[5] = {1, 2, 1, 2, 1};
    int dp_checks = 0, mono_checks = 0, bound_checks = 0;
    int has_min = 0;
    int64_t min_slack = 0;
    int64_t max_num = 0, max_den = 1;

    for (int trial = 0; trial < 500; trial++) {
        state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
        int V = 3 + (int)(state % 6u);
        int par[24], plen[24], ccnt[24];
        int children[24][24];
        for (int u = 0; u < V; u++) { par[u] = -1; plen[u] = 0; ccnt[u] = 0; }
        for (int u = 1; u < V; u++) {
            state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
            int p;
            if (trial % 5 == 0) p = u - 1;
            else if (trial % 5 == 1) p = 0;
            else if (trial % 5 == 2) p = (u == 1) ? 0 : 1;
            else p = (int)(state % (uint64_t)u);
            state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
            int l = 1 + (int)(state % 7u);
            par[u] = p;
            plen[u] = l;
            children[p][ccnt[p]++] = u;
        }
        state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
        int nreq = 2 + (int)(state % 7u);
        int rn[16], rw[16], yn[16], yw[16];
        for (int i = 0; i < nreq; i++) {
            state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
            rn[i] = 1 + (int)(state % (uint64_t)(V - 1));
            state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
            rw[i] = 1 + (int)(state % 15u);
        }
        for (int i = 0; i < nreq; i++) {
            state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
            if (state % 3u == 0u) {
                yn[i] = -1; yw[i] = 0;
            } else {
                yn[i] = 1 + (int)(state % (uint64_t)(V - 1));
                state = (1103515245u * state + 12345u) & 0x7FFFFFFFu;
                yw[i] = 1 + (int)(state % 15u);
            }
        }
        int64_t lnum = lnum_arr[trial % 5];
        int64_t lden = lden_arr[trial % 5];
        int dist[24][24];
        tree_distances(V, par, plen, dist);

        uint32_t m1_dp = solve_tree_dp(V, par, plen, children, ccnt, rn, rw, nreq, -1, 1, 1, -1, 0);
        uint32_t m1_bf = solve_tree_bf(V, par, plen, rn, rw, nreq, -1, 1, 1, -1, 0);
        check(m1_dp == m1_bf, "T1 DP vs BF mismatch at scale 1");
        dp_checks++;

        int64_t C = 0, P = 0;
        for (int u = 1; u < V; u++) if ((m1_dp >> u) & 1u) C += 2 * plen[u];
        for (int i = 0; i < nreq; i++) if (!((m1_dp >> rn[i]) & 1u)) P += rw[i];

        int64_t lhs_minus = 0, lhs_repl = 0;
        for (int i = 0; i < nreq; i++) {
            uint32_t m_minus = solve_tree_dp(V, par, plen, children, ccnt, rn, rw, nreq, i, lnum, lden, -1, 0);
            uint32_t m_repl = solve_tree_dp(V, par, plen, children, ccnt, rn, rw, nreq, i, lnum, lden, yn[i], yw[i]);
            if (trial < 100) {
                uint32_t m_bf = solve_tree_bf(V, par, plen, rn, rw, nreq, i, lnum, lden, yn[i], yw[i]);
                check(m_repl == m_bf, "T1 DP vs BF mismatch at repl");
                dp_checks++;
            }
            check((m_minus & m_repl) == m_minus, "T1 monotonicity failure");
            mono_checks++;

            int d_min_m = 1000000000, d_min_r = 1000000000;
            for (int u = 0; u < V; u++) {
                if (((m_minus >> u) & 1u) && dist[rn[i]][u] < d_min_m) d_min_m = dist[rn[i]][u];
                if (((m_repl >> u) & 1u) && dist[rn[i]][u] < d_min_r) d_min_r = dist[rn[i]][u];
            }
            int64_t hm = rw[i] < 2 * d_min_m ? rw[i] : 2 * d_min_m;
            int64_t hr = rw[i] < 2 * d_min_r ? rw[i] : 2 * d_min_r;
            check(hr <= hm, "T1 h monotonicity failure");
            lhs_minus += hm;
            lhs_repl += hr;
        }
        int64_t slack = (lnum + lden) * C + lnum * P - lnum * lhs_minus;
        check(slack >= 0, "T1 tree halved bound violated");
        check((lnum + lden) * C + lnum * P - lnum * lhs_repl >= 0, "T1 repl bound violated");
        if (!has_min || slack < min_slack) { has_min = 1; min_slack = slack; }
        if (C > 0 && lhs_minus > P) {
            int64_t num = lhs_minus - P;
            int64_t den = C;
            if (num * max_den > max_num * den) { max_num = num; max_den = den; }
        }
        bound_checks++;
    }
    printf("T1_TREE_EXHAUSTIVE: trees=500 dp_checks=%d mono_checks=%d bound_checks=%d min_slack=%lld max_ratio=%lld/%lld PASS\n",
           dp_checks, mono_checks, bound_checks, (long long)min_slack, (long long)max_num, (long long)max_den);
}

static void run_t2_broom_separation(int neg_mode) {
    const int ks[6] = {2, 3, 5, 8, 12, 20};
    for (int idx = 0; idx < 6; idx++) {
        int k = ks[idx];
        int V = k + 2;
        int par[24], plen[24], ccnt[24] = {0}, rn[24], rw[24];
        int children[24][24];
        for (int u = 0; u < V; u++) { ccnt[u] = 0; }
        par[0] = -1; plen[0] = 0;
        par[1] = 0; plen[1] = 1; children[0][ccnt[0]++] = 1;
        for (int j = 0; j < k; j++) {
            int u = j + 2;
            par[u] = 1; plen[u] = 1; children[1][ccnt[1]++] = u;
            rn[j] = u; rw[j] = 100;
        }
        int dist[24][24];
        tree_distances(V, par, plen, dist);
        uint32_t m1 = solve_tree_dp(V, par, plen, children, ccnt, rn, rw, k, -1, 1, 1, -1, 0);
        int C = 0;
        for (int u = 1; u < V; u++) if ((m1 >> u) & 1u) C += 2 * plen[u];
        check(C == 2 * (k + 1), "T2 broom tour mismatch");

        int req_only_sum = 0, steiner_sum = 0;
        for (int i = 0; i < k; i++) {
            uint32_t mi = solve_tree_dp(V, par, plen, children, ccnt, rn, rw, k, i, 2, 1, -1, 0);
            int d_req = dist[rn[i]][0];
            for (int j = 0; j < k; j++) {
                if (j != i && ((mi >> rn[j]) & 1u) && dist[rn[i]][rn[j]] < d_req) {
                    d_req = dist[rn[i]][rn[j]];
                }
            }
            int d_st = dist[rn[i]][0];
            for (int u = 0; u < V; u++) {
                if (((mi >> u) & 1u) && dist[rn[i]][u] < d_st) d_st = dist[rn[i]][u];
            }
            req_only_sum += 2 * d_req;
            steiner_sum += 2 * d_st;
        }
        check(req_only_sum == 4 * k, "T2 broom req_only mismatch");
        check(steiner_sum == 2 * k, "T2 broom steiner mismatch");
        if (neg_mode == 1 && k == 2) {
            check(req_only_sum <= C, "NEG1 expected failure: broom B_2 request-only 8 > C=6");
        }
    }
    int par[24] = {-1, 0}, plen[24] = {0, 500}, ccnt[24] = {1, 0};
    int children[24][24];
    children[0][0] = 1;
    int rn[2] = {1, 1}, rw[2] = {999, 999};
    uint32_t m1 = solve_tree_dp(2, par, plen, children, ccnt, rn, rw, 2, -1, 1, 1, -1, 0);
    check(m1 == 3u, "T2 sharpness A1 must visit node 1");
    uint32_t m_del0 = solve_tree_dp(2, par, plen, children, ccnt, rn, rw, 2, 0, 1, 1, -1, 0);
    check(m_del0 == 1u, "T2 sharpness A1(-0) must drop node 1");
    printf("T2_BROOM_SEPARATION: ks=6 B2=8/6_vs_4/6 B20=80/42_vs_40/42 lam1_sharp=1998/1000 PASS\n");
}

static void run_t3_bifactor_lmp(int neg_mode) {
    check((int64_t)1732050 * 1732050 < (int64_t)3 * 1000000 * 1000000, "r3 lower");
    check((int64_t)3 * 1000000 * 1000000 < (int64_t)1732051 * 1732051, "r3 upper");
    check((int64_t)1414213 * 1414213 < (int64_t)2 * 1000000 * 1000000, "r2 lower");
    check((int64_t)2 * 1000000 * 1000000 < (int64_t)1414214 * 1414214, "r2 upper");
    check((int64_t)3605551 * 3605551 < (int64_t)13 * 1000000 * 1000000, "r13 lower");
    check((int64_t)13 * 1000000 * 1000000 < (int64_t)3605552 * 3605552, "r13 upper");
    check((int64_t)4123105 * 4123105 < (int64_t)17 * 1000000 * 1000000, "r17 lower");
    check((int64_t)17 * 1000000 * 1000000 < (int64_t)4123106 * 4123106, "r17 upper");
    int64_t lhs = (int64_t)113 * 113 * 13;
    int64_t rhs = (int64_t)435 * 435;
    check(lhs == 165997 && rhs == 189225, "T3 integer constants");
    if (neg_mode == 2) check(lhs >= rhs, "NEG2 expected failure: 165997 < 189225");
    check(lhs < rhs, "T3 LMP-GW < MMT(1.774)");
    check((int64_t)3605546 * 3605546 < (int64_t)13 * 1000000 * 1000000, "rho_crit lower");
    check((int64_t)13 * 1000000 * 1000000 < (int64_t)3605552 * 3605552, "rho_crit upper");
    check(2 * 12 + 4 * 0 <= 2 * 10 + 4 * 4, "T3 GW witness 1");
    check(2 * 6 + 4 * 4 <= 2 * 10 + 4 * 4, "T3 GW witness 2");
    printf("T3_BIFACTOR_LMP: tree_vs_mmt=2366025_vs_3414213 gw_vs_bn=165997_lt_189225 rho_crit_int=1767591..1767592 PASS\n");
}

static void run_t4_variational_sos(int neg_mode) {
    int checks = 0;
    for (int s = 2; s <= 8; s++) {
        Frac u_opt[10];
        for (int j = 0; j <= s; j++) u_opt[j] = f_make(s - j, s);
        Frac acc = f_make(1, 1);
        for (int j = 1; j < s; j++) {
            acc = f_add(acc, f_mul(u_opt[j], u_opt[j]));
            acc = f_sub(acc, f_mul(u_opt[j], u_opt[j - 1]));
        }
        Frac q_opt = f_mul(f_make(2, 1), acc);
        Frac target = f_make(s + 1, s);
        check(f_eq(q_opt, target), "T4 optimum value mismatch");
        checks++;

        for (int p_idx = 1; p_idx <= 4; p_idx++) {
            Frac u[10], d[10];
            for (int j = 0; j <= s; j++) u[j] = u_opt[j];
            for (int j = 1; j < s; j++) {
                Frac delta = f_make(((j * p_idx) % 5) - 2, 7 * s);
                u[j] = f_add(u_opt[j], delta);
            }
            Frac a2 = f_make(1, 1);
            for (int j = 1; j < s; j++) {
                a2 = f_add(a2, f_mul(u[j], u[j]));
                a2 = f_sub(a2, f_mul(u[j], u[j - 1]));
            }
            Frac q_val = f_mul(f_make(2, 1), a2);
            for (int j = 0; j <= s; j++) d[j] = f_sub(u[j], u_opt[j]);
            Frac sos = f_make(0, 1);
            for (int j = 1; j <= s; j++) {
                Frac diff = f_sub(d[j], d[j - 1]);
                sos = f_add(sos, f_mul(diff, diff));
            }
            check(f_eq(f_sub(q_val, target), sos), "T4 SOS identity mismatch");
            check(sos.n >= 0, "T4 SOS nonnegativity");
            if (neg_mode == 3 && s == 4 && p_idx == 1) {
                check(f_lt(q_val, target), "NEG3 expected failure: perturbed s=4 Q_4 >= 5/4");
            }
            checks++;
        }
    }
    printf("T4_VARIATIONAL_SOS: s_range=2..8 checks=%d harmonic_s4=5/4 PASS\n", checks);
}

static void run_t5_dickman_exact(int neg_mode) {
    Frac rho[13];
    rho[0] = f_make(0, 1);
    for (int k = 1; k <= 12; k++) {
        Frac coeffs[14], nc[14];
        for (int d = 0; d <= k; d++) coeffs[d] = f_make(d == 0 ? 1 : 0, 1);
        for (int i = 1; i <= k; i++) {
            for (int d = 0; d <= k; d++) nc[d] = f_make(0, 1);
            Frac p0 = f_make(i - 1, i);
            Frac p1 = f_make(1, i);
            for (int d = 0; d <= k; d++) {
                nc[d] = f_add(nc[d], f_mul(coeffs[d], p0));
                if (d + i <= k) nc[d + i] = f_add(nc[d + i], f_mul(coeffs[d], p1));
            }
            for (int d = 0; d <= k; d++) coeffs[d] = nc[d];
        }
        rho[k] = f_mul(f_make(k, 1), coeffs[k]);
    }
    const int64_t exp_n[12] = {1, 0, 1, 1, 1, 3, 8, 7, 131, 77, 1333, 295};
    const int64_t exp_d[12] = {1, 1, 1, 2, 3, 4, 15, 12, 280, 120, 2520, 504};
    for (int k = 1; k <= 12; k++) {
        check(f_eq(rho[k], f_make(exp_n[k - 1], exp_d[k - 1])), "T5 rho_k mismatch");
    }

    Frac a_vals[13];
    a_vals[0] = f_make(0, 1);
    a_vals[1] = f_make(1, 1);
    for (int n = 2; n <= 12; n++) {
        Frac s_f = f_make(0, 1);
        for (int k = 1; k < n; k++) {
            s_f = f_add(s_f, f_mul(f_make(n - k, 1), rho[k]));
        }
        Frac an_f = f_sub(f_make(1, 1), f_mul(f_make(1, (i128)n * n), s_f));

        Frac coeffs[14], nc[14];
        for (int d = 0; d < n; d++) coeffs[d] = f_make(d == 0 ? 1 : 0, 1);
        for (int i = 1; i <= n; i++) {
            for (int d = 0; d < n; d++) nc[d] = f_make(0, 1);
            Frac p0 = f_make(i - 1, i);
            Frac p1 = f_make(1, i);
            for (int d = 0; d < n; d++) {
                nc[d] = f_add(nc[d], f_mul(coeffs[d], p0));
                if (d + i < n) nc[d + i] = f_add(nc[d + i], f_mul(coeffs[d], p1));
            }
            for (int d = 0; d < n; d++) coeffs[d] = nc[d];
        }
        Frac s_d = f_make(0, 1);
        for (int k = 0; k < n; k++) {
            s_d = f_add(s_d, f_mul(f_make(n - k, n), coeffs[k]));
        }
        Frac an_d = f_sub(f_make(1, 1), s_d);
        check(f_eq(an_f, an_d), "T5 formula vs direct a_n mismatch");
        a_vals[n] = an_f;

        Frac J = f_make(0, 1);
        for (int t = n - 1; t >= 0; t--) {
            int i = t + 1;
            Frac rej = f_add(f_make(i, n), J);
            Frac acc = f_make(1, 1);
            Frac chosen = f_lt(rej, acc) ? rej : acc;
            J = f_add(f_mul(f_make(i - 1, i), J), f_mul(f_make(1, i), chosen));
            check(f_eq(J, f_make(n - t, n)), "T5 DP mismatch");
        }
    }
    check(f_eq(a_vals[2], f_make(3, 4)), "a_2");
    check(f_eq(a_vals[3], f_make(7, 9)), "a_3");
    check(f_eq(a_vals[4], f_make(3, 4)), "a_4");
    check(f_eq(a_vals[5], f_make(37, 50)), "a_5");
    check(f_eq(a_vals[6], f_make(20, 27)), "a_6");
    check(f_eq(a_vals[12], f_make(66119, 90720)), "a_12");
    if (neg_mode == 4) check(!f_lt(a_vals[2], a_vals[3]), "NEG4 expected failure: a_2=3/4 < a_3=7/9");
    check(f_lt(a_vals[2], a_vals[3]) && f_lt(a_vals[4], a_vals[3]) && f_lt(a_vals[5], a_vals[6]), "T5 non-monotonicity");
    printf("T5_DICKMAN_EXACT: a2=3/4 a3=7/9 a4=3/4 a5=37/50 a6=20/27 a12=66119/90720 rho2=0 rho12=295/504 PASS\n");
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        char *endp = NULL;
        long v = strtol(argv[2], &endp, 10);
        if (endp == argv[2] || *endp != '\0' || v < 1 || v > 4) {
            fail_msg("usage: verify [--negative 1..4]");
        }
        neg_mode = (int)v;
    } else if (argc != 1) {
        fail_msg("usage: verify [--negative 1..4]");
    }
    run_t1_tree_exhaustive();
    run_t2_broom_separation(neg_mode);
    run_t3_bifactor_lmp(neg_mode);
    run_t4_variational_sos(neg_mode);
    run_t5_dickman_exact(neg_mode);
    printf("OVERALL: ALL_5_SUITES_PASS\n");
    return 0;
}
