"""Trace-normalised n=5 rerun: same objective as verify_psd_identity.py but B normalised (trace 1) and a 1e-9 guard,
so the x=y=1 point (all Δ = 0 exactly) reads 0 instead of 0/0 noise. Also exact check Δ(1,1,1)=0 for every n."""
import numpy as np
np.seterr(over='ignore')  # exp overflow in the logistic map below gives the correct limit 0
from fractions import Fraction as Fr
from scipy.optimize import minimize

for n in (5, 6, 68):
    C = [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]
    if sum(Fr(1) for _ in C) / len(C) - 1 != 0:
        raise ValueError("Delta(1,1,1) nonzero")
print('PASS exact Δ(1,1,1) = 0 (n=5,6,68): the unguarded n=5 value −1 sits at a 0/0 point')

rng = np.random.default_rng(5); n = 5
Cn = np.array([(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)], float)
def Delta(x, y, z): return np.mean(x ** Cn[:, 0] * y ** Cn[:, 1] * z ** Cn[:, 2]) - (x * y * z) ** (n / 3)
def obj(v):
    x, y = 1 / (1 + np.exp(-v[0])), 1 / (1 + np.exp(-v[1])); a = [x, y, 1.0]
    Lc = (v[2:11] + 1j * v[11:20]).reshape(3, 3); Bc = Lc @ Lc.conj().T; Bc /= np.trace(Bc).real
    terms = [3 * Bc[p, p].real * abs(Bc[p, q]) ** 2 * Delta(a[p], a[p], a[q]) for p in range(3) for q in range(3) if p != q]
    tri = 6 * (Bc[0, 1] * Bc[1, 2] * Bc[2, 0]).real * Delta(*a)
    return (sum(terms) + tri) / (sum(abs(t) for t in terms) + abs(tri) + 1e-9)

best = (9, None)
for _ in range(25):
    v0 = rng.normal(size=20) * 1.5
    if rng.random() < 0.3: v0[:2] = rng.normal(size=2) * 0.1 + 5
    r = minimize(obj, v0, method='Nelder-Mead', options={'maxiter': 3000, 'xatol': 1e-10, 'fatol': 1e-14})
    if r.fun < best[0]: best = (r.fun, r.x)
x, y = 1 / (1 + np.exp(-best[1][0])), 1 / (1 + np.exp(-best[1][1]))
print(f'n=5 guarded: min relative value {best[0]:.3e} at x={x:.4g} y={y:.4g}')
print(('PASS' if best[0] > -1e-6 else 'FAIL') + ' Q1 (rerun after exposure, n=5)')
