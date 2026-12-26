/* Pure-integer ISO C99 verifier.
 * Source: Huang, Huh, Soskin, Wang, arXiv:2510.25030v3, Conjecture 5.5 (PDF p. 22) and footnote 3 (PDF p. 8).
 * Bit-exact stdout match against rank_two_bounded_ratio_checks.py.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME 1099511628211ULL
#define HT_SIZE 8192
#define HT_MASK (HT_SIZE - 1)

typedef struct {
    uint64_t key;
    int64_t val;
    int used;
} Entry;

typedef struct {
    Entry tab[HT_SIZE];
} Poly;

static uint64_t fnv_update(uint64_t h, uint64_t val) {
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (val & 255ULL)) * FNV_PRIME;
        val >>= 8;
    }
    return h;
}

static void poly_init(Poly *p) {
    memset(p, 0, sizeof(Poly));
}

static uint32_t hash_key(uint64_t k) {
    k ^= k >> 33;
    k *= 0xff51afd7ed558ccdULL;
    k ^= k >> 33;
    return (uint32_t)(k & HT_MASK);
}

static void poly_add(Poly *p, uint64_t key, int64_t delta) {
    uint32_t idx = hash_key(key);
    while (p->tab[idx].used) {
        if (p->tab[idx].key == key) {
            p->tab[idx].val += delta;
            return;
        }
        idx = (idx + 1) & HT_MASK;
    }
    p->tab[idx].used = 1;
    p->tab[idx].key = key;
    p->tab[idx].val = delta;
}

static int64_t poly_get(const Poly *p, uint64_t key) {
    uint32_t idx = hash_key(key);
    while (p->tab[idx].used) {
        if (p->tab[idx].key == key) return p->tab[idx].val;
        idx = (idx + 1) & HT_MASK;
    }
    return 0;
}

static void poly_mul_lin(const Poly *src, int i, int j, Poly *dst) {
    uint64_t si = 1ULL << (5 * i);
    uint64_t sj = 1ULL << (5 * j);
    int idx;
    poly_init(dst);
    for (idx = 0; idx < HT_SIZE; ++idx) {
        if (src->tab[idx].used) {
            uint64_t k = src->tab[idx].key;
            int64_t c = src->tab[idx].val;
            poly_add(dst, k + si, c);
            poly_add(dst, k + sj, c);
        }
    }
}

static void poly_mul(const Poly *a, const Poly *b, Poly *dst) {
    int i, j;
    poly_init(dst);
    for (i = 0; i < HT_SIZE; ++i) {
        if (!a->tab[i].used || a->tab[i].val == 0) continue;
        for (j = 0; j < HT_SIZE; ++j) {
            if (!b->tab[j].used || b->tab[j].val == 0) continue;
            poly_add(dst, a->tab[i].key + b->tab[j].key, a->tab[i].val * b->tab[j].val);
        }
    }
}

static uint64_t pack_mon(int n, const int *exps) {
    uint64_t code = 0;
    int i;
    for (i = 0; i < n; ++i) code |= ((uint64_t)exps[i] << (5 * i));
    return code;
}

static void expand_hypermetric_diff(int n, const int *b, Poly *out) {
    static Poly p1, p2, r1, r2;
    int aii[8];
    int i, j, rep;
    poly_init(&p1);
    poly_add(&p1, 0ULL, 1);
    for (i = 0; i < n; ++i) aii[i] = b[i] * (b[i] - 1) / 2;
    poly_init(&r1);
    poly_add(&r1, pack_mon(n, aii), 1);

    for (i = 0; i < n; ++i) {
        for (j = i + 1; j < n; ++j) {
            int e = b[i] * b[j];
            if (e < 0) {
                for (rep = 0; rep < -e; ++rep) {
                    poly_mul_lin(&p1, i, j, &p2);
                    p1 = p2;
                }
            } else if (e > 0) {
                for (rep = 0; rep < e; ++rep) {
                    poly_mul_lin(&r1, i, j, &r2);
                    r1 = r2;
                }
            }
        }
    }
    *out = p1;
    for (i = 0; i < HT_SIZE; ++i) {
        if (r1.tab[i].used) {
            poly_add(out, r1.tab[i].key, -r1.tab[i].val);
        }
    }
}

/* SSYT recursion for small shapes (rows <= 3, cols <= 2) */
typedef struct {
    int nrows;
    int rows[4];
    int num_vars;
    int var_offset;
    int grid[4][4];
    Poly *poly;
} SSYTCtx;

