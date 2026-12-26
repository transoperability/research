/* ISO C99 Verifier: Pure Exact-Integer Barany disc_X(n) >= ceil((n-2)/2) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAX_N 32
#define MAX_P 512

typedef struct {
    int64_t a, b, c;
} Line;

typedef struct {
    int64_t nx, ny, w;
    uint32_t mask;
} Pt;

static int64_t i64_abs(int64_t x) { return x < 0 ? -x : x; }

static int64_t gcd64(int64_t a, int64_t b) {
    a = i64_abs(a);
    b = i64_abs(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static Pt norm_pt(int64_t nx, int64_t ny, int64_t w) {
    Pt p;
    if (w < 0) { nx = -nx; ny = -ny; w = -w; }
    int64_t g = gcd64(gcd64(nx, ny), w);
    if (g > 1) {
        nx = nx / g;
        ny = ny / g;
        w = w / g;
    }
    p.nx = nx; p.ny = ny; p.w = w; p.mask = 0;
    return p;
}

static int cmp_pt(Pt p1, Pt p2) {
    int64_t lx = p1.nx * p2.w, rx = p2.nx * p1.w;
    if (lx != rx) return lx < rx ? -1 : 1;
    int64_t ly = p1.ny * p2.w, ry = p2.ny * p1.w;
    if (ly != ry) return ly < ry ? -1 : 1;
    return 0;
}

static int cmp_slope(Line l1, Line l2) {
    int64_t lhs = (-l1.a) * l2.b;
    int64_t rhs = (-l2.a) * l1.b;
    if (lhs != rhs) return lhs < rhs ? -1 : 1;
    return 0;
}

static int line_disc(Line l, const Pt *pts, int nP) {
    int pos = 0, neg = 0, i;
    for (i = 0; i < nP; i++) {
        int64_t v = l.a * pts[i].nx + l.b * pts[i].ny + l.c * pts[i].w;
        if (v > 0) pos++;
        else if (v < 0) neg++;
    }
    return pos >= neg ? (pos - neg) : (neg - pos);
}

static int audit_arrangement(const Line *lines, int n, int tamper_euler, int tamper_red, int tamper_half, int *out_full_d, int *out_te, int *out_tk) {
    Pt pts[MAX_P];
    int nP = 0;
    int i, j;

    for (i = 0; i < n; i++) {
        for (j = i + 1; j < n; j++) {
            int64_t det = lines[i].a * lines[j].b - lines[j].a * lines[i].b;
            if (det == 0) continue;
            Pt p = norm_pt(
                lines[i].b * lines[j].c - lines[j].b * lines[i].c,
                lines[i].c * lines[j].a - lines[j].c * lines[i].a,
                det
            );
            int found = -1, t;
            for (t = 0; t < nP; t++) {
                if (pts[t].nx == p.nx && pts[t].ny == p.ny && pts[t].w == p.w) {
                    found = t;
                    break;
                }
            }
            if (found == -1) {
                if (nP >= MAX_P) return 0;
                p.mask = (1U << i) | (1U << j);
                pts[nP++] = p;
            } else {
                pts[found].mask |= (1U << i) | (1U << j);
            }
        }
    }

    if (nP <= 1) {
        *out_full_d = 0; *out_te = 0; *out_tk = 0;
        return 1;
    }

    int orig = 0;
    for (i = 1; i < nP; i++) {
        if (cmp_pt(pts[i], pts[orig]) < 0) orig = i;
    }

    uint32_t omask = pts[orig].mask;
    int l1_idx = -1, l2_idx = -1, inc_cnt = 0;
    for (i = 0; i < n; i++) {
        if ((omask >> i) & 1U) {
            inc_cnt++;
            if (l1_idx == -1 || cmp_slope(lines[i], lines[l1_idx]) < 0) l1_idx = i;
            if (l2_idx == -1 || cmp_slope(lines[i], lines[l2_idx]) > 0) l2_idx = i;
        }
    }
    int s_red = inc_cnt - 2;

    int k1 = 0, k2 = 0, m_int = 0;
    for (i = 0; i < nP; i++) {
        int on1 = (pts[i].mask >> l1_idx) & 1U;
        int on2 = (pts[i].mask >> l2_idx) & 1U;
        if (on1) k1++;
        if (on2) k2++;
        if (!on1 && !on2) {
            int64_t v1 = lines[l1_idx].a * pts[i].nx + lines[l1_idx].b * pts[i].ny + lines[l1_idx].c * pts[i].w;
            int64_t v2 = lines[l2_idx].a * pts[i].nx + lines[l2_idx].b * pts[i].ny + lines[l2_idx].c * pts[i].w;
            if (v1 > 0 && v2 < 0) m_int++;
        }
    }
    int k = k1 + k2;

    int l1_par = 0, l2_par = 0, b_blue = 0;
    for (i = 0; i < n; i++) {
        if ((omask >> i) & 1U) continue;
        if (cmp_slope(lines[i], lines[l1_idx]) == 0) l1_par++;
        else if (cmp_slope(lines[i], lines[l2_idx]) == 0) l2_par++;
        else {
            b_blue++;
            if (cmp_slope(lines[i], lines[l1_idx]) > 0 && cmp_slope(lines[i], lines[l2_idx]) < 0) {
                return 0;
            }
        }
    }
    if (b_blue + l1_par + l2_par + s_red != n - 2) return 0;

    int d1 = line_disc(lines[l1_idx], pts, nP);
    int d2 = line_disc(lines[l2_idx], pts, nP);
    int max_d12 = d1 >= d2 ? d1 : d2;
    int full_d = max_d12;
    for (i = 0; i < n; i++) {
        int di = line_disc(lines[i], pts, nP);
        if (di > full_d) full_d = di;
    }

    if (b_blue + l1_par + l2_par > k + m_int - 2 - (tamper_euler ? 1 : 0)) return 0;
    if (s_red > m_int - (tamper_red ? 1 : 0)) return 0;
    if (k + 2 * m_int < n) return 0;
    if (d1 + d2 < k + 2 * (m_int - 1)) return 0;
    if (max_d12 < ((n - 1) >> 1) + (tamper_half ? 1 : 0)) return 0;

    *out_full_d = full_d;
    *out_te = (b_blue + l1_par + l2_par == k + m_int - 2) ? 1 : 0;
    *out_tk = (k + 2 * m_int == n) ? 1 : 0;
    return 1;
}

static uint32_t lcg_next(uint32_t st) {
    return (1103515245U * st + 12345U) & 0x7FFFFFFFU;
}

int main(int argc, char **argv) {
    int neg = (argc > 1 && strcmp(argv[1], "--negative") == 0);
    Line w5[5] = {
        {-1, 1, 0}, {1, 1, 0}, {-1, 1, 1}, {1, 1, -1}, {0, 1, 0}
    };

    if (neg) {
        int caught = 0, fd = 0, te = 0, tk = 0;
        Line c6[6];
        int i;
        for (i = 0; i < 5; i++) { c6[i].a = 0; c6[i].b = 1; c6[i].c = -i; }
        c6[5].a = -1; c6[5].b = 1; c6[5].c = 0;
        if (!audit_arrangement(c6, 6, 1, 0, 0, &fd, &te, &tk)) { caught++; printf("NEG1 CAUGHT\n"); }

        Line p6[6];
        for (i = 0; i < 5; i++) { p6[i].a = -i; p6[i].b = 1; p6[i].c = 0; }
        p6[5].a = 1; p6[5].b = 1; p6[5].c = -10;
        if (!audit_arrangement(p6, 6, 0, 1, 0, &fd, &te, &tk)) { caught++; printf("NEG2 CAUGHT\n"); }

        if (!audit_arrangement(w5, 5, 0, 0, 1, &fd, &te, &tk)) { caught++; printf("NEG3 CAUGHT\n"); }
        if (audit_arrangement(w5, 5, 0, 0, 0, &fd, &te, &tk) && fd != 1) { caught++; printf("NEG4 CAUGHT\n"); }
        printf("NEG_CONTROLS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 2;
    }

    int tested = 0, tight_euler = 0, tight_k2m = 0;
    int n, s, i, fd, te, tk;

    for (n = 3; n <= 30; n++) {
        Line cc[MAX_N];
        for (i = 0; i < n - 1; i++) { cc[i].a = 0; cc[i].b = 1; cc[i].c = -i; }
        cc[n - 1].a = -1; cc[n - 1].b = 1; cc[n - 1].c = 0;
        if (!audit_arrangement(cc, n, 0, 0, 0, &fd, &te, &tk)) return 2;
        tested++; tight_euler += te; tight_k2m += tk;
    }

    if (!audit_arrangement(w5, 5, 0, 0, 0, &fd, &te, &tk) || fd != 2) return 2;
    tested++;
    printf("N5_EXACT_WITNESS: disc_X=%d lower_bound=2 MATCH\n", fd);

    for (s = 1; s <= 15; s++) {
        Line pp[MAX_N];
        for (i = 0; i < s + 2; i++) { pp[i].a = -i; pp[i].b = 1; pp[i].c = 0; }
        pp[s + 2].a = 1; pp[s + 2].b = 1; pp[s + 2].c = -10;
        if (!audit_arrangement(pp, s + 3, 0, 0, 0, &fd, &te, &tk)) return 2;
        tested++; tight_euler += te; tight_k2m += tk;
    }

    uint32_t st = 20261223U;
    int trial;
    for (trial = 0; trial < 1200; trial++) {
        st = lcg_next(st);
        int rn = 3 + (int)(st % 14U);
        Line rl[MAX_N];
        int cnt = 0;
        while (cnt < rn) {
            st = lcg_next(st);
            int64_t a = (int64_t)(st % 11U) - 5;
            st = lcg_next(st);
            int64_t b = 1 + (int64_t)(st % 3U);
            st = lcg_next(st);
            int64_t c = (int64_t)(st % 11U) - 5;
            int64_t g = gcd64(gcd64(a, b), c);
            if (g > 1) { a = a / g; b = b / g; c = c / g; }
            int dup = 0;
            for (i = 0; i < cnt; i++) {
                if (rl[i].a == a && rl[i].b == b && rl[i].c == c) { dup = 1; break; }
            }
            if (!dup) { rl[cnt].a = a; rl[cnt].b = b; rl[cnt].c = c; cnt++; }
        }
        if (!audit_arrangement(rl, rn, 0, 0, 0, &fd, &te, &tk)) return 2;
        if (fd > 0) { tested++; tight_euler += te; tight_k2m += tk; }
    }

    for (n = 5; n <= 1000; n++) {
        int new_lb = (n - 1) >> 1;
        int pkg56_lb = (n - 3) >> 2;
        if (pkg56_lb < 1) pkg56_lb = 1;
        if (new_lb <= pkg56_lb) return 2;
    }

    printf("ARRANGEMENTS_AUDITED: total=%d tight_euler=%d tight_k2m=%d\n", tested, tight_euler, tight_k2m);
    printf("STRICT_DOMINANCE: n=5..1000 PASS\n");
    printf("ALL PASS\n");
    return 0;
}
