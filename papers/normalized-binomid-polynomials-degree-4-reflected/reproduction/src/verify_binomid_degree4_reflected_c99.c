/*
 * Verifier: normalized binomid polynomials of degree 4, and reflected ones in degrees 2..7.
 * Method: S. Voloshyn, arXiv:2612.32680v1, Sections 1.1 and 1.2. ISO C99, integers only.
 * Prints the same bytes as verify_binomid_degree4_reflected.py.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct {
    int a;
    int b;
} Factor;

typedef struct {
    Factor f1;
    Factor f2;
} Pair;

typedef struct {
    int ci;
    int ei;
    int ej;
    int es;
    int carry;
} State;

typedef struct {
    int to;
    int w;
} Edge;

static int64_t iabs64(int64_t x) { return x < 0 ? -x : x; }

static int64_t igcd64(int64_t a, int64_t b) {
    a = iabs64(a);
    b = iabs64(b);
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

static int64_t ilcm64(int64_t a, int64_t b) {
    return (a / igcd64(a, b)) * b;
}

static int64_t ifact64(int n) {
    int64_t r = 1;
    for (int k = 2; k <= n; ++k) r *= k;
    return r;
}

static int modinv_int(int a, int m) {
    a %= m;
    if (a < 0) a += m;
    int t = 0, nt = 1, r = m, nr = a;
    while (nr != 0) {
        int q = r / nr;
        int tt = t - q * nt;
        t = nt; nt = tt;
        int rr = r - q * nr;
        r = nr; nr = rr;
    }
    if (r != 1) { fprintf(stderr, "modinv failed\n"); exit(1); }
    return t < 0 ? t + m : t;
}

static int cmp_factor(const void *p1, const void *p2) {
    const Factor *x = (const Factor *)p1;
    const Factor *y = (const Factor *)p2;
    if (x->a != y->a) return x->a < y->a ? -1 : 1;
    if (x->b != y->b) return x->b < y->b ? -1 : 1;
    return 0;
}

static int cmp_int64(const void *p1, const void *p2) {
    int64_t x = *(const int64_t *)p1;
    int64_t y = *(const int64_t *)p2;
    return (x < y) ? -1 : (x > y ? 1 : 0);
}

static int get_factors(int p, int reflected, Factor *out, int max_out) {
    int64_t pf = ifact64(p);
    int64_t divs[128];
    int nd = 0;
    for (int64_t d = 1; d <= pf; ++d) {
        if (pf % d == 0) divs[nd++] = d;
    }
    int amax = reflected ? (p - 2 < 2 ? 2 : p - 2) : p;
    int n = 0;
    for (int a = 1; a <= amax; ++a) {
        for (int di = 0; di < nd; ++di) {
            for (int si = 0; si < 2; ++si) {
                int64_t val = (si == 0) ? divs[di] : -divs[di];
                int64_t b = val - a;
                if (igcd64(a, b) != 1) continue;
                if (a == 1 && b < 0) continue;
                if (!reflected && a == p && b > 0) continue;
                Factor cand = { a, (int)b };
                int dup = 0;
                for (int k = 0; k < n; ++k) {
                    if (out[k].a == cand.a && out[k].b == cand.b) { dup = 1; break; }
                }
                if (!dup) {
                    if (n >= max_out) { fprintf(stderr, "factor buf overflow\n"); exit(1); }
                    out[n++] = cand;
                }
            }
        }
    }
    qsort(out, (size_t)n, sizeof(Factor), cmp_factor);
    return n;
}

static int primes_up_to(int n, int *out, int max_out) {
    int cnt = 0;
    for (int x = 2; x <= n; ++x) {
        int is_p = 1;
        for (int i = 0; i < cnt; ++i) {
            if (out[i] * out[i] > x) break;
            if (x % out[i] == 0) { is_p = 0; break; }
        }
        if (is_p) {
            if (cnt >= max_out) { fprintf(stderr, "prime buf overflow\n"); exit(1); }
            out[cnt++] = x;
        }
    }
    return cnt;
}

static int64_t factor_prod_val(const Factor *facs, int nf, int64_t k) {
    int64_t p = 1;
    for (int i = 0; i < nf; ++i) p *= ((int64_t)facs[i].a * k + (int64_t)facs[i].b);
    return p;
}

static int is_always_positive(const Factor *facs, int nf, int64_t den) {
    if (den <= 0) return 0;
    int64_t max_k = 10;
    for (int i = 0; i < nf; ++i) {
        if (facs[i].b < 0) {
            int64_t cand = ((-facs[i].b) / facs[i].a) + 4;
            if (cand > max_k) max_k = cand;
        }
    }
    for (int64_t k = 1; k <= max_k; ++k) {
        if (factor_prod_val(facs, nf, k) / den <= 0) return 0;
    }
    return 1;
}

static int check_large_primes(const Factor *facs, int nf, int tamper_skip_u,
                              int64_t *out_A, int64_t *out_B, int64_t *out_delta) {
    int64_t A = 1;
    for (int i = 0; i < nf; ++i) A = ilcm64(A, facs[i].a);
    int64_t C = 0, amax = 1;
    for (int i = 0; i < nf; ++i) {
        if (facs[i].a > amax) amax = facs[i].a;
        int64_t val = iabs64(facs[i].b) * (A / facs[i].a);
        if (val > C) C = val;
    }
    int64_t B = 1;
    if (amax > B) B = amax;
    if (3 * C > B) B = 3 * C;
    *out_A = A;
    *out_B = B;
    *out_delta = 0;

    for (int64_t u = 1; u <= A; ++u) {
        if (igcd64(u, A) != 1) continue;
        if (tamper_skip_u && u > 1) continue;
        int64_t M = u + A * (B / A + 3);
        int64_t rs[16];
        for (int i = 0; i < nf; ++i) {
            int64_t found_r = -1;
            int64_t a = facs[i].a, b = facs[i].b;
            for (int64_t k = 1; k <= a + 1; ++k) {
                if ((k * M - b) % a == 0) {
                    int64_t r = (k * M - b) / a;
                    if (r >= 1 && r <= M) { found_r = r; break; }
                }
            }
            if (found_r < 1) { fprintf(stderr, "root not found\n"); exit(1); }
            rs[i] = found_r;
        }
        int64_t pts[16];
        for (int i = 0; i < nf; ++i) pts[i] = rs[i];
        qsort(pts, (size_t)nf, sizeof(int64_t), cmp_int64);
        int npts = 0;
        for (int i = 0; i < nf; ++i) {
            if (npts == 0 || pts[i] != pts[npts - 1]) pts[npts++] = pts[i];
        }
        for (int pi = 0; pi < npts; ++pi) {
            int64_t iv = pts[pi];
            int64_t hi = 0;
            for (int t = 0; t < nf; ++t) hi += (iv + M - rs[t]) / M;
            for (int pj = pi; pj < npts; ++pj) {
                int64_t jv = pts[pj];
                int64_t hj = 0, hij = 0;
                for (int t = 0; t < nf; ++t) {
                    hj += (jv + M - rs[t]) / M;
                    hij += (iv + jv + M - rs[t]) / M;
                }
                if (hij - hi - hj < 0) {
                    *out_delta = hij - hi - hj;
                    return 0;
                }
            }
        }
    }
    return 1;
}

/* Automaton graph buffers (sized generously for small primes up to B <= 75) */
#define MAX_CSTATES 512
#define MAX_NODES   8192
#define MAX_EDGES   262144
#define HASH_SIZE   16384

