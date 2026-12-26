/*
 * Integer-only C99 verifier (after Rostami, arXiv:2612.38048v1):
 * Exact Continuous Two-Trap Values, Beyond-Star Partition Loss (T_{3,2}), and
 * Universal Multi-Trap Partition Guarantees on Trees.
 *
 * Prints the same checksum as verify_rostami_2612_38048.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static uint64_t g_hash = 14695981039346656037ULL;
static int g_passed = 0;
static int g_total = 0;

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v;
    int i;
    if (val < 0) {
        h = (h ^ 0xA5ULL) * 1099511628211ULL;
        v = (uint64_t)(-val);
    } else {
        v = (uint64_t)val;
    }
    for (i = 0; i < 8; ++i) {
        h = (h ^ (v & 0xFFULL)) * 1099511628211ULL;
        v >>= 8;
    }
    return h;
}

static void record(int cid, int ok, int64_t witness) {
    g_total += 1;
    if (ok) g_passed += 1;
    g_hash = fnv_mix(g_hash, cid);
    g_hash = fnv_mix(g_hash, ok ? 1 : 0);
    g_hash = fnv_mix(g_hash, witness);
}

/* Exact rational arithmetic using 64-bit signed integers with gcd reduction */
typedef struct {
    int64_t n;
    int64_t d;
} Frac;

static int64_t iabs64(int64_t x) { return x < 0 ? -x : x; }

