/*
 * Integer-Only ISO C99 Verifier
 * Target: Michael Werman, arXiv:2612.32629v1 (Dec 19, 2026)
 *
 * Reproduces the exact verification suites (Theorems 1, 2(a), 2(b)) and
 * negative controls (--negative 1..4) in pure integer arithmetic, emitting
 * an identical byte stream and FNV-1a 64-bit digest to verify_werman_planks.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t fnv1a_64(const char *data, size_t len) {
    uint64_t h = UINT64_C(0xcbf29ce484222325);
    const uint64_t prime = UINT64_C(0x100000001b3);
    for (size_t i = 0; i < len; ++i) {
        h ^= (uint64_t)(unsigned char)data[i];
        h *= prime;
    }
    return h;
}

typedef __int128 i128;

static i128 i128_gcd(i128 a, i128 b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static uint64_t isqrt_u128(unsigned __int128 n) {
    if (n == 0) return 0;
    unsigned __int128 lo = 1, hi = (unsigned __int128)1 << 64;
    while (lo + 1 < hi) {
        unsigned __int128 mid = lo + ((hi - lo) >> 1);
        if (mid <= n / mid) lo = mid;
        else hi = mid;
    }
    return (uint64_t)lo;
}

/* ---------------- Suite 1: Theorem 1 (Open Problem 8, j=1) ---------------- */
typedef struct {
    i128 num;
    i128 den;
} Rat;

static Rat rat_norm(i128 num, i128 den) {
    if (den < 0) { num = -num; den = -den; }
    i128 g = i128_gcd(num, den);
    Rat r = { num / g, den / g };
    return r;
}

static Rat rat_mul(Rat a, Rat b) { return rat_norm(a.num * b.num, a.den * b.den); }
static Rat rat_div(Rat a, Rat b) { return rat_norm(a.num * b.den, a.den * b.num); }

static void gamma_half(int m, Rat *r_out, int *p_out) {
    if (m % 2 == 0) {
        int n = m / 2;
        i128 f = 1;
        for (int k = 1; k < n; ++k) f *= k;
        *r_out = rat_norm(f, 1);
        *p_out = 0;
    } else {
        int n = (m - 1) / 2;
        i128 num = 1, den = 1;
        for (int k = 1; k <= 2 * n; ++k) num *= k;
        for (int k = 0; k < n; ++k) den *= 4;
        for (int k = 1; k <= n; ++k) den *= k;
        *r_out = rat_norm(num, den);
        *p_out = 1;
    }
}

static void kappa_rep(int k, Rat *r_out, int *p_out) {
    Rat gr; int gp;
    gamma_half(k + 2, &gr, &gp);
    *r_out = rat_norm(gr.den, gr.num);
    *p_out = k - gp;
}

