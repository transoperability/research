#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME = 1099511628211ULL;

static uint64_t fnv1a_update(uint64_t h, const char *s) {
    while (*s) {
        h ^= (uint64_t)(unsigned char)(*s++);
        h *= FNV_PRIME;
    }
    return h;
}

static int popcount_u64(uint64_t x) {
    int c = 0;
    while (x) {
        x &= x - 1ULL;
        c++;
    }
    return c;
}

static uint64_t tag_u(int i, int b) {
    uint64_t u = 0ULL;
    for (int r = 0; r < b; r++) {
        int bit = (i >> r) & 1;
        if (bit) {
            u |= (1ULL << (2 * r));
        } else {
            u |= (1ULL << (2 * r + 1));
        }
    }
    return u;
}

static uint64_t tag_v(int j, int b) {
    uint64_t v = 0ULL;
    for (int r = 0; r < b; r++) {
        int bit = (j >> r) & 1;
        if (bit) {
            v |= (1ULL << (2 * r + 1));
        } else {
            v |= (1ULL << (2 * r));
        }
    }
    return v;
}

static uint64_t ipow_u64(uint64_t base, int pw) {
    uint64_t res = 1ULL;
    for (int k = 0; k < pw; k++) {
        res *= base;
    }
    return res;
}

static int64_t ipow_i64(int64_t base, int pw) {
    int64_t res = 1LL;
    for (int k = 0; k < pw; k++) {
        res *= base;
    }
    return res;
}

static uint64_t g5_num(uint64_t a, uint64_t d) {
    uint64_t r = d - a;
    return 10ULL * ipow_u64(a, 3) * ipow_u64(r, 2)
         + 5ULL * ipow_u64(a, 4) * r
         + ipow_u64(a, 5);
}

static int64_t holder_q2(int64_t x1, int64_t x2, int64_t y1, int64_t y2) {
    return
          2LL * ipow_i64(x2, 13) * ipow_i64(y1, 3) * ipow_i64(y2, 5)
        + 1LL * ipow_i64(x2, 13) * ipow_i64(y1, 8)
        + 4LL * x1 * ipow_i64(x2, 12) * ipow_i64(y1, 2) * ipow_i64(y2, 6)
        + 2LL * x1 * ipow_i64(x2, 12) * ipow_i64(y1, 7) * y2
        + 6LL * ipow_i64(x1, 2) * ipow_i64(x2, 11) * y1 * ipow_i64(y2, 7)
        + 3LL * ipow_i64(x1, 2) * ipow_i64(x2, 11) * ipow_i64(y1, 6) * ipow_i64(y2, 2)
        + 3LL * ipow_i64(x1, 3) * ipow_i64(x2, 10) * ipow_i64(y2, 8)
        + 4LL * ipow_i64(x1, 3) * ipow_i64(x2, 10) * ipow_i64(y1, 5) * ipow_i64(y2, 3)
        + 5LL * ipow_i64(x1, 4) * ipow_i64(x2, 9) * ipow_i64(y1, 4) * ipow_i64(y2, 4)
        + 12LL * ipow_i64(x1, 5) * ipow_i64(x2, 8) * ipow_i64(y1, 3) * ipow_i64(y2, 5)
        + 3LL * ipow_i64(x1, 5) * ipow_i64(x2, 8) * ipow_i64(y1, 8)
        + 9LL * ipow_i64(x1, 6) * ipow_i64(x2, 7) * ipow_i64(y1, 2) * ipow_i64(y2, 6)
        + 6LL * ipow_i64(x1, 6) * ipow_i64(x2, 7) * ipow_i64(y1, 7) * y2
        + 6LL * ipow_i64(x1, 7) * ipow_i64(x2, 6) * y1 * ipow_i64(y2, 7)
        + 9LL * ipow_i64(x1, 7) * ipow_i64(x2, 6) * ipow_i64(y1, 6) * ipow_i64(y2, 2)
        + 3LL * ipow_i64(x1, 8) * ipow_i64(x2, 5) * ipow_i64(y2, 8)
        + 12LL * ipow_i64(x1, 8) * ipow_i64(x2, 5) * ipow_i64(y1, 5) * ipow_i64(y2, 3)
        + 5LL * ipow_i64(x1, 9) * ipow_i64(x2, 4) * ipow_i64(y1, 4) * ipow_i64(y2, 4)
        + 4LL * ipow_i64(x1, 10) * ipow_i64(x2, 3) * ipow_i64(y1, 3) * ipow_i64(y2, 5)
        + 3LL * ipow_i64(x1, 10) * ipow_i64(x2, 3) * ipow_i64(y1, 8)
        + 3LL * ipow_i64(x1, 11) * ipow_i64(x2, 2) * ipow_i64(y1, 2) * ipow_i64(y2, 6)
        + 6LL * ipow_i64(x1, 11) * ipow_i64(x2, 2) * ipow_i64(y1, 7) * y2
        + 2LL * ipow_i64(x1, 12) * x2 * y1 * ipow_i64(y2, 7)
        + 4LL * ipow_i64(x1, 12) * x2 * ipow_i64(y1, 6) * ipow_i64(y2, 2)
        + 1LL * ipow_i64(x1, 13) * ipow_i64(y2, 8)
        + 2LL * ipow_i64(x1, 13) * ipow_i64(y1, 5) * ipow_i64(y2, 3);
}

