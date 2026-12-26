#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

// Fast C distance check ONLY on R*=2 orbits of n1=8 (12,490 orbits) + complete census of n1=6 (n=5 qubits)!
#define N1 8
#define NEDGES 28
#define TOTAL_G (1U << NEDGES)
static uint64_t done[1U << (NEDGES - 6)];
static uint32_t queue_buf[1U << 24];
static int pair_idx[8][8];

static inline int is_done(uint32_t g) { return (done[g >> 6] >> (g & 63)) & 1ULL; }
static inline void set_done(uint32_t g) { done[g >> 6] |= (1ULL << (g & 63)); }

static inline int is_conn_and_ecc(uint32_t g, int n1) {
    uint8_t adj[8] = {0}; int idx = 0;
    for (int i = 0; i < n1; i++)
        for (int j = i + 1; j < n1; j++) {
            if ((g >> idx) & 1) { adj[i] |= (1 << j); adj[j] |= (1 << i); }
            idx++;
        }
    uint8_t vis = 1, f1 = adj[0]; if (!f1) return 99;
    vis |= f1; uint8_t all = (1U << n1) - 1; if (vis == all) return 1;
    uint8_t f2 = 0, m = f1; while (m) { int u = __builtin_ctz(m); m &= m - 1; f2 |= adj[u]; }
    vis |= f2; if (vis == all) return 2;
    uint8_t f = vis;
    for (int s = 0; s < n1; s++) {
        uint8_t nf = f, mm = f; while (mm) { int u = __builtin_ctz(mm); mm &= mm - 1; nf |= adj[u]; }
        if (nf == f) break; f = nf;
    }
    return (f == all) ? 3 : 99;
}

static inline uint32_t apply_lc(uint32_t g, int v, int n1) {
    uint8_t nb[8]; int k = 0;
    for (int u = 0; u < n1; u++) if (u != v && ((g >> pair_idx[v][u]) & 1)) nb[k++] = u;
    for (int i = 0; i < k; i++)
        for (int j = i + 1; j < k; j++)
            g ^= (1U << pair_idx[nb[i]][nb[j]]);
    return g;
}

static inline int code_distance(uint32_t g, int n1) {
    uint8_t adj[8] = {0}; int idx = 0;
    for (int i = 0; i < n1; i++)
        for (int j = i + 1; j < n1; j++) {
            if ((g >> idx) & 1) { adj[i] |= (1 << j); adj[j] |= (1 << i); }
            idx++;
        }
    int min_wt = 99;
    for (int a = 1; a < (1 << n1); a++) {
        int a0 = a & 1, ga0 = __builtin_popcount(adj[0] & a) & 1;
        if (a0 == 0 && ga0 == 0) continue;
        int x_phys = a >> 1, z_phys = 0;
        for (int i = 1; i < n1; i++) if (__builtin_popcount(adj[i] & a) & 1) z_phys |= (1 << (i - 1));
        int wt = __builtin_popcount(x_phys | z_phys);
        if (wt < min_wt) min_wt = wt;
    }
    return min_wt;
}

int main() {
    // 1. n1 = 6 (n = 5 qubits):
    int idx = 0;
    for (int i = 0; i < 6; i++) for (int j = i + 1; j < 6; j++) pair_idx[i][j] = pair_idx[j][i] = idx++;
    int n5_r1[8]={0}, n5_r2[8]={0}, n5_r3=0;
    for (uint32_t g = 0; g < (1U << 15); g++) {
        if (is_done(g)) continue;
        int e0 = is_conn_and_ecc(g, 6); if (e0 == 99) { set_done(g); continue; }
        uint32_t qh=0, qt=0; set_done(g); queue_buf[qt++]=g; int best=e0;
        while (qh<qt) {
            uint32_t c = queue_buf[qh++];
            for (int v=0; v<6; v++) {
                uint32_t nx = apply_lc(c, v, 6);
                if (!is_done(nx)) { set_done(nx); queue_buf[qt++]=nx; int en=is_conn_and_ecc(nx,6); if (en<best) best=en; }
            }
        }
        int d = code_distance(g, 6);
        if (best==1) n5_r1[d]++; else if (best==2) n5_r2[d]++; else n5_r3++;
    }
    printf("n=5 (n1=6): R*=1 d1=%d d2=%d d3=%d | R*=2 d1=%d d2=%d d3=%d | R*>=3:%d\n",
           n5_r1[1],n5_r1[2],n5_r1[3], n5_r2[1],n5_r2[2],n5_r2[3], n5_r3);

    // 2. n1 = 8 (n = 7 qubits) R*=2 distance check!
    memset(done, 0, sizeof(done));
    idx = 0;
    for (int i = 0; i < 8; i++) for (int j = i + 1; j < 8; j++) pair_idx[i][j] = pair_idx[j][i] = idx++;
    int r2_d[8] = {0}; uint32_t ex_d3 = 0;
    for (uint32_t g = 0; g < TOTAL_G; g++) {
        if (is_done(g)) continue;
        int e0 = is_conn_and_ecc(g, 8); if (e0 == 99) { set_done(g); continue; }
        uint32_t qh=0, qt=0; set_done(g); queue_buf[qt++]=g; int best=e0;
        while (qh<qt) {
            uint32_t c = queue_buf[qh++];
            for (int v=0; v<8; v++) {
                uint32_t nx = apply_lc(c, v, 8);
                if (!is_done(nx)) { set_done(nx); queue_buf[qt++]=nx; int en=is_conn_and_ecc(nx,8); if (en<best) best=en; }
            }
        }
        if (best == 2) {
            int d = code_distance(g, 8);
            r2_d[d]++;
            if (d >= 3 && !ex_d3) ex_d3 = g;
        }
    }
    printf("n=7 (n1=8) R*=2 by distance: d1=%d d2=%d d3=%d d4=%d (ex_d3=%u)\n",
           r2_d[1], r2_d[2], r2_d[3], r2_d[4], ex_d3);
    return 0;
}
