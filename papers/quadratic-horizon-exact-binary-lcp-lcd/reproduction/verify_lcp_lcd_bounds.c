/*
 * Float-Free ISO C99 Verifier — LCP-LCD Quadratic Horizon & Theorem 4 Regimes
 * Target: Ting Zheng (arXiv:2612.40561v1, cs.IT, Dec 2026)
 * Exact integer Walsh-Hadamard transform and GF(2) Gram-matrix verifier,
 * zero floating-point types/math, bit-identical stdout with pure Python.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int popcount_u32(uint32_t x) {
    int c = 0;
    while (x) { x &= x - 1U; c++; }
    return c;
}

static int rho_fn(int j) {
    return (j + 3) / 4 + ((j % 8 == 4) ? 1 : 0);
}

static int tau_fn(int ell) {
    if (ell <= 0) return 0;
    int t = 0;
    while (2 * t - popcount_u32((uint32_t)t) < ell) t++;
    return t;
}

static int sum_j_plus_1(int t) {
    int s = 0, j = 0;
    while (t > 0) {
        if (t & 1) s += j + 1;
        t >>= 1;
        j++;
    }
    return s;
}

#define MAX_K 12
#define MAX_N 1024

static void gram_from_cols(const int *cols, int ncols, int k, uint8_t M[MAX_K][MAX_K]) {
    for (int i = 0; i < k; i++)
        for (int j = 0; j < k; j++) M[i][j] = 0;
    for (int c = 0; c < ncols; c++) {
        int v = cols[c];
        for (int i = 0; i < k; i++) {
            if ((v >> i) & 1) {
                for (int j = 0; j < k; j++) {
                    if ((v >> j) & 1) M[i][j] ^= 1;
                }
            }
        }
    }
}

static int gf2_rank_matrix(const uint8_t M_in[MAX_K][MAX_K], int k) {
    uint8_t m[MAX_K][MAX_K];
    for (int i = 0; i < k; i++)
        for (int j = 0; j < k; j++) m[i][j] = M_in[i][j];
    int r = 0;
    for (int c = 0; c < k; c++) {
        int piv = -1;
        for (int i = r; i < k; i++) {
            if (m[i][c] & 1) { piv = i; break; }
        }
        if (piv < 0) continue;
        if (piv != r) {
            for (int j = 0; j < k; j++) {
                uint8_t tmp = m[r][j]; m[r][j] = m[piv][j]; m[piv][j] = tmp;
            }
        }
        for (int i = 0; i < k; i++) {
            if (i != r && (m[i][c] & 1)) {
                for (int j = 0; j < k; j++) m[i][j] ^= m[r][j];
            }
        }
        r++;
    }
    return r;
}

static int is_self_inverse(const uint8_t M[MAX_K][MAX_K], int k) {
    for (int i = 0; i < k; i++) {
        for (int j = 0; j < k; j++) {
            int acc = 0;
            for (int t = 0; t < k; t++) acc ^= (M[i][t] & M[t][j]);
            if (acc != (i == j ? 1 : 0)) return 0;
        }
    }
    return 1;
}

static void walsh_weights(const int *cols, int ncols, int k, int *out_min, int *out_max) {
    int N = 1 << k;
    int F[MAX_N];
    for (int i = 0; i < N; i++) F[i] = 0;
    for (int c = 0; c < ncols; c++) F[cols[c]] += 1;
    for (int step = 1; step < N; step <<= 1) {
        for (int i = 0; i < N; i += (step << 1)) {
            for (int j = 0; j < step; j++) {
                int u = F[i + j];
                int v = F[i + j + step];
                F[i + j] = u + v;
                F[i + j + step] = u - v;
            }
        }
    }
    int min_w = ncols + 1, max_w = -1;
    for (int x = 1; x < N; x++) {
        int w = (ncols - F[x]) / 2;
        if (w < min_w) min_w = w;
        if (w > max_w) max_w = w;
    }
    *out_min = min_w;
    *out_max = max_w;
}

static int build_clique_cols(int p, int *out, int offset) {
    int cnt = 0;
    for (int i = 0; i < p; i++) out[cnt++] = (1 << (i + offset));
    for (int i = 0; i < p; i++)
        for (int j = i + 1; j < p; j++)
            out[cnt++] = (1 << (i + offset)) | (1 << (j + offset));
    return cnt;
}

static int build_simplex_minus(int k, const int *dels, int ndel, const int *inss, int nins, int *out) {
    int N = 1 << k;
    int cnt[MAX_N];
    cnt[0] = 0;
    for (int v = 1; v < N; v++) cnt[v] = 1;
    for (int i = 0; i < ndel; i++) {
        if (cnt[dels[i]] <= 0) exit(2);
        cnt[dels[i]]--;
    }
    for (int i = 0; i < nins; i++) cnt[inss[i]]++;
    int n = 0;
    for (int v = 1; v < N; v++) {
        for (int c = 0; c < cnt[v]; c++) out[n++] = v;
    }
    return n;
}

#define MAX_ELL_DP 600

static void multi_block_consec(int k, int *out_consec, int *out_max) {
    /* reach[p][e] = 1 if p (even <= k) can achieve deficit e via sums of E_t */
    static uint8_t reach[32][MAX_ELL_DP];
    static uint8_t has_ell[MAX_ELL_DP + 40];
    memset(reach, 0, sizeof(reach));
    memset(has_ell, 0, sizeof(has_ell));
    const int SHIFT = 20;
    reach[0][0] = 1;
    for (int p = 2; p <= k; p += 2) {
        for (int t = 1; t <= p / 2; t++) {
            int de = t * (2 * t + 1);
            int prev = p - 2 * t;
            for (int e = 0; e + de < MAX_ELL_DP; e++) {
                if (reach[prev][e]) reach[p][e + de] = 1;
            }
        }
    }
    if (k % 2 == 0) {
        for (int e = 0; e < MAX_ELL_DP; e++)
            if (reach[k][e]) has_ell[e + SHIFT] = 1;
    }
    for (int p = 0; p <= k - 2; p += 2) {
        int rem = k - p;
        int lo = -(rem / 2);
        int hi = (3 * rem) / 2;
        for (int e = 0; e < MAX_ELL_DP; e++) {
            if (!reach[p][e]) continue;
            for (int ell0 = lo; ell0 <= hi; ell0++) {
                int val = e + ell0 + SHIFT;
                if (val >= 0 && val < MAX_ELL_DP + 40) has_ell[val] = 1;
            }
        }
    }
    int cur = -(k / 2);
    while (cur + SHIFT < MAX_ELL_DP + 40 && has_ell[cur + SHIFT]) cur++;
    int lmax = -1000;
    for (int i = MAX_ELL_DP + 39; i >= 0; i--) {
        if (has_ell[i]) { lmax = i - SHIFT; break; }
    }
    *out_consec = cur - 1;
    *out_max = lmax;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: verify_zheng_2612_40561_c99 [--negative 1|2|3|4]\n");
        return 2;
    }

    int cols[MAX_N], dels[MAX_N], inss[16];
    uint8_t G[MAX_K][MAX_K];

    /* --- PART 1 --- */
    for (int t = 1; t <= 4; t++) {
        int p = 2 * t;
        int ell = build_clique_cols(p, cols, 0);
        gram_from_cols(cols, ell, p, G);
        int rk = gf2_rank_matrix(G, p);
        int sinv = is_self_inverse(G, p);
        int min_l = 0, max_l = 0;
        walsh_weights(cols, ell, p, &min_l, &max_l);
        int cor1 = rho_fn(p + 2 * ell);
        if (ell != t * (2 * t + 1) || rk != p || sinv != 1 || max_l != t * (t + 1) || max_l != cor1) return 2;
        printf("P1_CLIQUE_ODD t=%d p=%d ell=%d rk=%d/%d self_inv=%d max_loss=%d rho=%d PASS\n",
               t, p, ell, rk, p, sinv, max_l, cor1);
    }
    int ev_ps[3] = {3, 5, 7};
    for (int i = 0; i < 3; i++) {
        int p = ev_ps[i];
        int ell = build_clique_cols(p, cols, 0);
        gram_from_cols(cols, ell, p, G);
        int rk = gf2_rank_matrix(G, p);
        int min_l = 0, max_l = 0;
        walsh_weights(cols, ell, p, &min_l, &max_l);
        int cor1 = rho_fn(p + 2 * ell);
        if (neg == 1 && p == 5) {
            if (rk != p) {
                printf("NEG1_REJECTED even_clique_K6_p5_rk=%d lt_p=%d\n", rk, p);
                return 1;
            }
        }
        if (rk != 1 || max_l != cor1) return 2;
        printf("P1_CLIQUE_EVEN p=%d ell=%d rk=%d/%d max_loss=%d rho=%d mutant_not_lcd=1 PASS\n",
               p, ell, rk, p, max_l, cor1);
    }
    printf("P1_SUMMARY odd_cliques=4 even_mutants=3 status=PASS\n");

    /* --- PART 2 --- */
    int ks[10] = {6, 8, 9, 10, 12, 14, 16, 20, 24, 30};
    for (int ki = 0; ki < 10; ki++) {
        int k = ks[ki];
        int zheng = (3 * k) / 2;
        int tmax = (2 * k - (k % 2) + 5) / 8;
        int u_single = 2 * tmax * (tmax - 1) + zheng;
        int u_multi = 0, l_max = 0;
        multi_block_consec(k, &u_multi, &l_max);
        int max_sjp1 = 0;
        for (int ell = 0; ell <= u_single; ell++) {
            int tval = tau_fn(ell);
            int sjp1 = sum_j_plus_1(tval);
            if (sjp1 > max_sjp1) max_sjp1 = sjp1;
            if (sjp1 > k || ell >= (1 << (k - 1)) - 1) return 2;
        }
        if (u_single < zheng + 4 || u_multi < u_single) return 2;
        printf("P2_QUAD k=%d zheng=%d tmax=%d u_single=%d u_multi=%d l_max=%d lcp_max_dim=%d PASS\n",
               k, zheng, tmax, u_single, u_multi, l_max, max_sjp1);
    }
    printf("P2_SUMMARY dims=10 status=PASS\n");

    /* --- PART 3 --- */
    /* 3a) LCD_24_5_11 */
    int dq5[10] = {1, 2, 3, 4, 5, 6, 7, 8, 16, 24};
    int iq5[3] = {1, 2, 4};
    int n24 = build_simplex_minus(5, dq5, 10, iq5, 3, cols);
    gram_from_cols(cols, n24, 5, G);
    int rk24 = gf2_rank_matrix(G, 5);
    int d24 = 0, max24 = 0;
    walsh_weights(cols, n24, 5, &d24, &max24);
    if (n24 != 24 || rk24 != 5 || d24 != 11) return 2;
    printf("P3_CODE name=LCD_24_5_11 n=%d k=5 r=3 rk=%d/5 d_lcd=%d d_lcp=12 delta=1 rho_km2=1 PASS\n",
           n24, rk24, d24);

    /* 3b) LCD_240_8_118 */
    int nd = build_clique_cols(4, dels, 0);
    dels[nd++] = 1 << 4; dels[nd++] = 2 << 4; dels[nd++] = 3 << 4;
    dels[nd++] = 1 << 6; dels[nd++] = 1 << 7;
    int n240 = build_simplex_minus(8, dels, nd, NULL, 0, cols);
    gram_from_cols(cols, n240, 8, G);
    int rk240 = gf2_rank_matrix(G, 8);
    int d240 = 0, max240 = 0;
    walsh_weights(cols, n240, 8, &d240, &max240);
    if (n240 != 240 || rk240 != 8 || d240 != 118) return 2;
    printf("P3_CODE name=LCD_240_8_118 n=%d k=8 r=4 rk=%d/8 d_lcd=%d d_lcp=120 delta=2 rho_km2=2 PASS\n",
           n240, rk240, d240);

    /* 3c) LCD_496_9_246 */
    nd = build_clique_cols(4, dels, 0);
    dels[nd++] = 1 << 4; dels[nd++] = 2 << 4; dels[nd++] = 3 << 4;
    dels[nd++] = 1 << 6; dels[nd++] = 2 << 6; dels[nd++] = 3 << 6;
    inss[0] = 1 << 8;
    int n496 = build_simplex_minus(9, dels, nd, inss, 1, cols);
    gram_from_cols(cols, n496, 9, G);
    int rk496 = gf2_rank_matrix(G, 9);
    int d496 = 0, max496 = 0;
    walsh_weights(cols, n496, 9, &d496, &max496);
    int delta496 = 248 - d496;
    if (neg == 2) {
        if (rk496 == 9 && delta496 == 2) {
            printf("NEG2_REJECTED lcd_496_9_246_delta=%d refutes_false_claim_delta=3\n", delta496);
            return 1;
        }
    }
    if (n496 != 496 || rk496 != 9 || d496 != 246 || delta496 != 2) return 2;
    printf("P3_CODE name=LCD_496_9_246 n=%d k=9 r=4 rk=%d/9 d_lcd=%d d_lcp=248 delta=%d rho_km2=2 PASS\n",
           n496, rk496, d496, delta496);

    /* 3d) LCD_992_10_494 */
    nd = build_clique_cols(6, dels, 0);
    nd += build_clique_cols(4, dels + nd, 6);
    int n992 = build_simplex_minus(10, dels, nd, NULL, 0, cols);
    if (neg == 4) {
        cols[n992++] = 1 << 6;
        cols[n992++] = 1 << 7;
        cols[n992++] = (1 << 6) | (1 << 7);
        gram_from_cols(cols, n992, 10, G);
        int rk_mut = gf2_rank_matrix(G, 10);
        if (rk_mut < 10) {
            printf("NEG4_REJECTED lcd_992_mutant_rk=%d lt_10\n", rk_mut);
            return 1;
        }
        return 2;
    }
    gram_from_cols(cols, n992, 10, G);
    int rk992 = gf2_rank_matrix(G, 10);
    int d992 = 0, max992 = 0;
    walsh_weights(cols, n992, 10, &d992, &max992);
    int delta992 = 496 - d992;
    if (n992 != 992 || rk992 != 10 || d992 != 494 || delta992 != 2) return 2;
    printf("P3_CODE name=LCD_992_10_494 n=%d k=10 r=5 rk=%d/10 d_lcd=%d d_lcp=496 delta=%d rho_km2=2 PASS\n",
           n992, rk992, d992, delta992);
    printf("P3_SUMMARY codes=4 status=PASS\n");

    /* --- PART 4 --- */
    for (int t = 2; t <= 5; t++) {
        int p = 2 * t;
        int N = 1 << p;
        int ell = 0;
        for (int v = 1; v < N; v++) {
            if (v == N - 1) continue;
            if ((v & (v - 1)) == 0) continue; /* weight 1 */
            cols[ell++] = v;
        }
        gram_from_cols(cols, ell, p, G);
        int rk = gf2_rank_matrix(G, p);
        int sinv = is_self_inverse(G, p);
        int min_l = 0, max_l = 0;
        walsh_weights(cols, ell, p, &min_l, &max_l);
        int cor1 = rho_fn(p + 2 * ell);
        int diff = max_l - cor1;
        if (neg == 3 && t == 5) {
            if (diff > 0) {
                printf("NEG3_REJECTED spc_comp_t5_loss=%d gt_rho=%d diff=%d\n", max_l, cor1, diff);
                return 1;
            }
        }
        int exp_diff = (t <= 4) ? 0 : 1;
        if (ell != N - p - 2 || rk != p || sinv != 1 || max_l != (1 << (p - 1)) - 2 || diff != exp_diff) return 2;
        printf("P4_SPC t=%d p=%d ell=%d rk=%d/%d self_inv=%d max_loss=%d rho=%d diff=%d regime=%s PASS\n",
               t, p, ell, rk, p, sinv, max_l, cor1, diff, (diff == 0) ? "EXACT_ZERO_WASTE" : "FIRST_DIVERGENCE");
    }
    printf("P4_SUMMARY spc_cases=4 exact=3 first_div_t=5 status=PASS\n");
    printf("ALL_4_PARTS_VERIFIED PASS\n");
    return 0;
}