static int edge_index(int u, int v, int m) {
    return u * (2 * m - u - 1) / 2 + (v - u - 1);
}

static int is_sink_bits(uint64_t bits, int v, int m) {
    for (int w = 0; w < m; w++) {
        if (w == v) {
            continue;
        }
        if (w < v) {
            int idx = edge_index(w, v, m);
            if (((bits >> idx) & 1ULL) == 0ULL) {
                return 0;
            }
        } else {
            int idx = edge_index(v, w, m);
            if (((bits >> idx) & 1ULL) == 1ULL) {
                return 0;
            }
        }
    }
    return 1;
}

static int sink_eq_key_x(int x, int v, int m) {
    int key = 0;
    int pos = 0;
    for (int w = 0; w < m; w++) {
        if (w == v) {
            continue;
        }
        int idx = (w < v) ? edge_index(w, v, m) : edge_index(v, w, m);
        int bit = (x >> idx) & 1;
        key |= (bit << pos);
        pos++;
    }
    return key;
}

static int sink_eq_key_y(int y, int v, int m) {
    int key = 0;
    int pos = 0;
    for (int w = 0; w < m; w++) {
        if (w == v) {
            continue;
        }
        int idx = (w < v) ? edge_index(w, v, m) : edge_index(v, w, m);
        int want = (w < v) ? 1 : 0;
        int bit = ((y >> idx) & 1) ^ want;
        key |= (bit << pos);
        pos++;
    }
    return key;
}

typedef struct {
    int passed;
    int failed;
    uint64_t digest;
} Runner;

static void record(Runner *rn, const char *cid, int ok, const char *val_str) {
    char buf[512];
    const char *st = ok ? "PASS" : "FAIL";
    snprintf(buf, sizeof(buf), "%s|%s|%s\n", cid, st, val_str);
    fputs(buf, stdout);
    rn->digest = fnv1a_update(rn->digest, buf);
    if (ok) {
        rn->passed++;
    } else {
        rn->failed++;
    }
}

