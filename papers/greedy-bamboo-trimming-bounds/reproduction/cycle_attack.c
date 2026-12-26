/* Independent attack simulator for greedy bamboo trimming (JK model:
   step t: all grow, record max pre-cut height, cut one tallest to 0).
   Instance = k fast rates + m identical slow rate rs.
   Modes:
     full   : explicit per-bamboo heights, O(n) per step, all-tie detection.
     pool   : fast ages + slow FIFO of last-cut times, O(k) per step, with
              multiset hash of slow ages for cycle detection, exact confirm.
   rule 0 (F): among tallest, larger rate wins (fast before slow, lower index
               among equal fast rates); rule 1 (L): smaller rate wins.
   Usage: attack MODE RULE STEPS rs m f0 f1 ... */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef unsigned long long u64;
typedef __int128 i128;

static int k, m, rule; static long long rs; static long long f[16];

static int pick_better(long long ra, long long rb) { /* 1 if candidate b beats current a at equal height */
  if (rule == 0) return rb > ra; else return rb < ra;
}

static void run_full(long long steps) {
  int n = k + m; long long *r = malloc(sizeof(long long) * n); long long *h = calloc(n, sizeof(long long));
  long long S = 0;
  for (int i = 0; i < k; i++) r[i] = f[i];
  for (int i = k; i < n; i++) r[i] = rs;
  for (int i = 0; i < n; i++) S += r[i];
  long long best = 0, bestt = -1, first2 = -1, ties = 0, ties_before_first2 = -1, over2 = 0;
  for (long long t = 0; t < steps; t++) {
    int bi = 0; long long mx = -1;
    for (int i = 0; i < n; i++) { h[i] += r[i]; }
    for (int i = 0; i < n; i++) {
      if (h[i] > mx) { mx = h[i]; bi = i; }
      else if (h[i] == mx && pick_better(r[bi], r[i])) bi = i;
    }
    int dt = 0;
    for (int i = 0; i < n; i++) if (h[i] == mx && r[i] != r[bi]) { dt = 1; break; }
    ties += dt;
    if (mx > 2 * S) { over2++; if (first2 < 0) { first2 = t; ties_before_first2 = ties; } }
    if (mx > best) { best = mx; bestt = t; }
    h[bi] = 0;
  }
  printf("FULL rule=%d n=%d S=%lld steps=%lld best=%lld at t=%lld first_gt2=%lld over2_count=%lld distinct_tie_steps_total=%lld distinct_tie_steps_upto_first_gt2=%lld\n",
         rule, n, S, steps, best, bestt, first2, over2, ties, ties_before_first2);
}

/* pool with cycle detection */
#define MODP 2305843009213693951ULL /* 2^61-1 */
static u64 mulmod(u64 a, u64 b) { unsigned __int128 z = (unsigned __int128)a * b; u64 lo = (u64)(z & MODP), hi = (u64)(z >> 61); u64 s = lo + hi; if (s >= MODP) s -= MODP; return s; }

typedef struct { u64 key; long long fa[8]; long long t; } Ent;

static void sim_pool_state(long long T, long long *fl, long long *sl, long long *headp) {
  /* simulate exactly T steps (t=0..T-1); return last-cut arrays */
  for (int i = 0; i < k; i++) fl[i] = -1;
  for (int j = 0; j < m; j++) sl[j] = -1;
  long long head = 0;
  for (long long t = 0; t < T; t++) {
    long long mx = -1; int bi = -1; long long br = 0;
    for (int i = 0; i < k; i++) { long long v = (t - fl[i]) * f[i]; if (v > mx || (v == mx && pick_better(br, f[i]))) { mx = v; bi = i; br = f[i]; } }
    long long sv = (t - sl[head]) * rs;
    if (m > 0 && (sv > mx || (sv == mx && pick_better(br, rs)))) { sl[head] = t; head = (head + 1) % m; }
    else fl[bi] = t;
  }
  *headp = head;
}

static int cmpll(const void *a, const void *b) { long long x = *(const long long *)a, y = *(const long long *)b; return (x > y) - (x < y); }

