#!/usr/bin/env python3
"""
Exact finite-domain equivalence, irredundancy, and ES(4)=5 SAT/UNSAT verifier
for the one-bit signotope convexity indicator encoding (version 1.0.2-rc1).
Pure stdlib, integer-only, zero floats/asserts/divisions/eval_exec.
"""

from __future__ import annotations

import itertools
import math


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def eval_cnf(clauses: list[list[int]], assign: dict[int, int]) -> bool:
    for cl in clauses:
        sat = False
        for lit in cl:
            v = abs(lit)
            val = assign[v]
            if (lit > 0 and val == 1) or (lit < 0 and val == 0):
                sat = True
                break
        if not sat:
            return False
    return True


def verify_signotope_truth_table() -> None:
    """Exhaustively check all 16 tuples (x1,x2,x3,x4) and irredundancy of all 4 indicator clauses."""
    signotope_clauses = []
    for u, v, w in ((1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)):
        signotope_clauses.append([-u, v, -w])
        signotope_clauses.append([u, -v, w])

    indicator_clauses = [
        [1, 4, -5],
        [-1, -4, -5],
        [-2, 3, -5],
        [2, -3, -5],
    ]

    signotope_tuples = []
    convex_tuples = []
    nonconvex_tuples = []

    for bits in itertools.product((0, 1), repeat=4):
        x1, x2, x3, x4 = bits
        assign = {1: x1, 2: x2, 3: x3, 4: x4}
        if eval_cnf(signotope_clauses, assign):
            signotope_tuples.append(bits)
            odd_parity = ((x1 + x2 + x3 + x4) & 1) == 1
            factor_cond = (x1 != x4) and (x2 == x3)
            require(
                odd_parity == factor_cond,
                f"equivalence failed on signotope tuple {bits}: odd={odd_parity}, factor={factor_cond}",
            )
            if odd_parity:
                nonconvex_tuples.append(bits)
            else:
                convex_tuples.append(bits)

            # Check y=1 admissibility under all 4 indicator clauses
            assign_y1 = {1: x1, 2: x2, 3: x3, 4: x4, 5: 1}
            y1_ok = eval_cnf(indicator_clauses, assign_y1)
            require(y1_ok == odd_parity, f"indicator y=1 mismatch on {bits}")

    require(len(signotope_tuples) == 8, f"expected 8 signotope tuples, got {len(signotope_tuples)}")
    require(len(convex_tuples) == 4, f"expected 4 convex tuples, got {len(convex_tuples)}")
    require(len(nonconvex_tuples) == 4, f"expected 4 nonconvex tuples, got {len(nonconvex_tuples)}")

    # Irredundancy: dropping any single indicator clause admits at least one convex tuple with y=1
    for drop_idx in range(4):
        reduced = [cl for i, cl in enumerate(indicator_clauses) if i != drop_idx]
        cheating = []
        for bits in convex_tuples:
            x1, x2, x3, x4 = bits
            assign_y1 = {1: x1, 2: x2, 3: x3, 4: x4, 5: 1}
            if eval_cnf(reduced, assign_y1):
                cheating.append(bits)
        require(
            len(cheating) == 1,
            f"dropping indicator clause {drop_idx} should admit exactly 1 cheating convex tuple, got {cheating}",
        )


def build_sig12_cnf(n: int, k: int, drop_ind_idx: int = -1, include_signotope: bool = True) -> tuple[int, list[list[int]]]:
    tv: dict[tuple[int, int, int], int] = {}
    vid = 1
    for i, j, l in itertools.combinations(range(n), 3):
        tv[(i, j, l)] = vid
        vid += 1
    bt = vid - 1
    clauses: list[list[int]] = []
    y_map: dict[tuple[int, int, int, int], int] = {}
    for idx, (a, b, c, d) in enumerate(itertools.combinations(range(n), 4)):
        y = bt + 1 + idx
        y_map[(a, b, c, d)] = y
        x1, x2, x3, x4 = tv[(a, b, c)], tv[(a, b, d)], tv[(a, c, d)], tv[(b, c, d)]
        if include_signotope:
            for u, v, w in ((x1, x2, x3), (x1, x2, x4), (x1, x3, x4), (x2, x3, x4)):
                clauses.append([-u, v, -w])
                clauses.append([u, -v, w])
        ind = [[x1, x4, -y], [-x1, -x4, -y], [-x2, x3, -y], [x2, -x3, -y]]
        for ci, cl in enumerate(ind):
            if ci != drop_ind_idx:
                clauses.append(cl)
    for K in itertools.combinations(range(n), k):
        clauses.append([y_map[Q] for Q in itertools.combinations(K, 4)])
    nvars = bt + len(y_map)
    return nvars, clauses


