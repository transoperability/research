/*
 * Float-Free ISO C99 Verifier for High-Probability O(log log n)-Round Leader Election on K_n:
 * High-Probability (1 - n^{-c}) Doubly-Logarithmic Leader Election
 * on K_n in Graphical Reconfigurable Circuits (Artmann, Kokkou, Michail & Padalkin, arXiv:2612.37302v1).
 *
 * Bit-exact parity with verify_grc_kn_whp_loglogn_le_6zero.py (CROSS_LANG_XDIFF=0).
 * Pure integer arithmetic (custom arbitrary-precision uint32 limbs for Suite B/C exact powers).
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FNV_OFFSET 14695981039346656037ULL
#define FNV_PRIME  1099511628211ULL

static void fail_msg(const char *msg) {
    fprintf(stderr, "FAIL: %s\n", msg);
    exit(1);
}

static void check(int cond, const char *msg) {
    if (!cond) {
        fail_msg(msg);
    }
}

static int ceil_log2_int(int x) {
    int k = 0;
    int p = 1;
    check(x >= 1, "ceil_log2 domain");
    while (p < x) {
        p = p + p;
        k = k + 1;
    }
    return k;
}

static uint64_t fnv_mix_u64(uint64_t h, uint64_t x) {
    int i;
    for (i = 0; i < 8; ++i) {
        h = (h ^ (x & 255ULL)) * FNV_PRIME;
        x >>= 8;
    }
    return h;
}

static uint64_t xorshift64(uint64_t s) {
    s ^= (s << 13);
    s ^= (s >> 7);
    s ^= (s << 17);
    return s;
}

/* ---- Arbitrary-precision unsigned big integer (base 2^32, max 192 limbs = 6144 bits) ---- */
#define MAX_LIMBS 192

typedef struct {
    int len;
    uint32_t d[MAX_LIMBS];
} BigU;

static void big_zero(BigU *a) {
    a->len = 0;
}

static void big_from_u64(BigU *a, uint64_t v) {
    a->len = 0;
    while (v > 0) {
        check(a->len < MAX_LIMBS, "big_from_u64 overflow");
        a->d[a->len++] = (uint32_t)(v & 0xFFFFFFFFULL);
        v >>= 32;
    }
}

static uint64_t big_low64(const BigU *a) {
    uint64_t lo = (a->len >= 1) ? (uint64_t)a->d[0] : 0ULL;
    uint64_t hi = (a->len >= 2) ? (uint64_t)a->d[1] : 0ULL;
    return lo | (hi << 32);
}

static int big_cmp(const BigU *a, const BigU *b) {
    int i;
    if (a->len != b->len) {
        return (a->len < b->len) ? -1 : 1;
    }
    for (i = a->len - 1; i >= 0; --i) {
        if (a->d[i] != b->d[i]) {
            return (a->d[i] < b->d[i]) ? -1 : 1;
        }
    }
    return 0;
}

static void big_add(BigU *dst, const BigU *a, const BigU *b) {
    int n = (a->len > b->len) ? a->len : b->len;
    int i;
    uint64_t carry = 0;
    BigU out;
    out.len = 0;
    for (i = 0; i < n || carry > 0; ++i) {
        uint64_t av = (i < a->len) ? (uint64_t)a->d[i] : 0ULL;
        uint64_t bv = (i < b->len) ? (uint64_t)b->d[i] : 0ULL;
        uint64_t s = av + bv + carry;
        check(out.len < MAX_LIMBS, "big_add overflow");
        out.d[out.len++] = (uint32_t)(s & 0xFFFFFFFFULL);
        carry = s >> 32;
    }
    *dst = out;
}

