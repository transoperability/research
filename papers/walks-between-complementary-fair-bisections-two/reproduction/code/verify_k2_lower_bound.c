/* Quadratic Lower Bound Addendum ISO C99 Verifier: Pure Exact-Integer All-Lengths Bound & Burnside Census */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define MAX_M 100
#define MAX_V 4096

typedef struct {
    int u;
    int v;
} Coord;

static int exact_formula(int m) {
    int k = (m - 22) >> 3;
    while (24 * k > m - 22) k--;
    while (24 * (k + 1) <= m - 22) k++;
    int p = m - 22 - 24 * k;
    int eps = p & 1;
    if (eps == 0) {
        return 24 * k * k + 52 * k + 35 + (2 * k + 2) * p;
    }
    return 24 * k * k + 60 * k + 37 + (2 * k + 3) * (p - 1);
}

static int baseline_formula(int m) {
    int k = 0;
    while (24 * (k + 1) <= m - 22) k++;
    int p = m - 22 - 24 * k;
    int eps = p & 1;
    return 24 * k * k + 52 * k + 31 + (2 * k + 2) * (p - eps) + eps;
}

static int word_is_b[2 * MAX_M];
static int D_arr[2 * MAX_M + 1];
static int E_arr[MAX_M + 1];
static Coord verts[MAX_V];
static int vid_map[MAX_M + 1][MAX_M + 1];
static int dist_arr[MAX_V];
static int queue_arr[MAX_V];

/* Exact 1-swap adjacency check on two vertices (u1, v1) and (u2, v2) in the 1-containing half + B=(0, L+2) */
static int is_adj_1swap(int m, int u1, int v1, int u2, int v2) {
    int diff = 0;
    int i;
    for (i = 0; i < 2 * m; i++) {
        int in1 = (i < u1) || (i >= u1 + v1 && i < m + v1);
        int in2 = (i < u2) || (i >= u2 + v2 && i < m + v2);
        if (in1 != in2) diff++;
    }
    return diff == 2;
}

static int audit_m(int m, int tamper_m1, int tamper_m2, int *out_V, int *out_dist) {
    int k = 0;
    while (24 * (k + 1) <= m - 22) k++;
    int p = m - 22 - 24 * k;
    int eps = p & 1;
    int L = 16 * k + 12 + p - eps;
    int idx = 0;
    int i, u, v;

    for (i = 0; i < (L >> 1); i++) { word_is_b[idx++] = 0; word_is_b[idx++] = 1; }
    for (i = 0; i < 7; i++) word_is_b[idx++] = 0;
    for (i = 0; i < k; i++) {
        int j;
        for (j = 0; j < 4; j++) word_is_b[idx++] = 1;
        for (j = 0; j < 4; j++) word_is_b[idx++] = 0;
    }
    for (i = 0; i < 3 + eps; i++) word_is_b[idx++] = 1;
    for (i = 0; i < (L >> 1); i++) { word_is_b[idx++] = 0; word_is_b[idx++] = 1; }
    for (i = 0; i < 4; i++) word_is_b[idx++] = 1;
    for (i = 0; i < 4 * k + 3; i++) { word_is_b[idx++] = 0; word_is_b[idx++] = 1; }
    if (eps) word_is_b[idx++] = 1;

    if (idx != 2 * m) return 0;

    D_arr[0] = 0;
    for (i = 0; i < 2 * m; i++) {
        D_arr[i + 1] = D_arr[i] + (word_is_b[i] ? 1 : -1);
    }
    for (v = 0; v <= m; v++) {
        E_arr[v] = D_arr[m + v] - eps;
    }
    if (D_arr[m] == 0) return 0;

    memset(vid_map, -1, sizeof(vid_map));
    int nV = 0;
    int idA = -1;
    int min_v_m1 = 1000000;
    int max_v_m2 = -1;

    for (u = 1; u < m; u++) {
        for (v = 1; v <= m; v++) {
            if (D_arr[u] + E_arr[v] == D_arr[u + v]) {
                if (v == 1 || u == m - 1) return 0;
                if (nV >= MAX_V - 2) return 0;
                verts[nV].u = u;
                verts[nV].v = v;
                vid_map[u][v] = nV;
                if (v == m) {
                    if (idA != -1 || u != L + 2) return 0;
                    idA = nV;
                }
                if (u + v == m && v < min_v_m1) min_v_m1 = v;
                if (u + v == m + L - 1 && v > max_v_m2) max_v_m2 = v;
                nV++;
            }
        }
    }
    if (idA == -1) return 0;

    int req_m1 = (eps == 0) ? (8 * k + 10) : (L + 1);
    int req_m2 = (eps == 0) ? (m - 5) : (m - 4);
    if (tamper_m1) req_m1++;
    if (tamper_m2) req_m2--;
    if (min_v_m1 < req_m1 || max_v_m2 > req_m2) return 0;

    /* Add B = (0, L+2) */
    int idB = nV++;
    verts[idB].u = 0;
    verts[idB].v = L + 2;
    vid_map[0][L + 2] = idB;

    /* Verify exact BFS from B to A using 1-swap adjacency */
    for (i = 0; i < nV; i++) dist_arr[i] = -1;
    int head = 0, tail = 0;
    dist_arr[idB] = 0;
    queue_arr[tail++] = idB;

    while (head < tail) {
        int cur = queue_arr[head++];
        int cu = verts[cur].u;
        int cv = verts[cur].v;
        int du, dv;
        for (du = -1; du <= 1; du++) {
            for (dv = -1; dv <= 1; dv++) {
                if (du == 0 && dv == 0) continue;
                int nu = cu + du;
                int nv = cv + dv;
                if (nu < 0 || nu >= m || nv < 1 || nv > m) continue;
                int nxt = vid_map[nu][nv];
                if (nxt == -1) continue;
                if (dist_arr[nxt] == -1 && is_adj_1swap(m, cu, cv, nu, nv)) {
                    dist_arr[nxt] = dist_arr[cur] + 1;
                    queue_arr[tail++] = nxt;
                }
            }
        }
    }

    int ex = exact_formula(m);
    if (dist_arr[idA] != ex) return 0;
    *out_V = 2 * (nV - 1);
    *out_dist = dist_arr[idA];
    return 1;
}