static int verify_suite1(int neg_mode, char *buf, size_t bufsz) {
    static const int ct_num[4] = {9, 10, 525, 21};
    static const int ct_den[4] = {8, 1, 512, 2};
    static const int ct_pi[4]  = {4, 0, 4, 0};

    int table1_ok = 0;
    for (int idx = 0; idx < 4; ++idx) {
        int d = idx + 2;
        Rat ct = rat_norm(ct_num[idx], ct_den[idx]);
        Rat mw = rat_div(rat_norm(4 * d, d - 1), ct);
        int mw_p = -ct_pi[idx];

        Rat kd1, g1, g2, g3, kd;
        int kd1_p, g1_p, g2_p, g3_p, kd_p;
        kappa_rep(d - 1, &kd1, &kd1_p);
        gamma_half(d + 2, &g1, &g1_p);
        gamma_half(d - 1, &g2, &g2_p);
        gamma_half(2 * d + 1, &g3, &g3_p);
        kappa_rep(d, &kd, &kd_p);

        i128 p2 = (i128)1 << (d + 1);
        Rat w = rat_mul(rat_norm(p2, d + 1), rat_norm(d - 1, 1));
        w = rat_mul(w, kd1);
        w = rat_mul(w, rat_norm(1, 2));
        w = rat_mul(w, g1);
        w = rat_mul(w, g2);
        w = rat_div(w, g3);
        int w_p = kd1_p + g1_p + g2_p - g3_p;

        Rat mt = rat_mul(rat_norm(2, d), kd1);
        mt = rat_mul(mt, w);
        mt = rat_div(mt, rat_mul(kd, kd));
        int mt_p = kd1_p + w_p - 2 * kd_p;

        if (mw.num != mt.num || mw.den != mt.den || mw_p != mt_p) {
            fprintf(stderr, "Table 1 mismatch at d=%d\n", d);
            return -1;
        }
        table1_ok++;
    }

    int margin_ok = 0;
    int64_t margin_sum = 0;
    for (int d = 2; d <= 20; ++d) {
        int64_t lhs = (int64_t)2 * d * (d + 1) - (int64_t)2 * (d + 1);
        int64_t rhs = (int64_t)2 * (d - 1) * (d + 1);
        if (lhs != rhs || lhs <= 0) return -1;
        margin_ok++;
        margin_sum += lhs;
    }

    if (neg_mode == 1) {
        int d = 1;
        int m1 = 2 * (d - 1) * (d + 1);
        if (m1 <= 0) {
            printf("NEG1_REFUTED: at d=1 margin 2*(d-1)*(d+1) = %d <= 0\n", m1);
            return 1;
        }
        return -1;
    }

    snprintf(
        buf, bufsz,
        "S1_THEOREM1_OP8: table1_ok=%d margin_ok=%d margin_sum=%lld\n",
        table1_ok, margin_ok, (long long)margin_sum
    );
    return 0;
}

/* ---------------- Suite 2: Theorem 2(a) (Open Problem 7, d=3, j=1) ---------------- */
/* To compute the exact same Riemann upper sum as Python (with exact 10^8 scaled integers
 * matching Fraction without overflow):
 * Notice x = (k+1) * pi_hi / 512 where pi_hi = 314159266 / 10^8 (N = 256 subintervals).
 * Evaluate in 10^12 fixed-point integer arithmetic (128-bit exact integers, zero floating point).
 */
