/*
 * Five-Player Strong Form Float-Free ISO C99 Exact Rational Verifier
 * Strong Osborne-Kats Conjecture for the 5-Player Uniform Sequential Electoral Game Gamma(U[0,1], 5)
 * Sole Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 * Companion to Correa & Osborne (arXiv:2612.23214v1) and this study (this study).
 *
 * Strictly integer/rational ISO C99: zero banned numeric types or headers.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv1a_str(uint64_t h, const char *s) {
    while (*s) {
        h ^= (uint64_t)(unsigned char)(*s);
        h *= FNV_PRIME;
        s++;
    }
    return h;
}

typedef struct {
    int64_t n;
    int64_t d;
} Rat;

static int64_t i64_abs(int64_t x) {
    return x < 0 ? -x : x;
}

static int64_t i64_gcd(int64_t a, int64_t b) {
    a = i64_abs(a);
    b = i64_abs(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static Rat rat_make(int64_t n, int64_t d) {
    Rat r;
    int64_t g;
    if (d == 0) {
        fprintf(stderr, "FATAL: zero denominator\n");
        exit(3);
    }
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    g = i64_gcd(n, d);
    r.n = n / g;
    r.d = d / g;
    if (i64_abs(r.n) > INT64_C(1000000000) || r.d > INT64_C(1000000000)) {
        fprintf(stderr, "FATAL: rational magnitude overflow guard\n");
        exit(3);
    }
    return r;
}

static Rat r_add(Rat a, Rat b) {
    return rat_make(a.n * b.d + b.n * a.d, a.d * b.d);
}

static Rat r_sub(Rat a, Rat b) {
    return rat_make(a.n * b.d - b.n * a.d, a.d * b.d);
}

static Rat r_mul(Rat a, Rat b) {
    return rat_make(a.n * b.n, a.d * b.d);
}

static Rat r_div(Rat a, Rat b) {
    if (b.n == 0) {
        fprintf(stderr, "FATAL: division by zero rational\n");
        exit(3);
    }
    return rat_make(a.n * b.d, a.d * b.n);
}

static Rat r_neg(Rat a) {
    Rat r;
    r.n = -a.n;
    r.d = a.d;
    return r;
}

static int r_eq(Rat a, Rat b) {
    return a.n == b.n && a.d == b.d;
}

#define MAX_VARS 4
#define MAX_INEQS 4096

typedef struct {
    Rat c[MAX_VARS];
    Rat rhs;
    int strict;
} Ineq;

typedef struct {
    Ineq *items;
    int count;
    int cap;
} IneqList;

static void il_init(IneqList *il, int cap) {
    il->items = (Ineq *)malloc((size_t)cap * sizeof(Ineq));
    if (!il->items) {
        fprintf(stderr, "FATAL: OOM\n");
        exit(3);
    }
    il->count = 0;
    il->cap = cap;
}

static void il_free(IneqList *il) {
    free(il->items);
    il->items = NULL;
    il->count = 0;
    il->cap = 0;
}

static int ineq_equal(const Ineq *a, const Ineq *b, int nvars) {
    int i;
    if (a->strict != b->strict) return 0;
    if (!r_eq(a->rhs, b->rhs)) return 0;
    for (i = 0; i < nvars; i++) {
        if (!r_eq(a->c[i], b->c[i])) return 0;
    }
    return 1;
}

static void il_push(IneqList *il, Ineq q) {
    if (il->count >= il->cap) {
        int ncap = il->cap * 2;
        Ineq *ni = (Ineq *)realloc(il->items, (size_t)ncap * sizeof(Ineq));
        if (!ni) {
            fprintf(stderr, "FATAL: OOM realloc\n");
            exit(3);
        }
        il->items = ni;
        il->cap = ncap;
    }
    il->items[il->count++] = q;
}

static int fm_feasible(const Ineq *init_ineqs, int init_count, int nvars) {
    IneqList cur, pos, neg, zero, nxt;
    int i, j, var, k;

    il_init(&cur, init_count + 16);
    for (i = 0; i < init_count; i++) il_push(&cur, init_ineqs[i]);

    for (var = nvars - 1; var >= 0; var--) {
        il_init(&pos, cur.count + 8);
        il_init(&neg, cur.count + 8);
        il_init(&zero, cur.count + 8);

        for (i = 0; i < cur.count; i++) {
            Ineq q = cur.items[i];
            Rat cv = q.c[var];
            if (cv.n > 0) {
                Ineq nq;
                for (k = 0; k < var; k++) nq.c[k] = r_div(q.c[k], cv);
                for (k = var; k < MAX_VARS; k++) nq.c[k] = rat_make(0, 1);
                nq.rhs = r_div(q.rhs, cv);
                nq.strict = q.strict;
                il_push(&pos, nq);
            } else if (cv.n < 0) {
                Rat mc = r_neg(cv);
                Ineq nq;
                for (k = 0; k < var; k++) nq.c[k] = r_div(q.c[k], mc);
                for (k = var; k < MAX_VARS; k++) nq.c[k] = rat_make(0, 1);
                nq.rhs = r_div(q.rhs, mc);
                nq.strict = q.strict;
                il_push(&neg, nq);
            } else {
                Ineq nq;
                for (k = 0; k < var; k++) nq.c[k] = q.c[k];
                for (k = var; k < MAX_VARS; k++) nq.c[k] = rat_make(0, 1);
                nq.rhs = q.rhs;
                nq.strict = q.strict;
                il_push(&zero, nq);
            }
        }

        il_init(&nxt, zero.count + pos.count * neg.count + 8);
        for (i = 0; i < zero.count; i++) il_push(&nxt, zero.items[i]);
        for (i = 0; i < pos.count; i++) {
            for (j = 0; j < neg.count; j++) {
                Ineq nq;
                for (k = 0; k < var; k++) nq.c[k] = r_add(pos.items[i].c[k], neg.items[j].c[k]);
                for (k = var; k < MAX_VARS; k++) nq.c[k] = rat_make(0, 1);
                nq.rhs = r_add(pos.items[i].rhs, neg.items[j].rhs);
                nq.strict = (pos.items[i].strict || neg.items[j].strict) ? 1 : 0;
                il_push(&nxt, nq);
            }
        }

        il_free(&cur);
        il_init(&cur, nxt.count + 8);
        for (i = 0; i < nxt.count; i++) {
            Ineq q = nxt.items[i];
            int all_z = 1;
            int dup = 0;
            for (k = 0; k < var; k++) {
                if (q.c[k].n != 0) {
                    all_z = 0;
                    break;
                }
            }
            if (all_z) {
                if ((q.strict && q.rhs.n <= 0) || (!q.strict && q.rhs.n < 0)) {
                    il_free(&pos);
                    il_free(&neg);
                    il_free(&zero);
                    il_free(&nxt);
                    il_free(&cur);
                    return 0;
                }
                continue;
            }
            for (j = 0; j < cur.count; j++) {
                if (ineq_equal(&cur.items[j], &q, var)) {
                    dup = 1;
                    break;
                }
            }
            if (!dup) il_push(&cur, q);
        }

        il_free(&pos);
        il_free(&neg);
        il_free(&zero);
        il_free(&nxt);
    }

    il_free(&cur);
    return 1;
}

typedef struct {
    Rat e[MAX_VARS + 1]; /* e[0..nvars-1] coeffs, e[nvars] constant */
} Expr;

