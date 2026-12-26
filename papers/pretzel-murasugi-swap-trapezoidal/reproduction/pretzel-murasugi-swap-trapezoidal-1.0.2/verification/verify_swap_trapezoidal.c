/*
 * Integer-Only ISO C99 Verifier
 * Target: Cimasoni, Ferretti, Harper, Kohli, Tahar (arXiv:2612.39215v1, Dec 23, 2026)
 *         Conjecture 3.10 , Example 3.15, Example 3.17, Remark 4.1
 * Zero floating-point types or math library calls. Byte-exact match to Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_DEG 64
#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME 1099511628211ULL

typedef __int128 i128;

typedef struct {
    int len;
    int64_t c[MAX_DEG];
} Poly;

typedef struct {
    Poly e[2][2];
} Mat2;

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int shift;
    for (shift = 0; shift < 64; shift += 8) {
        h ^= (v >> shift) & 0xFFULL;
        h *= FNV_PRIME;
    }
    return h;
}

static Poly poly_zero(void) {
    Poly p;
    memset(&p, 0, sizeof(p));
    p.len = 1;
    p.c[0] = 0;
    return p;
}

static Poly poly_const(int64_t v) {
    Poly p = poly_zero();
    p.c[0] = v;
    return p;
}

static Poly poly_trim(Poly p) {
    while (p.len > 1 && p.c[p.len - 1] == 0) {
        p.len--;
    }
    return p;
}

static Poly poly_add(Poly a, Poly b) {
    Poly r = poly_zero();
    int n = (a.len > b.len) ? a.len : b.len;
    int i;
    r.len = n;
    for (i = 0; i < n; i++) {
        int64_t va = (i < a.len) ? a.c[i] : 0;
        int64_t vb = (i < b.len) ? b.c[i] : 0;
        r.c[i] = va + vb;
    }
    return poly_trim(r);
}

static Poly poly_sub(Poly a, Poly b) {
    Poly r = poly_zero();
    int n = (a.len > b.len) ? a.len : b.len;
    int i;
    r.len = n;
    for (i = 0; i < n; i++) {
        int64_t va = (i < a.len) ? a.c[i] : 0;
        int64_t vb = (i < b.len) ? b.c[i] : 0;
        r.c[i] = va - vb;
    }
    return poly_trim(r);
}

static Poly poly_mul(Poly a, Poly b) {
    Poly r = poly_zero();
    int i, j;
    r.len = a.len + b.len - 1;
    for (i = 0; i < a.len; i++) {
        if (a.c[i] == 0) continue;
        for (j = 0; j < b.len; j++) {
            r.c[i + j] += a.c[i] * b.c[j];
        }
    }
    return poly_trim(r);
}

static Poly poly_shift(Poly a, int k) {
    Poly r = poly_zero();
    int i;
    if (k <= 0) return poly_trim(a);
    r.len = a.len + k;
    for (i = 0; i < a.len; i++) {
        r.c[i + k] = a.c[i];
    }
    return poly_trim(r);
}

static Poly poly_qint(int n) {
    Poly r = poly_zero();
    int i;
    if (n <= 0) return r;
    r.len = n;
    for (i = 0; i < n; i++) r.c[i] = 1;
    return r;
}

static int poly_eq(Poly a, Poly b) {
    int i;
    a = poly_trim(a);
    b = poly_trim(b);
    if (a.len != b.len) return 0;
    for (i = 0; i < a.len; i++) {
        if (a.c[i] != b.c[i]) return 0;
    }
    return 1;
}

static int poly_div_cyc6(Poly p, Poly *out) {
    Poly r = poly_trim(p);
    Poly q = poly_zero();
    int i;
    if (r.len < 3) return 0;
    q.len = r.len - 2;
    for (i = r.len - 1; i >= 2; i--) {
        int64_t c = r.c[i];
        q.c[i - 2] = c;
        r.c[i] -= c;
        r.c[i - 1] += c;
        r.c[i - 2] -= c;
    }
    if (r.c[0] != 0 || r.c[1] != 0) return 0;
    *out = poly_trim(q);
    return 1;
}

static Mat2 mat2_id(void) {
    Mat2 M;
    M.e[0][0] = poly_const(1);
    M.e[0][1] = poly_const(0);
    M.e[1][0] = poly_const(0);
    M.e[1][1] = poly_const(1);
    return M;
}

static Mat2 mat2_X(void) {
    Mat2 M;
    M.e[0][0] = poly_const(1);
    M.e[0][1] = poly_const(1);
    M.e[1][0] = poly_const(0);
    M.e[1][1] = poly_shift(poly_const(1), 1);
    return M;
}

static Mat2 mat2_Y(void) {
    Mat2 M;
    M.e[0][0] = poly_const(1);
    M.e[0][1] = poly_const(0);
    M.e[1][0] = poly_shift(poly_const(1), 1);
    M.e[1][1] = poly_shift(poly_const(1), 1);
    return M;
}

static Mat2 mat2_mul(Mat2 A, Mat2 B) {
    Mat2 R;
    int i, j;
    for (i = 0; i < 2; i++) {
        for (j = 0; j < 2; j++) {
            R.e[i][j] = poly_add(
                poly_mul(A.e[i][0], B.e[0][j]),
                poly_mul(A.e[i][1], B.e[1][j])
            );
        }
    }
    return R;
}

static Mat2 mat2_pow(Mat2 M, int k) {
    Mat2 R = mat2_id();
    int i;
    for (i = 0; i < k; i++) {
        R = mat2_mul(R, M);
    }
    return R;
}

static int braid_alex_poly(const int *a_arr, const int *b_arr, int ell, Poly *out) {
    Mat2 W = mat2_id();
    Mat2 X = mat2_X();
    Mat2 Y = mat2_Y();
    Poly tr;
    int i, A = 0, B = 0, mx;
    for (i = 0; i < ell; i++) {
        W = mat2_mul(W, mat2_pow(X, a_arr[i]));
        W = mat2_mul(W, mat2_pow(Y, b_arr[i]));
        A += a_arr[i];
        B += b_arr[i];
    }
    tr = poly_add(W.e[0][0], W.e[1][1]);
    mx = (A > B) ? A : B;
    if (tr.len <= mx) tr.len = mx + 1;
    tr.c[A] -= 1;
    tr.c[B] -= 1;
    return poly_div_cyc6(tr, out);
}

static int is_trapezoidal_strict(const int64_t *seq, int n, int *plen_out) {
    int i, j, mid;
    if (n <= 0) return 0;
    for (i = 0; i < n; i++) {
        if (seq[i] <= 0 || seq[i] != seq[n - 1 - i]) return 0;
    }
    mid = (n - 1) / 2;
    i = 0;
    while (i < mid && seq[i] < seq[i + 1]) i++;
    for (j = i; j < n - 1 - i; j++) {
        if (seq[j] != seq[j + 1]) return 0;
    }
    *plen_out = n - 2 * i;
    return 1;
}

static int is_log_concave(const int64_t *seq, int n) {
    int i;
    for (i = 1; i < n - 1; i++) {
        i128 lhs = (i128)seq[i] * (i128)seq[i];
        i128 rhs = (i128)seq[i - 1] * (i128)seq[i + 1];
        if (lhs < rhs) return 0;
    }
    return 1;
}

static int64_t binom_int(int n, int k) {
    int64_t res = 1;
    int i;
    if (k < 0 || k > n) return 0;
    if (k > n - k) k = n - k;
    for (i = 1; i <= k; i++) {
        res = (res * (n - k + i)) / i;
    }
    return res;
}

static Poly Q3_four_term(int a, int b, int c, int d, int neg_mode) {
    int m = c + d;
    Poly B = poly_mul(poly_mul(poly_qint(a), poly_qint(b)), poly_qint(m + 1));
    Poly res;
    if (a > 1 && b > 1) {
        Poly sub_term = poly_shift(poly_mul(poly_mul(poly_qint(a - 1), poly_qint(b - 1)), poly_qint(m - 1)), 2);
        if (neg_mode == 3) {
            B = poly_add(B, sub_term);
        } else {
            B = poly_sub(B, sub_term);
        }
    }
    res = B;
    if (a > 1 && d > 1) {
        res = poly_add(res, poly_shift(poly_mul(poly_mul(poly_qint(a - 1), poly_qint(d - 1)), poly_qint(b + c - 1)), 2));
    }
    if (b > 1 && c > 1) {
        res = poly_add(res, poly_shift(poly_mul(poly_mul(poly_qint(b - 1), poly_qint(c - 1)), poly_qint(a + d - 1)), 2));
    }
    if (a > 1 && b > 1 && c > 1 && d > 1) {
        Poly t4 = poly_mul(poly_mul(poly_qint(a - 1), poly_qint(b - 1)), poly_mul(poly_qint(c - 1), poly_qint(d - 1)));
        res = poly_add(res, poly_shift(t4, 3));
    }
    return poly_trim(res);
}

static Poly det3_poly(Poly A[3][3]) {
    Poly t0 = poly_mul(A[0][0], poly_sub(poly_mul(A[1][1], A[2][2]), poly_mul(A[1][2], A[2][1])));
    Poly t1 = poly_mul(A[0][1], poly_sub(poly_mul(A[1][0], A[2][2]), poly_mul(A[1][2], A[2][0])));
    Poly t2 = poly_mul(A[0][2], poly_sub(poly_mul(A[1][0], A[2][1]), poly_mul(A[1][1], A[2][0])));
    return poly_add(poly_sub(t0, t1), t2);
}

static void pretzel3_alex(int p1, int p2, int p3, int q1, int q2, int q3, const int A[2][2], int64_t out[5]) {
    int64_t V[4][4];
    Poly M[4][4];
    Poly res = poly_zero();
    int i, j, c, r, k, col_idx;

    memset(V, 0, sizeof(V));
    V[0][0] = (p1 + p2) / 2;
    V[0][1] = -(p2 + 1) / 2;
    V[1][0] = -(p2 - 1) / 2;
    V[1][1] = (p2 + p3) / 2;
    V[2][0] = A[0][0];
    V[2][1] = A[0][1];
    V[3][0] = A[1][0];
    V[3][1] = A[1][1];
    V[2][2] = -(q1 + q2) / 2;
    V[2][3] = (q2 - 1) / 2;
    V[3][2] = (q2 + 1) / 2;
    V[3][3] = -(q2 + q3) / 2;

    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            M[i][j] = poly_zero();
            M[i][j].len = 2;
            M[i][j].c[0] = V[j][i];
            M[i][j].c[1] = V[i][j];
            M[i][j] = poly_trim(M[i][j]);
        }
    }

    for (c = 0; c < 4; c++) {
        Poly sub[3][3];
        Poly term;
        for (r = 1; r < 4; r++) {
            col_idx = 0;
            for (k = 0; k < 4; k++) {
                if (k == c) continue;
                sub[r - 1][col_idx++] = M[r][k];
            }
        }
        term = poly_mul(M[0][c], det3_poly(sub));
        if (c % 2 == 0) res = poly_add(res, term);
        else res = poly_sub(res, term);
    }

    {
        int has_pos = 0, has_neg = 0;
        for (i = 0; i < 5; i++) {
            int64_t v = (i < res.len) ? res.c[i] : 0;
            if (v > 0) has_pos = 1;
            if (v < 0) has_neg = 1;
        }
        if (has_pos && has_neg) {
            fprintf(stderr, "FAIL_MIXED_SIGN_DET4X4\n");
            exit(1);
        }
        for (i = 0; i < 5; i++) {
            int64_t v = (i < res.len) ? res.c[i] : 0;
            out[i] = has_neg ? -v : v;
        }
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t digest = FNV_OFFSET;
    Poly P[27];
    Poly base111;
    int n, ell, k, m;
    int thm1_burau_ok = 0, thm1_binom_ok = 0, thm1_trap_ok = 0;
    int thm1_strict_ok = 0, thm1_lc_ok = 0, thm1_diag_ok = 0;
    int thm2_swaps_ok = 0, thm2_swaps_lc_ok = 0, thm2_B_ok = 0;
    int thm3_links = 0, thm3_formula_ok = 0, thm3_ge4_good = 0;
    int thm3_bad_indiv = 0, thm3_good_indiv = 0;
    int l10a140_good = 0, l10a140_bad = 0;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: %s [--negative 1|2|3|4]\n", argv[0]);
        return 2;
    }

    /* Section 1: Theorem 1 */
    base111 = poly_qint(3);
    P[0] = poly_const(1);
    P[1] = poly_qint(3);
    for (n = 2; n < 27; n++) {
        Poly t1 = poly_mul(base111, P[n - 1]);
        Poly t2 = poly_shift(P[n - 2], 2);
        if (neg_mode == 1 && n == 2) P[n] = poly_add(t1, t2);
        else P[n] = poly_sub(t1, t2);
    }

    for (ell = 2; ell < 17; ell++) {
        int a1[20], b1[20], a2[20], b2[20];
        Poly dL, dLp, df, expected;
        int idx;
        for (idx = 0; idx < ell; idx++) { a1[idx] = 1; b1[idx] = 1; }
        a2[0] = 2; b2[0] = 2;
        for (idx = 1; idx < ell - 1; idx++) { a2[idx] = 1; b2[idx] = 1; }
        if (!braid_alex_poly(a1, b1, ell, &dL)) return 1;
        if (!braid_alex_poly(a2, b2, ell - 1, &dLp)) return 1;
        df = poly_sub(dL, dLp);
        expected = poly_shift(P[ell - 2], 1);
        if (!poly_eq(df, expected)) {
            fprintf(stderr, "FAIL_THM1_BURAU_MATCH at ell=%d\n", ell);
            return 1;
        }
        thm1_burau_ok++;
    }

    for (n = 0; n < 25; n++) {
        for (k = 0; k <= 2 * n; k++) {
            int64_t s = 0;
            for (m = 0; m <= n; m++) {
                if ((k - m) % 2 == 0) {
                    int j = (k - m) / 2;
                    if (j >= 0 && j <= n - m) {
                        s += binom_int(m + j, m) * binom_int(n - j, m);
                    }
                }
            }
            if (s != P[n].c[k]) {
                fprintf(stderr, "FAIL_THM1_BINOM at n=%d\n", n);
                return 1;
            }
        }
        thm1_binom_ok++;
    }

    for (n = 0; n < 27; n++) {
        int plen = 0;
        if (!is_trapezoidal_strict(P[n].c, P[n].len, &plen)) {
            fprintf(stderr, "FAIL_THM1_TRAP at n=%d\n", n);
            return 1;
        }
        thm1_trap_ok++;
        if (neg_mode == 2 && n == 2 && plen != 1) {
            fprintf(stderr, "NEG2_DETECTED: P_2 has plateau length %d != 1\n", plen);
            return 1;
        }
        if (n >= 3) {
            if (plen != 1) {
                fprintf(stderr, "FAIL_THM1_STRICT at n=%d\n", n);
                return 1;
            }
            thm1_strict_ok++;
        }
        if (!is_log_concave(P[n].c, P[n].len)) {
            fprintf(stderr, "FAIL_THM1_LC at n=%d\n", n);
            return 1;
        }
        thm1_lc_ok++;
        if (n >= 2) {
            int64_t sn_n = P[n].c[n] - P[n].c[n - 1];
            int64_t sn1_nm2 = P[n - 1].c[n - 2] - ((n >= 3) ? P[n - 1].c[n - 3] : 0);
            int64_t sn2_nm2 = P[n - 2].c[n - 2] - ((n >= 3) ? P[n - 2].c[n - 3] : 0);
            if (sn_n != sn1_nm2 - sn2_nm2) {
                fprintf(stderr, "FAIL_THM1_DIAG at n=%d\n", n);
                return 1;
            }
            thm1_diag_ok++;
        }
        digest = fnv_mix(digest, P[n].c[n]);
    }

    /* Section 2: Theorem 2 */
    {
        int a0, b0, a1, b1, a2, b2, i;
        for (a0 = 1; a0 <= 3; a0++) {
            for (b0 = 1; b0 <= 3; b0++) {
                for (a1 = 1; a1 <= 3; a1++) {
                    for (b1 = 1; b1 <= 2; b1++) {
                        for (a2 = 1; a2 <= 2; a2++) {
                            for (b2 = 1; b2 <= 2; b2++) {
                                int A_arr[3] = {a0, a1, a2};
                                int B_arr[3] = {b0, b1, b2};
                                Poly dL;
                                if (!braid_alex_poly(A_arr, B_arr, 3, &dL)) return 1;
                                for (i = 0; i < 3; i++) {
                                    int ip = (i + 1) % 3;
                                    int im = (i + 2) % 3;
                                    int na1[2] = {A_arr[i] + A_arr[ip], A_arr[im]};
                                    int nb1[2] = {B_arr[i] + B_arr[ip], B_arr[im]};
                                    int na2[2] = {A_arr[i] + A_arr[ip], A_arr[im]};
                                    int nb2[2] = {B_arr[ip], B_arr[im] + B_arr[i]};
                                    Poly dLp1, df1, q3_1, pred1;
                                    Poly dLp2, df2, q3_2, pred2;
                                    int plen = 0;

                                    if (!braid_alex_poly(na1, nb1, 2, &dLp1)) return 1;
                                    df1 = poly_sub(dL, dLp1);
                                    q3_1 = Q3_four_term(A_arr[i], B_arr[ip], A_arr[im], B_arr[im], neg_mode);
                                    pred1 = poly_shift(poly_mul(poly_mul(poly_qint(B_arr[i]), poly_qint(A_arr[ip])), q3_1), 1);
                                    if (!poly_eq(df1, pred1)) {
                                        fprintf(stderr, "FAIL_THM2_TYPE1_MATCH\n");
                                        return 1;
                                    }
                                    if (!is_trapezoidal_strict(df1.c + 1, df1.len - 1, &plen)) {
                                        fprintf(stderr, "FAIL_THM2_TYPE1_TRAP\n");
                                        return 1;
                                    }
                                    if (!is_log_concave(df1.c + 1, df1.len - 1)) {
                                        fprintf(stderr, "FAIL_THM2_TYPE1_LC\n");
                                        return 1;
                                    }
                                    thm2_swaps_ok++;
                                    thm2_swaps_lc_ok++;
                                    digest = fnv_mix(digest, df1.c[df1.len / 2]);

                                    if (!braid_alex_poly(na2, nb2, 2, &dLp2)) return 1;
                                    df2 = poly_sub(dL, dLp2);
                                    q3_2 = Q3_four_term(B_arr[im], A_arr[ip], B_arr[ip], A_arr[im], neg_mode);
                                    pred2 = poly_shift(poly_mul(poly_mul(poly_qint(A_arr[i]), poly_qint(B_arr[i])), q3_2), 1);
                                    if (!poly_eq(df2, pred2)) {
                                        fprintf(stderr, "FAIL_THM2_TYPE2_MATCH\n");
                                        return 1;
                                    }
                                    if (!is_trapezoidal_strict(df2.c + 1, df2.len - 1, &plen)) {
                                        fprintf(stderr, "FAIL_THM2_TYPE2_TRAP\n");
                                        return 1;
                                    }
                                    if (!is_log_concave(df2.c + 1, df2.len - 1)) {
                                        fprintf(stderr, "FAIL_THM2_TYPE2_LC\n");
                                        return 1;
                                    }
                                    thm2_swaps_ok++;
                                    thm2_swaps_lc_ok++;
                                    digest = fnv_mix(digest, df2.c[df2.len / 2]);
                                }
                            }
                        }
                    }
                }
            }
        }
    }

    {
        int a, b;
        for (a = 1; a <= 12; a++) {
            for (b = a; b <= 12; b++) {
                for (m = 2; m <= 12; m++) {
                    Poly B = poly_mul(poly_mul(poly_qint(a), poly_qint(b)), poly_qint(m + 1));
                    int D = a + b + m - 2;
                    int half = D / 2;
                    int i_B = b - 1;
                    if (a > 1 && b > 1) {
                        B = poly_sub(B, poly_shift(poly_mul(poly_mul(poly_qint(a - 1), poly_qint(b - 1)), poly_qint(m - 1)), 2));
                    }
                    if (m + a - 1 < i_B) i_B = m + a - 1;
                    if (half < i_B) i_B = half;
                    if (B.len != D + 1) {
                        fprintf(stderr, "FAIL_THM2_B_DEG\n");
                        return 1;
                    }
                    for (k = 1; k <= half; k++) {
                        int64_t sl = B.c[k] - B.c[k - 1];
                        if (k <= i_B) {
                            if (sl <= 0) { fprintf(stderr, "FAIL_THM2_B_POS\n"); return 1; }
                        } else {
                            if (sl != 0) { fprintf(stderr, "FAIL_THM2_B_ZERO\n"); return 1; }
                        }
                    }
                    thm2_B_ok++;
                    digest = fnv_mix(digest, B.c[half]);
                }
            }
        }
    }

    /* Section 3: Theorem 3 */
    {
        const int A3[2][2] = {{1, -1}, {0, 1}};
        const int swap_As[6][2][2] = {
            {{0, -1}, {0, 1}},
            {{0, 0}, {0, 1}},
            {{0, 0}, {1, 0}},
            {{1, 0}, {0, 0}},
            {{1, -1}, {0, 0}},
            {{1, -1}, {-1, 1}}
        };
        const int odds[4] = {1, 3, 5, 7};
        int ip1, ip2, ip3, iq1, iq2, iq3, s_idx, j;
        for (ip1 = 0; ip1 < 4; ip1++)
        for (ip2 = 0; ip2 < 4; ip2++)
        for (ip3 = 0; ip3 < 4; ip3++)
        for (iq1 = 0; iq1 < 4; iq1++)
        for (iq2 = 0; iq2 < 4; iq2++)
        for (iq3 = 0; iq3 < 4; iq3++) {
            int p1 = odds[ip1], p2 = odds[ip2], p3 = odds[ip3];
            int q1 = odds[iq1], q2 = odds[iq2], q3 = odds[iq3];
            int64_t dL[5], dLp[5], df[5];
            int64_t Ns[6];
            int good_here = 0;
            pretzel3_alex(p1, p2, p3, q1, q2, q3, A3, dL);
            Ns[0] = (int64_t)p3 * (q2 + q3) + (int64_t)p2 * (q2 - q3);
            Ns[1] = (int64_t)p3 * (q2 + q3) + (int64_t)p1 * (q3 - q2);
            Ns[2] = (int64_t)p1 * (q1 + q3) + (int64_t)p3 * (q3 - q1);
            Ns[3] = (int64_t)p1 * (q1 + q3) + (int64_t)p2 * (q1 - q3);
            Ns[4] = (int64_t)p2 * (q1 + q2) + (int64_t)p1 * (q1 - q2);
            Ns[5] = (int64_t)p2 * (q1 + q2) + (int64_t)p3 * (q2 - q1);
            for (s_idx = 0; s_idx < 6; s_idx++) {
                int64_t Nv = Ns[s_idx];
                int64_t exp_d1 = (Nv + 2) / 4;
                int64_t exp_d2 = Nv / 2;
                int is_good;
                pretzel3_alex(p1, p2, p3, q1, q2, q3, swap_As[s_idx], dLp);
                for (j = 0; j < 5; j++) df[j] = dL[j] - dLp[j];
                if (df[0] != 0 || df[4] != 0 || df[1] != exp_d1 || df[3] != exp_d1 || df[2] != exp_d2) {
                    fprintf(stderr, "FAIL_THM3_FORMULA\n");
                    return 1;
                }
                thm3_formula_ok++;
                is_good = (df[1] > 0 && df[2] >= df[1]);
                if (is_good) {
                    good_here++;
                    thm3_good_indiv++;
                } else {
                    thm3_bad_indiv++;
                }
                if (p1 == 1 && p2 == 1 && p3 == 3 && q1 == 3 && q2 == 1 && q3 == 1) {
                    if (is_good) l10a140_good++;
                    else {
                        l10a140_bad++;
                        if (neg_mode == 4) {
                            fprintf(stderr, "NEG4_DETECTED: L10a140 bad swap\n");
                            return 1;
                        }
                    }
                }
            }
            if (good_here < 4) {
                fprintf(stderr, "FAIL_THM3_LT3_GOOD\n");
                return 1;
            }
            thm3_ge4_good++;
            thm3_links++;
            digest = fnv_mix(digest, dL[2]);
        }
    }

    if (l10a140_good != 4 || l10a140_bad != 2) {
        fprintf(stderr, "FAIL_L10A140_COUNTS\n");
        return 1;
    }

    printf("SWAP_TRAPEZOIDAL_PASS\n");
    printf("THM1_BURAU_MATCH=%d/15\n", thm1_burau_ok);
    printf("THM1_BINOM_CLOSED_FORM=%d/25\n", thm1_binom_ok);
    printf("THM1_TRAPEZOIDAL=%d/27\n", thm1_trap_ok);
    printf("THM1_STRICT_UNIMODAL_GE5=%d/24\n", thm1_strict_ok);
    printf("THM1_LOG_CONCAVE=%d/27\n", thm1_lc_ok);
    printf("THM1_DIAG_LAW=%d/25\n", thm1_diag_ok);
    printf("THM1_P26_PEAK=%lld\n", (long long)P[26].c[26]);
    printf("THM2_BRAID3_ALL6_SWAPS=%d/1296\n", thm2_swaps_ok);
    printf("THM2_BRAID3_LOG_CONCAVE=%d/1296\n", thm2_swaps_lc_ok);
    printf("THM2_B_SLOPE_PREFIX=%d/858\n", thm2_B_ok);
    printf("THM3_PRETZEL3_LINKS=%d/4096\n", thm3_links);
    printf("THM3_PRETZEL3_FORMULA=%d/24576\n", thm3_formula_ok);
    printf("THM3_PRETZEL3_GE4_GOOD=%d/4096\n", thm3_ge4_good);
    printf("THM3_PRETZEL3_INDIV_GOOD=%d\n", thm3_good_indiv);
    printf("THM3_PRETZEL3_INDIV_BAD=%d\n", thm3_bad_indiv);
    printf("THM3_EX317_L10A140_GOOD_BAD=%d/%d\n", l10a140_good, l10a140_bad);
    printf("TRACE_DIGEST_64=%016llx\n", (unsigned long long)digest);
    return 0;
}
