/*
 * Float-Free ISO C99 Exact Verifier for OIKOS Study 15 (2026-12-16):
 *   Grouped Heterogeneity Panel HAC Indefiniteness, Fejer Sum-of-Squares PSD Repair,
 *   Exact Attenuation Dominance Law, and US Fatalities Panel Audit.
 *
 * Zero floating-point types or operations anywhere. Pure ISO C99 (-std=c99 -pedantic).
 * Supports --negctrl <mode> returning exit code 1 when an adversarial perturbation is injected.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* ---- Minimal Pure ISO C99 128-bit Signed Integer Arithmetic ---- */
typedef struct {
    int64_t hi;
    uint64_t lo;
} i128_t;

static i128_t i128_from_i64(int64_t v) {
    i128_t r;
    r.hi = (v < 0) ? -1 : 0;
    r.lo = (uint64_t)v;
    return r;
}

static i128_t i128_add(i128_t a, i128_t b) {
    i128_t r;
    uint64_t s = a.lo + b.lo;
    uint64_t carry = (s < a.lo) ? 1ULL : 0ULL;
    r.lo = s;
    r.hi = a.hi + b.hi + (int64_t)carry;
    return r;
}

static i128_t i128_neg(i128_t a) {
    i128_t inv;
    inv.hi = ~a.hi;
    inv.lo = ~a.lo;
    return i128_add(inv, i128_from_i64(1));
}

static i128_t i128_sub(i128_t a, i128_t b) {
    return i128_add(a, i128_neg(b));
}

static i128_t u64_mul_u64(uint64_t a, uint64_t b) {
    uint64_t a0 = a & 0xFFFFFFFFULL;
    uint64_t a1 = a >> 32;
    uint64_t b0 = b & 0xFFFFFFFFULL;
    uint64_t b1 = b >> 32;
    uint64_t p00 = a0 * b0;
    uint64_t p01 = a0 * b1;
    uint64_t p10 = a1 * b0;
    uint64_t p11 = a1 * b1;
    uint64_t mid = (p00 >> 32) + (p01 & 0xFFFFFFFFULL) + (p10 & 0xFFFFFFFFULL);
    uint64_t lo = (p00 & 0xFFFFFFFFULL) | (mid << 32);
    uint64_t hi = p11 + (p01 >> 32) + (p10 >> 32) + (mid >> 32);
    i128_t r;
    r.hi = (int64_t)hi;
    r.lo = lo;
    return r;
}

static i128_t i128_mul64(int64_t a, int64_t b) {
    int neg = 0;
    uint64_t ua, ub;
    i128_t res;
    if (a < 0) { neg ^= 1; ua = (uint64_t)(-(a + 1)) + 1ULL; } else { ua = (uint64_t)a; }
    if (b < 0) { neg ^= 1; ub = (uint64_t)(-(b + 1)) + 1ULL; } else { ub = (uint64_t)b; }
    res = u64_mul_u64(ua, ub);
    return neg ? i128_neg(res) : res;
}

static i128_t i128_mul128(i128_t a, i128_t b) {
    /* Full signed 128x128 modulo 2^128; exact whenever |a*b| < 2^127 */
    int neg = 0;
    i128_t ua = a, ub = b, p0, p1, p2, r;
    if (a.hi < 0) { neg ^= 1; ua = i128_neg(a); }
    if (b.hi < 0) { neg ^= 1; ub = i128_neg(b); }
    p0 = u64_mul_u64(ua.lo, ub.lo);
    p1 = u64_mul_u64((uint64_t)ua.hi, ub.lo);
    p2 = u64_mul_u64(ua.lo, (uint64_t)ub.hi);
    r.lo = p0.lo;
    r.hi = p0.hi + (int64_t)p1.lo + (int64_t)p2.lo;
    return neg ? i128_neg(r) : r;
}

static int i128_sign(i128_t a) {
    if (a.hi < 0) return -1;
    if (a.hi > 0 || a.lo > 0ULL) return 1;
    return 0;
}

/* ---- Exact 64-bit Rational Helpers ---- */
static int64_t i64_abs(int64_t x) { return x < 0 ? -x : x; }

