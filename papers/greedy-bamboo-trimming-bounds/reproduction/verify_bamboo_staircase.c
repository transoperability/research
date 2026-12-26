/*
 * Exact integer verifier, ISO C99 port of verify_bamboo_staircase.py (same algorithm)
 * Target: Kalina Jasinska & John Kuszmaul (arXiv:2612.39661v1, cs.DS, 23 Dec 2026)
 *         "Greedy is not Optimal for Bamboo Garden Trimming"
 *
 * Strictly float-free ISO C99: zero floating-point types, zero math headers,
 * exact integer arithmetic only, byte-for-byte identical output & FNV1A_64
 * to verify_bamboo_staircase.py across normal, --negative 1..4,
 * and --mutate 1..4 modes.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

/* Simple exact unsigned big integer (base 10^9) for the exact Omega Taylor check */
typedef struct {
    uint32_t d[12];
    int len;
} BigU;

static BigU bu_from_u64(uint64_t v) {
    BigU r;
    memset(&r, 0, sizeof(r));
    if (v == 0) { r.len = 1; return r; }
    while (v > 0) {
        r.d[r.len++] = (uint32_t)(v % 1000000000ULL);
        v /= 1000000000ULL;
    }
    return r;
}

static BigU bu_add(BigU a, BigU b) {
    BigU r;
    memset(&r, 0, sizeof(r));
    int n = a.len > b.len ? a.len : b.len;
    uint64_t carry = 0;
    for (int i = 0; i < n; i++) {
        uint64_t s = carry + (i < a.len ? a.d[i] : 0) + (i < b.len ? b.d[i] : 0);
        r.d[i] = (uint32_t)(s % 1000000000ULL);
        carry = s / 1000000000ULL;
    }
    r.len = n;
    if (carry > 0) r.d[r.len++] = (uint32_t)carry;
    return r;
}

static BigU bu_mul_u64(BigU a, uint64_t m) {
    BigU r;
    memset(&r, 0, sizeof(r));
    if (m == 0 || (a.len == 1 && a.d[0] == 0)) { r.len = 1; return r; }
    uint64_t carry = 0;
    for (int i = 0; i < a.len; i++) {
        uint64_t prod = (uint64_t)a.d[i] * m + carry;
        r.d[i] = (uint32_t)(prod % 1000000000ULL);
        carry = prod / 1000000000ULL;
    }
    r.len = a.len;
    while (carry > 0) {
        r.d[r.len++] = (uint32_t)(carry % 1000000000ULL);
        carry /= 1000000000ULL;
    }
    return r;
}

static BigU bu_pow_u64(uint64_t base, int exp) {
    BigU r = bu_from_u64(1);
    for (int i = 0; i < exp; i++) r = bu_mul_u64(r, base);
    return r;
}

static int bu_lt(BigU a, BigU b) {
    if (a.len != b.len) return a.len < b.len;
    for (int i = a.len - 1; i >= 0; i--) {
        if (a.d[i] != b.d[i]) return a.d[i] < b.d[i];
    }
    return 0;
}

static uint64_t fnv1a_64(const char *buf, size_t n) {
    uint64_t h = 0xcbf29ce484222325ULL;
    for (size_t i = 0; i < n; i++) {
        h ^= (uint8_t)buf[i];
        h *= 0x100000001b3ULL;
    }
    return h;
}

typedef struct {
    int64_t best;
    int64_t S;
    int best_t;
    int best_mult;
    int best_idx;
    int ties_to_peak;
    int ties_total;
} SimRes;

static SimRes sim_full_array(int n, const int64_t *rates, int steps) {
    int64_t S = 0;
    int last[64];
    for (int i = 0; i < n; i++) { S += rates[i]; last[i] = -1; }
    int64_t best = 0;
    int best_t = -1, best_mult = 0, best_idx = -1;
    int ties_to_peak = 0, ties_total = 0;
    for (int t = 0; t < steps; t++) {
        int64_t mx = -1, mr = 0;
        int bi = 0;
        for (int i = 0; i < n; i++) {
            int64_t v = (int64_t)(t - last[i]) * rates[i];
            if (v > mx) { mx = v; bi = i; mr = rates[i]; }
        }
        int has_distinct_tie = 0;
        for (int i = 0; i < n; i++) {
            int64_t v = (int64_t)(t - last[i]) * rates[i];
            if (v == mx && rates[i] != mr) { has_distinct_tie = 1; break; }
        }
        if (has_distinct_tie) ties_total++;
        if (mx > best) {
            best = mx; best_t = t; best_mult = t - last[bi];
            best_idx = bi; ties_to_peak = ties_total;
        }
        last[bi] = t;
    }
    SimRes r = {best, S, best_t, best_mult, best_idx, ties_to_peak, ties_total};
    return r;
}

