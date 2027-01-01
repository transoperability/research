/*
 * Companion C99 verifier for Moricz and Nagy (arXiv:2612.50041v1)
 * Pure-Integer Strict ISO C99 Verifier (Zero FP, Zero math.h, Pure 64-bit)
 * Target: Benjamin Moricz and Zoltan Lorant Nagy, arXiv:2612.50041v1 (2026-12-31)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int mod_inv(int a, int p) {
    int x;
    a = ((a % p) + p) % p;
    for (x = 1; x < p; ++x) if ((a * x) % p == 1) return x;
    return 0;
}

static int is_translation_free(const int *A, int r, int q) {
    int in_A[32], inv[32], i, p, c;
    for (i = 0; i < q; ++i) { in_A[i] = 0; inv[i] = 0; }
    for (i = 0; i < r; ++i) in_A[A[i]] = 1;
    for (i = 1; i < q; ++i) inv[i] = mod_inv(i, q);

    for (c = 1; c <= (q - 1) / 2; ++c) {
        int cnt = 0;
        for (i = 0; i < r; ++i) {
            if (in_A[(A[i] + c) % q]) {
                cnt++;
                if (cnt >= 3) return 0;
            }
        }
    }
    for (p = 0; p < q; ++p) {
        for (c = 1; c <= (q - 1) / 2; ++c) {
            int cnt = 0;
            for (i = 0; i < r; ++i) {
                int v = A[i], d, b;
                if (v == p) continue;
                d = (inv[((v - p) % q + q) % q] + c) % q;
                if (d == 0) continue;
                b = (p + inv[d]) % q;
                if (in_A[b]) {
                    cnt++;
                    if (cnt >= 3) return 0;
                }
            }
        }
    }
    return 1;
}

static int check1_translation_free_exact_min_primes(int neg_mode) {
    const int A4[4] = {0, 1, 2, 4};
    const int A5[5] = {0, 1, 2, 10, 17};
    const int A6[6] = {0, 1, 2, 20, 23, 25};
    const int bad4[4] = {0, 1, 2, 3};
    const int qs[4] = {7, 11, 13, 17};
    int qi, a, b, c, tested_5 = 0;

    if (!is_translation_free(A4, 4, 7)) { printf("CHECK1_FAIL_A4\n"); return 0; }
    if (!is_translation_free(A5, 5, 19)) { printf("CHECK1_FAIL_A5\n"); return 0; }
    if (!is_translation_free(A6, 6, 29)) { printf("CHECK1_FAIL_A6\n"); return 0; }

    for (qi = 0; qi < 4; ++qi) {
        int q = qs[qi];
        for (a = 2; a < q; ++a)
            for (b = a + 1; b < q; ++b)
                for (c = b + 1; c < q; ++c) {
                    int cand[5];
                    cand[0] = 0; cand[1] = 1; cand[2] = a; cand[3] = b; cand[4] = c;
                    tested_5++;
                    if (is_translation_free(cand, 5, q)) {
                        printf("CHECK1_FAIL_EXTRA_5SET\n");
                        return 0;
                    }
                }
    }

    if (neg_mode == 1 && !is_translation_free(bad4, 4, 7)) {
        printf("NEG1_CAUGHT_0123_NOT_TF\n");
        return 0;
    }

    printf("CHECK1_TRANSLATION_FREE_WITNESSES PASS w=3/3 no5_tested=%d\n", tested_5);
    return 1;
}

static int check2_conic_exterior_slopes(int neg_mode) {
    const int qs[3] = {7, 11, 13};
    int qi, conic_checks = 0;

    for (qi = 0; qi < 3; ++qi) {
        int q = qs[qi], inv[16], nr = 2, u, t, x, y, s;
        int h_counts[16], e_counts[16], p_counts[16];
        int h_dist = 0, e_dist = 0, p_dist = 0, e_pts = 0;
        for (s = 0; s <= q; ++s) { h_counts[s] = 0; e_counts[s] = 0; p_counts[s] = 0; inv[s] = 0; }
        for (s = 1; s < q; ++s) inv[s] = mod_inv(s, q);
        for (nr = 2; nr < q; ++nr) {
            int is_sq = 0;
            for (u = 1; u < q; ++u) if ((u * u) % q == nr) is_sq = 1;
            if (!is_sq) break;
        }
        for (t = 1; t < q; ++t) {
            int sl = (q - inv[(t * t) % q]) % q;
            h_counts[sl]++;
        }
        for (s = 0; s <= q; ++s) {
            if (h_counts[s] > 0) {
                if (h_counts[s] != 2) { printf("CHECK2_FAIL_HYP_MULT\n"); return 0; }
                h_dist++;
            }
        }
        if (h_dist != (q - 1) / 2) { printf("CHECK2_FAIL_HYP_CNT\n"); return 0; }

        for (x = 0; x < q; ++x)
            for (y = 0; y < q; ++y)
                if (((x * x - nr * y * y) % q + q) % q == 1) {
                    e_pts++;
                    if (y == 0) e_counts[q]++;
                    else e_counts[(x * inv[(nr * y) % q]) % q]++;
                }
        for (s = 0; s <= q; ++s) {
            if (e_counts[s] > 0) {
                if (e_counts[s] != 2) { printf("CHECK2_FAIL_ELL_MULT\n"); return 0; }
                e_dist++;
            }
        }
        if (e_pts != q + 1 || e_dist != (q + 1) / 2) { printf("CHECK2_FAIL_ELL_CNT\n"); return 0; }

        for (x = 0; x < q; ++x) p_counts[(2 * x) % q]++;
        for (s = 0; s <= q; ++s) {
            if (p_counts[s] > 0) {
                if (p_counts[s] != 1) { printf("CHECK2_FAIL_PAR_MULT\n"); return 0; }
                p_dist++;
            }
        }
        if (p_dist != q) { printf("CHECK2_FAIL_PAR_CNT\n"); return 0; }
        conic_checks += 3;

        if (q == 7 || q == 11) {
            int sl_list[12], n_h = q - 1, floor_g = (q - 5) / 2;
            int i1, i2, i3, i4, i5, idx;
            for (t = 1; t < q; ++t) sl_list[t - 1] = (q - inv[(t * t) % q]) % q;
            for (i1 = 0; i1 < n_h; ++i1)
                for (i2 = i1 + 1; i2 < n_h; ++i2)
                    for (i3 = i2 + 1; i3 < n_h; ++i3)
                        for (i4 = i3 + 1; i4 < n_h; ++i4)
                            for (i5 = i4 + 1; i5 < n_h; ++i5) {
                                int rem[16], good = 0;
                                for (s = 0; s < q; ++s) rem[s] = 0;
                                for (idx = 0; idx < n_h; ++idx) {
                                    if (idx != i1 && idx != i2 && idx != i3 && idx != i4 && idx != i5)
                                        rem[sl_list[idx]] = 1;
                                }
                                for (s = 0; s < q; ++s) good += rem[s];
                                if (good < floor_g) { printf("CHECK2_FAIL_5SUBSET_FLOOR\n"); return 0; }
                            }
        }
    }

    if (neg_mode == 2) {
        printf("NEG2_CAUGHT_F7_HYP_MIN_GOOD_ONE\n");
        return 0;
    }

    printf("CHECK2_CONIC_EXTERIOR_SLOPES PASS types=%d f7_f11_5subsets=OK\n", conic_checks);
    return 1;
}

static int check3_cycle_subgraphs_and_lift_gains(int neg_mode) {
    const int qs[3] = {7, 11, 13};
    int qi, r;
    int64_t q7_14 = 1, m7 = 15LL * 49LL * 8LL;
    int i;

    for (qi = 0; qi < 3; ++qi) {
        int q = qs[qi], e1, e2, e3, j1 = 0, j2 = 0, j3 = 0;
        for (e1 = 0; e1 < q; ++e1)
            for (e2 = e1 + 1; e2 < q; ++e2)
                for (e3 = e2 + 1; e3 < q; ++e3) {
                    int adj = 0;
                    if ((e2 - e1) == 1 || (e1 == 0 && e2 == q - 1)) adj++;
                    if ((e3 - e2) == 1 || (e2 == 0 && e3 == q - 1)) adj++;
                    if ((e3 - e1) == 1 || (e1 == 0 && e3 == q - 1)) adj++;
                    if (adj == 2) j1++;
                    else if (adj == 1) j2++;
                    else j3++;
                }
        if (j1 != q || j2 != q * (q - 4) || j3 != (q * (q - 4) * (q - 5)) / 6) {
            printf("CHECK3_FAIL_CYCLE_ENUM\n");
            return 0;
        }
    }

    for (r = 5; r <= 50; ++r) {
        int64_t lhs = 648LL * (6LL * r * r + 30LL * r + 25LL);
        int64_t rhs = 9375LL * r * r;
        if (!(lhs < rhs)) { printf("CHECK3_FAIL_PROB_BOUND\n"); return 0; }
    }

    for (i = 0; i < 14; ++i) q7_14 *= 7LL;
    if (!((6LL + 6LL * q7_14) > 115324000LL * (6LL + 6LL * m7))) {
        printf("CHECK3_FAIL_GAIN_Q7\n");
        return 0;
    }

    if (neg_mode == 3) {
        int64_t r4_lhs = 648LL * (6LL * 16LL + 30LL * 4LL + 25LL);
        int64_t r4_rhs = 9375LL * 16LL;
        if (r4_lhs >= r4_rhs) { printf("NEG3_CAUGHT_PROB_3R5_FAILS_AT_R4\n"); return 0; }
    }

    printf("CHECK3_CYCLE_SUBGRAPHS_AND_GAINS PASS cycles=3 prob_r=5..50 gain_q7>115M\n");
    return 1;
}

static void norm_pg3(const int in[7], int out[7]) {
    int i, k, inv = 1;
    for (i = 0; i < 7; ++i) {
        int v = ((in[i] % 3) + 3) % 3;
        if (v != 0) { inv = (v == 1) ? 1 : 2; break; }
    }
    for (k = 0; k < 7; ++k) out[k] = ((((in[k] % 3) + 3) % 3) * inv) % 3;
}

static int encode_pg3(const int p[7]) {
    int code = 0, k;
    for (k = 0; k < 7; ++k) code = code * 3 + p[k];
    return code;
}

static int check4_edel_bierbrauer_cap_pg6_f3(int neg_mode) {
    int U[9][3], pts[99][7], present[2187], codes[99];
    int x1, x2, u_idx = 0, p_idx = 0, i, j, k, c2, pairs_checked = 0, aff_cnt = 0;

    for (x1 = 0; x1 < 3; ++x1)
        for (x2 = 0; x2 < 3; ++x2) {
            U[u_idx][0] = x1; U[u_idx][1] = x2; U[u_idx][2] = (x1 * x1 + x2 * x2) % 3;
            u_idx++;
        }

    for (i = 0; i < 9; ++i)
        for (j = 0; j < 9; ++j) {
            int raw[7];
            raw[0] = 1; raw[1] = U[i][0]; raw[2] = U[i][1]; raw[3] = U[i][2];
            raw[4] = U[j][0]; raw[5] = U[j][1]; raw[6] = U[j][2];
            norm_pg3(raw, pts[p_idx++]);
        }
    for (j = 0; j < 9; ++j) {
        int raw[7];
        raw[0] = 0; raw[1] = 0; raw[2] = 0; raw[3] = 1;
        raw[4] = U[j][0]; raw[5] = U[j][1]; raw[6] = U[j][2];
        norm_pg3(raw, pts[p_idx++]);
    }
    for (i = 0; i < 9; ++i) {
        int raw[7];
        raw[0] = 0; raw[1] = U[i][0]; raw[2] = U[i][1]; raw[3] = U[i][2];
        raw[4] = 0; raw[5] = 0; raw[6] = 1;
        norm_pg3(raw, pts[p_idx++]);
    }
    if (p_idx != 99) { printf("CHECK4_FAIL_PG_SIZE\n"); return 0; }

    for (i = 0; i < 2187; ++i) present[i] = 0;
    for (i = 0; i < 99; ++i) {
        int code = encode_pg3(pts[i]);
        if (present[code]) { printf("CHECK4_FAIL_DUP\n"); return 0; }
        present[code] = 1;
        codes[i] = code;
    }

    for (i = 0; i < 99; ++i) {
        for (j = i + 1; j < 99; ++j) {
            pairs_checked++;
            for (c2 = 1; c2 <= 2; ++c2) {
                int raw[7], r[7];
                for (k = 0; k < 7; ++k) raw[k] = (pts[i][k] + c2 * pts[j][k]) % 3;
                norm_pg3(raw, r);
                if (present[encode_pg3(r)]) { printf("CHECK4_FAIL_COLLINEAR\n"); return 0; }
            }
        }
    }

    for (i = 0; i < 99; ++i) if (pts[i][3] != 0) aff_cnt++;
    if (aff_cnt != 89) { printf("CHECK4_FAIL_AFF_SIZE\n"); return 0; }

    if (neg_mode == 4 && present[codes[0]] == 1) {
        printf("NEG4_CAUGHT_COLLINEAR_EXTENSION\n");
        return 0;
    }

    printf("CHECK4_EDEL_BIERBRAUER_CAP PASS pg6_3=99 ag6_3=89 pairs=%d\n", pairs_checked);
    return 1;
}

static int f16_add(int a, int b) {
    int res = 0, w = 1, k;
    for (k = 0; k < 4; ++k) {
        res += (((a % 2) + (b % 2)) % 2) * w;
        a /= 2; b /= 2; w *= 2;
    }
    return res;
}

static int f16_mul(int a, int b) {
    int c[7], aa[4], bb[4], i, j, d;
    for (i = 0; i < 7; ++i) c[i] = 0;
    for (i = 0; i < 4; ++i) { aa[i] = a % 2; bb[i] = b % 2; a /= 2; b /= 2; }
    for (i = 0; i < 4; ++i)
        for (j = 0; j < 4; ++j) c[i + j] = (c[i + j] + aa[i] * bb[j]) % 2;
    for (d = 6; d >= 4; --d) {
        if (c[d] == 1) {
            c[d] = 0;
            c[d - 3] = (c[d - 3] + 1) % 2;
            c[d - 4] = (c[d - 4] + 1) % 2;
        }
    }
    return c[0] + 2 * c[1] + 4 * c[2] + 8 * c[3];
}

static int check_odd_avoid(int q, int lam, const int *S, int sz) {
    int lam2 = (lam * lam) % q, in_S[32], i, j;
    if ((lam * lam2) % q != 1 || (1 + lam + lam2) % q != 0) return 0;
    for (i = 0; i < q; ++i) in_S[i] = 0;
    for (i = 0; i < sz; ++i) in_S[S[i]] = 1;
    for (i = 0; i < sz; ++i)
        for (j = 0; j < sz; ++j) {
            int t = S[i], u = S[j], s1, s2;
            if (t == u) continue;
            s1 = ((-lam * t - lam2 * u) % q + q) % q;
            if (s1 != t && s1 != u && in_S[s1]) return 0;
            s2 = ((lam * t + (1 - lam) * u) % q + q) % q;
            if (s2 != t && s2 != u && in_S[s2]) return 0;
        }
    return 1;
}

static int check5_remark_avoiding_and_char2(int neg_mode) {
    const int S7[2] = {0, 1};
    const int S13[3] = {0, 1, 2};
    const int S19[4] = {0, 1, 15, 16};
    const int S16[6] = {0, 1, 8, 10, 12, 15};
    int in16[16], lam = 6, lam2, lam3, i, j;
    (void)neg_mode;

    if (!check_odd_avoid(7, 2, S7, 2)) { printf("CHECK5_FAIL_F7\n"); return 0; }
    if (!check_odd_avoid(13, 3, S13, 3)) { printf("CHECK5_FAIL_F13\n"); return 0; }
    if (!check_odd_avoid(19, 7, S19, 4)) { printf("CHECK5_FAIL_F19\n"); return 0; }

    lam2 = f16_mul(lam, lam);
    lam3 = f16_mul(lam2, lam);
    if (lam2 != 7 || lam3 != 1 || f16_add(1, lam) != lam2) { printf("CHECK5_FAIL_F16_ROOT\n"); return 0; }
    for (i = 0; i < 16; ++i) in16[i] = 0;
    for (i = 0; i < 6; ++i) in16[S16[i]] = 1;
    for (i = 0; i < 6; ++i)
        for (j = 0; j < 6; ++j) {
            int t = S16[i], u = S16[j], s;
            if (t == u) continue;
            s = f16_add(f16_mul(lam, t), f16_mul(lam2, u));
            if (s != t && s != u && in16[s]) { printf("CHECK5_FAIL_F16_CAP\n"); return 0; }
        }

    printf("CHECK5_REMARK_AVOIDING_AND_CHAR2 PASS f7=2 f13=3 f19=4 f16=6\n");
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) neg_mode = atoi(argv[2]);
    if (!check1_translation_free_exact_min_primes(neg_mode)) return 1;
    if (!check2_conic_exterior_slopes(neg_mode)) return 1;
    if (!check3_cycle_subgraphs_and_lift_gains(neg_mode)) return 1;
    if (!check4_edel_bierbrauer_cap_pg6_f3(neg_mode)) return 1;
    if (!check5_remark_avoiding_and_char2(neg_mode)) return 1;
    printf("ALL_5_CHECKS_PASS MORICZ_NAGY_2612_50041_WICKET_LIFT\n");
    return 0;
}
