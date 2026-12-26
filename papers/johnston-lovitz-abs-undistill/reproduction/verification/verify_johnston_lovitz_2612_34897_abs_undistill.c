/*
 * Float-Free ISO C99 Exact Rational Verifier for
 * Johnston & Lovitz (arXiv:2612.34897v1) Absolute Undistillability
 * Theorems 1, 2, 3A, and 3B.
 *
 * Zero banned numeric types/headers, strict -std=c99 -pedantic -Werror,
 * dual-mode (--negative 4/4), bit-exact FNV-1a-64 sync with Python 6-ZERO.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Signed 128-bit exact integer in pure ISO C99 (strict standard C99 only) */
typedef struct {
    uint64_t lo;
    uint64_t hi;
    int neg; /* 0 for >= 0, 1 for < 0 (magnitude stored in (hi, lo)) */
} i128;

typedef struct {
    i128 n;
    i128 d; /* always > 0 */
} frac;

static i128 i128_from_i64(int64_t v) {
    i128 r;
    if (v < 0) {
        r.neg = 1;
        r.lo = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        r.neg = 0;
        r.lo = (uint64_t)v;
    }
    r.hi = 0ULL;
    return r;
}

static int u128_is_zero(uint64_t hi, uint64_t lo) {
    return hi == 0ULL && lo == 0ULL;
}

static int u128_cmp(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo) {
    if (ahi != bhi) return (ahi < bhi) ? -1 : 1;
    if (alo != blo) return (alo < blo) ? -1 : 1;
    return 0;
}

static void u128_add(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo,
                     uint64_t *rhi, uint64_t *rlo) {
    uint64_t lo = alo + blo;
    uint64_t carry = (lo < alo) ? 1ULL : 0ULL;
    *rlo = lo;
    *rhi = ahi + bhi + carry;
}

static void u128_sub(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo,
                     uint64_t *rhi, uint64_t *rlo) {
    uint64_t borrow = (alo < blo) ? 1ULL : 0ULL;
    *rlo = alo - blo;
    *rhi = ahi - bhi - borrow;
}

static void u64_mul_u64(uint64_t a, uint64_t b, uint64_t *rhi, uint64_t *rlo) {
    uint64_t a0 = a & 0xFFFFFFFFULL, a1 = a >> 32;
    uint64_t b0 = b & 0xFFFFFFFFULL, b1 = b >> 32;
    uint64_t p00 = a0 * b0;
    uint64_t p01 = a0 * b1;
    uint64_t p10 = a1 * b0;
    uint64_t p11 = a1 * b1;
    uint64_t mid1 = (p00 >> 32) + (p01 & 0xFFFFFFFFULL) + (p10 & 0xFFFFFFFFULL);
    uint64_t lo = (p00 & 0xFFFFFFFFULL) | (mid1 << 32);
    uint64_t hi = p11 + (p01 >> 32) + (p10 >> 32) + (mid1 >> 32);
    *rhi = hi;
    *rlo = lo;
}

static void u128_mul(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo,
                     uint64_t *rhi, uint64_t *rlo) {
    uint64_t hi, lo;
    u64_mul_u64(alo, blo, &hi, &lo);
    hi += ahi * blo + alo * bhi;
    *rhi = hi;
    *rlo = lo;
}

static void u128_divmod(uint64_t nhi, uint64_t nlo, uint64_t dhi, uint64_t dlo,
                        uint64_t *qhi, uint64_t *qlo, uint64_t *rhi, uint64_t *rlo) {
    uint64_t q_hi = 0ULL, q_lo = 0ULL;
    uint64_t r_hi = 0ULL, r_lo = 0ULL;
    int i;
    for (i = 127; i >= 0; --i) {
        r_hi = (r_hi << 1) | (r_lo >> 63);
        r_lo <<= 1;
        if (i >= 64) {
            r_lo |= (nhi >> (i - 64)) & 1ULL;
        } else {
            r_lo |= (nlo >> i) & 1ULL;
        }
        if (u128_cmp(r_hi, r_lo, dhi, dlo) >= 0) {
            u128_sub(r_hi, r_lo, dhi, dlo, &r_hi, &r_lo);
            if (i >= 64) {
                q_hi |= (1ULL << (i - 64));
            } else {
                q_lo |= (1ULL << i);
            }
        }
    }
    *qhi = q_hi; *qlo = q_lo;
    *rhi = r_hi; *rlo = r_lo;
}

