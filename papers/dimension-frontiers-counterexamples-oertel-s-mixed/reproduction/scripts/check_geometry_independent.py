# Independent check: exact triangle-piece fractions by polygon clipping (Fractions),
# the d=4 (n=16) mass numbers, the d<=3 no-go inequality over many skews, and the row certificates.
# Note: float() outputs are for display only; all pass/fail checks use exact Fraction arithmetic.
import math
import sys
from fractions import Fraction as F

all_ok = True

def record(cond, label):
    global all_ok
    if not cond:
        all_ok = False
        sys.stderr.write(f"FAIL: {label}\n")

def clip(poly, f):  # keep f(p) >= 0 ; f linear in (x1,x2,x3)
    out = []
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = f(P), f(Q)
        if fp >= 0:
            out.append(P)
        if (fp > 0 and fq < 0) or (fp < 0 and fq > 0):
            s = fp / (fp - fq)
            out.append(tuple(P[k] + s * (Q[k] - P[k]) for k in range(3)))
    return out

def area_frac(poly):  # fraction of the face triangle, using (x2,x3) coords; full triangle area 1/2
    if len(poly) < 3:
        return F(0)
    a = F(0)
    for i in range(len(poly)):
        P, Q = poly[i], poly[(i + 1) % len(poly)]
        a += P[1] * Q[2] - Q[1] * P[2]
    return abs(a) / 2 / F(1, 2)

def pieces(a, b):
    g = [lambda x, j=j: (a + b) * x[j] - a * x[(j + 1) % 3] - b * x[(j + 2) % 3] for j in range(3)]
    tri = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))]
    p = area_frac(clip(tri, g[0]))
    T = clip(clip(tri, lambda x: -g[1](x)), lambda x: -g[2](x))
    U = clip(T, lambda x: x[2] - x[1])
    return p, area_frac(T), area_frac(U)

p, t, u = pieces(2, 1)
print("paper lambda=2 (units 60):", p * 60, t * 60, u * 60)
record((p * 60, t * 60, u * 60) == (27, 13, 8), "lambda=2 units")

p, t, u = pieces(3, 2)
print("lambda=3/2 (units 168):", p * 168, t * 168, u * 168)
record((p * 168, t * 168, u * 168) == (75, 37, 21), "lambda=3/2 units")

ok = True
for a in range(1, 25):
    for b in range(1, 25):
        P, Tt, Uu = pieces(a, b)
        ok &= (
            P == F((a + b) ** 2, (2 * a + b) * (a + 2 * b))
            and Uu == F(a, 3 * (2 * a + b))
            and Tt == F(a, 3 * (2 * a + b)) + F(b, 3 * (a + 2 * b))
        )
print("report p,u,t formulas match clipping for a,b in 1..24:", ok)
record(ok, "p,u,t formula check")

G = lambda d: F(d, d + 1) ** d
mn = min(((3 * pieces(a, b)[0] - 1) / pieces(a, b)[2]) ** 2 for a in range(1, 40) for b in range(1, 40))
print("min ((3p-1)/u)^2 over grid:", float(mn), ">= 27/4:", mn >= F(27, 4))
record(mn >= F(27, 4), "barrier min >= 27/4")

for d in (2, 3, 4):
    print("d", d, "(2^d(3G_d-1))^2 =", float((2 ** d * (3 * G(d) - 1)) ** 2))

# d=4, n=16 witness
A = 21 * 13 ** 4
Bm = 168 * 7 ** 4
P4 = 75 * 7 ** 4
L = 1770 * 37
surp4 = Bm + 3 * L - A
hs_ok = (P4 + L) < G(4) * A
print("d4: A", A, "origin", Bm, "P", P4, "L", L, "surplus", surp4, "halfspace ok", hs_ok, "m<=C(14,5)", 1770 <= 2002)
record(surp4 > 0 and hs_ok and 1770 <= 2002, "d=4 witness")

wc = sum(1 for m in range(1 << 10) if 2 * (m & 1) + bin(m >> 1).count("1") == 4)
print("C(14,5)=", math.comb(14, 5), "; weighted count w=(2,1^9), w.y=4:", wc)
record(math.comb(14, 5) == 2002 and wc == 162, "group counts")

# row certificates n=12 (MT=5994) and n=13 (MT=12210)
rows = [
    (6, 6, 301, F(887, 20), F(389641, 250000), 5994),
    (7, 7, 326, 53, F(37, 25), 5994),
    (8, 9, 359, 64, F(143, 100), 5994),
    (10, 15, 416, 83, F(337, 250), 5994),
    (16, 35, 488, 107, F(61, 50), 5994),
    (36, 239, 548, 127, F(11, 10), 5994),
    (240, None, 680, 175, F(5073, 5000), 5994),
    (296, None, 919, 263, F(20257, 20000), 12210),
]
for d0, d1, A, L, r, MT in rows:
    surplus = 168 + 3 * L - A
    # strict inequality for tail rows: 193*(75+L) < 71*A
    c1 = (75 + L) <= G(d1) * A if d1 else 193 * (75 + L) < 71 * A
    c2 = A < 21 * r ** d0 and L < MT * (2 - r) ** d0
    c3 = A > 21 and L < MT
    print("row d0", d0, "d1", d1, "surplus", surplus, "depth-ok", c1, "scale-ok", c2, "bounds-ok", c3)
    record(surplus > 0 and c1 and c2 and c3, f"row d0={d0}")

eb = sum(F(1, math.factorial(k)) for k in range(9)) + F(1, 8 * 40320) < F(193, 71)
print("e<193/71:", eb)
record(eb, "e < 193/71")

print("1/e thresholds:", (4096 * 680) // (13 * 2) + 1, "-> need 2d-1 >", F(4096 * 680, 13), "; n13:", F(8192 * 919, 38))
if not all_ok:
    sys.exit(1)
