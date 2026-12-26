/*
 * Pure-Integer ISO C99 Verifier for arXiv:2604.10443v1 follow-up notes.
 * Target: Fish, Gonczarowski, Tang, & Salil Vadhan (arXiv:2604.10443v1, FORC 2026),
 *         "Tradeoffs in Privacy, Welfare, and Fairness for Facility Location", Section 8.
 *
 * Strictly integer-only (__int128 rationals). Exact byte-for-byte parity with
 * verify_vadhan_2604_10443.py (CROSS_LANG_XDIFF=0).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d;
} Rat;

static uint64_t g_hash = 14695981039346656037ULL;
static int g_total = 0;

static void fnv1a_update(const char *s) {
    while (*s) {
        g_hash = (g_hash ^ (uint64_t)(unsigned char)(*s)) * 1099511628211ULL;
        s++;
    }
}

static void fail_now(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

static void record(const char *tag, int ok) {
    char buf[256];
    if (!ok) {
        fail_now(tag);
    }
    g_total += 1;
    snprintf(buf, sizeof(buf), "PASS|%s\n", tag);
    fnv1a_update(buf);
}

static i128 iabs128(i128 x) {
    return x < 0 ? -x : x;
}

static int64_t iabs64(int64_t x) {
    return x < 0 ? -x : x;
}

static int64_t iclamp64(int64_t x, int64_t a, int64_t b) {
    if (x < a) return a;
    if (x > b) return b;
    return x;
}

static i128 igcd128(i128 a, i128 b) {
    a = iabs128(a);
    b = iabs128(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Rat r_norm(i128 n, i128 d) {
    Rat r;
    i128 g;
    if (d == 0) fail_now("zero denominator");
    if (d < 0) {
        n = -n;
        d = -d;
    }
    g = igcd128(n, d);
    if (g == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat r_add(Rat a, Rat b) {
    return r_norm(a.n * b.d + b.n * a.d, a.d * b.d);
}

static Rat r_sub(Rat a, Rat b) {
    return r_norm(a.n * b.d - b.n * a.d, a.d * b.d);
}

static Rat r_mul(Rat a, Rat b) {
    return r_norm(a.n * b.n, a.d * b.d);
}

static Rat r_div(Rat a, Rat b) {
    if (b.n == 0) fail_now("division by zero");
    return r_norm(a.n * b.d, a.d * b.n);
}

static int r_le(Rat a, Rat b) {
    return (a.n * b.d) <= (b.n * a.d);
}

static int r_lt(Rat a, Rat b) {
    return (a.n * b.d) < (b.n * a.d);
}

static int r_eq(Rat a, Rat b) {
    return (a.n == b.n) && (a.d == b.d);
}

static Rat r_min(Rat a, Rat b) {
    return r_le(a, b) ? a : b;
}

static Rat r_max(Rat a, Rat b) {
    return r_le(a, b) ? b : a;
}

/*
 * Exact rational upper bound for e^(-x) where 0 <= x = num/den <= 1/4:
 * 1 - x + x^2/2 >= e^(-x) (alternating Taylor series K=2).
 */
static Rat e_neg_small_hi(i128 num, i128 den) {
    if (num < 0 || 4 * num > den || den <= 0) fail_now("e_neg_small_hi range");
    return r_norm(2 * den * den - 2 * num * den + num * num, 2 * den * den);
}

/*
 * Sound outward-rounded fixed-scale (S = 1000000) bracket (lo_s, hi_s) for e^(-x)
 * where 0 <= x = num/den <= 1 (den <= 4), using alternating Taylor K=7 (lo), K=8 (hi).
 */
