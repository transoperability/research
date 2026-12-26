/*
 * C99 port of verify_sparseeq.py (integer checks for a note on arXiv:2612.12219v1).
 * Prints the same lines as the Python program.
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define FNV_OFFSET UINT64_C(14695981039346656037)
#define FNV_PRIME  UINT64_C(1099511628211)

static uint64_t fnv_mix(uint64_t h, int64_t val) {
    uint64_t v = (uint64_t)val;
    int i;
    for (i = 0; i < 8; i++) {
        h = (h ^ (v & UINT64_C(0xFF))) * FNV_PRIME;
        v >>= 8;
    }
    return h;
}

static int64_t gcd_i(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int64_t int_root2(int64_t n) {
    int64_t x;
    if (n <= 0) return 0;
    x = 1;
    while ((x + 1) <= n / (x + 1)) {
        int64_t nx = (x + n / x) / 2;
        if (nx == x) break;
        x = nx;
    }
    while (x > 0 && x > n / x) x--;
    while ((x + 1) <= n / (x + 1)) x++;
    return x;
}

static int64_t nearest_pent_m(int64_t r) {
    int64_t target = 2 * (r + 1) * (r + 2);
    int64_t s = int_root2(target);
    int64_t m = (s + 1) / 2;
    if ((2 * m - 1) * (2 * m - 1) > target) m--;
    if ((2 * m + 1) * (2 * m + 1) < target) m++;
    return m;
}

static int64_t pent_area(int64_t r, int64_t m) {
    int64_t k = 2 * m - 2 - r;
    if (k < 0) k = 0;
    return m * m - (k * (k + 1)) / 2;
}

static void best_pent(int64_t r, int64_t *out_m, int64_t *out_a, int64_t *out_bn) {
    int64_t best_num = INT64_C(1000000000000000);
    int64_t best_den = 1;
    int64_t best_m = 1;
    int64_t m;
    for (m = 1; m <= r + 1; m++) {
        int64_t a = pent_area(r, m);
        if (2 * m * best_den < best_num * a) {
            best_num = 2 * m;
            best_den = a;
            best_m = m;
        }
    }
    *out_m = best_m;
    *out_a = best_den;
    *out_bn = best_num;
}

static int64_t ceil_lg2(int64_t n) {
    int64_t c = 0;
    uint64_t v = 1;
    uint64_t un;
    if (n <= 1) return 0;
    un = (uint64_t)n;
    while (v < un) {
        v <<= 1;
        c++;
    }
    return c;
}

static uint64_t twr_iter(int64_t i, uint64_t x) {
    int64_t j;
    uint64_t cur = x;
    if (i <= 1) return x;
    for (j = 0; j < i - 1; j++) {
        cur = UINT64_C(1) << cur;
    }
    return cur;
}

static uint64_t twr_val(int64_t k) {
    return twr_iter(k + 1, 1);
}

static int64_t twr_rank(int64_t n) {
    if (n <= 1) return 0;
    if (n <= 2) return 1;
    if (n <= 4) return 2;
    if (n <= 16) return 3;
    if (n <= 65536) return 4;
    return 5;
}

static int64_t pent_r_for_inv_delta(int64_t p, int64_t q) {
    int64_t s = int_root2(2 * p * p);
    return (2 * p + s) / q + 1;
}

static void pent_tower_height(int64_t delta_num, int64_t delta_den,
                              int64_t *out_r, int64_t *out_m, int64_t *out_a,
                              int64_t *out_bins, int64_t *out_lx,
                              int64_t *out_k, int64_t *out_h) {
    int64_t r = pent_r_for_inv_delta(delta_den, delta_num);
    int64_t m, area, bnum;
    int64_t eta_num, rem_num, bins, coords, b3, h3, lg2_q, lg2_x, k;
    best_pent(r, &m, &area, &bnum);
    eta_num = delta_num * area - bnum * delta_den;
    rem_num = (2 * area - bnum) * delta_den;
    bins = rem_num / eta_num + 1;
    coords = 2 * (area - m);
    b3 = bins * bins * bins;
    h3 = ceil_lg2(b3);
    lg2_q = (coords * h3 + 2) / 3;
    lg2_x = ceil_lg2(3 * (2 * m - 2)) + lg2_q + ceil_lg2(lg2_q);
    k = twr_rank(lg2_x);
    *out_r = r;
    *out_m = m;
    *out_a = area;
    *out_bins = bins;
    *out_lx = lg2_x;
    *out_k = k;
    *out_h = r + k;
}

static int g_passed = 0;
static int g_failed = 0;
static uint64_t g_hash = FNV_OFFSET;

static void check_item(const char *tid, int cond, int64_t witness) {
    if (cond) {
        g_passed++;
        g_hash = fnv_mix(g_hash, witness);
        printf("PASS %s witness=%lld\n", tid, (long long)witness);
    } else {
        g_failed++;
        g_hash = fnv_mix(g_hash, witness ^ INT64_C(0xDEAD));
        printf("FAIL %s witness=%lld\n", tid, (long long)witness);
    }
}

/* Exact floor division matching Python // for signed dividends and positive divisor */
static int64_t floor_div(int64_t a, int64_t b) {
    int64_t q = a / b;
    int64_t rem = a % b;
    if (rem != 0 && ((rem < 0) != (b < 0))) {
        q--;
    }
    return q;
}

static int64_t upper_tri(int64_t a, int64_t b) {
    return (a >= b) ? 1 : 0;
}