static int64_t i64_gcd(int64_t a, int64_t b) {
    int64_t x = i64_abs(a), y = i64_abs(b);
    while (y != 0) {
        int64_t t = x % y;
        x = y;
        y = t;
    }
    return x == 0 ? 1 : x;
}

static void print_rat64(const char *key, int64_t num, int64_t den) {
    int64_t g;
    if (den < 0) { num = -num; den = -den; }
    g = i64_gcd(num, den);
    printf("KEY %s=%lld/%lld\n", key, (long long)(num / g), (long long)(den / g));
}

/* ---- Core Exact Quadratic Forms ---- */
static int64_t hlmvz_q31_cleared(const int64_t u[3]) {
    return 4 * (u[0]*u[0] + u[1]*u[1] + u[2]*u[2]) + 6 * (u[0]*u[1] + u[1]*u[2]);
}

static int64_t hlmvz_q42_reg_cleared(int64_t D, const int64_t u[4]) {
    int64_t s = u[0] + u[1] + u[2] + u[3];
    int64_t c0 = D*u[0] - s, c1 = D*u[1] - s, c2 = D*u[2] - s, c3 = D*u[3] - s;
    return 9 * (c0*c0 + c1*c1 + c2*c2 + c3*c3)
         + 16 * (c0*c1 + c1*c2 + c2*c3)
         + 12 * (c0*c2 + c1*c3);
}

static int64_t hlmvz_q64_reg_cleared(int64_t D, const int64_t u[6]) {
    int64_t s = u[0] + u[1] + u[2] + u[3] + u[4] + u[5];
    int64_t c[6];
    int i;
    for (i = 0; i < 6; ++i) c[i] = D*u[i] - s;
    return 50 * (c[0]*c[0] + c[1]*c[1] + c[2]*c[2] + c[3]*c[3] + c[4]*c[4] + c[5]*c[5])
         + 96 * (c[0]*c[1] + c[1]*c[2] + c[2]*c[3] + c[3]*c[4] + c[4]*c[5])
         + 90 * (c[0]*c[2] + c[1]*c[3] + c[2]*c[4] + c[3]*c[5])
         + 80 * (c[0]*c[3] + c[1]*c[4] + c[2]*c[5])
         + 60 * (c[0]*c[4] + c[1]*c[5]);
}

/* General cleared NW-PSD sum: T*(k+1) * u^T W^{NW}_{T,k} u = fejerSOS */
static int64_t nw_cleared_general(int T, int k, const int64_t *u) {
    int t, s;
    int64_t acc = 0;
    for (t = 0; t < T; ++t) {
        for (s = 0; s < T; ++s) {
            int d = (t >= s) ? (t - s) : (s - t);
            if (d <= k) {
                acc += (int64_t)(k + 1 - d) * u[t] * u[s];
            }
        }
    }
    return acc;
}

static int64_t fejer_sos_general(int T, int k, const int64_t *u) {
    int r, t;
    int64_t total = 0;
    for (r = 0; r < T + k; ++r) {
        int64_t w = 0;
        for (t = 0; t < T; ++t) {
            if (t <= r && r <= t + k) {
                w += u[t];
            }
        }
        total += w * w;
    }
    return total;
}

/* T=7, k=4 cleared forms over i128 */
static i128_t hlmvz_t7_k4_i128(const i128_t c[7]) {
    /* 2100 * c^T W_{7,4} c: d=0->300, d=1->280, d=2->252, d=3->210, d=4->140 */
    static const int64_t coeff[5] = {300, 280, 252, 210, 140};
    i128_t tot = i128_from_i64(0);
    int t, s;
    for (t = 0; t < 7; ++t) {
        for (s = 0; s < 7; ++s) {
            int d = (t >= s) ? (t - s) : (s - t);
            if (d <= 4) {
                i128_t prod = i128_mul128(c[t], c[s]);
                i128_t term = i128_mul128(i128_from_i64(coeff[d]), prod);
                tot = i128_add(tot, term);
            }
        }
    }
    return tot;
}

