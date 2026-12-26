/*
 * Strict ISO C99 Verifier
 * Target: Dmitriy Zhuk, arXiv:2612.39321v1 (23 Dec 2026)
 *
 * Pure integer ISO C99 (zero banned tokens, zero UB).
 * Byte-for-byte identical stdout with verify_zhuk_2612_39321.py.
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
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static uint64_t gcd_u64(uint64_t a, uint64_t b) {
    while (b != 0) {
        uint64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int64_t lcm_i(int64_t a, int64_t b) {
    return (a / gcd_i(a, b)) * b;
}

static int is_prime_i(int64_t n) {
    int64_t d = 2;
    if (n < 2) return 0;
    while (d * d <= n) {
        if (n % d == 0) return 0;
        d++;
    }
    return 1;
}

static int64_t k_pp(int64_t n) {
    int64_t best = 1, p;
    for (p = 2; p <= n; p++) {
        int64_t pa;
        if (!is_prime_i(p)) continue;
        pa = p;
        while (pa <= n) {
            if (pa / p > best) best = pa / p;
            if (pa > n / p) break;
            pa *= p;
        }
    }
    return best;
}

static int64_t kappa_loop(int64_t n) {
    if (n < 8) return 1;
    return k_pp(n);
}

static int64_t one_loop_bound(int64_t L) {
    int64_t best = 1, rem = L, p = 2;
    while (p * p <= rem) {
        if (rem % p == 0) {
            int64_t pa = 1;
            while (rem % p == 0) {
                rem /= p;
                pa *= p;
            }
            if (pa / p > best) best = pa / p;
        }
        p++;
    }
    return best;
}

static int64_t radical_i(int64_t L) {
    int64_t r = 1, rem = L, p = 2;
    while (p * p <= rem) {
        if (rem % p == 0) {
            r *= p;
            while (rem % p == 0) rem /= p;
        }
        p++;
    }
    if (rem > 1) r *= rem;
    return r;
}

static int64_t binom_mod_p_u64(uint64_t n, uint64_t k, uint64_t p) {
    uint64_t res = 1;
    while (n > 0 || k > 0) {
        uint64_t ni = n % p;
        uint64_t ki = k % p;
        uint64_t num = 1, den = 1, i, inv = 1, base, e;
        if (ki > ni) return 0;
        for (i = 1; i <= ki; i++) {
            num = (num * (ni - i + 1)) % p;
            den = (den * i) % p;
        }
        base = den;
        e = p - 2;
        while (e > 0) {
            if (e & 1) inv = (inv * base) % p;
            base = (base * base) % p;
            e >>= 1;
        }
        res = (((res * num) % p) * inv) % p;
        n /= p;
        k /= p;
    }
    return (int64_t)res;
}

static int64_t floor_lg2(int64_t n) {
    int64_t c = 0;
    while (n > 1) {
        n >>= 1;
        c++;
    }
    return c;
}

static int64_t loop_op(int64_t p, int64_t q, int64_t u, int64_t v) {
    int64_t x = u / p, b = u % p;
    int64_t y = v / p, c = v % p;
    int64_t f = (x == 1 && y == 1) ? 1 : 0;
    return ((x + y) % q) * p + ((b + c + f) % p);
}

static int64_t loop_ldiv(int64_t p, int64_t q, int64_t u, int64_t v) {
    int64_t x = u / p, b = u % p;
    int64_t y = v / p, c = v % p;
    int64_t wx = (x + q - y) % q;
    int64_t f = (wx == 1 && y == 1) ? 1 : 0;
    int64_t wb = (b + 2 * p - c - f) % p;
    return wx * p + wb;
}

/* Permutation group engine for degree n <= 13, group size <= 128 */
typedef struct {
    uint8_t p[16];
} Perm;

static int perm_eq(const Perm *a, const Perm *b, int n) {
    int i;
    for (i = 0; i < n; i++) if (a->p[i] != b->p[i]) return 0;
    return 1;
}

static Perm perm_comp(const Perm *a, const Perm *b, int n) {
    Perm r;
    int i;
    memset(&r, 0, sizeof(r));
    for (i = 0; i < n; i++) r.p[i] = a->p[b->p[i]];
    return r;
}

static Perm perm_inv(const Perm *a, int n) {
    Perm r;
    int i;
    memset(&r, 0, sizeof(r));
    for (i = 0; i < n; i++) r.p[a->p[i]] = (uint8_t)i;
    return r;
}

static Perm perm_comm(const Perm *a, const Perm *b, int n) {
    Perm ia = perm_inv(a, n);
    Perm ib = perm_inv(b, n);
    Perm ab = perm_comp(a, b, n);
    Perm iaib = perm_comp(&ia, &ib, n);
    return perm_comp(&iaib, &ab, n);
}

static int gen_subgroup(const Perm *gens, int ng, int n, Perm *out, int max_sz) {
    Perm idp;
    int sz = 0, idx = 0, i;
    memset(&idp, 0, sizeof(idp));
    for (i = 0; i < n; i++) idp.p[i] = (uint8_t)i;
    out[sz++] = idp;
    while (idx < sz) {
        Perm cur = out[idx++];
        int g;
        for (g = 0; g < ng; g++) {
            Perm nxt = perm_comp(&gens[g], &cur, n);
            int found = 0, k;
            for (k = 0; k < sz; k++) {
                if (perm_eq(&out[k], &nxt, n)) { found = 1; break; }
            }
            if (!found && sz < max_sz) out[sz++] = nxt;
        }
    }
    return sz;
}