static void u128_gcd(uint64_t ahi, uint64_t alo, uint64_t bhi, uint64_t blo,
                     uint64_t *ghi, uint64_t *glo) {
    while (!u128_is_zero(bhi, blo)) {
        uint64_t qhi, qlo, rhi, rlo;
        u128_divmod(ahi, alo, bhi, blo, &qhi, &qlo, &rhi, &rlo);
        ahi = bhi; alo = blo;
        bhi = rhi; blo = rlo;
    }
    *ghi = ahi; *glo = alo;
}

static i128 i128_neg(i128 a) {
    if (!u128_is_zero(a.hi, a.lo)) a.neg = !a.neg;
    return a;
}

static i128 i128_add(i128 a, i128 b) {
    i128 r;
    if (a.neg == b.neg) {
        r.neg = a.neg;
        u128_add(a.hi, a.lo, b.hi, b.lo, &r.hi, &r.lo);
    } else {
        int c = u128_cmp(a.hi, a.lo, b.hi, b.lo);
        if (c == 0) {
            r.neg = 0; r.hi = 0ULL; r.lo = 0ULL;
        } else if (c > 0) {
            r.neg = a.neg;
            u128_sub(a.hi, a.lo, b.hi, b.lo, &r.hi, &r.lo);
        } else {
            r.neg = b.neg;
            u128_sub(b.hi, b.lo, a.hi, a.lo, &r.hi, &r.lo);
        }
    }
    if (u128_is_zero(r.hi, r.lo)) r.neg = 0;
    return r;
}

static i128 i128_sub(i128 a, i128 b) {
    return i128_add(a, i128_neg(b));
}

static i128 i128_mul(i128 a, i128 b) {
    i128 r;
    u128_mul(a.hi, a.lo, b.hi, b.lo, &r.hi, &r.lo);
    r.neg = u128_is_zero(r.hi, r.lo) ? 0 : (a.neg ^ b.neg);
    return r;
}

static int i128_cmp(i128 a, i128 b) {
    if (a.neg != b.neg) return a.neg ? -1 : 1;
    {
        int c = u128_cmp(a.hi, a.lo, b.hi, b.lo);
        return a.neg ? -c : c;
    }
}

static uint64_t i128_low64_twos(i128 a) {
    if (!a.neg) return a.lo;
    return (~a.lo) + 1ULL;
}

static frac frac_norm(i128 n, i128 d) {
    frac r;
    uint64_t ghi, glo, rhi, rlo;
    if (u128_is_zero(d.hi, d.lo)) {
        fprintf(stderr, "Division by zero\n");
        exit(3);
    }
    if (d.neg) {
        n = i128_neg(n);
        d = i128_neg(d);
    }
    if (u128_is_zero(n.hi, n.lo)) {
        r.n = i128_from_i64(0);
        r.d = i128_from_i64(1);
        return r;
    }
    u128_gcd(n.hi, n.lo, d.hi, d.lo, &ghi, &glo);
    u128_divmod(n.hi, n.lo, ghi, glo, &r.n.hi, &r.n.lo, &rhi, &rlo);
    r.n.neg = n.neg;
    u128_divmod(d.hi, d.lo, ghi, glo, &r.d.hi, &r.d.lo, &rhi, &rlo);
    r.d.neg = 0;
    return r;
}

static frac frac_mk(int64_t n, int64_t d) {
    return frac_norm(i128_from_i64(n), i128_from_i64(d));
}

static frac frac_add(frac a, frac b) {
    return frac_norm(i128_add(i128_mul(a.n, b.d), i128_mul(b.n, a.d)),
                     i128_mul(a.d, b.d));
}

static frac frac_sub(frac a, frac b) {
    return frac_norm(i128_sub(i128_mul(a.n, b.d), i128_mul(b.n, a.d)),
                     i128_mul(a.d, b.d));
}

static frac frac_mul(frac a, frac b) {
    return frac_norm(i128_mul(a.n, b.n), i128_mul(a.d, b.d));
}

static frac frac_div(frac a, frac b) {
    return frac_norm(i128_mul(a.n, b.d), i128_mul(a.d, b.n));
}

static int frac_cmp(frac a, frac b) {
    return i128_cmp(i128_mul(a.n, b.d), i128_mul(b.n, a.d));
}

/* FNV-1a-64 */
static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME = 1099511628211ULL;

static void fnv_u64(uint64_t *h, uint64_t val) {
    int i;
    for (i = 0; i < 8; ++i) {
        *h ^= (val & 0xFFULL);
        *h *= FNV_PRIME;
        val >>= 8;
    }
}