static int c_vals[MAX_CSTATES][8];
static int d_vals[MAX_CSTATES][8];
static int c_next_arr[MAX_CSTATES];

static State g_nodes[MAX_NODES];
static int g_head_edge[MAX_NODES];
static int g_edge_to[MAX_EDGES];
static int g_edge_w[MAX_EDGES];
static int g_edge_next[MAX_EDGES];
static int g_dist[MAX_NODES];
static int g_ht_key[HASH_SIZE];

static uint32_t hash_state(State s) {
    uint32_t h = (uint32_t)s.ci * 2654435761u;
    h ^= (uint32_t)s.ei * 40503u;
    h ^= (uint32_t)s.ej * 12289u;
    h ^= (uint32_t)s.es * 7919u;
    h ^= (uint32_t)s.carry * 97u;
    return h & (HASH_SIZE - 1);
}

static int find_or_insert_node(State s, int *n_nodes) {
    uint32_t idx = hash_state(s);
    while (g_ht_key[idx] != -1) {
        int id = g_ht_key[idx];
        State cur = g_nodes[id];
        if (cur.ci == s.ci && cur.ei == s.ei && cur.ej == s.ej &&
            cur.es == s.es && cur.carry == s.carry) {
            return id;
        }
        idx = (idx + 1) & (HASH_SIZE - 1);
    }
    int id = *n_nodes;
    if (id >= MAX_NODES) { fprintf(stderr, "MAX_NODES overflow\n"); exit(1); }
    g_nodes[id] = s;
    g_head_edge[id] = -1;
    g_ht_key[idx] = id;
    (*n_nodes)++;
    return id;
}

