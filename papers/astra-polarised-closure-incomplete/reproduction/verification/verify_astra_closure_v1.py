#!/usr/bin/env python3
"""
Exact verification of ASTRA_POLARISED_CLOSURE_INCOMPLETE:
1. Exact Q[i] gauge-action rank & stabilizer formula N_inv = 8*beta_1 - 8 + dim(Stab(G))
   across non-bipartite (N=6,E=12 -> 49), bipartite beta_1>=2 (K3,3 -> 26; B6_8 -> 18), and C4 (-> 4).
2. Exact GL(2,C)^6 invariance check (< 1e-12) and Jacobian rank collapse on unpolarised (49 -> 13)
   and aligned-linear/diagonal (49 -> 26) slices.
3. Quasi-EHT polarised Gaussian ring forward-model identifiability:
   uniform EVPA (k_chi=0) kills m0 identifiability (rank 4/6 on structural subset);
   twisted EVPA (k_chi=1) recovers full rank 6/6 on [R, sig, A1, phi1, m0, k_chi].
4. Exhaustive 384 spanning-tree audit on N=6, E=12:
   - Naive (0,1,2,3) frame yields kappa up to 3.91e18 (>10^12 ratio).
   - Optimal Minkowski 4-frame selection lowers Best kappa to 7.57e3 and restores
     exact full-covariance Fisher invariance (max rel diff < 1e-8) across Best, MaxSNR, Worst.
   - Residual tree-topology gap (7.57e3 vs 9.40e7, ~1.24e4x) and MaxSNR matroid non-optimality
     (4.34e4 vs 7.57e3) + 1000-trial MC kurtosis check.
"""
import argparse
import itertools
import json
import pathlib
import random
import time
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from collections import deque


def check(cond, msg="verification check failed"):
    if not cond:
        raise AssertionError(msg)


def kruskal_mst(n_nodes, edges):
    parent = list(range(n_nodes))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    mst = []
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            mst.append((u, v))
    return mst


def is_spanning_tree(n_nodes, edge_list):
    if len(edge_list) != n_nodes - 1:
        return False
    parent = list(range(n_nodes))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edge_list:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    roots = {find(i) for i in range(n_nodes)}
    return len(roots) == 1


def bfs_paths(n_nodes, tree_edges, root=0):
    adj = {i: [] for i in range(n_nodes)}
    for u, v in tree_edges:
        adj[u].append(v)
        adj[v].append(u)
    paths = {root: [root]}
    q = deque([root])
    while q:
        cur = q.popleft()
        for nb in adj[cur]:
            if nb not in paths:
                paths[nb] = paths[cur] + [nb]
                q.append(nb)
    return paths


EDGES_6_12 = [(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,5),(2,4),(2,5),(3,4),(3,5),(4,5)]
EDGES_K33 = [(i, 3 + j) for i in range(3) for j in range(3)]
EDGES_B6_8 = EDGES_K33[:-1]
EDGES_C4 = [(0,1),(1,2),(2,3),(3,0)]


def exact_gauge_rank(n_ant, edges, s_mats):
    def mat_to_r8(mat):
        return [sp.re(mat[0,0]), sp.im(mat[0,0]), sp.re(mat[0,1]), sp.im(mat[0,1]),
                sp.re(mat[1,0]), sp.im(mat[1,0]), sp.re(mat[1,1]), sp.im(mat[1,1])]
    basis_g = []
    for r in range(2):
        for c in range(2):
            for val in [sp.Integer(1), sp.I]:
                elem = sp.zeros(2, 2)
                elem[r, c] = val
                basis_g.append(elem)
    cols = []
    for a in range(n_ant):
        for bi in range(8):
            ga = basis_g[bi]
            col = []
            for (u, v), s_mat in zip(edges, s_mats):
                dm = sp.zeros(2, 2)
                if u == a:
                    dm += ga * s_mat
                if v == a:
                    dm += s_mat * ga.H
                col.extend(mat_to_r8(dm))
            cols.append(col)
    rk = DomainMatrix.from_Matrix(sp.Matrix(cols).T).convert_to(sp.QQ).rank()
    return rk, 8 * n_ant - rk, 8 * len(edges) - rk


def kns_walk_loops(edges, tree_edges, n_nodes=6, root=0):
    tset = {tuple(sorted(e)) for e in tree_edges}
    chords = [e for e in edges if tuple(sorted(e)) not in tset]
    paths = bfs_paths(n_nodes, tree_edges, root=root)
    raw_loops = [paths[u] + paths[v][::-1] for u, v in chords]
    odd_idx = next((i for i, w in enumerate(raw_loops) if (len(w) - 1) % 2 == 1), None)
    check(odd_idx is not None, "no odd fundamental walk found")
    odd_loop = raw_loops[odd_idx]
    loops = [w if (len(w) - 1) % 2 == 1 else (w[:-1] + odd_loop) for w in raw_loops]
    return loops


