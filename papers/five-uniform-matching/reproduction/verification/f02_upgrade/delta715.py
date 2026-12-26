from math import comb
from functools import lru_cache

@lru_cache(None)
def kk(m, r=15, s=4):
    if m == 0: return 0
    if s == 0: return 1
    a = r
    while comb(a + 1, r) <= m: a += 1
    return comb(a, s) + kk(m - comb(a, r), r - 1, s - 1)

def D(q):
    a = kk(q) + 1; b = kk(q + 1)
    return a if a < b else b

def S_in(n):
    return 0 if n == 0 else 495 + 220 * kk(n, 3, 1) + 66 * kk(n, 3, 2) + 12 * n

def S0_out(n):
    return 0 if n == 0 else 715 + 286 * kk(n, 2, 1) + 78 * n

def build_tables():
    K_tbl = [kk(m) for m in range(1505)]
    D_tbl = [D(q) for q in range(137)]
    KK31 = [kk(g, 3, 1) for g in range(125)]
    KK32 = [kk(g, 3, 2) for g in range(125)]
    Bcore = {}
    for c in (10, 11):
        o = 20 - c; o4 = comb(o, 4)
        c4, c3, c2 = comb(c, 4), comb(c, 3), comb(c, 2)
        max_g_lim = comb(o, 3); o5c3 = comb(o - 5, 3)
        arr = [0, 0]
        for m in range(2, 1505):
            km = K_tbl[m]
            g_max = min(max_g_lim, o5c3 * m)
            best = 10**9
            for g in range(g_max + 1):
                t1 = km - o4 - c * g
                t2 = (c4 + c3 * KK31[g] + c2 * KK32[g]) if g > 0 else 0
                v = t1 if t1 >= t2 else t2
                if v < best: best = v
            arr.append(best)
        Bcore[c] = arr
    B_val = [min(K_tbl[q + x + e] + 1 - e - D_tbl[q] - x for q in range(2, 137) for e in (0, 1)) for x in range(850)]
    PREF = []; cur = 10**9
    for x in range(850):
        if B_val[x] < cur: cur = B_val[x]
        PREF.append(cur)
    Sin_tbl = [S_in(n) for n in range(57)]
    Sout_tbl = [S0_out(n) for n in range(22)]
    I_tbl = [min((K_tbl[m] if K_tbl[m] >= Sin_tbl[n] else Sin_tbl[n]) - 70 - 12 * n
                 for n in range((56 if m >= 56 else m) + 1)) for m in range(1505)]
    return K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl

def scan_x(B, D_tbl, a):
    return min(B[q + x + e] + 1 - e + (a - x if a > x else 0) - D_tbl[q]
               for q in range(2, 137) for x in range(1366) for e in (0, 1))

def make_O_tbl(K_tbl, Sout_tbl, KK32, p_cnt):
    O_tbl = [0, 0]
    for m in range(2, 1505):
        km = K_tbl[m]
        nmax = 21 if m >= 21 else m
        best = 1000000
        for n in range(nmax + 1):
            s0n = Sout_tbl[n]
            gmax = 35 if (m - n) >= 35 else (m - n)
            p_base = -p_cnt * n
            for gg in range(gmax + 1):
                t1 = km - 35 - 13 * gg
                diff_gn = KK32[gg] - n
                t2 = s0n + (66 * diff_gn if diff_gn > 0 else 0)
                val = (t1 if t1 >= t2 else t2) + p_base
                if val < best: best = val
        O_tbl.append(best)
    return O_tbl

K_tbl, D_tbl, Bcore, PREF, Sout_tbl, KK32, I_tbl = build_tables()
# G1 reproduction at 712/713/714
for a in (712, 713, 714):
    i_a = scan_x(I_tbl, D_tbl, a)
    o54_a = scan_x(make_O_tbl(K_tbl, Sout_tbl, KK32, 54), D_tbl, a)
    o55_a = scan_x(make_O_tbl(K_tbl, Sout_tbl, KK32, 55), D_tbl, a)
    o78_a = scan_x(make_O_tbl(K_tbl, Sout_tbl, KK32, 78), D_tbl, a)
    c10_a = scan_x(Bcore[10], D_tbl, a)
    c11_a = scan_x(Bcore[11], D_tbl, a)
    print("a=%d i=%d o54=%d o55=%d o78=%d c10=%d c11=%d th=%d" % (a, i_a, o54_a, o55_a, o78_a, c10_a, c11_a, a + PREF[a]))
print("--- delta=715 shortfall by p_cnt ---")
for p in range(54, 79):
    o = scan_x(make_O_tbl(K_tbl, Sout_tbl, KK32, p), D_tbl, 715)
    print("p=%d O_p(715)=%d  need=+%d" % (p, o, 1 - o if o <= 0 else 0))
