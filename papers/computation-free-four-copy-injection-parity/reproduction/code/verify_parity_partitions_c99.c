/*
 * Integer-only ISO C99 verifier for the four-copy map Psi
 * (arXiv:2611.38934v1, Conjecture 10.3 first part, Remark 10.4).
 * Same checks and same stdout as verify_parity_partitions.py.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define M_DP 60
#define N_DP (2 * M_DP)
#define M_EXH 22
#define MAX_PARTS 64

static const uint64_t FNV_OFFSET = UINT64_C(14695981039346656037);
static const uint64_t FNV_PRIME  = UINT64_C(1099511628211);

static uint64_t fnv_mix(uint64_t h, uint64_t v) {
    int i;
    for (i = 0; i < 8; i++) {
        h ^= (v & UINT64_C(255));
        h *= FNV_PRIME;
        v >>= 8;
    }
    return h;
}

typedef struct {
    int len;
    int a[MAX_PARTS];
} Part;

typedef struct {
    Part e;
    int k;
    Part S;
    int c;
    int valid;
} Decoded;

static int part_eq(const Part *x, const Part *y) {
    int i;
    if (x->len != y->len) return 0;
    for (i = 0; i < x->len; i++) {
        if (x->a[i] != y->a[i]) return 0;
    }
    return 1;
}

static int part_sum(const Part *x) {
    int i, s = 0;
    for (i = 0; i < x->len; i++) s += x->a[i];
    return s;
}

static int is_desc_ge(const Part *x, int low) {
    int i;
    for (i = 0; i < x->len; i++) {
        if (x->a[i] < low) return 0;
        if (i > 0 && x->a[i - 1] < x->a[i]) return 0;
    }
    return 1;
}

static int is_strict_desc_range(const Part *x, int lo, int hi) {
    int i;
    for (i = 0; i < x->len; i++) {
        if (x->a[i] < lo || x->a[i] > hi) return 0;
        if (i > 0 && x->a[i - 1] <= x->a[i]) return 0;
    }
    return 1;
}

static void part_push(Part *x, int v) {
    x->a[x->len++] = v;
}

static void mid1(const Part *S, Part *out) {
    int r = (S->len + 1) / 2;
    int i;
    out->len = 0;
    for (i = 0; i < 2 * r - 2; i += 2) {
        part_push(out, S->a[i] + 1);
        part_push(out, S->a[i + 1]);
    }
    part_push(out, S->a[S->len - 1] + 1);
}

static void mid2(const Part *S, Part *out) {
    int r = (S->len + 1) / 2;
    int i;
    out->len = 0;
    part_push(out, S->a[0] - 1);
    part_push(out, S->a[1]);
    for (i = 2; i < 2 * r - 2; i += 2) {
        part_push(out, S->a[i] + 1);
        part_push(out, S->a[i + 1]);
    }
    part_push(out, S->a[S->len - 1] + 1);
    part_push(out, 2);
}

static void mid3(const Part *S, Part *out) {
    int r = (S->len + 1) / 2;
    int i;
    out->len = 0;
    if (S->a[0] - S->a[1] <= 2) {
        part_push(out, S->a[0]);
        part_push(out, S->a[1] + 1);
        for (i = 2; i < 2 * r - 2; i += 2) {
            part_push(out, S->a[i] + 1);
            part_push(out, S->a[i + 1]);
        }
        part_push(out, S->a[S->len - 1] + 1);
    } else if (S->a[S->len - 1] <= 2) {
        part_push(out, S->a[0] - 3);
        part_push(out, S->a[1]);
        for (i = 2; i < 2 * r - 2; i += 2) {
            part_push(out, S->a[i] + 1);
            part_push(out, S->a[i + 1]);
        }
        part_push(out, S->a[S->len - 1] + 1);
        part_push(out, 2);
        part_push(out, 2);
    } else {
        part_push(out, S->a[0] - 2);
        part_push(out, S->a[1]);
        for (i = 2; i < 2 * r - 2; i += 2) {
            part_push(out, S->a[i] + 1);
            part_push(out, S->a[i + 1]);
        }
        part_push(out, S->a[S->len - 1] + 1);
        part_push(out, 3);
    }
}

/* Returns 1 if written to out, 0 if escape (k=7, S=(4,3,2)). */
static int mid4(const Part *S, int k, Part *out) {
    int r = (S->len + 1) / 2;
    int i, a2, a3, a4;
    out->len = 0;
    if (r >= 3) {
        if (S->a[2] - S->a[3] <= 2) {
            part_push(out, S->a[0] - 1);
            part_push(out, S->a[1]);
            part_push(out, S->a[2]);
            part_push(out, S->a[3] + 1);
            for (i = 4; i < 2 * r - 2; i += 2) {
                part_push(out, S->a[i] + 1);
                part_push(out, S->a[i + 1]);
            }
            part_push(out, S->a[S->len - 1] + 1);
            part_push(out, 2);
            return 1;
        }
        if (S->a[S->len - 1] <= 2) {
            part_push(out, S->a[0] - 1);
            part_push(out, S->a[1]);
            part_push(out, S->a[2] - 3);
            part_push(out, S->a[3]);
            for (i = 4; i < 2 * r - 2; i += 2) {
                part_push(out, S->a[i] + 1);
                part_push(out, S->a[i + 1]);
            }
            part_push(out, S->a[S->len - 1] + 1);
            part_push(out, 2);
            part_push(out, 2);
            part_push(out, 2);
            return 1;
        }
        part_push(out, S->a[0] - 1);
        part_push(out, S->a[1]);
        part_push(out, S->a[2] - 1);
        part_push(out, S->a[3]);
        for (i = 4; i < 2 * r - 2; i += 2) {
            part_push(out, S->a[i] + 1);
            part_push(out, S->a[i + 1]);
        }
        part_push(out, S->a[S->len - 1] + 1);
        part_push(out, 4);
        return 1;
    }
    a2 = S->a[0];
    a3 = S->a[1];
    a4 = S->a[2];
    if (a4 == 1) {
        part_push(out, a2 + 1);
        part_push(out, a3 + 2);
        return 1;
    }
    if (a4 == 2) {
        if (a2 - a3 >= 2) {
            part_push(out, a2 - 2); part_push(out, a3); part_push(out, 3); part_push(out, 3);
            return 1;
        }
        if (a3 == 3) {
            if (k == 5) { part_push(out, 5); part_push(out, 4); part_push(out, 2); return 1; }
            if (k == 6) { part_push(out, 5); part_push(out, 2); part_push(out, 2); part_push(out, 2); return 1; }
            if (k == 7) { return 0; }
            part_push(out, 8); part_push(out, 3);
            return 1;
        }
        if (a3 == 4) {
            part_push(out, 5); part_push(out, 4); part_push(out, 4);
            return 1;
        }
        part_push(out, a3 - 2); part_push(out, a3 - 2); part_push(out, 3);
        part_push(out, 2); part_push(out, 2); part_push(out, 2);
        return 1;
    }
    if (a2 - a3 >= 3) {
        part_push(out, a2 - 3); part_push(out, a3); part_push(out, a4 + 1); part_push(out, 4);
        return 1;
    }
    if (a2 - a3 == 2) {
        if (a4 >= 5) {
            part_push(out, a3); part_push(out, a3 - 1); part_push(out, a4); part_push(out, 5);
            return 1;
        }
        if (a4 == 4) {
            part_push(out, a3); part_push(out, a3 - 1); part_push(out, 3);
            part_push(out, 2); part_push(out, 2); part_push(out, 2);
            return 1;
        }
        part_push(out, a3); part_push(out, a3 - 1); part_push(out, 2);
        part_push(out, 2); part_push(out, 2); part_push(out, 2);
        return 1;
    }
    if (a4 >= 4) {
        part_push(out, a3); part_push(out, a3); part_push(out, a4); part_push(out, 3);
        return 1;
    }
    part_push(out, a3 - 1); part_push(out, a3 - 1); part_push(out, 2);
    part_push(out, 2); part_push(out, 2); part_push(out, 2);
    return 1;
}