static int verify_prime_automaton(const Factor *facs, int nf, int ell,
                                  int tamper_potential_shift,
                                  int *out_nodes, int *out_min_term, int64_t *out_edges) {
    Factor active[16];
    int m = 0;
    for (int i = 0; i < nf; ++i) {
        if (facs[i].a % ell != 0) active[m++] = facs[i];
    }
    if (m == 0) {
        *out_nodes = 0;
        *out_min_term = 0;
        *out_edges = 0;
        return 1;
    }
    qsort(active, (size_t)m, sizeof(Factor), cmp_factor);
    Factor u_facs[8];
    int u_wts[8];
    int um = 0;
    for (int i = 0; i < m; ++i) {
        if (um > 0 && u_facs[um - 1].a == active[i].a && u_facs[um - 1].b == active[i].b) {
            u_wts[um - 1]++;
        } else {
            u_facs[um] = active[i];
            u_wts[um] = 1;
            um++;
        }
    }

    int inv_a[8];
    for (int r = 0; r < um; ++r) {
        inv_a[r] = modinv_int(u_facs[r].a, ell);
        c_vals[0][r] = u_facs[r].a + u_facs[r].b;
    }
    int nc_states = 1;
    for (;;) {
        int cur = nc_states - 1;
        int nxt[8];
        for (int r = 0; r < um; ++r) {
            int a = u_facs[r].a;
            int cv = c_vals[cur][r];
            int d = (int)((-(int64_t)cv * inv_a[r]) % ell);
            if (d < 0) d += ell;
            d_vals[cur][r] = d;
            int num = cv + a * d;
            if (num % ell != 0) { fprintf(stderr, "c_next div err\n"); exit(1); }
            nxt[r] = num / ell;
        }
        int found = -1;
        for (int k = 0; k < nc_states; ++k) {
            int eq = 1;
            for (int r = 0; r < um; ++r) {
                if (c_vals[k][r] != nxt[r]) { eq = 0; break; }
            }
            if (eq) { found = k; break; }
        }
        if (found != -1) {
            c_next_arr[cur] = found;
            break;
        }
        if (nc_states >= MAX_CSTATES) { fprintf(stderr, "MAX_CSTATES overflow\n"); exit(1); }
        c_next_arr[cur] = nc_states;
        for (int r = 0; r < um; ++r) c_vals[nc_states][r] = nxt[r];
        nc_states++;
    }

    for (int i = 0; i < HASH_SIZE; ++i) g_ht_key[i] = -1;
    int n_nodes = 0;
    int n_edges = 0;
    State start = { 0, 0, 0, 0, 0 };
    find_or_insert_node(start, &n_nodes);

    for (int u = 0; u < n_nodes; ++u) {
        State st = g_nodes[u];
        int nci = c_next_arr[st.ci];
        for (int di = 0; di < ell; ++di) {
            for (int dj = 0; dj < ell; ++dj) {
                int s = di + dj + st.carry;
                int ds_dig = s % ell;
                int nc = s / ell;
                int nei = 0, nej = 0, nes = 0;
                int wt = m * nc;
                for (int r = 0; r < um; ++r) {
                    int d = d_vals[st.ci][r];
                    int bit = 1 << r;
                    int bi = (di > d) ? 1 : (di < d ? 0 : ((st.ei >> r) & 1));
                    int bj = (dj > d) ? 1 : (dj < d ? 0 : ((st.ej >> r) & 1));
                    int bs = (ds_dig > d) ? 1 : (ds_dig < d ? 0 : ((st.es >> r) & 1));
                    if (bi) nei |= bit;
                    if (bj) nej |= bit;
                    if (bs) nes |= bit;
                    wt += u_wts[r] * (bs - bi - bj);
                }
                State nst = { nci, nei, nej, nes, nc };
                int v = find_or_insert_node(nst, &n_nodes);
                /* Deduplicate (u -> v) keeping minimum weight */
                int found_e = -1;
                for (int e = g_head_edge[u]; e != -1; e = g_edge_next[e]) {
                    if (g_edge_to[e] == v) { found_e = e; break; }
                }
                if (found_e != -1) {
                    if (wt < g_edge_w[found_e]) g_edge_w[found_e] = wt;
                } else {
                    if (n_edges >= MAX_EDGES) { fprintf(stderr, "MAX_EDGES overflow\n"); exit(1); }
                    g_edge_to[n_edges] = v;
                    g_edge_w[n_edges] = wt;
                    g_edge_next[n_edges] = g_head_edge[u];
                    g_head_edge[u] = n_edges++;
                }
            }
        }
    }

    const int INF = 1000000000;
    for (int u = 0; u < n_nodes; ++u) g_dist[u] = INF;
    g_dist[0] = 0;

    int neg_cycle = 0;
    for (int it = 0; it < n_nodes; ++it) {
        int changed = 0;
        for (int u = 0; u < n_nodes; ++u) {
            int du = g_dist[u];
            if (du == INF) continue;
            for (int e = g_head_edge[u]; e != -1; e = g_edge_next[e]) {
                int v = g_edge_to[e];
                int w = g_edge_w[e];
                if (du + w < g_dist[v]) {
                    g_dist[v] = du + w;
                    changed = 1;
                }
            }
        }
        if (!changed) break;
        if (it == n_nodes - 1) neg_cycle = 1;
    }
    if (neg_cycle) {
        for (int u = 0; u < n_nodes; ++u) {
            int du = g_dist[u];
            if (du == INF) continue;
            for (int e = g_head_edge[u]; e != -1; e = g_edge_next[e]) {
                if (du + g_edge_w[e] < g_dist[g_edge_to[e]]) {
                    *out_nodes = n_nodes;
                    *out_min_term = -999999;
                    *out_edges = 0;
                    return 0;
                }
            }
        }
    }

    int min_term = INF;
    for (int u = 0; u < n_nodes; ++u) {
        State st = g_nodes[u];
        if (st.ei == 0 && st.ej == 0 && st.es == 0 && st.carry == 0) {
            if (g_dist[u] < min_term) min_term = g_dist[u];
        }
    }

    int64_t edge_checks = 0;
    if (min_term >= 0) {
        if (tamper_potential_shift != 0) g_dist[0] += tamper_potential_shift;
        if (g_dist[0] != 0) { fprintf(stderr, "potential start check failed\n"); exit(1); }
        for (int u = 0; u < n_nodes; ++u) {
            int du = g_dist[u];
            for (int e = g_head_edge[u]; e != -1; e = g_edge_next[e]) {
                if (du + g_edge_w[e] < g_dist[g_edge_to[e]]) {
                    fprintf(stderr, "potential edge check failed\n");
                    exit(1);
                }
                edge_checks++;
            }
        }
        for (int u = 0; u < n_nodes; ++u) {
            State st = g_nodes[u];
            if (st.ei == 0 && st.ej == 0 && st.es == 0 && st.carry == 0) {
                if (g_dist[u] < 0) { fprintf(stderr, "potential term check failed\n"); exit(1); }
            }
        }
    }
    *out_nodes = n_nodes;
    *out_min_term = min_term;
    *out_edges = edge_checks;
    return min_term >= 0 ? 1 : 0;
}

