/* Exceptional set of a pair (id, beta) at Ulam distance two.
 * E(id,beta) = words within distance 2 of both, lying in no two-symbol cylinder
 * containing both and in no unit ball containing both.
 *
 * beta is coded by four events a_id, b_id, a_beta, b_beta placed in a common
 * word, which they cut into five segments of lengths L[0..4].
 *   box  : all L with every L[i] <= T
 *   slope: one L[i] goes from T to T+1, the others are <= S
 * usage: census T S part parts          (e.g.  census 7 5 0 1)
 * Output: per n, max e and max of e + h0(4n-3) + h1(4n-4); then slopes.
 * ISO C99, integers only, no files read or written.                         */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 48
typedef unsigned char W[MX];
typedef unsigned long long U;
static W *ball[MX];
static long nb[MX];
static int cmpn;
static int cw(const void *x, const void *y) { return memcmp(x, y, (size_t)cmpn); }

/* Is the deletion distance <= k?  At the first mismatch x|y, x or y must go. */
static int near(const unsigned char *u, int i, const unsigned char *v, int j,
                int n, U del, int k) {
    for (;;) {
        while (i < n && ((del >> u[i]) & 1)) i++;
        while (j < n && ((del >> v[j]) & 1)) j++;
        if (i == n || j == n) return 1;
        if (u[i] != v[j]) break;
        i++; j++;
    }
    if (!k) return 0;
    return near(u, i, v, j, n, del | (1ULL << u[i]), k - 1) ||
           near(u, i, v, j, n, del | (1ULL << v[j]), k - 1);
}
static int le(const unsigned char *u, const unsigned char *v, int n, int k) {
    return near(u, 0, v, 0, n, 0, k);
}
static int same(const unsigned char *u, const unsigned char *v, int n, U del) {
    return near(u, 0, v, 0, n, del, 0);
}
static void build(int n) { /* all words within distance two of the identity */
    long c = 0, m = 0, q;
    int i, j, p, r, s, t;
    W *w;
    if (ball[n]) return;
    w = calloc((size_t)((long)n * n * n * n / 2 + 1), sizeof(W));
    if (!w) exit(3);
    for (i = 0; i < n; i++) for (j = i + 1; j < n; j++)
        for (p = 0; p < n; p++) for (t = 0; t < n; t++) {
            if (p == t) continue;
            for (s = 0, r = 0; s < n; s++) {
                if (s == p) w[c][s] = (unsigned char)i;
                else if (s == t) w[c][s] = (unsigned char)j;
                else { while (r == i || r == j) r++; w[c][s] = (unsigned char)r++; }
            }
            c++;
        }
    cmpn = n;
    qsort(w, (size_t)c, sizeof(W), cw);
    for (q = 0; q < c; q++)
        if (!m || memcmp(w[m - 1], w[q], (size_t)n)) {
            if (m != q) memcpy(w[m], w[q], MX);
            m++;
        }
    ball[n] = w;
    nb[n] = m;
}
static int ord[12][4];
static int mkbeta(const int *L, const int *o, W beta) {
    int w1[MX], w2[MX], lab[MX], n1 = 0, n2 = 0, s, i, x = 2;
    for (s = 0; s < 5; s++) {
        for (i = 0; i < L[s]; i++) { w1[n1++] = x; w2[n2++] = x; x++; }
        if (s < 4) { if (o[s] < 2) w1[n1++] = o[s]; else w2[n2++] = o[s] - 2; }
    }
    for (i = 0; i < n1; i++) lab[w1[i]] = i;
    memset(beta, 0, MX);
    for (i = 0; i < n2; i++) beta[i] = (unsigned char)lab[w2[i]];
    return n1;
}
static long exc(const W beta, int n, int *h0, int *h1) { /* -1: distance not 2 */
    W id, mid[8], t;
    U cov[8];
    int c = 0, m = 0, i, j, k, r, s;
    long q, e = 0;
    for (i = 0; i < MX; i++) id[i] = (unsigned char)i;
    if (le(id, beta, n, 1) || !le(id, beta, n, 2)) return -1;
    for (i = 0; i < n; i++) for (j = i + 1; j < n; j++) {
        U d = (1ULL << i) | (1ULL << j);
        if (same(id, beta, n, d)) { if (c == 8) exit(4); cov[c++] = d; }
    }
    for (i = 0; i < n; i++) for (j = 0; j < n; j++) {
        memset(t, 0, MX);
        for (s = 0, r = 0; s < n; s++) {
            if (s == j) t[s] = (unsigned char)i;
            else { if (r == i) r++; t[s] = (unsigned char)r++; }
        }
        if (!le(t, beta, n, 1)) continue;
        for (k = 0; k < m; k++) if (!memcmp(mid[k], t, MX)) break;
        if (k == m) { if (m == 8) exit(5); memcpy(mid[m++], t, MX); }
    }
    for (q = 0; q < nb[n]; q++) {
        const unsigned char *g = ball[n][q];
        if (!le(g, beta, n, 2)) continue;
        for (k = 0; k < c; k++) if (same(g, id, n, cov[k])) break;
        if (k < c) continue;
        for (k = 0; k < m; k++) if (le(g, mid[k], n, 1)) break;
        if (k == m) e++;
    }
    *h0 = c; *h1 = m;
    return e;
}
int main(int argc, char **argv) {
    static long mxe[MX], mxt[MX], cnt[MX];
    static int seen[9][9];
    int T = argc > 1 ? atoi(argv[1]) : 3, S = argc > 2 ? atoi(argv[2]) : 3;
    int part = argc > 3 ? atoi(argv[3]) : 0, parts = argc > 4 ? atoi(argv[4]) : 1;
    int no = 0, a, b, c, d, o, i, k, n, u, L[5], h0, h1, g0, g1;
    long job = 0, sm = -99, smt = -99, sc = 0;
    if (T < 1 || S < 1 || S > T || 5 * T + 2 > MX - 2 || parts < 1) return 2;
    for (a = 0; a < 4; a++) for (b = 0; b < 4; b++) for (c = 0; c < 4; c++)
        for (d = 0; d < 4; d++) {
            int p[4], x0 = 0, x1 = 0;
            p[0] = a; p[1] = b; p[2] = c; p[3] = d;
            if (a == b || a == c || a == d || b == c || b == d || c == d) continue;
            for (k = 0; k < 4; k++) { if (p[k] == 0) x0 = k; if (p[k] == 1) x1 = k; }
            if (x0 < x1) memcpy(ord[no++], p, sizeof p); /* a,b interchangeable */
        }
    for (n = 0; n < MX; n++) mxe[n] = mxt[n] = -1;
    for (n = 3; n <= 5 * T + 2; n++) {
        for (L[0] = 0; L[0] <= T; L[0]++) for (L[1] = 0; L[1] <= T; L[1]++)
        for (L[2] = 0; L[2] <= T; L[2]++) for (L[3] = 0; L[3] <= T; L[3]++) {
            L[4] = n - 2 - L[0] - L[1] - L[2] - L[3];
            if (L[4] < 0 || L[4] > T) continue;
            if (L[0] > L[4] || (L[0] == L[4] && L[1] > L[3])) continue; /* reversal */
            if (job++ % parts != part) continue;
            build(n);
            for (o = 0; o < 12; o++) {
                W be; long e, t;
                mkbeta(L, ord[o], be);
                e = exc(be, n, &h0, &h1);
                if (e < 0) continue;
                t = e + (long)h0 * (4 * n - 3) + (long)h1 * (4 * n - 4);
                cnt[n]++; seen[h0][h1] = 1;
                if (e > mxe[n]) mxe[n] = e;
                if (t > mxt[n]) mxt[n] = t;
            }
        }
        if (cnt[n]) {
            printf("BOX n=%d pairs=%ld max_e=%ld max_total=%ld\n", n, cnt[n], mxe[n], mxt[n]);
            fflush(stdout);
        }
        if (n > T + 3 + 4 * S) { free(ball[n]); ball[n] = NULL; }
    }
    for (i = 0; i < 5; i++)
        for (u = 0; u < (S + 1) * (S + 1) * (S + 1) * (S + 1); u++) {
            int v = u;
            for (k = 0; k < 5; k++) {
                if (k == i) L[k] = T;
                else { L[k] = v % (S + 1); v /= S + 1; }
            }
            if (job++ % parts != part) continue;
            for (o = 0; o < 12; o++) {
                W be; long e1, e2;
                n = mkbeta(L, ord[o], be); build(n); e1 = exc(be, n, &h0, &h1);
                L[i]++;
                n = mkbeta(L, ord[o], be); build(n); e2 = exc(be, n, &g0, &g1);
                L[i]--;
                if ((e1 < 0) != (e2 < 0)) { printf("DISTANCE CHANGED\n"); return 1; }
                if (e1 < 0) continue;
                if (g0 != h0 || g1 != h1) { printf("COVERS CHANGED\n"); return 1; }
                sc++;
                if (e2 - e1 > sm) sm = e2 - e1;
                if (e2 - e1 + 4L * (h0 + h1) > smt) smt = e2 - e1 + 4L * (h0 + h1);
            }
        }
    printf("SLOPE pairs=%ld max_e_slope=%ld max_total_slope=%ld\n", sc, sm, smt);
    for (a = 0; a < 9; a++) for (b = 0; b < 9; b++)
        if (seen[a][b]) printf("cylinders=%d midpoints=%d occurs\n", a, b);
    return 0;
}
