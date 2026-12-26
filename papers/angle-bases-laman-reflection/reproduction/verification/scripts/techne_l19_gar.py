import random, math, time
import numpy as np
from scipy.optimize import least_squares
from techne_L19 import cycles_1idx, edges, n, p, triples, rows
from techne_angle_rigidity import rational_basis, rational_rank

# Wait: Construct deterministic GAR set on L_19 via Lemma 16 / cycle closure + greedy reduction, AND verify!
# First check: Using Lemma 8/9 & Remark 15 / Lemma 11 on each cycle C_l in L_19:
# Wait: for each cycle C_l (l=1..17):
# If C_l has 3 edges and NO edges covered yet (C_1): 2 angles fix C_1 up to O(2).
# If C_l is a 4-cycle sharing 1 edge (k_l = 3 new edges): Lemma 9 guarantees ALL 4 angles of C_l determine all bearings of C_l up to O(2), AND since shared edge (a,b) in G_{l-1} matches, wait: a reflection across shared edge (a,b) is still possible UNLESS one more angle connects to an adjacent edge at a or b (that's 4 + 1 = 5 angles vs giant's 6!).
# If C_l shares >=2 adjacent edges (k_l = 2 new edges forming path u-w-v from fixed corner x): 3 angles (u, w, v) + existing corner at x = ALL 4 angles of C_l => by Lemma 9 fixes w's two bearings up to O(2), AND since G_{l-1} already fixes BOTH non-parallel edges at x, O(2) is 100% locked => ONLY 3 angles needed (vs giant's 4)!
# If C_l shares 3 edges (k_l = 1 new edge (u, v)): if u has >=2 non-parallel fixed edges e1, e2 in G_{l-1}, measuring 2 angles (e1,(u,v)) and (e2,(u,v)) uniquely fixes b_{uv} (`rank G_u = 2`, 0 flip!) => 2 angles (vs giant's 2).
# Let's count that DETERMINISTICALLY PROVEN Cycle-GAR set size on L_19:
# C1: 2
# k=3 (Cycles 2, 3, 5, 6, 14 -> 5 cycles * 5 = 25)
# k=2 (Cycles 4, 8, 9, 10, 12, 13 -> 6 cycles * 3 = 18)
# k=1 (Cycles 7, 11, 15, 16, 17 -> 5 cycles * 2 = 10)
# Wait: 2 + 25 + 18 + 10 = 55! (Already < 67!)
# WAIT EVEN BETTER: Look at k=3 cycles (like Cycle 2 [3,10,1,2] sharing (3,10) with C1 [3,12,10]):
# You don't even need 5 angles for Cycle 2! Why? Because vertex 3 ALREADY has edge (3,12) AND (3,10) in C1!
#Wait: for ANY cycle with k=3, ALL 4 angles of C2 = 4 (Wait: in Cycle 2, 3 is connected to 10 AND 12!).
# One angle (12, 3, 2) at vertex 3 (between (3,12) and (3,2)) + angle (10, 3, 2) ALREADY fixes b_{3,2} UNIQUELY (NO flip!) -> 2 angles!
# Wait if b_{3,2} is fixed AND b_{3,10} is fixed, then triangle/4-cycle (3,10,1,2) ONLY has 2 unknown edges (10,1) and (1,2), which ONLY need 3 more? Wait at C2 corner 3 we measured (10,3,2) AND (12,3,2), so (10,3,2) IS one of C2's 4 corners -> total = 4 + 1 = 5; wait if instead we only measure 3 angles of C2 (eliminating reflection with 1 at 3?): actually Lemma 9 needs ALL 4 angles of C2 OR 2 angles at 3 + 2 angles for remaining 2 edges = 4? No! Notice:
# In ANY generic planar 4-cycle C_4 = (a,b,c,d): 3 interior angles ONLY fix the 4th angle IF you know it's convex (NOT always true for generic non-convex 4-cycle)! What if you just take rank-minimal IAR basis (34) + add ONLY the extra angles needed to pass GAR?!
# Test on p_all / L_19 p: try greedily pruning a redundant giant set / growing from a 34-element IAR basis!
def is_l19_gar(T_sub, n_trials=40):
    p2 = np.array(p, dtype=float).reshape(n, 2)
    def unit(i, j):
        d = p2[j] - p2[i]; return d / np.linalg.norm(d)
    targets = [float(np.dot(unit(j, i), unit(j, k))) for i, j, k in T_sub]
    # Anchor C1 = {2, 11, 9} (0-idx for 3,12,10)! Fixing 2 non-parallel anchor vertices 2 and 11 kills 4 similarity DOFs;
    # reflect across (p2[2], p2[11]) handles global mirror O(2).
    a0, a1 = 2, 11
    d01 = p2[a1] - p2[a0]
    u01 = d01 / np.linalg.norm(d01)
    n01 = np.array([-u01[1], u01[0]])
    p_refl = p2.copy()
    for v in range(n):
        dv = p2[v] - p2[a0]
        p_refl[v] = p2[v] - 2 * np.dot(dv, n01) * n01
    free_idx = [v for v in range(n) if v not in (a0, a1)]
    def resid(x):
        q = p2.copy()
        for k, v in enumerate(free_idx):
            q[v] = x[2*k:2*k+2]
        out = np.empty(len(T_sub))
        for idx, (i, j, k) in enumerate(T_sub):
            vi = q[i] - q[j]; vk = q[k] - q[j]
            ni = np.linalg.norm(vi); nk = np.linalg.norm(vk)
            if ni < 1e-9 or nk < 1e-9:
                out[idx] = 10.0
            else:
                out[idx] = np.dot(vi, vk) / (ni * nk) - targets[idx]
        return out
    rng = np.random.default_rng(77)
    for tr in range(n_trials):
        if tr < 15:
            # adversarial local flips around random vertex perturbations + full reflection subsets
            x0 = p2[free_idx].ravel() + rng.normal(0, 15.0, size=2*len(free_idx))
        else:
            x0 = rng.normal(0, 50.0, size=2*len(free_idx))
        sol = least_squares(resid, x0, ftol=1e-12, xtol=1e-12, gtol=1e-12, max_nfev=300)
        if np.max(np.abs(sol.fun)) < 1e-6:
            q_sol = p2.copy()
            for k, v in enumerate(free_idx):
                q_sol[v] = sol.x[2*k:2*k+2]
            if np.min([np.linalg.norm(q_sol[a]-q_sol[b]) for a in range(n) for b in range(a+1, n)]) < 1e-3:
                continue
            if min(np.max(np.abs(q_sol - p2)), np.max(np.abs(q_sol - p_refl))) > 1e-2:
                return False
    return True

# Test an exact 34-element IAR basis first!
basis_idx = rational_basis(rows)
T_34 = [triples[i] for i in basis_idx]
t0 = time.time()
ok34 = is_l19_gar(T_34, n_trials=25)
print(f"L_19 random IAR-34 GAR check: ok={ok34} ({time.time()-t0:.2f}s)")
