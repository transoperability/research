"""Independent cross-check (float, different method): multistart least squares on the angle equations for every W37-GAR set found.
A converged non-similar solution would contradict W37."""
import json, numpy as np
from scipy.optimize import least_squares
from h74_laman import P_ALL
D = json.load(open("out_h74_laman.json"))
rng = np.random.default_rng(1209)
conflicts = 0; checked = 0
for name, rec in D.items():
    if not isinstance(rec, dict) or not rec.get("gar_tree_set"): continue
    n = int(name[1]); T = [tuple(t) for t in rec["gar_tree_set"]["T"]]
    P = np.array(P_ALL[:n], float)
    def cosv(X, t):
        i, j, k = t; a = X[i] - X[j]; b = X[k] - X[j]
        return a @ b / np.linalg.norm(a) / np.linalg.norm(b)
    target = np.array([cosv(P, t) for t in T])
    def full(z):
        return np.vstack([P[:2], z.reshape(n - 2, 2)])
    def res(z):
        return np.array([cosv(full(z), t) for t in T]) - target
    refl = P.copy(); refl[:, 1] = -refl[:, 1]  # p0,p1 on x-axis? not in general -> compare by distances
    def similar(X):
        d = lambda Y: np.array([np.linalg.norm(Y[i] - Y[j]) for i in range(n) for j in range(i + 1, n)])
        a, b = d(X), d(P); return np.allclose(a / a.max(), b / b.max(), atol=1e-6)
    sols = 0
    for s in range(400):
        z0 = rng.uniform(-100, 100, 2 * (n - 2))
        r = least_squares(res, z0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=2000)
        X = full(r.x)
        if np.max(np.abs(r.fun)) < 1e-11 and min(np.linalg.norm(X[a] - X[b]) for a in range(n) for b in range(a + 1, n)) > 1e-6:
            sols += 1
            if not similar(X): conflicts += 1; print("CONFLICT", name, X.tolist())
    checked += 1
    print(name, "converged", sols, "/400, all similar" if conflicts == 0 else "")
print("checked sets", checked, "conflicts", conflicts)
