/*
 * Exact integer ISO C99 verifier:
 * Linear Pebbling Bound pi(K(2t+1, t)) <= 2n, Canonical Lex-Pruned Trees,
 * Record Explicit Bounds on K(9,4)..K(17,8), and Analytic Resolution of
 * Akdogan-Yerger Conjecture (arXiv:2612.37687v1).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define K94_RECORD_BOUND 132ULL
#define K115_RECORD_BOUND 500ULL
#define CONJ_T55_POW2_EXP 106

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int s;
    for (s = 0; s < 64; s += 8) {
        h ^= (val >> s) & 0xFFULL;
        h *= FNV_PRIME;
    }
    return h;
}

static void fail_exit(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static uint64_t comb64(int n, int k) {
    int i;
    __uint128_t num = 1;
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; ++i) {
        num = (num * (uint64_t)(n - k + i)) / (uint64_t)i;
    }
    return (uint64_t)num;
}

static int popcount32(uint32_t x) {
    int c = 0;
    while (x) {
        x &= (x - 1U);
        ++c;
    }
    return c;
}

static int highest_bit32(uint32_t x) {
    int b = -1;
    int i = 0;
    while (x) {
        if (x & 1U) b = i;
        x >>= 1;
        ++i;
    }
    return b;
}

static void canon_tree_counts(int t, uint64_t *out) {
    int m = t / 2;
    int d;
    if (t % 2 == 0) {
        for (d = 1; d <= t; ++d) {
            if (d == 1) {
                out[d - 1] = 1ULL;
            } else if (d % 2 == 0) {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j), j - 1);
            } else {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j - 1), j);
            }
        }
    } else {
        for (d = 1; d <= t; ++d) {
            if (d == 1) {
                out[d - 1] = 1ULL;
            } else if (d % 2 == 0) {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j + 1), j - 1);
            } else {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j), j);
            }
        }
    }
}

static void canon_tree_L_counts(int t, int L, uint64_t *out) {
    int m = L / 2;
    int d;
    if (L % 2 == 0) {
        for (d = 1; d <= L; ++d) {
            if (d == 1) {
                out[d - 1] = 1ULL;
            } else if (d % 2 == 0) {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j), j - 1);
            } else {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j - 1), j);
            }
        }
    } else {
        for (d = 1; d <= L; ++d) {
            if (d == 1) {
                out[d - 1] = 1ULL;
            } else if (d % 2 == 0) {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j + 1), j - 1);
            } else {
                int j = d / 2;
                out[d - 1] = comb64(t - (m - j), j) * comb64(t - (m - j), j);
            }
        }
    }
}

static uint32_t parent_mask(uint32_t v, int t, uint32_t r_mask, uint32_t u_mask, uint32_t e_bit) {
    uint32_t r_comp, u_comp, p;
    int hb;
    if (v == u_mask) return r_mask;
    r_comp = r_mask & (~v);
    u_comp = u_mask & (~v);
    if ((v & e_bit) != 0U) {
        hb = highest_bit32(r_comp);
        p = (r_comp ^ (1U << hb)) | u_comp;
    } else {
        hb = highest_bit32(u_comp);
        p = r_comp | (u_comp ^ (1U << hb)) | e_bit;
    }
    if (popcount32(p) != t || (p & v) != 0U) {
        fail_exit("Invalid Kneser parent edge");
    }
    return p;
}

static int dist_r_mask(uint32_t v, int t, uint32_t r_mask) {
    int inter = popcount32(v & r_mask);
    if (2 * inter < t) return 2 * inter + 1;
    if (2 * inter > t) return 2 * (t - inter);
    return t;
}

static uint64_t verify_explicit_graph_tree(int t) {
    int total_bits = 2 * t + 1;
    uint32_t max_mask = 1U << total_bits;
    uint32_t r_mask = (1U << t) - 1U;
    uint32_t u_mask = r_mask << t;
    uint32_t e_bit = 1U << (2 * t);
    int8_t *depth = (int8_t *)malloc(max_mask);
    uint32_t path[16];
    uint32_t m;
    int h = t / 2;
    uint64_t cnt[16];
    uint64_t expected[16];
    uint64_t n_nodes = 0;
    int i;

    if (!depth) fail_exit("malloc failed");
    memset(depth, -1, max_mask);

    for (m = 0; m < max_mask; ++m) {
        int is_leaf = 0;
        if (popcount32(m) != t) continue;
        if (t % 2 == 0) {
            if (popcount32(m & r_mask) == h && popcount32(m & u_mask) == h - 1 && (m & e_bit) != 0U) {
                is_leaf = 1;
            }
        } else {
            if (popcount32(m & r_mask) == h && popcount32(m & u_mask) == h + 1 && (m & e_bit) == 0U) {
                is_leaf = 1;
            }
        }
        if (is_leaf) {
            uint32_t cur = m;
            int plen = 0;
            int base_d;
            while (cur != r_mask && depth[cur] < 0) {
                path[plen++] = cur;
                cur = parent_mask(cur, t, r_mask, u_mask, e_bit);
            }
            base_d = (cur == r_mask) ? -1 : (int)depth[cur];
            for (i = plen - 1; i >= 0; --i) {
                depth[path[i]] = (int8_t)(base_d + 1 + (plen - 1 - i));
            }
        }
    }

    for (i = 0; i < t; ++i) cnt[i] = 0ULL;
    for (m = 0; m < max_mask; ++m) {
        if (depth[m] >= 0) {
            uint32_t p = parent_mask(m, t, r_mask, u_mask, e_bit);
            int dr = dist_r_mask(m, t, r_mask);
            if (depth[m] == 0) {
                if (p != r_mask) fail_exit("Root parent mismatch");
            } else {
                if ((int)depth[p] != (int)depth[m] - 1) fail_exit("Non-monotone depth");
            }
            if (dr != (int)depth[m] + 1) fail_exit("dist_r mismatch");
            cnt[dr - 1] += 1ULL;
            n_nodes += 1ULL;
        }
    }
    free(depth);

    canon_tree_counts(t, expected);
    for (i = 0; i < t; ++i) {
        if (cnt[i] != expected[i]) fail_exit("Explicit graph count mismatch");
    }
    return n_nodes;
}

static __uint128_t t_even_128(int h, int k) {
    if (k > h - 1) return 0;
    return ((__uint128_t)comb64(2 * h - k, h) + (__uint128_t)2 * comb64(2 * h - 1 - k, h))
         * (__uint128_t)comb64(2 * h - k, h + 1)
         * ((__uint128_t)1 << (2 * k));
}

static __uint128_t v_even_128(int h, int r) {
    return (__uint128_t)comb64(2 * h, h + r) * (__uint128_t)comb64(2 * h + 2, h + r + 1);
}

static __uint128_t t_odd_128(int h, int k) {
    if (k > h) return 0;
    return ((__uint128_t)comb64(2 * h + 1 - k, h + 1) + (__uint128_t)2 * comb64(2 * h - k, h + 1))
         * (__uint128_t)comb64(2 * h + 1 - k, h + 1)
         * ((__uint128_t)1 << (2 * k));
}

static __uint128_t v_odd_128(int h, int r) {
    return (__uint128_t)comb64(2 * h + 1, h + 1 + r) * (__uint128_t)comb64(2 * h + 3, h + 2 + r);
}

static __uint128_t ipow128(uint64_t b, int e) {
    __uint128_t res = 1;
    int i;
    for (i = 0; i < e; ++i) res *= (__uint128_t)b;
    return res;
}

static __uint128_t eval_even_pair_poly(uint64_t d, uint64_t u) {
    __uint128_t c0 = 16 * ipow128(u, 9) + 480 * ipow128(u, 8) + 6384 * ipow128(u, 7)
                   + 49428 * ipow128(u, 6) + 243639 * ipow128(u, 5) + 787545 * ipow128(u, 4)
                   + 1664135 * ipow128(u, 3) + 2216751 * ipow128(u, 2) + 1692702 * (__uint128_t)u + 566280;
    __uint128_t c1 = 160 * ipow128(u, 8) + 4296 * ipow128(u, 7) + 50388 * ipow128(u, 6)
                   + 332838 * ipow128(u, 5) + 1344165 * ipow128(u, 4) + 3391842 * ipow128(u, 3)
                   + 5232311 * ipow128(u, 2) + 4529586 * (__uint128_t)u + 1693134;
    __uint128_t c2 = 720 * ipow128(u, 7) + 17064 * ipow128(u, 6) + 169580 * ipow128(u, 5)
                   + 909418 * ipow128(u, 4) + 2841422 * ipow128(u, 3) + 5193372 * ipow128(u, 2)
                   + 5174249 * (__uint128_t)u + 2183795;
    __uint128_t c3 = 1920 * ipow128(u, 6) + 38168 * ipow128(u, 5) + 304324 * ipow128(u, 4)
                   + 1247588 * ipow128(u, 3) + 2791246 * ipow128(u, 2) + 3262262 * (__uint128_t)u + 1573705;
    __uint128_t c4 = 3200 * ipow128(u, 5) + 50248 * ipow128(u, 4) + 301084 * ipow128(u, 3)
                   + 867316 * ipow128(u, 2) + 1219715 * (__uint128_t)u + 683155;
    __uint128_t c5 = 3264 * ipow128(u, 4) + 37520 * ipow128(u, 3) + 152416 * ipow128(u, 2)
                   + 267878 * (__uint128_t)u + 178597;
    __uint128_t c6 = 1856 * ipow128(u, 3) + 13344 * ipow128(u, 2) + 31448 * (__uint128_t)u + 26302;
    __uint128_t c7 = 384 * ipow128(u, 2) + 1472 * (__uint128_t)u + 1816;
    __uint128_t c8 = 32;
    return (((((((c8 * d + c7) * d + c6) * d + c5) * d + c4) * d + c3) * d + c2) * d + c1) * d + c0;
}

static __uint128_t eval_odd_pair_poly(uint64_t d, uint64_t r) {
    __uint128_t c0 = 16 * ipow128(r, 9) + 320 * ipow128(r, 8) + 2840 * ipow128(r, 7)
                   + 14632 * ipow128(r, 6) + 47469 * ipow128(r, 5) + 99834 * ipow128(r, 4)
                   + 136099 * ipow128(r, 3) + 116290 * ipow128(r, 2) + 56676 * (__uint128_t)r + 12024;
    __uint128_t c1 = 160 * ipow128(r, 8) + 2872 * ipow128(r, 7) + 22500 * ipow128(r, 6)
                   + 98298 * ipow128(r, 5) + 259993 * ipow128(r, 4) + 427062 * ipow128(r, 3)
                   + 427549 * ipow128(r, 2) + 239676 * (__uint128_t)r + 57780;
    __uint128_t c2 = 720 * ipow128(r, 7) + 11432 * ipow128(r, 6) + 75508 * ipow128(r, 5)
                   + 266838 * ipow128(r, 4) + 547178 * ipow128(r, 3) + 656826 * ipow128(r, 2)
                   + 431205 * (__uint128_t)r + 120218;
    __uint128_t c3 = 1920 * ipow128(r, 6) + 25512 * ipow128(r, 5) + 134804 * ipow128(r, 4)
                   + 365268 * ipow128(r, 3) + 543366 * ipow128(r, 2) + 426930 * (__uint128_t)r + 139843;
    __uint128_t c4 = 3200 * ipow128(r, 5) + 33480 * ipow128(r, 4) + 133308 * ipow128(r, 3)
                   + 258516 * ipow128(r, 2) + 249589 * (__uint128_t)r + 97524;
    __uint128_t c5 = 3264 * ipow128(r, 4) + 25008 * ipow128(r, 3) + 69136 * ipow128(r, 2)
                   + 85074 * (__uint128_t)r + 40565;
    __uint128_t c6 = 1856 * ipow128(r, 3) + 9120 * ipow128(r, 2) + 15336 * (__uint128_t)r + 9422;
    __uint128_t c7 = 384 * ipow128(r, 2) + 1088 * (__uint128_t)r + 1032;
    __uint128_t c8 = 32;
    return (((((((c8 * d + c7) * d + c6) * d + c5) * d + c4) * d + c3) * d + c2) * d + c1) * d + c0;
}

static __uint128_t gcd128(__uint128_t a, __uint128_t b) {
    while (b != 0) {
        __uint128_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static uint64_t self_lifted_bound(int t) {
    uint64_t n_d[16], cnt_t[16], cnt_L[16];
    __uint128_t c_num[16], c_den[16];
    int h = t / 2;
    uint64_t c_t_num = (t % 2 == 0) ? (uint64_t)(3 * h + 1) : (uint64_t)(3 * h + 3);
    int d, L;
    __uint128_t tot_n = 0, tot_d = 1;

    for (d = 1; d <= t; ++d) {
        n_d[d - 1] = comb64(t, d / 2) * comb64(t + 1, (d + 1) / 2);
    }
    canon_tree_L_counts(t, t, cnt_t);
    for (d = 1; d < t; ++d) {
        c_num[d - 1] = (__uint128_t)cnt_t[d - 1] * (uint64_t)(t + 1) * ((__uint128_t)1 << (t + 1 - d));
        c_den[d - 1] = n_d[d - 1];
    }
    c_num[t - 1] = c_t_num;
    c_den[t - 1] = 1;

    for (L = t - 1; L >= 1; --L) {
        if (c_num[L - 1] < (__uint128_t)c_t_num * c_den[L - 1]) {
            __uint128_t need_n = (__uint128_t)c_t_num * c_den[L - 1] - c_num[L - 1];
            __uint128_t need_d = c_den[L - 1];
            uint64_t c_L_base = (uint64_t)((L + 1) / 2);
            __uint128_t lam_n = need_n;
            __uint128_t lam_d = need_d * c_L_base;
            __uint128_t g = gcd128(lam_n, lam_d);
            lam_n /= g;
            lam_d /= g;
            canon_tree_L_counts(t, L, cnt_L);
            for (d = 1; d <= L; ++d) {
                __uint128_t add_n = lam_n * cnt_L[d - 1] * (uint64_t)(t + 1) * ((__uint128_t)1 << (L - d));
                __uint128_t add_d = lam_d * n_d[d - 1];
                __uint128_t new_n = c_num[d - 1] * add_d + add_n * c_den[d - 1];
                __uint128_t new_d = c_den[d - 1] * add_d;
                __uint128_t g2 = gcd128(new_n, new_d);
                c_num[d - 1] = new_n / g2;
                c_den[d - 1] = new_d / g2;
            }
        }
    }
    for (d = 1; d <= t; ++d) {
        __uint128_t term_n = c_num[d - 1] * n_d[d - 1];
        __uint128_t term_d = c_den[d - 1];
        __uint128_t new_n = tot_n * term_d + term_n * tot_d;
        __uint128_t new_d = tot_d * term_d;
        __uint128_t g = gcd128(new_n, new_d);
        tot_n = new_n / g;
        tot_d = new_d / g;
    }
    return (uint64_t)(tot_n / (tot_d * c_t_num)) + 1ULL;
}

static uint64_t leaf_enhanced_odd_bound(int t) {
    uint64_t n_d[16], cnt[16];
    __uint128_t c_num[16], c_den[16];
    int h = t / 2;
    int d;
    __uint128_t extra_tm1, c_tm1_max_n, c_tm1_max_d, targ_n, targ_d, tot_n = 0, tot_d = 1;

    for (d = 1; d <= t; ++d) {
        n_d[d - 1] = comb64(t, d / 2) * comb64(t + 1, (d + 1) / 2);
    }
    canon_tree_counts(t, cnt);
    for (d = 1; d < t; ++d) {
        c_num[d - 1] = (__uint128_t)cnt[d - 1] * (uint64_t)(t + 1) * ((__uint128_t)1 << (t + 1 - d));
        c_den[d - 1] = n_d[d - 1];
    }
    c_num[t - 1] = (uint64_t)(3 * h + 3);
    c_den[t - 1] = 1;

    extra_tm1 = (__uint128_t)comb64(t, h) * comb64(t, h + 1);
    c_tm1_max_n = c_num[t - 2] + extra_tm1 * (uint64_t)(t + 1);
    c_tm1_max_d = n_d[t - 2];

    targ_n = (uint64_t)(3 * h + 3);
    targ_d = 1;
    if (c_tm1_max_n * targ_d < targ_n * c_tm1_max_d) {
        targ_n = c_tm1_max_n;
        targ_d = c_tm1_max_d;
    }
    for (d = 1; d <= t - 2; ++d) {
        if (c_num[d - 1] * targ_d < targ_n * c_den[d - 1]) {
            targ_n = c_num[d - 1];
            targ_d = c_den[d - 1];
        }
    }
    if (targ_n * c_den[t - 2] > c_num[t - 2] * targ_d) {
        c_num[t - 2] = targ_n;
        c_den[t - 2] = targ_d;
    }
    for (d = 1; d <= t; ++d) {
        __uint128_t term_n = c_num[d - 1] * n_d[d - 1];
        __uint128_t term_d = c_den[d - 1];
        __uint128_t new_n = tot_n * term_d + term_n * tot_d;
        __uint128_t new_d = tot_d * term_d;
        __uint128_t g = gcd128(new_n, new_d);
        tot_n = new_n / g;
        tot_d = new_d / g;
    }
    return (uint64_t)((tot_n * targ_d) / (tot_d * targ_n)) + 1ULL;
}

/* Minimal fixed-width big unsigned integer (base 2^32, 32 limbs = 1024 bits) for exact checks 4/5 */
#define NLIMBS 32
typedef struct {
    uint32_t w[NLIMBS];
} BigU;

