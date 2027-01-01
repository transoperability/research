// Exhaustive sharpness search: exterior on n vertices (u=0,v=1, internal 2..n-1), all internal graphs up to iso
// (brute canonical form), all u/v attachments and u-v edge. Graph G_r = exterior + path u..v with r internal vertices.
// Prune: internal subset S, |S|<t, that is a fort of G_r => Z=inf for every r (path vertices never touch S). Exact DP on survivors.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int N, t;
static uint32_t A[32];
static uint8_t *z, *d;

static int Zval(uint32_t *wit) {
  uint32_t full = (1u << N) - 1;
  z[full] = 1;
  for (int64_t b = full - 1; b >= 0; b--) {
    int f = 0;
    for (int i = 0; i < N && !f; i++) if (b >> i & 1) {
      uint32_t w = A[i] & ~(uint32_t)b;
      if (w && !(w & (w - 1))) { z[b] = z[b | w]; f = 1; }
    }
    if (!f) z[b] = 0;
  }
  int best = 99;
  d[0] = 0;
  for (uint32_t b = 1; b <= full; b++) {
    if (!z[b]) { d[b] = 0; continue; }
    int m = 99;
    for (int i = 0; i < N; i++) if (b >> i & 1) {
      int x = d[b ^ (1u << i)];
      if (x < m) m = x;
    }
    d[b] = 1 + m;
    if (d[b] >= t) {
      int p = __builtin_popcount(b);
      if (p < best) { best = p; *wit = b; }
    }
    if (b == full) break;
  }
  return best;
}

static void build(int n, uint32_t *Q, int r) {
  memset(A, 0, sizeof A);
  for (int i = 0; i < n; i++) A[i] = Q[i];
  int prev = 0;
  for (int i = 0; i < r; i++) {
    int x = n + i;
    A[prev] |= 1u << x;
    A[x] |= 1u << prev;
    prev = x;
  }
  A[prev] |= 1u << 1;
  A[1] |= 1u << prev;
  N = n + r;
}

static long run_order(int n, int tt, int r1, int r2) {
  t = tt;
  int m = n - 2;
  int np = m * (m - 1) / 2;
  int pi[64], pj[64], c = 0;
  for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { pi[c] = i; pj[c] = j; c++; }
  int nperm = 1;
  for (int i = 2; i <= m; i++) nperm *= i;
  int *P = malloc(sizeof(int) * (size_t)nperm * (size_t)(m > 0 ? m : 1));
  if (m > 0) {
    int a[16];
    for (int i = 0; i < m; i++) a[i] = i;
    int k = 0;
    while (1) {
      memcpy(P + k * m, a, sizeof(int) * m);
      k++;
      int i = m - 2;
      while (i >= 0 && a[i] > a[i + 1]) i--;
      if (i < 0) break;
      int j = m - 1;
      while (a[j] < a[i]) j--;
      int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
      for (int x = i + 1, y = m - 1; x < y; x++, y--) { tmp = a[x]; a[x] = a[y]; a[y] = tmp; }
    }
  }
  int idx[16][16];
  for (int e = 0; e < np; e++) idx[pi[e]][pj[e]] = idx[pj[e]][pi[e]] = e;
  uint32_t ng = 1u << np;
  uint8_t *seen = calloc(ng, 1);
  uint32_t *canon = malloc(4 * 200000);
  int nc = 0;
  for (uint32_t g = 0; g < ng; g++) {
    if (seen[g]) continue;
    for (int p = 0; p < nperm; p++) {
      int *q = P + p * m;
      uint32_t h = 0;
      for (int e = 0; e < np; e++) if (g >> e & 1) h |= 1u << idx[q[pi[e]]][q[pj[e]]];
      seen[h] = 1;
    }
    canon[nc++] = g;
  }
  z = malloc(1u << (n + (r1 > r2 ? r1 : r2)));
  d = malloc(1u << (n + (r1 > r2 ? r1 : r2)));
  uint32_t subs[4096];
  int ns = 0;
  for (uint32_t s = 1; s < (1u << m); s++) if (__builtin_popcount(s) < t) subs[ns++] = s << 2;
  long tot = 0, pruned = 0, inf = 0, diff = 0, same = 0;
  for (int gi = 0; gi < nc; gi++) {
    uint32_t g = canon[gi];
    uint32_t base[32] = {0};
    for (int e = 0; e < np; e++) if (g >> e & 1) {
      int a = pi[e] + 2, b = pj[e] + 2;
      base[a] |= 1u << b;
      base[b] |= 1u << a;
    }
    for (uint32_t att = 0; att < (1u << (2 * m + 1)); att++) {
      uint32_t Q[32];
      memcpy(Q, base, sizeof Q);
      uint32_t au = (att & ((1u << m) - 1)) << 2;
      uint32_t av = ((att >> m) & ((1u << m) - 1)) << 2;
      Q[0] |= au; Q[1] |= av;
      for (int i = 2; i < n; i++) {
        if (au >> i & 1) Q[i] |= 1;
        if (av >> i & 1) Q[i] |= 2;
      }
      if (att >> (2 * m) & 1) { Q[0] |= 2; Q[1] |= 1; }
      tot++;
      int bad = 0;
      for (int si = 0; si < ns && !bad; si++) {
        uint32_t S = subs[si];
        int f = 1;
        for (int i = 0; i < n && f; i++) if (!(S >> i & 1) && __builtin_popcount(Q[i] & S) == 1) f = 0;
        if (f) bad = 1;
      }
      if (bad) { pruned++; continue; }
      uint32_t w1 = 0, w2 = 0;
      build(n, Q, r2); int b2 = Zval(&w2);
      if (b2 == 99) { inf++; continue; }
      build(n, Q, r1); int b1 = Zval(&w1);
      if (b1 != b2) {
        diff++;
        printf("DIFF g=%u att=%u Z(r=%d)=%d Z(r=%d)=%d wit1=%u wit2=%u\n", g, att, r1, b1, r2, b2, w1, w2);
        fflush(stdout);
      } else same++;
    }
  }
  printf("n=%d t=%d r=%d vs %d part 0/1: internal_canon=%d graphs=%ld pruned=%ld inf=%ld same=%ld differences %ld\n",
         n, t, r1, r2, nc, tot, pruned, inf, same, diff);
  free(P); free(seen); free(canon); free(z); free(d);
  return diff;
}

int main(void) {
  long diff = 0;
  for (int n = 2; n <= 8; n++) diff += run_order(n, 5, 8, 9);
  return diff ? 1 : 0;
}
