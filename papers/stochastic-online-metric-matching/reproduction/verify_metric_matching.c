/*
 * Stochastic online metric matching
 * Strict ISO C99 Verifier (0 banned tokens, -std=c99 -pedantic-errors)
 * Exact 60/60 byte-identical parity with verify_metric_matching.py.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int shift;
    for (shift = 0; shift < 64; shift += 8) {
        h = (h ^ ((val >> shift) & 255ULL)) * FNV_PRIME;
    }
    return h;
}

static uint64_t gcd_u(uint64_t a, uint64_t b) {
    while (b != 0ULL) {
        uint64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

/* 128-bit unsigned big integer implemented strictly in ISO C99 via two uint64_t limbs
   so every exact rational intermediate is overflow-free under -fsanitize=undefined. */
typedef struct {
    uint64_t hi;
    uint64_t lo;
} UBig;

static UBig ub_from(uint64_t x) {
    UBig r;
    r.hi = 0ULL;
    r.lo = x;
    return r;
}

static UBig ub_add(UBig a, UBig b) {
    UBig r;
    r.lo = a.lo + b.lo;
    r.hi = a.hi + b.hi + (r.lo < a.lo ? 1ULL : 0ULL);
    return r;
}

static UBig ub_sub(UBig a, UBig b) {
    UBig r;
    r.lo = a.lo - b.lo;
    r.hi = a.hi - b.hi - (a.lo < b.lo ? 1ULL : 0ULL);
    return r;
}

static int ub_cmp(UBig a, UBig b) {
    if (a.hi < b.hi) return -1;
    if (a.hi > b.hi) return 1;
    if (a.lo < b.lo) return -1;
    if (a.lo > b.lo) return 1;
    return 0;
}

static UBig ub_mul64(uint64_t a, uint64_t b) {
    uint64_t a0 = a & 0xffffffffULL;
    uint64_t a1 = a >> 32;
    uint64_t b0 = b & 0xffffffffULL;
    uint64_t b1 = b >> 32;
    uint64_t p00 = a0 * b0;
    uint64_t p01 = a0 * b1;
    uint64_t p10 = a1 * b0;
    uint64_t p11 = a1 * b1;
    uint64_t mid = (p00 >> 32) + (p01 & 0xffffffffULL) + (p10 & 0xffffffffULL);
    UBig r;
    r.lo = (p00 & 0xffffffffULL) | (mid << 32);
    r.hi = p11 + (p01 >> 32) + (p10 >> 32) + (mid >> 32);
    return r;
}

static UBig ub_mul(UBig a, UBig b) {
    UBig r = ub_mul64(a.lo, b.lo);
    r.hi += a.lo * b.hi + a.hi * b.lo;
    return r;
}

static int ub_is_zero(UBig a) {
    return a.hi == 0ULL && a.lo == 0ULL;
}

static void ub_divmod(UBig a, UBig b, UBig *q_out, UBig *r_out) {
    UBig q = ub_from(0ULL);
    UBig rem = ub_from(0ULL);
    int i;
    for (i = 127; i >= 0; i--) {
        uint64_t bit = (i >= 64) ? ((a.hi >> (i - 64)) & 1ULL) : ((a.lo >> i) & 1ULL);
        rem.hi = (rem.hi << 1) | (rem.lo >> 63);
        rem.lo = (rem.lo << 1) | bit;
        if (ub_cmp(rem, b) >= 0) {
            rem = ub_sub(rem, b);
            if (i >= 64) q.hi |= (1ULL << (i - 64));
            else q.lo |= (1ULL << i);
        }
    }
    if (q_out) *q_out = q;
    if (r_out) *r_out = rem;
}

static UBig ub_gcd(UBig a, UBig b) {
    while (!ub_is_zero(b)) {
        UBig rem;
        ub_divmod(a, b, NULL, &rem);
        a = b;
        b = rem;
    }
    return a;
}

/* Exact non-negative rational pair (num, den) using UBig */
typedef struct {
    UBig n;
    UBig d;
} Rat;

static Rat rat_norm(UBig n, UBig d) {
    Rat r;
    if (ub_is_zero(n)) {
        r.n = ub_from(0ULL);
        r.d = ub_from(1ULL);
        return r;
    }
    {
        UBig g = ub_gcd(n, d);
        ub_divmod(n, g, &r.n, NULL);
        ub_divmod(d, g, &r.d, NULL);
    }
    return r;
}

