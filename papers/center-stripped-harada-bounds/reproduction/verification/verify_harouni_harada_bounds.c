/*
 * Float-free ISO C99 verifier (__int128 exact arithmetic)
 * Center-Stripped Commuting-Pair Inequalities and Sharp Harada Lower Bounds
 * for Finite p-Groups (Extending Louai Harouni, arXiv:2612.10552v1 & 2612.39587v1).
 *
 * Bit-for-bit identical digest to the Python verifier
 * across normal execution + --negative 1..4 + --mutate 1..4.
 * Zero floating-point types or math library calls.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef __int128 i128;
typedef unsigned __int128 u128;

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME  = 1099511628211ULL;

static const int64_t LN2_LO  = 693147LL;
static const int64_t LN2_HI  = 693148LL;
static const int64_t SCALE_L = 1000000LL;
static const int64_t SCALE_W = 1024LL;
static const int64_t D_A     = 1024000000LL;

static void mix_u64(uint64_t *h, uint64_t v) {
    for (int i = 0; i < 8; ++i) {
        *h ^= (v & 0xFFULL);
        *h *= FNV_PRIME;
        v >>= 8;
    }
}

static int i128_bit_length(i128 x) {
    int n = 0;
    while (x > 0) {
        x >>= 1;
        n++;
    }
    return n;
}

static int verify_ln2_bracket(int neg_mode, uint64_t *out_slo, uint64_t *out_shi) {
    i128 S = (i128)1000000000000000LL; /* 10^15 */
    i128 s_lo = 0, s_hi = 0;
    i128 p3 = 3;
    for (int r = 0; r < 8; ++r) {
        i128 denom = (i128)(2 * r + 1) * p3;
        i128 q = (2 * S) / denom;
        s_lo += q;
        s_hi += q + (((2 * S) % denom != 0) ? 1 : 0);
        p3 *= 9;
    }
    i128 tail_den = (i128)68 * p3;
    i128 tail_hi = (9 * S + tail_den - 1) / tail_den;
    s_hi += tail_hi;
    i128 lo_thresh = (i128)LN2_LO * (S / SCALE_L);
    i128 hi_thresh = (i128)LN2_HI * (S / SCALE_L);
    if (neg_mode == 1) {
        lo_thresh = (i128)693148 * (S / SCALE_L);
        hi_thresh = (i128)693147 * (S / SCALE_L);
    }
    *out_slo = (uint64_t)s_lo;
    *out_shi = (uint64_t)s_hi;
    return (lo_thresh < s_lo) && (s_hi < hi_thresh);
}

static i128 log2_plus_1_over_ln2_lo_scaled(i128 num, i128 den) {
    int m = i128_bit_length(num) - i128_bit_length(den);
    i128 u_num, u_den;
    if (m >= 0) {
        if (num < (den << m)) m--;
        u_num = num;
        u_den = den << m;
    } else {
        if ((num << (-m)) < den) m--;
        u_num = num << (-m);
        u_den = den;
    }
    i128 B = (i128)1000000000LL;
    i128 t_lo = (B * (u_num - u_den)) / (u_num + u_den);
    i128 t2 = (t_lo * t_lo) / B;
    i128 t3 = (t_lo * t2) / B;
    i128 t5 = (t3 * t2) / B;
    i128 t7 = (t5 * t2) / B;
    i128 ln_u_lo = 2 * (t_lo + (t3 / 3) + (t5 / 5) + (t7 / 7));
    i128 frac_part = ((ln_u_lo + B) * 1000) / LN2_HI;
    return (i128)m * SCALE_L + frac_part;
}

