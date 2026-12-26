#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

/*
 * 6-Corner Skeleton Reduction Solver for Mrs Perkins's Quilt:
 * Fixes 6 corners: TL(0,0,a), TR(a,0,b), BL(0,a,b), BR(n-c,n-c,c),
 *   L_BR(b,n-d,d), T_BR(n-d,b,d) where b = n-a, d = a-c, a >= b >= c >= d >= 1, a <= 2c.
 * Reduces remaining (N-6) squares to a tiny c x c box with TL corner (a-b)^2
 * and BR corner (c-d)^2 already pre-filled!
 */
#define MAXC 64
#define MAXK 20

typedef struct { int x, y, s; } Tile;
static int G_c, G_remK, G_u, G_v, G_s_cap; // u = a-b, v = c-d, s_cap = max(c-u, d)
static uint8_t occ[MAXC][MAXC];   // occ[y][x]: 0=empty, 1=filled
static Tile inner_tiles[MAXK];
static uint64_t sub_nodes = 0, sub_limit = 500000ULL;
static int found = 0;

static int gcd(int a, int b) {
    while (b) { int t = a % b; a = b; b = t; }
    return a;
}

static int dfs_grid(int placed, int rem_area, int cur_gcd) {
    if (++sub_nodes > sub_limit) return 0;
    if (rem_area == 0) {
        if (cur_gcd == 1) { found = 1; return 1; }
        return 0;
    }
    int rem_k = G_remK - placed;
    if (rem_k <= 0) return 0;

    // Find top-most left-most empty cell (x0, y0) in [0..G_c-1]^2
    int x0 = -1, y0 = -1;
    for (int y = 0; y < G_c; y++) {
        for (int x = 0; x < G_c; x++) {
            if (!occ[y][x]) { x0 = x; y0 = y; goto got_cell; }
        }
    }
got_cell:
    if (x0 < 0) return 0;

    // Max square s starting at (x0, y0)
    int max_w = 0;
    while (x0 + max_w < G_c && !occ[y0][x0 + max_w]) max_w++;
    int max_s = G_c - y0;
    if (max_w < max_s) max_s = max_w;
    // Also verify rectangular block is empty (if lower rows have pre-filled BR corner `[d..c-1]^2`!)
    // Actually only `[d..c-1]x[d..c-1]` is pre-filled at bottom-right; check each s cleanly!
    int hi = (int)floor(sqrt((double)rem_area));
    if (max_s < hi) hi = max_s;

    if (rem_k == 1) {
        if (hi * hi != rem_area) return 0;
        int s = hi;
        for (int dy = 0; dy < s; dy++)
            for (int dx = 0; dx < s; dx++)
                if (occ[y0 + dy][x0 + dx]) return 0;
        if (gcd(cur_gcd, s) != 1) return 0;
        inner_tiles[placed] = (Tile){x0, y0, s};
        found = 1;
        return 1;
    }

    for (int s = hi; s >= 1; s--) {
        int new_rem = rem_area - s * s;
        if (new_rem < rem_k - 1) continue;
        if ((int64_t)(rem_k - 1) * G_s_cap * G_s_cap < new_rem) continue;
        // Check if s x s at (x0, y0) is completely empty
        int clash = 0;
        for (int dy = 0; dy < s && !clash; dy++)
            for (int dx = 0; dx < s; dx++)
                if (occ[y0 + dy][x0 + dx]) { clash = 1; break; }
        if (clash) continue;

        for (int dy = 0; dy < s; dy++)
            for (int dx = 0; dx < s; dx++)
                occ[y0 + dy][x0 + dx] = 1;
        inner_tiles[placed] = (Tile){x0, y0, s};
        if (dfs_grid(placed + 1, new_rem, gcd(cur_gcd, s))) return 1;
        for (int dy = 0; dy < s; dy++)
            for (int dx = 0; dx < s; dx++)
                occ[y0 + dy][x0 + dx] = 0;
        if (sub_nodes > sub_limit) return 0;
    }
    return 0;
}

int solve_6corner(int n, int N, double tlim, uint64_t budget) {
    clock_t t0 = clock();
    G_remK = N - 6;
    found = 0;

    uint64_t phases[3] = {5000ULL, 50000ULL, budget};
    int mid_a = (int)(0.562 * n);
    for (int ph = 0; ph < 3; ph++) {
        sub_limit = phases[ph];
        for (int da = 0; da <= n / 6 + 2; da++) {
            int a_arr[2] = {mid_a + da, mid_a - da};
            for (int ai = 0; ai < (da == 0 ? 1 : 2); ai++) {
                int a = a_arr[ai];
                int b = n - a;
                if (a <= b || b < 2) continue;
                int c_max = b < MAXC ? b : MAXC;
                int c_min = (a + 1) / 2;
                if (c_min < 2) c_min = 2;
                for (int c = c_min; c <= c_max; c++) {
                    int d = a - c;
                    if (d < 1 || d > c) continue;
                    int u = a - b; // TL protrusion into central box [b..b+c)
                    if (u >= c || d < u) continue; // Ensure TL (0..a) & BR (n-c..n) are disjoint
                    int v = c - d; // 2c - a >= 0
                    int rem_area = c * c - u * u - v * v;
                    int s_cap = (c - u > d) ? (c - u) : d;
                    if (rem_area < G_remK || (int64_t)G_remK * s_cap * s_cap < rem_area) continue;
                    if ((double)(clock() - t0) / CLOCKS_PER_SEC > tlim) {
                        printf("MISS n=%d N=%d in %.4fs (phase %d)\n", n, N, (double)(clock() - t0) / CLOCKS_PER_SEC, ph);
                        return 0;
                    }

                    G_c = c; G_u = u; G_v = v; G_s_cap = s_cap;
                    memset(occ, 0, sizeof(occ));
                    for (int y = 0; y < u; y++)
                        for (int x = 0; x < u; x++) occ[y][x] = 1;
                    for (int y = d; y < c; y++)
                        for (int x = d; x < c; x++) occ[y][x] = 1;

                    int g6 = gcd(gcd(a, b), gcd(c, d));
                    sub_nodes = 0;
                    if (dfs_grid(0, rem_area, g6)) {
                        printf("SAT n=%d N=%d (a=%d b=%d c=%d d=%d ph=%d) in %.4fs:\n",
                               n, N, a, b, c, d, ph, (double)(clock() - t0) / CLOCKS_PER_SEC);
                        printf("  (%d,%d,%d) (%d,%d,%d) (%d,%d,%d) (%d,%d,%d) (%d,%d,%d) (%d,%d,%d)\n",
                               0,0,a, a,0,b, 0,a,b, n-c,n-c,c, b,n-d,d, n-d,b,d);
                        for (int i = 0; i < G_remK; i++)
                            printf("  (%d,%d,%d)%s", b + inner_tiles[i].x, b + inner_tiles[i].y, inner_tiles[i].s,
                                   (i % 5 == 4 || i == G_remK - 1) ? "\n" : "");
                        return 1;
                    }
                }
            }
        }
    }
    printf("MISS n=%d N=%d in %.4fs\n", n, N, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    int n = atoi(argv[1]), N = atoi(argv[2]);
    double tlim = atof(argv[3]);
    uint64_t budget = argc >= 5 ? strtoull(argv[4], NULL, 10) : 200000ULL;
    return solve_6corner(n, N, tlim, budget) ? 0 : 3;
}
