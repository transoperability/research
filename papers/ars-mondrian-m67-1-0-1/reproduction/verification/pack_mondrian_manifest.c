#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

/*
 * Exact Mondrian Art Packer & Enumerator (zero silent drops):
 * 1. Enumerates all exact-area-sum recipes inside [Amin, Amin + max_def] summing to n*n.
 * 2. Tests each recipe for exact non-overlapping packing into [0, n)^2 using:
 *    - Narrowest-lowest-valley skyline MRV
 *    - D_4 8x WLOG symmetry: TL(0,0) has minimal recipe index among the 4 corners,
 *      and is oriented horizontally (rw <= rh).
 *    - 128-bit exact subset-sum side-length check across the entire flat gap width `w`
 *      whenever wall heights bound [x0..x0+w) (sound because every cell on y0 in the well
 *      must be flush-covered by bottom edges of distinct unused rectangles).
 * 3. Reports SAT / UNSAT / CAPPED cleanly (never treats capped as UNSAT).
 */

#define MAXN 72
#define MAXP 64

typedef struct { int w, h, a; } Rect;
typedef struct { int x, y, w, h, id; } Placed;

static int G_n, G_k, G_max_def;
static Rect rec[MAXP];
static uint8_t used[MAXP];
static int sky[MAXN];
static Placed sol[MAXP];
static int corner_TL_id = -1;

static uint64_t dfs_nodes = 0, node_cap = 200000ULL;
static int hit_cap = 0;

// 128-bit bitset shift-OR helper for sum up to G_n (<= 71 < 128)
typedef struct { uint64_t lo, hi; } Bits128;

static inline Bits128 b128_or_shl(Bits128 b, int sh) {
    Bits128 r = b;
    if (sh == 0) return r;
    if (sh < 64) {
        r.hi |= (b.hi << sh) | (b.lo >> (64 - sh));
        r.lo |= (b.lo << sh);
    } else if (sh < 128) {
        r.hi |= (b.lo << (sh - 64));
    }
    return r;
}

static inline int b128_test(Bits128 b, int bit) {
    if (bit < 0 || bit >= 128) return 0;
    if (bit < 64) return (int)((b.lo >> bit) & 1ULL);
    return (int)((b.hi >> (bit - 64)) & 1ULL);
}

static int can_partition_width(int target_w, int max_h_avail) {
    Bits128 dp = {1ULL, 0ULL};
    for (int i = 0; i < G_k; i++) {
        if (used[i]) continue;
        int w = rec[i].w, h = rec[i].h;
        Bits128 nxt = dp;
        if (w <= target_w && h <= max_h_avail) {
            nxt = b128_or_shl(nxt, w);
        }
        if (h != w && h <= target_w && w <= max_h_avail) {
            Bits128 b2 = b128_or_shl(dp, h);
            nxt.lo |= b2.lo;
            nxt.hi |= b2.hi;
        }
        dp = nxt;
        if (b128_test(dp, target_w)) return 1;
    }
    return b128_test(dp, target_w);
}

static int can_fit_anywhere(int w, int h) {
    // Check if (w,h) or (h,w) fits completely above sky[0..G_n-1] within G_n
    for (int rot = 0; rot < (w == h ? 1 : 2); rot++) {
        int rw = rot ? h : w, rh = rot ? w : h;
        if (rw > G_n || rh > G_n) continue;
        int limit_y = G_n - rh;
        int run = 0;
        for (int x = 0; x < G_n; x++) {
            if (sky[x] <= limit_y) {
                if (++run >= rw) return 1;
            } else {
                run = 0;
            }
        }
    }
    return 0;
}

