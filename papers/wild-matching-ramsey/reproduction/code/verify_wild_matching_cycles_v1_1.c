/*
 * C99 verifier for the v1.1 cycle addendum on wild-matching Ramsey numbers (integer arithmetic only).
 * Source paper: Nicholas Crawford, Aleyah Dawkins, Emily Heath, Owen Henderschedt and Coy Schwieder,
 *   "Wild-matching Ramsey numbers", arXiv:2612.40025v1 (math.CO, 23 Dec 2026).
 * Same checks and same standard output as verify_wild_matching_cycles_v1_1.py.
 * Optional flag --extra-c6-11-12: branch-and-bound for C6 vs C11 (n = 12) and C6 vs C12 (n = 13).
 * Build: cc -std=c99 -O2 -Wall -Wextra -Werror verify_wild_matching_cycles_v1_1.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t fnv1a_update(uint64_t h, const char *s, size_t n) {
    for (size_t i = 0; i < n; i++) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= 0x100000001B3ULL;
    }
    return h;
}

static int popcount_u(unsigned int x) {
    int c = 0;
    while (x) { x &= x - 1u; c++; }
    return c;
}

static int ctz_u(unsigned int x) {
    int c = 0;
    while ((x & 1u) == 0u) { x >>= 1; c++; }
    return c;
}

static int verify_c4_extensions(int neg_mode, int mut_mode) {
    int q5_lhs = (32 * 6) / 2 - 5;
    int q5_rhs = (5 * 6 * 6) / 2;
    if (neg_mode == 1) q5_lhs -= 2;
    if (mut_mode == 1) q5_rhs += 2;
    if (!(q5_lhs > q5_rhs && 6 * 6 - 6 + 2 == 32)) return 0;
    int q8_lhs = (74 * 9) / 2 - 8;
    int q8_rhs = (8 * 9 * 9) / 2;
    if (!(q8_lhs > q8_rhs && 9 * 9 - 9 + 2 == 74)) return 0;
    return 1;
}

static int verify_long_cycle_ineqs(int neg_mode, int mut_mode) {
    for (int s = 5; s <= 2000; s++) {
        int a = (s - 1) / 3;
        int h = a + 1;
        int b = s - 2 * h;
        int D = s + 2 * a - 3;
        int t = 4 * s + a - 10;
        if (neg_mode == 2 && s == 6) t -= 1;
        if (mut_mode == 2 && s == 7) t -= 1;
        int n = t + a;
        if (!(1 <= b && b <= h)) return 0;
        if (2 * (n / 2) < 2 * h + 2 * (b - 1) + 2 * (D - 1) + 1) return 0;
        if (n < (s - 1) + (2 * D - 1) + b) return 0;
        int dG = D + 1 - a;
        if (dG - (s - 2) + 1 < h) return 0;
        if (t - (s - 2) + 1 < 2 * (s - h)) return 0;
        if ((n / 2) - a - (s - 2) < s - 3) return 0;
        int xm = (s - 3) - (b - 1);
        if (xm < b || 2 * xm < s - h) return 0;
        int n_sh = (4 * s + a - 11) + a;
        if (n_sh % 2 != 1) return 0;
        if ((n_sh / 2) - h - (D - 1) != b - 1) return 0;
        if (h + 2 * (b - 1) + (h - (b - 1)) != s - 1) return 0;
    }
    return 1;
}

static int has_cycle_dfs(int n, int k, const unsigned int *adj, int start, int u, unsigned int mask, int depth) {
    if (depth == k) return (adj[u] & (1u << start)) != 0u;
    unsigned int cand = adj[u] & ~mask;
    while (cand) {
        int v = ctz_u(cand);
        unsigned int lb = 1u << v;
        cand ^= lb;
        if (v > start && has_cycle_dfs(n, k, adj, start, v, mask | lb, depth + 1)) return 1;
    }
    return 0;
}

static int has_cycle_len(int n, int k, const unsigned int *adj) {
    for (int s = 0; s < n; s++) {
        if (has_cycle_dfs(n, k, adj, s, s, 1u << s, 1)) return 1;
    }
    return 0;
}

static int verify_step1_witnesses(int neg_mode, int mut_mode) {
    const int params[2][4] = {{5, 11, 2, 4}, {6, 15, 2, 5}};
    for (int idx = 0; idx < 2; idx++) {
        int s = params[idx][0], n = params[idx][1], h = params[idx][2], D = params[idx][3];
        unsigned int adj_r[20], adj_b[20];
        memset(adj_r, 0, sizeof(adj_r));
        memset(adj_b, 0, sizeof(adj_b));
        for (int u = 0; u < n; u++) {
            for (int v = u + 1; v < n; v++) {
                int in_m = (u % 2 == 0) && (v == u + 1) && (v < n - 1);
                int is_hu = (u % 2 == 0) && (u < 2 * h);
                int is_hv = (v % 2 == 0) && (v < 2 * h);
                int forb_u = (u % 2 == 0) && (u >= 2 * h) && (u < 2 * (h + D - 1));
                int forb_v = (v % 2 == 0) && (v >= 2 * h) && (v < 2 * (h + D - 1));
                int red = in_m || (is_hu && !forb_v) || (is_hv && !forb_u);
                if (neg_mode == 3 && s == 6 && u == 0 && v == 4) red = 1;
                if (mut_mode == 3 && s == 5 && u == 0 && v == 4) red = 1;
                if (red) { adj_r[u] |= (1u << v); adj_r[v] |= (1u << u); }
                if (in_m || !red) { adj_b[u] |= (1u << v); adj_b[v] |= (1u << u); }
            }
        }
        for (int i = 0; i < h; i++) {
            if (popcount_u(adj_b[2 * i]) != D) return 0;
        }
        if (has_cycle_len(n, s, adj_r)) return 0;
    }
    return 1;
}

static int verify_c6_k7_counterexample(int neg_mode, int mut_mode) {
    const int n = 7;
    const int edges[13][2] = {
        {0,1},{0,2},{0,3},{0,6},{1,2},{1,3},{1,4},{1,5},{1,6},{2,3},{2,6},{3,6},{4,5}
    };
    const int matching[3][2] = {{0,1},{2,3},{4,5}};
    int rmat[7][7], mmat[7][7];
    memset(rmat, 0, sizeof(rmat));
    memset(mmat, 0, sizeof(mmat));
    for (int i = 0; i < 13; i++) rmat[edges[i][0]][edges[i][1]] = 1;
    for (int i = 0; i < 3; i++) mmat[matching[i][0]][matching[i][1]] = 1;
    if (neg_mode == 4) rmat[0][4] = 1;
    if (mut_mode == 4) rmat[1][4] = 0;
    unsigned int adj_r[7], adj_b[7];
    memset(adj_r, 0, sizeof(adj_r));
    memset(adj_b, 0, sizeof(adj_b));
    for (int u = 0; u < n; u++) {
        for (int v = u + 1; v < n; v++) {
            if (rmat[u][v]) { adj_r[u] |= (1u << v); adj_r[v] |= (1u << u); }
            if (mmat[u][v] || !rmat[u][v]) { adj_b[u] |= (1u << v); adj_b[v] |= (1u << u); }
        }
    }
    for (int i = 0; i < 3; i++) {
        int u = matching[i][0], v = matching[i][1];
        if (!(adj_r[u] & (1u << v)) || !(adj_b[u] & (1u << v))) return 0;
    }
    if (has_cycle_len(n, 6, adj_r) || has_cycle_len(n, 6, adj_b)) return 0;
    return 1;
}

/* Shared branch-and-bound state */
static int G_N;
static unsigned int G_FULL, G_R[20], G_LOCK[20], G_B[20];
static int G_PATH[20];
static long long G_NODES;
static int G_CE;