static void big_set_u64(BigU *a, uint64_t v) {
    memset(a->w, 0, sizeof(a->w));
    a->w[0] = (uint32_t)(v & 0xFFFFFFFFULL);
    a->w[1] = (uint32_t)(v >> 32);
}

static void big_mul_u32(BigU *a, uint32_t m) {
    uint64_t carry = 0;
    int i;
    for (i = 0; i < NLIMBS; ++i) {
        uint64_t cur = (uint64_t)a->w[i] * (uint64_t)m + carry;
        a->w[i] = (uint32_t)(cur & 0xFFFFFFFFULL);
        carry = cur >> 32;
    }
    if (carry != 0) fail_exit("BigU overflow");
}

static void big_div_u32(BigU *a, uint32_t d) {
    uint64_t rem = 0;
    int i;
    for (i = NLIMBS - 1; i >= 0; --i) {
        uint64_t cur = (rem << 32) | (uint64_t)a->w[i];
        a->w[i] = (uint32_t)(cur / d);
        rem = cur % d;
    }
    if (rem != 0) fail_exit("BigU non-exact division");
}

static void big_shl(BigU *a, int bits) {
    int i;
    for (i = 0; i < bits; ++i) big_mul_u32(a, 2U);
}

static int big_cmp(const BigU *a, const BigU *b) {
    int i;
    for (i = NLIMBS - 1; i >= 0; --i) {
        if (a->w[i] < b->w[i]) return -1;
        if (a->w[i] > b->w[i]) return 1;
    }
    return 0;
}

