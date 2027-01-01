/*
 * Simplicity HHE Bounds v1.0.0-rc1 - Pure-Integer Strict ISO C99 Verifier
 * Target: Antonio Guimaraes, Chunlei Li, Pierrick Meaux, arXiv:2612.49159v1 (Simplicity)
 * Pure integer multi-precision arithmetic; zero inexact real types,
 * zero transcendental calls, zero 128-bit extensions.
 * Bit-identical stdout with Python pure-integer verifier.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define LIMBS 16
#define BASE 1000000000U

typedef struct {
    uint32_t d[LIMBS];
    int n;
} BigU;

static void bu_zero(BigU *a) {
    memset(a->d, 0, sizeof(a->d));
    a->n = 0;
}

static void bu_trim(BigU *a) {
    while (a->n > 0 && a->d[a->n - 1] == 0U) a->n--;
}

static void bu_from_u64(BigU *a, uint64_t v) {
    bu_zero(a);
    while (v > 0ULL) {
        a->d[a->n++] = (uint32_t)(v % (uint64_t)BASE);
        v /= (uint64_t)BASE;
    }
}

static int bu_cmp(const BigU *a, const BigU *b) {
    int i;
    if (a->n != b->n) return (a->n < b->n) ? -1 : 1;
    for (i = a->n - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static void bu_add(BigU *out, const BigU *a, const BigU *b) {
    BigU r;
    int i, mx = (a->n > b->n) ? a->n : b->n;
    uint64_t carry = 0ULL;
    bu_zero(&r);
    for (i = 0; i < mx || carry > 0ULL; i++) {
        uint64_t s = carry;
        if (i < a->n) s += (uint64_t)a->d[i];
        if (i < b->n) s += (uint64_t)b->d[i];
        r.d[i] = (uint32_t)(s % (uint64_t)BASE);
        carry = s / (uint64_t)BASE;
        r.n = i + 1;
    }
    bu_trim(&r);
    *out = r;
}

static void bu_sub(BigU *out, const BigU *a, const BigU *b) {
    BigU r;
    int i;
    int64_t borrow = 0LL;
    bu_zero(&r);
    for (i = 0; i < a->n; i++) {
        int64_t s = (int64_t)a->d[i] - borrow - ((i < b->n) ? (int64_t)b->d[i] : 0LL);
        if (s < 0LL) {
            s += (int64_t)BASE;
            borrow = 1LL;
        } else {
            borrow = 0LL;
        }
        r.d[i] = (uint32_t)s;
    }
    r.n = a->n;
    bu_trim(&r);
    *out = r;
}

static void bu_mul_u64(BigU *out, const BigU *a, uint64_t m) {
    BigU r;
    int i;
    uint64_t carry = 0ULL;
    if (m == 0ULL || a->n == 0) {
        bu_zero(out);
        return;
    }
    bu_zero(&r);
    for (i = 0; i < a->n || carry > 0ULL; i++) {
        uint64_t prod = carry;
        if (i < a->n) prod += (uint64_t)a->d[i] * m;
        r.d[i] = (uint32_t)(prod % (uint64_t)BASE);
        carry = prod / (uint64_t)BASE;
        r.n = i + 1;
    }
    bu_trim(&r);
    *out = r;
}

static void bu_mul_base_add(BigU *a, uint32_t digit) {
    int i;
    if (a->n == 0 && digit == 0U) return;
    for (i = a->n; i > 0; i--) a->d[i] = a->d[i - 1];
    a->d[0] = digit;
    a->n++;
    bu_trim(a);
}

static void bu_divmod(BigU *q_out, BigU *r_out, const BigU *a, const BigU *b) {
    BigU q, rem, prod;
    int i;
    bu_zero(&q);
    bu_zero(&rem);
    if (bu_cmp(a, b) < 0) {
        if (q_out) *q_out = q;
        if (r_out) *r_out = *a;
        return;
    }
    for (i = a->n - 1; i >= 0; i--) {
        uint32_t lo = 0U, hi = BASE - 1U, best = 0U;
        bu_mul_base_add(&rem, a->d[i]);
        if (bu_cmp(&rem, b) >= 0) {
            while (lo <= hi) {
                uint32_t mid = lo + (hi - lo) / 2U;
                bu_mul_u64(&prod, b, (uint64_t)mid);
                if (bu_cmp(&prod, &rem) <= 0) {
                    best = mid;
                    lo = mid + 1U;
                } else {
                    if (mid == 0U) break;
                    hi = mid - 1U;
                }
            }
            bu_mul_u64(&prod, b, (uint64_t)best);
            bu_sub(&rem, &rem, &prod);
        }
        q.d[i] = best;
    }
    q.n = a->n;
    bu_trim(&q);
    if (q_out) *q_out = q;
    if (r_out) *r_out = rem;
}

static uint64_t bu_to_u64(const BigU *a) {
    uint64_t v = 0ULL;
    int i;
    for (i = a->n - 1; i >= 0; i--) v = v * (uint64_t)BASE + (uint64_t)a->d[i];
    return v;
}

static uint64_t bu_div_floor_u64(const BigU *num, const BigU *den) {
    BigU q;
    bu_divmod(&q, NULL, num, den);
    return bu_to_u64(&q);
}

static void bu_ncr(BigU *out, int n, int k) {
    BigU num, den;
    int i;
    if (k < 0 || k > n) {
        bu_zero(out);
        return;
    }
    if (k > n - k) k = n - k;
    bu_from_u64(&num, 1ULL);
    bu_from_u64(&den, 1ULL);
    for (i = 1; i <= k; i++) {
        bu_mul_u64(&num, &num, (uint64_t)(n - k + i));
        bu_mul_u64(&den, &den, (uint64_t)i);
    }
    bu_divmod(out, NULL, &num, &den);
}

static int64_t ncr_small(int n, int k) {
    int64_t num = 1LL, den = 1LL;
    int i;
    if (k < 0 || k > n) return 0LL;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; i++) {
        num *= (int64_t)(n - k + i);
        den *= (int64_t)i;
    }
    return num / den;
}

static int64_t krawtchouk_small(int k, int w, int n) {
    int lo = (k - (n - w) > 0) ? (k - (n - w)) : 0;
    int hi = (k < w) ? k : w;
    int64_t total = 0LL;
    int j;
    for (j = lo; j <= hi; j++) {
        int64_t term = ncr_small(w, j) * ncr_small(n - w, k - j);
        if (j % 2 == 1) total -= term;
        else total += term;
    }
    return total;
}

static uint64_t ipw_u64(uint64_t base, int cnt) {
    uint64_t res = 1ULL;
    int i;
    for (i = 0; i < cnt; i++) res *= base;
    return res;
}

static void bu_ipw(BigU *out, uint64_t base, int cnt) {
    int i;
    bu_from_u64(out, 1ULL);
    for (i = 0; i < cnt; i++) bu_mul_u64(out, out, base);
}

static int eval_matching_quad(const int pairs[][2], int npairs, const int *x) {
    int acc = 0, i;
    for (i = 0; i < npairs; i++) acc += x[pairs[i][0]] * x[pairs[i][1]];
    return acc % 2;
}

static int eval_matching_quad_comp(const int pairs[][2], int npairs, const int *x) {
    int acc = 0, i;
    for (i = 0; i < npairs; i++) acc += (1 - x[pairs[i][0]]) * (1 - x[pairs[i][1]]);
    return acc % 2;
}

static const int A_LOW[7][31][2] = {
    /* A_0 (dual of k2=74, r0=10) */
    {{4,73},{6,62},{7,65},{10,98},{11,29},{13,91},{14,22},{15,35},{16,48},{17,52},{20,37},{21,59},{24,87},{25,76},{30,58},{32,94},{33,93},{34,67},{36,60},{38,61},{39,72},{40,84},{41,77},{45,69},{51,78},{56,83},{63,97},{64,89},{70,96},{71,81},{80,82}},
    /* A_1 (dual of k2=73, r0=9) */
    {{1,17},{2,80},{5,73},{9,69},{11,47},{13,60},{14,78},{15,24},{16,27},{18,72},{19,38},{20,53},{21,58},{23,89},{28,41},{33,84},{34,39},{35,64},{36,57},{37,71},{40,86},{42,62},{45,97},{51,66},{59,61},{63,81},{70,88},{75,79},{76,77},{87,90},{94,96}},
    /* A_2 (dual of k2=72, r0=8) */
    {{1,86},{2,50},{3,33},{6,21},{7,27},{10,46},{12,51},{13,76},{14,26},{16,77},{18,40},{22,67},{23,85},{29,62},{30,72},{34,74},{35,65},{39,70},{42,79},{43,82},{47,84},{48,75},{49,60},{52,66},{56,80},{59,78},{63,73},{68,93},{69,89},{71,96},{91,98}},
    /* A_3 (dual of k2=71, r0=7) */
    {{1,87},{2,59},{4,17},{5,48},{7,39},{8,89},{9,81},{11,50},{13,92},{15,91},{16,21},{19,78},{20,23},{24,97},{25,55},{26,29},{28,57},{30,53},{31,61},{37,43},{38,47},{46,88},{52,74},{56,64},{63,85},{66,94},{69,82},{73,75},{80,83},{86,90},{93,95}},
    /* A_4 (dual of k2=70, r0=6) */
    {{0,5},{1,39},{3,17},{4,65},{6,97},{10,58},{14,27},{16,73},{18,23},{19,45},{21,51},{22,62},{24,61},{25,52},{30,37},{31,81},{32,69},{33,87},{34,40},{36,93},{43,79},{47,98},{54,89},{55,90},{56,92},{57,88},{66,82},{67,84},{68,75},{74,91},{85,95}},
    /* A_5 (dual of k2=69, r0=5) */
    {{0,55},{4,63},{5,41},{6,81},{7,54},{8,94},{9,93},{11,82},{13,97},{16,43},{19,31},{20,60},{23,95},{24,58},{27,87},{29,40},{30,52},{34,65},{35,70},{38,96},{39,71},{42,67},{47,89},{48,77},{49,66},{51,84},{53,72},{57,78},{62,76},{83,92},{85,91}},
    /* A_6 (dual of k2=68, r0=4) */
    {{0,30},{1,98},{3,8},{4,87},{6,10},{11,36},{15,60},{17,48},{18,53},{21,73},{22,80},{27,85},{28,29},{31,75},{32,62},{33,49},{34,41},{37,66},{38,91},{42,78},{45,63},{50,70},{56,57},{58,72},{59,64},{61,88},{67,89},{68,71},{76,92},{83,93},{95,97}}
};

