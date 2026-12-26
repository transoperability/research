/*
 * Binary-form hsop thresholds: integer-only ISO C99 verifier
 * Target: Bing Han (University of Michigan), arXiv:2612.40990v1 (24 Dec 2026),
 *         "Parameter degrees for binary forms and the minimal lists for octavics".
 *
 * Strict integer-only ISO C99 (zero math.h, zero floating-point types),
 * byte-identical output and shared FNV-1a 64-bit digest with the companion
 * Python verifier.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static void fail(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static uint64_t fnv_mix(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (v & 255ULL);
        h *= FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static int64_t gcd64(int64_t a, int64_t b) {
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

/* Exact rational arithmetic via fixed-precision big-uint? No: sum_{i=k+1}^{3k} 1/i for k<=60
   can have lcm up to ~10^75! Use simple base-10^9 big-int for exact zero-float rational sums! */
typedef struct {
    int len;
    uint32_t d[32]; /* base 10^9, up to 288 decimal digits */
} BigU;

static void bu_from_u64(BigU *a, uint64_t v) {
    memset(a, 0, sizeof(*a));
    if (v == 0) { a->len = 0; return; }
    while (v > 0) {
        a->d[a->len++] = (uint32_t)(v % 1000000000ULL);
        v /= 1000000000ULL;
    }
}

