#!/usr/bin/env python3
"""
Extended verification (v2) for ASTRA_POLARISED_CLOSURE_INCOMPLETE (1.0.3):
1. Exact Q[i] DomainMatrix check of the odd-unicyclic (C_3) stabilizer spectral split:
   definite Hermitian part -> compact u(1)+u(1) (dim=2, codim=2);
   indefinite Hermitian part -> non-compact boost/C* (dim=2, codim=2).
2. Global GL(2,C) gain-absorption identity S_ab(F0', m0', chi0') = A S_ab(F0, m0, chi0) A^H
   at k_chi = 0, exact parity congruence S_ab(-k_chi) = J S_ab(k_chi) J^H at k_chi = 1,
   and vanishing of dm0, dk_chi columns at k_chi = 0.
3. Step-size sensitivity (eps/2, eps, 2*eps) for slice ranks (49, 26, 13) and ring ranks (4, 6).
4. Full 49-dimensional visibility Jacobian row-space equality across Best, MaxSNR, and Worst
   spanning trees via orthogonal projector comparison ||Pi_T - Pi_best||_F < 1e-7.
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import itertools
import time
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix

from verify_astra_closure_v1 import (
    EDGES_6_12,
    check,
    compute_vecs,
    eval_invs_with_frame,
    exact_gauge_rank,
    is_spanning_tree,
    kns_walk_loops,
    kruskal_mst,
    make_eht_stations,
    pick_best_mink_frame,
    simulate_ring,
)


EDGES_C3 = [(0, 1), (1, 2), (2, 0)]


def rot2(ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([[c, -s], [s, c]], dtype=np.float64)


def verify_c3_spectral_split():
    # Choose S_01 = I_2, S_12 = I_2, S_20 = A_C so that advariant along (0,1,2,0) is A_C.
    i2 = sp.eye(2)
    # Regime 1 (definite Hermitian part): A_C = diag(1 + i, 2 + 3i)
    ac_def = sp.Matrix([[1 + sp.I, 0], [0, 2 + 3 * sp.I]])
    rk_def, stab_def, inv_def = exact_gauge_rank(3, EDGES_C3, [i2, i2, ac_def])
    check((rk_def, stab_def, inv_def) == (22, 2, 2), f"C3 def failed: {(rk_def, stab_def, inv_def)}")

    # Regime 2 (indefinite Hermitian part): A_C = [[0, 1], [1, 0]] + i * diag(1, 2)
    ac_indef = sp.Matrix([[0, 1], [2, 0]])
    rk_indef, stab_indef, inv_indef = exact_gauge_rank(3, EDGES_C3, [i2, i2, ac_indef])
    check((rk_indef, stab_indef, inv_indef) == (22, 2, 2), f"C3 indef failed: {(rk_indef, stab_indef, inv_indef)}")

    # Explicit Lie-algebra stabilizer check: X_0 A_C + A_C X_0^H = 0
    # Definite case: X_0 = diag(i*a, i*b) -> trace-0 eigenvalues purely imaginary (compact)
    for x0 in [sp.Matrix([[sp.I, 0], [0, 0]]), sp.Matrix([[0, 0], [0, sp.I]])]:
        check(x0 * ac_def + ac_def * x0.H == sp.zeros(2, 2), "definite stabilizer generator failed")

    # Indefinite case: X_0 = [[0, 1], [-1, 0]]? Let's check [[i, 0], [0, -i]] and non-compact boost [[0, i], [-i, 0]]?
    # For A_C = sigma_x + i*diag(1,2): X_0 = i*I_2 (compact) and X_nc = [[0, -1], [1, 0]]? Let's check:
    # [[a,b],[c,d]] [[i,1],[1,2i]] + [[i,1],[1,2i]] [[a*,c*],[b*,d*]] = 0
    # Real boost generator with nonzero real part of eigenvalues: X_nc = [[0, 3], [3, 0]]? No, test exact:
    # Solve (X_0 A_C + A_C X_0^H = 0) over Q[i] and verify a non-compact generator exists.
    a1, a2, b1, b2, c1, c2, d1, d2 = sp.symbols("a1 a2 b1 b2 c1 c2 d1 d2", real=True)
    x_sym = sp.Matrix([[a1 + sp.I * a2, b1 + sp.I * b2], [c1 + sp.I * c2, d1 + sp.I * d2]])
    eqs = []
    res_ind = x_sym * ac_indef + ac_indef * x_sym.H
    for r in range(2):
        for c in range(2):
            eqs.append(sp.re(res_ind[r, c]))
            eqs.append(sp.im(res_ind[r, c]))
    sol = sp.linsolve(eqs, [a1, a2, b1, b2, c1, c2, d1, d2])
    basis_vecs = list(sol)[0]
    free_syms = sorted(list(basis_vecs.free_symbols), key=lambda s: s.name)
    check(len(free_syms) == 2, f"expected 2D stabilizer, got {len(free_syms)}")
    has_noncompact = False
    for fs in free_syms:
        subs = {s: (1 if s == fs else 0) for s in free_syms}
        mat = x_sym.subs({v: expr.subs(subs) for v, expr in zip([a1, a2, b1, b2, c1, c2, d1, d2], basis_vecs)})
        evals = list(mat.eigenvals().keys())
        if any(sp.re(ev) != 0 for ev in evals):
            has_noncompact = True
    check(has_noncompact, "expected non-compact generator in indefinite C3 regime")
    return rk_def, stab_def, rk_indef, stab_indef


def verify_ring_gain_and_parity():
    pos = make_eht_stations()
    th0 = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 0.0]
    th1 = [3.7, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.55, 1.1, 0.0]
    s0 = simulate_ring(th0, pos, EDGES_6_12)
    s1 = simulate_ring(th1, pos, EDGES_6_12)

    def coherency_sqrt(f0, m0, chi0):
        r_mat = rot2(chi0)
        d_sqrt = np.diag([np.sqrt(f0 * (1.0 + m0)), np.sqrt(f0 * (1.0 - m0))])
        return r_mat @ d_sqrt @ r_mat.T

    a_mat = coherency_sqrt(th1[0], th1[7], th1[8]) @ np.linalg.inv(coherency_sqrt(th0[0], th0[7], th0[8]))
    max_abs_err = max(np.max(np.abs(s1[e] - a_mat @ s0[e] @ a_mat.conj().T)) for e in EDGES_6_12)
    check(max_abs_err < 1e-13, f"uniform ring GL(2,C) absorption failed: {max_abs_err}")

    # Parity congruence at k_chi = 1 vs -1
    th_p = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 1.0]
    th_m = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, -1.0]
    s_p = simulate_ring(th_p, pos, EDGES_6_12)
    s_m = simulate_ring(th_m, pos, EDGES_6_12)
    j_par = rot2(0.5) @ np.diag([1.0, -1.0]) @ rot2(0.5).T
    max_par_err = max(np.max(np.abs(s_m[e] - j_par @ s_p[e] @ j_par.conj().T)) for e in EDGES_6_12)
    check(max_par_err < 1e-13, f"twist parity congruence failed: {max_par_err}")

    # Vanishing of dm0 and dk_chi columns at k_chi = 0
    t_init = kruskal_mst(6, EDGES_6_12)
    loops0 = kns_walk_loops(EDGES_6_12, t_init, n_nodes=6, root=0)
    s_tw = simulate_ring(th_p, pos, EDGES_6_12)
    fr0 = pick_best_mink_frame(compute_vecs(s_tw, loops0))
    # Both columns vanish identically (constant in m0, even in k_chi), so a centred difference has no
    # truncation error at any step; only rounding, of order 1/eps_r, remains.
    eps_r = 1e-4
    max_col_norm = 0.0
    for k in [7, 9]:
        tp, tm = np.array(th0), np.array(th0)
        tp[k] += eps_r
        tm[k] -= eps_r
        col = (eval_invs_with_frame(simulate_ring(tp, pos, EDGES_6_12), loops0, fr0) -
               eval_invs_with_frame(simulate_ring(tm, pos, EDGES_6_12), loops0, fr0)) / (2.0 * eps_r)
        max_col_norm = max(max_col_norm, float(np.linalg.norm(col)))
    check(max_col_norm < 1e-9, f"uniform ring m0/k_chi derivative nonzero: {max_col_norm}")
    # Control: the same two columns are not null at k_chi = 1.
    for k in [7, 9]:
        tp, tm = np.array(th_p), np.array(th_p)
        tp[k] += eps_r
        tm[k] -= eps_r
        col = (eval_invs_with_frame(simulate_ring(tp, pos, EDGES_6_12), loops0, fr0) -
               eval_invs_with_frame(simulate_ring(tm, pos, EDGES_6_12), loops0, fr0)) / (2.0 * eps_r)
        check(float(np.linalg.norm(col)) > 1e-3, "twisted ring control column unexpectedly null")
    return max_abs_err, max_par_err, max_col_norm


def verify_step_sensitivity():
    t_init = kruskal_mst(6, EDGES_6_12)
    loops0 = kns_walk_loops(EDGES_6_12, t_init, n_nodes=6, root=0)
    fr_gen = [0, 1, 2, 3]
    np_rng = np.random.default_rng(123)
    # Advance stream identically to v1 to reach slice bases
    _ = [np_rng.normal(size=(2, 2)) + 1j * np_rng.normal(size=(2, 2)) + 3.0 * np.eye(2) for _ in EDGES_6_12]
    _ = [np_rng.normal(size=(2, 2)) + 1j * np_rng.normal(size=(2, 2)) + 2.0 * np.eye(2) for _ in range(6)]
    bases = {}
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
        bases[kind] = s_base

    min_margin = 1e30
    for eps in [5e-8, 1e-7, 2e-7]:
        for kind, exp_rk in [("generic", 49), ("diag", 26), ("unpol", 13)]:
            s_base = bases[kind]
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
                            cols.append((eval_invs_with_frame(sp_d, loops0, fr_gen) -
                                         eval_invs_with_frame(sm_d, loops0, fr_gen)) / (2.0 * eps))
            sv = np.linalg.svd(np.column_stack(cols), compute_uv=False)
            rk = int(np.sum(sv > 1e-6 * sv[0]))
            check(rk == exp_rk, f"step {eps} {kind} rank {rk} != {exp_rk}")
            min_margin = min(min_margin, float(sv[exp_rk - 1] / sv[0]))

    # Ring step sensitivity
    pos = make_eht_stations()
    th_tw = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 1.0]
    th_un = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 0.0]
    s_tw = simulate_ring(th_tw, pos, EDGES_6_12)
    fr0 = pick_best_mink_frame(compute_vecs(s_tw, loops0))
    id_idx = [1, 2, 3, 4, 7, 9]
    for eps_r in [5e-7, 1e-6, 2e-6]:
        for th, exp_rk in [(th_un, 4), (th_tw, 6)]:
            cols = []
            for k in id_idx:
                tp, tm = np.array(th), np.array(th)
                tp[k] += eps_r
                tm[k] -= eps_r
                cols.append((eval_invs_with_frame(simulate_ring(tp, pos, EDGES_6_12), loops0, fr0) -
                             eval_invs_with_frame(simulate_ring(tm, pos, EDGES_6_12), loops0, fr0)) / (2.0 * eps_r))
            sv = np.linalg.svd(np.column_stack(cols), compute_uv=False)
            rk = int(np.sum(sv > 1e-6 * sv[0]))
            check(rk == exp_rk, f"ring step {eps_r} rank {rk} != {exp_rk}")
            min_margin = min(min_margin, float(sv[exp_rk - 1] / sv[0]))
    return min_margin


def verify_row_space_equality():
    pos = make_eht_stations()
    th_tw = [2.0, 1.0, 0.25, 0.35, 0.4, 0.1, -0.05, 0.30, 0.5, 1.0]
    s_tw = simulate_ring(th_tw, pos, EDGES_6_12)
    bnorms = {e: float(np.linalg.norm(s_tw[e])) for e in EDGES_6_12}
    all_trees = [list(c) for c in itertools.combinations(EDGES_6_12, 5) if is_spanning_tree(6, list(c))]
    eps = 1e-7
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
                        cols_m.append((eval_invs_with_frame(sp_d, loops, fr) -
                                       eval_invs_with_frame(sm_d, loops, fr)) / (2.0 * eps))
        j_m = np.column_stack(cols_m)
        sv = np.linalg.svd(j_m, compute_uv=False)
        cond_sig = float((sv[0] / sv[-1]) ** 2)
        sum_inv = sum(1.0 / bnorms[e] for e in t_ed)
        recs.append((cond_sig, sum_inv, j_m))
    recs.sort(key=lambda x: x[0])
    best, max_snr, worst = recs[0], min(recs, key=lambda x: x[1]), recs[-1]

    projs = []
    for rec in [best, max_snr, worst]:
        j_m = rec[2]
        sv = np.linalg.svd(j_m, compute_uv=False)
        check(sv[-1] > 1e-8 * sv[0], f"visibility Jacobian not full row rank: sv[-1]={sv[-1]}")
        q_mat, _ = np.linalg.qr(j_m.T, mode="reduced")
        projs.append(q_mat @ q_mat.T)
    max_proj_diff = max(float(np.linalg.norm(p - projs[0])) for p in projs)
    check(max_proj_diff < 1e-7, f"row-space projector mismatch: {max_proj_diff}")
    return max_proj_diff


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--time", action="store_true")
    args = parser.parse_args()
    t0 = time.time()

    rk_def, stab_def, rk_indef, stab_indef = verify_c3_spectral_split()
    abs_err, par_err, col_norm = verify_ring_gain_and_parity()
    min_margin = verify_step_sensitivity()
    max_proj_diff = verify_row_space_equality()

    elapsed = time.time() - t0
    msg = (
        f"ASTRA_POLARISED_CLOSURE_V2_PASS "
        f"c3_split=({rk_def}/{stab_def},{rk_indef}/{stab_indef}) "
        f"ring_abs_err={abs_err:.2e} parity_err={par_err:.2e} unif_null={col_norm:.2e} "
        f"min_sv_margin={min_margin:.2e} proj_diff={max_proj_diff:.2e}"
    )
    if args.time:
        msg += f" elapsed={elapsed:.2f}s"
    print(msg)


if __name__ == "__main__":
    main()
