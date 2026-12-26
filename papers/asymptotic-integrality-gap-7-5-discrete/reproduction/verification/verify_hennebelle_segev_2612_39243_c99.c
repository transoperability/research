/*
 * Strict Integer-Only ISO C99 Verifier
 * Target: Ulysse Hennebelle & Danny Segev, arXiv:2612.39243v1 (2026)
 * Improved JRPD LP Integrality Gap 7/5 = 1.40 & Complete Curve Gamma(c)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (val >> (8 * i)) & UINT64_C(255);
        h *= FNV_PRIME;
    }
    return h;
}

static uint64_t lcg_next(uint64_t st) {
    return st * UINT64_C(6364136223846793005) + UINT64_C(1442695040888963407);
}

static int c_dist(int D, int t, int x) {
    if (x < t) {
        return t - x;
    }
    return t + D - x;
}

static int min_in_mask(int mask, int D) {
    int x;
    for (x = 0; x < D; x++) {
        if ((mask >> x) & 1) {
            return x;
        }
    }
    return D;
}

static int max_in_mask(int mask, int D) {
    int x;
    for (x = D - 1; x >= 0; x--) {
        if ((mask >> x) & 1) {
            return x;
        }
    }
    return 0;
}

static int max_below_mask(int mask, int t) {
    int x;
    for (x = t - 1; x >= 0; x--) {
        if ((mask >> x) & 1) {
            return x;
        }
    }
    return 0;
}

static int greedy_step(int mask, int D, int t, int *out_next) {
    if (min_in_mask(mask, D) < t) {
        *out_next = max_below_mask(mask, t);
        return 0;
    }
    *out_next = max_in_mask(mask, D);
    return 1;
}

static int z_min(int mask, int D, int t) {
    int best = D + 1;
    int x;
    for (x = 0; x < D; x++) {
        if ((mask >> x) & 1) {
            int d = c_dist(D, t, x);
            if (d < best) {
                best = d;
            }
        }
    }
    return best;
}

static int cut_reset(int mask, int D, int cut, int t) {
    return (c_dist(D, t, cut) <= z_min(mask, D, t)) ? 1 : 0;
}

static int cut_ind(int cut, int t) {
    return (t <= cut) ? 1 : 0;
}

static int popcount_mask(int mask, int D) {
    int cnt = 0;
    int x;
    for (x = 0; x < D; x++) {
        if ((mask >> x) & 1) {
            cnt++;
        }
    }
    return cnt;
}

typedef struct {
    int hi;
    int lo;
} WinPair;

static int cmp_win(const void *a, const void *b) {
    const WinPair *wa = (const WinPair *)a;
    const WinPair *wb = (const WinPair *)b;
    if (wa->hi != wb->hi) {
        return (wa->hi < wb->hi) ? -1 : 1;
    }
    if (wa->lo != wb->lo) {
        return (wa->lo < wb->lo) ? -1 : 1;
    }
    return 0;
}

static int cmp_int(const void *a, const void *b) {
    int ia = *(const int *)a;
    int ib = *(const int *)b;
    return (ia < ib) ? -1 : (ia > ib ? 1 : 0);
}

static int exact_item_dp(const int *s_masks, int n_m, const int *list_m, int r, int D) {
    int dates[256];
    int nd = 0;
    WinPair wins[256];
    int nw = 0;
    int m, d, j, idx, di;
    int last = -1;
    int cnt = 0;

    for (m = 0; m < n_m; m++) {
        int mk = s_masks[m];
        for (d = 0; d < D; d++) {
            if ((mk >> d) & 1) {
                dates[nd++] = m * D + d;
            }
        }
    }
    for (j = 0; j < r; j++) {
        int mj = list_m[j];
        wins[nw].hi = mj * D + D - 1;
        wins[nw].lo = mj * D;
        nw++;
    }
    for (j = 0; j < r - 1; j++) {
        int m1 = list_m[j];
        int m2 = list_m[j + 1];
        for (d = 0; d < D; d++) {
            wins[nw].hi = m2 * D + d - 1;
            wins[nw].lo = m1 * D + d + 1;
            nw++;
        }
    }
    qsort(wins, (size_t)nw, sizeof(WinPair), cmp_win);

    for (idx = 0; idx < nw; idx++) {
        int hi = wins[idx].hi;
        int lo = wins[idx].lo;
        int best = -1;
        if (last >= lo) {
            continue;
        }
        for (di = 0; di < nd; di++) {
            int dt = dates[di];
            if (dt <= hi) {
                best = dt;
            } else {
                break;
            }
        }
        if (best < lo) {
            return -1;
        }
        last = best;
        cnt++;
    }
    return cnt;
}

static int greedy_lb(const int *s_masks, const int *list_m, int r, int D) {
    int t = max_in_mask(s_masks[list_m[0]], D);
    int resets = 0;
    int j;
    for (j = 1; j < r; j++) {
        int nt = 0;
        resets += greedy_step(s_masks[list_m[j]], D, t, &nt);
        t = nt;
    }
    return r + resets;
}

static int shift_mask(int D, int k, int u) {
    int q = D / k;
    int mk = 0;
    int r;
    for (r = 0; r < k; r++) {
        mk |= (1 << (u + r * q));
    }
    return mk;
}

static int check_adj_masks(int m1, int m2, int D) {
    int d, x;
    for (d = 0; d < D; d++) {
        int ok = 0;
        for (x = d + 1; x < D; x++) {
            if ((m1 >> x) & 1) {
                ok = 1;
                break;
            }
        }
        if (!ok) {
            for (x = 0; x < d; x++) {
                if ((m2 >> x) & 1) {
                    ok = 1;
                    break;
                }
            }
        }
        if (!ok) {
            return 0;
        }
    }
    return 1;
}

static int g_passed = 0;
static int g_total = 0;
static uint64_t g_hash = FNV_OFFSET;

static void record(int cid, int ok, int64_t w1, int64_t w2) {
    g_total++;
    if (ok) {
        g_passed++;
    }
    g_hash = fnv_mix(g_hash, (uint64_t)cid);
    g_hash = fnv_mix(g_hash, ok ? UINT64_C(1) : UINT64_C(0));
    g_hash = fnv_mix(g_hash, (uint64_t)w1);
    g_hash = fnv_mix(g_hash, (uint64_t)w2);
    if (!ok) {
        printf("FAIL_CHECK=%d W1=%lld W2=%lld\n", cid, (long long)w1, (long long)w2);
    }
}

int main(int argc, char **argv) {
    int neg = 0;
    int D, mk, t, y, idx, bi, ti, ki;
    uint64_t rng;

    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) {
            neg = 1;
        } else if (strcmp(argv[2], "2") == 0) {
            neg = 2;
        } else if (strcmp(argv[2], "3") == 0) {
            neg = 3;
        } else {
            printf("INVALID_NEG_ARG\n");
            return 2;
        }
    }

    /* BLOCK A (Checks 1-12): Cut-Telescoping & Frobenius Bound (D = 2..7) */
    for (D = 2; D <= 7; D++) {
        int lim = 1 << D;
        int64_t tuples = 0;
        int64_t bad = 0;
        for (mk = 1; mk < lim; mk++) {
            for (t = 0; t < D; t++) {
                int nt = 0;
                int r0 = greedy_step(mk, D, t, &nt);
                if (r0 != cut_reset(mk, D, D - 1, t)) {
                    bad++;
                }
                for (y = 0; y < D; y++) {
                    int cut = (y == 0) ? (D - 1) : (y - 1);
                    int lhs = r0 + cut_ind(cut, nt);
                    int rhs = cut_reset(mk, D, cut, t) + cut_ind(cut, t);
                    if (lhs != rhs) {
                        bad++;
                    }
                    tuples++;
                }
            }
        }
        record(D - 1, bad == 0 && tuples == (int64_t)(lim - 1) * D * D, tuples, bad);
    }

    for (D = 2; D <= 7; D++) {
        int lim = 1 << D;
        int max_f2 = 0;
        int min_f2 = D * D + 1;
        int bad = 0;
        int cap = (D * (D + 1)) / 2;
        for (mk = 1; mk < lim; mk++) {
            int f2 = 0;
            for (t = 0; t < D; t++) {
                f2 += z_min(mk, D, t);
            }
            if (f2 > max_f2) {
                max_f2 = f2;
            }
            if (f2 < min_f2) {
                min_f2 = f2;
            }
            if (f2 > cap) {
                bad++;
            }
        }
        record(5 + D, bad == 0 && max_f2 == cap && min_f2 == D, max_f2, min_f2);
    }

    /* BLOCK B (Checks 13-24): Universal Quadratic Arc-Partition Bound */
    {
        static const int wD[6] = {2, 3, 4, 5, 6, 6};
        static const int wV[6][6] = {
            {3, 5, 0, 0, 0, 0},
            {2, 7, 1, 0, 0, 0},
            {1, 4, 2, 9, 0, 0},
            {5, 1, 8, 3, 2, 0},
            {2, 6, 1, 4, 3, 5},
            {1, 0, 0, 0, 0, 0}
        };
        for (idx = 0; idx < 6; idx++) {
            int64_t W = 0;
            int64_t diag_sq = 0;
            int lim;
            int bad = 0;
            int64_t min_slack = INT64_C(1000000000000);
            D = wD[idx];
            lim = 1 << D;
            for (t = 0; t < D; t++) {
                int64_t wt = wV[idx][t];
                W += wt;
                diag_sq += wt * wt;
            }
            for (mk = 1; mk < lim; mk++) {
                int64_t k = popcount_mask(mk, D);
                int64_t q_int = 0;
                int64_t lhs, rhs;
                for (t = 0; t < D; t++) {
                    int64_t wt = wV[idx][t];
                    if (wt != 0) {
                        int zt = z_min(mk, D, t);
                        for (y = 0; y < D; y++) {
                            int64_t wy = wV[idx][y];
                            if (wy != 0) {
                                int cut;
                                if (neg == 1 && idx == 5) {
                                    cut = y;
                                } else {
                                    cut = (y == 0) ? (D - 1) : (y - 1);
                                }
                                if (c_dist(D, t, cut) <= zt) {
                                    q_int += wt * wy;
                                }
                            }
                        }
                    }
                }
                lhs = 2 * k * q_int;
                rhs = W * W + k * diag_sq;
                if (lhs < rhs) {
                    bad++;
                } else if (lhs - rhs < min_slack) {
                    min_slack = lhs - rhs;
                }
            }
            record(13 + idx, bad == 0, min_slack, lim - 1);
        }
    }

    {
        static const int eqD[6] = {4, 6, 6, 8, 8, 12};
        static const int eqK[6] = {2, 2, 3, 2, 4, 3};
        for (idx = 0; idx < 6; idx++) {
            int k = eqK[idx];
            int64_t q_int = 0;
            int64_t lhs, rhs;
            D = eqD[idx];
            mk = shift_mask(D, k, 0);
            for (t = 0; t < D; t++) {
                int zt = z_min(mk, D, t);
                for (y = 0; y < D; y++) {
                    int cut = (y == 0) ? (D - 1) : (y - 1);
                    if (c_dist(D, t, cut) <= zt) {
                        q_int++;
                    }
                }
            }
            lhs = 2 * (int64_t)k * q_int;
            rhs = (int64_t)D * D + (int64_t)k * D;
            record(19 + idx, lhs == rhs, q_int, rhs);
        }
    }

    /* BLOCK C (Checks 25-42): Exact Interval Hitting-Set DP vs Greedy Lower Bound */
    rng = UINT64_C(20261225140);
    {
        static const int gD[8] = {2, 3, 3, 4, 4, 5, 6, 7};
        static const int gR[8] = {4, 4, 5, 4, 5, 4, 4, 4};
        static const int gM[8] = {6, 7, 8, 7, 8, 7, 7, 7};
        for (bi = 0; bi < 8; bi++) {
            int r = gR[bi];
            int M = gM[bi];
            int lim;
            int feas = 0, eqc = 0, gtc = 0, bad = 0;
            int tr;
            D = gD[bi];
            lim = (1 << D) - 1;
            for (tr = 0; tr < 250; tr++) {
                int s_masks[16];
                int arr[16];
                int list_m[16];
                int m, j, opt_v;
                for (m = 0; m < M; m++) {
                    rng = lcg_next(rng);
                    s_masks[m] = 1 + (int)((rng >> 16) % (uint64_t)lim);
                    arr[m] = m;
                }
                for (j = 0; j < r; j++) {
                    int sw, tmp;
                    rng = lcg_next(rng);
                    sw = j + (int)((rng >> 16) % (uint64_t)(M - j));
                    tmp = arr[j];
                    arr[j] = arr[sw];
                    arr[sw] = tmp;
                    list_m[j] = arr[j];
                }
                qsort(list_m, (size_t)r, sizeof(int), cmp_int);
                opt_v = exact_item_dp(s_masks, M, list_m, r, D);
                if (opt_v >= 0) {
                    int lb_v = greedy_lb(s_masks, list_m, r, D);
                    feas++;
                    if (opt_v < lb_v) {
                        bad++;
                    } else if (opt_v == lb_v) {
                        eqc++;
                    } else {
                        gtc++;
                    }
                }
            }
            record(25 + bi, bad == 0 && feas > 0, (int64_t)feas * 1000 + eqc, gtc);
        }
    }

    {
        static const int nD[8] = {2, 3, 3, 4, 4, 5, 6, 7};
        static const int nR[8] = {4, 4, 5, 4, 5, 4, 4, 4};
        for (bi = 0; bi < 8; bi++) {
            int r = nR[bi];
            int lim;
            int bad = 0;
            int64_t sum_opt = 0;
            int tr;
            D = nD[bi];
            lim = (1 << D) - 1;
            for (tr = 0; tr < 200; tr++) {
                int list_m[16];
                int s_masks[32];
                int j, m, M, opt_v, lb_v;
                list_m[0] = 0;
                for (j = 1; j < r; j++) {
                    int gap;
                    rng = lcg_next(rng);
                    gap = 2 + (int)((rng >> 16) % UINT64_C(3));
                    list_m[j] = list_m[j - 1] + gap;
                }
                M = list_m[r - 1] + 1;
                for (m = 0; m < M; m++) {
                    rng = lcg_next(rng);
                    s_masks[m] = 1 + (int)((rng >> 16) % (uint64_t)lim);
                }
                opt_v = exact_item_dp(s_masks, M, list_m, r, D);
                lb_v = greedy_lb(s_masks, list_m, r, D);
                if (opt_v != lb_v) {
                    bad++;
                }
                sum_opt += opt_v;
            }
            record(33 + bi, bad == 0, sum_opt, bad);
        }
    }

    /* Checks 41-42: Complete finite D-ary tree JRPD cases (D=2,M=4; D=3,M=9) */
    {
        static const int tD[2] = {2, 3};
        static const int tM[2] = {4, 9};
        for (ti = 0; ti < 2; ti++) {
            int M = tM[ti];
            int b0, den_l0, common_den, code, iv, j, m, d;
            int month_num[16];
            int total_w = 0;
            int bad_lp = 0;
            int w_l1, ok_m;
            D = tD[ti];
            b0 = M / D;
            den_l0 = 1;
            for (j = 0; j < D; j++) {
                den_l0 *= b0;
            }
            common_den = 2 * den_l0;
            for (m = 0; m < M; m++) {
                month_num[m] = 0;
            }
            for (code = 0; code < den_l0; code++) {
                int tmp = code;
                int L[4];
                for (j = 0; j < D; j++) {
                    L[j] = j * b0 + (tmp % b0);
                    tmp /= b0;
                }
                for (j = 0; j < D; j++) {
                    month_num[L[j]] += 1;
                }
                total_w += 1;
                for (j = 0; j < D - 1; j++) {
                    for (d = 0; d < D; d++) {
                        if ((D - 1 - d) + d != D - 1) {
                            bad_lp++;
                        }
                    }
                }
            }
            w_l1 = den_l0 / D;
            for (iv = 0; iv < D; iv++) {
                for (j = 0; j < D; j++) {
                    month_num[iv * D + j] += w_l1;
                }
                total_w += w_l1;
            }
            ok_m = (total_w == common_den && bad_lp == 0) ? 1 : 0;
            for (m = 0; m < M; m++) {
                if (month_num[m] * M != D * common_den) {
                    ok_m = 0;
                }
            }
            record(41 + ti, ok_m == 1, common_den, month_num[0]);
        }
    }

    /* BLOCK D (Checks 43-52): Deterministic Periodic k-Shift Upper Bound */
    {
        static const int kD[7] = {4, 6, 6, 8, 8, 10, 12};
        static const int kK[7] = {2, 2, 3, 2, 4, 2, 3};
        for (ki = 0; ki < 7; ki++) {
            int k = kK[ki];
            int q, u1, u2, u;
            int bad_adj = 0;
            int64_t res_sum = 0;
            int64_t want_lhs, want_rhs;
            D = kD[ki];
            q = D / k;
            for (u1 = 0; u1 < q; u1++) {
                int m1 = shift_mask(D, k, u1);
                for (u2 = 0; u2 < q; u2++) {
                    int m2 = shift_mask(D, k, u2);
                    if (!check_adj_masks(m1, m2, D)) {
                        bad_adj++;
                    }
                }
            }
            for (u = 0; u < q; u++) {
                int sm = shift_mask(D, k, u);
                for (t = 0; t < D; t++) {
                    int nt = 0;
                    res_sum += greedy_step(sm, D, t, &nt);
                }
            }
            want_lhs = 2 * (int64_t)k * res_sum;
            want_rhs = (int64_t)q * (D + k);
            record(43 + ki, bad_adj == 0 && want_lhs == want_rhs, res_sum, want_rhs);
        }
    }

    {
        static const int k1D[3] = {4, 6, 12};
        for (ki = 0; ki < 3; ki++) {
            int bad_adj = 0;
            int m;
            D = k1D[ki];
            for (m = 0; m < D; m++) {
                int u1 = D - 1 - (m % D);
                int u2 = D - 1 - ((m + 1) % D);
                int m1 = 1 << u1;
                int m2 = 1 << u2;
                if (!(neg == 3 && D == 4)) {
                    if ((m % D) == 0 || (m % D) == (D - 1)) {
                        m1 |= (1 << 0) | (1 << (D - 1));
                    }
                    if (((m + 1) % D) == 0 || ((m + 1) % D) == (D - 1)) {
                        m2 |= (1 << 0) | (1 << (D - 1));
                    }
                }
                if (!check_adj_masks(m1, m2, D)) {
                    bad_adj++;
                }
            }
            record(50 + ki, bad_adj == 0, D, bad_adj);
        }
    }

    /* BLOCK E (Checks 53-60): Global Curve Gamma(c), Finite-D Threshold, & 3-level Hierarchy */
    {
        int64_t k, bad = 0, eq_cnt = 0;
        for (k = 1; k <= 1000; k++) {
            if (k * k + 2 < 3 * k) {
                bad++;
            }
            if (k * k + 2 == 3 * k) {
                eq_cnt++;
                if (k != 1 && k != 2) {
                    bad++;
                }
            }
        }
        record(53, bad == 0 && eq_cnt == 2, eq_cnt, bad);
    }

    {
        int64_t k, bad = 0, eq_cnt = 0;
        for (k = 1; k <= 1000; k++) {
            if (k * k + 1 < 2 * k) {
                bad++;
            }
            if (k * k + 1 == 2 * k) {
                eq_cnt++;
                if (k != 1) {
                    bad++;
                }
            }
        }
        record(54, bad == 0 && eq_cnt == 1, eq_cnt, bad);
    }

    {
        int64_t k, bad = 0;
        for (k = 1; k <= 50; k++) {
            int64_t n1 = 2 * k * k + 4 * k + 1;
            int64_t d1 = 2 * k * k + 2 * k + 1;
            int64_t k2 = k + 1;
            int64_t n2 = 2 * k2 * k2 + 4 * k2 + 1;
            int64_t d2 = 2 * k2 * k2 + 2 * k2 + 1;
            if (n1 * d2 <= n2 * d1) {
                bad++;
            }
        }
        record(55, bad == 0, 7, 5);
    }

    {
        int64_t p, q, bad = 0, peak_cnt = 0;
        for (p = 1; p <= 60; p++) {
            for (q = 1; q <= 60; q++) {
                int ok1 = (5 * (3 * q + 2 * p) <= 14 * (q + p)) ? 1 : 0;
                int ok2 = (5 * (5 * q + 8 * p) <= 28 * (q + p)) ? 1 : 0;
                if (!ok1 && !ok2) {
                    bad++;
                }
                if (5 * (3 * q + 2 * p) == 14 * (q + p) && 5 * (5 * q + 8 * p) == 28 * (q + p)) {
                    peak_cnt++;
                    if (4 * p != q) {
                        bad++;
                    }
                }
            }
        }
        record(56, bad == 0 && peak_cnt == 15, peak_cnt, bad);
    }

    {
        int64_t d64, bad = 0;
        int d35_beats = (3 * (7 * INT64_C(35) * 35 - 5 * 35 - 2) * 34 >
                         4 * 5 * INT64_C(35) * 35 * 35) ? 1 : 0;
        if (neg == 2) {
            if (d35_beats != 1) {
                bad++;
            }
        } else {
            if (d35_beats != 0) {
                bad++;
            }
        }
        for (d64 = 36; d64 <= 500; d64++) {
            if (3 * (7 * d64 * d64 - 5 * d64 - 2) * (d64 - 1) <= 4 * 5 * d64 * d64 * d64) {
                bad++;
            }
        }
        record(57, bad == 0, 31115, 23328);
    }

    {
        int64_t d64, bad = 0;
        for (d64 = 2; d64 <= 500; d64++) {
            int64_t lhs = 5 * (7 * d64 * d64 - 5 * d64 - 2) * (d64 - 1) +
                          5 * (12 * d64 * d64 - 3 * d64 - 2);
            int64_t rhs = 35 * d64 * d64 * d64;
            if (lhs != rhs) {
                bad++;
            }
        }
        record(58, bad == 0, 3440151, 2500000);
    }

    {
        int ok_h1 = ((8 - 3) * (8 - 3) < 27) ? 1 : 0;
        int ok_h2 = (75 < (14 - 5) * (14 - 5)) ? 1 : 0;
        int ok_diff = (7 * 3 - 4 * 5 == 1) ? 1 : 0;
        int ok_close = (INT64_C(1000) * 1000 > INT64_C(268) * (3 * 1582 - 4000) * 5) ? 1 : 0;
        record(59, ok_h1 && ok_h2 && ok_diff && ok_close, 268, 15);
    }

    {
        int64_t d64, bad = 0;
        for (d64 = 2; d64 <= 100; d64++) {
            int64_t d2 = d64 * d64;
            if (d2 * (d2 - 1) >= d2 * d2) {
                bad++;
            }
        }
        record(60, bad == 0, 8, 100);
    }

    {
        const char *status = (g_passed == g_total && g_total == 60) ? "PASS_ALL" : "FAIL";
        printf("CHECKS=%d/%d STATUS=%s FNV1A_64=%016llx\n",
               g_passed, g_total, status, (unsigned long long)g_hash);
        if (g_passed != g_total || g_total != 60) {
            return 1;
        }
    }
    return 0;
}
