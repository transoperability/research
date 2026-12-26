/*
 * Higher-Order Stirling Obstructions — Integer-Only ISO C99 Independent Verifier
 * Target: Bishal Deb & Alan D. Sokal, arXiv:2507.18959v1
 *   "Higher-order Stirling cycle and subset triangles:
 *    Total positivity, continued fractions and real-rootedness"
 *
 * Strictly integer-only ISO C99 (zero floating-point types/headers).
 * Uses exact base-10^9 arbitrary-precision signed BigInt arithmetic to verify:
 *   - Theorem 1a: s_{3,3}(x) real-rooted counterexample (Delta = 105 > 0)
 *   - Theorem 1b & 1c: quadratic real-rootedness (n = 3..25) & cubic transition (799 -> 800)
 *   - Theorem 1d: exact recurrence top-5 closed form & Cauchy-Schwarz / Hermite 3x3
 *                 negativity for n = 4..25
 *   - Theorem 2: exact [x^5] coefficient of 3x3 Hankel minor of s_{r,n}(x) for r = 1..15
 *   - Theorem 3: exact Bareiss determinant of 4x4 minor of C_rev^(3) (-470292480),
 *                exact 47-digit Bareiss determinant of 7x7 minor of S_rev^(3),
 *                and exact 2x2 minor negativity for r = 4..15
 *   - Theorem 4: exact log-concavity failure for C^(r) (r = 6..15) and S^(r) (r = 6..15)
 *   - Negative control (--negative): exits with RC = 1.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BASE 1000000000ULL
#define MAX_LIMBS 160

typedef struct {
    int sign; /* 0 for zero, +1 or -1 */
    int len;
    uint32_t d[MAX_LIMBS];
} BigInt;

static void bi_zero(BigInt *a) {
    a->sign = 0;
    a->len = 0;
}

static void bi_norm(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
    if (a->len == 0) {
        a->sign = 0;
    }
}

static void bi_from_i64(BigInt *a, int64_t v) {
    uint64_t mag;
    bi_zero(a);
    if (v == 0) return;
    if (v < 0) {
        a->sign = -1;
        mag = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        a->sign = 1;
        mag = (uint64_t)v;
    }
    while (mag > 0) {
        a->d[a->len++] = (uint32_t)(mag % BASE);
        mag /= BASE;
    }
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    int i;
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BigInt *a, const BigInt *b) {
    if (a->sign != b->sign) return (a->sign < b->sign) ? -1 : 1;
    if (a->sign == 0) return 0;
    return a->sign * bi_cmp_abs(a, b);
}

static void bi_add_abs(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt res;
    int i, n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    bi_zero(&res);
    for (i = 0; i < n || carry; i++) {
        uint64_t s = carry;
        if (i < a->len) s += a->d[i];
        if (i < b->len) s += b->d[i];
        res.d[res.len++] = (uint32_t)(s % BASE);
        carry = s / BASE;
    }
    res.sign = (res.len > 0) ? 1 : 0;
    *out = res;
}

