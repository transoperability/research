/* Small-n exact greedy backlog via Brent cycle detection on the full height vector.
   mode ex N SMAX : exhaustive over nonincreasing positive integer rate vectors of length N, sum<=SMAX
   mode rnd N TRIALS SEED SCALE : random 4-fast + (N-4) equal slow structured instances
   rule 0: larger rate wins ties, rule 1: smaller rate wins ties (both run). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static int N; static ll r[32];
static void step(ll *h, int rule, ll *mx) {
  int bi = 0; ll m = -1;
  for (int i = 0; i < N; i++) h[i] += r[i];
  for (int i = 0; i < N; i++) { if (h[i] > m) { m = h[i]; bi = i; } else if (h[i] == m) { if (rule == 0 ? r[i] > r[bi] : r[i] < r[bi]) bi = i; } }
  *mx = m; h[bi] = 0;
}
static int eqv(ll *a, ll *b) { for (int i = 0; i < N; i++) if (a[i] != b[i]) return 0; return 1; }
/* exact backlog numerator (max pre-cut height over all t) */
static ll backlog(int rule) {
  ll x[32], y[32], mx, best = 0; memset(x, 0, sizeof x); memcpy(y, x, sizeof x);
  /* Brent on post-cut state */
  ll power = 1, lam = 1; memcpy(x, y, sizeof x); /* tortoise = state0 */
  step(y, rule, &mx); /* hare = state1 */
  while (!eqv(x, y)) { if (power == lam) { memcpy(x, y, sizeof x); power *= 2; lam = 0; } step(y, rule, &mx); lam++; if (power > (1LL<<26)) return -1; }
  /* mu */
  ll a[32], b[32]; memset(a, 0, sizeof a); memset(b, 0, sizeof b);
  for (ll i = 0; i < lam; i++) step(b, rule, &mx);
  ll mu = 0; while (!eqv(a, b)) { step(a, rule, &mx); step(b, rule, &mx); mu++; }
  ll z[32]; memset(z, 0, sizeof z);
  for (ll t = 0; t < mu + lam + 1; t++) { step(z, rule, &mx); if (mx > best) best = mx; }
  return best;
}
static ll S; static double bestq = 0; static ll bestr[32], bestS, bestnum; static long cnt = 0, over = 0;
static void eval(void) {
  for (int rule = 0; rule < 2; rule++) {
    ll b = backlog(rule); cnt++;
    if (b < 0) { printf("NOCYCLE\n"); continue; }
    if (b > 2 * S) { over++; printf("OVER2 rule=%d S=%lld b=%lld :", rule, S, b); for (int i = 0; i < N; i++) printf(" %lld", r[i]); printf("\n"); }
    double q = (double)b / S; if (q > bestq) { bestq = q; bestS = S; bestnum = b; memcpy(bestr, r, sizeof r); }
  }
}
static void rec(int i, ll maxv, ll rem) {
  if (i == N) { eval(); return; }
  for (ll v = 1; v <= maxv && v + (N - i - 1) <= rem; v++) { r[i] = v; S += v; rec(i + 1, v, rem - v); S -= v; }
}
static unsigned long long seed;
static ll rnd(ll lo, ll hi) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return lo + (ll)(seed % (unsigned long long)(hi - lo + 1)); }
int main(int argc, char **argv) {
  if (!strcmp(argv[1], "ex")) {
    N = atoi(argv[2]); ll SM = atoll(argv[3]);
    /* nonincreasing order: r[0] >= r[1] >= ... */
    S = 0; rec(0, SM, SM);
  } else {
    N = atoi(argv[2]); long T = atol(argv[3]); seed = strtoull(argv[4], 0, 10); ll SC = atoll(argv[5]);
    for (long tr = 0; tr < T; tr++) {
      ll f0 = rnd(SC * 40 / 100, SC * 55 / 100); ll f1 = rnd(SC / 20, SC * 18 / 100), f2 = rnd(SC / 20, SC * 18 / 100), f3 = rnd(SC / 20, SC * 18 / 100);
      ll rest = SC - f0 - f1 - f2 - f3; int ms = N - 4; if (rest < ms) continue; ll s = rest / ms; if (s < 1) continue;
      r[0] = f0; r[1] = f1; r[2] = f2; r[3] = f3; for (int i = 4; i < N; i++) r[i] = s;
      S = 0; for (int i = 0; i < N; i++) S += r[i];
      eval();
    }
  }
  printf("N=%d runs=%ld over2=%ld best=%lld/%lld=%.6f rates:", N, cnt, over, bestnum, bestS, bestq);
  for (int i = 0; i < N; i++) printf(" %lld", bestr[i]); printf("\n");
  return 0;
}