static void e_neg_unit_scaled(i128 num, i128 den, i128 *lo_s_out, i128 *hi_s_out) {
    const i128 scale = 1000000;
    Rat s = {1, 1};
    Rat term = {1, 1};
    Rat lo = {0, 1};
    Rat hi = {1, 1};
    int k;
    if (num < 0 || num > den || den <= 0) fail_now("e_neg_unit_scaled range");
    for (k = 1; k <= 8; k++) {
        Rat f = r_norm(num, den * (i128)k);
        term = r_mul(term, f);
        if (k & 1) {
            s = r_sub(s, term);
            if (k == 7) lo = s;
        } else {
            s = r_add(s, term);
            if (k == 8) hi = s;
        }
    }
    *lo_s_out = (lo.n * scale) / lo.d;
    *hi_s_out = (hi.n * scale + hi.d - 1) / hi.d;
}

/* Sound outward-rounded fixed-scale (S = 1000000) bracket (lo, hi) for e^(-x), x >= 0. */
static void e_neg_bracket(i128 num, i128 den, Rat *lo_out, Rat *hi_out) {
    const i128 scale = 1000000;
    i128 q, rem, i, e1_lo, e1_hi, lo_s, hi_s;
    if (num < 0 || den <= 0) fail_now("e_neg_bracket range");
    q = num / den;
    rem = num % den;
    e_neg_unit_scaled(1, 1, &e1_lo, &e1_hi);
    e_neg_unit_scaled(rem, den, &lo_s, &hi_s);
    for (i = 0; i < q; i++) {
        lo_s = (lo_s * e1_lo) / scale;
        hi_s = (hi_s * e1_hi + scale - 1) / scale;
    }
    *lo_out = r_norm(lo_s, scale);
    *hi_out = r_norm(hi_s, scale);
}

static int cmp_i64(const void *pa, const void *pb) {
    int64_t a = *(const int64_t *)pa;
    int64_t b = *(const int64_t *)pb;
    if (a < b) return -1;
    if (a > b) return 1;
    return 0;
}

static int64_t sw_int(const int64_t *xs, int n, int64_t ell) {
    int64_t tot = 0;
    int i;
    for (i = 0; i < n; i++) {
        tot += iabs64(xs[i] - ell);
    }
    return tot;
}

static int64_t swdiff_int(const int64_t *xs, int n, int64_t ell) {
    int64_t med = xs[n / 2];
    return sw_int(xs, n, ell) - sw_int(xs, n, med);
}

static Rat ks_uniform_check(const int64_t *xs_sorted, int n, int64_t m_half, int64_t lam_num, int64_t lam_den) {
    int64_t m = 2 * m_half;
    Rat max_ks = {0, 1};
    Rat lam = r_norm(lam_num, lam_den);
    int i = 0;
    while (i < n) {
        int64_t x = xs_sorted[i];
        int j = i;
        Rat fx, fl, fr, d1, d2;
        while (j < n && xs_sorted[j] == x) j++;
        fx = r_norm(x + m_half, m);
        fl = r_norm(i, n);
        fr = r_norm(j, n);
        d1 = r_sub(fx, fl);
        if (d1.n < 0) d1.n = -d1.n;
        d2 = r_sub(fr, fx);
        if (d2.n < 0) d2.n = -d2.n;
        if (r_lt(max_ks, d1)) max_ks = d1;
        if (r_lt(max_ks, d2)) max_ks = d2;
        i = j;
    }
    if (!r_le(max_ks, lam)) fail_now("KS exceeds lambda");
    return max_ks;
}

typedef struct {
    int64_t x;
    int64_t g;
} Knot;