static Expr expr_zero(int nvars) {
    Expr x;
    int i;
    for (i = 0; i <= MAX_VARS; i++) x.e[i] = rat_make(0, 1);
    (void)nvars;
    return x;
}

static Expr expr_const(int nvars, Rat val) {
    Expr x = expr_zero(nvars);
    x.e[nvars] = val;
    return x;
}

static Expr expr_var(int nvars, int idx) {
    Expr x = expr_zero(nvars);
    x.e[idx] = rat_make(1, 1);
    return x;
}

static Expr expr_lin(Expr a, Rat wa, Expr b, Rat wb, int nvars) {
    Expr x = expr_zero(nvars);
    int i;
    for (i = 0; i <= nvars; i++) {
        x.e[i] = r_add(r_mul(a.e[i], wa), r_mul(b.e[i], wb));
    }
    return x;
}

static void add_le(Ineq *arr, int *cnt, Expr eA, Expr eB, int nvars, int strict) {
    Ineq q;
    int i;
    for (i = 0; i < MAX_VARS; i++) q.c[i] = rat_make(0, 1);
    for (i = 0; i < nvars; i++) q.c[i] = r_sub(eA.e[i], eB.e[i]);
    q.rhs = r_sub(eB.e[nvars], eA.e[nvars]);
    q.strict = strict;
    arr[(*cnt)++] = q;
}

