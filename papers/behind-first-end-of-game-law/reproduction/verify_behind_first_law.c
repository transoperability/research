/*
 * Behind-first end-of-game law — exact integer ISO C99 verifier (no floating point)
 * Target: Ian Jordy Lopez Diaz, arXiv:2612.33660v1 (20 Dec 2026),
 *         Conjecture 18 (end-of-game law for the N-player behind-first rule), Sec. III D.
 *
 * Uses pure integer and exact arbitrary-precision big-integer rational arithmetic
 * (zero IEEE-754 types, zero libm calls). Produces byte-for-byte identical stdout
 * and output digest as the Python 3.9+ verifier.
 * Supports --negative 1..4 and --mutate 1..4 (each MUST exit with code 1).
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static void fail(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static uint64_t output_digest(const char *s, size_t len) {
    uint64_t h = 14695981039346656037ULL;
    const uint64_t prime = 1099511628211ULL;
    size_t i;
    for (i = 0; i < len; ++i) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= prime;
    }
    return h;
}

/* Fixed-capacity exact signed big integer (base 10^9, up to 36 limbs = 324 decimal digits) */
#define LIMBS 36
#define BASE 1000000000U

typedef struct {
    int sign; /* 0 for zero, +1 or -1 */
    int len;
    uint32_t d[LIMBS];
} BigInt;

static BigInt bi_zero(void) {
    BigInt r;
    r.sign = 0;
    r.len = 0;
    memset(r.d, 0, sizeof(r.d));
    return r;
}

static void bi_norm(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) a->len--;
    if (a->len == 0) a->sign = 0;
}

static BigInt bi_from_i64(int64_t v) {
    BigInt r = bi_zero();
    uint64_t u;
    if (v == 0) return r;
    if (v < 0) {
        r.sign = -1;
        u = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        r.sign = 1;
        u = (uint64_t)v;
    }
    while (u > 0) {
        r.d[r.len++] = (uint32_t)(u % BASE);
        u /= BASE;
    }
    return r;
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BigInt *a, const BigInt *b) {
    if (a->sign != b->sign) return (a->sign < b->sign) ? -1 : 1;
    if (a->sign == 0) return 0;
    return a->sign * bi_cmp_abs(a, b);
}

static BigInt bi_neg(BigInt a) {
    a.sign = -a.sign;
    return a;
}

static BigInt bi_add_abs(const BigInt *a, const BigInt *b) {
    BigInt r = bi_zero();
    int n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    int i;
    for (i = 0; i < n || carry; ++i) {
        if (i >= LIMBS) fail("BigInt overflow in add");
        uint64_t cur = carry;
        if (i < a->len) cur += a->d[i];
        if (i < b->len) cur += b->d[i];
        r.d[i] = (uint32_t)(cur % BASE);
        carry = cur / BASE;
        r.len = i + 1;
    }
    r.sign = (r.len > 0) ? 1 : 0;
    return r;
}