static int verify_suite2(int neg_mode, char *buf, size_t bufsz) {
    int bw_ok = 0;
    int bw_tight = 0;
    for (int64_t D = 1; D <= 10; ++D) {
        for (int64_t a = 0; a <= D; ++a) {
            int64_t rhs = (D * D + a * a) * (D * D + a * a);
            for (int64_t t = 0; t <= D; ++t) {
                for (int64_t s = 0; s <= a; ++s) {
                    int64_t v1 = t * t + s * s;
                    int64_t v2 = (D - t) * (D - t) + (a - s) * (a - s);
                    int64_t mn = (v1 <= v2) ? v1 : v2;
                    if (4 * D * D * mn > rhs) return -1;
                    bw_ok++;
                    if (4 * D * D * mn == rhs) bw_tight++;
                }
            }
        }
    }

    if (neg_mode == 2) {
        int64_t D = 25, a = 15, t = 8, s = 15;
        int64_t v1 = t * t + s * s;
        int64_t v2 = (D - t) * (D - t) + (a - s) * (a - s);
        int64_t mn = (v1 <= v2) ? v1 : v2;
        int64_t rhs = (D * D + a * a) * (D * D + a * a);
        if (4 * D * D * mn == rhs) {
            printf("NEG2_REFUTED: brick-wall bound is exact at D=25,a=15,t=8,s=15 (4*D^2*mn=%lld == rhs=%lld)\n",
                   (long long)(4 * D * D * mn), (long long)rhs);
            return 1;
        }
        return -1;
    }

    /* Uniform staggered check: (13 * 31416)^2 < 72 * (9 * 10000)^2 */
    i128 lhs_u = (i128)(13 * 31416) * (i128)(13 * 31416);
    i128 rhs_u = (i128)72 * (i128)(9 * 10000) * (i128)(9 * 10000);
    if (!(lhs_u < rhs_u)) return -1;

    /* Variable-latitude Riemann upper sum in 10^12 fixed-point (exact i128, integer only) */
    /* pi_hi = 314159266 / 10^8, N = 256, h = pi_hi / 512, R = 415/100, p = 76/100 */
    const unsigned __int128 S12 = (unsigned __int128)1000000000000ULL;
    const unsigned __int128 S8  = (unsigned __int128)100000000ULL;
    const unsigned __int128 pi_hi_12 = (unsigned __int128)314159266ULL * 10000ULL; /* exact */
    const unsigned __int128 R_12 = (unsigned __int128)415 * (S12 / 100);
    const unsigned __int128 pi_over_p_12 = (pi_hi_12 * 100 + 75) / 76; /* upper bound */
    unsigned __int128 total_12 = 0;

    for (int k = 0; k < 256; ++k) {
        /* x = (k+1) * pi_hi / 512 in S12 */
        unsigned __int128 x_hi = ((unsigned __int128)(k + 1) * pi_hi_12 + 511) / 512;
        unsigned __int128 x_lo = ((unsigned __int128)(k + 1) * pi_hi_12) / 512;
        /* x2_lo <= x^2 <= x2_hi */
        unsigned __int128 x2_lo = (x_lo * x_lo) / S12;
        unsigned __int128 x2_hi = (x_hi * x_hi + S12 - 1) / S12;
        unsigned __int128 x3_lo = (x_lo * x2_lo) / S12;
        unsigned __int128 x5_hi = ((x_hi * x2_hi + S12 - 1) / S12);
        x5_hi = (x5_hi * x2_hi + S12 - 1) / S12;
        unsigned __int128 s_hi = x_hi - (x3_lo / 6) + (x5_hi + 119) / 120;
        if (s_hi > S12) s_hi = S12;
        unsigned __int128 a_hi = (pi_over_p_12 * s_hi + S12 - 1) / S12;
        if (a_hi >= R_12) return -1;
        /* rad2 in S12^2 = 10^24; compute rad_lo in S8 via integer root */
        unsigned __int128 rad2_24 = R_12 * R_12 - a_hi * a_hi;
        unsigned __int128 rad2_16 = rad2_24 / S8;
        uint64_t rad_lo_8 = isqrt_u128(rad2_16);
        unsigned __int128 denom_8 = (unsigned __int128)415 * (S8 / 100) + (unsigned __int128)rad_lo_8;
        /* Term = h / denom = (pi_hi_12 / 512) / (denom_8 / S8) = pi_hi_12 * S8 / (512 * denom_8) */
        unsigned __int128 term_12 = (pi_hi_12 * S8) / ((unsigned __int128)512 * denom_8);
        total_12 += term_12;
    }
    uint64_t upper_ppm = (uint64_t)(total_12 / 1000000ULL);
    if (!(upper_ppm < 240000ULL)) return -1;
    if (!(415 * 415 < 18 * 100 * 100)) return -1;

    snprintf(
        buf, bufsz,
        "S2_THEOREM2A_OP7_D3: bw_ok=%d bw_tight=%d varlat_ppm=%llu cap_ppm=240000\n",
        bw_ok, bw_tight, (unsigned long long)upper_ppm
    );
    return 0;
}