static void encode_part(const Part *e, int k, const Part *S, int c, Part *pi) {
    int i;
    Part o;
    pi->len = 0;
    if (S->len == 1) {
        int a = S->a[0];
        if (c == 1) {
            for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
            part_push(pi, a + 1);
            for (i = 0; i < k; i++) part_push(pi, 1);
            return;
        }
        if (c == 2) {
            for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
            part_push(pi, k);
            part_push(pi, a + 1);
            return;
        }
        if (c == 3) {
            for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
            part_push(pi, k + 1);
            for (i = 0; i < a; i++) part_push(pi, 1);
            return;
        }
        if (a >= 2) {
            for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
            part_push(pi, a);
            part_push(pi, 2);
            for (i = 0; i < k - 1; i++) part_push(pi, 1);
            return;
        }
        if (k >= 3) {
            for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
            part_push(pi, k - 1);
            part_push(pi, 2);
            part_push(pi, 1);
            return;
        }
        if (e->len == 0) {
            part_push(pi, 1); part_push(pi, 1); part_push(pi, 1); part_push(pi, 1);
            return;
        }
        if (e->a[e->len - 1] == 3) {
            for (i = 0; i < e->len - 1; i++) part_push(pi, e->a[i]);
            part_push(pi, 2); part_push(pi, 2); part_push(pi, 2); part_push(pi, 1);
            return;
        }
        for (i = 0; i < e->len - 1; i++) part_push(pi, e->a[i]);
        part_push(pi, e->a[e->len - 1] - 2);
        part_push(pi, 2); part_push(pi, 2); part_push(pi, 2);
        return;
    }
    if (c == 1) {
        mid1(S, &o);
    } else if (c == 2) {
        mid2(S, &o);
    } else if (c == 3) {
        mid3(S, &o);
    } else {
        if (!mid4(S, k, &o)) {
            for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
            part_push(pi, 7); part_push(pi, 7); part_push(pi, 4);
            return;
        }
    }
    for (i = 0; i < e->len; i++) part_push(pi, e->a[i]);
    for (i = 0; i < o.len; i++) part_push(pi, o.a[i]);
    for (i = 0; i < k; i++) part_push(pi, 1);
}

