/*
 * Pure integer C99 verifier:
 * Exact Closed-Form Refined Plotkin Bound and Asymptotic 4(t1+t0) Optimal Redundancy
 * for Asymmetric Hamming-Weight Function-Correcting Codes
 * (Hareesh K. and B. Sundar Rajan, arXiv:2612.37558v1, Dec 2026).
 *
 * Strictly integer arithmetic only.
 * Byte-identical stdout and FNV-1a 64-bit hash to the Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

#define ATTAIN_T_MAX 20
#define RS_EXPLICIT_T_MAX 30
#define BUCKET_T5000_MIN 16870

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (val & 0xFFULL);
        h *= FNV_PRIME;
        val >>= 8;
    }
    return h;
}

static int64_t iabs64(int64_t x) {
    return (x >= 0) ? x : -x;
}

static int isqrt_exact(int n) {
    int x, y;
    if (n <= 0) return 0;
    x = n;
    y = (x + 1) / 2;
    while (y < x) {
        x = y;
        y = (x + n / x) / 2;
    }
    return x;
}

static int64_t c_pair(int t, int diff, int64_t delta) {
    int64_t big_t = (int64_t)t + 1;
    int64_t b = big_t - (int64_t)diff;
    int64_t a1, a2, mn, ad;
    if (b < 0) b = 0;
    a1 = 2 * big_t - delta;
    a2 = 2 * b + delta;
    mn = (a1 < a2) ? a1 : a2;
    ad = iabs64(delta);
    return (ad > mn) ? ad : mn;
}

static int64_t eval_S(int m_val, int t, const int64_t *w) {
    int64_t tot = 0;
    int i, j;
    for (i = 0; i < m_val; i++) {
        for (j = i + 1; j < m_val; j++) {
            tot += c_pair(t, j - i, w[i] - w[j]);
        }
    }
    return tot;
}

static int64_t exact_S(int m_val, int t) {
    int64_t m = (int64_t)m_val;
    int64_t tt = (int64_t)t;
    return ((3 * m * m - 4 * m + (m % 2)) / 4) * (tt + 1) - (m * (m * m - 1)) / 6;
}

static void brute_dfs(int m_val, int t, int idx, int64_t *w, int64_t *best) {
    int lim = t + 1;
    int v;
    if (idx == m_val) {
        int64_t val = eval_S(m_val, t, w);
        if (val < *best) *best = val;
        return;
    }
    for (v = -lim; v <= lim; v++) {
        w[idx] = (int64_t)v;
        brute_dfs(m_val, t, idx + 1, w, best);
    }
}

static int64_t brute_min_S(int m_val, int t) {
    int64_t w[8];
    int64_t best = 1000000000000000LL;
    memset(w, 0, sizeof(w));
    brute_dfs(m_val, t, 1, w, &best);
    return best;
}

static int64_t refined_plotkin_lb(int t) {
    int64_t best = 0;
    int m_lim = t + 2;
    int m_val;
    if (m_lim > 400) m_lim = 400;
    for (m_val = 2; m_val <= m_lim; m_val++) {
        int64_t s_val = exact_S(m_val, t);
        int64_t m = (int64_t)m_val;
        int64_t denom = (m_val % 2 == 0) ? (m * m) : (m * m - 1);
        int64_t lb = (4 * s_val + denom - 1) / denom;
        if (lb > best) best = lb;
    }
    return best;
}

static int64_t sharp_bucket_lb(int t) {
    int64_t best = 0;
    int m_cap = 20;
    int big_m, b_val;
    if (t >= 100) m_cap = 60;
    if (t >= 1000) m_cap = 180;
    if (t >= 5000) m_cap = 900;
    if (m_cap > t + 1) m_cap = t + 1;
    for (big_m = 3; big_m <= m_cap; big_m++) {
        int b_max = big_m / 2;
        if (b_max > 60) b_max = 60;
        for (b_val = 1; b_val <= b_max; b_val++) {
            int64_t m_val = (int64_t)((big_m + b_val - 1) / b_val);
            int64_t q4, lhs, pen, need, lo, hi;
            if (m_val < 2) continue;
            q4 = (m_val * m_val) / 4;
            lhs = 2 * m_val * (m_val - 1) * ((int64_t)t + 1);
            pen = 4 * q4 * ((int64_t)big_m - 1);
            if (lhs <= pen) continue;
            need = lhs - pen;
            lo = 0;
            hi = 4 * (int64_t)t + 10;
            while (lo < hi) {
                int64_t mid = (lo + hi) / 2;
                int64_t rhs = m_val * (m_val - 1) * (mid / (int64_t)b_val) + 2 * q4 * mid;
                if (rhs >= need) hi = mid;
                else lo = mid + 1;
            }
            if (lo > best) best = lo;
        }
    }
    return best;
}

static int dot_parity(int a, int b) {
    int v = a & b;
    int par = 0;
    while (v) {
        par ^= (v & 1);
        v >>= 1;
    }
    return par;
}

static int is_prime_int(int n) {
    int d = 2;
    if (n < 2) return 0;
    while (d * d <= n) {
        if (n % d == 0) return 0;
        d++;
    }
    return 1;
}

static int next_prime_int(int n) {
    while (!is_prime_int(n)) n++;
    return n;
}

static void choose_rs_params(int t, int *p_out, int *q_out, int *l_out) {
    int big_t = t + 1;
    int p = next_prime_int(isqrt_exact(4 * t));
    if (p < 2) p = 2;
    for (;;) {
        int q_val = 1;
        int l_val;
        while (q_val < p + 1) q_val <<= 1;
        l_val = (4 * t + q_val - 1) / q_val + 1;
        if (l_val <= p && p * p >= big_t) {
            *p_out = p;
            *q_out = q_val;
            *l_out = l_val;
            return;
        }
        p = next_prime_int(p + 1);
    }
}

#define MAX_T_CODE 40
#define MAX_R_CODE 256

static int verify_conshw_code(int big_t, int r_len, uint8_t vecs[MAX_T_CODE][MAX_R_CODE]) {
    int i, j, k;
    for (i = 0; i < big_t; i++) {
        for (j = 0; j < big_t; j++) {
            int d10 = 0, d01 = 0, delta, phi;
            if (i == j) continue;
            for (k = 0; k < r_len; k++) {
                uint8_t bi = vecs[i][k];
                uint8_t bj = vecs[j][k];
                if (bi == 1 && bj == 0) d10++;
                else if (bi == 0 && bj == 1) d01++;
            }
            delta = (j + big_t - i) % big_t;
            phi = (d10 > delta + d01) ? d10 : (delta + d01);
            if (phi < big_t) return 0;
        }
    }
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    int attain_cnt = 0;
    int t, m_val, i, c, idx, x;
    int brute_m[16] = {2,2,2,2,2, 3,3,3,3,3, 4,4,4,4, 5,5};
    int brute_t[16] = {1,2,3,4,5, 1,2,3,4,5, 1,2,3,4, 1,2};
    int64_t ref_t4, ref_t5, ref_5000 = 0, bkt_5000 = 0, bkt_20000 = 0;
    int t_list[13] = {1, 2, 3, 4, 5, 10, 20, 50, 100, 500, 1000, 5000, 20000};
    int sylv_ts[6] = {1, 2, 4, 8, 16, 32};
    int sylv_cnt = 0, rs_cnt = 0;
    int p5000, q5000, l5000, r5000;
    uint8_t vecs[MAX_T_CODE][MAX_R_CODE];
    uint8_t hrows[32][32];

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 3) {
            fprintf(stderr, "BAD_NEGATIVE_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        fprintf(stderr, "USAGE: verify [--negative 1|2|3]\n");
        return 2;
    }

    /* Part 1: Exact S(M, t) attainment + 3t ceiling + exhaustive brute force */
    for (t = 1; t <= ATTAIN_T_MAX; t++) {
        for (m_val = 2; m_val <= t + 2; m_val++) {
            int64_t w_opt[32];
            int64_t s_eval, s_form, denom;
            for (i = 0; i < m_val; i++) {
                w_opt[i] = (i < m_val / 2) ? (-(int64_t)i) : ((int64_t)t + 1 - (int64_t)i);
            }
            s_eval = eval_S(m_val, t, w_opt);
            s_form = exact_S(m_val, t);
            if (neg_mode == 1 && m_val == 5 && t == 4) s_form += 1;
            if (s_eval != s_form) {
                printf("FAIL_ATTAIN M=%d t=%d\n", m_val, t);
                return 1;
            }
            denom = (m_val % 2 == 0) ? ((int64_t)m_val * m_val) : ((int64_t)m_val * m_val - 1);
            if (!(4 * s_form < 3 * ((int64_t)t + 1) * denom)) {
                printf("FAIL_3T_CEILING M=%d t=%d\n", m_val, t);
                return 1;
            }
            h = fnv_mix(h, (uint64_t)s_form);
            attain_cnt++;
        }
    }
    if (attain_cnt != 230) {
        printf("FAIL_ATTAIN_CNT=%d\n", attain_cnt);
        return 1;
    }

    for (i = 0; i < 16; i++) {
        int64_t bmin = brute_min_S(brute_m[i], brute_t[i]);
        int64_t s_form = exact_S(brute_m[i], brute_t[i]);
        if (bmin != s_form) {
            printf("FAIL_BRUTE M=%d t=%d\n", brute_m[i], brute_t[i]);
            return 1;
        }
        h = fnv_mix(h, (uint64_t)bmin);
    }

    ref_t4 = refined_plotkin_lb(4);
    ref_t5 = refined_plotkin_lb(5);
    if (ref_t4 != 9 || ref_t5 != 11) {
        printf("FAIL_TABLE_II\n");
        return 1;
    }
    printf("PART1_EXACT_S: ATTAIN=%d/230 BRUTE=16/16 REF_T4=%lld REF_T5=%lld CEILING_LT_3T=PASS\n",
           attain_cnt, (long long)ref_t4, (long long)ref_t5);

    /* Part 2: Refined Plotkin (3t) vs Sharp Weight-Bucketed Plotkin (4t) */
    for (i = 0; i < 13; i++) {
        int tv = t_list[i];
        int64_t r_ref = refined_plotkin_lb(tv);
        int64_t r_bkt = sharp_bucket_lb(tv);
        h = fnv_mix(h, (uint64_t)r_ref);
        h = fnv_mix(h, (uint64_t)r_bkt);
        if (tv == 5000) {
            ref_5000 = r_ref;
            bkt_5000 = r_bkt;
        }
        if (tv == 20000) {
            bkt_20000 = r_bkt;
        }
    }
    if (!(ref_5000 < 3 * 5001 && bkt_5000 >= BUCKET_T5000_MIN && bkt_5000 > 3 * 5001)) {
        printf("FAIL_BUCKET_5000\n");
        return 1;
    }
    if (!(bkt_20000 > 70000)) {
        printf("FAIL_BUCKET_20000\n");
        return 1;
    }
    printf("PART2_BUCKET_4T: T5000_REF=%lld T5000_BKT=%lld T20000_BKT=%lld BREAKS_3T=PASS\n",
           (long long)ref_5000, (long long)bkt_5000, (long long)bkt_20000);

    /* Part 3A: Exact 4t - 1 truncated Sylvester-Hadamard AFCCs */
    for (i = 0; i < 6; i++) {
        int tv = sylv_ts[i];
        int big_t = tv + 1;
        int q_val = 4 * tv;
        for (idx = 0; idx < big_t; idx++) {
            for (c = 0; c < q_val - 1; c++) {
                vecs[idx][c] = (uint8_t)dot_parity(idx + 1, c + 1);
            }
        }
        if (neg_mode == 2 && tv == 4) vecs[0][1] ^= 1;
        if (!verify_conshw_code(big_t, q_val - 1, vecs)) {
            printf("FAIL_SYLVESTER t=%d\n", tv);
            return 1;
        }
        h = fnv_mix(h, (uint64_t)(q_val - 1));
        sylv_cnt++;
    }

    /* Part 3B: Explicit Prime-RS o Sylvester-Hadamard AFCCs for t = 1..30 */
    for (t = 1; t <= RS_EXPLICIT_T_MAX; t++) {
        int big_t = t + 1;
        int p, q_val, l_val, r_len;
        choose_rs_params(t, &p, &q_val, &l_val);
        if (neg_mode == 3 && t == 10) l_val -= 1;
        r_len = l_val * q_val;
        if (!(r_len < 4 * t + 2 * q_val)) {
            printf("FAIL_RS_LEN t=%d\n", t);
            return 1;
        }
        for (idx = 0; idx < p; idx++) {
            for (c = 0; c < q_val; c++) {
                hrows[idx][c] = (uint8_t)dot_parity(idx + 1, c);
            }
        }
        for (idx = 0; idx < big_t; idx++) {
            int a = idx / p;
            int b = idx % p;
            for (x = 0; x < l_val; x++) {
                int sym = (a * x + b) % p;
                for (c = 0; c < q_val; c++) {
                    vecs[idx][x * q_val + c] = hrows[sym][c];
                }
            }
        }
        if (!verify_conshw_code(big_t, r_len, vecs)) {
            printf("FAIL_RS_CODE t=%d\n", t);
            return 1;
        }
        h = fnv_mix(h, (uint64_t)r_len);
        rs_cnt++;
    }
    if (rs_cnt != 30) {
        printf("FAIL_RS_CNT=%d\n", rs_cnt);
        return 1;
    }

    choose_rs_params(5000, &p5000, &q5000, &l5000);
    r5000 = l5000 * q5000;
    if (!(r5000 < 4 * 5000 + 2 * q5000 && 1000LL * r5000 <= 4100LL * 5000)) {
        printf("FAIL_RS_5000\n");
        return 1;
    }
    h = fnv_mix(h, (uint64_t)r5000);
    printf("PART3_UPPER_4T: SYLVESTER_4T1=%d/6 RS_EXPLICIT=%d/30 RS_T5000=%d (p=%d,Q=%d,L=%d) PASS\n",
           sylv_cnt, rs_cnt, r5000, p5000, q5000, l5000);

    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    printf("ALL_PASS\n");
    return 0;
}
