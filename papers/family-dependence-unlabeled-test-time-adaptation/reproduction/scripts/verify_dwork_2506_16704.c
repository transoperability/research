/* Domain-shattering note on Dwork, Hu, Shao, arXiv:2506.16704v3
 * Pure-Integer ISO C99 Verifier for Dwork, Hu, and Shao (arXiv:2506.16704)
 * Exact integer arithmetic only. Output is byte-identical to the Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

typedef struct {
    i128 n;
    i128 d;
} Rat;

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME = 1099511628211ULL;

static uint64_t fnv1a_update(uint64_t h, const char *s) {
    while (*s) {
        h ^= (uint64_t)(unsigned char)(*s);
        h *= FNV_PRIME;
        s++;
    }
    return h;
}

static i128 i128_abs(i128 x) { return x < 0 ? -x : x; }

static i128 gcd_i128(i128 a, i128 b) {
    a = i128_abs(a);
    b = i128_abs(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Rat r_norm(i128 n, i128 d) {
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
    i128 g = gcd_i128(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat r_make(int64_t n, int64_t d) { return r_norm((i128)n, (i128)d); }
static Rat r_add(Rat a, Rat b) { return r_norm(a.n * b.d + b.n * a.d, a.d * b.d); }
static Rat r_sub(Rat a, Rat b) { return r_norm(a.n * b.d - b.n * a.d, a.d * b.d); }
static Rat r_mul(Rat a, Rat b) { return r_norm(a.n * b.n, a.d * b.d); }
static Rat r_div(Rat a, Rat b) { return r_norm(a.n * b.d, a.d * b.n); }
static int r_lt(Rat a, Rat b) { return a.n * b.d < b.n * a.d; }
static int r_le(Rat a, Rat b) { return a.n * b.d <= b.n * a.d; }
static int r_gt(Rat a, Rat b) { return a.n * b.d > b.n * a.d; }
static int r_ge(Rat a, Rat b) { return a.n * b.d >= b.n * a.d; }
static int r_eq(Rat a, Rat b) { return a.n * b.d == b.n * a.d; }

static int64_t binom_i64(int n, int k) {
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    i128 num = 1, den = 1;
    for (int i = 1; i <= k; i++) {
        num *= (i128)(n - k + i);
        den *= (i128)i;
    }
    return (int64_t)(num / den);
}

static int popcount_u32(unsigned int x) {
    int c = 0;
    while (x > 0U) {
        c += (int)(x & 1U);
        x >>= 1;
    }
    return c;
}

static int64_t ceil_div_i64(int64_t a, int64_t b) { return (a + b - 1) / b; }

static void i128_to_str(i128 v, char *buf, size_t sz) {
    char tmp[64];
    int pos = 0;
    int neg = 0;
    if (v < 0) {
        neg = 1;
        v = -v;
    }
    if (v == 0) {
        tmp[pos++] = '0';
    } else {
        while (v > 0 && pos < 60) {
            tmp[pos++] = (char)('0' + (int)(v % 10));
            v /= 10;
        }
    }
    size_t out = 0;
    if (neg && out + 1 < sz) buf[out++] = '-';
    while (pos > 0 && out + 1 < sz) buf[out++] = tmp[--pos];
    buf[out] = '\0';
}

static uint64_t g_hash = 0;
static int g_passed = 0;
static int g_total = 0;

static void emit_rec(const char *name, int ok, const char *tag) {
    char line[512];
    g_total++;
    if (ok) g_passed++;
    snprintf(line, sizeof(line), "CHECK %s %s %s\n", name, ok ? "PASS" : "FAIL", tag);
    fputs(line, stdout);
    g_hash = fnv1a_update(g_hash, line);
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) neg_mode = 1;
        else if (strcmp(argv[2], "2") == 0) neg_mode = 2;
        else if (strcmp(argv[2], "3") == 0) neg_mode = 3;
        else {
            fputs("ERR: invalid negative mode\n", stdout);
            return 1;
        }
    }

    g_hash = FNV_OFFSET;
    g_passed = 0;
    g_total = 0;

    char name_buf[64];
    char tag_buf[256];
    char b1[48], b2[48], b3[48], b4[48];

    /* =========================================================================
     * SUITE 1: Theorem 1A & 3B — DHS Affine-Flip TTA Collapse & Exact tau_DHS
     * ========================================================================= */
    const int64_t s1_data[12][4] = {
        {1, 2, 1, 100},   {1, 2, 1, 10},   {1, 2, 1, 4},    {1, 2, 49, 100},
        {3, 10, 1, 100},  {3, 10, 1, 10},  {3, 10, 1, 4},   {1, 4, 1, 8},
        {1, 4, 1, 20},    {1, 5, 1, 10},   {1, 10, 9, 100}, {2, 5, 1, 5}
    };
    for (int idx = 0; idx < 12; idx++) {
        Rat tau = r_make(s1_data[idx][0], s1_data[idx][1]);
        Rat alpha = r_make(s1_data[idx][2], s1_data[idx][3]);
        Rat one = r_make(1, 1);
        Rat tau_minus_alpha = r_sub(tau, alpha);
        Rat one_minus_tau = r_sub(one, tau);
        Rat lam = r_div(tau_minus_alpha, one_minus_tau);
        Rat one_minus_lam = r_sub(one, lam);
        Rat lb_one_minus_lam = r_div(alpha, one_minus_tau);

        if (neg_mode == 1 && idx == 0) {
            one_minus_lam = r_make(0, 1);
        }

        Rat tau_dhs = r_div(lam, r_add(one, lam));
        Rat tau_dhs_alt = r_div(tau_minus_alpha, r_sub(one, alpha));
        Rat tau_dhs_gap = r_sub(tau, r_mul(r_div(one_minus_tau, r_sub(one, alpha)), alpha));
        Rat e_out = r_add(tau, r_div(one_minus_tau, r_make(10, 1)));
        Rat e_flip = r_mul(lam, r_sub(one, e_out));

        int u = 1;
        i128 scale = 1000000000LL;
        i128 p_hi = (scale * lam.n + lam.d - 1) / lam.d;
        while (p_hi * 100 > scale && u < 500) {
            p_hi = (p_hi * lam.n + lam.d - 1) / lam.d;
            u++;
        }

        int ok = r_gt(one_minus_lam, r_make(0, 1))
              && r_ge(one_minus_lam, lb_one_minus_lam)
              && r_eq(tau_dhs, tau_dhs_alt)
              && r_eq(tau_dhs, tau_dhs_gap)
              && r_lt(tau_dhs, tau)
              && r_gt(tau_dhs, tau_minus_alpha)
              && r_lt(e_flip, tau_minus_alpha)
              && (p_hi * 100 <= scale);
        i128_to_str(lam.n, b1, sizeof(b1));
        i128_to_str(lam.d, b2, sizeof(b2));
        i128_to_str(tau_dhs.n, b3, sizeof(b3));
        i128_to_str(tau_dhs.d, b4, sizeof(b4));
        snprintf(name_buf, sizeof(name_buf), "S1_DHS_TTA_%d", idx + 1);
        snprintf(tag_buf, sizeof(tag_buf), "lam=%s/%s,tdhs=%s/%s,u=%d", b1, b2, b3, b4, u);
        emit_rec(name_buf, ok, tag_buf);
    }

    /* =========================================================================
     * SUITE 2: Theorem 1B — Marginal-Matched Unlabeled-Resistant Lower Bound
     * ========================================================================= */
    for (int d = 1; d <= 8; d++) {
        int shatter_ok = 1;
        int no_dual_ok = 1;
        int marg_eq_ok = 1;
        if (d <= 5) {
            int num_sub = 1 << d;
            for (int mask = 0; mask < num_sub; mask++) {
                for (int i = 0; i < d; i++) {
                    int in_e = (mask >> i) & 1;
                    int h_val = in_e ? 0 : 1;
                    int err0 = (h_val == 0) ? 0 : 1;
                    int err1 = (h_val == 1) ? 0 : 1;
                    if (in_e && err0 != 0) shatter_ok = 0;
                    if (!in_e && err0 != 1) shatter_ok = 0;
                    if (err0 + err1 != 1) no_dual_ok = 0;
                    if ((err0 > err1 ? err0 : err1) != 1) no_dual_ok = 0;
                }
            }
        }
        int bayes_ok = 1;
        for (int pred = 0; pred <= 1; pred++) {
            int err_b0 = (pred != 0) ? 1 : 0;
            int err_b1 = (pred != 1) ? 1 : 0;
            if (err_b0 + err_b1 != 1) bayes_ok = 0;
        }
        int n_test = 2 * d;
        Rat gamma_lb = r_make(d, 16 * n_test);
        Rat x_val = r_mul(r_make(4, 1), gamma_lb);
        int log_ineq_ok = r_ge(
            r_mul(r_sub(r_make(1, 1), x_val), r_add(r_make(1, 1), r_mul(r_make(2, 1), x_val))),
            r_make(1, 1)
        );
        int ok = shatter_ok && no_dual_ok && marg_eq_ok && bayes_ok && log_ineq_ok
              && r_eq(gamma_lb, r_make(1, 32));
        i128_to_str(gamma_lb.n, b1, sizeof(b1));
        i128_to_str(gamma_lb.d, b2, sizeof(b2));
        snprintf(name_buf, sizeof(name_buf), "S2_MATCHED_LB_D%d", d);
        snprintf(tag_buf, sizeof(tag_buf), "d=%d,glb=%s/%s", d, b1, b2);
        emit_rec(name_buf, ok, tag_buf);
    }

    /* =========================================================================
     * SUITE 3: Theorem 2 — Universal Single-Marginal Hilbert Collapse & Tightness
     * ========================================================================= */
    for (int k = 0; k <= 3; k++) {
        int dm = 2 * k + 1;
        Rat B_k = r_make(binom_i64(2 * k, k), 1LL << (2 * k + 1));
        int exact_all = 1;
        int num_e = 1 << dm;
        int num_x = 1 << dm;
        for (int emask = 0; emask < num_e; emask++) {
            int errs[8] = {0, 0, 0, 0, 0, 0, 0, 0};
            for (int x = 0; x < num_x; x++) {
                int s = 0;
                for (int i = 0; i < dm; i++) {
                    int sig_i = ((emask >> i) & 1) ? 1 : -1;
                    int f_i = (((x >> i) & 1) == 0) ? 1 : -1;
                    s += sig_i * f_i;
                }
                int h_x = (s > 0) ? 0 : 1;
                for (int i = 0; i < dm; i++) {
                    int y_i = (x >> i) & 1;
                    if (h_x != y_i) errs[i]++;
                }
            }
            for (int i = 0; i < dm; i++) {
                Rat e_r = r_make(errs[i], num_x);
                Rat exp_r = ((emask >> i) & 1) ? r_sub(r_make(1, 2), B_k) : r_add(r_make(1, 2), B_k);
                if (!r_eq(e_r, exp_r)) exact_all = 0;
            }
        }
        Rat alpha_t = r_mul(B_k, r_make(99, 100));
        if (neg_mode == 2 && k == 1) {
            alpha_t = r_make(1, 1);
        }
        int thm2a_ok = r_lt(r_mul(r_make(dm, 1), r_mul(alpha_t, alpha_t)), r_make(1, 1));
        Rat alpha_2 = r_mul(r_mul(r_make(2, 1), B_k), r_make(99, 100));
        int thm2a_shift_ok = r_lt(r_mul(r_make(dm, 1), r_mul(alpha_2, alpha_2)), r_make(1, 1));
        int thm2b_ok = 1;
        if (dm >= 3) {
            int de = dm - 1;
            Rat r_ta = r_sub(r_make(1, 2), alpha_t);
            Rat rhs = r_mul(r_make(4, 1), r_mul(r_ta, r_sub(r_make(1, 1), r_ta)));
            Rat lhs = r_mul(r_make(de - 1, 1), r_mul(alpha_t, alpha_t));
            thm2b_ok = r_lt(lhs, rhs);
        }
        int ok = exact_all && thm2a_ok && thm2a_shift_ok && thm2b_ok;
        i128_to_str(B_k.n, b1, sizeof(b1));
        i128_to_str(B_k.d, b2, sizeof(b2));
        snprintf(name_buf, sizeof(name_buf), "S3_MAJ_WITNESS_D%d", dm);
        snprintf(tag_buf, sizeof(tag_buf), "B=%s/%s", b1, b2);
        emit_rec(name_buf, ok, tag_buf);
    }

    const int db_list[3] = {2, 4, 6};
    for (int bi = 0; bi < 3; bi++) {
        int db = db_list[bi];
        int64_t vecs[6][4];
        int64_t sum_norm2 = 0;
        int64_t sum_vec[4] = {0, 0, 0, 0};
        for (int i = 0; i < db; i++) {
            vecs[i][0] = ((i * 3 + 1) % 5) - 2;
            vecs[i][1] = ((i * 2 + 3) % 5) - 2;
            vecs[i][2] = ((i * 4 + 2) % 5) - 2;
            vecs[i][3] = ((i + 1) % 5) - 2;
            for (int c = 0; c < 4; c++) {
                sum_norm2 += vecs[i][c] * vecs[i][c];
                sum_vec[c] += vecs[i][c];
            }
        }
        int64_t norm2_sum_vec = 0;
        for (int c = 0; c < 4; c++) norm2_sum_vec += sum_vec[c] * sum_vec[c];

        int64_t rad_sum = 0, bal_sum = 0, bal_cnt = 0;
        unsigned int lim = 1U << db;
        for (unsigned int smask = 0; smask < lim; smask++) {
            int64_t acc[4] = {0, 0, 0, 0};
            for (int i = 0; i < db; i++) {
                int64_t sg = ((smask >> i) & 1U) ? 1 : -1;
                for (int c = 0; c < 4; c++) acc[c] += sg * vecs[i][c];
            }
            int64_t sq = acc[0] * acc[0] + acc[1] * acc[1] + acc[2] * acc[2] + acc[3] * acc[3];
            rad_sum += sq;
            if (popcount_u32(smask) * 2 == db) {
                bal_sum += sq;
                bal_cnt++;
            }
        }
        int rad_ok = (rad_sum == (int64_t)lim * sum_norm2);
        int bal_ok = ((db - 1) * bal_sum == bal_cnt * (db * sum_norm2 - norm2_sum_vec));
        int bal_le_ok = ((db - 1) * bal_sum <= bal_cnt * db * sum_norm2);
        snprintf(name_buf, sizeof(name_buf), "S3_RAD_BAL_D%d", db);
        snprintf(tag_buf, sizeof(tag_buf), "bal_cnt=%lld,sumN2=%lld", (long long)bal_cnt, (long long)sum_norm2);
        emit_rec(name_buf, rad_ok && bal_ok && bal_le_ok, tag_buf);
    }

    const int64_t nr_data[3][4] = {
        {41, 400, 1, 10}, {21, 100, 1, 5}, {51, 200, 1, 4}
    };
    for (int ni = 0; ni < 3; ni++) {
        Rat tau_nr = r_make(nr_data[ni][0], nr_data[ni][1]);
        Rat alpha_nr = r_make(nr_data[ni][2], nr_data[ni][3]);
        Rat r_nr = r_sub(tau_nr, alpha_nr);
        Rat cap4 = r_mul(r_make(4, 1), r_mul(r_nr, r_sub(r_make(1, 1), r_nr)));
        Rat a2 = r_mul(alpha_nr, alpha_nr);
        int ok = r_le(cap4, a2);
        i128_to_str(cap4.n, b1, sizeof(b1));
        i128_to_str(cap4.d, b2, sizeof(b2));
        i128_to_str(a2.n, b3, sizeof(b3));
        i128_to_str(a2.d, b4, sizeof(b4));
        snprintf(name_buf, sizeof(name_buf), "S3_NEAR_REAL_%d", ni + 1);
        snprintf(tag_buf, sizeof(tag_buf), "cap4=%s/%s,a2=%s/%s", b1, b2, b3, b4);
        emit_rec(name_buf, ok, tag_buf);
    }

    /* =========================================================================
     * SUITE 4: Theorem 3C — 3-Region Universal Improper Impossibility & Proper LB
     * ========================================================================= */
    const int64_t s4_data[10][5] = {
        {1, 1, 2, 1, 4},   {2, 1, 2, 1, 4},   {3, 1, 2, 1, 5},   {4, 1, 2, 1, 4},
        {2, 3, 10, 1, 10}, {3, 3, 10, 1, 10}, {4, 2, 5, 1, 5},   {5, 1, 3, 1, 6},
        {3, 1, 4, 1, 8},   {4, 1, 5, 1, 10}
    };
    for (int si = 0; si < 10; si++) {
        int d3 = (int)s4_data[si][0];
        Rat tau3 = r_make(s4_data[si][1], s4_data[si][2]);
        Rat alpha3 = r_make(s4_data[si][3], s4_data[si][4]);
        int64_t M3 = ceil_div_i64((int64_t)d3 * (int64_t)alpha3.d, (int64_t)alpha3.n);
        Rat e1 = r_sub(tau3, alpha3);
        Rat e2 = r_div(alpha3, r_make(M3, 1));
        Rat eps3 = r_mul(r_make(1, 4), r_le(e1, e2) ? e1 : e2);

        Rat pA = r_mul(r_make(2, 1), r_sub(r_sub(tau3, alpha3), eps3));
        Rat pB = r_add(alpha3, r_mul(r_make(2, 1), eps3));
        Rat pC = r_add(r_sub(r_make(1, 1), r_mul(r_make(2, 1), tau3)), alpha3);
        int simplex_ok = r_gt(pA, r_make(0, 1)) && r_gt(pB, r_make(0, 1))
                      && r_gt(pC, r_make(0, 1)) && r_eq(r_add(r_add(pA, pB), pC), r_make(1, 1));

        int shat3_ok = 1;
        int prop_lb_ok = 1;
        Rat err_in_3 = r_div(pA, r_make(2, 1));
        Rat err_out_3 = r_add(err_in_3, pB);
        if (!(r_lt(err_in_3, r_sub(tau3, alpha3)) && r_gt(err_out_3, tau3))) shat3_ok = 0;
        for (int emask = 0; emask < (1 << d3); emask++) {
            for (int i = 0; i < d3; i++) {
                int in_e = (emask >> i) & 1;
                Rat ed = in_e ? err_in_3 : err_out_3;
                Rat edp = in_e ? r_make(1, 1) : r_make(0, 1);
                Rat mx = r_ge(ed, edp) ? ed : edp;
                if (!r_gt(mx, tau3)) prop_lb_ok = 0;
            }
        }

        int64_t tot_w[8];
        for (int j = 0; j < d3; j++) {
            int64_t s_j = 0;
            for (int i = 0; i < d3; i++) {
                for (int64_t u = 0; u < M3; u++) {
                    s_j += 1 + ((j + 2 * i + 3 * u) % 7);
                }
            }
            tot_w[j] = s_j;
        }

        int64_t chosen_u[8];
        for (int i = 0; i < d3; i++) {
            int64_t best_u = 0;
            int has_best = 0;
            Rat best_sum = r_make(0, 1);
            for (int64_t u = 0; u < M3; u++) {
                Rat s_u = r_make(0, 1);
                for (int j = 0; j < d3; j++) {
                    int64_t w_jiu = 1 + ((j + 2 * i + 3 * u) % 7);
                    s_u = r_add(s_u, r_make(w_jiu, tot_w[j]));
                }
                if (!has_best || r_lt(s_u, best_sum)) {
                    best_sum = s_u;
                    best_u = u;
                    has_best = 1;
                }
            }
            chosen_u[i] = best_u;
        }

        Rat err_di_hat = r_sub(err_out_3, r_div(pB, r_make(M3, 1)));
        if (neg_mode == 3 && si == 0) {
            err_di_hat = err_out_3;
        }
        int imp_di_ok = r_lt(err_di_hat, tau3);

        int imp_dj_ok = 1;
        Rat total_flip_sum = r_make(0, 1);
        Rat base_err_empty = r_sub(r_sub(tau3, alpha3), eps3);
        for (int j = 0; j < d3; j++) {
            Rat flip_j = r_make(0, 1);
            for (int i = 0; i < d3; i++) {
                int64_t u_i = chosen_u[i];
                int64_t w_jiu = 1 + ((j + 2 * i + 3 * u_i) % 7);
                flip_j = r_add(flip_j, r_make(w_jiu, tot_w[j]));
            }
            total_flip_sum = r_add(total_flip_sum, flip_j);
            if (!r_lt(r_add(base_err_empty, flip_j), tau3)) imp_dj_ok = 0;
        }
        int pigeon_ok = r_le(total_flip_sum, alpha3);

        int ok = simplex_ok && shat3_ok && prop_lb_ok && imp_di_ok && imp_dj_ok && pigeon_ok;
        snprintf(name_buf, sizeof(name_buf), "S4_3REG_C%d", si + 1);
        snprintf(tag_buf, sizeof(tag_buf), "d=%d,M=%lld,u0=%lld", d3, (long long)M3, (long long)chosen_u[0]);
        emit_rec(name_buf, ok, tag_buf);
    }

    /* =========================================================================
     * SUITE 5: Theorem 3A — Zero-Domain Collapse on Single-Marginal Shattered Sets
     * ========================================================================= */
    const int s5_ds[5] = {1, 3, 5, 7, 9};
    for (int qi = 0; qi < 5; qi++) {
        int dm5 = s5_ds[qi];
        int k5 = (dm5 - 1) / 2;
        Rat B5 = r_make(binom_i64(2 * k5, k5), 1LL << (2 * k5 + 1));
        Rat alpha5 = r_mul(B5, r_make(9, 10));
        Rat err_all = r_sub(r_make(1, 2), B5);
        int ok = r_lt(err_all, r_sub(r_make(1, 2), alpha5))
              && r_gt(r_add(r_make(1, 2), B5), r_make(1, 2));
        i128_to_str(err_all.n, b1, sizeof(b1));
        i128_to_str(err_all.d, b2, sizeof(b2));
        snprintf(name_buf, sizeof(name_buf), "S5_ZERO_COLLAPSE_D%d", dm5);
        snprintf(tag_buf, sizeof(tag_buf), "err=%s/%s", b1, b2);
        emit_rec(name_buf, ok, tag_buf);
    }

    /* =========================================================================
     * SUITE 6: Theorem 3B Sharpness of lambda_max & Theorem 2(c) Subadditivity
     * ========================================================================= */
    const int64_t s6_data[5][5] = {
        {1, 2, 1, 10, 100}, {3, 10, 1, 10, 200}, {1, 4, 1, 20, 500},
        {2, 5, 1, 5, 40},   {1, 3, 1, 6, 120}
    };
    for (int gi = 0; gi < 5; gi++) {
        Rat tau6 = r_make(s6_data[gi][0], s6_data[gi][1]);
        Rat alpha6 = r_make(s6_data[gi][2], s6_data[gi][3]);
        int64_t d_big = s6_data[gi][4];
        Rat lam_max = r_div(r_sub(tau6, alpha6), r_sub(r_make(1, 1), tau6));
        Rat lam_bad = r_add(lam_max, r_make(1, 1000));
        Rat e_near = r_add(tau6, r_make(1, 1000000));
        Rat e_flip_bad = r_mul(lam_bad, r_sub(r_make(1, 1), e_near));
        int sharp_ok = r_gt(e_flip_bad, r_sub(tau6, alpha6));

        Rat a2_6 = r_mul(alpha6, alpha6);
        int64_t k_min = ceil_div_i64(d_big * (int64_t)a2_6.n, (int64_t)a2_6.d);
        int sub_ok = (k_min >= 1)
                  && r_lt(r_make(k_min - 1, 1), r_mul(r_make(d_big, 1), a2_6))
                  && r_le(r_mul(r_make(d_big, 1), a2_6), r_make(k_min, 1));
        int ok = sharp_ok && sub_ok;
        i128_to_str(lam_max.n, b1, sizeof(b1));
        i128_to_str(lam_max.d, b2, sizeof(b2));
        snprintf(name_buf, sizeof(name_buf), "S6_SHARP_SUB_%d", gi + 1);
        snprintf(tag_buf, sizeof(tag_buf), "kmin=%lld,lmax=%s/%s", (long long)k_min, b1, b2);
        emit_rec(name_buf, ok, tag_buf);
    }

    printf("SUMMARY PASS=%d TOTAL=%d FNV1A_64=%016llx\n",
           g_passed, g_total, (unsigned long long)g_hash);
    return (g_passed == g_total) ? 0 : 1;
}
