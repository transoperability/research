"""Higher-dimensional PSD search — (E_{n,3}) for d=4,5 by direct word average (Lemma 3), numeric min over complex PSD B; guarded normalisation."""
import numpy as np, itertools
from scipy.optimize import minimize
def comps(n): return [(c1, c2, n - c1 - c2) for c1 in range(n + 1) for c2 in range(n + 1 - c1)]
def make(d, n):
    C = comps(n)
    def gap(a, B):
        Ap = lambda e: np.diag(a ** e)
        avg = np.mean([np.trace(Ap(c1) @ B @ Ap(c2) @ B @ Ap(c3) @ B).real for c1, c2, c3 in C])
        M = np.diag(a ** (n / 3)) @ B; ev = np.trace(M @ M @ M).real
        return avg - ev, avg + abs(ev)
    def obj(v):
        a = 1 / (1 + np.exp(-np.clip(v[:d], -50, 50))); a = a / a.max()
        L = (v[d:d + d * d] + 1j * v[d + d * d:]).reshape(d, d); B = L @ L.conj().T; B = B / np.trace(B).real
        g, s = gap(a, B)
        return g / (s + 1e-6)  # guard: degenerate points (all eigenvalues equal) give ~0, not noise
    return obj, gap
rng = np.random.default_rng(4); out = {}
for d, n, budget in ((4, 3, 12), (4, 4, 12), (5, 3, 14)):
    obj, gap = make(d, n); best = (9, None)
    for _ in range(8):
        r = minimize(obj, rng.normal(size=d + 2 * d * d) * 1.5, method='L-BFGS-B', options={'maxiter': 400})
        if r.fun < best[0]: best = (r.fun, r.x)
    out[(d, n)] = best
    print(f'd={d} n={n} m=3: min relative gap {best[0]:.3e}', flush=True)
neg = {k: v[0] for k, v in out.items() if v[0] < -1e-6}
print('R1/R2 verdict:', 'E holds numerically' if not neg else f'NEGATIVE found {neg}')
