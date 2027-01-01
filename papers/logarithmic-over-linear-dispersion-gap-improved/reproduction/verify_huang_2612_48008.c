/*
 * Pure-integer ISO C99 verifier for dispersion bounds on the unit square (arXiv:2612.48008v1)
 * Target: Tianyu Huang (arXiv:2612.48008v1, MIT CSAIL)
 * Pure int64_t arithmetic, zero FP, zero external math headers.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SCALE_S 10000000LL

static void die_check(const char *msg) {
    fprintf(stderr, "CHECK_FAILED: %s\n", msg);
    exit(1);
}

static int64_t div_floor(int64_t a, int64_t b) {
    int64_t q, r;
    if (b <= 0) {
        die_check("non-positive denominator in div_floor");
    }
    q = a / b;
    r = a % b;
    if (r < 0) {
        q -= 1;
    }
    return q;
}

static int64_t div_ceil(int64_t a, int64_t b) {
    if (b <= 0) {
        die_check("non-positive denominator in div_ceil");
    }
    return -div_floor(-a, b);
}

static int64_t mul_lo(int64_t a, int64_t b) {
    return div_floor(a * b, SCALE_S);
}

static int64_t mul_hi(int64_t a, int64_t b) {
    return div_ceil(a * b, SCALE_S);
}

static int64_t ir_floor(int64_t n) {
    int64_t x;
    if (n < 0) {
        die_check("negative input to ir_floor");
    }
    if (n == 0) {
        return 0;
    }
    x = n;
    for (;;) {
        int64_t nx = (x + n / x) / 2;
        if (nx >= x) {
            break;
        }
        x = nx;
    }
    while ((x + 1) * (x + 1) <= n) {
        x += 1;
    }
    while (x * x > n) {
        x -= 1;
    }
    return x;
}

static void ln_rat_bounds(int64_t p, int64_t q, int terms, int64_t *out_lo, int64_t *out_hi) {
    int64_t num = p - q;
    int64_t den = p + q;
    int64_t r_lo = div_floor(SCALE_S * num, den);
    int64_t r_hi = div_ceil(SCALE_S * num, den);
    int64_t r2_lo = mul_lo(r_lo, r_lo);
    int64_t r2_hi = mul_hi(r_hi, r_hi);
    int64_t x_lo = r_lo;
    int64_t x_hi = r_hi;
    int64_t sum_lo = 0;
    int64_t sum_hi = 0;
    int j;
    for (j = 0; j < terms; ++j) {
        int64_t d = 2 * (int64_t)j + 1;
        sum_lo += div_floor(2 * x_lo, d);
        sum_hi += div_ceil(2 * x_hi, d);
        x_lo = mul_lo(x_lo, r2_lo);
        x_hi = mul_hi(x_hi, r2_hi);
    }
    {
        int64_t tail_hi = div_ceil(2 * x_hi * SCALE_S, (2 * (int64_t)terms + 1) * (SCALE_S - r2_hi));
        *out_lo = sum_lo;
        *out_hi = sum_hi + tail_hi;
    }
}

static void ln_from_scaled_rho(int64_t rho_lo, int64_t rho_hi, int terms, int64_t *out_lo, int64_t *out_hi) {
    int64_t x_lo = rho_lo;
    int64_t x_hi = rho_hi;
    int64_t r2_lo = mul_lo(rho_lo, rho_lo);
    int64_t r2_hi = mul_hi(rho_hi, rho_hi);
    int64_t sum_lo = 0;
    int64_t sum_hi = 0;
    int j;
    for (j = 0; j < terms; ++j) {
        int64_t d = 2 * (int64_t)j + 1;
        sum_lo += div_floor(2 * x_lo, d);
        sum_hi += div_ceil(2 * x_hi, d);
        x_lo = mul_lo(x_lo, r2_lo);
        x_hi = mul_hi(x_hi, r2_hi);
    }
    {
        int64_t tail_hi = div_ceil(2 * x_hi * SCALE_S, (2 * (int64_t)terms + 1) * (SCALE_S - r2_hi));
        *out_lo = sum_lo;
        *out_hi = sum_hi + tail_hi;
    }
}

static int z5_sign(int64_t u, int64_t v) {
    int64_t lhs, rhs;
    if (u == 0 && v == 0) {
        return 0;
    }
    if (u >= 0 && v >= 0) {
        return 1;
    }
    if (u <= 0 && v <= 0) {
        return -1;
    }
    lhs = u * u;
    rhs = 5 * v * v;
    if (u > 0) {
        if (lhs > rhs) return 1;
        if (lhs < rhs) return -1;
        return 0;
    } else {
        if (rhs > lhs) return 1;
        if (rhs < lhs) return -1;
        return 0;
    }
}

static int64_t exact_floor_z5_half(int64_t u, int64_t v) {
    int64_t s5_est = 22360679LL;
    int64_t k = div_floor(u * SCALE_S + v * s5_est, 2 * SCALE_S);
    while (z5_sign(u - 2 * (k + 1), v) >= 0) {
        k += 1;
    }
    while (z5_sign(u - 2 * k, v) < 0) {
        k -= 1;
    }
    return k;
}

static void exact_fib_block_count(const int *ms, int k_len, const int64_t *F, const int64_t *L,
                                  int64_t *out_M, int64_t *out_N) {
    int64_t A_u = 0, A_v = 0, M = 0;
    int64_t tau_u, tau_v, cnt_1d = 0, cnt_2d = 0, n;
    int i;
    for (i = 0; i < k_len; ++i) {
        A_u -= L[ms[i]];
        A_v += F[ms[i]];
        M += F[ms[i]];
    }
    tau_u = 3 - A_u;
    tau_v = -A_v;
    if (z5_sign(tau_u - 1, tau_v) < 0) {
        die_check("tau < 1/2");
    }
    if (z5_sign(-1 - tau_u, 2 - tau_v) < 0) {
        die_check("tau > r5 - 1/2");
    }
    for (n = 0; n < M; ++n) {
        int64_t kn = exact_floor_z5_half(-n, n);
        int64_t xu = -n - 2 * kn;
        int64_t xv = n;
        if (z5_sign(xu - A_u, xv - A_v) > 0 && z5_sign(A_u + 1 - xu, A_v - xv) > 0) {
            cnt_1d += 1;
        }
    }
    for (n = -2; n <= M + 2; ++n) {
        int64_t lo_u = tau_u - n;
        int64_t lo_v = tau_v + n;
        int64_t m_min = exact_floor_z5_half(lo_u, lo_v) + 1;
        int64_t m_max = exact_floor_z5_half(lo_u + 1, lo_v);
        int64_t m_idx;
        for (m_idx = m_min; m_idx <= m_max; ++m_idx) {
            if (z5_sign(2 * m_idx - lo_u, -lo_v) > 0 && z5_sign(lo_u + 1 - 2 * m_idx, lo_v) > 0) {
                int64_t x2_u = 2 * m_idx + n;
                int64_t x2_v = n;
                if (z5_sign(x2_u, x2_v) > 0 && z5_sign(1 - x2_u, 2 * M - x2_v) > 0) {
                    cnt_2d += 1;
                }
            }
        }
    }
    if (cnt_1d != cnt_2d) {
        die_check("1D Kronecker count != 2D golden-ratio lattice count");
    }
    *out_M = M;
    *out_N = cnt_1d;
}

typedef struct {
    int64_t xu, xv, yu, yv;
} Z5Pt;

static void exact_lattice_es_check(int *out_N, int *out_es) {
    Z5Pt pts[128];
    int N = 0, i, j, k, es_s2 = 0;
    int64_t n, m;
    for (n = -12; n <= 12; ++n) {
        for (m = -15; m <= 25; ++m) {
            int64_t xu = 2 * m + n;
            int64_t xv = n;
            int64_t yu = 2 * m + n;
            int64_t yv = -n;
            if (z5_sign(xu, xv) > 0 && z5_sign(24 - xu, -xv) > 0 &&
                z5_sign(yu, yv) > 0 && z5_sign(24 - yu, -yv) > 0) {
                pts[N].xu = xu;
                pts[N].xv = xv;
                pts[N].yu = yu;
                pts[N].yv = yv;
                N += 1;
            }
        }
    }
    for (i = 1; i < N; ++i) {
        Z5Pt key = pts[i];
        j = i - 1;
        while (j >= 0 && z5_sign(pts[j].xu - key.xu, pts[j].xv - key.xv) > 0) {
            pts[j + 1] = pts[j];
            j -= 1;
        }
        pts[j + 1] = key;
    }
    for (i = 0; i < N; ++i) {
        for (j = i + 1; j < N; ++j) {
            int64_t y1u, y1v, y2u, y2v, bu = 0, bv = 0, tu = 24, tv = 0;
            int ok = 1;
            if (z5_sign(pts[i].yu - pts[j].yu, pts[i].yv - pts[j].yv) < 0) {
                y1u = pts[i].yu; y1v = pts[i].yv;
                y2u = pts[j].yu; y2v = pts[j].yv;
            } else {
                y1u = pts[j].yu; y1v = pts[j].yv;
                y2u = pts[i].yu; y2v = pts[i].yv;
            }
            for (k = i + 1; k < j; ++k) {
                int64_t yku = pts[k].yu;
                int64_t ykv = pts[k].yv;
                if (z5_sign(yku - y1u, ykv - y1v) > 0 && z5_sign(y2u - yku, y2v - ykv) > 0) {
                    ok = 0;
                    break;
                }
                if (z5_sign(y1u - yku, y1v - ykv) > 0) {
                    if (z5_sign(yku - bu, ykv - bv) > 0) {
                        bu = yku; bv = ykv;
                    }
                } else if (z5_sign(yku - y2u, ykv - y2v) > 0) {
                    if (z5_sign(tu - yku, tv - ykv) > 0) {
                        tu = yku; tv = ykv;
                    }
                }
            }
            if (ok) {
                if (z5_sign(4 - (y2u - y1u), -(y2v - y1v)) > 0 && z5_sign((tu - bu) - 4, tv - bv) > 0) {
                    es_s2 += 1;
                }
            }
        }
    }
    *out_N = N;
    *out_es = es_s2;
}

int main(int argc, char **argv) {
    int neg = 0;
    int64_t s5_lo, s5_hi, phi_lo, phi_hi, gamma_lo, gamma_hi, kappa_lo, kappa_hi, rho_lo, rho_hi;
    int64_t l2_lo, l2_hi, lphi_lo, lphi_hi, l54_lo, l54_hi, l5_lo, l5_hi;
    int64_t l74_lo, l74_hi, l14_lo, l14_hi, ml1mt0_lo, ml1mt0_hi;
    int64_t alpha_lo, alpha_hi, beta_lo, beta_hi, ab_lo, ab_hi;
    int64_t ml2ab_lo, ml2ab_hi, tmp_lo, tmp_hi;
    int64_t j_lo, j_hi, three_gj_lo, three_gj_hi, ca_lo, ca_hi;
    int64_t l2g_lo, l2g_hi, a0_lo, a0_hi, b0_lo, b0_hi;
    int64_t phi_t0_lo, phi_t0_hi, phip_t0_lo, phip_t0_hi, at0_lo, at1_lo, glob_lo;
    int64_t phi2_hi, gpp_hi, rho2_hi, mrho_hi;
    int64_t F[26], L[26];
    int64_t seq_a_M[3], seq_a_N[3], seq_b_M[3], seq_b_N[3];
    int64_t Rs[6] = {1, 2, 5, 10, 50, 100};
    int64_t oct_diffs[6];
    int lat_N, lat_es, i, k;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        if (strlen(argv[2]) != 1 || argv[2][0] < '1' || argv[2][0] > '4') {
            fprintf(stderr, "ERROR: --negative expects 1..4\n");
            return 2;
        }
        neg = argv[2][0] - '0';
    } else if (argc != 1) {
        fprintf(stderr, "ERROR: invalid CLI arguments\n"); return 2;
    }

    s5_lo = ir_floor(5 * SCALE_S * SCALE_S);
    s5_hi = s5_lo + 1;
    if (!(s5_lo * s5_lo < 5 * SCALE_S * SCALE_S && 5 * SCALE_S * SCALE_S < s5_hi * s5_hi)) {
        die_check("r5 bracket failed");
    }

    phi_lo = div_floor(SCALE_S + s5_lo, 2);
    phi_hi = div_ceil(SCALE_S + s5_hi, 2);
    gamma_lo = SCALE_S + div_floor(2 * SCALE_S * SCALE_S, s5_hi);
    gamma_hi = SCALE_S + div_ceil(2 * SCALE_S * SCALE_S, s5_lo);
    kappa_lo = 5 * SCALE_S - 2 * s5_hi;
    kappa_hi = 5 * SCALE_S - 2 * s5_lo;
    rho_lo = s5_lo - 2 * SCALE_S;
    rho_hi = s5_hi - 2 * SCALE_S;

    ln_rat_bounds(2, 1, 12, &l2_lo, &l2_hi);
    ln_from_scaled_rho(rho_lo, rho_hi, 9, &lphi_lo, &lphi_hi);
    ln_rat_bounds(5, 4, 10, &l54_lo, &l54_hi);
    l5_lo = l54_lo + 2 * l2_lo;
    l5_hi = l54_hi + 2 * l2_hi;
    ln_rat_bounds(7, 4, 12, &l74_lo, &l74_hi);
    l14_lo = l74_lo + 3 * l2_lo;
    l14_hi = l74_hi + 3 * l2_hi;
    ln_rat_bounds(1000, 717, 12, &ml1mt0_lo, &ml1mt0_hi);

    alpha_lo = div_floor((12 * lphi_lo - 2 * s5_hi) * SCALE_S, 5 * SCALE_S + s5_hi);
    alpha_hi = div_ceil((12 * lphi_hi - 2 * s5_lo) * SCALE_S, 5 * SCALE_S + s5_lo);
    beta_lo = div_floor(kappa_lo - alpha_hi, 3);
    beta_hi = div_ceil(kappa_hi - alpha_lo, 3);
    ab_lo = alpha_lo + beta_lo;
    ab_hi = alpha_hi + beta_hi;

    ln_rat_bounds(SCALE_S, 2 * ab_hi, 12, &ml2ab_lo, &tmp_hi);
    ln_rat_bounds(SCALE_S, 2 * ab_lo, 12, &tmp_lo, &ml2ab_hi);
    (void)tmp_lo;
    (void)tmp_hi;

    j_lo = mul_lo(SCALE_S + alpha_lo - beta_hi, l2_lo) - 2 * alpha_hi - beta_hi - mul_hi(ab_hi, ml2ab_hi);
    j_hi = mul_hi(SCALE_S + alpha_hi - beta_lo, l2_hi) - 2 * alpha_lo - beta_lo - mul_lo(ab_lo, ml2ab_lo);

    if (neg == 1) {
        if (651 * j_hi < 100 * l2_lo) {
            die_check("NEG1 rejected: 6.51 * J_max < ln 2 holds strictly");
        }
    }
    if (!(651 * j_hi < 100 * l2_lo)) {
        die_check("6.51x J_max sharpness failed");
    }

    three_gj_lo = 3 * mul_lo(gamma_lo, j_lo);
    three_gj_hi = 3 * mul_hi(gamma_hi, j_hi);
    ca_lo = mul_lo(gamma_lo, 2 * SCALE_S - div_ceil(alpha_hi, 2) + three_gj_lo);
    ca_hi = mul_hi(gamma_hi, 2 * SCALE_S - div_floor(alpha_lo, 2) + three_gj_hi);
    if (!(ca_hi < 47700000LL)) {
        die_check("C_asymp < 4.77 failed");
    }

    l2g_lo = l2_lo + 3 * lphi_lo - div_ceil(l5_hi, 2);
    l2g_hi = l2_hi + 3 * lphi_hi - div_floor(l5_lo, 2);
    a0_lo = 5 * kappa_lo - (2 * SCALE_S - div_floor(alpha_lo, 2) + three_gj_hi);
    a0_hi = 5 * kappa_hi - (2 * SCALE_S - div_ceil(alpha_hi, 2) + three_gj_lo);
    b0_lo = three_gj_lo - l2g_hi;
    b0_hi = three_gj_hi - l2g_lo;

    phi_t0_lo = a0_lo + div_floor(283 * (b0_lo + ml1mt0_lo), 1000);
    phi_t0_hi = a0_hi + div_ceil(283 * (b0_hi + ml1mt0_hi), 1000);
    phip_t0_lo = b0_lo + ml1mt0_lo + div_floor(283 * SCALE_S, 717);
    phip_t0_hi = b0_hi + ml1mt0_hi + div_ceil(283 * SCALE_S, 717);

    at0_lo = phi_t0_lo - div_ceil(283 * phip_t0_hi, 1000);
    at1_lo = phi_t0_lo + div_floor(717 * phip_t0_lo, 1000);
    glob_lo = (at0_lo < at1_lo) ? at0_lo : at1_lo;

    if (neg == 2) {
        if (glob_lo > 128000LL) {
            die_check("NEG2 rejected: global convex tangent lower bound > 0.0128 > 0");
        }
    }
    if (!(glob_lo > 128000LL)) {
        die_check("convex tangent positivity failed");
    }
    if (!(mul_hi(gamma_hi, l14_hi) < 5 * SCALE_S)) {
        die_check("small-N closure gamma*ln(14) < 5 failed");
    }

    phi2_hi = mul_hi(phi_hi, phi_hi);
    gpp_hi = 2 * mul_hi(alpha_hi, phi2_hi) - 2 * phi_lo;
    rho2_hi = mul_hi(rho_hi, rho_hi);
    mrho_hi = mul_hi(SCALE_S + alpha_hi - beta_lo, rho2_hi) +
              mul_hi(SCALE_S - 2 * alpha_lo - 2 * beta_lo, rho_hi) - ab_lo;
    if (!(gpp_hi < -22900000LL && mrho_hi < -1400000LL)) {
        die_check("Hessian negative-definiteness failed");
    }

    F[0] = 0; F[1] = 1;
    L[0] = 2; L[1] = 1;
    for (i = 2; i <= 25; ++i) {
        F[i] = F[i - 1] + F[i - 2];
        L[i] = L[i - 1] + L[i - 2];
    }
    for (k = 1; k <= 3; ++k) {
        int ms[3];
        for (i = 0; i < k; ++i) {
            ms[i] = 6 * (i + 1) - 1;
        }
        exact_fib_block_count(ms, k, F, L, &seq_a_M[k - 1], &seq_a_N[k - 1]);
        if (2 * seq_a_N[k - 1] != seq_a_M[k - 1] - k) {
            die_check("exact Fibonacci-block deficit mismatch on 6j-1");
        }
    }
    for (k = 1; k <= 3; ++k) {
        int ms[3];
        for (i = 0; i < k; ++i) {
            ms[i] = 6 * (i + 1) + 1;
        }
        exact_fib_block_count(ms, k, F, L, &seq_b_M[k - 1], &seq_b_N[k - 1]);
        if (2 * seq_b_N[k - 1] != seq_b_M[k - 1] - k) {
            die_check("exact Fibonacci-block deficit mismatch on 6j+1");
        }
    }
    if (neg == 3) {
        if (2 * seq_a_N[2] == seq_a_M[2] - 3) {
            die_check("NEG3 rejected: exact k=3 count equals (M_3 - 3)/2 with deficit 3/2");
        }
    }

    for (i = 0; i < 6; ++i) {
        int64_t R = Rs[i];
        int64_t oct_hi = R * R * SCALE_S + (2 * SCALE_S + s5_hi) * R + s5_hi;
        int64_t huang = (R + 3) * (R + 3) * SCALE_S;
        if (!(oct_hi < huang)) {
            die_check("octagon bound failed to beat Huang");
        }
        oct_diffs[i] = huang - oct_hi;
    }
    if (neg == 4) {
        if (oct_diffs[3] > 0) {
            die_check("NEG4 rejected: octagon strictly beats (R+3)**2 by exact margin");
        }
    }

    exact_lattice_es_check(&lat_N, &lat_es);
    if (!(lat_es > 2 * lat_N - 3 && lat_es <= 3 * lat_N - 5)) {
        die_check("lattice card(E_s) bracket failed");
    }

    printf("PAPER=dispersion-unit-square-1.0.5-rc1 TARGET=arXiv:2612.48008v1 SCALE=10000000\n");
    printf("S5=[%lld,%lld] GAMMA=[%lld,%lld] KAPPA=[%lld,%lld] RHO=[%lld,%lld]\n",
           (long long)s5_lo, (long long)s5_hi, (long long)gamma_lo, (long long)gamma_hi,
           (long long)kappa_lo, (long long)kappa_hi, (long long)rho_lo, (long long)rho_hi);
    printf("LN2=[%lld,%lld] LNPHI=[%lld,%lld] LN14=[%lld,%lld]\n",
           (long long)l2_lo, (long long)l2_hi, (long long)lphi_lo, (long long)lphi_hi,
           (long long)l14_lo, (long long)l14_hi);
    printf("ALPHA=[%lld,%lld] BETA=[%lld,%lld] JMAX=[%lld,%lld] CASYMP=[%lld,%lld]\n",
           (long long)alpha_lo, (long long)alpha_hi, (long long)beta_lo, (long long)beta_hi,
           (long long)j_lo, (long long)j_hi, (long long)ca_lo, (long long)ca_hi);
    printf("TANGENT_T0_283: PHI=[%lld,%lld] PHIP=[%lld,%lld] GLOB_LO=%lld GAMMA_LN14_HI=%lld\n",
           (long long)phi_t0_lo, (long long)phi_t0_hi, (long long)phip_t0_lo, (long long)phip_t0_hi,
           (long long)glob_lo, (long long)mul_hi(gamma_hi, l14_hi));
    printf("HESSIAN_HI: GPP=%lld MRHO=%lld\n", (long long)gpp_hi, (long long)mrho_hi);
    for (k = 1; k <= 3; ++k) {
        printf("FIB_6J_MINUS_1 k=%d M=%lld N=%lld 2N_EQ_M_MINUS_K=1\n",
               k, (long long)seq_a_M[k - 1], (long long)seq_a_N[k - 1]);
    }
    for (k = 1; k <= 3; ++k) {
        printf("FIB_6J_PLUS_1 k=%d M=%lld N=%lld 2N_EQ_M_MINUS_K=1\n",
               k, (long long)seq_b_M[k - 1], (long long)seq_b_N[k - 1]);
    }
    for (i = 0; i < 6; ++i) {
        printf("OCTAGON_SAVING R=%lld HUANG_MINUS_OCT_SCALED=%lld\n",
               (long long)Rs[i], (long long)oct_diffs[i]);
    }
    printf("LATTICE_12X12 N=%d ES_S2=%d TWO_N_MINUS_3=%d THREE_N_MINUS_5=%d\n",
           lat_N, lat_es, 2 * lat_N - 3, 3 * lat_N - 5);
    printf("VERDICT=PASS_ALL_EXACT_PURE_INTEGER\n");
    return 0;
}