def dpll_sat(clauses: list[list[int]], nvars: int) -> bool:
    """Simple pure-Python DPLL with unit propagation for small exact benchmarks (n <= 5)."""
    def solve(cur_clauses: list[list[int]], assign: dict[int, bool]) -> bool:
        while True:
            new_clauses: list[list[int]] = []
            unit_lit = 0
            for cl in cur_clauses:
                sat = False
                unassigned: list[int] = []
                for lit in cl:
                    v = abs(lit)
                    if v in assign:
                        if (lit > 0) == assign[v]:
                            sat = True
                            break
                    else:
                        unassigned.append(lit)
                if sat:
                    continue
                if not unassigned:
                    return False
                if len(unassigned) == 1 and unit_lit == 0:
                    unit_lit = unassigned[0]
                new_clauses.append(unassigned)
            if not new_clauses:
                return True
            if unit_lit != 0:
                assign = dict(assign)
                assign[abs(unit_lit)] = unit_lit > 0
                cur_clauses = new_clauses
                continue
            cur_clauses = new_clauses
            break

        branch_var = abs(cur_clauses[0][0])
        for val in (True, False):
            nxt = dict(assign)
            nxt[branch_var] = val
            if solve(cur_clauses, nxt):
                return True
        return False

    return solve(clauses, {})


def verify_es4_minimality() -> None:
    nv4, cl4 = build_sig12_cnf(4, 4)
    require(nv4 == 5 and len(cl4) == 13, f"ES(4) n=4 size mismatch: {nv4}, {len(cl4)}")
    require(dpll_sat(cl4, nv4), "ES(4) n=4 k=4 should be SAT")

    nv5, cl5 = build_sig12_cnf(5, 4)
    require(nv5 == 15 and len(cl5) == 65, f"ES(4) n=5 size mismatch: {nv5}, {len(cl5)}")
    require(not dpll_sat(cl5, nv5), "ES(4) n=5 k=4 should be UNSAT")

    for drop_idx in range(4):
        nv_d, cl_d = build_sig12_cnf(5, 4, drop_ind_idx=drop_idx)
        require(len(cl_d) == 60, f"expected 60 clauses when dropping indicator {drop_idx}")
        require(
            dpll_sat(cl_d, nv_d),
            f"ES(4) n=5 k=4 with indicator clause {drop_idx} dropped should become SAT",
        )

    nv_ns, cl_ns = build_sig12_cnf(5, 4, include_signotope=False)
    require(len(cl_ns) == 25, "expected 25 clauses without signotope axioms")
    require(not dpll_sat(cl_ns, nv_ns), "ES(4) n=5 k=4 without signotope axioms remains UNSAT")


def verify_n33_counts() -> None:
    n, k = 33, 7
    c3 = math.comb(n, 3)
    c4 = math.comb(n, 4)
    c7 = math.comb(n, k)
    require(c3 == 5456 and c4 == 40920 and c7 == 4272048, "binomial count mismatch")
    require(c3 + c4 == 46376, "one-indicator variable count mismatch")
    require(12 * c4 == 491040, "12-clause 4-set count mismatch")
    require(8 * c4 == 327360, "8-clause 4-set count mismatch")
    require(4 * c4 == 163680, "4-clause 4-set count mismatch")
    require(71 * c4 == 2905320, "baseline 4-set count mismatch")


def main() -> None:
    verify_signotope_truth_table()
    verify_es4_minimality()
    verify_n33_counts()
    print("MINIMALITY AND EQUIVALENCE VERIFIED: 8 signotope tuples, 4 irredundant indicator clauses, ES(4)=5")


if __name__ == "__main__":
    main()
