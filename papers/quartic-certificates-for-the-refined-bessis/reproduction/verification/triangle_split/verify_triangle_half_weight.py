"""Exact rational check — lambda*(n=3): sup over (a, 3x3 PSD B) of -6 T Δ123 / (3 Σ B_pp B_pq^2 Δ_ppq); exact rational witness for F^{1/2} < 0."""
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import minimize
fails = []
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
n = 3
COMPS = [(c1, c2, n - c1 - c2) for c1 in range(n + 1) for c2 in range(n + 1 - c1)]
def Delta(x, y, z): return sum(x ** i * y ** j * z ** k for i, j, k in COMPS) / len(COMPS) - x * y * z   # n=3: (xyz)^{n/3}=xyz
def parts(a, B):
    pairs = 3 * sum(B[p][p] * B[p][q] ** 2 * Delta(a[p], a[p], a[q]) for p in range(3) for q in range(3) if p != q)
    tri = 6 * B[0][1] * B[1][2] * B[2][0] * Delta(a[0], a[1], a[2])
    return pairs, tri
def unpackB(v):
    L = v.reshape(3, 3); B = L @ L.T; return B / np.trace(B)
GRID = [i / 20 for i in range(0, 21)]
rng = np.random.default_rng(3); best = (0, None, None)
# rerun after exposure (run_degenerate_00.log hit the 0/0 point a=(1,1,1)): a on a grid with |a_i-a_j| >= 0.05, B only optimised
for x in GRID:
    for y in GRID:
        if min(abs(x - y), abs(x - 1), abs(y - 1)) < 0.05 or x > y: continue
        a = [x, y, 1.0]
        f = lambda v: (lambda B: (lambda p, t: t / (p + 1e-15))(*parts(a, B)))(unpackB(v))
        for _ in range(3):
            r = minimize(f, rng.normal(size=9), method='Nelder-Mead', options={'maxiter': 2500, 'xatol': 1e-11, 'fatol': 1e-14})
            if r.fun < best[0]: best = (r.fun, a, r.x)
lam = -best[0]; a, B = best[1], unpackB(best[2])
print(f'lambda*(3) numeric ~ {lam:.6f} at a=({a[0]:.4f},{a[1]:.4f},1), B diag {np.diag(B).round(4)}')
w, V = np.linalg.eigh(B); print('B eigenvalues', w.round(6), ' correlations', [round(B[i][j] / np.sqrt(B[i][i] * B[j][j]), 4) for i, j in ((0, 1), (1, 2), (0, 2))])
check(0.5 < lam < 1, 'W2 numeric 1/2 < lambda*(3) < 1')
# exact rational witness
L = np.linalg.cholesky(B + 1e-12 * np.eye(3)); LQ = [[Fr(L[i][j]).limit_denominator(1000) for j in range(3)] for i in range(3)]
BQ = [[sum(LQ[i][k] * LQ[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
aQ = [Fr(a[0]).limit_denominator(1000), Fr(a[1]).limit_denominator(1000), Fr(1)]
P, T = parts(aQ, BQ)
half, full = P / 2 + T, P + T
print('witness a =', [str(x) for x in aQ]); print('witness L =', [[str(x) for x in r] for r in LQ])
print('exact F^{1/2} =', half, '=', float(half)); print('exact F^1 =', full, '=', float(full), '; ratio -T/P =', float(-T / P))
check(half < 0, 'W1 exact: half-weight triangle form F^{1/2} < 0 at a rational PSD witness (B = L L^T)')
check(full >= 0, 'W3a exact: same witness F^1 >= 0 (Hägele n=3, d=3)')
# W3b full d=4 word-average check at a genuinely 4x4 coupling: embed witness, add 4th index with small rational coupling
a4 = aQ + [Fr(1, 2)]; L4 = [r + [Fr(0)] for r in LQ] + [[Fr(1, 7), Fr(-1, 9), Fr(1, 11), Fr(1, 3)]]
B4 = [[sum(L4[i][k] * L4[j][k] for k in range(4)) for j in range(4)] for i in range(4)]
def mm(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def dg(e): return [[a4[i] ** e if i == j else Fr(0) for j in range(4)] for i in range(4)]
tr = lambda X: sum(X[i][i] for i in range(4))
avg = sum(tr(mm(mm(mm(dg(c1), B4), mm(dg(c2), B4)), mm(dg(c3), B4))) for c1, c2, c3 in COMPS) / len(COMPS)
AB = mm(dg(1), B4); ev = tr(mm(mm(AB, AB), AB))
check(avg - ev >= 0, f'W3b exact: d=4 (E_33) at the coupled 4x4 extension: avg - Tr(AB)^3 = {float(avg-ev):.3e} >= 0')
# negative control on the checker: lambda just above lambda* must be >= 0 at the witness, lambda just below 1/2 obviously < 0
check(P * Fr(lam + 1e-3).limit_denominator(10**6) + T >= 0, 'control: F^{lambda*+1e-3} >= 0 at the witness')
print(f'CHECK_SUMMARY FAILS={len(fails)} {fails}')
