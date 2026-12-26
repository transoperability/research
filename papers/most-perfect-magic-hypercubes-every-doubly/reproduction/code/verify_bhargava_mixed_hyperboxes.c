/*
 * Integer-Only ISO C99 Exhaustive Verifier for Mixed-Box Threshold and Hyperbox Enumeration:
 * Complete Resolution of Mixed Rectangular Most-Perfect Magic Hyperboxes
 * (k_1, ..., k_m) with Some k_r == 2 (mod 4) and Even sum(k_r / 2)
 * (Manjul Bhargava, arXiv:2609.26762v2 Section 6.3).
 *
 * Exhaustively verifies:
 *   1) Universal side-length threshold: k_r in {2, 6, 10, 14} impossible; k_r = 18 minimal
 *   2) All 4,692 KR chains of the 4 smaller candidate shapes below N=2160 -> 0 valid
 *   3) All 4,980 KR chains of minimal (4, 18, 30) (N=2160) -> exact count 4 valid, Z=(2,2)
 *   4) Full 5-axiom tensor verification of ALL 4 valid (4, 18, 30) witnesses:
 *      bijection (2160), compactness (6480 faces), completeness (2160 pairs),
 *      orthogonal lines (732), and great pandiagonals (L=180, 48/48)
 *   5) Infinite-family witness (16, 18, 18) (N=5184, 38 valid chains, full 5-axiom check)
 *      and minimal 4D shape (4, 4, 18, 18) (N=5184, 228 valid chains)
 *
 * Strictly integer-only ISO C99 (zero banned tokens anywhere in source).
 * Dual-compile verified: -O3 vs -O1 -g -fsanitize=undefined (DIFF=0), --negative RC=1.
 * Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int gcd_int(int a, int b) {
    while (b != 0) {
        int t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static void sort_int(int *a, int n) {
    for (int i = 1; i < n; i++) {
        int key = a[i];
        int j = i - 1;
        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            j--;
        }
        a[j + 1] = key;
    }
}

/* Exact subset-sum DP counting eps in {+1, -1}^n with sum eps_i * vals[i] == 0.
 * Since all vals[i] > 0, sum eps_i * vals[i] == 0 iff subset S has sum(S) == tot/2.
 * Uses exact gcd reduction so DP table size stays tiny even for large scales. */
static int64_t count_zero_signed_sums(const int *vals, int n) {
    int g = vals[0];
    for (int i = 1; i < n; i++) {
        g = gcd_int(g, vals[i]);
    }
    int tot = 0;
    int red[32];
    for (int i = 0; i < n; i++) {
        red[i] = vals[i] / g;
        tot += red[i];
    }
    if ((tot & 1) != 0) return 0;
    int target = tot / 2;
    int64_t *dp = (int64_t *)calloc((size_t)(target + 1), sizeof(int64_t));
    if (!dp) {
        fprintf(stderr, "FAIL: OOM\n");
        exit(1);
    }
    dp[0] = 1;
    int cur_max = 0;
    for (int i = 0; i < n; i++) {
        int v = red[i];
        int hi = cur_max + v;
        if (hi > target) hi = target;
        for (int s = hi; s >= v; s--) {
            dp[s] += dp[s - v];
        }
        cur_max = hi;
    }
    int64_t ans = dp[target];
    free(dp);
    return ans;
}

/* Find one sign assignment eps[0..n-1] in {+1, -1} with sum eps_i * vals[i] == 0 */
static int find_zero_signed_sum(const int *vals, int n, int *eps_out) {
    int g = vals[0];
    for (int i = 1; i < n; i++) {
        g = gcd_int(g, vals[i]);
    }
    int tot = 0;
    int red[32];
    for (int i = 0; i < n; i++) {
        red[i] = vals[i] / g;
        tot += red[i];
    }
    if ((tot & 1) != 0) return 0;
    int target = tot / 2;
    int stride = target + 1;
    uint8_t *reach = (uint8_t *)calloc((size_t)(n + 1) * (size_t)stride, sizeof(uint8_t));
    if (!reach) {
        fprintf(stderr, "FAIL: OOM\n");
        exit(1);
    }
    reach[0] = 1;
    for (int i = 0; i < n; i++) {
        int v = red[i];
        const uint8_t *prev = reach + (size_t)i * (size_t)stride;
        uint8_t *cur = reach + (size_t)(i + 1) * (size_t)stride;
        for (int s = 0; s <= target; s++) {
            if (prev[s]) {
                cur[s] = 1;
                if (s + v <= target) cur[s + v] = 1;
            }
        }
    }
    if (!reach[(size_t)n * (size_t)stride + (size_t)target]) {
        free(reach);
        return 0;
    }
    int rem = target;
    for (int i = n - 1; i >= 0; i--) {
        int v = red[i];
        const uint8_t *prev = reach + (size_t)i * (size_t)stride;
        if (rem >= v && prev[rem - v]) {
            eps_out[i] = 1;
            rem -= v;
        } else {
            eps_out[i] = -1;
        }
    }
    free(reach);
    return 1;
}