static void decode_tail_odd(const int *xs, int len, Part *out) {
    int i;
    for (i = 0; i < len - 1; i += 2) {
        part_push(out, xs[i] - 1);
        part_push(out, xs[i + 1]);
    }
    part_push(out, xs[len - 1] - 1);
}

static Decoded decode_part(const Part *pi) {
    Decoded d;
    int i, c1 = 0, g_len = 0, m_len = 0, h_len = 0, L, k;
    int gt1[MAX_PARTS], mid[MAX_PARTS], hi[MAX_PARTS];
    memset(&d, 0, sizeof(d));
    d.valid = 0;

    for (i = 0; i < pi->len; i++) {
        if (pi->a[i] == 1) c1++;
        else gt1[g_len++] = pi->a[i];
    }

    if (c1 == 0) {
        if (g_len < 2) return d;
        if (g_len >= 3 && gt1[g_len - 2] == gt1[g_len - 3]) {
            if (gt1[g_len - 1] == 2 && gt1[g_len - 2] == 2 && gt1[g_len - 3] == 2 && g_len >= 4) {
                for (i = 0; i < g_len - 4; i++) part_push(&d.e, gt1[i]);
                part_push(&d.e, gt1[g_len - 4] + 2);
                d.k = 2; part_push(&d.S, 1); d.c = 4; d.valid = 1;
                return d;
            }
            if (gt1[g_len - 1] == 4 && gt1[g_len - 2] == 7 && gt1[g_len - 3] == 7) {
                for (i = 0; i < g_len - 3; i++) part_push(&d.e, gt1[i]);
                d.k = 7; part_push(&d.S, 4); part_push(&d.S, 3); part_push(&d.S, 2); d.c = 4; d.valid = 1;
                return d;
            }
            return d;
        }
        for (i = 0; i < g_len - 2; i++) part_push(&d.e, gt1[i]);
        d.k = gt1[g_len - 2];
        part_push(&d.S, gt1[g_len - 1] - 1);
        d.c = 2; d.valid = 1;
        return d;
    }

    if (c1 == 1) {
        if (g_len == 0) return d;
        if (gt1[g_len - 1] >= 3) {
            for (i = 0; i < g_len - 1; i++) part_push(&d.e, gt1[i]);
            d.k = gt1[g_len - 1] - 1;
            part_push(&d.S, 1); d.c = 3; d.valid = 1;
            return d;
        }
        if (g_len >= 3 && gt1[g_len - 1] == 2 && gt1[g_len - 2] == 2 && gt1[g_len - 3] == 2) {
            for (i = 0; i < g_len - 3; i++) part_push(&d.e, gt1[i]);
            part_push(&d.e, 3);
            d.k = 2; part_push(&d.S, 1); d.c = 4; d.valid = 1;
            return d;
        }
        if (g_len < 2) return d;
        for (i = 0; i < g_len - 2; i++) part_push(&d.e, gt1[i]);
        d.k = gt1[g_len - 2] + 1;
        part_push(&d.S, 1); d.c = 4; d.valid = 1;
        return d;
    }

    if (g_len == 0) {
        if (c1 == 4) {
            d.k = 2; part_push(&d.S, 1); d.c = 4; d.valid = 1;
        }
        return d;
    }

    for (i = 0; i < g_len; i++) {
        if (gt1[i] <= c1) mid[m_len++] = gt1[i];
        else hi[h_len++] = gt1[i];
    }
    L = m_len;
    if (L == 0) {
        for (i = 0; i < h_len - 1; i++) part_push(&d.e, hi[i]);
        d.k = hi[h_len - 1] - 1;
        part_push(&d.S, c1); d.c = 3; d.valid = 1;
        return d;
    }
    if (L == 1) {
        for (i = 0; i < h_len; i++) part_push(&d.e, hi[i]);
        d.k = c1; part_push(&d.S, mid[0] - 1); d.c = 1; d.valid = 1;
        return d;
    }
    if (L == 2) {
        for (i = 0; i < h_len; i++) part_push(&d.e, hi[i]);
        if (mid[1] == 2) {
            d.k = c1 + 1; part_push(&d.S, mid[0]); d.c = 4; d.valid = 1;
            return d;
        }
        if (mid[1] == 3) {
            d.k = c1; part_push(&d.S, 4); part_push(&d.S, 3); part_push(&d.S, 2); d.c = 4; d.valid = 1;
            return d;
        }
        d.k = c1; part_push(&d.S, mid[0] - 1); part_push(&d.S, mid[1] - 2); part_push(&d.S, 1); d.c = 4; d.valid = 1;
        return d;
    }

    k = c1;
    for (i = 0; i < h_len; i++) part_push(&d.e, hi[i]);
    d.k = k;

    if (L % 2 == 1) {
        if (L == 3 && mid[0] == 5 && mid[1] == 4 && mid[2] == 4) {
            part_push(&d.S, 5); part_push(&d.S, 4); part_push(&d.S, 2); d.c = 4; d.valid = 1;
            return d;
        }
        if (L == 3 && k == 5 && mid[0] == 5 && mid[1] == 4 && mid[2] == 2) {
            part_push(&d.S, 4); part_push(&d.S, 3); part_push(&d.S, 2); d.c = 4; d.valid = 1;
            return d;
        }
        if (L >= 5 && mid[L - 1] == 2 && mid[L - 2] == 2 && mid[L - 3] <= 3) {
            part_push(&d.S, mid[0] + 3);
            part_push(&d.S, mid[1]);
            decode_tail_odd(mid + 2, L - 4, &d.S);
            d.c = 3; d.valid = 1;
            return d;
        }
        if (mid[0] - mid[1] <= 1) {
            part_push(&d.S, mid[0]);
            part_push(&d.S, mid[1] - 1);
            decode_tail_odd(mid + 2, L - 2, &d.S);
            d.c = 3; d.valid = 1;
            return d;
        }
        decode_tail_odd(mid, L, &d.S);
        d.c = 1; d.valid = 1;
        return d;
    }

    if (mid[L - 1] == 2) {
        if (L == 4 && k == 6 && mid[0] == 5 && mid[1] == 2 && mid[2] == 2 && mid[3] == 2) {
            part_push(&d.S, 4); part_push(&d.S, 3); part_push(&d.S, 2); d.c = 4; d.valid = 1;
            return d;
        }
        if (L == 6 && mid[3] == 2 && mid[4] == 2 && mid[5] == 2 && mid[2] <= 3) {
            if (mid[0] == mid[1]) {
                if (mid[2] == 3) {
                    int a3 = mid[0] + 2;
                    part_push(&d.S, a3 + 1); part_push(&d.S, a3); part_push(&d.S, 2);
                } else {
                    int a3 = mid[0] + 1;
                    part_push(&d.S, a3 + 1); part_push(&d.S, a3); part_push(&d.S, 3);
                }
            } else {
                int a3 = mid[0];
                if (mid[2] == 3) {
                    part_push(&d.S, a3 + 2); part_push(&d.S, a3); part_push(&d.S, 4);
                } else {
                    part_push(&d.S, a3 + 2); part_push(&d.S, a3); part_push(&d.S, 3);
                }
            }
            d.c = 4; d.valid = 1;
            return d;
        }
        if (L >= 8 && mid[L - 1] == 2 && mid[L - 2] == 2 && mid[L - 3] == 2 && mid[L - 4] <= 3) {
            part_push(&d.S, mid[0] + 1);
            part_push(&d.S, mid[1]);
            part_push(&d.S, mid[2] + 3);
            part_push(&d.S, mid[3]);
            decode_tail_odd(mid + 4, L - 7, &d.S);
            d.c = 4; d.valid = 1;
            return d;
        }
        if (L >= 6 && mid[2] - mid[3] <= 1) {
            part_push(&d.S, mid[0] + 1);
            part_push(&d.S, mid[1]);
            part_push(&d.S, mid[2]);
            part_push(&d.S, mid[3] - 1);
            decode_tail_odd(mid + 4, L - 5, &d.S);
            d.c = 4; d.valid = 1;
            return d;
        }
        part_push(&d.S, mid[0] + 1);
        part_push(&d.S, mid[1]);
        decode_tail_odd(mid + 2, L - 3, &d.S);
        d.c = 2; d.valid = 1;
        return d;
    }

    if (mid[L - 1] == 3) {
        if (L == 4 && mid[2] == 3) {
            part_push(&d.S, mid[0] + 2); part_push(&d.S, mid[1]); part_push(&d.S, 2);
            d.c = 4; d.valid = 1;
            return d;
        }
        if (L == 4 && mid[0] == mid[1]) {
            part_push(&d.S, mid[0] + 1); part_push(&d.S, mid[1]); part_push(&d.S, mid[2]);
            d.c = 4; d.valid = 1;
            return d;
        }
        part_push(&d.S, mid[0] + 2);
        part_push(&d.S, mid[1]);
        decode_tail_odd(mid + 2, L - 3, &d.S);
        d.c = 3; d.valid = 1;
        return d;
    }

    if (mid[L - 1] == 4) {
        if (L == 4) {
            part_push(&d.S, mid[0] + 3); part_push(&d.S, mid[1]); part_push(&d.S, mid[2] - 1);
            d.c = 4; d.valid = 1;
            return d;
        }
        part_push(&d.S, mid[0] + 1);
        part_push(&d.S, mid[1]);
        part_push(&d.S, mid[2] + 1);
        part_push(&d.S, mid[3]);
        decode_tail_odd(mid + 4, L - 5, &d.S);
        d.c = 4; d.valid = 1;
        return d;
    }

    if (mid[L - 1] == 5 && L == 4) {
        part_push(&d.S, mid[0] + 2); part_push(&d.S, mid[0]); part_push(&d.S, mid[2]);
        d.c = 4; d.valid = 1;
        return d;
    }

    return d;
}

