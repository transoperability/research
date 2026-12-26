#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

/*
 * Skyline-MRV 6-Corner Reduction Solver for Mrs Perkins's Quilt:
 * Reduces n x n with N squares to c x c box with floor sky[x] = (x < u ? u : 0)
 * and ceiling ceil_y[x] = (x >= d ? d : c), using remaining K = N - 6 squares.
 * Uses narrowest-minimum-height valley MRV + confined-well lower bound.
 */
#define MAXC 64
#define MAXK 20

typedef struct { int x, y, s; } Tile;
static int G_c, G_remK, G_u, G_v, G_d, G_s_cap;
static int sky[MAXC], ceil_y[MAXC];
static Tile inner_tiles[MAXK];
static uint64_t sub_nodes = 0, sub_limit = 500000ULL;

static int gcd(int a, int b) {
    while (b) { int t = a % b; a = b; b = t; }
    return a;
}

static int dfs_sky(int placed, int rem_area, int cur_gcd) {
    if (++sub_nodes > sub_limit) return 0;
    if (rem_area == 0) return cur_gcd == 1;
    int rem_k = G_remK - placed;
    if (rem_k <= 0) return 0;

    // Select lowest-skyline segment; break ties by NARROWEST flat segment (MRV!)
    int best_x = -1, best_y = G_c + 1, best_w = G_c + 1;
    int x = 0;
    while (x < G_c) {
        int h = sky[x];
        if (h >= ceil_y[x]) { x++; continue; }
        int r = x + 1;
        while (r < G_c && sky[r] == h && ceil_y[r] == ceil_y[x]) r++;
        // Actually contiguous segment at height h (ceiling may step down inside!)
        int r_flat = x + 1;
        while (r_flat < G_c && sky[r_flat] == h && sky[r_flat] < ceil_y[r_flat]) r_flat++;
        int w = r_flat - x;
        if (h < best_y || (h == best_y && w < best_w)) {
            best_y = h;
            best_x = x;
            best_w = w;
        }
        x = r_flat;
    }
    if (best_x < 0) return 0;

    // Max ceiling along [best_x .. best_x + w)
    int max_h = ceil_y[best_x] - best_y;
    for (int i = 1; i < best_w; i++) {
        int ch = ceil_y[best_x + i] - best_y;
        if (ch < max_h && i == 0) max_h = ch;
    }
    // Note: tile at best_x with side s needs sky[best_x..best_x+s-1] == best_y AND best_y + s <= ceil_y[best_x..best_x+s-1]
    // Find max valid side s from best_x
    int s_max_fit = best_w;
    int c_cap = G_s_cap;
    if (c_cap < s_max_fit) s_max_fit = c_cap;
    int sq_rem = (int)floor(sqrt((double)rem_area));
    if (sq_rem < s_max_fit) s_max_fit = sq_rem;
    int valid_max = 0;
    int min_ceil = ceil_y[best_x];
    for (int s = 1; s <= s_max_fit; s++) {
        if (ceil_y[best_x + s - 1] < min_ceil) min_ceil = ceil_y[best_x + s - 1];
        if (best_y + s > min_ceil) break;
        valid_max = s;
    }
    if (valid_max == 0) return 0;

    // Confined-well lower bound for strictly enclosed narrow gap
    int left_wall = (best_x == 0) ? G_c : sky[best_x - 1];
    int right_wall = (best_x + best_w == G_c) ? G_c : sky[best_x + best_w];
    int wall_h = left_wall < right_wall ? left_wall : right_wall;
    if (wall_h > min_ceil) wall_h = min_ceil;
    int D = wall_h - best_y;
    if (best_w <= 6 && D > best_w) {
        int lb = (D + best_w - 1) / best_w;
        if (lb > rem_k) return 0;
    }

    if (rem_k == 1) {
        if (valid_max * valid_max != rem_area) return 0;
        if (gcd(cur_gcd, valid_max) != 1) return 0;
        inner_tiles[placed] = (Tile){best_x, best_y, valid_max};
        return 1;
    }

    for (int s = valid_max; s >= 1; s--) {
        int new_rem = rem_area - s * s;
        if (new_rem < rem_k - 1) continue;
        if ((int64_t)(rem_k - 1) * G_s_cap * G_s_cap < new_rem) continue;

        for (int i = 0; i < s; i++) sky[best_x + i] += s;
        inner_tiles[placed] = (Tile){best_x, best_y, s};
        if (dfs_sky(placed + 1, new_rem, gcd(cur_gcd, s))) return 1;
        for (int i = 0; i < s; i++) sky[best_x + i] -= s;
        if (sub_nodes > sub_limit) return 0;
    }
    return 0;
}

int solve_6corner_mrv(int n, int N, double tlim, uint64_t max_budget) {
    clock_t t0 = clock();
    G_remK = N - 6;
    uint64_t phases[4] = {2000ULL, 15000ULL, 80000ULL, max_budget};
    int mid_a = (int)(0.562 * n);

    for (int ph = 0; ph < 4; ph++) {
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
                    int u = a - b;
                    if (u >= c || d < u) continue;
                    int v = c - d;
                    int rem_area = c * c - u * u - v * v;
                    int s_cap = (c - u > d) ? (c - u) : d;
                    if (rem_area < G_remK || (int64_t)G_remK * s_cap * s_cap < rem_area) continue;
                    if ((double)(clock() - t0) / CLOCKS_PER_SEC > tlim) {
                        printf("MISS n=%d N=%d in %.4fs (phase %d)\n", n, N, (double)(clock() - t0) / CLOCKS_PER_SEC, ph);
                        return 0;
                    }

                    G_c = c; G_u = u; G_v = v; G_d = d; G_s_cap = s_cap;
                    for (int x = 0; x < c; x++) {
                        sky[x] = (x < u) ? u : 0;
                        ceil_y[x] = (x >= d) ? d : c;
                    }
                    int g6 = gcd(gcd(a, b), gcd(c, d));
                    sub_nodes = 0;
                    if (dfs_sky(0, rem_area, g6)) {
                        printf("SAT n=%d N=%d (a=%d b=%d c=%d d=%d ph=%d nodes=%llu) in %.4fs:\n",
                               n, N, a, b, c, d, ph, (unsigned long long)sub_nodes,
                               (double)(clock() - t0) / CLOCKS_PER_SEC);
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
    printf("MISS n=%d N=%d in %.4fs (all phases exhausted)\n", n, N, (double)(clock() - t0) / CLOCKS_PER_SEC);
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    int n = atoi(argv[1]), N = atoi(argv[2]);
    double tlim = atof(argv[3]);
    uint64_t budget = argc >= 5 ? strtoull(argv[4], NULL, 10) : 300000ULL;
    return solve_6corner_mrv(n, N, tlim, budget) ? 0 : 3;
}
