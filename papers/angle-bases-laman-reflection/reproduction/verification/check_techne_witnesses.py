import json, pathlib, random
from fractions import Fraction
import numpy as np
from scipy.optimize import least_squares

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "witnesses" / "l19_witness.json").read_text())

n = D["n"]
edges = [tuple(e) for e in D["edges"]]
p = D["p"]
assert n == 19 and len(edges) == 2*n - 3 == 35

def rational_rank(rows):
    mat = [[Fraction(x) for x in r] for r in rows]
    m = len(mat)
    if m == 0: return 0
    k = len(mat[0]); rk = 0
    for col in range(k):
        piv = next((r for r in range(rk, m) if mat[r][col] != 0), None)
        if piv is None: continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        inv = Fraction(1, 1) / mat[rk][col]
        for r in range(rk + 1, m):
            if mat[r][col] != 0:
                fac = mat[r][col] * inv
                for c in range(col, k):
                    mat[r][c] -= fac * mat[rk][c]
        rk += 1
    return rk

def jacobian_row(i, j, k):
    dx1, dy1 = p[2*i] - p[2*j], p[2*i+1] - p[2*j+1]
    dx2, dy2 = p[2*k] - p[2*j], p[2*k+1] - p[2*j+1]
    d1, d2 = dx1*dx1 + dy1*dy1, dx2*dx2 + dy2*dy2
    assert dx1*dy2 - dy1*dx2 != 0, f"collinear {(i,j,k)}"
    row = [Fraction(0)] * (2*n)
    g1x, g1y = Fraction(-dy1, d1), Fraction(dx1, d1)
    g2x, g2y = Fraction(-dy2, d2), Fraction(dx2, d2)
    row[2*i] += g1x; row[2*i+1] += g1y; row[2*j] -= g1x; row[2*j+1] -= g1y
    row[2*k] -= g2x; row[2*k+1] -= g2y; row[2*j] += g2x; row[2*j+1] += g2y
    return row

edge_set = set(edges)
def check_subset_valid(T_sub):
    for i, j, k in T_sub:
        assert (min(i,j), max(i,j)) in edge_set and (min(j,k), max(j,k)) in edge_set
        assert i < k

iar34 = [tuple(t) for t in D["iar_basis_34"]]
adv36 = [tuple(t) for t in D["adv_gar"]]
cyc55 = [tuple(t) for t in D["cycle_gar_55"]]
check_subset_valid(iar34); check_subset_valid(adv36); check_subset_valid(cyc55)
rk_iar = rational_rank([jacobian_row(*t) for t in iar34])
rk_adv = rational_rank([jacobian_row(*t) for t in adv36])
assert len(iar34) == 34 and rk_iar == 34
assert len(adv36) == 36 and rk_adv == 34

# Run fast analytic-Jacobian adversarial 825-start GAR verification on adv36
p2 = np.array(p, dtype=float).reshape(n, 2)
a0, a1 = 2, 11
d01 = p2[a1] - p2[a0]; u01 = d01 / np.linalg.norm(d01); n01 = np.array([-u01[1], u01[0]])
p_refl = p2.copy()
for v in range(n): p_refl[v] = p2[v] - 2 * np.dot(p2[v] - p2[a0], n01) * n01
free_idx = [v for v in range(n) if v not in (a0, a1)]
v_to_free = {v: k for k, v in enumerate(free_idx)}

def unit(i, j):
    d = p2[j] - p2[i]; return d / np.linalg.norm(d)
targets = np.array([float(np.dot(unit(j, i), unit(j, k))) for i, j, k in adv36])
I_arr = [t[0] for t in adv36]; J_arr = [t[1] for t in adv36]; K_arr = [t[2] for t in adv36]
df = 2 * len(free_idx)

def resid(x):
    q = p2.copy(); q[free_idx] = x.reshape(-1, 2)
    vi = q[I_arr] - q[J_arr]; vk = q[K_arr] - q[J_arr]
    ni = np.linalg.norm(vi, axis=1); nk = np.linalg.norm(vk, axis=1)
    bad = (ni < 1e-9) | (nk < 1e-9)
    c = np.einsum('ij,ij->i', vi, vk) / (np.where(bad, 1.0, ni) * np.where(bad, 1.0, nk))
    return np.where(bad, 10.0, c - targets)

def jac(x):
    q = p2.copy(); q[free_idx] = x.reshape(-1, 2)
    vi = q[I_arr] - q[J_arr]; vk = q[K_arr] - q[J_arr]
    ni = np.linalg.norm(vi, axis=1); nk = np.linalg.norm(vk, axis=1)
    bad = (ni < 1e-9) | (nk < 1e-9)
    ni_s = np.where(bad, 1.0, ni)[:, None]; nk_s = np.where(bad, 1.0, nk)[:, None]
    u = vi / ni_s; w = vk / nk_s
    c = np.einsum('ij,ij->i', u, w)[:, None]
    gi = (w - c * u) / ni_s; gk = (u - c * w) / nk_s
    gi[bad] = 0.0; gk[bad] = 0.0
    J = np.zeros((len(adv36), df))
    for r in range(len(adv36)):
        fi, fj, fk = v_to_free.get(I_arr[r]), v_to_free.get(J_arr[r]), v_to_free.get(K_arr[r])
        if fi is not None: J[r, 2*fi:2*fi+2] += gi[r]
        if fk is not None: J[r, 2*fk:2*fk+2] += gk[r]
        if fj is not None: J[r, 2*fj:2*fj+2] -= (gi[r] + gk[r])
    return J

rng = random.Random(20261127); rng_np = np.random.default_rng(20261127)
starts = []
for u, v in edges:
    duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
    for tv in free_idx:
        q0 = p2.copy(); q0[tv] = p2[tv] - 2 * np.dot(p2[tv] - p2[u], nuv) * nuv
        starts.append(q0[free_idx].ravel())
for _ in range(80):
    u, v = rng.sample(range(n), 2)
    duv = p2[v] - p2[u]; nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
    q0 = p2.copy()
    for w in free_idx:
        if np.dot(p2[w] - p2[u], nuv) > 0: q0[w] = p2[w] - 2 * np.dot(p2[w] - p2[u], nuv) * nuv
    starts.append(q0[free_idx].ravel())
for _ in range(150):
    starts.append(rng_np.normal(0, 50.0, size=df))

for x0 in starts:
    sol = least_squares(resid, x0, jac=jac, ftol=1e-11, xtol=1e-11, gtol=1e-11, max_nfev=150)
    if np.max(np.abs(sol.fun)) < 1e-6:
        q_sol = p2.copy(); q_sol[free_idx] = sol.x.reshape(-1, 2)
        diffs = q_sol[:, None, :] - q_sol[None, :, :]
        if np.min(np.linalg.norm(diffs, axis=2) + np.eye(n) * 1e9) < 1e-3: continue
        assert min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) <= 1e-2, "SPURIOUS ROOT"

print(f"WITNESS_OK L_19 n={n} E={len(edges)} iar={len(iar34)}/34 adv_gar={len(adv36)}/67 Q_rank={rk_adv}/34 adv_starts={len(starts)} ok=True")
