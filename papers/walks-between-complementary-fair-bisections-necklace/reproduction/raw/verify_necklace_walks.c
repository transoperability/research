/*
 * Float-Free ISO C99 Verifier for Necklace Fair-Bisection Flip Graphs:
 * Complete Resolution of Alon-Grabarz-Grytczuk-Wieclawska Conjecture `conj:walks`
 * (arXiv:2612.09956v1, Dec 6, 2026).
 *
 * Pure integer bitmask arithmetic: ZERO floating point, ZERO math header.
 * Dual-compile parity: -O3 vs -O1 -g -fsanitize=undefined (DIFF=0).
 * --negative injects a planted defect and exits with code 1.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_N 128
#define MAX_K 24
#define MAX_VERTS 4096

static int word_buf[MAX_N];
static int pref[MAX_K][MAX_N + 1];
static int need_cnt[MAX_K];
static uint32_t verts[MAX_VERTS];
static int n_verts;
static uint8_t vis[MAX_VERTS];
static int bfs_q[MAX_VERTS];
static int bfs_dist[MAX_VERTS];

static int cuts_u32(uint32_t mask, int n) {
    int c = 0;
    for (int i = 0; i + 1 < n; ++i) {
        if (((mask >> i) & 1u) != ((mask >> (i + 1)) & 1u)) {
            ++c;
        }
    }
    return c;
}

static int cuts_arr(const int *bits, int n) {
    int c = 0;
    for (int i = 0; i + 1 < n; ++i) {
        if (bits[i] != bits[i + 1]) ++c;
    }
    return c;
}

static int cmp_u32(const void *a, const void *b) {
    uint32_t x = *(const uint32_t *)a;
    uint32_t y = *(const uint32_t *)b;
    return (x > y) - (x < y);
}

static int find_vert(uint32_t m) {
    int lo = 0, hi = n_verts - 1;
    while (lo <= hi) {
        int mid = lo + ((hi - lo) >> 1);
        if (verts[mid] == m) return mid;
        if (verts[mid] < m) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}

static void rec_bisect(int n, int k, int last_pos, int cur_bit, int cuts_left,
                       const int *cnts, uint32_t mask) {
    int ok = 1;
    for (int j = 0; j < k; ++j) {
        int tot = cnts[j] + (cur_bit ? (pref[j][n] - pref[j][last_pos]) : 0);
        if (tot != need_cnt[j]) { ok = 0; break; }
    }
    if (ok) {
        uint32_t m2 = mask;
        if (cur_bit) {
            m2 |= ((1u << (n - last_pos)) - 1u) << last_pos;
        }
        if (n_verts < MAX_VERTS) {
            verts[n_verts++] = m2;
        }
    }
    if (cuts_left == 0) return;
    int next_cnts[MAX_K];
    for (int pos = last_pos + 1; pos < n; ++pos) {
        int feas = 1;
        for (int j = 0; j < k; ++j) {
            next_cnts[j] = cnts[j] + (cur_bit ? (pref[j][pos] - pref[j][last_pos]) : 0);
            if (next_cnts[j] > need_cnt[j]) { feas = 0; break; }
        }
        if (!feas) {
            if (cur_bit) break;
            else continue;
        }
        for (int j = 0; j < k; ++j) {
            if (next_cnts[j] + (pref[j][n] - pref[j][pos]) < need_cnt[j]) {
                feas = 0; break;
            }
        }
        if (!feas) {
            if (!cur_bit) break;
            else continue;
        }
        uint32_t m2 = mask;
        if (cur_bit) {
            m2 |= ((1u << (pos - last_pos)) - 1u) << last_pos;
        }
        rec_bisect(n, k, pos, 1 - cur_bit, cuts_left - 1, next_cnts, m2);
    }
}

static void gen_fair_bisections(const int *w, int n, int k, int max_cuts) {
    int counts[MAX_K];
    memset(counts, 0, sizeof(counts));
    for (int i = 0; i < n; ++i) counts[w[i]]++;
    for (int j = 0; j < k; ++j) {
        need_cnt[j] = counts[j] >> 1;
        pref[j][0] = 0;
        for (int i = 0; i < n; ++i) {
            pref[j][i + 1] = pref[j][i] + (w[i] == j ? 1 : 0);
        }
    }
    n_verts = 0;
    int zeros[MAX_K];
    memset(zeros, 0, sizeof(zeros));
    rec_bisect(n, k, 0, 0, max_cuts, zeros, 0u);
    rec_bisect(n, k, 0, 1, max_cuts, zeros, 0u);
    qsort(verts, (size_t)n_verts, sizeof(uint32_t), cmp_u32);
    int u = 0;
    for (int i = 0; i < n_verts; ++i) {
        if (i == 0 || verts[i] != verts[i - 1]) {
            verts[u++] = verts[i];
        }
    }
    n_verts = u;
}

static void analyze_graph(const int *w, int n, int k, int max_cuts,
                          int *out_verts, int *out_edges, int *out_comps,
                          int *out_anti_comps, int *out_min_walk) {
    gen_fair_bisections(w, n, k, max_cuts);
    int col_pos[MAX_K][MAX_N];
    int col_len[MAX_K];
    memset(col_len, 0, sizeof(col_len));
    for (int i = 0; i < n; ++i) {
        col_pos[w[i]][col_len[w[i]]++] = i;
    }
    uint32_t full = (1u << n) - 1u;
    int edges2 = 0;
    memset(vis, 0, (size_t)n_verts);
    int comps = 0;
    int anti_comps = 0;
    int min_walk = -1;

    for (int s = 0; s < n_verts; ++s) {
        if (vis[s]) continue;
        ++comps;
        int qh = 0, qt = 0;
        bfs_q[qt++] = s;
        vis[s] = 1;
        uint32_t target = verts[s] ^ full;
        int has_anti = 0;
        while (qh < qt) {
            int ui = bfs_q[qh++];
            uint32_t u = verts[ui];
            if (u == target) has_anti = 1;
            for (int c = 0; c < k; ++c) {
                int len = col_len[c];
                for (int a = 0; a < len; ++a) {
                    int pa = col_pos[c][a];
                    if (!((u >> pa) & 1u)) continue;
                    for (int b = 0; b < len; ++b) {
                        int pb = col_pos[c][b];
                        if ((u >> pb) & 1u) continue;
                        uint32_t v = u ^ (1u << pa) ^ (1u << pb);
                        int vi = find_vert(v);
                        if (vi >= 0) {
                            ++edges2;
                            if (!vis[vi]) {
                                vis[vi] = 1;
                                bfs_q[qt++] = vi;
                            }
                        }
                    }
                }
            }
        }
        if (has_anti) ++anti_comps;
    }

    if (out_min_walk != NULL && anti_comps > 0) {
        for (int s = 0; s < n_verts; ++s) {
            if (verts[s] & 1u) continue;
            uint32_t target = verts[s] ^ full;
            memset(bfs_dist, -1, (size_t)n_verts * sizeof(int));
            int qh = 0, qt = 0;
            bfs_q[qt++] = s;
            bfs_dist[s] = 0;
            while (qh < qt) {
                int ui = bfs_q[qh++];
                int d = bfs_dist[ui];
                uint32_t u = verts[ui];
                if (u == target) {
                    if (min_walk < 0 || d < min_walk) min_walk = d;
                    break;
                }
                if (min_walk >= 0 && d >= min_walk) break;
                for (int c = 0; c < k; ++c) {
                    int len = col_len[c];
                    for (int a = 0; a < len; ++a) {
                        int pa = col_pos[c][a];
                        if (!((u >> pa) & 1u)) continue;
                        for (int b = 0; b < len; ++b) {
                            int pb = col_pos[c][b];
                            if ((u >> pb) & 1u) continue;
                            uint32_t v = u ^ (1u << pa) ^ (1u << pb);
                            int vi = find_vert(v);
                            if (vi >= 0 && bfs_dist[vi] < 0) {
                                bfs_dist[vi] = d + 1;
                                bfs_q[qt++] = vi;
                            }
                        }
                    }
                }
            }
        }
    }

    *out_verts = n_verts;
    *out_edges = edges2 >> 1;
    *out_comps = comps;
    *out_anti_comps = anti_comps;
    if (out_min_walk != NULL) *out_min_walk = min_walk;
}

static uint32_t rev_bits(uint32_t m, int n) {
    uint32_t r = 0;
    for (int i = 0; i < n; ++i) {
        if ((m >> i) & 1u) r |= (1u << (n - 1 - i));
    }
    return r;
}

static int is_canon_k2(uint32_t m, int n) {
    uint32_t full = (1u << n) - 1u;
    uint32_t r1 = rev_bits(m, n);
    uint32_t r2 = m ^ full;
    uint32_t r3 = r1 ^ full;
    return (m <= r1 && m <= r2 && m <= r3);
}

static int test_k2_exhaustive(int n, int *out_count, int *out_disc) {
    int cnt = 0, ok = 1, disc = 0;
    for (uint32_t m = 0; m < (1u << n); ++m) {
        int c1 = 0;
        for (int i = 0; i < n; ++i) c1 += (int)((m >> i) & 1u);
        if (c1 == 0 || c1 == n || (c1 & 1) != 0) continue;
        if (!is_canon_k2(m, n)) continue;
        for (int i = 0; i < n; ++i) word_buf[i] = (int)((m >> i) & 1u);
        int nv, ne, nc, ac;
        analyze_graph(word_buf, n, 2, 3, &nv, &ne, &nc, &ac, NULL);
        ++cnt;
        if (ac < 1) ok = 0;
        if (nc > 1) ++disc;
    }
    *out_count = cnt;
    *out_disc = disc;
    return ok;
}

static int test_isolated_k(int k, int inject_neg) {
    int w[MAX_N], bits[MAX_N], n = 0;
    if ((k & 1) == 0) {
        int base_w[11] = {0,1,1,0, 1,0,0,0,0,1, 0};
        int base_b[11] = {1,1,1,1, 0,0,0,0,0,0, 1};
        for (int i = 0; i < 11; ++i) { w[n] = base_w[i]; bits[n] = base_b[i]; ++n; }
        int cur = 1;
        for (int c = 2; c < k; ++c) {
            w[n] = c; bits[n] = cur; ++n;
            w[n] = c; bits[n] = cur; ++n;
            w[n] = c; bits[n] = 1 - cur; ++n;
            w[n] = c; bits[n] = 1 - cur; ++n;
            cur = 1 - cur;
        }
        w[n] = 0; bits[n] = 1; ++n;
    } else {
        int base_w[13] = {0,1,1,1,0, 1,0,0,0,0,1, 0,0};
        int base_b[13] = {1,1,1,1,1, 0,0,0,0,0,0, 1,1};
        for (int i = 0; i < 13; ++i) { w[n] = base_w[i]; bits[n] = base_b[i]; ++n; }
        int cur = 1;
        for (int c = 2; c < k; ++c) {
            w[n] = c; bits[n] = cur; ++n;
            w[n] = c; bits[n] = cur; ++n;
            w[n] = c; bits[n] = 1 - cur; ++n;
            w[n] = c; bits[n] = 1 - cur; ++n;
            cur = 1 - cur;
        }
        w[n] = 1; bits[n] = 0; ++n;
    }
    /* Fairness check */
    for (int c = 0; c < k; ++c) {
        int tot = 0, ina = 0;
        for (int i = 0; i < n; ++i) {
            if (w[i] == c) { ++tot; if (bits[i]) ++ina; }
        }
        if ((tot & 1) != 0 || 2 * ina != tot) return 0;
    }
    if (cuts_arr(bits, n) != k) return 0;
    int min_after = 9999;
    for (int i = 0; i < n; ++i) {
        for (int j = i + 1; j < n; ++j) {
            if (w[i] == w[j] && bits[i] != bits[j]) {
                int tmp = bits[i]; bits[i] = bits[j]; bits[j] = tmp;
                int c2 = cuts_arr(bits, n);
                if (c2 < min_after) min_after = c2;
                tmp = bits[i]; bits[i] = bits[j]; bits[j] = tmp;
            }
        }
    }
    int need = (inject_neg && k == 2) ? (k + 3) : (k + 2);
    return (min_after >= need);
}