static int dfs_pack(int placed) {
    if (++dfs_nodes > node_cap) { hit_cap = 1; return 0; }
    if (placed == G_k) return 1;

    int min_side = G_n + 1;
    for (int i = 0; i < G_k; i++) {
        if (!used[i] && rec[i].w < min_side) min_side = rec[i].w;
    }
    if (sky[0] < G_n && G_n - sky[0] < min_side) return 0;
    if (sky[G_n - 1] < G_n && G_n - sky[G_n - 1] < min_side) return 0;

    // Pick lowest skyline segment; tie-break by narrowest flat segment
    int best_x = -1, best_y = G_n + 1, best_w = G_n + 1;
    int x = 0;
    while (x < G_n) {
        int h = sky[x];
        int r = x + 1;
        while (r < G_n && sky[r] == h) r++;
        if (h < G_n) {
            int w = r - x;
            if (h < best_y || (h == best_y && w < best_w)) {
                best_y = h; best_x = x; best_w = w;
            }
        }
        x = r;
    }
    if (best_x < 0) return 0;

    int rem_h = G_n - best_y;
    // Exact 128-bit side-length subset-sum check along the bottom of this well
    if (!can_partition_width(best_w, rem_h)) return 0;

    for (int i = 0; i < G_k; i++) {
        if (used[i]) continue;
        // Corner symmetry: TR (best_y == 0 && best_x + rw == G_n) or BL (best_x == 0 && best_y + rh == G_n) or BR
        int rw = rec[i].w, rh = rec[i].h;

        // Orientation 1: (rw, rh)
        if (rw <= best_w && rh <= rem_h) {
            int ok_sym = 1;
            if (best_x == 0 && best_y == 0) {
                corner_TL_id = i;
            } else {
                // Any other corner touching (G_n, 0), (0, G_n), (G_n, G_n) must have id > corner_TL_id
                if ((best_y == 0 && best_x + rw == G_n) ||
                    (best_x == 0 && best_y + rh == G_n) ||
                    (best_x + rw == G_n && best_y + rh == G_n)) {
                    if (i < corner_TL_id) ok_sym = 0;
                }
            }
            if (ok_sym) {
                used[i] = 1;
                for (int k = 0; k < rw; k++) sky[best_x + k] += rh;
                sol[placed] = (Placed){best_x, best_y, rw, rh, i};
                if (dfs_pack(placed + 1)) return 1;
                for (int k = 0; k < rw; k++) sky[best_x + k] -= rh;
                used[i] = 0;
                if (hit_cap) return 0;
            }
        }

        // Orientation 2: (rh, rw), skipped for TL (0,0) by D4 diagonal symmetry
        if (rw != rh && !(best_x == 0 && best_y == 0) && rh <= best_w && rw <= rem_h) {
            int ok_sym = 1;
            if ((best_y == 0 && best_x + rh == G_n) ||
                (best_x == 0 && best_y + rw == G_n) ||
                (best_x + rh == G_n && best_y + rw == G_n)) {
                if (i < corner_TL_id) ok_sym = 0;
            }
            if (ok_sym) {
                used[i] = 1;
                for (int k = 0; k < rh; k++) sky[best_x + k] += rw;
                sol[placed] = (Placed){best_x, best_y, rh, rw, i};
                if (dfs_pack(placed + 1)) return 1;
                for (int k = 0; k < rh; k++) sky[best_x + k] -= rw;
                used[i] = 0;
                if (hit_cap) return 0;
            }
        }
    }
    return 0;
}

static int cmp_rect_pack(const void *p, const void *q) {
    const Rect *a = (const Rect *)p, *b = (const Rect *)q;
    // Try longest side DESCENDING first! Ties: higher area / thinner first
    if (b->h != a->h) return b->h - a->h;
    if (b->a != a->a) return b->a - a->a;
    return a->w - b->w;
}

static int cmp_rect(const void *p, const void *q) {
    const Rect *a = (const Rect *)p, *b = (const Rect *)q;
    if (a->a != b->a) return a->a - b->a;
    if (a->w != b->w) return a->w - b->w;
    return a->h - b->h;
}

static Rect pool[MAXP * 4];
static int pool_len = 0, pool_min_end = 0;
static int suffix_sum[MAXP * 4 + 1];

static uint64_t g_total = 0, g_sat = 0, g_unsat = 0, g_capped = 0;
static int g_print_capped = 0;
static FILE *g_cap_file = NULL;
static FILE *g_manifest_file = NULL;
static int g_cur_amin = 0;

static void check_current_recipe(void) {
    g_total++;
    // Sort working rec copy descending by longest side (rec is overwritten ONLY locally if copied; wait enum_recipes uses rec[k] ONLY for [0..k-1] before returning!)
    Rect saved[MAXP];
    memcpy(saved, rec, sizeof(Rect) * G_k);
    qsort(rec, G_k, sizeof(Rect), cmp_rect_pack);
    memset(used, 0, sizeof(used));
    memset(sky, 0, sizeof(sky));
    dfs_nodes = 0;
    hit_cap = 0;
    corner_TL_id = -1;
    const char *status = "UNSAT";
    // Quick top-row sum check first
    if (!can_partition_width(G_n, G_n)) {
        g_unsat++;
    } else if (dfs_pack(0)) {
        g_sat++;
        status = "SAT";
        printf("SAT! n=%d k=%d nodes=%llu\n", G_n, G_k, (unsigned long long)dfs_nodes);
        for (int i = 0; i < G_k; i++)
            printf("  (%d,%d,%d,%d)", sol[i].x, sol[i].y, sol[i].w, sol[i].h);
        printf("\n");
        fflush(stdout);
    } else if (hit_cap) {
        g_capped++;
        status = "CAPPED";
        if (g_cap_file) {
            fprintf(g_cap_file, "%d", G_k);
            for (int i = 0; i < G_k; i++) fprintf(g_cap_file, " %d %d", rec[i].w, rec[i].h);
            fprintf(g_cap_file, "\n");
        }
    } else {
        g_unsat++;
    }
    if (g_manifest_file) {
        fprintf(g_manifest_file, "%d\t%d\t%s\t%llu\t", g_cur_amin, G_k, status, (unsigned long long)dfs_nodes);
        for (int i = 0; i < G_k; i++) {
            fprintf(g_manifest_file, "%s%dx%d", i ? "," : "", saved[i].w, saved[i].h);
        }
        fprintf(g_manifest_file, "\n");
    }
    memcpy(rec, saved, sizeof(Rect) * G_k);
}