static void big_sub(BigU *dst, const BigU *a, const BigU *b) {
    int i;
    uint64_t borrow = 0;
    BigU out;
    check(big_cmp(a, b) >= 0, "big_sub underflow");
    out.len = a->len;
    for (i = 0; i < a->len; ++i) {
        uint64_t av = (uint64_t)a->d[i];
        uint64_t bv = (i < b->len) ? (uint64_t)b->d[i] : 0ULL;
        uint64_t sub = bv + borrow;
        if (av >= sub) {
            out.d[i] = (uint32_t)(av - sub);
            borrow = 0;
        } else {
            out.d[i] = (uint32_t)((1ULL << 32) + av - sub);
            borrow = 1;
        }
    }
    while (out.len > 0 && out.d[out.len - 1] == 0) {
        out.len--;
    }
    *dst = out;
}

static void big_mul_u32(BigU *dst, const BigU *a, uint32_t m) {
    int i;
    uint64_t carry = 0;
    BigU out;
    if (m == 0 || a->len == 0) {
        big_zero(dst);
        return;
    }
    out.len = 0;
    for (i = 0; i < a->len; ++i) {
        uint64_t p = (uint64_t)a->d[i] * (uint64_t)m + carry;
        check(out.len < MAX_LIMBS, "big_mul_u32 overflow");
        out.d[out.len++] = (uint32_t)(p & 0xFFFFFFFFULL);
        carry = p >> 32;
    }
    while (carry > 0) {
        check(out.len < MAX_LIMBS, "big_mul_u32 carry overflow");
        out.d[out.len++] = (uint32_t)(carry & 0xFFFFFFFFULL);
        carry >>= 32;
    }
    *dst = out;
}

static void big_mul(BigU *dst, const BigU *a, const BigU *b) {
    BigU out;
    int i, j;
    if (a->len == 0 || b->len == 0) {
        big_zero(dst);
        return;
    }
    check(a->len + b->len <= MAX_LIMBS, "big_mul overflow");
    memset(&out, 0, sizeof(out));
    for (i = 0; i < a->len; ++i) {
        uint64_t carry = 0;
        for (j = 0; j < b->len; ++j) {
            uint64_t cur = (uint64_t)out.d[i + j] + (uint64_t)a->d[i] * (uint64_t)b->d[j] + carry;
            out.d[i + j] = (uint32_t)(cur & 0xFFFFFFFFULL);
            carry = cur >> 32;
        }
        if (carry > 0) {
            out.d[i + b->len] = (uint32_t)((uint64_t)out.d[i + b->len] + carry);
        }
    }
    out.len = a->len + b->len;
    while (out.len > 0 && out.d[out.len - 1] == 0) {
        out.len--;
    }
    *dst = out;
}

static void big_shl(BigU *dst, const BigU *a, int shift) {
    int word_s = shift / 32;
    int bit_s = shift % 32;
    int i;
    uint64_t carry = 0;
    BigU out;
    if (a->len == 0) {
        big_zero(dst);
        return;
    }
    check(a->len + word_s + 1 <= MAX_LIMBS, "big_shl overflow");
    memset(&out, 0, sizeof(out));
    for (i = 0; i < a->len; ++i) {
        uint64_t v = ((uint64_t)a->d[i] << bit_s) | carry;
        out.d[i + word_s] = (uint32_t)(v & 0xFFFFFFFFULL);
        carry = v >> 32;
    }
    out.len = a->len + word_s;
    if (carry > 0) {
        out.d[out.len++] = (uint32_t)carry;
    }
    *dst = out;
}

static void big_pow_u32(BigU *dst, uint32_t base, int exp_n) {
    BigU res, b;
    int e = exp_n;
    big_from_u64(&res, 1ULL);
    big_from_u64(&b, (uint64_t)base);
    while (e > 0) {
        if (e & 1) {
            big_mul(&res, &res, &b);
        }
        e >>= 1;
        if (e > 0) {
            big_mul(&b, &b, &b);
        }
    }
    *dst = res;
}

/* ---- Suite A: Exact Round-by-Round GRC Simulator on K_n ---- */
#define MAX_N 64
#define MAX_L 32

