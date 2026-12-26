/*
 * Pure-Integer ISO C99 Companion Verifier.
 * Target: Bo-Syun Pan, Zhihan Zhang, Senrui Chen, and John Preskill,
 *         "Heterodyne Is All You Need: Optimal and Robust Single-Copy Non-Adaptive Gaussian State Learning",
 *         arXiv:2612.18669v1, Section 4 (Open problems: few-mode near-pure Gaussian tomography 2 <= n < 5).
 *
 * Strictly integer arithmetic only (no floating-point types or math library).
 * Bit-identical stdout with verify_preskill_2612_18669.py (CROSS_LANG_XDIFF=0).
 * Supports --negative 1, --negative 2, --negative 3 (each exits with code 1).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;

static const uint64_t FNV_OFFSET = UINT64_C(14695981039346656037);
static const uint64_t FNV_PRIME  = UINT64_C(1099511628211);

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (v & UINT64_C(0xFF))) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static i128 iabs128(i128 a) {
    return (a < 0) ? -a : a;
}

static i128 igcd(i128 a, i128 b) {
    a = iabs128(a);
    b = iabs128(b);
    while (b != 0) {
        i128 t = a % b;
        a = b;
        b = t;
    }
    return a;
}

typedef struct {
    i128 n;
    i128 d;
} Rat;

static Rat qnorm(i128 n, i128 d) {
    Rat r;
    if (d < 0) {
        n = -n;
        d = -d;
    }
    if (n == 0) {
        r.n = 0;
        r.d = 1;
        return r;
    }
    i128 g = igcd(n, d);
    r.n = n / g;
    r.d = d / g;
    return r;
}

static Rat qadd(Rat a, Rat b) {
    return qnorm(a.n * b.d + b.n * a.d, a.d * b.d);
}

static Rat qsub(Rat a, Rat b) {
    return qnorm(a.n * b.d - b.n * a.d, a.d * b.d);
}

static Rat qmul(Rat a, Rat b) {
    return qnorm(a.n * b.n, a.d * b.d);
}

static Rat qdiv(Rat a, Rat b) {
    return qnorm(a.n * b.d, a.d * b.n);
}

static int qle(Rat a, Rat b) {
    return (a.n * b.d <= b.n * a.d) ? 1 : 0;
}

static int qeq(Rat a, Rat b) {
    return (a.n == b.n && a.d == b.d) ? 1 : 0;
}

static void fail_now(const char *msg) {
    printf("FAIL: %s\n", msg);
    exit(1);
}

static void solve_linear_rat(Rat mat[8][8], const Rat rhs[8], int dim, Rat out[8]) {
    Rat A[8][9];
    int r, c, col, piv;
    for (r = 0; r < dim; ++r) {
        for (c = 0; c < dim; ++c) {
            A[r][c] = mat[r][c];
        }
        A[r][dim] = rhs[r];
    }
    for (col = 0; col < dim; ++col) {
        Rat pv;
        piv = col;
        while (piv < dim && A[piv][col].n == 0) {
            piv += 1;
        }
        if (piv == dim) {
            fail_now("singular rational system");
        }
        if (piv != col) {
            for (c = 0; c <= dim; ++c) {
                Rat tmp = A[col][c];
                A[col][c] = A[piv][c];
                A[piv][c] = tmp;
            }
        }
        pv = A[col][col];
        for (c = col; c <= dim; ++c) {
            A[col][c] = qdiv(A[col][c], pv);
        }
        for (r = 0; r < dim; ++r) {
            if (r != col && A[r][col].n != 0) {
                Rat fac = A[r][col];
                for (c = col; c <= dim; ++c) {
                    A[r][c] = qsub(A[r][c], qmul(fac, A[col][c]));
                }
            }
        }
    }
    for (r = 0; r < dim; ++r) {
        out[r] = A[r][dim];
    }
}

static Rat s_disk_rat(Rat wx, Rat wy, Rat a) {
    Rat one = qnorm(1, 1);
    Rat two = qnorm(2, 1);
    Rat w2 = qadd(qmul(wx, wx), qmul(wy, wy));
    Rat one_m_w2 = qsub(one, w2);
    Rat om_wx = qsub(one, wx);
    Rat op_wx = qadd(one, wx);
    Rat abs_1mW_sq = qadd(qmul(om_wx, om_wx), qmul(wy, wy));
    Rat abs_1pW_sq = qadd(qmul(op_wx, op_wx), qmul(wy, wy));
    Rat num = qmul(two, qadd(qmul(two, op_wx), qmul(qsub(a, one), one_m_w2)));
    Rat den = qadd(qadd(qmul(a, abs_1mW_sq), qdiv(abs_1pW_sq, a)), qmul(two, one_m_w2));
    return qdiv(num, den);
}

static void run_all(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    int total_checks = 0;

    /* ------------------------------------------------------------------
     * SUITE 1: Exact 2n x 2n Matrix Inversion vs Complex-Disk Identity
     * ------------------------------------------------------------------ */
    {
        typedef struct {
            int n;
            int denom;
            int u[4];
            int v[4];
            int d[4];
        } VecSpec;
        static const VecSpec specs[9] = {
            {1, 5, {3, 0, 0, 0}, {4, 0, 0, 0}, {1, 0, 0, 0}},
            {1, 5, {3, 0, 0, 0}, {4, 0, 0, 0}, {3, 0, 0, 0}},
            {2, 5, {1, 2, 0, 0}, {2, 4, 0, 0}, {1, 1, 0, 0}},
            {2, 5, {1, 2, 0, 0}, {2, 4, 0, 0}, {2, 5, 0, 0}},
            {2, 5, {4, 2, 0, 0}, {2, 1, 0, 0}, {3, 7, 0, 0}},
            {3, 6, {1, 1, 4, 0}, {1, 1, 4, 0}, {1, 2, 4, 0}},
            {3, 6, {4, 1, 1, 0}, {1, 4, 1, 0}, {2, 3, 5, 0}},
            {4, 4, {1, 1, 1, 3}, {1, 1, 1, 1}, {1, 2, 3, 4}},
            {4, 4, {3, 1, 1, 1}, {1, 1, 1, 1}, {2, 1, 5, 3}}
        };
        static const int a_vals[2] = {2, 5};
        int s1_checks = 0;
        int si, ai;
        for (si = 0; si < 9; ++si) {
            int n = specs[si].n;
            int denom = specs[si].denom;
            int dim = 2 * n;
            int norm_sq = 0;
            Rat F[8];
            Rat OmF[8];
            int j;
            for (j = 0; j < n; ++j) {
                norm_sq += specs[si].u[j] * specs[si].u[j] + specs[si].v[j] * specs[si].v[j];
            }
            if (norm_sq != denom * denom) {
                fail_now("S1 test vector not unit norm");
            }
            for (j = 0; j < n; ++j) {
                F[j] = qnorm(specs[si].u[j], denom);
                F[n + j] = qnorm(specs[si].v[j], denom);
                OmF[j] = qnorm(specs[si].v[j], denom);
                OmF[n + j] = qnorm(-specs[si].u[j], denom);
            }
            for (ai = 0; ai < 2; ++ai) {
                int a_int = a_vals[ai];
                Rat a = qnorm(a_int, 1);
                Rat inv_a = qnorm(1, a_int);
                Rat c1 = qsub(inv_a, qnorm(1, 1));
                Rat c2 = qsub(a, qnorm(1, 1));
                Rat half = qnorm(1, 2);
                Rat CF[8][8];
                Rat sol[8];
                Rat s_mat = qnorm(0, 1);
                Rat wx = qnorm(0, 1);
                Rat wy = qnorm(0, 1);
                Rat s_exact;
                int ri, ci, i;
                for (ri = 0; ri < dim; ++ri) {
                    for (ci = 0; ci < dim; ++ci) {
                        Rat val = qadd(qmul(c1, qmul(F[ri], F[ci])), qmul(c2, qmul(OmF[ri], OmF[ci])));
                        if (ri == ci) {
                            Rat m_diag = (ri < n) ? qnorm(1, specs[si].d[ri]) : qnorm(specs[si].d[ri - n], 1);
                            val = qadd(val, qadd(qnorm(1, 1), m_diag));
                        }
                        CF[ri][ci] = qmul(half, val);
                    }
                }
                solve_linear_rat(CF, F, dim, sol);
                for (i = 0; i < dim; ++i) {
                    s_mat = qadd(s_mat, qmul(F[i], sol[i]));
                }
                for (j = 0; j < n; ++j) {
                    Rat rj = qnorm(specs[si].d[j] - 1, specs[si].d[j] + 1);
                    Rat uj = F[j];
                    Rat vj = F[n + j];
                    Rat re_z2 = qsub(qmul(uj, uj), qmul(vj, vj));
                    Rat im_z2 = qmul(qnorm(2, 1), qmul(uj, vj));
                    wx = qadd(wx, qmul(rj, re_z2));
                    wy = qadd(wy, qmul(rj, im_z2));
                }
                s_exact = s_disk_rat(wx, wy, a);
                if (neg_mode == 1 && n == 2 && a_int == 2 && specs[si].d[0] == 2) {
                    s_exact = qadd(s_exact, qnorm(1, 1000));
                }
                if (!qeq(s_mat, s_exact)) {
                    fail_now("S1 matrix inversion != complex-disk identity");
                }
                s1_checks += 1;
                h = fnv_mix(h, (int64_t)((s_mat.n % 999983) * 1009 + (s_mat.d % 999983)));
            }
        }
        total_checks += s1_checks;
        printf("SUITE1_PASS checks=%d\n", s1_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 2: Universal Envelope s(W, a) <= min(2a, 12/|1-W|)
     * ------------------------------------------------------------------ */
    {
        static const int disk_pts[13][4] = {
            {1, 1, 0, 1},
            {999, 1000, 0, 1},
            {999, 1000, 1, 1000},
            {99, 100, 0, 1},
            {99, 100, 1, 100},
            {9, 10, 0, 1},
            {9, 10, 1, 5},
            {5, 6, 0, 1},
            {5, 6, 1, 6},
            {1, 2, 1, 2},
            {0, 1, 0, 1},
            {0, 1, 1, 1},
            {-1, 1, 0, 1}
        };
        static const int a_list[7] = {1, 2, 6, 36, 100, 1000, 10000};
        int s2_checks = 0;
        int pi, ai;
        for (pi = 0; pi < 13; ++pi) {
            int wxn = disk_pts[pi][0];
            int wxd = disk_pts[pi][1];
            int wyn = disk_pts[pi][2];
            int wyd = disk_pts[pi][3];
            Rat wx = qnorm(wxn, wxd);
            Rat wy = qnorm(wyn, wyd);
            Rat w2 = qadd(qmul(wx, wx), qmul(wy, wy));
            Rat om_wx = qsub(qnorm(1, 1), wx);
            Rat delta2 = qadd(qmul(om_wx, om_wx), qmul(wy, wy));
            if (!qle(w2, qnorm(1, 1))) {
                fail_now("S2 point outside unit disk");
            }
            for (ai = 0; ai < 7; ++ai) {
                i128 a_int = a_list[ai];
                Rat a = qnorm(a_int, 1);
                Rat s = s_disk_rat(wx, wy, a);
                if (!qle(s, qnorm(2 * a_int, 1))) {
                    fail_now("S2 s > 2a violated");
                }
                if (wxn == 1 && wxd == 1 && wyn == 0) {
                    if (!qeq(s, qnorm(2 * a_int, 1))) {
                        fail_now("S2 peak at W=1 != 2a");
                    }
                }
                if (qle(qnorm(1, a_int * a_int), delta2)) {
                    Rat lhs = qmul(qmul(s, s), delta2);
                    if (neg_mode == 2 && a_int == 10000 && wxn == 999 && wxd == 1000 && wyn == 0) {
                        lhs = qnorm(145, 1);
                    }
                    if (!qle(lhs, qnorm(144, 1))) {
                        fail_now("S2 s <= 12/|1-W| violated");
                    }
                }
                s2_checks += 1;
                h = fnv_mix(h, (int64_t)((s.n % 999983) * 31 + (s.d % 999983) + a_int));
            }
        }
        total_checks += s2_checks;
        printf("SUITE2_PASS checks=%d\n", s2_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 3: Uniform ||r \odot u||^2 >= 1 - 3*tau >= 1/2
     * ------------------------------------------------------------------ */
    {
        typedef struct {
            int n;
            int rn[4];
            int rd[4];
        } RProf;
        static const RProf profs[8] = {
            {2, {1, 1, 0, 0}, {1, 1, 1, 1}},
            {2, {99, 99, 0, 0}, {100, 100, 1, 1}},
            {2, {1, 0, 0, 0}, {1, 1, 1, 1}},
            {2, {1, 1, 0, 0}, {1, 2, 1, 1}},
            {3, {1, 1, 1, 0}, {1, 1, 1, 1}},
            {3, {1, 99, 0, 0}, {1, 100, 1, 1}},
            {4, {1, 1, 1, 1}, {1, 1, 1, 1}},
            {4, {1, 99, 1, 0}, {1, 100, 2, 1}}
        };
        static const int taus[4][2] = {{1, 1000}, {1, 100}, {1, 12}, {1, 6}};
        int s3_checks = 0;
        int ri, ti;
        for (ri = 0; ri < 8; ++ri) {
            int n = profs[ri].n;
            for (ti = 0; ti < 4; ++ti) {
                Rat tau = qnorm(taus[ti][0], taus[ti][1]);
                Rat v2[4];
                Rat u2[4];
                Rat rem, reW, om_reW_direct, om_reW, ru_sq;
                int j;
                for (j = 0; j < n; ++j) {
                    v2[j] = qnorm(0, 1);
                    u2[j] = qnorm(0, 1);
                }
                v2[0] = qmul(tau, qnorm(1, 4));
                rem = qsub(qnorm(1, 1), v2[0]);
                if (n >= 2) {
                    u2[1] = qmul(tau, qnorm(1, 8));
                    rem = qsub(rem, u2[1]);
                }
                u2[0] = rem;
                reW = qnorm(0, 1);
                om_reW_direct = qnorm(0, 1);
                ru_sq = qnorm(0, 1);
                for (j = 0; j < n; ++j) {
                    Rat rj = qnorm(profs[ri].rn[j], profs[ri].rd[j]);
                    Rat t1 = qmul(qsub(qnorm(1, 1), rj), u2[j]);
                    Rat t2 = qmul(qadd(qnorm(1, 1), rj), v2[j]);
                    reW = qadd(reW, qmul(rj, qsub(u2[j], v2[j])));
                    om_reW_direct = qadd(om_reW_direct, qadd(t1, t2));
                    ru_sq = qadd(ru_sq, qmul(qmul(rj, rj), u2[j]));
                }
                om_reW = qsub(qnorm(1, 1), reW);
                if (!qeq(om_reW, om_reW_direct)) {
                    fail_now("S3 1 - Re(W) identity mismatch");
                }
                if (qle(om_reW, tau)) {
                    Rat floor_bound = qsub(qnorm(1, 1), qmul(qnorm(3, 1), tau));
                    if (!qle(floor_bound, ru_sq)) {
                        fail_now("S3 ||r*u||^2 < 1 - 3*tau");
                    }
                    if (!qle(qnorm(1, 2), ru_sq)) {
                        fail_now("S3 ||r*u||^2 < 1/2");
                    }
                }
                s3_checks += 1;
                h = fnv_mix(h, (int64_t)((i128)n * 10007 + (ru_sq.n % 999983) * 17 + (ru_sq.d % 999983)));
            }
        }
        total_checks += s3_checks;
        printf("SUITE3_PASS checks=%d\n", s3_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 4: Homodyne Lower Bound s_hom >= 1/(10*g) on Good Region
     * ------------------------------------------------------------------ */
    {
        static const int a_vals[5] = {2, 10, 100, 1000, 10000};
        static const int y_facs[3][2] = {{0, 1}, {1, 2}, {1, 1}};
        int s4_checks = 0;
        int ai, gi, yi;
        for (ai = 0; ai < 5; ++ai) {
            int a_int = a_vals[ai];
            Rat a = qnorm(a_int, 1);
            Rat g_list[4];
            g_list[0] = qnorm(1, a_int);
            g_list[1] = qnorm(2, a_int);
            g_list[2] = qnorm(1, 10);
            g_list[3] = qnorm(1, 4);
            for (gi = 0; gi < 4; ++gi) {
                Rat g = g_list[gi];
                if (!(qle(qnorm(1, a_int), g) && qle(g, qnorm(1, 4)))) {
                    continue;
                }
                for (yi = 0; yi < 3; ++yi) {
                    Rat y = qmul(g, qnorm(y_facs[yi][0], y_facs[yi][1]));
                    Rat wx = qsub(qnorm(1, 1), qmul(qnorm(2, 1), g));
                    Rat wy = qmul(qnorm(2, 1), y);
                    Rat s_hom = s_disk_rat(wx, wy, a);
                    Rat lhs = qmul(qmul(qnorm(10, 1), g), s_hom);
                    if (neg_mode == 3 && a_int == 10000 && gi == 3 && yi == 2) {
                        lhs = qnorm(9, 10);
                    }
                    if (!qle(qnorm(1, 1), lhs)) {
                        fail_now("S4 10*g*s_hom < 1 on good region");
                    }
                    s4_checks += 1;
                    h = fnv_mix(h, (int64_t)((i128)a_int * 997 + (lhs.n % 999983)));
                }
            }
        }
        total_checks += s4_checks;
        printf("SUITE4_PASS checks=%d\n", s4_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 5: Exact Rational Constants & Archimedes Pi Bounds
     * ------------------------------------------------------------------ */
    {
        int s5_checks = 0;
        if (!((i128)2304 * 2304 < (i128)6 * (6125 - 5184) * (6125 - 5184))) {
            fail_now("S5 n=4 constant cert failed");
        }
        s5_checks += 1;
        if (!((i128)576 * 576 < (i128)3 * 333 * 333)) {
            fail_now("S5 n=2 constant cert failed");
        }
        s5_checks += 1;
        if (!((i128)16 * 2 * 71 * 71 < (i128)4 * 223 * 223)) {
            fail_now("S5 n=3 pi tail cert failed");
        }
        if (!((i128)64 * 2 * 71 * 71 < (i128)16 * 223 * 223)) {
            fail_now("S5 n=4 pi tail cert failed");
        }
        if (!(4 * 3 * 71 < 4 * 223)) {
            fail_now("S5 4/pi < 4/3 cert failed");
        }
        s5_checks += 3;
        h = fnv_mix(h, (int64_t)(6125 * 333 + 223 * 71));
        total_checks += s5_checks;
        printf("SUITE5_PASS checks=%d\n", s5_checks);
    }

    /* ------------------------------------------------------------------
     * SUITE 6: Le Cam Sample-Complexity & Near-Pure Impurity Bounds
     * ------------------------------------------------------------------ */
    {
        static const int mults[2] = {25, 30};
        static const int eps_n[2][3] = {{1, 1, 3}, {1, 1, 1}};
        static const int eps_d[2][3] = {{1000, 100, 25}, {1000, 100, 30}};
        static const int Es[4] = {1, 10, 100, 1000};
        int s6_checks = 0;
        int ti, ei, k;
        for (ti = 0; ti < 2; ++ti) {
            int mult = mults[ti];
            for (ei = 0; ei < 3; ++ei) {
                Rat eps = qnorm(eps_n[ti][ei], eps_d[ti][ei]);
                Rat t = qmul(qnorm(mult, 1), eps);
                Rat om_half_t = qsub(qnorm(1, 1), qmul(t, qnorm(1, 2)));
                Rat imp_lhs = qmul(qadd(qnorm(1, 1), t), qmul(om_half_t, om_half_t));
                Rat x, om_sixth, sep_rhs;
                if (!qle(imp_lhs, qnorm(1, 1))) {
                    fail_now("S6 near-pure impurity bound failed");
                }
                if (mult == 25) {
                    x = qmul(t, qnorm(1, 2));
                } else {
                    x = qdiv(qmul(t, t), qnorm(36, 1));
                }
                om_sixth = qsub(qnorm(1, 1), qmul(x, qnorm(1, 6)));
                sep_rhs = qmul(qadd(qnorm(1, 1), x), qmul(om_sixth, om_sixth));
                if (!qle(qnorm(1, 1), sep_rhs)) {
                    fail_now("S6 trace distance separation bound failed");
                }
                for (k = 0; k < 4; ++k) {
                    int E_int = Es[k];
                    int a_int = 2 * E_int;
                    Rat op_term = qdiv(qadd(qnorm(1, 1), t), qnorm(2 * a_int, 1));
                    if (!qle(op_term, qnorm(E_int, 1))) {
                        fail_now("S6 operator norm exceeded E");
                    }
                }
                s6_checks += 1;
                h = fnv_mix(h, (int64_t)((i128)mult * 10007 + (t.n % 999983) * 19 + (t.d % 999983)));
            }
        }
        total_checks += s6_checks;
        printf("SUITE6_PASS checks=%d\n", s6_checks);
    }

    printf("TOTAL=%d FNV1A_64=%016llx\n", total_checks, (unsigned long long)h);
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        if (strcmp(argv[2], "1") == 0) {
            neg_mode = 1;
        } else if (strcmp(argv[2], "2") == 0) {
            neg_mode = 2;
        } else if (strcmp(argv[2], "3") == 0) {
            neg_mode = 3;
        } else {
            fail_now("unknown negative mode");
        }
    }
    run_all(neg_mode);
    return 0;
}