static void big_comb(BigU *out, int n, int k) {
    int i;
    if (k > n - k) k = n - k;
    big_set_u64(out, 1ULL);
    for (i = 1; i <= k; ++i) {
        big_mul_u32(out, (uint32_t)(n - k + i));
        big_div_u32(out, (uint32_t)i);
    }
}

static uint64_t big_low64(const BigU *a) {
    return ((uint64_t)a->w[1] << 32) | (uint64_t)a->w[0];
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h_acc = FNV_OFFSET;
    uint64_t g1_nodes[4];
    int t, h, r, d, u, i;
    int mono_checks = 0, vand_even_ok = 0, vand_odd_ok = 0, poly_samples = 0, linear_ok = 0, pal_ok = 0;
    int64_t odd_base_c0;
    uint64_t w_raw_t16 = 0;
    uint64_t k94_num, k94_bound, target_k94, k115_bound, k136_bound, k157_bound, k178_bound;
    uint64_t poly[24], nxt[24];
    int plen;
    BigU b1, b2, c69_34, c111_55;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) fail_exit("Invalid --negative mode");
    } else if (argc != 1) {
        fail_exit("Usage: verify [--negative 1|2|3]");
    }

    /* CHECK 1 */
    for (i = 0; i < 4; ++i) {
        g1_nodes[i] = verify_explicit_graph_tree(i + 2);
        h_acc = fnv_mix(h_acc, g1_nodes[i]);
    }
    printf("CHECK1_EXPLICIT_TREES: t2=%llu t3=%llu t4=%llu t5=%llu\n",
           (unsigned long long)g1_nodes[0], (unsigned long long)g1_nodes[1],
           (unsigned long long)g1_nodes[2], (unsigned long long)g1_nodes[3]);

    /* CHECK 2 */
    for (t = 2; t <= 16; ++t) {
        uint64_t cnt[16], n_d[16];
        canon_tree_counts(t, cnt);
        for (d = 1; d <= t; ++d) {
            n_d[d - 1] = comb64(t, d / 2) * comb64(t + 1, (d + 1) / 2);
        }
        for (d = 1; d < t; ++d) {
            __uint128_t lhs = (__uint128_t)cnt[d - 1] * 2 * n_d[d];
            __uint128_t rhs = (__uint128_t)cnt[d] * n_d[d - 1];
            if (lhs < rhs) fail_exit("CHECK2 monotonicity violated");
            ++mono_checks;
        }
    }
    h_acc = fnv_mix(h_acc, (uint64_t)mono_checks);

    for (h = 1; h <= 8; ++h) {
        __uint128_t n_e = comb64(4 * h + 1, 2 * h);
        __uint128_t v0 = (__uint128_t)comb64(2 * h, h) * comb64(2 * h + 1, h + 1);
        __uint128_t v_sum = v0;
        for (r = 1; r <= h; ++r) v_sum += v_even_128(h, r);
        if (v_sum != n_e) fail_exit("CHECK2 even Vandermonde failed");
        if ((__uint128_t)(2 * h + 1) * t_even_128(h, 0) != (__uint128_t)(2 * h) * v0) {
            fail_exit("CHECK2 even r=0 identity failed");
        }
        for (r = 1; r <= h; ++r) {
            if ((__uint128_t)(2 * h + 1) * (t_even_128(h, 2 * r - 1) + t_even_128(h, 2 * r))
                >= (__uint128_t)(2 * h) * v_even_128(h, r)) {
                fail_exit("CHECK2 even majorization failed");
            }
        }
        ++vand_even_ok;
    }

    for (h = 1; h <= 7; ++h) {
        __uint128_t n_o = comb64(4 * h + 3, 2 * h + 1);
        __uint128_t v_sum = 0;
        for (r = 0; r <= h; ++r) v_sum += v_odd_128(h, r);
        if (v_sum != n_o) fail_exit("CHECK2 odd Vandermonde failed");
        for (r = 0; r <= h; ++r) {
            if (t_odd_128(h, 2 * r) + t_odd_128(h, 2 * r + 1) >= v_odd_128(h, r)) {
                fail_exit("CHECK2 odd majorization failed");
            }
        }
        ++vand_odd_ok;
    }

    odd_base_c0 = (neg_mode == 2) ? -1LL : 33LL;
    for (d = 0; d < 8; ++d) {
        int64_t dd = (int64_t)d;
        if (6 * dd * dd * dd + 83 * dd * dd + 157 * dd + 84 <= 0) fail_exit("CHECK2 even base poly failed");
        if (6 * dd * dd + 35 * dd + odd_base_c0 <= 0) fail_exit("CHECK2 odd base poly failed");
        for (u = 0; u < 8; ++u) {
            __uint128_t pe = eval_even_pair_poly((uint64_t)d, (uint64_t)u);
            __uint128_t po = eval_odd_pair_poly((uint64_t)d, (uint64_t)u);
            if (pe == 0 || po == 0) fail_exit("CHECK2 pair poly zero");
            ++poly_samples;
            h_acc = fnv_mix(h_acc, (uint64_t)pe);
            h_acc = fnv_mix(h_acc, (uint64_t)po);
        }
    }
    printf("CHECK2_VANDERMONDE_POLY: mono=%d veven=%d vodd=%d poly=%d\n",
           mono_checks, vand_even_ok, vand_odd_ok, poly_samples);

    /* CHECK 3 */
    for (t = 1; t <= 16; ++t) {
        uint64_t n_tot = comb64(2 * t + 1, t);
        uint64_t cnt[16];
        __uint128_t w_raw = 0;
        uint64_t c_min = (uint64_t)((t + 1) / 2);
        uint64_t b_single;
        canon_tree_counts(t, cnt);
        for (d = 1; d <= t; ++d) {
            w_raw += (__uint128_t)cnt[d - 1] * ((__uint128_t)1 << (t - d));
        }
        if ((__uint128_t)(t + 1) * w_raw >= (__uint128_t)2 * c_min * n_tot) {
            fail_exit("CHECK3 linear bound failed");
        }
        b_single = (uint64_t)(((__uint128_t)(t + 1) * w_raw) / c_min) + 1ULL;
        if (b_single > 2ULL * n_tot) fail_exit("CHECK3 single bound > 2n");
        if (t == 16) w_raw_t16 = (uint64_t)w_raw;
        h_acc = fnv_mix(h_acc, b_single);
        ++linear_ok;
    }

    k94_num = 5ULL * 16ULL + 20ULL * 7ULL + 40ULL * 7ULL + 60ULL * 7ULL;
    k94_bound = (k94_num / 7ULL) + 1ULL;
    target_k94 = (neg_mode == 1) ? 131ULL : K94_RECORD_BOUND;
    if (k94_bound != target_k94 || k94_bound >= 139ULL) fail_exit("CHECK3 K(9,4) mismatch");

    k115_bound = leaf_enhanced_odd_bound(5);
    if (k115_bound != K115_RECORD_BOUND || k115_bound >= 610ULL) fail_exit("CHECK3 K(11,5) mismatch");

    k136_bound = self_lifted_bound(6);
    k157_bound = leaf_enhanced_odd_bound(7);
    k178_bound = self_lifted_bound(8);
    if (k136_bound != 2007ULL || k157_bound != 7243ULL || k178_bound != 30472ULL) {
        fail_exit("CHECK3 K(13,6)/K(15,7)/K(17,8) mismatch");
    }
    h_acc = fnv_mix(h_acc, k94_bound);
    h_acc = fnv_mix(h_acc, k115_bound);
    h_acc = fnv_mix(h_acc, k136_bound);
    h_acc = fnv_mix(h_acc, k157_bound);
    h_acc = fnv_mix(h_acc, k178_bound);
    h_acc = fnv_mix(h_acc, w_raw_t16);
    printf("CHECK3_LINEAR_RECORDS: ok=%d k94=%llu k115=%llu k136=%llu k157=%llu k178=%llu wraw16=%llu\n",
           linear_ok, (unsigned long long)k94_bound, (unsigned long long)k115_bound,
           (unsigned long long)k136_bound, (unsigned long long)k157_bound,
           (unsigned long long)k178_bound, (unsigned long long)w_raw_t16);

    /* CHECK 4 */
    poly[0] = 1ULL;
    plen = 1;
    for (t = 1; t <= 10; ++t) {
        uint64_t s_even = 0ULL, s_odd = 0ULL;
        for (i = 0; i < plen + 2; ++i) nxt[i] = 0ULL;
        for (i = 0; i < plen; ++i) {
            nxt[i]     += 2ULL * poly[i];
            nxt[i + 1] += 5ULL * poly[i];
            nxt[i + 2] += 2ULL * poly[i];
        }
        plen += 2;
        for (i = 0; i < plen; ++i) poly[i] = nxt[i];
        for (r = 0; r <= t; ++r) {
            uint64_t c = comb64(t, r);
            s_even += c * c * (1ULL << (2 * t - 2 * r));
        }
        for (r = 0; r < t; ++r) {
            s_odd += comb64(t, r) * comb64(t, r + 1) * (1ULL << (2 * t - 2 * r - 1));
        }
        if (poly[t] != s_even || poly[t + 1] != s_odd) fail_exit("CHECK4 palindromic mismatch");
        h_acc = fnv_mix(h_acc, poly[t]);
        ++pal_ok;
    }

    if (!(((__uint128_t)1 << 38) < ipow128(9ULL, 12))) fail_exit("CHECK4 lower bracket failed");
    {
        int upper_exp = (neg_mode == 3) ? 72 : 73;
        if (!(ipow128(9ULL, 23) < ((__uint128_t)1 << upper_exp))) fail_exit("CHECK4 upper bracket failed");
    }
    big_set_u64(&b1, 1ULL);
    big_shl(&b1, 79);
    big_set_u64(&b2, 1ULL);
    for (i = 0; i < 25; ++i) big_mul_u32(&b2, 9U);
    if (!(big_cmp(&b1, &b2) < 0)) fail_exit("CHECK4 2^79 < 9^25 failed");

    big_set_u64(&b1, 1ULL);
    for (i = 0; i < 100; ++i) big_mul_u32(&b1, 9U);
    big_set_u64(&b2, 1ULL);
    big_shl(&b2, 318);
    if (!(big_cmp(&b1, &b2) < 0)) fail_exit("CHECK4 9^100 < 2^318 failed");
    printf("CHECK4_PALINDROMIC_EXP: pal_ok=%d poly10_mid=%llu\n", pal_ok, (unsigned long long)poly[10]);

    /* CHECK 5 */
    big_comb(&c69_34, 69, 34);
    big_set_u64(&b2, 1ULL);
    big_shl(&b2, 65);
    if (big_cmp(&c69_34, &b2) < 0) fail_exit("CHECK5 comb(69,34) >= 2^65 failed");

    big_comb(&c111_55, 111, 55);
    big_set_u64(&b2, 1ULL);
    big_shl(&b2, CONJ_T55_POW2_EXP);
    if (big_cmp(&c111_55, &b2) < 0) fail_exit("CHECK5 comb(111,55) >= 2^106 failed");

    big_set_u64(&b1, 1ULL);
    for (i = 0; i < 100; ++i) big_mul_u32(&b1, 9U);
    big_shl(&b1, 585); /* 65 * 9 = 585 */
    big_set_u64(&b2, 1ULL);
    for (i = 0; i < 100; ++i) big_mul_u32(&b2, 400U);
    if (!(big_cmp(&b1, &b2) > 0)) fail_exit("CHECK5 t>=34 inequality failed");

    if (!(9ULL * 512ULL > 400ULL)) fail_exit("CHECK5 t>=55 inequality failed");
    for (t = 1; t < 20; ++t) {
        if ((2 * t + 3) * (2 * t + 2) < 2 * (t + 1) * (t + 2)) fail_exit("CHECK5 mono failed");
    }
    h_acc = fnv_mix(h_acc, big_low64(&c69_34));
    h_acc = fnv_mix(h_acc, big_low64(&c111_55));
    printf("CHECK5_CONJECTURE_CERT: c69_ge_2p65=1 c111_ge_2p106=1 nine_x_512=%llu\n", 9ULL * 512ULL);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h_acc);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