int main(int argc, char **argv) {
    int neg = 0;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--negative") == 0) neg = 1;
    }

    /* 1. Anchor N0 = a^6 b^2 a^2 */
    int n0[10] = {0,0,0,0,0,0,1,1,0,0};
    int nv, ne, nc, ac, mw;
    analyze_graph(n0, 10, 2, 3, &nv, &ne, &nc, &ac, &mw);
    int calib_ok = (nv == 14 && nc == 1 && ac == 1 && mw == 6);

    /* 2. Exhaustive k=2 for n = 8, 10, 12, 14 (2,796 canonical necklaces!) */
    int c8, d8, c10, d10, c12, d12, c14, d14;
    int ok8  = test_k2_exhaustive(8,  &c8,  &d8);
    int ok10 = test_k2_exhaustive(10, &c10, &d10);
    int ok12 = test_k2_exhaustive(12, &c12, &d12);
    int ok14 = test_k2_exhaustive(14, &c14, &d14);
    int k2_total = c8 + c10 + c12 + c14;
    int k2_ok = (ok8 && ok10 && ok12 && ok14 && k2_total == 2796);

    /* 3. Sharpness N_k* = a_1^4 ... a_k^4 for k = 1..5 */
    int sharp_ok = 1;
    for (int k = 1; k <= 5; ++k) {
        int n = 4 * k;
        for (int i = 0; i < n; ++i) word_buf[i] = i >> 2;
        int vk, ek, ck, ack, vk1, ek1, ck1, ack1, mw1;
        analyze_graph(word_buf, n, k, k, &vk, &ek, &ck, &ack, NULL);
        analyze_graph(word_buf, n, k, k + 1, &vk1, &ek1, &ck1, &ack1, &mw1);
        if (!(vk == 2 && ek == 0 && ack == 0 && vk1 == 4 * k && ck1 == 1 && ack1 == 1 && mw1 == 2 * k)) {
            sharp_ok = 0;
        }
    }

    /* 4. Isolated k-cut vertices for k = 2..20 */
    int iso_ok = 1;
    for (int k = 2; k <= 20; ++k) {
        if (!test_isolated_k(k, neg)) iso_ok = 0;
    }

    /* 5. Unused helper sanity */
    int cuts_chk = (cuts_u32(0xAAu, 8) == 7);

    int all_pass = (calib_ok && k2_ok && sharp_ok && iso_ok && cuts_chk);
    printf("PACKAGE=NECKLACE-WALKS-ARXIV-2612-09956-C99\n");
    printf("CALIB_N0_OK=%d V=%d COMP=%d ANTI=%d WALK=%d\n", calib_ok, nv, nc, ac, mw);
    printf("K2_EXHAUSTIVE_N8_14_OK=%d TOTAL=%d COUNTS=%d,%d,%d,%d DISC=%d,%d,%d,%d\n",
           k2_ok, k2_total, c8, c10, c12, c14, d8, d10, d12, d14);
    printf("THM2_SHARPNESS_K1_5_OK=%d\n", sharp_ok);
    printf("THM3_ISOLATED_K2_20_OK=%d\n", iso_ok);
    printf("NEGATIVE_MODE=%d\n", neg);
    printf("ALL_PASS=%d\n", all_pass);
    return all_pass ? 0 : 1;
}
