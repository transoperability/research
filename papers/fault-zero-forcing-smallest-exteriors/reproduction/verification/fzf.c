// Fault-tolerant zero forcing: is the cutoff 2t-1 sharp for t >= 3?
// Graph = exterior Q on n labeled vertices (u=0,v=1; edge bits over pairs i<j in lexicographic order)
// + path u,w1..wr,v. Z_t = min |B| with every (t-1)-loss still forcing.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int N;
static unsigned A[32];
static unsigned char dist[1 << 14];

static int forces(unsigned b) {
  unsigned full = (1u << N) - 1;
  for (;;) {
    unsigned old = b;
    for (int i = 0; i < N; i++) if (b >> i & 1) {
      unsigned w = A[i] & ~b;
      if (w && !(w & (w - 1))) b |= w;
    }
    if (b == old) return b == full;
  }
}

static int Z(int t, unsigned *wit) {
  unsigned full = (1u << N) - 1;
  int best = 999;
  *wit = 0;
  dist[0] = 0;
  for (unsigned b = 1; b <= full; b++) {
    if (!forces(b)) { dist[b] = 0; continue; }
    int m = 255;
    for (int i = 0; i < N; i++) if (b >> i & 1) {
      int d = dist[b ^ (1u << i)];
      if (d < m) m = d;
    }
    dist[b] = m + 1;
    if (dist[b] >= t) {
      int c = __builtin_popcount(b);
      if (c < best) { best = c; *wit = b; }
    }
  }
  return best;
}

static int P[64][2], np;
static void build(int n, unsigned e, int r) {
  N = n + r;
  memset(A, 0, sizeof A);
  for (int k = 0; k < np; k++) if (e >> k & 1) {
    int i = P[k][0], j = P[k][1];
    A[i] |= 1u << j;
    A[j] |= 1u << i;
  }
  int p[40], L = 0;
  p[L++] = 0;
  for (int i = 0; i < r; i++) p[L++] = n + i;
  p[L++] = 1;
  for (int i = 0; i + 1 < L; i++) {
    A[p[i]] |= 1u << p[i + 1];
    A[p[i + 1]] |= 1u << p[i];
  }
}

static int perms[5040 * 2][8], nperm;
static void genperm(int n) {
  int rest[8], m = n - 2;
  for (int i = 0; i < m; i++) rest[i] = i + 2;
  nperm = 0;
  int c[8] = {0}, a[8];
  for (int sw = 0; sw < 2; sw++) {
    for (int i = 0; i < m; i++) { a[i] = rest[i]; c[i] = 0; }
    #define EMIT { int *q = perms[nperm++]; q[0] = sw ? 1 : 0; q[1] = sw ? 0 : 1; for (int i = 0; i < m; i++) q[i + 2] = a[i]; }
    EMIT;
    int i = 0;
    while (i < m) {
      if (c[i] < i) {
        int j = (i % 2 == 0) ? 0 : c[i];
        int tmp = a[j]; a[j] = a[i]; a[i] = tmp;
        EMIT;
        c[i]++;
        i = 0;
      } else { c[i] = 0; i++; }
    }
    #undef EMIT
  }
}

static int pidx[8][8];
static unsigned canon(int n, unsigned e) {
  unsigned best = e;
  for (int p = 0; p < nperm; p++) {
    unsigned f = 0;
    for (int k = 0; k < np; k++) if (e >> k & 1) {
      int i = perms[p][P[k][0]], j = perms[p][P[k][1]];
      f |= 1u << pidx[i][j];
    }
    if (f < best) best = f;
  }
  return best;
}

int main(void) {
  int t = 4, r1 = 6, r2 = 7;
  long total_diff = 0;
  for (int n = 2; n <= 7; n++) {
    np = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
      P[np][0] = i; P[np][1] = j; pidx[i][j] = pidx[j][i] = np; np++;
    }
    genperm(n);
    unsigned W1, W2;
    long reps = 0, diff = 0;
    for (unsigned e = 0; e < (1u << np); e++) {
      if (canon(n, e) != e) continue;
      reps++;
      build(n, e, r1); int a = Z(t, &W1);
      build(n, e, r2); int b = Z(t, &W2);
      if (a != b) {
        diff++;
        printf("DIFF e=%u Z(r=%d)=%d (wit %u)  Z(r=%d)=%d (wit %u)\n", e, r1, a, W1, r2, b, W2);
      }
    }
    total_diff += diff;
    printf("n=%d t=%d r=%d vs %d: canonical exteriors %ld, differences %ld\n", n, t, r1, r2, reps, diff);
  }
  return total_diff ? 1 : 0;
}