static void fnv_i64(uint64_t *h, int64_t val) {
    fnv_u64(h, (uint64_t)val);
}

static void fnv_frac(uint64_t *h, frac q) {
    fnv_u64(h, i128_low64_twos(q.n));
    fnv_u64(h, i128_low64_twos(q.d));
}

static void must(int cond, const char *msg) {
    if (!cond) {
        fprintf(stderr, "FAIL: %s\n", msg);
        exit(2);
    }
}

static frac f_d(int64_t d, frac c) {
    frac u = frac_sub(c, frac_mk(d - 1, 1));
    if (frac_cmp(u, frac_mk(0, 1)) < 0) {
        u = frac_mk(0, 1);
    }
    return frac_add(frac_mul(c, c),
                    frac_mul(frac_mk(d + 1, 1),
                             frac_sub(frac_mul(u, u), frac_mk(1, 1))));
}

static frac rhs_d(int64_t d, frac p) {
    frac df = frac_mk(d, 1);
    return frac_div(frac_mul(df, frac_add(df, p)),
                    frac_add(frac_mul(df, p), frac_mk(1, 1)));
}

static frac regime_q(int64_t d, frac p) {
    frac df = frac_mk(d, 1);
    frac t1 = frac_mul(p, frac_mul(df, df));
    frac t2 = frac_mul(frac_mk(3, 1), frac_mul(p, df));
    return frac_sub(frac_sub(frac_sub(t1, t2), p), frac_mk(3, 1));
}

static void run_b1(uint64_t *h) {
    const int64_t ds[8] = {3, 4, 5, 6, 7, 8, 9, 10};
    const int64_t pn[8] = {25, 25, 1, 1, 1, 496, 496, 496};
    const int64_t pd[8] = {2097, 2097, 55, 55, 29, 9313, 9313, 9313};
    const int64_t en[8] = {1010035, 6753, 5119, 4113, 1769, 793, 2831, 2579};
    const int64_t ed[8] = {1000000, 10000, 10000, 10000, 5000, 2500, 10000, 10000};
    const int64_t qs[8] = {-1, -1, -1, -1, -1, -1, -1, 1};
    int i;
    for (i = 0; i < 8; ++i) {
        int64_t d = ds[i];
        frac p = frac_mk(pn[i], pd[i]);
        frac eps_cert = frac_mk(en[i], ed[i]);
        frac R = rhs_d(d, p);
        frac Q = regime_q(d, p);
        int64_t q_sign = (frac_cmp(Q, frac_mk(0, 1)) < 0) ? -1 :
                         ((frac_cmp(Q, frac_mk(0, 1)) > 0) ? 1 : 0);
        frac eps_jl5 = frac_mk(101, 50 * (d - 1));
        frac c_jl5 = frac_add(frac_mk(1, 1), frac_div(frac_mk(2, 1), eps_jl5));
        frac f_jl5 = f_d(d, c_jl5);
        frac c_cert = frac_add(frac_mk(1, 1), frac_div(frac_mk(2, 1), eps_cert));
        frac f_cert = f_d(d, c_cert);
        must(q_sign == qs[i], "B1 regime sign");
        must(frac_cmp(f_jl5, R) > 0, "B1 JL5 dominance");
        must(frac_cmp(eps_cert, eps_jl5) > 0, "B1 eps_cert > eps_jl5");
        must(frac_cmp(f_cert, R) >= 0, "B1 eps_cert certified");
        fnv_i64(h, d);
        fnv_i64(h, q_sign);
        fnv_frac(h, eps_cert);
        fnv_frac(h, R);
    }
}