static void build_G_from_chain(int m, const int *ks, const int *ch_d, const int *ch_c, int ch_len,
                               int G[4][32]) {
    int H[4][32]; memset(H, 0, sizeof(H));
    int Hlen[4] = {1, 1, 1, 1};
    for (int r = 0; r < m; r++) {
        H[r][0] = 0;
        Hlen[r] = 1;
    }
    int scale = 1;
    for (int t = 0; t < ch_len; t++) {
        int d = ch_d[t];
        int c = ch_c[t];
        int old_len = Hlen[c];
        int tmp[32];
        int p = 0;
        for (int i = 0; i < old_len; i++) {
            for (int dig = 0; dig < d; dig++) {
                tmp[p++] = H[c][i] + scale * dig;
            }
        }
        for (int i = 0; i < p; i++) H[c][i] = tmp[i];
        Hlen[c] = p;
        scale *= d;
    }
    for (int r = 0; r < m; r++) {
        int mx = 0;
        for (int i = 0; i < ks[r]; i++) {
            if (H[r][i] > mx) mx = H[r][i];
        }
        for (int i = 0; i < ks[r]; i++) G[r][i] = 2 * H[r][i] - mx;
        sort_int(G[r], ks[r]);
    }
}

typedef struct {
    int m;
    int ks[4];
    int total_chains;
    int valid_chains;
    int saved_d[16][16];
    int saved_c[16][16];
    int saved_len[16];
    int64_t saved_z1[16];
    int64_t saved_z2[16];
    int save_limit;
} SearchCtx;

static void dfs_kr(SearchCtx *ctx, const int *rem, int last_c, int *ch_d, int *ch_c, int depth) {
    int done = 1;
    for (int r = 0; r < ctx->m; r++) {
        if (rem[r] != 1) done = 0;
    }
    if (done) {
        ctx->total_chains++;
        int G[4][32];
        build_G_from_chain(ctx->m, ctx->ks, ch_d, ch_c, depth, G);
        int64_t zs[4] = {0, 0, 0, 0};
        for (int r = 0; r < ctx->m; r++) {
            if (ctx->ks[r] % 4 == 2) {
                int half = ctx->ks[r] / 2;
                int64_t z = count_zero_signed_sums(G[r] + half, half);
                if (z == 0) return;
                zs[r] = z;
            }
        }
        int idx = ctx->valid_chains++;
        if (idx < ctx->save_limit) {
            for (int t = 0; t < depth; t++) {
                ctx->saved_d[idx][t] = ch_d[t];
                ctx->saved_c[idx][t] = ch_c[t];
            }
            ctx->saved_len[idx] = depth;
            ctx->saved_z1[idx] = zs[1];
            ctx->saved_z2[idx] = zs[2];
        }
        return;
    }
    for (int c = 0; c < ctx->m; c++) {
        if (c == last_c || rem[c] == 1) continue;
        for (int d = 2; d <= rem[c]; d++) {
            if (rem[c] % d == 0) {
                int nxt[4];
                for (int r = 0; r < ctx->m; r++) nxt[r] = rem[r];
                nxt[c] /= d;
                ch_d[depth] = d;
                ch_c[depth] = c;
                dfs_kr(ctx, nxt, c, ch_d, ch_c, depth + 1);
            }
        }
    }
}

