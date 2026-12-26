"""Exact rational bound check — exact rational witness near (0, 999/1000): F^{lambda} < 0 for lambda = 0.97, F^1 >= 0 (lambda*(3) close to 1)."""
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import minimize
n = 3; COMPS = [(c1, c2, n - c1 - c2) for c1 in range(n + 1) for c2 in range(n + 1 - c1)]
def Delta(x, y, z): return sum(x ** i * y ** j * z ** k for i, j, k in COMPS) / len(COMPS) - x * y * z
def parts(a, B):
    return (3 * sum(B[p][p] * B[p][q] ** 2 * Delta(a[p], a[p], a[q]) for p in range(3) for q in range(3) if p != q),
            6 * B[0][1] * B[1][2] * B[2][0] * Delta(a[0], a[1], a[2]))
aQ = [Fr(0), Fr(999, 1000), Fr(1)]; af = [float(x) for x in aQ]; rng = np.random.default_rng(1); best = (0, None)
for _ in range(12):
    f = lambda v: (lambda B: (lambda p, t: t / (p + 1e-18))(*parts(af, B)))((lambda L: L @ L.T / np.trace(L @ L.T))(v.reshape(3, 3)))
    r = minimize(f, rng.normal(size=9), method='Nelder-Mead', options={'maxiter': 5000, 'xatol': 1e-13, 'fatol': 1e-16})
    if r.fun < best[0]: best = (r.fun, r.x)
B = (lambda L: L @ L.T / np.trace(L @ L.T))(best[1].reshape(3, 3)); L = np.linalg.cholesky(B + 1e-13 * np.eye(3))
for den in (10**4, 10**6, 10**8):
    LQ = [[Fr(L[i][j]).limit_denominator(den) for j in range(3)] for i in range(3)]
    BQ = [[sum(LQ[i][k] * LQ[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    P, T = parts(aQ, BQ)
    print(f'den {den}: exact ratio -T/P = {float(-T/P):.9f}; F^0.97 < 0: {P*Fr(97,100)+T < 0}; F^1 >= 0: {P+T >= 0}')
print('L =', [[str(x) for x in r] for r in LQ])
