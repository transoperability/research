#!/usr/bin/env python3
"""Independent (-O immune) CP-SAT infeasibility checker for MFHG grand coalitions n=4..10.

Verifies exact integer cross-multiplied bipartition infeasibility:
- General signed directed weights w_ij in [-10000, 10000] for n = 4..8
- Non-negative symmetric and directed weights w_ij in [0, 10000] for n = 9, 10
Includes POSITIVE_CHECK (FHG grand coalition K_n feasible) and BOUNDARY_CHECK (weak MFHG margin>=0 K_n feasible).
"""

import signal
import sys
from ortools.sat.python import cp_model

# --time-scale K multiplies every solver limit and the process alarm (slower or loaded machines); required statuses unchanged
TIME_SCALE = float(sys.argv[sys.argv.index("--time-scale") + 1]) if "--time-scale" in sys.argv else 1.0


def fail(msg):
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def solve_grand_coalition(n, symmetric, nonneg, mode="MFHG", min_margin=1, timeout_s=12.0):
    """Test whether an n-agent grand coalition beats all bipartitions by >= min_margin."""
    parts = []
    for mask_a in range(1, 1 << n):
        if not (mask_a & 1) or mask_a == (1 << n) - 1:
            continue
        A = tuple(i for i in range(n) if (mask_a >> i) & 1)
        B = tuple(i for i in range(n) if not ((mask_a >> i) & 1))
        parts.append((A, B))

    model = cp_model.CpModel()
    lb = 0 if nonneg else -10000
    W = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if symmetric and j < i:
                W[i][j] = W[j][i]
            else:
                W[i][j] = model.NewIntVar(lb, 10000, f"w_{i}_{j}")

    sum_N = [sum(W[i][j] for j in range(n) if j != i) for i in range(n)]
    for i in range(n - 1):
        model.Add(sum_N[i] >= sum_N[i + 1])

    den_N = n if mode == "FHG" else (n - 1)
    needed = set()
    for p in parts:
        for c in p:
            m = 0
            for u in c:
                m |= 1 << u
            for u in c:
                needed.add((u, m, len(c)))

    zp, zn = {}, {}
    for (i, mask, k) in needed:
        if k == 1:
            l, r = sum_N[i], 0
        else:
            den_S = k if mode == "FHG" else (k - 1)
            sum_S = sum(W[i][j] for j in range(n) if j != i and ((mask >> j) & 1))
            l, r = den_S * sum_N[i], den_N * sum_S
        zp[(i, mask)] = model.NewBoolVar(f"p_{i}_{mask}")
        zn[(i, mask)] = model.NewBoolVar(f"n_{i}_{mask}")
        model.Add(zp[(i, mask)] + zn[(i, mask)] <= 1)
        model.Add(l > r).OnlyEnforceIf(zp[(i, mask)])
        model.Add(l >= r).OnlyEnforceIf(zn[(i, mask)].Not())

    for p in parts:
        t = []
        for c in p:
            m = 0
            for u in c:
                m |= 1 << u
            for u in c:
                t.append(zp[(u, m)] - zn[(u, m)])
        model.Add(sum(t) >= min_margin)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = timeout_s * TIME_SCALE
    solver.parameters.num_search_workers = 8
    st = solver.Solve(model)
    return solver.StatusName(st), solver.WallTime()


def main():
    signal.alarm(int(60 * TIME_SCALE))
    # 1. POSITIVE_CHECK: FHG grand coalition on n=4, 6 is FEASIBLE (K_n)
    for n in (4, 6):
        st, _ = solve_grand_coalition(n, True, True, mode="FHG", min_margin=1, timeout_s=3.0)
        if st not in ("OPTIMAL", "FEASIBLE"):
            fail(f"POSITIVE_CHECK FHG n={n} failed: {st}")

    # 2. BOUNDARY_CHECK: MFHG weak popularity (min_margin=0) on n=4, 6 is FEASIBLE
    for n in (4, 6):
        st, _ = solve_grand_coalition(n, True, True, mode="MFHG", min_margin=0, timeout_s=3.0)
        if st not in ("OPTIMAL", "FEASIBLE"):
            fail(f"BOUNDARY_CHECK MFHG weak n={n} failed: {st}")

    # 3. Signed directed MFHG INFEASIBLE for n=4..8
    cases = [
        (4, False, False, 3.0),
        (5, False, False, 3.0),
        (6, False, False, 4.0),
        (7, False, False, 4.0),
        (8, False, False, 5.0),
        (9, True, True, 5.0),
        (9, False, True, 6.0),
        (10, True, True, 10.0),
        (10, False, True, 10.0),
    ]
    for n, sym, nonneg, tmax in cases:
        st, dt = solve_grand_coalition(n, sym, nonneg, mode="MFHG", min_margin=1, timeout_s=tmax)
        if st != "INFEASIBLE":
            fail(f"MFHG n={n} sym={sym} nonneg={nonneg} expected INFEASIBLE, got {st} ({dt:.2f}s)")

    print(
        "PASS: verify_mfhg_grand_n10 (-O immune): "
        "POSITIVE_CHECK(FHG n=4,6) + BOUNDARY_CHECK(weak MFHG n=4,6) FEASIBLE; "
        "MFHG n=4..8 signed dir + n=9,10 sym & dir nonneg ALL INFEASIBLE."
    )


if __name__ == "__main__":
    main()
