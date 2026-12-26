#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

#define MAXN 150
#define MAXK 24

typedef struct { int x, y, s; } Tile;
static int G_n, G_N;
static int H[MAXN];
static Tile tiles[MAXK];
static uint64_t nodes = 0;
static clock_t t_start;
static double t_limit;
static int found = 0, timed_out = 0;
static int G_mode = 0;

static int gcd(int a, int b) {
    while (b) { int t = a % b; a = b; b = t; }
    return a;
}

static int dfs(int placed, int rem_area, int cur_gcd) {
    nodes++;
    if ((nodes & 65535ULL) == 0) {
        if ((double)(clock() - t_start) / CLOCKS_PER_SEC > t_limit) {
            timed_out = 1;
            return 0;
        }
    }
    if (rem_area == 0) {
        if (cur_gcd == 1) { found = 1; return 1; }
        return 0;
    }
    int rem_k = G_N - placed;
    if (rem_k <= 0) return 0;

    // Scan skyline runs: find all strict local-min valleys (lh > h && rh > h)
    // Pick the strict valley with MINIMUM fit = min(W, n-h) (exact MRV!)
    int best_x = -1, best_y = -1, best_W = 0, best_fit = G_n + 1;
    int well_lb = 0;
    int global_max_fit = 0;

    for (int x = 0; x < G_n; ) {
        int h = H[x];
        int xr = x;
        while (xr + 1 < G_n && H[xr + 1] == h) xr++;
        if (h < G_n) {
            int W = xr - x + 1;
            int avail_h = G_n - h;
            int fit = W < avail_h ? W : avail_h;
            if (fit > global_max_fit) global_max_fit = fit;

            int lh = (x == 0) ? G_n : H[x - 1];
            int rh = (xr == G_n - 1) ? G_n : H[xr + 1];
            if (lh > h && rh > h) {
                int min_wall = lh < rh ? lh : rh;
                int D = min_wall - h;
                int req = (D + W - 1) / W;
                if (req < 1) req = 1;
                well_lb += req;
                if (well_lb > rem_k) return 0;

                // MRV priority: tightest fit (tie-break by smallest y then x)
                if (fit < best_fit || (fit == best_fit && h < best_y)) {
                    best_fit = fit;
                    best_x = x;
                    best_y = h;
                    best_W = W;
                }
            }
        }
        x = xr + 1;
    }
    if (best_x < 0) return 0;
    if (global_max_fit >= G_n) global_max_fit = G_n - 1;
    if ((long long)rem_k * global_max_fit * global_max_fit < rem_area) return 0;

    int x0 = best_x, y0 = best_y;
    int max_s = best_fit;
    if (max_s >= G_n) max_s = G_n - 1;

    if (rem_k == 1) {
        if (max_s * max_s != rem_area) return 0;
        int s = max_s;
        if (gcd(cur_gcd, s) != 1) return 0;
        tiles[placed] = (Tile){x0, y0, s};
        found = 1;
        return 1;
    }

    int hi = (int)floor(sqrt((double)rem_area));
    if (max_s < hi) hi = max_s;
    if (placed == 0 && hi >= G_n) hi = G_n - 1;

    long long min_sq = (long long)rem_area - (long long)(rem_k - 1) * global_max_fit * global_max_fit;
    int lo = 1;
    if (min_sq > 1) {
        lo = (int)ceil(sqrt((double)min_sq));
        if (lo * lo < min_sq) lo++;
    }
    if (lo > hi) return 0;

    int cands[MAXN], nc = 0;
    if (G_mode == 1 && placed == 0) {
        int pivot = (int)(0.57 * G_n);
        if (pivot > hi) pivot = hi;
        if (pivot < lo) pivot = lo;
        for (int d = 0; d <= hi - lo; d++) {
            if (d == 0) cands[nc++] = pivot;
            else {
                if (pivot - d >= lo) cands[nc++] = pivot - d;
                if (pivot + d <= hi) cands[nc++] = pivot + d;
            }
        }
    } else {
        for (int s = hi; s >= lo; s--) cands[nc++] = s;
    }

    for (int idx = 0; idx < nc; idx++) {
        int s = cands[idx];
        int new_rem = rem_area - s * s;
        if (new_rem < rem_k - 1) continue;
        // Sound D_4 symmetry at placed == 0? Note: with MRV, placed=0 ALWAYS sees H[0..n-1]=0, so x0=0, y0=0!
        if (placed > 0) {
            if (y0 == 0 && x0 + s == G_n && s > tiles[0].s) continue;
            if (x0 == 0 && y0 + s == G_n && s > tiles[0].s) continue;
            if (x0 + s == G_n && y0 + s == G_n && s > tiles[0].s) continue;
        }
        if (placed == 0 && s > G_n / 2) {
            int r = G_n - s;
            int min_strip = (s + r - 1) / r;
            if (2 * min_strip + 1 > rem_k - 1) continue;
        }

        for (int k = 0; k < s; k++) H[x0 + k] += s;
        tiles[placed] = (Tile){x0, y0, s};
        if (dfs(placed + 1, new_rem, gcd(cur_gcd, s))) return 1;
        for (int k = 0; k < s; k++) H[x0 + k] -= s;
        if (timed_out) return 0;
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) return 1;
    G_n = atoi(argv[1]);
    G_N = atoi(argv[2]);
    t_limit = atof(argv[3]);
    G_mode = argc >= 5 ? atoi(argv[4]) : 0;
    memset(H, 0, sizeof(H));
    nodes = 0; found = 0; timed_out = 0;
    t_start = clock();
    dfs(0, G_n * G_n, 0);
    double dt = (double)(clock() - t_start) / CLOCKS_PER_SEC;
    if (found) {
        printf("SAT n=%d N=%d time=%.4fs nodes=%llu\n", G_n, G_N, dt, nodes);
        for (int i = 0; i < G_N; i++)
            printf("  (%d,%d,%d)%s", tiles[i].x, tiles[i].y, tiles[i].s, (i % 5 == 4 || i == G_N - 1) ? "\n" : "");
        return 0;
    } else if (!timed_out) {
        printf("UNSAT n=%d N=%d time=%.4fs nodes=%llu\n", G_n, G_N, dt, nodes);
        return 2;
    } else {
        printf("TIMEOUT n=%d N=%d time=%.4fs nodes=%llu\n", G_n, G_N, dt, nodes);
        return 3;
    }
}