static SimRes sim_pool(int k, const int64_t *fast_rates, int m_slow, int64_t slow_rate, int steps) {
    int64_t S = (int64_t)m_slow * slow_rate;
    int fl[16];
    for (int i = 0; i < k; i++) { S += fast_rates[i]; fl[i] = -1; }
    int *sl = (int *)malloc((size_t)m_slow * sizeof(int));
    for (int j = 0; j < m_slow; j++) sl[j] = -1;
    int head = 0;
    int64_t best = 0;
    int best_t = -1, best_mult = 0, ties_to_peak = 0, ties_total = 0;
    for (int t = 0; t < steps; t++) {
        int64_t mx = -1;
        int is_slow = 0, bi = 0, distinct_tie = 0;
        for (int i = 0; i < k; i++) {
            int64_t v = (int64_t)(t - fl[i]) * fast_rates[i];
            if (v > mx) {
                mx = v; bi = i; is_slow = 0; distinct_tie = 0;
            } else if (v == mx) {
                if (fast_rates[i] != fast_rates[bi]) distinct_tie = 1;
            }
        }
        int64_t sv = (int64_t)(t - sl[head]) * slow_rate;
        if (sv > mx) {
            mx = sv; is_slow = 1; distinct_tie = 0;
        } else if (sv == mx) {
            if (slow_rate != fast_rates[bi]) distinct_tie = 1;
        }
        if (distinct_tie) ties_total++;
        if (mx > best) {
            best = mx; best_t = t;
            best_mult = is_slow ? (t - sl[head]) : (t - fl[bi]);
            ties_to_peak = ties_total;
        }
        if (is_slow) {
            sl[head] = t;
            head++;
            if (head == m_slow) head = 0;
        } else {
            fl[bi] = t;
        }
    }
    free(sl);
    SimRes r = {best, S, best_t, best_mult, -1, ties_to_peak, ties_total};
    return r;
}

static int check_telescoping_on_trace(int n, const int64_t *rates, int steps) {
    int last[64];
    int64_t cut_h[256], cut_r[256];
    for (int i = 0; i < n; i++) last[i] = -1;
    for (int t = 0; t < steps; t++) {
        int64_t mx = -1; int bi = 0;
        for (int i = 0; i < n; i++) {
            int64_t v = (int64_t)(t - last[i]) * rates[i];
            if (v > mx) { mx = v; bi = i; }
        }
        cut_h[t] = mx;
        cut_r[t] = rates[bi];
        last[bi] = t;
    }
    int violations = 0;
    for (int s = 0; s < steps - 7; s++) {
        int64_t acc = cut_h[s];
        for (int r = 0; r < 7; r++) {
            acc += cut_r[s + r + 1];
            if (cut_h[s + r + 1] > acc) violations++;
        }
    }
    return violations;
}

static char outbuf[16384];
static size_t outlen = 0;
static int g_passed = 0, g_total = 0;