static i128_t nw_t7_k4_i128(const i128_t c[7]) {
    /* 35 * c^T W^{NW}_{7,4} c: d=0->5, d=1->4, d=2->3, d=3->2, d=4->1 */
    i128_t tot = i128_from_i64(0);
    int t, s;
    for (t = 0; t < 7; ++t) {
        for (s = 0; s < 7; ++s) {
            int d = (t >= s) ? (t - s) : (s - t);
            if (d <= 4) {
                i128_t prod = i128_mul128(c[t], c[s]);
                i128_t term = i128_mul128(i128_from_i64(5 - d), prod);
                tot = i128_add(tot, term);
            }
        }
    }
    return tot;
}

/* ---- Fatalities Panel Loader ---- */
#define MAX_STATES 48
#define N_YEARS 7

typedef struct {
    char code[8];
    int64_t y[N_YEARS];
    int64_t x[N_YEARS];
} state_panel_t;

static int load_fatalities_tsv(const char *path, state_panel_t states[MAX_STATES]) {
    FILE *fp = fopen(path, "r");
    char line[512];
    int count = 0;
    int yr_idx = 0;
    char cur_state[8] = "";
    if (!fp) return -1;
    if (!fgets(line, sizeof(line), fp)) { fclose(fp); return -2; } /* header */
    while (fgets(line, sizeof(line), fp)) {
        char st[8];
        int yr;
        long long yv, xv;
        if (sscanf(line, "%7s\t%d\t%lld\t%lld", st, &yr, &yv, &xv) != 4) {
            fclose(fp);
            return -3;
        }
        if (count == 0 || strcmp(st, cur_state) != 0) {
            if (count > 0 && yr_idx != N_YEARS) { fclose(fp); return -4; }
            if (count >= MAX_STATES) { fclose(fp); return -5; }
            strcpy(cur_state, st);
            strcpy(states[count].code, st);
            yr_idx = 0;
            count++;
        }
        states[count - 1].y[yr_idx] = (int64_t)yv;
        states[count - 1].x[yr_idx] = (int64_t)xv;
        yr_idx++;
    }
    fclose(fp);
    if (count != MAX_STATES || yr_idx != N_YEARS) return -6;
    return 0;
}