static void enum_recipes(int idx, int rem_area, int k, int has_min) {
    if (rem_area == 0) {
        if (has_min && k >= 2) {
            G_k = k;
            check_current_recipe();
        }
        return;
    }
    if (idx >= pool_len) return;
    if (!has_min && idx >= pool_min_end) return;
    if (rem_area > suffix_sum[idx]) return;
    if (rem_area < pool[idx].a) return; // pool sorted ascending by area

    // Take pool[idx]
    if (pool[idx].a <= rem_area && k < MAXP) {
        rec[k] = pool[idx];
        enum_recipes(idx + 1, rem_area - pool[idx].a, k + 1, has_min || (idx < pool_min_end));
    }
    // Skip pool[idx]
    enum_recipes(idx + 1, rem_area, k, has_min);
}

int main(int argc, char **argv) {
    if (argc >= 2 && strcmp(argv[1], "--posctrl") == 0) {
        // Format: --posctrl <n> <node_cap> <k> w1 h1 w2 h2 ...
        G_n = atoi(argv[2]);
        node_cap = strtoull(argv[3], NULL, 10);
        G_k = atoi(argv[4]);
        for (int i = 0; i < G_k; i++) {
            int w = atoi(argv[5 + 2 * i]), h = atoi(argv[6 + 2 * i]);
            if (w > h) { int t = w; w = h; h = t; }
            rec[i] = (Rect){w, h, w * h};
        }
        qsort(rec, G_k, sizeof(Rect), cmp_rect);
        check_current_recipe();
        printf("POSCTRL done: sat=%llu unsat=%llu cap=%llu nodes=%llu\n",
               (unsigned long long)g_sat, (unsigned long long)g_unsat,
               (unsigned long long)g_capped, (unsigned long long)dfs_nodes);
        return g_sat > 0 ? 0 : 2;
    }

    if (argc < 4) return 1;
    G_n = atoi(argv[1]);
    G_max_def = atoi(argv[2]);
    node_cap = strtoull(argv[3], NULL, 10);
    int win_lo = argc >= 5 ? atoi(argv[4]) : 0;
    int win_hi = argc >= 6 ? atoi(argv[5]) : G_n * G_n;
    const char *cap_path = (argc >= 7 && strcmp(argv[6], "-") != 0) ? argv[6] : NULL;
    const char *manifest_path = argc >= 8 ? argv[7] : NULL;
    if (cap_path) g_cap_file = fopen(cap_path, "w");
    if (manifest_path) g_manifest_file = fopen(manifest_path, "w");

    int target = G_n * G_n;
    Rect *all = malloc(sizeof(Rect) * (size_t)target);
    int cnt = 0;
    for (int w = 1; w <= G_n; w++)
        for (int h = w; h <= G_n; h++)
            all[cnt++] = (Rect){w, h, w * h};
    qsort(all, cnt, sizeof(Rect), cmp_rect);

    clock_t t0 = clock();
    for (int i0 = 0; i0 < cnt; ) {
        int Amin = all[i0].a;
        if (Amin * 2 > target) break;
        int j0 = i0;
        while (j0 < cnt && all[j0].a == Amin) j0++;
        int k_end = j0;
        int sum_p = 0;
        for (int idx = i0; idx < cnt && all[idx].a <= Amin + G_max_def; idx++) {
            sum_p += all[idx].a;
            k_end = idx + 1;
        }
        if (sum_p >= target && Amin >= win_lo && Amin <= win_hi) {
            uint64_t b_tot = g_total, b_sat = g_sat, b_un = g_unsat, b_cap = g_capped;
            g_cur_amin = Amin;
            pool_len = k_end - i0;
            pool_min_end = j0 - i0;
            for (int m = 0; m < pool_len; m++) pool[m] = all[i0 + m];
            suffix_sum[pool_len] = 0;
            for (int m = pool_len - 1; m >= 0; m--) suffix_sum[m] = suffix_sum[m + 1] + pool[m].a;
            enum_recipes(0, target, 0, 0);
            if (g_total > b_tot) {
                printf("  WIN A=%d..%d: n=%llu sat=%llu unsat=%llu cap=%llu (%.2fs)\n",
                       Amin, Amin + G_max_def,
                       (unsigned long long)(g_total - b_tot),
                       (unsigned long long)(g_sat - b_sat),
                       (unsigned long long)(g_unsat - b_un),
                       (unsigned long long)(g_capped - b_cap),
                       (double)(clock() - t0) / CLOCKS_PER_SEC);
                fflush(stdout);
            }
        }
        i0 = j0;
    }
    if (g_cap_file) fclose(g_cap_file);
    if (g_manifest_file) fclose(g_manifest_file);
    printf("SUMMARY n=%d def<=%d win=[%d..%d] cap=%llu total=%llu sat=%llu unsat=%llu capped=%llu time=%.3fs\n",
           G_n, G_max_def, win_lo, win_hi, (unsigned long long)node_cap,
           (unsigned long long)g_total, (unsigned long long)g_sat,
           (unsigned long long)g_unsat, (unsigned long long)g_capped,
           (double)(clock() - t0) / CLOCKS_PER_SEC);
    free(all);
    return 0;
}
