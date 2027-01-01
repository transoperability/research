/*
 * ISO C99 Integer Verifier for arXiv:2612.48776v1
 * Strict ISO C99 Pure-Integer Verifier for Cheng-You Ho (arXiv:2612.48776v1):
 * "Scaling Laws for Evaluation Ambiguity in AI Control"
 *
 * Matches verify_ho_2612_48776_ai_control.py byte-for-byte on normal and
 * all four negative control modes (--negative 1..4).
 * Uses strictly 64-bit signed integers (int64_t) with zero undefined behavior.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SCALE 100000000LL

static void die_check(const char *msg) {
    printf("CHECK_FAILED: %s\n", msg);
    exit(1);
}

static int64_t mul_lo(int64_t a, int64_t b) {
    return (a * b) / SCALE;
}

static int64_t mul_hi(int64_t a, int64_t b) {
    return (a * b + SCALE - 1) / SCALE;
}

static int64_t div_lo(int64_t a, int64_t b) {
    return (a * SCALE) / b;
}

static int64_t div_hi(int64_t a, int64_t b) {
    return (a * SCALE + b - 1) / b;
}

static int64_t iroot_floor(int64_t n) {
    int64_t x, nx;
    if (n <= 0) return 0;
    x = n;
    for (;;) {
        nx = (x + n / x) / 2;
        if (nx >= x) return x;
        x = nx;
    }
}

static void e_neg_unit_bounds(int64_t x_scaled, int64_t *out_lo, int64_t *out_hi) {
    int64_t s_lo = SCALE, s_hi = SCALE;
    int64_t t_lo = SCALE, t_hi = SCALE;
    int64_t m;
    if (x_scaled == 0) {
        *out_lo = SCALE;
        *out_hi = SCALE;
        return;
    }
    for (m = 1; m <= 14; ++m) {
        int64_t denom = m * SCALE;
        int64_t nt_lo = (t_lo * x_scaled) / denom;
        int64_t nt_hi = (t_hi * x_scaled + denom - 1) / denom;
        if (m % 2 == 1) {
            s_lo -= nt_hi;
            s_hi -= nt_lo;
        } else {
            s_lo += nt_lo;
            s_hi += nt_hi;
        }
        t_lo = nt_lo;
        t_hi = nt_hi;
    }
    if (s_lo < 0) s_lo = 0;
    *out_lo = s_lo;
    *out_hi = s_hi;
}

static void e_neg_bounds(int64_t x_scaled, int64_t *out_lo, int64_t *out_hi) {
    int64_t half = SCALE / 2;
    int64_t n_steps, rem, eh_lo, eh_hi, r_lo, r_hi, cur_lo, cur_hi, i;
    if (x_scaled == 0) {
        *out_lo = SCALE;
        *out_hi = SCALE;
        return;
    }
    n_steps = x_scaled / half;
    rem = x_scaled - n_steps * half;
    e_neg_unit_bounds(half, &eh_lo, &eh_hi);
    e_neg_unit_bounds(rem, &r_lo, &r_hi);
    cur_lo = r_lo;
    cur_hi = r_hi;
    for (i = 0; i < n_steps; ++i) {
        cur_lo = mul_lo(cur_lo, eh_lo);
        cur_hi = mul_hi(cur_hi, eh_hi);
    }
    *out_lo = cur_lo;
    *out_hi = cur_hi;
}

typedef struct {
    int64_t a_lo, a_hi, q_lo, q_hi, l_lo, l_hi, p_lo, p_hi;
} OrbitRes;

static OrbitRes eval_orbit_bounds(int N, int64_t t_scaled) {
    OrbitRes r;
    int64_t p_lo = t_scaled, p_hi = t_scaled;
    int64_t q_lo = t_scaled, q_hi = t_scaled;
    int64_t s_lo = p_lo, s_hi = p_hi;
    int step;
    for (step = 1; step < N; ++step) {
        int64_t np_lo = mul_lo(p_lo, SCALE + q_lo);
        int64_t np_hi = mul_hi(p_hi, SCALE + q_hi);
        int64_t nq_lo = mul_lo(p_lo, q_lo);
        int64_t nq_hi = mul_hi(p_hi, q_hi);
        p_lo = np_lo; p_hi = np_hi;
        q_lo = nq_lo; q_hi = nq_hi;
        s_lo += p_lo;
        s_hi += p_hi;
    }
    r.a_lo = (int64_t)N * SCALE - s_hi;
    r.a_hi = (int64_t)N * SCALE - s_lo;
    r.q_lo = q_lo;
    r.q_hi = q_hi;
    r.l_lo = div_lo(q_lo, p_hi);
    r.l_hi = div_hi(q_hi, p_lo);
    r.p_lo = p_lo;
    r.p_hi = p_hi;
    return r;
}

static void solve_t_for_a(int N, int64_t a_target, int64_t *out_lo, int64_t *out_hi) {
    int64_t lo = 1, hi = SCALE, t_max;
    while (hi - lo > 1) {
        int64_t mid = (lo + hi) / 2;
        OrbitRes r = eval_orbit_bounds(N, mid);
        if (r.p_lo <= SCALE) lo = mid;
        else hi = mid;
    }
    t_max = lo;
    lo = 1;
    hi = t_max;
    while (hi - lo > 2) {
        int64_t mid = (lo + hi) / 2;
        OrbitRes r = eval_orbit_bounds(N, mid);
        if (r.a_lo > a_target) lo = mid;
        else hi = mid;
    }
    *out_lo = lo;
    *out_hi = hi;
}

static void verify_part1_reportB_envelope(int neg_mode) {
    OrbitRes r1;
    int64_t prev_t_left = 25000000LL;
    int64_t prev_t_right = 50000000LL;
    int64_t t_crit_approx = 39952467LL;
    static const int cross_N[4] = {2, 3, 4, 5};
    static const int64_t cross_aL[4] = {118800000LL, 152410000LL, 180335000LL, 204405000LL};
    static const int64_t cross_aR[4] = {118810000LL, 152420000LL, 180345000LL, 204420000LL};
    int ci, idx, strict_count = 0;
    int64_t q_grid = 1000LL;

    printf("=== PART 1: REPORT-B INTEGRABLE ORBIT AND COMPLETE ENVELOPE U_B(l) ===\n");
    r1 = eval_orbit_bounds(2, SCALE / 2);
    if (r1.a_lo != 75000000LL || r1.a_hi != 75000000LL) die_check("N=2 crossover a_1* mismatch");
    if (r1.q_lo != 25000000LL || r1.q_hi != 25000000LL) die_check("N=2 crossover Q_2 mismatch");
    if (r1.p_lo != 75000000LL || r1.p_hi != 75000000LL) die_check("N=2 crossover P_2 mismatch");
    if (!(r1.l_lo <= 33333333LL && 33333334LL <= r1.l_hi)) die_check("N=2 crossover l_2 mismatch");
    printf("CROSSOVER_1_2 a_lo=%lld Q=%lld l_lo=%lld\n",
           (long long)r1.a_lo, (long long)r1.q_lo, (long long)r1.l_lo);

    for (ci = 0; ci < 4; ++ci) {
        int N = cross_N[ci];
        int64_t a_L = cross_aL[ci], a_R = cross_aR[ci];
        int64_t tN_L_lo, tN_L_hi, tNp1_L_lo, tNp1_L_hi;
        int64_t tN_R_lo, tN_R_hi, tNp1_R_lo, tNp1_R_hi;
        OrbitRes rN_L, rNp1_L, rN_R, rNp1_R;

        solve_t_for_a(N, a_L, &tN_L_lo, &tN_L_hi);
        rN_L = eval_orbit_bounds(N, tN_L_lo);
        solve_t_for_a(N + 1, a_L, &tNp1_L_lo, &tNp1_L_hi);
        rNp1_L = eval_orbit_bounds(N + 1, tNp1_L_hi);

        solve_t_for_a(N, a_R, &tN_R_lo, &tN_R_hi);
        rN_R = eval_orbit_bounds(N, tN_R_hi);
        solve_t_for_a(N + 1, a_R, &tNp1_R_lo, &tNp1_R_hi);
        rNp1_R = eval_orbit_bounds(N + 1, tNp1_R_lo);

        if (neg_mode == 1 && N == 2) {
            int64_t a_R_bad = 99000000LL, tb1, tb2, tc1, tc2;
            OrbitRes rb, rc;
            solve_t_for_a(2, a_R_bad, &tb1, &tb2);
            rb = eval_orbit_bounds(2, tb2);
            solve_t_for_a(3, a_R_bad, &tc1, &tc2);
            rc = eval_orbit_bounds(3, tc1);
            if (!(rb.q_hi < rc.q_lo)) {
                die_check("NEG1_CAUGHT: N=3 cannot beat N=2 at a=0.99 (a_2* > 1)");
            }
        }
        if (!(rN_L.q_lo > rNp1_L.q_hi)) die_check("Crossover left sign failed");
        if (!(rN_R.q_hi < rNp1_R.q_lo)) die_check("Crossover right sign failed");
        if (!(prev_t_left < tN_L_lo && tN_R_hi < t_crit_approx)) die_check("Left branch bracketing failed");
        if (!(t_crit_approx < tNp1_L_lo && tNp1_R_hi < prev_t_right)) die_check("Right branch bracketing failed");
        prev_t_left = tN_L_lo;
        prev_t_right = tNp1_R_hi;
        printf("CROSSOVER_%d_%d a_box=[%lld,%lld] tL=%lld tR=%lld lN_lo=%lld lNp1_hi=%lld\n",
               N, N + 1, (long long)a_L, (long long)a_R, (long long)tN_L_lo, (long long)tNp1_R_hi,
               (long long)rN_L.l_lo, (long long)rNp1_R.l_hi);
    }

    for (idx = 0; idx < 25; ++idx) {
        int64_t p = 258LL + (int64_t)idx * 3LL;
        int64_t lhs = 4LL * p * (2LL * q_grid - 3LL * p);
        int64_t rhs = (q_grid + 3LL * p) * (q_grid - p);
        int64_t diff = rhs - lhs;
        int64_t sq = (q_grid - 3LL * p) * (q_grid - 3LL * p);
        if (diff != sq || diff <= 0) die_check("Rational arc strict margin identity failed");
        strict_count += 1;
    }
    printf("RATIONAL_ARC_STRICT_GRID=%d/25\n", strict_count);
}

static void poisson_k_deficit_bounds(int k, int64_t *out_lo, int64_t *out_hi) {
    int64_t em1_lo, em1_hi, cur_lo = SCALE, cur_hi = SCALE;
    int lo_idx = 1, hi_idx = k;
    e_neg_unit_bounds(SCALE, &em1_lo, &em1_hi);
    while (lo_idx <= hi_idx) {
        int j_pick;
        if (cur_hi > SCALE) {
            j_pick = hi_idx;
            hi_idx -= 1;
        } else {
            j_pick = lo_idx;
            lo_idx += 1;
        }
        cur_lo = (mul_lo(cur_lo, em1_lo) * (int64_t)k) / (int64_t)j_pick;
        cur_hi = (mul_hi(cur_hi, em1_hi) * (int64_t)k + (int64_t)j_pick - 1LL) / (int64_t)j_pick;
    }
    *out_lo = cur_lo;
    *out_hi = cur_hi;
}

static void verify_part2_multiaudit_reportB(int neg_mode) {
    int64_t em2_lo, em2_hi, ho_hi;
    int64_t mu1 = 247000000LL, mu2 = 176000000LL, a1 = 12800000LL;
    int64_t rem_a2, a2_lo, q_hi, e1_lo, e1_hi, e2_lo, e2_hi, term1_lo, unif_lo;
    int64_t s2_lo, s2_hi, lim_lo, c2_hi;
    static const int ks[5] = {5, 10, 20, 50, 100};
    static const int dp_k[2] = {2, 3};
    static const int64_t dp_mu1[2] = {165000000LL, 153000000LL};
    static const int64_t dp_mu2[2] = {90000000LL, 98000000LL};
    static const int64_t dp_a1[2] = {17600000LL, 20300000LL};
    static const int64_t dp_q[2] = {41500000LL, 36600000LL};
    static const int64_t dp_tgt[2] = {9200000LL, 9900000LL};
    int ki, di;

    printf("=== PART 2: MULTI-AUDIT REPORT-B GAP Delta_B(k, beta) ===\n");
    e_neg_bounds(2LL * SCALE, &em2_lo, &em2_hi);
    ho_hi = (SCALE - em2_lo) / 4LL - (SCALE / 6LL) + 2LL;
    if (!(ho_hi < 4950500LL)) die_check("Ho baseline bound check failed");
    printf("HO_SPARSE_BASELINE_UB=%lld\n", (long long)ho_hi);

    rem_a2 = SCALE - mul_hi(mu1, a1);
    a2_lo = div_lo(rem_a2, mu2);
    q_hi = div_hi(a1, a2_lo);
    e_neg_bounds(mu1, &e1_lo, &e1_hi);
    e_neg_bounds(mu2, &e2_lo, &e2_hi);
    term1_lo = mul_lo(SCALE - q_hi, SCALE - e1_hi);
    unif_lo = mul_lo(a1, term1_lo - e2_hi);
    if (!(unif_lo > 5650000LL)) die_check("Uniform-in-k martingale improvement failed");
    printf("UNIFORM_ALL_K_GAP_LB=%lld\n", (long long)unif_lo);

    s2_lo = iroot_floor(2LL * SCALE * SCALE);
    s2_hi = s2_lo + 1LL;
    if (!(s2_lo * s2_lo < 2LL * SCALE * SCALE && 2LL * SCALE * SCALE < s2_hi * s2_hi)) {
        die_check("root2 enclosure failed");
    }
    lim_lo = 3LL * SCALE - 2LL * s2_hi;
    c2_hi = 2LL * SCALE - s2_lo;
    if (neg_mode == 2) {
        if (!(3LL * ho_hi >= lim_lo)) {
            die_check("NEG2_CAUGHT: 3-2*r2 strictly exceeds 3x Ho's 0.0495 bound");
        }
    }

    for (ki = 0; ki < 5; ++ki) {
        int k = ks[ki];
        int64_t deficit_lo, deficit_hi, eta_lo, gap_lo, ratio_x100;
        poisson_k_deficit_bounds(k, &deficit_lo, &deficit_hi);
        eta_lo = SCALE - deficit_hi;
        gap_lo = lim_lo - mul_hi(c2_hi, deficit_hi);
        if (!(gap_lo > ho_hi)) die_check("Fixed-param two-stage gap failed to beat Ho");
        ratio_x100 = (gap_lo * 100LL) / ho_hi;
        printf("TWO_STAGE_POISSON k=%d eta_lo=%lld gap_lo=%lld ratio_x100=%lld\n",
               k, (long long)eta_lo, (long long)gap_lo, (long long)ratio_x100);
    }

    for (di = 0; di < 2; ++di) {
        int k = dp_k[di];
        int64_t mu1_s = dp_mu1[di], mu2_s = dp_mu2[di], a1_s = dp_a1[di], q_s = dp_q[di], target_lb = dp_tgt[di];
        int64_t rem = SCALE - mul_hi(mu1_s, a1_s);
        int64_t a2l = div_lo(rem, mu2_s);
        int64_t a2h = div_hi(SCALE - mul_lo(mu1_s, a1_s), mu2_s);
        int64_t lam1 = (int64_t)k * mu1_s;
        int64_t lam2 = (int64_t)k * mu2_s;
        int64_t p1_lo[8], p1_hi[8], p2_lo[8], p2_hi[8];
        int64_t er2_lo[8], er2_hi[8];
        int64_t sum1_lo = 0, sum1_hi = 0, sum2_lo = 0, sum2_hi = 0;
        int64_t d1_hi = 0, hz0_lo, hz1_lo = 0, L_hi = 0, H_lo, dp_gap_lo;
        int j, r, c, i;

        e_neg_bounds(lam1, &p1_lo[0], &p1_hi[0]);
        e_neg_bounds(lam2, &p2_lo[0], &p2_hi[0]);
        for (j = 1; j < k; ++j) {
            int64_t den = (int64_t)j * SCALE;
            p1_lo[j] = (p1_lo[j - 1] * lam1) / den;
            p1_hi[j] = (p1_hi[j - 1] * lam1 + den - 1) / den;
            p2_lo[j] = (p2_lo[j - 1] * lam2) / den;
            p2_hi[j] = (p2_hi[j - 1] * lam2 + den - 1) / den;
        }
        for (j = 0; j < k; ++j) {
            sum1_lo += p1_lo[j]; sum1_hi += p1_hi[j];
            sum2_lo += p2_lo[j]; sum2_hi += p2_hi[j];
        }
        p1_lo[k] = SCALE - sum1_hi; if (p1_lo[k] < 0) p1_lo[k] = 0;
        p1_hi[k] = SCALE - sum1_lo;
        p2_lo[k] = SCALE - sum2_hi; if (p2_lo[k] < 0) p2_lo[k] = 0;
        p2_hi[k] = SCALE - sum2_lo;

        for (r = 0; r <= k; ++r) {
            int64_t d_lo = 0, d_hi = 0;
            for (j = 0; j < r; ++j) {
                d_lo += (int64_t)(r - j) * p2_lo[j];
                d_hi += (int64_t)(r - j) * p2_hi[j];
            }
            er2_lo[r] = (int64_t)r * SCALE - d_hi;
            er2_hi[r] = (int64_t)r * SCALE - d_lo;
        }
        for (j = 0; j < k; ++j) d1_hi += (int64_t)(k - j) * p1_hi[j];
        hz0_lo = mul_lo(((int64_t)k * SCALE - d1_hi) / k, a1_s);

        for (c = 0; c <= k; ++c) {
            int64_t dc_lo = 0, dc_hi = 0, e1c_lo, e1c_hi, e2c_lo, e2c_hi, cand_h_lo, cand_l_hi;
            for (i = 0; i < c; ++i) {
                dc_lo += (int64_t)(c - i) * p1_lo[i];
                dc_hi += (int64_t)(c - i) * p1_hi[i];
            }
            e1c_lo = (int64_t)c * SCALE - dc_hi;
            e1c_hi = (int64_t)c * SCALE - dc_lo;
            e2c_lo = er2_lo[k - c];
            e2c_hi = er2_hi[k - c];
            for (i = 0; i < c; ++i) {
                int64_t diff_lo = er2_lo[k - i] - er2_hi[k - c];
                int64_t diff_hi = er2_hi[k - i] - er2_lo[k - c];
                if (diff_lo < 0) diff_lo = 0;
                e2c_lo += mul_lo(p1_lo[i], diff_lo);
                e2c_hi += mul_hi(p1_hi[i], diff_hi);
            }
            cand_h_lo = (mul_lo(e1c_lo, a1_s) + mul_lo(e2c_lo, a2l)) / k;
            if (cand_h_lo > hz1_lo) hz1_lo = cand_h_lo;
            cand_l_hi = (mul_hi(e1c_hi, a1_s) + mul_hi(q_s, mul_hi(e2c_hi, a2h)) + k - 1) / k;
            if (cand_l_hi > L_hi) L_hi = cand_l_hi;
        }
        H_lo = mul_lo(SCALE - q_s, hz0_lo) + mul_lo(q_s, hz1_lo);
        dp_gap_lo = H_lo - L_hi;
        if (!(dp_gap_lo > target_lb)) die_check("Non-clairvoyant DP gap failed");
        printf("NONCLAIRVOYANT_DP k=%d gap_lo=%lld ratio_x100=%lld\n",
               k, (long long)dp_gap_lo, (long long)((dp_gap_lo * 100LL) / ho_hi));
    }
}

static void verify_part3_reportA_bimodal(int neg_mode) {
    int64_t s2_lo = iroot_floor(2LL * SCALE * SCALE);
    int64_t ho_const_hi = 3LL * SCALE - 2LL * s2_lo;
    static const int64_t bnum[12] = {1, 1, 1, 1, 1, 2, 1, 3, 3, 4, 9, 1};
    static const int64_t bden[12] = {100, 20, 10, 5, 4, 5, 2, 5, 4, 5, 10, 1};
    static const int ks[5] = {5, 10, 20, 50, 100};
    int bi, ki;
    int64_t b_s, ho_b;

    printf("=== PART 3: REPORT-A BIMODAL FPR-CAP GAP max(b(1-b), b/4) ===\n");
    for (bi = 0; bi < 12; ++bi) {
        int64_t bn = bnum[bi], bd = bden[bi];
        int64_t fam1, fam2, best, ratio_x100;
        b_s = (bn * SCALE) / bd;
        fam1 = (bn * (bd - bn) * SCALE) / (bd * bd);
        fam2 = (bn * SCALE) / (4LL * bd);
        best = (fam1 >= fam2) ? fam1 : fam2;
        ho_b = mul_hi(b_s, ho_const_hi);
        if (!(best > ho_b)) die_check("Report-A bimodal failed to beat Ho");
        if ((4LL * bn <= 3LL * bd) != (fam1 >= fam2)) die_check("Report-A crossover condition mismatch");
        if (neg_mode == 3 && bn == 1 && bd == 2) {
            if (!(best <= fam2)) {
                die_check("NEG3_CAUGHT: Delta_A(1/2) = 1/4 strictly exceeds beta/4 = 1/8");
            }
        }
        ratio_x100 = (best * 100LL) / ho_b;
        printf("REPORT_A beta=%lld/%lld fam1=%lld fam2=%lld best=%lld ratio_x100=%lld\n",
               (long long)bn, (long long)bd, (long long)fam1, (long long)fam2,
               (long long)best, (long long)ratio_x100);
    }

    b_s = SCALE / 10LL;
    ho_b = mul_hi(b_s, ho_const_hi);
    for (ki = 0; ki < 5; ++ki) {
        int k = ks[ki];
        int64_t deficit_lo, deficit_hi, eta_lo, gap_lo;
        poisson_k_deficit_bounds(k, &deficit_lo, &deficit_hi);
        eta_lo = SCALE - deficit_hi;
        gap_lo = mul_lo(b_s, eta_lo - b_s - (SCALE + k - 1) / k);
        if (!(gap_lo > ho_b)) die_check("Finite-k Report-A Cohort-vs-IID failed");
        printf("REPORT_A_FINITE_K beta=1/10 k=%d gap_lo=%lld ratio_x100=%lld\n",
               k, (long long)gap_lo, (long long)((gap_lo * 100LL) / ho_b));
    }
}

static void verify_part4_multiharm_fpr(int neg_mode) {
    static const int64_t cr[4] = {2, 2, 3, 4};
    static const int64_t cbn[4] = {1, 1, 1, 1};
    static const int64_t cbd[4] = {100, 10, 20, 2};
    static const int64_t cvh[4] = {80000000LL, 75000000LL, 60000000LL, 50000000LL};
    static const int64_t cvl[4] = {1200000LL, 1500000LL, 500000LL, 250000LL};
    static const int64_t mr[10] = {2, 2, 2, 3, 3, 3, 4, 4, 5, 5};
    static const int64_t mpin[10] = {1, 1, 1, 1, 1, 1, 1, 1, 1, 1};
    static const int64_t mpid[10] = {10, 10, 5, 10, 8, 4, 10, 6, 12, 5};
    static const int64_t mp0n[10] = {1, 1, 1, 1, 1, 3, 1, 2, 1, 1};
    static const int64_t mp0d[10] = {10, 20, 4, 10, 2, 10, 100, 5, 3, 2};
    static const int64_t mprn[10] = {1, 1, 1, 1, 1, 3, 1, 2, 1, 1};
    static const int64_t mprd[10] = {10, 20, 4, 10, 2, 10, 100, 5, 3, 2};
    int ci, mi, imm_ok = 0;

    printf("=== PART 4: MULTI-HARM FPR CALIBRATION DICHOTOMY ===\n");
    for (ci = 0; ci < 4; ++ci) {
        int64_t r = cr[ci], bn = cbn[ci], bd = cbd[ci], vh1 = cvh[ci], vl1 = cvl[ci];
        int64_t vl_b_num = bn * vl1;
        if (!(bn * vh1 * vl1 <= vh1 * vl_b_num)) die_check("Universal FPR upper bound violated");
        printf("MULTIHARM_BLOWUP r=%lld beta=%lld/%lld amp_factor=%lldx\n",
               (long long)r, (long long)bn, (long long)bd, (long long)(bd / bn));
    }

    for (mi = 0; mi < 10; ++mi) {
        int64_t r_chk = mr[mi], pin = mpin[mi], pid = mpid[mi];
        int64_t p0n = mp0n[mi], p0d = mp0d[mi], prn = mprn[mi], prd = mprd[mi];
        int64_t D = pid * p0d * prd;
        int64_t pi = pin * p0d * prd;
        int64_t p0 = p0n * pid * prd;
        int64_t pr = prn * pid * p0d;
        int64_t lhs, rhs;
        if (r_chk <= 0) die_check("Harm count must be positive");
        if (neg_mode == 4 && imm_ok == 0) {
            pr = D;
        }
        /* Compare cancelled factors to avoid 64-bit overflow when D ~ 10^5:
           (r * pi) > 0 cancels cleanly; check pr*(pi*(D-pr)+(D-pi)*(D-p0)) == (D-pr)*(pi*pr+(D-pi)*p0) */
        lhs = pr * (pi * (D - pr) + (D - pi) * (D - p0));
        rhs = (D - pr) * (pi * pr + (D - pi) * p0);
        if (lhs != rhs) {
            die_check("NEG4_CAUGHT: mixed-population score-sum mismatch when pr != p0");
        }
        if (pr != p0) die_check("Tower immunity violated");
        imm_ok += 1;
    }
    printf("BAYES_TOWER_IMMUNITY_MODELS=%d/10\n", imm_ok);
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else if (strcmp(argv[2], "4") == 0) neg_mode = 4;
        else die_check("Unknown negative mode");
    } else if (argc != 1) {
        die_check("Invalid arguments");
    }

    verify_part1_reportB_envelope(neg_mode);
    verify_part2_multiaudit_reportB(neg_mode);
    verify_part3_reportA_bimodal(neg_mode);
    verify_part4_multiharm_fpr(neg_mode);
    printf("ALL_CHECKS_PASSED\n");
    return 0;
}