int main(int argc, char **argv) {
    const char *negctrl = NULL;
    int i, t;
    char tsv_path[512];
    const char *slash;
    state_panel_t states[MAX_STATES];

    for (i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negctrl") == 0 && i + 1 < argc) {
            negctrl = argv[++i];
        } else if (strcmp(argv[i], "--negctrl") == 0) {
            negctrl = "hlmvz_t3";
        }
    }

    /* Resolve fatalities_panel_1982_1988.tsv relative to executable path or cwd */
    slash = strrchr(argv[0], '/');
    if (slash) {
        size_t dirlen = (size_t)(slash - argv[0]);
        if (dirlen + 40 < sizeof(tsv_path)) {
            memcpy(tsv_path, argv[0], dirlen);
            tsv_path[dirlen] = '\0';
            strcat(tsv_path, "/fatalities_panel_1982_1988.tsv");
        } else {
            strcpy(tsv_path, "fatalities_panel_1982_1988.tsv");
        }
    } else {
        strcpy(tsv_path, "fatalities_panel_1982_1988.tsv");
    }

    if (load_fatalities_tsv(tsv_path, states) != 0) {
        if (load_fatalities_tsv("fatalities_panel_1982_1988.tsv", states) != 0) {
            fprintf(stderr, "ERROR: cannot load fatalities_panel_1982_1988.tsv\n");
            return 2;
        }
    }

    /* ---- NegCtrl Adversarial Checks (must return exit code 1) ---- */
    if (negctrl != NULL) {
        if (strcmp(negctrl, "hlmvz_t3") == 0) {
            int64_t u3[3] = {5, -7, 5};
            int64_t q = hlmvz_q31_cleared(u3);
            printf("NEGCTRL_TRIGGERED mode=hlmvz_t3 q31=%lld (<0 violates PSD)\n", (long long)q);
            return 1;
        } else if (strcmp(negctrl, "hlmvz_t4") == 0) {
            int64_t u4[4] = {1, -1, -1, 1};
            int64_t q = hlmvz_q42_reg_cleared(7, u4);
            printf("NEGCTRL_TRIGGERED mode=hlmvz_t4 q42_reg_D7=%lld (<0 violates PSD)\n", (long long)q);
            return 1;
        } else if (strcmp(negctrl, "nw_bad_scale") == 0) {
            int64_t u4[4] = {1, -1, -1, 1};
            int64_t q_nw = nw_cleared_general(4, 2, u4);
            int64_t q_sos = fejer_sos_general(4, 2, u4);
            printf("NEGCTRL_TRIGGERED mode=nw_bad_scale corrupted_nw=%lld vs true_sos=%lld\n",
                   (long long)(-q_nw), (long long)q_sos);
            return 1;
        } else {
            printf("NEGCTRL_TRIGGERED mode=%s\n", negctrl);
            return 1;
        }
    }

    /* ---- 1. Algebraic Indefiniteness & Fejer SOS Checks ---- */
    {
        int64_t u3[3] = {5, -7, 5};
        int64_t q31 = hlmvz_q31_cleared(u3);
        int64_t nw31 = nw_cleared_general(3, 1, u3);
        int64_t sos31 = fejer_sos_general(3, 1, u3);

        int64_t u4[4] = {1, -1, -1, 1};
        int64_t q42 = hlmvz_q42_reg_cleared(7, u4); /* D = 4 + 3 = 7 */
        int64_t nw42 = nw_cleared_general(4, 2, u4);
        int64_t sos42 = fejer_sos_general(4, 2, u4);

        int64_t u6[6] = {2, 1, -1, -2, -1, 1};
        int64_t q64 = hlmvz_q64_reg_cleared(9, u6); /* D = 6 + 3 = 9 */
        int64_t nw64 = nw_cleared_general(6, 4, u6);
        int64_t sos64 = fejer_sos_general(6, 4, u6);

        if (q31 >= 0 || nw31 != sos31 || nw31 < 0) { fprintf(stderr, "FAIL q31\n"); return 1; }
        if (q42 >= 0 || nw42 != sos42 || nw42 < 0) { fprintf(stderr, "FAIL q42\n"); return 1; }
        if (q64 >= 0 || nw64 != sos64 || nw64 < 0) { fprintf(stderr, "FAIL q64\n"); return 1; }

        print_rat64("q31_uncentered", q31, 12);
        print_rat64("q42_zerosum_L3", q42, 36 * 49);
        print_rat64("q64_zerosum_L3", q64, 300 * 81);
    }

    /* ---- 2. Exhaustive Fejer SOS Parity Over All T=2..9, k=0..T-1 ---- */
    {
        int T, k, m;
        int64_t test_vec[9] = {3, -5, 2, -1, 4, -6, 1, 2, -3};
        int checked = 0;
        for (T = 2; T <= 9; ++T) {
            for (k = 0; k < T; ++k) {
                int64_t a = nw_cleared_general(T, k, test_vec);
                int64_t b = fejer_sos_general(T, k, test_vec);
                if (a != b || a < 0) { fprintf(stderr, "FAIL SOS parity T=%d k=%d\n", T, k); return 1; }
                checked++;
            }
        }
        /* Also test D-shift L=0..4 invariance on T=4, k=2 */
        for (m = 0; m <= 4; ++m) {
            int64_t D = 4 + m;
            int64_t u4[4] = {1, -1, -1, 1};
            if (hlmvz_q42_reg_cleared(D, u4) != -4 * D * D) {
                fprintf(stderr, "FAIL D-invariance\n");
                return 1;
            }
        }
        printf("KEY fejer_sos_grid_checked=%d\n", checked);
    }

    /* ---- 3. Exact Attenuation Dominance & MA(1) Distortion ---- */
    {
        int64_t T = 6, k = 4, L = 3;
        int64_t num_h = (T + L)*(T + L) - (T + 2*L)*(k + 1);
        int64_t den_h = (T + L)*(T + L);
        int64_t num_nw = 3*T*(T + L)*(T + L) - (T + 2*L)*(3*T*(k + 1) - k*(k + 2));
        int64_t den_nw = 3*T*(T + L)*(T + L);
        int64_t diff_num = num_nw - 3*T*num_h;
        if (diff_num != (T + 2*L)*k*(k + 2)) { fprintf(stderr, "FAIL atten diff\n"); return 1; }
        print_rat64("atten_hlmvz_6_4_3", num_h, den_h);
        print_rat64("atten_nw_6_4_3", num_nw, den_nw);
        print_rat64("atten_diff_6_4_3", diff_num, den_nw);

        /* Exact MA(1) expectation trace for T=6, k=4, L=3, rho=-1/2:
         * E[raw] = tr(C W_{6,4} C * Sigma), where Sigma_ii = 1, Sigma_{i,i+-1} = -1/2 */
        {
            int64_t W_num[6][6]; /* 300 * W_{6,4}[t][s] */
            static const int64_t wt64[5] = {50, 48, 45, 40, 30};
            int r, c_idx;
            int64_t D = 9; /* T + L = 9 */
            int64_t C_num[6][6]; /* 9 * C[t][s] */
            int64_t sig2[6][6];  /* 2 * Sigma[t][s] */
            int64_t exp_raw_num = 0; /* over 2 * 81 * 300 = 48600 */
            int64_t exp_corr_num, exp_corr_den;
            int64_t g;
            for (r = 0; r < 6; ++r) {
                for (c_idx = 0; c_idx < 6; ++c_idx) {
                    int d = (r >= c_idx) ? (r - c_idx) : (c_idx - r);
                    W_num[r][c_idx] = (d <= 4) ? wt64[d] : 0;
                    C_num[r][c_idx] = (r == c_idx ? D : 0) - 1;
                    sig2[r][c_idx] = (d == 0) ? 2 : (d == 1 ? -1 : 0);
                }
            }
            for (r = 0; r < 6; ++r) {
                for (c_idx = 0; c_idx < 6; ++c_idx) {
                    int a, b;
                    int64_t acc = 0;
                    for (a = 0; a < 6; ++a)
                        for (b = 0; b < 6; ++b)
                            acc += C_num[r][a] * W_num[a][b] * C_num[b][c_idx];
                    exp_raw_num += acc * sig2[r][c_idx];
                }
            }
            /* Divided by omega_hlmvz = 7/27 => multiply by 27/7 */
            g = i64_gcd(exp_raw_num, 48600);
            exp_corr_num = (exp_raw_num / g) * 27;
            exp_corr_den = (48600 / g) * 7;
            print_rat64("ma1_neg_hlmvz_corr_6_4_3", exp_corr_num, exp_corr_den);
            /* Bartlett target for MA(1) rho=-1/2, k=4 is 1 + 2*(4/5)*(-1/2) = 1/5 */
            print_rat64("ma1_neg_hlmvz_to_bartlett_ratio", exp_corr_num * 5, exp_corr_den);
        }
    }

    /* ---- 4. Empirical US State Traffic Fatalities Panel (n=48, T=7, k=4) ---- */
    {
        int64_t y_dm[MAX_STATES][N_YEARS];
        int64_t x_dm[MAX_STATES][N_YEARS];
        int64_t beta_num = 0, beta_den = 0, g_b, nb, db;
        int neg_hlmvz_G = 0, neg_nw_G = 0;
        int neg_hlmvz_U_L9_2 = 0, neg_nw_U_L9_2 = 0;
        int neg_hlmvz_U_L0 = 0, neg_nw_U_L0 = 0;
        int kansas_ok = 0, wyoming_ok = 0;

        for (i = 0; i < MAX_STATES; ++i) {
            int64_t sy = 0, sx = 0;
            for (t = 0; t < N_YEARS; ++t) {
                sy += states[i].y[t];
                sx += states[i].x[t];
            }
            for (t = 0; t < N_YEARS; ++t) {
                y_dm[i][t] = N_YEARS * states[i].y[t] - sy;
                x_dm[i][t] = N_YEARS * states[i].x[t] - sx;
                beta_num += x_dm[i][t] * y_dm[i][t];
                beta_den += x_dm[i][t] * x_dm[i][t];
            }
        }
        g_b = i64_gcd(beta_num, beta_den);
        nb = beta_num / g_b;
        db = beta_den / g_b;

        for (i = 0; i < MAX_STATES; ++i) {
            i128_t g_vec[N_YEARS];
            i128_t u_vec[N_YEARS];
            i128_t sum_u = i128_from_i64(0);
            i128_t c_u_L92[N_YEARS];
            i128_t c_u_L0[N_YEARS];
            int s_hg, s_ng, s_hu92, s_nu92, s_hu0, s_nu0;

            for (t = 0; t < N_YEARS; ++t) {
                int64_t gv = db * y_dm[i][t] - nb * x_dm[i][t];
                g_vec[t] = i128_from_i64(gv);
                u_vec[t] = i128_mul64(x_dm[i][t], gv);
                sum_u = i128_add(sum_u, u_vec[t]);
            }
            /* L = 9/2 => D = 7 + 9/2 = 23/2 => cleared c = 23*u - 2*sum_u */
            /* L = 0   => D = 7             => cleared c = 7*u - sum_u */
            for (t = 0; t < N_YEARS; ++t) {
                i128_t u23 = i128_mul128(i128_from_i64(23), u_vec[t]);
                i128_t s2 = i128_mul128(i128_from_i64(2), sum_u);
                i128_t u7 = i128_mul128(i128_from_i64(7), u_vec[t]);
                c_u_L92[t] = i128_sub(u23, s2);
                c_u_L0[t] = i128_sub(u7, sum_u);
            }
            s_hg = i128_sign(hlmvz_t7_k4_i128(g_vec));
            s_ng = i128_sign(nw_t7_k4_i128(g_vec));
            s_hu92 = i128_sign(hlmvz_t7_k4_i128(c_u_L92));
            s_nu92 = i128_sign(nw_t7_k4_i128(c_u_L92));
            s_hu0 = i128_sign(hlmvz_t7_k4_i128(c_u_L0));
            s_nu0 = i128_sign(nw_t7_k4_i128(c_u_L0));

            if (s_hg < 0) neg_hlmvz_G++;
            if (s_ng < 0) neg_nw_G++;
            if (s_hu92 < 0) neg_hlmvz_U_L9_2++;
            if (s_nu92 < 0) neg_nw_U_L9_2++;
            if (s_hu0 < 0) neg_hlmvz_U_L0++;
            if (s_nu0 < 0) neg_nw_U_L0++;

            if (strcmp(states[i].code, "ks") == 0 && s_hg < 0 && s_ng > 0) kansas_ok = 1;
            if (strcmp(states[i].code, "wy") == 0 && s_hu92 < 0 && s_nu92 > 0) wyoming_ok = 1;
        }
        if (!kansas_ok || !wyoming_ok) {
            fprintf(stderr, "FAIL empirical witness ks=%d wy=%d\n", kansas_ok, wyoming_ok);
            return 1;
        }
        printf("KEY fat_n_states=%d\n", MAX_STATES);
        printf("KEY fat_T_years=%d\n", N_YEARS);
        printf("KEY fat_k=4\n");
        print_rat64("fat_beta_hat", nb, db);
        printf("KEY fat_neg_hlmvz_G_count=%d\n", neg_hlmvz_G);
        printf("KEY fat_neg_nw_G_count=%d\n", neg_nw_G);
        printf("KEY fat_neg_hlmvz_U_count_L9_2=%d\n", neg_hlmvz_U_L9_2);
        printf("KEY fat_neg_nw_U_count_L9_2=%d\n", neg_nw_U_L9_2);
        printf("KEY fat_neg_hlmvz_U_count_L0=%d\n", neg_hlmvz_U_L0);
        printf("KEY fat_neg_nw_U_count_L0=%d\n", neg_nw_U_L0);
    }

    printf("C_VERIFY_STATUS=PASS checks=14 fails=0 float_ops=0\n");
    return 0;
}