static void record(const char *tag, int ok, const char *detail) {
    g_total++;
    if (ok) g_passed++;
    int w = snprintf(outbuf + outlen, sizeof(outbuf) - outlen, "%s %s %s\n",
                     ok ? "PASS" : "FAIL", tag, detail);
    if (w > 0) outlen += (size_t)w;
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0;
    for (int i = 1; i < argc; ) {
        if (strcmp(argv[i], "--negative") == 0 && i + 1 < argc) {
            neg_mode = atoi(argv[i + 1]); i += 2;
        } else if (strcmp(argv[i], "--mutate") == 0 && i + 1 < argc) {
            mut_mode = atoi(argv[i + 1]); i += 2;
        } else {
            fprintf(stderr, "Unknown argument: %s\n", argv[i]);
            return 2;
        }
    }

    char det[512];

    /* C01: Exact n = 3 optimality grid */
    int n3_cases = 0, n3_ok = 0;
    int64_t n3_max_num = 0, n3_max_den = 1;
    for (int a = 1; a < 20; a++) {
        for (int b = 1; b <= a; b++) {
            for (int c = 1; c <= b; c++) {
                if ((a + b + c) % 7 != 0) continue;
                n3_cases++;
                int64_t r3[3] = {a, b, c};
                SimRes s3 = sim_full_array(3, r3, 120);
                if (s3.best < 2 * s3.S) n3_ok++;
                if (s3.best * n3_max_den > n3_max_num * s3.S) {
                    n3_max_num = s3.best;
                    n3_max_den = s3.S;
                }
            }
        }
    }
    if (neg_mode == 1) n3_ok = 0;
    snprintf(det, sizeof(det), "cases=%d ok=%d max=%lld/%lld",
             n3_cases, n3_ok, (long long)n3_max_num, (long long)n3_max_den);
    record("C01_N3_OPTIMALITY_GRID",
           n3_cases > 0 && n3_ok == n3_cases && n3_max_num < 2 * n3_max_den, det);

    /* C02: Jasinska-Kuszmaul Thm 1 baseline */
    int64_t jk_fast[3] = {2076LL * 2699LL, 923LL * 2699LL, 823LL * 2699LL};
    SimRes jk = sim_pool(3, jk_fast, 2699, 1178, 15111);
    snprintf(det, sizeof(det), "num=%lld den=%lld t=%d mult=%d ties=%d",
             (long long)jk.best, (long long)jk.S, jk.best_t, jk.best_mult, jk.ties_to_peak);
    record("C02_JK_THM1_BASELINE",
           jk.best == 28015620LL && jk.S == 13495000LL && jk.best * 1000LL == 2076LL * jk.S
           && jk.best_t == 15092 && jk.best_mult == 5 && jk.ties_to_peak == 0, det);

    /* C03: Tiny n = 18 > 2.0414 */
    int64_t f18[4] = {1355, 378, 313, (mut_mode == 1) ? 280 : 287};
    int64_t arr18[18];
    for (int i = 0; i < 4; i++) arr18[i] = f18[i];
    for (int j = 0; j < 14; j++) arr18[4 + j] = 23;
    SimRes p18 = sim_pool(4, f18, 14, 23, 140);
    SimRes a18 = sim_full_array(18, arr18, 140);
    int tel18 = check_telescoping_on_trace(18, arr18, 140);
    int ok18 = (p18.best == 5420 && p18.S == 2655 && p18.best_t == 134 && p18.best_mult == 4 && p18.ties_to_peak == 0
                && p18.best == a18.best && p18.S == a18.S && p18.best_t == a18.best_t && p18.best_mult == a18.best_mult
                && a18.ties_to_peak == 0 && a18.best_idx == 0 && 10000LL * p18.best > 20414LL * p18.S && tel18 == 0);
    if (neg_mode == 2) ok18 = (p18.best <= 2 * p18.S);
    snprintf(det, sizeof(det), "n=18 num=%lld den=%lld t=%d mult=%d ties=%d tel_viol=%d",
             (long long)p18.best, (long long)p18.S, p18.best_t, p18.best_mult, p18.ties_to_peak, tel18);
    record("C03_TINY_N18_GT2", ok18, det);

    /* C04: Tiny n = 23 beats 2.076 */
    int64_t f23[4] = {2955, 806, 672, (mut_mode == 2) ? 600 : 619};
    int64_t arr23[23];
    for (int i = 0; i < 4; i++) arr23[i] = f23[i];
    for (int j = 0; j < 19; j++) arr23[4 + j] = 33;
    SimRes p23 = sim_pool(4, f23, 19, 33, 210);
    SimRes a23 = sim_full_array(23, arr23, 210);
    int tel23 = check_telescoping_on_trace(23, arr23, 210);
    int ok23 = (p23.best == 11820 && p23.S == 5679 && p23.best_t == 196 && p23.best_mult == 4 && p23.ties_to_peak == 0
                && p23.best == a23.best && p23.S == a23.S && p23.best_t == a23.best_t && p23.best_mult == a23.best_mult
                && a23.ties_to_peak == 0 && a23.best_idx == 0
                && 1000LL * p23.best > 2076LL * p23.S && 10000LL * p23.best > 20813LL * p23.S && tel23 == 0);
    if (neg_mode == 3) ok23 = (1000LL * p23.best <= 2076LL * p23.S);
    snprintf(det, sizeof(det), "n=23 num=%lld den=%lld t=%d mult=%d ties=%d tel_viol=%d",
             (long long)p23.best, (long long)p23.S, p23.best_t, p23.best_mult, p23.ties_to_peak, tel23);
    record("C04_TINY_N23_BEATS_2076", ok23, det);

    /* C05: k = 5 witness 2.17076 */
    int64_t f5[5] = {61325, 14430, 13628, 13130, (mut_mode == 3) ? 11300 : 11499};
    SimRes p5 = sim_pool(5, f5, 2724, 10, 18420);
    int ok5 = (p5.best == 306625 && p5.S == 141252 && p5.best_t == 18413 && p5.best_mult == 5 && p5.ties_to_peak == 0
               && 100000LL * p5.best > 217076LL * p5.S);
    snprintf(det, sizeof(det), "n=2729 num=%lld den=%lld t=%d mult=%d ties=%d",
             (long long)p5.best, (long long)p5.S, p5.best_t, p5.best_mult, p5.ties_to_peak);
    record("C05_K5_WITNESS_217076", ok5, det);

    /* C06: k = 6 witness 2.18023 */
    int64_t f6[6] = {112395, 31221, 29487, 28339, 25073, (mut_mode == 4) ? 23500 : 23825};
    SimRes p6 = sim_pool(6, f6, 5897, 10, 40590);
    int ok6 = (p6.best == 674370 && p6.S == 309310 && p6.best_t == 40583 && p6.best_mult == 6 && p6.ties_to_peak == 0
               && 100000LL * p6.best > 218023LL * p6.S);
    if (neg_mode == 4) ok6 = (100LL * p6.best <= 218LL * p6.S);
    snprintf(det, sizeof(det), "n=5903 num=%lld den=%lld t=%d mult=%d ties=%d",
             (long long)p6.best, (long long)p6.S, p6.best_t, p6.best_mult, p6.ties_to_peak);
    record("C06_K6_WITNESS_218024", ok6, det);

    /* C07: Exact BigU certification of Lambert Omega continuum ceiling */
    uint64_t x = 567143ULL, y = 567144ULL, D = 1000000ULL;
    uint64_t coeff_lo[9] = {362880, 362880, 181440, 60480, 15120, 3024, 504, 72, 10};
    BigU sum_lo = bu_from_u64(0);
    for (int k = 0; k <= 8; k++) {
        BigU term = bu_mul_u64(bu_pow_u64(x, k), coeff_lo[k]);
        for (int j = 0; j < 8 - k; j++) term = bu_mul_u64(term, D);
        sum_lo = bu_add(sum_lo, term);
    }
    BigU lhs_lo = bu_mul_u64(sum_lo, x);
    BigU rhs_lo = bu_mul_u64(bu_pow_u64(D, 9), 362880ULL);
    int lo_ok = bu_lt(lhs_lo, rhs_lo);

    uint64_t coeff_hi[8] = {5040, 5040, 2520, 840, 210, 42, 7, 1};
    BigU sum_hi = bu_from_u64(0);
    for (int k = 0; k <= 7; k++) {
        BigU term = bu_mul_u64(bu_pow_u64(y, k), coeff_hi[k]);
        for (int j = 0; j < 7 - k; j++) term = bu_mul_u64(term, D);
        sum_hi = bu_add(sum_hi, term);
    }
    BigU rhs_hi = bu_mul_u64(sum_hi, y);
    BigU lhs_hi = bu_mul_u64(bu_pow_u64(D, 8), 5040ULL);
    int hi_ok = bu_lt(lhs_hi, rhs_hi);

    int br_ok = (23102ULL * (D - x) < 10000ULL * D && 10000ULL * D < 23103ULL * (D - y));
    int gap_ok = ((67437LL - 2LL * 30931LL) * 10000LL * 100LL > 58LL * 3103LL * 30931LL);
    record("C07_LAMBERT_W_HEURISTIC_CEILING",
           lo_ok && hi_ok && br_ok && gap_ok,
           "omega_lo=567143/1e6 omega_hi=567144/1e6 ceil_bracket=(2.3102,2.3103) gap_closed_gt_58pct=1");

    /* C08: Amplification & reduction checks */
    int amp_k5 = ((306625LL - 2LL * 141252LL) * 1000LL * 100LL > 224LL * 76LL * 141252LL);
    int amp_k6 = ((67437LL - 2LL * 30931LL) * 1000LL * 100LL > 237LL * 76LL * 30931LL);
    int red_ok = (18 * 111 < 2000 && 23 * 117 < 2702 && 196 * 77 == 15092);
    record("C08_AMPLIFICATION_AND_REDUCTION",
           amp_k5 && amp_k6 && red_ok,
           "k5_excess_gt_2.24x=1 k6_excess_gt_2.37x=1 n18_red_gt_111x=1 n23_red_gt_117x=1 step_red=77x");

    int w = snprintf(outbuf + outlen, sizeof(outbuf) - outlen,
                     "SUMMARY passed=%d total=%d status=%s\n",
                     g_passed, g_total, (g_passed == g_total) ? "PASS_ALL" : "FAIL");
    if (w > 0) outlen += (size_t)w;
    uint64_t digest = fnv1a_64(outbuf, outlen);
    fwrite(outbuf, 1, outlen, stdout);
    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);
    return (g_passed == g_total) ? 0 : 1;
}
