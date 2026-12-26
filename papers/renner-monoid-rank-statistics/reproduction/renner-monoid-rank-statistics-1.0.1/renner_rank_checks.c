/*
 * Pure-integer C99 exact checks for Persi Diaconis & Aram Lindroth arXiv:2612.29719v1
 * open problem of Section 2 (p. 6): Type B_n signed rook monoids R_n^B (and general R_n^(m))
 * and the Symplectic Renner monoid R_n^{Sp}.
 *
 * Byte-identical output to renner_rank_checks.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME  = 1099511628211ULL;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    for (int sh = 0; sh < 64; sh += 8) {
        h ^= (val >> sh) & 0xFFULL;
        h *= FNV_PRIME;
    }
    return h;
}

static __int128 i128_gcd(__int128 a, __int128 b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        __int128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static __int128 comb_i128(int n, int k) {
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    __int128 num = 1, den = 1;
    for (int i = 1; i <= k; ++i) {
        num *= (n - k + i);
        den *= i;
    }
    return num / den;
}

static __int128 fact_i128(int n) {
    __int128 r = 1;
    for (int i = 2; i <= n; ++i) r *= i;
    return r;
}

static __int128 perm_i128(int n, int k) {
    __int128 r = 1;
    for (int i = 0; i < k; ++i) r *= (n - i);
    return r;
}

static __int128 rank_count_m(int n, int r, int m) {
    __int128 c = comb_i128(n, r);
    __int128 p = 1;
    for (int i = 0; i < r; ++i) p *= m;
    return c * c * fact_i128(r) * p;
}

static __int128 total_R_m(int n, int m) {
    __int128 s = 0;
    for (int r = 0; r <= n; ++r) s += rank_count_m(n, r, m);
    return s;
}

static int next_perm(int *arr, int len) {
    int k = len - 2;
    while (k >= 0 && arr[k] >= arr[k + 1]) k--;
    if (k < 0) return 0;
    int l = len - 1;
    while (arr[k] >= arr[l]) l--;
    int tmp = arr[k]; arr[k] = arr[l]; arr[l] = tmp;
    int i = k + 1, j = len - 1;
    while (i < j) {
        tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
        i++; j--;
    }
    return 1;
}

typedef struct {
    int vals[4];
} Sub4;

static int gen_combos(int n, int k, Sub4 *out) {
    int cnt = 0;
    int cur[4] = {0, 0, 0, 0};
    /* iterative bitmask generation in lex order via recursion */
    if (k == 0) {
        return 1;
    }
    /* simple nested loops for k <= 4 */
    if (k == 1) {
        for (int a = 0; a < n; ++a) { out[cnt].vals[0] = a; cnt++; }
    } else if (k == 2) {
        for (int a = 0; a < n; ++a)
          for (int b = a + 1; b < n; ++b) {
              out[cnt].vals[0] = a; out[cnt].vals[1] = b; cnt++;
          }
    } else if (k == 3) {
        for (int a = 0; a < n; ++a)
          for (int b = a + 1; b < n; ++b)
            for (int c = b + 1; c < n; ++c) {
                out[cnt].vals[0] = a; out[cnt].vals[1] = b; out[cnt].vals[2] = c; cnt++;
            }
    } else if (k == 4) {
        for (int a = 0; a < n; ++a)
          for (int b = a + 1; b < n; ++b)
            for (int c = b + 1; c < n; ++c)
              for (int d = c + 1; d < n; ++d) {
                  cur[0] = a; cur[1] = b; cur[2] = c; cur[3] = d;
                  for (int t = 0; t < 4; ++t) out[cnt].vals[t] = cur[t];
                  cnt++;
              }
    }
    return cnt;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }

    uint64_t h = FNV_OFFSET;

    /* CHECK 1: Exact Rank Recurrence, Variance Identity & Non-Asymptotic Brackets (m=1..4, n=1..10) */
    int c1_checks = 0;
    for (int m = 1; m <= 4; ++m) {
        __int128 mu_num = 0, mu_den = 1;
        for (int n = 1; n <= 10; ++n) {
            __int128 rn = total_R_m(n, m);
            __int128 s1 = 0, s2 = 0;
            for (int r = 0; r <= n; ++r) {
                __int128 cnt = rank_count_m(n, r, m);
                s1 += (__int128)r * cnt;
                s2 += (__int128)r * (__int128)r * cnt;
            }
            __int128 rec_num = (__int128)m * n * n * mu_den;
            __int128 rec_den = (__int128)(2 * m * n + 1 - m) * mu_den - (__int128)m * mu_num;
            if (neg_mode == 1 && m == 2 && n == 4) rec_num += 1;
            if (s1 * rec_den != rn * rec_num) {
                printf("FAIL: CHECK1_REC m=%d n=%d\n", m, n);
                return 1;
            }
            if ((__int128)m * s2 != (__int128)(2 * m * n + 1) * s1 - (__int128)m * n * n * rn) {
                printf("FAIL: CHECK1_VAR m=%d n=%d\n", m, n);
                return 1;
            }
            if (m == 2) {
                __int128 gap = (__int128)(2 * n + 1) * rn - 2 * s1;
                if (gap <= 0 || gap * gap < (__int128)(2 * n) * rn * rn || gap * gap > (__int128)(2 * (n + 1)) * rn * rn) {
                    printf("FAIL: CHECK1_M2_BRACKET n=%d\n", n);
                    return 1;
                }
            }
            if (m == 4) {
                __int128 gap = (__int128)(8 * n + 3) * rn - 8 * s1;
                if (gap <= 0 || gap * gap < (__int128)(8 * (2 * n - 1)) * rn * rn || gap * gap > (__int128)(16 * (n + 1)) * rn * rn) {
                    printf("FAIL: CHECK1_M4_BRACKET n=%d\n", n);
                    return 1;
                }
            }
            __int128 g = i128_gcd(s1, rn);
            mu_num = s1 / g;
            mu_den = rn / g;
            c1_checks++;
            h = fnv_mix(h, (uint64_t)rn);
        }
    }

    /* CHECK 2: Exhaustive Brute-Force Enumeration of Type B_n Signed Rook Monoid R_n^B (n=1..4) */
    int64_t rb_totals[5];
    for (int k = 0; k <= 4; ++k) rb_totals[k] = (int64_t)total_R_m(k, 2);
    int c2_elems = 0, c2_pos = 0, c2_neg = 0;
    for (int n = 1; n <= 4; ++n) {
        int n_hist[5] = {0, 0, 0, 0, 0};
        int pos_c = 0, neg_c = 0, cnt_n = 0;
        for (int r = 0; r <= n; ++r) {
            Sub4 doms[16], imgs[16];
            int nd = gen_combos(n, r, doms);
            int ni = gen_combos(n, r, imgs);
            for (int di = 0; di < nd; ++di) {
                for (int ii = 0; ii < ni; ++ii) {
                    int perm[4];
                    for (int t = 0; t < r; ++t) perm[t] = imgs[ii].vals[t];
                    for (;;) {
                        for (int smask = 0; smask < (1 << r); ++smask) {
                            cnt_n++;
                            c2_elems++;
                            int to_v[4] = {-1, -1, -1, -1};
                            int sg_v[4] = {0, 0, 0, 0};
                            int in_d[4] = {0, 0, 0, 0};
                            for (int idx = 0; idx < r; ++idx) {
                                int a = doms[di].vals[idx];
                                int b = perm[idx];
                                int sg = (((smask >> idx) & 1) == 0) ? 1 : -1;
                                to_v[a] = b;
                                sg_v[a] = sg;
                                in_d[b]++;
                            }
                            int vis[4] = {0, 0, 0, 0};
                            for (int i = 0; i < n; ++i) {
                                if (in_d[i] == 0) {
                                    int cur = i;
                                    while (cur != -1) {
                                        vis[cur] = 1;
                                        cur = to_v[cur];
                                    }
                                }
                            }
                            int cv = 0;
                            for (int i = 0; i < n; ++i) {
                                if (!vis[i]) {
                                    int cur = i, ps = 1;
                                    while (!vis[cur]) {
                                        vis[cur] = 1;
                                        cv++;
                                        ps *= sg_v[cur];
                                        cur = to_v[cur];
                                    }
                                    if (ps == 1) pos_c++; else neg_c++;
                                }
                            }
                            n_hist[cv]++;
                        }
                        if (r <= 1 || !next_perm(perm, r)) break;
                    }
                }
            }
        }
        if (cnt_n != rb_totals[n] || pos_c != neg_c) {
            printf("FAIL: CHECK2_RB n=%d cnt=%d\n", n, cnt_n);
            return 1;
        }
        for (int j = 0; j <= n; ++j) {
            int64_t tail_emp = 0;
            for (int k = j; k <= n; ++k) tail_emp += n_hist[k];
            int64_t tail_th = ((int64_t)1 << j) * (int64_t)perm_i128(n, j) * rb_totals[n - j];
            if (neg_mode == 2 && n == 3 && j == 1) tail_th += 1;
            if (tail_emp != tail_th) {
                printf("FAIL: CHECK2_RB_TAIL n=%d j=%d\n", n, j);
                return 1;
            }
            h = fnv_mix(h, (uint64_t)tail_emp);
        }
        c2_pos += pos_c;
        c2_neg += neg_c;
    }

    /* CHECK 3: Exhaustive Brute-Force Enumeration of Symplectic Renner Singular Core (n=1..3) */
    int64_t r4_totals[5];
    for (int k = 0; k <= 4; ++k) r4_totals[k] = (int64_t)total_R_m(k, 4);
    int c3_elems = 0, c3_n0_total = 0;
    for (int n = 1; n <= 3; ++n) {
        Sub4 adms[4][32];
        int nadm[4] = {0, 0, 0, 0};
        for (int pmask = 0; pmask < (1 << n); ++pmask) {
            int pairs[3], r = 0;
            for (int i = 0; i < n; ++i) if ((pmask >> i) & 1) pairs[r++] = i;
            for (int smask = 0; smask < (1 << r); ++smask) {
                int sub[3];
                for (int idx = 0; idx < r; ++idx) {
                    int p = pairs[idx];
                    sub[idx] = (((smask >> idx) & 1) == 0) ? p : (2 * n - 1 - p);
                }
                for (int a = 1; a < r; ++a) {
                    int x = sub[a], b = a - 1;
                    while (b >= 0 && sub[b] > x) { sub[b + 1] = sub[b]; b--; }
                    sub[b + 1] = x;
                }
                for (int t = 0; t < r; ++t) adms[r][nadm[r]].vals[t] = sub[t];
                nadm[r]++;
            }
        }
        int n_hist[4] = {0, 0, 0, 0};
        int tot_n = 0;
        for (int r = 0; r <= n; ++r) {
            for (int di = 0; di < nadm[r]; ++di) {
                for (int ii = 0; ii < nadm[r]; ++ii) {
                    int perm[3];
                    for (int t = 0; t < r; ++t) perm[t] = adms[r][ii].vals[t];
                    for (;;) {
                        tot_n++;
                        c3_elems++;
                        int to_v[6] = {-1, -1, -1, -1, -1, -1};
                        int in_d[6] = {0, 0, 0, 0, 0, 0};
                        for (int idx = 0; idx < r; ++idx) {
                            int a = adms[r][di].vals[idx];
                            int b = perm[idx];
                            to_v[a] = b;
                            in_d[b]++;
                        }
                        int vis[6] = {0, 0, 0, 0, 0, 0};
                        for (int v = 0; v < 2 * n; ++v) {
                            if (in_d[v] == 0) {
                                int cur = v;
                                while (cur != -1) {
                                    vis[cur] = 1;
                                    cur = to_v[cur];
                                }
                            }
                        }
                        int cv = 0;
                        for (int v = 0; v < 2 * n; ++v) {
                            if (!vis[v]) {
                                int cur = v;
                                while (!vis[cur]) {
                                    vis[cur] = 1;
                                    cv++;
                                    cur = to_v[cur];
                                }
                            }
                        }
                        n_hist[cv]++;
                        if (r <= 1 || !next_perm(perm, r)) break;
                    }
                }
            }
        }
        if (tot_n != r4_totals[n]) {
            printf("FAIL: CHECK3_SP_TOT n=%d got=%d\n", n, tot_n);
            return 1;
        }
        for (int j = 0; j <= n; ++j) {
            int64_t tail_emp = 0;
            for (int k = j; k <= n; ++k) tail_emp += n_hist[k];
            int64_t tail_th = ((int64_t)1 << j) * (int64_t)perm_i128(n, j) * r4_totals[n - j];
            if (neg_mode == 3 && n == 3 && j == 2) tail_th += 1;
            if (tail_emp != tail_th) {
                printf("FAIL: CHECK3_SP_TAIL n=%d j=%d\n", n, j);
                return 1;
            }
            h = fnv_mix(h, (uint64_t)tail_emp);
        }
        c3_n0_total += n_hist[0];
        int64_t wn = ((int64_t)1 << n) * (int64_t)fact_i128(n);
        if (((int64_t)1 << n) * wn >= wn + r4_totals[n]) {
            printf("FAIL: CHECK3_UNIT_COLLAPSE n=%d\n", n);
            return 1;
        }
    }

    /* CHECK 4: Exhaustive Type B_r Coxeter Length Moments on W(B_r), r = 1..4 */
    int c4_wb_elems = 0;
    for (int r = 1; r <= 4; ++r) {
        int64_t sum_l = 0, sum_l2 = 0, cnt_w = 0;
        int perm[4] = {1, 2, 3, 4};
        for (;;) {
            for (int smask = 0; smask < (1 << r); ++smask) {
                cnt_w++;
                c4_wb_elems++;
                int w[4];
                for (int i = 0; i < r; ++i) {
                    w[i] = (((smask >> i) & 1) == 0) ? perm[i] : -perm[i];
                }
                int lb = 0;
                for (int i = 0; i < r; ++i) {
                    if (w[i] < 0) lb++;
                    for (int j = i + 1; j < r; ++j) {
                        if (w[i] > w[j]) lb++;
                        if (w[i] + w[j] < 0) lb++;
                    }
                }
                sum_l += lb;
                sum_l2 += (int64_t)lb * lb;
            }
            if (r <= 1 || !next_perm(perm, r)) break;
        }
        int64_t exp_cnt = ((int64_t)1 << r) * (int64_t)fact_i128(r);
        if (cnt_w != exp_cnt || 2 * sum_l != (int64_t)r * r * cnt_w) {
            printf("FAIL: CHECK4_WB_MEAN r=%d\n", r);
            return 1;
        }
        if (36 * (sum_l2 * cnt_w - sum_l * sum_l) != (int64_t)r * (4 * r * r + 6 * r - 1) * cnt_w * cnt_w) {
            printf("FAIL: CHECK4_WB_VAR r=%d\n", r);
            return 1;
        }
        h = fnv_mix(h, (uint64_t)sum_l2);
    }

    if (c1_checks != 40 || c2_elems != 1632 || c3_elems != 763 || c4_wb_elems != 442) {
        printf("FAIL: COUNTS %d %d %d %d\n", c1_checks, c2_elems, c3_elems, c4_wb_elems);
        return 1;
    }

    printf("STATUS=PASS_ALL\n");
    printf("CHECK1_REC_VAR_BRACKETS=%d\n", c1_checks);
    printf("CHECK2_RB_ELEMS=%d POS_CYC=%d NEG_CYC=%d\n", c2_elems, c2_pos, c2_neg);
    printf("CHECK3_SP_SING_ELEMS=%d NILPOTENT_SUM=%d\n", c3_elems, c3_n0_total);
    printf("CHECK4_WB_COXETER_ELEMS=%d\n", c4_wb_elems);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