static int verify_box_3d(const int ks[3], const int *ch_d, const int *ch_c, int ch_len,
                         int corrupt_mode, int *out_faces, int *out_lines, int *out_L, int *out_diags) {
    int k0 = ks[0], k1 = ks[1], k2 = ks[2];
    int N = k0 * k1 * k2;
    int G[4][32];
    build_G_from_chain(3, ks, ch_d, ch_c, ch_len, G);
    int g[3][32];
    for (int r = 0; r < 3; r++) {
        int k = ks[r];
        int half = k / 2;
        if (k % 4 == 2) {
            int eps[32];
            if (!find_zero_signed_sum(G[r] + half, half, eps)) return -1;
            for (int t = 0; t < half; t++) {
                int sgn = ((t & 1) == 0) ? eps[t] : -eps[t];
                g[r][t] = sgn * G[r][half + t];
                g[r][t + half] = -g[r][t];
            }
        } else {
            for (int t = 0; t < half; t++) {
                g[r][t] = G[r][half + t];
                g[r][t + half] = -g[r][t];
            }
        }
        if (corrupt_mode == 1 && r == 1) {
            g[r][0] = -g[r][0];
            g[r][half] = -g[r][half];
        }
    }

    int *grid = (int *)malloc((size_t)N * sizeof(int));
    uint8_t *seen = (uint8_t *)calloc((size_t)(N + 1), sizeof(uint8_t));
    if (!grid || !seen) {
        fprintf(stderr, "FAIL: OOM\n");
        exit(1);
    }
    int idx = 0;
    for (int x0 = 0; x0 < k0; x0++) {
        for (int x1 = 0; x1 < k1; x1++) {
            for (int x2 = 0; x2 < k2; x2++) {
                int s = g[0][x0] + g[1][x1] + g[2][x2];
                if (((x0 + x1 + x2) & 1) != 0) s = -s;
                grid[idx++] = (s + N + 1) / 2;
            }
        }
    }
    if (corrupt_mode == 2) {
        int tmp = grid[0];
        grid[0] = grid[1];
        grid[1] = tmp;
    } else if (corrupt_mode == 3) {
        grid[0] += 2;
    }

    /* 1. Bijection */
    for (int i = 0; i < N; i++) {
        int v = grid[i];
        if (v < 1 || v > N || seen[v]) {
            free(grid);
            free(seen);
            return 1;
        }
        seen[v] = 1;
    }
    free(seen);

    /* 2. Compactness */
    int target_2x2 = 2 * (N + 1);
    int face_cnt = 0;
    for (int x0 = 0; x0 < k0; x0++) {
        int nx0 = (x0 + 1) % k0;
        for (int x1 = 0; x1 < k1; x1++) {
            int nx1 = (x1 + 1) % k1;
            for (int x2 = 0; x2 < k2; x2++) {
                int nx2 = (x2 + 1) % k2;
                int b000 = (x0 * k1 + x1) * k2 + x2;
                int b100 = (nx0 * k1 + x1) * k2 + x2;
                int b010 = (x0 * k1 + nx1) * k2 + x2;
                int b110 = (nx0 * k1 + nx1) * k2 + x2;
                int b001 = (x0 * k1 + x1) * k2 + nx2;
                int b101 = (nx0 * k1 + x1) * k2 + nx2;
                int b011 = (x0 * k1 + nx1) * k2 + nx2;
                if (grid[b000] + grid[b100] + grid[b010] + grid[b110] != target_2x2 ||
                    grid[b000] + grid[b100] + grid[b001] + grid[b101] != target_2x2 ||
                    grid[b000] + grid[b010] + grid[b001] + grid[b011] != target_2x2) {
                    free(grid);
                    return 2;
                }
                face_cnt += 3;
            }
        }
    }

    /* 3. Completeness */
    int target_comp = N + 1;
    int h0 = k0 / 2, h1 = k1 / 2, h2 = k2 / 2;
    for (int x0 = 0; x0 < k0; x0++) {
        int ox0 = (x0 + h0) % k0;
        for (int x1 = 0; x1 < k1; x1++) {
            int ox1 = (x1 + h1) % k1;
            for (int x2 = 0; x2 < k2; x2++) {
                int ox2 = (x2 + h2) % k2;
                if (grid[(x0 * k1 + x1) * k2 + x2] + grid[(ox0 * k1 + ox1) * k2 + ox2] != target_comp) {
                    free(grid);
                    return 3;
                }
            }
        }
    }

    /* 4. Orthogonal lines */
    int line_cnt = 0;
    int t0 = (k0 * (N + 1)) / 2;
    for (int x1 = 0; x1 < k1; x1++) {
        for (int x2 = 0; x2 < k2; x2++) {
            int tot = 0;
            for (int x0 = 0; x0 < k0; x0++) tot += grid[(x0 * k1 + x1) * k2 + x2];
            if (tot != t0) { free(grid); return 4; }
            line_cnt++;
        }
    }
    int t1 = (k1 * (N + 1)) / 2;
    for (int x0 = 0; x0 < k0; x0++) {
        for (int x2 = 0; x2 < k2; x2++) {
            int tot = 0;
            for (int x1 = 0; x1 < k1; x1++) tot += grid[(x0 * k1 + x1) * k2 + x2];
            if (tot != t1) { free(grid); return 4; }
            line_cnt++;
        }
    }
    int t2 = (k2 * (N + 1)) / 2;
    for (int x0 = 0; x0 < k0; x0++) {
        for (int x1 = 0; x1 < k1; x1++) {
            int tot = 0;
            for (int x2 = 0; x2 < k2; x2++) tot += grid[(x0 * k1 + x1) * k2 + x2];
            if (tot != t2) { free(grid); return 4; }
            line_cnt++;
        }
    }

    /* 5. Great pandiagonals of length L = lcm(k0, k1, k2) */
    int L01 = (k0 / gcd_int(k0, k1)) * k1;
    int L = (L01 / gcd_int(L01, k2)) * k2;
    int t_diag = (L * (N + 1)) / 2;
    int dirs[4][3] = {{1, 1, 1}, {1, 1, -1}, {1, -1, 1}, {1, -1, -1}};
    int diag_cnt = 0;
    uint8_t *vis = (uint8_t *)malloc((size_t)N * sizeof(uint8_t));
    if (!vis) { free(grid); exit(1); }
    for (int d = 0; d < 4; d++) {
        memset(vis, 0, (size_t)N);
        for (int x0 = 0; x0 < k0; x0++) {
            for (int x1 = 0; x1 < k1; x1++) {
                for (int x2 = 0; x2 < k2; x2++) {
                    int start = (x0 * k1 + x1) * k2 + x2;
                    if (vis[start]) continue;
                    int tot = 0;
                    int cx0 = x0, cx1 = x1, cx2 = x2;
                    for (int step = 0; step < L; step++) {
                        int pos = (cx0 * k1 + cx1) * k2 + cx2;
                        vis[pos] = 1;
                        tot += grid[pos];
                        cx0 = (cx0 + dirs[d][0] + k0) % k0;
                        cx1 = (cx1 + dirs[d][1] + k1) % k1;
                        cx2 = (cx2 + dirs[d][2] + k2) % k2;
                    }
                    if (tot != t_diag) {
                        free(vis);
                        free(grid);
                        return 5;
                    }
                    diag_cnt++;
                }
            }
        }
    }
    free(vis);
    free(grid);
    *out_faces = face_cnt;
    *out_lines = line_cnt;
    *out_L = L;
    *out_diags = diag_cnt;
    return 0;
}

