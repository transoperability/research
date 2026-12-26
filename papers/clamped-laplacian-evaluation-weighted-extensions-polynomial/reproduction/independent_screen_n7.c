/* Independent exhaustive screen: every labelled graph on n=7 (or -DN=8) vertices
 * (2^21 graphs), k=0,1,2.  Computes alpha_k by brute force and the
 * clamped-Laplacian iterates F(x^(t)), t=0..T, in double precision; flags any
 * graph where max_t F(x^(t)) > alpha_k + 1e-9 or the sequence decreases.
 * (Double screen only; the exact rational check is the Python script.)
 * No file I/O beyond stdout.  cc -O2 -std=c99 independent_screen_n7.c */
#include <stdio.h>
#ifndef N
#define N 7
#endif
#define T 8
static int adj[N][N], deg[N];
static int pc(unsigned x) { int c = 0; while (x) { x &= x - 1; c++; } return c; }
int main(void) {
    int pairs[N*(N-1)/2][2], np = 0;
    for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) { pairs[np][0] = i; pairs[np][1] = j; np++; }
    long bad = 0, nonmono = 0, cases = 0, strict_fail = 0;
    double worst = -1e9;
    for (unsigned long mask = 0; mask < (1UL << np); mask++) {
        unsigned nb[N] = {0};
        for (int i = 0; i < N; i++) { deg[i] = 0; for (int j = 0; j < N; j++) adj[i][j] = 0; }
        for (int e = 0; e < np; e++) if (mask >> e & 1) {
            int u = pairs[e][0], v = pairs[e][1];
            adj[u][v] = adj[v][u] = 1; deg[u]++; deg[v]++; nb[u] |= 1u << v; nb[v] |= 1u << u;
        }
        for (int k = 0; k <= 2; k++) {
            int r = k + 1, ak = 0;
            for (unsigned S = 0; S < (1u << N); S++) {
                int c = pc(S), ok = 1;
                if (c <= ak) continue;
                for (int v = 0; v < N && ok; v++) if ((S >> v & 1) && pc(nb[v] & S) > k) ok = 0;
                if (ok) ak = c;
            }
            double p[N], x[N], g[N], prev = -1e18, best = -1e18;
            for (int v = 0; v < N; v++) { p[v] = (double)r / (deg[v] + r); x[v] = p[v]; }
            int nonreg = 0;
            for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) if (adj[u][v] && deg[u] != deg[v]) nonreg = 1;
            double F0 = 0;
            for (int t = 0; t <= T; t++) {
                double Fv = 0;
                for (int v = 0; v < N; v++) Fv += 2 * x[v] - x[v] * x[v];
                for (int u = 0; u < N; u++) for (int v = u + 1; v < N; v++) if (adj[u][v]) Fv -= 2.0 / r * x[u] * x[v];
                if (t == 0) F0 = Fv;
                if (t == 1 && nonreg && !(Fv > F0 + 1e-12)) strict_fail++;
                if (Fv < prev - 1e-12) nonmono++;
                prev = Fv; if (Fv > best) best = Fv;
                for (int v = 0; v < N; v++) {
                    double s = 0; for (int u = 0; u < N; u++) if (adj[v][u]) s += x[u];
                    g[v] = 1 - x[v] - s / r;
                }
                for (int v = 0; v < N; v++) {
                    double d = p[v] * g[v];
                    if (d < -x[v]) d = -x[v];
                    if (d > 1 - x[v]) d = 1 - x[v];
                    x[v] += d;
                }
            }
            if (best - ak > worst) worst = best - ak;
            if (best > ak + 1e-9) bad++;
            cases++;
        }
    }
    printf("n=%d labelled graphs x k=0..2: cases=%ld exceed=%ld nonmonotone=%ld strict_fail=%ld max(bound-alpha_k)=%.6f\n", N,
           cases, bad, nonmono, strict_fail, worst);
    return (bad || nonmono || strict_fail) ? 1 : 0;
}
