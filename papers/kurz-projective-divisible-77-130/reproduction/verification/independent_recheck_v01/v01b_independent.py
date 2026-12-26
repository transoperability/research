"""Registration re-check (2026-12-09), written apart from the first verifier.
Projective 16-divisible binary [130,9] code: Pless power moments t=0..3 with B1=B2=0, B3>=0.
Derives the box from the two dual vectors, then enumerates it and solves t=0..2 for (A64,A80,A96)."""
from fractions import Fraction as Fr
from math import comb
from itertools import product
n, k, q = 130, 9, 2
W = list(range(16, 129, 16))
def row(t):   # coefficients of A_w in moment t, and constant term; B3 coefficient
    return [comb(n - w, t) for w in W], q ** (k - t) * comb(n, t) - comb(n, t), (q ** (k - t) if t >= 3 else 0)
rows = [row(t) for t in range(4)]
def combine(u):
    coef = [sum(u[t] * rows[t][0][i] for t in range(4)) for i in range(len(W))]
    rhs = sum(u[t] * rows[t][1] for t in range(4)); b3 = sum(u[t] * rows[t][2] for t in range(4))
    return coef, rhs, b3
box = {}
for u in ([3300, -115, 2, 0], [376200, -16295, 454, -6]):
    coef, rhs, b3 = combine(u)
    # sum coef_w A_w = rhs + b3*B3 ; need coef>=0. If b3 <= 0 then sum coef A <= rhs (B3>=0); if b3>0 the bound needs B3 control.
    print("u", u, "coef", coef, "rhs", rhs, "B3coef", b3)
    if min(coef) < 0 or b3 > 0: print("  cannot bound directly"); continue
    for w, c in zip(W, coef):
        if c > 0:
            b = Fr(rhs, c); box[w] = min(box.get(w, 10**9), int(b)); print("  A_%d <= %s" % (w, b))
print("box", box)
def scan(lim):
    hits = 0; tested = 0
    free = [16, 32, 48, 112, 128]
    for vals in product(*[range(lim[w] + 1) for w in free]):
        tested += 1
        A = dict(zip(free, vals))
        # solve 3x3 for A64, A80, A96 from t=0..2
        M = [[Fr(comb(n - w, t)) for w in (64, 80, 96)] for t in range(3)]
        b = [Fr(rows[t][1] - sum(comb(n - w, t) * A[w] for w in free)) for t in range(3)]
        # Cramer
        def det(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
        D = det(M); sol = []
        for j in range(3):
            Mj = [[(b[i] if c == j else M[i][c]) for c in range(3)] for i in range(3)]
            sol.append(det(Mj) / D)
        if all(s.denominator == 1 and s >= 0 for s in sol):
            nonneg_int = globals().setdefault('NI', [0]); NI[0] += 1
            Afull = dict(A); Afull.update(zip((64, 80, 96), sol))
            # t=3 must give B3 >= 0 integer
            lhs3 = sum(comb(n - w, 3) * Afull[w] for w in W)
            B3 = Fr(lhs3 - rows[3][1], q ** (k - 3))
            if B3 >= 0: hits += 1
    return tested, hits
NI=[0]; print("box_1x (tested, hits with B3>=0)", (R1:=scan(box)), "nonneg integer (A64,A80,A96) solutions", NI[0])
N1=NI[0]
NI=[0]; print("box_2x (tested, hits with B3>=0)", (R2:=scan({16: 2, 32: 5, 48: 15, 112: 3, 128: 1})), "nonneg integer (A64,A80,A96) solutions", NI[0])
import sys
if R1[1] or R2[1] or N1 or NI[0]: print("FAIL: a box admits a nonnegative solution"); sys.exit(1)
print("OK")