static void run_pool(long long steps) {
  long long S = rs * m; for (int i = 0; i < k; i++) S += f[i];
  long long *fl = malloc(8 * k), *sl = malloc(8 * (m ? m : 1));
  for (int i = 0; i < k; i++) fl[i] = -1;
  for (int j = 0; j < m; j++) sl[j] = -1;
  long long head = 0;
  /* slow age hash: H = sum x^{age_j}, post-cut ages (age = t - last) */
  u64 X = 1000003ULL; u64 H = 0; /* initial post "step -1" ages 0 for all: sum = m */
  H = (u64)m % MODP;
  /* x^age needed: keep table of powers lazily via last-cut times: x^{t-last}. store px[t] */
  u64 *px = malloc(sizeof(u64) * (steps + 2)); px[0] = 1; for (long long i = 1; i <= steps + 1; i++) px[i] = mulmod(px[i - 1], X);
  size_t cap = 1; while (cap < (size_t)(2 * steps + 16)) cap <<= 1;
  Ent *tab = calloc(cap, sizeof(Ent)); char *used = calloc(cap, 1);
  long long best = 0, bestt = -1, first2 = -1, over2 = 0, ties = 0, ties_first2 = -1;
  long long cyc1 = -1, cyc2 = -1; long long maxlist_cnt = 0;
  for (long long t = 0; t < steps; t++) {
    long long mx = -1; int bi = -1; long long br = 0; int dt = 0;
    for (int i = 0; i < k; i++) { long long v = (t - fl[i]) * f[i];
      if (v > mx) { mx = v; bi = i; br = f[i]; }
      else if (v == mx) { if (pick_better(br, f[i])) { bi = i; br = f[i]; } } }
    for (int i = 0; i < k; i++) { long long v = (t - fl[i]) * f[i]; if (v == mx && f[i] != br) dt = 1; }
    int slow = 0;
    if (m > 0) { long long sv = (t - sl[head]) * rs;
      if (sv > mx) { mx = sv; slow = 1; dt = 0; for (int i = 0; i < k; i++) { long long v = (t - fl[i]) * f[i]; if (v == mx && f[i] != rs) dt = 1; } }
      else if (sv == mx) { if (rs != br) dt = 1; if (pick_better(br, rs)) slow = 1; } }
    ties += dt;
    if (mx > 2 * S) { over2++; if (first2 < 0) { first2 = t; ties_first2 = ties; } }
    if (mx > best) { best = mx; bestt = t; }
    /* aging: H currently = sum x^{(t-1)-last}; ages at step t pre-cut = t-last => multiply by x */
    H = mulmod(H, X);
    if (slow) { long long a = t - sl[head]; H = (H + MODP - px[a]) % MODP; H = (H + 1) % MODP; sl[head] = t; head = (head + 1) % m; }
    else fl[bi] = t;
    /* post-cut canonical: fast ages (t - fl[i]) and slow multiset hash */
    u64 key = H; for (int i = 0; i < k; i++) key = mulmod(key ^ (u64)(t - fl[i] + 7), 1469598103ULL) ;
    size_t pos = (size_t)(key * 11400714819323198485ULL) & (cap - 1);
    int found = 0;
    while (used[pos]) {
      if (tab[pos].key == key) { int eq = 1; for (int i = 0; i < k; i++) if (tab[pos].fa[i] != t - fl[i]) eq = 0; if (eq) { found = 1; break; } }
      pos = (pos + 1) & (cap - 1);
    }
    if (found) {
      long long t1 = tab[pos].t;
      /* exact confirm: state after t1 vs state after t (simulate t1+1 and t+1 steps) */
      long long *fa = malloc(8 * k), *sa = malloc(8 * (m ? m : 1)), *fb = malloc(8 * k), *sb = malloc(8 * (m ? m : 1)); long long ha, hb;
      sim_pool_state(t1 + 1, fa, sa, &ha); sim_pool_state(t + 1, fb, sb, &hb);
      int eq = 1;
      for (int i = 0; i < k; i++) if (t1 - fa[i] != t - fb[i]) eq = 0;
      for (int j = 0; j < m; j++) { sa[j] = t1 - sa[j]; sb[j] = t - sb[j]; }
      qsort(sa, m, 8, cmpll); qsort(sb, m, 8, cmpll);
      for (int j = 0; j < m && eq; j++) if (sa[j] != sb[j]) eq = 0;
      free(fa); free(sa); free(fb); free(sb);
      if (eq) { cyc1 = t1; cyc2 = t; maxlist_cnt = 1; break; }
    } else { used[pos] = 1; tab[pos].key = key; for (int i = 0; i < k; i++) tab[pos].fa[i] = t - fl[i]; tab[pos].t = t; }
  }
  /* cycle max: re-simulate to find max over (cyc1, cyc2] */
  long long cycmax = -1;
  if (cyc1 >= 0) {
    for (int i = 0; i < k; i++) fl[i] = -1; for (int j = 0; j < m; j++) sl[j] = -1; head = 0;
    for (long long t = 0; t <= cyc2; t++) {
      long long mx = -1; int bi = -1; long long br = 0;
      for (int i = 0; i < k; i++) { long long v = (t - fl[i]) * f[i]; if (v > mx || (v == mx && pick_better(br, f[i]))) { mx = v; bi = i; br = f[i]; } }
      long long sv = m ? (t - sl[head]) * rs : -1;
      if (m > 0 && (sv > mx || (sv == mx && pick_better(br, rs)))) { mx = sv; sl[head] = t; head = (head + 1) % m; } else fl[bi] = t;
      if (t > cyc1 && mx > cycmax) cycmax = mx;
    }
  }
  printf("POOL rule=%d n=%d S=%lld best=%lld at t=%lld (best/S num/den) first_gt2=%lld over2_count_before_cycle=%lld distinct_tie_steps=%lld ties_upto_first_gt2=%lld cycle=%lld->%lld period=%lld cycle_max=%lld backlog_exact=%s\n",
         rule, k + m, S, best, bestt, first2, over2, ties, ties_first2, cyc1, cyc2, cyc1 >= 0 ? cyc2 - cyc1 : -1, cycmax, cyc1 >= 0 ? "yes" : "no(horizon)");
  (void)maxlist_cnt;
}

int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage\n"); return 2; }
  const char *mode = argv[1]; rule = atoi(argv[2]); long long steps = atoll(argv[3]); rs = atoll(argv[4]); m = atoi(argv[5]);
  k = argc - 6; for (int i = 0; i < k; i++) f[i] = atoll(argv[6 + i]);
  if (!strcmp(mode, "full")) run_full(steps); else run_pool(steps);
  return 0;
}