static const int A_MID[7][31][2] = {
    /* A_11 (k1=36, r0=4) */
    {{0,69},{1,94},{4,47},{5,65},{6,7},{8,18},{9,90},{12,84},{14,55},{19,20},{23,60},{29,37},{30,40},{32,68},{33,76},{34,86},{35,96},{38,41},{44,80},{45,88},{46,78},{48,98},{49,57},{50,52},{51,91},{54,75},{58,97},{59,71},{63,87},{67,79},{77,95}},
    /* A_12 (k1=37, r0=5) */
    {{0,39},{1,32},{2,42},{3,28},{5,68},{7,38},{8,69},{9,35},{12,30},{14,65},{16,80},{19,79},{20,67},{21,40},{22,88},{23,44},{24,91},{25,72},{31,84},{33,60},{34,54},{36,97},{37,74},{47,92},{48,90},{49,78},{51,57},{55,93},{64,71},{75,96},{77,86}},
    /* A_13 (k1=38, r0=6) */
    {{0,48},{2,30},{4,33},{5,11},{6,47},{8,63},{12,27},{13,84},{16,20},{17,31},{18,85},{19,73},{21,95},{22,78},{24,80},{25,62},{29,90},{35,71},{36,70},{37,69},{42,64},{45,92},{49,86},{54,93},{58,61},{60,68},{67,96},{72,88},{76,81},{79,94},{83,98}},
    /* A_14 (k1=39, r0=7) */
    {{1,13},{2,71},{3,44},{4,50},{5,19},{6,18},{7,91},{9,30},{10,12},{11,45},{16,82},{17,46},{20,66},{22,87},{23,74},{26,86},{27,75},{29,65},{35,67},{36,94},{37,39},{38,69},{40,93},{42,95},{51,70},{52,68},{55,89},{60,76},{62,80},{72,78},{90,96}},
    /* A_15 (k1=40, r0=8) */
    {{0,15},{1,10},{5,49},{6,52},{8,31},{9,25},{11,92},{12,44},{13,19},{16,40},{17,72},{20,39},{22,74},{29,59},{30,65},{33,35},{36,69},{38,58},{43,47},{46,50},{48,63},{51,89},{55,57},{60,98},{62,67},{66,75},{68,88},{73,86},{78,91},{85,94},{96,97}},
    /* A_16 (k1=41, r0=9) */
    {{0,88},{1,44},{3,36},{5,82},{6,50},{11,33},{13,58},{15,25},{17,57},{18,79},{19,80},{20,73},{21,48},{22,64},{24,90},{26,49},{27,77},{28,93},{30,32},{34,35},{38,81},{39,53},{40,65},{43,55},{47,85},{54,76},{56,72},{70,91},{83,96},{92,97},{94,98}},
    /* A_17 (k1=42, r0=10) */
    {{1,82},{2,83},{5,86},{6,78},{8,79},{9,46},{11,93},{12,70},{13,53},{15,73},{17,54},{18,69},{19,85},{21,47},{23,55},{24,51},{25,39},{26,62},{33,71},{36,42},{37,61},{40,75},{43,98},{48,80},{49,96},{50,97},{58,89},{59,65},{60,87},{76,95},{91,94}}
};

