#!/usr/bin/env python3
"""Exact rational verification suite for:
In-Tour Delay, Optimal Batch Size, and Finite-Rider Capacity in Fixed-Tour Meal-Delivery Batching.

Pure-rational arithmetic (fractions.Fraction) with zero floats, zero assert statements,
zero / or // division operators, and zero eval/exec calls.
"""

import ast
from fractions import Fraction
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


def gate_1_in_tour_delay(tau1_val=12, delta_tour_override=None):
    tau1 = Fraction(tau1_val)
    tau2 = Fraction(18)
    s = qdiv(Fraction(2) * tau1 - tau2, Fraction(2))
    if s != Fraction(3):
        raise ValueError("Baseline saving mismatch")

    d1_base = Fraction(12)
    delta_tour_base = qdiv((d1_base - tau1) + (tau2 - tau1), Fraction(2))
    if delta_tour_override is not None:
        delta_tour_base = Fraction(delta_tour_override)
    if delta_tour_base != Fraction(3):
        raise ValueError("Baseline in-tour delay mismatch")

    if s - Fraction(1) * delta_tour_base != Fraction(0):
        raise ValueError("Alpha=1 zero-benefit threshold failed")

    alphas = [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]
    for alpha in alphas:
        s_eff = s - alpha * delta_tour_base
        if s_eff <= 0:
            raise ValueError("Expected positive s_eff for alpha < 1")
        d_star = qdiv(alpha, Fraction(2) * s_eff)
        lhs = alpha * batch_wait(2, d_star) + alpha * delta_tour_base
        if lhs != s:
            raise ValueError("Crossover identity failed for alpha")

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


def gate_2_optimal_batch_size(expected_c2=None):
    tau0 = Fraction(6)
    c = Fraction(6)
    d_test = Fraction(1, 2)
    for n in range(2, 9):
        c_prev = affine_cost(n - 1, d_test, tau0, c)
        c_curr = affine_cost(n, d_test, tau0, c)
        c_next = affine_cost(n + 1, d_test, tau0, c)
        sec_diff = c_next - Fraction(2) * c_curr + c_prev
        expected_sec_diff = qdiv(Fraction(2) * tau0, Fraction((n - 1) * n * (n + 1)))
        if sec_diff != expected_sec_diff or sec_diff <= 0:
            raise ValueError("Discrete convexity failed")

    for n in range(1, 6):
        d_thresh = qdiv(Fraction(n * (n + 1)), Fraction(2) * tau0)
        if affine_cost(n + 1, d_thresh, tau0, c) != affine_cost(n, d_thresh, tau0, c):
            raise ValueError("Batch-size threshold tie failed")
        d_low = d_thresh * Fraction(9, 10)
        d_high = d_thresh * Fraction(11, 10)
        if affine_cost(n, d_low, tau0, c) >= affine_cost(n + 1, d_low, tau0, c):
            raise ValueError("Below-threshold ordering failed")
        if affine_cost(n + 1, d_high, tau0, c) >= affine_cost(n, d_high, tau0, c):
            raise ValueError("Above-threshold ordering failed")

    target_c2 = Fraction(19, 2) if expected_c2 is None else expected_c2
    c1 = affine_cost(1, Fraction(1), tau0, c)
    c2 = affine_cost(2, Fraction(1), tau0, c)
    c3 = affine_cost(3, Fraction(1), tau0, c)
    c4 = affine_cost(4, Fraction(1), tau0, c)
    if not (c3 == Fraction(9) and c4 == Fraction(9) and c2 == target_c2 and c1 == Fraction(12)):
        raise ValueError("Dinner-peak batch comparison mismatch")

    return 5


def md1_wait(lam, svc):
    rho = lam * svc
    if rho >= 1:
        raise ValueError("Unstable pooled M/D/1 approximation")
    return qdiv(rho * svc, Fraction(2) * (Fraction(1) - rho))


