/*
 * Verification of Shallit & Shallit's 7-Integer Postscript (A7)
 * and Sharp 4-Block CRT Alphabet-Size Bounds (arXiv:2612.10148v3).
 *
 * Integer-only ISO C99 verifier (strict zero FP / zero math header).
 * Dual-mode: -O3 -Wall -Wextra -Werror -pedantic == -O1 -g -fsanitize=undefined
 * Negative tests: --negative (4/4 CAUGHT, RC=1)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SEQ_LEN 260
#define MAX_N 32

static uint64_t fnv1a_update(uint64_t h, uint64_t val) {
    uint64_t prime = UINT64_C(1099511628211);
    int b;
    for (b = 0; b < 8; b++) {
        h ^= (val & UINT64_C(255));
        h *= prime;
        val >>= 8;
    }
    return h;
}

static int pos_mod(int x, int m) {
    int r = x % m;
    return (r < 0) ? (r + m) : r;
}

static int paperfolding(int n) {
    int k;
    if (n == -1) return 1;
    k = n;
    while ((k & 1) == 1) {
        k >>= 1;
    }
    return (((k >> 1) & 1) == 0) ? 1 : -1;
}

static int mod_pow(int base, int exp, int mod) {
    int res = 1;
    int b = pos_mod(base, mod);
    int e = exp;
    while (e > 0) {
        if ((e & 1) == 1) res = (res * b) % mod;
        b = (b * b) % mod;
        e >>= 1;
    }
    return res;
}

static int mod_inv(int a, int p) {
    return mod_pow(a, p - 2, p);
}

static int legendre(int a, int p) {
    int r = pos_mod(a, p);
    if (r == 0) return 0;
    return (mod_pow(r, (p - 1) >> 1, p) == 1) ? 1 : -1;
}

static void build_sequences(int seq[SEQ_LEN], int U[SEQ_LEN], int W[SEQ_LEN]) {
    int r, idx = 0;
    for (r = 0; idx < SEQ_LEN; r++) {
        int l = paperfolding(r + 1);
        int s = ((r & 1) == 0) ? 1 : -1;
        int blk[4];
        int j;
        if ((r & 1) == 0) {
            if (l == 1) { blk[0] = 169; blk[1] = 169; blk[2] = 117; blk[3] = 32; }
            else        { blk[0] = 323; blk[1] = 271; blk[2] = 326; blk[3] = 326; }
        } else {
            if (l == 1) { blk[0] = 169; blk[1] = 169; blk[2] = 271; blk[3] = 323; }
            else        { blk[0] = 323; blk[1] = 271; blk[2] = 117; blk[3] = 23; }
        }
        for (j = 0; j < 4 && idx < SEQ_LEN; j++, idx++) {
            seq[idx] = blk[j];
            if (j == 0) { U[idx] = l;      W[idx] = 1; }
            if (j == 1) { U[idx] = 1;      W[idx] = l; }
            if (j == 2) { U[idx] = s - l;  W[idx] = -1; }
            if (j == 3) { U[idx] = -1;     W[idx] = -(l + 2 * s); }
        }
    }
}

static int kernel_mod_p(int mat[MAX_N][MAX_N], int n, int p, int ker[MAX_N]) {
    int A[MAX_N][MAX_N];
    int pivs[MAX_N];
    int is_piv[MAX_N];
    int npiv = 0;
    int i, j, c, r = 0, free_col = -1, nfree = 0;
    for (i = 0; i < n; i++) {
        is_piv[i] = 0;
        for (j = 0; j < n; j++) A[i][j] = pos_mod(mat[i][j], p);
    }
    for (c = 0; c < n; c++) {
        int piv = -1;
        for (i = r; i < n; i++) {
            if (A[i][c] != 0) { piv = i; break; }
        }
        if (piv == -1) continue;
        if (piv != r) {
            for (j = 0; j < n; j++) {
                int tmp = A[r][j]; A[r][j] = A[piv][j]; A[piv][j] = tmp;
            }
        }
        {
            int inv = mod_inv(A[r][c], p);
            for (j = 0; j < n; j++) A[r][j] = (A[r][j] * inv) % p;
        }
        for (i = 0; i < n; i++) {
            if (i != r && A[i][c] != 0) {
                int fac = A[i][c];
                for (j = 0; j < n; j++) {
                    A[i][j] = pos_mod(A[i][j] - fac * A[r][j], p);
                }
            }
        }
        pivs[npiv++] = c;
        is_piv[c] = 1;
        r++;
    }
    for (c = 0; c < n; c++) {
        if (!is_piv[c]) { free_col = c; nfree++; }
    }
    if (nfree != 1) return nfree;
    for (c = 0; c < n; c++) ker[c] = 0;
    ker[free_col] = 1;
    for (i = 0; i < npiv; i++) {
        ker[pivs[i]] = pos_mod(-A[i][free_col], p);
    }
    return 1;
}

static int det_mod_pk(int mat[MAX_N][MAX_N], int n, int p, int pk) {
    int A[MAX_N][MAX_N];
    int det = 1;
    int p_pow = 0;
    int i, r, c;
    for (i = 0; i < n; i++) {
        for (c = 0; c < n; c++) A[i][c] = pos_mod(mat[i][c], pk);
    }
    for (i = 0; i < n; i++) {
        int piv = -1;
        for (r = i; r < n; r++) {
            if ((A[r][i] % p) != 0) { piv = r; break; }
        }
        if (piv != -1) {
            int val, inv_p, inv_pk;
            if (piv != i) {
                for (c = 0; c < n; c++) {
                    int tmp = A[i][c]; A[i][c] = A[piv][c]; A[piv][c] = tmp;
                }
                det = pos_mod(-det, pk);
            }
            val = A[i][i];
            det = (det * val) % pk;
            inv_p = mod_inv(val % p, p);
            inv_pk = pos_mod(inv_p * (2 - val * inv_p), pk);
            for (r = i + 1; r < n; r++) {
                int fac = (A[r][i] * inv_pk) % pk;
                if (fac != 0) {
                    for (c = i; c < n; c++) {
                        A[r][c] = pos_mod(A[r][c] - fac * A[i][c], pk);
                    }
                }
            }
        } else {
            int piv2 = -1;
            int q_i, inv_q;
            for (r = i; r < n; r++) {
                if (A[r][i] != 0) { piv2 = r; break; }
            }
            if (piv2 == -1) return 0;
            p_pow++;
            if (p_pow >= 2) return 0;
            if (piv2 != i) {
                for (c = 0; c < n; c++) {
                    int tmp = A[i][c]; A[i][c] = A[piv2][c]; A[piv2][c] = tmp;
                }
                det = pos_mod(-det, pk);
            }
            if ((A[i][i] % p) != 0) return 0;
            q_i = A[i][i] / p;
            det = (det * A[i][i]) % pk;
            inv_q = mod_inv(q_i, p);
            for (r = i + 1; r < n; r++) {
                int q_r = A[r][i] / p;
                int fac = (q_r * inv_q) % p;
                if (fac != 0) {
                    for (c = i; c < n; c++) {
                        A[r][c] = pos_mod(A[r][c] - fac * A[i][c], pk);
                    }
                }
            }
        }
    }
    return pos_mod(det, pk);
}

static void verify_congruences(int seq[SEQ_LEN], int U[SEQ_LEN], int W[SEQ_LEN],
                               int len, int *bad9_out, int *bad121_out) {
    int j, bad9 = 0, bad121 = 0;
    for (j = 1; j < len - 2; j++) {
        if (pos_mod(seq[j] - U[j], 3) != 0) bad9++;
        if ((j & 1) == 1) {
            int target9 = pos_mod(U[j] + 3 * U[j - 1], 9);
            if (pos_mod(7 * seq[j], 9) != target9) bad9++;
        }
    }
    for (j = 0; j < len - 2; j++) {
        if (pos_mod(91 * seq[j] - W[j], 11) != 0) bad121++;
        if ((j & 1) == 0) {
            int r = j >> 2;
            int rem = j & 3;
            int delta = (rem == 0) ? 0 : (((r & 1) == 0) ? 3 : -3);
            int target121 = pos_mod(W[j] + 11 * (W[j + 1] + delta), 121);
            if (pos_mod(91 * seq[j], 121) != target121) bad121++;
        }
    }
    *bad9_out = bad9;
    *bad121_out = bad121;
}

static void verify_kernel_ids(int W[SEQ_LEN], int len, int k_max, int m_max,
                              int *ek_cnt_out, int *ek_fail_out,
                              int *ok_cnt_out, int *ok_fail_out,
                              uint64_t *h_out) {
    int p = 11;
    int half_len = len >> 1;
    int y[SEQ_LEN / 2];
    int z[SEQ_LEN / 2];
    int t, k, m, i, j;
    int ek_cnt = 0, ek_fail = 0, ok_cnt = 0, ok_fail = 0;
    uint64_t h = UINT64_C(14695981039346656037);
    for (t = 0; t < half_len; t++) y[t] = pos_mod(W[2 * t + 1], p);
    for (t = 0; t < half_len - 1; t++) z[t] = (y[t] + y[t + 1]) % p;

    for (k = 0; k <= k_max; k++) {
        for (m = 1; m <= m_max; m++) {
            int M[MAX_N][MAX_N];
            int c[MAX_N];
            int w[MAX_N];
            int nfree, A = 0, B = 0, a;
            if (k + 2 * m + 2 >= half_len - 1) continue;
            for (i = 0; i < m; i++) {
                for (j = 0; j < m; j++) M[i][j] = z[k + i + j];
            }
            nfree = kernel_mod_p(M, m, p, c);
            if (nfree == 0) continue;
            if (nfree != 1) { ek_fail++; ok_fail++; continue; }
            for (j = 0; j <= m; j++) {
                int cj = (j < m) ? c[j] : 0;
                int cjm = (j > 0) ? c[j - 1] : 0;
                w[j] = (cj + cjm) % p;
            }
            for (a = 0; a <= m; a++) {
                int q = a >> 1;
                int rem = a & 1;
                int sgn = ((q & 1) == 0) ? 1 : (p - 1);
                if (rem == 0) A = (A + sgn * w[a]) % p;
                else          B = (B + sgn * w[a]) % p;
            }
            if ((k & 1) == 0) {
                ek_cnt++;
                if (A != 0 || B != 0) ek_fail++;
                h = fnv1a_update(h, (uint64_t)(k * 1000 + m));
            } else {
                int r0 = k >> 1;
                int sr = ((r0 & 1) == 0) ? 1 : (p - 1);
                int sm = ((m & 1) == 0) ? 1 : (p - 1);
                int Rm = 0, Rm1 = 0;
                int lhs_rec, rhs_rec, vW1, pred_vW1, vD, tot, pred_tot;
                ok_cnt++;
                for (j = 0; j <= m; j++) {
                    Rm = (Rm + w[j] * y[k + m + j]) % p;
                    Rm1 = (Rm1 + w[j] * y[k - 1 + j]) % p;
                }
                lhs_rec = (c[0] * Rm1) % p;
                rhs_rec = (sm * c[m - 1] * Rm) % p;
                vW1 = (w[m] * Rm) % p;
                pred_vW1 = pos_mod((p - sr) * sm * (A * A + B * B), p);
                vD = pos_mod(3 * sr * (A * A - B * B), p);
                tot = (vW1 + vD) % p;
                if ((m & 1) == 0) pred_tot = pos_mod(2 * sr * (A * A - 2 * B * B), p);
                else              pred_tot = pos_mod(2 * sr * (2 * A * A - B * B), p);
                if (lhs_rec != rhs_rec || vW1 != pred_vW1 || tot != pred_tot || tot == 0) {
                    ok_fail++;
                }
                h = fnv1a_update(h, (uint64_t)(k * 10000 + m * 100 + tot));
            }
        }
    }
    *ek_cnt_out = ek_cnt;
    *ek_fail_out = ek_fail;
    *ok_cnt_out = ok_cnt;
    *ok_fail_out = ok_fail;
    *h_out = h;
}

static void verify_hankel_grid(int seq[SEQ_LEN], int s_max, int n_max,
                               int *z9_out, int *z121_out, int *s3_out, int *s11_out,
                               uint64_t *h_out) {
    int s, n, i, j;
    int z9 = 0, z121 = 0, s3 = 0, s11 = 0;
    uint64_t h = UINT64_C(14695981039346656037);
    for (s = 0; s <= s_max; s++) {
        for (n = 1; n <= n_max; n++) {
            int M[MAX_N][MAX_N];
            if ((s & 1) == 1) {
                int d9;
                for (i = 0; i < n; i++)
                    for (j = 0; j < n; j++) M[i][j] = seq[s + i + j] % 9;
                d9 = det_mod_pk(M, n, 3, 9);
                if (d9 == 0) z9++;
                else if ((d9 % 3) == 0) s3++;
                h = fnv1a_update(h, (uint64_t)(s * 1000 + n * 10 + d9));
            } else {
                int d121;
                for (i = 0; i < n; i++)
                    for (j = 0; j < n; j++) M[i][j] = (91 * seq[s + i + j]) % 121;
                d121 = det_mod_pk(M, n, 11, 121);
                if (d121 == 0) z121++;
                else if ((d121 % 11) == 0) s11++;
                h = fnv1a_update(h, (uint64_t)(s * 10000 + n * 200 + d121));
            }
        }
    }
    *z9_out = z9;
    *z121_out = z121;
    *s3_out = s3;
    *s11_out = s11;
    *h_out = h;
}

static int min_alphabet_crt(int p1, int p2, int allow_aniso) {
    int states_rp[4] = {0, 0, 1, 1};
    int states_l[4]  = {1, -1, 1, -1};
    int p1m1 = p1 - 1, p2m1 = p2 - 1;
    int best = 99;
    int a1, g1, d1, mu1, a2, g2, d2, mu2, i, j;
    for (a1 = 0; a1 < p1; a1++) {
      for (g1 = 1; g1 < p1; g1++) {
        for (d1 = 1; d1 < p1; d1++) {
          for (mu1 = 0; mu1 < p1; mu1++) {
            int U0[4], U2[4], U2e[4];
            if (!allow_aniso && mu1 != 0) continue;
            if (mu1 != 0 && legendre(4 * mu1 * mu1 - d1 * d1, p1) != -1) continue;
            for (i = 0; i < 4; i++) {
                int s = (states_rp[i] == 0) ? 1 : -1;
                U0[i]  = pos_mod(a1 + g1 * states_l[i], p1);
                U2[i]  = pos_mod(-(a1 + g1 * states_l[i] + d1 * s), p1);
                U2e[i] = pos_mod(-(a1 + g1 * states_l[i] + (d1 - mu1) * s), p1);
            }
            for (a2 = 0; a2 < p2; a2++) {
              for (g2 = 1; g2 < p2; g2++) {
                for (d2 = 1; d2 < p2; d2++) {
                  for (mu2 = 0; mu2 < p2; mu2++) {
                    int W1[4], W3[4], W3e[4];
                    int nE0 = 0, nE2 = 0, nO1 = 0, nO3 = 0;
                    int e0m = 0, e0p = 0, e2m = 0, e2p = 0;
                    int o1p = 0, o1m = 0, o3p = 0, o3m = 0;
                    int nE, nO, m, sz;
                    if (!allow_aniso && mu2 != 0) continue;
                    if (mu2 != 0 && legendre(4 * mu2 * mu2 - d2 * d2, p2) != -1) continue;
                    for (i = 0; i < 4; i++) {
                        int s = (states_rp[i] == 0) ? 1 : -1;
                        W1[i]  = pos_mod(a2 + g2 * states_l[i], p2);
                        W3[i]  = pos_mod(-(a2 + g2 * states_l[i] + d2 * s), p2);
                        W3e[i] = pos_mod(-(a2 + g2 * states_l[i] + (d2 - mu2) * s), p2);
                    }
                    for (i = 0; i < 4; i++) {
                        int dup = 0;
                        for (j = 0; j < i; j++) if (U0[j] == U0[i] && W1[j] == W1[i]) dup = 1;
                        if (!dup) {
                            nE0++; nO1++;
                            if (U0[i] == p1m1) e0m++;
                            if (U0[i] == 1)    e0p++;
                            if (W1[i] == 1)    o1p++;
                            if (W1[i] == p2m1) o1m++;
                        }
                        dup = 0;
                        for (j = 0; j < i; j++) if (U2[j] == U2[i] && W3e[j] == W3e[i]) dup = 1;
                        if (!dup) {
                            nE2++;
                            if (U2[i] == p1m1) e2m++;
                            if (U2[i] == 1)    e2p++;
                        }
                        dup = 0;
                        for (j = 0; j < i; j++) if (U2e[j] == U2e[i] && W3[j] == W3[i]) dup = 1;
                        if (!dup) {
                            nO3++;
                            if (W3[i] == 1)    o3p++;
                            if (W3[i] == p2m1) o3m++;
                        }
                    }
                    nE = nE0 + nE2;
                    nO = nO1 + nO3;
                    if ((nE > nO ? nE : nO) >= best) continue;
                    m = (e0m < o1p ? e0m : o1p)
                      + (e0p < o3p ? e0p : o3p)
                      + (e2m < o1m ? e2m : o1m)
                      + (e2p < o3m ? e2p : o3m);
                    sz = nE + nO - m;
                    if (sz < best) best = sz;
                  }
                }
              }
            }
          }
        }
      }
    }
    return best;
}

static int run_negative_tests(void) {
    int caught = 0;
    int seq[SEQ_LEN], U[SEQ_LEN], W[SEQ_LEN];
    int b9, b121, ek_cnt, ek_fail, ok_cnt, ok_fail;
    uint64_t h_ker;
    if (legendre(4 * 1 * 1 - 2 * 2, 11) != -1) {
        caught++;
        printf("NEG-1 CAUGHT: mu=1 fails anisotropy gate (4*1^2-2^2 = 0 mod 11)\n");
    }
    if (legendre(4 * 3 * 3 - 2 * 2, 7) != -1) {
        caught++;
        printf("NEG-2 CAUGHT: p2=7 fails anisotropy gate (4*3^2-2^2 = 4 mod 7, QR)\n");
    }
    build_sequences(seq, U, W);
    seq[2] = 118;
    verify_congruences(seq, U, W, 80, &b9, &b121);
    if (b9 > 0 && b121 > 0) {
        caught++;
        printf("NEG-3 CAUGHT: corrupted A7[2]=118 detected (bad_mod9=%d, bad_mod121=%d)\n", b9, b121);
    }
    build_sequences(seq, U, W);
    W[3] = pos_mod(W[3] + 1, 11);
    verify_kernel_ids(W, 80, 15, 10, &ek_cnt, &ek_fail, &ok_cnt, &ok_fail, &h_ker);
    if (ek_fail > 0 || ok_fail > 0) {
        caught++;
        printf("NEG-4 CAUGHT: broken alternating z_{2r} detected (even_fail=%d, odd_fail=%d)\n", ek_fail, ok_fail);
    }
    printf("NEGATIVE_SUMMARY: %d/4 CAUGHT\n", caught);
    return (caught == 4) ? 1 : 0;
}

int main(int argc, char **argv) {
    int seq[SEQ_LEN], U[SEQ_LEN], W[SEQ_LEN];
    int bad9, bad121;
    int b_sum = 0, b_me = 0, b_mo = 0, a, b;
    int leg11, leg7;
    int ek_cnt, ek_fail, ok_cnt, ok_fail;
    int z9, z121, s3, s11;
    int min_p37, min_p311, min_a37, min_a311;
    uint64_t h_ker, h_grid, h_tot;
    int ok;

    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        return run_negative_tests();
    }

    build_sequences(seq, U, W);
    verify_congruences(seq, U, W, SEQ_LEN, &bad9, &bad121);

    for (a = 0; a < 11; a++) {
        for (b = 0; b < 11; b++) {
            if (a == 0 && b == 0) continue;
            if ((a * a + b * b) % 11 == 0) b_sum++;
            if (pos_mod(a * a - 2 * b * b, 11) == 0) b_me++;
            if (pos_mod(2 * a * a - b * b, 11) == 0) b_mo++;
        }
    }
    leg11 = legendre(4 * 3 * 3 - 2 * 2, 11);
    leg7  = legendre(4 * 3 * 3 - 2 * 2, 7);

    verify_kernel_ids(W, SEQ_LEN, 45, 22, &ek_cnt, &ek_fail, &ok_cnt, &ok_fail, &h_ker);
    verify_hankel_grid(seq, 40, 22, &z9, &z121, &s3, &s11, &h_grid);

    min_p37  = min_alphabet_crt(3, 7, 0);
    min_p311 = min_alphabet_crt(3, 11, 0);
    min_a37  = min_alphabet_crt(3, 7, 1);
    min_a311 = min_alphabet_crt(3, 11, 1);

    h_tot = UINT64_C(14695981039346656037);
    h_tot = fnv1a_update(h_tot, h_ker);
    h_tot = fnv1a_update(h_tot, h_grid);
    h_tot = fnv1a_update(h_tot, (uint64_t)(min_p37 * 1000 + min_p311 * 100 + min_a37 * 10 + min_a311));

    ok = (bad9 == 0 && bad121 == 0 && b_sum == 0 && b_me == 0 && b_mo == 0
          && leg11 == -1 && leg7 == 1 && ek_fail == 0 && ok_fail == 0
          && z9 == 0 && z121 == 0 && min_p37 == 8 && min_p311 == 8
          && min_a37 == 8 && min_a311 == 7);

    printf("CONGRUENCES: bad_mod9=%d bad_mod121=%d\n", bad9, bad121);
    printf("ANISOTROPY: bad_sum=%d bad_m_even=%d bad_m_odd=%d leg11=%d leg7=%d\n", b_sum, b_me, b_mo, leg11, leg7);
    printf("KERNEL_IDS: even_k=%d even_fail=%d odd_k=%d odd_fail=%d hash=%016llx\n",
           ek_cnt, ek_fail, ok_cnt, ok_fail, (unsigned long long)h_ker);
    printf("HANKEL_GRID: s=0..40 n=1..22 zero9=%d zero121=%d sing3=%d sing11=%d hash=%016llx\n",
           z9, z121, s3, s11, (unsigned long long)h_grid);
    printf("CRT_MIN_ALPHABET: pure(3,7)=%d pure(3,11)=%d aniso(3,7)=%d aniso(3,11)=%d\n",
           min_p37, min_p311, min_a37, min_a311);
    printf("TOTAL_FNV1A_64: %016llx\n", (unsigned long long)h_tot);
    printf("STATUS: %s\n", ok ? "PASS" : "FAIL");
    return ok ? 0 : 1;
}