static int exact_chr_dual(int64_t N, int64_t q, int64_t k, int64_t b1_min, int J,
                          i128 *out_num, i128 *out_den) {
    int64_t K_b = k - q - b1_min;
    int64_t M_b = N - q - 4 * b1_min;
    if (K_b < 0 || M_b < 0) return 0;
    if (K_b == 0) {
        if (M_b != 0) return 0;
        int64_t p4 = 4;
        for (int j = 1; j <= J; ++j) {
            if (4 * j > p4) return 0;
            p4 *= 4;
        }
        *out_num = b1_min;
        *out_den = 1;
        return 1;
    }
    int64_t p4J = 1LL << (2 * J);
    if (M_b < 4 * K_b || M_b > p4J * K_b) return 0;
    int j0 = 1;
    while (j0 < J && (1LL << (2 * (j0 + 1))) * K_b <= M_b) {
        j0++;
    }
    i128 g_num, g_den, b_num, b_den, nu_num, nu_den;
    if (j0 == J) {
        if (J == 1) {
            g_num = 1; g_den = 4; b_num = 0; b_den = 1; nu_num = 0; nu_den = 1;
        } else {
            i128 d0 = (i128)3 * ((i128)1 << (2 * (J - 1)));
            g_num = 1; g_den = d0; b_num = 3 * (J - 1) - 1; b_den = 3;
            if (b1_min > 0) {
                nu_num = 4 + (i128)(3 * (J - 1) - 4) * ((i128)1 << (2 * (J - 1)));
                nu_den = d0;
            } else {
                nu_num = 0; nu_den = 1;
            }
        }
    } else {
        i128 d0 = (i128)3 * ((i128)1 << (2 * j0));
        g_num = 1; g_den = d0; b_num = 3 * j0 - 1; b_den = 3;
        if (b1_min > 0 && j0 > 1) {
            nu_num = 4 + (i128)(3 * j0 - 4) * ((i128)1 << (2 * j0));
            nu_den = d0;
        } else {
            nu_num = 0; nu_den = 1;
        }
    }
    if (nu_num < 0) return 0;
    i128 D = g_den * 3;
    i128 g_sc = g_num * 3;
    i128 b_sc = b_num * (D / b_den);
    i128 nu_sc = nu_num * (D / nu_den);
    for (int j = 1; j <= J; ++j) {
        i128 rhs = g_sc * ((i128)1 << (2 * j)) + b_sc - ((j == 1) ? nu_sc : 0);
        if ((i128)j * D > rhs) return 0;
    }
    *out_num = g_sc * (N - q) + b_sc * (k - q) - nu_sc * b1_min;
    *out_den = D;
    return 1;
}

typedef struct {
    int idx;
    i128 num;
    i128 den;
} ActiveVar;

typedef struct {
    int ok;
    i128 val_num;
    i128 val_den;
    i128 mu1_num;
    i128 mu2_num;
    i128 nu_num;
    i128 d_den;
    int n_act;
    ActiveVar act[3];
} Dual2Eq;

