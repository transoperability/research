#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

// Enumerate ALL 6,103 connected LC orbits at n1 = 7 (n=6 qubits):
// Count how many have R*=1 vs R*=2, and compute exact code distance d of EVERY R*=2 orbit!
static uint8_t done[1 << 21];
static uint32_t queue_buf[1 << 18];

static inline int is_conn_and_ecc(uint32_t g, int n1) {
    uint8_t adj[8] = {0};
    int idx = 0;
    for (int i = 0; i < n1; i++)
        for (int j = i + 1; j < n1; j++) {
            if ((g >> idx) & 1) { adj[i] |= (1 << j); adj[j] |= (1 << i); }
            idx++;
        }
    uint8_t vis = 1, f1 = adj[0];
    if (!f1) return 99;
    vis |= f1;
    if (vis == (1 << n1) - 1) return 1;
    uint8_t f2 = 0;
    for (int u = 1; u < n1; u++) if ((f1 >> u) & 1) f2 |= adj[u];
    vis |= f2;
    if (vis == (1 << n1) - 1) return 2;
    uint8_t f = vis;
    for (int s = 0; s < n1; s++) {
        uint8_t nf = f;
        for (int u = 0; u < n1; u++) if ((f >> u) & 1) nf |= adj[u];
        f = nf;
    }
    if (f != (1 << n1) - 1) return 99;
    return 3;
}

static inline uint32_t apply_lc(uint32_t g, int v, int n1, const int pair_idx[8][8]) {
    uint8_t nb[8]; int k = 0;
    for (int u = 0; u < n1; u++) if (u != v && ((g >> pair_idx[v][u]) & 1)) nb[k++] = u;
    for (int i = 0; i < k; i++)
        for (int j = i + 1; j < k; j++)
            g ^= (1U << pair_idx[nb[i]][nb[j]]);
    return g;
}

// Compute exact distance d of S_Gamma (n = n1-1 = 6 physical qubits)!
// Recall S_Gamma = { (a, Gamma*a)|_[n] : a_0 = 0, (Gamma*a)_0 = 0 },
// and N = S_Gamma^\perp = { (a, Gamma*a)|_[n] : ANY a \in F_2^{n1} }!
// Wait: N/S_Gamma consists of words (a, Gamma*a)|_[n] where (a_0, (Gamma*a)_0) != (0, 0)!
// So distance d = min weight over ALL non-zero (a_0, (Gamma*a)_0) of (a_[n], (Gamma*a)_[n])!
static inline int code_distance_n6(uint32_t g, int n1) {
    uint8_t adj[8] = {0};
    int idx = 0;
    for (int i = 0; i < n1; i++)
        for (int j = i + 1; j < n1; j++) {
            if ((g >> idx) & 1) { adj[i] |= (1 << j); adj[j] |= (1 << i); }
            idx++;
        }
    int min_wt = 99;
    for (int a = 1; a < (1 << n1); a++) {
        int a0 = a & 1;
        int ga0 = __builtin_popcount(adj[0] & a) & 1;
        if (a0 == 0 && ga0 == 0) continue; // in S_Gamma, not N\S_Gamma!
        int x_phys = a >> 1;
        int z_phys = 0;
        for (int i = 1; i < n1; i++) {
            if (__builtin_popcount(adj[i] & a) & 1) z_phys |= (1 << (i - 1));
        }
        int wt = __builtin_popcount(x_phys | z_phys);
        if (wt < min_wt) min_wt = wt;
    }
    return min_wt;
}

int main() {
    int n1 = 7;
    int pair_idx[8][8]; int idx = 0;
    for (int i = 0; i < n1; i++)
        for (int j = i + 1; j < n1; j++)
            pair_idx[i][j] = pair_idx[j][i] = idx++;
    uint32_t N = 1U << idx;
    int cnt_r1 = 0, cnt_r2 = 0;
    int r2_by_d[8] = {0}, r1_by_d[8] = {0};
    uint32_t ex_r2_d3 = 0;
    for (uint32_t g = 0; g < N; g++) {
        if (done[g]) continue;
        int e0 = is_conn_and_ecc(g, n1);
        if (e0 == 99) { done[g] = 1; continue; }
        int qh = 0, qt = 0;
        done[g] = 1; queue_buf[qt++] = g;
        int best = e0;
        while (qh < qt) {
            uint32_t cur = queue_buf[qh++];
            for (int v = 0; v < n1; v++) {
                uint32_t nxt = apply_lc(cur, v, n1, pair_idx);
                if (!done[nxt]) {
                    done[nxt] = 1; queue_buf[qt++] = nxt;
                    int en = is_conn_and_ecc(nxt, n1);
                    if (en < best) best = en;
                }
            }
        }
        int d = code_distance_n6(g, n1);
        if (best == 1) { cnt_r1++; r1_by_d[d]++; }
        else { cnt_r2++; r2_by_d[d]++; if (d >= 3 && !ex_r2_d3) ex_r2_d3 = g; }
    }
    printf("n=6 (6103 connected LC orbits): R*=1: %d, R*=2: %d\n", cnt_r1, cnt_r2);
    printf("R*=1 by distance d: d=1:%d d=2:%d d=3:%d d=4:%d\n", r1_by_d[1], r1_by_d[2], r1_by_d[3], r1_by_d[4]);
    printf("R*=2 by distance d: d=1:%d d=2:%d d=3:%d d=4:%d (ex_r2_d3=%u)\n", r2_by_d[1], r2_by_d[2], r2_by_d[3], r2_by_d[4], ex_r2_d3);
    return 0;
}