static int v_prime(int64_t n, int ell) {
    n = iabs64(n);
    if (n == 0) { fprintf(stderr, "v_prime(0)\n"); exit(1); }
    int c = 0;
    while (n % ell == 0) { n /= ell; c++; }
    return c;
}

static int check_dt_valuation(const Factor *facs, int nf, int64_t den, int iv, int jv, int ell) {
    int v_den = v_prime(den, ell);
    int s_ij = 0, s_i = 0, s_j = 0;
    for (int k = 1; k <= iv + jv; ++k) {
        int s = -v_den;
        for (int r = 0; r < nf; ++r) s += v_prime((int64_t)facs[r].a * k + facs[r].b, ell);
        s_ij += s;
        if (k <= iv) s_i += s;
        if (k <= jv) s_j += s;
    }
    return s_ij - s_i - s_j;
}

/* Output accumulator + FNV1A-64 */
static char g_outbuf[262144];
static size_t g_outlen = 0;

static void out_append(const char *s) {
    size_t l = strlen(s);
    if (g_outlen + l >= sizeof(g_outbuf)) { fprintf(stderr, "outbuf overflow\n"); exit(1); }
    memcpy(g_outbuf + g_outlen, s, l);
    g_outlen += l;
    g_outbuf[g_outlen] = '\0';
}

