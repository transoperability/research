# Independent re-implementation of Sortie 238 px_lower_bound + k>=836 checks
# (from verify_flagship02_erdos_23pt_cost1365.py, read 2026-12-18)
from math import comb
def shadow(n, a, b):
    if n == 0: return 0
    if b == 0: return 1
    x = a
    while comb(x + 1, a) <= n: x += 1
    return comb(x, b) + shadow(n - comb(x, a), a - 1, b - 1)
def max_7_from_4(m):
    lo, hi = 0, comb(15, 7)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if shadow(mid, 7, 4) <= m: lo = mid
        else: hi = mid - 1
    return lo
def px_lower_bound(k):
    d8 = max_7_from_4(1365 - k)
    live8 = 6435 - d8
    px = 330
    while 330 * px < 70 * live8: px += 1
    return px
# boundary values claimed by Sortie 238
claims = {144: 441, 145: 459, 199: 539, 200: 551, 232: 593, 487: 923, 718: 1141, 778: 1180, 788: 1186}
ok = True
for k, v in claims.items():
    got = px_lower_bound(k)
    print("k=%d px=%d claim=%d %s" % (k, got, v, "OK" if got == v else "MISMATCH"))
    ok = ok and got == v
# k>=836 regime: min px over [836,1156] must be exactly 1197; all >= 1197
mn = min(px_lower_bound(k) for k in range(836, 1156))
argmin = [k for k in range(836, 1156) if px_lower_bound(k) == mn]
print("min px over k in [836,1156] =", mn, "attained at k =", argmin[:10], "n_argmin =", len(argmin))
print("all >= 1197:", all(px_lower_bound(k) >= 1197 for k in range(836, 1156)))
# NEGCTRL: k=835 falls below 1197 (pure KK without 330 cap)
d8_neg = max_7_from_4(1365 - 835)
print("NEGCTRL k=835: 70*(6435-d8)=%d <= 330*1196=%d ? %s" % (70*(6435-d8_neg), 330*1196, 70*(6435-d8_neg) <= 330*1196))
# the closure arithmetic
print("1197+364 > 1364 ?", 1197+364 > 1364, "| 1364-1197 =", 1364-1197, "< 364 ?", 1364-1197 < 364)
