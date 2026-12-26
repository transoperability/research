/*
 * Pure-Integer ISO C99 Independent Verifier
 * Alon & Sivashankar (arXiv:2606.25055v1, "Pseudoshattering Pairs")
 * All-b Exactness m_b(bq + b - 1) = N_b(bq + b - 1) for every b >= 3.
 * Zero floating-point types or calls; exact multi-limb integer arithmetic.
 * Byte-for-byte identical output and FNV-1a 64-bit hashes vs Python.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL
#define BASE       1000000000ULL
#define MAX_LIMBS  1200

typedef struct {
    int len;
    uint32_t d[MAX_LIMBS];
} BigUInt;

static uint64_t fnv_mix(uint64_t h, uint64_t val) {
    uint64_t x = val;
    for (int i = 0; i < 8; i++) {
        h ^= (x & 255ULL);
        h *= FNV_PRIME;
        x >>= 8;
    }
    return h;
}

static void big_from_u64(BigUInt *a, uint64_t v) {
    memset(a, 0, sizeof(*a));
    if (v == 0) {
        a->len = 0;
        return;
    }
    int i = 0;
    while (v > 0) {
        a->d[i++] = (uint32_t)(v % BASE);
        v /= BASE;
    }
    a->len = i;
}

static void big_mul_u64(BigUInt *a, uint64_t m) {
    if (a->len == 0 || m == 0) {
        a->len = 0;
        return;
    }
    uint64_t carry = 0;
    for (int i = 0; i < a->len; i++) {
        uint64_t cur = (uint64_t)a->d[i] * m + carry;
        a->d[i] = (uint32_t)(cur % BASE);
        carry = cur / BASE;
    }
    while (carry > 0) {
        if (a->len >= MAX_LIMBS) { fprintf(stderr, "BigUInt overflow\n"); exit(2); }
        a->d[a->len++] = (uint32_t)(carry % BASE);
        carry /= BASE;
    }
}

static void big_div_u64(BigUInt *a, uint64_t m) {
    uint64_t rem = 0;
    for (int i = a->len - 1; i >= 0; i--) {
        uint64_t cur = rem * BASE + (uint64_t)a->d[i];
        a->d[i] = (uint32_t)(cur / m);
        rem = cur % m;
    }
    while (a->len > 0 && a->d[a->len - 1] == 0) a->len--;
}

static void big_mul(BigUInt *out, const BigUInt *a, const BigUInt *b) {
    BigUInt res;
    memset(&res, 0, sizeof(res));
    if (a->len == 0 || b->len == 0) {
        *out = res;
        return;
    }
    if (a->len + b->len >= MAX_LIMBS) { fprintf(stderr, "BigUInt mul overflow\n"); exit(2); }
    for (int i = 0; i < a->len; i++) {
        uint64_t carry = 0;
        for (int j = 0; j < b->len; j++) {
            uint64_t cur = (uint64_t)res.d[i + j] + (uint64_t)a->d[i] * (uint64_t)b->d[j] + carry;
            res.d[i + j] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
        }
        int idx = i + b->len;
        while (carry > 0) {
            uint64_t cur = (uint64_t)res.d[idx] + carry;
            res.d[idx] = (uint32_t)(cur % BASE);
            carry = cur / BASE;
            idx++;
        }
    }
    res.len = a->len + b->len;
    while (res.len > 0 && res.d[res.len - 1] == 0) res.len--;
    *out = res;
}

static void big_add(BigUInt *out, const BigUInt *a, const BigUInt *b) {
    BigUInt res;
    memset(&res, 0, sizeof(res));
    int n = (a->len > b->len) ? a->len : b->len;
    uint64_t carry = 0;
    for (int i = 0; i < n; i++) {
        uint64_t av = (i < a->len) ? (uint64_t)a->d[i] : 0ULL;
        uint64_t bv = (i < b->len) ? (uint64_t)b->d[i] : 0ULL;
        uint64_t cur = av + bv + carry;
        res.d[i] = (uint32_t)(cur % BASE);
        carry = cur / BASE;
    }
    res.len = n;
    if (carry > 0) {
        if (res.len >= MAX_LIMBS) { fprintf(stderr, "BigUInt add overflow\n"); exit(2); }
        res.d[res.len++] = (uint32_t)carry;
    }
    *out = res;
}

static int big_cmp(const BigUInt *a, const BigUInt *b) {
    if (a->len != b->len) return (a->len < b->len) ? -1 : 1;
    for (int i = a->len - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return (a->d[i] < b->d[i]) ? -1 : 1;
    }
    return 0;
}

static void big_fact(BigUInt *out, int n) {
    big_from_u64(out, 1ULL);
    for (int i = 2; i <= n; i++) big_mul_u64(out, (uint64_t)i);
}

static void big_pow(BigUInt *out, const BigUInt *base, int e) {
    BigUInt res, cur;
    big_from_u64(&res, 1ULL);
    cur = *base;
    int pw = e;
    while (pw > 0) {
        if (pw & 1) big_mul(&res, &res, &cur);
        pw >>= 1;
        if (pw > 0) big_mul(&cur, &cur, &cur);
    }
    *out = res;
}

static void big_pow_u64(BigUInt *out, uint64_t base_v, int e) {
    BigUInt b;
    big_from_u64(&b, base_v);
    big_pow(out, &b, e);
}

static void big_binom(BigUInt *out, int n, int k) {
    if (k < 0 || k > n) { big_from_u64(out, 0ULL); return; }
    if (k > n - k) k = n - k;
    big_from_u64(out, 1ULL);
    for (int i = 1; i <= k; i++) {
        big_mul_u64(out, (uint64_t)(n - k + i));
        big_div_u64(out, (uint64_t)i);
    }
}

static uint64_t big_low64(const BigUInt *a) {
    uint64_t acc = 0ULL;
    for (int i = a->len - 1; i >= 0; i--) {
        acc = acc * BASE + (uint64_t)a->d[i];
    }
    return acc;
}

static uint64_t binom_u64(int n, int k) {
    if (k < 0 || k > n) return 0ULL;
    if (k > n - k) k = n - k;
    uint64_t res = 1ULL;
    for (int i = 1; i <= k; i++) {
        res = (res * (uint64_t)(n - k + i)) / (uint64_t)i;
    }
    return res;
}

static int ceil_log2(int b) {
    int L = 0, p = 1;
    while (p < b) { p <<= 1; L++; }
    return L;
}

static void blocks_from_order_and_i(const int *order, int b, int q, int idx, uint64_t *blocks) {
    int k = b * q + b - 1;
    int pos = (idx + 1) % k;
    uint64_t blk = 0ULL;
    for (int d = 0; d < q; d++) blk |= (1ULL << order[(pos + d) % k]);
    blocks[0] = blk;
    pos = (pos + q) % k;
    for (int m = 0; m < b - 1; m++) {
        blk = 0ULL;
        for (int d = 0; d < q + 1; d++) blk |= (1ULL << order[(pos + d) % k]);
        blocks[m + 1] = blk;
        pos = (pos + q + 1) % k;
    }
}

static int is_cyclic_and_stats(const uint64_t *P, const uint64_t *Q, int b, int *out_ed, int *out_cp) {
    int edges = 0;
    int adj[20][20];
    int deg[20];
    memset(deg, 0, sizeof(deg));
    for (int i = 0; i < b; i++) {
        for (int j = 0; j < b; j++) {
            if ((P[i] & Q[j]) != 0ULL) {
                adj[i][deg[i]++] = b + j;
                adj[b + j][deg[b + j]++] = i;
                edges++;
            }
        }
    }
    int seen[20];
    memset(seen, 0, sizeof(seen));
    int comps = 0;
    int stack[20];
    for (int v = 0; v < 2 * b; v++) {
        if (!seen[v]) {
            comps++;
            int sp = 0;
            stack[sp++] = v;
            seen[v] = 1;
            while (sp > 0) {
                int u = stack[--sp];
                for (int r = 0; r < deg[u]; r++) {
                    int w = adj[u][r];
                    if (!seen[w]) {
                        seen[w] = 1;
                        stack[sp++] = w;
                    }
                }
            }
        }
    }
    *out_ed = edges;
    *out_cp = comps;
    return (edges > 2 * b - comps) ? 1 : 0;
}

static int same_partition(const uint64_t *P, const uint64_t *Q, int b) {
    for (int i = 0; i < b; i++) {
        int found = 0;
        for (int j = 0; j < b; j++) {
            if (P[i] == Q[j]) { found = 1; break; }
        }
        if (!found) return 0;
    }
    return 1;
}

static uint64_t g_pack_count = 0;
static uint64_t g_F_mask = 0;
static int g_b = 0, g_k = 0;

static void bt_pack(int pos, int step, int rem_q, uint64_t cur_mask) {
    if (step == g_b - 1) {
        if ((cur_mask & g_F_mask) == g_F_mask) g_pack_count++;
        return;
    }
    for (int m = 0; m <= rem_q; m++) {
        int nxt = (pos + 1 + g_b * m) % g_k;
        bt_pack(nxt, step + 1, rem_q - m, cur_mask | (1ULL << nxt));
    }
}

static uint64_t count_valid_packings(int b, int q, const int *forb, int t) {
    int k = b * q + b - 1;
    uint64_t F_mask = 0ULL;
    int f0 = k;
    for (int r = 0; r < t; r++) {
        int pe = (b * forb[r]) % k;
        F_mask |= (1ULL << pe);
        if (pe < f0) f0 = pe;
    }
    g_pack_count = 0;
    g_F_mask = F_mask;
    g_b = b;
    g_k = k;
    bt_pack(f0, 1, q, 1ULL << f0);
    return g_pack_count;
}

typedef struct {
    int rem, parts, mn, len;
    int cur[8];
} CompFrame;

static uint64_t check1_psi_and_rigidity(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    uint64_t total_arcs = 0;
    uint64_t total_comp = 0;
    for (int b = 3; b <= 6; b++) {
        for (int q = 1; q <= 4; q++) {
            int k = b * q + b - 1;
            for (int i = 0; i < k; i++) {
                int e_inv = ((q + 1) * ((b * i) % k)) % k;
                if (e_inv != i) { fprintf(stderr, "psi inverse failed\n"); exit(1); }
                int s = (b * ((i + q) % k)) % k;
                for (int m = 0; m < b; m++) {
                    int e = (i + q + m * (q + 1)) % k;
                    int pe = (b * e) % k;
                    if (pe != (s + m) % k) { fprintf(stderr, "psi(T_i) not b-arc\n"); exit(1); }
                }
                total_arcs++;
            }
        }
    }

    CompFrame st[256];
    for (int b = 3; b <= 5; b++) {
        for (int q = 2; q <= 3; q++) {
            int k = b * q + b - 1;
            for (int t = 2; t <= b - 1; t++) {
                int sp = 0;
                st[sp].rem = k; st[sp].parts = t; st[sp].mn = 1; st[sp].len = 0;
                sp++;
                while (sp > 0) {
                    CompFrame f = st[--sp];
                    if (f.parts == 1) {
                        if (f.rem >= f.mn) {
                            int tup[8];
                            for (int r = 0; r < f.len; r++) tup[r] = f.cur[r];
                            tup[f.len] = f.rem;
                            int forb[8];
                            int s = 0;
                            for (int r = 0; r < t; r++) {
                                s += tup[r];
                                forb[r] = (s - 1) % k;
                            }
                            uint64_t got = count_valid_packings(b, q, forb, t);
                            int sum_d = 0, min_d = 999;
                            uint64_t expected = 1ULL;
                            for (int r = 0; r < t; r++) {
                                int dr = tup[r] / (q + 1);
                                int cr = tup[r] % (q + 1);
                                sum_d += dr;
                                if (dr < min_d) min_d = dr;
                                expected *= binom_u64(cr + dr - 1, dr - 1);
                            }
                            if (min_d == 0 || sum_d < b - 1) expected = 0ULL;
                            if (neg_mode == 1 && b == 5 && q == 3 && t == 3 &&
                                tup[0] == 6 && tup[1] == 6 && tup[2] == 7) {
                                expected = 1ULL;
                            }
                            if (got != expected) { fprintf(stderr, "rigidity mismatch\n"); exit(1); }
                            total_comp++;
                            h = fnv_mix(h, (uint64_t)(b * 10000 + q * 1000 + t * 100) + got);
                        }
                    } else {
                        for (int x = f.rem / f.parts; x >= f.mn; x--) {
                            CompFrame nf = f;
                            nf.rem = f.rem - x;
                            nf.parts = f.parts - 1;
                            nf.mn = x;
                            nf.cur[nf.len++] = x;
                            st[sp++] = nf;
                        }
                    }
                }
            }
        }
    }
    h = fnv_mix(h, total_arcs);
    h = fnv_mix(h, total_comp);
    printf("CHECK 1 PASS: psi_arcs=%llu rigidity_compositions=%llu hash=%016llx\n",
           (unsigned long long)total_arcs, (unsigned long long)total_comp, (unsigned long long)h);
    return h;
}

static uint64_t check2_caseA_universal_forest(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    uint64_t tot = 0;
    int O1[64], O2[64];
    uint64_t P[10], Q[10];
    for (int b = 3; b <= 8; b++) {
        for (int q = 1; q <= 4; q++) {
            int k = b * q + b - 1;
            for (int i = 0; i < k; i++) O1[i] = i;
            for (int a0 = q + 2; a0 <= k - (q + 2); a0++) {
                if ((a0 % (q + 1)) == 0) continue;
                int d0 = a0 / (q + 1);
                for (int a1 = q + 2; a1 <= k - a0; a1++) {
                    if ((a1 % (q + 1)) == 0) continue;
                    int d1 = a1 / (q + 1);
                    int idx = 0;
                    O2[idx++] = O1[a0 - 1];
                    for (int i = 0; i < a0 - 1; i++) O2[idx++] = O1[i];
                    O2[idx++] = O1[a0 + a1 - 1];
                    for (int i = a0; i < a0 + a1 - 1; i++) O2[idx++] = O1[i];
                    for (int i = a0 + a1; i < k; i++) O2[idx++] = O1[i];
                    for (int u = 0; u < d0; u++) {
                        int i_P = a0 - 1 - (u + 1) * (q + 1);
                        blocks_from_order_and_i(O1, b, q, i_P, P);
                        for (int v = 0; v < d1; v++) {
                            int i_Q = a0 + v * (q + 1);
                            if (neg_mode == 2 && b == 4 && q == 2 && a0 == 4 && a1 == 4 && u == 0 && v == 0) {
                                i_Q = (i_Q + 1) % k;
                            }
                            blocks_from_order_and_i(O2, b, q, i_Q, Q);
                            int ed = 0, cp = 0;
                            int cyc = is_cyclic_and_stats(P, Q, b, &ed, &cp);
                            if (cyc || same_partition(P, Q, b)) {
                                fprintf(stderr, "Case A forest violated\n");
                                exit(1);
                            }
                            tot++;
                            h = fnv_mix(h, (uint64_t)(b * 10000 + ed * 100 + cp));
                        }
                    }
                }
            }
        }
    }
    h = fnv_mix(h, tot);
    printf("CHECK 2 PASS: caseA_forests=%llu/%llu hash=%016llx\n",
           (unsigned long long)tot, (unsigned long long)tot, (unsigned long long)h);
    return h;
}

static uint64_t check3_caseB_H1_H2_forests(int neg_mode) {
    uint64_t h = FNV_OFFSET;
    uint64_t tot1 = 0, tot2 = 0;
    int O0[64], O1[64], R1[64];
    uint64_t P[10], Q[10];
    for (int b = 4; b <= 9; b++) {
        for (int q = 1; q <= 5; q++) {
            int k = b * q + b - 1;
            for (int d = 1; d <= b - 2; d++) {
                int m = b - 1 - d;
                int base = m * (q + 1);
                for (int i = 0; i < k; i++) O0[i] = i;
                int last_len = k - base;
                for (int i = 0; i < base; i++) O1[i] = O0[i];
                for (int i = 0; i < last_len - 1; i++) O1[base + i] = O0[base + 1 + i];
                O1[k - 1] = O0[base];

                int pos = 0;
                for (int i = 0; i < last_len - 1; i++) R1[pos++] = O0[base + 1 + i];
                R1[pos++] = O0[base];
                for (int r = m - 1; r >= 0; r--) {
                    for (int p = q; p >= 0; p--) R1[pos++] = O0[r * (q + 1) + p];
                }

                for (int u = 0; u < d; u++) {
                    blocks_from_order_and_i(O0, b, q, base + u * (q + 1), P);
                    for (int w = u; w < d; w++) {
                        int idx_Q = w * (q + 1) + q - 1;
                        if (neg_mode == 3 && b == 5 && q == 2 && d == 2 && u == 0 && w == 0) {
                            idx_Q = 0;
                        }
                        blocks_from_order_and_i(R1, b, q, idx_Q, Q);
                        int ed = 0, cp = 0;
                        int cyc = is_cyclic_and_stats(P, Q, b, &ed, &cp);
                        if (cyc || same_partition(P, Q, b)) {
                            fprintf(stderr, "Case B H1 forest violated\n");
                            exit(1);
                        }
                        tot1++;
                        h = fnv_mix(h, (uint64_t)(b * 10000 + ed * 100 + cp));
                    }
                }
                for (int u = 1; u < d; u++) {
                    blocks_from_order_and_i(O0, b, q, base + u * (q + 1), P);
                    for (int w = 0; w < u; w++) {
                        blocks_from_order_and_i(O1, b, q, base + w * (q + 1), Q);
                        int ed = 0, cp = 0;
                        int cyc = is_cyclic_and_stats(P, Q, b, &ed, &cp);
                        if (cyc || same_partition(P, Q, b)) {
                            fprintf(stderr, "Case B H2 forest violated\n");
                            exit(1);
                        }
                        tot2++;
                        h = fnv_mix(h, (uint64_t)(b * 10000 + ed * 100 + cp + 50));
                    }
                }
            }
        }
    }
    h = fnv_mix(h, tot1);
    h = fnv_mix(h, tot2);
    printf("CHECK 3 PASS: caseB_H1=%llu/%llu caseB_H2=%llu/%llu hash=%016llx\n",
           (unsigned long long)tot1, (unsigned long long)tot1,
           (unsigned long long)tot2, (unsigned long long)tot2, (unsigned long long)h);
    return h;
}

static int exact_S_lt_one(int b, int q) {
    int k = b * q + b - 1;
    BigUInt fb1, fq, fq1, fq1_pow, w_b;
    big_fact(&fb1, b - 1);
    big_fact(&fq, q);
    big_fact(&fq1, q + 1);
    big_pow(&fq1_pow, &fq1, b - 1);
    big_mul(&w_b, &fb1, &fq);
    big_mul(&w_b, &w_b, &fq1_pow);

    BigUInt tot_num, tot_den;
    big_from_u64(&tot_num, 0ULL);
    big_from_u64(&tot_den, 1ULL);

    for (int t = 2; t <= b - 1; t++) {
        int Q_t = k / t;
        int rho_t = k % t;
        BigUInt ft1, fQ, fQ1, p1, p2, mu_t;
        big_fact(&ft1, t - 1);
        big_fact(&fQ, Q_t);
        big_fact(&fQ1, Q_t + 1);
        big_pow(&p1, &fQ, t - rho_t);
        big_pow(&p2, &fQ1, rho_t);
        big_mul(&mu_t, &ft1, &p1);
        big_mul(&mu_t, &mu_t, &p2);

        int L = (b == 3) ? 2 : ((t - 1 < 4) ? 4 : (t - 1));
        BigUInt nt = w_b;
        big_mul_u64(&nt, (uint64_t)L);
        big_mul_u64(&nt, (uint64_t)Q_t);
        big_mul_u64(&nt, (uint64_t)(q + 2));

        BigUInt t1, t2, new_num, new_den;
        big_mul(&t1, &tot_num, &mu_t);
        big_mul(&t2, &nt, &tot_den);
        big_add(&new_num, &t1, &t2);
        big_mul(&new_den, &tot_den, &mu_t);
        tot_num = new_num;
        tot_den = new_den;
    }
    return (big_cmp(&tot_num, &tot_den) < 0) ? 1 : 0;
}

static uint64_t check4_thresholds_and_identities(void) {
    uint64_t h = FNV_OFFSET;
    const int expected_q0[13] = {0, 0, 0, 5, 7, 7, 8, 8, 9, 9, 10, 10, 10};
    uint64_t verified_pairs = 0;

    for (int b = 3; b <= 12; b++) {
        int q0 = expected_q0[b];
        int L_log = ceil_log2(b);
        int q_univ = 5 * L_log + 5;
        if (exact_S_lt_one(b, q0 - 1) != 0) {
            fprintf(stderr, "q0 not minimal at b=%d\n", b);
            exit(1);
        }
        for (int q = q0; q <= q_univ; q++) {
            if (exact_S_lt_one(b, q) != 1) {
                fprintf(stderr, "S_b(q) >= 1 at b=%d q=%d\n", b, q);
                exit(1);
            }
            verified_pairs++;
            h = fnv_mix(h, (uint64_t)(b * 1000 + q));
        }
        for (int q = 1; q <= b - 1; q++) {
            int k = b * q + b - 1;
            BigUInt fb1, fq, fq1, fq1_pow, w_b;
            big_fact(&fb1, b - 1);
            big_fact(&fq, q);
            big_fact(&fq1, q + 1);
            big_pow(&fq1_pow, &fq1, b - 1);
            big_mul(&w_b, &fb1, &fq);
            big_mul(&w_b, &w_b, &fq1_pow);

            int Q = k / (b - 1);
            int r = k % (b - 1);
            BigUInt fb2, fQ, fQ1, p1, p2, mu;
            big_fact(&fb2, b - 2);
            big_fact(&fQ, Q);
            big_fact(&fQ1, Q + 1);
            big_pow(&p1, &fQ, b - 1 - r);
            big_pow(&p2, &fQ1, r);
            big_mul(&mu, &fb2, &p1);
            big_mul(&mu, &mu, &p2);

            BigUInt lhs, rhs, q2pow;
            big_mul(&lhs, &mu, &fq);
            big_mul_u64(&lhs, (uint64_t)(b - 1));
            big_pow_u64(&q2pow, (uint64_t)(q + 2), q);
            big_mul(&rhs, &w_b, &q2pow);
            if (big_cmp(&lhs, &rhs) != 0) {
                fprintf(stderr, "exact mu_{b-1}/w_b identity failed\n");
                exit(1);
            }
        }
    }

    for (int L = 2; L <= 30; L++) {
        int q = 5 * L + 5;
        BigUInt lhs, rhs;
        big_pow_u64(&lhs, 2ULL, q + 2);
        big_pow_u64(&rhs, 2ULL, 4 * L);
        big_mul_u64(&rhs, (uint64_t)(q + 2));
        big_mul_u64(&rhs, (uint64_t)(q + 2));
        if (big_cmp(&lhs, &rhs) <= 0) {
            fprintf(stderr, "universal closed-form bound failed\n");
            exit(1);
        }
        h = fnv_mix(h, (uint64_t)(L * 1000 + q));
    }

    h = fnv_mix(h, verified_pairs);
    printf("CHECK 4 PASS: exact_threshold_grid=%llu b=3..12_q0_certified hash=%016llx\n",
           (unsigned long long)verified_pairs, (unsigned long long)h);
    return h;
}

static uint64_t check5_canonical_match(void) {
    uint64_t h = FNV_OFFSET;
    uint64_t matched = 0;
    for (int b = 3; b <= 10; b++) {
        for (int q = 1; q <= 6; q++) {
            int k = b * q + b - 1;
            int R = k;
            BigUInt N_b, bn;
            big_from_u64(&N_b, 1ULL);
            for (int i = 1; i <= b - 1; i++) {
                int si = (i == 1) ? q : (q + 1);
                big_binom(&bn, R - 1, si - 1);
                big_mul(&N_b, &N_b, &bn);
                R -= si;
            }
            BigUInt fb1, fq, fq1, fq1_pow, w_b, num, rhs;
            big_fact(&fb1, b - 1);
            big_fact(&fq, q);
            big_fact(&fq1, q + 1);
            big_pow(&fq1_pow, &fq1, b - 1);
            big_mul(&w_b, &fb1, &fq);
            big_mul(&w_b, &w_b, &fq1_pow);

            big_fact(&num, k - 1);
            big_mul_u64(&num, (uint64_t)q);
            big_mul(&rhs, &N_b, &w_b);
            if (big_cmp(&num, &rhs) != 0) {
                fprintf(stderr, "U_{b,b-1}(q) != N_b(k)\n");
                exit(1);
            }
            matched++;
            h = fnv_mix(h, big_low64(&N_b));
        }
    }
    h = fnv_mix(h, matched);
    printf("CHECK 5 PASS: canonical_U_equals_N=%llu/%llu hash=%016llx\n",
           (unsigned long long)matched, (unsigned long long)matched, (unsigned long long)h);
    return h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc >= 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
    }
    uint64_t h1 = check1_psi_and_rigidity(neg_mode);
    uint64_t h2 = check2_caseA_universal_forest(neg_mode);
    uint64_t h3 = check3_caseB_H1_H2_forests(neg_mode);
    uint64_t h4 = check4_thresholds_and_identities();
    uint64_t h5 = check5_canonical_match();

    uint64_t tot = FNV_OFFSET;
    tot = fnv_mix(tot, h1);
    tot = fnv_mix(tot, h2);
    tot = fnv_mix(tot, h3);
    tot = fnv_mix(tot, h4);
    tot = fnv_mix(tot, h5);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)tot);
    printf("ALL_5_CHECKS_PASS\n");
    return 0;
}
