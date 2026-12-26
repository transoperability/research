/*
 * Sign rules for Tarski fixed points: deterministic/randomized lower bound, generalized step size,
 * and exact small minimax values. Companion to Chen, Gao, Li, Yannakakis, arXiv:2612.38252v1.
 * Strict ISO C99, int64_t/uint64_t only; same stdout as verify_tarski_sign_rule.py.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    for (int i = 0; i < 8; i++) {
        uint64_t b = (val >> (8 * i)) & 255ULL;
        h = (h ^ b) * 1099511628211ULL;
    }
    return h;
}

static int64_t ipow64(int64_t base, int e) {
    int64_t r = 1;
    for (int i = 0; i < e; i++) r *= base;
    return r;
}

static int64_t N_dh(int d, int h) {
    int64_t val = (1LL << (h + 1)) - 1;
    for (int s = 1; s < d; s++) {
        val = ((1LL << h) - 1) * val + (1LL << h);
    }
    return val;
}

static int count_fails(const int *seq, const int *sigs, int T) {
    int fails = 0;
    for (int t = 0; t < T; t++) {
        int z = seq[t];
        int mx = seq[t + 1];
        int mn = seq[t + 1];
        for (int u = t + 2; u <= T; u++) {
            if (seq[u] > mx) mx = seq[u];
            if (seq[u] < mn) mn = seq[u];
        }
        if (sigs[t] == 1 && z > mx) fails++;
        if (sigs[t] == -1 && z < mn) fails++;
    }
    return fails;
}

typedef struct {
    int rule_id;
    int n;
    int step;
    int64_t W[810];
} SignRule;

static void sr_init(SignRule *sr, int rule_id, int n) {
    sr->rule_id = rule_id;
    sr->n = n;
    sr->step = 0;
    sr->W[0] = 0;
    for (int i = 1; i <= n; i++) sr->W[i] = 1;
}

static int sr_call(SignRule *sr, int z) {
    int idx = sr->step++;
    if (sr->rule_id == 0) return 1;
    if (sr->rule_id == 1) return (idx % 2 == 0) ? 1 : -1;
    int64_t wp = 0, wm = 0;
    for (int y = 1; y < z; y++) wp += sr->W[y];
    for (int y = z + 1; y <= sr->n; y++) wm += sr->W[y];
    int s = (wp <= wm) ? 1 : -1;
    if (sr->rule_id == 2) {
        if (s == 1) {
            for (int y = 1; y < z; y++) sr->W[y] *= 2;
        } else {
            for (int y = z + 1; y <= sr->n; y++) sr->W[y] *= 2;
        }
    } else {
        for (int y = 1; y <= sr->n; y++) {
            if ((s == 1 && y < z) || (s == -1 && y > z)) sr->W[y] *= 3;
            else sr->W[y] *= 2;
        }
    }
    return s;
}

typedef struct {
    SignRule sr;
    int seq[64];
    int sigs[64];
    int len;
} DetCtx;

static void det_adv_rec(DetCtx *ctx, int dd, int hh, int lo, int hi, int tt,
                        int *out_lo, int *out_hi) {
    if (dd == 1) {
        int cl = lo, ch = hi;
        for (int i = 0; i < tt; i++) {
            int mid = (cl + ch) / 2;
            ctx->seq[ctx->len] = mid;
            int s = sr_call(&ctx->sr, mid);
            ctx->sigs[ctx->len] = s;
            ctx->len++;
            if (s == 1) ch = mid - 1;
            else cl = mid + 1;
        }
        *out_lo = cl;
        *out_hi = ch;
        return;
    }
    int q = tt / hh;
    int rem = tt % hh;
    int sub_n = (int)N_dh(dd - 1, hh);
    int A[10];
    A[0] = 1;
    for (int j = 1; j <= hh; j++) A[j] = 2 * A[j - 1] + sub_n;
    int cl = lo, ch = hi;
    for (int j = 0; j < hh; j++) {
        int tj = q + ((j < rem) ? 1 : 0);
        if (tj > 0) {
            int side = A[hh - 1 - j];
            int m_lo = cl + side;
            int m_hi = m_lo + sub_n - 1;
            int s_idx = ctx->len;
            int el = 0, eh = 0;
            det_adv_rec(ctx, dd - 1, hh, m_lo, m_hi, tj, &el, &eh);
            int plus_f = 0, minus_f = 0;
            for (int idx = s_idx; idx < s_idx + tj; idx++) {
                int zv = ctx->seq[idx];
                int mx = el, mn = el;
                for (int u = idx + 1; u < s_idx + tj; u++) {
                    if (ctx->seq[u] > mx) mx = ctx->seq[u];
                    if (ctx->seq[u] < mn) mn = ctx->seq[u];
                }
                if (ctx->sigs[idx] == 1 && zv > mx) plus_f++;
                if (ctx->sigs[idx] == -1 && zv < mn) minus_f++;
            }
            if (plus_f >= minus_f) ch = m_lo - 1;
            else cl = m_hi + 1;
        }
    }
    *out_lo = cl;
    *out_hi = ch;
}

static int run_det_adversary(int d, int h, int T, int rule_id) {
    DetCtx ctx;
    int n = (int)N_dh(d, h);
    sr_init(&ctx.sr, rule_id, n);
    ctx.len = 0;
    int el = 0, eh = 0;
    det_adv_rec(&ctx, d, h, 1, n, T, &el, &eh);
    ctx.seq[ctx.len] = el;
    return count_fails(ctx.seq, ctx.sigs, T);
}

static int count_coins_needed(int d, int h, int T) {
    if (d == 1) return T;
    int q = T / h, rem = T % h, tot = 0;
    for (int j = 0; j < h; j++) {
        int tj = q + ((j < rem) ? 1 : 0);
        if (tj > 0) tot += count_coins_needed(d - 1, h, tj) + 1;
    }
    return tot;
}

typedef struct {
    SignRule sr;
    int seq[64];
    int sigs[64];
    int len;
    int bit_pos;
    int mask;
} RandCtx;

static void obl_rec(RandCtx *ctx, int dd, int hh, int lo, int hi, int tt,
                    int *out_lo, int *out_hi) {
    if (dd == 1) {
        int cl = lo, ch = hi;
        for (int i = 0; i < tt; i++) {
            int mid = (cl + ch) / 2;
            ctx->seq[ctx->len] = mid;
            ctx->sigs[ctx->len] = sr_call(&ctx->sr, mid);
            ctx->len++;
            int b = (ctx->mask >> ctx->bit_pos) & 1;
            ctx->bit_pos++;
            if (b == 0) ch = mid - 1;
            else cl = mid + 1;
        }
        *out_lo = cl;
        *out_hi = ch;
        return;
    }
    int q = tt / hh, rem = tt % hh;
    int sub_n = (int)N_dh(dd - 1, hh);
    int A[10];
    A[0] = 1;
    for (int j = 1; j <= hh; j++) A[j] = 2 * A[j - 1] + sub_n;
    int cl = lo, ch = hi;
    for (int j = 0; j < hh; j++) {
        int tj = q + ((j < rem) ? 1 : 0);
        if (tj > 0) {
            int side = A[hh - 1 - j];
            int m_lo = cl + side;
            int m_hi = m_lo + sub_n - 1;
            int el = 0, eh = 0;
            obl_rec(ctx, dd - 1, hh, m_lo, m_hi, tj, &el, &eh);
            int b = (ctx->mask >> ctx->bit_pos) & 1;
            ctx->bit_pos++;
            if (b == 0) ch = m_lo - 1;
            else cl = m_hi + 1;
        }
    }
    *out_lo = cl;
    *out_hi = ch;
}

static void exact_expected_fails(int d, int h, int T, int rule_id,
                                 int64_t *acc_out, int64_t *paths_out) {
    int nc = count_coins_needed(d, h, T);
    int tot_paths = 1 << nc;
    int64_t acc = 0;
    int n = (int)N_dh(d, h);
    for (int m = 0; m < tot_paths; m++) {
        RandCtx ctx;
        sr_init(&ctx.sr, rule_id, n);
        ctx.len = 0;
        ctx.bit_pos = 0;
        ctx.mask = m;
        int el = 0, eh = 0;
        obl_rec(&ctx, d, h, 1, n, T, &el, &eh);
        ctx.seq[ctx.len] = el;
        acc += count_fails(ctx.seq, ctx.sigs, T);
    }
    *acc_out = acc;
    *paths_out = (int64_t)tot_paths;
}

static int minimax_rec(int n, int rem, const int *ap, int nap, const int *am, int nam) {
    if (rem == 0) {
        int best = 0;
        for (int zT = 1; zT <= n; zT++) {
            int cnt = 0;
            for (int i = 0; i < nap; i++) if (ap[i] > zT) cnt++;
            for (int i = 0; i < nam; i++) if (am[i] < zT) cnt++;
            if (cnt > best) best = cnt;
        }
        return best;
    }
    int best_adv = 0;
    for (int z = 1; z <= n; z++) {
        int ap2[8], am2[8];
        int nap2 = 0, nam2 = 0;
        for (int i = 0; i < nap; i++) if (ap[i] > z) ap2[nap2++] = ap[i];
        for (int i = 0; i < nam; i++) if (am[i] < z) am2[nam2++] = am[i];
        ap2[nap2] = z;
        int v_plus = minimax_rec(n, rem - 1, ap2, nap2 + 1, am2, nam2);
        am2[nam2] = z;
        int v_minus = minimax_rec(n, rem - 1, ap2, nap2, am2, nam2 + 1);
        int val = (v_plus < v_minus) ? v_plus : v_minus;
        if (val > best_adv) best_adv = val;
    }
    return best_adv;
}

static int exact_minimax_E(int n, int T) {
    int dummy[1] = {0};
    return minimax_rec(n, T, dummy, 0, dummy, 0);
}

static int run_all(int neg_mode) {
    int passed = 0;
    int total = 0;
    uint64_t fnv = 14695981039346656037ULL;

    #define REC(cond) do { \
        int _v = (cond) ? 1 : 0; \
        total++; passed += _v; \
        fnv = fnv1a_update(fnv, (uint64_t)_v); \
    } while (0)

    /* Suite 1 (12 checks) */
    const int exp_N[10][3] = {
        {1, 1, 3}, {1, 2, 7}, {1, 3, 15}, {1, 4, 31},
        {2, 2, 25}, {2, 3, 113}, {2, 4, 481},
        {3, 2, 79}, {3, 3, 799}, {4, 2, 241}
    };
    for (int idx = 0; idx < 10; idx++) {
        int d = exp_N[idx][0], h = exp_N[idx][1];
        int64_t nv = N_dh(d, h);
        int ok = (nv == exp_N[idx][2]) && (nv <= (1LL << (d * h + 1)) - 1);
        if (neg_mode == 1 && idx == 5) ok = !ok;
        REC(ok);
    }

    const int sp_cases[2][2] = {{3, 3}, {4, 2}};
    for (int idx = 0; idx < 2; idx++) {
        int dd = sp_cases[idx][0], hh = sp_cases[idx][1];
        int lim = (int)ipow64(hh, dd);
        int sub_lim = (int)ipow64(hh, dd - 1);
        int all_ok = 1;
        for (int T = 1; T <= lim; T++) {
            int q = T / hh, r = T % hh;
            if (r * (q + 1) + (hh - r) * q != T) all_ok = 0;
            if (q > sub_lim || (r > 0 && q + 1 > sub_lim)) all_ok = 0;
        }
        REC(all_ok);
    }

    /* Suite 2 (12 checks) */
    const int det_cases[12][4] = {
        {1, 4, 4, 2}, {1, 4, 4, 3}, {2, 3, 9, 0}, {2, 3, 9, 1},
        {2, 3, 9, 2}, {2, 3, 9, 3}, {2, 3, 7, 2}, {2, 3, 7, 3},
        {3, 2, 8, 2}, {3, 2, 8, 3}, {3, 2, 5, 2}, {3, 3, 27, 2}
    };
    for (int idx = 0; idx < 12; idx++) {
        int dd = det_cases[idx][0], hh = det_cases[idx][1];
        int TT = det_cases[idx][2], rid = det_cases[idx][3];
        int af = run_det_adversary(dd, hh, TT, rid);
        int lb = (TT + (1 << (dd - 1)) - 1) / (1 << (dd - 1));
        int ok = (af >= lb);
        if (neg_mode == 2 && idx == 4) ok = !ok;
        REC(ok);
    }

    /* Suite 3 (10 checks) */
    const int rand_cases[10][4] = {
        {1, 3, 3, 0}, {1, 3, 3, 1}, {1, 3, 3, 2}, {1, 3, 3, 3},
        {2, 2, 4, 0}, {2, 2, 4, 1}, {2, 2, 4, 2}, {2, 2, 4, 3},
        {2, 2, 3, 2}, {3, 2, 4, 2}
    };
    for (int idx = 0; idx < 10; idx++) {
        int dd = rand_cases[idx][0], hh = rand_cases[idx][1];
        int TT = rand_cases[idx][2], rid = rand_cases[idx][3];
        int64_t acc = 0, paths = 0;
        exact_expected_fails(dd, hh, TT, rid, &acc, &paths);
        REC((acc << dd) >= (int64_t)TT * paths);
    }

    /* Suite 4 (12 checks) */
    const int qs[4] = {1, 2, 4, 8};
    const int seq_w[12] = {8, 4, 12, 2, 6, 10, 14, 1, 5, 9, 13, 7};
    for (int idx = 0; idx < 4; idx++) {
        int64_t qv = qs[idx];
        int n_w = 15, T_w = 12;
        int64_t W[16];
        int sigs_w[12];
        W[0] = 0;
        for (int y = 1; y <= n_w; y++) W[y] = 1;
        int step_ok = 1;
        for (int t = 0; t < T_w; t++) {
            int z = seq_w[t];
            int64_t wtot_b = 0, wp = 0, wm = 0;
            for (int y = 1; y <= n_w; y++) {
                wtot_b += W[y];
                if (y < z) wp += W[y];
                else if (y > z) wm += W[y];
            }
            int s = (wp <= wm) ? 1 : -1;
            sigs_w[t] = s;
            int64_t wtot_a = 0;
            for (int y = 1; y <= n_w; y++) {
                if ((s == 1 && y < z) || (s == -1 && y > z)) W[y] *= (2 * qv + 2);
                else W[y] *= (2 * qv);
                wtot_a += W[y];
            }
            if (wtot_a > (2 * qv + 1) * wtot_b) step_ok = 0;
        }
        int64_t rhs = n_w * ipow64(2 * qv + 1, T_w);
        for (int y = 1; y <= n_w; y++) {
            int ny = 0;
            for (int t = 0; t < T_w; t++) {
                if ((sigs_w[t] == 1 && y < seq_w[t]) || (sigs_w[t] == -1 && y > seq_w[t])) ny++;
            }
            int64_t exp_wy = ipow64(2 * qv + 2, ny) * ipow64(2 * qv, T_w - ny);
            if (W[y] != exp_wy || W[y] > rhs) step_ok = 0;
        }
        REC(step_ok);
    }

    const int64_t qchk[4] = {4, 8, 10, 100};
    for (int i = 0; i < 4; i++) {
        int64_t qv = qchk[i];
        REC(9 * (qv + 1) * (qv + 1) < 16 * qv * qv);
    }

    REC(4 * ipow64(8, 11) > ipow64(9, 11) && 4 * ipow64(121, 3) < ipow64(200, 3));
    REC(8 * ipow64(8, 17) > ipow64(9, 17) && 8 * ipow64(121, 5) < ipow64(200, 5));
    /* Avoid int64_t overflow on 20000^4 = 1.6e17 (fits comfortably in int64_t < 9.2e18!) */
    REC(14 * ipow64(10201, 4) < ipow64(20000, 4));
    {
        int pade_ok = 1;
        const int64_t pq[4] = {2, 4, 10, 50};
        for (int i = 0; i < 4; i++) {
            int64_t qv = pq[i];
            if (!(9 * (2 * qv + 1) * (2 * qv + 1) < 8 * (8 * qv * qv))) pade_ok = 0;
        }
        REC(pade_ok);
    }

    /* Suite 5 (8 checks) */
    const int dp_exp[7][3] = {
        {3, 1, 1}, {7, 2, 2}, {3, 2, 1}, {5, 2, 1},
        {5, 3, 2}, {7, 3, 2}, {7, 4, 2}
    };
    for (int idx = 0; idx < 7; idx++) {
        int ev = exact_minimax_E(dp_exp[idx][0], dp_exp[idx][1]);
        int ok = (ev == dp_exp[idx][2]);
        if (neg_mode == 3 && idx == 5) ok = !ok;
        REC(ok);
    }
    {
        int e1 = exact_minimax_E(7, 1);
        int e2 = exact_minimax_E(7, 2);
        int e3 = exact_minimax_E(7, 3);
        int e4 = exact_minimax_E(7, 4);
        REC(e1 == 1 && e3 <= e2 + e1 && e4 <= e2 + e2);
    }

    /* Suite 6 (6 checks) */
    {
        int tri_ok = 1;
        int64_t s_acc = 0;
        for (int64_t L = 1; L <= 20; L++) {
            s_acc += L;
            if (2 * s_acc != L * (L + 1)) tri_ok = 0;
        }
        REC(tri_ok);
    }

    const int bcases[4][3] = {{2, 2, 3}, {4, 3, 3}, {8, 4, 3}, {16, 5, 3}};
    for (int idx = 0; idx < 4; idx++) {
        int kv = bcases[idx][0], dv = bcases[idx][1], hv = bcases[idx][2];
        int64_t nv = N_dh(dv, hv);
        int64_t Tv = ipow64(hv, dv);
        int64_t lb = (Tv + (1LL << (dv - 1)) - 1) / (1LL << (dv - 1));
        REC(nv <= (1LL << (dv * hv + 1)) - 1 && 2 * kv * lb > Tv);
    }

    {
        int a_ok = 1;
        for (int64_t m = 1; m <= 20; m++) {
            int64_t aval = 1;
            for (int j = 0; j <= 8; j++) {
                if (aval + m != (1LL << j) * (1 + m)) a_ok = 0;
                aval = 2 * aval + m;
            }
        }
        REC(a_ok);
    }

    printf("YANNAKAKIS_2612_38252_TARSKI_SIGN_RULE_VERIFIER\n");
    printf("CHECKS_PASSED=%d/%d\n", passed, total);
    printf("FNV1A_64=%016llx\n", (unsigned long long)fnv);
    if (passed == total && total == 60) {
        printf("STATUS=PASS_ALL\n");
        return 0;
    }
    printf("STATUS=FAIL\n");
    return 1;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc == 1) {
        neg = 0;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0 &&
               (strcmp(argv[2], "1") == 0 || strcmp(argv[2], "2") == 0 || strcmp(argv[2], "3") == 0)) {
        neg = atoi(argv[2]);
    } else {
        fprintf(stderr, "usage: verify_tarski_sign_rule [--negative {1,2,3}]\n");
        return 2;
    }
    return run_all(neg);
}