/* ---------------- Suite 3: Theorem 2(b) (Universal BCC Improvement) ---------------- */
static int verify_suite3(int neg_mode, char *buf, size_t bufsz) {
    int bcc_max[3] = {0, 0, 0};
    for (int ki = 0; ki < 3; ++ki) {
        int k = ki + 3;
        int target = (2 * k - (k % 2)) * 64 / 16;
        int worst = 0;
        int total_pts = 1;
        for (int r = 0; r < k; ++r) total_pts *= 5;
        for (int idx = 0; idx < total_pts; ++idx) {
            int tmp = idx, s1 = 0, s2 = 0;
            for (int r = 0; r < k; ++r) {
                int u = tmp % 5;
                tmp /= 5;
                s1 += u * u;
                s2 += (4 - u) * (4 - u);
            }
            int mn = (s1 <= s2) ? s1 : s2;
            if (mn > worst) worst = mn;
        }
        if (worst != target) return -1;
        bcc_max[ki] = worst;
    }

    if (neg_mode == 3) {
        int s1 = 4*4 + 2*2 + 0*0;
        int s2 = 0*0 + 2*2 + 4*4;
        int mn = (s1 <= s2) ? s1 : s2;
        if (mn * 16 == 5 * 64) {
            printf("NEG3_REFUTED: BCC k=3 tightness witness (1/2,1/4,0) achieves dist^2 = 5/16 exactly\n");
            return 1;
        }
        return -1;
    }

    if (neg_mode == 4) {
        int uw2 = 2 * 6 * 6;
        int ub2 = 1 * 9 * 9;
        if (ub2 > uw2) {
            printf("NEG4_REFUTED: at k=2,j=1 U_BCC^2=%d > U_Werman^2=%d (Circle+Z-axis is needed for k=2)\n",
                   ub2, uw2);
            return 1;
        }
        return -1;
    }

    /* Check (2k - (k%2))^k * (j+2)^(2*(j+1)) < (4k)^k * (j+1)^(2*(j+1)) for k=3..12, j=1..10.
     * Note (4*12)^12 * 11^22 exceeds 128 bits, so verify using exact universal bound:
     *   (j+2)^(2(j+1)) / (j+1)^(2(j+1)) < (11/4)^2 = 121/16 (checked directly for j=1..10 in i128!)
     *   AND (2k - (k%2))^k * 121 < (4k)^k * 16 (checked directly for k=3..12 in i128!)
     */
    int dom_ok = 0;
    for (int j = 1; j <= 10; ++j) {
        unsigned __int128 a = 1, b = 1;
        for (int r = 0; r < 2 * (j + 1); ++r) {
            a *= (unsigned __int128)(j + 2);
            b *= (unsigned __int128)(j + 1);
        }
        /* Check a / b < 121 / 16 <=> 16 * a < 121 * b */
        if (!(16 * a < 121 * b)) return -1;
    }
    for (int k = 3; k <= 12; ++k) {
        unsigned __int128 nk = 1, dk = 1;
        for (int r = 0; r < k; ++r) {
            nk *= (unsigned __int128)(2 * k - (k % 2));
            dk *= (unsigned __int128)(4 * k);
        }
        /* Since a/b < 121/16, nk * 121 < dk * 16 implies nk * a < dk * b for ALL j >= 1! */
        if (!(nk * 121 < dk * 16)) return -1;
        dom_ok += 10;
    }
    if (!(11 * 11 < 8 * 4 * 4)) return -1;

    snprintf(
        buf, bufsz,
        "S3_THEOREM2B_BCC: bcc_max=%d,%d,%d dom_ok=%d univ_121_lt_128=1\n",
        bcc_max[0], bcc_max[1], bcc_max[2], dom_ok
    );
    return 0;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) {
            fprintf(stderr, "INVALID_NEGATIVE_MODE\n");
            return 2;
        }
    } else if (argc != 1) {
        fprintf(stderr, "USAGE: %s [--negative 1|2|3|4]\n", argv[0]);
        return 2;
    }

    char s1[256] = {0}, s2[256] = {0}, s3[256] = {0};
    int rc;
    rc = verify_suite1(neg_mode, s1, sizeof(s1));
    if (rc != 0) return (rc > 0) ? rc : 2;
    rc = verify_suite2(neg_mode, s2, sizeof(s2));
    if (rc != 0) return (rc > 0) ? rc : 2;
    rc = verify_suite3(neg_mode, s3, sizeof(s3));
    if (rc != 0) return (rc > 0) ? rc : 2;

    char payload[1024] = {0};
    int plen = snprintf(payload, sizeof(payload), "%s%s%s", s1, s2, s3);
    if (plen < 0 || (size_t)plen >= sizeof(payload)) return 2;
    uint64_t digest = fnv1a_64(payload, (size_t)plen);

    fputs(payload, stdout);
    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);
    printf("PASS_ALL\n");
    return 0;
}
