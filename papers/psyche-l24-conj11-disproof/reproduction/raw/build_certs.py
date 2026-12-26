import argparse
import gzip
from pathlib import Path
import json
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from itertools import combinations

def exact_farkas_from_lp(A_rows, b_rows, st_rows, d):
    """Find an exact rational Farkas dual for A_rows x <(=) b_rows (st_rows[r]=1 iff strict <)."""
    A_np = np.array(A_rows, dtype=float)
    b_np = np.array(b_rows, dtype=float)
    m = len(A_rows)
    # Use LP to test feasibility with margin
    c_obj = np.zeros(d + 1); c_obj[-1] = -1.0
    A_ub = np.hstack([A_np, np.array(st_rows, dtype=float)[:, None]])
    res = linprog(c_obj, A_ub=A_ub, b_ub=b_np, bounds=[(None,None)]*d + [(None,1.0)], method='highs')
    if res.success and res.x[-1] > 1e-7:
        return True, res.x[:d]

    # Infeasible! Find exact minimal infeasible core via LP dual active rows -> solve exactly in Fraction!
    c2 = b_np.copy()
    A_eq = np.vstack([A_np.T, np.ones((1, m))])
    b_eq = np.zeros(d + 1); b_eq[-1] = 1.0
    res2 = linprog(c2, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method='highs')
    if not res2.success or res2.fun > 1e-7:
        raise RuntimeError("Neither strictly feasible nor dual-infeasible!")
    # Candidate support rows (non-negligible y)
    supp = [r for r, val in enumerate(res2.x) if val > 1e-7]
    # Try exact rational nullspace solve on subset of size <= d+1, or small subsets around supp!
    def solve_exact_subset(idxs):
        k = len(idxs)
        if k == 0 or k > d + 2:
            return None
        # Need lambda in Q_{>=0}^k \ {0} s.t. sum lambda_j A[idxs[j]] = 0.
        # Homogeneous system in d equations, k unknowns: if k == d + 1 and rank == d, 1D nullspace!
        # Or fix lambda_0 = 1 and solve remaining k-1 variables if square (k-1 == d)!
        for pivot in range(k):
            others = [idxs[j] for j in range(k) if j != pivot]
            if len(others) != d:
                continue
            M = [[Fraction(A_rows[r][col]) for r in others] for col in range(d)]
            rhs = [Fraction(-A_rows[idxs[pivot]][col]) for col in range(d)]
            # Gaussian elimination exact Fraction
            aug = [M[r] + [rhs[r]] for r in range(d)]
            ok = True
            for col in range(d):
                piv = None
                for row in range(col, d):
                    if aug[row][col] != 0:
                        piv = row; break
                if piv is None:
                    ok = False; break
                aug[col], aug[piv] = aug[piv], aug[col]
                div = aug[col][col]
                aug[col] = [v / div for v in aug[col]]
                for row in range(d):
                    if row != col and aug[row][col] != 0:
                        f = aug[row][col]
                        aug[row] = [aug[row][c] - f * aug[col][c] for c in range(d + 1)]
            if not ok:
                continue
            sol_other = [aug[r][d] for r in range(d)]
            if any(v < 0 for v in sol_other):
                continue
            # Clear denominators to integers!
            den = 1
            for v in sol_other:
                den = den * v.denominator // np.gcd(den, v.denominator)
            weights = {}
            weights[idxs[pivot]] = int(den)
            for idx_r, v in zip(others, sol_other):
                val_int = int(v * den)
                if val_int > 0:
                    weights[idx_r] = val_int
            # Check strict Farkas condition!
            sb = sum(w * b_rows[r] for r, w in weights.items())
            has_st = any(st_rows[r] == 1 and w > 0 for r, w in weights.items())
            if sb < 0 or (sb == 0 and has_st):
                return [(r, w) for r, w in sorted(weights.items())]
        return None

    # First try subsets of supp of size <= d+1, then fallback subsets of all rows of size 2..d+1
    # Check size 2 first (opposite parallel planes), then 3..d+1 from supp!
    for sz in range(2, min(d + 2, len(supp) + 1)):
        for sub in combinations(supp, sz):
            if sz == d + 1:
                cert = solve_exact_subset(list(sub))
                if cert: return False, cert
            else:
                # Try direct check for parallel/degenerate size < d+1: use LP weights rounded or test minimal basis
                for pivot in range(sz):
                    # Try solving with only first sz-1 coordinates? Better: solve LP restricted to sub with Farkas sum=1!
                    pass
    # General exact solver for any size <= d+1 (handles parallel hyperplanes where rank < d!)
    def solve_exact_any_rank(idxs):
        # Find exact non-negative nonzero integer solution to A_sub^T y = 0 using row-reduced RREF on A_sub^T!
        # Wait: for size 2, just check positive rational ratio!
        if len(idxs) == 2:
            r1, r2 = idxs
            # find nonzero w1, w2 > 0 with w1 A[r1] + w2 A[r2] = 0
            ratio = None
            for col in range(d):
                a1, a2 = A_rows[r1][col], A_rows[r2][col]
                if a1 == 0 and a2 == 0: continue
                if a1 == 0 or a2 == 0 or (a1 > 0) == (a2 > 0):
                    ratio = None; break
                cur = Fraction(-a1, a2)
                if ratio is None: ratio = cur
                elif ratio != cur: ratio = None; break
            if ratio is not None and ratio > 0:
                w1 = int(ratio.denominator)
                w2 = int(ratio.numerator)
                sb = w1 * b_rows[r1] + w2 * b_rows[r2]
                if sb < 0 or (sb == 0 and (st_rows[r1] or st_rows[r2])):
                    return [(r1, w1), (r2, w2)]
        # Size 3 in R^3: project onto 2 nonzero columns
        if len(idxs) <= d + 1:
            # Find column subset of size len(idxs)-1 that is full rank
            for cols in combinations(range(d), len(idxs) - 1):
                for pivot in range(len(idxs)):
                    others = [idxs[j] for j in range(len(idxs)) if j != pivot]
                    M = [[Fraction(A_rows[r][col]) for r in others] for col in cols]
                    rhs = [Fraction(-A_rows[idxs[pivot]][col]) for col in cols]
                    aug = [M[r] + [rhs[r]] for r in range(len(cols))]
                    ok = True
                    nc = len(cols)
                    for c in range(nc):
                        piv = next((rw for rw in range(c, nc) if aug[rw][c] != 0), None)
                        if piv is None: ok = False; break
                        aug[c], aug[piv] = aug[piv], aug[c]
                        div = aug[c][c]
                        aug[c] = [v / div for v in aug[c]]
                        for rw in range(nc):
                            if rw != c and aug[rw][c] != 0:
                                f = aug[rw][c]
                                aug[rw] = [aug[rw][cc] - f * aug[c][cc] for cc in range(nc + 1)]
                    if not ok: continue
                    sol_o = [aug[r][nc] for r in range(nc)]
                    if any(v < 0 for v in sol_o): continue
                    den = 1
                    for v in sol_o:
                        den = den * v.denominator // np.gcd(den, v.denominator)
                    weights = {idxs[pivot]: int(den)}
                    for ir, v in zip(others, sol_o):
                        vi = int(v * den)
                        if vi > 0: weights[ir] = vi
                    # Verify ALL d columns vanish!
                    if all(sum(w * A_rows[r][col] for r, w in weights.items()) == 0 for col in range(d)):
                        sb = sum(w * b_rows[r] for r, w in weights.items())
                        if sb < 0 or (sb == 0 and any(st_rows[r] == 1 and w > 0 for r, w in weights.items())):
                            return [(r, w) for r, w in sorted(weights.items())]
        return None

    for sz in range(2, min(d + 2, len(supp) + 1)):
        for sub in combinations(supp, sz):
            cert = solve_exact_any_rank(list(sub))
            if cert: return False, cert
    # Fallback over all rows if support was degenerate
    for sz in range(2, min(d + 2, m + 1)):
        for sub in combinations(range(m), sz):
            cert = solve_exact_any_rank(list(sub))
            if cert: return False, cert
    raise RuntimeError(f"Failed to find exact Farkas cert for m={m}, supp={supp}")

