// Independent check (no forcing DP): minimal forts by ascending masks; seed B is k-robust iff |B cap F| >= t for every minimal fort F.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int N, t;
static uint32_t adj[32];
static uint32_t *forts;
static int nf = 0;

static int ok(uint32_t B) {
  for (int j = 0; j < nf; j++) if (__builtin_popcount(B & forts[j]) < t) return 0;
  return 1;
}

static int check_case(int tt, int r, int q, int Z, uint32_t wit, const int *edges, int ne) {
  t = tt;
  N = q + r;
  memset(adj, 0, sizeof adj);
  nf = 0;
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
  uint32_t full = (1u << N) - 1;
  uint8_t *has = calloc((size_t)full + 1, 1);
  forts = malloc(4u << 16);
  int minf = 99;
  for (uint32_t b = 1; b <= full; b++) {
    int h = 0;
    for (int i = 0; i < N && !h; i++) if ((b >> i & 1) && has[b ^ (1u << i)]) h = 1;
    if (!h) {
      int fort = 1;
      for (int i = 0; i < N && fort; i++) if (!(b >> i & 1) && __builtin_popcount(adj[i] & b) == 1) fort = 0;
      if (fort) {
        h = 1;
        forts[nf++] = b;
        int p = __builtin_popcount(b);
        if (p < minf) minf = p;
      }
    }
    has[b] = h;
    if (b == full) break;
  }
  int wok = (__builtin_popcount(wit) == Z) && ok(wit);
  long cnt = 0, bad = 0;
  uint32_t s = (1u << (Z - 1)) - 1;
  while (s <= full) {
    cnt++;
    if (ok(s)) { bad++; break; }
    uint32_t c = s & -s, rr = s + c;
    s = (((rr ^ s) >> 2) / c) | rr;
    if (rr == 0) break;
    if (s > full) break;
  }
  free(has);
  free(forts);
  int pass = wok && !bad;
  printf("t=%d q=%d r=%d N=%d minimal_forts=%d min_fort=%d witness_ok=%d size_%d_checked=%ld feasible_found=%ld -> %s\n",
         t, q, r, N, nf, minf, wok, Z - 1, cnt, bad, pass ? "Z EXACT" : "MISMATCH");
  return pass;
}

int main(void) {
  const int Q3[] = {0,3, 0,5, 0,4, 1,2, 1,4, 2,3, 2,5, 3,6, 5,7};
  const int Q4[] = {0,3, 0,5, 0,4, 1,2, 1,4, 2,3, 2,5, 3,6, 5,7, 7,8, 8,9};
  int all_ok = 1;
  all_ok &= check_case(4, 6, 8, 11, 16364u, Q3, 9);
  all_ok &= check_case(4, 7, 8, 12, 8187u, Q3, 9);
  all_ok &= check_case(5, 8, 10, 15, 262124u, Q4, 11);
  all_ok &= check_case(5, 9, 10, 16, 131067u, Q4, 11);
  return all_ok ? 0 : 1;
}