static void staircase_transfer(const Part *e, int k, const Part *S, Part *up, Part *low) {
    int i, a, b, r, s_i;
    Part odd_parts, even_parts;
    odd_parts.len = 0;
    part_push(&odd_parts, 2 * k + 1);
    for (i = 0; i < S->len; i++) part_push(&odd_parts, 2 * S->a[i] + 1);
    even_parts.len = 0;
    for (i = 0; i < e->len; i++) part_push(&even_parts, 2 * e->a[i]);

    up->len = 0;
    low->len = 0;
    if (even_parts.len == 0) {
        *up = odd_parts;
        return;
    }
    a = even_parts.len;
    b = odd_parts.len;
    r = (a < b) ? a : b;
    for (i = 0; i < r; i++) {
        s_i = 2 * (r - i) - 1;
        part_push(up, even_parts.a[i] + s_i);
    }
    for (i = 0; i < b - r; i++) part_push(up, odd_parts.a[i]);
    for (i = r; i < a; i++) part_push(low, even_parts.a[i]);
    for (i = 0; i < r; i++) {
        s_i = 2 * (r - i) - 1;
        part_push(low, odd_parts.a[b - r + i] - s_i);
    }
}

static void staircase_inverse(const Part *up, const Part *low, Part *e_out, int *k_out, Part *S_out) {
    int i, a, b, r, s_i;
    Part even_parts, odd_parts;
    e_out->len = 0;
    S_out->len = 0;
    if (low->len == 0) {
        *k_out = (up->a[0] - 1) / 2;
        for (i = 1; i < up->len; i++) part_push(S_out, (up->a[i] - 1) / 2);
        return;
    }
    a = low->len;
    b = up->len;
    r = (a < b) ? a : b;
    even_parts.len = 0;
    for (i = 0; i < r; i++) {
        s_i = 2 * (r - i) - 1;
        part_push(&even_parts, up->a[i] - s_i);
    }
    for (i = 0; i < a - r; i++) part_push(&even_parts, low->a[i]);
    odd_parts.len = 0;
    for (i = r; i < b; i++) part_push(&odd_parts, up->a[i]);
    for (i = 0; i < r; i++) {
        s_i = 2 * (r - i) - 1;
        part_push(&odd_parts, low->a[a - r + i] + s_i);
    }
    for (i = 0; i < even_parts.len; i++) part_push(e_out, even_parts.a[i] / 2);
    *k_out = (odd_parts.a[0] - 1) / 2;
    for (i = 1; i < odd_parts.len; i++) part_push(S_out, (odd_parts.a[i] - 1) / 2);
}

