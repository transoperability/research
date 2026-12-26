/*
 * Discrete-logarithm B2[c] verification (dlog-b2c) - Exact Integer ISO C99 Verifier for
 * Szemeredi-Free Universal Polynomial, Rational, and Bivariate Bounds for
 * Discrete Logarithm Approximation via the B_2[c] Lindstrom-Johnson Method.
 *
 * Target:
 *   Swastik Kopparty, Rishabh Kothary & Ashutosh Shankar,
 *   "Bounds on polynomial approximations of the discrete logarithm function",
 *   arXiv:2610.33452v1 (Oct 24, 2026), Theorems 4.1 & 5.1.
 *
 * Strictly integer-only ISO C99 (zero IEEE-754 arithmetic, zero libm).
 * Supports --negative flag for negative control (exit code 1).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __uint128_t u128;
typedef __int128_t i128;

static uint64_t isqrt_u64(uint64_t n) {
    if (n == 0) return 0;
    uint64_t x = n;
    uint64_t y = (x + 1) >> 1;
    while (y < x) {
        x = y;
        y = (x + n / x) >> 1;
    }
    return x;
}

static uint64_t isqrt_u128(u128 n) {
    if (n == 0) return 0;
    u128 lo = 1;
    u128 hi = (u128)1 << 64;
    while (lo + 1 < hi) {
        u128 mid = lo + ((hi - lo) >> 1);
        if (mid <= n / mid) {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    return (uint64_t)lo;
}

static uint64_t ceil_sqrt_u128(u128 n) {
    if (n == 0) return 0;
    uint64_t r = isqrt_u128(n);
    if ((u128)r * (u128)r == n) return r;
    return r + 1;
}

static uint64_t mod_pow(uint64_t base, uint64_t exp, uint64_t mod) {
    uint64_t res = 1 % mod;
    base %= mod;
    while (exp > 0) {
        if (exp & 1) res = (uint64_t)(((u128)res * base) % mod);
        base = (uint64_t)(((u128)base * base) % mod);
        exp >>= 1;
    }
    return res;
}

static uint64_t find_prim_root(uint64_t p) {
    uint64_t n = p - 1;
    uint64_t facs[32];
    int nf = 0;
    uint64_t t = n;
    for (uint64_t d = 2; d * d <= t; d++) {
        if (t % d == 0) {
            facs[nf++] = d;
            while (t % d == 0) t /= d;
        }
    }
    if (t > 1) facs[nf++] = t;
    for (uint64_t g = 2; g < p; g++) {
        int ok = 1;
        for (int i = 0; i < nf; i++) {
            if (mod_pow(g, n / facs[i], p) == 1) {
                ok = 0;
                break;
            }
        }
        if (ok) return g;
    }
    return 0;
}

static uint64_t best_lindstrom(uint64_t N, uint64_t c, uint64_t *out_R, uint64_t *out_Q) {
    uint64_t R = ceil_sqrt_u128((u128)c * (u128)N);
    uint64_t Q = ceil_sqrt_u128((u128)R);
    *out_R = R;
    *out_Q = Q;
    uint64_t m0 = (2 * N + Q) / (2 * Q);
    if (m0 < 1) m0 = 1;
    if (m0 > N) m0 = N;
    uint64_t lo = (m0 > 2) ? (m0 - 2) : 1;
    uint64_t hi = (m0 + 2 <= N) ? (m0 + 2) : N;
    uint64_t best_A = N;
    for (uint64_t m = lo; m <= hi; m++) {
        u128 b = (u128)N + (u128)m - 1;
        u128 disc = b * b + (u128)4 * (u128)m * (u128)c * (u128)(m - 1) * b;
        uint64_t sdisc = isqrt_u128(disc);
        uint64_t cand = (uint64_t)((b + (u128)sdisc) / ((u128)2 * (u128)m));
        if (cand < best_A) best_A = cand;
    }
    return best_A;
}

static int max_diff_mult(const int *T, int len, int N) {
    int counts[300];
    if (N >= 300) return -1;
    memset(counts, 0, (size_t)N * sizeof(int));
    int mx = 0;
    for (int i = 0; i < len; i++) {
        for (int j = 0; j < i; j++) {
            int h = T[i] - T[j];
            counts[h]++;
            if (counts[h] > mx) mx = counts[h];
        }
    }
    return mx;
}

int main(int argc, char **argv) {
    int neg = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg = 1;
    }

    /* 1. Universal R + Q algebraic grid check */
    uint64_t extra_Ns[7] = {256, 508, 1008, 10006, 100002, 1000000, 1000000006ULL};
    int grid_checks = 0;
    for (int idx = 0; idx < 158 + 7; idx++) {
        uint64_t N = (idx < 158) ? (uint64_t)(idx + 2) : extra_Ns[idx - 158];
        uint64_t cs[50];
        int nc = 0;
        uint64_t lim = (N < 40) ? N : 40;
        for (uint64_t c = 1; c <= lim; c++) cs[nc++] = c;
        if (N >= 8) {
            uint64_t ex[5] = {N / 4, N / 2, (3 * N) / 5, N - 1, N};
            for (int j = 0; j < 5; j++) {
                if (ex[j] >= 1 && ex[j] <= N) {
                    int dup = 0;
                    for (int k = 0; k < nc; k++) {
                        if (cs[k] == ex[j]) { dup = 1; break; }
                    }
                    if (!dup) cs[nc++] = ex[j];
                }
            }
        }
        for (int j = 0; j < nc; j++) {
            uint64_t c = cs[j];
            uint64_t R = 0, Q = 0;
            uint64_t best_A = best_lindstrom(N, c, &R, &Q);
            uint64_t m = (2 * N + Q) / (2 * Q);
            if (m < 1) m = 1;
            if (m > N) m = N;
            i128 gap = (i128)2 * (i128)m * (i128)Q - (i128)2 * (i128)N;
            if (gap < -(i128)Q || gap > (i128)Q) {
                fprintf(stderr, "FAIL: closeness at N=%llu c=%llu\n",
                        (unsigned long long)N, (unsigned long long)c);
                return 1;
            }
            uint64_t A_test = R + Q + 1;
            if (neg && N == 16 && c == 1) A_test = R + Q;
            u128 lhs = (u128)m * (u128)A_test * (u128)A_test;
            u128 b = (u128)N + (u128)m - 1;
            u128 rhs = b * (u128)A_test + (u128)c * (u128)(m - 1) * b;
            if (lhs <= rhs || best_A > R + Q) {
                fprintf(stderr, "FAIL: RQ check at N=%llu c=%llu\n",
                        (unsigned long long)N, (unsigned long long)c);
                return 1;
            }
            grid_checks++;
        }
    }

    /* 2. Exhaustive F_p univariate linear (p=11,23,53,101) & quadratic (p=11,23) dlog checks */
    int lin_primes[4] = {11, 23, 53, 101};
    int uni_checks = 0;
    for (int pi = 0; pi < 4; pi++) {
        int p = lin_primes[pi];
        int N = p - 1;
        uint64_t g = find_prim_root((uint64_t)p);
        int powers[128];
        uint64_t cur = 1;
        for (int a = 0; a < N; a++) {
            powers[a] = (int)cur;
            cur = (cur * g) % (uint64_t)p;
        }
        uint64_t R = 0, Q = 0;
        uint64_t best_A = best_lindstrom((uint64_t)N, 1, &R, &Q);
        for (int c1 = 1; c1 < p; c1++) {
            for (int c0 = 0; c0 < p; c0++) {
                int T[128];
                int len = 0;
                for (int a = 0; a < N; a++) {
                    if ((c1 * powers[a] + c0) % p == a) T[len++] = a;
                }
                if (max_diff_mult(T, len, N) > 1 || (uint64_t)len > best_A || (uint64_t)len > R + Q) {
                    fprintf(stderr, "FAIL: linear dlog p=%d\n", p);
                    return 1;
                }
                uni_checks++;
            }
        }
        if (p <= 23) {
            uint64_t R2 = 0, Q2 = 0;
            uint64_t best_A2 = best_lindstrom((uint64_t)N, 2, &R2, &Q2);
            for (int c2 = 1; c2 < p; c2++) {
                for (int c1 = 0; c1 < p; c1++) {
                    for (int c0 = 0; c0 < p; c0++) {
                        int T[128];
                        int len = 0;
                        for (int a = 0; a < N; a++) {
                            int x = powers[a];
                            if ((c2 * x * x + c1 * x + c0) % p == a) T[len++] = a;
                        }
                        if (max_diff_mult(T, len, N) > 2 || (uint64_t)len > best_A2 || (uint64_t)len > R2 + Q2) {
                            fprintf(stderr, "FAIL: quad dlog p=%d\n", p);
                            return 1;
                        }
                        uni_checks++;
                    }
                }
            }
        }
    }

    /* 3. Exhaustive rational fractional-linear maps (p=11,23) & bivariate curves (p=53,101) */
    int rat_checks = 0;
    int biv_checks = 0;
    for (int pi = 0; pi < 2; pi++) {
        int p = (pi == 0) ? 11 : 23;
        int N = p - 1;
        uint64_t g = find_prim_root((uint64_t)p);
        int powers[32];
        uint64_t cur = 1;
        for (int a = 0; a < N; a++) {
            powers[a] = (int)cur;
            cur = (cur * g) % (uint64_t)p;
        }
        uint64_t R2 = 0, Q2 = 0;
        uint64_t best_A2 = best_lindstrom((uint64_t)N, 2, &R2, &Q2);
        for (int a_c = 0; a_c < p; a_c++) {
            for (int b_c = 0; b_c < p; b_c++) {
                for (int d_c = 0; d_c < p; d_c++) {
                    if ((b_c - a_c * d_c) % p == 0) continue;
                    int T[32];
                    int len = 0;
                    for (int a = 0; a < N; a++) {
                        int x = powers[a];
                        int den = (x + d_c) % p;
                        if (den != 0) {
                            int num = (a_c * x + b_c - a * den) % p;
                            if (num < 0) num += p;
                            if (num == 0) T[len++] = a;
                        }
                    }
                    if (max_diff_mult(T, len, N) > 2 || (uint64_t)len > best_A2 || (uint64_t)len > R2 + Q2) {
                        fprintf(stderr, "FAIL: rational dlog p=%d\n", p);
                        return 1;
                    }
                    rat_checks++;
                }
            }
        }
    }
    for (int pi = 0; pi < 2; pi++) {
        int p = (pi == 0) ? 53 : 101;
        int N = p - 1;
        uint64_t g = find_prim_root((uint64_t)p);
        int powers[128];
        uint64_t cur = 1;
        for (int a = 0; a < N; a++) {
            powers[a] = (int)cur;
            cur = (cur * g) % (uint64_t)p;
        }
        uint64_t R4 = 0, Q4 = 0, R9 = 0, Q9 = 0;
        uint64_t bA4 = best_lindstrom((uint64_t)N, 4, &R4, &Q4);
        uint64_t bA9 = best_lindstrom((uint64_t)N, 9, &R9, &Q9);
        for (int a_c = 1; a_c < 16; a_c++) {
            for (int b_c = 0; b_c < 16; b_c++) {
                int T[128];
                int len = 0;
                for (int a = 0; a < N; a++) {
                    int val = (a * a - a_c * powers[a] - b_c) % p;
                    if (val < 0) val += p;
                    if (val == 0) T[len++] = a;
                }
                if (max_diff_mult(T, len, N) > 4 || (uint64_t)len > bA4 || (uint64_t)len > R4 + Q4) {
                    fprintf(stderr, "FAIL: bivariate d=2 p=%d\n", p);
                    return 1;
                }
                biv_checks++;
            }
        }
        for (int a_c = 1; a_c < 11; a_c++) {
            for (int b_c = 0; b_c < 11; b_c++) {
                int T[128];
                int len = 0;
                for (int a = 0; a < N; a++) {
                    int val = (a * a * a - a_c * powers[a] - b_c) % p;
                    if (val < 0) val += p;
                    if (val == 0) T[len++] = a;
                }
                if (max_diff_mult(T, len, N) > 9 || (uint64_t)len > bA9 || (uint64_t)len > R9 + Q9) {
                    fprintf(stderr, "FAIL: bivariate d=3 p=%d\n", p);
                    return 1;
                }
                biv_checks++;
            }
        }
    }

    /* 4. CS domination benchmarks */
    uint64_t bench_p[6] = {1009, 1009, 10007, 100003, 100003, 1000000007ULL};
    uint64_t bench_D[6] = {2, 605, 2, 2, 60001, 2};
    printf("DLOG_B2C_C99_VERIFIER\n");
    printf("UNIVERSAL_RQ_GRID_CHECKS=%d\n", grid_checks);
    printf("UNIVARIATE_DLOG_POLYS_CHECKED=%d\n", uni_checks);
    printf("RATIONAL_FRAC_LINEAR_CHECKED=%d\n", rat_checks);
    printf("BIVARIATE_CURVES_CHECKED=%d\n", biv_checks);
    for (int i = 0; i < 6; i++) {
        uint64_t p = bench_p[i];
        uint64_t D = bench_D[i];
        uint64_t N = p - 1;
        uint64_t R = 0, Q = 0;
        uint64_t bA = best_lindstrom(N, D, &R, &Q);
        uint64_t cs_floor = isqrt_u64(2 * D * p);
        if ((u128)bA * (u128)bA >= (u128)2 * (u128)D * (u128)p ||
            (u128)(R + Q) * (u128)(R + Q) >= (u128)2 * (u128)D * (u128)p) {
            fprintf(stderr, "FAIL: CS domination benchmark %d\n", i);
            return 1;
        }
        printf("BENCH p=%llu D=%llu exact=%llu RQ=%llu CS_floor=%llu\n",
               (unsigned long long)p, (unsigned long long)D,
               (unsigned long long)bA, (unsigned long long)(R + Q),
               (unsigned long long)cs_floor);
    }
    printf("ALL_PASS\n");
    return 0;
}