static int g_p2n[MAX_N][MAX_N];
static int g_n2p[MAX_N][MAX_N];
static int g_p2n_alt[MAX_N][MAX_N];
static int g_n2p_alt[MAX_N][MAX_N];

static uint64_t make_adversarial_ports(int n, int mode, uint64_t st,
                                       int p2n[MAX_N][MAX_N], int n2p[MAX_N][MAX_N]) {
    int u, v, p, i, m;
    for (u = 0; u < n; ++u) {
        int nbrs[MAX_N];
        m = 0;
        for (v = 0; v < n; ++v) {
            if (v != u) {
                nbrs[m++] = v;
            }
        }
        if (mode == 0) {
            int tmp[MAX_N];
            int shift = u % m;
            for (i = 0; i < m; ++i) {
                tmp[i] = nbrs[(i + shift) % m];
            }
            for (i = 0; i < m; ++i) {
                nbrs[i] = tmp[i];
            }
        } else if (mode == 1) {
            for (i = 0; i < m / 2; ++i) {
                int t = nbrs[i];
                nbrs[i] = nbrs[m - 1 - i];
                nbrs[m - 1 - i] = t;
            }
        } else {
            for (i = m - 1; i > 0; --i) {
                uint64_t j;
                int t;
                st = xorshift64(st);
                j = st % (uint64_t)(i + 1);
                t = nbrs[i];
                nbrs[i] = nbrs[(int)j];
                nbrs[(int)j] = t;
            }
        }
        for (v = 0; v < n; ++v) {
            n2p[u][v] = -1;
        }
        for (p = 0; p < m; ++p) {
            p2n[u][p] = nbrs[p];
            n2p[u][nbrs[p]] = p;
        }
    }
    return st;
}

static void grc_singleton_round(int n, int p2n[MAX_N][MAX_N], int n2p[MAX_N][MAX_N],
                                const unsigned char bm[MAX_N][MAX_N],
                                unsigned char heard[MAX_N][MAX_N]) {
    int u, p;
    for (u = 0; u < n; ++u) {
        for (p = 0; p < n - 1; ++p) {
            heard[u][p] = 0;
            if (bm[u][p] == 0) {
                int v = p2n[u][p];
                int pv = n2p[v][u];
                if (bm[v][pv] == 1) {
                    heard[u][p] = 1;
                }
            }
        }
    }
}

typedef struct {
    int n_leaders;
    int first_leader;
    int non_leaders;
    int rounds_used;
    int bstar;
} PhaseRes;

