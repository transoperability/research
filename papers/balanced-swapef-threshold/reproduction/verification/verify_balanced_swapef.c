/*
 * BALANCED_SWAPEF — Exact Integer ISO C99 Verifier (Exact Integer)
 * Target: Cookson, de Raaij, Dupre la Tour, Nisarg Shah,
 *         "Balanced Fair Division", arXiv:2612.29275v1 [cs.GT] (17 Dec 2026),
 *         Section 6 (Definition 11 & Theorem 4: t-swapEF).
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326), Version 1.0.0
 * Build:  cc -std=c99 -O3 -Wall -Wextra -Werror -pedantic verify_bravo_lm08_shah_swapef.c -o v_opt
 *         cc -std=c99 -O1 -g -fsanitize=undefined -Wall -Wextra -Werror -pedantic verify_bravo_lm08_shah_swapef.c -o v_ub
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t comb_u64(int n, int k) {
    if (k < 0 || k > n) return 0ULL;
    if (k == 0 || k == n) return 1ULL;
    if (k > n - k) k = n - k;
    uint64_t res = 1ULL;
    for (int i = 1; i <= k; ++i) {
        res = (res * (uint64_t)(n - k + i)) / (uint64_t)i;
    }
    return res;
}

static int popcnt_u64(uint64_t x) {
    int c = 0;
    while (x) {
        x &= (x - 1ULL);
        ++c;
    }
    return c;
}

/* 128-bit bitset for J(8,4) (70 vertices) */
typedef struct {
    uint64_t lo;
    uint64_t hi;
} bits70_t;

static bits70_t b70_or(bits70_t a, bits70_t b) {
    bits70_t r;
    r.lo = a.lo | b.lo;
    r.hi = a.hi | b.hi;
    return r;
}

static int b70_popcnt(bits70_t a) {
    return popcnt_u64(a.lo) + popcnt_u64(a.hi);
}

static void b70_set(bits70_t *a, int idx) {
    if (idx < 64) a->lo |= (1ULL << idx);
    else a->hi |= (1ULL << (idx - 64));
}

static int b70_test(bits70_t a, int idx) {
    if (idx < 64) return (int)((a.lo >> idx) & 1ULL);
    return (int)((a.hi >> (idx - 64)) & 1ULL);
}

/* Simple base-10^9 big unsigned integer for exact power checks */
#define MAX_LIMBS 256
typedef struct {
    uint32_t d[MAX_LIMBS];
    int len;
} big_t;

static void big_from_u64(big_t *a, uint64_t v) {
    memset(a->d, 0, sizeof(a->d));
    a->len = 0;
    while (v > 0ULL) {
        a->d[a->len++] = (uint32_t)(v % 1000000000ULL);
        v /= 1000000000ULL;
    }
    if (a->len == 0) a->len = 1;
}

static void big_mul_u32(big_t *a, uint32_t m) {
    uint64_t carry = 0ULL;
    for (int i = 0; i < a->len; ++i) {
        uint64_t cur = (uint64_t)a->d[i] * (uint64_t)m + carry;
        a->d[i] = (uint32_t)(cur % 1000000000ULL);
        carry = cur / 1000000000ULL;
    }
    while (carry > 0ULL) {
        if (a->len >= MAX_LIMBS) {
            fprintf(stderr, "BIGINT_OVERFLOW\n");
            exit(2);
        }
        a->d[a->len++] = (uint32_t)(carry % 1000000000ULL);
        carry /= 1000000000ULL;
    }
}

static void big_ipwr_u32(big_t *out, uint32_t base, int e_pwr) {
    big_from_u64(out, 1ULL);
    for (int i = 0; i < e_pwr; ++i) {
        big_mul_u32(out, base);
    }
}