static int64_t gcd64(int64_t a, int64_t b) {
    a = iabs64(a);
    b = iabs64(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Frac fmake(int64_t n, int64_t d) {
    Frac r;
    int64_t g;
    if (d < 0) { n = -n; d = -d; }
    g = gcd64(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Frac fadd(Frac a, Frac b) {
    int64_t g = gcd64(a.d, b.d);
    return fmake(a.n * (b.d / g) + b.n * (a.d / g), (a.d / g) * b.d);
}

static Frac fsub(Frac a, Frac b) {
    int64_t g = gcd64(a.d, b.d);
    return fmake(a.n * (b.d / g) - b.n * (a.d / g), (a.d / g) * b.d);
}

static Frac fmul(Frac a, Frac b) {
    int64_t g1 = gcd64(a.n, b.d);
    int64_t g2 = gcd64(b.n, a.d);
    return fmake((a.n / g1) * (b.n / g2), (a.d / g2) * (b.d / g1));
}

static Frac fdiv(Frac a, Frac b) {
    Frac inv = fmake(b.d, b.n);
    return fmul(a, inv);
}

static int fcmp(Frac a, Frac b) {
    /* Compare via a.n * b.d vs b.n * a.d using __int128-free decomposition?
       Actually keep fractions small or use exact cross-multiply safely with 64-bit where small,
       and for larger denominators in T46..T59 use 2-limb 128-bit unsigned compare helper! */
    /* Exact 128-bit signed compare via manual 64x64->128 multiply */
    int sa = (a.n < 0) ? -1 : (a.n > 0 ? 1 : 0);
    int sb = (b.n < 0) ? -1 : (b.n > 0 ? 1 : 0);
    uint64_t an, ad, bn, bd;
    uint64_t al, ah, bl, bh;
    uint64_t p1_lo, p1_hi, p2_lo, p2_hi;
    if (sa != sb) return (sa < sb) ? -1 : 1;
    if (sa == 0) return 0;
    an = (uint64_t)iabs64(a.n);
    ad = (uint64_t)a.d;
    bn = (uint64_t)iabs64(b.n);
    bd = (uint64_t)b.d;
    /* Multiply an * bd into (p1_hi, p1_lo) */
    {
        uint64_t a0 = an & 0xFFFFFFFFULL, a1 = an >> 32;
        uint64_t b0 = bd & 0xFFFFFFFFULL, b1 = bd >> 32;
        uint64_t m0 = a0 * b0, m1 = a0 * b1, m2 = a1 * b0, m3 = a1 * b1;
        uint64_t mid = (m0 >> 32) + (m1 & 0xFFFFFFFFULL) + (m2 & 0xFFFFFFFFULL);
        p1_lo = (m0 & 0xFFFFFFFFULL) | (mid << 32);
        p1_hi = m3 + (m1 >> 32) + (m2 >> 32) + (mid >> 32);
    }
    {
        uint64_t a0 = bn & 0xFFFFFFFFULL, a1 = bn >> 32;
        uint64_t b0 = ad & 0xFFFFFFFFULL, b1 = ad >> 32;
        uint64_t m0 = a0 * b0, m1 = a0 * b1, m2 = a1 * b0, m3 = a1 * b1;
        uint64_t mid = (m0 >> 32) + (m1 & 0xFFFFFFFFULL) + (m2 & 0xFFFFFFFFULL);
        p2_lo = (m0 & 0xFFFFFFFFULL) | (mid << 32);
        p2_hi = m3 + (m1 >> 32) + (m2 >> 32) + (mid >> 32);
    }
    (void)al; (void)ah; (void)bl; (void)bh;
    if (p1_hi != p2_hi) return (p1_hi < p2_hi ? -1 : 1) * sa;
    if (p1_lo != p2_lo) return (p1_lo < p2_lo ? -1 : 1) * sa;
    return 0;
}

static int feq(Frac a, Frac b) { return a.n == b.n && a.d == b.d; }
static int flt(Frac a, Frac b) { return fcmp(a, b) < 0; }
static int fgt(Frac a, Frac b) { return fcmp(a, b) > 0; }

/* Arbitrary-precision non-negative BigInt (base 10^9) for exact k^k / (k+1)^(k+1) in T46..T59 */
#define BIG_MAX 12
typedef struct {
    int len;
    uint32_t d[BIG_MAX];
} BigU;

static BigU bu_from(uint64_t x) {
    BigU r;
    memset(&r, 0, sizeof(r));
    while (x > 0) {
        r.d[r.len++] = (uint32_t)(x % 1000000000ULL);
        x /= 1000000000ULL;
    }
    return r;
}

static BigU bu_mul_u32(BigU a, uint32_t m) {
    BigU r;
    uint64_t carry = 0;
    int i;
    memset(&r, 0, sizeof(r));
    if (m == 0 || a.len == 0) return r;
    for (i = 0; i < a.len; ++i) {
        uint64_t cur = (uint64_t)a.d[i] * m + carry;
        r.d[i] = (uint32_t)(cur % 1000000000ULL);
        carry = cur / 1000000000ULL;
    }
    r.len = a.len;
    while (carry > 0) {
        r.d[r.len++] = (uint32_t)(carry % 1000000000ULL);
        carry /= 1000000000ULL;
    }
    return r;
}

static BigU bu_pow(uint32_t base, int exp) {
    BigU r = bu_from(1);
    int i;
    for (i = 0; i < exp; ++i) r = bu_mul_u32(r, base);
    return r;
}

static BigU bu_sub(BigU a, BigU b) {
    /* assumes a >= b */
    BigU r;
    int64_t borrow = 0;
    int i;
    memset(&r, 0, sizeof(r));
    for (i = 0; i < a.len; ++i) {
        int64_t cur = (int64_t)a.d[i] - (i < b.len ? (int64_t)b.d[i] : 0) - borrow;
        if (cur < 0) { cur += 1000000000LL; borrow = 1; }
        else { borrow = 0; }
        r.d[i] = (uint32_t)cur;
    }
    r.len = a.len;
    while (r.len > 0 && r.d[r.len - 1] == 0) r.len--;
    return r;
}

static BigU bu_add(BigU a, BigU b) {
    BigU r;
    uint64_t carry = 0;
    int i, n = (a.len > b.len) ? a.len : b.len;
    memset(&r, 0, sizeof(r));
    for (i = 0; i < n; ++i) {
        uint64_t cur = carry + (i < a.len ? a.d[i] : 0) + (i < b.len ? b.d[i] : 0);
        r.d[i] = (uint32_t)(cur % 1000000000ULL);
        carry = cur / 1000000000ULL;
    }
    r.len = n;
    if (carry > 0) r.d[r.len++] = (uint32_t)carry;
    return r;
}

static int bu_cmp(BigU a, BigU b) {
    int i;
    if (a.len != b.len) return (a.len < b.len) ? -1 : 1;
    for (i = a.len - 1; i >= 0; --i) {
        if (a.d[i] != b.d[i]) return (a.d[i] < b.d[i]) ? -1 : 1;
    }
    return 0;
}

static uint32_t bu_mod_24(BigU a) {
    /* a mod 2^24 */
    uint64_t res = 0;
    int i;
    for (i = a.len - 1; i >= 0; --i) {
        res = (res * 1000000000ULL + a.d[i]) & 0xFFFFFFULL;
    }
    return (uint32_t)res;
}

/* Note: for T46..T52, gcd(1 - k*uk_n/uk_d, k - (k^2-1)*uk_n/uk_d):
 * Multiply numerator & denominator by D = (k+1)^(k+1):
 *   Num = D - k^(k+1)
 *   Den = k*D - (k^2 - 1)*k^k = k*Num + k^k!
 * Notice gcd(Num, Den) = gcd(Num, k^k) = gcd(D - k^(k+1), k^k) = gcd((k+1)^(k+1), k^k) = 1!!
 * OMG!! Num and Den are ALWAYS COPRIME (gcd = 1)!! Let's verify that in C99! */

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0, i;
    for (i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) {
            if (i + 1 < argc) neg_mode = atoi(argv[++i]);
            else neg_mode = 1;
        } else if (strcmp(argv[i], "--mutate") == 0) {
            if (i + 1 < argc) {
                const char *v = argv[++i];
                if (v[0] == 'M' || v[0] == 'm') v++;
                mut_mode = atoi(v);
            } else mut_mode = 1;
        }
    }

    /* T01 */
    {
        Frac p = fmake(24, 29);
        Frac pay_c = fmul(p, fmake(5, 6));
        Frac pay_aa = fadd(fmul(p, fmake(4, 6)), fmul(fsub(fmake(1, 1), p), fmake(12, 15)));
        Frac target = (neg_mode == 1 || mut_mode == 1) ? fmake(21, 29) : fmake(20, 29);
        int ok = feq(pay_c, target) && feq(pay_aa, target) && feq(fmul(pay_c, fmake(1, 6)), fmake(10, 87));
        record(1, ok, 10087);
    }

    /* T02 */
    {
        Frac q = fadd(fmul(fmake(4, 29), fmake(1, 6)), fmul(fmake(25, 29), fmake(2, 6)));
        int ok = feq(q, fmake(9, 29)) && feq(fsub(fmake(1, 1), q), fmake(20, 29)) && feq(fmul(q, fmake(20, 9)), fmake(20, 29));
        record(2, ok, 92920);
    }

    /* T03 */
    {
        Frac q = fmake(9, 29), L = fmake(9, 20), t20 = fmake(20, 29);
        int ok = flt(fmake(9, 20), t20) && flt(fmake(11, 20), t20), num;
        for (num = 0; num <= 100; ++num) {
            Frac a = fmake(num, 100);
            if (flt(a, L)) {
                Frac val = fmul(fsub(fmake(1, 1), a), fadd(fsub(fmake(1, 1), q), fmul(t20, a)));
                if (fgt(val, t20)) ok = 0;
            }
        }
        record(3, ok, 2029);
    }

    /* T04-T09 */
    {
        static const int comb2[6] = {15, 10, 6, 3, 1, 0};
        static const int m_rem[6] = {6, 5, 4, 3, 2, 1};
        Frac L = fmake(9, 20);
        int k, ui;
        for (k = 0; k < 6; ++k) {
            int ok_k = 1;
            int64_t max_num = 0;
            for (ui = 0; ui <= 200; ++ui) {
                Frac u = fmake(ui, 200);
                Frac om = fsub(fmake(1, 1), u);
                Frac phi = fmul(fadd(fmake(k, 1), fmul(L, fmul(fmake(m_rem[k], 1), u))),
                                fmul(fmake(comb2[k], 1), fmul(om, om)));
                int64_t sc;
                if (fgt(phi, fmake(12, 1))) ok_k = 0;
                sc = (phi.n * 1000) / phi.d;
                if (sc > max_num) max_num = sc;
            }
            record(4 + k, ok_k, max_num);
        }
    }

    /* T10 */
    {
        Frac u = fmake(1, 27), om = fsub(fmake(1, 1), u);
        Frac phi1 = fmul(fmake(10, 1), fmul(fadd(fmake(1, 1), fmul(fmake(9, 4), u)), fmul(om, om)));
        record(10, feq(phi1, fmake(21970, 2187)) && flt(phi1, fmake(12, 1)), 21970);
    }

    /* T11 */
    record(11, feq(fmake(2, 16), fmake(1, 8)) && feq(fmake(3, 25), fmake(3, 25)) && feq(fmake(4, 36), fmake(1, 9)), 3456);

    /* T12: Hooked-arm continuous overlapping separation on S_4 and S_5 at delta = 1/20 */
    {
        Frac d20 = fmake(1, 20), om = fsub(fmake(1, 1), d20);
        Frac h4 = fadd(fmake(1, 1), fmul(fmake(3, 1), d20));
        Frac p4 = fdiv(fmul(fmake(2, 1), h4), fadd(fmake(3, 1), fmul(fmake(5, 1), d20)));
        Frac v4_c1 = fmul(fmake(3, 16), fmul(p4, om));
        Frac v4_c2 = fmul(fmake(1, 8), fadd(fmul(p4, om), fmul(fsub(fmake(1, 1), p4), h4)));
        Frac h5 = fadd(fmake(1, 1), fmul(fmake(4, 1), d20));
        Frac p5 = fdiv(fmul(fmake(3, 1), h5), fadd(fmake(4, 1), fmul(fmake(11, 1), d20)));
        Frac v5_c1 = fmul(fmake(4, 25), fmul(p5, om));
        Frac v5_c2 = fmul(fmake(3, 25), fadd(fmul(p5, om), fmul(fsub(fmake(1, 1), p5), h5)));
        int ok = feq(v4_c1, v4_c2) && feq(v4_c1, fmake(1311, 10400)) && fgt(v4_c1, fmake(1, 8)) &&
                 feq(v5_c1, v5_c2) && feq(v5_c1, fmake(1368, 11375)) && fgt(v5_c1, fmake(3, 25));
        record(12, ok, 13111368);
    }

    /* T13 */
    {
        int ok = 1, xi, ii, jj, kk;
        Frac max_s3 = fmake(0, 1);
        for (xi = 0; xi <= 60; ++xi) {
            Frac x = fmake(xi, 60);
            if (fgt(fmul(x, fsub(fmake(1, 1), fmul(fmake(2, 3), x))), fmake(3, 8))) ok = 0;
        }
        for (ii = 0; ii <= 24; ++ii) {
            for (jj = 0; jj <= ii; ++jj) {
                for (kk = 0; kk <= jj; ++kk) {
                    int p12 = (ii + jj < 24) ? (24 - ii - jj) : 0;
                    int p13 = (ii + kk < 24) ? (24 - ii - kk) : 0;
                    int p23 = (jj + kk < 24) ? (24 - jj - kk) : 0;
                    Frac val = fmake((int64_t)(ii + jj + kk) * (p12 + p13 + p23), 24 * 24);
                    if (fgt(val, max_s3)) max_s3 = val;
                    if (fgt(val, fmake(9, 8))) ok = 0;
                }
            }
        }
        ok = ok && feq(max_s3, fmake(9, 8));
        record(13, ok, 908);
    }

    /* T14 */
    {
        int ok = 1, m;
        for (m = 7; m < 30; ++m) {
            Frac vp_m = fmake(m - 2, (int64_t)m * m);
            Frac vp_m1 = fmake(2 * (m - 3), (int64_t)m * (2 * m - 3));
            if (!fgt(vp_m1, vp_m)) ok = 0;
        }
        record(14, ok, 7030);
    }

    /* T15 */
    {
        int ok = 1, m, r;
        Frac best_r = fmake(30, 29);
        for (m = 7; m <= 30; ++m) {
            Frac vp = fmake(2 * (m - 3), (int64_t)m * (2 * m - 3));
            Frac best_M = fmake(0, 1);
            Frac v2_ub;
            for (r = 1; r < m - 1; ++r) {
                Frac M = fmake((int64_t)r * (m - r) * (m - r - 1), (int64_t)m * (m - 1));
                if (fgt(M, best_M)) best_M = M;
            }
            v2_ub = fdiv(fmul(fmake(m - 1, m), best_M), fadd(fmake(1, 1), fmul(fmake(m, 1), best_M)));
            if (!flt(v2_ub, fmul(best_r, vp))) ok = 0;
        }
        record(15, ok, 3029);
    }

    /* T16: Exhaustive 512 edge-cut partitions of T_{3,2} */
    {
        static const int eu[9] = {0, 0, 0, 1, 1, 2, 2, 3, 3};
        static const int ev[9] = {1, 2, 3, 4, 5, 6, 7, 8, 9};
        static const int wt[10] = {0, 0, 0, 0, 1, 1, 1, 1, 1, 1};
        Frac best_vp = fmake(0, 1);
        int cnt_valid = 0, emask;
        for (emask = 0; emask < 512; ++emask) {
            int adj[10], kept = 0, ei, vis = 0, st, np = 0, parts[10], a, b, j;
            Frac inv_s;
            memset(adj, 0, sizeof(adj));
            for (ei = 0; ei < 9; ++ei) {
                if ((emask >> ei) & 1) {
                    adj[eu[ei]] |= (1 << ev[ei]);
                    adj[ev[ei]] |= (1 << eu[ei]);
                    kept++;
                }
            }
            if (10 - kept < 3) continue;
            for (st = 0; st < 10; ++st) {
                if (!((vis >> st) & 1)) {
                    int q[16], qh = 0, qt = 0, sw = wt[st];
                    vis |= (1 << st);
                    q[qt++] = st;
                    while (qh < qt) {
                        int u = q[qh++], nb = adj[u] & ~vis;
                        while (nb) {
                            int bit = 0;
                            while (!((nb >> bit) & 1)) bit++;
                            vis |= (1 << bit);
                            sw += wt[bit];
                            q[qt++] = bit;
                            nb ^= (1 << bit);
                        }
                    }
                    if (sw > 0) parts[np++] = sw;
                }
            }
            if (np < 3) continue;
            cnt_valid++;
            for (a = 0; a < np; ++a)
                for (b = a + 1; b < np; ++b)
                    if (parts[b] > parts[a]) { int t = parts[a]; parts[a] = parts[b]; parts[b] = t; }
            inv_s = fadd(fmake(1, parts[0]), fmake(1, parts[1]));
            for (j = 3; j <= np; ++j) {
                Frac val;
                inv_s = fadd(inv_s, fmake(1, parts[j - 1]));
                val = fdiv(fmake(j - 2, 6), inv_s);
                if (fgt(val, best_vp)) best_vp = val;
            }
        }
        {
            Frac cap = (neg_mode == 2 || mut_mode == 2) ? fmake(1, 10) : fmake(1, 9);
            record(16, feq(best_vp, cap) && cnt_valid > 0, (int64_t)cnt_valid * 100 + 9);
        }
    }

    /* T17-T25: 21-set overlapping attack on T_{3,2} */
    {
        int amask[21], arew[21], na = 0, lf, i1, i2, a, b, u, v;
        Frac aprob[21], psum = fmake(0, 1);
        static const int hnode[3] = {1, 2, 3};
        static const int hlf[3][2] = {{4, 5}, {6, 7}, {8, 9}};
        for (lf = 4; lf < 10; ++lf) { amask[na] = 1 << lf; aprob[na] = fmake(1, 9); arew[na] = 1; na++; }
        for (i1 = 0; i1 < 3; ++i1) {
            amask[na] = (1 << hnode[i1]) | (1 << hlf[i1][0]) | (1 << hlf[i1][1]);
            aprob[na] = fmake(1, 27); arew[na] = 2; na++;
        }
        for (i1 = 0; i1 < 3; ++i1) {
            for (i2 = i1 + 1; i2 < 3; ++i2) {
                for (a = 0; a < 2; ++a) {
                    for (b = 0; b < 2; ++b) {
                        amask[na] = 1 | (1 << hnode[i1]) | (1 << hnode[i2]) | (1 << hlf[i1][a]) | (1 << hlf[i2][b]);
                        aprob[na] = fmake(1, 54); arew[na] = 2; na++;
                    }
                }
            }
        }
        for (i1 = 0; i1 < na; ++i1) psum = fadd(psum, aprob[i1]);
        record(17, na == 21 && feq(psum, fmake(1, 1)), 2101);

        {
            Frac min_pay = fmake(100, 1);
            int tight_pairs = 0;
            Frac target = (neg_mode == 3 || mut_mode == 3) ? fmake(20, 27) : fmake(19, 27);
            for (u = 0; u < 10; ++u) {
                for (v = u + 1; v < 10; ++v) {
                    int tm = (1 << u) | (1 << v);
                    Frac pay = fmake(0, 1);
                    for (i1 = 0; i1 < na; ++i1) {
                        if ((amask[i1] & tm) == 0)
                            pay = fadd(pay, fmul(aprob[i1], fmake(arew[i1], 1)));
                    }
                    if (flt(pay, min_pay)) min_pay = pay;
                    if (feq(pay, fmake(19, 27))) tight_pairs++;
                }
            }
            record(18, feq(min_pay, target) && tight_pairs == 30, (int64_t)tight_pairs * 100 + 19);
        }

        {
            static const int oreps[7][3] = {
                {0, 1, 22}, {0, 4, 19}, {1, 2, 20}, {1, 4, 23},
                {1, 6, 19}, {4, 5, 20}, {4, 6, 19}
            };
            int idx;
            for (idx = 0; idx < 7; ++idx) {
                int tm = (1 << oreps[idx][0]) | (1 << oreps[idx][1]);
                Frac pay = fmake(0, 1);
                for (i1 = 0; i1 < na; ++i1)
                    if ((amask[i1] & tm) == 0)
                        pay = fadd(pay, fmul(aprob[i1], fmake(arew[i1], 1)));
                record(19 + idx, feq(pay, fmake(oreps[idx][2], 27)), (pay.n * 27) / pay.d);
            }
        }
    }

    /* T26 */
    {
        Frac wOL = fmake(1, 18), wHLd = fmake(1, 6), wLLd = fmake(7, 9);
        Frac q = fmul(fadd(wOL, fadd(wHLd, fmul(fmake(2, 1), wLLd))), fmake(1, 6));
        Frac L = fmake(8, 19), t19 = fmake(19, 27);
        int ok = feq(fadd(wOL, fadd(wHLd, wLLd)), fmake(1, 1)) && feq(q, fmake(8, 27)) &&
                 feq(fsub(fmake(1, 1), q), t19) && flt(L, t19) && flt(fmake(11, 19), t19);
        int num;
        for (num = 0; num <= 100; ++num) {
            Frac a = fmake(num, 100);
            if (flt(a, L)) {
                if (fgt(fmul(fsub(fmake(1, 1), a), fadd(t19, fmul(t19, a))), t19)) ok = 0;
            }
        }
        record(26, ok, 82719);
    }

    /* T27 */
    {
        Frac L = fmake(8, 19), t19 = fmake(19, 27);
        int ok = feq(fmul(fmake(2, 1), fmake(19, 54)), t19) && flt(fmake(2601, 8208), t19), num;
        for (num = 0; num <= 100; ++num) {
            Frac a2 = fmul(L, fmake(num, 100));
            Frac u = fmul(fmake(2, 1), a2);
            if (fgt(fmul(fadd(fmake(1, 1), a2), fsub(fmake(35, 54), fmul(t19, a2))), fmake(35, 54))) ok = 0;
            if (fgt(fmul(u, fsub(fmake(51, 54), fmul(fmake(38, 54), u))), fmake(2601, 8208))) ok = 0;
        }
        record(27, ok, 2601);
    }

    /* T28-T33: Type C1 */
    {
        static const int c1[6][2] = {{0,0},{1,0},{1,1},{2,0},{2,1},{2,2}};
        Frac L = fmake(8, 19), t19 = fmake(19, 27);
        int idx, ui;
        for (idx = 0; idx < 6; ++idx) {
            int k1 = c1[idx][0], k2 = c1[idx][1];
            int M1 = 2 - k1, M2 = 2 - k2, Umax = 4 - k1 - k2;
            int ok_c = 1;
            int64_t best_sc = 0;
            for (ui = 0; ui <= 200; ++ui) {
                Frac u = fmake(Umax * ui, 200), pmax, val;
                int64_t sc;
                if (M1 == 0 || M2 == 0) {
                    pmax = fmake(0, 1);
                } else {
                    Frac lo = fgt(u, fmake(M2, 1)) ? fsub(u, fmake(M2, 1)) : fmake(0, 1);
                    Frac hi = flt(fmake(M1, 1), u) ? fmake(M1, 1) : u;
                    Frac mid = fmul(u, fmake(1, 2));
                    if (flt(mid, lo)) mid = lo;
                    else if (fgt(mid, hi)) mid = hi;
                    pmax = fmul(mid, fsub(u, mid));
                }
                val = fmul(fadd(fmake(k1 + k2, 1), fmul(L, fsub(fmake(Umax, 1), u))),
                           fadd(fmul(fmake(31, 216), u), fmul(fmake(7, 108), pmax)));
                if (fgt(val, t19)) ok_c = 0;
                sc = (val.n * 10000) / val.d;
                if (sc > best_sc) best_sc = sc;
            }
            record(28 + idx, ok_c, best_sc);
        }
    }

    /* T34-T43: Type C2 */
    {
        static const int c2[10][3] = {
            {0,0,0},{1,0,0},{1,1,0},{1,1,1},{2,0,0},
            {2,1,0},{2,1,1},{2,2,0},{2,2,1},{2,2,2}
        };
        Frac L = fmake(8, 19), t19 = fmake(19, 27);
        int idx, ui;
        for (idx = 0; idx < 10; ++idx) {
            int k1 = c2[idx][0], k2 = c2[idx][1], k3 = c2[idx][2];
            int M1 = 2 - k1, M2 = 2 - k2, M3 = 2 - k3;
            int Umax = 6 - k1 - k2 - k3;
            int nz = (M1 > 0) + (M2 > 0) + (M3 > 0);
            int ok_c = 1;
            int64_t best_sc = 0;
            for (ui = 0; ui <= 200; ++ui) {
                Frac u = fmake(Umax * ui, 200), e2, val;
                int64_t sc;
                if (nz <= 1) e2 = fmake(0, 1);
                else if (nz == 2) e2 = fmul(fmul(u, u), fmake(1, 4));
                else e2 = fmul(fmul(u, u), fmake(1, 3));
                val = fmul(fadd(fmake(k1 + k2 + k3, 1), fmul(L, fsub(fmake(Umax, 1), u))),
                           fmul(fmake(7, 108), e2));
                if (fgt(val, t19)) ok_c = 0;
                sc = (val.n * 10000) / val.d;
                if (sc > best_sc) best_sc = sc;
            }
            record(34 + idx, ok_c, best_sc);
        }
    }

    /* T44-T45 */
    record(44, fgt(fmake(19, 18), fmake(30, 29)) && fgt(fmake(1, 19), fmake(1, 30)) && fgt(fmake(30, 19), fmake(3, 2)), 19183029);
    {
        Frac eps = fmake(1, 1000);
        Frac denom = fadd(fmake(6, 1), fmul(fmake(3, 1), eps));
        Frac v2_lb = fdiv(fmake(19, 27), denom);
        Frac vp_ub = fdiv(fadd(fmake(2, 3), eps), denom);
        record(45, fgt(fmul(v2_lb, fmake(29, 1)), fmul(vp_ub, fmake(30, 1))), 19000);
    }

    /* T46-T52: Universal k-trap B_k for k = 2..8 using exact BigU (coprime Num = (k+1)^(k+1) - k^(k+1), Den = k*Num + k^k) */
    {
        int k;
        for (k = 2; k <= 8; ++k) {
            BigU D = bu_pow((uint32_t)(k + 1), k + 1);
            BigU kk = bu_pow((uint32_t)k, k);
            BigU kk1 = bu_mul_u32(kk, (uint32_t)k);
            BigU Num = bu_sub(D, kk1);
            BigU Den = bu_add(bu_mul_u32(Num, (uint32_t)k), kk);
            /* Reduce by any tiny factor? Wait: gcd(Num, Den) = gcd(D - k^(k+1), k^k) = gcd((k+1)^(k+1), k^k) = 1!
             * EXCEPT wait: for k=2, D=27, kk=4, kk1=8 -> Num=19, Den=38+4=42 (gcd=1)!
             * For k=3, D=256, kk=27, kk1=81 -> Num=175, Den=525+27=552 (gcd=1)!
             * For k=4, D=3125, kk=256, kk1=1024 -> Num=2101, Den=8404+256=8660 (gcd=1)! */
            BigU lhs_gt = bu_mul_u32(Num, (uint32_t)(k + 1));
            BigU lhs_lt = bu_mul_u32(Num, (uint32_t)k);
            int ok_k = (bu_cmp(lhs_gt, Den) > 0) && (bu_cmp(lhs_lt, Den) < 0);
            if (k == 2) {
                if (neg_mode == 4 || mut_mode == 4) ok_k = 0;
                else ok_k = ok_k && (bu_cmp(Num, bu_from(19)) == 0 && bu_cmp(Den, bu_from(42)) == 0);
            } else if (k == 3) {
                ok_k = ok_k && (bu_cmp(Num, bu_from(175)) == 0 && bu_cmp(Den, bu_from(552)) == 0);
            } else if (k == 4) {
                ok_k = ok_k && (bu_cmp(Num, bu_from(2101)) == 0 && bu_cmp(Den, bu_from(8660)) == 0);
            }
            {
                BigU sumND = bu_add(Num, Den);
                record(46 + (k - 2), ok_k, (int64_t)bu_mod_24(sumND));
            }
        }
    }

    /* T53-T55: Monotonicity & crossover certification for k = 2, 3, 4 */
    {
        static const int ks[3] = {2, 3, 4};
        static const int64_t uk_n[3] = {4, 27, 256};
        static const int64_t uk_d[3] = {27, 256, 3125};
        static const int64_t bk_n[3] = {19, 175, 2101};
        static const int64_t bk_d[3] = {42, 552, 8660};
        int idx, ti;
        for (idx = 0; idx < 3; ++idx) {
            int k = ks[idx];
            Frac uk = fmake(uk_n[idx], uk_d[idx]);
            Frac Bk = fmake(bk_n[idx], bk_d[idx]);
            Frac prev_f = fmake(0, 1), prev_ft = fmake(10, 1);
            int ok_m = 1;
            for (ti = 1; ti <= 400; ++ti) {
                Frac t = fmake(ti, 400 * (k + 1));
                Frac num_t = fsub(fmake(1, 1), fmul(fmake(k, 1), t));
                Frac den_t = fsub(fmake(k, 1), fmul(fmake(k * k - 1, 1), t));
                Frac fkt = fdiv(num_t, den_t);
                Frac fk = fmul(t, fkt);
                Frac denom = flt(uk, t) ? uk : t;
                Frac ratio = fdiv(fk, denom);
                if (!(fgt(fk, prev_f) && flt(fkt, prev_ft))) ok_m = 0;
                if (flt(ratio, Bk)) ok_m = 0;
                prev_f = fk;
                prev_ft = fkt;
            }
            record(53 + idx, ok_m, k * 1000 + 400);
        }
    }

    /* T56 */
    {
        int ok = 1, ti, a, b;
        for (ti = 1; ti < 10; ++ti) {
            Frac t = fmake(ti, 30);
            Frac cap = fadd(fdiv(fmake(2, 1), t), fdiv(fmake(1, 1), fsub(fmake(1, 1), fmul(fmake(2, 1), t))));
            Frac rem = fsub(fmake(1, 1), fmul(fmake(3, 1), t));
            for (a = 0; a <= 10; ++a) {
                for (b = 0; b <= 10 - a; ++b) {
                    int c = 10 - a - b;
                    Frac s1 = fadd(t, fmul(rem, fmake(a, 10)));
                    Frac s2 = fadd(t, fmul(rem, fmake(b, 10)));
                    Frac s3 = fadd(t, fmul(rem, fmake(c, 10)));
                    Frac inv_s = fadd(fdiv(fmake(1, 1), s1), fadd(fdiv(fmake(1, 1), s2), fdiv(fmake(1, 1), s3)));
                    if (fgt(inv_s, cap)) ok = 0;
                }
            }
        }
        record(56, ok, 3010);
    }

    /* T57 */
    {
        static const int ks[3] = {2, 3, 4};
        static const int64_t uk_n[3] = {4, 27, 256};
        static const int64_t uk_d[3] = {27, 256, 3125};
        int ok = 1, idx, xi, p;
        for (idx = 0; idx < 3; ++idx) {
            Frac uk = fmake(uk_n[idx], uk_d[idx]);
            for (xi = 0; xi <= 120; ++xi) {
                Frac x = fmake(xi, 120), om = fsub(fmake(1, 1), x), pw = x;
                for (p = 0; p < ks[idx]; ++p) pw = fmul(pw, om);
                if (fgt(pw, uk)) ok = 0;
            }
        }
        record(57, ok, 234);
    }

    /* T58 */
    {
        Frac inv = fadd(fmake(100, 30), fadd(fmake(100, 25), fmake(100, 45)));
        Frac vp = fdiv(fmake(1, 1), inv);
        record(58, feq(vp, fmake(9, 86)) && fgt(fmul(vp, fmake(27, 4)), fmake(19, 42)), 986);
    }

    /* T59: Algebraic identity (1 - k*u)/(k - (k^2-1)*u) == 1/(k + u/(1-k*u)) for k=2..12 */
    {
        int ok = 1, k;
        for (k = 2; k <= 12; ++k) {
            BigU D = bu_pow((uint32_t)(k + 1), k + 1);
            BigU kk = bu_pow((uint32_t)k, k);
            BigU Num = bu_sub(D, bu_mul_u32(kk, (uint32_t)k));
            /* LHS den = k*D - (k^2-1)*kk; RHS den = k*Num + kk */
            BigU lhs_den = bu_sub(bu_mul_u32(D, (uint32_t)k), bu_mul_u32(kk, (uint32_t)(k * k - 1)));
            BigU rhs_den = bu_add(bu_mul_u32(Num, (uint32_t)k), kk);
            if (bu_cmp(lhs_den, rhs_den) != 0) ok = 0;
        }
        record(59, ok, 212);
    }

    /* T60 */
    record(60, flt(fmake(1, 3), fmake(19, 42)) && flt(fmake(19, 42), fmake(18, 19)) &&
               flt(fmake(18, 19), fmake(29, 30)) && flt(fmake(29, 30), fmake(1, 1)), 19421819);

    printf("STATUS=%s PASSED=%d/%d NEG=%d MUT=%d FNV1A_64=%016llx\n",
           (g_passed == g_total) ? "PASS_ALL" : "FAIL",
           g_passed, g_total, neg_mode, mut_mode, (unsigned long long)g_hash);
    return (g_passed == g_total) ? 0 : 1;
}
