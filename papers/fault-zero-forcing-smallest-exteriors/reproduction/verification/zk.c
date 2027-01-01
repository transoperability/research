// Robust zero forcing number Z_k for Q_3 (r=6,7,8) and Q_4 (r=8,9,10); exterior vertices 0..q-1, path 0 - q..q+r-1 - 1.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static void run_case(int t, int r, int q, const int *edges, int ne) {
  int N = q + r;
  uint32_t adj[32] = {0};
  for (int a = 0; a < ne; a++) {
    int u = edges[2 * a], v = edges[2 * a + 1];
    adj[u] |= 1u << v;
    adj[v] |= 1u << u;
  }
  int prev = 0;
  for (int i = 0; i < r; i++) {
    int x = q + i;
    adj[prev] |= 1u << x;
    adj[x] |= 1u << prev;
    prev = x;
  }
  adj[prev] |= 1u << 1;
  adj[1] |= 1u << prev;
  uint32_t full = (N == 32) ? 0xffffffffu : ((1u << N) - 1);
  uint8_t *z = malloc((size_t)full + 1);
  uint8_t *d = malloc((size_t)full + 1);
  for (int64_t b = full; b >= 0; b--) {
    if (b == full) { z[b] = 1; continue; }
    int forced = 0;
    for (int i = 0; i < N && !forced; i++) {
      if (b >> i & 1) {
        uint32_t w = adj[i] & ~(uint32_t)b;
        if (w && !(w & (w - 1))) { z[b] = z[b | w]; forced = 1; }
      }
    }
    if (!forced) z[b] = 0;
  }
  int best = 99;
  uint32_t wit = 0;
  for (uint64_t b = 1; b <= full; b++) {
    if (!z[b]) { d[b] = 0; continue; }
    int m = 99;
    for (int i = 0; i < N; i++) {
      if (b >> i & 1) {
        int x = d[b ^ (1u << i)];
        if (x < m) m = x;
      }
    }
    d[b] = 1 + m;
    if (d[b] >= t) {
      int pc = __builtin_popcount((uint32_t)b);
      if (pc < best) { best = pc; wit = (uint32_t)b; }
    }
  }
  free(z);
  free(d);
  printf("t=%d q=%d r=%d N=%d Z=%d wit=%u\n", t, q, r, N, best, wit);
}

int main(void) {
  const int Q3[] = {0,3, 0,5, 0,4, 1,2, 1,4, 2,3, 2,5, 3,6, 5,7};
  const int Q4[] = {0,3, 0,5, 0,4, 1,2, 1,4, 2,3, 2,5, 3,6, 5,7, 7,8, 8,9};
  for (int r = 6; r <= 8; r++) run_case(4, r, 8, Q3, 9);
  for (int r = 8; r <= 10; r++) run_case(5, r, 10, Q4, 11);
  return 0;
}
