/*
 * Integer-Only ISO C99 Verifier
 * Target: F. Orabona, "Leave-One-Out Testing by Betting",
 *         arXiv:2612.40567v1 (Dec 2026, math.ST), open question of Section 7 (after Theorem 11) and Section 10 (Limitations).
 *
 * Byte-identical stdout and FNV1A_64 digest with the Python verifier.
 * Pure integer arithmetic (signed base-10^9 BigInt + exact BigRat); strictly integer-only.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---------------- Exact Signed BigInt (base 10^9, up to 24 limbs = 717 bits) ---------------- */
#define BI_BASE 1000000000U
#define BI_MAX 28

typedef struct {
    int sign; /* -1, 0, +1 */
    int len;
    uint32_t d[BI_MAX];
} BigInt;

static void bi_norm(BigInt *a) {
    while (a->len > 0 && a->d[a->len - 1] == 0) {
        a->len--;
    }
    if (a->len == 0) {
        a->sign = 0;
    }
}

static BigInt bi_from_i64(int64_t v) {
    BigInt r;
    memset(&r, 0, sizeof(r));
    if (v == 0) {
        return r;
    }
    uint64_t av;
    if (v < 0) {
        r.sign = -1;
        av = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        r.sign = 1;
        av = (uint64_t)v;
    }
    while (av > 0) {
        r.d[r.len++] = (uint32_t)(av % BI_BASE);
        av /= BI_BASE;
    }
    return r;
}

