import json
import pathlib
import random
from fractions import Fraction
import numpy as np
from scipy.optimize import least_squares

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "witnesses" / "l19_witness.json").read_text())
CE = json.loads((ROOT / "witnesses" / "s36_counterexample.json").read_text())

n = D["n"]
edges = [tuple(e) for e in D["edges"]]
p = D["p"]
assert n == 19 and len(edges) == 2 * n - 3 == 35


def rational_rank(rows):
    mat = [[Fraction(x) for x in r] for r in rows]
    m = len(mat)
    if m == 0:
        return 0
    k = len(mat[0])
    rk = 0
    for col in range(k):
        piv = next((r for r in range(rk, m) if mat[r][col] != 0), None)
        if piv is None:
            continue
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
    dx1, dy1 = p[2 * i] - p[2 * j], p[2 * i + 1] - p[2 * j + 1]
    dx2, dy2 = p[2 * k] - p[2 * j], p[2 * k + 1] - p[2 * j + 1]
    d1, d2 = dx1 * dx1 + dy1 * dy1, dx2 * dx2 + dy2 * dy2
    assert dx1 * dy2 - dy1 * dx2 != 0, f"collinear {(i, j, k)}"
    row = [Fraction(0)] * (2 * n)
    g1x, g1y = Fraction(-dy1, d1), Fraction(dx1, d1)
    g2x, g2y = Fraction(-dy2, d2), Fraction(dx2, d2)
    row[2 * i] += g1x
    row[2 * i + 1] += g1y
    row[2 * j] -= g1x
    row[2 * j + 1] -= g1y
    row[2 * k] -= g2x
    row[2 * k + 1] -= g2y
    row[2 * j] += g2x
    row[2 * j + 1] += g2y
    return row


edge_set = set(edges)


def check_subset_valid(T_sub):
    for i, j, k in T_sub:
        assert (min(i, j), max(i, j)) in edge_set and (min(j, k), max(j, k)) in edge_set
        assert i < k


iar34 = [tuple(t) for t in D["iar_basis_34"]]
adv36 = [tuple(t) for t in D["adv_gar"]]
cyc55 = [tuple(t) for t in D["cycle_gar_55"]]
s36_alt = [t if t != (12, 13, 15) else (12, 13, 14) for t in adv36]
assert len(set(s36_alt)) == 36
check_subset_valid(iar34)
check_subset_valid(adv36)
check_subset_valid(cyc55)
check_subset_valid(s36_alt)

rk_iar = rational_rank([jacobian_row(*t) for t in iar34])
rk_adv = rational_rank([jacobian_row(*t) for t in adv36])
rk_s36_alt = rational_rank([jacobian_row(*t) for t in s36_alt])
assert len(iar34) == 34 and rk_iar == 34
assert len(adv36) == 36 and rk_adv == 34
assert len(s36_alt) == 36 and rk_s36_alt == 34

# 1. Exact Q-rational non-similar placement Q matching all 36 cosines of S36_alt ((12,13,14))
P0 = [(Fraction(p[2 * i]), Fraction(p[2 * i + 1])) for i in range(n)]
Q = [(Fraction(x), Fraction(y)) for x, y in CE["Q_rational"]]
assert Q[2] == P0[2] and Q[11] == P0[11]
assert len(set(Q)) == 19
f_edge = tuple(CE["flipped_edge"])
f_dir = (Fraction(CE["flipped_direction"][0]), Fraction(CE["flipped_direction"][1]))
for i, j in edges:
    dx, dy = f_dir if (i, j) == f_edge else (P0[j][0] - P0[i][0], P0[j][1] - P0[i][1])
    qx, qy = Q[j][0] - Q[i][0], Q[j][1] - Q[i][1]
    assert qx * dy == qy * dx and (qx * dx + qy * dy) > 0, f"edge dir mismatch {(i, j)}"


