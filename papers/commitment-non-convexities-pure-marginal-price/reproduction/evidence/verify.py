#!/usr/bin/env python3
"""Exact rational verifier for SELF-25063508-H1:
Commitment Non-Convexities, Pure-Marginal Price Regressivity, and Make-Whole Equivalence.
Strictly adheres to AST 5-ZERO (no float, assert, /, //, eval/exec) and Dual-Mode invariance.
"""

import ast
from fractions import Fraction
import os
import sys


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def solve_uc_3unit(
    d: Fraction,
    q_min: tuple,
    q_max: tuple,
    c: tuple,
    f_cost: tuple,
):
    """Exact exhaustive enumeration over all 2^3 commitment vectors u in {0,1}^3.
    For each feasible commitment u, solves exact continuous dispatch via merit order
    over committed units (minimum output first, then variable-cost merit order).
    Returns (best_cost, best_u, best_q, marginal_idx).
    """
    best_cost = None
    best_u = None
    best_q = None
    best_m = None

    order = sorted(range(3), key=lambda i: (c[i], i))

    for mask in range(1, 8):
        u = ((mask >> 0) & 1, (mask >> 1) & 1, (mask >> 2) & 1)
        min_sum = sum(u[i] * q_min[i] for i in range(3))
        max_sum = sum(u[i] * q_max[i] for i in range(3))
        if d < min_sum or d > max_sum:
            continue

        q = [u[i] * q_min[i] for i in range(3)]
        rem = d - min_sum
        marginal = None
        for i in order:
            if u[i] == 0:
                continue
            headroom = q_max[i] - q_min[i]
            if rem > 0:
                add = rem if rem <= headroom else headroom
                q[i] = q[i] + add
                rem = rem - add
                if add > 0:
                    marginal = i
            if marginal is None and q[i] > 0:
                marginal = i
        # If rem == 0 initially (all at q_min), marginal is the highest-cost committed unit with q_i > 0
        # or if a unit is strictly interior (q_min[i] < q[i] < q_max[i]), that unit sets the marginal price.
        interior = [i for i in order if u[i] == 1 and q[i] > q_min[i] and q[i] < q_max[i]]
        if interior:
            marginal = interior[-1]
        else:
            active = [i for i in order if u[i] == 1 and q[i] > 0]
            marginal = active[-1]

        total_cost = sum(u[i] * f_cost[i] + c[i] * q[i] for i in range(3))
        if best_cost is None or total_cost < best_cost:
            best_cost = total_cost
            best_u = u
            best_q = tuple(q)
            best_m = marginal

    require(best_cost is not None, f"Infeasible demand {d}")
    return best_cost, best_u, best_q, best_m


def convex_hull_price(d: Fraction, q_max: tuple, c: tuple, f_cost: tuple) -> tuple:
    """Exact convex-hull (LP relaxation) marginal price when q_min = 0.
    Returns (p_ch, lp_cost).
    """
    slopes = [c[i] + f_cost[i] * Fraction(1, q_max[i]) if isinstance(q_max[i], int) else c[i] + f_cost[i] * Fraction(1) for i in range(3)]
    # Exact Fraction division without '/' operator: Fraction(f_cost[i].numerator, f_cost[i].denominator * q_max[i])
    slopes = []
    for i in range(3):
        f_i = Fraction(f_cost[i])
        q_i = Fraction(q_max[i])
        per_mwh = Fraction(f_i.numerator * q_i.denominator, f_i.denominator * q_i.numerator)
        slopes.append(Fraction(c[i]) + per_mwh)

    order = sorted(range(3), key=lambda i: (slopes[i], i))
    rem = d
    lp_cost = Fraction(0)
    p_ch = None
    for i in order:
        if rem <= 0:
            break
        take = rem if rem <= q_max[i] else q_max[i]
        lp_cost = lp_cost + slopes[i] * take
        rem = rem - take
        p_ch = slopes[i]
    require(rem == 0, "Infeasible LP demand")
    return p_ch, lp_cost


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    fa = Fraction(a)
    fb = Fraction(b)
    require(fb != 0, "Zero denominator")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def check_ast_5_zero(filepath: str) -> None:
    with open(filepath, "r", encoding="utf-8") as f:
        source = f.read()
    tree = ast.parse(source, filename=filepath)
    counts = {"float": 0, "assert": 0, "div": 0, "floordiv": 0, "eval_exec": 0}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float"] = counts["float"] + 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float"] = counts["float"] + 1
            elif node.func.id in ("eval", "exec"):
                counts["eval_exec"] = counts["eval_exec"] + 1
        elif isinstance(node, ast.Assert):
            counts["assert"] = counts["assert"] + 1
        elif isinstance(node, ast.Div):
            counts["div"] = counts["div"] + 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] = counts["floordiv"] + 1
    for k, v in counts.items():
        require(v == 0, f"AST 5-ZERO violation: {k}={v}")


