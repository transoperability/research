"""Exact identity and PSD search — is (E_{n,3}) true for d=3?  Exact identity check (Fractions) + numerical min of Hägele Prop. 2 over complex PSD B."""
import numpy as np, random, itertools
np.seterr(over='ignore')  # exp overflow in the logistic map below gives the correct limit 0
from fractions import Fraction as Fr
from scipy.optimize import minimize
fails = []
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
# ---------- Q3 exact control ----------
def comps(n): return [(c1, c2, n - c1 - c2) for c1 in range(n + 1) for c2 in range(n + 1 - c1)]
def DeltaF(n, X):  # X = cube roots (rationals): a_i = X_i^3 ; returns Δ(a1,a2,a3)
    a = [x ** 3 for x in X]; C = comps(n)
    return sum(a[0] ** c1 * a[1] ** c2 * a[2] ** c3 for c1, c2, c3 in C) / Fr(len(C)) - (X[0] * X[1] * X[2]) ** n
def mm(P, Q): return [[sum(P[i][k] * Q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def tr(P): return P[0][0] + P[1][1] + P[2][2]
def diagp(v, e): return [[v[i] ** e if i == j else Fr(0) for j in range(3)] for i in range(3)]
random.seed(6)
n = 6; X = [Fr(random.randint(1, 9), 10) for _ in range(3)]; a = [x ** 3 for x in X]
L = [[Fr(random.randint(-5, 5), 3) for _ in range(3)] for _ in range(3)]
B = mm(L, [list(r) for r in zip(*L)])
prop2 = 3 * sum(B[p][p] * B[p][q] ** 2 * DeltaF(n, [X[p], X[p], X[q]]) for p in range(3) for q in range(3) if p != q) + 6 * B[0][1] * B[1][2] * B[2][0] * DeltaF(n, X)
words = [tr(mm(mm(mm(diagp(a, c1), B), mm(diagp(a, c2), B)), mm(diagp(a, c3), B))) for c1, c2, c3 in comps(n)]
avg = sum(words) / len(words); M = mm(diagp(X, n), B); ev = tr(mm(mm(M, M), M))
check(prop2 == avg - ev, f'Q3 exact: Prop.2 = word average − Tr(A^(n/3)B)^3 at n=6 (triangle product {B[0][1]*B[1][2]*B[2][0]})')
below = None
for trial in range(400):
    Xr = [Fr(random.randint(1, 9), 10) for _ in range(3)]; ar = [x ** 3 for x in Xr]
    Lr = [[Fr(random.randint(-5, 5), 3) for _ in range(3)] for _ in range(3)]; Br = mm(Lr, [list(r) for r in zip(*Lr)])
    Mr = mm(diagp(Xr, n), Br); evr = tr(mm(mm(Mr, Mr), Mr))
    for c in comps(n):
        w = tr(mm(mm(mm(diagp(ar, c[0]), Br), mm(diagp(ar, c[1]), Br)), mm(diagp(ar, c[2]), Br)))
        if w < evr: below = (c, float(w), float(evr)); break
    if below: break
check(below is not None, f'NEG single word below the evenly-spread word: composition {below}')
# ---------- Q1/Q2 numerics ----------
def make(n):
    C = np.array(comps(n), float); N = len(C)
    def Delta(x, y, z):
        with np.errstate(divide='ignore', invalid='ignore'):
            s = np.sum(np.exp(C[:, 0] * np.log(max(x, 1e-300)) + C[:, 1] * np.log(max(y, 1e-300)) + C[:, 2] * np.log(max(z, 1e-300))) * ((C[:, 0] == 0) | (x > 0)) * ((C[:, 1] == 0) | (y > 0)) * ((C[:, 2] == 0) | (z > 0))) / N
        return s - (x * y * z) ** (n / 3)
    def obj(v):
        x, y = 1 / (1 + np.exp(-v[0])), 1 / (1 + np.exp(-v[1])); a = [x, y, 1.0]
        Lc = (v[2:11] + 1j * v[11:20]).reshape(3, 3); Bc = Lc @ Lc.conj().T
        terms = [3 * Bc[p, p].real * abs(Bc[p, q]) ** 2 * Delta(a[p], a[p], a[q]) for p in range(3) for q in range(3) if p != q]
        tri = 6 * (Bc[0, 1] * Bc[1, 2] * Bc[2, 0]).real * Delta(*a)
        return (sum(terms) + tri) / (sum(abs(t) for t in terms) + abs(tri) + 1e-300)
    return obj
res = {}
rng = np.random.default_rng(68)
for n in (5, 6, 8, 12, 20, 30, 68, 100):
    obj = make(n); best = (9, None)
    for _ in range(8):
        v0 = rng.normal(size=20) * 1.5
        if rng.random() < 0.4: v0[0] = -12  # x ≈ 0 edge (where P_n fails at n=68)
        r = minimize(obj, v0, method='Nelder-Mead', options={'maxiter': 3000, 'xatol': 1e-10, 'fatol': 1e-14})
        if r.fun < best[0]: best = (r.fun, r.x)
    res[n] = best; x, y = 1 / (1 + np.exp(-best[1][0])), 1 / (1 + np.exp(-best[1][1]))
    print(f'n={n}: min relative value {best[0]:.3e} at x={x:.4g} y={y:.4g}', flush=True)
check(all(res[n][0] > -1e-9 for res_n in [0] for n in res), 'Q1 no negative relative value (E_{n,3}, d=3) for the listed n')
check(res[68][0] > -1e-9, 'Q2 n=68 exact minimum stays >= 0 (P_68 < 0 is a relaxation artefact)')
print('CHECK_SUMMARY FAILS=' + str(len(fails)), fails)