def build_bundle(name, polys, allowed_sets, d):
    n = len(polys)
    C_bits = sorted({sum(1<<(i-1) for i in c) for c in allowed_sets})
    # Exact rational interior witnesses for all nonempty C_bits
    witnesses = {}
    for mask in C_bits:
        if mask == 0: continue
        A0, b0, st0, out_js = [], [], [], []
        for i in range(n):
            if (mask >> i) & 1:
                for row in polys[i]:
                    A0.append(list(row[:d])); b0.append(row[d]); st0.append(1)
            else:
                out_js.append(i)
        found = [None]
        def dfs_w(idx, A, b, st):
            if found[0] is not None: return
            # Only need strict feasibility check on complete system or LP margin check
            A_np = np.array(A, dtype=float); b_np = np.array(b, dtype=float)
            c_obj = np.zeros(d + 1); c_obj[-1] = -1.0
            A_ub = np.hstack([A_np, np.array(st, dtype=float)[:, None]])
            res = linprog(c_obj, A_ub=A_ub, b_ub=b_np, bounds=[(None,None)]*d + [(None,1.0)], method='highs')
            if not (res.success and res.x[-1] > 1e-7):
                return
            if idx == len(out_js):
                # Snap float witness to exact Fraction (denom <= 1000) and verify strictly!
                pt = [Fraction(float(v)).limit_denominator(1000) for v in res.x[:d]]
                # Verify point realizes EXACTLY mask
                got = 0
                for ii in range(n):
                    if all(sum(Fraction(row[col]) * pt[col] for col in range(d)) < Fraction(row[d]) for row in polys[ii]):
                        got |= (1 << ii)
                if got == mask:
                    found[0] = [[int(v.numerator), int(v.denominator)] for v in pt]
                return
            j = out_js[idx]
            for row in polys[j]:
                dfs_w(idx+1, A + [[-v for v in row[:d]]], b + [-row[d]], st + [0])
        dfs_w(0, A0, b0, st0)
        assert found[0] is not None, f"{name}: missing witness for {mask}"
        witnesses[str(mask)] = found[0]

    # Exact rational Farkas refutation trees for all forbidden masks
    refutations = {}
    branch_count = 0
    for mask in range(1, 1 << n):
        if mask in C_bits: continue
        A0, b0, st0, out_js = [], [], [], []
        for i in range(n):
            if (mask >> i) & 1:
                for row in polys[i]:
                    A0.append(list(row[:d])); b0.append(row[d]); st0.append(1)
            else:
                out_js.append(i)
        n_in = len(A0)
        def dfs_tree(idx, A, b, st):
            nonlocal branch_count
            ok, pt = exact_farkas_from_lp(A, b, st, d)
            if not ok:
                branch_count += 1
                return {"type": "leaf", "farkas": pt}
            assert idx < len(out_js), f"{name}: forbidden {mask} feasible!"
            j = out_js[idx]
            children = []
            for k_idx, row in enumerate(polys[j]):
                ch = dfs_tree(idx+1, A + [[-v for v in row[:d]]], b + [-row[d]], st + [0])
                children.append([k_idx, ch])
            return {"type": "branch", "neuron": j, "children": children}
        refutations[str(mask)] = {"n_in": n_in, "tree": dfs_tree(0, A0, b0, st0)}

    print(f"[{name}] witnesses={len(witnesses)}, forbidden={len(refutations)}, exact_farkas_leaves={branch_count}")
    return {"d": d, "polys": polys, "allowed_masks": C_bits, "witnesses": witnesses, "refutations": refutations}