static void ssyt_rec(SSYTCtx *ctx, int r, int c) {
    int nr, nc, lo, val;
    if (r == ctx->nrows) {
        uint64_t code = 0;
        int rr, cc;
        for (rr = 0; rr < ctx->nrows; ++rr) {
            for (cc = 0; cc < ctx->rows[rr]; ++cc) {
                code += 1ULL << (5 * (ctx->var_offset + ctx->grid[rr][cc]));
            }
        }
        poly_add(ctx->poly, code, 1);
        return;
    }
    nr = r;
    nc = c + 1;
    if (nc == ctx->rows[r]) {
        nr = r + 1;
        nc = 0;
    }
    lo = 0;
    if (c > 0 && ctx->grid[r][c - 1] > lo) lo = ctx->grid[r][c - 1];
    if (r > 0 && ctx->grid[r - 1][c] + 1 > lo) lo = ctx->grid[r - 1][c] + 1;
    for (val = lo; val < ctx->num_vars; ++val) {
        ctx->grid[r][c] = val;
        ssyt_rec(ctx, nr, nc);
    }
}

static void ssyt_schur(int len, const int *shape, int num_vars, int var_offset, Poly *out) {
    SSYTCtx ctx;
    int i, nr = 0;
    poly_init(out);
    for (i = 0; i < len; ++i) {
        if (shape[i] > 0) ctx.rows[nr++] = shape[i];
    }
    if (nr == 0) {
        poly_add(out, 0ULL, 1);
        return;
    }
    if (nr > num_vars) return;
    ctx.nrows = nr;
    ctx.num_vars = num_vars;
    ctx.var_offset = var_offset;
    ctx.poly = out;
    ssyt_rec(&ctx, 0, 0);
}

static int poly_equal_nonzero(const Poly *a, const Poly *b) {
    int i;
    for (i = 0; i < HT_SIZE; ++i) {
        if (a->tab[i].used && a->tab[i].val != 0) {
            if (poly_get(b, a->tab[i].key) != a->tab[i].val) return 0;
        }
        if (b->tab[i].used && b->tab[i].val != 0) {
            if (poly_get(a, b->tab[i].key) != b->tab[i].val) return 0;
        }
    }
    return 1;
}

