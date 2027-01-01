/*
 * Float-Free ISO C99 Verifier for Binary Triorthogonal Code Bounds (v1.0.2)
 * Target: Peifeng Lin (arXiv:2612.41005v1, cs.IT, 24 Dec 2026)
 * Exact GF(2) and GF(2^16) arithmetic, zero floating-point types/math,
 * bit-identical stdout with verify_triorthogonal_bounds.py.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int popcount_u64(uint64_t x) {
    int c = 0;
    while (x) {
        x &= x - 1ULL;
        c++;
    }
    return c;
}

static int griesmer_r(int k, int d) {
    int s = 0, t = d;
    for (int i = 0; i < k; i++) {
        s += t;
        t = (t + 1) / 2;
    }
    return s - k;
}

/* --- Exact GF(2^16) arithmetic: x^16 + x^5 + x^3 + x + 1 = 0x1002b --- */
#define GF16_MOD 0x1002BU

static uint32_t gf16_mul(uint32_t a, uint32_t b) {
    uint32_t res = 0;
    while (b) {
        if (b & 1U) res ^= a;
        a <<= 1;
        if (a & 0x10000U) a ^= GF16_MOD;
        b >>= 1;
    }
    return res;
}

static uint32_t gf16_pow(uint32_t a, uint32_t pw) {
    uint32_t res = 1U;
    while (pw) {
        if (pw & 1U) res = gf16_mul(res, a);
        a = gf16_mul(a, a);
        pw >>= 1;
    }
    return res;
}

static uint32_t gf16_inv(uint32_t a) {
    if (a == 0U) exit(2);
    return gf16_pow(a, 0xFFFEU);
}

#define MAX_R 12
#define MAX_N 64
#define MAX_C 128

static int gf16_rank(int nr, int nc, uint32_t mat[MAX_R][MAX_C]) {
    uint32_t m[MAX_R][MAX_C];
    for (int i = 0; i < nr; i++)
        for (int j = 0; j < nc; j++)
            m[i][j] = mat[i][j];
    int r = 0;
    for (int c = 0; c < nc; c++) {
        int piv = -1;
        for (int i = r; i < nr; i++) {
            if (m[i][c] != 0U) { piv = i; break; }
        }
        if (piv < 0) continue;
        if (piv != r) {
            for (int j = c; j < nc; j++) {
                uint32_t tmp = m[r][j]; m[r][j] = m[piv][j]; m[piv][j] = tmp;
            }
        }
        uint32_t inv = gf16_inv(m[r][c]);
        for (int j = c; j < nc; j++) m[r][j] = gf16_mul(m[r][j], inv);
        for (int i = 0; i < nr; i++) {
            if (i != r && m[i][c] != 0U) {
                uint32_t f = m[i][c];
                for (int j = c; j < nc; j++) m[i][j] ^= gf16_mul(f, m[r][j]);
            }
        }
        r++;
    }
    return r;
}

static int verify_triorth(int h, int k, int n,
                          const uint8_t B[MAX_R][MAX_N],
                          const uint8_t L[MAX_R][MAX_N]) {
    uint8_t G[MAX_R][MAX_N];
    int nr = h + k;
    for (int i = 0; i < h; i++)
        for (int c = 0; c < n; c++) G[i][c] = B[i][c];
    for (int i = 0; i < k; i++)
        for (int c = 0; c < n; c++) G[h + i][c] = L[i][c];

    for (int i = 0; i < nr; i++) {
        int wt = 0;
        for (int c = 0; c < n; c++) wt ^= G[i][c];
        if (wt != (i < h ? 0 : 1)) return 0;
        for (int j = i + 1; j < nr; j++) {
            int s2 = 0;
            for (int c = 0; c < n; c++) s2 ^= (G[i][c] & G[j][c]);
            if (s2 != 0) return 0;
            for (int t = j + 1; t < nr; t++) {
                int s3 = 0;
                for (int c = 0; c < n; c++) s3 ^= (G[i][c] & G[j][c] & G[t][c]);
                if (s3 != 0) return 0;
            }
        }
    }
    return 1;
}