static Dual2Eq solve_2eq_dual_int(int64_t M_a, int64_t K_a, int I, const i128 *costs,
                                  int cap_idx, int64_t cap_val) {
    Dual2Eq res;
    memset(&res, 0, sizeof(res));
    int has_best = 0;
    i128 best_num = 0, best_den = 1;
    int best_kind = 0, b_i1 = 0, b_i2 = 0;

    /* 1. Single */
    for (int i1 = 1; i1 <= I; ++i1) {
        if ((1LL << i1) * K_a == M_a) {
            if (!(cap_idx == i1 && K_a >= cap_val)) {
                i128 vn = costs[i1 - 1] * K_a;
                if (!has_best || vn * best_den < best_num) {
                    has_best = 1; best_num = vn; best_den = 1; best_kind = 1; b_i1 = i1; b_i2 = 0;
                }
            }
        }
    }
    /* 2. Pair */
    for (int i1 = 1; i1 <= I; ++i1) {
        int64_t p1 = 1LL << i1;
        for (int i2 = i1 + 1; i2 <= I; ++i2) {
            int64_t p2 = 1LL << i2;
            int64_t den = p2 - p1;
            int64_t num2 = M_a - p1 * K_a;
            if (num2 <= 0 || num2 >= den * K_a) continue;
            int64_t num1 = den * K_a - num2;
            if (cap_idx == i2 && num2 >= cap_val * den) continue;
            if (cap_idx == i1 && num1 >= cap_val * den) continue;
            i128 vn = costs[i1 - 1] * num1 + costs[i2 - 1] * num2;
            if (!has_best || vn * best_den < best_num * den) {
                has_best = 1; best_num = vn; best_den = den; best_kind = 2; b_i1 = i1; b_i2 = i2;
            }
        }
    }
    /* 3. Cap active */
    if (cap_idx > 0 && cap_idx <= I) {
        int64_t rem_M = M_a - (1LL << cap_idx) * cap_val;
        int64_t rem_K = K_a - cap_val;
        if (rem_K >= 0 && rem_M >= 0) {
            if (rem_K == 0 && rem_M == 0) {
                i128 vn = costs[cap_idx - 1] * cap_val;
                if (!has_best || vn * best_den < best_num) {
                    has_best = 1; best_num = vn; best_den = 1; best_kind = 3; b_i1 = cap_idx; b_i2 = 0;
                }
            } else {
                for (int i1 = 1; i1 <= I; ++i1) {
                    if (i1 == cap_idx) continue;
                    if ((1LL << i1) * rem_K == rem_M) {
                        i128 vn = costs[cap_idx - 1] * cap_val + costs[i1 - 1] * rem_K;
                        if (!has_best || vn * best_den < best_num) {
                            has_best = 1; best_num = vn; best_den = 1; best_kind = 4; b_i1 = i1; b_i2 = 0;
                        }
                    }
                }
                for (int i1 = 1; i1 <= I; ++i1) {
                    if (i1 == cap_idx) continue;
                    int64_t p1 = 1LL << i1;
                    for (int i2 = i1 + 1; i2 <= I; ++i2) {
                        if (i2 == cap_idx) continue;
                        int64_t p2 = 1LL << i2;
                        int64_t den = p2 - p1;
                        int64_t num2 = rem_M - p1 * rem_K;
                        if (num2 <= 0 || num2 >= den * rem_K) continue;
                        int64_t num1 = den * rem_K - num2;
                        i128 vn = costs[cap_idx - 1] * cap_val * den
                                  + costs[i1 - 1] * num1 + costs[i2 - 1] * num2;
                        if (!has_best || vn * best_den < best_num * den) {
                            has_best = 1; best_num = vn; best_den = den; best_kind = 5; b_i1 = i1; b_i2 = i2;
                        }
                    }
                }
            }
        }
    }
    if (!has_best) return res;

    i128 mu1_num = 0, mu2_num = 0, nu_num = 0, d_den = 1;
    if (best_kind == 2 || best_kind == 5) {
        int64_t p1 = 1LL << b_i1;
        int64_t p2 = 1LL << b_i2;
        d_den = p2 - p1;
        mu1_num = costs[b_i2 - 1] - costs[b_i1 - 1];
        mu2_num = costs[b_i1 - 1] * d_den - mu1_num * p1;
    } else if (best_kind == 1 || best_kind == 4) {
        int64_t p1 = 1LL << b_i1;
        int has_lo = 0, has_hi = 0;
        i128 lo_n = 0, lo_d = 1, hi_n = 0, hi_d = 1;
        for (int i = 1; i <= I; ++i) {
            if (i == b_i1) continue;
            int64_t pi = 1LL << i;
            i128 sn, sd;
            int is_lo;
            if (pi > p1) {
                sn = costs[i - 1] - costs[b_i1 - 1];
                sd = pi - p1;
                is_lo = (best_kind == 4 && i == cap_idx);
            } else {
                sn = costs[b_i1 - 1] - costs[i - 1];
                sd = p1 - pi;
                is_lo = !(best_kind == 4 && i == cap_idx);
            }
            if (is_lo) {
                if (!has_lo || sn * lo_d > lo_n * sd) { has_lo = 1; lo_n = sn; lo_d = sd; }
            } else {
                if (!has_hi || sn * hi_d < hi_n * sd) { has_hi = 1; hi_n = sn; hi_d = sd; }
            }
        }
        if (has_lo) { mu1_num = lo_n; d_den = lo_d; }
        else if (has_hi) { mu1_num = hi_n; d_den = hi_d; }
        else { mu1_num = 0; d_den = 1; }
        mu2_num = costs[b_i1 - 1] * d_den - mu1_num * p1;
    } else {
        int64_t pc = 1LL << cap_idx;
        mu1_num = 0; d_den = 1;
        for (int i = 1; i <= I; ++i) {
            if (i == cap_idx) continue;
            i128 sn = costs[cap_idx - 1] - costs[i - 1];
            i128 sd = pc - (1LL << i);
            if (sn * d_den > mu1_num * sd) { mu1_num = sn; d_den = sd; }
        }
        int has_m2 = 0;
        for (int i = 1; i <= I; ++i) {
            if (i == cap_idx) continue;
            i128 cand = costs[i - 1] * d_den - mu1_num * (1LL << i);
            if (!has_m2 || cand < mu2_num) { has_m2 = 1; mu2_num = cand; }
        }
        if (!has_m2) mu2_num = costs[cap_idx - 1] * d_den - mu1_num * pc;
    }
    if (cap_idx > 0 && cap_idx <= I) {
        i128 gap = mu1_num * (1LL << cap_idx) + mu2_num - costs[cap_idx - 1] * d_den;
        if (gap > 0) nu_num = gap;
    }

    /* Direct independent Farkas dual check */
    for (int i = 1; i <= I; ++i) {
        i128 rhs = mu1_num * (1LL << i) + mu2_num - ((i == cap_idx) ? nu_num : 0);
        if (costs[i - 1] * d_den < rhs) {
            fprintf(stderr, "FATAL: Farkas 2eq inequality failed\n");
            exit(1);
        }
    }
    i128 dual_val_num = mu1_num * M_a + mu2_num * K_a - ((cap_idx > 0 && cap_idx <= I) ? nu_num * cap_val : 0);
    if (dual_val_num * best_den != best_num * d_den) {
        fprintf(stderr, "FATAL: Farkas strong duality mismatch\n");
        exit(1);
    }

    res.ok = 1;
    res.val_num = best_num; res.val_den = best_den;
    res.mu1_num = mu1_num; res.mu2_num = mu2_num; res.nu_num = nu_num; res.d_den = d_den;
    if (best_kind == 1) {
        res.n_act = 1;
        res.act[0] = (ActiveVar){b_i1, K_a, 1};
    } else if (best_kind == 2) {
        int64_t den = (1LL << b_i2) - (1LL << b_i1);
        int64_t num2 = M_a - (1LL << b_i1) * K_a;
        res.n_act = 2;
        res.act[0] = (ActiveVar){b_i1, den * K_a - num2, den};
        res.act[1] = (ActiveVar){b_i2, num2, den};
    } else if (best_kind == 3) {
        res.n_act = 1;
        res.act[0] = (ActiveVar){cap_idx, cap_val, 1};
    } else if (best_kind == 4) {
        res.n_act = 2;
        res.act[0] = (ActiveVar){cap_idx, cap_val, 1};
        res.act[1] = (ActiveVar){b_i1, K_a - cap_val, 1};
    } else {
        int64_t rem_M = M_a - (1LL << cap_idx) * cap_val;
        int64_t rem_K = K_a - cap_val;
        int64_t den = (1LL << b_i2) - (1LL << b_i1);
        int64_t num2 = rem_M - (1LL << b_i1) * rem_K;
        res.n_act = 3;
        res.act[0] = (ActiveVar){cap_idx, cap_val, 1};
        res.act[1] = (ActiveVar){b_i1, den * rem_K - num2, den};
        res.act[2] = (ActiveVar){b_i2, num2, den};
    }
    return res;
}

