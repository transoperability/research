#!/opt/homebrew/bin/python3
"""Quick benchmark of scipy.optimize.milp (HiGHS) on Mondrian fixed-recipe packing."""
import sys
import time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def solve_milp(n, rects, tlim=5.0):
    k = len(rects)
    # Variables per rect i: x_i (0..n), y_i (0..n), r_i in {0,1} (rotated?),
    # plus per pair i<j: 4 binary ordering vars L_ij, R_ij, B_ij, T_ij
    # Indexing:
    # 0..k-1: x_i, k..2k-1: y_i, 2k..3k-1: r_i
    # pair_idx(i,j): 4 booleans (L, R, B, T)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    npairs = len(pairs)
    nvars = 3 * k + 4 * npairs
    integrality = np.ones(nvars, dtype=int)
    lb = np.zeros(nvars, dtype=float)
    ub = np.zeros(nvars, dtype=float)
    for i, (w, h) in enumerate(rects):
        ub[i] = n - min(w, h)
        ub[k + i] = n - min(w, h)
        ub[2 * k + i] = 0 if w == h else 1
    for p in range(npairs):
        for o in range(4):
            ub[3 * k + 4 * p + o] = 1

    # Symmetry breaking: D4 on rect 0? Leave unconstrained first for POSCTRL speed test
    rows = []
    lhs = []
    rhs = []
    def add_row(entries, lo, hi):
        r = len(rows)
        rows.append(entries)
        lhs.append(lo)
        rhs.append(hi)

    M = n
    # Bounds with rotation: x_i + w_i*(1-r_i) + h_i*r_i <= n => x_i + (h_i - w_i)*r_i <= n - w_i
    for i, (w, h) in enumerate(rects):
        if w > h:
            w, h = h, w
        add_row([(i, 1.0), (2 * k + i, float(h - w))], -np.inf, float(n - w))
        add_row([(k + i, 1.0), (2 * k + i, float(w - h))], -np.inf, float(n - h))

    # Non-overlap per pair
    for p, (i, j) in enumerate(pairs):
        wi, hi = min(rects[i]), max(rects[i])
        wj, hj = min(rects[j]), max(rects[j])
        base = 3 * k + 4 * p
        # L_ij + R_ij + B_ij + T_ij >= 1
        add_row([(base, 1), (base + 1, 1), (base + 2, 1), (base + 3, 1)], 1.0, 4.0)
        # x_i + width_i - x_j <= M * (1 - L_ij) => x_i + (hi-wi)*r_i - x_j + M*L_ij <= M - wi
        add_row([(i, 1.0), (2 * k + i, float(hi - wi)), (j, -1.0), (base, M)], -np.inf, float(M - wi))
        # x_j + width_j - x_i <= M * (1 - R_ij)
        add_row([(j, 1.0), (2 * k + j, float(hj - wj)), (i, -1.0), (base + 1, M)], -np.inf, float(M - wj))
        # y_i + height_i - y_j <= M * (1 - B_ij) => y_i + (wi-hi)*r_i - y_j + M*B_ij <= M - hi
        add_row([(k + i, 1.0), (2 * k + i, float(wi - hi)), (k + j, -1.0), (base + 2, M)], -np.inf, float(M - hi))
        # y_j + height_j - y_i <= M * (1 - T_ij)
        add_row([(k + j, 1.0), (2 * k + j, float(wj - hj)), (k + i, -1.0), (base + 3, M)], -np.inf, float(M - hj))

    A = lil_matrix((len(rows), nvars), dtype=float)
    for idx, ents in enumerate(rows):
        for c, v in ents:
            A[idx, c] = v
    c_obj = np.zeros(nvars, dtype=float)
    t0 = time.time()
    res = milp(c=c_obj, integrality=integrality, bounds=Bounds(lb, ub),
               constraints=LinearConstraint(A.tocsc(), lhs, rhs),
               options={"time_limit": tlim, "presolve": True})
    return res.status, res.message, time.time() - t0, res.x

if __name__ == "__main__":
    rects = [(4,55),(4,56),(4,58),(5,44),(5,45),(5,46),(6,36),(6,38),(7,31),(7,32),
             (7,33),(8,27),(8,28),(8,29),(10,22),(10,23),(11,20),(11,21),(14,16),(15,15)]
    st, msg, dt, x = solve_milp(67, rects, tlim=8.0)
    print(f"HiGHS status={st} ({msg}) in {dt:.3f}s")