static void run_b2(uint64_t *h) {
    frac t7 = frac_mk(3, 20);
    frac eps7 = frac_div(frac_mul(frac_mk(2, 1), t7), frac_sub(frac_mk(1, 1), t7));
    frac c7 = frac_add(frac_mk(1, 1), frac_div(frac_mk(2, 1), eps7));
    frac f7 = f_d(7, c7);
    frac R7 = rhs_d(7, frac_mk(1, 29));

    frac t8 = frac_mk(3, 22);
    frac eps8 = frac_div(frac_mul(frac_mk(2, 1), t8), frac_sub(frac_mk(1, 1), t8));
    frac c8 = frac_add(frac_mk(1, 1), frac_div(frac_mk(2, 1), eps8));
    frac f8 = f_d(8, c8);
    frac R8 = rhs_d(8, frac_mk(496, 9313));

    must(frac_cmp(t7, frac_mk(1, 7)) > 0, "B2 t7 NPT");
    must(frac_cmp(eps7, frac_mk(6, 17)) == 0, "B2 eps7");
    must(frac_cmp(eps7, frac_mk(101, 300)) > 0, "B2 eps7 fails JL5");
    must(frac_cmp(f7, R7) >= 0, "B2 w7 certified");

    must(frac_cmp(t8, frac_mk(1, 8)) > 0, "B2 t8 NPT");
    must(frac_cmp(eps8, frac_mk(6, 19)) == 0, "B2 eps8");
    must(frac_cmp(eps8, frac_mk(101, 350)) > 0, "B2 eps8 fails JL5");
    must(frac_cmp(frac_mul(eps8, eps8), frac_mk(27, 280)) > 0, "B2 eps8 fails JL7");
    must(frac_cmp(f8, frac_mk(412, 9)) == 0, "B2 f8 exact");
    must(frac_cmp(R8, frac_mk(200000, 4427)) == 0, "B2 R8 exact");
    must(frac_cmp(f8, R8) > 0, "B2 w8 certified");

    fnv_frac(h, eps7); fnv_frac(h, f7); fnv_frac(h, R7);
    fnv_frac(h, eps8); fnv_frac(h, f8); fnv_frac(h, R8);
}

static void run_b3(uint64_t *h) {
    frac p8 = frac_mk(496, 9313);
    frac p19 = frac_mk(1, 19);
    frac p3 = frac_mk(25, 2097);
    frac Q17, Q18;
    int64_t d;
    must(frac_cmp(p8, p19) > 0, "B3 p8 > p19");
    for (d = 8; d <= 200; ++d) {
        frac R_p8 = rhs_d(d, p8);
        frac R_p19 = rhs_d(d, p19);
        frac B_p19 = frac_add(frac_mk(d + 1, 1), R_p19);
        frac x = frac_mk(20 * d, d + 19);
        frac rhs_id = frac_add(frac_mk(1, 1),
                               frac_add(frac_mul(frac_mk(2, 1), x),
                                        frac_mul(frac_mk(d - 1, 1), x)));
        must(frac_cmp(R_p8, R_p19) < 0, "B3 R_p8 < R_p19");
        must(frac_cmp(B_p19, rhs_id) == 0, "B3 B_p19 identity");
        must(frac_cmp(x, frac_mk(d - 1, 1)) < 0, "B3 x < d-1");
        if (d == 8 || d == 9 || d == 10 || d == 20 || d == 50 || d == 100 || d == 200) {
            fnv_i64(h, d);
            fnv_frac(h, R_p8);
            fnv_frac(h, x);
        }
    }
    Q17 = regime_q(17, p3);
    Q18 = regime_q(18, p3);
    must(frac_cmp(Q17, frac_mk(0, 1)) < 0 && frac_cmp(Q18, frac_mk(0, 1)) > 0, "B3 p3 switch");
    fnv_frac(h, Q17);
    fnv_frac(h, Q18);
}

static void run_b4(uint64_t *h) {
    int64_t d;
    for (d = 3; d <= 100; ++d) {
        frac p_full = frac_mk(d - 2, 2 * d - 1);
        frac R_full = rhs_d(d, p_full);
        frac Q_full = regime_q(d, p_full);
        must(frac_cmp(R_full, frac_mk(2 * d, 1)) == 0, "B4 R_full == 2d");
        if (d <= 4) {
            must(frac_cmp(Q_full, frac_mk(0, 1)) < 0, "B4 Reg I d<=4");
        } else {
            must(frac_cmp(Q_full, frac_mk(0, 1)) >= 0, "B4 Reg II d>=5");
            must(frac_cmp(frac_add(frac_mk(d + 1, 1), R_full), frac_mk(3 * d + 1, 1)) == 0,
                 "B4 h^2 == 3d+1");
        }
        if (d == 3 || d == 4 || d == 5 || d == 8 || d == 20 || d == 100) {
            fnv_i64(h, d);
            fnv_frac(h, p_full);
            fnv_frac(h, Q_full);
        }
    }
}

static void mat3_mul(frac A[3][3], frac B[3][3], frac C[3][3]) {
    int i, j, k;
    for (i = 0; i < 3; ++i) {
        for (j = 0; j < 3; ++j) {
            frac s = frac_mk(0, 1);
            for (k = 0; k < 3; ++k) {
                s = frac_add(s, frac_mul(A[i][k], B[k][j]));
            }
            C[i][j] = s;
        }
    }
}

