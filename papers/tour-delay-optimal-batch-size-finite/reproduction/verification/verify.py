#!/usr/bin/env python3
"""Exact rational verification suite for SELF-25021820-H1:
In-Tour Delay, Optimal Batch Size, and Finite-Rider Capacity in Fixed-Tour Meal-Delivery Batching.

Pure-rational arithmetic (fractions.Fraction) with zero floats, zero assert statements,
zero / or // division operators, and zero eval/exec calls.
"""

import ast
from fractions import Fraction
import inspect
import sys


def qdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("qdiv divisor is zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def check_ast_purity(src):
    tree = ast.parse(src)
    assert_count = 0
    div_count = 0
    floordiv_count = 0
    float_lit_count = 0
    float_call_count = 0
    eval_exec_count = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            assert_count = assert_count + 1
        elif isinstance(node, ast.Div):
            div_count = div_count + 1
        elif isinstance(node, ast.FloorDiv):
            floordiv_count = floordiv_count + 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lit_count = float_lit_count + 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_call_count = float_call_count + 1
            elif node.func.id in ("eval", "exec"):
                eval_exec_count = eval_exec_count + 1

    ok = (
        assert_count == 0
        and div_count == 0
        and floordiv_count == 0
        and float_lit_count == 0
        and float_call_count == 0
        and eval_exec_count == 0
    )
    return ok, {
        "assert": assert_count,
        "div": div_count,
        "floordiv": floordiv_count,
        "float": float_lit_count + float_call_count,
        "eval_exec": eval_exec_count,
    }


def batch_wait(n, delta):
    return qdiv(Fraction(n - 1), Fraction(2) * Fraction(delta))


def gate_1_in_tour_delay():
    tau1 = Fraction(12)
    tau2 = Fraction(18)
    s = qdiv(Fraction(2) * tau1 - tau2, Fraction(2))  # 3
    if s != Fraction(3):
        raise ValueError("Baseline saving mismatch")

    # Baseline d1 = 12, d2 = 18 => Delta_tour = 3
    d1_base = Fraction(12)
    delta_tour_base = qdiv((d1_base - tau1) + (tau2 - tau1), Fraction(2))
    if delta_tour_base != Fraction(3):
        raise ValueError("Baseline in-tour delay mismatch")

    # At alpha = 1, s_eff = s - alpha * Delta_tour == 0 -> feasibility collapse
    if s - Fraction(1) * delta_tour_base != Fraction(0):
        raise ValueError("Alpha=1 collapse failed")

    # Sweep alpha < 1: exact crossover delta*(alpha) = alpha / (2*(s - alpha*Delta_tour))
    alphas = [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]
    for alpha in alphas:
        s_eff = s - alpha * delta_tour_base
        if s_eff <= 0:
            raise ValueError("Expected positive s_eff for alpha < 1")
        d_star = qdiv(alpha, Fraction(2) * s_eff)
        # Verify exact equality: alpha * W_batch(2, d_star) + alpha * Delta_tour == s
        lhs = alpha * batch_wait(2, d_star) + alpha * delta_tour_base
        if lhs != s:
            raise ValueError("Crossover identity failed for alpha")

    # Fast-first-drop case: d1 = 10 < tau1 = 12 => Delta_tour = (-2 + 6)/2 = 2
    d1_fast = Fraction(10)
    delta_tour_fast = qdiv((d1_fast - tau1) + (tau2 - tau1), Fraction(2))
    if delta_tour_fast != Fraction(2):
        raise ValueError("Fast-first-drop delay mismatch")
    d_star_fast_a1 = qdiv(Fraction(1), Fraction(2) * (s - delta_tour_fast))
    if d_star_fast_a1 != Fraction(1, 2):
        raise ValueError("Fast-first-drop alpha=1 crossover mismatch")

    return len(alphas) + 1


def affine_cost(n, delta, tau0, c):
    return batch_wait(n, delta) + c + qdiv(tau0, Fraction(n))


def gate_2_optimal_batch_size():
    tau0 = Fraction(6)
    c = Fraction(6)
    # Check discrete convexity for n = 2..8 at delta = 1/2
    d_test = Fraction(1, 2)
    for n in range(2, 9):
        c_prev = affine_cost(n - 1, d_test, tau0, c)
        c_curr = affine_cost(n, d_test, tau0, c)
        c_next = affine_cost(n + 1, d_test, tau0, c)
        sec_diff = c_next - Fraction(2) * c_curr + c_prev
        expected_sec_diff = qdiv(Fraction(2) * tau0, Fraction((n - 1) * n * (n + 1)))
        if sec_diff != expected_sec_diff or sec_diff <= 0:
            raise ValueError("Discrete convexity failed")

    # Verify exact threshold delta_{n -> n+1} = n*(n+1)/(2*tau0) for n=1..5
    for n in range(1, 6):
        d_thresh = qdiv(Fraction(n * (n + 1)), Fraction(2) * tau0)
        if affine_cost(n + 1, d_thresh, tau0, c) != affine_cost(n, d_thresh, tau0, c):
            raise ValueError("Batch-size threshold tie failed")
        # Below threshold, n beats n+1; above threshold, n+1 beats n
        d_low = d_thresh * Fraction(9, 10)
        d_high = d_thresh * Fraction(11, 10)
        if affine_cost(n, d_low, tau0, c) >= affine_cost(n + 1, d_low, tau0, c):
            raise ValueError("Below-threshold ordering failed")
        if affine_cost(n + 1, d_high, tau0, c) >= affine_cost(n, d_high, tau0, c):
            raise ValueError("Above-threshold ordering failed")

    # Dinner peak delta=1: C(3,1) == C(4,1) == 9 < C(2,1) = 19/2 < C(1,1) = 12
    c1 = affine_cost(1, Fraction(1), tau0, c)
    c2 = affine_cost(2, Fraction(1), tau0, c)
    c3 = affine_cost(3, Fraction(1), tau0, c)
    c4 = affine_cost(4, Fraction(1), tau0, c)
    if not (c3 == Fraction(9) and c4 == Fraction(9) and c2 == Fraction(19, 2) and c1 == Fraction(12)):
        raise ValueError("Dinner-peak batch comparison mismatch")

    return 5


def md1_wait(lam, svc):
    rho = lam * svc
    if rho >= 1:
        raise ValueError("Unstable M/D/1 queue")
    return qdiv(rho * svc, Fraction(2) * (Fraction(1) - rho))


def gate_3_finite_rider_capacity():
    tau1 = Fraction(12)
    tau2 = Fraction(18)
    K = Fraction(6)
    svc1 = qdiv(tau1, K)  # 2 min per order
    svc2 = qdiv(tau2, K)  # 3 min per batch

    # Capacity-extension window: delta in [K/tau1, 2K/tau2) = [1/2, 2/3)
    deltas_window = [Fraction(1, 2), Fraction(7, 12), Fraction(5, 8)]
    for d in deltas_window:
        rho1 = d * svc1
        rho2 = qdiv(d, Fraction(2)) * svc2
        if rho1 < 1 or rho2 >= 1:
            raise ValueError("Capacity-extension stability window failed")
        # Paired queue wait is finite and exact
        w_q2 = md1_wait(qdiv(d, Fraction(2)), svc2)
        if w_q2 <= 0:
            raise ValueError("Positive M/D/1 wait expected")

    # Subcritical comparison at delta = 1/3 (both stable: rho1=2/3, rho2=1/2)
    d_sub = Fraction(1, 3)
    wq1_sub = md1_wait(d_sub, svc1)
    wq2_sub = md1_wait(qdiv(d_sub, Fraction(2)), svc2)
    if wq1_sub != Fraction(2) or wq2_sub != Fraction(3, 2):
        raise ValueError("Subcritical M/D/1 wait mismatch")

    return len(deltas_window)


def gate_4_negative_controls():
    # NC1: alpha = 1 with d1=12, tau2=18 has zero effective saving (no crossover)
    s = Fraction(3)
    delta_tour = Fraction(3)
    if s - delta_tour != Fraction(0):
        raise ValueError("NC1 failed")
    # NC2: At delta = 1/20, n=2 is worse than n=1 (C(2)=19 > C(1)=12)
    if affine_cost(2, Fraction(1, 20), Fraction(6), Fraction(6)) <= affine_cost(1, Fraction(1, 20), Fraction(6), Fraction(6)):
        raise ValueError("NC2 failed")
    # NC3: Above paired capacity 2K/tau2 = 2/3 (at delta = 3/4, K=6), rho2 >= 1
    rho2_over = qdiv(Fraction(3, 4), Fraction(2)) * qdiv(Fraction(18), Fraction(6))
    if rho2_over < Fraction(1):
        raise ValueError("NC3 failed")
    return 3


def main():
    g1 = gate_1_in_tour_delay()
    g2 = gate_2_optimal_batch_size()
    g3 = gate_3_finite_rider_capacity()
    g4 = gate_4_negative_controls()

    src = inspect.getsource(sys.modules[__name__])
    ast_ok, ast_rep = check_ast_purity(src)
    if not ast_ok:
        raise ValueError("AST purity check failed")

    print(
        "MEAL_DELIVERY_H1_PASS | alpha_cases={0} | batch_thresh={1} | cap_window={2} | "
        "negative_controls={3} | ast={4}/{5}/{6}/{7}/{8}".format(
            g1,
            g2,
            g3,
            g4,
            ast_rep["float"],
            ast_rep["assert"],
            ast_rep["div"],
            ast_rep["floordiv"],
            ast_rep["eval_exec"],
        )
    )


if __name__ == "__main__":
    main()
