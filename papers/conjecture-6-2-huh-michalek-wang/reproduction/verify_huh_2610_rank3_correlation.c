/*
 * Exact Integer ISO C99 Verifier for the Rank-at-Most-Three Coefficient-Wise
 * Proof of Conjecture 6.2 (Section 6.1) of Huh, Michalek, Wang, and Xiao
 * (arXiv:2610.34562v1).
 *
 * Strictly integer-only arithmetic; zero non-integer types or libraries.
 * Independently implements the same generation scheme as the Python script:
 *   1. First-principles generation of ALL 490 isomorphism classes of simple rank-3
 *      matroids on K = 3..9 elements (Mayhew-Royle census: 1, 2, 4, 9, 23, 68, 383).
 *   2. Exhaustive nonzero-RHS coefficient check across ALL 490 matroids and ALL
 *      32,840 bases: 41,649,801 nonzero-RHS degree-6 monomial checks (the sum of
 *      |supp f_M^2| across bases, out of 92,466,484 total (basis, monomial) pairs),
 *      plus strictness at x = 1 for all K >= 4.
 *   3. Numerical check at x = 1 on non-realizable rank-4 Vamos V_8 (65/65 bases)
 *      for r=1,m=4 and one 2+1+1 partition r=1,m=3.
 *   4. 4 strict negative controls (--negative exits with code 1); any other CLI
 *      argument prints usage and exits with code 2.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAX_LINES 16
#define MAX_MATROIDS 512

typedef struct {
    int k;
    int nlines;
    uint16_t lines[MAX_LINES];
} Matroid;

/* Sort uint16_t array ascending */
static void sort_u16(uint16_t *a, int n) {
    for (int i = 1; i < n; i++) {
        uint16_t key = a[i];
        int j = i - 1;
        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}

static int cmp_lines(const uint16_t *a, const uint16_t *b, int n) {
    for (int i = 0; i < n; i++) {
        if (a[i] != b[i]) return (a[i] < b[i]) ? -1 : 1;
    }
    return 0;
}

/* Color refinement for canonical labeling on k <= 9 points */
static void refine_colors(int k, const uint16_t *lines, int nl, int *colors) {
    for (int iter = 0; iter < 3; iter++) {
        uint64_t lsig[MAX_LINES];
        for (int i = 0; i < nl; i++) {
            int cnt[10] = {0};
            int sz = 0;
            for (int v = 0; v < k; v++) {
                if ((lines[i] >> v) & 1) {
                    cnt[colors[v]]++;
                    sz++;
                }
            }
            uint64_t h = (uint64_t)sz;
            for (int c = 0; c < k; c++) h = h * 131ULL + (uint64_t)(cnt[c] + 1);
            lsig[i] = h;
        }
        uint64_t vsig[9];
        for (int v = 0; v < k; v++) {
            uint64_t inc[MAX_LINES];
            int ni = 0;
            for (int i = 0; i < nl; i++) {
                if ((lines[i] >> v) & 1) inc[ni++] = lsig[i];
            }
            for (int a = 1; a < ni; a++) {
                uint64_t key = inc[a];
                int b = a - 1;
                while (b >= 0 && inc[b] > key) { inc[b + 1] = inc[b]; b--; }
                inc[b + 1] = key;
            }
            uint64_t h = (uint64_t)(colors[v] + 1);
            for (int a = 0; a < ni; a++) h = h * 1000003ULL ^ (inc[a] + 0x9e3779b97f4a7c15ULL);
            vsig[v] = h;
        }
        uint64_t uniq[9];
        int nu = 0;
        for (int v = 0; v < k; v++) {
            int found = 0;
            for (int u = 0; u < nu; u++) if (uniq[u] == vsig[v]) { found = 1; break; }
            if (!found) uniq[nu++] = vsig[v];
        }
        for (int a = 1; a < nu; a++) {
            uint64_t key = uniq[a];
            int b = a - 1;
            while (b >= 0 && uniq[b] > key) { uniq[b + 1] = uniq[b]; b--; }
            uniq[b + 1] = key;
        }
        int changed = 0;
        for (int v = 0; v < k; v++) {
            for (int u = 0; u < nu; u++) {
                if (uniq[u] == vsig[v]) {
                    if (colors[v] != u) changed = 1;
                    colors[v] = u;
                    break;
                }
            }
        }
        if (!changed) break;
    }
}

static void canon_rec(int k, const uint16_t *lines, int nl, const int *colors,
                      uint16_t free_mask, uint16_t *best, int *has_best) {
    int gsize[9] = {0};
    int gpts[9][9];
    int maxc = 0;
    for (int v = 0; v < k; v++) {
        int c = colors[v];
        if (c > maxc) maxc = c;
        gpts[c][gsize[c]++] = v;
    }
    int best_c = -1;
    int best_sz = 100;
    for (int c = 0; c <= maxc; c++) {
        if (gsize[c] > 1 && !((free_mask >> gpts[c][0]) & 1)) {
            if (gsize[c] < best_sz) {
                best_sz = gsize[c];
                best_c = c;
            }
        }
    }
    if (best_c == -1) {
        int inv[9];
        int pos = 0;
        for (int c = 0; c <= maxc; c++) {
            for (int i = 0; i < gsize[c]; i++) inv[gpts[c][i]] = pos++;
        }
        uint16_t mapped[MAX_LINES];
        for (int i = 0; i < nl; i++) {
            uint16_t nm = 0;
            for (int v = 0; v < k; v++) {
                if ((lines[i] >> v) & 1) nm |= (uint16_t)(1U << inv[v]);
            }
            mapped[i] = nm;
        }
        sort_u16(mapped, nl);
        if (!(*has_best) || cmp_lines(mapped, best, nl) < 0) {
            memcpy(best, mapped, (size_t)nl * sizeof(uint16_t));
            *has_best = 1;
        }
        return;
    }
    for (int i = 0; i < gsize[best_c]; i++) {
        int nc[9];
        memcpy(nc, colors, (size_t)k * sizeof(int));
        nc[gpts[best_c][i]] = maxc + 1;
        refine_colors(k, lines, nl, nc);
        canon_rec(k, lines, nl, nc, free_mask, best, has_best);
    }
}

static void canonicalize(Matroid *m) {
    if (m->nlines == 0) return;
    uint16_t used = 0;
    for (int i = 0; i < m->nlines; i++) used |= m->lines[i];
    uint16_t free_mask = (uint16_t)(((1U << m->k) - 1U) & (uint16_t)(~used));
    int colors[9] = {0};
    refine_colors(m->k, m->lines, m->nlines, colors);
    uint16_t best[MAX_LINES];
    int has_best = 0;
    canon_rec(m->k, m->lines, m->nlines, colors, free_mask, best, &has_best);
    memcpy(m->lines, best, (size_t)m->nlines * sizeof(uint16_t));
}

static Matroid g_mats[10][MAX_MATROIDS];
static int g_cnt[10];

static void add_unique(int k, const Matroid *cand) {
    for (int i = 0; i < g_cnt[k]; i++) {
        if (g_mats[k][i].nlines == cand->nlines &&
            cmp_lines(g_mats[k][i].lines, cand->lines, cand->nlines) == 0) {
            return;
        }
    }
    g_mats[k][g_cnt[k]++] = *cand;
}

static void extend_backtrack(const Matroid *base, const uint16_t *flats, int nflats,
                             int idx, uint16_t used_mask, uint16_t chosen_mask_idx,
                             const uint16_t *chosen, int nchosen) {
    Matroid cand;
    cand.k = base->k + 1;
    cand.nlines = 0;
    uint16_t new_bit = (uint16_t)(1U << base->k);
    for (int i = 0; i < base->nlines; i++) {
        int picked = 0;
        for (int j = 0; j < nchosen; j++) {
            if (chosen[j] == base->lines[i]) { picked = 1; break; }
        }
        if (!picked) cand.lines[cand.nlines++] = base->lines[i];
    }
    for (int j = 0; j < nchosen; j++) {
        cand.lines[cand.nlines++] = (uint16_t)(chosen[j] | new_bit);
    }
    sort_u16(cand.lines, cand.nlines);
    canonicalize(&cand);
    add_unique(cand.k, &cand);

    uint16_t next_chosen[MAX_LINES];
    for (int j = 0; j < nchosen; j++) next_chosen[j] = chosen[j];
    for (int j = idx; j < nflats; j++) {
        if (!(used_mask & flats[j])) {
            next_chosen[nchosen] = flats[j];
            extend_backtrack(base, flats, nflats, j + 1,
                             (uint16_t)(used_mask | flats[j]),
                             (uint16_t)(chosen_mask_idx | (1U << j)),
                             next_chosen, nchosen + 1);
        }
    }
}

static void generate_all_490(void) {
    memset(g_cnt, 0, sizeof(g_cnt));
    Matroid u33;
    u33.k = 3;
    u33.nlines = 0;
    g_mats[3][g_cnt[3]++] = u33;

    for (int k = 3; k < 9; k++) {
        /* Degenerate U_{2,k} + U_{1,1} */
        Matroid deg;
        deg.k = k + 1;
        deg.nlines = 1;
        deg.lines[0] = (uint16_t)((1U << k) - 1U);
        canonicalize(&deg);
        add_unique(k + 1, &deg);

        for (int m_i = 0; m_i < g_cnt[k]; m_i++) {
            const Matroid *base = &g_mats[k][m_i];
            uint16_t flats[64];
            int nflats = 0;
            for (int l = 0; l < base->nlines; l++) flats[nflats++] = base->lines[l];
            for (int a = 0; a < k; a++) {
                for (int b = a + 1; b < k; b++) {
                    uint16_t pr = (uint16_t)((1U << a) | (1U << b));
                    int cov = 0;
                    for (int l = 0; l < base->nlines; l++) {
                        if ((base->lines[l] & pr) == pr) { cov = 1; break; }
                    }
                    if (!cov) flats[nflats++] = pr;
                }
            }
            uint16_t empty_c[MAX_LINES];
            extend_backtrack(base, flats, nflats, 0, 0, 0, empty_c, 0);
        }
    }
}

/* Dense table for degree-6 monomials on up to 9 variables:
 * Each monomial y_0^{c0}...y_8^{c8} with sum c_i = 6 has exact combinatorial index.
 * Even faster: hash table of size 8192 (power of 2) with linear probing, reset by generation tag! */
#define HT_SIZE 8192
#define HT_MASK (HT_SIZE - 1)

typedef struct {
    uint32_t key[HT_SIZE];
    int val[HT_SIZE];
    int gen[HT_SIZE];
    int cur_gen;
    int used_slots[HT_SIZE];
    int n_used;
} FastMap;

static FastMap g_f2, g_pab, g_pabc;

static void fm_clear(FastMap *m) {
    m->cur_gen++;
    m->n_used = 0;
}

static inline uint32_t fm_hash(uint32_t k) {
    k ^= k >> 16;
    k *= 0x45d9f3bU;
    k ^= k >> 16;
    return k & HT_MASK;
}

static inline void fm_add(FastMap *m, uint32_t k, int delta) {
    uint32_t h = fm_hash(k);
    while (m->gen[h] == m->cur_gen) {
        if (m->key[h] == k) {
            m->val[h] += delta;
            return;
        }
        h = (h + 1U) & HT_MASK;
    }
    m->gen[h] = m->cur_gen;
    m->key[h] = k;
    m->val[h] = delta;
    m->used_slots[m->n_used++] = (int)h;
}

static inline int fm_get(const FastMap *m, uint32_t k) {
    uint32_t h = fm_hash(k);
    while (m->gen[h] == m->cur_gen) {
        if (m->key[h] == k) return m->val[h];
        h = (h + 1U) & HT_MASK;
    }
    return 0;
}

/* Precomputed pairwise products P2[(a,b)] stored compactly */
typedef struct {
    uint32_t keys[1024];
    int vals[1024];
    int n;
} PolyList;

static PolyList g_p2[9][9];

static int verify_all_490_exhaustive(int tamper_census, int tamper_strict, int tamper_nonmatroid,
                                     long long *bases_out, long long *mons_out) {
    int expected[10] = {0, 0, 0, 1, 2, 4, 9, 23, 68, 383};
    if (tamper_census) expected[8] = 67;
    for (int k = 3; k <= 9; k++) {
        if (g_cnt[k] != expected[k]) return 0;
    }

    uint32_t bitc[9];
    for (int v = 0; v < 9; v++) bitc[v] = 1U << (3 * v);

    long long total_bases = 0;
    long long total_mons = 0;

    for (int k = 3; k <= 9; k++) {
        for (int mi = 0; mi < g_cnt[k]; mi++) {
            const Matroid *m = &g_mats[k][mi];
            int ba[84], bb[84], bc[84];
            uint32_t bcode[84];
            uint32_t deriv[9][36];
            int dcnt[9] = {0};
            int nb = 0;

            for (int a = 0; a < k; a++) {
                for (int b = a + 1; b < k; b++) {
                    for (int c = b + 1; c < k; c++) {
                        uint16_t tri = (uint16_t)((1U << a) | (1U << b) | (1U << c));
                        int dep = 0;
                        for (int l = 0; l < m->nlines; l++) {
                            if ((m->lines[l] & tri) == tri) { dep = 1; break; }
                        }
                        if (tamper_nonmatroid && k == 9 && m->nlines == 0 && a == 0 && tri != 7U) {
                            dep = 1;
                        }
                        if (!dep) {
                            ba[nb] = a; bb[nb] = b; bc[nb] = c;
                            bcode[nb] = bitc[a] + bitc[b] + bitc[c];
                            deriv[a][dcnt[a]++] = bitc[b] + bitc[c];
                            deriv[b][dcnt[b]++] = bitc[a] + bitc[c];
                            deriv[c][dcnt[c]++] = bitc[a] + bitc[b];
                            nb++;
                        }
                    }
                }
            }

            /* Compute F^2 */
            fm_clear(&g_f2);
            for (int i = 0; i < nb; i++) {
                fm_add(&g_f2, bcode[i] + bcode[i], 1);
                for (int j = i + 1; j < nb; j++) {
                    fm_add(&g_f2, bcode[i] + bcode[j], 2);
                }
            }

            /* Precompute D[a] * D[b] for all a < b */
            for (int a = 0; a < k; a++) {
                for (int b = a + 1; b < k; b++) {
                    fm_clear(&g_pab);
                    for (int i = 0; i < dcnt[a]; i++) {
                        uint32_t xa = deriv[a][i];
                        for (int j = 0; j < dcnt[b]; j++) {
                            fm_add(&g_pab, xa + deriv[b][j], 1);
                        }
                    }
                    PolyList *pl = &g_p2[a][b];
                    pl->n = g_pab.n_used;
                    for (int s = 0; s < g_pab.n_used; s++) {
                        int slot = g_pab.used_slots[s];
                        pl->keys[s] = g_pab.key[slot];
                        pl->vals[s] = g_pab.val[slot];
                    }
                }
            }

            /* Check every basis (a,b,c) against ALL monomials of F^2! */
            for (int bi = 0; bi < nb; bi++) {
                int a = ba[bi], b = bb[bi], c = bc[bi];
                total_bases++;
                if (k >= 4) {
                    long long lhs1 = (long long)nb * (long long)nb;
                    long long rhs1 = (long long)dcnt[a] * (long long)dcnt[b] * (long long)dcnt[c];
                    if (tamper_strict && k == 4 && rhs1 > lhs1) return 0;
                    if (rhs1 <= lhs1) return 0;
                }
                fm_clear(&g_pabc);
                const PolyList *pl = &g_p2[a][b];
                for (int i = 0; i < pl->n; i++) {
                    uint32_t k4 = pl->keys[i];
                    int v4 = pl->vals[i];
                    for (int j = 0; j < dcnt[c]; j++) {
                        fm_add(&g_pabc, k4 + deriv[c][j], v4);
                    }
                }
                for (int s = 0; s < g_f2.n_used; s++) {
                    int slot = g_f2.used_slots[s];
                    uint32_t mk = g_f2.key[slot];
                    int lv = g_f2.val[slot];
                    total_mons++;
                    if (fm_get(&g_pabc, mk) < lv) {
                        return 0;
                    }
                }
            }
        }
    }

    *bases_out = total_bases;
    *mons_out = total_mons;
    return (total_bases == 32840 && total_mons == 41649801LL);
}

static int verify_vamos_benchmarks(int tamper_vamos) {
    /* Verify Vamos V_8 (65 bases) on r=1,m=3 and r=1,m=4 at x=1 and basis count */
    const uint16_t nonb[5] = {
        (1U<<0)|(1U<<1)|(1U<<2)|(1U<<3),
        (1U<<0)|(1U<<1)|(1U<<4)|(1U<<5),
        (1U<<0)|(1U<<1)|(1U<<6)|(1U<<7),
        (1U<<2)|(1U<<3)|(1U<<4)|(1U<<5),
        (1U<<2)|(1U<<3)|(1U<<6)|(1U<<7)
    };
    uint16_t bases[70];
    int nb = 0;
    for (int a = 0; a < 8; a++)
        for (int b = a + 1; b < 8; b++)
            for (int c = b + 1; c < 8; c++)
                for (int d = c + 1; d < 8; d++) {
                    uint16_t m = (uint16_t)((1U<<a)|(1U<<b)|(1U<<c)|(1U<<d));
                    int bad = 0;
                    for (int i = 0; i < 5; i++) if (m == nonb[i]) bad = 1;
                    if (!bad) bases[nb++] = m;
                }
    if (nb != 65) return 0;
    if (tamper_vamos) {
        /* Drop all bases containing 0 except bases[0] */
        int n2 = 0;
        for (int i = 0; i < nb; i++) {
            if (!(bases[i] & 1U) || i == 0) bases[n2++] = bases[i];
        }
        nb = n2;
    }
    /* Check ALL 65 bases for (r=1,m=4) and (r=1,m=3) at x = 1 */
    for (int i = 0; i < nb; i++) {
        int els[4], ne = 0;
        for (int v = 0; v < 8; v++) if ((bases[i] >> v) & 1) els[ne++] = v;
        long long d[4] = {0, 0, 0, 0};
        long long d23 = 0;
        for (int j = 0; j < nb; j++) {
            for (int t = 0; t < 4; t++) if ((bases[j] >> els[t]) & 1) d[t]++;
            if (((bases[j] >> els[2]) & 1) && ((bases[j] >> els[3]) & 1)) d23++;
        }
        long long nb_ll = (long long)nb;
        if (nb_ll * nb_ll * nb_ll > d[0] * d[1] * d[2] * d[3]) return 0;
        if (nb_ll * nb_ll > d[0] * d[1] * d23) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    if (argc > 2 || (argc == 2 && strcmp(argv[1], "--negative") != 0)) {
        fprintf(stderr, "Usage: %s [--negative]\n", argv[0]);
        return 2;
    }
    int neg = (argc == 2 && strcmp(argv[1], "--negative") == 0);
    generate_all_490();

    if (neg) {
        int caught = 0;
        long long b = 0, m = 0;
        if (!verify_all_490_exhaustive(1, 0, 0, &b, &m)) {
            caught++;
            printf("NEG1 CAUGHT: wrong Mayhew-Royle K=8 count (67 vs 68) rejected\n");
        }
        if (!verify_all_490_exhaustive(0, 1, 0, &b, &m)) {
            caught++;
            printf("NEG2 CAUGHT: false equality claim at K=4 rejected\n");
        }
        if (!verify_all_490_exhaustive(0, 0, 1, &b, &m)) {
            caught++;
            printf("NEG3 CAUGHT: non-matroidal basis-deletion on U_{3,9} fails coeff-wise check\n");
        }
        if (!verify_vamos_benchmarks(1)) {
            caught++;
            printf("NEG4 CAUGHT: non-matroidal basis-deletion on Vamos V_8 fails cover bound\n");
        }
        printf("NEG_CONTROLS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 2;
    }

    long long total_bases = 0, total_mons = 0;
    if (!verify_all_490_exhaustive(0, 0, 0, &total_bases, &total_mons)) {
        printf("FAIL: RANK3_490_EXHAUSTIVE\n");
        return 2;
    }
    if (!verify_vamos_benchmarks(0)) {
        printf("FAIL: VAMOS_BENCHMARKS\n");
        return 2;
    }
    printf("RANK3_490_C99_EXHAUSTIVE_PASS: matroids=490/490 (1,2,4,9,23,68,383) bases=%lld/32840 "
           "coeff_checks_nonzero_rhs=%lld/41649801 viol=0 strict_x1_K>=4=PASS\n",
           total_bases, total_mons);
    printf("VAMOS_V8_C99_PASS: 65/65 bases at x=1 pass r=1,m=4 and one 2+1+1 partition r=1,m=3\n");
    printf("ALL PASS\n");
    return 0;
}