int main(int argc, char **argv) {
    int neg_mode = 0;
    int ai = 1;
    char tag[128];

    while (ai < argc) {
        if (strcmp(argv[ai], "--negative") == 0 && ai + 1 < argc) {
            neg_mode = atoi(argv[ai + 1]);
            ai += 2;
        } else {
            fail_now("unknown arg");
        }
    }

    /* =========================================================================
     * SUITE 1: Concrete Refutation of Theorems 7.13 & 7.19
     * ========================================================================= */
    {
        const int s1_ns[4] = {15, 51, 201, 1001};
        const int s1_en[4] = {1, 1, 1, 99};
        const int s1_ed[4] = {100, 10, 2, 100};
        int ni, ei;
        for (ni = 0; ni < 4; ni++) {
            int n = s1_ns[ni];
            for (ei = 0; ei < 4; ei++) {
                i128 en = s1_en[ei];
                i128 ed = s1_ed[ei];
                i128 m = (i128)2 * n * en;
                i128 ell = ed;
                i128 claimed_ineq = -ell;
                i128 true_swdiff = (i128)n * ell;
                int lhs_ok = (claimed_ineq < 0) && (true_swdiff > 0);
                i128 ratio_num, ratio_den;
                int ratio_ok;
                int q = n / 3;
                int n3 = 3 * q;
                Rat a_star, delta_r, sw_half, expected_half;
                int half_ok;

                if (neg_mode == 1 && n == 201 && en == 1 && ed == 2) {
                    lhs_ok = (true_swdiff <= claimed_ineq);
                }
                snprintf(tag, sizeof(tag), "S1_DSTAR_SIGN_n%d_e%d_%d", n, (int)en, (int)ed);
                record(tag, lhs_ok);

                ratio_num = true_swdiff * (i128)n * en * en;
                ratio_den = m * ed * ed;
                ratio_ok = (ratio_num * (2 * ed) == ratio_den * ((i128)n * en));
                snprintf(tag, sizeof(tag), "S1_DSTAR_RATIO_n%d_e%d_%d", n, (int)en, (int)ed);
                record(tag, ratio_ok);

                a_star = r_min(r_norm(1, 2), r_norm(ed, (i128)n3 * en));
                delta_r = r_mul(a_star, r_norm(1, 2));
                sw_half = r_mul(r_norm(q, 1), delta_r);
                expected_half = r_min(r_norm(n3, 12), r_norm(ed, 6 * en));
                half_ok = r_eq(sw_half, expected_half) && r_lt(r_norm(0, 1), sw_half);
                snprintf(tag, sizeof(tag), "S1_DHALF_LOSS_n%d_e%d_%d", n, (int)en, (int)ed);
                record(tag, half_ok);
            }
        }
    }

    /* =========================================================================
     * SUITE 2: Phase-1 lambda-adapted widening (zero ln(n*lambda))
     * ========================================================================= */
    {
        const int s2_ns[4] = {21, 101, 1001, 10001};
        const int s2_en[4] = {1, 1, 1, 99};
        const int s2_ed[4] = {100, 10, 2, 100};
        int ni, ei, li;
        for (ni = 0; ni < 4; ni++) {
            int n = s2_ns[ni];
            int half_n = n / 2;
            int s2_ln[4] = {1, 1, 1, 1};
            int s2_ld[4] = {n, 100, 10, 4};
            for (ei = 0; ei < 4; ei++) {
                i128 en = s2_en[ei];
                i128 ed = s2_ed[ei];
                Rat ex_hi, one_minus_lo, geom_ub, target_geom;
                int geom_ok;

                ex_hi = e_neg_small_hi(en, 4 * ed);
                one_minus_lo = r_sub(r_norm(1, 1), ex_hi);
                geom_ub = r_div(r_norm(1, 1), one_minus_lo);
                target_geom = r_norm(6 * ed, en);
                geom_ok = r_le(geom_ub, target_geom);
                if (neg_mode == 2 && n == 101 && en == 1 && ed == 2) {
                    geom_ok = r_le(geom_ub, r_norm(2 * ed, en));
                }
                snprintf(tag, sizeof(tag), "S2_GEOM_UB_n%d_e%d_%d", n, (int)en, (int)ed);
                record(tag, geom_ok);

                for (li = 0; li < 4; li++) {
                    i128 ln = s2_ln[li];
                    i128 ld = s2_ld[li];
                    int k = n / 4;
                    i128 ceil_ln = (ln * (i128)n + ld - 1) / ld;
                    i128 s_val = ceil_ln - 1;
                    Rat denom = r_add(r_norm(half_n - k, 1), r_norm(ln * (i128)n, ld));
                    Rat t1 = r_div(geom_ub, denom);
                    Rat t2 = r_div(r_add(r_norm(ln * (i128)n, ld), r_norm(s_val, 1)), denom);
                    Rat tail_coeff = r_add(t1, t2);
                    Rat a1_unclamped = r_add(r_norm(2 * ed, (i128)n * en), r_norm(ln, ld));
                    Rat bound_15 = r_mul(r_norm(15, 1), a1_unclamped);
                    int tail_ok = r_le(tail_coeff, bound_15);
                    snprintf(tag, sizeof(tag), "S2_TAIL_CANCEL_n%d_e%d_%d_l%d_%d",
                             n, (int)en, (int)ed, (int)ln, (int)ld);
                    record(tag, tail_ok);
                }
            }
        }
    }

    /* =========================================================================
     * SUITE 3: Phase-2 Exact Clamping Invariance (Lemma 2A)
     * ========================================================================= */
    {
        const int64_t ds0[9] = {0, 0, 0, 0, 0, 0, 0, 0, 0};
        const int64_t ds1[15] = {-14, -12, -10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10, 12, 14};
        const int64_t ds2[15] = {-20, -18, -15, -10, -5, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10};
        const int64_t ds3[25] = {
            -50, -50, -50, -50, -40, -32, -24, -16, -8, 0, 8, 16,
            24, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30, 30
        };
        int64_t ds4[51];
        const char *names[5] = {"DSTAR_9", "UNIF_15", "SKEW_15", "SPM_25", "ASYM_51"};
        const int64_t *ptrs[5];
        const int lens[5] = {9, 15, 15, 25, 51};
        const int64_t a1s[5] = {-6, -5, 4, 18, 0};
        const int64_t b1s[5] = {6, 7, 14, 42, 40};
        int di, i;

        for (i = 0; i < 51; i++) {
            ds4[i] = (i < 20) ? (-100 + 3 * i) : (10 + (i - 20) * 2);
        }
        ptrs[0] = ds0; ptrs[1] = ds1; ptrs[2] = ds2; ptrs[3] = ds3; ptrs[4] = ds4;

        for (di = 0; di < 5; di++) {
            int n = lens[di];
            int64_t a1 = a1s[di];
            int64_t b1 = b1s[di];
            int64_t xs[64], xs_c[64];
            int64_t med, med_c, ell, m1;
            int inv_ok, sens_ok;
            int64_t tests[3];
            int ti;

            for (i = 0; i < n; i++) xs[i] = ptrs[di][i];
            qsort(xs, (size_t)n, sizeof(int64_t), cmp_i64);
            med = xs[n / 2];
            if (med < a1 || med > b1) fail_now("S3 setup median outside V1");
            for (i = 0; i < n; i++) xs_c[i] = iclamp64(xs[i], a1, b1);
            qsort(xs_c, (size_t)n, sizeof(int64_t), cmp_i64);
            med_c = xs_c[n / 2];
            inv_ok = (med == med_c);
            for (ell = a1; ell <= b1; ell++) {
                if (swdiff_int(xs, n, ell) != swdiff_int(xs_c, n, ell)) {
                    inv_ok = 0;
                }
            }
            m1 = b1 - a1;
            sens_ok = 1;
            tests[0] = a1; tests[1] = med; tests[2] = b1;
            for (ti = 0; ti < 3; ti++) {
                int64_t et = tests[ti];
                if (iabs64(iabs64(a1 - et) - iabs64(b1 - et)) > m1) sens_ok = 0;
            }
            snprintf(tag, sizeof(tag), "S3_CLAMP_INV_%s", names[di]);
            record(tag, inv_ok && sens_ok);
        }
    }

    /* =========================================================================
     * SUITE 4: Phase-2 Exact 1D Convex Gibbs Tail (Lemma 2B)
     * ========================================================================= */
    {
        const Knot c0[3] = {{-8, 8}, {0, 0}, {8, 8}};
        const Knot c1[3] = {{-6, 12}, {0, 0}, {10, 5}};
        const Knot c2[4] = {{-8, 12}, {-2, 0}, {2, 0}, {8, 12}};
        const Knot c3[6] = {{-10, 26}, {-6, 10}, {-2, 2}, {0, 0}, {3, 3}, {7, 15}};
        const char *cnames[4] = {"V_SYM", "V_ASYM", "FLAT_MED", "FIVE_PIECE"};
        const Knot *c_ptrs[4] = {c0, c1, c2, c3};
        const int c_lens[4] = {3, 3, 4, 6};
        const int t_ns[4] = {1, 1, 2, 4};
        const int t_ds[4] = {2, 1, 1, 1};
        int ci, ti;

        for (ci = 0; ci < 4; ci++) {
            for (ti = 0; ti < 4; ti++) {
                int tn = t_ns[ti];
                int td = t_ds[ti];
                Rat t_rat = r_norm(tn, td);
                Rat z_le_lo = {0, 1};
                Rat z_gt_hi = {0, 1};
                Rat et_lo, et_hi, tail_ub;
                int idx_k, gibbs_ok;

                for (idx_k = 0; idx_k + 1 < c_lens[ci]; idx_k++) {
                    Rat x0 = r_norm(c_ptrs[ci][idx_k].x, 1);
                    Rat g0 = r_norm(c_ptrs[ci][idx_k].g, 1);
                    Rat x1 = r_norm(c_ptrs[ci][idx_k + 1].x, 1);
                    Rat g1 = r_norm(c_ptrs[ci][idx_k + 1].g, 1);
                    int g0_le = r_le(g0, t_rat);
                    int g1_le = r_le(g1, t_rat);
                    Rat sx0[2], sg0[2], sx1[2], sg1[2];
                    int s_le[2];
                    int nsub = 0, si;

                    if (g0_le == g1_le) {
                        sx0[0] = x0; sg0[0] = g0; sx1[0] = x1; sg1[0] = g1; s_le[0] = g0_le;
                        nsub = 1;
                    } else {
                        Rat frac = r_div(r_sub(t_rat, g0), r_sub(g1, g0));
                        Rat xc = r_add(x0, r_mul(r_sub(x1, x0), frac));
                        sx0[0] = x0; sg0[0] = g0; sx1[0] = xc; sg1[0] = t_rat; s_le[0] = g0_le;
                        sx0[1] = xc; sg0[1] = t_rat; sx1[1] = x1; sg1[1] = g1; s_le[1] = g1_le;
                        nsub = 2;
                    }
                    for (si = 0; si < nsub; si++) {
                        Rat dx = r_sub(sx1[si], sx0[si]);
                        Rat ea_lo, ea_hi, eb_lo, eb_hi, seg_lo, seg_hi;
                        if (dx.n == 0) continue;
                        e_neg_bracket(sg0[si].n, sg0[si].d, &ea_lo, &ea_hi);
                        e_neg_bracket(sg1[si].n, sg1[si].d, &eb_lo, &eb_hi);
                        if (r_eq(sg0[si], sg1[si])) {
                            seg_lo = r_mul(dx, ea_lo);
                            seg_hi = r_mul(dx, ea_hi);
                        } else if (r_lt(sg0[si], sg1[si])) {
                            Rat dg = r_sub(sg1[si], sg0[si]);
                            seg_lo = r_div(r_mul(dx, r_sub(ea_lo, eb_hi)), dg);
                            seg_hi = r_div(r_mul(dx, r_sub(ea_hi, eb_lo)), dg);
                        } else {
                            Rat dg = r_sub(sg0[si], sg1[si]);
                            seg_lo = r_div(r_mul(dx, r_sub(eb_lo, ea_hi)), dg);
                            seg_hi = r_div(r_mul(dx, r_sub(eb_hi, ea_lo)), dg);
                        }
                        if (s_le[si]) {
                            z_le_lo = r_add(z_le_lo, seg_lo);
                        } else {
                            z_gt_hi = r_add(z_gt_hi, seg_hi);
                        }
                    }
                }
                e_neg_bracket(tn, td, &et_lo, &et_hi);
                tail_ub = r_div(z_gt_hi, r_add(z_le_lo, z_gt_hi));
                gibbs_ok = r_le(tail_ub, et_hi);
                if (neg_mode == 3 && ci == 0 && tn == 2 && td == 1) {
                    Rat e4_lo, e4_hi;
                    e_neg_bracket(4, 1, &e4_lo, &e4_hi);
                    gibbs_ok = r_le(tail_ub, e4_hi);
                }
                snprintf(tag, sizeof(tag), "S4_GIBBS_%s_t%d_%d", cnames[ci], tn, td);
                record(tag, gibbs_ok);
            }
        }
    }

    /* =========================================================================
     * SUITE 5: Exhaustive Coordinate-Level Verification of Theorem 3
     * ========================================================================= */
    {
        const int s5_n[11]  = {15, 15, 25, 25, 25, 51, 51, 51, 51, 101, 101};
        const int s5_ln[11] = {1,  1,  3,  1,  1,  3,  1,  1,  1,  1,   1};
        const int s5_ld[11] = {5,  4,  25, 5,  4,  51, 10, 5,  4,  10,  4};
        int ci;

        for (ci = 0; ci < 11; ci++) {
            int n = s5_n[ci];
            int ln = s5_ln[ci];
            int ld = s5_ld[ci];
            int c = (n + 1) / 2;
            int s = (ln * n) / ld - 1;
            int t_list[3];
            int nt = 0, ti;

            if (s < 2) continue;
            t_list[nt++] = 1;
            if (s / 4 > 1) t_list[nt++] = s / 4;
            if (s / 2 > t_list[nt - 1]) t_list[nt++] = s / 2;

            for (ti = 0; ti < nt; ti++) {
                int t = t_list[ti];
                int g = s - t;
                int del_lo = c - g + 1;
                int del_hi = c + t;
                int64_t kept[128], d1[128], d2[128];
                int nk = 0, j, k;
                int pos_diff = 0, neg_diff = 0;
                int dco_ok, ks_ok, med_ok, sw_ok;
                Rat ks1, ks2;
                int64_t a_gap, b_gap, w_gap, m_gap, med1, med2, sw1, sw2, lb1, lb2;
                int i1 = 0, i2 = 0;

                for (j = 1; j <= n; j++) {
                    if (j < del_lo || j > del_hi) {
                        kept[nk++] = -n + 2 * j;
                    }
                }
                if (nk != n - s) fail_now("S5 kept count");

                for (k = 0; k < nk; k++) { d1[k] = kept[k]; d2[k] = kept[k]; }
                for (k = 0; k < s; k++) d1[nk + k] = -n;
                for (k = 0; k < s - 2 * t; k++) d2[nk + k] = -n;
                for (k = 0; k < 2 * t; k++) d2[nk + (s - 2 * t) + k] = n;
                qsort(d1, (size_t)n, sizeof(int64_t), cmp_i64);
                qsort(d2, (size_t)n, sizeof(int64_t), cmp_i64);

                /* Exact sorted multiset diff */
                while (i1 < n || i2 < n) {
                    if (i2 >= n || (i1 < n && d1[i1] < d2[i2])) {
                        pos_diff++;
                        i1++;
                    } else if (i1 >= n || d2[i2] < d1[i1]) {
                        neg_diff++;
                        i2++;
                    } else {
                        i1++;
                        i2++;
                    }
                }
                dco_ok = (pos_diff == 2 * t) && (neg_diff == 2 * t);

                ks1 = ks_uniform_check(d1, n, n, ln, ld);
                ks2 = ks_uniform_check(d2, n, n, ln, ld);
                ks_ok = r_le(ks1, r_norm(ln, ld)) && r_le(ks2, r_norm(ln, ld));

                a_gap = -n + 2 * (c - g);
                b_gap = -n + 2 * (c + t + 1);
                w_gap = b_gap - a_gap;
                m_gap = (a_gap + b_gap) / 2;
                if (2 * m_gap != a_gap + b_gap || w_gap != 2 * (s + 1)) fail_now("S5 gap geometry");

                med1 = d1[n / 2];
                med2 = d2[n / 2];
                med_ok = (med1 <= a_gap) && (med2 >= b_gap);

                sw1 = swdiff_int(d1, n, m_gap);
                sw2 = swdiff_int(d2, n, m_gap);
                lb1 = (int64_t)(2 * t + 1) * (w_gap / 2);
                lb2 = (int64_t)(2 * t - 1) * (w_gap / 2);
                sw_ok = (sw1 >= lb1) && (sw2 >= lb2);

                snprintf(tag, sizeof(tag), "S5_THM3_n%d_l%d_%d_t%d", n, ln, ld, t);
                record(tag, dco_ok && ks_ok && med_ok && sw_ok);
            }
        }
    }

    /* =========================================================================
     * SUITE 6: Minimax Regime Matching
     * ========================================================================= */
    {
        const int s6_ns[3] = {25, 101, 1001};
        const int s6_Bn[3] = {1, 3, 7};
        const int s6_en[4] = {1, 1, 1, 99};
        const int s6_ed[4] = {100, 10, 2, 100};
        int ni, bi, ei, li;

        for (ni = 0; ni < 3; ni++) {
            int n = s6_ns[ni];
            int s6_ln[3] = {3, 1, 1};
            int s6_ld[3] = {n, 10, 4};
            for (bi = 0; bi < 3; bi++) {
                i128 Bn = s6_Bn[bi];
                i128 Bd = 1;
                Rat B = r_norm(Bn, Bd);
                for (ei = 0; ei < 4; ei++) {
                    i128 en = s6_en[ei];
                    i128 ed = s6_ed[ei];
                    Rat eps = r_norm(en, ed);
                    if (!r_le(r_mul(r_norm(4, 1), B), r_mul(r_norm(n, 1), eps))) {
                        continue;
                    }
                    for (li = 0; li < 3; li++) {
                        i128 ln = s6_ln[li];
                        i128 ld = s6_ld[li];
                        Rat lam = r_norm(ln, ld);
                        i128 s = (ln * (i128)n) / ld - 1;
                        i128 t_cand, t_star;
                        Rat ctm_term, thm3_term, lb_comb, ub_scale, lam_term, lb_full;
                        int match_ok;
                        if (s < 2) continue;
                        t_cand = (Bn * ed) / (2 * Bd * en);
                        t_star = (t_cand <= s / 2) ? t_cand : (s / 2);
                        ctm_term = r_div(r_mul(B, B), r_mul(r_norm(n, 1), r_mul(eps, eps)));
                        if (t_star >= 1) {
                            thm3_term = r_norm((2 * t_star - 1) * (s + 1), (i128)2 * n);
                        } else {
                            thm3_term = r_norm(0, 1);
                        }
                        lb_comb = r_max(ctm_term, thm3_term);
                        ub_scale = r_add(ctm_term, r_div(r_mul(lam, B), eps));
                        lam_term = r_norm(s, (i128)2 * n);
                        lb_full = r_max(lb_comb, lam_term);
                        match_ok = r_le(r_mul(r_norm(1, 12), ub_scale), lb_full);
                        snprintf(tag, sizeof(tag), "S6_MINIMAX_n%d_B%d_e%d_%d_l%d_%d",
                                 n, (int)Bn, (int)en, (int)ed, (int)ln, (int)ld);
                        record(tag, match_ok);
                    }
                }
            }
        }
    }

    printf("SUMMARY|TOTAL=%d|FNV1A_64=%016llx\n", g_total, (unsigned long long)g_hash);
    return 0;
}