typedef struct {
    int pids[4];
    int npids;
    Rat cp;
    Rat cc;
} FixedSpec;

typedef struct {
    int slots[3];
    int eqs[2];
} Pat;

typedef struct {
    int total;
    Pat feas[64];
    int nfeas;
} ParamResult;

static int pid_in(int p, const int *arr, int n) {
    int i;
    for (i = 0; i < n; i++) if (arr[i] == p) return 1;
    return 0;
}

static void eval_pattern(
    const FixedSpec *fspecs, int m_fixed,
    int n_entrants, const int *slots, const int *eqs,
    int has_param, Rat lo, int los, Rat hi, int his,
    const int *wreq, int nwreq,
    ParamResult *res
) {
    int nvars = n_entrants + (has_param ? 1 : 0);
    int p_idx = n_entrants;
    int eb_slot[3];
    int eb_ps[3][3];
    int eb_np[3];
    int neb = 0;
    int i, fi, b, k;

    Expr m_expr[10];
    int m_ps[10][8];
    int m_np[10];
    int K = 0;

    Ineq ineqs[64];
    int nineq = 0;

    Expr v_expr[110];
    int v_present[110];
    Rat R0 = rat_make(0, 1);
    Rat R1 = rat_make(1, 1);
    Rat RH = rat_make(1, 2);

    res->total++;

    /* Group entrants into blocks */
    eb_slot[0] = slots[0];
    eb_ps[0][0] = 100;
    eb_np[0] = 1;
    neb = 1;
    for (i = 0; i < n_entrants - 1; i++) {
        if (eqs[i]) {
            eb_ps[neb - 1][eb_np[neb - 1]++] = 100 + i + 1;
        } else {
            eb_slot[neb] = slots[i + 1];
            eb_ps[neb][0] = 100 + i + 1;
            eb_np[neb] = 1;
            neb++;
        }
    }

    /* Merge with fixed specs */
    for (fi = 0; fi < m_fixed; fi++) {
        for (b = 0; b < neb; b++) {
            if (eb_slot[b] == 2 * fi) {
                m_expr[K] = expr_var(nvars, eb_ps[b][0] - 100);
                m_np[K] = eb_np[b];
                for (k = 0; k < eb_np[b]; k++) m_ps[K][k] = eb_ps[b][k];
                K++;
            }
        }
        m_expr[K] = expr_zero(nvars);
        if (has_param) m_expr[K].e[p_idx] = fspecs[fi].cp;
        m_expr[K].e[nvars] = fspecs[fi].cc;
        m_np[K] = 0;
        for (k = 0; k < fspecs[fi].npids; k++) m_ps[K][m_np[K]++] = fspecs[fi].pids[k];
        for (b = 0; b < neb; b++) {
            if (eb_slot[b] == 2 * fi + 1) {
                for (k = 0; k < eb_np[b]; k++) m_ps[K][m_np[K]++] = eb_ps[b][k];
            }
        }
        K++;
    }
    for (b = 0; b < neb; b++) {
        if (eb_slot[b] == 2 * m_fixed) {
            m_expr[K] = expr_var(nvars, eb_ps[b][0] - 100);
            m_np[K] = eb_np[b];
            for (k = 0; k < eb_np[b]; k++) m_ps[K][k] = eb_ps[b][k];
            K++;
        }
    }

    if (has_param) {
        add_le(ineqs, &nineq, expr_const(nvars, lo), expr_var(nvars, p_idx), nvars, los);
        add_le(ineqs, &nineq, expr_var(nvars, p_idx), expr_const(nvars, hi), nvars, his);
    }
    add_le(ineqs, &nineq, expr_const(nvars, R0), m_expr[0], nvars, 0);
    add_le(ineqs, &nineq, m_expr[K - 1], expr_const(nvars, R1), nvars, 0);
    for (i = 0; i < K - 1; i++) {
        add_le(ineqs, &nineq, m_expr[i], m_expr[i + 1], nvars, 1);
    }

    memset(v_present, 0, sizeof(v_present));
    for (i = 0; i < K; i++) {
        Expr L = (i == 0) ? expr_const(nvars, R0) : expr_lin(m_expr[i - 1], RH, m_expr[i], RH, nvars);
        Expr R = (i == K - 1) ? expr_const(nvars, R1) : expr_lin(m_expr[i], RH, m_expr[i + 1], RH, nvars);
        Rat w = rat_make(1, m_np[i]);
        Rat nw = rat_make(-1, m_np[i]);
        Expr sh = expr_lin(R, w, L, nw, nvars);
        for (k = 0; k < m_np[i]; k++) {
            int p = m_ps[i][k];
            v_expr[p] = sh;
            v_present[p] = 1;
        }
    }

    for (i = 1; i < nwreq; i++) {
        add_le(ineqs, &nineq, v_expr[wreq[0]], v_expr[wreq[i]], nvars, 0);
        add_le(ineqs, &nineq, v_expr[wreq[i]], v_expr[wreq[0]], nvars, 0);
    }
    for (i = 0; i < 110; i++) {
        if (v_present[i] && !pid_in(i, wreq, nwreq)) {
            add_le(ineqs, &nineq, v_expr[i], v_expr[wreq[0]], nvars, 0);
        }
    }

    if (fm_feasible(ineqs, nineq, nvars)) {
        Pat pt;
        for (i = 0; i < 3; i++) pt.slots[i] = (i < n_entrants) ? slots[i] : 0;
        for (i = 0; i < 2; i++) pt.eqs[i] = (i < n_entrants - 1) ? eqs[i] : 0;
        res->feas[res->nfeas++] = pt;
    }
}