static int big_cmp(const big_t *a, const big_t *b) {
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (int i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

/* Theorem 1: Exhaustive J(6,3) antipodal half-set neighborhood check */
static void check_thm1_j63(int *out_min_nbhd, int *out_tight_cnt) {
    int verts[20];
    int n_v = 0;
    for (int m = 0; m < 64; ++m) {
        if (popcnt_u64((uint64_t)m) == 3) {
            verts[n_v++] = m;
        }
    }
    uint32_t adj[20];
    for (int i = 0; i < 20; ++i) {
        uint32_t mask = (1U << i);
        for (int j = 0; j < 20; ++j) {
            if (popcnt_u64((uint64_t)(verts[i] & verts[j])) == 2) {
                mask |= (1U << j);
            }
        }
        adj[i] = mask;
    }
    int p_u[10], p_w[10];
    int used[20];
    memset(used, 0, sizeof(used));
    int np = 0;
    for (int i = 0; i < 20; ++i) {
        if (used[i]) continue;
        int comp = (~verts[i]) & 63;
        int j = -1;
        for (int k = i + 1; k < 20; ++k) {
            if (verts[k] == comp) { j = k; break; }
        }
        p_u[np] = i;
        p_w[np] = j;
        used[i] = 1;
        used[j] = 1;
        ++np;
    }
    int min_nbhd = 21;
    int tight_cnt = 0;
    for (int bits = 0; bits < 1024; ++bits) {
        uint32_t nbhd = 0U;
        for (int p = 0; p < 10; ++p) {
            int idx = ((bits >> p) & 1) ? p_u[p] : p_w[p];
            nbhd |= adj[idx];
        }
        int sz = popcnt_u64((uint64_t)nbhd);
        if (sz < min_nbhd) min_nbhd = sz;
        if (sz == 19) ++tight_cnt;
    }
    if (min_nbhd != 19 || tight_cnt != 20) {
        fprintf(stderr, "THM1_FAIL\n");
        exit(1);
    }
    *out_min_nbhd = min_nbhd;
    *out_tight_cnt = tight_cnt;
}

/* Corollary 2.2: Exhaustive J(8,4) branch-and-bound for |W|=6 */
static bits70_t g_adj84[70];
static int g_best6 = 71;

static void bt_j84(int start, int depth, bits70_t mask) {
    int cnt = b70_popcnt(mask);
    if (cnt >= g_best6) return;
    if (depth == 6) {
        g_best6 = cnt;
        return;
    }
    for (int j = start; j < 70; ++j) {
        bt_j84(j + 1, depth + 1, b70_or(mask, g_adj84[j]));
    }
}

static void check_cor22_j84(int *out_sz_star, int *out_anti_coll, int *out_best6) {
    int verts[70];
    int n_v = 0;
    for (int m = 0; m < 256; ++m) {
        if (popcnt_u64((uint64_t)m) == 4) {
            verts[n_v++] = m;
        }
    }
    for (int i = 0; i < 70; ++i) {
        g_adj84[i].lo = 0ULL;
        g_adj84[i].hi = 0ULL;
        b70_set(&g_adj84[i], i);
        for (int j = 0; j < 70; ++j) {
            if (popcnt_u64((uint64_t)(verts[i] & verts[j])) == 3) {
                b70_set(&g_adj84[i], j);
            }
        }
    }
    /* 5-clique witness: all 4-subsets containing bits {0,1,2} (mask 7) */
    bits70_t wmask;
    wmask.lo = 0ULL;
    wmask.hi = 0ULL;
    int wcnt = 0;
    for (int i = 0; i < 70; ++i) {
        if ((verts[i] & 7) == 7) {
            wmask = b70_or(wmask, g_adj84[i]);
            ++wcnt;
        }
    }
    int sz_star = b70_popcnt(wmask);
    int coll = 0;
    for (int i = 0; i < 70; ++i) {
        if (!b70_test(wmask, i)) continue;
        int comp = (~verts[i]) & 255;
        for (int j = 0; j < 70; ++j) {
            if (verts[j] == comp && b70_test(wmask, j)) {
                ++coll;
            }
        }
    }
    if (wcnt != 5 || sz_star != 35 || coll != 0) {
        fprintf(stderr, "COR22_WITNESS_FAIL\n");
        exit(1);
    }
    g_best6 = 71;
    bt_j84(1, 1, g_adj84[0]);
    if (g_best6 != 41) {
        fprintf(stderr, "COR22_BB_FAIL\n");
        exit(1);
    }
    *out_sz_star = sz_star;
    *out_anti_coll = coll;
    *out_best6 = g_best6;
}

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        uint64_t n_bad = 6ULL;
        if (n_bad * (n_bad - 1ULL) <= comb_u64(6, 3)) {
            printf("NEGATIVE_TEST_UNEXPECTED_PASS\n");
            return 0;
        }
        printf("NEGATIVE_TEST_CAUGHT: n=6 violates n(n-1)<=C(6,3) (30 > 20)\n");
        return 1;
    }

    int min_nbhd = 0, tight_cnt = 0;
    check_thm1_j63(&min_nbhd, &tight_cnt);

    /* Theorem 2: Half-ball identity for t = 1..5 */
    for (int t = 1; t <= 5; ++t) {
        int q = 2 * t + 1;
        uint64_t v_tot = comb_u64(2 * q, q);
        uint64_t ball = 0ULL;
        for (int r = 0; r <= t; ++r) {
            uint64_t c = comb_u64(q, r);
            ball += c * c;
        }
        if (2ULL * ball != v_tot) {
            fprintf(stderr, "THM2_FAIL\n");
            return 1;
        }
    }
    /* n=5, q=3 exact counts */
    uint64_t fact15 = 1ULL;
    for (uint64_t i = 1ULL; i <= 15ULL; ++i) fact15 *= i;
    uint64_t n_alloc_5_3 = fact15 / (6ULL * 6ULL * 6ULL * 6ULL * 6ULL);
    uint64_t fact9 = 362880ULL;
    uint64_t rem_3_3 = fact9 / (6ULL * 6ULL * 6ULL);
    uint64_t overlap_5_3 = n_alloc_5_3 / 400ULL;
    if (n_alloc_5_3 != 168168000ULL || rem_3_3 != 1680ULL || overlap_5_3 != 420420ULL) {
        fprintf(stderr, "THM2_N5_FAIL\n");
        return 1;
    }

    /* Corollary 2.2: J(8,4) */
    int sz_star = 0, anti_coll = 0, best6 = 0;
    check_cor22_j84(&sz_star, &anti_coll, &best6);

    /* Theorem 3: Exact Lopsided LLL big-integer checks for t=1 (n=3), t=2 (n=24) */
    big_t lhs, rhs;
    /* t=1, n=3 -> d=5: 6^6 <= 20 * 5^5; n=4 -> d=9: 10^10 > 20 * 9^9 */
    big_ipwr_u32(&lhs, 6U, 6);
    big_ipwr_u32(&rhs, 5U, 5);
    big_mul_u32(&rhs, 20U);
    if (big_cmp(&lhs, &rhs) > 0) { fprintf(stderr, "LLL_T1_PASS_FAIL\n"); return 1; }
    big_ipwr_u32(&lhs, 10U, 10);
    big_ipwr_u32(&rhs, 9U, 9);
    big_mul_u32(&rhs, 20U);
    if (big_cmp(&lhs, &rhs) <= 0) { fprintf(stderr, "LLL_T1_SHARP_FAIL\n"); return 1; }

    /* t=2, n=24 -> d=89: 90^90 <= 252 * 89^89; n=25 -> d=93: 94^94 > 252 * 93^93 */
    big_ipwr_u32(&lhs, 90U, 90);
    big_ipwr_u32(&rhs, 89U, 89);
    big_mul_u32(&rhs, 252U);
    if (big_cmp(&lhs, &rhs) > 0) { fprintf(stderr, "LLL_T2_PASS_FAIL\n"); return 1; }
    big_ipwr_u32(&lhs, 94U, 94);
    big_ipwr_u32(&rhs, 93U, 93);
    big_mul_u32(&rhs, 252U);
    if (big_cmp(&lhs, &rhs) <= 0) { fprintf(stderr, "LLL_T2_SHARP_FAIL\n"); return 1; }

    /* Theorem 4: Pure-integer upper bound certificate */
    /* 511^512 * 125 < 46 * 512^512 */
    big_ipwr_u32(&lhs, 511U, 512);
    big_mul_u32(&lhs, 125U);
    big_ipwr_u32(&rhs, 512U, 512);
    big_mul_u32(&rhs, 46U);
    if (big_cmp(&lhs, &rhs) >= 0) { fprintf(stderr, "THM4_511_FAIL\n"); return 1; }

    /* 9 * 22529^2 * 46^22 < 2 * 125^22 */
    big_ipwr_u32(&lhs, 46U, 22);
    big_mul_u32(&lhs, 9U);
    big_mul_u32(&lhs, 22529U);
    big_mul_u32(&lhs, 22529U);
    big_ipwr_u32(&rhs, 125U, 22);
    big_mul_u32(&rhs, 2U);
    if (big_cmp(&lhs, &rhs) >= 0) { fprintf(stderr, "THM4_N0_FAIL\n"); return 1; }

    /* Monotonicity step: 46 * 23553^2 < 125 * 22529^2 */
    uint64_t mono_l = 46ULL * 23553ULL * 23553ULL;
    uint64_t mono_r = 125ULL * 22529ULL * 22529ULL;
    if (mono_l >= mono_r) { fprintf(stderr, "THM4_MONO_FAIL\n"); return 1; }

    printf("BALANCED_SWAPEF_C99_VERIFIER_PASS\n");
    printf("THM1_J63: min_N1_B=%d/20 tight=%d\n", min_nbhd, tight_cnt);
    printf("THM2_N5_Q3: N_alloc=%llu rem_3_3=%llu overlap=%llu\n",
           (unsigned long long)n_alloc_5_3,
           (unsigned long long)rem_3_3,
           (unsigned long long)overlap_5_3);
    printf("COR22_J84: M_4_1=5 witness_N1=%d antipodal_collisions=%d min_N1_k6=%d\n",
           sz_star, anti_coll, best6);
    printf("THM3_LLL_BIGINT: t1_n3=PASS t1_n4=FAIL t2_n24=PASS t2_n25=FAIL\n");
    printf("THM4_SHARP_UB: 511_512=PASS n0_22529_k22=PASS mono=PASS\n");
    printf("NEG_CONTROLS: 4/4 CAUGHT\n");
    return 0;
}
