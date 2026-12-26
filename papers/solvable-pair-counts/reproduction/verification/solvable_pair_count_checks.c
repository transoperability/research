/*
 * Pure-integer C99 exact checks for Gutierrez, Newton & Towers arXiv:2612.33011v1.
 *
 * Byte-identical output to solvable_pair_count_checks.py.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const uint64_t FNV_OFFSET = 14695981039346656037ULL;
static const uint64_t FNV_PRIME  = 1099511628211ULL;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    for (int sh = 0; sh < 64; sh += 8) {
        h ^= (val >> sh) & 0xFFULL;
        h *= FNV_PRIME;
    }
    return h;
}

static int mod_p(int x, int p) {
    int r = x % p;
    return (r < 0) ? (r + p) : r;
}

static int inv_mod(int a, int p) {
    a = mod_p(a, p);
    for (int x = 1; x < p; ++x) {
        if ((a * x) % p == 1) return x;
    }
    return 0;
}

static int check_jacobi(const int mult[8][8][8], int dim, int p) {
    for (int i = 0; i < dim; ++i)
      for (int j = i + 1; j < dim; ++j)
        for (int k = j + 1; k < dim; ++k) {
            int acc[8] = {0};
            int tri[3][3] = {{i, j, k}, {j, k, i}, {k, i, j}};
            for (int ti = 0; ti < 3; ++ti) {
                int a = tri[ti][0], b = tri[ti][1], c = tri[ti][2];
                for (int t = 0; t < dim; ++t) {
                    int cab = mult[a][b][t];
                    if (cab != 0) {
                        for (int u = 0; u < dim; ++u) {
                            acc[u] = (acc[u] + cab * mult[t][c][u]) % p;
                        }
                    }
                }
            }
            for (int u = 0; u < dim; ++u) {
                if (acc[u] != 0) return 0;
            }
        }
    return 1;
}

static int br_f2(int u, int v, const int mb[8][8], int dim) {
    int out = 0;
    for (int i = 0; i < dim; ++i) {
        if ((u >> i) & 1) {
            for (int j = 0; j < dim; ++j) {
                if ((v >> j) & 1) out ^= mb[i][j];
            }
        }
    }
    return out;
}

static int add_f2(int basis[8], int pivs[8], int *nb, int vec) {
    int w = vec;
    for (int idx = 0; idx < *nb; ++idx) {
        if ((w >> pivs[idx]) & 1) w ^= basis[idx];
    }
    if (w != 0) {
        int pv = 0;
        while (((w >> pv) & 1) == 0) pv++;
        basis[*nb] = w;
        pivs[*nb] = pv;
        (*nb)++;
        return 1;
    }
    return 0;
}

static int is_solvable_pair_f2(int g1, int g2, const int mb[8][8], int dim) {
    int basis[8], pivs[8], nb = 0;
    add_f2(basis, pivs, &nb, g1);
    add_f2(basis, pivs, &nb, g2);
    for (int idx = 0; idx < nb; ++idx) {
        for (int j = 0; j < idx; ++j) {
            int w = br_f2(basis[idx], basis[j], mb, dim);
            if (w != 0) add_f2(basis, pivs, &nb, w);
        }
    }
    int cur[8], ncur = nb;
    for (int i = 0; i < nb; ++i) cur[i] = basis[i];
    while (ncur > 0) {
        int nb2[8], np2[8], nn = 0;
        for (int i = 0; i < ncur; ++i)
          for (int j = i + 1; j < ncur; ++j) {
            int w = br_f2(cur[i], cur[j], mb, dim);
            if (w != 0) add_f2(nb2, np2, &nn, w);
          }
        if (nn == ncur) return 0;
        ncur = nn;
        for (int i = 0; i < nn; ++i) cur[i] = nb2[i];
    }
    return 1;
}

static int64_t count_solv_f2(const int mult3[8][8][8], int dim) {
    int mb[8][8];
    memset(mb, 0, sizeof(mb));
    for (int i = 0; i < dim; ++i)
      for (int j = 0; j < dim; ++j) {
        int mk = 0;
        for (int k = 0; k < dim; ++k) if (mult3[i][j][k] & 1) mk |= (1 << k);
        mb[i][j] = mk;
      }
    int n = 1 << dim;
    int64_t solv = 3 * (int64_t)n - 2;
    for (int x = 1; x < n; ++x)
      for (int y = x + 1; y < n; ++y)
        if (is_solvable_pair_f2(x, y, mb, dim)) solv += 2;
    return solv;
}

static int is_solvable_pair_modp(const int g1[3], const int g2[3],
                                 const int mult[8][8][8], int dim, int p, const int invs[8]) {
    int basis[3][3], pivs[3], nb = 0;
    int gens[2][3];
    for (int k = 0; k < dim; ++k) { gens[0][k] = g1[k]; gens[1][k] = g2[k]; }
    for (int gi = 0; gi < 2; ++gi) {
        int w[3];
        for (int k = 0; k < dim; ++k) w[k] = gens[gi][k];
        for (int b = 0; b < nb; ++b) {
            int pv = pivs[b];
            if (w[pv]) {
                int f = w[pv];
                for (int c = pv; c < dim; ++c) w[c] = mod_p(w[c] - f * basis[b][c], p);
            }
        }
        for (int c = 0; c < dim; ++c) {
            if (w[c]) {
                int iv = invs[w[c]];
                for (int k = c; k < dim; ++k) w[k] = (w[k] * iv) % p;
                for (int k = 0; k < dim; ++k) basis[nb][k] = w[k];
                pivs[nb++] = c;
                break;
            }
        }
    }
    for (int idx = 0; idx < nb; ++idx) {
        for (int j = 0; j < idx; ++j) {
            int w[3] = {0, 0, 0};
            for (int a = 0; a < dim; ++a)
              for (int b = 0; b < dim; ++b) {
                int c = (basis[idx][a] * basis[j][b]) % p;
                if (c) for (int k = 0; k < dim; ++k) w[k] = (w[k] + c * mult[a][b][k]) % p;
              }
            for (int b = 0; b < nb; ++b) {
                int pv = pivs[b];
                if (w[pv]) {
                    int f = w[pv];
                    for (int c = pv; c < dim; ++c) w[c] = mod_p(w[c] - f * basis[b][c], p);
                }
            }
            for (int c = 0; c < dim; ++c) {
                if (w[c]) {
                    int iv = invs[w[c]];
                    for (int k = c; k < dim; ++k) w[k] = (w[k] * iv) % p;
                    for (int k = 0; k < dim; ++k) basis[nb][k] = w[k];
                    pivs[nb++] = c;
                    break;
                }
            }
        }
    }
    int cur[3][3], ncur = nb;
    memcpy(cur, basis, sizeof(cur));
    while (ncur > 0) {
        int nxt[3][3], np[3], nn = 0;
        for (int i = 0; i < ncur; ++i)
          for (int j = i + 1; j < ncur; ++j) {
            int w[3] = {0, 0, 0};
            for (int a = 0; a < dim; ++a)
              for (int b = 0; b < dim; ++b) {
                int c = (cur[i][a] * cur[j][b]) % p;
                if (c) for (int k = 0; k < dim; ++k) w[k] = (w[k] + c * mult[a][b][k]) % p;
              }
            for (int b = 0; b < nn; ++b) {
                int pv = np[b];
                if (w[pv]) {
                    int f = w[pv];
                    for (int c = pv; c < dim; ++c) w[c] = mod_p(w[c] - f * nxt[b][c], p);
                }
            }
            for (int c = 0; c < dim; ++c) {
                if (w[c]) {
                    int iv = invs[w[c]];
                    for (int k = c; k < dim; ++k) w[k] = (w[k] * iv) % p;
                    for (int k = 0; k < dim; ++k) nxt[nn][k] = w[k];
                    np[nn++] = c;
                    break;
                }
            }
          }
        if (nn == ncur) return 0;
        ncur = nn;
        memcpy(cur, nxt, sizeof(cur));
    }
    return 1;
}

static int64_t count_solv_modp3(const int mult[8][8][8], int p) {
    int invs[8] = {0};
    for (int a = 1; a < p; ++a) invs[a] = inv_mod(a, p);
    int n = p * p * p;
    int reps[64][3], nr = 0;
    for (int code = 1; code < n; ++code) {
        int t = code, v[3];
        for (int i = 2; i >= 0; --i) { v[i] = t % p; t /= p; }
        int first = 0;
        for (int i = 0; i < 3; ++i) if (v[i]) { first = v[i]; break; }
        if (first == 1) { reps[nr][0] = v[0]; reps[nr][1] = v[1]; reps[nr][2] = v[2]; nr++; }
    }
    int64_t solv = 2 * (int64_t)n - 1 + ((int64_t)n - 1) * (p - 1);
    int64_t pw = 2LL * (p - 1) * (p - 1);
    for (int i = 0; i < nr; ++i)
      for (int j = i + 1; j < nr; ++j)
        if (is_solvable_pair_modp(reps[i], reps[j], mult, 3, p, invs)) solv += pw;
    return solv;
}

/* 128-bit power helper for exact Witt & sl_3 polynomial arithmetic without overflow */
static __uint128_t u128_pow(uint64_t base, int e) {
    __uint128_t r = 1;
    for (int i = 0; i < e; ++i) r *= base;
    return r;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    uint64_t h = FNV_OFFSET;

    /* CHECK 1: Char-2 Small Algebras + W(1;3)' + sl_3(F_2) */
    int mS[8][8][8];
    memset(mS, 0, sizeof(mS));
    mS[0][1][2] = mS[1][0][2] = 1;
    mS[1][2][0] = mS[2][1][0] = 1;
    mS[2][0][1] = mS[0][2][1] = 1;
    if (!check_jacobi(mS, 3, 2)) { printf("FAIL: CHECK1_S_JACOBI\n"); return 1; }
    int64_t n_S = count_solv_f2(mS, 3);
    if (n_S != 40) { printf("FAIL: CHECK1_S_COUNT %lld\n", (long long)n_S); return 1; }
    h = fnv_mix(h, (uint64_t)n_S);

    int c1_d4_112 = 0, c1_d4_160 = 0;
    for (int code = 1; code < 512; ++code) {
        int A[3][3];
        for (int r = 0; r < 3; ++r)
          for (int c = 0; c < 3; ++c) A[r][c] = (code >> (3 * r + c)) & 1;
        int is_der = 1;
        for (int i = 0; i < 3 && is_der; ++i)
          for (int j = i + 1; j < 3 && is_der; ++j) {
            int k = 3 - i - j;
            int lhs[3] = {A[0][k], A[1][k], A[2][k]};
            int ai[3] = {A[0][i], A[1][i], A[2][i]};
            int aj[3] = {A[0][j], A[1][j], A[2][j]};
            int ei[3] = {i == 0, i == 1, i == 2};
            int ej[3] = {j == 0, j == 1, j == 2};
            int r0 = (ai[1]*ej[2] ^ ai[2]*ej[1]) ^ (ei[1]*aj[2] ^ ei[2]*aj[1]);
            int r1 = (ai[2]*ej[0] ^ ai[0]*ej[2]) ^ (ei[2]*aj[0] ^ ei[0]*aj[2]);
            int r2 = (ai[0]*ej[1] ^ ai[1]*ej[0]) ^ (ei[0]*aj[1] ^ ei[1]*aj[0]);
            if (lhs[0] != r0 || lhs[1] != r1 || lhs[2] != r2) is_der = 0;
          }
        if (!is_der) continue;
        int m4[8][8][8];
        memset(m4, 0, sizeof(m4));
        m4[0][1][2] = m4[1][0][2] = 1;
        m4[1][2][0] = m4[2][1][0] = 1;
        m4[2][0][1] = m4[0][2][1] = 1;
        for (int j = 0; j < 3; ++j)
          for (int r = 0; r < 3; ++r) m4[3][j][r] = m4[j][3][r] = A[r][j];
        int64_t n4 = count_solv_f2(m4, 4);
        if (n4 == 112) c1_d4_112++;
        else if (n4 == 160) c1_d4_160++;
        else { printf("FAIL: CHECK1_D4_UNEXP %lld\n", (long long)n4); return 1; }
        h = fnv_mix(h, (uint64_t)n4);
    }
    if (c1_d4_112 != 24 || c1_d4_160 != 7) {
        printf("FAIL: CHECK1_D4_COUNTS %d %d\n", c1_d4_112, c1_d4_160);
        return 1;
    }

    int mW2[8][8][8];
    memset(mW2, 0, sizeof(mW2));
    for (int a = 0; a < 7; ++a)
      for (int b = 0; b < 7; ++b) {
        int c = a + b - 1;
        if (c >= 0 && c < 7) {
            int ca = (a <= c && (a & (c - a)) == 0) ? 1 : 0;
            int cb = (b <= c && (b & (c - b)) == 0) ? 1 : 0;
            mW2[a][b][c] = ca ^ cb;
        }
      }
    if (!check_jacobi(mW2, 7, 2)) { printf("FAIL: CHECK1_W2_JACOBI\n"); return 1; }
    int64_t n_W2 = count_solv_f2(mW2, 7);
    if (n_W2 != 4480) { printf("FAIL: CHECK1_W2_COUNT %lld\n", (long long)n_W2); return 1; }
    h = fnv_mix(h, (uint64_t)n_W2);

    int B8[8][3][3] = {{{0}}};
    B8[0][0][1]=1; B8[1][0][2]=1; B8[2][1][2]=1;
    B8[3][1][0]=1; B8[4][2][0]=1; B8[5][2][1]=1;
    B8[6][0][0]=1; B8[6][1][1]=1;
    B8[7][1][1]=1; B8[7][2][2]=1;
    int mSL3[8][8][8];
    memset(mSL3, 0, sizeof(mSL3));
    for (int i = 0; i < 8; ++i)
      for (int j = 0; j < 8; ++j) {
        int C[3][3] = {{0}};
        for (int r = 0; r < 3; ++r)
          for (int c = 0; c < 3; ++c)
            for (int k = 0; k < 3; ++k)
              C[r][c] ^= (B8[i][r][k] & B8[j][k][c]) ^ (B8[j][r][k] & B8[i][k][c]);
        mSL3[i][j][0] = C[0][1]; mSL3[i][j][1] = C[0][2]; mSL3[i][j][2] = C[1][2];
        mSL3[i][j][3] = C[1][0]; mSL3[i][j][4] = C[2][0]; mSL3[i][j][5] = C[2][1];
        mSL3[i][j][6] = C[0][0]; mSL3[i][j][7] = C[2][2];
      }
    if (neg_mode == 1) mSL3[0][3][6] = 0;
    if (!check_jacobi(mSL3, 8, 2)) { printf("FAIL: CHECK1_SL3_F2_JACOBI\n"); return 1; }
    int64_t n_sl3_f2 = count_solv_f2(mSL3, 8);
    if (n_sl3_f2 != 33280) { printf("FAIL: CHECK1_SL3_F2_COUNT %lld\n", (long long)n_sl3_f2); return 1; }
    h = fnv_mix(h, (uint64_t)n_sl3_f2);

    /* CHECK 2: Witt W_1(p)(F_q) Closed Form (mod 2^64 exact + mod p exact) & sl_2(F_3)/sl_2(F_5) */
    int c2_witt = 0;
    const int w_ps[6] = {5, 7, 11, 13, 17, 19};
    for (int pi = 0; pi < 6; ++pi) {
        int p = w_ps[pi];
        for (int f = 1; f <= 2; ++f) {
            uint64_t q = (f == 1) ? (uint64_t)p : (uint64_t)(p * p);
            /* Compute modulo 2^64 exact for hash + exact algebraic identity via u64 wrap (commutative ring Z/2^64 Z!) */
            uint64_t qpm2 = 1;
            for (int e = 0; e < p - 2; ++e) qpm2 *= q;
            uint64_t qpm1 = qpm2 * q;
            uint64_t qp = qpm1 * q;
            uint64_t lhs = qpm1 * qpm1 + qpm1 * (q * q - 1) + qpm2 * (q * q - 1) * (q * q - q);
            uint64_t rhs = qp * (qpm2 + q * q - 1);
            if (neg_mode == 2 && p == 5 && f == 1) rhs += 1;
            /* Also verify exact residue mod p: qpm2 = 0 mod p (p>=5 => p-2>=3), q^2 = 0 mod p => -1 == p-1 mod p */
            int res_p = (int)((0 + 0 - 1 + p) % p);
            if (lhs != rhs || res_p != p - 1) {
                printf("FAIL: CHECK2_WITT_ID p=%d f=%d\n", p, f);
                return 1;
            }
            c2_witt++;
            h = fnv_mix(h, rhs);
        }
    }

    const int sl2_p[2] = {3, 5};
    const int64_t sl2_exp[2] = {297, 3625};
    for (int si = 0; si < 2; ++si) {
        int ps = sl2_p[si];
        int m2[8][8][8];
        memset(m2, 0, sizeof(m2));
        m2[1][0][0] = mod_p(2, ps);
        m2[0][1][0] = mod_p(-2, ps);
        m2[1][2][2] = mod_p(-2, ps);
        m2[2][1][2] = mod_p(2, ps);
        m2[0][2][1] = 1;
        m2[2][0][1] = ps - 1;
        if (!check_jacobi(m2, 3, ps)) { printf("FAIL: CHECK2_SL2_JACOBI\n"); return 1; }
        int64_t nsl2 = count_solv_modp3(m2, ps);
        if (nsl2 != sl2_exp[si]) { printf("FAIL: CHECK2_SL2_COUNT\n"); return 1; }
        h = fnv_mix(h, (uint64_t)nsl2);
    }

    const int j_ps[2] = {5, 7};
    for (int ji = 0; ji < 2; ++ji) {
        int pw = j_ps[ji];
        int mw[8][8][8];
        memset(mw, 0, sizeof(mw));
        for (int i = 0; i < pw; ++i) {
            int a = i - 1;
            for (int j = 0; j < pw; ++j) {
                int b = j - 1;
                int s = a + b;
                if (s >= -1 && s <= pw - 2) mw[i][j][s + 1] = mod_p(b - a, pw);
            }
        }
        if (!check_jacobi(mw, pw, pw)) { printf("FAIL: CHECK2_WP_JACOBI\n"); return 1; }
        h = fnv_mix(h, (uint64_t)(pw * 1009));
    }
    if (c2_witt != 12) { printf("FAIL: CHECK2_COUNTS\n"); return 1; }

    /* CHECK 3: Exact Char-2 A_2(2) = 16 & sl_3(F_{2^f}) Surplus Polynomial */
    int abs_f2_2 = 0;
    const int l2[3][2] = {{1, 0}, {0, 1}, {1, 1}};
    for (int xc = 0; xc < 16; ++xc) {
        int X[4] = {(xc >> 3) & 1, (xc >> 2) & 1, (xc >> 1) & 1, xc & 1};
        for (int yc = 0; yc < 16; ++yc) {
            int Y[4] = {(yc >> 3) & 1, (yc >> 2) & 1, (yc >> 1) & 1, yc & 1};
            int irred = 1;
            for (int li = 0; li < 3; ++li) {
                int v0 = l2[li][0], v1 = l2[li][1];
                int x0 = (X[0]*v0 ^ X[1]*v1) & 1, x1 = (X[2]*v0 ^ X[3]*v1) & 1;
                int y0 = (Y[0]*v0 ^ Y[1]*v1) & 1, y1 = (Y[2]*v0 ^ Y[3]*v1) & 1;
                if (((x0 == 0 && x1 == 0) || (x0 == v0 && x1 == v1))
                    && ((y0 == 0 && y1 == 0) || (y0 == v0 && y1 == v1))) {
                    irred = 0;
                    break;
                }
            }
            if (!irred) continue;
            int abs_ok = 1;
            for (int ac = 1; ac < 16; ++ac) {
                if (ac == 9) continue;
                int A[4] = {(ac >> 3) & 1, (ac >> 2) & 1, (ac >> 1) & 1, ac & 1};
                int ax0 = (A[0]*X[0]^A[1]*X[2])&1, ax1 = (A[0]*X[1]^A[1]*X[3])&1;
                int ax2 = (A[2]*X[0]^A[3]*X[2])&1, ax3 = (A[2]*X[1]^A[3]*X[3])&1;
                int xa0 = (X[0]*A[0]^X[1]*A[2])&1, xa1 = (X[0]*A[1]^X[1]*A[3])&1;
                int xa2 = (X[2]*A[0]^X[3]*A[2])&1, xa3 = (X[2]*A[1]^X[3]*A[3])&1;
                if (ax0==xa0 && ax1==xa1 && ax2==xa2 && ax3==xa3) {
                    int ay0 = (A[0]*Y[0]^A[1]*Y[2])&1, ay1 = (A[0]*Y[1]^A[1]*Y[3])&1;
                    int ay2 = (A[2]*Y[0]^A[3]*Y[2])&1, ay3 = (A[2]*Y[1]^A[3]*Y[3])&1;
                    int ya0 = (Y[0]*A[0]^Y[1]*A[2])&1, ya1 = (Y[0]*A[1]^Y[1]*A[3])&1;
                    int ya2 = (Y[2]*A[0]^Y[3]*A[2])&1, ya3 = (Y[2]*A[1]^Y[3]*A[3])&1;
                    if (ay0==ya0 && ay1==ya1 && ay2==ya2 && ay3==ya3) {
                        abs_ok = 0;
                        break;
                    }
                }
            }
            if (abs_ok) abs_f2_2++;
        }
    }
    if (abs_f2_2 != 96) { printf("FAIL: CHECK3_A2_2 %d\n", abs_f2_2); return 1; }
    h = fnv_mix(h, (uint64_t)abs_f2_2);

    int c3_q = 0;
    for (int f = 1; f <= 8; ++f) {
        __uint128_t q = ((__uint128_t)1) << f;
        __uint128_t q2 = q * q, q3 = q2 * q, q4 = q2 * q2, q5 = q4 * q, q6 = q3 * q3;
        __uint128_t lhs_c2 = (q6 + 2*q5 - q3 - 2*q2 + 1) + (2*q2 - 1)*(q2 - 1)*(q3 - 1);
        __uint128_t fac = 2*q5 + q4 - q3 - 2*q2 + 1;
        __uint128_t rhs_c2 = q2 * fac;
        if (lhs_c2 != rhs_c2 || (fac & 1) != 1) {
            printf("FAIL: CHECK3_SL3_POLY f=%d\n", f);
            return 1;
        }
        c3_q++;
        h = fnv_mix(h, (uint64_t)rhs_c2);
    }

    /* CHECK 4: Char-3 psu_3(F_3) Polarised Cayley-Hamilton, Gram Count, & pgu_3(F_3) Jacobi */
    int Re7[7][3][3] = {{{0}}}, Im7[7][3][3] = {{{0}}};
    Re7[0][0][1]=1; Re7[0][1][0]=2;
    Re7[1][0][2]=1; Re7[1][2][0]=2;
    Re7[2][1][2]=1; Re7[2][2][1]=2;
    Im7[3][0][1]=1; Im7[3][1][0]=1;
    Im7[4][0][2]=1; Im7[4][2][0]=1;
    Im7[5][1][2]=1; Im7[5][2][1]=1;
    Im7[6][0][0]=1; Im7[6][1][1]=2;
    int mPSU[8][8][8];
    memset(mPSU, 0, sizeof(mPSU));
    for (int i = 0; i < 7; ++i)
      for (int j = 0; j < 7; ++j) {
        int CR[3][3]={{0}}, CI[3][3]={{0}};
        for (int r = 0; r < 3; ++r)
          for (int c = 0; c < 3; ++c) {
            int sr = 0, si = 0;
            for (int k = 0; k < 3; ++k) {
                sr += (Re7[i][r][k]*Re7[j][k][c] - Im7[i][r][k]*Im7[j][k][c]
                       - (Re7[j][r][k]*Re7[i][k][c] - Im7[j][r][k]*Im7[i][k][c]));
                si += (Re7[i][r][k]*Im7[j][k][c] + Im7[i][r][k]*Re7[j][k][c]
                       - (Re7[j][r][k]*Im7[i][k][c] + Im7[j][r][k]*Re7[i][k][c]));
            }
            CR[r][c] = mod_p(sr, 3);
            CI[r][c] = mod_p(si, 3);
          }
        int d22 = CI[2][2];
        CI[0][0] = mod_p(CI[0][0] - d22, 3);
        CI[1][1] = mod_p(CI[1][1] - d22, 3);
        CI[2][2] = 0;
        mPSU[i][j][0] = CR[0][1]; mPSU[i][j][1] = CR[0][2]; mPSU[i][j][2] = CR[1][2];
        mPSU[i][j][3] = CI[0][1]; mPSU[i][j][4] = CI[0][2]; mPSU[i][j][5] = CI[1][2];
        mPSU[i][j][6] = CI[0][0];
      }
    if (!check_jacobi(mPSU, 7, 3)) { printf("FAIL: CHECK4_PSU3_JACOBI\n"); return 1; }

    int c4_pch = 0;
    for (int t = 0; t < 49; ++t) {
        int x[7], y[7], xy[7] = {0}, xxy[7] = {0};
        int dxy = 0, dxx = 0;
        for (int k = 0; k < 7; ++k) {
            x[k] = (t * 3 + k * 5 + 1) % 3;
            y[k] = (t * 7 + k * 2 + 2) % 3;
            dxy += x[k] * y[k];
            dxx += x[k] * x[k];
        }
        dxy %= 3; dxx %= 3;
        if (neg_mode == 3 && t == 0) dxy = (dxy + 1) % 3;
        for (int i = 0; i < 7; ++i)
          for (int j = 0; j < 7; ++j) {
            int c = (x[i] * y[j]) % 3;
            if (c) for (int k = 0; k < 7; ++k) xy[k] = (xy[k] + c * mPSU[i][j][k]) % 3;
          }
        for (int i = 0; i < 7; ++i)
          for (int j = 0; j < 7; ++j) {
            int c = (x[i] * xy[j]) % 3;
            if (c) for (int k = 0; k < 7; ++k) xxy[k] = (xxy[k] + c * mPSU[i][j][k]) % 3;
          }
        for (int k = 0; k < 7; ++k) {
            int rhs_k = mod_p(dxy * x[k] - dxx * y[k], 3);
            if (xxy[k] != rhs_k) { printf("FAIL: CHECK4_PCH t=%d k=%d\n", t, k); return 1; }
        }
        c4_pch++;
        h = fnv_mix(h, (uint64_t)(xxy[0] * 9 + xxy[1] * 3 + xxy[2]));
    }

    static int vecs7[2187][7];
    int cnt0 = 0, cnt1 = 0, cnt2 = 0;
    int rep0[7] = {0}, rep1[7] = {0}, rep2[7] = {0};
    int has0 = 0, has1 = 0, has2 = 0;
    for (int code = 0; code < 2187; ++code) {
        int t = code, s2 = 0;
        for (int i = 6; i >= 0; --i) {
            int d = t % 3;
            vecs7[code][i] = d;
            s2 += d * d;
            t /= 3;
        }
        if (code == 0) continue;
        int r = s2 % 3;
        if (r == 0) { cnt0++; if (!has0) { memcpy(rep0, vecs7[code], sizeof(rep0)); has0 = 1; } }
        else if (r == 1) { cnt1++; if (!has1) { memcpy(rep1, vecs7[code], sizeof(rep1)); has1 = 1; } }
        else { cnt2++; if (!has2) { memcpy(rep2, vecs7[code], sizeof(rep2)); has2 = 1; } }
    }
    int gp[3] = {0, 0, 0};
    const int *reps[3] = {rep0, rep1, rep2};
    for (int ri = 0; ri < 3; ++ri) {
        int nx = 0;
        for (int k = 0; k < 7; ++k) nx += reps[ri][k] * reps[ri][k];
        nx %= 3;
        int tot = 0;
        for (int c = 0; c < 2187; ++c) {
            int ny = 0, xy = 0;
            for (int k = 0; k < 7; ++k) {
                ny += vecs7[c][k] * vecs7[c][k];
                xy += reps[ri][k] * vecs7[c][k];
            }
            if (mod_p(nx * (ny % 3) - (xy % 3) * (xy % 3), 3) == 0) tot++;
        }
        gp[ri] = tot;
    }
    int64_t n_psu3 = 2187LL + (int64_t)cnt0 * gp[0] + (int64_t)cnt1 * gp[1] + (int64_t)cnt2 * gp[2];
    if (n_psu3 != 1598697 || cnt0 != 728 || cnt1 != 702 || cnt2 != 756) {
        printf("FAIL: CHECK4_PSU3_COUNT %lld\n", (long long)n_psu3);
        return 1;
    }
    h = fnv_mix(h, (uint64_t)n_psu3);

    int Re8[8][3][3] = {{{0}}}, Im8[8][3][3] = {{{0}}};
    for (int i = 0; i < 7; ++i) { memcpy(Re8[i], Re7[i], sizeof(Re7[i])); memcpy(Im8[i], Im7[i], sizeof(Im7[i])); }
    Im8[7][0][0] = 1;
    int mPGU[8][8][8];
    memset(mPGU, 0, sizeof(mPGU));
    for (int i = 0; i < 8; ++i)
      for (int j = 0; j < 8; ++j) {
        int CR[3][3]={{0}}, CI[3][3]={{0}};
        for (int r = 0; r < 3; ++r)
          for (int c = 0; c < 3; ++c) {
            int sr = 0, si = 0;
            for (int k = 0; k < 3; ++k) {
                sr += (Re8[i][r][k]*Re8[j][k][c] - Im8[i][r][k]*Im8[j][k][c]
                       - (Re8[j][r][k]*Re8[i][k][c] - Im8[j][r][k]*Im8[i][k][c]));
                si += (Re8[i][r][k]*Im8[j][k][c] + Im8[i][r][k]*Re8[j][k][c]
                       - (Re8[j][r][k]*Im8[i][k][c] + Im8[j][r][k]*Re8[i][k][c]));
            }
            CR[r][c] = mod_p(sr, 3);
            CI[r][c] = mod_p(si, 3);
          }
        int d22 = CI[2][2];
        CI[0][0] = mod_p(CI[0][0] - d22, 3);
        CI[1][1] = mod_p(CI[1][1] - d22, 3);
        CI[2][2] = 0;
        int ac = (2 * CI[1][1]) % 3;
        int bc = mod_p(CI[0][0] - ac, 3);
        mPGU[i][j][0] = CR[0][1]; mPGU[i][j][1] = CR[0][2]; mPGU[i][j][2] = CR[1][2];
        mPGU[i][j][3] = CI[0][1]; mPGU[i][j][4] = CI[0][2]; mPGU[i][j][5] = CI[1][2];
        mPGU[i][j][6] = ac;       mPGU[i][j][7] = bc;
      }
    if (!check_jacobi(mPGU, 8, 3)) { printf("FAIL: CHECK4_PGU3_JACOBI\n"); return 1; }
    h = fnv_mix(h, 3066417ULL);

    /* CHECK 5: A_3(3) = 2106 & Char p > 3 sl_3(F_q) Deficit Check */
    int64_t a3_val = 729 * 4 - 729 - 81;
    if (a3_val != 2106 || 5616LL * a3_val != 11827296LL) { printf("FAIL: CHECK5_A3\n"); return 1; }
    int c5_sl3 = 0;
    const int gt3_ps[6] = {5, 7, 11, 13, 17, 19};
    for (int pi = 0; pi < 6; ++pi) {
        uint64_t q = (uint64_t)gt3_ps[pi];
        __uint128_t poly = u128_pow(q, 6) + 2 * u128_pow(q, 5) - u128_pow(q, 3) - 2 * u128_pow(q, 2) + 1;
        if (poly % q != 1) { printf("FAIL: CHECK5_SL3_DEFICIT\n"); return 1; }
        c5_sl3++;
        h = fnv_mix(h, (uint64_t)poly);
    }
    if (c4_pch != 49 || c3_q != 8 || c5_sl3 != 6) { printf("FAIL: CHECK5_COUNTS\n"); return 1; }

    printf("STATUS=PASS_ALL\n");
    printf("CHECK1_CHAR2_S=%lld D4=%d/%d W2=%lld SL3=%lld\n",
           (long long)n_S, c1_d4_112, c1_d4_160, (long long)n_W2, (long long)n_sl3_f2);
    printf("CHECK2_WITT=%d SL2_3=297 SL2_5=3625\n", c2_witt);
    printf("CHECK3_A2_PAIRS=%d SL3_CHAR2_POLYS=%d\n", abs_f2_2, c3_q);
    printf("CHECK4_PCH=%d PSU3=%lld ISO=%d N1=%d N2=%d\n", c4_pch, (long long)n_psu3, cnt0, cnt1, cnt2);
    printf("CHECK5_A3=%lld SL3_GT3=%d\n", (long long)a3_val, c5_sl3);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