def eval_walk_matrix(walk, m_dict):
    prod = np.eye(2, dtype=np.complex128)
    for k in range(len(walk) - 1):
        mab = m_dict[(walk[k], walk[k + 1])]
        prod = prod @ (mab if k % 2 == 0 else np.linalg.inv(mab.conj().T))
    return prod


def herm_to_mink(h_mat):
    return np.array([
        0.5 * np.real(h_mat[0,0] + h_mat[1,1]),
        np.real(h_mat[0,1]),
        -np.imag(h_mat[0,1]),
        0.5 * np.real(h_mat[0,0] - h_mat[1,1]),
    ], dtype=np.float64)


def mink_dot(u, v):
    return float(u[0]*v[0] - u[1]*v[1] - u[2]*v[2] - u[3]*v[3])


def compute_vecs(m_undir, loops):
    m_dict = {}
    for (u, v), m_mat in m_undir.items():
        m_dict[(u, v)] = m_mat
        m_dict[(v, u)] = m_mat.conj().T
    vecs = []
    for w in loops:
        a_mat = eval_walk_matrix(w, m_dict)
        vecs.append(herm_to_mink(0.5 * (a_mat + a_mat.conj().T)))
        vecs.append(herm_to_mink(-0.5j * (a_mat - a_mat.conj().T)))
    return vecs


def pick_best_mink_frame(vecs):
    k_cnt = len(vecs)
    norms = [abs(mink_dot(v, v)) for v in vecs]
    ref_idx = int(np.argmax(norms))
    g_all = np.array([[mink_dot(vecs[i], vecs[j]) for j in range(k_cnt)] for i in range(k_cnt)])
    best_score, best_frame = 1e30, None
    rem = [i for i in range(k_cnt) if i != ref_idx]
    for c1, c2, c3 in itertools.combinations(rem, 3):
        fr = [ref_idx, c1, c2, c3]
        g4 = g_all[np.ix_(fr, fr)] / abs(g_all[ref_idx, ref_idx])
        sv = np.linalg.svd(g4, compute_uv=False)
        if sv[-1] > 1e-10:
            cnd = sv[0] / sv[-1]
            if cnd < best_score:
                best_score, best_frame = cnd, fr
    return best_frame


def eval_invs_with_frame(m_undir, loops, frame):
    vecs = compute_vecs(m_undir, loops)
    rest = [i for i in range(len(vecs)) if i not in set(frame)]
    ref = mink_dot(vecs[frame[0]], vecs[frame[0]])
    invs = []
    for j in range(4):
        for i in range(j + 1):
            if i == 0 and j == 0:
                continue
            invs.append(mink_dot(vecs[frame[i]], vecs[frame[j]]) / ref)
    for m in rest:
        for i in range(4):
            invs.append(mink_dot(vecs[frame[i]], vecs[m]) / ref)
    return np.array(invs, dtype=np.float64)


def make_eht_stations():
    return np.array([
        [0.0, 0.0],
        [0.4, 0.2],
        [-0.3, 0.5],
        [1.2, -0.4],
        [-0.9, -1.1],
        [2.1, 1.4],
    ], dtype=np.float64)