def signed_cos2(pts, i, j, k):
    x1, y1 = pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]
    x2, y2 = pts[k][0] - pts[j][0], pts[k][1] - pts[j][1]
    dt = x1 * x2 + y1 * y2
    s = 1 if dt > 0 else (-1 if dt < 0 else 0)
    return (s, dt * dt / ((x1 * x1 + y1 * y1) * (x2 * x2 + y2 * y2)))


assert all(signed_cos2(Q, *t) == signed_cos2(P0, *t) for t in s36_alt)
assert signed_cos2(Q, 12, 13, 15) != signed_cos2(P0, 12, 13, 15)

# Exhaustive check over all 98 admissible triples T_G of L_19 and an explicit external separator
all_triples = []
for j in range(n):
    nbrs = sorted([u for u in range(n) if u != j and (min(u, j), max(u, j)) in edge_set])
    for idx1 in range(len(nbrs)):
        for idx2 in range(idx1 + 1, len(nbrs)):
            all_triples.append((nbrs[idx1], j, nbrs[idx2]))
assert len(all_triples) == 98
check_subset_valid(all_triples)

diff_triples = [t for t in all_triples if signed_cos2(Q, *t) != signed_cos2(P0, *t)]
expected_diff = [(6, 13, 15), (11, 15, 13), (12, 13, 15), (13, 15, 16), (13, 15, 17)]
assert sorted(diff_triples) == expected_diff

extra_sep = (6, 13, 15)
assert extra_sep in all_triples and extra_sep not in adv36 and extra_sep not in s36_alt
sc_p_extra = signed_cos2(P0, *extra_sep)
sc_q_extra = signed_cos2(Q, *extra_sep)
assert sc_p_extra == (1, Fraction(646379776, 1564287985))
assert sc_q_extra == (1, Fraction(20468692692807921, 51485674814974465))
assert sc_p_extra != sc_q_extra

Lx, Ly = P0[11][0] - P0[2][0], P0[11][1] - P0[2][1]
L2 = Lx * Lx + Ly * Ly


def refl_p(pt):
    rx, ry = pt[0] - P0[2][0], pt[1] - P0[2][1]
    dotL = Fraction(2) * (rx * Lx + ry * Ly) / L2
    return (P0[2][0] + dotL * Lx - rx, P0[2][1] + dotL * Ly - ry)


assert Q != P0 and Q != [refl_p(pt) for pt in P0]

# 2. Per-family multi-start numerical check for adv_gar (with (12,13,15)) and single-start check on s36_alt
p2 = np.array(p, dtype=float).reshape(n, 2)
a0, a1 = 2, 11
d01 = p2[a1] - p2[a0]
u01 = d01 / np.linalg.norm(d01)
n01 = np.array([-u01[1], u01[0]])
p_refl = p2.copy()
for v in range(n):
    p_refl[v] = p2[v] - 2 * np.dot(p2[v] - p2[a0], n01) * n01
free_idx = [v for v in range(n) if v not in (a0, a1)]
v_to_free = {v: k for k, v in enumerate(free_idx)}


def unit(i, j):
    d = p2[j] - p2[i]
    return d / np.linalg.norm(d)