static int bad_c5(int a, int b) {
    unsigned int ba = 1u << a, bb = 1u << b, bab = ba | bb;
    unsigned int s = G_R[a] & ~bb;
    while (s) {
        int x = ctz_u(s); s &= s - 1u;
        unsigned int t = G_R[b] & ~(ba | (1u << x));
        while (t) {
            int y = ctz_u(t); t &= t - 1u;
            if (G_R[x] & G_R[y] & ~bab) return 1;
        }
    }
    return 0;
}

static int has_red_p5(int a, int b) {
    unsigned int f0 = (1u << a) | (1u << b);
    unsigned int s1 = G_R[a] & ~f0;
    while (s1) {
        int v1 = ctz_u(s1); unsigned int l1 = 1u << v1; s1 ^= l1;
        unsigned int f1 = f0 | l1;
        unsigned int s2 = G_R[v1] & ~f1;
        while (s2) {
            int v2 = ctz_u(s2); unsigned int l2 = 1u << v2; s2 ^= l2;
            unsigned int f2 = f1 | l2;
            unsigned int s3 = G_R[v2] & ~f2;
            while (s3) {
                int v3 = ctz_u(s3); unsigned int l3 = 1u << v3; s3 ^= l3;
                if (G_R[v3] & G_R[b] & ~(f2 | l3)) return 1;
            }
        }
    }
    return 0;
}

static int find_blue_cycle_rem(int start, int a, unsigned int rem, int d) {
    G_PATH[d] = a;
    if (rem == 0u) return (G_B[a] & (1u << start)) != 0u;
    unsigned int t = G_B[a] & rem;
    while (t) {
        int j = ctz_u(t); unsigned int lb = 1u << j; t ^= lb;
        if (find_blue_cycle_rem(start, j, rem ^ lb, d + 1)) return 1;
    }
    return 0;
}