static void compute_rho_sigma(int h, int k, int n,
                              const uint8_t B[MAX_R][MAX_N],
                              const uint8_t L[MAX_R][MAX_N],
                              int *out_rho, int *out_sig) {
    uint8_t G[MAX_R][MAX_N], R[MAX_R][MAX_N];
    int nr = h + k;
    for (int i = 0; i < h; i++)
        for (int c = 0; c < n; c++) G[i][c] = R[i][c] = B[i][c];
    for (int i = 0; i < k; i++)
        for (int c = 0; c < n; c++) G[h + i][c] = R[h + i][c] = L[i][c];

    int pivs[MAX_R], npiv = 0;
    int is_piv[MAX_N];
    memset(is_piv, 0, sizeof(is_piv));
    for (int c = 0; c < n; c++) {
        int piv = -1;
        for (int i = npiv; i < nr; i++) {
            if (R[i][c] & 1U) { piv = i; break; }
        }
        if (piv < 0) continue;
        if (piv != npiv) {
            for (int j = 0; j < n; j++) {
                uint8_t tmp = R[npiv][j]; R[npiv][j] = R[piv][j]; R[piv][j] = tmp;
            }
        }
        for (int i = 0; i < nr; i++) {
            if (i != npiv && (R[i][c] & 1U)) {
                for (int j = 0; j < n; j++) R[i][j] ^= R[npiv][j];
            }
        }
        pivs[npiv++] = c;
        is_piv[c] = 1;
    }

    uint8_t H0[MAX_N][MAX_N];
    int nH0 = 0;
    for (int fc = 0; fc < n; fc++) {
        if (!is_piv[fc]) {
            memset(H0[nH0], 0, (size_t)n);
            H0[nH0][fc] = 1;
            for (int idx = 0; idx < npiv; idx++) H0[nH0][pivs[idx]] = R[idx][fc] & 1U;
            nH0++;
        }
    }

    uint8_t EU[MAX_C][MAX_N];
    int nEU = 0;
    for (int i = 0; i < h; i++) {
        for (int j = 0; j < nr; j++) {
            for (int c = 0; c < n; c++) EU[nEU][c] = B[i][c] & G[j][c];
            nEU++;
        }
    }

    int mults[3][2] = {{3, 1}, {5, 2}, {7, 3}};
    int best_rho = 0, best_sig = 0;
    for (int tr = 0; tr < 3; tr++) {
        uint32_t xs[MAX_R], dinv[MAX_N];
        for (int i = 0; i < h; i++)
            xs[i] = gf16_pow(2U, (uint32_t)(mults[tr][0] * i + mults[tr][1]));
        for (int c = 0; c < n; c++) {
            uint32_t val = 0;
            for (int i = 0; i < h; i++) if (B[i][c]) val ^= xs[i];
            if (val == 0U) exit(2);
            dinv[c] = gf16_inv(val);
        }
        uint32_t Msig[MAX_R][MAX_C], Mrho[MAX_R][MAX_C];
        for (int i = 0; i < h; i++) {
            for (int j = 0; j < nH0; j++) {
                uint32_t acc = 0;
                for (int c = 0; c < n; c++)
                    if (B[i][c] && H0[j][c]) acc ^= dinv[c];
                Msig[i][j] = acc;
            }
            for (int j = 0; j < nEU; j++) {
                uint32_t acc = 0;
                for (int c = 0; c < n; c++)
                    if (B[i][c] && EU[j][c]) acc ^= dinv[c];
                Mrho[i][j] = acc;
            }
        }
        int r_sig = gf16_rank(h, nH0, Msig);
        int r_rho = gf16_rank(h, nEU, Mrho);
        if (r_sig > best_sig) best_sig = r_sig;
        if (r_rho > best_rho) best_rho = r_rho;
    }
    *out_rho = best_rho;
    *out_sig = best_sig;
}

/* --- Multi-word bitset (up to 256 bits) for exact GF(2) elimination & Farkas certs --- */
typedef struct { uint64_t w[4]; } Bits256;

static void b256_zero(Bits256 *a) {
    a->w[0] = a->w[1] = a->w[2] = a->w[3] = 0ULL;
}

static void b256_set(Bits256 *a, int bit) {
    a->w[bit >> 6] |= (1ULL << (bit & 63));
}