typedef struct {
    int ok;
    i128 s0_num;
    i128 lam_num;
    i128 mu1_num;
    i128 mu2_num;
    i128 nu_num;
    i128 d_den;
    i128 RHS_sc;
    i128 A_sc[12];
} CshkCert;

static int eval_lam_helper(int64_t M_a, int64_t K_a, int I, int cap_idx, int64_t cap_val,
                           i128 TOTAL_DEN, i128 RHS_sc, const i128 *A_sc, i128 lam_num,
                           i128 *g_num, i128 *g_den, i128 *subg, Dual2Eq *out_d) {
    i128 costs[12];
    for (int i = 1; i <= I; ++i) {
        costs[i - 1] = (i128)i * TOTAL_DEN - lam_num * A_sc[i - 1];
    }
    Dual2Eq d = solve_2eq_dual_int(M_a, K_a, I, costs, cap_idx, cap_val);
    if (!d.ok) return 0;
    *g_num = lam_num * RHS_sc * d.val_den + d.val_num;
    *g_den = TOTAL_DEN * d.val_den;
    i128 cd = 1;
    for (int t = 0; t < d.n_act; ++t) {
        if (d.act[t].den > cd) cd = d.act[t].den;
    }
    i128 sum_A = 0;
    for (int t = 0; t < d.n_act; ++t) {
        sum_A += A_sc[d.act[t].idx - 1] * d.act[t].num * (cd / d.act[t].den);
    }
    *subg = RHS_sc * cd - sum_A;
    *out_d = d;
    return 1;
}

static i128 est_S16(const Dual2Eq *d, const i128 *w_sc) {
    i128 cd = 1;
    for (int t = 0; t < d->n_act; ++t) {
        if (d->act[t].den > cd) cd = d->act[t].den;
    }
    i128 acc = 0;
    for (int t = 0; t < d->n_act; ++t) {
        acc += w_sc[d->act[t].idx - 1] * d->act[t].num * (cd / d->act[t].den);
    }
    return (acc * 16) / (SCALE_W * cd);
}