def main() -> None:
    check_ast_5_zero(os.path.abspath(__file__))

    # =========================================================================
    # Example A: Fixed-Cost Commitment Switching (q_min = 0, a_i = 0)
    # =========================================================================
    q_min_A = (Fraction(0), Fraction(0), Fraction(0))
    q_max_A = (Fraction(62), Fraction(38), Fraction(25))
    c_A = (Fraction(30), Fraction(50), Fraction(90))
    f_A = (Fraction(0), Fraction(900), Fraction(0))

    d_hi = Fraction(95)
    d_lo = Fraction(80)

    cost_hi, u_hi, q_hi, m_hi = solve_uc_3unit(d_hi, q_min_A, q_max_A, c_A, f_A)
    cost_lo, u_lo, q_lo, m_lo = solve_uc_3unit(d_lo, q_min_A, q_max_A, c_A, f_A)

    require(u_hi == (1, 1, 0) and q_hi == (62, 33, 0) and m_hi == 1, f"ExA hi mismatch: {u_hi}, {q_hi}, {m_hi}")
    require(cost_hi == 4410, f"ExA cost_hi mismatch: {cost_hi}")
    require(u_lo == (1, 0, 1) and q_lo == (62, 0, 18) and m_lo == 2, f"ExA lo mismatch: {u_lo}, {q_lo}, {m_lo}")
    require(cost_lo == 3480, f"ExA cost_lo mismatch: {cost_lo}")

    p_hi_A = c_A[m_hi]
    p_lo_A = c_A[m_lo]
    require(p_hi_A == 50 and p_lo_A == 90, "ExA prices mismatch")
    rel_jump_A = frac_div(p_lo_A - p_hi_A, p_hi_A)
    require(rel_jump_A == Fraction(4, 5), f"ExA jump mismatch: {rel_jump_A}")

    # Regime M expenditure at d_hi vs d_lo
    e_m_hi = p_hi_A * d_hi + f_A[1]  # 50*95 + 900 = 5650
    e_m_lo = p_lo_A * d_lo           # 90*80 = 7200
    require(e_m_hi == 5650 and e_m_lo == 7200, "ExA Regime M exp mismatch")
    exp_jump_A = frac_div(e_m_lo - e_m_hi, e_m_hi)
    require(exp_jump_A == Fraction(31, 113), f"ExA exp jump mismatch: {exp_jump_A}")

    # =========================================================================
    # Example B: Minimum-Output Floor Exclusion (F_i = 0, a_i = 0)
    # =========================================================================
    q_min_B = (Fraction(58), Fraction(25), Fraction(0))
    q_max_B = (Fraction(62), Fraction(38), Fraction(25))
    c_B = (Fraction(30), Fraction(50), Fraction(90))
    f_B = (Fraction(0), Fraction(0), Fraction(0))

    cost_hi_B, u_hi_B, q_hi_B, m_hi_B = solve_uc_3unit(d_hi, q_min_B, q_max_B, c_B, f_B)
    cost_lo_B, u_lo_B, q_lo_B, m_lo_B = solve_uc_3unit(d_lo, q_min_B, q_max_B, c_B, f_B)

    require(u_hi_B == (1, 1, 0) and q_hi_B == (62, 33, 0) and m_hi_B == 1, "ExB hi mismatch")
    require(u_lo_B == (1, 0, 1) and q_lo_B == (62, 0, 18) and m_lo_B == 2, "ExB lo mismatch")
    require(c_B[m_hi_B] == 50 and c_B[m_lo_B] == 90, "ExB prices mismatch")

    e_b_hi = c_B[m_hi_B] * d_hi
    e_b_lo = c_B[m_lo_B] * d_lo
    require(e_b_hi == 4750 and e_b_lo == 7200, "ExB exp mismatch")
    require(frac_div(e_b_lo - e_b_hi, e_b_hi) == Fraction(49, 95), "ExB exp jump mismatch")

    # =========================================================================
    # Example C: Theorem 2 (Regime U vs Regime M Excess Expenditure)
    # =========================================================================
    d_C = Fraction(100)
    q1_C = Fraction(62)
    q2_C = Fraction(38)
    f2_C = Fraction(950)
    s_B = frac_div(q1_C, d_C)
    require(s_B == Fraction(31, 50), "ExC s_B mismatch")

    e_m_C = Fraction(50) * d_C + f2_C  # 5950
    a2_C = frac_div(f2_C, q2_C)        # 25
    e_u_C = (Fraction(50) + a2_C) * d_C  # 7500
    delta_um = e_u_C - e_m_C
    formula_um = frac_div(s_B, Fraction(1) - s_B) * f2_C
    require(delta_um == 1550 and delta_um == formula_um, f"ExC formula mismatch: {delta_um} vs {formula_um}")
    require(frac_div(delta_um, f2_C) == Fraction(31, 19), "ExC multiplier mismatch")

    # =========================================================================
    # Example D: Theorem 3 (Convex-Hull Pricing Monotonicity & Duality Gap)
    # =========================================================================
    p_ch_lo, lp_cost_lo = convex_hull_price(d_lo, q_max_A, c_A, f_A)
    p_ch_hi, lp_cost_hi = convex_hull_price(d_hi, q_max_A, c_A, f_A)
    require(p_ch_lo == Fraction(1400, 19) and p_ch_hi == Fraction(1400, 19), "ExD p_ch mismatch")
    require(p_ch_lo <= p_ch_hi, "ExD monotonicity failed")

    duality_gap_lo = cost_lo - lp_cost_lo
    lost_opp_lo = (c_A[2] - p_ch_lo) * q_lo[2]
    require(duality_gap_lo == Fraction(5580, 19) and duality_gap_lo == lost_opp_lo, "ExD duality gap mismatch")

    # =========================================================================
    # Negative Controls (Theorem 4)
    # =========================================================================
    # NEGCTRL 1: Baseline limit (F_i = 0, q_min = 0) -> monotone
    _, _, _, m_nc1_hi = solve_uc_3unit(d_hi, q_min_A, q_max_A, c_A, f_B)
    _, _, _, m_nc1_lo = solve_uc_3unit(d_lo, q_min_A, q_max_A, c_A, f_B)
    require(c_A[m_nc1_lo] <= c_A[m_nc1_hi], "NEGCTRL 1 failed")

    # NEGCTRL 2: Convex-hull pricing across grid D in {60, 70, 80, 90, 95, 100} -> monotone
    prev_p = Fraction(0)
    for d_val in (60, 70, 80, 90, 95, 100):
        p_cur, _ = convex_hull_price(Fraction(d_val), q_max_A, c_A, f_A)
        require(p_cur >= prev_p, f"NEGCTRL 2 failed at {d_val}")
        prev_p = p_cur

    print(
        f"SELF_25063508_H1_PASS "
        f"exA_jump={rel_jump_A} exA_exp_jump={exp_jump_A} "
        f"exB_p_hi={c_B[m_hi_B]} exB_p_lo={c_B[m_lo_B]} "
        f"exC_delta_um={delta_um} exD_p_ch={p_ch_lo} exD_gap={duality_gap_lo} "
        f"ast_5_zero=PASS"
    )


if __name__ == "__main__":
    main()