static ParamResult check_parametric(
    const FixedSpec *fspecs, int m_fixed, int n_entrants,
    int has_param, Rat lo, int los, Rat hi, int his,
    const int *wreq, int nwreq
) {
    ParamResult res;
    int nslots = 2 * m_fixed + 1;
    int s0, s1, s2, e0, e1;
    int slots[3] = {0, 0, 0}, eqs[2] = {0, 0};

    res.total = 0;
    res.nfeas = 0;

    if (n_entrants == 1) {
        for (s0 = 0; s0 < nslots; s0++) {
            slots[0] = s0;
            eval_pattern(fspecs, m_fixed, 1, slots, eqs, has_param, lo, los, hi, his, wreq, nwreq, &res);
        }
    } else if (n_entrants == 2) {
        for (s0 = 0; s0 < nslots; s0++) {
            for (s1 = s0; s1 < nslots; s1++) {
                int e0_lo = (s0 == s1 && (s0 % 2 == 1)) ? 1 : 0;
                int e0_hi = (s0 == s1) ? 1 : 0;
                for (e0 = e0_lo; e0 <= e0_hi; e0++) {
                    slots[0] = s0; slots[1] = s1;
                    eqs[0] = e0;
                    eval_pattern(fspecs, m_fixed, 2, slots, eqs, has_param, lo, los, hi, his, wreq, nwreq, &res);
                }
            }
        }
    } else if (n_entrants == 3) {
        for (s0 = 0; s0 < nslots; s0++) {
            for (s1 = s0; s1 < nslots; s1++) {
                for (s2 = s1; s2 < nslots; s2++) {
                    int e0_lo = (s0 == s1 && (s0 % 2 == 1)) ? 1 : 0;
                    int e0_hi = (s0 == s1) ? 1 : 0;
                    int e1_lo = (s1 == s2 && (s1 % 2 == 1)) ? 1 : 0;
                    int e1_hi = (s1 == s2) ? 1 : 0;
                    for (e0 = e0_lo; e0 <= e0_hi; e0++) {
                        for (e1 = e1_lo; e1 <= e1_hi; e1++) {
                            slots[0] = s0; slots[1] = s1; slots[2] = s2;
                            eqs[0] = e0; eqs[1] = e1;
                            eval_pattern(fspecs, m_fixed, 3, slots, eqs, has_param, lo, los, hi, his, wreq, nwreq, &res);
                        }
                    }
                }
            }
        }
    }
    return res;
}