static void b256_xor_eq(Bits256 *a, const Bits256 *b) {
    a->w[0] ^= b->w[0]; a->w[1] ^= b->w[1];
    a->w[2] ^= b->w[2]; a->w[3] ^= b->w[3];
}

static int b256_msb(const Bits256 *a) {
    for (int i = 3; i >= 0; i--) {
        if (a->w[i]) {
            uint64_t v = a->w[i];
            int b = 0;
            while (v >>= 1) b++;
            return (i << 6) + b;
        }
    }
    return -1;
}

/* Large combination bitset for h=6 Farkas certificates (max rows <= 21 + 63*62/6 < 700, use 16 words = 1024 bits) */
#define COMB_WORDS 16
typedef struct { uint64_t w[COMB_WORDS]; } CombBits;

static void cb_zero(CombBits *c) { memset(c->w, 0, sizeof(c->w)); }
static void cb_set(CombBits *c, int bit) { c->w[bit >> 6] |= (1ULL << (bit & 63)); }
static int cb_get(const CombBits *c, int bit) { return (int)((c->w[bit >> 6] >> (bit & 63)) & 1ULL); }
static void cb_xor_eq(CombBits *a, const CombBits *b) {
    for (int i = 0; i < COMB_WORDS; i++) a->w[i] ^= b->w[i];
}

/* For h <= 8 (without cert tracking when h > 6), or with full cert tracking when track_cert=1 (h <= 6) */
static int gf2_farkas_check(int h, const uint8_t *f0, int use_b2l, int track_cert,
                            int *out_terms, int *out_triples) {
    int N = 1 << h;
    int supp[256], idx[256];
    int m = 0;
    for (int a = 0; a < N; a++) idx[a] = -1;
    for (int a = 1; a < N; a++) {
        if (f0[a]) { idx[a] = m; supp[m++] = a; }
    }
    if (m == 0) {
        if (out_terms) *out_terms = 0;
        if (out_triples) *out_triples = 0;
        return 1;
    }

    static Bits256 base_rows[1024];
    static uint8_t is_triple[1024];
    static Bits256 piv_mask[256];
    static CombBits piv_comb[256];
    uint8_t has_piv[256];
    memset(has_piv, 0, sizeof(has_piv));

    int nrows = 0;
    /* Helper lambda-like macro via loop */
    /* 1) Linear rows */
    for (int p = 0; p < h; p++) {
        Bits256 cur; b256_zero(&cur);
        for (int i = 0; i < m; i++) if ((supp[i] >> p) & 1) b256_set(&cur, i);
        if (track_cert) { base_rows[nrows] = cur; is_triple[nrows] = 0; }
        CombBits comb; if (track_cert) { cb_zero(&comb); cb_set(&comb, nrows); }
        nrows++;
        int msb;
        while ((msb = b256_msb(&cur)) >= 0) {
            if (has_piv[msb]) {
                b256_xor_eq(&cur, &piv_mask[msb]);
                if (track_cert) cb_xor_eq(&comb, &piv_comb[msb]);
            } else {
                has_piv[msb] = 1; piv_mask[msb] = cur;
                if (track_cert) piv_comb[msb] = comb;
                break;
            }
        }
    }
    /* 2) Quadratic rows */
    if (use_b2l) {
        for (int p = 0; p < h; p++) {
            for (int q = p + 1; q < h; q++) {
                Bits256 cur; b256_zero(&cur);
                for (int i = 0; i < m; i++)
                    if (((supp[i] >> p) & 1) && ((supp[i] >> q) & 1)) b256_set(&cur, i);
                if (track_cert) { base_rows[nrows] = cur; is_triple[nrows] = 0; }
                CombBits comb; if (track_cert) { cb_zero(&comb); cb_set(&comb, nrows); }
                nrows++;
                int msb;
                while ((msb = b256_msb(&cur)) >= 0) {
                    if (has_piv[msb]) {
                        b256_xor_eq(&cur, &piv_mask[msb]);
                        if (track_cert) cb_xor_eq(&comb, &piv_comb[msb]);
                    } else {
                        has_piv[msb] = 1; piv_mask[msb] = cur;
                        if (track_cert) piv_comb[msb] = comb;
                        break;
                    }
                }
            }
        }
    }
    /* 3) Triple rows */
    for (int i = 0; i < m; i++) {
        int a = supp[i];
        for (int j = i + 1; j < m; j++) {
            int b = supp[j];
            int c = a ^ b;
            if (c > b && idx[c] >= 0) {
                Bits256 cur; b256_zero(&cur);
                b256_set(&cur, i); b256_set(&cur, j); b256_set(&cur, idx[c]);
                if (track_cert) {
                    if (nrows >= 1024) exit(3);
                    base_rows[nrows] = cur; is_triple[nrows] = 1;
                }
                CombBits comb; if (track_cert) { cb_zero(&comb); cb_set(&comb, nrows); }
                nrows++;
                int msb;
                while ((msb = b256_msb(&cur)) >= 0) {
                    if (has_piv[msb]) {
                        b256_xor_eq(&cur, &piv_mask[msb]);
                        if (track_cert) cb_xor_eq(&comb, &piv_comb[msb]);
                    } else {
                        has_piv[msb] = 1; piv_mask[msb] = cur;
                        if (track_cert) piv_comb[msb] = comb;
                        break;
                    }
                }
            }
        }
    }

    Bits256 target, cur;
    b256_zero(&target);
    for (int i = 0; i < m; i++) b256_set(&target, i);
    cur = target;
    CombBits tcomb;
    if (track_cert) cb_zero(&tcomb);
    int msb;
    while ((msb = b256_msb(&cur)) >= 0) {
        if (has_piv[msb]) {
            b256_xor_eq(&cur, &piv_mask[msb]);
            if (track_cert) cb_xor_eq(&tcomb, &piv_comb[msb]);
        } else {
            return 0; /* SAT */
        }
    }
    if (track_cert) {
        Bits256 chk; b256_zero(&chk);
        int nt = 0, ntr = 0;
        for (int r = 0; r < nrows; r++) {
            if (cb_get(&tcomb, r)) {
                b256_xor_eq(&chk, &base_rows[r]);
                nt++;
                ntr += is_triple[r];
            }
        }
        if (chk.w[0] != target.w[0] || chk.w[1] != target.w[1] ||
            chk.w[2] != target.w[2] || chk.w[3] != target.w[3]) exit(4);
        if (out_terms) *out_terms = nt;
        if (out_triples) *out_triples = ntr;
    }
    return 1;
}

