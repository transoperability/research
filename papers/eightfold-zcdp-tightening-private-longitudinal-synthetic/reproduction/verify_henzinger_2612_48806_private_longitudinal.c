/*
 * Exact Integer ISO C99 Verifier — Private Longitudinal Synthetic Data (v1.0.0)
 * Target: Monika Henzinger, Negar Babashah, Anamay Chaturvedi, Teresa Anna Steiner
 *         arXiv:2612.48806v1 [cs.DS; cs.CR]
 *         "Cardinality-Preserving Continual Release of Private Synthetic Longitudinal Data"
 * Zero banned types/math calls; exact byte-for-byte stdout match with Python exact-integer.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static void die_check(const char *msg) {
    printf("CHECK_FAILED: %s\n", msg);
    exit(1);
}

static int64_t ipw(int64_t base, int pw) {
    int64_t res = 1;
    int i;
    for (i = 0; i < pw; i++) {
        res = res * base;
    }
    return res;
}

static int bit_at(int val, int pos) {
    return (val / (int)ipw(2, pos)) % 2;
}

static int pop_zeros(int val, int length) {
    int z = 0, i;
    for (i = 0; i < length; i++) {
        if (bit_at(val, i) == 0) z++;
    }
    return z;
}

static int to_naf(int r, int *digits) {
    int len = 0;
    int x = r;
    while (x > 0) {
        int d = 0;
        if (x % 2 == 1) {
            d = 2 - (x % 4);
            x = x - d;
        }
        digits[len++] = d;
        x = x / 2;
    }
    return len;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    }

    /* =========================================================================
     * PART 1: EXACT 8x zCDP TIGHTENING AND ACTIVE LEVEL-STEP COUNT
     * ========================================================================= */
    printf("=== PART 1: EXACT 8x zCDP TIGHTENING AND ACTIVE LEVEL-STEPS ===\n");
    {
        const int64_t ks[4] = {4, 4, 10, 10};
        const int64_t Ts[4] = {4, 10, 10, 100};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            int64_t k = ks[idx], T = Ts[idx];
            int64_t nlev = 0, t, nlev_cf;
            for (t = 1; t <= T; t++) {
                nlev += (k <= t) ? k : t;
            }
            nlev_cf = k * T - (k * (k - 1)) / 2;
            if (neg == 1 && k == 10 && T == 10) nlev += 1;
            if (!(nlev == nlev_cf && 2 * nlev <= 2 * k * T)) {
                die_check("Part1 active level-step count mismatch");
            }
            printf("ZCDP_ACTIVE k=%lld T=%lld NLEV=%lld BUDGET_CUT_X=%lld\n",
                   (long long)k, (long long)T, (long long)nlev, (long long)((8 * k * T) / nlev));
        }
    }

    /* =========================================================================
     * PART 2: EXHAUSTIVE 3-LAYER HAMMING-WEIGHT SHARPNESS FOR l = 2..6
     * ========================================================================= */
    printf("=== PART 2: EXACT QUADRATIC SURPLUS SHARPNESS l = 2..6 ===\n");
    {
        int L;
        for (L = 2; L <= 6; L++) {
            int N = (int)ipw(2, L);
            int C[64], P[64];
            int sumC = 0, sumP = 0, w, t, j, s;
            for (w = 0; w < N; w++) {
                int z = pop_zeros(w, L);
                C[w] = (z == 1) ? L : 0;
                P[w] = (z == 0) ? ((L * (L + 1)) / 2) : ((z == 2) ? 1 : 0);
                sumC += C[w];
                sumP += P[w];
            }
            if (!(sumC == L * L && sumP == L * L)) {
                die_check("Part2 cardinality preservation failed");
            }
            for (t = 1; t <= L; t++) {
                for (j = 1; j <= t; j++) {
                    int max_def = 0, max_sur = 0;
                    int num_s = (int)ipw(2, j);
                    int shift_div = (int)ipw(2, t - j);
                    int want_sur = (j * (j + 1)) / 2;
                    for (s = 0; s < num_s; s++) {
                        int e_val = 0;
                        for (w = 0; w < N; w++) {
                            int sub = (w / shift_div) % num_s;
                            if (sub == s) e_val += C[w] - P[w];
                        }
                        if (e_val > max_def) max_def = e_val;
                        if (-e_val > max_sur) max_sur = -e_val;
                    }
                    if (neg == 2 && L == 5 && t == 5 && j == 5) max_sur -= 1;
                    if (!(max_def == j && max_sur == want_sur)) {
                        die_check("Part2 exact D_j=j and S_j=j(j+1)/2 failed");
                    }
                }
            }
            printf("SHARP_QUAD L=%d N_USERS=%d MAX_DEF=%d MAX_SUR=%d\n",
                   L, L * L, L, (L * (L + 1)) / 2);
        }
    }

    /* =========================================================================
     * PART 3: EXHAUSTIVE POINTWISE NAF SUFFIX COMPRESSION b = 2..8
     * ========================================================================= */
    printf("=== PART 3: EXHAUSTIVE POINTWISE NAF SUFFIX COMPRESSION ===\n");
    {
        int b;
        for (b = 2; b <= 8; b++) {
            int p_b = (int)ipw(2, b);
            int half_b = (int)ipw(2, b - 1);
            int max_bin = 0, max_naf = 0, r;
            int cf_bin, cf_naf;
            for (r = 1; r < half_b; r++) {
                int naf[16];
                int nlen = to_naf(r, naf);
                int s_val = 0, j, v, B, b_naf = 0, b_bin = 0;
                int ind[256];
                for (j = 0; j < nlen; j++) {
                    s_val += naf[j] * (int)ipw(2, j);
                    if (j + 1 < nlen && naf[j] * naf[j + 1] != 0) {
                        die_check("Part3 NAF adjacent nonzeros");
                    }
                }
                if (s_val != r) die_check("Part3 NAF sum mismatch");
                for (v = 0; v < p_b; v++) ind[v] = 0;
                B = p_b;
                for (j = nlen - 1; j >= 0; j--) {
                    int d = naf[j];
                    if (d != 0) {
                        int blk = (int)ipw(2, j);
                        int lo, hi, q;
                        if (B % blk != 0) die_check("Part3 NAF alignment failed");
                        if (d == 1) {
                            lo = B - blk; hi = B; B -= blk;
                        } else {
                            lo = B; hi = B + blk; B += blk;
                        }
                        if (!(0 <= lo && lo < hi && hi <= p_b)) {
                            die_check("Part3 NAF block out of range");
                        }
                        for (v = lo; v < hi; v++) ind[v] += d;
                        q = b - j;
                        b_naf += q * (q + 1);
                    }
                }
                if (B != p_b - r) die_check("Part3 NAF final boundary mismatch");
                for (v = 0; v < p_b; v++) {
                    int want = (v >= p_b - r) ? 1 : 0;
                    if (ind[v] != want) die_check("Part3 NAF pointwise indicator mismatch");
                }
                for (j = 0; j < b; j++) {
                    if (bit_at(r, j) == 1) {
                        int q = b - j;
                        b_bin += q * (q + 1);
                    }
                }
                if (neg == 3 && b == 6 && r == 31) b_naf = b_bin + 1;
                if (b_naf > b_bin) die_check("Part3 NAF pointwise dominance violated");
                if (b_bin > max_bin) max_bin = b_bin;
                if (b_naf > max_naf) max_naf = b_naf;
            }
            cf_bin = (b * (b + 1) * (b + 2)) / 3 - 2;
            cf_naf = (b % 2 == 0) ? ((b * (b + 2) * (2 * b + 5)) / 12)
                                  : (((b + 1) * (b + 3) * (2 * b + 1)) / 12);
            if (!(max_bin == cf_bin && max_naf == cf_naf)) {
                die_check("Part3 NAF closed-form worst case mismatch");
            }
            printf("NAF_EXACT b=%d MAX_BIN=%d MAX_NAF=%d WORST_R_NAF=%d\n",
                   b, max_bin, max_naf, b * b + b + 2);
        }
    }

    /* =========================================================================
     * PART 4: DOMAIN-PROPORTIONAL UNION BOUND INVARIANT
     * ========================================================================= */
    printf("=== PART 4: DOMAIN-PROPORTIONAL UNION BOUND INVARIANT ===\n");
    {
        const int64_t ns[4] = {2, 10, 1000, 1000000};
        int idx;
        for (idx = 0; idx < 4; idx++) {
            int64_t nv = ns[idx], kv = 10, Tv = 100;
            int64_t exact_dom = Tv * ((nv + 1) + (kv - 1) * (2 * nv));
            int64_t cap_dom = 2 * nv * kv * Tv;
            int64_t henz_arg = nv * (nv + 1) * kv * Tv;
            if (neg == 4 && nv == 1000) cap_dom = henz_arg;
            if (!(exact_dom <= cap_dom && cap_dom < henz_arg)) {
                die_check("Part4 domain-proportional union bound check failed");
            }
            printf("UNION_DOM n=%lld EXACT_LE_CAP=1 RATIO_FLOOR=%lld\n",
                   (long long)nv, (long long)(henz_arg / cap_dom));
        }
    }

    printf("ALL_CHECKS_PASS\n");
    return 0;
}