static PhaseRes simulate_phase(int n, int ell, int p2n[MAX_N][MAX_N], int n2p[MAX_N][MAX_N],
                               const int in_c[MAX_N], const int helper_label[MAX_N],
                               const unsigned char coins[MAX_N][MAX_L], int faulty_unique) {
    int L_prime = 1 << ell;
    static unsigned char bm[MAX_N][MAX_N];
    static unsigned char h0[MAX_N][MAX_N];
    static unsigned char h1[MAX_N][MAX_N];
    static unsigned char ht[MAX_N][MAX_N];
    static unsigned char ha[MAX_N][MAX_N];
    static unsigned char hb[MAX_N][MAX_N];
    static unsigned char hfin[MAX_N][MAX_N];
    static int cand_lab[MAX_N][MAX_N];
    int is_lead[MAX_N];
    int u, p, t;
    PhaseRes res;

    /* Round 0: C beeps, H listens */
    for (u = 0; u < n; ++u) {
        for (p = 0; p < n - 1; ++p) {
            bm[u][p] = (unsigned char)(in_c[u] == 1 ? 1 : 0);
        }
    }
    grc_singleton_round(n, p2n, n2p, bm, h0);

    /* Round 1: H beeps, C listens */
    for (u = 0; u < n; ++u) {
        for (p = 0; p < n - 1; ++p) {
            bm[u][p] = (unsigned char)(in_c[u] == 0 ? 1 : 0);
        }
    }
    grc_singleton_round(n, p2n, n2p, bm, h1);

    /* Rounds 2..1+ell: helpers send ell-bit label */
    for (u = 0; u < n; ++u) {
        for (p = 0; p < n - 1; ++p) {
            cand_lab[u][p] = 0;
        }
    }
    for (t = 0; t < ell; ++t) {
        for (u = 0; u < n; ++u) {
            int bit = (in_c[u] == 0) ? ((helper_label[u] >> t) & 1) : 0;
            for (p = 0; p < n - 1; ++p) {
                bm[u][p] = (unsigned char)((bit == 1 && h0[u][p] == 1) ? 1 : 0);
            }
        }
        grc_singleton_round(n, p2n, n2p, bm, ht);
        for (u = 0; u < n; ++u) {
            if (in_c[u] == 1) {
                for (p = 0; p < n - 1; ++p) {
                    if (h1[u][p] == 1 && ht[u][p] == 1) {
                        cand_lab[u][p] |= (1 << t);
                    }
                }
            }
        }
    }

    /* Round 2+ell: candidates beep coins to bucket helpers */
    for (u = 0; u < n; ++u) {
        for (p = 0; p < n - 1; ++p) {
            if (in_c[u] == 1 && h1[u][p] == 1 && coins[u][cand_lab[u][p]] == 1) {
                bm[u][p] = 1;
            } else {
                bm[u][p] = 0;
            }
        }
    }
    grc_singleton_round(n, p2n, n2p, bm, ha);

    /* Round 3+ell: helpers beep iff exact count == 1 */
    for (u = 0; u < n; ++u) {
        int fire = 0;
        if (in_c[u] == 0) {
            int kw = 0;
            for (p = 0; p < n - 1; ++p) {
                if (h0[u][p] == 1 && ha[u][p] == 1) {
                    kw++;
                }
            }
            fire = faulty_unique ? (kw >= 1) : (kw == 1);
        }
        for (p = 0; p < n - 1; ++p) {
            bm[u][p] = (unsigned char)((fire && h0[u][p] == 1) ? 1 : 0);
        }
    }
    grc_singleton_round(n, p2n, n2p, bm, hb);

    /* Round 4+ell: min winning bucket & final broadcast */
    res.n_leaders = 0;
    res.first_leader = 999999;
    res.bstar = -1;
    for (u = 0; u < n; ++u) {
        is_lead[u] = 0;
        if (in_c[u] == 1) {
            int bstar = L_prime;
            for (p = 0; p < n - 1; ++p) {
                if (h1[u][p] == 1 && hb[u][p] == 1) {
                    int b = cand_lab[u][p];
                    if (b < bstar) {
                        bstar = b;
                    }
                }
            }
            if (bstar < L_prime) {
                if (res.bstar == -1) {
                    res.bstar = bstar;
                } else {
                    check(res.bstar == bstar, "candidates disagreed on min winning bucket");
                }
                if (coins[u][bstar] == 1) {
                    is_lead[u] = 1;
                    if (res.n_leaders == 0) {
                        res.first_leader = u;
                    }
                    res.n_leaders++;
                }
            }
        }
        for (p = 0; p < n - 1; ++p) {
            bm[u][p] = (unsigned char)(is_lead[u] == 1 ? 1 : 0);
        }
    }
    grc_singleton_round(n, p2n, n2p, bm, hfin);

    res.non_leaders = 0;
    for (u = 0; u < n; ++u) {
        if (is_lead[u] == 0) {
            int heard_any = 0;
            for (p = 0; p < n - 1; ++p) {
                if (hfin[u][p] == 1) {
                    heard_any = 1;
                }
            }
            if (res.n_leaders > 0) {
                check(heard_any == 1, "non-leader missed final leader broadcast");
                res.non_leaders++;
            } else {
                check(heard_any == 0, "spurious final broadcast with zero leaders");
            }
        }
    }
    res.rounds_used = 5 + ell;
    return res;
}

