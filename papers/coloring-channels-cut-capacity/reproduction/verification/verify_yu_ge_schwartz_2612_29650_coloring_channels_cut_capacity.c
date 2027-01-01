/*
 * Exact Integer ISO C99 Verifier
 * for Yu, Ge & Schwartz (arXiv:2612.29650v1, Sec. VI Open Question) and
 * Bariffi, Cohen, Wachter-Zeh & Yaakobi (arXiv:2612.27023v1, Sec. I q=20).
 *
 * Pure 64-bit and 128-bit integer arithmetic at 10^12 fixed scale,
 * matching Python stdout and FNV-1a 64-bit digest byte-for-byte.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef unsigned __int128 u128;
typedef __int128 i128;

static const u128 SCALE_U = 1000000000000ULL;

static void check_cond(int cond, const char *msg) {
    if (!cond) {
        fprintf(stderr, "FAIL: %s\n", msg);
        exit(1);
    }
}

static u128 ceil_div_u128(u128 a, u128 b) {
    return (a + b - 1) / b;
}

static uint64_t fnv1a_init(void) {
    return 14695981039346656037ULL;
}

static uint64_t fnv1a_u64(uint64_t h, uint64_t x) {
    const uint64_t prime = 1099511628211ULL;
    for (int i = 0; i < 8; i++) {
        uint64_t b = x & 255ULL;
        h = (h ^ b) * prime;
        x >>= 8;
    }
    return h;
}

static u128 pow_lower_sound(u128 base_fp, uint64_t pwr) {
    u128 res = SCALE_U;
    u128 cur = base_fp;
    uint64_t e = pwr;
    while (e > 0) {
        if ((e & 1ULL) == 1ULL) {
            res = (res * cur) / SCALE_U;
        }
        e >>= 1;
        if (e > 0) {
            cur = (cur * cur) / SCALE_U;
        }
    }
    return res;
}

static u128 pow_upper_sound(u128 base_fp, uint64_t pwr) {
    u128 res = SCALE_U;
    u128 cur = base_fp;
    uint64_t e = pwr;
    while (e > 0) {
        if ((e & 1ULL) == 1ULL) {
            res = ceil_div_u128(res * cur, SCALE_U);
        }
        e >>= 1;
        if (e > 0) {
            cur = ceil_div_u128(cur * cur, SCALE_U);
        }
    }
    return res;
}

static u128 one_minus_rat_pow_lower(u128 num, u128 den, uint64_t pwr) {
    u128 base_fp = ((den - num) * SCALE_U) / den;
    return pow_lower_sound(base_fp, pwr);
}

static u128 one_minus_rat_pow_upper(u128 num, u128 den, uint64_t pwr) {
    u128 base_fp = ceil_div_u128((den - num) * SCALE_U, den);
    return pow_upper_sound(base_fp, pwr);
}

static u128 isqrt_u128(u128 n) {
    if (n == 0) return 0;
    u128 x = 1;
    while (x <= n / x) x <<= 1;
    u128 lo = x >> 1, hi = x;
    while (lo + 1 < hi) {
        u128 mid = (lo + hi) >> 1;
        if (mid <= n / mid) lo = mid;
        else hi = mid;
    }
    return lo;
}

static void gubarev_params(uint64_t q, uint64_t k, uint64_t t, uint64_t *out_a, uint64_t *out_e) {
    u128 e_tot = (u128)t * (u128)((k * (k - 1)) / 2);
    u128 m_unc = ((u128)q * (u128)(q - 1)) / 2 - e_tot;
    u128 a = (1 + isqrt_u128(1 + 8 * m_unc)) / 2;
    while ((a * (a - 1)) / 2 > m_unc) a--;
    while (((a + 1) * a) / 2 <= m_unc) a++;
    u128 e = m_unc - (a * (a - 1)) / 2;
    *out_a = (uint64_t)a;
    *out_e = (uint64_t)e;
}

static i128 gubarev_poly_upper_at_inv_theta(uint64_t q, uint64_t k, uint64_t t, uint64_t theta_int) {
    uint64_t a = 0, e = 0;
    gubarev_params(q, k, t, &a, &e);
    u128 t_a_up = one_minus_rat_pow_upper(1, theta_int, a);
    u128 t_e_lo = one_minus_rat_pow_lower(1, theta_int, e);
    u128 sub1 = t_e_lo / (u128)theta_int;
    u128 sub2 = ((u128)(q - a - 1) * SCALE_U) / (u128)theta_int;
    return (i128)t_a_up - (i128)sub1 - (i128)sub2;
}

static int cut_deletion_cert_pass(uint64_t q, uint64_t k, uint64_t t, uint64_t d0,
                                  uint64_t theta_int, u128 y_num, u128 y_den) {
    u128 e_tot = (u128)t * (u128)((k * (k - 1)) / 2);
    u128 e_cut = (u128)t * (u128)((k * k) / 4);
    u128 u_max = (2 * e_tot) / (u128)d0;
    if (u_max >= (u128)q) return 0;
    uint64_t w_min = (uint64_t)((u128)q - u_max);
    if ((u128)(d0 - 1) * y_num >= y_den) return 0;
    u128 rem_y = y_den - (u128)(d0 - 1) * y_num;
    if (y_den * y_den > (u128)theta_int * y_num * rem_y) return 0;
    u128 L_wmin = one_minus_rat_pow_lower(y_num, y_den, w_min);
    u128 L_q = one_minus_rat_pow_lower(y_num, y_den, q);
    if (L_wmin == 0 || L_q == 0) return 0;
    int ok1 = (u_max * (u128)w_min * L_wmin + e_cut * SCALE_U) < ((u128)theta_int * (u128)w_min * L_wmin);
    int ok2 = (u_max * (u128)q * L_q + e_cut * SCALE_U) < ((u128)theta_int * (u128)q * L_q);
    return ok1 && ok2;
}

static uint64_t bbbc_max_r(uint64_t q, uint64_t k, uint64_t t, uint64_t c) {
    uint64_t b = k - c;
    uint64_t best_r = 0;
    uint64_t s = 1;
    while (2 * c * s <= q) {
        uint64_t r = c * s;
        uint64_t m = (q - r + b - 1) / b;
        if ((u128)s * (u128)m <= (u128)t) {
            best_r = r;
            s++;
        } else {
            break;
        }
    }
    return best_r;
}

static i128 kr_poly_upper_at_inv_theta(uint64_t q, uint64_t r, uint64_t theta_int) {
    u128 p1 = one_minus_rat_pow_upper(1, theta_int, q - r);
    u128 p2 = one_minus_rat_pow_upper(1, theta_int, r);
    return (i128)p1 + (i128)p2 - (i128)SCALE_U;
}

static i128 kr_poly_lower_at_inv_theta(uint64_t q, uint64_t r, uint64_t theta_int) {
    u128 p1 = one_minus_rat_pow_lower(1, theta_int, q - r);
    u128 p2 = one_minus_rat_pow_lower(1, theta_int, r);
    return (i128)p1 + (i128)p2 - (i128)SCALE_U;
}

static u128 find_y_for_z(uint64_t theta_int, uint64_t d0) {
    u128 y_den = SCALE_U;
    u128 lo = ceil_div_u128(SCALE_U, theta_int);
    u128 hi = SCALE_U / (u128)d0;
    while (lo + 1 < hi) {
        u128 mid = (lo + hi) / 2;
        if ((u128)(d0 - 1) * mid < y_den) {
            u128 rem = y_den - (u128)(d0 - 1) * mid;
            if (y_den * y_den <= (u128)theta_int * mid * rem) {
                hi = mid;
                continue;
            }
        }
        lo = mid;
    }
    return hi;
}

static u128 ipow_u128(u128 base, int e) {
    u128 res = 1;
    for (int i = 0; i < e; i++) res *= base;
    return res;
}


static i128 core1_explicit_mu_num(uint64_t denom) {
    uint32_t ov_adj[6];
    memset(ov_adj, 0, sizeof(ov_adj));
    int ov_blocks[2][4] = {{0, 1, 2, 3}, {2, 3, 4, 5}};
    for (int bi = 0; bi < 2; bi++) {
        for (int a = 0; a < 4; a++) {
            for (int b = 0; b < 4; b++) {
                if (ov_blocks[bi][a] != ov_blocks[bi][b]) {
                    ov_adj[ov_blocks[bi][a]] |= (1U << ov_blocks[bi][b]);
                }
            }
        }
    }
    int i_cnt[7];
    memset(i_cnt, 0, sizeof(i_cnt));
    for (uint32_t mask = 0; mask < (1U << 6); mask++) {
        int ok = 1;
        int sz = 0;
        for (int u = 0; u < 6; u++) {
            if ((mask >> u) & 1U) {
                sz++;
                if ((ov_adj[u] & mask) != 0U) {
                    ok = 0;
                    break;
                }
            }
        }
        if (ok) i_cnt[sz]++;
    }
    i128 d = (i128)denom;
    i128 ov_num = (i128)i_cnt[0] * d * d - (i128)i_cnt[1] * d + (i128)i_cnt[2];
    return (d - 1) * (d - 1) * d * d * d - d * d * d + (d - 4) * (d - 4) * (d - 4) * ov_num - d * d * d * d * d;
}


static int run_negative_tests(void) {
    u128 y1 = find_y_for_z(105400ULL, 1750ULL);
    int neg1 = !cut_deletion_cert_pass(1000000ULL, 4ULL, 2000000ULL, 1750ULL, 105400ULL, y1, SCALE_U);
    int neg2 = (gubarev_poly_upper_at_inv_theta(100000000ULL, 6ULL, 1000000000ULL, 8950000ULL) < 0);
    int neg3 = (kr_poly_lower_at_inv_theta(20ULL, 2ULL, 12ULL) > 0);
    int neg4 = (core1_explicit_mu_num(13ULL) > 0);
    printf("NEGATIVE_CONTROL NEG1=%d NEG2=%d NEG3=%d NEG4=%d\n", neg1, neg2, neg3, neg4);
    return (neg1 && neg2 && neg3 && neg4) ? 1 : 2;
}

int main(int argc, char **argv) {
    if (argc == 2 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_tests();
    }
    if (argc != 1) {
        fprintf(stderr, "ERROR: unknown arguments\n");
        return 2;
    }

    uint64_t h = fnv1a_init();

    /* SUITE A */
    const char *names[6] = {
        "A1_q1e6_k4", "A2_q1e6_k6", "A3_q1e7_k4",
        "A4_q1e7_k6", "A5_q1e8_k4", "A6_q1e8_k6"
    };
    uint64_t qs[6] = {1000000ULL, 1000000ULL, 10000000ULL, 10000000ULL, 100000000ULL, 100000000ULL};
    uint64_t ks[6] = {4ULL, 6ULL, 4ULL, 6ULL, 4ULL, 6ULL};
    uint64_t ts[6] = {2000000ULL, 2000000ULL, 50000000ULL, 50000000ULL, 1000000000ULL, 1000000000ULL};
    uint64_t d0s[6] = {1750ULL, 2770ULL, 7500ULL, 12800ULL, 32100ULL, 51000ULL};
    uint64_t c1_his[6] = {103000ULL, 109000ULL, 910000ULL, 955000ULL, 8050000ULL, 8350000ULL};
    uint64_t bb_los[6] = {105400ULL, 114200ULL, 930400ULL, 999100ULL, 8177800ULL, 8700000ULL};
    uint64_t seps[6]   = {109000ULL, 119800ULL, 955000ULL, 1035000ULL, 8350000ULL, 8950000ULL};

    for (int i = 0; i < 6; i++) {
        uint64_t q = qs[i], k = ks[i], t = ts[i], d0 = d0s[i];
        uint64_t c1_hi = c1_his[i], bb_lo = bb_los[i], sep = seps[i];
        uint64_t r_c1 = bbbc_max_r(q, k, t, 1);
        uint64_t r_bb = bbbc_max_r(q, k, t, k / 2);
        check_cond(r_bb > r_c1, "r_bb > r_c1");
        check_cond(kr_poly_lower_at_inv_theta(q, r_c1, c1_hi) > 0, "core1 upper cert");
        check_cond(kr_poly_upper_at_inv_theta(q, r_bb, bb_lo) < 0, "BBBC lower cert");
        check_cond(c1_hi < bb_lo, "BBBC > core1 gap");
        u128 y_num = find_y_for_z(sep, d0);
        check_cond(cut_deletion_cert_pass(q, k, t, d0, sep, y_num, SCALE_U), "CutDel cert");
        check_cond(gubarev_poly_upper_at_inv_theta(q, k, t, sep) < 0, "Gubarev > sep");
        h = fnv1a_u64(h, r_c1);
        h = fnv1a_u64(h, r_bb);
        h = fnv1a_u64(h, sep);
        h = fnv1a_u64(h, (uint64_t)y_num);
        printf("SUITE_A %s r_c1=%llu r_bb=%llu C1_LT=%llu BBBC_GT=%llu CUT_LT=%llu GUB_GT=%llu\n",
               names[i], (unsigned long long)r_c1, (unsigned long long)r_bb,
               (unsigned long long)c1_hi, (unsigned long long)bb_lo,
               (unsigned long long)sep, (unsigned long long)sep);
    }

    /* SUITE B: Protein alphabet q=20, k=5, t=12 */
    {
        int B_blocks[2][2] = {{0, 1}, {2, 3}};
        int D_blocks[6][3] = {
            {4, 5, 6}, {7, 8, 9}, {10, 11, 12},
            {13, 14, 15}, {16, 17, 18}, {17, 18, 19}
        };
        uint32_t adj[20];
        memset(adj, 0, sizeof(adj));
        for (int bi = 0; bi < 2; bi++) {
            for (int di = 0; di < 6; di++) {
                int ch[5] = {B_blocks[bi][0], B_blocks[bi][1],
                             D_blocks[di][0], D_blocks[di][1], D_blocks[di][2]};
                for (int a = 0; a < 5; a++) {
                    for (int b = 0; b < 5; b++) {
                        if (ch[a] != ch[b]) adj[ch[a]] |= (1U << ch[b]);
                    }
                }
            }
        }
        uint32_t noncore_mask = ((1U << 20) - 1U) ^ 15U;
        for (int u = 0; u < 4; u++) {
            check_cond((adj[u] & noncore_mask) == noncore_mask, "prot K_{4,16}");
        }
        check_cond(ipow_u128(11, 16) + ipow_u128(11, 4) * ipow_u128(12, 12) < ipow_u128(12, 16),
                   "prot BBBC > 12");
        check_cond(ipow_u128(11, 18) + ipow_u128(11, 2) * ipow_u128(12, 16) > ipow_u128(12, 18),
                   "prot core1 < 12");
        i128 z13_num = (i128)(ipow_u128(11, 2) * ipow_u128(13, 4))
                     + (i128)(ipow_u128(10, 4) * (13 * 13 - 4 * 13 + 1))
                     - (i128)ipow_u128(13, 6);
        i128 z14_num = (i128)(ipow_u128(12, 2) * ipow_u128(14, 4))
                     + (i128)(ipow_u128(11, 4) * (14 * 14 - 4 * 14 + 1))
                     - (i128)ipow_u128(14, 6);
        check_cond(z13_num < 0 && z14_num > 0, "prot G_prot bracket");
        i128 c1_12 = core1_explicit_mu_num(12ULL);
        i128 c1_13 = core1_explicit_mu_num(13ULL);
        check_cond(c1_12 * (i128)486 == (i128)(-5) * (i128)ipow_u128(12, 5), "prot explicit core1 mu(1/12)");
        check_cond(c1_13 * (i128)371293 == (i128)12133 * (i128)ipow_u128(13, 5), "prot explicit core1 mu(1/13)");
        check_cond(c1_12 < 0 && c1_13 > 0, "prot explicit core1 bracket");
        h = fnv1a_u64(h, (uint64_t)(-z13_num));
        h = fnv1a_u64(h, (uint64_t)z14_num);
        h = fnv1a_u64(h, (uint64_t)(-c1_12));
        h = fnv1a_u64(h, (uint64_t)c1_13);
        printf("SUITE_B PROT_q20_k5_t12 PROXY_LT=12 CORE1_EXPLICIT_12_13=1 BBBC_KR_GT=12 EXACT_G_BRACKET=13_14\n");
    }

    /* SUITE C: k = 3..20 */
    int c_checked = 0;
    for (uint64_t k = 3; k <= 20; k++) {
        uint64_t c_opt = k / 2;
        uint64_t cut_val = c_opt * (k - c_opt);
        check_cond(cut_val == (k * k) / 4, "Suite C cut formula");
        uint64_t gub_val = (k * (k - 1)) / 2;
        check_cond(gub_val > cut_val, "Suite C Gubarev > cut");
        check_cond(3 * cut_val <= 2 * gub_val, "Suite C 3/2 ratio");
        if (k >= 4) check_cond(cut_val > k - 1, "Suite C BBBC > core1");
        for (uint64_t a = 0; a <= k; a++) {
            check_cond(a * (k - a) <= cut_val, "Suite C optimality");
        }
        c_checked++;
        h = fnv1a_u64(h, cut_val);
        h = fnv1a_u64(h, gub_val);
    }
    printf("SUITE_C K_SWEEP_3_20 COUNT=%d ALL_OK=1\n", c_checked);

    printf("SUMMARY A=6 B=1 C=%d\n", c_checked);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