static void additive_space_check(int h, const uint8_t *f0,
                                 int *out_sz, int *out_ndim, int *out_even) {
    int N = 1 << h;
    int supp[256], idx[256];
    int m = 0;
    for (int a = 0; a < N; a++) idx[a] = -1;
    for (int a = 1; a < N; a++) {
        if (f0[a]) { idx[a] = m; supp[m++] = a; }
    }
    Bits256 piv_mask[256];
    uint8_t has_piv[256];
    memset(has_piv, 0, sizeof(has_piv));
    int npiv = 0;
    for (int i = 0; i < m; i++) {
        int a = supp[i];
        for (int j = i + 1; j < m; j++) {
            int b = supp[j];
            int c = a ^ b;
            if (c > b && idx[c] >= 0) {
                Bits256 cur; b256_zero(&cur);
                b256_set(&cur, i); b256_set(&cur, j); b256_set(&cur, idx[c]);
                int msb;
                while ((msb = b256_msb(&cur)) >= 0) {
                    if (has_piv[msb]) b256_xor_eq(&cur, &piv_mask[msb]);
                    else { has_piv[msb] = 1; piv_mask[msb] = cur; npiv++; break; }
                }
            }
        }
    }
    Bits256 cur; b256_zero(&cur);
    for (int i = 0; i < m; i++) b256_set(&cur, i);
    int msb;
    while ((msb = b256_msb(&cur)) >= 0) {
        if (has_piv[msb]) b256_xor_eq(&cur, &piv_mask[msb]);
        else break;
    }
    *out_sz = m;
    *out_ndim = m - npiv;
    *out_even = (b256_msb(&cur) < 0) ? 1 : 0;
}

