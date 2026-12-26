"""Numerical profile of lambda*(3): does the ratio rise toward 1 as y -> 1 on x=0 ?  lambda* numeric profile."""
import numpy as np
from scipy.optimize import minimize
n = 3; COMPS = [(c1, c2, n - c1 - c2) for c1 in range(n + 1) for c2 in range(n + 1 - c1)]
def Delta(x, y, z): return sum(x ** i * y ** j * z ** k for i, j, k in COMPS) / len(COMPS) - x * y * z
rng = np.random.default_rng(9)
for x, y in [(0, .95), (0, .98), (0, .99), (0, .995), (0, .999), (.2, .99), (.5, .99), (0, .5), (.3, .6)]:
    a = [x, y, 1.0]
    def f(v):
        L = v.reshape(3, 3); B = L @ L.T; B /= np.trace(B)
        p = 3 * sum(B[p_][p_] * B[p_][q] ** 2 * Delta(a[p_], a[p_], a[q]) for p_ in range(3) for q in range(3) if p_ != q)
        return 6 * B[0][1] * B[1][2] * B[2][0] * Delta(*a) / (p + 1e-18)
    b = min(minimize(f, rng.normal(size=9), method='Nelder-Mead', options={'maxiter': 4000, 'xatol': 1e-12, 'fatol': 1e-15}).fun for _ in range(8))
    print(f'(x,y)=({x},{y}): ratio sup ~ {-b:.6f}', flush=True)