static CshkCert certify_cshk_pure_int(int n, int nz, int nq, int64_t k,
                                      i128 targ_num, i128 targ_den, int mut_a_cap) {
    CshkCert cert;
    memset(&cert, 0, sizeof(cert));
    int64_t N = 1LL << n;
    int64_t z = 1LL << nz;
    int64_t q = 1LL << nq;
    int I = (n - nz - 1 < n - nq) ? (n - nz - 1) : (n - nq);
    int cap_idx = (n - nq <= I) ? (n - nq) : 0;
    int64_t cap_val = (nq == 3) ? (6 + mut_a_cap) : (q - 1);
    int64_t K_a = k - z;
    int64_t M_a = N - z;
    i128 Omega_nc = (i128)N * K_a - (i128)z * M_a;
    if (Omega_nc <= 0) return cert;

    i128 w_sc[12];
    for (int i = 1; i <= I; ++i) {
        int64_t sz = 1LL << i;
        int64_t rem = (N / sz) - 2 * z;
        if (rem < 0) rem = 0;
        i128 loc_sc = ((i128)z * SCALE_W) / sz + (i128)rem * (SCALE_W / 2);
        i128 cap_w = (i128)K_a * SCALE_W;
        w_sc[i - 1] = (loc_sc < cap_w) ? loc_sc : cap_w;
    }

    i128 s0_num = (i128)K_a * K_a * 16;
    i128 LAM_DEN = (i128)N * 65536;
    i128 TOTAL_DEN = (i128)D_A * LAM_DEN;

    for (int it = 0; it < 5; ++it) {
        i128 L0_sc = log2_plus_1_over_ln2_lo_scaled(Omega_nc * 16, s0_num);
        i128 RHS_sc = Omega_nc * L0_sc * (SCALE_W / 2);
        i128 cs_num = Omega_nc * 8 * (i128)SCALE_L * (i128)SCALE_L;
        i128 cs_den = s0_num * LN2_LO;
        i128 C_S_hi_sc = (cs_num + cs_den - 1) / cs_den;
        i128 A_sc[12];
        for (int i = 1; i <= I; ++i) {
            A_sc[i - 1] = (i128)(N - z * (1LL << i)) * i * D_A + C_S_hi_sc * w_sc[i - 1];
        }

        i128 lo = 0, hi = 4 * 65536;
        i128 gn, gd, sg;
        Dual2Eq d;
        for (int t = 0; t < 10; ++t) {
            if (!eval_lam_helper(M_a, K_a, I, cap_idx, cap_val, TOTAL_DEN, RHS_sc, A_sc, hi, &gn, &gd, &sg, &d))
                return cert;
            if (gn * targ_den > targ_num * gd) {
                cert.ok = 1; cert.s0_num = s0_num; cert.lam_num = hi;
                cert.mu1_num = d.mu1_num; cert.mu2_num = d.mu2_num; cert.nu_num = d.nu_num; cert.d_den = d.d_den;
                cert.RHS_sc = RHS_sc;
                for (int i = 0; i < I; ++i) cert.A_sc[i] = A_sc[i];
                return cert;
            }
            if (sg <= 0) break;
            hi *= 2;
        }
        for (int t = 0; t < 22; ++t) {
            i128 mid = (lo + hi) / 2;
            if (mid == lo) break;
            if (!eval_lam_helper(M_a, K_a, I, cap_idx, cap_val, TOTAL_DEN, RHS_sc, A_sc, mid, &gn, &gd, &sg, &d))
                return cert;
            if (gn * targ_den > targ_num * gd) {
                cert.ok = 1; cert.s0_num = s0_num; cert.lam_num = mid;
                cert.mu1_num = d.mu1_num; cert.mu2_num = d.mu2_num; cert.nu_num = d.nu_num; cert.d_den = d.d_den;
                cert.RHS_sc = RHS_sc;
                for (int i = 0; i < I; ++i) cert.A_sc[i] = A_sc[i];
                return cert;
            }
            if (sg > 0) lo = mid;
            else if (sg < 0) hi = mid;
            else break;
        }
        Dual2Eq d_lo, d_hi;
        eval_lam_helper(M_a, K_a, I, cap_idx, cap_val, TOTAL_DEN, RHS_sc, A_sc, lo, &gn, &gd, &sg, &d_lo);
        eval_lam_helper(M_a, K_a, I, cap_idx, cap_val, TOTAL_DEN, RHS_sc, A_sc, hi, &gn, &gd, &sg, &d_hi);
        i128 s_new = (est_S16(&d_lo, w_sc) + est_S16(&d_hi, w_sc)) / 2;
        if (s_new < 1) s_new = 1;
        if (s_new == s0_num) break;
        s0_num = s_new;
    }
    return cert;
}

/* Real finite p-group verification via explicit Cayley tables (order <= 32) */
static int check_cayley_group(int N, int p, const int tbl[32][32], int expect_eq,
                              int mutate_u, uint64_t *dig) {
    int ident = -1;
    for (int x = 0; x < N; ++x) {
        int ok = 1;
        for (int y = 0; y < N; ++y) if (tbl[x][y] != y) { ok = 0; break; }
        if (ok) { ident = x; break; }
    }
    if (ident < 0) return 0;
    int inv[32];
    for (int x = 0; x < N; ++x) {
        for (int y = 0; y < N; ++y) if (tbl[x][y] == ident) { inv[x] = y; break; }
    }
    int is_z[32];
    int z = 0;
    for (int x = 0; x < N; ++x) {
        int ok = 1;
        for (int y = 0; y < N; ++y) if (tbl[x][y] != tbl[y][x]) { ok = 0; break; }
        is_z[x] = ok;
        if (ok) z++;
    }
    int seen[32] = {0};
    int a_of[32] = {0};
    int cl_sz[32];
    int k = 0;
    for (int x = 0; x < N; ++x) {
        if (seen[x]) continue;
        int in_cl[32] = {0};
        int sz = 0;
        for (int g = 0; g < N; ++g) {
            int c = tbl[tbl[g][x]][inv[g]];
            if (!in_cl[c]) { in_cl[c] = 1; sz++; }
        }
        for (int u = 0; u < N; ++u) {
            if (in_cl[u]) { seen[u] = 1; a_of[u] = sz; }
        }
        cl_sz[k++] = sz;
    }
    int64_t om_cnt = 0;
    int64_t s_nc_N2 = 0;
    for (int x = 0; x < N; ++x) {
        if (is_z[x]) continue;
        for (int y = 0; y < N; ++y) {
            if (is_z[y]) continue;
            if (tbl[x][y] == tbl[y][x]) {
                om_cnt++;
                s_nc_N2 += (int64_t)(N / a_of[x]) * (N / a_of[y]);
            }
        }
    }
    int64_t om_formula = (int64_t)N * (k - 2 * z) + (int64_t)z * z;
    if (om_cnt != om_formula) return 0;

    int64_t u_N2 = 0;
    int64_t lhs_exp = 0;
    for (int c = 0; c < k; ++c) {
        int sz = cl_sz[c];
        if (sz == 1) continue;
        int64_t loc_N2 = (int64_t)(p - 1) * z * (N / sz) * N
                         + (int64_t)((N / sz) - p * z) * (N / p) * N;
        int64_t cap_N2 = (int64_t)(k - z) * N * N;
        u_N2 += (loc_N2 < cap_N2) ? loc_N2 : cap_N2;
        int vp = 0, tmp = sz;
        while (tmp > 1) { tmp /= p; vp++; }
        lhs_exp += 2LL * (N - z * sz) * vp;
    }
    if (mutate_u) u_N2 -= 1;
    if (s_nc_N2 > u_N2) return 0;
    if (expect_eq && s_nc_N2 != u_N2) return 0;

    mix_u64(dig, (uint64_t)N);
    mix_u64(dig, (uint64_t)z);
    mix_u64(dig, (uint64_t)k);
    mix_u64(dig, (uint64_t)om_cnt);
    mix_u64(dig, (uint64_t)s_nc_N2);
    mix_u64(dig, (uint64_t)lhs_exp);
    return 1;
}