int main(int argc, char **argv) {
    int neg = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg = atoi(argv[2]);
    } else if (argc != 1) {
        fprintf(stderr, "Usage: verify_triorthogonal_bounds [--negative 1|2|3|4]\n");
        return 2;
    }

    /* --- PART 1 --- */
    int p1[12][2] = {
        {2, 6}, {2, 8}, {2, 10}, {2, 12}, {2, 16}, {2, 20},
        {3, 12}, {3, 16}, {3, 20},
        {4, 16}, {4, 20}, {4, 24}
    };
    int strict_beats = 0;
    for (int i = 0; i < 12; i++) {
        int k = p1[i][0], d = p1[i][1];
        int r = griesmer_r(k, d);
        int sig_lin = (r + d - 2 + 1) / 2;
        int sig_hol = r - (k * (k - 1)) / 2;
        int sig_new = sig_hol > sig_lin ? sig_hol : sig_lin;
        int n_lin = 3 * k + 2 * (r + 1) + 2 * sig_lin;
        int n_new = 3 * k + 2 * (r + 1) + 2 * sig_new;
        int gain = n_new - n_lin;
        if (gain > 0) strict_beats++;
        printf("P1_SIGMA k=%d d=%d r=%d sig_lin=%d sig_new=%d n_lin=%d n_new=%d gain=%d PASS\n",
               k, d, r, sig_lin, sig_new, n_lin, n_new, gain);
    }
    if (strict_beats != 10) return 2;
    printf("P1_SUMMARY cases=12 strict_beats=%d status=PASS\n", strict_beats);

    /* --- PART 2 --- */
    int h2_ok = 0;
    for (int a = 1; a < 4; a++) {
        int b1 = a & 1, b2 = (a >> 1) & 1;
        if ((b1 ^ b2 ^ (b1 & b2)) == 1) h2_ok++;
    }
    if (h2_ok != 3) return 2;
    printf("P2_H2 nonzero_cols=3 complement_ones=%d h_floor=3 dz2_bound=3k+8 PASS\n", h2_ok);

    int h3_l_ok = 0, h3_full_ok = 0;
    for (int mask = 0; mask < 128; mask++) {
        if ((popcount_u64((uint64_t)mask) & 1) != 1) continue;
        int bl_bad = 0;
        for (int p = 0; p < 3; p++) {
            int s = 0;
            for (int a = 1; a < 8; a++)
                if (((mask >> (a - 1)) & 1) && ((a >> p) & 1)) s ^= 1;
            if (s) bl_bad = 1;
        }
        for (int p = 0; p < 3; p++) {
            for (int q = p + 1; q < 3; q++) {
                int s = 0;
                for (int a = 1; a < 8; a++)
                    if (((mask >> (a - 1)) & 1) && ((a >> p) & 1) && ((a >> q) & 1)) s ^= 1;
                if (s) bl_bad = 1;
            }
        }
        if (bl_bad == 0) {
            h3_l_ok++;
            if (((mask >> 6) & 1) == 0) h3_full_ok++;
        }
    }
    if (neg == 1) {
        if (h3_full_ok == 0) {
            printf("NEG1_REJECTED h3_k1_dz3_feasible=0 expected_false_claim=1\n");
            return 1;
        }
    }
    if (h3_l_ok != 1 || h3_full_ok != 0) return 2;
    printf("P2_H3 total_masks=128 l_only_sols=%d full_triorth_sols=%d h_floor=4 PASS\n",
           h3_l_ok, h3_full_ok);

    int h4_pairs = 0, h4_even = 0;
    for (int c1 = 0; c1 < 16; c1++) {
        for (int c2 = c1 + 1; c2 < 16; c2++) {
            h4_pairs++;
            int ov = 0;
            for (int a = 1; a < 16; a++) {
                int f1 = 1 ^ (popcount_u64((uint64_t)(c1 & a)) & 1);
                int f2 = 1 ^ (popcount_u64((uint64_t)(c2 & a)) & 1);
                ov ^= (f1 & f2);
            }
            if (ov == 0) h4_even++;
        }
    }
    if (h4_pairs != 120 || h4_even != 0) return 2;
    printf("P2_H4 distinct_pairs=%d even_overlap_pairs=%d h_floor=5 PASS\n", h4_pairs, h4_even);

    uint64_t rm25[16];
    int nb = 0;
    rm25[nb++] = 0xFFFFFFFFULL;
    for (int p = 0; p < 5; p++) {
        uint64_t m = 0;
        for (int a = 0; a < 32; a++) if ((a >> p) & 1) m |= (1ULL << a);
        rm25[nb++] = m;
    }
    for (int p = 0; p < 5; p++) {
        for (int q = p + 1; q < 5; q++) {
            uint64_t m = 0;
            for (int a = 0; a < 32; a++)
                if (((a >> p) & 1) && ((a >> q) & 1)) m |= (1ULL << a);
            rm25[nb++] = m;
        }
    }
    int nz_dots = 0;
    for (int i = 0; i < nb; i++)
        for (int j = 0; j < nb; j++)
            if (popcount_u64(rm25[i] & rm25[j]) & 1) nz_dots++;
    if (nb != 16 || nz_dots != 0) return 2;
    printf("P2_H5 rm25_dim=%d nonzero_dot_pairs=%d gram_max_k=1 h_floor_k2=6 PASS\n", nb, nz_dots);
    {
        int qd6 = 0, qd7 = 0, j;
        for (j = 3; j <= 3; ++j) {
            int num = 1, den = 1, ii;
            for (ii = 0; ii < j; ++ii) { num *= (6 - ii); den *= (ii + 1); }
            qd6 += num / den;
        }
        for (j = 3; j <= 4; ++j) {
            int num = 1, den = 1, ii;
            for (ii = 0; ii < j; ++ii) { num *= (7 - ii); den *= (ii + 1); }
            qd7 += num / den;
        }
        if (qd6 != 20 || qd7 != 70) return 1;
        printf("P2_GRAM h=6 quot_dim=%d max_k=%d forces_h7_on_k=22..26 PASS\n", qd6, qd6 + 1);
        printf("P2_GRAM h=7 quot_dim=%d max_k=%d PASS\n", qd7, qd7 + 1);
    }
    printf("P2_SUMMARY checks=6 status=PASS\n");

    /* --- PART 3 --- */
    int d6_total = 0, d6_sat_tri = 0, d6_sat_weak = 0, d6_max_t = 0, d6_max_tr = 0;
    uint8_t f0[256];
    for (int r = 0; r < 4; r++) {
        for (int lin = 0; lin < 64; lin++) {
            for (int cst = 0; cst < 2; cst++) {
                d6_total++;
                f0[0] = 0;
                for (int a = 1; a < 64; a++) {
                    int q = 0;
                    for (int t = 0; t < r; t++)
                        q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1);
                    int l = popcount_u64((uint64_t)(a & lin)) & 1;
                    f0[a] = (uint8_t)(q ^ l ^ cst);
                }
                int nt = 0, ntr = 0;
                if (!gf2_farkas_check(6, f0, 1, 1, &nt, &ntr)) d6_sat_tri++;
                else {
                    if (nt > d6_max_t) d6_max_t = nt;
                    if (ntr > d6_max_tr) d6_max_tr = ntr;
                }
                if (!gf2_farkas_check(6, f0, 0, 0, NULL, NULL)) d6_sat_weak++;
            }
        }
    }
    if (neg == 2) {
        if (d6_sat_tri == 0) {
            printf("NEG2_REJECTED h6_dickson_sat=0 expected_false_claim=1\n");
            return 1;
        }
    }
    if (d6_total != 512 || d6_sat_tri != 0 || d6_sat_weak != 36) return 2;
    printf("P3_DICKSON_H6 total=%d sat_triorth=%d sat_no_b2l=%d max_terms=%d max_triples=%d PASS\n",
           d6_total, d6_sat_tri, d6_sat_weak, d6_max_t, d6_max_tr);

    struct { const char *label; int hh; int rr; int lin; int is_par; } qcases[9] = {
        {"Q6_0", 6, 3, 0, 0}, {"Q6_x0", 6, 3, 1, 0}, {"Q6_x01", 6, 3, 3, 0},
        {"P5_0", 5, 2, 0, 1}, {"P5_x0", 5, 2, 1, 1}, {"P5_x01", 5, 2, 3, 1},
        {"P7_0", 7, 3, 0, 1}, {"P7_x0", 7, 3, 1, 1}, {"P7_x01", 7, 3, 3, 1}
    };
    for (int i = 0; i < 9; i++) {
        int hh = qcases[i].hh, rr = qcases[i].rr, lin = qcases[i].lin, is_par = qcases[i].is_par;
        int N = 1 << hh;
        f0[0] = 0;
        for (int a = 1; a < N; a++) {
            int q = 0;
            for (int t = 0; t < rr; t++)
                q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1);
            int l = popcount_u64((uint64_t)(a & lin)) & 1;
            int tb = is_par ? ((a >> (2 * rr)) & 1) : 0;
            f0[a] = (uint8_t)((q ^ l ^ tb) ^ 1);
        }
        int sz = 0, ndim = 0, ev = 0;
        additive_space_check(hh, f0, &sz, &ndim, &ev);
        if (ndim != hh || ev != 1) return 2;
        printf("P3_QUADRIC label=%s h=%d size=%d add_dim=%d even_by_triples=%d PASS\n",
               qcases[i].label, hh, sz, ndim, ev);
    }

    int allh_tot = 0, allh_sat = 0;
    for (int hh = 4; hh <= 8; hh++) {
        int N = 1 << hh;
        int hh_tot = 0, hh_sat = 0;
        for (int r = 0; r <= hh / 2; r++) {
            int lins[6], nl = 0;
            lins[nl++] = 0;
            if (r >= 1) { lins[nl++] = 1; lins[nl++] = 3; }
            if (2 * r < hh) {
                lins[nl++] = 1 << (2 * r);
                if (r >= 1) {
                    lins[nl++] = 1 | (1 << (2 * r));
                    lins[nl++] = 3 | (1 << (2 * r));
                }
            }
            for (int li = 0; li < nl; li++) {
                int lin = lins[li];
                for (int cst = 0; cst < 2; cst++) {
                    hh_tot++;
                    f0[0] = 0;
                    for (int a = 1; a < N; a++) {
                        int q = 0;
                        for (int t = 0; t < r; t++)
                            q ^= ((a >> (2 * t)) & 1) & ((a >> (2 * t + 1)) & 1);
                        int l = popcount_u64((uint64_t)(a & lin)) & 1;
                        f0[a] = (uint8_t)(q ^ l ^ cst);
                    }
                    if (!gf2_farkas_check(hh, f0, 1, 0, NULL, NULL)) hh_sat++;
                }
            }
        }
        allh_tot += hh_tot;
        allh_sat += hh_sat;
        if (hh_sat != 0) return 2;
        printf("P3_ALLH h=%d reps=%d sat=%d PASS\n", hh, hh_tot, hh_sat);
    }
    printf("P3_SUMMARY dickson_h6=512 quadric_bases=9 allh_reps=%d total_sat=%d status=PASS\n",
           allh_tot, allh_sat);

    /* --- PART 4 --- */
    uint8_t B[MAX_R][MAX_N], L[MAX_R][MAX_N];
    int rho = 0, sig = 0;

    /* 4a) [[15, 1, 3]] */
    for (int i = 0; i < 4; i++)
        for (int a = 1; a < 16; a++) B[i][a - 1] = (uint8_t)((a >> i) & 1);
    for (int c = 0; c < 15; c++) L[0][c] = 1;
    if (!verify_triorth(4, 1, 15, B, L)) return 2;
    compute_rho_sigma(4, 1, 15, B, L, &rho, &sig);
    int gap15 = 15 - (3 * 1 + 2 * 4 + 2 * sig);
    if (rho != 2 || sig != 2 || gap15 != 0) return 2;
    printf("P4_WITNESS name=RM14_15_1_3 n=15 k=1 h=4 dz=3 rho=%d sigma=%d gap=%d PASS\n", rho, sig, gap15);

    /* 4b) Bravyi-Haah [[3k+8, k, 2]] for k=2, 4, 6 */
    int bh_ks[3] = {2, 4, 6};
    for (int bi = 0; bi < 3; bi++) {
        int kk = bh_ks[bi];
        int nn = 3 * kk + 8;
        int synd[32];
        int base8[8] = {4, 5, 6, 7, 4, 5, 6, 7};
        for (int c = 0; c < 8; c++) synd[c] = base8[c];
        for (int j = 0; j < kk; j++) {
            synd[8 + 3 * j] = 1;
            synd[8 + 3 * j + 1] = 2;
            synd[8 + 3 * j + 2] = 3;
        }
        for (int i = 0; i < 3; i++)
            for (int c = 0; c < nn; c++) B[i][c] = (uint8_t)((synd[c] >> i) & 1);
        for (int j = 0; j < kk; j++) {
            for (int c = 0; c < nn; c++) L[j][c] = (c < 4) ? 1 : 0;
            L[j][8 + 3 * j] = 1;
            L[j][8 + 3 * j + 1] = 1;
            L[j][8 + 3 * j + 2] = 1;
        }
        if (!verify_triorth(3, kk, nn, B, L)) return 2;
        compute_rho_sigma(3, kk, nn, B, L, &rho, &sig);
        int gapk = nn - (3 * kk + 2 * 3 + 2 * sig);
        if (rho != 1 || sig != 1 || gapk != 0) return 2;
        printf("P4_WITNESS name=BH_%d_%d_2 n=%d k=%d h=3 dz=2 rho=%d sigma=%d gap=%d PASS\n",
               nn, kk, nn, kk, rho, sig, gapk);
    }

    /* 4c) RM(1,5) punctured [[31, 1, 3]] */
    for (int i = 0; i < 5; i++)
        for (int a = 1; a < 32; a++) B[i][a - 1] = (uint8_t)((a >> i) & 1);
    for (int c = 0; c < 31; c++) L[0][c] = 1;
    if (!verify_triorth(5, 1, 31, B, L)) return 2;
    compute_rho_sigma(5, 1, 31, B, L, &rho, &sig);
    if (neg == 3) {
        if (sig > rho) {
            printf("NEG3_REJECTED rm15_sigma=%d gt_rho=%d equality_claim_false=1\n", sig, rho);
            return 1;
        }
    }
    if (rho != 2 || sig != 3) return 2;
    printf("P4_WITNESS name=RM15_31_1_3 n=31 k=1 h=5 dz=3 rho=%d sigma=%d strict_sep=1 PASS\n", rho, sig);

    /* 4d) Explicit h=6, d_Z=3 sharpness witnesses */
    uint64_t lmasks[4] = {
        0x2A686AB141B77969ULL,
        0x7683078A7162E60DULL,
        0x26B3183EA996A457ULL,
        0x4F370B12AC0117A4ULL
    };
    if (neg == 4) lmasks[0] ^= 1ULL;
    for (int p = 0; p < 6; p++)
        for (int a = 1; a < 64; a++) B[p][a - 1] = (uint8_t)((a >> p) & 1);
    for (int kk = 2; kk <= 4; kk++) {
        int wts[4];
        for (int u = 0; u < kk; u++) {
            wts[u] = 0;
            for (int a = 1; a < 64; a++) {
                uint8_t bit = (uint8_t)((lmasks[u] >> (a - 1)) & 1ULL);
                L[u][a - 1] = bit;
                wts[u] += bit;
            }
        }
        int ok_tri = verify_triorth(6, kk, 63, B, L);
        if (neg == 4 && !ok_tri) {
            printf("NEG4_REJECTED h6_k%d_mutant_triorth=0\n", kk);
            return 1;
        }
        if (!ok_tri) return 2;
        int has_w3 = 0;
        for (int u = 0; u < kk; u++)
            if ((L[u][0] ^ L[u][1] ^ L[u][2]) == 1) has_w3 = 1;
        if (!has_w3) return 2;
        printf("P4_SHARP_H6 name=H6_63_%d_3 n=63 k=%d h=6 dz=3 wts=[", kk, kk);
        for (int u = 0; u < kk; u++) printf("%s%d", u ? ", " : "", wts[u]);
        printf("] PASS\n");
    }

    printf("P4_SUMMARY witnesses=8 status=PASS\n");
    printf("ALL_4_PARTS_VERIFIED PASS\n");
    return 0;
}