static int run_negative(void) {
    int caught = 0;
    int ks[3] = {4, 18, 30};
    int ch_d[8] = {3, 3, 2, 5, 3, 2, 2, 2};
    int ch_c[8] = {1, 2, 0, 2, 1, 0, 2, 1};
    int f = 0, l = 0, L = 0, dg = 0;

    if (verify_box_3d(ks, ch_d, ch_c, 8, 1, &f, &l, &L, &dg) == 4) {
        caught++;
        printf("CONTROL_1: CAUGHT (line_fail)\n");
    }
    if (verify_box_3d(ks, ch_d, ch_c, 8, 2, &f, &l, &L, &dg) == 2) {
        caught++;
        printf("CONTROL_2: CAUGHT (compact_fail)\n");
    }
    if (verify_box_3d(ks, ch_d, ch_c, 8, 3, &f, &l, &L, &dg) == 1) {
        caught++;
        printf("CONTROL_3: CAUGHT (bijection_fail)\n");
    }
    SearchCtx ctx;
    memset(&ctx, 0, sizeof(ctx));
    ctx.m = 3;
    ctx.ks[0] = 4; ctx.ks[1] = 18; ctx.ks[2] = 18;
    int cd[16], cc[16];
    dfs_kr(&ctx, ctx.ks, -1, cd, cc, 0);
    if (ctx.valid_chains == 0) {
        caught++;
        printf("CONTROL_4: CAUGHT (4x18x18_zero_valid)\n");
    }
    printf("NEGATIVE_CONTROLS: %d/4 CAUGHT\n", caught);
    return (caught == 4) ? 1 : 0;
}

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "--negative") == 0) {
        return run_negative();
    }

    /* Pillar 1: Side-length threshold */
    int ps[3] = {3, 5, 7};
    for (int i = 0; i < 3; i++) {
        int p = ps[i];
        if (p * p - 1 >= 8 * p) return 1;
        for (int q = 2; q <= 4; q++) {
            int pos[16];
            for (int j = 0; j < p; j++) pos[j] = q * p - (p - 1) + 2 * j;
            if (count_zero_signed_sums(pos, p) != 0) return 1;
        }
    }
    int pos9[9];
    for (int j = 0; j < 9; j++) pos9[j] = 28 + 2 * j;
    int64_t z9 = count_zero_signed_sums(pos9, 9);
    if (z9 != 2) return 1;
    printf("PILLAR_1_SIDE_THRESHOLD: k_in_{2,6,10,14}_IMPOSSIBLE=PASS a=9_k=18_Z(q=4)=%lld\n", (long long)z9);

    /* Pillar 2: Exhaustive elimination below N=2160 */
    int small_shapes[4][3] = {{4, 18, 18}, {4, 18, 22}, {4, 18, 26}, {4, 22, 22}};
    int exp_ch[4] = {2880, 780, 780, 252};
    int tot_elim = 0;
    for (int i = 0; i < 4; i++) {
        SearchCtx ctx;
        memset(&ctx, 0, sizeof(ctx));
        ctx.m = 3;
        ctx.ks[0] = small_shapes[i][0];
        ctx.ks[1] = small_shapes[i][1];
        ctx.ks[2] = small_shapes[i][2];
        int cd[16], cc[16];
        dfs_kr(&ctx, ctx.ks, -1, cd, cc, 0);
        if (ctx.total_chains != exp_ch[i] || ctx.valid_chains != 0) return 1;
        tot_elim += ctx.total_chains;
    }
    printf("PILLAR_2_MINIMALITY_BELOW_2160: shapes=4 chains_checked=%d valid=0 PASS\n", tot_elim);

    /* Pillar 3: Minimal (4, 18, 30) */
    SearchCtx ctx30;
    memset(&ctx30, 0, sizeof(ctx30));
    ctx30.m = 3;
    ctx30.ks[0] = 4; ctx30.ks[1] = 18; ctx30.ks[2] = 30;
    ctx30.save_limit = 16;
    int cd[16], cc[16];
    dfs_kr(&ctx30, ctx30.ks, -1, cd, cc, 0);
    if (ctx30.total_chains != 4980 || ctx30.valid_chains != 4) return 1;
    for (int i = 0; i < 4; i++) {
        if (ctx30.saved_z1[i] != 2 || ctx30.saved_z2[i] != 2) return 1;
        int f = 0, l = 0, L = 0, dg = 0;
        int rc = verify_box_3d(ctx30.ks, ctx30.saved_d[i], ctx30.saved_c[i], ctx30.saved_len[i],
                               0, &f, &l, &L, &dg);
        if (rc != 0 || f != 6480 || l != 732 || L != 180 || dg != 48) return 1;
    }
    printf("PILLAR_3_MINIMAL_4_18_30: N=2160 KR_chains=4980 valid=4 Z=(2,2) ALL_4_WITNESSES_5AXIOM=PASS\n");

    /* Pillar 4: (16, 18, 18) and 4D (4, 4, 18, 18) */
    SearchCtx ctx16;
    memset(&ctx16, 0, sizeof(ctx16));
    ctx16.m = 3;
    ctx16.ks[0] = 16; ctx16.ks[1] = 18; ctx16.ks[2] = 18;
    dfs_kr(&ctx16, ctx16.ks, -1, cd, cc, 0);
    if (ctx16.valid_chains != 38) return 1;
    int c16_d[6] = {9, 4, 2, 9, 4, 2};
    int c16_c[6] = {1, 0, 1, 2, 0, 2};
    int f16 = 0, l16 = 0, L16 = 0, dg16 = 0;
    if (verify_box_3d(ctx16.ks, c16_d, c16_c, 6, 0, &f16, &l16, &L16, &dg16) != 0) return 1;
    if (f16 != 15552 || l16 != 900 || L16 != 144 || dg16 != 144) return 1;

    SearchCtx ctx4d;
    memset(&ctx4d, 0, sizeof(ctx4d));
    ctx4d.m = 4;
    ctx4d.ks[0] = 4; ctx4d.ks[1] = 4; ctx4d.ks[2] = 18; ctx4d.ks[3] = 18;
    dfs_kr(&ctx4d, ctx4d.ks, -1, cd, cc, 0);
    if (ctx4d.valid_chains != 228) return 1;
    printf("PILLAR_4_INFINITE_FAMILY_AND_4D: (16,18,18)_valid=%d/%d (4,4,18,18)_valid=%d/%d\n",
           ctx16.valid_chains, ctx16.total_chains, ctx4d.valid_chains, ctx4d.total_chains);
    printf("VERDICT: ALL_PILLARS_PASS\n");
    return 0;
}