static int popcount32(uint32_t x) {
    int c = 0;
    while (x) {
        x &= (x - 1);
        c++;
    }
    return c;
}

static uint32_t rev_bits(uint32_t x, int n) {
    uint32_t r = 0;
    int i;
    for (i = 0; i < n; i++) {
        if ((x >> i) & 1U) r |= (1U << (n - 1 - i));
    }
    return r;
}

static int cmp_u32(const void *a, const void *b) {
    uint32_t va = *(const uint32_t *)a;
    uint32_t vb = *(const uint32_t *)b;
    if (va < vb) return -1;
    if (va > vb) return 1;
    return 0;
}

static int verify_burnside_orbits(int tamper) {
    int exp_orbits[8] = {0, 0, 0, 0, 39, 135, 543, 2079};
    if (tamper) exp_orbits[4] = 54;
    static uint32_t buf[16384];
    int m;
    for (m = 4; m <= 7; m++) {
        int n = 2 * m;
        uint32_t full = (1U << n) - 1U;
        uint32_t z;
        int cnt = 0;
        for (z = 1; z < full; z++) {
            if (popcount32(z) & 1) continue;
            uint32_t r = rev_bits(z, n);
            uint32_t c1 = z ^ full;
            uint32_t c2 = r ^ full;
            uint32_t mn = z;
            if (r < mn) mn = r;
            if (c1 < mn) mn = c1;
            if (c2 < mn) mn = c2;
            buf[cnt++] = mn;
        }
        qsort(buf, (size_t)cnt, sizeof(uint32_t), cmp_u32);
        int uniq = 0;
        int i;
        for (i = 0; i < cnt; i++) {
            if (i == 0 || buf[i] != buf[i - 1]) uniq++;
        }
        int burnside_num = (1 << (n - 1)) - 2 + (1 << m) - 2 + ((m & 1) ? 0 : (1 << m));
        if (4 * uniq != burnside_num) return 0;
        if (uniq != exp_orbits[m]) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    int neg = (argc > 1 && strcmp(argv[1], "--negative") == 0);
    if (neg) {
        int caught = 0;
        int v = 0, d = 0;
        if (!audit_m(46, 1, 0, &v, &d)) { caught++; printf("NEG1 CAUGHT\n"); }
        if (!audit_m(46, 0, 1, &v, &d)) { caught++; printf("NEG2 CAUGHT\n"); }
        if (!audit_m(47, 0, 1, &v, &d)) { caught++; printf("NEG3 CAUGHT\n"); }
        if (!verify_burnside_orbits(1)) { caught++; printf("NEG4 CAUGHT\n"); }
        printf("NEG_CONTROLS: %d/4 CAUGHT\n", caught);
        return (caught == 4) ? 1 : 2;
    }

    int total_V = 0;
    int m;
    for (m = 46; m <= 93; m++) {
        int v = 0, d = 0;
        if (!audit_m(m, 0, 0, &v, &d)) {
            printf("FAIL m=%d\n", m);
            return 2;
        }
        total_V += v;
        if (m == 46 || m == 47 || m == 48 || m == 69 || m == 70 || m == 71 || m == 92 || m == 93) {
            int al = baseline_formula(m);
            printf("SAMPLE m=%d V=%d exact_dist=%d baseline_lb=%d closed_gap=%d\n", m, v, d, al, d - al);
        }
    }
    printf("ALL_48_LENGTHS_EXACT: m=46..93 total_V=%d gap=0/48\n", total_V);
    if (!verify_burnside_orbits(0)) {
        printf("FAIL BURNSIDE\n");
        return 2;
    }
    printf("BURNSIDE_ORBITS: m=4:39 m=5:135 m=6:543 m=7:2079\n");
    printf("ALL PASS\n");
    return 0;
}
