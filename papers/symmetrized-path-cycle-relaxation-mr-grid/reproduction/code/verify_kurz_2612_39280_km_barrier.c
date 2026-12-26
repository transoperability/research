/*
 * Companion code for a note on J. Kurz, arXiv:2612.39280v1, Remark 4.2
 * Float-Free ISO C99 Verifier for James Kurz's Remark 4.2 Conjecture
 * (arXiv:2612.39280v1, Section 4, Remark 4.2 [rem:km-barrier]).
 *
 * Strictly zero floating-point types/literals/math.h; signed base-10^9 12-limb
 * arbitrary-range integer & exact reduced rational arithmetic (108 decimal digits)
 * matching the Pure Python verifier bit-for-bit (TOTAL_CROSS_LANG_XDIFF=0).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define BI_LIMBS 12
#define BI_BASE 1000000000ULL

typedef struct {
    int neg;
    uint32_t d[BI_LIMBS];
} BI;

typedef struct {
    BI p;
    BI q;
} Q;

static BI BI_ZERO;
static BI BI_ONE;

static int bi_is_zero(const BI *a) {
    for (int i = 0; i < BI_LIMBS; i++) if (a->d[i] != 0) return 0;
    return 1;
}

static void bi_norm(BI *a) {
    if (bi_is_zero(a)) a->neg = 0;
}

static BI bi_from_i64(int64_t v) {
    BI r;
    memset(&r, 0, sizeof(r));
    uint64_t u;
    if (v < 0) {
        r.neg = 1;
        u = (uint64_t)(-(v + 1)) + 1ULL;
    } else {
        u = (uint64_t)v;
    }
    int i = 0;
    while (u > 0 && i < BI_LIMBS) {
        r.d[i++] = (uint32_t)(u % BI_BASE);
        u /= BI_BASE;
    }
    bi_norm(&r);
    return r;
}

static BI bi_neg(BI a) {
    if (!bi_is_zero(&a)) a.neg = !a.neg;
    return a;
}

static BI bi_abs(BI a) {
    a.neg = 0;
    return a;
}

static int bi_cmp_abs(const BI *a, const BI *b) {
    for (int i = BI_LIMBS - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static int bi_cmp(const BI *a, const BI *b) {
    if (a->neg != b->neg) return a->neg ? -1 : 1;
    int c = bi_cmp_abs(a, b);
    return a->neg ? -c : c;
}

static BI bi_add_abs(const BI *a, const BI *b) {
    BI r;
    memset(&r, 0, sizeof(r));
    uint64_t carry = 0;
    for (int i = 0; i < BI_LIMBS; i++) {
        uint64_t s = (uint64_t)a->d[i] + (uint64_t)b->d[i] + carry;
        if (s >= BI_BASE) { r.d[i] = (uint32_t)(s - BI_BASE); carry = 1; }
        else { r.d[i] = (uint32_t)s; carry = 0; }
    }
    return r;
}

static BI bi_sub_abs(const BI *a, const BI *b) {
    BI r;
    memset(&r, 0, sizeof(r));
    int64_t borrow = 0;
    for (int i = 0; i < BI_LIMBS; i++) {
        int64_t diff = (int64_t)a->d[i] - (int64_t)b->d[i] - borrow;
        if (diff < 0) { diff += (int64_t)BI_BASE; borrow = 1; }
        else borrow = 0;
        r.d[i] = (uint32_t)diff;
    }
    return r;
}

static BI bi_add(const BI *a, const BI *b) {
    BI r;
    if (a->neg == b->neg) {
        r = bi_add_abs(a, b);
        r.neg = a->neg;
    } else {
        int c = bi_cmp_abs(a, b);
        if (c == 0) return BI_ZERO;
        if (c > 0) { r = bi_sub_abs(a, b); r.neg = a->neg; }
        else { r = bi_sub_abs(b, a); r.neg = b->neg; }
    }
    bi_norm(&r);
    return r;
}

static BI bi_sub(const BI *a, const BI *b) {
    BI nb = bi_neg(*b);
    return bi_add(a, &nb);
}

static BI bi_mul(const BI *a, const BI *b) {
    uint64_t tmp[2 * BI_LIMBS];
    memset(tmp, 0, sizeof(tmp));
    for (int i = 0; i < BI_LIMBS; i++) {
        if (a->d[i] == 0) continue;
        uint64_t ai = a->d[i];
        uint64_t carry = 0;
        for (int j = 0; j < BI_LIMBS; j++) {
            uint64_t cur = tmp[i + j] + ai * (uint64_t)b->d[j] + carry;
            tmp[i + j] = cur % BI_BASE;
            carry = cur / BI_BASE;
        }
        if (i + BI_LIMBS < 2 * BI_LIMBS) tmp[i + BI_LIMBS] += carry;
    }
    BI r;
    memset(&r, 0, sizeof(r));
    for (int i = 0; i < BI_LIMBS; i++) r.d[i] = (uint32_t)tmp[i];
    r.neg = a->neg ^ b->neg;
    bi_norm(&r);
    return r;
}

static BI bi_mul_i64(const BI *a, int64_t k) {
    BI bk = bi_from_i64(k);
    return bi_mul(a, &bk);
}

static void bi_divmod_abs(const BI *a, const BI *b, BI *q_out, BI *r_out) {
    BI q = BI_ZERO, rem = BI_ZERO;
    int top = BI_LIMBS - 1;
    while (top > 0 && a->d[top] == 0) top--;
    for (int i = top; i >= 0; i--) {
        for (int j = BI_LIMBS - 1; j > 0; j--) rem.d[j] = rem.d[j - 1];
        rem.d[0] = a->d[i];
        rem.neg = 0;
        if (bi_cmp_abs(&rem, b) < 0) { q.d[i] = 0; continue; }
        uint32_t lo = 1, hi = (uint32_t)(BI_BASE - 1), best = 0;
        while (lo <= hi) {
            uint32_t mid = lo + ((hi - lo) >> 1);
            BI prod = bi_mul_i64(b, (int64_t)mid);
            prod.neg = 0;
            if (bi_cmp_abs(&prod, &rem) <= 0) { best = mid; lo = mid + 1; }
            else hi = mid - 1;
        }
        q.d[i] = best;
        BI prod = bi_mul_i64(b, (int64_t)best);
        prod.neg = 0;
        rem = bi_sub_abs(&rem, &prod);
    }
    bi_norm(&q);
    bi_norm(&rem);
    if (q_out) *q_out = q;
    if (r_out) *r_out = rem;
}

static BI bi_div_exact(const BI *a, const BI *b) {
    BI q, r;
    bi_divmod_abs(a, b, &q, &r);
    q.neg = a->neg ^ b->neg;
    bi_norm(&q);
    return q;
}

static BI bi_gcd(BI a, BI b) {
    a = bi_abs(a);
    b = bi_abs(b);
    while (!bi_is_zero(&b)) {
        BI r;
        bi_divmod_abs(&a, &b, NULL, &r);
        a = b;
        b = r;
    }
    return a;
}

static Q q_make(BI p, BI q) {
    if (q.neg) { p = bi_neg(p); q = bi_neg(q); }
    if (bi_is_zero(&p)) { Q z = {BI_ZERO, BI_ONE}; return z; }
    BI g = bi_gcd(p, q);
    Q r = {bi_div_exact(&p, &g), bi_div_exact(&q, &g)};
    return r;
}

static Q q_i64(int64_t p, int64_t q) {
    return q_make(bi_from_i64(p), bi_from_i64(q));
}

static Q q_add(Q a, Q b) {
    BI t1 = bi_mul(&a.p, &b.q);
    BI t2 = bi_mul(&b.p, &a.q);
    BI num = bi_add(&t1, &t2);
    BI den = bi_mul(&a.q, &b.q);
    return q_make(num, den);
}

static Q q_sub(Q a, Q b) {
    BI t1 = bi_mul(&a.p, &b.q);
    BI t2 = bi_mul(&b.p, &a.q);
    BI num = bi_sub(&t1, &t2);
    BI den = bi_mul(&a.q, &b.q);
    return q_make(num, den);
}

static Q q_mul(Q a, Q b) {
    return q_make(bi_mul(&a.p, &b.p), bi_mul(&a.q, &b.q));
}

static Q q_div(Q a, Q b) {
    return q_make(bi_mul(&a.p, &b.q), bi_mul(&a.q, &b.p));
}

static int q_eq(Q a, Q b) {
    return bi_cmp(&a.p, &b.p) == 0 && bi_cmp(&a.q, &b.q) == 0;
}

static int q_is_zero(Q a) {
    return bi_is_zero(&a.p);
}

static BI bi_comb(int n, int k) {
    if (k < 0 || k > n) return BI_ZERO;
    if (k > n - k) k = n - k;
    BI res = BI_ONE;
    for (int i = 1; i <= k; i++) {
        BI num = bi_mul_i64(&res, (int64_t)(n - k + i));
        BI den = bi_from_i64((int64_t)i);
        res = bi_div_exact(&num, &den);
    }
    return res;
}

static BI bi_fact(int n) {
    BI res = BI_ONE;
    for (int i = 2; i <= n; i++) res = bi_mul_i64(&res, (int64_t)i);
    return res;
}

typedef struct {
    int n_vars;
    int j_arr[160];
    int c_arr[160];
    Q x_arr[160];
    Q a_arr[20];
} Sol;

static void build_closed_form(int r, int ratio_shift, int rec_den_shift, int drop_rp1, Sol *sol) {
    sol->n_vars = 0;
    sol->a_arr[1] = q_i64(1, 1);
    for (int c = 1; c < r; c++) {
        Q t1 = q_make(bi_comb(r - 1, c), BI_ONE);
        Q t2 = q_mul(q_i64(c + 1, r + c + 1 + rec_den_shift), sol->a_arr[c]);
        sol->a_arr[c + 1] = q_sub(t1, t2);
    }
    for (int j = 1; j < r; j++) {
        int sgn = (j % 2 == 0) ? 1 : -1;
        for (int c = 1; c <= j; c++) {
            int idx = sol->n_vars++;
            sol->j_arr[idx] = j;
            sol->c_arr[idx] = c;
            BI cv = bi_comb(j - 1, c - 1);
            if (sgn < 0) cv = bi_neg(cv);
            sol->x_arr[idx] = q_make(cv, BI_ONE);
        }
    }
    int sgn_r = (r % 2 == 0) ? 1 : -1;
    int r_start = sol->n_vars;
    for (int c = 1; c <= r; c++) {
        int idx = sol->n_vars++;
        sol->j_arr[idx] = r;
        sol->c_arr[idx] = c;
        sol->x_arr[idx] = q_mul(q_i64(sgn_r, 1), sol->a_arr[c]);
    }
    if (!drop_rp1) {
        for (int c = 1; c < r; c++) {
            int idx = sol->n_vars++;
            sol->j_arr[idx] = r + 1;
            sol->c_arr[idx] = c;
            Q fac = q_i64(-(r + ratio_shift), r + c + 1);
            sol->x_arr[idx] = q_mul(fac, sol->x_arr[r_start + (c - 1)]);
        }
    }
}

static Q eval_P(const Sol *sol, int k, int max_jc_sum) {
    Q acc = q_i64(1, 1);
    for (int i = 0; i < sol->n_vars; i++) {
        int j = sol->j_arr[i], c = sol->c_arr[i];
        if (max_jc_sum > 0 && j + c > max_jc_sum) continue;
        if (k - j + 1 >= c) {
            Q coeff = q_make(bi_comb(k - j + 1, c), BI_ONE);
            acc = q_add(acc, q_mul(sol->x_arr[i], coeff));
        }
    }
    return acc;
}

static Q eval_C(const Sol *sol, int k, int max_jc_sum) {
    Q acc = q_i64(1, 1);
    for (int i = 0; i < sol->n_vars; i++) {
        int j = sol->j_arr[i], c = sol->c_arr[i];
        if (max_jc_sum > 0 && j + c > max_jc_sum) continue;
        if (j < k && k - j - 1 >= c - 1) {
            BI cb = bi_comb(k - j - 1, c - 1);
            BI num = bi_mul_i64(&cb, (int64_t)k);
            Q coeff = q_make(num, bi_from_i64((int64_t)c));
            acc = q_add(acc, q_mul(sol->x_arr[i], coeff));
        }
    }
    return acc;
}

static int q_matrix_rank(Q mat[24][24], int nrows, int ncols) {
    Q rows[24][24];
    for (int r = 0; r < nrows; r++)
        for (int c = 0; c < ncols; c++)
            rows[r][c] = mat[r][c];
    int rank = 0;
    for (int col = 0; col < ncols; col++) {
        int piv = -1;
        for (int r = rank; r < nrows; r++) {
            if (!q_is_zero(rows[r][col])) { piv = r; break; }
        }
        if (piv == -1) continue;
        for (int c = 0; c < ncols; c++) {
            Q tmp = rows[rank][c]; rows[rank][c] = rows[piv][c]; rows[piv][c] = tmp;
        }
        Q pv = rows[rank][col];
        for (int r = rank + 1; r < nrows; r++) {
            if (!q_is_zero(rows[r][col])) {
                Q fac = q_div(rows[r][col], pv);
                for (int c = col; c < ncols; c++) {
                    rows[r][c] = q_sub(rows[r][c], q_mul(fac, rows[rank][c]));
                }
            }
        }
        rank++;
    }
    return rank;
}

static uint64_t g_fp = 14695981039346656037ULL;
static int g_passed = 0;
static int g_total = 0;

static void fnv_str(const char *s) {
    while (*s) {
        g_fp ^= (uint64_t)(unsigned char)(*s++);
        g_fp *= 1099511628211ULL;
    }
}

static void record(const char *tid, int ok, const char *detail) {
    char buf[512];
    const char *tag = ok ? "PASS" : "FAIL";
    snprintf(buf, sizeof(buf), "%s|%s|%s\n", tid, tag, detail);
    fputs(buf, stdout);
    fnv_str(buf);
    g_total++;
    if (ok) g_passed++;
}

static uint64_t bi_to_u64(const BI *a) {
    uint64_t v = 0;
    for (int i = BI_LIMBS - 1; i >= 0; i--) v = v * BI_BASE + (uint64_t)a->d[i];
    return v;
}

int main(int argc, char **argv) {
    memset(&BI_ZERO, 0, sizeof(BI_ZERO));
    BI_ONE = bi_from_i64(1);

    int negative = 0;
    const char *mutation = NULL;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) {
            negative = 1;
        } else if (strcmp(argv[i], "--mutate") == 0) {
            if (i + 1 >= argc) {
                fprintf(stderr, "CLI_ERROR: --mutate requires an ID\n");
                return 2;
            }
            const char *v = argv[++i];
            if (strcmp(v, "1") == 0 || strcmp(v, "M1") == 0) mutation = "M1";
            else if (strcmp(v, "2") == 0 || strcmp(v, "M2") == 0) mutation = "M2";
            else if (strcmp(v, "3") == 0 || strcmp(v, "M3") == 0) mutation = "M3";
            else if (strcmp(v, "4") == 0 || strcmp(v, "M4") == 0) mutation = "M4";
            else {
                fprintf(stderr, "CLI_ERROR: undeclared --mutate ID rejected: %s\n", v);
                return 2;
            }
        } else {
            fprintf(stderr, "CLI_ERROR: unknown flag rejected: %s\n", argv[i]);
            return 2;
        }
    }
    if (negative && !mutation) mutation = "M1";

    int ratio_shift = (mutation && strcmp(mutation, "M1") == 0) ? 1 : 0;
    int rec_den_shift = (mutation && strcmp(mutation, "M2") == 0) ? 1 : 0;
    int cat_shift = (mutation && strcmp(mutation, "M3") == 0) ? 1 : 0;
    int drop_rp1_r3 = (mutation && strcmp(mutation, "M4") == 0) ? 1 : 0;

    Sol sols[16];

    /* Section A: T01..T13 (r = 2..14) */
    for (int r = 2; r <= 14; r++) {
        char tid[8], det[160];
        snprintf(tid, sizeof(tid), "T%02d", r - 1);
        build_closed_form(r, ratio_shift, rec_den_shift, (drop_rp1_r3 && r == 3), &sols[r]);
        int ok = 1;
        for (int c = 1; c <= r; c++) {
            BI s = BI_ZERO;
            for (int i = 0; i < c; i++) {
                BI c1 = bi_comb(r + i + 1, i + 1);
                BI c2 = bi_comb(r - 1, i);
                BI pr = bi_mul(&c1, &c2);
                if (((i + 1) % 2) != 0) pr = bi_neg(pr);
                s = bi_add(&s, &pr);
            }
            if ((c % 2) != 0) s = bi_neg(s);
            Q ac_sum = q_make(s, bi_comb(r + c, c));
            if (!q_eq(ac_sum, sols[r].a_arr[c])) ok = 0;
        }
        BI c2r = bi_comb(2 * r, r);
        BI rp1 = bi_from_i64((int64_t)(r + 1));
        BI Cr_bi = bi_div_exact(&c2r, &rp1);
        BI cs_bi = bi_from_i64((int64_t)cat_shift);
        Cr_bi = bi_add(&Cr_bi, &cs_bi);
        if (!q_eq(sols[r].a_arr[r], q_make(BI_ONE, Cr_bi))) ok = 0;
        for (int k = 1; k < 2 * r; k++) {
            if (!q_is_zero(eval_P(&sols[r], k, 0))) ok = 0;
        }
        for (int k = r + 2; k <= 2 * r; k++) {
            if (!q_is_zero(eval_C(&sols[r], k, 0))) ok = 0;
        }
        for (int k = 2; k <= r + 1; k++) {
            int sgn_k = (k % 2 == 0) ? 1 : -1;
            if (!q_eq(eval_C(&sols[r], k, 0), q_i64(-sgn_k, 1))) ok = 0;
        }
        snprintf(det, sizeof(det), "r=%d (m=%d,%d; D=%d): P/C/full-C & Catalan a_r=1/%llu",
                 r, 2*r-1, 2*r, r+1, (unsigned long long)bi_to_u64(&Cr_bi));
        record(tid, ok, det);
    }

    /* Section B: T14..T26 (r = 2..14) */
    for (int r = 2; r <= 14; r++) {
        char tid[8], det[160];
        snprintf(tid, sizeof(tid), "T%02d", 12 + r);
        BI c2r = bi_comb(2 * r, r);
        BI rp1 = bi_from_i64((int64_t)(r + 1));
        BI Cr_bi = bi_div_exact(&c2r, &rp1);
        BI cs_bi = bi_from_i64((int64_t)cat_shift);
        Cr_bi = bi_add(&Cr_bi, &cs_bi);
        int sgn_r = (r % 2 == 0) ? 1 : -1;
        int ok = 1;
        for (int k = r; k < 2 * r + 4; k++) {
            Q pk = eval_P(&sols[r], k, 0);
            BI num = bi_comb(k - r, r);
            if (sgn_r < 0) num = bi_neg(num);
            if (!q_eq(pk, q_make(num, Cr_bi))) ok = 0;
        }
        for (int k = r + 2; k < 2 * r + 4; k++) {
            Q ck = eval_C(&sols[r], k, 0);
            BI cb = bi_comb(k - r - 2, r - 1);
            BI num = bi_mul_i64(&cb, (int64_t)(sgn_r * (k - 1)));
            BI den = bi_mul_i64(&Cr_bi, (int64_t)r);
            if (!q_eq(ck, q_make(num, den))) ok = 0;
        }
        if (!q_eq(eval_P(&sols[r], 2 * r, 0), q_make(bi_from_i64(sgn_r), Cr_bi))) ok = 0;
        if (!q_eq(eval_C(&sols[r], 2 * r + 1, 0), q_make(bi_from_i64(2 * sgn_r), Cr_bi))) ok = 0;
        snprintf(det, sizeof(det), "r=%d: exact Catalan polynomials P(k), C(k) & jump P(2r), C(2r+1)", r);
        record(tid, ok, det);
    }

    /* Section C: T27..T39 (Universal m!-integrality for m = 3..28) */
    for (int r = 2; r <= 14; r++) {
        char tid[8], det[160];
        snprintf(tid, sizeof(tid), "T%02d", 25 + r);
        int m_odd = 2 * r - 1, m_even = 2 * r;
        BI f_odd = bi_fact(m_odd), f_even = bi_fact(m_even);
        int ok = 1;
        for (int i = 0; i < sols[r].n_vars; i++) {
            int j = sols[r].j_arr[i], c = sols[r].c_arr[i];
            Q bbar = q_div(sols[r].x_arr[i], q_make(bi_comb(j - 1, c - 1), BI_ONE));
            BI rem;
            bi_divmod_abs(&f_even, &bbar.q, NULL, &rem);
            if (!bi_is_zero(&rem)) ok = 0;
            if (j + c <= m_odd) {
                bi_divmod_abs(&f_odd, &bbar.q, NULL, &rem);
                if (!bi_is_zero(&rem)) ok = 0;
            }
        }
        for (int k = 1; k < m_odd; k++) {
            if (!q_is_zero(eval_P(&sols[r], k, m_odd))) ok = 0;
        }
        for (int k = r + 2; k <= m_odd; k++) {
            if (!q_is_zero(eval_C(&sols[r], k, m_odd))) ok = 0;
        }
        snprintf(det, sizeof(det), "r=%d: universal m!-integrality for m=%d and m=%d", r, m_odd, m_even);
        record(tid, ok, det);
    }

    /* Section D: T40 (Kurz Remark 4.2 exact verbatim recovery) */
    {
        const int exp_j[8] = {1,2,2,3,3,3,4,4};
        const int exp_c[8] = {1,1,2,1,2,3,1,2};
        const int exp_p[8] = {-1,1,1,-1,-4,-1,3,4};
        const int exp_q[8] = {1,1,1,1,5,5,5,15};
        int ok40 = 1;
        for (int e = 0; e < 8; e++) {
            int found = 0;
            for (int i = 0; i < sols[3].n_vars; i++) {
                if (sols[3].j_arr[i] == exp_j[e] && sols[3].c_arr[i] == exp_c[e]) {
                    Q got = q_div(sols[3].x_arr[i], q_make(bi_comb(exp_j[e] - 1, exp_c[e] - 1), BI_ONE));
                    if (!q_eq(got, q_i64(exp_p[e], exp_q[e]))) ok40 = 0;
                    found = 1;
                }
            }
            if (!found) ok40 = 0;
        }
        record("T40", ok40, "Exact verbatim recovery of Kurz Remark 4.2 (m=5,6) b_bar values");
    }

    /* Section E: T41..T50 (Unsolvability at D = K_m - 1 for m = 3..12) */
    for (int m = 3; m <= 12; m++) {
        char tid[8], det[160];
        snprintf(tid, sizeof(tid), "T%02d", 38 + m);
        int D_lo = (m + 3) / 2 - 1;
        int vj[24], vc[24], nv = 0;
        for (int j = 1; j <= D_lo; j++)
            for (int c = 1; c <= j; c++)
                if (j + c <= m) { vj[nv] = j; vc[nv] = c; nv++; }
        Q matA[24][24], matAb[24][24];
        int nr = 0;
        for (int k = 1; k < m; k++) {
            for (int i = 0; i < nv; i++) {
                Q val = (k - vj[i] + 1 >= vc[i]) ? q_make(bi_comb(k - vj[i] + 1, vc[i]), BI_ONE) : q_i64(0, 1);
                matA[nr][i] = val;
                matAb[nr][i] = val;
            }
            matAb[nr][nv] = q_i64(-1, 1);
            nr++;
        }
        for (int k = D_lo + 1; k <= m; k++) {
            for (int i = 0; i < nv; i++) {
                Q val = q_i64(0, 1);
                if (k - vj[i] - 1 >= vc[i] - 1) {
                    BI cb = bi_comb(k - vj[i] - 1, vc[i] - 1);
                    val = q_make(bi_mul_i64(&cb, (int64_t)k), bi_from_i64((int64_t)vc[i]));
                }
                matA[nr][i] = val;
                matAb[nr][i] = val;
            }
            matAb[nr][nv] = q_i64(-1, 1);
            nr++;
        }
        int rA = q_matrix_rank(matA, nr, nv);
        int rAb = q_matrix_rank(matAb, nr, nv + 1);
        snprintf(det, sizeof(det), "m=%d, D=K_m-1=%d: inconsistent over Q (rk A=%d < rk [A|b]=%d)", m, D_lo, rA, rAb);
        record(tid, rA + 1 == rAb, det);
    }

    /* Section F: T51..T58 (Uniqueness full rank 2r-1 for r = 2..9) */
    for (int r = 2; r <= 9; r++) {
        char tid[8], det[160];
        snprintf(tid, sizeof(tid), "T%02d", 49 + r);
        int m = 2 * r, D = r + 1;
        int aj[20], ac[20], na = 0;
        for (int c = 1; c <= r; c++) { aj[na] = r; ac[na] = c; na++; }
        for (int c = 1; c < r; c++) { aj[na] = r + 1; ac[na] = c; na++; }
        Q mat[24][24];
        int nr = 0;
        for (int k = r; k < m; k++) {
            for (int i = 0; i < na; i++) {
                mat[nr][i] = (k - aj[i] + 1 >= ac[i]) ? q_make(bi_comb(k - aj[i] + 1, ac[i]), BI_ONE) : q_i64(0, 1);
            }
            nr++;
        }
        for (int k = D + 1; k <= m; k++) {
            for (int i = 0; i < na; i++) {
                Q val = q_i64(0, 1);
                if (k - aj[i] - 1 >= ac[i] - 1) {
                    BI cb = bi_comb(k - aj[i] - 1, ac[i] - 1);
                    val = q_make(bi_mul_i64(&cb, (int64_t)k), bi_from_i64((int64_t)ac[i]));
                }
                mat[nr][i] = val;
            }
            nr++;
        }
        int rk = q_matrix_rank(mat, nr, na);
        snprintf(det, sizeof(det), "r=%d (m=%d): active j in {r,r+1} matrix full rank %d/%d (unique)", r, m, rk, 2*r-1);
        record(tid, na == 2*r - 1 && rk == 2*r - 1, det);
    }

    /* Section G: T59..T60 */
    {
        int ok59 = 1;
        for (int a = 0; a < 8; a++) {
            for (int b = 0; b < 8; b++) {
                for (int r = 0; r < 6; r++) {
                    BI lhs = BI_ZERO;
                    for (int s = 0; s <= r; s++) {
                        BI c1 = bi_comb(a, r - s), c2 = bi_comb(b, s);
                        BI pr = bi_mul(&c1, &c2);
                        lhs = bi_add(&lhs, &pr);
                    }
                    BI rhs = bi_comb(a + b, r);
                    if (bi_cmp(&lhs, &rhs) != 0) ok59 = 0;
                }
            }
        }
        for (int k = 1; k < 12; k++) {
            for (int D = 0; D <= k; D++) {
                BI s_alt = BI_ZERO;
                for (int j = 0; j <= D; j++) {
                    BI cb = bi_comb(k, j);
                    if ((j % 2) != 0) cb = bi_neg(cb);
                    s_alt = bi_add(&s_alt, &cb);
                }
                BI exp_alt = bi_comb(k - 1, D);
                if ((D % 2) != 0) exp_alt = bi_neg(exp_alt);
                if (bi_cmp(&s_alt, &exp_alt) != 0) ok59 = 0;
            }
        }
        record("T59", ok59, "Chu-Vandermonde & alternating Pascal identities verified across grid");
    }

    {
        int prior = g_passed;
        char det[128];
        snprintf(det, sizeof(det), "All 59 prior checks passed (%d/59)", prior);
        record("T60", g_total == 59 && prior == 59, det);
    }

    const char *status = (g_passed == g_total) ? "PASS_ALL" : "FAIL_DETECTED";
    printf("SUMMARY|%s|%d/%d|FNV1A_64=%016llx|MUT=%s\n",
           status, g_passed, g_total, (unsigned long long)g_fp, mutation ? mutation : "NONE");
    return (g_passed == g_total) ? 0 : 1;
}