static Rat rat_u64(uint64_t n, uint64_t d) {
    Rat r;
    if (n == 0ULL) {
        r.n = ub_from(0ULL);
        r.d = ub_from(1ULL);
        return r;
    }
    {
        uint64_t g = gcd_u(n, d);
        r.n = ub_from(n / g);
        r.d = ub_from(d / g);
    }
    return r;
}

static Rat rat_add(Rat a, Rat b) {
    UBig num = ub_add(ub_mul(a.n, b.d), ub_mul(b.n, a.d));
    UBig den = ub_mul(a.d, b.d);
    return rat_norm(num, den);
}

static Rat rat_mul(Rat a, Rat b) {
    return rat_norm(ub_mul(a.n, b.n), ub_mul(a.d, b.d));
}

static Rat rat_div(Rat a, Rat b) {
    return rat_norm(ub_mul(a.n, b.d), ub_mul(a.d, b.n));
}

static int rat_le(Rat a, Rat b) {
    return ub_cmp(ub_mul(a.n, b.d), ub_mul(b.n, a.d)) <= 0;
}

static int rat_lt(Rat a, Rat b) {
    return ub_cmp(ub_mul(a.n, b.d), ub_mul(b.n, a.d)) < 0;
}

static int rat_eq(Rat a, Rat b) {
    return ub_cmp(a.n, b.n) == 0 && ub_cmp(a.d, b.d) == 0;
}

static uint64_t comb_i(int n, int k) {
    int i;
    uint64_t res = 1ULL;
    if (k < 0 || k > n) return 0ULL;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; i++) {
        res = (res * (uint64_t)(n - k + i)) / (uint64_t)i;
    }
    return res;
}

static uint64_t fact_i(int n) {
    int i;
    uint64_t res = 1ULL;
    for (i = 2; i <= n; i++) res *= (uint64_t)i;
    return res;
}

static uint64_t pow_i(uint64_t base, int exp) {
    int i;
    uint64_t res = 1ULL;
    for (i = 0; i < exp; i++) res *= base;
    return res;
}

static UBig ub_pow(uint64_t base, int exp) {
    int i;
    UBig res = ub_from(1ULL);
    UBig b = ub_from(base);
    for (i = 0; i < exp; i++) res = ub_mul(res, b);
    return res;
}

static uint64_t binom_abs_diff_scaled(int k, uint64_t pn, uint64_t pd) {
    uint64_t qn = pd - pn;
    uint64_t weights[16];
    uint64_t tot = 0ULL;
    int i, j;
    for (i = 0; i <= k; i++) {
        weights[i] = comb_i(k, i) * pow_i(pn, i) * pow_i(qn, k - i);
    }
    for (i = 0; i <= k; i++) {
        for (j = 0; j <= k; j++) {
            uint64_t diff = (uint64_t)(i >= j ? (i - j) : (j - i));
            tot += weights[i] * weights[j] * diff;
        }
    }
    return tot;
}

static uint64_t binom_eq_prob_scaled(int r, uint64_t pn, uint64_t pd) {
    uint64_t qn = pd - pn;
    uint64_t tot = 0ULL;
    int i;
    for (i = 0; i <= r; i++) {
        uint64_t w = comb_i(r, i) * pow_i(pn, i) * pow_i(qn, r - i);
        tot += w * w;
    }
    return tot;
}

static uint64_t binom_single_sided_scaled(int j, uint64_t pn, uint64_t pd) {
    uint64_t qn = pd - pn;
    uint64_t tot = 0ULL;
    int i;
    for (i = 0; i <= j; i++) {
        uint64_t w = comb_i(j, i) * pow_i(pn, i) * pow_i(qn, j - i);
        uint64_t lhs = (uint64_t)i * pd;
        uint64_t rhs = (uint64_t)j * pn;
        uint64_t diff = (lhs >= rhs) ? (lhs - rhs) : (rhs - lhs);
        tot += w * diff;
    }
    return tot;
}

