#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct { int w, h, a; } Rect;

static int cmp_rect(const void *p, const void *q) {
    const Rect *a = (const Rect *)p, *b = (const Rect *)q;
    if (a->a != b->a) return a->a - b->a;
    if (a->w != b->w) return a->w - b->w;
    return a->h - b->h;
}

static void print_u128(__uint128_t x) {
    if (x == 0) { putchar('0'); return; }
    char buf[64]; int idx = 0;
    while (x > 0) { buf[idx++] = '0' + (int)(x % 10); x /= 10; }
    while (idx--) putchar(buf[idx]);
}

int main(int argc, char **argv) {
    int n = argc > 1 ? atoi(argv[1]) : 67;
    int max_def = argc > 2 ? atoi(argv[2]) : 15;
    int target = n * n;

    Rect *all = malloc(sizeof(Rect) * (size_t)(n * n));
    int cnt = 0;
    for (int w = 1; w <= n; w++)
        for (int h = w; h <= n; h++)
            all[cnt++] = (Rect){w, h, w * h};
    qsort(all, cnt, sizeof(Rect), cmp_rect);

    __uint128_t total_recipes = 0;
    int active_windows = 0;
    int min_A_feasible = 0, max_A_feasible = 0;

    // Group by area A_min
    for (int i0 = 0; i0 < cnt; ) {
        int Amin = all[i0].a;
        if (Amin * 2 > target) break; // need at least 2 rects
        int j0 = i0;
        while (j0 < cnt && all[j0].a == Amin) j0++;
        // Pool: [i0 .. k_end) with a <= Amin + max_def
        int k_end = j0;
        int sum_pool = 0;
        for (int idx = i0; idx < cnt && all[idx].a <= Amin + max_def; idx++) {
            sum_pool += all[idx].a;
            k_end = idx + 1;
        }
        if (sum_pool >= target) {
            // Exact subset sum DP: dp[s] = ways using ONLY rects with a in [Amin, Amin+max_def]
            // Minus ways using ONLY rects with a in [Amin+1, Amin+max_def]
            static __uint128_t dp_with[10005], dp_without[10005];
            memset(dp_with, 0, sizeof(__uint128_t) * (target + 1));
            memset(dp_without, 0, sizeof(__uint128_t) * (target + 1));
            dp_with[0] = 1;
            dp_without[0] = 1;
            int cur_max = 0;
            for (int idx = i0; idx < k_end; idx++) {
                int a = all[idx].a;
                int top = cur_max + a;
                if (top > target) top = target;
                for (int s = top; s >= a; s--) dp_with[s] += dp_with[s - a];
                if (idx >= j0) {
                    for (int s = top; s >= a; s--) dp_without[s] += dp_without[s - a];
                }
                cur_max = top;
            }
            __uint128_t ways = dp_with[target] - dp_without[target];
            if (ways > 0) {
                if (!min_A_feasible) min_A_feasible = Amin;
                max_A_feasible = Amin;
                active_windows++;
                total_recipes += ways;
                if (ways >= 1000000ULL || Amin <= 240 || ways <= 20) {
                    printf("  A_min=%4d..%4d (|P|=%2d): ways=", Amin, Amin + max_def, k_end - i0);
                    print_u128(ways);
                    putchar('\n');
                }
            }
        }
        i0 = j0;
    }
    printf("SUMMARY n=%d max_def=%d active_windows=%d A_band=[%d..%d] total_recipes=",
           n, max_def, active_windows, min_A_feasible, max_A_feasible);
    print_u128(total_recipes);
    putchar('\n');
    free(all);
    return 0;
}