static void dfs_c5(void) {
    if (G_CE) return;
    G_NODES++;
    int ok = 0;
    for (int skip = 0; skip < G_N && !ok; skip++) {
        unsigned int s = G_FULL ^ (1u << skip);
        int j = ctz_u(s);
        ok = find_blue_cycle_rem(j, j, s ^ (1u << j), 0);
    }
    if (!ok) { G_CE = 1; return; }
    int u[20], v[20], k = 0;
    for (int i = 0; i < G_N - 1; i++) {
        int a = G_PATH[i], b = G_PATH[(i + 1) % (G_N - 1)];
        if (!((G_R[a] | G_LOCK[a]) & (1u << b)) && !bad_c5(a, b)) { u[k] = a; v[k++] = b; }
    }
    for (int i = 0; i < k && !G_CE; i++) {
        int a = u[i], b = v[i];
        unsigned int ba = 1u << a, bb = 1u << b;
        G_B[a] ^= bb; G_B[b] ^= ba; G_R[a] |= bb; G_R[b] |= ba;
        dfs_c5();
        G_R[a] ^= bb; G_R[b] ^= ba; G_B[a] |= bb; G_B[b] |= ba;
        G_LOCK[a] |= bb; G_LOCK[b] |= ba;
    }
    for (int i = 0; i < k; i++) { G_LOCK[u[i]] &= ~(1u << v[i]); G_LOCK[v[i]] &= ~(1u << u[i]); }
}

static int find_blue_c6(int start, int cur, unsigned int used, int d) {
    G_PATH[d] = cur;
    if (d == 5) return (G_B[cur] & (1u << start)) != 0u;
    unsigned int cand = G_B[cur] & ~used;
    while (cand) {
        int nxt = ctz_u(cand); unsigned int lb = 1u << nxt; cand ^= lb;
        if (find_blue_c6(start, nxt, used | lb, d + 1)) return 1;
    }
    return 0;
}

static void dfs_c6_c6(void) {
    if (G_CE) return;
    G_NODES++;
    int ok = 0;
    for (int st = 0; st < G_N && !ok; st++) {
        unsigned int mask = ((1u << st) - 1u) | (1u << st);
        ok = find_blue_c6(st, st, mask, 0);
    }
    if (!ok) { G_CE = 1; return; }
    int u[12], v[12], k = 0;
    for (int i = 0; i < 6; i++) {
        int a = G_PATH[i], b = G_PATH[(i + 1) % 6];
        if (!((G_R[a] | G_LOCK[a]) & (1u << b)) && !has_red_p5(a, b)) { u[k] = a; v[k++] = b; }
    }
    for (int i = 0; i < k && !G_CE; i++) {
        int a = u[i], b = v[i];
        unsigned int ba = 1u << a, bb = 1u << b;
        G_B[a] ^= bb; G_B[b] ^= ba; G_R[a] |= bb; G_R[b] |= ba;
        dfs_c6_c6();
        G_R[a] ^= bb; G_R[b] ^= ba; G_B[a] |= bb; G_B[b] |= ba;
        G_LOCK[a] |= bb; G_LOCK[b] |= ba;
    }
    for (int i = 0; i < k; i++) { G_LOCK[u[i]] &= ~(1u << v[i]); G_LOCK[v[i]] &= ~(1u << u[i]); }
}

static void dfs_c6_ct(void) {
    if (G_CE) return;
    G_NODES++;
    int order[20], degs[20];
    for (int i = 0; i < G_N; i++) { order[i] = i; degs[i] = popcount_u(G_B[i]); }
    for (int i = 0; i < G_N; i++)
        for (int j = i + 1; j < G_N; j++)
            if (degs[order[j]] < degs[order[i]]) { int tmp = order[i]; order[i] = order[j]; order[j] = tmp; }
    int ok = 0;
    for (int idx = 0; idx < G_N && !ok; idx++) {
        int skip = order[idx];
        unsigned int s = G_FULL ^ (1u << skip);
        int bad = 0;
        unsigned int tmp = s;
        while (tmp) {
            int v = ctz_u(tmp); tmp &= tmp - 1u;
            if (popcount_u(G_B[v] & s) < 2) { bad = 1; break; }
        }
        if (bad) continue;
        int j = ctz_u(s);
        ok = find_blue_cycle_rem(j, j, s ^ (1u << j), 0);
    }
    if (!ok) { G_CE = 1; return; }
    int u[20], v[20], k = 0;
    for (int i = 0; i < G_N - 1; i++) {
        int a = G_PATH[i], b = G_PATH[(i + 1) % (G_N - 1)];
        if (!((G_R[a] | G_LOCK[a]) & (1u << b)) && !has_red_p5(a, b)) { u[k] = a; v[k++] = b; }
    }
    for (int i = 0; i < k && !G_CE; i++) {
        int a = u[i], b = v[i];
        unsigned int ba = 1u << a, bb = 1u << b;
        G_B[a] ^= bb; G_B[b] ^= ba; G_R[a] |= bb; G_R[b] |= ba;
        dfs_c6_ct();
        G_R[a] ^= bb; G_R[b] ^= ba; G_B[a] |= bb; G_B[b] |= ba;
        G_LOCK[a] |= bb; G_LOCK[b] |= ba;
    }
    for (int i = 0; i < k; i++) { G_LOCK[u[i]] &= ~(1u << v[i]); G_LOCK[v[i]] &= ~(1u << u[i]); }
}