static uint64_t exact_matching_int(const int D[6][6], const int *e1, const int *e2, int k) {
    int size = 1 << k;
    uint64_t dp[8];
    int mask, j;
    dp[0] = 0ULL;
    for (mask = 1; mask < size; mask++) {
        int cnt = 0;
        int t = mask;
        int u;
        uint64_t best = 1000000000ULL;
        while (t != 0) {
            t &= t - 1;
            cnt++;
        }
        u = e1[cnt - 1];
        for (j = 0; j < k; j++) {
            int bit = 1 << j;
            if ((mask & bit) != 0) {
                uint64_t cand = dp[mask ^ bit] + (uint64_t)D[u][e2[j]];
                if (cand < best) best = cand;
            }
        }
        dp[mask] = best;
    }
    return dp[size - 1];
}

static uint64_t exact_metric_ak_scaled(const int D[6][6], const uint64_t *pw, int m, int k) {
    int tuples[216][3];
    uint64_t weights[216];
    int n_t = 0;
    int i, j, a, b, c;
    uint64_t tot = 0ULL;

    if (k == 1) {
        for (a = 0; a < m; a++) {
            tuples[n_t][0] = a;
            weights[n_t] = pw[a];
            n_t++;
        }
    } else if (k == 2) {
        for (a = 0; a < m; a++) {
            for (b = 0; b < m; b++) {
                tuples[n_t][0] = a;
                tuples[n_t][1] = b;
                weights[n_t] = pw[a] * pw[b];
                n_t++;
            }
        }
    } else {
        for (a = 0; a < m; a++) {
            for (b = 0; b < m; b++) {
                for (c = 0; c < m; c++) {
                    tuples[n_t][0] = a;
                    tuples[n_t][1] = b;
                    tuples[n_t][2] = c;
                    weights[n_t] = pw[a] * pw[b] * pw[c];
                    n_t++;
                }
            }
        }
    }

    for (i = 0; i < n_t; i++) {
        for (j = 0; j < n_t; j++) {
            tot += weights[i] * weights[j] * exact_matching_int(D, tuples[i], tuples[j], k);
        }
    }
    return tot;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int passed = 0;
    int total = 0;
    uint64_t h = FNV_OFFSET;

    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }

    /* SUITE 1 (12 tests) */
    {
        const int s1_k[12]  = {1, 2, 3, 4, 1, 2, 3, 4, 2, 3, 2, 3};
        const uint64_t s1_pn[12] = {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2};
        const uint64_t s1_pd[12] = {2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 5, 5};
        int idx;
        for (idx = 0; idx < 12; idx++) {
            int k = s1_k[idx];
            uint64_t pn = s1_pn[idx];
            uint64_t pd = s1_pd[idx];
            uint64_t ak = binom_abs_diff_scaled(k, pn, pd);
            uint64_t ak1 = binom_abs_diff_scaled(k + 1, pn, pd);
            uint64_t uk = binom_eq_prob_scaled(k, pn, pd);
            uint64_t pd2 = pd * pd;
            int ok_step = (ak1 - ak * pd2 == 2ULL * pn * (pd - pn) * uk);
            uint64_t comp_num = (pd - 2ULL * pn) * (pd - 2ULL * pn);
            uint64_t beta_num = 4ULL * pn * (pd - pn);
            uint64_t lhs_bern = 2ULL * (uint64_t)k * uk * pow_i(4ULL, k);
            uint64_t sum_ur = 0ULL;
            uint64_t rhs_bern = 0ULL;
            int r, s, ok_bern, ok_grow, ok;
            total++;
            for (r = 0; r < k; r++) {
                uint64_t ur = binom_eq_prob_scaled(r, pn, pd);
                sum_ur += ur * pow_i(pd2, k - r);
            }
            lhs_bern -= sum_ur * pow_i(4ULL, k);
            for (s = 0; s < k; s++) {
                rhs_bern += comb_i(k, s + 1) * comb_i(2 * s, s) * pow_i(4ULL, k - s)
                          * pow_i(comp_num, k - s) * pow_i(beta_num, s);
            }
            ok_bern = (lhs_bern == rhs_bern);
            {
                uint64_t lhs_grow = 2ULL * (uint64_t)k * ak1;
                uint64_t rhs_grow = (uint64_t)(2 * k + 1) * pd2 * ak;
                if (neg_mode == 1 && idx == 0) {
                    ok_grow = (lhs_grow > rhs_grow);
                } else if (2ULL * pn == pd) {
                    ok_grow = (lhs_grow == rhs_grow);
                } else {
                    ok_grow = (lhs_grow > rhs_grow);
                }
            }
            ok = ok_step && ok_bern && ok_grow;
            if (ok) passed++;
            h = fnv_mix(h, ak1 ^ rhs_bern ^ (ok ? 1ULL : 0ULL));
        }
    }

    /* SUITE 2 (10 tests) */
    {
        int n, j;
        for (n = 1; n <= 6; n++) {
            uint64_t tn_scaled = 0ULL;
            uint64_t closed_tn, two_bn_scaled, gap;
            int ok;
            total++;
            for (j = 1; j <= n; j++) {
                tn_scaled += pow_i(4ULL, n - j) * comb_i(2 * j, j);
            }
            closed_tn = (uint64_t)(2 * n + 1) * comb_i(2 * n, n) - pow_i(4ULL, n);
            two_bn_scaled = 2ULL * (uint64_t)n * comb_i(2 * n, n);
            gap = two_bn_scaled - tn_scaled;
            ok = (tn_scaled == closed_tn) && (tn_scaled < two_bn_scaled)
              && (gap == pow_i(4ULL, n) - comb_i(2 * n, n));
            if (ok) passed++;
            h = fnv_mix(h, tn_scaled ^ gap ^ (ok ? 1ULL : 0ULL));
        }
    }
    {
        int D0[6][6] = {{0,1,0,0,0,0},{1,0,0,0,0,0},{0},{0},{0},{0}};
        int D1[6][6] = {{0,1,2,0,0,0},{1,0,1,0,0,0},{2,1,0,0,0,0},{0},{0},{0}};
        int D2[6][6] = {{0,1,1,1,0,0},{1,0,2,2,0,0},{1,2,0,2,0,0},{1,2,2,0,0,0},{0},{0}};
        int D3[6][6] = {{0,1,1,0,0,0},{1,0,1,0,0,0},{1,1,0,0,0,0},{0},{0},{0}};
        uint64_t pw0[6] = {1,2,0,0,0,0};
        uint64_t pw1[6] = {1,2,1,0,0,0};
        uint64_t pw2[6] = {1,1,1,1,0,0};
        uint64_t pw3[6] = {1,1,1,0,0,0};
        int ms[4] = {2, 3, 4, 3};
        int tids[4] = {7, 8, 9, 10};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            const int (*Dp)[6] = (idx == 0) ? D0 : (idx == 1) ? D1 : (idx == 2) ? D2 : D3;
            const uint64_t *pw = (idx == 0) ? pw0 : (idx == 1) ? pw1 : (idx == 2) ? pw2 : pw3;
            int m = ms[idx];
            uint64_t W = 0ULL;
            int i, j, ok_s1, ok_s2, ok;
            Rat a_rats[3];
            Rat tn_rat = rat_u64(0ULL, 1ULL);
            Rat two_an;
            total++;
            for (i = 0; i < m; i++) W += pw[i];
            for (j = 1; j <= 3; j++) {
                uint64_t aj_s = exact_metric_ak_scaled(Dp, pw, m, j);
                a_rats[j - 1] = rat_u64(aj_s, pow_i(W, 2 * j));
            }
            for (j = 1; j <= 3; j++) {
                tn_rat = rat_add(tn_rat, rat_div(a_rats[j - 1], rat_u64((uint64_t)j, 1ULL)));
            }
            two_an = rat_mul(rat_u64(2ULL, 1ULL), a_rats[2]);
            ok_s1 = rat_le(rat_mul(rat_u64(3ULL, 2ULL), a_rats[0]), a_rats[1]);
            ok_s2 = rat_le(rat_mul(rat_u64(5ULL, 4ULL), a_rats[1]), a_rats[2]);
            ok = ok_s1 && ok_s2 && rat_lt(tn_rat, two_an);
            if (ok) passed++;
            h = fnv_mix(h, (tn_rat.n.lo ^ tn_rat.d.lo ^ (uint64_t)tids[idx]) ^ (ok ? 1ULL : 0ULL));
        }
    }

    /* SUITE 3 (10 tests): Theorem 2 Exact Fixed-Server Soar Ratio m = 1..10 */
    {
        Rat prev_ratio = rat_u64(0ULL, 1ULL);
        int m;
        for (m = 1; m <= 10; m++) {
            int n = 2 * m;
            Rat opt_r = rat_u64((uint64_t)m * comb_i(n, m), pow_i(4ULL, m));
            uint64_t opt_dir_num = 0ULL;
            int k_i, j, r, s, ok_opt, ok;
            Rat soar_r = rat_u64(0ULL, 1ULL);
            Rat ratio;
            total++;
            for (k_i = 0; k_i <= n; k_i++) {
                uint64_t diff = (uint64_t)(k_i >= m ? (k_i - m) : (m - k_i));
                opt_dir_num += comb_i(n, k_i) * diff;
            }
            ok_opt = rat_eq(rat_u64(opt_dir_num, pow_i(2ULL, n)), opt_r);
            for (j = 1; j <= n; j++) {
                uint64_t bj_num = 0ULL;
                int r_lo = (j <= m) ? 0 : (j - m);
                int r_hi = (j <= m) ? j : m;
                Rat bj_r;
                for (r = r_lo; r <= r_hi; r++) {
                    uint64_t hw = comb_i(m, r) * comb_i(m, j - r);
                    for (s = 0; s <= j; s++) {
                        uint64_t diff = (uint64_t)(r >= s ? (r - s) : (s - r));
                        bj_num += hw * comb_i(j, s) * diff;
                    }
                }
                bj_r = rat_norm(ub_from(bj_num), ub_mul64(comb_i(n, j), pow_i(2ULL, j)));
                soar_r = rat_add(soar_r, rat_div(bj_r, rat_u64((uint64_t)j, 1ULL)));
            }
            ratio = rat_div(soar_r, opt_r);
            if (neg_mode == 2 && m == 1) {
                ok = rat_le(ratio, rat_u64(136ULL, 100ULL));
            } else {
                ok = ok_opt
                  && rat_lt(prev_ratio, ratio)
                  && rat_lt(rat_u64(136ULL, 100ULL), ratio)
                  && rat_lt(ratio, rat_u64(2571ULL, 1000ULL));
            }
            prev_ratio = ratio;
            if (ok) passed++;
            h = fnv_mix(h, (ratio.n.lo ^ ratio.d.lo ^ (uint64_t)m) ^ (ok ? 1ULL : 0ULL));
        }
    }

    /* SUITE 4 (10 tests): Theorem 3(a) & 3(b) */
    {
        const uint64_t SCALE = 1000000000ULL;
        uint64_t H_lo[201], H_hi[201];
        int i, ok;
        Rat ln3_r, ln3_tail, ln3_hi, ln53_r, ln53_tail, ln53_hi, ln15_hi, ln15_lo;
        H_lo[0] = 0ULL;
        H_hi[0] = 0ULL;
        for (i = 1; i <= 200; i++) {
            H_lo[i] = H_lo[i - 1] + (SCALE / (uint64_t)i);
            H_hi[i] = H_hi[i - 1] + ((SCALE + (uint64_t)i - 1ULL) / (uint64_t)i);
        }

        /* 4.1 */
        total++;
        ok = (H_hi[58] * 20ULL < 93ULL * SCALE) && (H_lo[59] * 20ULL > 93ULL * SCALE);
        if (ok) passed++;
        h = fnv_mix(h, H_hi[58] ^ H_lo[59] ^ (ok ? 1ULL : 0ULL));

        /* 4.2 */
        total++;
        ok = (H_lo[15] > 3318000000ULL) && (H_hi[15] < 3319000000ULL);
        if (ok) passed++;
        h = fnv_mix(h, H_lo[15] ^ H_hi[15] ^ (ok ? 1ULL : 0ULL));

        /* 4.3..4.5 */
        {
            const int ns[3] = {20, 60, 200};
            const uint64_t los[3] = {2790000000ULL, 3150000000ULL, 3500000000ULL};
            const uint64_t his[3] = {2800000000ULL, 3250000000ULL, 3600000000ULL};
            int ci;
            for (ci = 0; ci < 3; ci++) {
                int n_dp = ns[ci];
                uint64_t a_dp[201];
                int j, k;
                uint64_t tn_dp = 0ULL;
                total++;
                for (j = 0; j <= n_dp; j++) a_dp[j] = SCALE;
                for (j = n_dp - 1; j >= 1; j--) {
                    uint64_t best = a_dp[j + 1];
                    for (k = j + 1; k <= n_dp; k++) {
                        if (H_lo[k] > H_hi[j] + SCALE) {
                            uint64_t gap_lo = H_lo[k] - H_hi[j];
                            UBig num = ub_mul64(a_dp[k], 2ULL * SCALE);
                            UBig qv;
                            ub_divmod(num, ub_from(SCALE + gap_lo), &qv, NULL);
                            if (qv.lo < best) best = qv.lo;
                        }
                    }
                    a_dp[j] = best;
                }
                for (j = 1; j <= n_dp; j++) tn_dp += a_dp[j] / (uint64_t)j;
                ok = (los[ci] < tn_dp) && (tn_dp < his[ci]) && (tn_dp * 20ULL < 93ULL * SCALE);
                if (ok) passed++;
                h = fnv_mix(h, tn_dp ^ (uint64_t)n_dp ^ (ok ? 1ULL : 0ULL));
            }
        }

        /* 4.6: ln(3) */
        total++;
        ln3_r = rat_u64(0ULL, 1ULL);
        for (i = 0; i < 10; i++) {
            ln3_r = rat_add(ln3_r, rat_u64(2ULL, (uint64_t)(2 * i + 1) * pow_i(2ULL, 2 * i + 1)));
        }
        ln3_tail = rat_u64(8ULL, 3ULL * 21ULL * pow_i(2ULL, 21));
        ln3_hi = rat_add(ln3_r, ln3_tail);
        ok = rat_lt(rat_u64(1098612ULL, 1000000ULL), ln3_r)
          && rat_lt(ln3_hi, rat_u64(1098613ULL, 1000000ULL));
        if (ok) passed++;
        h = fnv_mix(h, ln3_hi.n.lo ^ (ok ? 1ULL : 0ULL));

        /* 4.7: ln(15) */
        total++;
        ln53_r = rat_u64(0ULL, 1ULL);
        for (i = 0; i < 7; i++) {
            ln53_r = rat_add(ln53_r, rat_u64(2ULL, (uint64_t)(2 * i + 1) * pow_i(4ULL, 2 * i + 1)));
        }
        ln53_tail = rat_norm(ub_from(32ULL), ub_mul64(225ULL, pow_i(4ULL, 15)));
        ln53_hi = rat_add(ln53_r, ln53_tail);
        ln15_hi = rat_add(rat_mul(rat_u64(2ULL, 1ULL), ln3_hi), ln53_hi);
        ln15_lo = rat_add(rat_mul(rat_u64(2ULL, 1ULL), ln3_r), ln53_r);
        ok = rat_lt(rat_u64(2708050ULL, 1000000ULL), ln15_lo)
          && rat_lt(ln15_hi, rat_u64(2708051ULL, 1000000ULL));
        if (ok) passed++;
        h = fnv_mix(h, ln15_hi.n.lo ^ (ok ? 1ULL : 0ULL));

        /* 4.8: Case 3 closure */
        {
            Rat err_c3 = rat_add(rat_add(rat_u64(1ULL, 351ULL), rat_u64(1ULL, 7800ULL)), rat_u64(1ULL, 143ULL));
            Rat rhs_c3 = rat_add(rat_add(rat_u64(1ULL, 1ULL), ln15_hi), err_c3);
            total++;
            if (neg_mode == 3) {
                ok = rat_lt(rhs_c3, rat_u64(368ULL, 100ULL));
            } else {
                ok = rat_lt(rhs_c3, rat_u64(372ULL, 100ULL));
            }
            if (ok) passed++;
            h = fnv_mix(h, rhs_c3.n.lo ^ (ok ? 1ULL : 0ULL));
        }

        /* 4.9: Case 2a & 2b endpoints (both left and right endpoints < 93/20 = 4.65) */
        {
            Rat H15_hi = rat_u64(3319ULL, 1000ULL);
            Rat c2a_l = rat_add(rat_add(rat_div(H15_hi, rat_u64(1172ULL, 1000ULL)), rat_u64(1ULL, 1ULL)),
                                rat_add(rat_u64(366ULL, 1000ULL), rat_u64(1ULL, 16ULL)));
            Rat c2a_r = rat_add(rat_add(rat_div(H15_hi, rat_u64(3ULL, 1ULL)), rat_u64(1ULL, 1ULL)),
                                rat_add(rat_mul(rat_u64(2ULL, 1ULL), ln3_hi), rat_u64(1ULL, 16ULL)));
            Rat c2b_l = rat_add(
                rat_add(rat_div(H15_hi, rat_u64(299ULL, 100ULL)), rat_u64(1ULL, 1ULL)),
                rat_add(rat_add(rat_mul(rat_u64(2ULL, 1ULL), ln3_hi), rat_u64(1ULL, 16ULL)),
                        rat_u64(1ULL, 47ULL))
            );
            Rat ln21_10 = rat_add(
                rat_add(rat_u64(22ULL, 31ULL), rat_u64(2662ULL, 89373ULL)),
                rat_add(rat_u64(322102ULL, 143145755ULL), rat_u64(38974342ULL, 192588298777ULL))
            );
            Rat ln21_10_hi = rat_add(ln21_10, rat_u64(1ULL, 40000ULL));
            int ok_21 = rat_lt(rat_u64(619ULL, 299ULL), rat_u64(21ULL, 10ULL))
                     && rat_lt(rat_u64(741937ULL, 1000000ULL), ln21_10_hi)
                     && rat_lt(ln21_10_hi, rat_u64(742ULL, 1000ULL));
            Rat c2b_r = rat_add(
                rat_add(rat_div(H15_hi, rat_u64(618ULL, 100ULL)), rat_u64(1ULL, 1ULL)),
                rat_add(rat_add(rat_mul(rat_u64(2ULL, 1ULL), ln3_hi), rat_u64(1ULL, 16ULL)),
                        rat_add(ln21_10_hi, rat_u64(1ULL, 47ULL)))
            );
            int ok_left = ((H_lo[59] - H_hi[15]) >= 1344000000ULL)
                       && rat_lt(c2a_l, rat_u64(93ULL, 20ULL))
                       && rat_lt(c2b_l, rat_u64(93ULL, 20ULL));
            total++;
            ok = ok_21 && ok_left && rat_lt(c2a_r, rat_u64(93ULL, 20ULL)) && rat_lt(c2b_r, rat_u64(93ULL, 20ULL));
            if (ok) passed++;
            h = fnv_mix(h, (c2a_r.n.lo ^ c2b_r.n.lo) ^ (ok ? 1ULL : 0ULL));
        }

        /* 4.10: AM-GM 2-step & 3-step envelope values */
        total++;
        ok = (16ULL * 3ULL < 49ULL * 1ULL) && (1ULL * 121ULL < 8ULL * 16ULL);
        if (ok) passed++;
        h = fnv_mix(h, (16ULL ^ 49ULL ^ 121ULL ^ 128ULL) ^ (ok ? 1ULL : 0ULL));
    }

    /* SUITE 5 (10 tests): Theorem 4 */
    {
        const int kb[5] = {5, 6, 8, 10, 12};
        const int mb[5] = {1, 3, 5, 4, 7};
        int idx;
        for (idx = 0; idx < 5; idx++) {
            uint64_t lhs_b = comb_i(kb[idx], mb[idx]) * (uint64_t)mb[idx]
                           * fact_i(mb[idx] - 1) * fact_i(kb[idx] - mb[idx]);
            uint64_t rhs_b = fact_i(kb[idx]);
            int ok = (lhs_b == rhs_b);
            total++;
            if (ok) passed++;
            h = fnv_mix(h, lhs_b ^ (ok ? 1ULL : 0ULL));
        }
    }
    {
        const int js[5] = {1, 1, 2, 1, 2};
        const int ks[5] = {2, 4, 5, 4, 5};
        const uint64_t pns[5] = {1, 1, 1, 1, 1};
        const uint64_t pds[5] = {2, 2, 2, 3, 3};
        int idx;
        for (idx = 0; idx < 5; idx++) {
            int j_s = js[idx], k_s = ks[idx], r;
            uint64_t pn = pns[idx], pd = pds[idx];
            Rat cj_r = rat_norm(ub_from(binom_single_sided_scaled(j_s, pn, pd)), ub_pow(pd, j_s + 1));
            Rat ak_r = rat_norm(ub_from(binom_abs_diff_scaled(k_s, pn, pd)), ub_pow(pd, 2 * k_s));
            Rat hdiff = rat_u64(1ULL, 1ULL);
            Rat lhs_ss;
            int ok;
            total++;
            for (r = j_s + 1; r <= k_s; r++) {
                hdiff = rat_add(hdiff, rat_u64(1ULL, (uint64_t)r));
            }
            lhs_ss = rat_mul(hdiff, cj_r);
            ok = rat_le(lhs_ss, ak_r);
            if (ok) passed++;
            h = fnv_mix(h, (lhs_ss.n.lo ^ ak_r.n.lo) ^ (ok ? 1ULL : 0ULL));
        }
    }

    /* SUITE 6 (8 tests): Small non-tree metric checks (K_{2,3}, C_5, K_{3,3}); note C_5 is L1-embeddable */
    {
        const int K23[6][6] = {
            {0,2,1,1,1,0},{2,0,1,1,1,0},{1,1,0,2,2,0},{1,1,2,0,2,0},{1,1,2,2,0,0},{0,0,0,0,0,0}
        };
        const int C5[6][6] = {
            {0,1,2,2,1,0},{1,0,1,2,2,0},{2,1,0,1,2,0},{2,2,1,0,1,0},{1,2,2,1,0,0},{0,0,0,0,0,0}
        };
        const int K33[6][6] = {
            {0,2,2,1,1,1},{2,0,2,1,1,1},{2,2,0,1,1,1},{1,1,1,0,2,2},{1,1,1,2,0,2},{1,1,1,2,2,0}
        };
        const uint64_t pws[8][6] = {
            {1,1,1,1,1,0}, {3,3,1,1,1,0}, {1,1,2,2,2,0},
            {1,1,1,1,1,0}, {3,1,3,1,1,0}, {4,1,1,1,1,0},
            {1,1,1,1,1,1}, {2,2,1,2,1,1}
        };
        const int ms[8] = {5, 5, 5, 5, 5, 5, 6, 6};
        const int maxks[8] = {3, 3, 3, 3, 3, 3, 2, 2};
        int cid;
        for (cid = 1; cid <= 8; cid++) {
            const int (*Dp)[6] = (cid <= 3) ? K23 : (cid <= 6) ? C5 : K33;
            const uint64_t *pw = pws[cid - 1];
            int m = ms[cid - 1];
            int maxk = maxks[cid - 1];
            uint64_t W = 0ULL;
            int i, ok;
            uint64_t a1_s, a2_s;
            Rat a1_r, a2_r;
            total++;
            for (i = 0; i < m; i++) W += pw[i];
            a1_s = exact_metric_ak_scaled(Dp, pw, m, 1);
            a2_s = exact_metric_ak_scaled(Dp, pw, m, 2);
            a1_r = rat_u64(a1_s, pow_i(W, 2));
            a2_r = rat_u64(a2_s, pow_i(W, 4));
            ok = rat_le(rat_mul(rat_u64(3ULL, 2ULL), a1_r), a2_r);
            if (maxk == 3) {
                uint64_t a3_s = exact_metric_ak_scaled(Dp, pw, m, 3);
                Rat a3_r = rat_u64(a3_s, pow_i(W, 6));
                Rat t3_r = rat_add(rat_add(a1_r, rat_div(a2_r, rat_u64(2ULL, 1ULL))),
                                   rat_div(a3_r, rat_u64(3ULL, 1ULL)));
                ok = ok && rat_le(rat_mul(rat_u64(5ULL, 4ULL), a2_r), a3_r)
                  && rat_lt(t3_r, rat_mul(rat_u64(2ULL, 1ULL), a3_r));
                h = fnv_mix(h, a3_s ^ (uint64_t)cid ^ (ok ? 1ULL : 0ULL));
            } else {
                Rat t2_r = rat_add(a1_r, rat_div(a2_r, rat_u64(2ULL, 1ULL)));
                ok = ok && rat_lt(t2_r, rat_mul(rat_u64(2ULL, 1ULL), a2_r));
                h = fnv_mix(h, a2_s ^ (uint64_t)cid ^ (ok ? 1ULL : 0ULL));
            }
            if (ok) passed++;
        }
    }

    printf("VERIFY: %d/%d %s FNV1A_64=%016llx\n",
           passed, total, (passed == total ? "PASS_ALL" : "FAIL"),
           (unsigned long long)h);
    return (passed == total) ? 0 : 1;
}