static void mat3_t(frac A[3][3], frac AT[3][3]) {
    int i, j;
    for (i = 0; i < 3; ++i)
        for (j = 0; j < 3; ++j)
            AT[i][j] = A[j][i];
}

static frac mat3_tr(frac A[3][3]) {
    return frac_add(A[0][0], frac_add(A[1][1], A[2][2]));
}

static frac swap_phi3(const int LA_i[3][3], const int LB_i[3][3], frac t, frac beta,
                      frac *out_decomp, frac *out_t1, frac *out_t2, frac *out_t3) {
    frac LA[3][3], LB[3][3], LAt[3][3], LBt[3][3], A[3][3], B[3][3], M[3][3], Mt[3][3], MMt[3][3], AB[3][3];
    frac x, y, z, trM, w, phi;
    int i, j;
    for (i = 0; i < 3; ++i)
        for (j = 0; j < 3; ++j) {
            LA[i][j] = frac_mk(LA_i[i][j], 1);
            LB[i][j] = frac_mk(LB_i[i][j], 1);
        }
    mat3_t(LA, LAt);
    mat3_t(LB, LBt);
    mat3_mul(LA, LAt, A);
    mat3_mul(LB, LBt, B);
    mat3_mul(LA, LBt, M);
    mat3_t(M, Mt);
    mat3_mul(M, Mt, MMt);
    mat3_mul(A, B, AB);
    x = frac_mul(mat3_tr(A), mat3_tr(B));
    y = mat3_tr(MMt);
    z = mat3_tr(AB);
    trM = mat3_tr(M);
    w = frac_mul(trM, trM);
    phi = frac_add(frac_sub(x, frac_mul(t, y)),
                   frac_mul(beta, frac_sub(z, frac_mul(t, w))));
    *out_t1 = frac_sub(x, w);
    *out_t2 = frac_sub(frac_sub(frac_add(x, z), y), w);
    *out_t3 = frac_sub(z, frac_div(w, frac_mk(3, 1)));
    *out_decomp = frac_add(frac_mul(frac_sub(frac_mk(1, 1), t), *out_t1),
                  frac_add(frac_mul(t, *out_t2),
                           frac_mul(frac_sub(beta, t), *out_t3)));
    return phi;
}