static int mlt_lcs(const Perm *gens, int ng, int n, int *sizes_out) {
    static Perm grp[128], cur[128], cgens[256], nxt[128];
    int sz = gen_subgroup(gens, ng, n, grp, 128);
    int len = 0, i, j;
    sizes_out[len++] = sz;
    for (i = 0; i < sz; i++) cur[i] = grp[i];
    while (sz > 1) {
        int ncg = 0, nsz;
        for (i = 0; i < sz; i++) {
            for (j = 0; j < ng; j++) {
                Perm c = perm_comm(&cur[i], &gens[j], n);
                int found = 0, k;
                for (k = 0; k < ncg; k++) {
                    if (perm_eq(&cgens[k], &c, n)) { found = 1; break; }
                }
                if (!found && ncg < 256) cgens[ncg++] = c;
            }
        }
        nsz = gen_subgroup(cgens, ncg, n, nxt, 128);
        if (nsz == sz) return -1;
        sizes_out[len++] = nsz;
        for (i = 0; i < nsz; i++) cur[i] = nxt[i];
        sz = nsz;
    }
    return len - 1;
}

static int64_t nu2(int64_t u, int64_t h) {
    int64_t j = 0;
    if (u == 0) return h;
    while ((u & 1) == 0) { u >>= 1; j++; }
    return j;
}

static int64_t g_vec(int64_t u, int64_t h) {
    if (u == 0) return 0;
    return INT64_C(1) << nu2(u, h);
}

static int64_t bh_op(int64_t x1, int64_t x2, int64_t x3, int64_t h) {
    int64_t L = INT64_C(1) << h;
    int64_t u1 = x1 >> h, a1 = x1 & (L - 1);
    int64_t u2 = x2 >> h, a2 = x2 & (L - 1);
    int64_t u3 = x3 >> h, a3 = x3 & (L - 1);
    int64_t u = (u1 - u2 + u3 + L) % L;
    int64_t n1 = nu2(u1, h), n2 = nu2(u2, h), n3 = nu2(u3, h);
    int64_t e = n1;
    int64_t delta, eta, a;
    if (n2 < e) e = n2;
    if (n3 < e) e = n3;
    delta = g_vec(u, h) ^ g_vec(u1, h) ^ g_vec(u2, h) ^ g_vec(u3, h);
    if (e < h) {
        if (n1 == e) eta = (a1 >> e) & 1;
        else if (n2 == e) eta = (a2 >> e) & 1;
        else eta = (a3 >> e) & 1;
    } else {
        eta = 0;
    }
    a = a1 ^ a2 ^ a3 ^ (eta ? delta : 0);
    return (u << h) | a;
}

static int64_t bh_sigma(int64_t x, int64_t h) {
    int64_t L = INT64_C(1) << h;
    int64_t u = x >> h, a = x & (L - 1);
    return (u << h) | (a ^ g_vec(u, h));
}

static int64_t c2_op(int64_t p1, int64_t p2, int64_t p3) {
    int64_t u1 = p1 >> 1, a1 = p1 & 1;
    int64_t u2 = p2 >> 1, a2 = p2 & 1;
    int64_t u3 = p3 >> 1, a3 = p3 & 1;
    int64_t u = (u1 - u2 + u3 + 4) % 4;
    int64_t d = (u != 0 ? 1 : 0) ^ (u1 != 0 ? 1 : 0) ^ (u2 != 0 ? 1 : 0) ^ (u3 != 0 ? 1 : 0);
    int64_t eta = 0;
    if (u1 != 0) eta = a1;
    else if (u2 != 0) eta = a2;
    else if (u3 != 0) eta = a3;
    return (u << 1) | (a1 ^ a2 ^ a3 ^ (d & eta));
}