static void run_suite_a(int neg_mode, int *out_phases, int *out_elections, uint64_t *out_h) {
    const int ns[4] = {8, 16, 32, 64};
    uint64_t h = FNV_OFFSET;
    uint64_t st = 2026122371ULL;
    int total_phases = 0;
    int total_elections = 0;
    int ni;
    for (ni = 0; ni < 4; ++ni) {
        int n = ns[ni];
        int ell = (n <= 16) ? 4 : 5;
        int L_prime = 1 << ell;
        int trial;
        for (trial = 0; trial < 16; ++trial) {
            int mode = trial % 3;
            int in_c[MAX_N];
            int helper_label[MAX_N];
            unsigned char coins[MAX_N][MAX_L];
            int u, b, c_cnt = 0, k_c;
            uint64_t mask_c;
            PhaseRes r;
            st = make_adversarial_ports(n, mode, st, g_p2n, g_n2p);
            for (u = 0; u < n; ++u) {
                in_c[u] = 0;
            }
            if (trial == 12) {
                /* |C| = 0 */
            } else if (trial == 13) {
                in_c[0] = 1;
            } else if (trial == 14) {
                for (u = 0; u < n - 1; ++u) {
                    in_c[u] = 1;
                }
            } else if (trial == 15) {
                for (u = 0; u < n; ++u) {
                    in_c[u] = 1;
                }
            } else {
                for (u = 0; u < n; ++u) {
                    st = xorshift64(st);
                    in_c[u] = (int)(st & 1ULL);
                }
            }
            for (u = 0; u < n; ++u) {
                c_cnt += in_c[u];
            }
            k_c = (c_cnt >= 1) ? ceil_log2_int(c_cnt) : 0;
            mask_c = (1ULL << k_c) - 1ULL;
            for (u = 0; u < n; ++u) {
                st = xorshift64(st);
                helper_label[u] = (int)(st & (uint64_t)(L_prime - 1));
            }
            for (u = 0; u < n; ++u) {
                for (b = 0; b < L_prime; ++b) {
                    coins[u][b] = 0;
                    if (in_c[u] == 1) {
                        st = xorshift64(st);
                        if ((st & mask_c) == 0ULL) {
                            coins[u][b] = 1;
                        }
                    }
                }
            }
            r = simulate_phase(n, ell, g_p2n, g_n2p, in_c, helper_label, coins, neg_mode == 1);
            check(r.rounds_used == 5 + ell, "exact phase step count mismatch");
            check(r.n_leaders <= 1, "SAFETY VIOLATION: >= 2 leaders elected");
            if (r.n_leaders == 1) {
                check(r.non_leaders == n - 1, "not all n-1 non-leaders halted");
                total_elections++;
            } else {
                check(r.non_leaders == 0, "partial halt on empty W");
            }
            if (trial < 4 && neg_mode != 1) {
                PhaseRes r2;
                (void)make_adversarial_ports(n, (mode + 1) % 3, st, g_p2n_alt, g_n2p_alt);
                r2 = simulate_phase(n, ell, g_p2n_alt, g_n2p_alt, in_c, helper_label, coins, 0);
                check(r2.n_leaders == r.n_leaders && r2.first_leader == r.first_leader &&
                      r2.non_leaders == r.non_leaders && r2.rounds_used == r.rounds_used &&
                      r2.bstar == r.bstar, "PORT INVARIANCE VIOLATION");
            }
            total_phases++;
            h = fnv_mix_u64(h, (uint64_t)n);
            h = fnv_mix_u64(h, (uint64_t)r.n_leaders);
            h = fnv_mix_u64(h, (uint64_t)r.first_leader);
            h = fnv_mix_u64(h, (uint64_t)(r.bstar >= 0 ? r.bstar : 888888));
        }
    }
    check(total_elections > 0, "no elections succeeded in Suite A");
    *out_phases = total_phases;
    *out_elections = total_elections;
    *out_h = h;
}

