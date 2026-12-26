"""W37 v0.3 — v0.2 (H75 w37_prune.py) + exact Gordan sign pruning.
Gordan: exists c with N c > 0  <=>  no y >= 0, y != 0 with N^T y = 0.  A float simplex only PROPOSES the support of y;
a branch is pruned only if the exact rational null space of N^T restricted to that support is 1-dim and strictly one-signed
(an exact certificate that no all-positive and no all-negative lambda exists). Otherwise nothing is pruned (sound)."""
import sys, os
import numpy as np
from scipy.optimize import linprog
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "H75_W37v02_PRUNED_L19"))
import w37_prune
from w37_prune import Pruned
from w37_angle import nullspace

_base = w37_prune.prune_reason
STATS = {"gordan_calls": 0, "gordan_prunes": 0}


def vectors(rows, assigned):
    piv = {p for p, _ in rows}
    free = [k for k in assigned if k not in piv]
    vecs = [tuple(-R.get(f, 0) for f in free) for p, R in rows]
    vecs += [tuple(1 if g == f else 0 for g in free) for f in free]
    return vecs, len(free)


def prune_reason(rows, assigned):
    r = _base(rows, assigned)
    if r:
        return r
    vecs, k = vectors(rows, assigned)
    if k == 0 or len(vecs) <= 2:
        return None
    STATS["gordan_calls"] += 1
    A = np.array([[float(v[j]) for v in vecs] for j in range(k)] + [[1.0] * len(vecs)])
    b = np.zeros(k + 1); b[-1] = 1.0
    res = linprog(np.zeros(len(vecs)), A_eq=A, b_eq=b, bounds=(0, None), method="highs-ds")
    if res.status != 0:
        return None
    S = [i for i, y in enumerate(res.x) if y > 1e-9]
    M = [[vecs[i][j] for i in S] for j in range(k)]
    N = nullspace(M, len(S))
    if len(N) == 1 and (all(x > 0 for x in N[0]) or all(x < 0 for x in N[0])):
        STATS["gordan_prunes"] += 1
        return "sign"  # exact Gordan certificate: y = N[0] on support S
    return None


w37_prune.prune_reason = prune_reason  # gar_pruned looks the name up at call time
Gordan = Pruned