static int verify_real_groups_theorem1(uint64_t *dig, int neg_mode) {
    int tbl[32][32];
    /* 1..3: D_8, D_16, D_32 */
    int ms[3] = {4, 8, 16};
    for (int idx = 0; idx < 3; ++idx) {
        int m = ms[idx];
        int N = 2 * m;
        for (int x = 0; x < N; ++x) {
            int a1 = x / 2, b1 = x % 2;
            for (int y = 0; y < N; ++y) {
                int a2 = y / 2, b2 = y % 2;
                int a3 = (a1 + ((b1 == 0) ? a2 : (m - a2))) % m;
                int b3 = b1 ^ b2;
                tbl[x][y] = a3 * 2 + b3;
            }
        }
        int mut = (neg_mode == 2 && m == 8) ? 1 : 0;
        if (!check_cayley_group(N, 2, tbl, 1, mut, dig)) return 0;
    }
    /* 4: Q_8 */
    static const int q8_s[4][4] = {{1,1,1,1},{1,-1,1,-1},{1,-1,-1,1},{1,1,-1,-1}};
    static const int q8_i[4][4] = {{0,1,2,3},{1,0,3,2},{2,3,0,1},{3,2,1,0}};
    for (int x = 0; x < 8; ++x) {
        int s1 = (x < 4) ? 1 : -1, i1 = x % 4;
        for (int y = 0; y < 8; ++y) {
            int s2 = (y < 4) ? 1 : -1, i2 = y % 4;
            int s3 = s1 * s2 * q8_s[i1][i2];
            int i3 = q8_i[i1][i2];
            tbl[x][y] = ((s3 == 1) ? 0 : 4) + i3;
        }
    }
    if (!check_cayley_group(8, 2, tbl, 1, 0, dig)) return 0;

    /* 5: M_16 */
    for (int x = 0; x < 16; ++x) {
        int a1 = x / 2, b1 = x % 2;
        for (int y = 0; y < 16; ++y) {
            int a2 = y / 2, b2 = y % 2;
            int a3 = (a1 + ((b1 == 0) ? a2 : 5 * a2)) % 8;
            tbl[x][y] = a3 * 2 + (b1 ^ b2);
        }
    }
    if (!check_cayley_group(16, 2, tbl, 1, 0, dig)) return 0;

    /* 6: C_4 wr C_2 (order 32) */
    for (int x = 0; x < 32; ++x) {
        int a1 = (x / 8) % 4, b1 = (x / 2) % 4, t1 = x % 2;
        for (int y = 0; y < 32; ++y) {
            int a2 = (y / 8) % 4, b2 = (y / 2) % 4, t2 = y % 2;
            int a3, b3, t3;
            if (t1 == 0) { a3 = (a1 + a2) % 4; b3 = (b1 + b2) % 4; t3 = t2; }
            else         { a3 = (a1 + b2) % 4; b3 = (b1 + a2) % 4; t3 = 1 - t2; }
            tbl[x][y] = a3 * 8 + b3 * 2 + t3;
        }
    }
    if (!check_cayley_group(32, 2, tbl, 1, 0, dig)) return 0;

    /* 7: Heisenberg H_3(F_3) (order 27, p=3) */
    for (int x = 0; x < 27; ++x) {
        int a1 = x / 9, b1 = (x / 3) % 3, c1 = x % 3;
        for (int y = 0; y < 27; ++y) {
            int a2 = y / 9, b2 = (y / 3) % 3, c2 = y % 3;
            int a3 = (a1 + a2) % 3, b3 = (b1 + b2) % 3, c3 = (c1 + c2 + a1 * b2) % 3;
            tbl[x][y] = a3 * 9 + b3 * 3 + c3;
        }
    }
    if (!check_cayley_group(27, 3, tbl, 1, 0, dig)) return 0;
    return 1;
}