static void run_suite_b(int neg_mode, int *out_m, int *out_n, uint64_t *out_h) {
    uint64_t h = FNV_OFFSET;
    int m_checked = 0, n_checked = 0;
    int m, n, j, L;
    static BigU row[162];
    static BigU nxt[162];

    check(6 * 1 == 6 && 5 * 5 * 5 * 5 * 2 < 6 * 6 * 6 * 6, "5^4 * 2 < 6^4 guard");
    check(2 * 16 * 16 < 27 * 27, "2 * 16^2 < 27^2 guard");

    for (m = 1; m <= 500; ++m) {
        int k = ceil_log2_int(m);
        uint32_t D;
        BigU lhs, rhs, diff;
        if (neg_mode == 3 && m == 5) {
            k += 2;
        }
        D = 1U << k;
        check((uint32_t)m <= D, "D < m");
        big_pow_u32(&lhs, D - 1U, m - 1);
        big_mul_u32(&lhs, &lhs, (uint32_t)(6 * m));
        big_pow_u32(&rhs, D, m);
        check(big_cmp(&lhs, &rhs) >= 0, "single-bucket win probability < 1/6");
        if (m <= 20 || (m % 50 == 0)) {
            big_sub(&diff, &lhs, &rhs);
            h = fnv_mix_u64(h, (uint64_t)m);
            h = fnv_mix_u64(h, (uint64_t)D);
            h = fnv_mix_u64(h, big_low64(&diff));
        }
        m_checked++;
    }

    big_from_u64(&row[0], 1ULL);
    for (n = 1; n <= 160; ++n) {
        big_from_u64(&nxt[0], 1ULL);
        for (j = 1; j < n; ++j) {
            big_add(&nxt[j], &row[j - 1], &row[j]);
        }
        big_from_u64(&nxt[n], 1ULL);
        for (j = 0; j <= n; ++j) {
            row[j] = nxt[j];
        }
        if (n >= 8) {
            int k4 = n / 4;
            int k8 = n / 8;
            BigU tail_sum, shifted, pow2n, one;
            big_zero(&tail_sum);
            for (j = 0; j <= k4; ++j) {
                big_add(&tail_sum, &tail_sum, &row[j]);
            }
            big_shl(&shifted, &tail_sum, k8);
            big_from_u64(&one, 1ULL);
            big_shl(&pow2n, &one, n);
            check(big_cmp(&shifted, &pow2n) <= 0, "binomial helper-shortfall bound failed");
            if (n % 20 == 0) {
                h = fnv_mix_u64(h, (uint64_t)n);
                h = fnv_mix_u64(h, big_low64(&tail_sum));
            }
            n_checked++;
        }
    }

    for (L = 1; L <= 128; ++L) {
        BigU lhs, rhs;
        big_pow_u32(&lhs, (uint32_t)(L - 1), L);
        big_mul_u32(&lhs, &lhs, 2U);
        big_pow_u32(&rhs, (uint32_t)L, L);
        check(big_cmp(&lhs, &rhs) <= 0, "Bernoulli empty-bucket bound failed");
    }

    h = fnv_mix_u64(h, (uint64_t)m_checked);
    h = fnv_mix_u64(h, (uint64_t)n_checked);
    *out_m = m_checked;
    *out_n = n_checked;
    *out_h = h;
}