static uint64_t fnv1a_64_buf(const char *s, size_t n) {
    uint64_t h = 14695981039346656037ULL;
    const uint64_t prime = 1099511628211ULL;
    for (size_t i = 0; i < n; ++i) {
        h ^= (uint64_t)(unsigned char)s[i];
        h *= prime;
    }
    return h;
}

static void fmt_facs(const Factor *facs, int nf, char *buf) {
    char *p = buf;
    for (int i = 0; i < nf; ++i) {
        if (i > 0) *p++ = ',';
        p += sprintf(p, "%d:%d", facs[i].a, facs[i].b);
    }
    *p = '\0';
}

static int eq_facs4(const Factor *a, const Factor *b) {
    for (int i = 0; i < 4; ++i) {
        if (a[i].a != b[i].a || a[i].b != b[i].b) return 0;
    }
    return 1;
}

int main(int argc, char **argv) {
    int neg_mode = 0;
    if (argc == 3 && strcmp(argv[1], "--negative") == 0) {
        neg_mode = atoi(argv[2]);
        if (neg_mode < 1 || neg_mode > 4) return 2;
    } else if (argc != 1) {
        return 2;
    }

    char line[1024];
    char fbuf[256];
    int primes[512];

    out_append("BINOMID_DEGREE4_REFLECTED_VERIFIER_V1\n");

    /* 1. Reproduce Degree 2 (4) and Degree 3 (9) */
    Factor facs2[64];
    int n2 = get_factors(2, 0, facs2, 64);
    Factor d2_ok[16][2];
    int nd2_ok = 0;
    for (int i = 0; i < n2; ++i) {
        Factor cur[2] = { {1, 0}, facs2[i] };
        qsort(cur, 2, sizeof(Factor), cmp_factor);
        int64_t den = factor_prod_val(cur, 2, 1);
        if (2 % iabs64(den) != 0) continue;
        int64_t A, B, del;
        if (!check_large_primes(cur, 2, 0, &A, &B, &del)) continue;
        int np = primes_up_to((int)B, primes, 512);
        int ok = 1;
        for (int pi = 0; pi < np; ++pi) {
            int ns, mt; int64_t ec;
            if (!verify_prime_automaton(cur, 2, primes[pi], 0, &ns, &mt, &ec)) { ok = 0; break; }
        }
        if (ok) { d2_ok[nd2_ok][0] = cur[0]; d2_ok[nd2_ok][1] = cur[1]; nd2_ok++; }
    }
    if (nd2_ok != 4) return 1;

    Factor facs3[64];
    int n3 = get_factors(3, 0, facs3, 64);
    Factor d3_ok[32][3];
    int nd3_ok = 0;
    for (int i = 0; i < n3; ++i) {
        for (int j = i; j < n3; ++j) {
            Factor cur[3] = { {1, 0}, facs3[i], facs3[j] };
            qsort(cur, 3, sizeof(Factor), cmp_factor);
            int64_t den = factor_prod_val(cur, 3, 1);
            if (6 % iabs64(den) != 0) continue;
            int64_t A, B, del;
            if (!check_large_primes(cur, 3, 0, &A, &B, &del)) continue;
            int np = primes_up_to((int)B, primes, 512);
            int ok = 1;
            for (int pi = 0; pi < np; ++pi) {
                int ns, mt; int64_t ec;
                if (!verify_prime_automaton(cur, 3, primes[pi], 0, &ns, &mt, &ec)) { ok = 0; break; }
            }
            if (ok) {
                for (int r = 0; r < 3; ++r) d3_ok[nd3_ok][r] = cur[r];
                nd3_ok++;
            }
        }
    }
    if (nd3_ok != 9) return 1;
    out_append("REPRO_D2_COUNT=4 REPRO_D3_COUNT=9\n");

    /* Build decomposable degree-4 set */
    Factor decomp4[64][4];
    int ndecomp4 = 0;
    for (int i = 0; i < nd3_ok; ++i) {
        Factor cur[4] = { {1, 0}, d3_ok[i][0], d3_ok[i][1], d3_ok[i][2] };
        qsort(cur, 4, sizeof(Factor), cmp_factor);
        int dup = 0;
        for (int k = 0; k < ndecomp4; ++k) if (eq_facs4(decomp4[k], cur)) { dup = 1; break; }
        if (!dup) { memcpy(decomp4[ndecomp4], cur, sizeof(cur)); ndecomp4++; }
    }
    for (int i = 0; i < nd2_ok; ++i) {
        for (int j = i; j < nd2_ok; ++j) {
            Factor cur[4] = { d2_ok[i][0], d2_ok[i][1], d2_ok[j][0], d2_ok[j][1] };
            qsort(cur, 4, sizeof(Factor), cmp_factor);
            int dup = 0;
            for (int k = 0; k < ndecomp4; ++k) if (eq_facs4(decomp4[k], cur)) { dup = 1; break; }
            if (!dup) { memcpy(decomp4[ndecomp4], cur, sizeof(cur)); ndecomp4++; }
        }
    }

    /* 2. Exhaustive Degree 4 General Classification */
    Factor facs4[64];
    int n4 = get_factors(4, 0, facs4, 64);
    int d4_total = 0, d4_fail_lp = 0, d4_fail_sp = 0;
    int d4_max_states = 0;
    int64_t d4_total_edges = 0;

    typedef struct {
        Factor facs[4];
        int64_t den;
        int pos;
        int is_dec;
        int64_t A, B;
        int max_st;
        int64_t vals[6];
    } D4Rec;
    D4Rec d4_cert[64];
    int nd4_cert = 0;

    Factor target_t2[4] = { {1,0}, {1,0}, {1,1}, {1,1} };

    for (int i = 0; i < n4; ++i) {
        for (int j = i; j < n4; ++j) {
            for (int k = j; k < n4; ++k) {
                Factor cur[4] = { {1, 0}, facs4[i], facs4[j], facs4[k] };
                qsort(cur, 4, sizeof(Factor), cmp_factor);
                int64_t den = factor_prod_val(cur, 4, 1);
                if (24 % iabs64(den) != 0) continue;
                d4_total++;
                int64_t A, B, del;
                if (!check_large_primes(cur, 4, (neg_mode == 1), &A, &B, &del)) {
                    d4_fail_lp++;
                    continue;
                }
                int np = primes_up_to((int)B, primes, 512);
                int ok_sp = 1, pst = 0;
                for (int pi = 0; pi < np; ++pi) {
                    int ns, mt; int64_t ec;
                    int tshift = (neg_mode == 2 && primes[pi] == 2 && eq_facs4(cur, target_t2)) ? 1 : 0;
                    int ok_a = verify_prime_automaton(cur, 4, primes[pi], tshift, &ns, &mt, &ec);
                    if (ns > pst) pst = ns;
                    if (ns > d4_max_states) d4_max_states = ns;
                    d4_total_edges += ec;
                    if (!ok_a) { ok_sp = 0; break; }
                }
                if (!ok_sp) {
                    d4_fail_sp++;
                } else {
                    D4Rec rec;
                    memcpy(rec.facs, cur, sizeof(cur));
                    rec.den = den;
                    rec.pos = is_always_positive(cur, 4, den);
                    rec.is_dec = 0;
                    for (int m = 0; m < ndecomp4; ++m) if (eq_facs4(decomp4[m], cur)) { rec.is_dec = 1; break; }
                    rec.A = A; rec.B = B; rec.max_st = pst;
                    for (int t = 1; t <= 6; ++t) {
                        int64_t num = factor_prod_val(cur, 4, t);
                        if (num % den != 0) return 1;
                        rec.vals[t - 1] = num / den;
                    }
                    d4_cert[nd4_cert++] = rec;
                }
            }
        }
    }

    int pos_cnt = 0, dec_cnt = 0, dzero_ind_cnt = 0;
    for (int i = 0; i < nd4_cert; ++i) {
        if (d4_cert[i].pos) pos_cnt++;
        if (d4_cert[i].is_dec) dec_cnt++;
        if (!d4_cert[i].is_dec &&
            d4_cert[i].facs[0].a == 1 && d4_cert[i].facs[0].b == 0 &&
            d4_cert[i].facs[1].a == 1 && d4_cert[i].facs[1].b == 0) {
            dzero_ind_cnt++;
        }
    }
    int sgn_cnt = nd4_cert - pos_cnt;
    int ind_cnt = nd4_cert - dec_cnt;
    if (d4_total != 1134 || d4_fail_lp != 1043 || d4_fail_sp != 67 ||
        nd4_cert != 24 || pos_cnt != 16 || sgn_cnt != 8 ||
        dec_cnt != 15 || ind_cnt != 9 || dzero_ind_cnt != 4) {
        return 1;
    }

    sprintf(line,
            "D4_SUMMARY total=%d fail_lp=%d fail_sp=%d certified=%d pos=%d sgn=%d decomp=%d indec=%d dzero_indec=%d max_states=%d pot_edges=%lld\n",
            d4_total, d4_fail_lp, d4_fail_sp, nd4_cert, pos_cnt, sgn_cnt,
            dec_cnt, ind_cnt, dzero_ind_cnt, d4_max_states, (long long)d4_total_edges);
    out_append(line);

    for (int i = 0; i < nd4_cert; ++i) {
        fmt_facs(d4_cert[i].facs, 4, fbuf);
        sprintf(line,
                "D4_%02d facs=%s den=%lld sign=%s kind=%s A=%lld B=%lld max_st=%d T1_6=%lld,%lld,%lld,%lld,%lld,%lld\n",
                i + 1, fbuf, (long long)d4_cert[i].den,
                d4_cert[i].pos ? "POS" : "SGN",
                d4_cert[i].is_dec ? "DECOMP" : "INDEC",
                (long long)d4_cert[i].A, (long long)d4_cert[i].B, d4_cert[i].max_st,
                (long long)d4_cert[i].vals[0], (long long)d4_cert[i].vals[1],
                (long long)d4_cert[i].vals[2], (long long)d4_cert[i].vals[3],
                (long long)d4_cert[i].vals[4], (long long)d4_cert[i].vals[5]);
        out_append(line);
    }

    /* 3. Exhaustive Reflected Classification for Degrees 2..7 */
    const int exp_tot[8] = {0, 0, 1, 1, 1, 4, 12, 22};
    const int exp_flp[8] = {0, 0, 0, 0, 0, 3, 9, 15};
    const int exp_fsp[8] = {0, 0, 0, 0, 0, 0, 1, 4};
    const int exp_ok[8]  = {0, 0, 1, 1, 1, 1, 2, 3};
    int64_t refl_pot_edges = 0;

    for (int deg = 2; deg <= 7; ++deg) {
        Factor fr[512];
        int nfr = get_factors(deg, 1, fr, 512);
        Pair pairs[256];
        int npairs = 0;
        for (int i = 0; i < nfr; ++i) {
            int a = fr[i].a, b = fr[i].b, b2 = a - b;
            if (b > b2) continue;
            int found = 0;
            for (int j = 0; j < nfr; ++j) {
                if (fr[j].a == a && fr[j].b == b2) { found = 1; break; }
            }
            if (found) {
                pairs[npairs].f1 = fr[i];
                pairs[npairs].f2.a = a;
                pairs[npairs].f2.b = b2;
                npairs++;
            }
        }
        int64_t pf = ifact64(deg);
        int k_pairs = (deg % 2 == 0) ? (deg - 2) / 2 : (deg - 3) / 2;
        Factor base[4];
        int nbase = 0;
        base[nbase++] = (Factor){1, 0};
        base[nbase++] = (Factor){1, 1};
        if (deg % 2 == 1) base[nbase++] = (Factor){2, 1};

        int tot_r = 0, flp_r = 0, fsp_r = 0;
        typedef struct {
            Factor facs[8];
            int64_t den;
            int pos;
            int64_t A, B;
            int max_st;
            int64_t vals[6];
        } ReflRec;
        ReflRec r_ok[16];
        int nr_ok = 0;

        /* Iterate combinations with replacement of k_pairs in 0..2 */
        int idx0_end = (k_pairs == 0) ? 1 : npairs;
        for (int p0 = 0; p0 < idx0_end; ++p0) {
            int p1_start = (k_pairs == 2) ? p0 : 0;
            int p1_end   = (k_pairs == 2) ? npairs : 1;
            for (int p1 = p1_start; p1 < p1_end; ++p1) {
                Factor cur[8];
                int nf = nbase;
                for (int b = 0; b < nbase; ++b) cur[b] = base[b];
                if (k_pairs >= 1) { cur[nf++] = pairs[p0].f1; cur[nf++] = pairs[p0].f2; }
                if (k_pairs == 2) { cur[nf++] = pairs[p1].f1; cur[nf++] = pairs[p1].f2; }
                qsort(cur, (size_t)nf, sizeof(Factor), cmp_factor);
                int64_t den = factor_prod_val(cur, nf, 1);
                if (pf % iabs64(den) != 0) continue;
                tot_r++;
                int64_t A, B, del;
                if (!check_large_primes(cur, nf, 0, &A, &B, &del)) {
                    flp_r++;
                    continue;
                }
                int np = primes_up_to((int)B, primes, 512);
                int ok_sp = 1, pst = 0;
                for (int pi = 0; pi < np; ++pi) {
                    int ns, mt; int64_t ec;
                    int ok_a = verify_prime_automaton(cur, nf, primes[pi], 0, &ns, &mt, &ec);
                    if (ns > pst) pst = ns;
                    refl_pot_edges += ec;
                    if (!ok_a) { ok_sp = 0; break; }
                }
                if (!ok_sp) {
                    fsp_r++;
                } else {
                    ReflRec rec;
                    memcpy(rec.facs, cur, (size_t)nf * sizeof(Factor));
                    rec.den = den;
                    rec.pos = is_always_positive(cur, nf, den);
                    rec.A = A; rec.B = B; rec.max_st = pst;
                    int64_t sgn_refl = (deg % 2 == 0) ? 1 : -1;
                    for (int t = 1; t <= 6; ++t) {
                        int64_t num = factor_prod_val(cur, nf, t);
                        int64_t rnum = factor_prod_val(cur, nf, -1 - t);
                        if (num % den != 0 || rnum != sgn_refl * num) return 1;
                        rec.vals[t - 1] = num / den;
                    }
                    r_ok[nr_ok++] = rec;
                }
            }
        }
        if (neg_mode == 3 && deg == 7) {
            if (nr_ok != 1) return 1;
        }
        if (tot_r != exp_tot[deg] || flp_r != exp_flp[deg] ||
            fsp_r != exp_fsp[deg] || nr_ok != exp_ok[deg]) {
            return 1;
        }
        sprintf(line, "REFL_D%d total=%d fail_lp=%d fail_sp=%d certified=%d\n",
                deg, tot_r, flp_r, fsp_r, nr_ok);
        out_append(line);
        for (int r = 0; r < nr_ok; ++r) {
            fmt_facs(r_ok[r].facs, deg, fbuf);
            sprintf(line,
                    "REFL_D%d_%02d facs=%s den=%lld sign=%s A=%lld B=%lld max_st=%d T1_6=%lld,%lld,%lld,%lld,%lld,%lld\n",
                    deg, r + 1, fbuf, (long long)r_ok[r].den,
                    r_ok[r].pos ? "POS" : "SGN",
                    (long long)r_ok[r].A, (long long)r_ok[r].B, r_ok[r].max_st,
                    (long long)r_ok[r].vals[0], (long long)r_ok[r].vals[1],
                    (long long)r_ok[r].vals[2], (long long)r_ok[r].vals[3],
                    (long long)r_ok[r].vals[4], (long long)r_ok[r].vals[5]);
            out_append(line);
        }
    }

    /* 4. Exact Full-Monoid Indecomposability Witnesses for R7,2 and R7,3 */
    Factor q72[5] = { {1,0}, {1,1}, {2,-1}, {2,1}, {2,3} };
    Factor q73[5] = { {1,0}, {1,1}, {2,1}, {3,1}, {3,2} };
    int v_q72_7 = check_dt_valuation(q72, 5, 30, 4, 4, 7);
    int v_q73_2 = check_dt_valuation(q73, 5, 120, 2, 2, 2);
    int64_t A1, B1, d72, A2, B2, d73;
    int ok_q72_lp = check_large_primes(q72, 5, 0, &A1, &B1, &d72);
    int ok_q73_lp = check_large_primes(q73, 5, 0, &A2, &B2, &d73);
    if (neg_mode == 4 && v_q72_7 < 0) return 1;
    if (v_q72_7 != -1 || ok_q72_lp != 0) return 1;
    if (v_q73_2 != -1 || ok_q73_lp != 0) return 1;

    Factor d6_fail[6] = { {1,0}, {1,0}, {1,1}, {1,1}, {2,-1}, {2,3} };
    int ns6, mt6; int64_t ec6;
    int ok_d6_5 = verify_prime_automaton(d6_fail, 6, 5, 0, &ns6, &mt6, &ec6);
    if (ok_d6_5 != 0 || mt6 != -1) return 1;

    sprintf(line,
            "INDEC_WITNESSES q72_v7_4_4=%d q72_lp_delta=%lld q73_v2_2_2=%d q73_lp_delta=%lld d6_fail_ell5_mt=%d refl_pot_edges=%lld\n",
            v_q72_7, (long long)d72, v_q73_2, (long long)d73, mt6, (long long)refl_pot_edges);
    out_append(line);

    uint64_t digest = fnv1a_64_buf(g_outbuf, g_outlen);
    fputs(g_outbuf, stdout);
    printf("FNV1A_64=%016llx\n", (unsigned long long)digest);
    return 0;
}