static void init_graph(int n) {
    G_N = n; G_FULL = (1u << n) - 1u; G_NODES = 0; G_CE = 0;
    for (int i = 0; i < n; i++) { G_R[i] = 0u; G_LOCK[i] = 0u; G_B[i] = G_FULL ^ (1u << i); }
    for (int i = 1; i < n; i += 2) { G_R[i - 1] |= (1u << i); G_R[i] |= (1u << (i - 1)); }
}

int main(int argc, char **argv) {
    int neg_mode = 0, mut_mode = 0, extra_c6 = 0;
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--negative") == 0 && i + 1 < argc) neg_mode = atoi(argv[++i]);
        else if (strcmp(argv[i], "--mutate") == 0 && i + 1 < argc) mut_mode = atoi(argv[++i]);
        else if (strcmp(argv[i], "--extra-c6-11-12") == 0) extra_c6 = 1;
    }

    if (!verify_c4_extensions(neg_mode, mut_mode)) { printf("FAIL_C4_Q5_Q8\n"); return 1; }
    if (!verify_long_cycle_ineqs(neg_mode, mut_mode)) { printf("FAIL_LONG_CYCLE_INEQS\n"); return 1; }
    if (!verify_step1_witnesses(neg_mode, mut_mode)) { printf("FAIL_STEP1_WITNESSES\n"); return 1; }
    if (!verify_c6_k7_counterexample(neg_mode, mut_mode)) { printf("FAIL_C6_K7_CE\n"); return 1; }

    long long c5_nodes[6];
    for (int idx = 0; idx < 6; idx++) {
        init_graph(5 + idx + 1);
        dfs_c5();
        if (G_CE) { printf("FAIL_C5_T%d\n", 5 + idx); return 1; }
        c5_nodes[idx] = G_NODES;
    }

    init_graph(8);
    dfs_c6_c6();
    if (G_CE) { printf("FAIL_C6_C6_N8\n"); return 1; }
    long long nd_c66 = G_NODES;

    long long c6_nodes[4];
    for (int idx = 0; idx < 4; idx++) {
        init_graph(7 + idx + 1);
        dfs_c6_ct();
        if (G_CE) { printf("FAIL_C6_T%d\n", 7 + idx); return 1; }
        c6_nodes[idx] = G_NODES;
    }

    if (extra_c6) {
        for (int t = 11; t <= 12; t++) {
            init_graph(t + 1);
            dfs_c6_ct();
            if (G_CE) { printf("FAIL_C6_EXTRA_T%d\n", t); return 1; }
            printf("EXTRA_C6_T%d_UNSAT_NODES=%lld\n", t, G_NODES);
        }
        return 0;
    }

    char buf[1024];
    int len = snprintf(buf, sizeof(buf),
        "PKG=wild-matching cycles addendum v1.1\n"
        "TARGET=arXiv:2612.40025v1 (Crawford-Dawkins-Heath-Henderschedt-Schwieder)\n"
        "T2_C4_EXACT_Q5=32 Q8=74 PASS\n"
        "T3_LONG_CYCLES_INEQS_S5_2000=PASS\n"
        "T3_C5_UNSAT_T5_10=%lld,%lld,%lld,%lld,%lld,%lld\n"
        "T4_STEP1_SHARPNESS_S5_2000_AND_R5_R6=PASS\n"
        "T5A_C6_C6_K7_CE=PASS N8_UNSAT_NODES=%lld EXACT=8\n"
        "T5B_C6_UNSAT_T7_10=%lld,%lld,%lld,%lld\n"
        "STATUS=PASS_ALL\n",
        c5_nodes[0], c5_nodes[1], c5_nodes[2], c5_nodes[3], c5_nodes[4], c5_nodes[5],
        nd_c66,
        c6_nodes[0], c6_nodes[1], c6_nodes[2], c6_nodes[3]);

    uint64_t h = fnv1a_update(0xCBF29CE484222325ULL, buf, (size_t)len);
    fputs(buf, stdout);
    printf("FNV1A_64=%016llx\n", (unsigned long long)h);
    return 0;
}