static void run_suite_c(int neg_mode, int *out_regimes, uint64_t *out_h) {
    static const int cs[22] = {
        1, 1, 1, 1, 1,
        2, 2, 2, 2, 2,
        3, 3, 3, 3,
        4, 4, 4, 4,
        5, 5, 5, 5
    };
    static const int logs[22] = {
        20, 24, 30, 40, 64,
        20, 24, 30, 40, 64,
        24, 30, 40, 64,
        24, 30, 40, 64,
        24, 30, 40, 64
    };
    uint64_t h = FNV_OFFSET;
    int idx;
    for (idx = 0; idx < 22; ++idx) {
        int c = cs[idx];
        int logN = logs[idx];
        int req_L = 4 * (c + 1) * logN;
        int ell = ceil_log2_int(req_L);
        int L_prime, T_phase, K_exp;
        BigU p5, lhs, p6, n_val, m_H, need_mH, m_H8, need_8, need_1, one;
        if (neg_mode == 2 && idx == 0) {
            ell -= 1;
        }
        L_prime = 1 << ell;
        T_phase = 5 + ell;
        check(L_prime >= req_L, "L_prime < 4*(c+1)*logN");
        K_exp = (c + 1) * logN;
        big_pow_u32(&p5, 5U, L_prime);
        big_shl(&lhs, &p5, K_exp);
        big_pow_u32(&p6, 6U, L_prime);
        check(big_cmp(&lhs, &p6) < 0, "Term 4 (5/6)^L' bound failed");

        big_from_u64(&one, 1ULL);
        big_shl(&n_val, &one, logN);
        big_shl(&m_H, &one, logN - 2);
        big_from_u64(&need_mH, (uint64_t)L_prime * (uint64_t)(K_exp + ell + 2));
        check(big_cmp(&m_H, &need_mH) >= 0, "Term 3 empty-bucket threshold not met");

        big_shl(&m_H8, &one, logN - 3);
        big_from_u64(&need_8, (uint64_t)(K_exp + 2));
        check(big_cmp(&m_H8, &need_8) >= 0, "Term 2 helper-shortfall threshold not met");

        big_from_u64(&need_1, (uint64_t)(K_exp + 2));
        check(big_cmp(&n_val, &need_1) >= 0, "Term 1 zero-candidate threshold not met");

        h = fnv_mix_u64(h, (uint64_t)c);
        h = fnv_mix_u64(h, (uint64_t)logN);
        h = fnv_mix_u64(h, (uint64_t)ell);
        h = fnv_mix_u64(h, (uint64_t)T_phase);
    }
    *out_regimes = 22;
    *out_h = h;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    int phases, elections, m_chk, n_chk, regimes;
    uint64_t ha, hb, hc, total;

    if (argc >= 2) {
        if (strcmp(argv[1], "--negative") == 0) {
            neg_mode = (argc >= 3) ? atoi(argv[2]) : 1;
        } else {
            fail_msg("unknown arguments");
        }
    }
    check(neg_mode >= 0 && neg_mode <= 3, "invalid negative mode");

    run_suite_a(neg_mode, &phases, &elections, &ha);
    run_suite_b(neg_mode, &m_chk, &n_chk, &hb);
    run_suite_c(neg_mode, &regimes, &hc);

    total = FNV_OFFSET;
    total = fnv_mix_u64(total, ha);
    total = fnv_mix_u64(total, hb);
    total = fnv_mix_u64(total, hc);

    printf("SUITE_A_PHASES_SIMULATED=%d\n", phases);
    printf("SUITE_A_UNIQUE_ELECTIONS=%d\n", elections);
    printf("SUITE_A_FNV1A_64=%016llx\n", (unsigned long long)ha);
    printf("SUITE_B_M_WIN_CHECKED=%d\n", m_chk);
    printf("SUITE_B_BINOM_N_CHECKED=%d\n", n_chk);
    printf("SUITE_B_FNV1A_64=%016llx\n", (unsigned long long)hb);
    printf("SUITE_C_REGIMES_CERTIFIED=%d\n", regimes);
    printf("SUITE_C_FNV1A_64=%016llx\n", (unsigned long long)hc);
    printf("TOTAL_FNV1A_64=%016llx\n", (unsigned long long)total);
    printf("STATUS=PASS_ALL\n");
    return 0;
}
