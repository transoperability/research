import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from delta715_defs import *

K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl = build_tables()

def O_at(K_tbl, Sout_tbl, KK32, p_cnt, m):
    km = K_tbl[m]
    nmax = 21 if m >= 21 else m
    best = 1000000; arg = None
    for n in range(nmax + 1):
        s0n = Sout_tbl[n]
        gmax = 35 if (m - n) >= 35 else (m - n)
        p_base = -p_cnt * n
        for gg in range(gmax + 1):
            t1 = km - 35 - 13 * gg
            diff_gn = KK32[gg] - n
            t2 = s0n + (66 * diff_gn if diff_gn > 0 else 0)
            val = (t1 if t1 >= t2 else t2) + p_base
            if val < best: best = val; arg = (n, gg, t1, t2)
    return best, arg

for p in (55, 56, 57, 60, 70, 78):
    O = make_O_tbl(K_tbl, Sout_tbl, KK32, p)
    best = 10**9; argx = None
    for q in range(2, 137):
        for x in range(1366):
            for e in (0, 1):
                v = O[q + x + e] + 1 - e + (715 - x if 715 > x else 0) - D_tbl[q]
                if v < best: best = v; argx = (q, x, e)
    q, x, e = argx; m = q + x + e
    oval, oarg = O_at(K_tbl, Sout_tbl, KK32, p, m)
    print("p=%d scan=%d at (q=%d,x=%d,e=%d) m=%d | O[m]=%d at (n=%d,gg=%d,t1=%d,t2=%d) | D[q]=%d K[m]=%d" % (
        p, best, q, x, e, m, oval, oarg[0], oarg[1], oarg[2], oarg[3], D_tbl[q], K_tbl[m]))