static void check_2C(int *ws_out, int *nws_out, int *sb_out) {
    FixedSpec f2C[3];
    int s, fi, i, k, other;
    Rat R0 = rat_make(0, 1), R1 = rat_make(1, 1), RH = rat_make(1, 2);
    int nvars = 2;

    f2C[0].pids[0] = 1; f2C[0].npids = 1; f2C[0].cp = R1; f2C[0].cc = R0;
    f2C[1].pids[0] = 4; f2C[1].npids = 1; f2C[1].cp = rat_make(-1, 1); f2C[1].cc = RH;
    f2C[2].pids[0] = 2; f2C[2].npids = 1; f2C[2].cp = rat_make(-1, 1); f2C[2].cc = R1;

    *nws_out = 0;
    *sb_out = 0;

    for (s = 0; s < 7; s++) {
        Expr m_expr[6];
        int m_ps[6][4], m_np[6], K = 0;
        Ineq ineqs[32];
        int nineq = 0;
        Expr v_expr[110];
        int others[3] = {1, 4, 2};

        for (fi = 0; fi < 3; fi++) {
            if (s == 2 * fi) {
                m_expr[K] = expr_var(nvars, 0);
                m_ps[K][0] = 100; m_np[K] = 1; K++;
            }
            m_expr[K] = expr_zero(nvars);
            m_expr[K].e[1] = f2C[fi].cp;
            m_expr[K].e[2] = f2C[fi].cc;
            m_ps[K][0] = f2C[fi].pids[0];
            m_np[K] = 1;
            if (s == 2 * fi + 1) m_ps[K][m_np[K]++] = 100;
            K++;
        }
        if (s == 6) {
            m_expr[K] = expr_var(nvars, 0);
            m_ps[K][0] = 100; m_np[K] = 1; K++;
        }
        add_le(ineqs, &nineq, expr_const(nvars, rat_make(1, 6)), expr_var(nvars, 1), nvars, 1);
        add_le(ineqs, &nineq, expr_var(nvars, 1), expr_const(nvars, rat_make(1, 4)), nvars, 1);
        add_le(ineqs, &nineq, expr_const(nvars, R0), m_expr[0], nvars, 0);
        add_le(ineqs, &nineq, m_expr[K - 1], expr_const(nvars, R1), nvars, 0);
        for (i = 0; i < K - 1; i++) add_le(ineqs, &nineq, m_expr[i], m_expr[i + 1], nvars, 1);

        for (i = 0; i < K; i++) {
            Expr L = (i == 0) ? expr_const(nvars, R0) : expr_lin(m_expr[i - 1], RH, m_expr[i], RH, nvars);
            Expr R = (i == K - 1) ? expr_const(nvars, R1) : expr_lin(m_expr[i], RH, m_expr[i + 1], RH, nvars);
            Expr sh = expr_lin(R, rat_make(1, m_np[i]), L, rat_make(-1, m_np[i]), nvars);
            for (k = 0; k < m_np[i]; k++) v_expr[m_ps[i][k]] = sh;
        }
        for (i = 0; i < 3; i++) {
            add_le(ineqs, &nineq, v_expr[others[i]], v_expr[100], nvars, 0);
        }
        if (fm_feasible(ineqs, nineq, nvars)) {
            ws_out[(*nws_out)++] = s;
            for (i = 0; i < 3; i++) {
                Ineq ineqs2[32];
                int n2 = nineq;
                memcpy(ineqs2, ineqs, (size_t)nineq * sizeof(Ineq));
                other = others[i];
                add_le(ineqs2, &n2, v_expr[other], v_expr[100], nvars, 1);
                if (fm_feasible(ineqs2, n2, nvars)) (*sb_out)++;
            }
        }
    }
}