/* Exhaustive generation buffer for m <= M_EXH */
#define MAX_DOM 256
#define MAX_SEEN 1024

typedef struct {
    Part e;
    int k;
    Part S;
} DomItem;

static DomItem g_dom[MAX_DOM];
static int g_dom_cnt;
static Part g_seen_enc[MAX_SEEN];
static int g_seen_enc_cnt;
static Part g_seen_up[MAX_DOM];
static Part g_seen_low[MAX_DOM];
static int g_seen_stair_cnt;

static void bt_e(int rem_e, int max_e, int min_e, Part *cur_e, int k, const Part *S) {
    int top, ev;
    if (rem_e == 0) {
        g_dom[g_dom_cnt].e = *cur_e;
        g_dom[g_dom_cnt].k = k;
        g_dom[g_dom_cnt].S = *S;
        g_dom_cnt++;
        return;
    }
    top = (rem_e < max_e) ? rem_e : max_e;
    for (ev = top; ev >= min_e; ev--) {
        cur_e->a[cur_e->len++] = ev;
        bt_e(rem_e - ev, ev, min_e, cur_e, k, S);
        cur_e->len--;
    }
}

static void bt_s(int m, int idx, Part *cur, int cur_sum, int k) {
    int nxt;
    if (cur->len % 2 == 1) {
        int r = (cur->len + 1) / 2;
        int rem = m - k - cur_sum - r;
        if (rem >= 0) {
            Part S, cur_e;
            int i;
            S.len = cur->len;
            for (i = 0; i < cur->len; i++) S.a[i] = cur->a[cur->len - 1 - i];
            cur_e.len = 0;
            bt_e(rem, rem, k + 1, &cur_e, k, &S);
        }
    }
    for (nxt = idx; nxt < k; nxt++) {
        if (k + cur_sum + nxt + 1 <= m) {
            cur->a[cur->len++] = nxt;
            bt_s(m, nxt + 1, cur, cur_sum + nxt, k);
            cur->len--;
        }
    }
}