polys_36 = [
    [(1,0,300), (-1,0,300), (0,1,300), (0,-1,-100)],
    [(1,0,85), (-1,0,300), (0,1,300), (0,-1,-100)],
    [(4,10,600), (-1,0,250), (1,0,85), (0,1,250), (0,-1,140)],
    [(1,0,300), (-1,0,85), (0,1,300), (0,-1,-100)],
    [(-9,10,-600), (1,0,250), (-1,0,85), (0,1,250), (0,-1,140)],
    [(1,0,85), (-1,0,85), (0,1,300), (0,-1,150)],
]
C36_sets = [set(),{1,2,3},{1,2,4,6},{1,4,5},{3,5,6},{1,2},{1,4},{3},{5},{6},{3,6}]

polys_124 = [
    [(1,0,0,300), (-1,0,0,300), (0,1,0,200), (0,-1,0,-50), (0,0,1,200), (0,0,-1,100)],
    [(1,0,0,65), (-1,0,0,300), (0,1,0,200), (0,-1,0,-50), (0,0,1,200), (0,0,-1,100)],
    [(-1,0,0,280), (1,0,0,65), (0,-1,0,140), (0,1,0,180), (0,0,-1,95), (0,0,1,-55), (73, 100, -150, 5900)],
    [(1,0,0,300), (-1,0,0,65), (0,1,0,200), (0,-1,0,-50), (0,0,1,200), (0,0,-1,100)],
    [(1,0,0,280), (-1,0,0,65), (0,-1,0,140), (0,1,0,180), (0,0,-1,95), (0,0,1,-55), (-73, 100, -150, 5900)],
    [(1,0,0,65), (-1,0,0,65), (0,1,0,200), (0,-1,0,150), (0,0,1,200), (0,0,-1,100), (73, 100, -150, 5900), (-73, 100, -150, 5900)],
]
C124_sets = [set(),{1,2,3},{1,2,4,6},{1,4,5},{3,5,6},{1,2},{1,4},{1,2,4},{3},{5},{6}]

out = {
    "C24_plus_36_2D": build_bundle("C24+36", polys_36, C36_sets, 2),
    "C24_plus_124_3D": build_bundle("C24+124", polys_124, C124_sets, 3),
}
parser = argparse.ArgumentParser(description="Regenerate candidate polyhedral certificates using SciPy.")
parser.add_argument("output", type=Path, help="Path for the generated gzip archive")
args = parser.parse_args()
with gzip.open(args.output, "wt") as f:
    json.dump(out, f)
print(f"Saved {args.output}")