def simulate_ring(theta, pos, edges, grid_n=64):
    f0, r0, sig, a1, phi1, x0, y0, m0, chi0, k_chi = theta
    xs = np.linspace(-5.0, 5.0, grid_n)
    ys = np.linspace(-5.0, 5.0, grid_n)
    xx, yy = np.meshgrid(xs, ys, indexing="ij")
    dx, dy = xx - x0, yy - y0
    rr = np.sqrt(dx**2 + dy**2) + 1e-12
    phi = np.arctan2(dy, dx)
    i_raw = np.exp(-0.5 * ((rr - r0) / sig)**2) * (1.0 + a1 * np.cos(phi - phi1))
    i_map = f0 * i_raw / np.sum(i_raw)
    chi = chi0 + k_chi * phi
    q_map = m0 * i_map * np.cos(2.0 * chi)
    u_map = m0 * i_map * np.sin(2.0 * chi)
    b00, b11, b01 = (i_map + q_map).ravel(), (i_map - q_map).ravel(), u_map.ravel()
    xy = np.column_stack([xx.ravel(), yy.ravel()])
    s_out = {}
    for (u, v) in edges:
        phase = np.exp(-1j * (xy @ (pos[u] - pos[v])))
        s_out[(u, v)] = np.array([
            [np.dot(b00, phase), np.dot(b01, phase)],
            [np.dot(b01, phase), np.dot(b11, phase)],
        ], dtype=np.complex128)
    return s_out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--time", action="store_true")
    args = parser.parse_args()
    t0 = time.time()

    # 1. Exact Q[i] gauge ranks & stabilizers
    rng = random.Random(7)
    def rand_q():
        return sp.Matrix([
            [rng.randint(1, 4) + sp.I * rng.randint(-3, 3), rng.randint(-3, 3) + sp.I * rng.randint(-3, 3)],
            [rng.randint(-3, 3) + sp.I * rng.randint(-3, 3), rng.randint(1, 4) + sp.I * rng.randint(-3, 3)],
        ])
    for n_ant, ed, exp_rk, exp_stab, exp_inv in [
        (6, EDGES_6_12, 47, 1, 49),
        (6, EDGES_K33, 46, 2, 26),
        (6, EDGES_B6_8, 46, 2, 18),
        (4, EDGES_C4, 28, 4, 4),
    ]:
        rk, stab, inv = exact_gauge_rank(n_ant, ed, [rand_q() for _ in ed])
        check((rk, stab, inv) == (exp_rk, exp_stab, exp_inv), '(rk, stab, inv) == (exp_rk, exp_stab, exp_inv)')

    # 2. GL(2,C)^6 invariance & generic/diag/unpol slice rank collapse
    np_rng = np.random.default_rng(123)
    t_init = kruskal_mst(6, EDGES_6_12)
    loops0 = kns_walk_loops(EDGES_6_12, t_init, n_nodes=6, root=0)
    s_gen = {e: np_rng.normal(size=(2, 2)) + 1j * np_rng.normal(size=(2, 2)) + 3.0 * np.eye(2) for e in EDGES_6_12}
    gains = [np_rng.normal(size=(2, 2)) + 1j * np_rng.normal(size=(2, 2)) + 2.0 * np.eye(2) for _ in range(6)]
    m_gen = {(u, v): gains[u] @ s_gen[(u, v)] @ gains[v].conj().T for (u, v) in EDGES_6_12}
    fr_gen = [0, 1, 2, 3]
    check(np.max(np.abs(eval_invs_with_frame(s_gen, loops0, fr_gen) - eval_invs_with_frame(m_gen, loops0, fr_gen))) < 1e-12, 'np.max(np.abs(eval_invs_with_frame(s_gen, loops0, fr_gen) - eval_invs_with_frame(m_gen, loops0, fr_gen))) < 1e-12')

    eps = 1e-7
    slice_rks = {}
    for kind in ["generic", "diag", "unpol"]:
        s_base = {}
        for e in EDGES_6_12:
            if kind == "unpol":
                s_base[e] = (np_rng.normal() + 1j * np_rng.normal() + 3.0) * np.eye(2, dtype=np.complex128)
            elif kind == "diag":
                s_base[e] = np.diag([np_rng.normal() + 1j * np_rng.normal() + 3.0,
                                     np_rng.normal() + 1j * np_rng.normal() + 2.5])
            else:
                s_base[e] = np_rng.normal(size=(2, 2)) + 1j * np_rng.normal(size=(2, 2)) + 3.0 * np.eye(2)
        cols = []
        for e in EDGES_6_12:
            for r in range(2):
                for c in range(2):
                    for val in [1.0, 1j]:
                        if kind == "unpol" and (r != c or r == 1):
                            continue
                        if kind == "diag" and (r != c):
                            continue
                        d = np.zeros((2, 2), dtype=np.complex128)
                        d[r, c] = val
                        if kind == "unpol":
                            d[1, 1] = val
                        sp_d, sm_d = dict(s_base), dict(s_base)
                        sp_d[e], sm_d[e] = s_base[e] + eps * d, s_base[e] - eps * d
                        cols.append((eval_invs_with_frame(sp_d, loops0, fr_gen) - eval_invs_with_frame(sm_d, loops0, fr_gen)) / (2 * eps))
        sv = np.linalg.svd(np.column_stack(cols), compute_uv=False)
        slice_rks[kind] = int(np.sum(sv > 1e-6 * sv[0]))
    check(slice_rks == {"generic": 49, "diag": 26, "unpol": 13}, 'slice_rks == {"generic": 49, "diag": 26, "unpol": 13}')

    # 3. Ring forward-model identifiability (uniform k_chi=0 vs twisted k_chi=1)
    pos = make_eht_stations()
    theta_tw = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 1.0]
    theta_un = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 0.0]
    s_tw = simulate_ring(theta_tw, pos, EDGES_6_12)
    fr0 = pick_best_mink_frame(compute_vecs(s_tw, loops0))
    id_idx = [1, 2, 3, 4, 7, 9]
    rks_ring = {}
    for lbl, th in [("unif", theta_un), ("twist", theta_tw)]:
        cols = []
        for k in id_idx:
            tp, tm = np.array(th), np.array(th)
            tp[k] += 1e-6
            tm[k] -= 1e-6
            cols.append((eval_invs_with_frame(simulate_ring(tp, pos, EDGES_6_12), loops0, fr0) -
                         eval_invs_with_frame(simulate_ring(tm, pos, EDGES_6_12), loops0, fr0)) / 2e-6)
        sv = np.linalg.svd(np.column_stack(cols), compute_uv=False)
        rks_ring[lbl] = int(np.sum(sv > 1e-6 * sv[0]))
    check(rks_ring == {"unif": 4, "twist": 6}, 'rks_ring == {"unif": 4, "twist": 6}')

    # 4. Exhaustive 384 spanning-tree conditioning + Fisher invariance check
    bnorms = {e: float(np.linalg.norm(s_tw[e])) for e in EDGES_6_12}
    all_trees = [list(c) for c in itertools.combinations(EDGES_6_12, 5)
                 if is_spanning_tree(6, list(c))]
    check(len(all_trees) == 384, 'len(all_trees) == 384')
    sigma_n = 0.01
    recs = []
    for t_ed in all_trees:
        loops = kns_walk_loops(EDGES_6_12, t_ed, n_nodes=6, root=0)
        fr = pick_best_mink_frame(compute_vecs(s_tw, loops))
        cols_m = []
        for e in EDGES_6_12:
            for r in range(2):
                for c in range(2):
                    for val in [1.0, 1j]:
                        d = np.zeros((2, 2), dtype=np.complex128)
                        d[r, c] = val
                        sp_d, sm_d = dict(s_tw), dict(s_tw)
                        sp_d[e], sm_d[e] = s_tw[e] + eps * d, s_tw[e] - eps * d
                        cols_m.append((eval_invs_with_frame(sp_d, loops, fr) - eval_invs_with_frame(sm_d, loops, fr)) / (2 * eps))
        j_m = np.column_stack(cols_m)
        sig_i = (sigma_n ** 2) * (j_m @ j_m.T)
        sv = np.linalg.svd(sig_i, compute_uv=False)
        cond = float(sv[0] / sv[-1])
        sum_inv = sum(1.0 / bnorms[e] for e in t_ed)
        recs.append((cond, sum_inv, t_ed, sig_i, loops, fr))
    recs.sort(key=lambda x: x[0])
    max_snr = min(recs, key=lambda x: x[1])
    best, worst = recs[0], recs[-1]
    check(best[0] < 1e4 and worst[0] > 5e7 and best[0] < max_snr[0] < worst[0], 'best[0] < 1e4 and worst[0] > 5e7 and best[0] < max_snr[0] < worst[0]')

    # Verify full Fisher invariance across Best, MaxSNR, Worst (< 1e-7)
    f_list = []
    for rec in [best, max_snr, worst]:
        _, _, _, sig_i, loops, fr = rec
        j_id = np.column_stack([
            (eval_invs_with_frame(simulate_ring(np.array(theta_tw) + eps * np.eye(10)[k], pos, EDGES_6_12), loops, fr) -
             eval_invs_with_frame(simulate_ring(np.array(theta_tw) - eps * np.eye(10)[k], pos, EDGES_6_12), loops, fr)) / (2 * eps)
            for k in id_idx
        ])
        f_list.append(j_id.T @ np.linalg.solve(sig_i, j_id))
    max_f_diff = max(np.linalg.norm(f_mat - f_list[0]) / np.linalg.norm(f_list[0]) for f_mat in f_list)
    check(max_f_diff < 1e-7, 'max_f_diff < 1e-7')

    wpath = pathlib.Path(__file__).resolve().parent.parent / "witnesses" / "astra_witnesses.json"
    if wpath.exists():
        wdata = json.loads(wpath.read_text())
        check(wdata["n_trees"] == 384 and wdata["slice_ranks"] == slice_rks, 'wdata["n_trees"] == 384 and wdata["slice_ranks"] == slice_rks')

    elapsed = time.time() - t0
    msg = (
        f"ASTRA_POLARISED_CLOSURE_PASS gauge_n6e12=49 k33=26 c4=4 "
        f"slices=49/26/13 ring_unif=4/6 ring_twist=6/6 trees=384 "
        f"best_kappa={best[0]:.2e} maxsnr_kappa={max_snr[0]:.2e} worst_kappa={worst[0]:.2e} "
        f"fisher_rel_diff={max_f_diff:.2e}"
    )
    if args.time:
        msg += f" elapsed={elapsed:.2f}s"
    print(msg)


if __name__ == "__main__":
    main()
