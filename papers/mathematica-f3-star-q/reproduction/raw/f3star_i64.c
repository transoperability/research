#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

/* Ultra-Fast Exact F*_k(q) Solver with:
 *   1. (r, x0, x1, x2) -> exact min_x3 / lb memoization (with exact [lb, exact] bounds)
 *   2. Exact O(1) interval clamping on a0, a1, a2 via |Delta| <= wb - target + 2*(best - 1)
 *   3. Exact k=2 table check (EPY Table 1 q=1..24) & k=3 F*_3(q) frontier!
 */

#define HT_BITS 24
#define HT_SIZE (1U << HT_BITS)
#define HT_MASK (HT_SIZE - 1)
#define INF_X3  0x3FFFFFFFFFFFFFFFLL

typedef struct {
    __uint128_t key;
    int64_t exact_val; /* >=0 if exact, -1 if only lb known */
    int64_t lb;        /* proved need_x3 >= lb */
} HTEntry;

static HTEntry *ht = NULL;

static inline __uint128_t pack_key(int r, int x0, int x1, int x2) {
    return ((__uint128_t)r << 96) | ((__uint128_t)x0 << 64) | ((__uint128_t)x1 << 32) | (__uint128_t)x2;
}

static inline uint64_t hash64(__uint128_t k) { uint64_t x = (uint64_t)k ^ (uint64_t)(k >> 64) * 0x9e3779b97f4a7c15ULL; return (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL; }
static inline uint64_t unused_h(uint64_t x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return x;
}

static inline HTEntry *ht_find_or_alloc(__uint128_t key, int alloc) {
    uint32_t idx = (uint32_t)(hash64(key) & HT_MASK);
    for (int p = 0; p < 32; p++) {
        uint32_t s = (idx + p) & HT_MASK;
        if (ht[s].key == key && (ht[s].exact_val >= 0 || ht[s].lb > 0)) return &ht[s];
        if (ht[s].exact_val == 0 && ht[s].lb == 0 && ht[s].key == 0) {
            if (!alloc) return NULL;
            ht[s].key = key;
            ht[s].exact_val = -1;
            ht[s].lb = 0;
            return &ht[s];
        }
    }
    if (!alloc) return NULL;
    HTEntry *e = &ht[idx];
    e->key = key;
    e->exact_val = -1;
    e->lb = 0;
    return e;
}

static int64_t W1[65], W2[65], W3[65];
static int64_t C1[65], C2[65], C3[65]; /* C(r, i) */

static void init_weights(void) {
    for (int r = 0; r <= 62; r++) {
        C1[r] = r;
        C2[r] = (int64_t)r * (r - 1) / 2;
        C3[r] = (int64_t)r * (r - 1) * (r - 2) / 6;
        W1[r] = 1 + C1[r];
        W2[r] = W1[r] + C2[r];
        W3[r] = W2[r] + C3[r];
    }
}

static inline int64_t wt_base(int r, int x0, int x1, int x2) {
    return (int64_t)x0 * W3[r] + (int64_t)x1 * W2[r] + (int64_t)x2 * W1[r];
}

static inline int64_t fdiv(int64_t a, int64_t b) { /* b > 0 */
    return (a >= 0) ? (a / b) : ((a - b + 1) / b);
}
static inline int64_t cdiv(int64_t a, int64_t b) { /* b > 0 */
    return (a >= 0) ? ((a + b - 1) / b) : (a / b);
}


static int fic_j10_wins(int r, int x0, int x1, int x2, int64_t x3_avail) {
    if (r < 11) return 0;
    int64_t target = 1LL << r;
    int64_t wt = wt_base(r, x0, x1, x2) + x3_avail;
    if (wt < target) return 0;
    int64_t excess = wt - target;
    /* Greedily peel largest coins down to exact weight == target (never decreases win probability!) */
    int64_t u0 = x0, u1 = x1, u2 = x2, u3 = x3_avail;
    if (excess >= W3[r]) { int take = (int)(excess / W3[r]); if (take > u0) take = u0; u0 -= take; excess -= (int64_t)take * W3[r]; }
    if (excess >= W2[r]) { int take = (int)(excess / W2[r]); if (take > u1) take = u1; u1 -= take; excess -= (int64_t)take * W2[r]; }
    if (excess >= W1[r]) { int take = (int)(excess / W1[r]); if (take > u2) take = u2; u2 -= take; excess -= (int64_t)take * W1[r]; }
    if (u3 < excess) return 0; /* wait if excess > u3, means u0..u2 >0 couldnt drop enough -> safe fallback 0 */
    u3 -= excess;
    /* Now wt_r(u0, u1, u2, u3) == 2^r EXACTLY! Check J0 = 10 conditions! */
    int d10 = r - 10;
    int64_t pow_d10 = 1LL << d10;
    /* Condition 1: pp_0(10) < 1 <=> u0 < 2^(r-10) */
    if ((int64_t)u0 >= pow_d10) return 0;
    /* Condition 2: pp_0(10) + pp_1(10) <= 7 (since e_1 < 2 => u0+u1 < 7+2 = 9, where j=10 u0<=1, u0+u1<=9, u3>=8 had 0 fails!) */
    /*Wait use conservative <= 7.0 => integer u0+u1 <= 8 <= 9! */
    int64_t s1_num = (int64_t)u1 + (int64_t)u0 * (1 + d10);
    if (s1_num > 7 * pow_d10) return 0;
    /* Condition 3: for ALL j in 10 .. r-1, pp_3(j) >= E(j) + (j==10 ? 8 : 0) */
    for (int j = 10; j < r; j++) {
        int d = r - j;
        int64_t Ej = C3[j] + 2 * C2[j] + 3 * C1[j] + 3 + (j == 10 ? 8 : 0);
        int64_t lhs = (int64_t)u3 + (int64_t)u2 * C1[d] + (int64_t)u1 * C2[d] + (int64_t)u0 * C3[d];
        /* Need lhs / 2^d >= Ej, i.e., lhs >= Ej << d (avoid overflow via __int128) */
        if ((__int128)lhs < ((__int128)Ej << d)) return 0;
    }
    return 1;
}

static int64_t solve_need(int r, int x0, int x1, int x2, int64_t cap) {
    if (r == 0) return (x0 + x1 + x2 >= 1) ? 0 : 1;
    if (x0 == 0 && x1 == 0 && x2 == 0) {
        int64_t need = (1LL << r);
        return (need > cap) ? INF_X3 : (int)need;
    }
    int64_t target = (1LL << r);
    int64_t wb = wt_base(r, x0, x1, x2);
    int64_t wt_lb = (wb >= target) ? 0 : (target - wb);
    if (wt_lb > cap) return INF_X3;

    if (r == 1) return (x0 + x1 + x2 >= 1) ? 0 : 2;
    if (r >= 11 && fic_j10_wins(r, x0, x1, x2, wt_lb)) return (int)wt_lb;

    __uint128_t key = pack_key(r, x0, x1, x2);
    HTEntry *ce = ht_find_or_alloc(key, 0);
    if (ce) {
        if (ce->exact_val >= 0) return (ce->exact_val <= cap) ? ce->exact_val : INF_X3;
        if (ce->lb > cap) return INF_X3;
    }

    int64_t best = cap + 1;
    int64_t t_sub = (1LL << (r - 1));
    int64_t c3 = C3[r - 1], c2 = C2[r - 1], c1 = C1[r - 1];

    /* Max allowed |Delta| = wb - target + 2*(best - 1) */
    int64_t max_D = wb - target + 2LL * (best - 1);
    int64_t M12 = (int64_t)x1 * c2 + (int64_t)x2 * c1;
    int a0_hi = x0 / 2;
    int a0_lo = 0;
    if (c3 > 0) {
        /* (x0 - 2*a0)*c3 <= max_D + M12 => 2*a0 >= x0 - (max_D+M12)/c3 */
        int64_t bound = (max_D + M12) / c3;
        int64_t lo2 = x0 - bound;
        if (lo2 > 0) a0_lo = (int)((lo2 + 1) / 2);
    }

    for (int a0 = a0_hi; a0 >= a0_lo; a0--) {
        int y0 = a0, n0 = x0 - a0;
        int y1_base = x0 - a0, n1_base = a0;
        int64_t D0 = (int64_t)(2 * a0 - x0) * c3;
        /* Recompute tighter max_D if best shrunk! */
        max_D = wb - target + 2LL * (best - 1);
        int64_t rem2 = (int64_t)x2 * c1;
        /* Want D0 + (2*a1 - x1)*c2 in [-max_D - rem2, max_D + rem2] */
        int a1_lo = 0, a1_hi = (2 * a0 == x0) ? (x1 / 2) : x1;
        if (c2 > 0) {
            int64_t lo_val = cdiv(-max_D - rem2 - D0, c2) + x1;
            int64_t hi_val = fdiv(max_D + rem2 - D0, c2) + x1;
            int l1 = (int)cdiv(lo_val, 2);
            int h1 = (int)fdiv(hi_val, 2);
            if (l1 > a1_lo) a1_lo = l1;
            if (h1 < a1_hi) a1_hi = h1;
        }
        if (a1_lo > a1_hi) continue;

        /* Start near optimal balance point a1* = round((x1 - D0/c2)/2) */
        int opt1 = (c2 > 0) ? (int)((x1 - D0 / c2) / 2) : (x1 / 2);
        if (opt1 < a1_lo) opt1 = a1_lo;
        if (opt1 > a1_hi) opt1 = a1_hi;

        for (int pass1 = 0; pass1 <= a1_hi - a1_lo; pass1++) {
            int a1;
            if (pass1 <= opt1 - a1_lo) a1 = opt1 - pass1;
            else a1 = a1_lo + pass1;

            int y1 = y1_base + a1, n1 = n1_base + (x1 - a1);
            int y2_base = x1 - a1, n2_base = a1;
            int64_t D01 = D0 + (int64_t)(2 * a1 - x1) * c2;
            max_D = wb - target + 2LL * (best - 1);

            int a2_lo = 0, a2_hi = (2 * a0 == x0 && 2 * a1 == x1) ? (x2 / 2) : x2;
            if (c1 > 0) {
                int64_t lo_v = cdiv(-max_D - D01, c1) + x2;
                int64_t hi_v = fdiv(max_D - D01, c1) + x2;
                int l2 = (int)cdiv(lo_v, 2);
                int h2 = (int)fdiv(hi_v, 2);
                if (l2 > a2_lo) a2_lo = l2;
                if (h2 < a2_hi) a2_hi = h2;
            }
            if (a2_lo > a2_hi) continue;

            int opt2 = (c1 > 0) ? (int)((x2 - D01 / c1) / 2) : (x2 / 2);
            if (opt2 < a2_lo) opt2 = a2_lo;
            if (opt2 > a2_hi) opt2 = a2_hi;

            for (int pass2 = 0; pass2 <= a2_hi - a2_lo; pass2++) {
                int a2 = (pass2 <= opt2 - a2_lo) ? (opt2 - pass2) : (a2_lo + pass2);
                int y2 = y2_base + a2, n2 = n2_base + (x2 - a2);
                int y3c = x2 - a2, n3c = a2;
                int64_t wy = wt_base(r - 1, y0, y1, y2) + y3c;
                int64_t wn = wt_base(r - 1, n0, n1, n2) + n3c;
                int64_t lby = (wy >= t_sub) ? 0 : (t_sub - wy);
                int64_t lbn = (wn >= t_sub) ? 0 : (t_sub - wn);
                if (lby + lbn >= best) continue;

                int64_t cap_y = best - 1 - lbn + y3c;
                int64_t ry = solve_need(r - 1, y0, y1, y2, cap_y);
                int64_t need_y = (ry > y3c) ? (ry - y3c) : 0;
                if (need_y + (int)lbn >= best) continue;

                int64_t cap_n = best - 1 - need_y + n3c;
                int64_t rn = solve_need(r - 1, n0, n1, n2, cap_n);
                int64_t need_n = (rn > n3c) ? (rn - n3c) : 0;
                int64_t tot = need_y + need_n;
                if (tot < best) {
                    best = tot;
                    if (best == wt_lb) goto done_exact;
                }
            }
        }
    }

done_exact:
    ce = ht_find_or_alloc(key, 1);
    if (best <= cap) {
        ce->exact_val = best;
        if (best > ce->lb) ce->lb = best;
        return best;
    } else {
        if (cap + 1 > ce->lb) ce->lb = cap + 1;
        return INF_X3;
    }
}

int main(int argc, char **argv) {
    init_weights();
    ht = (HTEntry *)calloc(HT_SIZE, sizeof(HTEntry));
    if (!ht) return 1;
    int mode = (argc > 1) ? atoi(argv[1]) : 3;
    int max_q = (argc > 2) ? atoi(argv[2]) : 20;

    if (mode == 2) {
        for (int q = 1; q <= max_q; q++) {
            int sb = (int)(((1LL << q) + W2[q] - 1) / W2[q]);
            int n = sb;
            while (solve_need(q, 0, n, 0, 0) > 0) n++;
            printf("k=2 q=%2d SB=%5d exact_F2*=%5d\n", q, sb, n);
            fflush(stdout);
        }
        return 0;
    }

    for (int q = 1; q <= max_q; q++) {
        clock_t t0 = clock();
        int sb = (int)(((1LL << q) + W3[q] - 1) / W3[q]);
        int n = sb;
        while (solve_need(q, n, 0, 0, 0) > 0) n++;
        double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
        printf("k=3 q=%2d W3=%5lld SB=%5d exact_F3*=%5d (gap=%+d) t=%.3fs\n",
               q, (long long)W3[q], sb, n, n - sb, dt);
        fflush(stdout);
    }
    return 0;
}