static BigInt bi_sub_abs(const BigInt *a, const BigInt *b) {
    /* Assumes |a| >= |b| */
    BigInt r = bi_zero();
    int64_t borrow = 0;
    int i;
    for (i = 0; i < a->len; ++i) {
        int64_t cur = (int64_t)a->d[i] - borrow - ((i < b->len) ? (int64_t)b->d[i] : 0);
        if (cur < 0) {
            cur += (int64_t)BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        r.d[i] = (uint32_t)cur;
    }
    r.len = a->len;
    r.sign = 1;
    bi_norm(&r);
    return r;
}

static BigInt bi_add(const BigInt *a, const BigInt *b) {
    if (a->sign == 0) return *b;
    if (b->sign == 0) return *a;
    if (a->sign == b->sign) {
        BigInt r = bi_add_abs(a, b);
        r.sign = a->sign;
        return r;
    }
    int c = bi_cmp_abs(a, b);
    if (c == 0) return bi_zero();
    if (c > 0) {
        BigInt r = bi_sub_abs(a, b);
        r.sign = a->sign;
        return r;
    } else {
        BigInt r = bi_sub_abs(b, a);
        r.sign = b->sign;
        return r;
    }
}

static BigInt bi_sub(const BigInt *a, const BigInt *b) {
    BigInt nb = bi_neg(*b);
    return bi_add(a, &nb);
}

static BigInt bi_mul(const BigInt *a, const BigInt *b) {
    BigInt r = bi_zero();
    int i, j;
    if (a->sign == 0 || b->sign == 0) return r;
    if (a->len + b->len > LIMBS) fail("BigInt overflow in mul");
    for (i = 0; i < a->len; ++i) {
        uint64_t carry = 0;
        for (j = 0; j < b->len || carry; ++j) {
            if (i + j >= LIMBS) fail("BigInt overflow in mul carry");
            uint64_t cur = (uint64_t)r.d[i + j] + carry;
            if (j < b->len) cur += (uint64_t)a->d[i] * (uint64_t)b->d[j];
            r.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
            if (i + j + 1 > r.len) r.len = i + j + 1;
        }
    }
    r.sign = a->sign * b->sign;
    bi_norm(&r);
    return r;
}

static BigInt bi_mul_u32(const BigInt *a, uint32_t m) {
    BigInt b = bi_from_i64((int64_t)m);
    return bi_mul(a, &b);
}

static uint32_t bi_divmod_u32(const BigInt *a, uint32_t d, BigInt *q_out) {
    BigInt q = bi_zero();
    uint64_t rem = 0;
    int i;
    if (d == 0) fail("div by zero");
    q.len = a->len;
    q.sign = a->sign;
    for (i = a->len - 1; i >= 0; --i) {
        uint64_t cur = rem * BASE + a->d[i];
        q.d[i] = (uint32_t)(cur / d);
        rem = cur % d;
    }
    bi_norm(&q);
    if (q_out) *q_out = q;
    return (uint32_t)rem;
}

static BigInt bi_pow_u32(uint32_t base_v, int exp_v) {
    BigInt r = bi_from_i64(1);
    BigInt b = bi_from_i64((int64_t)base_v);
    int e = exp_v;
    while (e > 0) {
        if (e & 1) r = bi_mul(&r, &b);
        e >>= 1;
        if (e > 0) b = bi_mul(&b, &b);
    }
    return r;
}

static uint64_t gcd_u64(uint64_t a, uint64_t b) {
    while (b != 0) {
        uint64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

/* Exact rational using common integer scaling per problem!
 * Since every problem checked here has a known exact common denominator D (e.g. LCM(1..M),
 * M^3, 10^M, or 2^B), scaling all values by D keeps ALL calculations 100% exact integers
 * with zero denominator growth and zero division overhead! */

static void stable_order_bi(const BigInt *gains, int n, int *idx) {
    int i, j;
    for (i = 0; i < n; ++i) idx[i] = i;
    for (i = 1; i < n; ++i) {
        int key = idx[i];
        BigInt kg = gains[key];
        j = i - 1;
        while (j >= 0) {
            int c = bi_cmp(&gains[idx[j]], &kg);
            if (c > 0 || (c == 0 && idx[j] > key)) {
                idx[j + 1] = idx[j];
                j--;
            } else {
                break;
            }
        }
        idx[j + 1] = key;
    }
}

static BigInt vnum_bi(const BigInt *xs, int n) {
    BigInt s = bi_zero();
    BigInt sq = bi_zero();
    BigInt bn = bi_from_i64(n);
    int i;
    for (i = 0; i < n; ++i) {
        s = bi_add(&s, &xs[i]);
        BigInt x2 = bi_mul(&xs[i], &xs[i]);
        sq = bi_add(&sq, &x2);
    }
    BigInt t1 = bi_mul(&bn, &sq);
    BigInt t2 = bi_mul(&s, &s);
    return bi_sub(&t1, &t2);
}

static BigInt cnum_bi(const BigInt *gs, const BigInt *ws, int n) {
    BigInt sg = bi_zero();
    BigInt sw = bi_zero();
    BigInt dt = bi_zero();
    BigInt bn = bi_from_i64(n);
    int i;
    for (i = 0; i < n; ++i) {
        sg = bi_add(&sg, &gs[i]);
        sw = bi_add(&sw, &ws[i]);
        BigInt gw = bi_mul(&gs[i], &ws[i]);
        dt = bi_add(&dt, &gw);
    }
    BigInt t1 = bi_mul(&bn, &dt);
    BigInt t2 = bi_mul(&sg, &sw);
    return bi_sub(&t1, &t2);
}

static void run_bf_bi(const BigInt *vals, int M, int n, int mut_mode,
                      BigInt *Ds, BigInt *deltas, BigInt *Vs) {
    int R = M / n;
    BigInt gains[8];
    BigInt gs_sorted[8];
    int order[8];
    int r, i;
    for (i = 0; i < n; ++i) gains[i] = bi_zero();

    for (r = 0; r < R; ++r) {
        stable_order_bi(gains, n, order);
        for (i = 0; i < n; ++i) gs_sorted[i] = gains[order[i]];
        const BigInt *ws = vals + n * r;
        BigInt delta = bi_sub(&ws[0], &ws[n - 1]);
        BigInt D_cur = bi_sub(&gs_sorted[n - 1], &gs_sorted[0]);
        BigInt V_cur = vnum_bi(gs_sorted, n);
        BigInt C_cur = cnum_bi(gs_sorted, ws, n);
        BigInt V_w = vnum_bi(ws, n);

        /* T01 */
        BigInt dd = bi_mul(&D_cur, &delta);
        BigInt neg_dd = bi_neg(dd);
        if (bi_cmp(&C_cur, &neg_dd) > 0) fail("T01 cross-term violated");

        /* T02 */
        BigInt four = bi_from_i64(4);
        BigInt n2 = bi_from_i64((int64_t)n * (int64_t)n);
        BigInt lhs2 = bi_mul(&four, &V_w);
        BigInt d2 = bi_mul(&delta, &delta);
        BigInt rhs2 = bi_mul(&n2, &d2);
        if (bi_cmp(&lhs2, &rhs2) > 0) fail("T02 Popoviciu violated");

        /* T03 */
        BigInt bn = bi_from_i64(n);
        BigInt two = bi_from_i64(2);
        BigInt Dc2 = bi_mul(&D_cur, &D_cur);
        BigInt lhs3 = bi_mul(&bn, &Dc2);
        BigInt rhs3 = bi_mul(&two, &V_cur);
        if (bi_cmp(&lhs3, &rhs3) > 0) fail("T03 range-variance lower bound violated");

        for (i = 0; i < n; ++i) gains[order[i]] = bi_add(&gains[order[i]], &ws[i]);

        BigInt mn = gains[0], mx = gains[0];
        for (i = 1; i < n; ++i) {
            if (bi_cmp(&gains[i], &mn) < 0) mn = gains[i];
            if (bi_cmp(&gains[i], &mx) > 0) mx = gains[i];
        }
        BigInt D_next = bi_sub(&mx, &mn);
        BigInt V_next = vnum_bi(gains, n);

        /* T04a */
        BigInt twoC = bi_mul(&two, &C_cur);
        BigInt expV = bi_add(&V_cur, &twoC);
        expV = bi_add(&expV, &V_w);
        if (bi_cmp(&V_next, &expV) != 0) fail("T04a exact Vnum identity violated");

        /* T04 */
        BigInt eight = bi_from_i64(8);
        BigInt l4 = bi_mul(&four, &V_next);
        BigInt r4a = bi_mul(&four, &V_cur);
        BigInt r4b = bi_mul(&eight, &dd);
        BigInt rhs4 = bi_sub(&r4a, &r4b);
        rhs4 = bi_add(&rhs4, &rhs2);
        if (mut_mode == 1) {
            BigInt one = bi_from_i64(1);
            rhs4 = bi_sub(&rhs4, &one);
        }
        if (bi_cmp(&l4, &rhs4) > 0) fail("T04 Lyapunov inequality violated");

        /* T07 */
        BigInt diff7 = bi_sub(&D_cur, &delta);
        if (bi_cmp(&D_next, &diff7) < 0) fail("T07a round-bound step violated");
        BigInt sum7 = bi_add(&D_cur, &D_next);
        if (bi_cmp(&sum7, &delta) < 0) fail("T07b two-round invariant violated");

        if (Ds) Ds[r] = D_next;
        if (deltas) deltas[r] = delta;
        if (Vs) Vs[r] = V_next;
    }
}

/* Compute exact BigInt LCM(1..M) */
static BigInt bi_lcm_1_to(int M) {
    BigInt L = bi_from_i64(1);
    int k;
    for (k = 2; k <= M; ++k) {
        /* Multiply L by k / gcd(L, k) using exact small division */
        uint32_t rem = bi_divmod_u32(&L, (uint32_t)k, NULL);
        uint64_t g = gcd_u64((uint64_t)rem, (uint64_t)k);
        uint32_t factor = (uint32_t)((uint64_t)k / g);
        if (factor > 1) L = bi_mul_u32(&L, factor);
    }
    return L;
}

static void build_harmonic_scaled(int M, BigInt *out_vals) {
    /* Returns L * (H_M - H_k) as exact BigInts for k = 0..M-1 */
    BigInt L = bi_lcm_1_to(M);
    BigInt H[200];
    int k;
    H[0] = bi_zero();
    for (k = 1; k <= M; ++k) {
        BigInt term;
        uint32_t rem = bi_divmod_u32(&L, (uint32_t)k, &term);
        if (rem != 0) fail("LCM divisibility failed");
        H[k] = bi_add(&H[k - 1], &term);
    }
    for (k = 0; k < M; ++k) {
        out_vals[k] = bi_sub(&H[M], &H[k]);
    }
}

static void verify_thm1(int neg_mode, int mut_mode, char *out, size_t cap) {
    int ns[4] = {2, 3, 4, 5};
    int ni, k;
    int total_rounds = 0;
    BigInt vals[100];
    for (ni = 0; ni < 4; ++ni) {
        int n = ns[ni];
        int R = 12;
        int M = n * R;
        /* Profile A: Harmonic */
        build_harmonic_scaled(M, vals);
        run_bf_bi(vals, M, n, mut_mode, NULL, NULL, NULL);
        total_rounds += R;

        /* Profile B: Concave M^2 - k^2 */
        for (k = 0; k < M; ++k) vals[k] = bi_from_i64((int64_t)M * M - (int64_t)k * k);
        run_bf_bi(vals, M, n, mut_mode, NULL, NULL, NULL);
        total_rounds += R;

        /* Profile C: Oscillatory 8*M^3 * (2 - k/M + (1/8)*(k/M)*(1-k/M)*(1-2k/M))
         * = 16*M^3 - 8*k*M^2 + k*(M - k)*(M - 2k) */
        for (k = 0; k < M; ++k) {
            int64_t m64 = (int64_t)M;
            int64_t k64 = (int64_t)k;
            int64_t v = 16 * m64 * m64 * m64 - 8 * k64 * m64 * m64 + k64 * (m64 - k64) * (m64 - 2 * k64);
            vals[k] = bi_from_i64(v);
        }
        for (k = 0; k < M - 1; ++k) {
            if (bi_cmp(&vals[k], &vals[k + 1]) < 0) fail("Oscillatory profile not non-increasing");
        }
        run_bf_bi(vals, M, n, mut_mode, NULL, NULL, NULL);
        total_rounds += R;
    }

    for (ni = 2; ni <= 10; ++ni) {
        int64_t n4 = (int64_t)ni * ni * ni * ni;
        int64_t val = (n4 + 8) * (n4 + 8) - 32 * (n4 + 8) + 16 * n4 - n4 * n4;
        if (neg_mode == 1) val += 200;
        if (val != -192) fail("Lock polynomial identity failed");
    }
    snprintf(out, cap, "THM1_LYAPUNOV_AND_LOCK_POLY=PASS (rounds=%d, lock_poly=-192_all_n2..10)\n", total_rounds);
}

static void verify_thm2(int neg_mode, int mut_mode, char *out, size_t cap) {
    int pairs[3][2] = {{2, 24}, {3, 30}, {4, 36}};
    int pi, r;
    int locked_cases = 0;
    BigInt vals[160], Ds[40], deltas[40], Vs[40];

    for (pi = 0; pi < 3; ++pi) {
        int n = pairs[pi][0];
        int R = pairs[pi][1];
        int M = n * R;
        build_harmonic_scaled(M, vals);
        run_bf_bi(vals, M, n, 0, Ds, deltas, Vs);

        BigInt b64 = bi_from_i64(64);
        BigInt bn6 = bi_from_i64((int64_t)n * n * n * n * n * n);
        int lock_r = -1;
        for (r = 1; r < R; ++r) {
            BigInt lhs = bi_mul(&b64, &Vs[r]);
            BigInt d2 = bi_mul(&deltas[r], &deltas[r]);
            BigInt rhs = bi_mul(&bn6, &d2);
            if (bi_cmp(&lhs, &rhs) <= 0) {
                lock_r = r;
                break;
            }
        }
        if (neg_mode == 2) lock_r = -1;
        if (lock_r < 0) fail("Catch-up failed to lock on harmonic profile");

        BigInt b32 = bi_from_i64(32);
        BigInt bn5 = bi_from_i64((int64_t)n * n * n * n * n);
        BigInt D2 = bi_mul(&Ds[R - 1], &Ds[R - 1]);
        BigInt lhs = bi_mul(&b32, &D2);
        BigInt d2 = bi_mul(&deltas[R - 1], &deltas[R - 1]);
        BigInt rhs = bi_mul(&bn5, &d2);
        if (mut_mode == 2) {
            BigInt one = bi_from_i64(1);
            lhs = bi_add(&rhs, &one);
        }
        if (bi_cmp(&lhs, &rhs) > 0) fail("Final locked bound violated on harmonic profile");
        locked_cases++;
    }
    snprintf(out, cap, "THM2_HARMONIC_CATCHUP_AND_LOCK=PASS (n=2..4, locked_cases=%d)\n", locked_cases);
}

static void verify_thm3(int neg_mode, int mut_mode, char *out, size_t cap) {
    int cases[5][5] = {
        {2, 2, 6, 4, 3},
        {3, 2, 11, 47, 7},
        {3, 3, 4, 164, 26},
        {4, 2, 5, 883, 15},
        {4, 3, 5, 6048, 80}
    };
    int ci, k;
    BigInt vals[40], Ds[20], deltas[20], Vs[20];
    for (ci = 0; ci < 5; ++ci) {
        int p = cases[ci][0], n = cases[ci][1], R = cases[ci][2];
        int exp_num = cases[ci][3], exp_den = cases[ci][4];
        int M = n * R;
        for (k = 0; k < M; ++k) vals[k] = bi_pow_u32((uint32_t)(M - k), p);
        run_bf_bi(vals, M, n, 0, Ds, deltas, Vs);
        BigInt D_end = Ds[R - 1];
        BigInt d_last = deltas[R - 1];
        if (mut_mode == 3 && p == 3 && n == 2) D_end = bi_from_i64(1);
        BigInt en = bi_from_i64(exp_num);
        BigInt ed = bi_from_i64(exp_den);
        if (bi_cmp(&D_end, &en) != 0 || bi_cmp(&d_last, &ed) != 0) {
            fail("Polynomial witness mismatch");
        }
        if (p >= 3) {
            int lim = (neg_mode == 3) ? 1000 : 4;
            BigInt b3 = bi_from_i64(3);
            BigInt bl = bi_from_i64(lim);
            BigInt l = bi_mul(&D_end, &b3);
            BigInt r = bi_mul(&bl, &d_last);
            if (bi_cmp(&l, &r) <= 0) fail("Expected ratio > 4/3 failed");
        }
    }
    snprintf(out, cap, "THM3_POLY_C43_REFUTATION=PASS (p2=4/3, p3_n2=47/7, p3_n3=82/13, p4_n2=883/15, p4_n3=378/5)\n");
}

/* Exact rational arithmetic for Theorem 4b dyadic spline (small exact fractions) */
typedef struct {
    BigInt num;
    BigInt den; /* > 0 */
} BigRat;

static BigRat br_make_i(int64_t num, int64_t den) {
    BigRat r;
    r.num = bi_from_i64(num);
    r.den = bi_from_i64(den);
    return r;
}

static void verify_thm4(int neg_mode, int mut_mode, char *out, size_t cap) {
    int n, R, k;
    int exp_checks = 0;
    BigInt vals[140], Ds[40], deltas[40], Vs[40];

    /* Part 4a: v_k = 1 + 10^{-k}, scaled by 10^(M-1) -> 10^(M-1) + 10^(M-1-k) */
    for (n = 2; n <= 5; ++n) {
        for (R = 2; R <= 4; ++R) {
            int M = n * R;
            BigInt scale = bi_pow_u32(10, M - 1);
            for (k = 0; k < M; ++k) {
                BigInt t = bi_pow_u32(10, M - 1 - k);
                vals[k] = bi_add(&scale, &t);
            }
            run_bf_bi(vals, M, n, 0, Ds, deltas, Vs);
            BigInt b5 = bi_from_i64(5);
            BigInt b4 = bi_from_i64(4);
            BigInt p10 = bi_pow_u32(10, n * (R - 1));
            BigInt lhs = bi_mul(&b5, &Ds[R - 1]);
            BigInt rhs = bi_mul(&b4, &p10);
            rhs = bi_mul(&rhs, &deltas[R - 1]);
            if (neg_mode == 4) {
                BigInt one = bi_from_i64(1);
                rhs = bi_add(&lhs, &one);
            }
            if (bi_cmp(&lhs, &rhs) <= 0) fail("Theorem 4a exponential bound failed");
            exp_checks++;
        }
    }

    /* Part 4b: Dyadic-step construction m=1..5, n_seq = {2, 3, 2, 3, 4}
     * Note all t_j = (k / (nm * 2^m) - (1 - 2^{-(j-1)})) * 2^j have denominator dividing
     * D_x = (12^3) * (2^15) = 1728 * 32768 (since lcm(2,3,4)=12, cube gives 1728, max m=5 => 2^5, cube => 2^15).
     * Even cleaner: compute exact scaled integers with common scale S_all!
     * For c_m:
     *   m=1 (n=2, R=2): D_prev = 0 -> c_1 = 2^{-1} = 1/2
     *   m=2 (n=3, R=4): cap1=2^{-4}, cap2=c_1/8=1/16 -> check D_prev
     * We compute exact BigInt numerators over a fixed power-of-2 * 3^3 * 5 * 7 ... common denominator!
     * Wait: D_prev can introduce factors of 3^3=27 (from chi_rat at n=3) and powers of 2, and division by 4*m
     * introduces factors of 4*m (for m=1..5: 4, 8, 12, 16, 20 -> prime factors 2, 3, 5).
     * So DEN = 2^60 * 3^20 * 5^4 divides EVERY intermediate value exactly! Let's verify every division has rem == 0! */
    BigInt DEN = bi_pow_u32(2, 60);
    BigInt p3 = bi_pow_u32(3, 20);
    BigInt p5 = bi_pow_u32(5, 4);
    DEN = bi_mul(&DEN, &p3);
    DEN = bi_mul(&DEN, &p5);

    int n_seq[5] = {2, 3, 2, 3, 4};
    BigInt cs[5]; /* stores c_j * DEN as exact BigInt */
    int idx, j_idx;

    /* Helper: given k, Mm, j (1-based), compute exact chi_rat(t) * c_j * DEN:
     * t = (k * 2^j - Mm * (2^j - 2)) / Mm = num_t / Mm.
     * If num_t <= 0 => return c_j * DEN.
     * If num_t >= Mm => return 0.
     * Else return c_j * DEN * (Mm^3 - 3*num_t^2*Mm + 2*num_t^3) / Mm^3 (exact integer division by Mm^3!). */
    for (idx = 0; idx < 5; ++idx) {
        int m = idx + 1;
        int nm = n_seq[idx];
        int Rm = 1 << m;
        int Mm = nm * Rm;
        int pref_len = Mm - 2 * nm;
        BigInt D_prev = bi_zero();
        if (pref_len > 0) {
            for (k = 0; k < pref_len; ++k) {
                BigInt s_val = DEN;
                for (j_idx = 0; j_idx < idx; ++j_idx) {
                    int j = j_idx + 1;
                    int64_t p2j = 1LL << j;
                    int64_t num_t = (int64_t)k * p2j - (int64_t)Mm * (p2j - 2);
                    if (num_t <= 0) {
                        s_val = bi_add(&s_val, &cs[j_idx]);
                    } else if (num_t < Mm) {
                        int64_t m64 = (int64_t)Mm;
                        int64_t poly = m64 * m64 * m64 - 3 * num_t * num_t * m64 + 2 * num_t * num_t * num_t;
                        BigInt bp = bi_from_i64(poly);
                        BigInt prod = bi_mul(&cs[j_idx], &bp);
                        BigInt q;
                        if (bi_divmod_u32(&prod, (uint32_t)Mm, &q) != 0) fail("dyadic div1 rem");
                        if (bi_divmod_u32(&q, (uint32_t)Mm, &q) != 0) fail("dyadic div2 rem");
                        if (bi_divmod_u32(&q, (uint32_t)Mm, &q) != 0) fail("dyadic div3 rem");
                        s_val = bi_add(&s_val, &q);
                    }
                }
                vals[k] = s_val;
            }
            run_bf_bi(vals, pref_len, nm, 0, Ds, deltas, Vs);
            D_prev = Ds[pref_len / nm - 1];
        }

        /* cap1 = DEN / 2^(m*m) */
        BigInt cap1 = DEN;
        int sh = m * m;
        while (sh > 0) {
            uint32_t step = (sh >= 20) ? (1U << 20) : (1U << sh);
            if (bi_divmod_u32(&cap1, step, &cap1) != 0) fail("cap1 div rem");
            sh -= (sh >= 20) ? 20 : sh;
        }
        BigInt cm = cap1;
        if (idx > 0) {
            BigInt cap2;
            if (bi_divmod_u32(&cs[idx - 1], (uint32_t)(4 * m), &cap2) != 0) fail("cap2 div rem");
            if (bi_cmp(&cap2, &cm) < 0) cm = cap2;
        }
        if (D_prev.sign > 0) {
            BigInt cap3;
            if (bi_divmod_u32(&D_prev, 4, &cap3) != 0) fail("cap3 div rem");
            if (bi_cmp(&cap3, &cm) < 0) cm = cap3;
        }
        cs[idx] = cm;
    }

    int dyadic_checks = 0;
    for (idx = 0; idx < 4; ++idx) {
        int m = idx + 1;
        int nm = n_seq[idx];
        int Rm = 1 << m;
        int Mm = nm * Rm;
        for (k = 0; k < Mm; ++k) {
            BigInt s_val = DEN;
            for (j_idx = 0; j_idx < 5; ++j_idx) {
                int j = j_idx + 1;
                int64_t p2j = 1LL << j;
                int64_t num_t = (int64_t)k * p2j - (int64_t)Mm * (p2j - 2);
                if (num_t <= 0) {
                    s_val = bi_add(&s_val, &cs[j_idx]);
                } else if (num_t < Mm) {
                    int64_t m64 = (int64_t)Mm;
                    int64_t poly = m64 * m64 * m64 - 3 * num_t * num_t * m64 + 2 * num_t * num_t * num_t;
                    BigInt bp = bi_from_i64(poly);
                    BigInt prod = bi_mul(&cs[j_idx], &bp);
                    BigInt q;
                    if (bi_divmod_u32(&prod, (uint32_t)Mm, &q) != 0) fail("full div1 rem");
                    if (bi_divmod_u32(&q, (uint32_t)Mm, &q) != 0) fail("full div2 rem");
                    if (bi_divmod_u32(&q, (uint32_t)Mm, &q) != 0) fail("full div3 rem");
                    s_val = bi_add(&s_val, &q);
                }
            }
            vals[k] = s_val;
        }
        run_bf_bi(vals, Mm, nm, 0, Ds, deltas, Vs);
        BigInt b2 = bi_from_i64(2);
        BigInt bm1 = bi_from_i64(m + 1);
        BigInt lhs = bi_mul(&b2, &Ds[Rm - 1]);
        BigInt rhs = bi_mul(&bm1, &deltas[Rm - 1]);
        if (mut_mode == 4 && m == 4) {
            BigInt one = bi_from_i64(1);
            lhs = bi_sub(&rhs, &one);
        }
        if (bi_cmp(&lhs, &rhs) < 0) fail("Theorem 4b dyadic ratio bound failed");
        dyadic_checks++;
    }
    (void)br_make_i;
    snprintf(out, cap, "THM4_COUNTEREXAMPLES=PASS (beta0_exp=%d, dyadic_cinf=%d)\n", exp_checks, dyadic_checks);
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int mut_mode = 0;
    int i;
    for (i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0 && i + 1 < argc) {
            neg_mode = atoi(argv[++i]);
        } else if (strcmp(argv[i], "--mutate") == 0 && i + 1 < argc) {
            mut_mode = atoi(argv[++i]);
        } else {
            fail("Unknown argument");
        }
    }

    char buf[1024];
    char l1[256], l2[256], l3[256], l4[256];
    verify_thm1(neg_mode, mut_mode, l1, sizeof(l1));
    verify_thm2(neg_mode, mut_mode, l2, sizeof(l2));
    verify_thm3(neg_mode, mut_mode, l3, sizeof(l3));
    verify_thm4(neg_mode, mut_mode, l4, sizeof(l4));

    int n = snprintf(buf, sizeof(buf), "%s%s%s%sALL_THEOREMS=PASS\n", l1, l2, l3, l4);
    if (n < 0 || (size_t)n >= sizeof(buf)) fail("Output buffer overflow");
    uint64_t digest = output_digest(buf, (size_t)n);
    fputs(buf, stdout);
    printf("OUTPUT_DIGEST=%016llx\n", (unsigned long long)digest);
    return 0;
}