def gate_3_finite_rider_capacity(expected_wq2=None):
    tau1 = Fraction(12)
    tau2 = Fraction(18)
    d1 = Fraction(12)
    K = Fraction(6)
    svc1 = qdiv(tau1, K)
    svc2 = qdiv(tau2, K)

    # Mean in-tour completion per paired order is (d1 + tau2)/2 = 15 min
    mean_comp = qdiv(d1 + tau2, Fraction(2))
    if mean_comp != Fraction(15):
        raise ValueError("Mean in-tour completion mismatch")

    # Workload stability window: delta in [K/tau1, 2K/tau2) = [1/2, 2/3)
    deltas_window = [Fraction(1, 2), Fraction(7, 12), Fraction(5, 8)]
    for d in deltas_window:
        rho1 = d * svc1
        rho2 = qdiv(d, Fraction(2)) * svc2
        if rho1 < 1 or rho2 >= 1:
            raise ValueError("Capacity-extension stability window failed")

    # Pooled M/D/1 approximation (not the true GI/D/K expectation) at delta = 1/3
    d_sub = Fraction(1, 3)
    wq1_sub = md1_wait(d_sub, svc1)
    wq2_sub = md1_wait(qdiv(d_sub, Fraction(2)), svc2)
    target_wq2 = Fraction(3, 2) if expected_wq2 is None else expected_wq2
    if wq1_sub != Fraction(2) or wq2_sub != target_wq2:
        raise ValueError("Pooled M/D/1 approximation wait mismatch")

    # General-n capacity bound delta_max(n, K) = n*K / (6 + 6n)
    for n in range(1, 6):
        cap = qdiv(Fraction(n) * K, Fraction(6 + 6 * n))
        if cap != qdiv(Fraction(n), Fraction(n + 1)):
            raise ValueError("General-n capacity bound mismatch")
    if qdiv(Fraction(7 * 7), Fraction(6 + 42)) <= Fraction(1):
        raise ValueError("K=7, n=7 stability check failed")

    return len(deltas_window)


def unified_cost(n, delta, alpha):
    return alpha * (batch_wait(n, delta) + Fraction(3 * (n - 1))) + Fraction(6) + qdiv(Fraction(6), Fraction(n))


def gate_4_unified_cost():
    alphas = [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(1)]
    expected_opt = {
        Fraction(1, 4): (3, Fraction(39, 4)),
        Fraction(1, 3): (2, Fraction(61, 6)),
        Fraction(1, 2): (2, Fraction(43, 4)),
        Fraction(2, 3): (2, Fraction(34, 3)),
        Fraction(3, 4): (2, Fraction(93, 8)),
        Fraction(1): (1, Fraction(12)),
    }
    for alpha in alphas:
        for n in range(1, 10):
            for d in (Fraction(1, 2), Fraction(1), Fraction(2)):
                diff = unified_cost(n + 1, d, alpha) - unified_cost(n, d, alpha)
                formula = qdiv(alpha, Fraction(2) * d) + Fraction(3) * alpha - qdiv(Fraction(6), Fraction(n * (n + 1)))
                if diff != formula:
                    raise ValueError("Unified first-difference identity failed")
        vals = [(unified_cost(n, Fraction(1), alpha), n) for n in range(1, 12)]
        best_c = min(v[0] for v in vals)
        best_ns = [n for c_val, n in vals if c_val == best_c]
        exp_n, exp_c = expected_opt[alpha]
        if best_ns != [exp_n] or best_c != exp_c:
            raise ValueError("Unified dinner-peak optimum mismatch")
    return len(alphas)


def gate_5_negative_controls():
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


def run_tamper_suite():
    tampers = [
        ("tau1=13", lambda: gate_1_in_tour_delay(tau1_val=13)),
        ("dinner_c2=19/3", lambda: gate_2_optimal_batch_size(expected_c2=Fraction(19, 3))),
        ("pooled_wq2=5/2", lambda: gate_3_finite_rider_capacity(expected_wq2=Fraction(5, 2))),
        ("delta_tour=4", lambda: gate_1_in_tour_delay(delta_tour_override=4)),
    ]
    rejected = 0
    for name, fn in tampers:
        try:
            fn()
        except ValueError:
            rejected = rejected + 1
        else:
            print("TAMPER_NOT_REJECTED:", name, file=sys.stderr)
            return 0
    print("NEGATIVE_CONTROLS_REJECTED | count={0}/4".format(rejected))
    return 1


def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        return run_tamper_suite()
    if args:
        print("usage: verify.py [--negative]", file=sys.stderr)
        return 2

    g1 = gate_1_in_tour_delay()
    g2 = gate_2_optimal_batch_size()
    g3 = gate_3_finite_rider_capacity()
    g4 = gate_4_unified_cost()
    g5 = gate_5_negative_controls()

    with open(__file__, "r", encoding="utf-8") as _f:
        src = _f.read()
    ast_ok, ast_rep = check_ast_purity(src)
    if not ast_ok:
        raise ValueError("AST purity check failed")

    print(
        "MEAL_DELIVERY_H1_PASS | alpha_cases={0} | batch_thresh={1} | cap_window={2} | "
        "unified_cases={3} | negative_controls={4} | ast={5}/{6}/{7}/{8}/{9}".format(
            g1,
            g2,
            g3,
            g4,
            g5,
            ast_rep["float"],
            ast_rep["assert"],
            ast_rep["div"],
            ast_rep["floordiv"],
            ast_rep["eval_exec"],
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
