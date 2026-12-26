from itertools import combinations
from math import comb as C

# ---- Kruskal-Katona shadow (same definition as Sortie 238 verifier) ----
def shadow(n, a, b):
    if n == 0: return 0
    if b == 0: return 1
    x = a
    while C(x+1, a) <= n: x += 1
    return C(x, b) + shadow(n - C(x, a), a-1, b-1)

def max_7_from_4(m):
    lo, hi = 0, C(15,7)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if shadow(mid, 7, 4) <= m: lo = mid
        else: hi = mid - 1
    return lo

def px_lower_bound(k):
    d8 = max_7_from_4(1365 - k)
    live8 = 6435 - d8
    px = 330
    while 330 * px < 70 * live8: px += 1
    return px

# ---- (C) case 1a: shadow(q,15,4) vs 1573+q ----
print("=== (C) case 1a: min over q=2..136 of shadow(q,15,4) - q ===")
mn = None; arg = None
for q in range(2, 137):
    v = shadow(q, 15, 4) - q
    if mn is None or v < mn: mn, arg = v, q
print("min shadow-q =", mn, "at q =", arg, "(need > 1573 to kill case 1a at d<=1365)")
print("shadow(137,15,4) =", shadow(137,15,4), "(expect 2744)")

# ---- (A) h=2 regime: min over k of px(k) + max(442, 1346-k) ----
print("=== (A) h=2: min over k=1..1365 of px(k) + max(442, 1346-k) ===")
mn = None; arg = None
for k in range(1, 1366):
    v = px_lower_bound(k) + max(442, 1346 - k)
    if mn is None or v < mn: mn, arg = v, k
print("min =", mn, "at k =", arg, "(need > 1365 to kill h=2 at d<=1365)")
for k in (1, 311, 400, 487, 510, 511, 836, 904):
    print("  k=%d px=%d  px+max(442,1346-k)=%d" % (k, px_lower_bound(k), px_lower_bound(k)+max(442,1346-k)))

# ---- (B) 28-orbit db values ----
print("=== (B) 28-orbit db distribution ===")
w4 = []
for t in combinations(range(20), 4):
    m = 0
    for v in t: m |= 1 << v
    w4.append(m)
e_mask = 31
e_tails = [m for m in w4 if (m & e_mask) != 0]
assert len(e_tails) == 3480
dbs = []
for a in range(5):
    for b0 in range(5):
        for c0 in range(5):
            if a + b0 + c0 > 5 or a + b0 < 2 or a + c0 < 2: continue
            for d0 in range(4):
                e0 = 5 - a - b0 - d0
                f0 = 5 - a - c0 - d0
                if e0 < 0 or f0 < 0 or d0 + e0 > 3 or d0 + f0 > 3: continue
                if d0 + e0 + f0 < 4: continue
                if a + b0 + c0 + d0 + e0 + f0 > 20: continue
                x_mask = 0
                for v in range(0, a + b0): x_mask |= 1 << v
                for v in range(5, 5 + d0 + e0): x_mask |= 1 << v
                y_mask = 0
                for v in range(0, a): y_mask |= 1 << v
                for v in range(a + b0, a + b0 + c0): y_mask |= 1 << v
                for v in range(5, 5 + d0): y_mask |= 1 << v
                for v in range(5 + d0 + e0, 5 + d0 + e0 + f0): y_mask |= 1 << v
                if x_mask == y_mask: continue
                db = 0
                for tm in e_tails:
                    if (tm & x_mask) == 0 or (tm & y_mask) == 0: db += 1
                dbs.append(((a,b0,c0,d0,e0,f0), db))
print("orbits:", len(dbs), "(expect 28)")
from collections import Counter
print("db value histogram:", sorted(Counter(db for _, db in dbs).items()))
print("db == 1035 count:", sum(1 for _, db in dbs if db == 1035))
print("min db:", min(db for _, db in dbs))
print("all db values sorted:", sorted(db for _, db in dbs))