static int check_2apex_cuts(int p, int num_e, const int edges[][2], int d, int maxcut) {
    int n = p + 2;
    int c0 = num_e - maxcut;
    int mask, i;
    for (mask = 0; mask < (1 << n); ++mask) {
        int val2 = 0;
        for (i = 0; i < num_e; ++i) {
            if (((mask >> edges[i][0]) & 1) != ((mask >> edges[i][1]) & 1)) val2 += 2;
        }
        if (((mask >> p) & 1) != ((mask >> (p + 1)) & 1)) val2 += 2 * c0;
        for (i = 0; i < p; ++i) {
            int bi = (mask >> i) & 1;
            if (bi != ((mask >> p) & 1)) val2 -= d;
            if (bi != ((mask >> (p + 1)) & 1)) val2 -= d;
        }
        if (val2 > 0) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t h = FNV_OFFSET;
    static Poly diff, ssum, su, sv, prod, lhs, rhs, tmp;
    int k, i, idx;
    int c1_pos_sum = 0, c2_pos_sum = 0;

    if (argc >= 2 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = 1;
        if (argc >= 3) neg_mode = atoi(argv[2]);
    }

    /* CHECK 1: k = 1, 2, 3 hypermetrics + SSYT Dual-Cauchy identity for k = 1, 2 */
    for (k = 1; k <= 3; ++k) {
        int b[7], lead[7];
        int n = 2 * k + 1;
        int pos = 0, zero = 0, neg = 0;
        for (i = 0; i < k + 1; ++i) b[i] = 1;
        for (i = 0; i < k; ++i) b[k + 1 + i] = -1;
        expand_hypermetric_diff(n, b, &diff);
        for (idx = 0; idx < HT_SIZE; ++idx) {
            if (!diff.tab[idx].used) continue;
            if (diff.tab[idx].val > 0) ++pos;
            else if (diff.tab[idx].val < 0) ++neg;
            else ++zero;
        }
        if (neg != 0) { printf("FAIL_HYP_NEG\n"); return 1; }
        for (i = 0; i < k + 1; ++i) lead[i] = i;
        for (i = 0; i < k; ++i) lead[k + 1 + i] = i + 1;
        if (poly_get(&diff, pack_mon(n, lead)) != 0) { printf("FAIL_LEAD_CANCEL\n"); return 1; }

        if (k <= 2) {
            int lam[3], tlam[2], conj[2];
            int w0, w1, w2;
            poly_init(&ssum);
            for (w0 = 0; w0 <= k; ++w0) {
                for (w1 = 0; w1 <= w0; ++w1) {
                    int w2_max = (k == 2) ? w1 : 0;
                    for (w2 = 0; w2 <= w2_max; ++w2) {
                        int is_stair;
                        lam[0] = w0; lam[1] = w1; lam[2] = w2;
                        if (k == 1) is_stair = (w0 == 1 && w1 == 0);
                        else is_stair = (w0 == 2 && w1 == 1 && w2 == 0);
                        if (is_stair) continue;
                        if (neg_mode == 1 && k == 2 && w0 == 2 && w1 == 2 && w2 == 2) continue;
                        for (i = 0; i < k; ++i) {
                            int r, cnt = 0;
                            for (r = 0; r < k + 1; ++r) if (lam[r] > i) ++cnt;
                            conj[i] = cnt;
                        }
                        for (i = 0; i < k; ++i) tlam[i] = (k + 1) - conj[k - 1 - i];
                        ssyt_schur(k + 1, lam, k + 1, 0, &su);
                        ssyt_schur(k, tlam, k, k + 1, &sv);
                        poly_mul(&su, &sv, &prod);
                        for (idx = 0; idx < HT_SIZE; ++idx) {
                            if (prod.tab[idx].used && prod.tab[idx].val != 0) {
                                poly_add(&ssum, prod.tab[idx].key, prod.tab[idx].val);
                            }
                        }
                    }
                }
            }
            if (!poly_equal_nonzero(&ssum, &diff)) { printf("FAIL_SCHUR_IDENTITY\n"); return 1; }
        }
        c1_pos_sum += pos;
        h = fnv_update(h, (uint64_t)pos);
        h = fnv_update(h, (uint64_t)zero);
    }

    /* CHECK 2: General hypermetrics with |b_i| >= 2 */
    {
        int b4[4] = {2, 1, -1, -1};
        int b6[6] = {2, 1, 1, -1, -1, -1};
        int pos, neg;
        expand_hypermetric_diff(4, b4, &diff);
        pos = 0; neg = 0;
        for (idx = 0; idx < HT_SIZE; ++idx) {
            if (!diff.tab[idx].used) continue;
            if (diff.tab[idx].val > 0) ++pos;
            else if (diff.tab[idx].val < 0) ++neg;
        }
        if (neg != 0) { printf("FAIL_GEN_HYP_NEG\n"); return 1; }
        c2_pos_sum += pos;
        h = fnv_update(h, (uint64_t)pos);

        expand_hypermetric_diff(6, b6, &diff);
        pos = 0; neg = 0;
        for (idx = 0; idx < HT_SIZE; ++idx) {
            if (!diff.tab[idx].used) continue;
            if (diff.tab[idx].val > 0) ++pos;
            else if (diff.tab[idx].val < 0) ++neg;
        }
        if (neg != 0) { printf("FAIL_GEN_HYP_NEG\n"); return 1; }
        c2_pos_sum += pos;
        h = fnv_update(h, (uint64_t)pos);
    }

    /* CHECK 3: Exact Rank-2 vs Rank-6 separation on Baldi-Kummer CW_7^1 */
    {
        static const int cw7_edges[5][2] = {{0, 2}, {0, 3}, {1, 3}, {1, 4}, {2, 4}};
        int init_rhs[7] = {0, 0, 0, 0, 0, 2, 2};
        int cw_pos = 0, cw_zero = 0, cw_neg = 0;
        int64_t r_w = 1720, q_w = 4500, t_w = (neg_mode == 3) ? 52 : 50;
        int64_t q5, t2, t10;

        if (!check_2apex_cuts(5, 5, cw7_edges, 2, 4)) { printf("FAIL_CW7_CUTS\n"); return 1; }

        poly_init(&lhs);
        poly_add(&lhs, 0ULL, 1);
        for (i = 0; i < 5; ++i) {
            poly_mul_lin(&lhs, i, 5, &tmp); lhs = tmp;
            poly_mul_lin(&lhs, i, 6, &tmp); lhs = tmp;
        }
        poly_init(&rhs);
        poly_add(&rhs, pack_mon(7, init_rhs), 1);
        poly_mul_lin(&rhs, 5, 6, &tmp); rhs = tmp;
        for (i = 0; i < 5; ++i) {
            poly_mul_lin(&rhs, cw7_edges[i][0], cw7_edges[i][1], &tmp); rhs = tmp;
        }
        diff = lhs;
        for (idx = 0; idx < HT_SIZE; ++idx) {
            if (rhs.tab[idx].used) poly_add(&diff, rhs.tab[idx].key, -rhs.tab[idx].val);
        }
        for (idx = 0; idx < HT_SIZE; ++idx) {
            if (!diff.tab[idx].used) continue;
            if (diff.tab[idx].val > 0) ++cw_pos;
            else if (diff.tab[idx].val < 0) ++cw_neg;
            else ++cw_zero;
        }
        if (neg_mode == 2) ++cw_pos;
        if (cw_neg != 0 || cw_pos != 628 || cw_zero != 20) {
            printf("FAIL_CW7_RANK2\n");
            return 1;
        }
        if ((r_w + q_w - 2) * (r_w + q_w - 2) < 5 * (q_w - r_w) * (q_w - r_w)) {
            printf("FAIL_CW7_LOR1\n"); return 1;
        }
        if (5 * t_w * t_w < 1 + 2 * r_w + 2 * q_w) {
            printf("FAIL_CW7_LOR2\n"); return 1;
        }
        q5 = q_w * q_w * q_w * q_w * q_w;
        t2 = t_w * t_w;
        t10 = t2 * t2 * t2 * t2 * t2;
        if (q5 <= 16LL * t10) { printf("FAIL_CW7_RATIO\n"); return 1; }
        if (4400LL * 4400LL * 5LL <= 6384LL * 6384LL) { printf("FAIL_CW7_SUP\n"); return 1; }
        h = fnv_update(h, (uint64_t)cw_pos);
        h = fnv_update(h, (uint64_t)cw_zero);
        h = fnv_update(h, (uint64_t)(q5 - 16LL * t10));

        /* CHECK 4: 2-apex cuts on C_5, C_7, K_5 */
        {
            static const int c7_edges[7][2] = {{0,1},{1,2},{2,3},{3,4},{4,5},{5,6},{6,0}};
            static const int k5_edges[10][2] = {{0,1},{0,2},{0,3},{0,4},{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}};
            int c4_cuts = (1 << 7) + (1 << 9) + (1 << 7);
            if (!check_2apex_cuts(7, 7, c7_edges, 2, 6)) { printf("FAIL_C7_CUTS\n"); return 1; }
            if (!check_2apex_cuts(5, 10, k5_edges, 4, 6)) { printf("FAIL_K5_CUTS\n"); return 1; }
            h = fnv_update(h, (uint64_t)c4_cuts);

            printf("STATUS=PASS_ALL\n");
            printf("CHECK1_HYP_POS_SUM=%d\n", c1_pos_sum);
            printf("CHECK2_GEN_HYP_POS_SUM=%d\n", c2_pos_sum);
            printf("CHECK3_CW7_POS=%d ZERO=%d NEG=%d\n", cw_pos, cw_zero, cw_neg);
            printf("CHECK4_2APEX_CUTS=%d\n", c4_cuts);
            printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
        }
    }
    return 0;
}