static int bu_cmp(const BigU *a, const BigU *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static void bu_mul_u32(BigU *a, uint32_t m) {
    uint64_t carry = 0;
    int i;
    if (m == 0 || a->len == 0) { a->len = 0; return; }
    for (i = 0; i < a->len; i++) {
        uint64_t cur = (uint64_t)a->d[i] * m + carry;
        a->d[i] = (uint32_t)(cur % 1000000000ULL);
        carry = cur / 1000000000ULL;
    }
    while (carry > 0) {
        if (a->len >= 32) fail("BigU overflow");
        a->d[a->len++] = (uint32_t)(carry % 1000000000ULL);
        carry /= 1000000000ULL;
    }
}

static void bu_add(BigU *a, const BigU *b) {
    int maxl = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    int i;
    for (i = 0; i < maxl || carry > 0; i++) {
        uint64_t cur = carry + ((i < a->len) ? a->d[i] : 0) + ((i < b->len) ? b->d[i] : 0);
        if (i >= 32) fail("BigU add overflow");
        a->d[i] = (uint32_t)(cur % 1000000000ULL);
        carry = cur / 1000000000ULL;
        if (i + 1 > a->len) a->len = i + 1;
    }
}

static uint32_t bu_div_u32(BigU *a, uint32_t m) {
    uint64_t rem = 0;
    int i;
    for (i = a->len - 1; i >= 0; i--) {
        uint64_t cur = rem * 1000000000ULL + a->d[i];
        a->d[i] = (uint32_t)(cur / m);
        rem = cur % m;
    }
    while (a->len > 0 && a->d[a->len - 1] == 0) a->len--;
    return (uint32_t)rem;
}

static void c_weight(int i, uint32_t *num, uint32_t *den) {
    if (i == 1) { *num = 1; *den = 1; }
    else if (i == 2) { *num = 2; *den = 3; }
    else if (i == 3) { *num = 1; *den = 3; }
    else if (i == 4) { *num = 3; *den = 10; }
    else { *num = 1; *den = (uint32_t)i; }
}

/* Check sum_{i=lo}^{hi} w_i >= 1 (if use_shifted) or < 1 (if !use_shifted) using exact BigU common denominator! */
static int check_harmonic_range(int lo, int hi, int use_shifted) {
    BigU D, S;
    int i;
    bu_from_u64(&D, 1);
    for (i = lo; i <= hi; i++) {
        uint32_t num, den;
        BigU tmp;
        uint32_t rem, g;
        if (use_shifted) c_weight(i, &num, &den); else { num = 1; den = (uint32_t)i; }
        tmp = D;
        rem = bu_div_u32(&tmp, den);
        g = (uint32_t)gcd64((int64_t)den, (int64_t)rem);
        bu_mul_u32(&D, den / g);
    }
    bu_from_u64(&S, 0);
    for (i = lo; i <= hi; i++) {
        uint32_t num, den;
        BigU term;
        if (use_shifted) c_weight(i, &num, &den); else { num = 1; den = (uint32_t)i; }
        term = D;
        if (bu_div_u32(&term, den) != 0) fail("exact div mismatch");
        bu_mul_u32(&term, num);
        bu_add(&S, &term);
    }
    return bu_cmp(&S, &D); /* >=0 means >=1, <0 means <1 */
}

static int is_gap_3(int64_t p, int64_t d) {
    if (d <= 0) return 0;
    return d > (d / p) * (p + 2);
}

static int64_t max_gap_mult_3(int64_t p, int64_t t) {
    int64_t F = (p / 2) * p - 1;
    int64_t d = (F / t) * t;
    while (d > 0) {
        if (is_gap_3(p, d)) return d;
        d -= t;
    }
    return 0;
}

static int min_steps_cover_zt(int p, int t) {
    uint8_t seen[128], nxt[128];
    int cnt = 1, steps = 0, x, k;
    memset(seen, 0, (size_t)t);
    seen[0] = 1;
    while (cnt < t) {
        memcpy(nxt, seen, (size_t)t);
        for (x = 0; x < t; x++) {
            if (seen[x]) {
                for (k = 0; k < 3; k++) {
                    int y = (x + p + k) % t;
                    if (!nxt[y]) { nxt[y] = 1; cnt++; }
                }
            }
        }
        memcpy(seen, nxt, (size_t)t);
        steps++;
    }
    return steps;
}

int main(int argc, char **argv) {
    int neg = 0;
    uint64_t digest = FNV_OFFSET;
    int64_t acc_bud = 0;
    int m, k, j, n, r, a, p, t, h, i;
    int64_t max_need_n[85];
    int expansion_pairs = 0, odd_verified = 0, mod4_verified = 0;
    char small_lines[8][128];

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
        if (neg < 1 || neg > 4) fail("unknown --negative mode");
    } else if (argc != 1) {
        fail("usage: verifier [--negative 1|2|3|4]");
    }

    /* Section 1: Theorem 1 */
    for (m = 1; m <= 200; m++) {
        uint32_t num, den;
        c_weight(m, &num, &den);
        if ((15LL * m * (int64_t)num) % (int64_t)den != 0) fail("budget not integral");
        acc_bud += (15LL * m * (int64_t)num) / (int64_t)den;
        if (acc_bud > 15LL * m + 8 || acc_bud >= 15LL * (m + 1)) fail("budget bound failed");
    }
    digest = fnv_mix(digest, (uint64_t)acc_bud);

    for (k = 1; k <= 60; k++) {
        int cmp = check_harmonic_range(k + 1, 3 * k, 1);
        if (neg == 1 && k == 2) cmp = -1;
        if (cmp < 0) fail("harmonic 1/3 density failed");
        digest = fnv_mix(digest, (uint64_t)k);
        digest = fnv_mix(digest, 1ULL);
    }

    for (j = 3; j <= 40; j++) {
        int lo = (j - 1) / 2 + 1;
        if (check_harmonic_range(lo, j - 1, 0) >= 0) fail("2-sum barrier failed");
        digest = fnv_mix(digest, (uint64_t)j);
    }

    /* Section 2: Theorem 2 */
    for (n = 3; n <= 80; n++) {
        int64_t best = 0, bound_3n3, bound_tight;
        for (r = 3; r <= n; r++) {
            int64_t mm = r - 2;
            int64_t N = (int64_t)r * (r - 1) - 1;
            int64_t r4 = (r >= 4) ? (r - 4) : 0;
            int64_t tau = (2 * n - r) * (r - 1) + 6 * mm * N + 2 * (r - 1) * (r - 3) + 4 * (r - 3) * r4;
            int64_t d1 = (n - 1) + (3 * mm - 2) * N + mm * (r - 3) + (r - 3) * r4;
            int64_t d2 = (n - 1) + mm * N + (r - 3) + (r - 3) * r4;
            int64_t d3 = (n - 1) + 3 * N + 2 * (r - 3) + (r - 3) * r4;
            int64_t need = d1;
            int max_a = (n - 1) / 2;
            if (d2 > need) need = d2;
            if (d3 > need) need = d3;
            if (n - r + 1 < max_a) max_a = n - r + 1;
            for (a = 1; a <= max_a; a++) {
                int64_t c3 = (tau + (n - 2 * a) - 1) / (n - 2 * a);
                if (c3 > need) need = c3;
            }
            if (need > best) best = need;
        }
        bound_3n3 = 3LL * n * n * n;
        bound_tight = 3LL * n * (n - 1) * (n - 2);
        if (neg == 2 && n == 10) bound_tight = 2LL * n * (n - 1) * (n - 2);
        if (best > bound_3n3) fail("3*n^3 bound failed");
        if (n >= 5 && best > bound_tight) fail("3*n*(n-1)*(n-2) bound failed");
        max_need_n[n] = best;
        digest = fnv_mix(digest, (uint64_t)n);
        digest = fnv_mix(digest, (uint64_t)best);
    }

    /* Section 3: Theorem 3 */
    for (p = 4; p <= 90; p++) {
        int s = (2 * (p + 1)) / 3;
        for (t = (p + 2) / 2 + 1; t <= s; t++) {
            int st = min_steps_cover_zt(p, t);
            int lim = (t + 1) / 3;
            if (st > lim) fail("3-step run expansion failed");
            expansion_pairs++;
            digest = fnv_mix(digest, (uint64_t)st);
        }
    }

    for (h = 5; h <= 150; h++) {
        int64_t pp = h - 1;
        int64_t s = (2 * h) / 3;
        int64_t F = (pp / 2) * pp - 1;
        int64_t d_chk, mn, c1, c2b, c2c, B_odd;
        if (!is_gap_3(pp, F)) fail("F not gap");
        for (d_chk = F + 1; d_chk <= F + pp + 2; d_chk++) {
            if (is_gap_3(pp, d_chk)) fail("gap above F");
        }
        if ((pp & 1) == 1) {
            int64_t t_mid = (pp + 1) / 2;
            if (F % t_mid != 0) fail("F not div by (p+1)/2");
        }
        mn = F;
        for (t = 2; t <= s; t++) {
            int64_t gm = max_gap_mult_3(pp, t);
            if (gm < mn) mn = gm;
        }
        c1 = ((pp - 2) / 4) * (pp + 2) + 1;
        c2b = F - ((pp + 2) / 4) * (pp + 2);
        c2c = F - ((s + 1) / 3) * (pp + 2);
        B_odd = c1;
        if (c2b < B_odd) B_odd = c2b;
        if (c2c < B_odd) B_odd = c2c;
        if (neg == 3 && h == 7) B_odd = c1;
        if (B_odd > mn) fail("B_odd exceeds mn");
        odd_verified++;
        digest = fnv_mix(digest, (uint64_t)h);
        digest = fnv_mix(digest, (uint64_t)mn);
        digest = fnv_mix(digest, (uint64_t)B_odd);
        if ((h & 1) == 0 && h >= 6) {
            int64_t ca = ((pp - 1 - pp / 3) / 2) * (pp + 2) + 1;
            int64_t cb = F - (((pp + 2) / 3) / 2) * (pp + 2);
            int64_t B_1m4 = ca;
            if (cb < B_1m4) B_1m4 = cb;
            if (c2c < B_1m4) B_1m4 = c2c;
            if (B_1m4 > mn) fail("B_1m4 exceeds mn");
            mod4_verified++;
            digest = fnv_mix(digest, (uint64_t)B_1m4);
        }
    }

    /* Section 4: Theorem 4 */
    for (h = 5; h <= 12; h++) {
        int nn = 2 * h + 1;
        int64_t pp = h - 1;
        int64_t s = (2 * h) / 3;
        int64_t F = (pp / 2) * pp - 1;
        int64_t L = 1;
        int64_t lst[64];
        int len = 0, gap_cnt = 0;
        int64_t mn_val, han_val;
        for (t = 2; t <= 2 * h; t++) L = (L * t) / gcd64(L, t);
        L *= 2;
        lst[len++] = L;
        lst[len++] = L;
        for (t = 2; t <= s; t++) {
            int64_t g = max_gap_mult_3(pp, t);
            lst[len++] = 2 * g;
            lst[len++] = 2 * g;
            lst[len++] = 2 * g;
        }
        while (len < 2 * h - 1) lst[len++] = 2 * F;
        if (neg == 4 && nn == 13) lst[2] = 20;
        if (len != 2 * h - 1) fail("witness length mismatch");
        for (t = 1; t <= 2 * h; t++) {
            int cnt = 0;
            int req = (t > 1) ? ((2 * h) / t) : (2 * h - 1);
            for (i = 0; i < len; i++) if (lst[i] % (2 * t) == 0) cnt++;
            if (cnt < req) fail("witness divisibility failed");
        }
        mn_val = lst[0];
        for (i = 0; i < len; i++) {
            if (lst[i] < mn_val) mn_val = lst[i];
            if ((lst[i] & 1) == 0 && is_gap_3(pp, lst[i] / 2)) gap_cnt++;
        }
        if (gap_cnt != 2 * h - 3) fail("witness gap count mismatch");
        han_val = 2 * (((h - 2 - s) / 2) * (h + 1) + 1);
        snprintf(small_lines[h - 5], sizeof(small_lines[h - 5]),
                 "T4_WITNESS n=%d h=%d new_gt=%lld han_gt=%lld status=PASS",
                 nn, h, (long long)mn_val, (long long)han_val);
        digest = fnv_mix(digest, (uint64_t)nn);
        digest = fnv_mix(digest, (uint64_t)mn_val);
    }

    printf("HAN BINARY-FORM HSOP THRESHOLD VERIFIER\n");
    printf("T1_WEIGHTED_3SUM budget_m200=%lld k_verified=60 barrier_j=3..40 status=PASS\n", (long long)acc_bud);
    printf("T2_CUBIC_CUTOFF n_range=3..80 need_n3=%lld need_n5=%lld need_n8=%lld need_n80=%lld status=PASS\n",
           (long long)max_need_n[3], (long long)max_need_n[5], (long long)max_need_n[8], (long long)max_need_n[80]);
    printf("T3_ODD_LOWER expansion_pairs=%d odd_h_verified=%d mod4_h_verified=%d status=PASS\n",
           expansion_pairs, odd_verified, mod4_verified);
    for (i = 0; i < 8; i++) printf("%s\n", small_lines[i]);
    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);
    printf("STATUS=ALL_PASS\n");
    return 0;
}