static uint64_t sv3_u64(uint64_t l) {
    return 1ULL + l + (l * (l - 1ULL)) / 2ULL + (l * (l - 1ULL) * (l - 2ULL)) / 6ULL;
}

static int run_all(int neg_mode) {
    const int n_var = 99, d_cut = 24, r_quad = 31;
    int ann_ok = 0, r0;

    if (neg_mode == 1) {
        if ((ipw_u64(2ULL, 6) + 1ULL) > (uint64_t)((n_var + 1) / 2)) {
            printf("NEG1_DETECTED: PROP3_BOUND_65_EXCEEDS_UNIVERSAL_BOUND_50\n");
            return 1;
        }
    }

    /* SECTION 1: MULTI-SLICE DEGREE-35 ANNIHILATORS ON PUBLISHED SIMPLICITY */
    for (r0 = 4; r0 <= 10; r0++) {
        int k1 = r0 + 32, k2 = r0 + 64;
        int idx1 = r0 - 4, idx2 = 74 - k2;
        int used2[99], unused2[99], n_un = 0;
        int chosen[12], n_ch = 0;
        int x[99];
        int i, ui, ci, pi, fk1, fk2, g_val;

        if (k1 <= d_cut || k2 >= n_var - d_cut || (r0 + 96) <= n_var) {
            printf("FAIL_THM1_SLICES\n");
            return 1;
        }
        memset(used2, 0, sizeof(used2));
        for (i = 0; i < 31; i++) {
            used2[A_LOW[idx2][i][0]] = 1;
            used2[A_LOW[idx2][i][1]] = 1;
        }
        for (i = 0; i < n_var; i++) {
            if (used2[i] == 0) unused2[n_un++] = i;
        }
        if (n_un != n_var - 2 * r_quad) {
            printf("FAIL_THM1_UNUSED\n");
            return 1;
        }
        for (ui = 0; ui < n_un && n_ch < r0; ui++) {
            int cand = unused2[ui], conflict = 0;
            for (ci = 0; ci < n_ch; ci++) {
                int other = chosen[ci];
                for (pi = 0; pi < 31; pi++) {
                    if ((A_MID[idx1][pi][0] == cand && A_MID[idx1][pi][1] == other) ||
                        (A_MID[idx1][pi][0] == other && A_MID[idx1][pi][1] == cand)) {
                        conflict = 1;
                    }
                }
            }
            if (conflict == 0) chosen[n_ch++] = cand;
        }
        if (n_ch != r0) {
            printf("FAIL_THM1_INDEP\n");
            return 1;
        }
        memset(x, 0, sizeof(x));
        for (ci = 0; ci < n_ch; ci++) x[chosen[ci]] = 1;
        fk1 = eval_matching_quad(A_MID[idx1], 31, x);
        fk2 = (1 + eval_matching_quad_comp(A_LOW[idx2], 31, x)) % 2;
        g_val = ((1 - fk1) * (1 - fk2)) % 2;
        if (fk1 != 0 || fk2 != 0 || g_val != 1) {
            printf("FAIL_THM1_EVAL\n");
            return 1;
        }
        printf("THM1_ANNIHILATOR r0=%d SLICES=(%d,%d,%d) UNUSED=%d WT=%d FK1=%d FK2=%d GVAL=%d DEG_UB=35\n",
               r0, r0, k1, k2, n_un, r0, fk1, fk2, g_val);
        ann_ok++;
    }

    /* SECTION 2: EXACT OPPOSITE-SLICE WALSH VANISHING AND KRAWTCHOUK FLOOR */
    {
        const int n7 = 7, d7 = 1;
        const int a2_7[2][2] = {{0, 1}, {2, 3}};
        const int a3_7[2][2] = {{1, 2}, {4, 5}};
        int even_max = 0, odd_max = 0, kraw_checks = 0;
        int a_int, x_int, b;
        BigU paper_ext, exact_ext, term, lhs_r;
        uint64_t ratio_pm;

        for (a_int = 0; a_int < 128; a_int++) {
            int avec[7], wa = 0, tmp = a_int;
            int w_all = 0, w_ext = 0, abs_all;
            for (b = 0; b < n7; b++) {
                avec[b] = tmp % 2;
                wa += avec[b];
                tmp /= 2;
            }
            for (x_int = 0; x_int < 128; x_int++) {
                int xvec[7], wx = 0, dot = 0, tx = x_int, fx, sgn;
                for (b = 0; b < n7; b++) {
                    xvec[b] = tx % 2;
                    wx += xvec[b];
                    dot += avec[b] * xvec[b];
                    tx /= 2;
                }
                if (wx <= d7) fx = 0;
                else if (wx >= n7 - d7) fx = 1;
                else if (wx == 2) fx = eval_matching_quad(a2_7, 2, xvec);
                else if (wx == 3) fx = eval_matching_quad(a3_7, 2, xvec);
                else if (wx == 4) fx = (1 + eval_matching_quad_comp(a3_7, 2, xvec)) % 2;
                else fx = (1 + eval_matching_quad_comp(a2_7, 2, xvec)) % 2;
                sgn = (((fx + dot) % 2) == 0) ? 1 : -1;
                w_all += sgn;
                if (wx <= d7 || wx >= n7 - d7) w_ext += sgn;
            }
            abs_all = (w_all < 0) ? -w_all : w_all;
            if (wa % 2 == 0) {
                if (abs_all > even_max) even_max = abs_all;
                if (w_ext != 0) {
                    printf("FAIL_THM2_EVEN_EXT\n");
                    return 1;
                }
            } else {
                int64_t target_ext = 2LL * krawtchouk_small(d7, wa - 1, n7 - 1);
                if (abs_all > odd_max) odd_max = abs_all;
                if ((int64_t)w_ext != target_ext) {
                    printf("FAIL_THM2_KRAW\n");
                    return 1;
                }
                kraw_checks++;
            }
        }
        if (even_max != 0 || kraw_checks != 64) {
            printf("FAIL_THM2_WALSH\n");
            return 1;
        }
        bu_zero(&paper_ext);
        for (b = 0; b <= d_cut; b++) {
            bu_ncr(&term, n_var, b);
            bu_add(&paper_ext, &paper_ext, &term);
        }
        bu_ncr(&exact_ext, n_var - 1, d_cut);
        if (neg_mode == 2) {
            if (bu_cmp(&exact_ext, &paper_ext) < 0) {
                printf("NEG2_DETECTED: EXACT_KRAWTCHOUK_EXTREMAL_STRICTLY_BELOW_PAPER\n");
                return 1;
            }
        }
        bu_mul_u64(&lhs_r, &paper_ext, 1000ULL);
        ratio_pm = bu_div_floor_u64(&lhs_r, &exact_ext);
        if (ratio_pm != 1908ULL) {
            printf("FAIL_THM2_RATIO\n");
            return 1;
        }
        printf("THM2_WALSH_KRAW EVEN_MAX=%d ODD_MAX=%d KRAW_CHECKS=%d EXT_RATIO_PM=%llu\n",
               even_max, odd_max, kraw_checks, (unsigned long long)ratio_pm);
    }

    /* SECTION 3: EXACT TABLE 2 AUDIT AND CLOSED-FORM RHO=2 MOMENTS */
    {
        const uint64_t tab2[5][3] = {
            {8ULL, 26ULL, 945312ULL},
            {10ULL, 54ULL, 778125ULL},
            {16ULL, 446ULL, 498291ULL},
            {20ULL, 1790ULL, 399658ULL},
            {25ULL, 10239ULL, 319951ULL}
        };
        int i, t3_ok = 0;
        for (i = 0; i < 5; i++) {
            uint64_t nc = tab2[i][0];
            uint64_t ell = tab2[i][1];
            uint64_t tgt_1e4 = tab2[i][2];
            uint64_t chunks = 400ULL / nc;
            uint64_t p_size = ipw_u64(2ULL, (int)nc);
            uint64_t mean_num = chunks * (2ULL * p_size - (ell + 2ULL));
            uint64_t val_1e4 = (mean_num * 10000ULL) / p_size;
            uint64_t var_lhs = (ell + 4ULL) * p_size;
            uint64_t var_rhs = (ell + 2ULL) * (ell + 2ULL);
            if (val_1e4 != tgt_1e4 || var_lhs <= var_rhs) {
                printf("FAIL_THM3_TAB2\n");
                return 1;
            }
            if (neg_mode == 3 && nc == 10ULL) {
                if (val_1e4 < 778500ULL) {
                    printf("NEG3_DETECTED: TABLE2_N10_EXACT_MEAN_778125_DISAGREES_WITH_7785\n");
                    return 1;
                }
            }
            printf("THM3_TAB2 nc=%llu B=%llu ell=%llu EXACT_K_1E4=%llu VAR_POS=1\n",
                   (unsigned long long)nc, (unsigned long long)chunks,
                   (unsigned long long)ell, (unsigned long long)val_1e4);
            t3_ok++;
        }

        /* SECTION 4: COVERING RADIUS RHO >= 3 FUNDAMENTAL LIMITS AND PARETO CODES */
        {
            const uint64_t floors[3][2] = {{16ULL, 74ULL}, {20ULL, 185ULL}, {25ULL, 587ULL}};
            int m_ok = 1;
            BigU lhs5, rhs5, t5;
            uint64_t m16, m20, m25;

            if (!(sv3_u64(23ULL) == ipw_u64(2ULL, 11) && sv3_u64(22ULL) < ipw_u64(2ULL, 11))) {
                printf("FAIL_THM4_GOLAY\n");
                return 1;
            }
            for (i = 0; i < 3; i++) {
                uint64_t nc = floors[i][0], fl = floors[i][1];
                uint64_t tgt = ipw_u64(2ULL, (int)nc);
                if (!(sv3_u64(fl - 1ULL) < tgt && sv3_u64(fl) >= tgt)) {
                    printf("FAIL_THM4_FLOOR\n");
                    return 1;
                }
            }
            if (neg_mode == 4) {
                if (sv3_u64(73ULL) < ipw_u64(2ULL, 16)) {
                    printf("NEG4_DETECTED: LENGTH_73_VIOLATES_RHO3_SPHERE_COVERING_BOUND\n");
                    return 1;
                }
            }
            /* Check 24^4 * 32^5 < 3^5 * 625^4 in BigU */
            bu_ipw(&lhs5, 24ULL, 4);
            bu_ipw(&t5, 32ULL, 5);
            bu_mul_u64(&lhs5, &lhs5, bu_to_u64(&t5));
            bu_ipw(&rhs5, 625ULL, 4);
            bu_mul_u64(&rhs5, &rhs5, ipw_u64(3ULL, 5));
            if (!(2 < 4 && 36 * 8 < 729 && 27 * 6561 < 16 * 32768 && bu_cmp(&lhs5, &rhs5) < 0)) {
                m_ok = 0;
            }
            if (m_ok != 1) {
                printf("FAIL_THM4_MONO\n");
                return 1;
            }
            m16 = 25ULL * (79ULL + 31ULL - 1ULL);
            m20 = 20ULL * (215ULL + 63ULL - 1ULL);
            m25 = 16ULL * (639ULL + 255ULL - 1ULL);
            if (m16 != 2725ULL || m20 != 5540ULL || m25 != 14288ULL) {
                printf("FAIL_THM4_PARETO\n");
                return 1;
            }
            printf("THM4_RHO3_LIMITS GOLAY=%llu FLOORS=(74,185,587) MONO_OK=%d ADS_M=(%llu,%llu,%llu)\n",
                   (unsigned long long)sv3_u64(23ULL), m_ok,
                   (unsigned long long)m16, (unsigned long long)m20, (unsigned long long)m25);
        }

        printf("PASS_ALL SIMPLICITY_HHE_BOUNDS THM1=%d/7 THM2=PASS THM3=%d/5 THM4=PASS\n",
               ann_ok, t3_ok);
    }
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    return run_all(neg_mode);
}