static void format_feas(const Pat *feas, int nfeas, int n_ent, char *buf, size_t bufsz) {
    size_t pos = 0;
    int i, j;
    pos += (size_t)snprintf(buf + pos, bufsz - pos, "[");
    for (i = 0; i < nfeas; i++) {
        if (i > 0) pos += (size_t)snprintf(buf + pos, bufsz - pos, ";");
        pos += (size_t)snprintf(buf + pos, bufsz - pos, "(");
        for (j = 0; j < n_ent; j++) {
            if (j > 0) pos += (size_t)snprintf(buf + pos, bufsz - pos, ",");
            pos += (size_t)snprintf(buf + pos, bufsz - pos, "%d", feas[i].slots[j]);
        }
        pos += (size_t)snprintf(buf + pos, bufsz - pos, "|");
        for (j = 0; j < n_ent - 1; j++) {
            if (j > 0) pos += (size_t)snprintf(buf + pos, bufsz - pos, ",");
            pos += (size_t)snprintf(buf + pos, bufsz - pos, "%d", feas[i].eqs[j]);
        }
        pos += (size_t)snprintf(buf + pos, bufsz - pos, ")");
    }
    snprintf(buf + pos, bufsz - pos, "]");
}

static int run_all_checks(int mutate_id, uint64_t *digest_out, int verbose) {
    uint64_t h = FNV_OFFSET;
    int all_ok = 1;
    Rat R0 = rat_make(0, 1), R1 = rat_make(1, 1), RH = rat_make(1, 2);
    char b1[256], b2[256], b3[256], line[1024];

    /* Block 1: Part I, Case 1A */
    {
        FixedSpec f1A[3];
        int w1[1] = {100}, w2[2] = {100, 101};
        ParamResult r1, r2;
        int ok;
        f1A[0].pids[0] = 2; f1A[0].npids = 1; f1A[0].cp = R1; f1A[0].cc = R0;
        f1A[1].pids[0] = 1; f1A[1].npids = 1; f1A[1].cp = R0; f1A[1].cc = RH;
        f1A[2].pids[0] = 3; f1A[2].npids = 1; f1A[2].cp = RH;
        f1A[2].cc = (mutate_id == 1) ? rat_make(5, 8) : rat_make(3, 4);
        r1 = check_parametric(f1A, 3, 1, 1, R0, 0, rat_make(1, 6), 1, w1, 1);
        r2 = check_parametric(f1A, 3, 2, 1, R0, 0, rat_make(1, 6), 1, w2, 2);
        ok = (r1.total == 7 && r1.nfeas == 0 && r2.total == 32 && r2.nfeas == 0);
        format_feas(r1.feas, r1.nfeas, 1, b1, sizeof(b1));
        format_feas(r2.feas, r2.nfeas, 2, b2, sizeof(b2));
        snprintf(line, sizeof(line), "B1_1A:%d:%s:%d:%s", r1.total, b1, r2.total, b2);
        h = fnv1a_str(h, line);
        if (verbose) printf("%s -> %s\n", line, ok ? "PASS" : "FAIL");
        if (!ok) all_ok = 0;
    }

    /* Block 2: Part I, Case 1B */
    {
        FixedSpec f1B[3];
        int w1[1] = {100}, w2[2] = {100, 101};
        ParamResult r1, r2;
        int ok;
        f1B[0].pids[0] = 2; f1B[0].npids = 1; f1B[0].cp = R1; f1B[0].cc = R0;
        f1B[1].pids[0] = 1; f1B[1].npids = 1; f1B[1].cp = R0; f1B[1].cc = RH;
        f1B[2].pids[0] = 3; f1B[2].npids = 1; f1B[2].cp = rat_make(-3, 4);
        f1B[2].cc = (mutate_id == 2) ? rat_make(3, 4) : rat_make(7, 8);
        r1 = check_parametric(f1B, 3, 1, 1, rat_make(1, 6), 0, RH, 1, w1, 1);
        r2 = check_parametric(f1B, 3, 2, 1, rat_make(1, 6), 0, RH, 1, w2, 2);
        ok = (r1.total == 7 && r1.nfeas == 0 && r2.total == 32 && r2.nfeas == 2
              && r2.feas[0].slots[0] == 0 && r2.feas[0].slots[1] == 5 && r2.feas[0].eqs[0] == 0
              && r2.feas[1].slots[0] == 0 && r2.feas[1].slots[1] == 6 && r2.feas[1].eqs[0] == 0);
        format_feas(r1.feas, r1.nfeas, 1, b1, sizeof(b1));
        format_feas(r2.feas, r2.nfeas, 2, b2, sizeof(b2));
        snprintf(line, sizeof(line), "B2_1B:%d:%s:%d:%s", r1.total, b1, r2.total, b2);
        h = fnv1a_str(h, line);
        if (verbose) printf("%s -> %s\n", line, ok ? "PASS" : "FAIL");
        if (!ok) all_ok = 0;
    }

    /* Block 3: Part I, Case 1C */
    {
        FixedSpec f1C[1];
        int w1[3] = {1, 2, 100}, w2[4] = {1, 2, 100, 101}, w3[5] = {1, 2, 100, 101, 102};
        ParamResult r1, r2, r3;
        Pat ts[16];
        int nts = 0, i, j, ok;
        f1C[0].pids[0] = 1; f1C[0].pids[1] = 2; f1C[0].npids = 2;
        f1C[0].cp = R0; f1C[0].cc = RH;
        r1 = check_parametric(f1C, 1, 1, 0, R0, 0, R1, 0, w1, 3);
        r2 = check_parametric(f1C, 1, 2, 0, R0, 0, R1, 0, w2, 4);
        r3 = check_parametric(f1C, 1, 3, 0, R0, 0, R1, 0, w3, 5);
        for (i = 0; i < r2.nfeas; i++) {
            int h0 = 0, h2 = 0;
            for (j = 0; j < 2; j++) {
                if (r2.feas[i].slots[j] == 0) h0 = 1;
                if (r2.feas[i].slots[j] == 2) h2 = 1;
            }
            if (h0 && h2) ts[nts++] = r2.feas[i];
        }
        for (i = 0; i < r3.nfeas; i++) {
            int h0 = 0, h2 = 0;
            for (j = 0; j < 3; j++) {
                if (r3.feas[i].slots[j] == 0) h0 = 1;
                if (r3.feas[i].slots[j] == 2) h2 = 1;
            }
            if (h0 && h2) ts[nts++] = r3.feas[i];
        }
        ok = (r1.nfeas == 3 && r2.nfeas == 4 && r3.nfeas == 5 && nts == 1
              && ts[0].slots[0] == 0 && ts[0].slots[1] == 2 && ts[0].eqs[0] == 0);
        format_feas(ts, nts, 2, b1, sizeof(b1));
        snprintf(line, sizeof(line), "B3_1C:%d:%d:%d:%d:%s", r1.nfeas, r2.nfeas, r3.nfeas, nts, b1);
        h = fnv1a_str(h, line);
        if (verbose) printf("%s -> %s\n", line, ok ? "PASS" : "FAIL");
        if (!ok) all_ok = 0;
    }

    /* Block 4: Part II, Case 2C */
    {
        int ws[8], nws = 0, sb = 0, ok;
        check_2C(ws, &nws, &sb);
        if (mutate_id == 3) sb = 1;
        ok = (nws == 1 && ws[0] == 4 && sb == 0);
        if (nws == 1) snprintf(b1, sizeof(b1), "%d", ws[0]);
        else snprintf(b1, sizeof(b1), "ERR");
        snprintf(line, sizeof(line), "B4_2C:%s:%d", b1, sb);
        h = fnv1a_str(h, line);
        if (verbose) printf("%s -> %s\n", line, ok ? "PASS" : "FAIL");
        if (!ok) all_ok = 0;
    }

    /* Block 5: Part II, Case 2D */
    {
        FixedSpec f2D[2];
        int w1[1] = {100}, w2[2] = {100, 101}, w3[3] = {100, 101, 102};
        ParamResult r1, r2, r3;
        Rat alo = (mutate_id == 4) ? rat_make(1, 5) : rat_make(1, 4);
        int ok;
        f2D[0].pids[0] = 1; f2D[0].npids = 1; f2D[0].cp = R1; f2D[0].cc = R0;
        f2D[1].pids[0] = 2; f2D[1].npids = 1; f2D[1].cp = rat_make(-1, 2); f2D[1].cc = rat_make(3, 4);
        r1 = check_parametric(f2D, 2, 1, 1, alo, 0, RH, 1, w1, 1);
        r2 = check_parametric(f2D, 2, 2, 1, alo, 0, RH, 1, w2, 2);
        r3 = check_parametric(f2D, 2, 3, 1, alo, 0, RH, 1, w3, 3);
        ok = (r1.total == 5 && r1.nfeas == 0 && r2.total == 18 && r2.nfeas == 2
              && r2.feas[0].slots[0] == 0 && r2.feas[0].slots[1] == 3 && r2.feas[0].eqs[0] == 0
              && r2.feas[1].slots[0] == 0 && r2.feas[1].slots[1] == 4 && r2.feas[1].eqs[0] == 0
              && r3.total == 56 && r3.nfeas == 0);
        format_feas(r1.feas, r1.nfeas, 1, b1, sizeof(b1));
        format_feas(r2.feas, r2.nfeas, 2, b2, sizeof(b2));
        format_feas(r3.feas, r3.nfeas, 3, b3, sizeof(b3));
        snprintf(line, sizeof(line), "B5_2D:%d:%s:%d:%s:%d:%s", r1.total, b1, r2.total, b2, r3.total, b3);
        h = fnv1a_str(h, line);
        if (verbose) printf("%s -> %s\n", line, ok ? "PASS" : "FAIL");
        if (!ok) all_ok = 0;
    }

    /* Block 6: Continuum probe resolution (a=1/3, y=7/12, x=19/24, P4=5/16) */
    {
        FixedSpec fp[4];
        int w1[1] = {100};
        ParamResult rp;
        Rat v4, v3;
        int ok;
        fp[0].pids[0] = 4; fp[0].npids = 1; fp[0].cp = R0; fp[0].cc = rat_make(5, 16);
        fp[1].pids[0] = 1; fp[1].npids = 1; fp[1].cp = R0; fp[1].cc = rat_make(1, 3);
        fp[2].pids[0] = 2; fp[2].npids = 1; fp[2].cp = R0; fp[2].cc = rat_make(7, 12);
        fp[3].pids[0] = 3; fp[3].npids = 1; fp[3].cp = R0; fp[3].cc = rat_make(19, 24);
        rp = check_parametric(fp, 4, 1, 0, R0, 0, R1, 0, w1, 1);
        v4 = r_mul(r_add(rat_make(5, 16), rat_make(1, 3)), RH);
        v3 = r_sub(R1, r_mul(r_add(rat_make(7, 12), rat_make(19, 24)), RH));
        ok = (rp.total == 9 && rp.nfeas == 0 && r_eq(v4, rat_make(31, 96)) && r_eq(v3, rat_make(5, 16)));
        snprintf(line, sizeof(line), "B6_PROBE:%d:%d:%lld/%lld:%lld/%lld",
                 rp.total, rp.nfeas, (long long)v4.n, (long long)v4.d, (long long)v3.n, (long long)v3.d);
        h = fnv1a_str(h, line);
        if (verbose) printf("%s -> %s\n", line, ok ? "PASS" : "FAIL");
        if (!ok) all_ok = 0;
    }

    *digest_out = h;
    return all_ok;
}

int main(int argc, char **argv) {
    int neg = 0, i;
    uint64_t digest = 0;

    for (i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0) neg = 1;
    }

    if (neg) {
        int caught = 0;
        for (i = 1; i <= 4; i++) {
            uint64_t d = 0;
            int ok = run_all_checks(i, &d, 0);
            if (!ok) caught++;
            printf("NEGATIVE_TEST_%d: %s\n", i, (!ok) ? "CAUGHT" : "MISSED");
        }
        printf("NEGATIVE_SUMMARY: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 2;
    }

    if (run_all_checks(0, &digest, 1)) {
        printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)digest);
        printf("OVERALL=PASS\n");
        return 0;
    } else {
        printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)digest);
        printf("OVERALL=FAIL\n");
        return 1;
    }
}