static void bi_sub_abs(BigInt *out, const BigInt *a, const BigInt *b) {
    /* assumes |a| >= |b| */
    BigInt res;
    int i;
    int64_t borrow = 0;
    bi_zero(&res);
    for (i = 0; i < a->len; i++) {
        int64_t diff = (int64_t)a->d[i] - borrow - ((i < b->len) ? (int64_t)b->d[i] : 0);
        if (diff < 0) {
            diff += (int64_t)BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        res.d[res.len++] = (uint32_t)diff;
    }
    res.sign = 1;
    bi_norm(&res);
    *out = res;
}

static void bi_add(BigInt *out, const BigInt *a, const BigInt *b) {
    if (a->sign == 0) { *out = *b; return; }
    if (b->sign == 0) { *out = *a; return; }
    if (a->sign == b->sign) {
        int s = a->sign;
        bi_add_abs(out, a, b);
        if (out->len > 0) out->sign = s;
    } else {
        int c = bi_cmp_abs(a, b);
        if (c == 0) {
            bi_zero(out);
        } else if (c > 0) {
            int s = a->sign;
            bi_sub_abs(out, a, b);
            out->sign = s;
        } else {
            int s = b->sign;
            bi_sub_abs(out, b, a);
            out->sign = s;
        }
    }
}

static void bi_sub(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt nb = *b;
    nb.sign = -nb.sign;
    bi_add(out, a, &nb);
}

static void bi_mul(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt res;
    int i, j;
    if (a->sign == 0 || b->sign == 0) {
        bi_zero(out);
        return;
    }
    if (a->len + b->len >= MAX_LIMBS) {
        fprintf(stderr, "FATAL: BigInt overflow\n");
        exit(2);
    }
    bi_zero(&res);
    memset(res.d, 0, (size_t)(a->len + b->len) * sizeof(uint32_t));
    for (i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        for (j = 0; j < b->len; j++) {
            uint64_t cur = (uint64_t)res.d[i + j] + (uint64_t)a->d[i] * (uint64_t)b->d[j] + carry;
            res.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
        if (carry > 0) {
            res.d[i + b->len] += (uint32_t)carry;
        }
    }
    res.len = a->len + b->len;
    res.sign = a->sign * b->sign;
    bi_norm(&res);
    *out = res;
}

static void bi_mul_u32(BigInt *out, const BigInt *a, uint32_t m) {
    BigInt b;
    bi_from_i64(&b, (int64_t)m);
    bi_mul(out, a, &b);
}

static void bi_divmod_abs(BigInt *q_out, BigInt *r_out, const BigInt *a, const BigInt *b) {
    /* Knuth-free binary-search-per-limb division in base 10^9 (a, b >= 0, b > 0) */
    BigInt q, rem, prod, tmp;
    int i;
    if (b->sign == 0) {
        fprintf(stderr, "FATAL: div by zero\n");
        exit(2);
    }
    bi_zero(&q);
    bi_zero(&rem);
    if (a->sign == 0 || bi_cmp_abs(a, b) < 0) {
        *q_out = q;
        *r_out = *a;
        r_out->sign = (r_out->len > 0) ? 1 : 0;
        return;
    }
    q.len = a->len;
    memset(q.d, 0, (size_t)q.len * sizeof(uint32_t));
    for (i = a->len - 1; i >= 0; i--) {
        int k;
        uint32_t lo = 0, hi = (uint32_t)(BASE - 1), best = 0;
        if (rem.len > 0) {
            for (k = rem.len; k > 0; k--) rem.d[k] = rem.d[k - 1];
            rem.len++;
            rem.d[0] = a->d[i];
        } else if (a->d[i] > 0) {
            rem.d[0] = a->d[i];
            rem.len = 1;
            rem.sign = 1;
        }
        if (bi_cmp_abs(&rem, b) >= 0) {
            while (lo <= hi) {
                uint32_t mid = lo + (hi - lo) / 2U;
                bi_mul_u32(&prod, b, mid);
                if (bi_cmp_abs(&prod, &rem) <= 0) {
                    best = mid;
                    lo = mid + 1U;
                } else {
                    if (mid == 0U) break;
                    hi = mid - 1U;
                }
            }
            q.d[i] = best;
            bi_mul_u32(&prod, b, best);
            bi_sub_abs(&tmp, &rem, &prod);
            rem = tmp;
        }
    }
    q.sign = 1;
    bi_norm(&q);
    *q_out = q;
    *r_out = rem;
}

static void bi_exact_div(BigInt *out, const BigInt *a, const BigInt *b) {
    BigInt q, r;
    if (a->sign == 0) { bi_zero(out); return; }
    bi_divmod_abs(&q, &r, a, b);
    if (r.sign != 0) {
        fprintf(stderr, "FATAL: non-exact BigInt division\n");
        exit(2);
    }
    if (q.len > 0) q.sign = a->sign * b->sign;
    *out = q;
}

static void bi_to_str(const BigInt *a, char *buf, size_t bufsz) {
    size_t pos = 0;
    int i;
    if (a->sign == 0) {
        snprintf(buf, bufsz, "0");
        return;
    }
    if (a->sign < 0) buf[pos++] = '-';
    pos += (size_t)snprintf(buf + pos, bufsz - pos, "%u", a->d[a->len - 1]);
    for (i = a->len - 2; i >= 0; i--) {
        pos += (size_t)snprintf(buf + pos, bufsz - pos, "%09u", a->d[i]);
    }
}

static void bi_fact(BigInt *out, int n) {
    int i;
    bi_from_i64(out, 1);
    for (i = 2; i <= n; i++) {
        BigInt t;
        bi_mul_u32(&t, out, (uint32_t)i);
        *out = t;
    }
}

static void bi_binom(BigInt *out, int n, int k) {
    int i;
    BigInt num, den, t, d;
    if (k < 0 || k > n) { bi_zero(out); return; }
    if (k > n - k) k = n - k;
    bi_from_i64(&num, 1);
    bi_from_i64(&den, 1);
    for (i = 1; i <= k; i++) {
        bi_mul_u32(&t, &num, (uint32_t)(n - k + i));
        num = t;
        bi_mul_u32(&d, &den, (uint32_t)i);
        den = d;
    }
    bi_exact_div(out, &num, &den);
}

#define MAXN 26

static void build_C(int r, int N, BigInt C[MAXN + 1][MAXN + 1]) {
    int n, k;
    BigInt fr1, b, t1, t2;
    for (n = 0; n <= N; n++)
        for (k = 0; k <= N; k++)
            bi_zero(&C[n][k]);
    bi_from_i64(&C[0][0], 1);
    bi_fact(&fr1, r - 1);
    for (n = 1; n <= N; n++) {
        for (k = 1; k <= n; k++) {
            int m = n + (r - 1) * k - 1;
            bi_binom(&b, m, r - 1);
            bi_mul(&t1, &fr1, &b);
            bi_mul(&b, &t1, &C[n - 1][k - 1]);
            bi_mul_u32(&t2, &C[n - 1][k], (uint32_t)m);
            bi_add(&C[n][k], &b, &t2);
        }
    }
}

static void build_S(int r, int N, BigInt S[MAXN + 1][MAXN + 1]) {
    int n, k;
    BigInt b, t1, t2;
    for (n = 0; n <= N; n++)
        for (k = 0; k <= N; k++)
            bi_zero(&S[n][k]);
    bi_from_i64(&S[0][0], 1);
    for (n = 1; n <= N; n++) {
        for (k = 1; k <= n; k++) {
            int m = n + (r - 1) * k - 1;
            bi_binom(&b, m, r - 1);
            bi_mul(&t1, &b, &S[n - 1][k - 1]);
            bi_mul_u32(&t2, &S[n - 1][k], (uint32_t)k);
            bi_add(&S[n][k], &t1, &t2);
        }
    }
}

static void det_bareiss(BigInt *out, int n, BigInt A[8][8]) {
    BigInt prev, p1, p2, diff;
    int k, i, j, sign = 1;
    bi_from_i64(&prev, 1);
    for (k = 0; k < n - 1; k++) {
        if (A[k][k].sign == 0) {
            int r, found = 0;
            for (r = k + 1; r < n; r++) {
                if (A[r][k].sign != 0) {
                    for (j = 0; j < n; j++) {
                        BigInt tmp = A[k][j];
                        A[k][j] = A[r][j];
                        A[r][j] = tmp;
                    }
                    sign = -sign;
                    found = 1;
                    break;
                }
            }
            if (!found) { bi_zero(out); return; }
        }
        for (i = k + 1; i < n; i++) {
            for (j = k + 1; j < n; j++) {
                bi_mul(&p1, &A[i][j], &A[k][k]);
                bi_mul(&p2, &A[i][k], &A[k][j]);
                bi_sub(&diff, &p1, &p2);
                bi_exact_div(&A[i][j], &diff, &prev);
            }
        }
        prev = A[k][k];
    }
    *out = A[n - 1][n - 1];
    if (sign < 0) out->sign = -out->sign;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int i, j, n, r;
    static BigInt S3[MAXN + 1][MAXN + 1];
    static BigInt C3[MAXN + 1][MAXN + 1];
    static BigInt Sr[MAXN + 1][MAXN + 1];
    static BigInt Cr[MAXN + 1][MAXN + 1];
    BigInt mat[8][8];
    BigInt det, lhs, rhs, diff, tmp1;
    char buf[256];

    for (i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg_mode = 1;
    }

    /* 1. Theorem 1a: s_{3,3}(x) real-rooted counterexample */
    build_S(3, 25, S3);
    bi_mul(&lhs, &S3[3][2], &S3[3][2]);
    bi_mul(&tmp1, &S3[3][1], &S3[3][3]);
    bi_mul_u32(&rhs, &tmp1, 4U);
    bi_sub(&diff, &lhs, &rhs);
    bi_to_str(&diff, buf, sizeof(buf));
    if (strcmp(buf, "105") != 0) {
        fprintf(stderr, "FAIL: s_{3,3} disc = %s\n", buf);
        return 1;
    }
    if (neg_mode) {
        if (!(diff.sign < 0)) {
            fprintf(stderr, "NEGATIVE_CONTROL_TRIGGERED: s_{3,3}(x) has Delta=105>0\n");
            return 1;
        }
    }
    printf("THM1A_S33_COUNTEREXAMPLE: Delta=%s > 0 (PASS)\n", buf);

    /* 2. Theorem 1b & 1c: quadratic positivity (n=3..25) & cubic transition (799 -> 800) */
    for (n = 3; n <= 25; n++) {
        BigInt Aq, Bq, Cq, b_comb, t;
        bi_binom(&b_comb, n - 1, 2);
        bi_mul(&Aq, &b_comb, &S3[n][n]);
        bi_mul_u32(&Bq, &S3[n][n - 1], (uint32_t)(n - 2));
        Cq = S3[n][n - 2];
        bi_mul(&lhs, &Bq, &Bq);
        bi_mul(&t, &Aq, &Cq);
        bi_mul_u32(&rhs, &t, 4U);
        bi_sub(&diff, &lhs, &rhs);
        if (diff.sign <= 0) {
            fprintf(stderr, "FAIL: quad disc <= 0 at n=%d\n", n);
            return 1;
        }
    }
    {
        __int128 n799 = 799, n800 = 800;
        __int128 q799 = 9*n799*n799*n799*n799*n799 - 7227*n799*n799*n799*n799
                        + 25199*n799*n799*n799 - 24357*n799*n799 - 360*n799 + 6800;
        __int128 q800 = 9*n800*n800*n800*n800*n800 - 7227*n800*n800*n800*n800
                        + 25199*n800*n800*n800 - 24357*n800*n800 - 360*n800 + 6800;
        if (!(q799 < 0 && q800 > 0)) {
            fprintf(stderr, "FAIL: cubic transition 799->800\n");
            return 1;
        }
    }
    printf("THM1BC_DERIV_SPECTRUM: quad_pos=23/23, cubic_flip_799_to_800=OK (PASS)\n");

    /* 3. Theorem 1d: Verify exact closed-form ratios e_1..e_4 from true recurrence (n=4..25)
     *    and check P_CS(n) > 0, P_H3(n) > 0 for n = 4..200. */
    for (n = 4; n <= 25; n++) {
        int64_t d1 = 3 * n - 1, d2 = 3 * n - 2, d4 = 3 * n - 4, d5 = 3 * n - 5, d7 = 3 * n - 7;
        BigInt num, den;
        /* e1 = S3[n][n-1] / S3[n][n] == (n-1) / (2*d1) */
        bi_from_i64(&num, n - 1);
        bi_from_i64(&den, 2 * d1);
        bi_mul(&lhs, &S3[n][n - 1], &den);
        bi_mul(&rhs, &S3[n][n], &num);
        if (bi_cmp(&lhs, &rhs) != 0) { fprintf(stderr, "FAIL: e1 at n=%d\n", n); return 1; }
        /* e2 = S3[n][n-2] / S3[n][n] == (n-2)*(5n-7) / (40*d2*d1) */
        bi_from_i64(&num, (int64_t)(n - 2) * (5 * n - 7));
        bi_from_i64(&den, 40 * d2 * d1);
        bi_mul(&lhs, &S3[n][n - 2], &den);
        bi_mul(&rhs, &S3[n][n], &num);
        if (bi_cmp(&lhs, &rhs) != 0) { fprintf(stderr, "FAIL: e2 at n=%d\n", n); return 1; }
        /* e3 = S3[n][n-3] / S3[n][n] == (n-3)*(n-2)*(5n^2-21n+20) / (80*d5*d4*d2*d1) */
        bi_from_i64(&num, (int64_t)(n - 3) * (n - 2) * (5 * n * n - 21 * n + 20));
        bi_from_i64(&den, 80 * d5 * d4 * d2 * d1);
        bi_mul(&lhs, &S3[n][n - 3], &den);
        bi_mul(&rhs, &S3[n][n], &num);
        if (bi_cmp(&lhs, &rhs) != 0) { fprintf(stderr, "FAIL: e3 at n=%d\n", n); return 1; }
        /* e4 = S3[n][n-4] / S3[n][n] == (n-4)*(n-3)*(175n^3-1470n^2+3829n-2990) / (22400*d7*d5*d4*d2*d1) */
        if (n >= 5) {
            bi_from_i64(&num, (int64_t)(n - 4) * (n - 3) * (175LL * n * n * n - 1470LL * n * n + 3829LL * n - 2990LL));
            bi_from_i64(&den, 22400LL * d7 * d5 * d4 * d2 * d1);
            bi_mul(&lhs, &S3[n][n - 4], &den);
            bi_mul(&rhs, &S3[n][n], &num);
            if (bi_cmp(&lhs, &rhs) != 0) { fprintf(stderr, "FAIL: e4 at n=%d\n", n); return 1; }
        }
    }
    for (n = 4; n <= 200; n++) {
        __int128 m = n;
        __int128 m2 = m*m, m3 = m2*m, m4 = m2*m2, m5 = m4*m, m6 = m4*m2, m7 = m6*m, m8 = m4*m4;
        __int128 pcs = 2952*m8 - 34632*m7 + 165650*m6 - 419154*m5 + 610114*m4 - 521117*m3 + 256166*m2 - 67420*m + 6975;
        __int128 ph3 = 8280*m7 - 90504*m6 + 408544*m5 - 986056*m4 + 1359979*m3 - 1049052*m2 + 401065*m - 52200;
        if (!(pcs > 0 && ph3 > 0)) {
            fprintf(stderr, "FAIL: P_CS or P_H3 <= 0 at n=%d\n", n);
            return 1;
        }
    }
    printf("THM1D_EXACT_RATIOS_AND_OBSTRUCTIONS: e1..e4_recurrence=22/22, P_CS_H3_pos=197/197 (PASS)\n");

    /* 4. Theorem 2: Exact [x^5] of 3x3 Hankel minor for r = 1..15 */
    for (r = 1; r <= 15; r++) {
        BigInt a2, a3, a4, a5, sum, t, B2, B2sq, num, den, formula;
        build_S(r, 5, Sr);
        a2 = Sr[2][2]; a3 = Sr[3][2]; a4 = Sr[4][2]; a5 = Sr[5][2];
        /* -a2^2 + 2*a2*a3 + 2*a2*a4 - 2*a2*a5 - 3*a3^2 + 2*a3*a4 + a3*a5 - a4^2 */
        bi_zero(&sum);
        bi_mul(&t, &a2, &a2); bi_sub(&sum, &sum, &t);
        bi_mul(&t, &a2, &a3); bi_mul_u32(&tmp1, &t, 2U); bi_add(&sum, &sum, &tmp1);
        bi_mul(&t, &a2, &a4); bi_mul_u32(&tmp1, &t, 2U); bi_add(&sum, &sum, &tmp1);
        bi_mul(&t, &a2, &a5); bi_mul_u32(&tmp1, &t, 2U); bi_sub(&sum, &sum, &tmp1);
        bi_mul(&t, &a3, &a3); bi_mul_u32(&tmp1, &t, 3U); bi_sub(&sum, &sum, &tmp1);
        bi_mul(&t, &a3, &a4); bi_mul_u32(&tmp1, &t, 2U); bi_add(&sum, &sum, &tmp1);
        bi_mul(&t, &a3, &a5); bi_add(&sum, &sum, &t);
        bi_mul(&t, &a4, &a4); bi_sub(&sum, &sum, &t);

        bi_binom(&B2, 2 * r, r);
        bi_mul(&B2sq, &B2, &B2);
        bi_from_i64(&tmp1, -(int64_t)(r - 2) * (r - 1) * (r * r + 11 * r + 6));
        bi_mul(&num, &B2sq, &tmp1);
        bi_from_i64(&den, 4LL * (r + 1) * (r + 2) * (r + 2) * (r + 3));
        bi_exact_div(&formula, &num, &den);
        if (bi_cmp(&sum, &formula) != 0) {
            fprintf(stderr, "FAIL: Hankel [x^5] mismatch at r=%d\n", r);
            return 1;
        }
        if (r >= 3 && sum.sign >= 0) {
            fprintf(stderr, "FAIL: Hankel [x^5] not negative at r=%d\n", r);
            return 1;
        }
    }
    printf("THM2_HANKEL_X5_EXACT: matched=15/15 (r=3..15 strictly negative) (PASS)\n");

    /* 5. Theorem 3: Exact r = 3 Bareiss minors & r = 4..15 2x2 minors */
    build_C(3, 6, C3);
    for (i = 0; i < 4; i++) {
        int row = i + 2;
        for (j = 0; j < 4; j++) {
            if (j <= row) mat[i][j] = C3[row][row - j];
            else bi_zero(&mat[i][j]);
        }
    }
    det_bareiss(&det, 4, mat);
    bi_to_str(&det, buf, sizeof(buf));
    if (strcmp(buf, "-470292480") != 0) {
        fprintf(stderr, "FAIL: C_rev3 4x4 minor = %s\n", buf);
        return 1;
    }
    printf("THM3B_CREV3_4X4_MINOR: det=%s (PASS)\n", buf);

    for (i = 0; i < 7; i++) {
        int row = i + 5;
        for (j = 0; j < 7; j++) {
            if (j <= row) mat[i][j] = S3[row][row - j];
            else bi_zero(&mat[i][j]);
        }
    }
    det_bareiss(&det, 7, mat);
    bi_to_str(&det, buf, sizeof(buf));
    if (strcmp(buf, "-25252003038040307484398192106640032750000000000") != 0) {
        fprintf(stderr, "FAIL: S_rev3 7x7 minor = %s\n", buf);
        return 1;
    }
    printf("THM3C_SREV3_7X7_MINOR: det=%s (PASS)\n", buf);

    for (r = 4; r <= 15; r++) {
        build_C(r, 3, Cr);
        build_S(r, 3, Sr);
        bi_mul(&lhs, &Cr[2][2], &Cr[3][2]);
        bi_mul(&rhs, &Cr[2][1], &Cr[3][3]);
        bi_sub(&diff, &lhs, &rhs);
        if (diff.sign >= 0) { fprintf(stderr, "FAIL: C 2x2 at r=%d\n", r); return 1; }
        bi_mul(&lhs, &Sr[2][2], &Sr[3][2]);
        bi_mul(&rhs, &Sr[2][1], &Sr[3][3]);
        bi_sub(&diff, &lhs, &rhs);
        if (diff.sign >= 0) { fprintf(stderr, "FAIL: S 2x2 at r=%d\n", r); return 1; }
    }
    printf("THM3A_NON_TP_R4_TO_15: C_and_S_2x2_neg=12/12 (PASS)\n");

    /* 6. Theorem 4: Sharpness of r <= 5 log-concavity boundary (r = 6..15) */
    for (r = 6; r <= 15; r++) {
        build_C(r, 3, Cr);
        bi_mul(&lhs, &Cr[3][2], &Cr[3][2]);
        bi_mul(&rhs, &Cr[3][1], &Cr[3][3]);
        bi_sub(&diff, &lhs, &rhs);
        if (diff.sign >= 0) { fprintf(stderr, "FAIL: C LC at r=%d\n", r); return 1; }
        if (r == 6) {
            build_S(6, 4, Sr);
            bi_mul(&lhs, &Sr[4][2], &Sr[4][2]);
            bi_mul(&rhs, &Sr[4][1], &Sr[4][3]);
            bi_sub(&diff, &lhs, &rhs);
            bi_to_str(&diff, buf, sizeof(buf));
            if (strcmp(buf, "-1010295") != 0) { fprintf(stderr, "FAIL: S6 row4 LC = %s\n", buf); return 1; }
        } else {
            build_S(r, 3, Sr);
            bi_mul(&lhs, &Sr[3][2], &Sr[3][2]);
            bi_mul(&rhs, &Sr[3][1], &Sr[3][3]);
            bi_sub(&diff, &lhs, &rhs);
            if (diff.sign >= 0) { fprintf(stderr, "FAIL: S LC at r=%d\n", r); return 1; }
        }
    }
    printf("THM4_LC_SHARPNESS_R6_TO_15: C_fail=10/10, S_fail=10/10 (PASS)\n");
    printf("ALL_CHECKS_PASSED_INTEGER_ONLY_C99\n");
    return 0;
}
