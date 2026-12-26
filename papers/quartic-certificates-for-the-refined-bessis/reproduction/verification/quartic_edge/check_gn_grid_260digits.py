"""260-digit precision check — Hägele 2611.00129: sign of G_n (Lemma 5 condition) vs P_n (Lemma 6 condition) on 0<=x<=y<1, 40-digit mpmath."""
# rerun after exposure (01:3x): run.log at 40 digits put G_68, P_68 at 1e-42/1e-102 = below working precision; same code at 260 digits.
import mpmath as mp
mp.mp.dps = 260; fails = []
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
def Delta(n, a, b, c):
    hm, s, bp, ap = mp.mpf(0), mp.mpf(0), mp.mpf(1), mp.mpf(1)
    hs = []
    for m in range(n + 1):           # h_m(b,c) = c h_{m-1} + b^m
        hm = c * hm + bp; bp *= b; hs.append(hm)
    for i in range(n + 1): s += ap * hs[n - i]; ap *= a
    return s / ((n + 1) * (n + 2) // 2) - (a * b * c) ** (mp.mpf(n) / 3)
def GP(n, x, y):
    x, y, one = mp.mpf(x), mp.mpf(y), mp.mpf(1)
    dx, dy, D0 = Delta(n, x, x, one), Delta(n, y, y, one), Delta(n, x, y, one)
    q1 = Delta(n, y, y, x) * Delta(n, one, one, x); q2 = Delta(n, x, x, y) * Delta(n, one, one, y)
    S1, S2, S3 = mp.sqrt(max(q1, 0)), mp.sqrt(max(q2, 0)), mp.sqrt(max(dx * dy, 0))
    G = S1 + S2 + S3 - D0
    Q = q1 + q2; Dd = D0 ** 2 - dx * dy; T = D0 * (dx + dy) + 2 * dx * dy
    P = Q * T ** 2 - Dd ** 2 * (dx + dy) ** 2
    return G, G / (S1 + S2 + S3 + D0), P
# negative control first (S3): Hägele's own G_n identity: G_n = 0 when x = y
g0 = GP(6, mp.mpf(1) / 3, mp.mpf(1) / 3)[0]
check(abs(g0) < mp.mpf(10) ** -30, f'control: G_6(1/3,1/3,1) = 0 (Hägele: vanishes when two entries coincide) |G|={mp.nstr(abs(g0),3)}')
ys = [mp.mpf(k) / 30 for k in range(1, 30)] + [mp.mpf('0.99'), mp.mpf('0.999')]
out = {}
for n in (5, 6, 8, 12, 20, 30, 50, 68, 100):
    gmin, pmin, edge_neg = (9, None), (mp.inf, None), []
    for y in ys:
        for x in [mp.mpf(0)] + [mp.mpf(j) / 30 for j in range(1, 30) if mp.mpf(j) / 30 < y]:
            G, Gr, P = GP(n, x, y)
            if Gr < gmin[0]: gmin = (Gr, (x, y))
            if P < pmin[0]: pmin = (P, (x, y))
            if x == 0 and P < 0: edge_neg.append(float(y))
    out[n] = (gmin, pmin, edge_neg)
    print(f'n={n}: min G_n/scale {mp.nstr(gmin[0],4)} at (x,y)=({mp.nstr(gmin[1][0],3)},{mp.nstr(gmin[1][1],3)}); '
          f'min P_n {mp.nstr(pmin[0],4)} at ({mp.nstr(pmin[1][0],3)},{mp.nstr(pmin[1][1],3)}); x=0 edge P<0 at {len(edge_neg)} y (first {edge_neg[:1]})', flush=True)
e68 = [GP(68, 0, y)[1] for y in ys]
check(all(g > 0 for g in e68), f'S1 G_68(0,y,1) > 0 for all {len(ys)} sample y (min rel {mp.nstr(min(e68),4)})')
check(all(out[n][0][0] >= -mp.mpf(10) ** -240 for n in out), 'S2 G_n >= 0 on the grid for every n tested: ' + str(sorted(out)))
check(68 in out and len(out[68][2]) > 0, 'S3a negative control reproduces P_68(0,y) < 0 (sextic failure point)')
check(out[5][1][0] >= 0, 'S3b P_5 >= 0 on the grid')
print('first n with P_n<0 on grid:', [n for n in out if out[n][1][0] < 0][:1])
print(f'CHECK_SUMMARY FAILS={len(fails)} {fails}')