def run_multistart(T_sub):
    targets = np.array([float(np.dot(unit(j, i), unit(j, k))) for i, j, k in T_sub])
    I_arr = [t[0] for t in T_sub]
    J_arr = [t[1] for t in T_sub]
    K_arr = [t[2] for t in T_sub]
    df = 2 * len(free_idx)

    def resid(x):
        q = p2.copy()
        q[free_idx] = x.reshape(-1, 2)
        vi = q[I_arr] - q[J_arr]
        vk = q[K_arr] - q[J_arr]
        ni = np.linalg.norm(vi, axis=1)
        nk = np.linalg.norm(vk, axis=1)
        bad = (ni < 1e-9) | (nk < 1e-9)
        c = np.einsum("ij,ij->i", vi, vk) / (np.where(bad, 1.0, ni) * np.where(bad, 1.0, nk))
        return np.where(bad, 10.0, c - targets)

    def jac(x):
        q = p2.copy()
        q[free_idx] = x.reshape(-1, 2)
        vi = q[I_arr] - q[J_arr]
        vk = q[K_arr] - q[J_arr]
        ni = np.linalg.norm(vi, axis=1)
        nk = np.linalg.norm(vk, axis=1)
        bad = (ni < 1e-9) | (nk < 1e-9)
        ni_s = np.where(bad, 1.0, ni)[:, None]
        nk_s = np.where(bad, 1.0, nk)[:, None]
        u = vi / ni_s
        w = vk / nk_s
        c = np.einsum("ij,ij->i", u, w)[:, None]
        gi = (w - c * u) / ni_s
        gk = (u - c * w) / nk_s
        gi[bad] = 0.0
        gk[bad] = 0.0
        J = np.zeros((len(T_sub), df))
        for r in range(len(T_sub)):
            fi, fj, fk = v_to_free.get(I_arr[r]), v_to_free.get(J_arr[r]), v_to_free.get(K_arr[r])
            if fi is not None:
                J[r, 2 * fi : 2 * fi + 2] += gi[r]
            if fk is not None:
                J[r, 2 * fk : 2 * fk + 2] += gk[r]
            if fj is not None:
                J[r, 2 * fj : 2 * fj + 2] -= gi[r] + gk[r]
        return J

    rng = random.Random(20261127)
    rng_np = np.random.default_rng(20261127)
    fam_starts = {"edge_vflip": [], "halfplane": [], "gaussian": []}
    for u, v in edges:
        duv = p2[v] - p2[u]
        nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        for tv in free_idx:
            q0 = p2.copy()
            q0[tv] = p2[tv] - 2 * np.dot(p2[tv] - p2[u], nuv) * nuv
            fam_starts["edge_vflip"].append(q0[free_idx].ravel())
    for _ in range(80):
        u, v = rng.sample(range(n), 2)
        duv = p2[v] - p2[u]
        nuv = np.array([-duv[1], duv[0]]) / np.linalg.norm(duv)
        q0 = p2.copy()
        for w in free_idx:
            if np.dot(p2[w] - p2[u], nuv) > 0:
                q0[w] = p2[w] - 2 * np.dot(p2[w] - p2[u], nuv) * nuv
        fam_starts["halfplane"].append(q0[free_idx].ravel())
    for _ in range(150):
        fam_starts["gaussian"].append(rng_np.normal(0, 50.0, size=df))

    fam_stats = {}
    for fname, xs in fam_starts.items():
        conv_sim = conv_spurious = nonconv = 0
        for x0 in xs:
            sol = least_squares(resid, x0, jac=jac, ftol=1e-11, xtol=1e-11, gtol=1e-11, max_nfev=150)
            if np.max(np.abs(sol.fun)) < 1e-6:
                q_sol = p2.copy()
                q_sol[free_idx] = sol.x.reshape(-1, 2)
                diffs = q_sol[:, None, :] - q_sol[None, :, :]
                if np.min(np.linalg.norm(diffs, axis=2) + np.eye(n) * 1e9) < 1e-3:
                    nonconv += 1
                    continue
                if min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) <= 1e-2:
                    conv_sim += 1
                else:
                    conv_spurious += 1
            else:
                nonconv += 1
        fam_stats[fname] = (len(xs), conv_sim, conv_spurious, nonconv)
    return fam_stats


adv_stats = run_multistart(adv36)
assert adv_stats["edge_vflip"][2] == 0 and adv_stats["halfplane"][2] == 0 and adv_stats["gaussian"][2] == 0

# Single-start reflection of vertex 16 across p0p8 converges to spurious Q on s36_alt
s36_stats = run_multistart(s36_alt)
assert s36_stats["edge_vflip"][2] >= 1

print(
    f"WITNESS_V3_OK L_19 n={n} E={len(edges)} iar={len(iar34)}/34 "
    f"adv36_rank={rk_adv}/34 adv36_spurious=0 adv_families={adv_stats} "
    f"s36_alt_exact_ce=True s36_alt_spurious={sum(v[2] for v in s36_stats.values())} "
    f"pair_sep_triple={extra_sep} pair_sep_diff_count={len(diff_triples)}/{len(all_triples)}"
)