static int verify_theorem3_all_primes(uint64_t *dig, int neg_mode) {
    static const int64_t primes[15] = {2,3,5,7,11,13,17,19,23,29,31,37,41,43,47};
    for (int idx = 0; idx < 15; ++idx) {
        i128 p = primes[idx];
        i128 p2 = p * p, p3 = p2 * p, p4 = p3 * p, p5 = p4 * p;
        i128 e3 = (p2 - 1) - (p - 1);
        if (e3 != p * (p - 1)) return 0;

        i128 D4 = p2 * (p - 1), al4 = p, be4 = p2 * (p - 2), ga4 = 1;
        if (D4 < al4 * p + be4) return 0;
        if (2 * D4 < al4 * p2 + be4) return 0;
        if (D4 > ga4 * p2 + be4) return 0;
        i128 lb4 = p4 * (al4 - ga4) + (ga4 + be4) * p2 - (al4 + be4) * p;
        i128 t4 = 2 * p * (p - 1);
        if (neg_mode == 3 && p == 3) t4 += 1;
        if (lb4 < t4 * D4) return 0;
        if (p2 * (p - 1) < t4) return 0;
        if (p >= 3 && p2 * (p - 1) <= t4) return 0;

        i128 D5 = p2 * (p2 - 1), al5 = 2 * p, be5 = p2 * (p2 - 3), ga5 = 2;
        if (D5 < al5 * p + be5) return 0;
        if (2 * D5 < al5 * p2 + be5) return 0;
        if (3 * D5 < al5 * p3 + be5) return 0;
        if (D5 > ga5 * p2 + be5) return 0;
        if (2 * D5 > ga5 * p4 + be5) return 0;
        i128 t5 = 3 * p * (p - 1);
        i128 lb5_12 = p5 * (al5 - ga5) + (ga5 + be5) * p2 - (al5 + be5) * p;
        if (lb5_12 != t5 * D5) return 0;
        i128 lb5_13 = p5 * (al5 - ga5) + (ga5 + be5) * p3 - (al5 + be5) * p;
        if (lb5_13 <= t5 * D5) return 0;
        if (p4 - 2 * p + 1 <= t5) return 0;
        i128 lb5_22 = p5 * (al4 - ga4) + (ga4 + be4) * p2 - (al4 + be4) * p2;
        if (lb5_22 != (p3 - 1) * D4 || (p3 - 1) <= t5) return 0;
        i128 lb5_23 = p5 * (al4 - ga4) + (ga4 + be4) * p3 - (al4 + be4) * p2;
        if (lb5_23 <= t5 * D4) return 0;
        if (p3 * (p - 1) <= t5) return 0;

        mix_u64(dig, (uint64_t)p);
        mix_u64(dig, (uint64_t)e3);
        mix_u64(dig, (uint64_t)(lb4 / D4));
        mix_u64(dig, (uint64_t)(lb5_12 / D5));
        mix_u64(dig, (uint64_t)(lb5_22 / D4));
    }
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0 && i + 1 < argc) {
            neg_mode = atoi(argv[++i]);
        } else if (strcmp(argv[i], "--mutate") == 0 && i + 1 < argc) {
            mut_mode = atoi(argv[++i]);
        } else {
            fprintf(stderr, "Usage: %s [--negative 1..4] [--mutate 1..4]\n", argv[0]);
            return 2;
        }
    }

    uint64_t dig = FNV_OFFSET;
    uint64_t s_lo = 0, s_hi = 0;
    if (!verify_ln2_bracket(neg_mode, &s_lo, &s_hi)) {
        printf("FAIL: ln(2) rational bracket check failed\n");
        return 1;
    }
    mix_u64(&dig, s_lo);
    mix_u64(&dig, s_hi);

    if (!verify_real_groups_theorem1(&dig, neg_mode)) {
        printf("FAIL: real-group Theorem 1 verification failed\n");
        return 1;
    }
    if (!verify_theorem3_all_primes(&dig, neg_mode)) {
        printf("FAIL: Theorem 3 prime-power verification failed\n");
        return 1;
    }

    int64_t total_plain = 0, total_cshk = 0, total_ties = 0;
    for (int n = 4; n <= 12; ++n) {
        int64_t N = 1LL << n;
        int64_t e_D = 2 * n - 4;
        if (neg_mode == 4 && n == 10) e_D = 22;
        if (mut_mode == 1 && n == 9)  e_D = 20;
        if (mut_mode == 2 && n == 4)  e_D = 4;
        if (mut_mode == 3 && n == 12) e_D = 24;
        int64_t plain_n = 0, cshk_n = 0, ties_n = 0;
        for (int nz = 1; nz < n - 1; ++nz) {
            for (int nq = 3; nq < n; ++nq) {
                int64_t z = 1LL << nz;
                int64_t q = 1LL << nq;
                int I = (n - nz - 1 < n - nq) ? (n - nz - 1) : (n - nq);
                int J = (n - nz) / 2;
                int64_t b1_min = (nq == 3) ? 2 : 0;
                int cap_idx = (n - nq <= I) ? (n - nq) : 0;
                int64_t cap_val = (nq == 3) ? 6 : (q - 1);
                int mut_a_cap = 0;
                if (mut_mode == 4 && n == 10 && nz == 1 && nq == 3) {
                    cap_val = 7;
                    mut_a_cap = 1;
                }
                int64_t k_min = ((z > q) ? z : q) + 1;
                int64_t k_max1 = z + (N - z) / 2;
                int64_t k_max2 = q + (N - q) / 4;
                int64_t k_max = (k_max1 < k_max2) ? k_max1 : k_max2;
                i128 plain_costs[12];
                for (int i = 1; i <= I; ++i) plain_costs[i - 1] = i;

                for (int64_t k = k_min; k <= k_max; ++k) {
                    i128 mx_n, mx_d;
                    if (!exact_chr_dual(N, q, k, b1_min, J, &mx_n, &mx_d)) continue;
                    Dual2Eq pd = solve_2eq_dual_int(N - z, k - z, I, plain_costs, cap_idx, cap_val);
                    if (!pd.ok) continue;
                    i128 diff_num = pd.val_num * mx_d - mx_n * pd.val_den;
                    int64_t eD_eff = (mut_mode == 4 && n == 10 && nz == 1 && nq == 3) ? 21 : e_D;
                    i128 rhs_num = (i128)eD_eff * pd.val_den * mx_d;
                    if (diff_num > rhs_num) {
                        plain_n++;
                    } else if (n == 4 && mut_mode != 2 && diff_num == rhs_num) {
                        ties_n++;
                    } else {
                        i128 targ_n = (i128)eD_eff * mx_d + mx_n;
                        i128 targ_d = mx_d;
                        CshkCert cert = certify_cshk_pure_int(n, nz, nq, k, targ_n, targ_d, mut_a_cap);
                        if (!cert.ok) {
                            printf("FAIL: CSHK failed at n=%d, nz=%d, nq=%d, k=%lld\n", n, nz, nq, (long long)k);
                            return 1;
                        }
                        i128 TOTAL_DEN = (i128)D_A * ((i128)N * 65536);
                        for (int i = 1; i <= I; ++i) {
                            i128 c_i = (i128)i * TOTAL_DEN - cert.lam_num * cert.A_sc[i - 1];
                            i128 f_rhs = cert.mu1_num * (1LL << i) + cert.mu2_num
                                         - ((i == cap_idx) ? cert.nu_num : 0);
                            if (c_i * cert.d_den < f_rhs) {
                                printf("FAIL: Independent CSHK Farkas dual check failed\n");
                                return 1;
                            }
                        }
                        i128 lb_num = cert.lam_num * cert.RHS_sc * cert.d_den
                                      + cert.mu1_num * (N - z) + cert.mu2_num * (k - z)
                                      - ((cap_idx > 0) ? cert.nu_num * cap_val : 0);
                        i128 lb_den = TOTAL_DEN * cert.d_den;
                        if (lb_num * targ_d <= targ_n * lb_den) {
                            printf("FAIL: Independent CSHK bound not strictly > target\n");
                            return 1;
                        }
                        cshk_n++;
                    }
                }
            }
        }
        total_plain += plain_n;
        total_cshk += cshk_n;
        total_ties += ties_n;
        mix_u64(&dig, (uint64_t)n);
        mix_u64(&dig, (uint64_t)plain_n);
        mix_u64(&dig, (uint64_t)cshk_n);
        mix_u64(&dig, (uint64_t)ties_n);
        printf("ORDER_2^%02d N=%4lld e_D=%2lld plain_farkas=%5lld cshk_farkas=%4lld ties=%lld PASS\n",
               n, (long long)N, (long long)e_D, (long long)plain_n, (long long)cshk_n, (long long)ties_n);
    }

    printf("SUMMARY total_plain=%lld total_cshk=%lld total_ties=%lld total_certified=%lld\n",
           (long long)total_plain, (long long)total_cshk, (long long)total_ties,
           (long long)(total_plain + total_cshk + total_ties));
    printf("DIGEST=%016llx\n", (unsigned long long)dig);
    printf("ALL_CHECKS_PASSED\n");
    return 0;
}