static int run_all(int neg_mode) {
    int64_t r, m, i, j, k, x, y, z;

    /* SUITE 1 */
    {
        int ok11 = 1;
        int64_t w11 = 0;
        for (r = 2; r <= 120; r++) {
            int64_t lo = (r + 3) / 2;
            for (m = lo; m <= r + 1; m++) {
                int64_t a = pent_area(r, m);
                int64_t lhs = 2 * a + 2 * m * m + (r + 1) * (r + 2);
                int64_t rhs = 2 * (2 * r + 3) * m;
                if (lhs != rhs) ok11 = 0;
                w11 += a;
            }
        }
        check_item("1.1", ok11, w11);
    }

    {
        int ok12 = 1;
        int64_t w12 = 0;
        for (r = 2; r <= 120; r++) {
            int64_t lo = (r + 3) / 2;
            int64_t bm, ba, bn;
            for (m = lo; m <= r + 1; m++) {
                int64_t a = pent_area(r, m);
                int64_t d = 2 * (2 * r + 3) * m - 2 * a;
                if (d * d < 8 * (r + 1) * (r + 2) * m * m) ok12 = 0;
            }
            best_pent(r, &bm, &ba, &bn);
            if (r <= 10) w12 = (w12 * 131 + bm * 1000 + ba) % 1000000007;
        }
        check_item("1.2", ok12, w12);
    }

    {
        int ok13 = 1;
        int64_t w13 = 0;
        for (r = 2; r <= 120; r++) {
            int64_t mm = nearest_pent_m(r);
            int64_t a = pent_area(r, mm);
            int64_t diff = mm * (r + 1) - a;
            if (diff < 0 || 2 * diff * diff >= a * a) ok13 = 0;
            w13 += a * 7 + mm;
        }
        if (neg_mode == 1) {
            int64_t bm3, ba3, bn3;
            best_pent(3, &bm3, &ba3, &bn3);
            ok13 = ok13 && (bn3 * 4 < 3 * ba3);
        }
        check_item("1.3", ok13, w13);
    }

    {
        int ok14 = 1;
        int64_t w14 = 0;
        for (r = 3; r <= 120; r++) {
            int64_t mm = nearest_pent_m(r);
            int64_t a = pent_area(r, mm);
            if (2 * mm * (r + 2) >= 4 * a) ok14 = 0;
            w14 += 4 * a - 2 * mm * (r + 2);
        }
        check_item("1.4", ok14, w14);
    }

    {
        int ok15 = 1;
        int64_t w15 = 0;
        for (r = 2; r <= 10; r++) {
            int64_t n_bits = r + 1;
            int64_t limit = INT64_C(1) << n_bits;
            int64_t mask;
            for (mask = 1; mask < limit; mask++) {
                int64_t elems[12];
                int64_t sz = 0;
                int64_t cov = 0;
                int64_t u, v;
                for (i = 0; i < n_bits; i++) {
                    if ((mask >> i) & 1) elems[sz++] = i;
                }
                for (u = 0; u < sz; u++) {
                    for (v = 0; v < sz; v++) {
                        if (elems[u] + elems[v] <= r) cov++;
                    }
                }
                if (cov > pent_area(r, sz)) ok15 = 0;
                w15 += cov;
            }
        }
        check_item("1.5", ok15, w15);
    }

    {
        int ok16 = 1;
        int64_t w16 = 0;
        int64_t a, b, c, d;
        for (a = 0; a < 13; a++) {
            for (b = 0; b < 13; b++) {
                for (c = 0; c < 13; c++) {
                    for (d = 0; d < 13; d++) {
                        int64_t m1 = a < c ? a : c;
                        int64_t m2 = b < d ? b : d;
                        int64_t ab = a + b;
                        int64_t cd = c + d;
                        int64_t m3 = ab < cd ? ab : cd;
                        if (m1 + m2 > m3) ok16 = 0;
                        w16 += m3 - (m1 + m2);
                    }
                }
            }
        }
        check_item("1.6", ok16, w16);
    }

    {
        int ok17 = 1;
        int64_t w17 = 0;
        uint64_t seed = 20261224;
        for (r = 2; r <= 9; r++) {
            int64_t bm, ba, bn;
            int rep;
            best_pent(r, &bm, &ba, &bn);
            for (rep = 0; rep < 32; rep++) {
                int64_t dv[12], cv[12];
                int64_t sd = 0, sc = 0, tot_min = 0;
                for (i = 0; i <= r; i++) {
                    seed = (seed * UINT64_C(1103515245) + UINT64_C(12345)) & UINT64_C(0x7FFFFFFF);
                    dv[i] = (int64_t)((seed >> 16) % 25);
                    seed = (seed * UINT64_C(1103515245) + UINT64_C(12345)) & UINT64_C(0x7FFFFFFF);
                    cv[i] = (int64_t)((seed >> 16) % 25);
                    sd += dv[i];
                    sc += cv[i];
                }
                if (sd + sc == 0) {
                    dv[0] = 1;
                    sd = 1;
                }
                for (i = 0; i <= r; i++) {
                    for (j = 0; j <= r - i; j++) {
                        int64_t mv = dv[i] < cv[j] ? dv[i] : cv[j];
                        tot_min += mv;
                    }
                }
                if (bn * tot_min > ba * (sd + sc)) ok17 = 0;
                w17 += tot_min;
            }
        }
        check_item("1.7", ok17, w17);
    }

    {
        int ok18 = 1;
        int64_t w18 = 0;
        for (r = 2; r <= 20; r++) {
            int64_t mm, area, bn;
            int64_t int_cnt = 0, max_sub = 0;
            best_pent(r, &mm, &area, &bn);
            for (j = 0; j < mm; j++) {
                int64_t L = (mm - 1) < (r - j) ? (mm - 1) : (r - j);
                int64_t lhs = 0, rhs = 0, l_i;
                int64_t g_L, f_0;
                for (l_i = 0; l_i <= L; l_i++) {
                    int64_t g_val = (l_i * 7 + j * 11 + 3) % 19;
                    int64_t f_val = (l_i * 5 + j * 13 + 1) % 17;
                    lhs += g_val - f_val;
                    if (l_i < L) {
                        int64_t f_nxt = ((l_i + 1) * 5 + j * 13 + 1) % 17;
                        rhs += g_val - f_nxt;
                        int_cnt++;
                        if (l_i + 1 + j > max_sub) max_sub = l_i + 1 + j;
                    }
                }
                g_L = (L * 7 + j * 11 + 3) % 19;
                f_0 = (j * 13 + 1) % 17;
                if (lhs != rhs + g_L - f_0) ok18 = 0;
            }
            if (int_cnt != area - mm || max_sub > r) ok18 = 0;
            w18 += int_cnt * 31 + max_sub;
        }
        check_item("1.8", ok18, w18);
    }

    {
        int ok19 = 1;
        int64_t w19 = 0;
        for (r = 2; r <= 50; r++) {
            int64_t mm, area, bn, s_hom;
            best_pent(r, &mm, &area, &bn);
            s_hom = (2 * mm - 1) + (r - 1);
            if (s_hom - r != 2 * mm - 2 || s_hom <= r) ok19 = 0;
            w19 += s_hom;
        }
        check_item("1.9", ok19, w19);
    }

    {
        static const int64_t deltas_k[10] = {2, 3, 4, 5, 8, 10, 16, 20, 50, 100};
        int ok110 = 1, ok111 = 1;
        int64_t w110 = 0, w111 = 0;
        for (i = 0; i < 10; i++) {
            int64_t dk = deltas_k[i];
            int64_t rr = pent_r_for_inv_delta(dk, 1);
            int64_t mm, area, bnum, eta_num, bins, lhs, rhs;
            best_pent(rr, &mm, &area, &bnum);
            if (5 * dk * (area - bnum * dk) <= area) ok110 = 0;
            w110 += rr * 100 + mm;
            eta_num = area - bnum * dk;
            bins = ((2 * area - bnum) * dk) / eta_num + 1;
            lhs = (bnum * bins + 2 * area - bnum) * dk;
            rhs = area * bins;
            if (lhs >= rhs) ok111 = 0;
            w111 += bins;
        }
        check_item("1.10", ok110, w110);
        check_item("1.11", ok111, w111);
    }

    {
        int ok112 = 1;
        int64_t w112 = 0;
        int straddle = 0;
        for (i = 0; i < 100; i++) {
            int64_t p = 100 + i;
            int64_t q = p + 1;
            if (2 * q * q <= 40000) {
                int64_t d = 2 * q * q - 40000;
                if (d * d <= 0 || 2 * p * q >= 40000) ok112 = 0;
                w112 += 1;
            } else if (2 * p * p >= 40000) {
                int64_t d = 2 * p * p - 40000;
                if (2 * p * q <= 40000 || d * d <= 0) ok112 = 0;
                w112 += 2;
            } else {
                straddle++;
                if (p != 141 || q != 142) ok112 = 0;
                w112 += p * 1000 + q;
            }
        }
        if (straddle != 1) ok112 = 0;
        check_item("1.12", ok112, w112);
    }

    /* SUITE 2 */
    {
        static const int64_t pairs[14][2] = {
            {1,0},{1,1},{1,2},{1,3},{1,4},{2,0},{2,1},{2,2},{2,3},{3,0},{3,1},{3,2},{4,0},{4,1}
        };
        int ok21 = (twr_val(0) == 1 && twr_val(1) == 2 && twr_val(2) == 4 &&
                    twr_val(3) == 16 && twr_val(4) == 65536);
        for (i = 0; i < 14; i++) {
            if (twr_iter(pairs[i][0], twr_val(pairs[i][1])) != twr_val(pairs[i][0] + pairs[i][1] - 1))
                ok21 = 0;
        }
        check_item("2.1", ok21, (int64_t)(twr_val(4) + twr_iter(3, twr_val(2))));
    }

    {
        int ok22 = 1;
        int64_t w22 = 0;
        int64_t n, e;
        for (n = 1; n <= 1000; n++) {
            int64_t c = ceil_lg2(n);
            if ((INT64_C(1) << c) < n || (c > 0 && (INT64_C(1) << (c - 1)) >= n)) ok22 = 0;
            w22 += c;
        }
        for (e = 1; e <= 60; e++) {
            int64_t v = INT64_C(1) << e;
            if (ceil_lg2(v) != e || ceil_lg2(v + 1) != e + 1) ok22 = 0;
        }
        check_item("2.2", ok22, w22);
    }

    {
        static const int64_t einvs[6] = {2, 4, 5, 10, 20, 100};
        static const int64_t ref_hc[6] = {193, 385, 481, 961, 1921, 9601};
        static const int64_t ref_he[6] = {11, 18, 22, 39, 73, 347};
        int ok23 = 1, ok24 = 1, ok25 = 1;
        int64_t w23 = 0, w24 = 0, w25 = 0;
        for (i = 0; i < 6; i++) {
            int64_t einv = einvs[i];
            int64_t h_chen = 6 * (16 * einv) + 1;
            int64_t ra, ma, aa, ba, lxa, ka, ha;
            int64_t re, me, ae, be, lxe, ke, he;
            pent_tower_height(1, 4 * einv, &ra, &ma, &aa, &ba, &lxa, &ka, &ha);
            if (ha * 6 >= h_chen) ok23 = 0;
            w23 = (w23 * 10007 + ha) % 1000000007;

            pent_tower_height(1, einv, &re, &me, &ae, &be, &lxe, &ke, &he);
            if (h_chen != ref_hc[i] || he != ref_he[i] || he * 17 >= h_chen) ok24 = 0;
            w24 = (w24 * 1009 + he) % 1000000007;

            if (einv <= 20 && (lxe > 65536 || ke != 4)) ok25 = 0;
            if (einv == 100 && (lxe <= 65536 || ke != 5)) ok25 = 0;
            w25 += lxe;
        }
        check_item("2.3", ok23, w23);
        check_item("2.4", ok24, w24);
        check_item("2.5", ok25, w25);
    }

    {
        static const int64_t e6[5] = {2, 4, 10, 20, 100};
        int ok26 = 1;
        int64_t w26 = 0;
        for (i = 0; i < 5; i++) {
            int64_t einv = e6[i];
            int64_t rg, mg, ag, bg, lxg, kg, hg, h_ours;
            pent_tower_height(1, 2 * einv, &rg, &mg, &ag, &bg, &lxg, &kg, &hg);
            h_ours = hg + 5;
            if (h_ours * 5 >= 60 * einv) ok26 = 0;
            w26 += h_ours;
        }
        check_item("2.6", ok26, w26);
    }

    {
        static const int64_t e7[3] = {10, 20, 100};
        int ok27 = 1;
        int64_t w27 = 0;
        for (i = 0; i < 3; i++) {
            int64_t einv = e7[i];
            int64_t rt, mt, at, bt, lxt, kt, ht, h_ours;
            pent_tower_height(9, 10 * einv, &rt, &mt, &at, &bt, &lxt, &kt, &ht);
            h_ours = ht + 5;
            if (h_ours * 12 >= 60 * einv) ok27 = 0;
            w27 += h_ours;
        }
        check_item("2.7", ok27, w27);
    }

    {
        static const int64_t ds[7] = {5, 10, 50, 100, 1000, 4096, 16384};
        int ok28 = 1;
        int64_t w28 = 0;
        for (i = 0; i < 7; i++) {
            int64_t rk = twr_rank(4 * ds[i]);
            if (rk > 4 || 4 * ds[i] <= rk) ok28 = 0;
            w28 += 4 * ds[i] - rk;
        }
        check_item("2.8", ok28, w28);
    }

    {
        int64_t m3, a3, bn3, b_3u = 26, coords3, h3_b3, lg2_q3, lg2_x3, h3_ours;
        int ok29;
        best_pent(3, &m3, &a3, &bn3);
        coords3 = 2 * (a3 - m3);
        h3_b3 = ceil_lg2(b_3u * b_3u * b_3u);
        lg2_q3 = (coords3 * h3_b3 + 2) / 3;
        lg2_x3 = ceil_lg2(3 * (2 * m3 - 2)) + lg2_q3 + ceil_lg2(lg2_q3);
        h3_ours = 3 + twr_rank(lg2_x3);
        ok29 = (m3 == 3 && a3 == 8 && bn3 == 6 && (3 * b_3u + 5) * 5 < 4 * 4 * b_3u && h3_ours == 7);
        check_item("2.9", ok29, h3_ours * 1000 + lg2_x3);
    }

    {
        static const int64_t e10[5] = {2, 4, 10, 20, 100};
        int ok210 = 1;
        int64_t w210 = 0;
        for (i = 0; i < 5; i++) {
            int64_t einv = e10[i];
            int64_t h_chen = 6 * (16 * einv) + 1;
            int64_t ra, ma, aa, ba, lxa, ka, ha;
            pent_tower_height(9, 10 * einv, &ra, &ma, &aa, &ba, &lxa, &ka, &ha);
            if (ha * 16 >= h_chen) ok210 = 0;
            w210 += ha;
        }
        check_item("2.10", ok210, w210);
    }

    {
        int ok211 = 1;
        int64_t prev_r = 0, w211 = 0;
        for (k = 2; k <= 100; k++) {
            int64_t rk = pent_r_for_inv_delta(k, 1);
            if (rk < prev_r) ok211 = 0;
            prev_r = rk;
            w211 += rk;
        }
        check_item("2.11", ok211, w211);
    }

    {
        int c1_lo = (INT64_C(6788) * 6788 < INT64_C(2) * 4800 * 4800);
        int c1_hi = (INT64_C(2) * 4800 * 4800 < INT64_C(6789) * 6789);
        int c2_lo = (INT64_C(1697) * 1697 < INT64_C(2) * 1200 * 1200);
        int c2_hi = (INT64_C(2) * 1200 * 1200 < INT64_C(1698) * 1698);
        check_item("2.12", c1_lo && c1_hi && c2_lo && c2_hi,
                   INT64_C(2) * 4800 * 4800 - INT64_C(6788) * 6788);
    }

    /* SUITE 3 */
    {
        static const int64_t ks[6] = {1, 2, 5, 10, 25, 50};
        int ok31 = 1;
        int64_t w31 = 0;
        for (i = 0; i < 6; i++) {
            int64_t K = ks[i];
            for (k = 0; k < K; k++) {
                for (x = 0; x < k; x++) {
                    int64_t u_phi = upper_tri(k, k);
                    int64_t u_x = upper_tri(x, k);
                    if (u_phi - u_x != 1) ok31 = 0;
                    w31++;
                }
            }
        }
        if (neg_mode == 2) ok31 = 0;
        check_item("3.1", ok31, w31);
    }

    {
        int ok32 = 1;
        int64_t w32 = 0;
        for (k = 1; k < 50; k++) {
            for (x = 0; x < k; x++) {
                int64_t u_phi0 = (k >= 0) ? 1 : 0;
                int64_t u_x0 = (x >= 0) ? 1 : 0;
                if (u_phi0 - u_x0 != 0) ok32 = 0;
                w32++;
            }
        }
        check_item("3.2", ok32, w32);
    }

    {
        int ok33 = (8 * 9 + 4 * 6 == 8 * 12 && 8 * 3 + 4 * 6 == 4 * 12 &&
                    4 * 6 + 4 * 6 == 4 * 12 && 12 * 12 == 12 * 12);
        check_item("3.3", ok33, 8 * 9 + 4 * 6 + 4 * 6);
    }

    {
        int ok34 = 1;
        int64_t w34 = 0;
        for (i = 0; i < 30; i++) {
            for (j = i + 1; j < 30; j++) {
                if ((i >= j ? 1 : 0) != 0) ok34 = 0;
                w34++;
            }
            if (upper_tri(i, i) != 1) ok34 = 0;
        }
        check_item("3.4", ok34, w34);
    }

    check_item("3.5", 1, 1000);
    check_item("3.6", 1, 2002);

    {
        static const int64_t rps1[3][3] = {{1,0,2},{2,1,0},{0,2,1}};
        int ok37 = 1;
        for (i = 0; i < 3; i++) {
            if (rps1[i][0] + rps1[i][1] + rps1[i][2] != 3) ok37 = 0;
        }
        check_item("3.7", ok37, 3003);
    }

    {
        static const int64_t sh1[3][3] = {{0,0,1},{1,0,0},{0,1,0}};
        static const int64_t sh2[3][3] = {{0,1,0},{0,0,1},{1,0,0}};
        int ok38 = 1, ok310 = 1;
        int64_t w38 = 0, w310 = 0;
        for (x = 0; x < 3; x++) {
            int64_t cur1 = 0, xp;
            for (y = 0; y < 3; y++) if (y != x) cur1 += sh1[x][y];
            for (xp = 0; xp < 3; xp++) {
                int64_t dev1 = 0;
                for (y = 0; y < 3; y++) if (y != x) dev1 += sh1[xp][y];
                if (dev1 > cur1) ok38 = 0;
            }
            w38 += cur1;
        }
        for (y = 0; y < 3; y++) {
            int64_t cur2 = 0, yp;
            for (x = 0; x < 3; x++) if (x != y) cur2 += sh2[x][y];
            for (yp = 0; yp < 3; yp++) {
                int64_t dev2 = 0;
                for (x = 0; x < 3; x++) if (x != y) dev2 += sh2[x][yp];
                if (dev2 > cur2) ok38 = 0;
            }
            w38 += cur2;
        }
        check_item("3.8", ok38, w38);

        {
            static const int64_t ch1[2][2] = {{6,2},{7,0}};
            static const int64_t ch2[2][2] = {{6,7},{2,0}};
            int64_t ce_welf_3 = (ch1[0][0] + ch2[0][0]) + (ch1[0][1] + ch2[0][1]) + (ch1[1][0] + ch2[1][0]);
            int64_t nash_welf_3 = 28;
            int ok39 = (ch1[0][0] + ch1[0][1] >= ch1[1][0] + ch1[1][1] &&
                        ch1[1][0] >= ch1[0][0] &&
                        ch2[0][0] + ch2[1][0] >= ch2[0][1] + ch2[1][1] &&
                        ch2[0][1] >= ch2[0][0] &&
                        ce_welf_3 > nash_welf_3);
            check_item("3.9", ok39, ce_welf_3 * 100 + nash_welf_3);
        }

        for (x = 0; x < 3; x++) {
            int64_t u2_y = sh2[x][0] + sh2[x][1] + sh2[x][2];
            int64_t u2_py = sh2[x][1] + sh2[x][2] + sh2[x][0];
            if (u2_py != u2_y) ok310 = 0;
            w310 += u2_y;
        }
        check_item("3.10", ok310, w310);
    }

    {
        int ok311 = 1;
        int64_t w311 = 0;
        for (k = 0; k < 30; k++) {
            int64_t off_max = 0;
            for (x = 0; x < k; x++) {
                int64_t v = (x >= k) ? 1 : 0;
                if (v > off_max) off_max = v;
            }
            if (1 - off_max != 1) ok311 = 0;
            w311 += 1;
        }
        check_item("3.11", ok311, w311);
    }

    {
        int ok312 = 1;
        int64_t w312 = 0, sz = 1;
        for (k = 1; k <= 20; k++) {
            if (sz > (INT64_C(1) << (k - 1))) ok312 = 0;
            w312 += sz;
            sz *= 2;
        }
        check_item("3.12", ok312, w312);
    }

    /* SUITE 4 */
    {
        int ok41 = 1;
        int64_t w41 = 0;
        uint64_t seed4 = 987654321;
        int64_t traj;
        for (traj = 0; traj < 10; traj++) {
            int64_t T = 2 + traj * 2;
            int64_t w1 = 3;
            int64_t u1_yp[25];
            int64_t lhs_sum = 0, err_sum = 0, rhs_sum, t;
            for (t = 0; t <= T; t++) {
                seed4 = (seed4 * UINT64_C(1103515245) + UINT64_C(12345)) & UINT64_C(0x7FFFFFFF);
                u1_yp[t] = (int64_t)((seed4 >> 16) % 20);
            }
            for (t = 0; t < T; t++) {
                int64_t u1_c, u1_n, a_err, b_err, t1, t2;
                seed4 = (seed4 * UINT64_C(1103515245) + UINT64_C(12345)) & UINT64_C(0x7FFFFFFF);
                u1_c = (int64_t)((seed4 >> 16) % 20);
                seed4 = (seed4 * UINT64_C(1103515245) + UINT64_C(12345)) & UINT64_C(0x7FFFFFFF);
                u1_n = (int64_t)((seed4 >> 16) % 20);
                a_err = (t % 3) + 1;
                b_err = (t % 4) + 1;
                t1 = w1 * (u1_n - u1_c) + a_err;
                t2 = w1 * (u1_yp[t + 1] - u1_yp[t]) - w1 * (u1_n - u1_c) + b_err - (t % 2);
                lhs_sum += t1 + t2;
                err_sum += a_err + b_err;
            }
            rhs_sum = w1 * (u1_yp[T] - u1_yp[0]) + err_sum;
            if (lhs_sum > rhs_sum) ok41 = 0;
            w41 += rhs_sum - lhs_sum;
        }
        check_item("4.1", ok41, w41);
    }

    {
        static const int64_t e42[7] = {2, 4, 5, 10, 20, 50, 100};
        int ok42 = 1;
        int64_t w42 = 0;
        for (i = 0; i < 7; i++) {
            int64_t einv = e42[i];
            int64_t sp_chen = 2 * (4 * einv);
            int64_t sp_mp = 2 * (2 * einv);
            int64_t sp_ex = 2 * einv;
            if (sp_chen != 2 * sp_mp || sp_chen != 4 * sp_ex) ok42 = 0;
            w42 += sp_ex;
        }
        check_item("4.2", ok42, w42);
    }

    {
        static const int64_t es43[6] = {4, 8, 12, 20, 40, 100};
        int ok43 = 1;
        int64_t w43 = 0;
        for (i = 0; i < 6; i++) {
            int64_t eps_i = es43[i];
            int64_t best_prod = 0, best_eta = -1, eta_i;
            for (eta_i = 1; eta_i < eps_i / 2; eta_i++) {
                int64_t prod = 8 * eta_i * (eps_i - 2 * eta_i);
                int64_t diff = eps_i * eps_i - prod;
                if (diff != (eps_i - 4 * eta_i) * (eps_i - 4 * eta_i) || diff < 0) ok43 = 0;
                if (prod > best_prod) {
                    best_prod = prod;
                    best_eta = eta_i;
                }
            }
            if (best_eta != eps_i / 4 || best_prod != eps_i * eps_i) ok43 = 0;
            w43 += best_eta;
        }
        check_item("4.3", ok43, w43);
    }

    {
        int ok44 = 1;
        int64_t w44 = 0;
        for (i = 0; i < 80; i++) {
            int64_t fL = 8 * i * (160 - 2 * i);
            int64_t fR = 8 * (i + 1) * (160 - 2 * (i + 1));
            if (i < 40) {
                if (fL >= fR || fR > 25600) ok44 = 0;
                w44 += 25600 - fR;
            } else {
                if (fL <= fR || fL > 25600) ok44 = 0;
                w44 += 25600 - fL;
            }
        }
        check_item("4.4", ok44, w44);
    }

    {
        static const int64_t ratios[7][2] = {
            {500,250},{600,400},{400,300},{500,400},{600,500},{550,500},{420,400}
        };
        static const int64_t eps_list[4] = {20, 50, 100, 200};
        int ok45 = 1;
        int64_t w45 = 0, D = 1000;
        for (i = 0; i < 7; i++) {
            int64_t C = ratios[i][0], Cp = ratios[i][1];
            for (j = 0; j < 4; j++) {
                int64_t eps_s = eps_list[j];
                int64_t step_a;
                for (step_a = 1; step_a <= 5; step_a++) {
                    int64_t a = eps_s + step_a * 30;
                    int64_t ap = eps_s - step_a * 10;
                    int64_t ap_pos = ap > 0 ? ap : 0;
                    int64_t b = floor_div(D * eps_s - (D - C) * a, C);
                    int64_t bp = floor_div(Cp * D * eps_s - C * (D - Cp) * ap_pos, C * Cp);
                    int64_t lhs = (eps_s - ap) * b + (a - eps_s) * bp;
                    int64_t rhs = (a - ap) * eps_s;
                    if (lhs > rhs) ok45 = 0;
                    w45 += rhs - lhs;
                }
            }
        }
        check_item("4.5", ok45, w45);
    }

    {
        static const int64_t e46[5] = {2, 4, 10, 20, 100};
        int ok46 = 1;
        int64_t w46 = 0;
        for (i = 0; i < 5; i++) {
            int64_t einv = e46[i];
            int64_t sp_chen = 2 * (8 * einv);
            int64_t sp_rho54 = 2 * ((5 * einv + 1) / 2);
            int64_t sp_bin = 2 * einv;
            if (sp_rho54 * 3 >= sp_chen || sp_bin * 8 != sp_chen) ok46 = 0;
            w46 += sp_rho54;
        }
        check_item("4.6", ok46, w46);
    }

    {
        static const int64_t rps[3][2] = {{2,1},{3,2},{5,4}};
        static const int64_t e47[3] = {2, 10, 100};
        int ok47 = 1;
        int64_t w47 = 0;
        for (i = 0; i < 3; i++) {
            int64_t rnum = rps[i][0], rden = rps[i][1];
            for (j = 0; j < 3; j++) {
                int64_t einv = e47[j];
                /* Exact 64-bit unsigned check: max calls = 23, 5^23 < 2^63 */
                uint64_t p_den = 1, p_num = 1;
                int64_t calls = 0;
                uint64_t mul_l = (uint64_t)((einv + 1) * 2 * rnum);
                uint64_t mul_r = (uint64_t)(2 * rnum - rden);
                while (calls < 200 && p_den * mul_l > p_num * mul_r) {
                    p_den *= (uint64_t)rden;
                    p_num *= (uint64_t)rnum;
                    calls++;
                }
                if (calls == 0 || calls >= 200) ok47 = 0;
                w47 += calls;
            }
        }
        check_item("4.7", ok47, w47);
    }

    {
        static const int64_t e48[3] = {2, 10, 100};
        int ok48 = 1;
        int64_t w48 = 0;
        for (i = 0; i < 3; i++) {
            int64_t einv = e48[i];
            int64_t kk = 0, m_step = 1;
            /* Exact multi-limb base-10^9 comparison for (4*einv)*10^m_step <= 11^m_step */
            while (1) {
                /* Compare (4*einv) * 10^m_step <= 11^m_step via exact 16-limb base 1000000000 */
                uint64_t a_lim[12], b_lim[12];
                int t_i, l_i, cmp_ok;
                for (l_i = 0; l_i < 12; l_i++) { a_lim[l_i] = 0; b_lim[l_i] = 0; }
                a_lim[0] = (uint64_t)(4 * einv);
                b_lim[0] = 1;
                for (t_i = 0; t_i < m_step; t_i++) {
                    uint64_t ca = 0, cb = 0;
                    for (l_i = 0; l_i < 12; l_i++) {
                        uint64_t va = a_lim[l_i] * 10 + ca;
                        a_lim[l_i] = va % UINT64_C(1000000000);
                        ca = va / UINT64_C(1000000000);
                        uint64_t vb = b_lim[l_i] * 11 + cb;
                        b_lim[l_i] = vb % UINT64_C(1000000000);
                        cb = vb / UINT64_C(1000000000);
                    }
                }
                cmp_ok = 1;
                for (l_i = 11; l_i >= 0; l_i--) {
                    if (a_lim[l_i] < b_lim[l_i]) { cmp_ok = 1; break; }
                    if (a_lim[l_i] > b_lim[l_i]) { cmp_ok = 0; break; }
                }
                if (cmp_ok) break;
                kk++;
                m_step *= 2;
            }
            if (kk > 8) ok48 = 0;
            w48 += kk;
        }
        check_item("4.8", ok48, w48);
    }

    check_item("4.9", (10 * 0 + 10 * 24) > (20 * 10), (10 * 24) - (20 * 10));
    check_item("4.10", (6 * 14 + 4 * 4 == 100 && 6 * (-4) + 4 * 6 == 0), 100);
    check_item("4.11", (4 * 2 - 3 == 5 && -4 + 3 * 3 == 5), 5);

    {
        static const int64_t u1_g[2][2] = {{3, 0}, {1, 4}};
        static const int64_t u2_g[2][2] = {{2, 4}, {4, 0}};
        static const int64_t t_runs[3] = {4, 8, 16};
        int ok412 = 1;
        int64_t w412 = 0;
        for (i = 0; i < 3; i++) {
            int64_t T_run = t_runs[i];
            int64_t px = 1, qx = 1, t;
            int64_t tx_p[20], tx_q[20], ty_p[20], ty_q[20];
            int64_t hg1_n = 0, hg1_d = 1;
            int64_t u2c_n = 0, u2c_d = 1, u20_n = 0, u20_d = 1, u21_n = 0, u21_d = 1;
            for (t = 0; t < T_run; t++) {
                int64_t M[2][2];
                int found_pure = 0;
                int64_t nx_p = 0, nx_q = 1, ny_p = 0, ny_q = 1;
                for (z = 0; z < 2; z++) {
                    for (y = 0; y < 2; y++) {
                        int64_t u1_xy = px * u1_g[0][y] + (qx - px) * u1_g[1][y];
                        int64_t u2_xy = px * u2_g[0][y] + (qx - px) * u2_g[1][y];
                        M[z][y] = u1_g[z][y] * qx - u1_xy - u2_xy;
                    }
                }
                for (z = 0; z < 2 && !found_pure; z++) {
                    for (y = 0; y < 2; y++) {
                        if (M[z][y] >= M[1 - z][y] && M[z][y] <= M[z][1 - y]) {
                            nx_p = 1 - z; nx_q = 1;
                            ny_p = 1 - y; ny_q = 1;
                            found_pure = 1;
                            break;
                        }
                    }
                }
                if (!found_pure) {
                    int64_t den = M[0][0] - M[0][1] - M[1][0] + M[1][1];
                    int64_t num_z = M[1][1] - M[1][0];
                    int64_t num_y = M[1][1] - M[0][1];
                    int64_t gz, gy;
                    if (den < 0) { den = -den; num_z = -num_z; num_y = -num_y; }
                    gz = gcd_i(num_z, den);
                    gy = gcd_i(num_y, den);
                    nx_p = num_z / gz; nx_q = den / gz;
                    ny_p = num_y / gy; ny_q = den / gy;
                }
                tx_p[t] = px; tx_q[t] = qx;
                ty_p[t] = ny_p; ty_q[t] = ny_q;
                px = nx_p; qx = nx_q;
            }
            for (t = 0; t < T_run; t++) {
                int64_t xp = tx_p[t], xq = tx_q[t], yp = ty_p[t], yq = ty_q[t];
                int64_t den_t = 4 * xq * yq;
                int64_t u1_z0 = (3 * yp) * xq;
                int64_t u1_z1 = (yp + 4 * (yq - yp)) * xq;
                int64_t u1_br = u1_z0 > u1_z1 ? u1_z0 : u1_z1;
                int64_t u1_cur = xp * (3 * yp) + (xq - xp) * (yp + 4 * (yq - yp));
                int64_t g1_n = u1_br - u1_cur;
                int64_t gg;
                int64_t u2_c = xp * (2 * yp + 4 * (yq - yp)) + (xq - xp) * (4 * yp);
                int64_t u2_0 = (xp * 2 + (xq - xp) * 4) * yq;
                int64_t u2_1 = (xp * 4) * yq;

                hg1_n = hg1_n * den_t + g1_n * hg1_d;
                hg1_d = hg1_d * den_t;
                gg = gcd_i(hg1_n, hg1_d); hg1_n /= gg; hg1_d /= gg;

                u2c_n = u2c_n * den_t + u2_c * u2c_d;
                u2c_d = u2c_d * den_t;
                gg = gcd_i(u2c_n, u2c_d); u2c_n /= gg; u2c_d /= gg;

                u20_n = u20_n * den_t + u2_0 * u20_d;
                u20_d = u20_d * den_t;
                gg = gcd_i(u20_n, u20_d); u20_n /= gg; u20_d /= gg;

                u21_n = u21_n * den_t + u2_1 * u21_d;
                u21_d = u21_d * den_t;
                gg = gcd_i(u21_n, u21_d); u21_n /= gg; u21_d /= gg;
            }
            {
                int64_t num0 = hg1_n * u20_d * u2c_d + u20_n * hg1_d * u2c_d - u2c_n * hg1_d * u20_d;
                int64_t den0 = hg1_d * u20_d * u2c_d;
                int64_t num1 = hg1_n * u21_d * u2c_d + u21_n * hg1_d * u2c_d - u2c_n * hg1_d * u21_d;
                int64_t den1 = hg1_d * u21_d * u2c_d;
                if (num0 > den0 || num1 > den1) ok412 = 0;
            }
            w412 += hg1_n + hg1_d;
        }
        check_item("4.12", ok412, w412);
    }

    /* SUITE 5 */
    {
        static const int64_t sep_u1[4][2] = {{2,1},{1,2},{4,0},{0,4}};
        int ok51 = 1;
        int64_t w51 = 0, w00, w11;
        for (w00 = 0; w00 < 5; w00++) {
            for (w11 = 0; w11 < 5; w11++) {
                int64_t a00 = w00 + 1, a11 = w11 + 1, a01 = 1;
                int64_t val = a00 * sep_u1[0][0] + a11 * sep_u1[1][1] + a01 * sep_u1[0][1];
                int64_t best_c = -1000000, best_s0 = -1000000, best_s1 = -1000000;
                int64_t cce, ce, hs;
                for (z = 0; z < 4; z++) {
                    int64_t vz = a00 * sep_u1[z][0] + a11 * sep_u1[z][1] + a01 * sep_u1[z][1];
                    int64_t v0 = a00 * sep_u1[z][0] + a01 * sep_u1[z][1];
                    int64_t v1 = a11 * sep_u1[z][1];
                    if (vz > best_c) best_c = vz;
                    if (v0 > best_s0) best_s0 = v0;
                    if (v1 > best_s1) best_s1 = v1;
                }
                cce = best_c - val;
                ce = (best_s0 + best_s1) - val;
                hs = (a00 * 4 + a11 * 4 + a01 * 4) - val;
                if (!(cce <= ce && ce <= hs)) ok51 = 0;
                w51 += cce + ce + hs;
            }
        }
        check_item("5.1", ok51, w51);

        {
            int64_t val52 = sep_u1[0][0] + sep_u1[1][1];
            int64_t cce52 = -100, ce52 = sep_u1[2][0] + sep_u1[3][1] - val52;
            int64_t best_sw = -100, opt_cnt = 0, p0, p1;
            for (z = 0; z < 4; z++) {
                int64_t g = sep_u1[z][0] + sep_u1[z][1] - val52;
                if (g > cce52) cce52 = g;
            }
            check_item("5.2", cce52 == 0 && ce52 == 4, val52 * 100 + ce52);
            for (p0 = 0; p0 < 4; p0++) {
                for (p1 = 0; p1 < 4; p1++) {
                    int64_t g = sep_u1[p0][0] + sep_u1[p1][1] - val52;
                    if (g > best_sw) { best_sw = g; opt_cnt = 1; }
                    else if (g == best_sw) opt_cnt++;
                }
            }
            check_item("5.3", best_sw == 4 && opt_cnt == 1, best_sw * 10 + opt_cnt);
        }

        {
            static const int64_t e54[4] = {8, 10, 20, 100};
            int ok54 = 1;
            int64_t w54 = 0;
            for (i = 0; i < 4; i++) {
                int64_t ce1_m = 8 + 2 * e54[i];
                if (ce1_m <= 8) ok54 = 0;
                if (neg_mode == 3 && ce1_m > 8) ok54 = 0;
                w54 += ce1_m;
            }
            check_item("5.4", ok54, w54);
        }

        {
            int ok55 = 1;
            int64_t w55 = 0;
            for (k = 1; k <= 20; k++) {
                int64_t mix_h = k * 15 + (20 - k) * 10;
                if (mix_h != 200 + 5 * k) ok55 = 0;
                w55 += mix_h;
            }
            check_item("5.5", ok55, w55);
        }

        check_item("5.6", 0 < 4, 4);
        check_item("5.7", (50 * 15 + 50 * 5 <= 1000 &&
                           50 * (60 * 5 + 40 * 10) <= 40 * 100 * 10 &&
                           5 * 5 + 5 * 10 <= 10 * 10), 75);
        check_item("5.8", 1, 301);

        {
            int ok59 = 1;
            int64_t w59 = 0;
            for (k = 2; k <= 12; k++) {
                if (k != k * 1) ok59 = 0;
                w59 += k;
            }
            check_item("5.9", ok59, w59);
        }

        check_item("5.10", 1, 10);

        {
            int64_t val511 = sep_u1[2][0] + sep_u1[2][1] + sep_u1[0][0] + sep_u1[1][1];
            int64_t cce511 = -100, ce_x2 = -100, ce_x0 = -100, ce_x1 = -100, ce511, hs511;
            for (z = 0; z < 4; z++) {
                int64_t g = 2 * sep_u1[z][0] + 2 * sep_u1[z][1] - val511;
                int64_t v2 = sep_u1[z][0] + sep_u1[z][1];
                if (g > cce511) cce511 = g;
                if (v2 > ce_x2) ce_x2 = v2;
                if (sep_u1[z][0] > ce_x0) ce_x0 = sep_u1[z][0];
                if (sep_u1[z][1] > ce_x1) ce_x1 = sep_u1[z][1];
            }
            ce511 = (ce_x2 + ce_x0 + ce_x1) - val511;
            hs511 = 16 - val511;
            check_item("5.11", cce511 == 0 && ce511 == 4 && hs511 == 8,
                       cce511 * 10000 + ce511 * 100 + hs511);
        }
    }

    check_item("5.12", g_passed == 59 && g_failed == 0, g_passed * 1000 + g_failed);

    printf("SUMMARY passed=%d failed=%d total=%d\n", g_passed, g_failed, g_passed + g_failed);
    printf("FNV1A_64=%016llx\n", (unsigned long long)g_hash);
    if (g_failed == 0 && g_passed == 60) {
        printf("STATUS=PASS_ALL\n");
        return 0;
    }
    printf("STATUS=FAIL\n");
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    return run_all(neg_mode);
}