static void run_b5(uint64_t *h) {
    const int64_t ds[8] = {3, 4, 5, 6, 7, 8, 10, 20};
    const int64_t pn[8] = {25, 25, 1, 1, 1, 496, 496, 496};
    const int64_t pd[8] = {2097, 2097, 55, 55, 29, 9313, 9313, 9313};
    int i;
    int64_t d;
    frac p3 = frac_mk(25, 2097);
    frac t3 = frac_div(frac_add(frac_mul(frac_mk(3, 1), p3), frac_mk(1, 1)),
                       frac_add(frac_mk(3, 1), p3));
    frac beta3 = frac_div(frac_mk(1, 1), p3);

    const int casesA[4][3][3] = {
        {{1,0,0},{0,1,0},{0,0,1}},
        {{1,0,0},{0,0,0},{0,0,0}},
        {{1,0,0},{0,1,0},{0,0,0}},
        {{1,2,0},{0,1,-1},{0,0,0}}
    };
    const int casesB[4][3][3] = {
        {{1,0,0},{0,1,0},{0,0,1}},
        {{1,0,0},{0,0,0},{0,0,0}},
        {{1,0,0},{0,1,0},{0,0,0}},
        {{0,1,0},{-1,0,2},{1,0,1}}
    };

    for (i = 0; i < 8; ++i) {
        frac df = frac_mk(ds[i], 1);
        frac p = frac_mk(pn[i], pd[i]);
        frac t = frac_div(frac_add(frac_mul(df, p), frac_mk(1, 1)), frac_add(df, p));
        frac beta = frac_div(frac_mk(1, 1), p);
        frac tr_norm = frac_div(frac_add(df, p), frac_add(frac_mul(df, p), frac_mk(1, 1)));
        frac eps_ceil = frac_div(frac_mk(2, 1), frac_sub(tr_norm, frac_mk(1, 1)));
        frac eps_formula = frac_div(frac_mul(frac_mk(2, 1), frac_add(frac_mul(df, p), frac_mk(1, 1))),
                                    frac_mul(frac_sub(df, frac_mk(1, 1)), frac_sub(frac_mk(1, 1), p)));
        must(frac_cmp(beta, frac_div(frac_sub(df, t), frac_sub(frac_mul(df, t), frac_mk(1, 1)))) == 0, "B5 beta");
        must(frac_cmp(frac_sub(frac_mk(1, 1), frac_mul(beta, t)),
                      frac_div(frac_sub(t, beta), df)) == 0, "B5 identity");
        must(frac_cmp(eps_ceil, eps_formula) == 0, "B5 eps_ceil");
        fnv_i64(h, ds[i]);
        fnv_frac(h, tr_norm);
        fnv_frac(h, eps_ceil);
    }

    for (d = 3; d <= 50; ++d) {
        frac df = frac_mk(d, 1);
        frac pf = frac_mk(d - 2, 2 * d - 1);
        frac tr_norm = frac_div(frac_add(df, pf), frac_add(frac_mul(df, pf), frac_mk(1, 1)));
        frac eps_ceil = frac_div(frac_mk(2, 1), frac_sub(tr_norm, frac_mk(1, 1)));
        must(frac_cmp(tr_norm, frac_mk(2, 1)) == 0, "B5 tr_norm == 2");
        must(frac_cmp(eps_ceil, frac_mk(2, 1)) == 0, "B5 eps_ceil == 2");
    }
    fnv_i64(h, 50);

    for (i = 0; i < 4; ++i) {
        frac decomp, t1, t2, t3_term;
        frac phi = swap_phi3(casesA[i], casesB[i], t3, beta3, &decomp, &t1, &t2, &t3_term);
        must(frac_cmp(phi, decomp) == 0, "B5 mat decomp");
        must(frac_cmp(t1, frac_mk(0, 1)) >= 0, "B5 t1 >= 0");
        must(frac_cmp(t2, frac_mk(0, 1)) >= 0, "B5 t2 >= 0");
        must(frac_cmp(t3_term, frac_mk(0, 1)) >= 0, "B5 t3 >= 0");
        if (i == 0) {
            must(frac_cmp(phi, frac_mk(0, 1)) == 0, "B5 identity == 0");
        } else {
            must(frac_cmp(phi, frac_mk(0, 1)) > 0, "B5 > 0");
        }
        fnv_frac(h, phi);
    }
}

static int run_negative_suite(void) {
    int caught = 0;
    frac c_bad7 = frac_add(frac_mk(1, 1), frac_div(frac_mk(2, 1), frac_mk(177, 500)));
    if (!(frac_cmp(f_d(7, c_bad7), rhs_d(7, frac_mk(1, 29))) >= 0)) caught++;
    if (!(frac_cmp(frac_mul(frac_mk(6, 19), frac_mk(6, 19)), frac_mk(27, 280)) <= 0)) caught++;
    if (!(frac_cmp(regime_q(9, frac_mk(496, 9313)), frac_mk(0, 1)) >= 0)) caught++;
    {
        frac p3 = frac_mk(25, 2097);
        frac t3 = frac_div(frac_add(frac_mul(frac_mk(3, 1), p3), frac_mk(1, 1)),
                           frac_add(frac_mk(3, 1), p3));
        frac beta_bad = frac_add(frac_div(frac_mk(1, 1), p3), frac_mk(1, 1));
        const int I3[3][3] = {{1,0,0},{0,1,0},{0,0,1}};
        frac decomp, t1, t2, t3_term;
        frac phi_bad = swap_phi3(I3, I3, t3, beta_bad, &decomp, &t1, &t2, &t3_term);
        if (!(frac_cmp(phi_bad, frac_mk(0, 1)) >= 0)) caught++;
    }
    printf("NEGATIVE_SUITE: %d/4 CAUGHT\n", caught);
    return (caught == 4) ? 1 : 2;
}

int main(int argc, char **argv) {
    uint64_t h = FNV_OFFSET;
    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_suite();
    }
    run_b1(&h);
    run_b2(&h);
    run_b3(&h);
    run_b4(&h);
    run_b5(&h);
    printf("B1_TIERS_DOM_JL5=PASS\n");
    printf("B2_NEW_NPT_WITNESSES=PASS\n");
    printf("B3_UNIV_DOM_JL7_AND_REGIME2=PASS\n");
    printf("B4_LEMMA11_WERNER_CEILING=PASS\n");
    printf("B5_SWAP_WITNESS_EXACT=PASS\n");
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