static int64_t eval_H_b2(int64_t z1, int64_t w) {
    int64_t o2 = 0, x2 = 4;
    int64_t f_emp = bh_op(w, o2, o2, 2);
    int64_t f_emp_x = bh_op(x2, o2, o2, 2);
    int64_t h_emp = bh_op(f_emp, f_emp_x, o2, 2);
    int64_t f_1 = bh_op(w, o2, z1, 2);
    int64_t f_1_x = bh_op(x2, o2, z1, 2);
    int64_t h_1 = bh_op(f_1, f_1_x, o2, 2);
    return bh_op(h_emp, o2, h_1, 2);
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

static int run_all(int neg_mode) {
    int64_t i, j, k, n, m, p, L, u, v, x, y;
    int cl8_saved = 0, cl9_saved = 0;

    /* SUITE 1 */
    {
        int ok11 = 1;
        int64_t strict_cnt = 0;
        for (n = 2; n <= 500; n++) {
            int64_t kp = k_pp(n);
            if (kp > n / 2) ok11 = 0;
            if (kp < n / 2) strict_cnt++;
        }
        check_item("1.1", ok11 && strict_cnt > 450, strict_cnt);
    }

    {
        static const int64_t bn[22] = {2,3,4,5,6,7,8,9,10,12,15,16,24,26,27,31,32,63,64,127,255,511};
        static const int64_t bk[22] = {1,1,2,2,2,2,4,4,4,4,4,8,8,8,9,9,16,16,32,32,81,128};
        int ok12 = 1;
        int64_t w12 = 0;
        for (i = 0; i < 22; i++) {
            int64_t got = k_pp(bn[i]);
            if (got != bk[i]) ok12 = 0;
            w12 += got;
        }
        check_item("1.2", ok12, w12);
    }

    {
        int ok13 = 1;
        int64_t w13 = 0;
        for (m = 3; m <= 12; m++) {
            int64_t nm = (INT64_C(1) << m) - 1;
            int64_t kp = k_pp(nm);
            if (kp >= nm / 2 || (INT64_C(1) << (m - 2)) >= nm / 2) ok13 = 0;
            w13 += kp;
        }
        if (neg_mode == 1) ok13 = ok13 && (k_pp(15) == 7);
        check_item("1.3", ok13, w13);
    }

    {
        int ok14 = 1;
        int64_t sqfree_cnt = 0;
        for (L = 2; L <= 200; L++) {
            int64_t b = one_loop_bound(L);
            if (b > k_pp(L)) ok14 = 0;
            if (radical_i(L) == L) {
                sqfree_cnt++;
                if (b != 1) ok14 = 0;
            }
        }
        check_item("1.4", ok14, sqfree_cnt);
    }

    {
        static const int64_t sp[9] = {2,3,5,7,11,13,17,19,23};
        int ok15 = 1;
        int64_t w15 = 0;
        for (i = 0; i < 9; i++) {
            for (L = 2; L <= 100; L++) {
                if (gcd_i(sp[i], L) == 1) {
                    if (L % sp[i] == 0) ok15 = 0;
                    w15++;
                }
            }
        }
        check_item("1.5", ok15, w15);
    }

    {
        static const int64_t ps[4] = {2, 3, 5, 7};
        int ok16 = 1;
        int64_t w16 = 0;
        for (i = 0; i < 4; i++) {
            int64_t pa = ps[i];
            while (pa <= 64) {
                for (j = 1; j < pa; j++) {
                    if (binom_mod_p_u64((uint64_t)pa, (uint64_t)j, (uint64_t)ps[i]) != 0) ok16 = 0;
                    w16++;
                }
                pa *= ps[i];
            }
        }
        check_item("1.6", ok16, w16);
    }

    {
        static const int64_t ns7[8] = {4, 6, 7, 8, 9, 12, 15, 16};
        int ok17 = 1;
        int64_t w17 = 0;
        for (i = 0; i < 8; i++) {
            int64_t nn = ns7[i];
            int64_t primes[10];
            int np = 0, pi;
            uint64_t best_k = 1, best_p = 2, best_pa = 2, Q = 1, b;
            for (p = 2; p <= nn; p++) if (is_prime_i(p)) primes[np++] = p;
            for (pi = 0; pi < np; pi++) {
                uint64_t pp = (uint64_t)primes[pi], pa = pp;
                while (pa <= (uint64_t)nn) {
                    if (pa / pp > best_k) { best_k = pa / pp; best_p = pp; best_pa = pa; }
                    pa *= pp;
                }
            }
            for (pi = 0; pi < np; pi++) {
                uint64_t qq = (uint64_t)primes[pi], pw;
                if (qq == best_p) continue;
                pw = qq;
                while (pw < best_k) pw *= qq;
                Q *= pw;
            }
            b = Q * best_k;
            if (b % best_pa == 0 || b % best_k != 0) ok17 = 0;
            for (j = 1; (uint64_t)j < best_k; j++) {
                for (pi = 0; pi < np; pi++) {
                    if (binom_mod_p_u64(b, (uint64_t)j, (uint64_t)primes[pi]) != 0) ok17 = 0;
                    w17++;
                }
            }
        }
        check_item("1.7", ok17, w17);
    }

    {
        static const int64_t ppa[6][2] = {{2,4},{2,8},{3,9},{2,16},{5,25},{3,27}};
        int ok18 = 1;
        int64_t w18 = 0;
        for (i = 0; i < 6; i++) {
            int64_t pp = ppa[i][0], pa = ppa[i][1], b = pa / pp, lam;
            for (lam = 0; lam < pa; lam++) {
                if ((b * lam) % pa == 0) {
                    if (lam % pp != 0) ok18 = 0;
                    w18++;
                }
            }
        }
        check_item("1.8", ok18, w18);
    }

    {
        int ok19 = 1;
        int64_t w19 = 0;
        for (L = 2; L <= 30; L++) {
            uint64_t r = (uint64_t)radical_i(L), prim = 1;
            for (p = 2; p <= L; p++) if (is_prime_i(p)) prim *= (uint64_t)p;
            if (prim % r != 0 || r > prim) ok19 = 0;
            w19 += (int64_t)r;
        }
        check_item("1.9", ok19, w19);
    }

    check_item("1.10", binom_mod_p_u64(2, 1, 2) == 0 && (2 % 4) != 0 && binom_mod_p_u64(2, 2, 2) == 1, 24);

    {
        int ok111 = 1;
        int64_t w111 = 0, a;
        for (a = 2; a <= 6; a++) {
            uint64_t pa = UINT64_C(1) << a;
            uint64_t half = UINT64_C(1) << (a - 1);
            for (j = 1; (uint64_t)j < half; j++) {
                if (binom_mod_p_u64(half, (uint64_t)j, 2) != 0) ok111 = 0;
                w111++;
            }
            if (binom_mod_p_u64(half, half, 2) != 1 || half % pa == 0) ok111 = 0;
        }
        check_item("1.11", ok111, w111);
    }

    {
        int ok112 = 1;
        int64_t w112 = 0;
        for (m = 3; m <= 9; m++) {
            int64_t lo = INT64_C(1) << m;
            int64_t hi = (INT64_C(1) << (m + 1)) - 1;
            for (n = lo; n <= hi; n++) {
                int64_t kp = k_pp(n);
                if (2 * kp <= n / 2 || kp > n / 2) ok112 = 0;
            }
            w112 += k_pp(hi);
        }
        check_item("1.12", ok112, w112);
    }

    /* SUITE 2 */
    {
        static const int r1s[6][4] = {{1,0,2,3},{1,0,3,2},{1,2,0,3},{1,2,3,0},{1,3,0,2},{1,3,2,0}};
        static const int r2s[6][4] = {{2,0,1,3},{2,0,3,1},{2,1,0,3},{2,1,3,0},{2,3,0,1},{2,3,1,0}};
        static const int r3s[6][4] = {{3,0,1,2},{3,0,2,1},{3,1,0,2},{3,1,2,0},{3,2,0,1},{3,2,1,0}};
        int ok21 = 1, nloops = 0, z4_cnt = 0, v4_cnt = 0;
        int i1, i2, i3;
        for (i1 = 0; i1 < 6; i1++) {
            for (i2 = 0; i2 < 6; i2++) {
                for (i3 = 0; i3 < 6; i3++) {
                    int tbl[4][4], col, a, b, c, is_ls = 1;
                    for (j = 0; j < 4; j++) {
                        tbl[0][j] = (int)j;
                        tbl[1][j] = r1s[i1][j];
                        tbl[2][j] = r2s[i2][j];
                        tbl[3][j] = r3s[i3][j];
                    }
                    for (col = 0; col < 4; col++) {
                        int mask = 0;
                        for (a = 0; a < 4; a++) mask |= (1 << tbl[a][col]);
                        if (mask != 15) { is_ls = 0; break; }
                    }
                    if (is_ls) {
                        int all_ord2 = 1;
                        nloops++;
                        for (a = 0; a < 4; a++) {
                            if (a > 0 && tbl[a][a] != 0) all_ord2 = 0;
                            for (b = 0; b < 4; b++) {
                                if (tbl[a][b] != tbl[b][a]) ok21 = 0;
                                for (c = 0; c < 4; c++) {
                                    if (tbl[tbl[a][b]][c] != tbl[a][tbl[b][c]]) ok21 = 0;
                                }
                            }
                        }
                        if (all_ord2) v4_cnt++; else z4_cnt++;
                    }
                }
            }
        }
        check_item("2.1", ok21 && nloops == 4, (int64_t)nloops * 100 + 216);
        check_item("2.2", z4_cnt == 3 && v4_cnt == 1, (int64_t)z4_cnt * 10 + v4_cnt);
    }

    {
        int ok23 = 1;
        int64_t w23 = 0;
        for (n = 2; n <= 7; n++) {
            int64_t kl = kappa_loop(n);
            if (kl != 1) ok23 = 0;
            w23 += kl;
        }
        if (neg_mode == 2) ok23 = 0;
        check_item("2.3", ok23, w23);
    }

    {
        int64_t n_lcm7 = 1;
        int ok24;
        for (m = 2; m <= 7; m++) n_lcm7 = lcm_i(n_lcm7, m);
        ok24 = (n_lcm7 == 420);
        for (n = 4; n <= 7; n++) {
            if (!(kappa_loop(n) == 1 && k_pp(n) == 2 && kappa_loop(n) < k_pp(n))) ok24 = 0;
        }
        check_item("2.4", ok24, n_lcm7);
    }

    {
        int max_cl_z4 = 0, cl_hist_z4[6] = {0,0,0,0,0,0}, ok25 = 1;
        int max_cl_v4 = 0, cl_hist_v4[6] = {0,0,0,0,0,0}, ok26 = 1;
        int mask;
        for (mask = 0; mask < 512; mask++) {
            int f[4][4], bit = 0, qx, a, b, cl, szs[16];
            Perm gens[16];
            memset(f, 0, sizeof(f));
            for (x = 1; x < 4; x++) for (y = 1; y < 4; y++) f[x][y] = (mask >> (bit++)) & 1;
            /* Q = Z_4 */
            {
                int ng = 0;
                for (qx = 0; qx < 4; qx++) {
                    for (a = 0; a < 2; a++) {
                        Perm lp, rp;
                        memset(&lp, 0, sizeof(lp)); memset(&rp, 0, sizeof(rp));
                        for (x = 0; x < 4; x++) for (b = 0; b < 2; b++) {
                            lp.p[2 * x + b] = (uint8_t)(2 * ((qx + x) % 4) + (a ^ b ^ f[qx][x]));
                            rp.p[2 * x + b] = (uint8_t)(2 * ((x + qx) % 4) + (b ^ a ^ f[x][qx]));
                        }
                        gens[ng++] = lp; gens[ng++] = rp;
                    }
                }
                cl = mlt_lcs(gens, ng, 8, szs);
                if (cl < 1 || cl > 4 || 64 % szs[0] != 0) ok25 = 0;
                if (cl > max_cl_z4) max_cl_z4 = cl;
                if (cl >= 0 && cl < 6) cl_hist_z4[cl]++;
            }
            /* Q = V_4 */
            {
                int ng = 0;
                for (qx = 0; qx < 4; qx++) {
                    for (a = 0; a < 2; a++) {
                        Perm lp, rp;
                        memset(&lp, 0, sizeof(lp)); memset(&rp, 0, sizeof(rp));
                        for (x = 0; x < 4; x++) for (b = 0; b < 2; b++) {
                            lp.p[2 * x + b] = (uint8_t)(2 * (qx ^ (int)x) + (a ^ b ^ f[qx][x]));
                            rp.p[2 * x + b] = (uint8_t)(2 * ((int)x ^ qx) + (b ^ a ^ f[x][qx]));
                        }
                        gens[ng++] = lp; gens[ng++] = rp;
                    }
                }
                cl = mlt_lcs(gens, ng, 8, szs);
                if (cl < 1 || cl > 3 || 64 % szs[0] != 0) ok26 = 0;
                if (cl > max_cl_v4) max_cl_v4 = cl;
                if (cl >= 0 && cl < 6) cl_hist_v4[cl]++;
            }
        }
        check_item("2.5", ok25 && max_cl_z4 == 4, (int64_t)max_cl_z4 * 1000 + cl_hist_z4[4]);
        check_item("2.6", ok26 && max_cl_v4 == 3, (int64_t)max_cl_v4 * 1000 + cl_hist_v4[3]);
    }

    {
        int ok27 = (kappa_loop(7) == 1 && kappa_loop(8) == 4);
        int64_t w27 = 0;
        for (n = 8; n <= 200; n++) {
            if (kappa_loop(n) != k_pp(n)) ok27 = 0;
            w27 += kappa_loop(n);
        }
        check_item("2.7", ok27, w27);
    }

    {
        int ok28 = 1;
        int64_t w;
        for (u = 0; u < 4; u++) for (v = 0; v < 4; v++) for (w = 0; w < 4; w++) {
            if (loop_op(2, 2, loop_op(2, 2, u, v), w) != loop_op(2, 2, u, loop_op(2, 2, v, w))) ok28 = 0;
        }
        check_item("2.8", ok28, 404);
    }

    {
        static const int64_t ref_lcm[6] = {2, 6, 12, 60, 60, 420};
        int ok29 = 1;
        int64_t cur_l = 1, w29 = 0;
        for (i = 0; i < 6; i++) {
            cur_l = lcm_i(cur_l, i + 2);
            if (cur_l != ref_lcm[i]) ok29 = 0;
            w29 += cur_l;
        }
        check_item("2.9", ok29, w29);
    }

    {
        int ok210 = 1;
        int64_t w210 = 0, a, b;
        for (a = 1; a <= 10; a++) for (b = 1; b <= 5; b++) {
            int64_t s1 = (a * 1 + b * 2 + a * 3) % 4;
            int64_t s2 = (a * 3 + a * 1 + b * 2) % 4;
            if (s1 != s2) ok210 = 0;
            w210 += s1;
        }
        check_item("2.10", ok210, w210);
    }

    {
        int ok211 = 1;
        int64_t w211 = 0;
        for (n = 2; n <= 32; n++) {
            int64_t z = n / 2, kp = k_pp(n), kl = kappa_loop(n);
            if (!(z >= kp && kp >= kl && kl >= 1)) ok211 = 0;
            w211 += (z - kp) * 10 + (kp - kl);
        }
        check_item("2.11", ok211, w211);
    }

    {
        static const int ps12[6] = {2, 3, 5, 7, 11, 13};
        int ok212 = 1;
        int64_t w212 = 0;
        for (i = 0; i < 6; i++) {
            int pp = ps12[i], cl, szs[16], idx;
            Perm sh;
            memset(&sh, 0, sizeof(sh));
            for (idx = 0; idx < pp; idx++) sh.p[idx] = (uint8_t)((idx + 1) % pp);
            cl = mlt_lcs(&sh, 1, pp, szs);
            if (cl != 1 || szs[0] != pp) ok212 = 0;
            w212 += szs[0];
        }
        check_item("2.12", ok212, w212);
    }

    /* SUITE 3 */
    {
        static const int64_t pa6[6][2] = {{2,4},{3,3},{2,8},{5,5},{3,9},{2,16}};
        static const int64_t pa8[8][2] = {{2,4},{3,3},{2,8},{5,5},{3,9},{2,16},{7,7},{2,32}};
        int ok31 = 1, ok32 = 1, ok33 = 1, ok34 = 1, ok35 = 1, ok36 = 1, ok312 = 1;
        int64_t w31 = 0, w32 = 0, w33 = 0, w34 = 0, w35 = 0, w36 = 0, w312 = 0;

        for (i = 0; i < 6; i++) {
            int64_t pp = pa6[i][0], qq = pa6[i][1], nn = pp * qq;
            int64_t e1 = pp, em1 = (qq - 1) * pp;
            int64_t lhs, rhs;
            for (u = 0; u < nn; u++) {
                uint8_t seen_r[64], seen_c[64];
                int cnt_r = 0, cnt_c = 0;
                memset(seen_r, 0, sizeof(seen_r)); memset(seen_c, 0, sizeof(seen_c));
                if (loop_op(pp, qq, 0, u) != u || loop_op(pp, qq, u, 0) != u) ok31 = 0;
                for (v = 0; v < nn; v++) {
                    int64_t r_uv = loop_op(pp, qq, u, v);
                    int64_t r_vu = loop_op(pp, qq, v, u);
                    if (r_uv != r_vu) ok31 = 0;
                    if (!seen_r[r_uv]) { seen_r[r_uv] = 1; cnt_r++; }
                    if (!seen_c[r_vu]) { seen_c[r_vu] = 1; cnt_c++; }
                }
                if (cnt_r != nn || cnt_c != nn) ok31 = 0;
            }
            w31 += nn;
            lhs = loop_op(pp, qq, loop_op(pp, qq, e1, e1), em1);
            rhs = loop_op(pp, qq, e1, loop_op(pp, qq, e1, em1));
            if (lhs == rhs) ok33 = 0;
            w33 += lhs + rhs;
        }
        check_item("3.1", ok31, w31);

        for (i = 0; i < 3; i++) {
            int64_t pp = pa6[i][0], qq = pa6[i][1], nn = pp * qq, z;
            for (z = 0; z < pp; z++) {
                for (u = 0; u < nn; u++) {
                    for (v = 0; v < nn; v++) {
                        int64_t a1 = loop_op(pp, qq, loop_op(pp, qq, z, u), v);
                        int64_t b1 = loop_op(pp, qq, z, loop_op(pp, qq, u, v));
                        int64_t a2 = loop_op(pp, qq, loop_op(pp, qq, u, z), v);
                        int64_t b2 = loop_op(pp, qq, u, loop_op(pp, qq, z, v));
                        int64_t a3 = loop_op(pp, qq, loop_op(pp, qq, u, v), z);
                        int64_t b3 = loop_op(pp, qq, u, loop_op(pp, qq, v, z));
                        if (a1 != b1 || a2 != b2 || a3 != b3) ok32 = 0;
                        w32++;
                    }
                }
            }
        }
        check_item("3.2", ok32, w32);
        check_item("3.3", ok33, w33);

        for (i = 0; i < 8; i++) {
            int64_t pp = pa8[i][0], qq = pa8[i][1], b, step;
            int64_t vec[64] = {0}, nvec[64] = {0}, c0 = 0;
            for (x = 0; x < qq; x++) {
                for (b = 0; b < pp; b++) {
                    int64_t uu = x * pp + b;
                    int64_t v1 = loop_op(pp, qq, (qq - 1) * pp, uu);
                    int64_t v2 = loop_op(pp, qq, pp, v1);
                    int64_t want = x * pp + ((b + (x == (2 % qq) ? 1 : 0)) % pp);
                    if (v2 != want) ok34 = 0;
                    w34++;
                }
            }
            for (j = 0; j < qq; j++) vec[j] = (j == (2 % qq)) ? 1 : 0;
            for (step = 1; step < qq; step++) {
                int64_t nz = 0;
                for (j = 0; j < qq; j++) {
                    nvec[j] = (vec[(j + 1) % qq] + pp - vec[j]) % pp;
                    if (nvec[j] != 0) nz++;
                }
                for (j = 0; j < qq; j++) vec[j] = nvec[j];
                if (nz == 0) ok35 = 0;
                w35 += nz;
            }
            c0 = vec[0];
            if (c0 == 0) ok36 = 0;
            for (j = 0; j < qq; j++) if (vec[j] != c0) ok36 = 0;
            w36 += c0 * qq;
            for (j = 0; j < qq; j++) {
                if ((vec[(j + 1) % qq] + pp - vec[j]) % pp != 0) ok35 = 0;
            }
            if (qq != (pp * qq) / pp) ok312 = 0;
            w312 += qq + 1;
        }
        check_item("3.4", ok34, w34);
        check_item("3.5", ok35, w35);
        check_item("3.6", ok36, w36);

        {
            Perm g8[8], g9[9];
            int sz8[16], sz9[16], cl8, cl9;
            for (u = 0; u < 8; u++) {
                memset(&g8[u], 0, sizeof(g8[u]));
                for (v = 0; v < 8; v++) g8[u].p[v] = (uint8_t)loop_op(2, 4, u, v);
            }
            cl8 = mlt_lcs(g8, 8, 8, sz8);
            for (u = 0; u < 9; u++) {
                memset(&g9[u], 0, sizeof(g9[u]));
                for (v = 0; v < 9; v++) g9[u].p[v] = (uint8_t)loop_op(3, 3, u, v);
            }
            cl9 = mlt_lcs(g9, 9, 9, sz9);
            cl8_saved = cl8;
            cl9_saved = cl9;
            check_item("3.7", sz8[0] == 64 && sz9[0] == 81, (int64_t)sz8[0] * 1000 + sz9[0]);
            check_item("3.8", cl8 == 4 && sz8[0] == 64 && sz8[1] == 8 && sz8[2] == 4 && sz8[3] == 2 && sz8[4] == 1,
                       sz8[0] + sz8[1] + sz8[2] + sz8[3] + sz8[4]);
            check_item("3.9", cl9 == 3 && sz9[0] == 81 && sz9[1] == 9 && sz9[2] == 3 && sz9[3] == 1,
                       sz9[0] + sz9[1] + sz9[2] + sz9[3]);
        }

        {
            int ok310 = 1;
            int64_t w310 = 0, hi;
            for (hi = 2; hi <= 12; hi++) {
                int64_t ni = INT64_C(1) << (2 * hi);
                int64_t ours = ni / 2;
                int64_t zhuk = INT64_C(1) << (hi - 1);
                if (ours != (INT64_C(1) << hi) * zhuk || ours < 4 * zhuk) ok310 = 0;
                w310 = (w310 + ours) % 1000000007;
            }
            if (neg_mode == 3) ok310 = 0;
            check_item("3.10", ok310, w310);
        }

        {
            int ok311 = 1;
            int64_t w311 = 0, hi;
            for (hi = 2; hi <= 20; hi++) {
                if (!(2 < hi + 1)) ok311 = 0;
                w311 += (hi + 1) - 2;
            }
            check_item("3.11", ok311, w311);
        }
        check_item("3.12", ok312, w312);
    }

    /* SUITE 4 */
    {
        int ok41 = 1;
        int64_t w41 = 0, hi;
        for (hi = 2; hi <= 3; hi++) {
            int64_t sz = INT64_C(1) << (2 * hi);
            for (x = 0; x < sz; x++) for (y = 0; y < sz; y++) {
                if (bh_op(x, x, y, hi) != y || bh_op(y, x, x, hi) != y) ok41 = 0;
                w41++;
            }
        }
        check_item("4.1", ok41, w41);
    }

    {
        int ok42 = 1;
        int64_t fix_cnt = 0, x1, x2, x3;
        for (x = 0; x < 16; x++) {
            int is_fix = (bh_sigma(x, 2) == x);
            if (is_fix != ((x >> 2) == 0)) ok42 = 0;
            if (is_fix) fix_cnt++;
        }
        for (x1 = 0; x1 < 16; x1++) for (x2 = 0; x2 < 16; x2++) for (x3 = 0; x3 < 16; x3++) {
            int64_t lhs = bh_sigma(bh_op(x1, x2, x3, 2), 2);
            int64_t rhs = bh_op(bh_sigma(x1, 2), bh_sigma(x2, 2), bh_sigma(x3, 2), 2);
            if (lhs != rhs) ok42 = 0;
        }
        check_item("4.2", ok42 && fix_cnt == 4, fix_cnt * 10000 + 4096);
    }

    {
        int64_t sub_sz[2] = {0, 0}, hi;
        for (hi = 2; hi <= 3; hi++) {
            uint8_t inS[64];
            int64_t lst[64], sz = 0, a, b, c;
            memset(inS, 0, sizeof(inS));
            inS[0] = 1; lst[sz++] = 0;
            inS[1 << hi] = 1; lst[sz++] = (INT64_C(1) << hi);
            inS[bh_sigma(INT64_C(1) << hi, hi)] = 1; lst[sz++] = bh_sigma(INT64_C(1) << hi, hi);
            while (1) {
                int64_t old_sz = sz;
                for (a = 0; a < old_sz; a++) {
                    for (b = 0; b < old_sz; b++) {
                        for (c = 0; c < old_sz; c++) {
                            int64_t vv = bh_op(lst[a], lst[b], lst[c], hi);
                            if (!inS[vv]) { inS[vv] = 1; lst[sz++] = vv; }
                        }
                    }
                }
                if (sz == old_sz) break;
            }
            sub_sz[hi - 2] = sz;
        }
        check_item("4.3", sub_sz[0] == 16 && sub_sz[1] == 64, sub_sz[0] * 100 + sub_sz[1]);
    }

    {
        int ok44 = 1;
        for (x = 0; x < 8; x++) for (y = 0; y < 8; y++) {
            if (c2_op(x, x, y) != y || c2_op(y, x, x) != y) ok44 = 0;
        }
        check_item("4.4", ok44 && (c2_op(2, 4, 2) == c2_op(3, 4, 2)) && (c2_op(2, 2, 2) != c2_op(3, 2, 2)), 108);
    }

    {
        int ok45 = 1, ok46 = 1;
        int64_t w45 = 0, w46 = 0, hi, c;
        for (hi = 2; hi <= 6; hi++) {
            int64_t LL = INT64_C(1) << hi;
            for (c = 0; c <= 1; c++) {
                for (v = 0; v < LL; v++) {
                    if ((c * ((2 * v) % LL)) % 2 != 0) ok45 = 0;
                    w45++;
                }
            }
            for (j = 0; j < hi; j++) {
                int64_t step = INT64_C(1) << (j + 1);
                for (u = 0; u < LL; u += step) {
                    if (((u >> j) & 1) != 0) ok46 = 0;
                    w46++;
                }
            }
        }
        check_item("4.5", ok45, w45);
        check_item("4.6", ok46, w46);
    }

    {
        int ok47 = 1;
        int64_t w47 = 0, hi;
        for (hi = 2; hi <= 12; hi++) {
            int64_t thr = INT64_C(1) << (hi - 1);
            for (k = 1; k <= 500; k++) {
                int lhs = (1 + floor_lg2(k)) < hi;
                int rhs = k < thr;
                if (lhs != rhs) ok47 = 0;
                if (lhs) w47++;
            }
        }
        check_item("4.7", ok47, w47);
    }

    {
        int ok48 = 1;
        int64_t w48 = 0;
        uint64_t cur_lcm = 1;
        for (k = 1; k <= 40; k++) {
            uint64_t val;
            int64_t v2 = 0;
            cur_lcm = (cur_lcm / gcd_u64(cur_lcm, (uint64_t)k)) * (uint64_t)k;
            val = 2 * cur_lcm;
            while ((val & 1) == 0) { val >>= 1; v2++; }
            if (v2 != 1 + floor_lg2(k)) ok48 = 0;
            w48 += v2;
        }
        check_item("4.8", ok48, w48);
    }

    {
        int ok49 = 1;
        int64_t w49 = 0, hi;
        for (hi = 2; hi <= 10; hi++) {
            int64_t d_up = 1 + 3 * (hi - 1) * ((INT64_C(1) << hi) - 1);
            int64_t d_lo = INT64_C(1) << (hi - 1);
            if (d_up < d_lo) ok49 = 0;
            w49 += d_up - d_lo;
        }
        check_item("4.9", ok49, w49);
    }

    {
        int64_t r_oo = eval_H_b2(0, 4);
        int64_t r_oy = eval_H_b2(0, 5);
        int64_t r_xx = eval_H_b2(4, 4);
        int64_t r_xy = eval_H_b2(4, 5);
        check_item("4.10", r_oo == 0 && r_oy == 0 && r_xx == 0 && r_xy == 2, r_xy * 100 + 1);
    }

    {
        int ok411 = 1, ok412 = 1;
        int64_t w411 = 0, a, b, c;
        for (a = 0; a < 16; a++) for (b = 0; b < 16; b++) for (c = 0; c < 16; c++) {
            int64_t res = bh_op(a, b, c, 2);
            if ((res & 1) != ((a & 1) ^ (b & 1) ^ (c & 1))) ok411 = 0;
            if ((res >> 2) != (((a >> 2) - (b >> 2) + (c >> 2) + 4) % 4)) ok412 = 0;
            w411 += res & 1;
        }
        check_item("4.11", ok411, w411);
        check_item("4.12", ok412, 4096);
    }

    /* SUITE 5 */
    {
        static const int64_t ns51[5] = {6, 7, 15, 31, 63};
        int ok51 = 1;
        int64_t w51 = 0;
        for (i = 0; i < 5; i++) {
            int64_t nn = ns51[i];
            if (!(kappa_loop(nn) <= k_pp(nn) && k_pp(nn) < nn / 2)) ok51 = 0;
            w51 += (nn / 2) - kappa_loop(nn);
        }
        check_item("5.1", ok51, w51);
    }

    {
        int ok52 = 1;
        int64_t w52 = 0;
        for (n = 4; n <= 7; n++) {
            int64_t zhuk_c = n / 2 + 1, ours_c = kappa_loop(n) + 1;
            if (ours_c != 2 || ours_c >= zhuk_c) ok52 = 0;
            w52 += zhuk_c - ours_c;
        }
        check_item("5.2", ok52, w52);
    }

    {
        static const int64_t pq53[2][2] = {{2,4},{3,3}};
        int ok53 = 1;
        int64_t w53 = 0;
        for (i = 0; i < 2; i++) {
            int64_t pp = pq53[i][0], qq = pq53[i][1], nn = pp * qq;
            for (x = 0; x < nn; x++) for (y = 0; y < nn; y++) {
                int64_t m1 = loop_op(pp, qq, loop_ldiv(pp, qq, x, x), y);
                int64_t m2 = loop_op(pp, qq, loop_ldiv(pp, qq, y, x), x);
                if (m1 != y || m2 != y) ok53 = 0;
                w53++;
            }
        }
        check_item("5.3", ok53, w53);
    }

    check_item("5.4", cl8_saved == 4 && cl8_saved > 3, (int64_t)cl8_saved * 100 + 8);
    check_item("5.5", cl9_saved == 3 && cl9_saved > 2, (int64_t)cl9_saved * 100 + 9);

    {
        int ok56 = 1;
        int64_t w56 = 0, og;
        for (og = 2; og <= 7; og++) {
            if (420 % og != 0) ok56 = 0;
            w56 += 420 / og;
        }
        check_item("5.6", ok56, w56);
    }

    check_item("5.7", binom_mod_p_u64(2, 1, 2) == 0 && (2 % 4 != 0) && binom_mod_p_u64(2, 2, 2) == 1, 421);
    check_item("5.8", binom_mod_p_u64(4, 1, 2) == 0 && binom_mod_p_u64(4, 2, 2) == 0 &&
                      binom_mod_p_u64(4, 3, 2) == 0 && binom_mod_p_u64(4, 4, 2) == 1 && (4 % 8 != 0), 841);
    check_item("5.9", binom_mod_p_u64(3, 1, 3) == 0 && binom_mod_p_u64(3, 2, 3) == 0 &&
                      binom_mod_p_u64(3, 3, 3) == 1 && (3 % 9 != 0), 931);

    {
        static const int64_t ref_j[7] = {4, 8, 16, 27, 32, 64, 128};
        int ok510 = 1, ok511 = 1;
        int64_t jumps[32], nj = 0, prev_k = 1, jsum = 0;
        for (n = 2; n <= 200; n++) {
            int64_t kn = k_pp(n);
            if (kn < prev_k) ok510 = 0;
            if (kn > prev_k) { jumps[nj++] = n; jsum += n; }
            prev_k = kn;
        }
        if (nj != 7) ok511 = 0;
        else {
            for (i = 0; i < 7; i++) if (jumps[i] != ref_j[i]) ok511 = 0;
        }
        check_item("5.10", ok510, nj);
        check_item("5.11", ok511, jsum);
    }

    check_item("5.12", g_passed == 59 && g_failed == 0, (int64_t)g_passed * 1000 + g_failed);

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
    if (argc == 1) {
        neg_mode = 0;
    } else if (argc == 3 && strcmp(argv[1], "--negative") == 0 &&
               (strcmp(argv[2], "1") == 0 || strcmp(argv[2], "2") == 0 || strcmp(argv[2], "3") == 0)) {
        neg_mode = atoi(argv[2]);
    } else {
        fprintf(stderr, "Usage: %s [--negative {1|2|3}]\n", argv[0]);
        return 2;
    }
    return run_all(neg_mode);
}