static void gen_dom(int m) {
    int k;
    Part cur;
    g_dom_cnt = 0;
    for (k = 2; k < m; k++) {
        cur.len = 0;
        bt_s(m, 1, &cur, 0, k);
    }
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    uint64_t p[M_DP + 1];
    uint64_t q_od_eu_A[M_DP + 1];
    uint64_t q_eu_od[M_DP + 1];
    uint64_t dp0[N_DP + 1], dp1[N_DP + 1], low_arr[M_DP + 1], cur[M_DP + 1];
    uint64_t od_pure[N_DP + 1], ev_arr[M_DP + 1], od_arr[N_DP + 1];
    int j, m, k, odd, w, b, a, u, i, idx, c;
    uint64_t h = FNV_OFFSET;
    uint64_t dp_min_gap4 = UINT64_C(1000000000000000000);
    uint64_t dp_min_gap5 = UINT64_C(1000000000000000000);
    uint64_t total_dom = 0, total_enc = 0, total_stair = 0;

    if (argc >= 2 && strcmp(argv[1], "--negative") == 0) {
        if (argc < 3) {
            fprintf(stderr, "USAGE: --negative <1|2|3|4>\n");
            return 2;
        }
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) {
            fprintf(stderr, "INVALID_NEG_MODE\n");
            return 2;
        }
    }

    memset(p, 0, sizeof(p));
    p[0] = 1;
    for (j = 1; j <= M_DP; j++) {
        for (m = j; m <= M_DP; m++) p[m] += p[m - j];
    }

    memset(q_od_eu_A, 0, sizeof(q_od_eu_A));
    for (k = 2; k <= M_DP; k++) {
        memset(dp0, 0, sizeof(dp0));
        memset(dp1, 0, sizeof(dp1));
        dp0[0] = 1;
        for (odd = 3; odd < 2 * k; odd += 2) {
            for (w = N_DP; w >= odd; w--) {
                uint64_t nv0 = dp0[w] + dp1[w - odd];
                uint64_t nv1 = dp1[w] + dp0[w - odd];
                dp0[w] = nv0;
                dp1[w] = nv1;
            }
        }
        memset(low_arr, 0, sizeof(low_arr));
        for (w = 0; w <= N_DP - (2 * k + 1); w++) {
            if (dp1[w]) low_arr[(w + 2 * k + 1) / 2] += dp1[w];
        }
        memcpy(cur, low_arr, sizeof(cur));
        for (j = k + 1; j <= M_DP; j++) {
            for (m = j; m <= M_DP; m++) cur[m] += cur[m - j];
        }
        for (m = 0; m <= M_DP; m++) q_od_eu_A[m] += cur[m];
    }

    for (m = 0; m <= M_DP; m++) q_eu_od[m] = p[m];
    memset(od_pure, 0, sizeof(od_pure));
    od_pure[0] = 1;
    for (odd = 3; odd <= N_DP; odd += 2) {
        for (w = N_DP; w >= odd; w--) od_pure[w] += od_pure[w - odd];
    }
    for (m = 1; m <= M_DP; m++) q_eu_od[m] += od_pure[2 * m];

    for (b = 1; b <= M_DP; b++) {
        memset(ev_arr, 0, sizeof(ev_arr));
        ev_arr[b] = 1;
        for (j = 1; j <= b; j++) {
            for (m = j; m <= M_DP; m++) ev_arr[m] += ev_arr[m - j];
        }
        memset(od_arr, 0, sizeof(od_arr));
        od_arr[0] = 1;
        for (odd = 2 * b + 1; odd <= N_DP; odd += 2) {
            for (w = N_DP; w >= odd; w--) od_arr[w] += od_arr[w - odd];
        }
        od_arr[0] = 0;
        for (a = b; a <= M_DP; a++) {
            if (ev_arr[a]) {
                for (u = 1; u <= M_DP - a; u++) {
                    if (od_arr[2 * u]) q_eu_od[a + u] += ev_arr[a] * od_arr[2 * u];
                }
            }
        }
    }

    for (m = 1; m <= M_DP; m++) {
        if (neg_mode == 1 && m == 4) {
            if (!(p[m] > 5 * q_od_eu_A[m])) {
                fprintf(stderr, "NEG1_REJECTED: p(4)=5 is not > 5*q_od^eu_A(8)=5\n");
                return 1;
            }
        }
        if (neg_mode == 2 && m == 4) {
            if (!(q_eu_od[m] > 6 * q_od_eu_A[m])) {
                fprintf(stderr, "NEG2_REJECTED: q_eu^od_A(8)=6 is not > 6*q_od^eu_A(8)=6\n");
                return 1;
            }
        }
        if (p[m] <= 4 * q_od_eu_A[m]) {
            fprintf(stderr, "FAIL_GAP4\n");
            return 1;
        }
        if (q_eu_od[m] <= 5 * q_od_eu_A[m]) {
            fprintf(stderr, "FAIL_GAP5\n");
            return 1;
        }
        {
            uint64_t g4 = p[m] - 4 * q_od_eu_A[m];
            uint64_t g5 = q_eu_od[m] - 5 * q_od_eu_A[m];
            if (g4 < dp_min_gap4) dp_min_gap4 = g4;
            if (g5 < dp_min_gap5) dp_min_gap5 = g5;
        }
        h = fnv_mix(h, (uint64_t)m);
        h = fnv_mix(h, p[m]);
        h = fnv_mix(h, q_od_eu_A[m]);
        h = fnv_mix(h, q_eu_od[m]);
    }

    for (m = 1; m <= M_EXH; m++) {
        gen_dom(m);
        if ((uint64_t)g_dom_cnt != q_od_eu_A[m]) {
            fprintf(stderr, "FAIL_DOM_COUNT\n");
            return 1;
        }
        g_seen_enc_cnt = 0;
        g_seen_stair_cnt = 0;
        for (idx = 0; idx < g_dom_cnt; idx++) {
            const Part *ep = &g_dom[idx].e;
            int kv = g_dom[idx].k;
            const Part *Sp = &g_dom[idx].S;
            Part up, low, e_inv, S_inv;
            int k_inv;
            total_dom++;
            if (!(kv >= 2 && (Sp->len % 2 == 1) && is_strict_desc_range(Sp, 1, kv - 1) && is_desc_ge(ep, kv + 1))) {
                fprintf(stderr, "FAIL_DOM_VALID\n");
                return 1;
            }
            staircase_transfer(ep, kv, Sp, &up, &low);
            if (up.len == 0 || part_sum(&up) + part_sum(&low) != 2 * m) {
                fprintf(stderr, "FAIL_STAIR_SUM\n");
                return 1;
            }
            for (i = 0; i < up.len; i++) {
                if (up.a[i] < 3 || (up.a[i] % 2 != 1)) { fprintf(stderr, "FAIL_STAIR_UP_ODD\n"); return 1; }
                if (i > 0 && up.a[i - 1] <= up.a[i]) { fprintf(stderr, "FAIL_STAIR_UP_DIST\n"); return 1; }
            }
            for (i = 0; i < low.len; i++) {
                if (low.a[i] < 2 || (low.a[i] % 2 != 0)) { fprintf(stderr, "FAIL_STAIR_LOW_EVEN\n"); return 1; }
                if (i > 0 && low.a[i - 1] < low.a[i]) { fprintf(stderr, "FAIL_STAIR_LOW_DESC\n"); return 1; }
            }
            if (low.len > 0 && up.a[up.len - 1] <= low.a[0]) {
                fprintf(stderr, "FAIL_STAIR_SEP\n");
                return 1;
            }
            staircase_inverse(&up, &low, &e_inv, &k_inv, &S_inv);
            if (!(part_eq(&e_inv, ep) && k_inv == kv && part_eq(&S_inv, Sp))) {
                fprintf(stderr, "FAIL_STAIR_INV\n");
                return 1;
            }
            for (i = 0; i < g_seen_stair_cnt; i++) {
                if (part_eq(&g_seen_up[i], &up) && part_eq(&g_seen_low[i], &low)) {
                    fprintf(stderr, "FAIL_STAIR_COLLISION\n");
                    return 1;
                }
            }
            g_seen_up[g_seen_stair_cnt] = up;
            g_seen_low[g_seen_stair_cnt] = low;
            g_seen_stair_cnt++;
            total_stair++;

            for (c = 1; c <= 4; c++) {
                Part pi;
                Decoded dec;
                encode_part(ep, kv, Sp, c, &pi);
                if (neg_mode == 3 && m == 18 && kv == 7 && Sp->len == 3 &&
                    Sp->a[0] == 4 && Sp->a[1] == 3 && Sp->a[2] == 2 && c == 4) {
                    pi.len = 0;
                    for (i = 0; i < ep->len; i++) part_push(&pi, ep->a[i]);
                    part_push(&pi, 8); part_push(&pi, 3);
                    for (i = 0; i < 7; i++) part_push(&pi, 1);
                }
                if (neg_mode == 4 && m == 4 && kv == 2 && Sp->len == 1 && Sp->a[0] == 1 && c == 4) {
                    pi.len = 1; pi.a[0] = 4;
                }
                if (part_sum(&pi) != m || !is_desc_ge(&pi, 1) || pi.len < 2) {
                    fprintf(stderr, "FAIL_ENC_PROP\n");
                    return 1;
                }
                dec = decode_part(&pi);
                if (!(dec.valid && part_eq(&dec.e, ep) && dec.k == kv && part_eq(&dec.S, Sp) && dec.c == c)) {
                    fprintf(stderr, "FAIL_ENC_DECODE\n");
                    return 1;
                }
                for (i = 0; i < g_seen_enc_cnt; i++) {
                    if (part_eq(&g_seen_enc[i], &pi)) {
                        fprintf(stderr, "FAIL_ENC_COLLISION\n");
                        return 1;
                    }
                }
                g_seen_enc[g_seen_enc_cnt++] = pi;
                total_enc++;
            }
        }
        h = fnv_mix(h, (uint64_t)g_seen_enc_cnt);
        h = fnv_mix(h, (uint64_t)g_seen_stair_cnt);
    }

    printf("VERIFICATION=PASS\n");
    printf("DP_MAX_M=%d\n", M_DP);
    printf("DP_MAX_N=%d\n", N_DP);
    printf("DP_P_60=%llu\n", (unsigned long long)p[60]);
    printf("DP_Q_OD_EU_A_120=%llu\n", (unsigned long long)q_od_eu_A[60]);
    printf("DP_Q_EU_OD_A_120=%llu\n", (unsigned long long)q_eu_od[60]);
    printf("DP_MIN_GAP_P_MINUS_4Q=%llu\n", (unsigned long long)dp_min_gap4);
    printf("DP_MIN_GAP_QEU_MINUS_5Q=%llu\n", (unsigned long long)dp_min_gap5);
    printf("EXH_MAX_M=%d\n", M_EXH);
    printf("EXH_MAX_N=%d\n", 2 * M_EXH);
    printf("EXH_TOTAL_DOM=%llu\n", (unsigned long long)total_dom);
    printf("EXH_TOTAL_4COPY_ENCODINGS=%llu\n", (unsigned long long)total_enc);
    printf("EXH_TOTAL_STAIRCASE=%llu\n", (unsigned long long)total_stair);
    printf("FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
