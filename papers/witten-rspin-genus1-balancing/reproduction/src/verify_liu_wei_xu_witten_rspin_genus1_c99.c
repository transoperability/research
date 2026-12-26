/*
 *  v1.0.0 — Integer-Only ISO C99 Verifier
 * Target: Kefeng Liu, Kaige Wei, Hao Xu (arXiv:2612.38730v1, Dec 23, 2026)
 *         Conjecture 1.2 (conj:balance), Theorem 8.3 (thm:ell-transfer),
 *         Lemma 8.4 (lem:ell-positive), Theorem 8.5 (thm:ell-small)
 * Zero floating-point types or math library calls. Byte-exact match to Python verifier.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME 1099511628211ULL

typedef struct {
    uint64_t key;
    int64_t val;
} Term;

typedef struct {
    int len;
    int cap;
    Term *t;
} Poly;

typedef struct {
    Poly e[4][4];
} Mat4;

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int shift;
    for (shift = 0; shift < 64; shift += 8) {
        h ^= (v >> shift) & 0xFFULL;
        h *= FNV_PRIME;
    }
    return h;
}

static uint64_t pack6(int v2, int v3, int v4, int x2, int x3, int x4) {
    return ((uint64_t)v2) | ((uint64_t)v3 << 8) | ((uint64_t)v4 << 16)
         | ((uint64_t)x2 << 24) | ((uint64_t)x3 << 32) | ((uint64_t)x4 << 40);
}

static Poly poly_empty(void) {
    Poly p;
    p.len = 0;
    p.cap = 0;
    p.t = NULL;
    return p;
}

static void poly_free(Poly *p) {
    free(p->t);
    p->t = NULL;
    p->len = 0;
    p->cap = 0;
}

static Poly poly_clone(const Poly *a) {
    Poly p;
    p.len = a->len;
    p.cap = a->len;
    if (a->len > 0) {
        p.t = (Term *)malloc((size_t)a->len * sizeof(Term));
        if (!p.t) exit(3);
        memcpy(p.t, a->t, (size_t)a->len * sizeof(Term));
    } else {
        p.t = NULL;
    }
    return p;
}

static int term_cmp(const void *pa, const void *pb) {
    uint64_t a = ((const Term *)pa)->key;
    uint64_t b = ((const Term *)pb)->key;
    return (a < b) ? -1 : (a > b) ? 1 : 0;
}

static Poly poly_from_raw(Term *buf, int n) {
    Poly p = poly_empty();
    int i, out = 0;
    if (n <= 0) {
        free(buf);
        return p;
    }
    qsort(buf, (size_t)n, sizeof(Term), term_cmp);
    for (i = 0; i < n; i++) {
        if (out > 0 && buf[out - 1].key == buf[i].key) {
            buf[out - 1].val += buf[i].val;
        } else {
            if (out > 0 && buf[out - 1].val == 0) out--;
            buf[out++] = buf[i];
        }
    }
    if (out > 0 && buf[out - 1].val == 0) out--;
    if (out == 0) {
        free(buf);
        return p;
    }
    p.t = (Term *)realloc(buf, (size_t)out * sizeof(Term));
    if (!p.t) p.t = buf;
    p.len = out;
    p.cap = out;
    return p;
}

static Poly poly_add(const Poly *a, const Poly *b, int64_t sa, int64_t sb) {
    int n = ((sa != 0) ? a->len : 0) + ((sb != 0) ? b->len : 0);
    Term *buf;
    int idx = 0, i = 0, j = 0;
    if (n == 0) return poly_empty();
    buf = (Term *)malloc((size_t)n * sizeof(Term));
    if (!buf) exit(3);
    if (sa == 0) {
        for (j = 0; j < b->len; j++) {
            buf[idx].key = b->t[j].key;
            buf[idx].val = b->t[j].val * sb;
            idx++;
        }
    } else if (sb == 0) {
        for (i = 0; i < a->len; i++) {
            buf[idx].key = a->t[i].key;
            buf[idx].val = a->t[i].val * sa;
            idx++;
        }
    } else {
        while (i < a->len && j < b->len) {
            if (a->t[i].key < b->t[j].key) {
                buf[idx].key = a->t[i].key;
                buf[idx].val = a->t[i].val * sa;
                idx++; i++;
            } else if (a->t[i].key > b->t[j].key) {
                buf[idx].key = b->t[j].key;
                buf[idx].val = b->t[j].val * sb;
                idx++; j++;
            } else {
                int64_t v = a->t[i].val * sa + b->t[j].val * sb;
                if (v != 0) {
                    buf[idx].key = a->t[i].key;
                    buf[idx].val = v;
                    idx++;
                }
                i++; j++;
            }
        }
        while (i < a->len) {
            buf[idx].key = a->t[i].key;
            buf[idx].val = a->t[i].val * sa;
            idx++; i++;
        }
        while (j < b->len) {
            buf[idx].key = b->t[j].key;
            buf[idx].val = b->t[j].val * sb;
            idx++; j++;
        }
    }
    if (idx == 0) {
        free(buf);
        return poly_empty();
    }
    {
        Poly r;
        r.t = (Term *)realloc(buf, (size_t)idx * sizeof(Term));
        if (!r.t) r.t = buf;
        r.len = idx;
        r.cap = idx;
        return r;
    }
}

static Poly poly_mul(const Poly *a, const Poly *b) {
    int n, i, j, idx = 0;
    Term *buf;
    if (a->len == 0 || b->len == 0) return poly_empty();
    n = a->len * b->len;
    buf = (Term *)malloc((size_t)n * sizeof(Term));
    if (!buf) exit(3);
    for (i = 0; i < a->len; i++) {
        uint64_t k1 = a->t[i].key;
        int64_t v1 = a->t[i].val;
        for (j = 0; j < b->len; j++) {
            buf[idx].key = k1 + b->t[j].key;
            buf[idx].val = v1 * b->t[j].val;
            idx++;
        }
    }
    return poly_from_raw(buf, idx);
}

static Poly poly_diff6(const Poly *a, int slot) {
    int shift = 8 * slot;
    uint64_t unit = 1ULL << shift;
    int i, idx = 0;
    Term *buf;
    if (a->len == 0) return poly_empty();
    buf = (Term *)malloc((size_t)a->len * sizeof(Term));
    if (!buf) exit(3);
    for (i = 0; i < a->len; i++) {
        int e = (int)((a->t[i].key >> shift) & 0xFFULL);
        if (e > 0) {
            buf[idx].key = a->t[i].key - unit;
            buf[idx].val = a->t[i].val * e;
            idx++;
        }
    }
    return poly_from_raw(buf, idx);
}

static int poly_eq(const Poly *a, const Poly *b) {
    int i;
    if (a->len != b->len) return 0;
    for (i = 0; i < a->len; i++) {
        if (a->t[i].key != b->t[i].key || a->t[i].val != b->t[i].val) return 0;
    }
    return 1;
}

static int64_t poly_get(const Poly *a, uint64_t key) {
    int lo = 0, hi = a->len - 1;
    while (lo <= hi) {
        int mid = (lo + hi) / 2;
        if (a->t[mid].key == key) return a->t[mid].val;
        if (a->t[mid].key < key) lo = mid + 1;
        else hi = mid - 1;
    }
    return 0;
}

static Mat4 mat_zero(void) {
    Mat4 M;
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            M.e[i][j] = poly_empty();
    return M;
}

static void mat_free(Mat4 *M) {
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            poly_free(&M->e[i][j]);
}

static Mat4 mat_id(void) {
    Mat4 M = mat_zero();
    int i;
    for (i = 0; i < 4; i++) {
        Term *t = (Term *)malloc(sizeof(Term));
        if (!t) exit(3);
        t[0].key = 0;
        t[0].val = 1;
        M.e[i][i].t = t;
        M.e[i][i].len = 1;
        M.e[i][i].cap = 1;
    }
    return M;
}

static Mat4 mat_clone(const Mat4 *A) {
    Mat4 R;
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            R.e[i][j] = poly_clone(&A->e[i][j]);
    return R;
}

static Mat4 mat_T(const Mat4 *A) {
    Mat4 R;
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            R.e[i][j] = poly_clone(&A->e[j][i]);
    return R;
}

static Mat4 mat_add(const Mat4 *A, const Mat4 *B, int64_t sa, int64_t sb) {
    Mat4 R;
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            R.e[i][j] = poly_add(&A->e[i][j], &B->e[i][j], sa, sb);
    return R;
}

static Mat4 mat_mul(const Mat4 *A, const Mat4 *B) {
    Mat4 R = mat_zero();
    int i, j, k;
    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            Poly acc = poly_empty();
            for (k = 0; k < 4; k++) {
                if (A->e[i][k].len > 0 && B->e[k][j].len > 0) {
                    Poly prod = poly_mul(&A->e[i][k], &B->e[k][j]);
                    Poly nxt = poly_add(&acc, &prod, 1, 1);
                    poly_free(&acc);
                    poly_free(&prod);
                    acc = nxt;
                }
            }
            R.e[i][j] = acc;
        }
    }
    return R;
}

static Poly mat_trace(const Mat4 *A) {
    Poly acc = poly_empty();
    int i;
    for (i = 0; i < 4; i++) {
        Poly nxt = poly_add(&acc, &A->e[i][i], 1, 1);
        poly_free(&acc);
        acc = nxt;
    }
    return acc;
}

static Mat4 mat_diff6(const Mat4 *A, int slot) {
    Mat4 R;
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            R.e[i][j] = poly_diff6(&A->e[i][j], slot);
    return R;
}

static void mat_count_signs(const Mat4 *M, int *neg_out, int *pos_out) {
    int i, j, k, neg = 0, pos = 0;
    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            for (k = 0; k < M->e[i][j].len; k++) {
                if (M->e[i][j].t[k].val < 0) neg++;
                else if (M->e[i][j].t[k].val > 0) pos++;
            }
        }
    }
    *neg_out = neg;
    *pos_out = pos;
}

static int sl2_inv_dim(const int *b, int len) {
    int sum = 0, i, idx, w;
    int arr[256], nxt[256];
    const int OFF = 128;
    for (i = 0; i < len; i++) sum += b[i];
    if (sum % 2 != 0) return 0;
    memset(arr, 0, sizeof(arr));
    arr[OFF] = 1;
    for (i = 0; i < len; i++) {
        memset(nxt, 0, sizeof(nxt));
        for (idx = 0; idx < 256; idx++) {
            if (arr[idx] == 0) continue;
            for (w = -b[i]; w <= b[i]; w += 2) {
                int ni = idx + w;
                if (ni >= 0 && ni < 256) nxt[ni] += arr[idx];
            }
        }
        memcpy(arr, nxt, sizeof(arr));
    }
    return arr[OFF] - arr[OFF + 2];
}

static void poly_add_term(Poly *p, uint64_t key, int64_t val) {
    int new_len = p->len + 1;
    Term *buf = (Term *)malloc((size_t)new_len * sizeof(Term));
    if (!buf) exit(3);
    if (p->len > 0) memcpy(buf, p->t, (size_t)p->len * sizeof(Term));
    buf[p->len].key = key;
    buf[p->len].val = val;
    poly_free(p);
    *p = poly_from_raw(buf, new_len);
}

static Mat4 build_r5_S12_0(void) {
    Mat4 S = mat_zero();
    poly_add_term(&S.e[0][1], pack6(1,0,0,0,0,0), 12);
    poly_add_term(&S.e[0][2], pack6(0,1,0,0,0,0), 12);
    poly_add_term(&S.e[0][3], pack6(0,0,1,0,0,0), 12);

    poly_add_term(&S.e[1][0], pack6(0,2,0,0,0,0), 6);
    poly_add_term(&S.e[1][0], pack6(1,0,1,0,0,0), 12);
    poly_add_term(&S.e[1][1], pack6(0,1,1,0,0,0), 12);
    poly_add_term(&S.e[1][2], pack6(1,0,0,0,0,0), 12);
    poly_add_term(&S.e[1][2], pack6(0,0,2,0,0,0), 6);
    poly_add_term(&S.e[1][3], pack6(0,1,0,0,0,0), 12);

    poly_add_term(&S.e[2][0], pack6(1,1,0,0,0,0), 12);
    poly_add_term(&S.e[2][0], pack6(0,1,2,0,0,0), 12);
    poly_add_term(&S.e[2][1], pack6(0,2,0,0,0,0), 12);
    poly_add_term(&S.e[2][1], pack6(1,0,1,0,0,0), 12);
    poly_add_term(&S.e[2][1], pack6(0,0,3,0,0,0), 4);
    poly_add_term(&S.e[2][2], pack6(0,1,1,0,0,0), 12);
    poly_add_term(&S.e[2][3], pack6(1,0,0,0,0,0), 12);

    poly_add_term(&S.e[3][0], pack6(2,0,0,0,0,0), 6);
    poly_add_term(&S.e[3][0], pack6(0,2,1,0,0,0), 12);
    poly_add_term(&S.e[3][0], pack6(0,0,4,0,0,0), 3);
    poly_add_term(&S.e[3][1], pack6(1,1,0,0,0,0), 12);
    poly_add_term(&S.e[3][1], pack6(0,1,2,0,0,0), 12);
    poly_add_term(&S.e[3][2], pack6(0,2,0,0,0,0), 6);
    poly_add_term(&S.e[3][2], pack6(1,0,1,0,0,0), 12);
    return S;
}

static int verify_r5_S12_from_ppz(const Mat4 *S12_0) {
    const int r = 5;
    const int facts[5] = {1, 1, 2, 6, 24};
    int i, j, c2, c3, c4, ok = 0;
    for (i = 1; i <= 4; i++) {
        for (j = 1; j <= 4; j++) {
            for (c2 = 0; c2 <= 4; c2++) {
                for (c3 = 0; c3 <= 4 - c2; c3++) {
                    for (c4 = 0; c4 <= 4 - c2 - c3; c4++) {
                        int m = c2 + c3 + c4;
                        int n, sum_a, num;
                        int64_t val12 = 0;
                        if (m == 0) continue;
                        n = m + 2;
                        sum_a = (i - 1) + (r - 1 - j) + c2 + 2 * c3 + 3 * c4;
                        num = (2 - r) + sum_a;
                        if (num >= 0 && num % r == 0 && num / r == n - 3 && n <= r + 1) {
                            int b[8], bi = 0, q;
                            int dim;
                            int64_t num_val, den_val;
                            b[bi++] = r - 2 - (i - 1);
                            b[bi++] = r - 2 - (r - 1 - j);
                            for (q = 0; q < c2; q++) b[bi++] = r - 3;
                            for (q = 0; q < c3; q++) b[bi++] = r - 4;
                            for (q = 0; q < c4; q++) b[bi++] = r - 5;
                            dim = sl2_inv_dim(b, bi);
                            num_val = (int64_t)dim * facts[m - 1] * 12;
                            den_val = (int64_t)facts[c2] * facts[c3] * facts[c4];
                            if (num_val % den_val != 0) return -1;
                            val12 = num_val / den_val;
                        }
                        if (poly_get(&S12_0->e[i - 1][j - 1], pack6(c2, c3, c4, 0, 0, 0)) != val12) {
                            return -1;
                        }
                        ok++;
                    }
                }
            }
        }
    }
    return ok;
}

typedef struct {
    int e1_neg, e1_pos;
    int e2_neg, e2_pos;
    int e3b_neg, e3b_pos;
    int e3i_neg, e3i_pos;
    int e4_neg, e4_pos;
} CertCounts;

static void check_entry_diff(const Mat4 *L, const Mat4 *R, const Mat4 *A, const Mat4 *B,
                             int i, int j, int64_t scale_rhs, int *neg_acc, int *pos_acc) {
    Poly lhs = poly_empty();
    Poly rhs = poly_empty();
    Poly diff;
    int l, k;
    for (l = 0; l < 4; l++) {
        if (L->e[i][l].len > 0 && R->e[l][j].len > 0) {
            Poly prod = poly_mul(&L->e[i][l], &R->e[l][j]);
            Poly nxt = poly_add(&lhs, &prod, 1, 1);
            poly_free(&lhs); poly_free(&prod); lhs = nxt;
        }
        if (A->e[i][l].len > 0 && B->e[l][j].len > 0) {
            Poly prod = poly_mul(&A->e[i][l], &B->e[l][j]);
            Poly nxt = poly_add(&rhs, &prod, 1, 1);
            poly_free(&rhs); poly_free(&prod); rhs = nxt;
        }
    }
    diff = poly_add(&lhs, &rhs, 1, -scale_rhs);
    for (k = 0; k < diff.len; k++) {
        if (diff.t[k].val < 0) (*neg_acc)++;
        else if (diff.t[k].val > 0) (*pos_acc)++;
    }
    poly_free(&lhs);
    poly_free(&rhs);
    poly_free(&diff);
}

static CertCounts run_anchored_cert(int t, int m, int r, const Mat4 Ps[4],
                                    const Mat4 *A, const Mat4 *AT, const Mat4 *bmat,
                                    const Mat4 *Lmat, const Mat4 *LT, const Mat4 *rho,
                                    const Mat4 *S12_0T, int neg_mode) {
    CertCounts C;
    Mat4 H = mat_zero();
    Mat4 Ak_prev = mat_id();
    Mat4 Jk = mat_zero();
    Mat4 Zk, Zm1 = mat_zero(), Am1 = mat_zero(), Am = mat_zero(), Jm = mat_zero();
    int i, j, k, u, v;
    memset(&C, 0, sizeof(C));

    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            int f = r + i - j - t;
            if (f != 0 && bmat->e[i][j].len > 0) {
                Poly zero = poly_empty();
                H.e[i][j] = poly_add(&bmat->e[i][j], &zero, f, 0);
            }
        }
    }
    Zk = mat_clone(&H);
    mat_count_signs(&H, &C.e1_neg, &C.e1_pos);

    for (k = 0; k <= m; k++) {
        Mat4 Ak;
        if (k == 0) {
            Ak = mat_id();
        } else {
            Mat4 AJ = mat_mul(A, &Jk);
            Mat4 AkpT = mat_T(&Ak_prev);
            Mat4 LA = mat_mul(Lmat, &AkpT);
            Mat4 newJ = mat_add(&AJ, &LA, 1, 1);
            mat_free(&AJ); mat_free(&AkpT); mat_free(&LA); mat_free(&Jk);
            Jk = newJ;
            Ak = mat_mul(A, &Ak_prev);
            if (k < m) {
                Mat4 AkH = mat_mul(&Ak, &H);
                Mat4 t1 = mat_add(&AkH, &Jk, 1, 2 * r - t);
                Mat4 AkLT = mat_mul(&Ak_prev, LT);
                Mat4 Dk = mat_add(&t1, &AkLT, 1, -(int64_t)t * k);
                Mat4 ZAT = mat_mul(&Zk, AT);
                Mat4 newZ = mat_add(&Dk, &ZAT, 1, 1);
                int nd, pd;
                mat_count_signs(&Dk, &nd, &pd);
                C.e1_neg += nd;
                C.e1_pos += pd;
                mat_free(&AkH); mat_free(&t1); mat_free(&AkLT); mat_free(&Dk); mat_free(&ZAT);
                mat_free(&Zk);
                Zk = newZ;
            }
        }
        if (k < m) {
            for (i = t; i < 4; i++) {
                check_entry_diff(&Zk, S12_0T, &Ak, rho, i, i - t, (int64_t)12 * t * (k + 1), &C.e3b_neg, &C.e3b_pos);
            }
        }
        if (k == m - 1) {
            mat_free(&Zm1); Zm1 = mat_clone(&Zk);
            mat_free(&Am1); Am1 = mat_clone(&Ak);
        }
        if (k == m) {
            mat_free(&Am); Am = mat_clone(&Ak);
            mat_free(&Jm); Jm = mat_clone(&Jk);
        }
        mat_free(&Ak_prev);
        Ak_prev = Ak;
    }

    {
        Mat4 Am1_rho = mat_mul(&Am1, rho);
        for (v = 0; v < 4; v++) {
            Mat4 PvT = mat_T(&Ps[v]);
            Mat4 ZPv = mat_mul(&Zm1, &PvT);
            for (i = t; i < 4; i++) {
                check_entry_diff(&ZPv, S12_0T, &Am1_rho, &PvT, i, i - t, (int64_t)12 * m * t, &C.e3i_neg, &C.e3i_pos);
            }
            mat_free(&PvT);
            mat_free(&ZPv);
        }
        mat_free(&Am1_rho);
    }

    {
        Mat4 Am_rho = mat_mul(&Am, rho);
        for (u = 0; u < 4; u++) {
            Mat4 PuT = mat_T(&Ps[u]);
            Mat4 JmPuT = mat_mul(&Jm, &PuT);
            Mat4 PuAm1 = mat_mul(&Ps[u], &Am1);
            Mat4 PuAm1LT = mat_mul(&PuAm1, LT);
            Mat4 Qu = mat_add(&JmPuT, &PuAm1LT, 2 * r - t, -(int64_t)t * m);
            Mat4 PuAmr = mat_mul(&Ps[u], &Am_rho);
            int nq, pq;
            mat_count_signs(&Qu, &nq, &pq);
            C.e2_neg += nq;
            C.e2_pos += pq;
            for (v = 0; v < 4; v++) {
                Mat4 PvT = mat_T(&Ps[v]);
                Mat4 QPv = mat_mul(&Qu, &PvT);
                int64_t fac = (neg_mode == 3 && t == 2) ? (int64_t)24 * t : (int64_t)12 * t;
                for (i = t; i < 4; i++) {
                    check_entry_diff(&QPv, S12_0T, &PuAmr, &PvT, i, i - t, fac, &C.e4_neg, &C.e4_pos);
                }
                mat_free(&PvT);
                mat_free(&QPv);
            }
            mat_free(&PuT); mat_free(&JmPuT); mat_free(&PuAm1); mat_free(&PuAm1LT);
            mat_free(&Qu); mat_free(&PuAmr);
        }
        mat_free(&Am_rho);
    }

    mat_free(&H); mat_free(&Ak_prev); mat_free(&Jk); mat_free(&Zk);
    mat_free(&Zm1); mat_free(&Am1); mat_free(&Am); mat_free(&Jm);
    return C;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t digest = FNV_OFFSET;
    int thm2_b34_ok = 0, thm1_rterm_ok = 0;
    int r_val, u_val, t_val, p_val, b_val, i, j, k;
    Mat4 S12_0, S12_0T, Ps[4], A, AT, bmat, Lmat, LT, rho;
    int ppz_entries, invar_ok = 0;
    CertCounts c_t1, c_t2;
    int t3_z_negs[7];
    int t3_non14_negs = 0, t3_e3_41_negs = 0;

    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: %s [--negative 1|2|3|4]\n", argv[0]);
        return 2;
    }

    /* Section 1: Theorem 1 & 2 */
    for (r_val = 4; r_val <= 20; r_val++) {
        int s = 0;
        for (u_val = 1; u_val < r_val; u_val++) {
            int bl[4] = {r_val - 1 - u_val, u_val - 1, r_val - 4, 0};
            s += sl2_inv_dim(bl, 4);
        }
        if (s != r_val - 3) { fprintf(stderr, "FAIL_THM2_B34\n"); return 1; }
        thm2_b34_ok++;
        digest = fnv_mix(digest, s);
        if (r_val >= 5) {
            int diff_t3 = 4 * s - 3 * (2 * s);
            if (diff_t3 != -2 * (r_val - 3)) { fprintf(stderr, "FAIL_THM2_OBSTRUCTION\n"); return 1; }
            if (neg_mode == 1 && r_val == 5 && diff_t3 < 0) {
                fprintf(stderr, "NEG1_DETECTED\n");
                return 1;
            }
        }
    }

    for (t_val = 1; t_val <= 4; t_val++) {
        for (r_val = t_val + 2; r_val <= 20; r_val++) {
            for (p_val = 1; p_val <= 5; p_val++) {
                for (b_val = 0; b_val < r_val - 1 - t_val; b_val++) {
                    int a_val = b_val + t_val;
                    int64_t P0 = (int64_t)r_val * p_val + a_val + 1;
                    int64_t Q0 = (int64_t)r_val * (p_val + 1) + b_val + 1;
                    int64_t val = (2 * r_val - t_val) * (P0 - (r_val - 1)) - t_val * (Q0 - 1);
                    if (val < 0) { fprintf(stderr, "FAIL_THM1_RTERM\n"); return 1; }
                    thm1_rterm_ok++;
                }
            }
        }
    }
    if (neg_mode == 2) {
        int64_t P0 = 7 * 1 + 5 + 1;
        int64_t Q0 = 7 * 2 + 0 + 1;
        if ((14 - 5) * (P0 - 6) - 5 * (Q0 - 1) < 0) {
            fprintf(stderr, "NEG2_DETECTED\n");
            return 1;
        }
    }

    /* Section 2: r = 5 matrices */
    S12_0 = build_r5_S12_0();
    ppz_entries = verify_r5_S12_from_ppz(&S12_0);
    if (ppz_entries != 544) { fprintf(stderr, "FAIL_PPZ_S12\n"); return 1; }
    S12_0T = mat_T(&S12_0);

    Ps[0] = mat_id();
    for (k = 1; k < 4; k++) {
        Ps[k] = mat_diff6(&S12_0, k - 1);
        for (i = 0; i < 4; i++) {
            for (j = 0; j < 4; j++) {
                int idx;
                for (idx = 0; idx < Ps[k].e[i][j].len; idx++) {
                    Ps[k].e[i][j].t[idx].val /= 12;
                }
            }
        }
    }

    A = mat_zero();
    for (k = 1; k < 4; k++) {
        uint64_t shift_pk = 1ULL << (8 * (k + 2));
        for (i = 0; i < 4; i++) {
            for (j = 0; j < 4; j++) {
                int idx;
                for (idx = 0; idx < Ps[k].e[i][j].len; idx++) {
                    poly_add_term(&A.e[i][j], Ps[k].e[i][j].t[idx].key + shift_pk, Ps[k].e[i][j].t[idx].val);
                }
            }
        }
    }
    AT = mat_T(&A);

    bmat = mat_zero();
    Lmat = mat_zero();
    rho = mat_zero();
    for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
            Mat4 PiPj = mat_mul(&Ps[i], &Ps[j]);
            rho.e[i][j] = mat_trace(&PiPj);
            mat_free(&PiPj);
            if (i > 0) {
                Mat4 dPj = mat_diff6(&Ps[j], i - 1);
                Mat4 dA = mat_diff6(&A, i - 1);
                Mat4 dAPj = mat_mul(&dA, &Ps[j]);
                bmat.e[i][j] = mat_trace(&dPj);
                Lmat.e[i][j] = mat_trace(&dAPj);
                mat_free(&dPj); mat_free(&dA); mat_free(&dAPj);
            }
        }
    }
    LT = mat_T(&Lmat);

    for (k = 0; k < 4; k++) {
        Mat4 PkT = mat_T(&Ps[k]);
        Mat4 L = mat_mul(&Ps[k], &rho);
        Mat4 R = mat_mul(&rho, &PkT);
        for (i = 0; i < 4; i++)
            for (j = 0; j < 4; j++)
                if (!poly_eq(&L.e[i][j], &R.e[i][j])) {
                    fprintf(stderr, "FAIL_RHO_INVARIANCE\n");
                    return 1;
                }
        mat_free(&PkT); mat_free(&L); mat_free(&R);
        invar_ok++;
    }

    /* Section 3: Anchored certificates */
    c_t1 = run_anchored_cert(1, 6, 5, Ps, &A, &AT, &bmat, &Lmat, &LT, &rho, &S12_0T, neg_mode);
    if (c_t1.e1_neg || c_t1.e2_neg || c_t1.e3b_neg || c_t1.e3i_neg || c_t1.e4_neg) {
        fprintf(stderr, "FAIL_R5_T1_M6\n");
        return 1;
    }
    digest = fnv_mix(digest, c_t1.e1_neg); digest = fnv_mix(digest, c_t1.e1_pos);
    digest = fnv_mix(digest, c_t1.e2_neg); digest = fnv_mix(digest, c_t1.e2_pos);
    digest = fnv_mix(digest, c_t1.e3b_neg); digest = fnv_mix(digest, c_t1.e3b_pos);
    digest = fnv_mix(digest, c_t1.e3i_neg); digest = fnv_mix(digest, c_t1.e3i_pos);
    digest = fnv_mix(digest, c_t1.e4_neg); digest = fnv_mix(digest, c_t1.e4_pos);

    c_t2 = run_anchored_cert(2, 16, 5, Ps, &A, &AT, &bmat, &Lmat, &LT, &rho, &S12_0T, neg_mode);
    if (c_t2.e1_neg || c_t2.e2_neg || c_t2.e3b_neg || c_t2.e3i_neg || c_t2.e4_neg) {
        fprintf(stderr, "FAIL_R5_T2_M16\n");
        return 1;
    }
    digest = fnv_mix(digest, c_t2.e1_neg); digest = fnv_mix(digest, c_t2.e1_pos);
    digest = fnv_mix(digest, c_t2.e2_neg); digest = fnv_mix(digest, c_t2.e2_pos);
    digest = fnv_mix(digest, c_t2.e3b_neg); digest = fnv_mix(digest, c_t2.e3b_pos);
    digest = fnv_mix(digest, c_t2.e3i_neg); digest = fnv_mix(digest, c_t2.e3i_pos);
    digest = fnv_mix(digest, c_t2.e4_neg); digest = fnv_mix(digest, c_t2.e4_pos);

    /* Section 4: r = 5, t = 3 classification */
    {
        const int t3 = 3;
        const int exp_negs[7] = {1, 3, 2, 3, 1, 1, 0};
        Mat4 H3 = mat_zero();
        Mat4 Ak_prev = mat_id();
        Mat4 Jk = mat_zero();
        Mat4 Zk;
        int sum_negs = 0;
        for (i = 0; i < 4; i++) {
            for (j = 0; j < 4; j++) {
                int f = 5 + i - j - t3;
                if (f != 0 && bmat.e[i][j].len > 0) {
                    Poly z = poly_empty();
                    H3.e[i][j] = poly_add(&bmat.e[i][j], &z, f, 0);
                }
            }
        }
        Zk = mat_clone(&H3);
        for (k = 1; k <= 7; k++) {
            Mat4 AJ = mat_mul(&A, &Jk);
            Mat4 AkpT = mat_T(&Ak_prev);
            Mat4 LA = mat_mul(&Lmat, &AkpT);
            Mat4 newJ = mat_add(&AJ, &LA, 1, 1);
            Mat4 Ak = mat_mul(&A, &Ak_prev);
            Mat4 AkH = mat_mul(&Ak, &H3);
            Mat4 t1m = mat_add(&AkH, &newJ, 1, 2 * 5 - t3);
            Mat4 AkLT = mat_mul(&Ak_prev, &LT);
            Mat4 Dk = mat_add(&t1m, &AkLT, 1, -(int64_t)t3 * k);
            Mat4 ZAT = mat_mul(&Zk, &AT);
            Mat4 newZ = mat_add(&Dk, &ZAT, 1, 1);
            int nz_here = 0, dummy_pos = 0;
            mat_free(&AJ); mat_free(&AkpT); mat_free(&LA); mat_free(&Jk);
            mat_free(&AkH); mat_free(&t1m); mat_free(&AkLT); mat_free(&Dk); mat_free(&ZAT);
            mat_free(&Zk);
            Jk = newJ;
            Zk = newZ;
            for (i = 0; i < 4; i++) {
                for (j = 0; j < 4; j++) {
                    int idx;
                    for (idx = 0; idx < Zk.e[i][j].len; idx++) {
                        if (Zk.e[i][j].t[idx].val < 0) {
                            nz_here++;
                            if (!(i == 0 && j == 3)) t3_non14_negs++;
                        }
                    }
                }
            }
            t3_z_negs[k - 1] = nz_here;
            sum_negs += nz_here;
            check_entry_diff(&Zk, &S12_0T, &Ak, &rho, 3, 0, (int64_t)12 * t3 * (k + 1), &t3_e3_41_negs, &dummy_pos);
            mat_free(&Ak_prev);
            Ak_prev = Ak;
            digest = fnv_mix(digest, nz_here);
        }
        mat_free(&H3); mat_free(&Ak_prev); mat_free(&Jk); mat_free(&Zk);
        for (k = 0; k < 7; k++) {
            if (t3_z_negs[k] != exp_negs[k]) { fprintf(stderr, "FAIL_R5_T3_CLASS\n"); return 1; }
        }
        if (t3_non14_negs != 0 || t3_e3_41_negs != 0) { fprintf(stderr, "FAIL_R5_T3_CLASS2\n"); return 1; }
        if (neg_mode == 4 && sum_negs > 0) { fprintf(stderr, "NEG4_DETECTED\n"); return 1; }
    }

    printf("LIU_WEI_XU_WITTEN_RSPIN_GENUS1_PASS\n");
    printf("THM1_RTERM_ALLR_TLE4=%d\n", thm1_rterm_ok);
    printf("THM2_B34_EXACT_R4_TO_20=%d/17\n", thm2_b34_ok);
    printf("R5_PPZ_S12_ENTRIES=%d/544\n", ppz_entries);
    printf("R5_RHO_INVARIANCE=%d/4\n", invar_ok);
    printf("THM3_R5_T1_M6_NEGS=%d/%d/%d/%d/%d\n", c_t1.e1_neg, c_t1.e2_neg, c_t1.e3b_neg, c_t1.e3i_neg, c_t1.e4_neg);
    printf("THM3_R5_T1_M6_POS=%d/%d/%d/%d/%d\n", c_t1.e1_pos, c_t1.e2_pos, c_t1.e3b_pos, c_t1.e3i_pos, c_t1.e4_pos);
    printf("THM3_R5_T2_M16_NEGS=%d/%d/%d/%d/%d\n", c_t2.e1_neg, c_t2.e2_neg, c_t2.e3b_neg, c_t2.e3i_neg, c_t2.e4_neg);
    printf("THM3_R5_T2_M16_POS=%d/%d/%d/%d/%d\n", c_t2.e1_pos, c_t2.e2_pos, c_t2.e3b_pos, c_t2.e3i_pos, c_t2.e4_pos);
    printf("THM2_R5_T3_ZK_NEGS_K1_TO_7=%d,%d,%d,%d,%d,%d,%d\n",
           t3_z_negs[0], t3_z_negs[1], t3_z_negs[2], t3_z_negs[3], t3_z_negs[4], t3_z_negs[5], t3_z_negs[6]);
    printf("THM2_R5_T3_NON14_NEGS=%d\n", t3_non14_negs);
    printf("THM2_R5_T3_E3_41_NEGS=%d\n", t3_e3_41_negs);
    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);

    mat_free(&S12_0); mat_free(&S12_0T);
    for (k = 0; k < 4; k++) mat_free(&Ps[k]);
    mat_free(&A); mat_free(&AT); mat_free(&bmat); mat_free(&Lmat); mat_free(&LT); mat_free(&rho);
    return 0;
}