static int bi_cmp_abs(const BigInt *a, const BigInt *b) {
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (int i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BigInt *a, const BigInt *b) {
    if (a->sign != b->sign) return (a->sign < b->sign) ? -1 : 1;
    if (a->sign == 0) return 0;
    int c = bi_cmp_abs(a, b);
    return (a->sign > 0) ? c : -c;
}

static BigInt bi_neg(BigInt a) {
    a.sign = -a.sign;
    return a;
}

static BigInt bi_abs(BigInt a) {
    if (a.sign < 0) a.sign = 1;
    return a;
}

static BigInt bi_add_abs(const BigInt *a, const BigInt *b) {
    BigInt r;
    memset(&r, 0, sizeof(r));
    int n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    for (int i = 0; i < n || carry; ++i) {
        uint64_t s = carry;
        if (i < a->len) s += a->d[i];
        if (i < b->len) s += b->d[i];
        r.d[i] = (uint32_t)(s % BI_BASE);
        carry = s / BI_BASE;
        r.len = i + 1;
    }
    r.sign = (r.len > 0) ? 1 : 0;
    return r;
}

/* assumes |a| >= |b| */
static BigInt bi_sub_abs(const BigInt *a, const BigInt *b) {
    BigInt r;
    memset(&r, 0, sizeof(r));
    int64_t borrow = 0;
    for (int i = 0; i < a->len; ++i) {
        int64_t diff = (int64_t)a->d[i] - (i < b->len ? (int64_t)b->d[i] : 0) - borrow;
        if (diff < 0) {
            diff += (int64_t)BI_BASE;
            borrow = 1;
        } else {
            borrow = 0;
        }
        r.d[i] = (uint32_t)diff;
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
    if (c == 0) return bi_from_i64(0);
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
    BigInt r;
    memset(&r, 0, sizeof(r));
    if (a->sign == 0 || b->sign == 0) return r;
    uint64_t tmp[BI_MAX];
    memset(tmp, 0, sizeof(tmp));
    for (int i = 0; i < a->len; ++i) {
        uint64_t carry = 0;
        for (int j = 0; j < b->len; ++j) {
            uint64_t cur = tmp[i + j] + (uint64_t)a->d[i] * (uint64_t)b->d[j] + carry;
            tmp[i + j] = cur % BI_BASE;
            carry = cur / BI_BASE;
        }
        int k = i + b->len;
        while (carry > 0) {
            uint64_t cur = tmp[k] + carry;
            tmp[k] = cur % BI_BASE;
            carry = cur / BI_BASE;
            k++;
        }
    }
    int maxlen = a->len + b->len;
    if (maxlen > BI_MAX) maxlen = BI_MAX;
    for (int i = 0; i < maxlen; ++i) r.d[i] = (uint32_t)tmp[i];
    r.len = maxlen;
    r.sign = a->sign * b->sign;
    bi_norm(&r);
    return r;
}

static BigInt bi_mul_u32(const BigInt *a, uint32_t m) {
    BigInt b = bi_from_i64((int64_t)m);
    return bi_mul(a, &b);
}

static BigInt bi_divmod_abs(const BigInt *a, const BigInt *b, BigInt *rem_out) {
    BigInt q, rem;
    memset(&q, 0, sizeof(q));
    memset(&rem, 0, sizeof(rem));
    if (bi_cmp_abs(a, b) < 0) {
        if (rem_out) { *rem_out = bi_abs(*a); }
        return q;
    }
    for (int i = a->len - 1; i >= 0; --i) {
        /* rem = rem * BI_BASE + a->d[i] */
        if (rem.len > 0) {
            for (int k = rem.len; k > 0; --k) rem.d[k] = rem.d[k - 1];
            rem.len++;
        }
        rem.d[0] = a->d[i];
        if (rem.len == 0 && a->d[i] > 0) rem.len = 1;
        rem.sign = (rem.len > 0) ? 1 : 0;
        bi_norm(&rem);
        /* binary search for digit in [0, BI_BASE - 1] */
        uint32_t lo = 0, hi = BI_BASE - 1, ans = 0;
        while (lo <= hi) {
            uint32_t mid = lo + (hi - lo) / 2;
            BigInt prod = bi_mul_u32(b, mid);
            int c = bi_cmp_abs(&prod, &rem);
            if (c <= 0) {
                ans = mid;
                lo = mid + 1;
            } else {
                if (mid == 0) break;
                hi = mid - 1;
            }
        }
        q.d[i] = ans;
        if (ans > 0) {
            BigInt prod = bi_mul_u32(b, ans);
            rem = bi_sub_abs(&rem, &prod);
        }
    }
    q.len = a->len;
    q.sign = 1;
    bi_norm(&q);
    if (rem_out) *rem_out = rem;
    return q;
}

static BigInt bi_gcd(BigInt a, BigInt b) {
    a = bi_abs(a);
    b = bi_abs(b);
    while (b.sign != 0) {
        BigInt rem;
        (void)bi_divmod_abs(&a, &b, &rem);
        a = b;
        b = rem;
    }
    return a;
}

/* ---------------- Exact BigRat ---------------- */
typedef struct {
    BigInt num;
    BigInt den; /* always > 0 */
} BigRat;

static BigRat br_norm(BigInt n, BigInt d) {
    if (d.sign < 0) {
        n = bi_neg(n);
        d = bi_neg(d);
    }
    if (n.sign == 0) {
        BigRat r;
        r.num = bi_from_i64(0);
        r.den = bi_from_i64(1);
        return r;
    }
    BigInt g = bi_gcd(n, d);
    BigInt one = bi_from_i64(1);
    if (bi_cmp(&g, &one) > 0) {
        int ns = n.sign;
        BigInt an = bi_abs(n);
        n = bi_divmod_abs(&an, &g, NULL);
        n.sign = ns;
        d = bi_divmod_abs(&d, &g, NULL);
    }
    BigRat r;
    r.num = n;
    r.den = d;
    return r;
}

static BigRat br_from_i64(int64_t n, int64_t d) {
    return br_norm(bi_from_i64(n), bi_from_i64(d));
}

static int br_cmp(const BigRat *a, const BigRat *b) {
    BigInt lhs = bi_mul(&a->num, &b->den);
    BigInt rhs = bi_mul(&b->num, &a->den);
    return bi_cmp(&lhs, &rhs);
}

static BigRat br_add(const BigRat *a, const BigRat *b) {
    BigInt t1 = bi_mul(&a->num, &b->den);
    BigInt t2 = bi_mul(&b->num, &a->den);
    BigInt n = bi_add(&t1, &t2);
    BigInt d = bi_mul(&a->den, &b->den);
    return br_norm(n, d);
}

static BigRat br_sub(const BigRat *a, const BigRat *b) {
    BigInt t1 = bi_mul(&a->num, &b->den);
    BigInt t2 = bi_mul(&b->num, &a->den);
    BigInt n = bi_sub(&t1, &t2);
    BigInt d = bi_mul(&a->den, &b->den);
    return br_norm(n, d);
}

static BigRat br_mul(const BigRat *a, const BigRat *b) {
    BigInt n = bi_mul(&a->num, &b->num);
    BigInt d = bi_mul(&a->den, &b->den);
    return br_norm(n, d);
}

static BigRat br_div(const BigRat *a, const BigRat *b) {
    BigInt n = bi_mul(&a->num, &b->den);
    BigInt d = bi_mul(&a->den, &b->num);
    return br_norm(n, d);
}

/* ---------------- Exact Polynomial over BigInt ---------------- */
#define POLY_MAX 45

typedef struct {
    int len;
    BigInt c[POLY_MAX];
} Poly;

static void poly_trim(Poly *p) {
    while (p->len > 1 && p->c[p->len - 1].sign == 0) p->len--;
}

static Poly poly_zero(void) {
    Poly p;
    p.len = 1;
    p.c[0] = bi_from_i64(0);
    return p;
}

static Poly poly_from_arr(const int64_t *arr, int n) {
    Poly p;
    p.len = n;
    for (int i = 0; i < n; ++i) p.c[i] = bi_from_i64(arr[i]);
    poly_trim(&p);
    return p;
}

static Poly poly_add(const Poly *a, const Poly *b) {
    Poly r;
    int n = (a->len > b->len) ? a->len : b->len;
    r.len = n;
    for (int i = 0; i < n; ++i) {
        BigInt va = (i < a->len) ? a->c[i] : bi_from_i64(0);
        BigInt vb = (i < b->len) ? b->c[i] : bi_from_i64(0);
        r.c[i] = bi_add(&va, &vb);
    }
    poly_trim(&r);
    return r;
}

static Poly poly_sub(const Poly *a, const Poly *b) {
    Poly r;
    int n = (a->len > b->len) ? a->len : b->len;
    r.len = n;
    for (int i = 0; i < n; ++i) {
        BigInt va = (i < a->len) ? a->c[i] : bi_from_i64(0);
        BigInt vb = (i < b->len) ? b->c[i] : bi_from_i64(0);
        r.c[i] = bi_sub(&va, &vb);
    }
    poly_trim(&r);
    return r;
}

static Poly poly_mul(const Poly *a, const Poly *b) {
    Poly r;
    int n = a->len + b->len - 1;
    r.len = n;
    for (int i = 0; i < n; ++i) r.c[i] = bi_from_i64(0);
    for (int i = 0; i < a->len; ++i) {
        if (a->c[i].sign == 0) continue;
        for (int j = 0; j < b->len; ++j) {
            if (b->c[j].sign == 0) continue;
            BigInt pr = bi_mul(&a->c[i], &b->c[j]);
            r.c[i + j] = bi_add(&r.c[i + j], &pr);
        }
    }
    poly_trim(&r);
    return r;
}

static Poly poly_scale_bi(const Poly *a, const BigInt *s) {
    Poly r;
    r.len = a->len;
    for (int i = 0; i < a->len; ++i) r.c[i] = bi_mul(&a->c[i], s);
    poly_trim(&r);
    return r;
}

static Poly poly_scale_i64(const Poly *a, int64_t s) {
    BigInt bs = bi_from_i64(s);
    return poly_scale_bi(a, &bs);
}

static Poly poly_pow(const Poly *a, int k) {
    int64_t one[1] = {1};
    Poly r = poly_from_arr(one, 1);
    for (int i = 0; i < k; ++i) r = poly_mul(&r, a);
    return r;
}

/* ---------------- ZDrand exact rational evaluator ---------------- */
static void zd_T_and_wealth(const BigRat *c, int n, const BigRat *alpha,
                            BigRat *T_out, BigRat *aW_out, BigRat *psi_out) {
    BigRat zero = br_from_i64(0, 1);
    BigRat one = br_from_i64(1, 1);
    BigRat inv_alpha_m1 = br_sub(&(BigRat){alpha->den, alpha->num}, &one);
    BigRat W = one;

    for (int i = 0; i < n; ++i) {
        BigRat oth[10];
        int k = 0;
        for (int j = 0; j < n; ++j) {
            if (j != i) oth[k++] = c[j];
        }
        BigRat M_i = oth[0];
        for (int j = 1; j < k; ++j) {
            if (br_cmp(&oth[j], &M_i) > 0) M_i = oth[j];
        }
        /* elementary symmetric polynomials of oth[0..k-1] */
        BigRat e[11];
        e[0] = one;
        int elen = 1;
        for (int j = 0; j < k; ++j) {
            BigRat ne[11];
            for (int d = 0; d <= elen; ++d) ne[d] = zero;
            for (int d = 0; d < elen; ++d) {
                ne[d] = br_add(&ne[d], &e[d]);
                BigRat pr = br_mul(&e[d], &oth[j]);
                ne[d + 1] = br_add(&ne[d + 1], &pr);
            }
            elen++;
            for (int d = 0; d < elen; ++d) e[d] = ne[d];
        }
        BigRat ai = zero;
        for (int d = 0; d < elen; ++d) {
            BigRat dv = br_from_i64(d + 1, 1);
            BigRat tm = br_div(&e[d], &dv);
            ai = br_add(&ai, &tm);
        }
        BigRat bet;
        if (br_cmp(&M_i, &zero) <= 0) {
            bet = ai;
        } else {
            BigRat invB = br_div(&one, &M_i);
            BigRat s = zero;
            BigRat pw = invB;
            for (int d = 0; d < elen; ++d) {
                BigRat dv = br_from_i64(d + 1, 1);
                BigRat tm = br_mul(&e[d], &pw);
                tm = br_div(&tm, &dv);
                if (d % 2 == 0) s = br_add(&s, &tm);
                else s = br_sub(&s, &tm);
                pw = br_mul(&pw, &invB);
            }
            BigRat en = br_mul(&inv_alpha_m1, &s);
            bet = (br_cmp(&ai, &en) <= 0) ? ai : en;
        }
        BigRat gain = br_mul(&c[i], &bet);
        W = br_add(&W, &gain);
    }
    *aW_out = br_mul(alpha, &W);
    *psi_out = (br_cmp(aW_out, &one) < 0) ? *aW_out : one;

    /* T_{bin+}(c) */
    int idx_max = 0;
    for (int i = 1; i < n; ++i) {
        if (br_cmp(&c[i], &c[idx_max]) > 0) idx_max = i;
    }
    BigRat M = c[idx_max];
    if (br_cmp(&M, &zero) <= 0) {
        *T_out = one;
        return;
    }
    BigRat oth[10];
    int k = 0;
    for (int j = 0; j < n; ++j) if (j != idx_max) oth[k++] = c[j];
    BigRat e[11];
    e[0] = one;
    int elen = 1;
    for (int j = 0; j < k; ++j) {
        BigRat ne[11];
        for (int d = 0; d <= elen; ++d) ne[d] = zero;
        for (int d = 0; d < elen; ++d) {
            ne[d] = br_add(&ne[d], &e[d]);
            BigRat pr = br_mul(&e[d], &oth[j]);
            ne[d + 1] = br_add(&ne[d + 1], &pr);
        }
        elen++;
        for (int d = 0; d < elen; ++d) e[d] = ne[d];
    }
    BigRat Ip = zero;
    BigRat In = zero;
    BigRat invM = br_div(&one, &M);
    BigRat pw = invM;
    for (int d = 0; d < elen; ++d) {
        BigRat dv = br_from_i64(d + 1, 1);
        BigRat tp = br_div(&e[d], &dv);
        Ip = br_add(&Ip, &tp);
        BigRat tn = br_mul(&e[d], &pw);
        tn = br_div(&tn, &dv);
        if (d % 2 == 0) In = br_add(&In, &tn);
        else In = br_sub(&In, &tn);
        pw = br_mul(&pw, &invM);
    }
    BigRat denom = br_add(&In, &Ip);
    *T_out = br_div(&In, &denom);
}

/* ---------------- TEST 1: Exhaustive n <= 4 weight separation ---------------- */
typedef struct { int r, s, rmax; } GKey;

static GKey global_key_arr(const int *y, int n) {
    int mx = y[0];
    for (int i = 1; i < n; ++i) if (y[i] > mx) mx = y[i];
    GKey k = {0, 0, 0};
    if (mx == 0) return k;
    int seen[8] = {0};
    int max_int = 0;
    for (int i = 0; i < n; ++i) {
        if (y[i] > 0 && y[i] < mx) {
            k.r++;
            seen[y[i]]++;
            if (y[i] > max_int) max_int = y[i];
        }
    }
    if (k.r == 0) return k;
    for (int v = 1; v < 8; ++v) if (seen[v] > 0) k.s++;
    k.rmax = seen[max_int];
    return k;
}

static int gkey_lt(GKey a, GKey b) {
    if (a.r != b.r) return a.r < b.r;
    if (a.s != b.s) return a.s < b.s;
    return a.rmax < b.rmax;
}

static int coord_le_arr(const int *u, const int *v, int n) {
    /* both u and v are already sorted nondecreasing */
    for (int i = 0; i < n; ++i) if (u[i] > v[i]) return 0;
    return 1;
}

static int get_weights(GKey gk, int neg_mode, int *w) {
    if (gk.r == 0) { w[0]=0; w[1]=0; return 1; }
    if (gk.r == 1 && gk.s == 1) { w[0]=0; w[1]=1; w[2]=0; return 1; }
    if (gk.r == 2 && gk.s == 1) { w[0]=0; w[1]=1; w[2]=0; return 1; }
    if (gk.r == 2 && gk.s == 2) { w[0]=0; w[1]=2; w[2]=3; w[3]=0; return 1; }
    if (gk.r == 3 && gk.s == 1) { w[0]=0; w[1]=1; w[2]=0; return 1; }
    if (gk.r == 3 && gk.s == 2 && gk.rmax == 1) { w[0]=0; w[1]=1; w[2]=10; w[3]=0; return 1; }
    if (gk.r == 3 && gk.s == 2 && gk.rmax == 2) {
        if (neg_mode == 1) { w[0]=0; w[1]=2; w[2]=3; w[3]=0; }
        else               { w[0]=0; w[1]=3; w[2]=4; w[3]=0; }
        return 1;
    }
    if (gk.r == 3 && gk.s == 3) { w[0]=0; w[1]=1; w[2]=10; w[3]=15; w[4]=0; return 1; }
    return 0;
}

static int t1_ok;
static int t1_pats, t1_msets;

static void t1_check_combs(const int *c, int n, int s, GKey gk, const int *w, int ec,
                           int *y, int idx, int start) {
    if (!t1_ok) return;
    if (idx == n) {
        t1_msets++;
        int ey = 0;
        for (int i = 0; i < n; ++i) ey += w[y[i]];
        if (y[n - 1] > 0 && y[n - 2] < y[n - 1] && !coord_le_arr(y, c, n)) {
            if (ey <= ec) { t1_ok = 0; return; }
        }
        if (ey == ec) {
            /* compare interior multiset {0 < x < s+1} */
            int ci[4], yi[4], cn = 0, yn = 0;
            for (int i = 0; i < n; ++i) {
                if (c[i] > 0 && c[i] < s + 1) ci[cn++] = c[i];
                if (y[i] > 0 && y[i] < s + 1) yi[yn++] = y[i];
            }
            if (cn != yn) { t1_ok = 0; return; }
            for (int i = 0; i < cn; ++i) if (ci[i] != yi[i]) { t1_ok = 0; return; }
        }
        if (ey < ec && !gkey_lt(global_key_arr(y, n), gk)) {
            t1_ok = 0; return;
        }
        return;
    }
    for (int v = start; v < s + 2; ++v) {
        y[idx] = v;
        t1_check_combs(c, n, s, gk, w, ec, y, idx + 1, v);
    }
}

static void t1_gen_pats(int n, int pos, int nxt, int *cur, int neg_mode) {
    if (!t1_ok) return;
    if (pos == n - 1) {
        int s = (pos > 0) ? cur[pos - 1] : 0;
        int c[5];
        for (int i = 0; i < n - 1; ++i) c[i] = cur[i];
        c[n - 1] = s + 1;
        GKey gk = global_key_arr(c, n);
        int w[6];
        if (!get_weights(gk, neg_mode, w)) { t1_ok = 0; return; }
        int ec = 0;
        for (int i = 0; i < n; ++i) ec += w[c[i]];
        t1_pats++;
        int y[5];
        t1_check_combs(c, n, s, gk, w, ec, y, 0, 0);
        return;
    }
    if (pos == 0 || cur[pos - 1] == 0) {
        cur[pos] = 0;
        t1_gen_pats(n, pos + 1, nxt, cur, neg_mode);
    }
    if (pos > 0 && cur[pos - 1] > 0) {
        cur[pos] = cur[pos - 1];
        t1_gen_pats(n, pos + 1, nxt, cur, neg_mode);
    }
    cur[pos] = nxt;
    t1_gen_pats(n, pos + 1, nxt + 1, cur, neg_mode);
}

static int run_test1(int neg_mode, int *pats_out, int *msets_out) {
    t1_ok = 1;
    t1_pats = 0;
    t1_msets = 0;
    int cur[5];
    for (int n = 2; n <= 4; ++n) {
        t1_gen_pats(n, 0, 1, cur, neg_mode);
    }
    *pats_out = t1_pats;
    *msets_out = t1_msets;
    return t1_ok;
}

/* ---------------- TEST 2: Regime 1 universal polynomials ---------------- */
static int run_test2(int neg_mode, int *deg_out, int *checks_out) {
    int64_t b_arr[2] = {1, 1};
    int64_t bp2_arr[2] = {2, 1};
    int64_t bp3_arr[2] = {3, 1};
    Poly B_p = poly_from_arr(b_arr, 2);
    Poly Bp2 = poly_from_arr(bp2_arr, 2);
    Poly Bp3 = poly_from_arr(bp3_arr, 2);
    int64_t d_arr[2], v_arr[2];
    if (neg_mode == 2) { d_arr[0]=3; d_arr[1]=1; v_arr[0]=3; v_arr[1]=3; }
    else               { d_arr[0]=11; d_arr[1]=4; v_arr[0]=11; v_arr[1]=11; }
    Poly D_p = poly_from_arr(d_arr, 2);
    Poly V_p = poly_from_arr(v_arr, 2);

    Poly BD = poly_mul(&B_p, &D_p);
    Poly BD3 = poly_scale_i64(&BD, 3);
    Poly VBp3 = poly_mul(&V_p, &Bp3);
    Poly diff_a = poly_sub(&BD3, &VBp3);
    Poly poly_a = poly_mul(&Bp2, &diff_a);
    int64_t exp_a[4] = {0, 2, 3, 1};
    if (poly_a.len != 4) return 0;
    for (int i = 0; i < 4; ++i) {
        BigInt ex = bi_from_i64(exp_a[i]);
        if (bi_cmp(&poly_a.c[i], &ex) != 0) return 0;
    }

    Poly B2 = poly_pow(&B_p, 2);
    Poly B3 = poly_pow(&B_p, 3);
    Poly B4 = poly_pow(&B_p, 4);
    Poly D2 = poly_pow(&D_p, 2);
    Poly V2 = poly_pow(&V_p, 2);
    Poly VD = poly_mul(&V_p, &D_p);
    Poly VmD = poly_sub(&V_p, &D_p);

    Poly sD2 = poly_scale_i64(&D2, 10);
    Poly sVD = poly_scale_i64(&VD, 5);
    Poly inner = poly_add(&sD2, &sVD);
    inner = poly_add(&inner, &V2);
    Poly lhs = poly_mul(&B4, &inner);

    Poly tmp1 = poly_mul(&B4, &D2);
    Poly t0 = poly_scale_i64(&tmp1, 30);
    Poly tmp2 = poly_mul(&D_p, &VmD);
    Poly tmp3 = poly_mul(&B3, &tmp2);
    Poly t1 = poly_scale_i64(&tmp3, -30);
    Poly sVD4 = poly_scale_i64(&VD, 4);
    Poly tmp4 = poly_sub(&V2, &sVD4);
    tmp4 = poly_add(&tmp4, &D2);
    Poly tmp5 = poly_mul(&B2, &tmp4);
    Poly t2 = poly_scale_i64(&tmp5, 10);
    Poly tmp6 = poly_mul(&V_p, &VmD);
    Poly tmp7 = poly_mul(&B_p, &tmp6);
    Poly t3 = poly_scale_i64(&tmp7, 15);
    Poly t4 = poly_scale_i64(&V2, 6);

    Poly rhs = poly_add(&t0, &t1);
    rhs = poly_add(&rhs, &t2);
    rhs = poly_add(&rhs, &t3);
    rhs = poly_add(&rhs, &t4);
    Poly poly_b = poly_sub(&lhs, &rhs);
    int64_t exp_b[7] = {0, 374, 1229, 1525, 880, 231, 21};
    if (poly_b.len != 7) return 0;
    for (int i = 0; i < 7; ++i) {
        BigInt ex = bi_from_i64(exp_b[i]);
        if (bi_cmp(&poly_b.c[i], &ex) != 0) return 0;
    }

    const int64_t lv[6][4] = {
        {1, 100, 100, 1},
        {1, 20, 39, 2},
        {1, 10, 91, 10},
        {1, 4, 61, 20},
        {1, 3, 201, 100},
        {9, 20, 123, 100},
    };
    int checks = 0;
    BigRat one = br_from_i64(1, 1);
    BigRat neg1 = br_from_i64(-1, 1);
    BigRat zero = br_from_i64(0, 1);
    BigRat r11 = br_from_i64(11, 1);
    BigRat r4 = br_from_i64(4, 1);
    BigRat r7 = br_from_i64(7, 1);
    for (int idx = 0; idx < 6; ++idx) {
        BigRat alpha = br_from_i64(lv[idx][0], lv[idx][1]);
        BigRat B = br_from_i64(lv[idx][2], lv[idx][3]);
        BigRat v_num = br_mul(&r11, &B);
        BigRat v_den = br_mul(&r4, &B);
        v_den = br_add(&v_den, &r7);
        BigRat v = br_div(&v_num, &v_den);
        for (int n = 5; n <= 8; ++n) {
            BigRat c[8], y1[8], y2[8];
            c[0] = neg1;
            for (int j = 1; j < n - 2; ++j) c[j] = zero;
            c[n - 2] = v; c[n - 1] = B;
            y1[0] = neg1; y1[1] = neg1;
            for (int j = 2; j < n - 3; ++j) y1[j] = zero;
            y1[n - 3] = v; y1[n - 2] = v; y1[n - 1] = B;
            for (int j = 0; j < n - 1; ++j) y2[j] = zero;
            y2[n - 1] = B;
            BigRat tc, aWc, psic, t1v, aW1, psi1, t2v, aW2, psi2;
            zd_T_and_wealth(c, n, &alpha, &tc, &aWc, &psic);
            zd_T_and_wealth(y1, n, &alpha, &t1v, &aW1, &psi1);
            zd_T_and_wealth(y2, n, &alpha, &t2v, &aW2, &psi2);
            if (!(br_cmp(&t1v, &t2v) < 0 && br_cmp(&t2v, &alpha) < 0 && br_cmp(&alpha, &tc) < 0)) return 0;
            if (!(br_cmp(&psic, &one) < 0 && br_cmp(&psi1, &one) == 0 && br_cmp(&psi2, &one) == 0)) return 0;
            if (!(br_cmp(&aW1, &one) > 0 && br_cmp(&aW2, &one) > 0)) return 0;
            checks++;
        }
    }
    *deg_out = poly_b.len - 1;
    *checks_out = checks;
    return 1;
}

/* ---------------- TEST 3: Regime 2 universal Mobius-Bernstein ---------------- */
static void get_60_Ip_In(const Poly others[4], const Poly *D_p, const Poly *B_p, Poly *Ip_out, Poly *In_out) {
    Poly E[5];
    int64_t one_a[1] = {1};
    E[0] = poly_from_arr(one_a, 1);
    int elen = 1;
    for (int idx = 0; idx < 4; ++idx) {
        Poly nE[5];
        for (int k = 0; k <= elen; ++k) nE[k] = poly_zero();
        for (int k = 0; k < elen; ++k) {
            Poly a1 = poly_mul(&E[k], D_p);
            nE[k] = poly_add(&nE[k], &a1);
            Poly a2 = poly_mul(&E[k], &others[idx]);
            nE[k + 1] = poly_add(&nE[k + 1], &a2);
        }
        elen++;
        for (int k = 0; k < elen; ++k) E[k] = nE[k];
    }
    const int64_t mults[5] = {60, 30, 20, 15, 12};
    Poly Ip = poly_zero();
    Poly In = poly_zero();
    for (int d = 0; d < 5; ++d) {
        Poly sp = poly_scale_i64(&E[d], mults[d]);
        Ip = poly_add(&Ip, &sp);
        Poly bp = poly_pow(B_p, 4 - d);
        Poly tm = poly_mul(&E[d], &bp);
        Poly sn = poly_scale_i64(&tm, (d % 2 == 0) ? mults[d] : -mults[d]);
        In = poly_add(&In, &sn);
    }
    *Ip_out = Ip;
    *In_out = In;
}

static int check_bernstein_pos(const Poly *P, int U_num, int U_den, int expected_len) {
    for (int i = 0; i < 4; ++i) if (P->c[i].sign != 0) return 0;
    int deg = P->len - 1 - 4;
    if (deg + 1 != expected_len) return 0;
    Poly res;
    res.len = deg + 1;
    for (int i = 0; i <= deg; ++i) res.c[i] = bi_from_i64(0);
    int64_t ps_a[2] = {0, U_num};
    int64_t p1s_a[2] = {1, 1};
    Poly ps_base = poly_from_arr(ps_a, 2);
    Poly p1s_base = poly_from_arr(p1s_a, 2);
    BigInt bden = bi_from_i64(U_den);
    for (int i = 0; i <= deg; ++i) {
        BigInt coeff = P->c[i + 4];
        if (coeff.sign == 0) continue;
        Poly p_s = poly_pow(&ps_base, i);
        Poly p_1s = poly_pow(&p1s_base, deg - i);
        Poly prod = poly_mul(&p_s, &p_1s);
        BigInt sc = coeff;
        for (int r = 0; r < deg - i; ++r) sc = bi_mul(&sc, &bden);
        Poly tm = poly_scale_bi(&prod, &sc);
        res = poly_add(&res, &tm);
    }
    if (res.len != expected_len) return 0;
    for (int i = 0; i < expected_len; ++i) {
        if (res.c[i].sign <= 0) return 0;
    }
    return 1;
}

static BigRat eval_m_reg2(const BigRat *u) {
    BigRat r10 = br_from_i64(10, 1);
    BigRat r16 = br_from_i64(16, 1);
    BigRat r6 = br_from_i64(6, 1);
    BigRat r17 = br_from_i64(17, 1);
    BigRat rneg12 = br_from_i64(-12, 1);
    BigRat u2 = br_mul(u, u);
    BigRat u3 = br_mul(&u2, u);
    BigRat num = br_mul(&rneg12, u);
    BigRat t1 = br_mul(&r16, u);
    BigRat t2 = br_mul(&r6, &u2);
    BigRat t3 = br_mul(&r17, &u3);
    BigRat den = br_add(&r10, &t1);
    den = br_add(&den, &t2);
    den = br_add(&den, &t3);
    return br_div(&num, &den);
}

static int run_test3(int neg_mode, int *b1_out, int *b2_out, int *checks_out) {
    int64_t q_a[4] = {10, 16, 6, 17};
    int64_t m_a[2] = {0, -12};
    int64_t b_a[3] = {0, 0, 1};
    Poly Q_p = poly_from_arr(q_a, 4);
    Poly M_p = poly_from_arr(m_a, 2);
    Poly B_p = poly_from_arr(b_a, 3);
    Poly D_p = poly_scale_i64(&Q_p, 2);
    Poly n_neg1 = poly_scale_i64(&D_p, -1);
    Poly n_z3 = poly_mul(&B_p, &Q_p);
    Poly n_m = poly_scale_i64(&M_p, 2);

    Poly oA[4] = {n_neg1, n_neg1, n_z3, n_z3};
    Poly oB[4] = {n_neg1, n_m, n_m, n_z3};
    Poly oC[4] = {n_m, n_m, n_m, n_m};
    Poly Ap, Am, Bp, Bm, Cp, Cm;
    get_60_Ip_In(oA, &D_p, &B_p, &Ap, &Am);
    get_60_Ip_In(oB, &D_p, &B_p, &Bp, &Bm);
    get_60_Ip_In(oC, &D_p, &B_p, &Cp, &Cm);

    Poly BmAp = poly_mul(&Bm, &Ap);
    Poly AmBp = poly_mul(&Am, &Bp);
    Poly P1 = poly_sub(&BmAp, &AmBp);
    Poly BmCp = poly_mul(&Bm, &Cp);
    Poly CmBp = poly_mul(&Cm, &Bp);
    Poly P2 = poly_sub(&BmCp, &CmBp);

    int U_num = (neg_mode == 3) ? 2 : 11;
    int U_den = (neg_mode == 3) ? 1 : 8;
    if (!check_bernstein_pos(&P1, U_num, U_den, 33)) return 0;
    if (!check_bernstein_pos(&P2, U_num, U_den, 31)) return 0;

    BigRat one = br_from_i64(1, 1);
    BigRat half = br_from_i64(1, 2);
    BigRat zero = br_from_i64(0, 1);
    BigRat neg1 = br_from_i64(-1, 1);

    /* Endpoint overlap at u = 11/8 */
    BigRat u_end = br_from_i64(11, 8);
    BigRat B_end = br_mul(&u_end, &u_end);
    BigRat z3_end = br_mul(&B_end, &half);
    BigRat m_end = eval_m_reg2(&u_end);
    if (!(br_cmp(&neg1, &m_end) < 0 && br_cmp(&m_end, &zero) < 0 && br_cmp(&zero, &z3_end) < 0 && br_cmp(&z3_end, &B_end) < 0))
        return 0;
    BigRat ce[5] = {neg1, m_end, m_end, z3_end, B_end};
    BigRat y1e[5] = {neg1, neg1, z3_end, z3_end, B_end};
    BigRat y2e[5] = {m_end, m_end, m_end, m_end, B_end};
    BigRat tc_e, t1_e, t2_e, d1, d2;
    zd_T_and_wealth(ce, 5, &half, &tc_e, &d1, &d2);
    zd_T_and_wealth(y1e, 5, &half, &t1_e, &d1, &d2);
    zd_T_and_wealth(y2e, 5, &half, &t2_e, &d1, &d2);
    if (!(br_cmp(&t1_e, &t2_e) < 0 && br_cmp(&t2_e, &tc_e) < 0 && br_cmp(&tc_e, &half) < 0)) return 0;

    const int64_t cases[5][4] = {
        {1, 2, 27, 20},
        {3, 5, 119, 100},
        {3, 4, 49, 50},
        {9, 10, 739, 1000},
        {99, 100, 11, 25},
    };
    int checks = 0;
    for (int idx = 0; idx < 5; ++idx) {
        BigRat alpha = br_from_i64(cases[idx][0], cases[idx][1]);
        BigRat u = br_from_i64(cases[idx][2], cases[idx][3]);
        BigRat B = br_mul(&u, &u);
        BigRat z3 = br_mul(&B, &half);
        BigRat m = eval_m_reg2(&u);
        for (int n = 5; n <= 8; ++n) {
            BigRat c[8], y1[8], y2[8];
            c[0] = neg1; c[1] = m; c[2] = m;
            for (int j = 3; j < n - 2; ++j) c[j] = zero;
            c[n - 2] = z3; c[n - 1] = B;
            y1[0] = neg1; y1[1] = neg1;
            for (int j = 2; j < n - 3; ++j) y1[j] = zero;
            y1[n - 3] = z3; y1[n - 2] = z3; y1[n - 1] = B;
            y2[0] = m; y2[1] = m; y2[2] = m; y2[3] = m;
            for (int j = 4; j < n - 1; ++j) y2[j] = zero;
            y2[n - 1] = B;
            BigRat tc, aWc, psic, t1v, aW1, psi1, t2v, aW2, psi2;
            zd_T_and_wealth(c, n, &alpha, &tc, &aWc, &psic);
            zd_T_and_wealth(y1, n, &alpha, &t1v, &aW1, &psi1);
            zd_T_and_wealth(y2, n, &alpha, &t2v, &aW2, &psi2);
            if (!(br_cmp(&t1v, &alpha) < 0 && br_cmp(&t2v, &alpha) < 0 && br_cmp(&alpha, &tc) < 0)) return 0;
            if (!(br_cmp(&psic, &one) < 0 && br_cmp(&psi1, &one) == 0 && br_cmp(&psi2, &one) == 0)) return 0;
            if (!(br_cmp(&aW1, &one) > 0 && br_cmp(&aW2, &one) > 0)) return 0;
            checks++;
        }
    }
    *b1_out = 33;
    *b2_out = 31;
    *checks_out = checks;
    return 1;
}

/* ---------------- TEST 4: Canonical alpha=1/20 & alpha=1/2 witnesses + AM-GM audit ---------------- */
static int run_test4(int neg_mode, int *null_out, int *alt_out) {
    BigRat one = br_from_i64(1, 1);
    BigRat zero = br_from_i64(0, 1);
    BigRat neg1 = br_from_i64(-1, 1);
    BigRat alpha = br_from_i64(1, 20);
    BigRat B = br_from_i64(39, 2);
    BigRat v = br_from_i64(5, 2);
    BigRat c[5] = {neg1, zero, zero, v, B};
    BigRat y1[5] = {neg1, neg1, v, v, B};
    BigRat y2[5] = {zero, zero, zero, zero, B};
    BigRat tc, aWc, psic, t1, aW1, psi1, t2, aW2, psi2;
    zd_T_and_wealth(c, 5, &alpha, &tc, &aWc, &psic);
    zd_T_and_wealth(y1, 5, &alpha, &t1, &aW1, &psi1);
    zd_T_and_wealth(y2, 5, &alpha, &t2, &aW2, &psi2);
    BigRat W1 = br_sub(&aW1, &one);
    BigRat W2 = br_sub(&aW2, &one);
    BigRat eta = (neg_mode == 4) ? br_from_i64(1, 50) : br_from_i64(1, 64);

    BigRat psi_plus = br_add(&psic, &eta);
    if (br_cmp(&psi_plus, &one) > 0) return 0;
    BigRat r6 = br_from_i64(6, 1);
    BigRat eta2 = br_mul(&eta, &eta);
    BigRat lhs6 = br_mul(&r6, &eta2);
    BigRat rhsW = br_mul(&W1, &W2);
    if (br_cmp(&lhs6, &rhsW) > 0) return 0;

    int null_checks = 0;
    BigRat r30 = br_from_i64(30, 1);
    BigRat r5 = br_from_i64(5, 1);
    BigRat r60 = br_from_i64(60, 1);
    for (int rB = 1; rB <= 5; ++rB) {
        for (int rv = 1; rv <= 8; ++rv) {
            BigRat pB = br_from_i64(rB, 500);
            BigRat pv = br_from_i64(rv, 100);
            BigRat tv = br_mul(&v, &pv);
            BigRat tB = br_mul(&B, &pB);
            BigRat p0 = br_add(&tv, &tB);
            BigRat sum3 = br_add(&p0, &pv);
            sum3 = br_add(&sum3, &pB);
            BigRat pm = br_sub(&one, &sum3);
            if (br_cmp(&pm, &zero) <= 0) continue;
            BigRat p0_2 = br_mul(&p0, &p0);
            BigRat pv_2 = br_mul(&pv, &pv);
            BigRat pm_2 = br_mul(&pm, &pm);
            BigRat pm_4 = br_mul(&pm_2, &pm_2);

            BigRat w_t1 = br_mul(&r30, &W1);
            w_t1 = br_mul(&w_t1, &p0_2);
            w_t1 = br_mul(&w_t1, &pv_2);
            w_t1 = br_mul(&w_t1, &pB);
            BigRat w_t2 = br_mul(&r5, &W2);
            w_t2 = br_mul(&w_t2, &pm_4);
            w_t2 = br_mul(&w_t2, &pB);
            BigRat waste_lb = br_add(&w_t1, &w_t2);

            BigRat boost = br_mul(&r60, &eta);
            boost = br_mul(&boost, &p0);
            boost = br_mul(&boost, &pm_2);
            boost = br_mul(&boost, &pv);
            boost = br_mul(&boost, &pB);
            if (br_cmp(&boost, &waste_lb) > 0) return 0;
            null_checks++;
        }
    }

    /* Canonical alpha = 1/2 witness */
    BigRat a2 = br_from_i64(1, 2);
    BigRat B2 = br_from_i64(9, 5);
    BigRat z3_2 = br_from_i64(9, 10);
    BigRat m2 = br_from_i64(-9, 50);
    BigRat c2[5] = {neg1, m2, m2, z3_2, B2};
    BigRat y1_2[5] = {neg1, neg1, z3_2, z3_2, B2};
    BigRat y2_2[5] = {m2, m2, m2, m2, B2};
    BigRat tc2, aWc2, psic2, t1_2, aW1_2, psi1_2, t2_2, aW2_2, psi2_2;
    zd_T_and_wealth(c2, 5, &a2, &tc2, &aWc2, &psic2);
    zd_T_and_wealth(y1_2, 5, &a2, &t1_2, &aW1_2, &psi1_2);
    zd_T_and_wealth(y2_2, 5, &a2, &t2_2, &aW2_2, &psi2_2);
    BigRat W1_2 = br_sub(&aW1_2, &one);
    BigRat W2_2 = br_sub(&aW2_2, &one);
    BigRat eta2_w = br_from_i64(1, 300);
    BigRat psi2_plus = br_add(&psic2, &eta2_w);
    BigRat eta2_sq = br_mul(&eta2_w, &eta2_w);
    BigRat lhs6_2 = br_mul(&r6, &eta2_sq);
    BigRat rhsW_2 = br_mul(&W1_2, &W2_2);
    if (!(br_cmp(&psi2_plus, &one) < 0 && br_cmp(&lhs6_2, &rhsW_2) <= 0)) return 0;

    int alt_checks = 0;
    for (int k = 1; k <= 10; ++k) {
        BigRat pB = br_from_i64(k, 100);
        BigRat pv = br_from_i64(1, 10);
        BigRat p0 = br_from_i64(1, 10);
        BigRat sum3 = br_add(&p0, &pv);
        sum3 = br_add(&sum3, &pB);
        BigRat pm = br_sub(&one, &sum3);
        BigRat tv = br_mul(&v, &pv);
        BigRat tB = br_mul(&B, &pB);
        BigRat mv = br_add(&tv, &tB);
        mv = br_sub(&mv, &p0);
        BigRat pm_2 = br_mul(&pm, &pm);
        BigRat boost = br_mul(&r60, &eta);
        boost = br_mul(&boost, &p0);
        boost = br_mul(&boost, &pm_2);
        boost = br_mul(&boost, &pv);
        boost = br_mul(&boost, &pB);
        if (!(br_cmp(&mv, &zero) > 0 && br_cmp(&boost, &zero) > 0)) return 0;
        alt_checks++;
    }
    *null_out = null_checks;
    *alt_out = alt_checks;
    return 1;
}

static uint64_t fnv1a_64_str(const char *s) {
    uint64_t h = 0xCBF29CE484222325ULL;
    uint64_t prime = 0x100000001B3ULL;
    for (const unsigned char *p = (const unsigned char *)s; *p; ++p) {
        h ^= (uint64_t)(*p);
        h *= prime;
    }
    return h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: verify [--negative 1|2|3|4]\n");
        return 2;
    }

    int pats = 0, msets = 0;
    if (!run_test1(neg_mode, &pats, &msets)) {
        fprintf(stderr, "FAIL T1_N_LE_4_EXHAUSTIVE_SEPARATION\n");
        return 1;
    }
    int r1_deg = 0, r1_checks = 0;
    if (!run_test2(neg_mode, &r1_deg, &r1_checks)) {
        fprintf(stderr, "FAIL T2_REGIME1_UNIVERSAL_POLY\n");
        return 1;
    }
    int b1_len = 0, b2_len = 0, r2_checks = 0;
    if (!run_test3(neg_mode, &b1_len, &b2_len, &r2_checks)) {
        fprintf(stderr, "FAIL T3_REGIME2_UNIVERSAL_POLY\n");
        return 1;
    }
    int null_chk = 0, alt_chk = 0;
    if (!run_test4(neg_mode, &null_chk, &alt_chk)) {
        fprintf(stderr, "FAIL T4_EXPLICIT_WITNESS_AMGM\n");
        return 1;
    }

    char buf[1024];
    snprintf(buf, sizeof(buf),
        "T1_N_LE_4_EXHAUSTIVE_SEPARATION patterns=%d multisets=%d status=PASS\n"
        "T2_REGIME1_UNIVERSAL_POLY poly_deg=%d rational_checks=%d status=PASS\n"
        "T3_REGIME2_UNIVERSAL_POLY bernstein_lens=%d,%d rational_checks=%d status=PASS\n"
        "T4_EXPLICIT_WITNESS_AMGM null_checks=%d alt_checks=%d status=PASS\n",
        pats, msets, r1_deg, r1_checks, b1_len, b2_len, r2_checks, null_chk, alt_chk);
    uint64_t digest = fnv1a_64_str(buf);
    fputs(buf, stdout);
    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);
    printf("STATUS=ALL_PASS\n");
    return 0;
}