static int run_suite(int neg_mode) {
    Runner rn;
    rn.passed = 0;
    rn.failed = 0;
    rn.digest = FNV_OFFSET;
    char cid[64];
    char val[256];

    /* SUITE 1 (12 checks): Balanced-complement tag & diagonal DISJ collapse */
    for (int b = 1; b <= 6; b++) {
        int t = 1 << b;
        int ok = 1;
        uint64_t tot_ham = 0ULL;
        int diag_hits = 0;
        for (int i = 0; i < t; i++) {
            uint64_t ui = tag_u(i, b);
            for (int j = 0; j < t; j++) {
                uint64_t vj = tag_v(j, b);
                if (neg_mode == 1 && b == 3 && i == 1 && j == 2) {
                    vj = tag_u(j, b);
                }
                int dot = popcount_u64(ui & vj);
                int ham = popcount_u64((uint64_t)(i ^ j));
                if (dot != ham) {
                    ok = 0;
                }
                int disj = (dot == 0) ? 1 : 0;
                if (disj != ((i == j) ? 1 : 0)) {
                    ok = 0;
                }
                tot_ham += (uint64_t)ham;
                diag_hits += disj;
            }
        }
        snprintf(cid, sizeof(cid), "S1_TAG_B%d", b);
        snprintf(val, sizeof(val), "t=%d,diag=%d,ham_sum=%llu",
                 t, diag_hits, (unsigned long long)tot_ham);
        record(&rn, cid, ok && diag_hits == t, val);
    }

    {
        const int ts[6] = {4, 8, 12, 16, 24, 32};
        const int ms[6] = {6, 8, 10, 12, 14, 16};
        for (int idx_c = 0; idx_c < 6; idx_c++) {
            int t = ts[idx_c];
            int m = ms[idx_c];
            int b = 0;
            while ((1 << b) < t) {
                b++;
            }
            uint64_t xs[32];
            uint64_t ys[32];
            uint64_t mask_m = (1ULL << m) - 1ULL;
            for (int i = 0; i < t; i++) {
                if (i % 3 == 0) {
                    uint64_t xv = ((uint64_t)(i * 17 + 3) & mask_m) & (~(1ULL << (i % m)));
                    uint64_t yv = (~xv) & mask_m;
                    xs[i] = xv;
                    ys[i] = yv;
                } else {
                    uint64_t bit = 1ULL << ((i * 5 + 1) % m);
                    uint64_t xv = ((uint64_t)(i * 13 + 7) & mask_m) | bit;
                    uint64_t yv = ((uint64_t)(i * 19 + 11) & mask_m) | bit;
                    xs[i] = xv;
                    ys[i] = yv;
                }
            }
            int full_sum = 0;
            int diag_sum = 0;
            for (int i = 0; i < t; i++) {
                uint64_t ui = tag_u(i, b);
                uint64_t Xi = (ui << m) | xs[i];
                for (int j = 0; j < t; j++) {
                    uint64_t vj = tag_v(j, b);
                    uint64_t Yj = (vj << m) | ys[j];
                    int d_full = ((Xi & Yj) == 0ULL) ? 1 : 0;
                    full_sum += d_full;
                }
                diag_sum += ((xs[i] & ys[i]) == 0ULL) ? 1 : 0;
            }
            int S_pm1 = t - 2 * diag_sum;
            int ok = (full_sum == diag_sum) && (2 * full_sum + S_pm1 == t);
            snprintf(cid, sizeof(cid), "S1_DIAG_CASE%d", idx_c + 1);
            snprintf(val, sizeof(val), "t=%d,m=%d,full=%d,S=%d", t, m, full_sum, S_pm1);
            record(&rn, cid, ok, val);
        }
    }

    /* SUITE 2 (12 checks): Gap-Majority separation & 3-stage 125-run median amplification */
    {
        const int64_t gt[6] = {100LL, 400LL, 1600LL, 10000LL, 40000LL, 1000000LL};
        const int64_t gsq[6] = {10LL, 20LL, 40LL, 100LL, 200LL, 1000LL};
        for (int idx_g = 0; idx_g < 6; idx_g++) {
            int64_t t = gt[idx_g];
            int64_t sqt = gsq[idx_g];
            int64_t gap_1000 = 10LL * sqt;
            int64_t err_1000 = 8LL * sqt;
            if (neg_mode == 2 && idx_g == 2) {
                err_1000 = 10LL * sqt;
            }
            int64_t lhs_hi = 1000LL * t - gap_1000 + err_1000;
            int64_t rhs_lo = 1000LL * t + gap_1000 - err_1000;
            int ok = (sqt * sqt == t) && (err_1000 < gap_1000)
                  && (lhs_hi < 1000LL * t) && (1000LL * t < rhs_lo);
            snprintf(cid, sizeof(cid), "S2_GAP_T%lld", (long long)t);
            snprintf(val, sizeof(val), "sqt=%lld,gap1000=%lld,err1000=%lld",
                     (long long)sqt, (long long)gap_1000, (long long)err_1000);
            record(&rn, cid, ok, val);
        }

        uint64_t g1 = g5_num(1ULL, 3ULL);
        uint64_t d1 = ipow_u64(3ULL, 5);
        snprintf(val, sizeof(val), "g1=%llu,d1=%llu,14g1=%llu,3d1=%llu",
                 (unsigned long long)g1, (unsigned long long)d1,
                 (unsigned long long)(14ULL * g1), (unsigned long long)(3ULL * d1));
        record(&rn, "S2_AMP_STAGE1", g1 == 51ULL && d1 == 243ULL && 14ULL * g1 < 3ULL * d1, val);

        uint64_t g2 = g5_num(3ULL, 14ULL);
        uint64_t d2 = ipow_u64(14ULL, 5);
        snprintf(val, sizeof(val), "g2=%llu,d2=%llu,14g2=%llu",
                 (unsigned long long)g2, (unsigned long long)d2,
                 (unsigned long long)(14ULL * g2));
        record(&rn, "S2_AMP_STAGE2", g2 == 37368ULL && d2 == 537824ULL && 14ULL * g2 < d2, val);

        uint64_t g3 = g5_num(1ULL, 14ULL);
        snprintf(val, sizeof(val), "g3=%llu,100g3=%llu,d2=%llu",
                 (unsigned long long)g3, (unsigned long long)(100ULL * g3),
                 (unsigned long long)d2);
        record(&rn, "S2_AMP_STAGE3", g3 == 1756ULL && 100ULL * g3 < d2, val);

        int mono_ok = 1;
        int mono_checks = 0;
        for (uint64_t d = 1ULL; d <= 30ULL; d++) {
            for (uint64_t a = 0ULL; a < d; a++) {
                uint64_t v0 = g5_num(a, d);
                uint64_t v1 = g5_num(a + 1ULL, d);
                uint64_t r = d - a - 1ULL;
                uint64_t step = 1ULL + 5ULL * r + 10ULL * r * r + 5ULL * a
                              + 20ULL * a * r + 30ULL * a * r * r
                              + 10ULL * a * a + 30ULL * a * a * r + 30ULL * a * a * r * r;
                if (v1 != v0 + step || v1 <= v0) {
                    mono_ok = 0;
                }
                mono_checks++;
            }
        }
        snprintf(val, sizeof(val), "checks=%d", mono_checks);
        record(&rn, "S2_AMP_MONO_GRID", mono_ok && mono_checks == 465, val);

        {
            const int ns[6] = {8, 16, 32, 64, 128, 256};
            int budget_ok = 1;
            int budget_cnt = 0;
            for (int k = 0; k < 6; k++) {
                int n = ns[k];
                int bmax = n / 4;
                for (int b = 1; b <= bmax; b++) {
                    int m = n - 2 * b;
                    if (2 * m < n || m < 4 || 2 * b + m != n) {
                        budget_ok = 0;
                    }
                    budget_cnt++;
                }
            }
            snprintf(val, sizeof(val), "pairs=%d", budget_cnt);
            record(&rn, "S2_PARAM_BUDGET", budget_ok && budget_cnt == 126, val);
        }

        {
            int scale_ok = 1;
            for (int idx_g = 0; idx_g < 6; idx_g++) {
                uint64_t t = (uint64_t)gt[idx_g];
                uint64_t sqt = (uint64_t)gsq[idx_g];
                uint64_t inv_250eps = t * sqt;
                if (inv_250eps * inv_250eps != t * t * t) {
                    scale_ok = 0;
                }
            }
            record(&rn, "S2_SCALE_EXPONENT", scale_ok, "verified=6");
        }
    }

    /* SUITE 3 (12 checks): Universal discrepancy lower bound Disc_mu(DISJ_n) >= 1/(2n+1) */
    {
        const uint64_t disc_ns[10] = {1ULL, 2ULL, 3ULL, 4ULL, 5ULL, 8ULL, 10ULL, 16ULL, 25ULL, 50ULL};
        for (int k = 0; k < 10; k++) {
            uint64_t n = disc_ns[k];
            int ok = 1;
            int tight_hits = 0;
            uint64_t d = 2ULL * n + 1ULL;
            for (uint64_t a = 0ULL; a <= d; a++) {
                uint64_t bias = (2ULL * a >= d) ? (2ULL * a - d) : (d - 2ULL * a);
                uint64_t rem = d - a;
                int cond1 = (2ULL * n + 1ULL) * bias >= d;
                int cond2 = (2ULL * n + 1ULL) * rem >= n * d;
                if (!(cond1 || cond2)) {
                    ok = 0;
                }
                if ((2ULL * n + 1ULL) * bias == d && (2ULL * n + 1ULL) * rem == n * d) {
                    tight_hits++;
                }
            }
            uint64_t d2 = 100ULL;
            for (uint64_t a = 0ULL; a <= d2; a++) {
                uint64_t bias = (2ULL * a >= d2) ? (2ULL * a - d2) : (d2 - 2ULL * a);
                uint64_t rem = d2 - a;
                if (!((2ULL * n + 1ULL) * bias >= d2 || (2ULL * n + 1ULL) * rem >= n * d2)) {
                    ok = 0;
                }
            }
            snprintf(cid, sizeof(cid), "S3_DISC_N%llu", (unsigned long long)n);
            snprintf(val, sizeof(val), "n=%llu,denom=%llu,tight=%d",
                     (unsigned long long)n, (unsigned long long)d, tight_hits);
            record(&rn, cid, ok && tight_hits == 1, val);
        }

        uint64_t our_1 = 1024ULL * 16ULL;
        uint64_t prev_mult_1 = 1024ULL * 8ULL;
        uint64_t disc_bar_1 = 12ULL * 64ULL;
        snprintf(val, sizeof(val), "our=%llu,prev_sqrt=%llu,disc_cap=%llu",
                 (unsigned long long)our_1, (unsigned long long)prev_mult_1,
                 (unsigned long long)disc_bar_1);
        record(&rn, "S3_CMP_EPS64", our_1 > prev_mult_1 && our_1 > disc_bar_1, val);

        uint64_t our_2 = 4096ULL * 256ULL;
        uint64_t prev_mult_2 = 4096ULL * 64ULL;
        uint64_t disc_bar_2 = 14ULL * 4096ULL;
        snprintf(val, sizeof(val), "our=%llu,prev_sqrt=%llu,disc_cap=%llu",
                 (unsigned long long)our_2, (unsigned long long)prev_mult_2,
                 (unsigned long long)disc_bar_2);
        record(&rn, "S3_CMP_EPS4096", our_2 > prev_mult_2 && our_2 > disc_bar_2, val);
    }

    /* SUITE 4 (12 checks): SINK_m o XOR uniqueness, disjoint-EQ sum, and I_{2^{m-1}} submatrix */
    for (int m = 3; m <= 6; m++) {
        int edges = m * (m - 1) / 2;
        uint64_t total_tourn = 1ULL << edges;
        uint64_t sink_count = 0ULL;
        int ok = 1;
        for (uint64_t bits = 0ULL; bits < total_tourn; bits++) {
            int s = 0;
            for (int v = 0; v < m; v++) {
                s += is_sink_bits(bits, v, m);
            }
            if (s > 1) {
                ok = 0;
            }
            sink_count += (uint64_t)s;
        }
        uint64_t expected_sinks = (uint64_t)m * (1ULL << (edges - (m - 1)));
        snprintf(cid, sizeof(cid), "S4_SINK_TOURN_M%d", m);
        snprintf(val, sizeof(val), "m=%d,total=%llu,sinks=%llu",
                 m, (unsigned long long)total_tourn, (unsigned long long)sink_count);
        record(&rn, cid, ok && sink_count == expected_sinks, val);
    }

    for (int m = 3; m <= 4; m++) {
        int edges = m * (m - 1) / 2;
        int N = 1 << edges;
        int ok = 1;
        uint64_t ones = 0ULL;
        for (int x = 0; x < N; x++) {
            for (int y = 0; y < N; y++) {
                int z = x ^ y;
                int lhs = 0;
                int rhs = 0;
                for (int v = 0; v < m; v++) {
                    lhs += is_sink_bits((uint64_t)z, v, m);
                    if (sink_eq_key_x(x, v, m) == sink_eq_key_y(y, v, m)) {
                        rhs++;
                    }
                }
                if (lhs != rhs || lhs > 1) {
                    ok = 0;
                }
                ones += (uint64_t)lhs;
            }
        }
        uint64_t expected_ones = (uint64_t)N * (uint64_t)m * (1ULL << (edges - (m - 1)));
        snprintf(cid, sizeof(cid), "S4_SINK_EQSUM_M%d", m);
        snprintf(val, sizeof(val), "m=%d,N=%d,ones=%llu", m, N, (unsigned long long)ones);
        record(&rn, cid, ok && ones == expected_ones, val);
    }

    for (int m = 4; m <= 7; m++) {
        uint64_t cyc_mask = 0ULL;
        for (int u = 1; u < m - 1; u++) {
            cyc_mask |= (1ULL << edge_index(u, u + 1, m));
        }
        int dim = 1 << (m - 1);
        int ok = 1;
        int diag_ones = 0;
        for (int a = 0; a < dim; a++) {
            uint64_t x = (uint64_t)a | cyc_mask;
            for (int c = 0; c < dim; c++) {
                uint64_t y = (uint64_t)c;
                uint64_t z = x ^ y;
                if (neg_mode == 3 && m == 5 && a == 1 && c == 2) {
                    z = cyc_mask;
                }
                int s = 0;
                for (int v = 0; v < m; v++) {
                    s += is_sink_bits(z, v, m);
                }
                int want = (a == c) ? 1 : 0;
                if (s != want) {
                    ok = 0;
                }
                diag_ones += s;
            }
        }
        snprintf(cid, sizeof(cid), "S4_SINK_IDSUB_M%d", m);
        snprintf(val, sizeof(val), "m=%d,dim=%d,diag=%d", m, dim, diag_ones);
        record(&rn, cid, ok && diag_ones == dim, val);
    }

    for (int m = 3; m <= 4; m++) {
        int edges = m * (m - 1) / 2;
        int N = 1 << edges;
        uint64_t pw[64];
        uint64_t qw[64];
        for (int i = 0; i < N; i++) {
            pw[i] = (uint64_t)((i * 7 + 3) % 11 + 1);
            qw[i] = (uint64_t)((i * 5 + 1) % 13 + 1);
        }
        uint64_t lhs_num = 0ULL;
        uint64_t rhs_num = 0ULL;
        for (int x = 0; x < N; x++) {
            for (int y = 0; y < N; y++) {
                uint64_t w = pw[x] * qw[y];
                int z = x ^ y;
                int s = 0;
                for (int v = 0; v < m; v++) {
                    s += is_sink_bits((uint64_t)z, v, m);
                }
                lhs_num += w * (uint64_t)s;
            }
        }
        int kdim = 1 << (m - 1);
        for (int v = 0; v < m; v++) {
            uint64_t bx[8];
            uint64_t by[8];
            for (int k = 0; k < kdim; k++) {
                bx[k] = 0ULL;
                by[k] = 0ULL;
            }
            for (int x = 0; x < N; x++) {
                bx[sink_eq_key_x(x, v, m)] += pw[x];
            }
            for (int y = 0; y < N; y++) {
                by[sink_eq_key_y(y, v, m)] += qw[y];
            }
            for (int k = 0; k < kdim; k++) {
                rhs_num += bx[k] * by[k];
            }
        }
        snprintf(cid, sizeof(cid), "S4_SINK_LINEXP_M%d", m);
        snprintf(val, sizeof(val), "m=%d,num=%llu", m, (unsigned long long)lhs_num);
        record(&rn, cid, lhs_num == rhs_num && lhs_num > 0ULL, val);
    }

    /* SUITE 5 (12 checks): Exact integer Holder (5/3, 5/2) optimality & scaling checks */
    {
        const int64_t ht[6][4] = {
            {1LL, 2LL, 3LL, 1LL},
            {2LL, 1LL, 1LL, 3LL},
            {3LL, 2LL, 2LL, 3LL},
            {2LL, 3LL, 2LL, 3LL},
            {1LL, 3LL, 2LL, 1LL},
            {3LL, 1LL, 1LL, 2LL}
        };
        for (int idx_h = 0; idx_h < 6; idx_h++) {
            int64_t x1 = ht[idx_h][0];
            int64_t x2 = ht[idx_h][1];
            int64_t y1 = ht[idx_h][2];
            int64_t y2 = ht[idx_h][3];
            int64_t mix = ipow_i64(x1, 3) * ipow_i64(y1, 2) + ipow_i64(x2, 3) * ipow_i64(y2, 2);
            int64_t sx = ipow_i64(x1, 5) + ipow_i64(x2, 5);
            int64_t sy = ipow_i64(y1, 5) + ipow_i64(y2, 5);
            int64_t lhs = ipow_i64(mix, 5);
            int64_t rhs = ipow_i64(sx, 3) * ipow_i64(sy, 2);
            int64_t diff = rhs - lhs;
            int64_t det = x1 * y2 - x2 * y1;
            int64_t fac = det * det * holder_q2(x1, x2, y1, y2);
            int eq_ok = (x1 * y2 == x2 * y1) ? (diff == 0LL) : (diff > 0LL);
            snprintf(cid, sizeof(cid), "S5_HOLDER2_T%d", idx_h + 1);
            snprintf(val, sizeof(val), "diff=%lld", (long long)diff);
            record(&rn, cid, diff == fac && diff >= 0LL && eq_ok, val);
        }

        const int mlens[4] = {3, 4, 5, 6};
        const uint64_t mxs[4][6] = {
            {1ULL, 2ULL, 1ULL, 0ULL, 0ULL, 0ULL},
            {1ULL, 2ULL, 2ULL, 1ULL, 0ULL, 0ULL},
            {1ULL, 1ULL, 2ULL, 1ULL, 2ULL, 0ULL},
            {1ULL, 2ULL, 1ULL, 2ULL, 1ULL, 2ULL}
        };
        const uint64_t mys[4][6] = {
            {2ULL, 1ULL, 3ULL, 0ULL, 0ULL, 0ULL},
            {3ULL, 1ULL, 2ULL, 2ULL, 0ULL, 0ULL},
            {2ULL, 3ULL, 1ULL, 2ULL, 1ULL, 0ULL},
            {1ULL, 2ULL, 1ULL, 2ULL, 1ULL, 2ULL}
        };
        for (int idx_m = 0; idx_m < 4; idx_m++) {
            int M = mlens[idx_m];
            uint64_t s_mix = 0ULL;
            uint64_t s_x = 0ULL;
            uint64_t s_y = 0ULL;
            for (int i = 0; i < M; i++) {
                uint64_t xi = mxs[idx_m][i];
                uint64_t yi = mys[idx_m][i];
                s_mix += ipow_u64(xi, 3) * ipow_u64(yi, 2);
                s_x += ipow_u64(xi, 5);
                s_y += ipow_u64(yi, 5);
            }
            uint64_t lhs = ipow_u64(s_mix, 5);
            uint64_t rhs = ipow_u64(s_x, 3) * ipow_u64(s_y, 2);
            int ok = (idx_m == 3) ? (lhs == rhs) : (lhs < rhs);
            snprintf(cid, sizeof(cid), "S5_HOLDERM_M%d", M);
            snprintf(val, sizeof(val), "M=%d,lhs=%llu,rhs=%llu",
                     M, (unsigned long long)lhs, (unsigned long long)rhs);
            record(&rn, cid, ok, val);
        }

        {
            uint64_t m5 = ipow_u64(16ULL, 5);
            uint64_t n3e = ipow_u64(120ULL, 3) * 64ULL;
            snprintf(val, sizeof(val), "m5=%llu,n3_einv=%llu",
                     (unsigned long long)m5, (unsigned long long)n3e);
            record(&rn, "S5_SINK_SCALE_M16", m5 < n3e, val);
        }
        {
            uint64_t m5 = ipow_u64(32ULL, 5);
            uint64_t n3e = ipow_u64(496ULL, 3) * 1024ULL;
            snprintf(val, sizeof(val), "m5=%llu,n3_einv=%llu",
                     (unsigned long long)m5, (unsigned long long)n3e);
            record(&rn, "S5_SINK_SCALE_M32", m5 < n3e, val);
        }
    }

    printf("SUMMARY|PASSED=%d|FAILED=%d|TOTAL=%d|FNV1A_64=%016llx\n",
           rn.passed, rn.failed, rn.passed + rn.failed, (unsigned long long)rn.digest);
    return (rn.failed == 0 && rn.passed == 60) ? 0 : 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    return run_suite(neg_mode);
}
