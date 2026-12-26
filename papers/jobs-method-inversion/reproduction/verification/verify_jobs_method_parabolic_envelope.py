#!/usr/bin/env python3
"""verify_jobs_method_parabolic_envelope.py

Pure-rational (Fraction-only) verification script for:
  "Exact All-Kappa Stoichiometric Peak Invariance, Pure-Rational Parabolic Envelope,
   FWHM-to-K Conditioning, and General m:n Peak Curvature in Job's Method"

Source checks:
  - Pure stdlib Python 3.9+ (0 float, 0 assert, 0 ast.Div '/', 0 eval/exec).
  - Gates 1-7 verify Theorems 1-4 and rational symmetry.
  - Gate 8 verifies the exact FWHM-to-kappa relative condition number
    |d log kappa / d log W| = 4*W^2*(1 + alpha)/(alpha^2*(1 - alpha))
    and InvalidCase boundary breakdowns outside (1/2, 1/sqrt(2)).
"""

import ast
import inspect
import sys
from fractions import Fraction


def fdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def gate_1_stoichiometric_peak_and_weak_tight_ceilings():
    pairs = [(1, 1), (1, 2), (2, 1), (1, 3), (2, 3), (3, 2), (3, 4)]
    for m, n in pairs:
        x_star = Fraction(n, m + n)
        for num in range(1, 8):
            y_test = Fraction(num, 10 * (m + n))
            lhs = m * (x_star - n * y_test)
            rhs = n * (1 - x_star - m * y_test)
            if lhs != rhs:
                return False, "Stationary peak invariance failed"
        g_star = Fraction((m ** m) * (n ** n), (m + n) ** (m + n))
        g_at_star = ((1 - x_star) ** m) * (x_star ** n)
        if g_at_star != g_star:
            return False, "Weak-limit peak value mismatch"
        for k in range(0, 25):
            x = Fraction(k, 24)
            g_x = ((1 - x) ** m) * (x ** n)
            if x == x_star:
                if g_x != g_star:
                    return False, "Weak-limit equality failed at peak"
            else:
                if not (g_x < g_star):
                    return False, "Weak-limit strict AM-GM ceiling failed"
            tight_x = min(fdiv(1 - x, m), fdiv(x, n))
            if tight_x > Fraction(1, m + n):
                return False, "Tight-binding ceiling exceeded"
        if min(fdiv(1 - x_star, m), fdiv(x_star, n)) != Fraction(1, m + n):
            return False, "Tight-binding apex mismatch"
    return True, "Gate 1 passed: all-kappa peak invariance and weak/tight ceilings verified"


def gate_2_parabolic_sandwich_envelope_1to1():
    alphas = [
        Fraction(1, 5),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(4, 5),
        Fraction(9, 10),
    ]
    t_vals = [
        Fraction(0, 1),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(9, 10),
    ]
    for alpha in alphas:
        y_max = alpha * Fraction(1, 2)
        one_m_a = 1 - alpha
        kappa = fdiv(2 * alpha, one_m_a * one_m_a)
        p_max = kappa + 1 - kappa * y_max
        p_min = kappa + 1 - 2 * kappa * y_max
        if p_max != fdiv(1, one_m_a * one_m_a):
            return False, "P_max closed form mismatch"
        if p_min != fdiv(1 + alpha, one_m_a):
            return False, "P_min closed form mismatch"
        if fdiv(p_max, p_min) != fdiv(1, 1 - alpha * alpha):
            return False, "Envelope ratio mismatch"
        for t in t_vals:
            y = t * y_max
            dx2 = (1 - t) * (1 - t * alpha * alpha) * Fraction(1, 4)
            x_prod = Fraction(1, 4) - dx2
            residual = kappa * y * y - (kappa + 1) * y + kappa * x_prod
            if residual != 0:
                return False, "1:1 mass-action residual nonzero"
            deficit = y_max - y
            lhs_def = (kappa + 1 - kappa * (y_max + y)) * deficit
            if lhs_def != kappa * dx2:
                return False, "Exact deficit identity failed"
            low_env = 2 * alpha * dx2
            high_env = fdiv(2 * alpha, 1 - alpha * alpha) * dx2
            if not (low_env <= deficit <= high_env):
                return False, "Parabolic sandwich inequality failed"
            if t == 0 and deficit != low_env:
                return False, "Endpoint exactness of lower parabola failed"
    return True, "Gate 2 passed: 1:1 parabolic sandwich envelope and deficit identity verified"


def gate_3_level_set_width_and_fwhm_inversion():
    alphas = [
        Fraction(1, 10),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(9, 10),
    ]
    prev_w2 = Fraction(1, 2)
    for alpha in alphas:
        w_half_sq = fdiv(2 - alpha * alpha, 4)
        if not (Fraction(1, 4) < w_half_sq < Fraction(1, 2)):
            return False, "FWHM^2 outside (1/4, 1/2)"
        if not (w_half_sq < prev_w2):
            return False, "FWHM^2 not strictly decreasing"
        prev_w2 = w_half_sq
        alpha_sq_rec = 2 - 4 * w_half_sq
        if alpha_sq_rec != alpha * alpha:
            return False, "FWHM inversion alpha^2 mismatch"
        for t in [Fraction(0, 1), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(1, 1)]:
            w_t_sq = (1 - t) * (1 - t * alpha * alpha)
            dx2 = w_t_sq * Fraction(1, 4)
            if t == Fraction(1, 2) and w_t_sq != w_half_sq:
                return False, "Level-set width at t=1/2 mismatch"
            if 4 * dx2 != w_t_sq:
                return False, "Chord width squared identity failed"
    return True, "Gate 3 passed: level-set width law and FWHM-to-K inversion verified"


def gate_4_endpoint_slope_sos_gap():
    alphas = [
        Fraction(1, 6),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(5, 6),
    ]
    prev_slope = Fraction(0, 1)
    for alpha in alphas:
        one_m_a = 1 - alpha
        kappa = fdiv(2 * alpha, one_m_a * one_m_a)
        slope0 = fdiv(kappa, kappa + 1)
        expected = fdiv(2 * alpha, 1 + alpha * alpha)
        if slope0 != expected:
            return False, "Endpoint slope formula mismatch"
        gap = 1 - slope0
        expected_gap = fdiv(one_m_a * one_m_a, 1 + alpha * alpha)
        if gap != expected_gap or not (gap > 0):
            return False, "Endpoint slope SOS gap failed"
        if not (slope0 > prev_slope):
            return False, "Endpoint slope not strictly increasing"
        prev_slope = slope0
    return True, "Gate 4 passed: 1:1 endpoint slope and SOS gap verified"


def gate_5_general_mn_peak_curvature():
    pairs = [(1, 1), (1, 2), (2, 1), (1, 3), (2, 3), (3, 2)]
    alphas = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    for m, n in pairs:
        s = m + n
        for alpha in alphas:
            y_max = fdiv(alpha, s)
            a_star = fdiv(m * (1 - alpha), s)
            b_star = fdiv(n * (1 - alpha), s)
            lhs_coeff = fdiv(1, y_max) + fdiv(m * m, a_star) + fdiv(n * n, b_star)
            rhs_val = -(fdiv(m, a_star * a_star) + fdiv(n, b_star * b_star))
            y2_direct = fdiv(rhs_val, lhs_coeff)
            y2_closed = -fdiv(s * s * alpha, m * n * (1 - alpha) * (1 + (s - 1) * alpha))
            if y2_direct != y2_closed or not (y2_closed < 0):
                return False, "General m:n peak curvature mismatch"
            if m == 1 and n == 1:
                if y2_closed != -fdiv(4 * alpha, 1 - alpha * alpha):
                    return False, "1:1 curvature specialization mismatch"
    return True, "Gate 5 passed: general m:n peak curvature formula verified"


def gate_6_rational_point_family_and_symmetry():
    uv_pairs = [
        (Fraction(1, 5), Fraction(2, 5)),
        (Fraction(1, 7), Fraction(3, 7)),
        (Fraction(1, 4), Fraction(1, 3)),
        (Fraction(2, 9), Fraction(5, 9)),
    ]
    for u, v in uv_pairs:
        y = fdiv(1 - u - v, 2)
        x = fdiv(1 - u + v, 2)
        kappa = fdiv(y, u * v)
        if (1 - x - y) != u or (x - y) != v:
            return False, "Free concentration reconstruction failed"
        res1 = kappa * y * y - (kappa + 1) * y + kappa * x * (1 - x)
        x_sym = 1 - x
        res2 = kappa * y * y - (kappa + 1) * y + kappa * x_sym * (1 - x_sym)
        if res1 != 0 or res2 != 0:
            return False, "Rational point family or symmetry failed"
    return True, "Gate 6 passed: 1:1 rational point family and x <-> 1-x symmetry verified"


def gate_7_ast_self_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            return False, "AST audit failed: assert found"
        if isinstance(node, ast.Div):
            return False, "AST audit failed: ast.Div '/' found"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            return False, "AST audit failed: float literal found"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                return False, "AST audit failed: forbidden builtin call found"
    return True, "Gate 7 passed: pure-rational AST self-audit verified"


def gate_8_fwhm_condition_number_and_boundary_breakdown():
    # Exact relative condition number:
    #   |d log kappa / d log W| = 4 * W^2 * (1 + alpha) / (alpha^2 * (1 - alpha))
    #                           = (2 - alpha^2) * (1 + alpha) / (alpha^2 * (1 - alpha))
    # Derived from (d log kappa / d alpha) = (1 + alpha)/(alpha*(1 - alpha))
    # and (d log W / d alpha) = -alpha / (4 * W^2).
    test_alphas = [
        Fraction(1, 10),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(9, 10),
    ]
    for alpha in test_alphas:
        w_sq = fdiv(2 - alpha * alpha, 4)
        dlogk_da = fdiv(1 + alpha, alpha * (1 - alpha))
        dlogw_da = fdiv(-alpha, 4 * w_sq)
        cond_from_chain = -fdiv(dlogk_da, dlogw_da)
        cond_closed = fdiv(4 * w_sq * (1 + alpha), alpha * alpha * (1 - alpha))
        cond_alpha_only = fdiv((2 - alpha * alpha) * (1 + alpha), alpha * alpha * (1 - alpha))
        if cond_from_chain != cond_closed or cond_closed != cond_alpha_only:
            return False, "FWHM condition number identity mismatch"
        if not (cond_closed > 0):
            return False, "Condition number must be strictly positive"

    # Verify strict divergence in both limits:
    # Weak limit alpha = 1/100 -> cond > 20000; tight limit alpha = 99/100 -> cond > 200
    a_weak = Fraction(1, 100)
    cond_weak = fdiv((2 - a_weak * a_weak) * (1 + a_weak), a_weak * a_weak * (1 - a_weak))
    if not (cond_weak > Fraction(20000, 1)):
        return False, "Weak-limit condition number divergence check failed"

    a_tight = Fraction(99, 100)
    cond_tight = fdiv((2 - a_tight * a_tight) * (1 + a_tight), a_tight * a_tight * (1 - a_tight))
    if not (cond_tight > Fraction(200, 1)):
        return False, "Tight-limit condition number divergence check failed"

    # InvalidCase: W^2 outside admissible open interval (1/4, 1/2) breaks inversion
    # Case A: W^2 = 1/2 (weak boundary) -> alpha^2 = 2 - 4*(1/2) = 0 (kappa = 0)
    if (2 - 4 * Fraction(1, 2)) != 0:
        return False, "InvalidCase upper boundary check failed"
    # Case B: W^2 = 1/4 (tight boundary) -> alpha^2 = 2 - 4*(1/4) = 1 (1 - alpha = 0, kappa blows up)
    if (2 - 4 * Fraction(1, 4)) != 1:
        return False, "InvalidCase lower boundary check failed"
    # Case C: W^2 = 9/16 > 1/2 -> alpha^2 < 0 (no real solution)
    if not ((2 - 4 * Fraction(9, 16)) < 0):
        return False, "InvalidCase super-parabolic width check failed"

    return True, "Gate 8 passed: FWHM relative condition number and InvalidCase boundaries verified"


def main():
    gates = [
        gate_1_stoichiometric_peak_and_weak_tight_ceilings,
        gate_2_parabolic_sandwich_envelope_1to1,
        gate_3_level_set_width_and_fwhm_inversion,
        gate_4_endpoint_slope_sos_gap,
        gate_5_general_mn_peak_curvature,
        gate_6_rational_point_family_and_symmetry,
        gate_7_ast_self_audit,
        gate_8_fwhm_condition_number_and_boundary_breakdown,
    ]
    passed = 0
    total = len(gates)
    for idx, gate_fn in enumerate(gates, 1):
        ok, msg = gate_fn()
        status = "PASS" if ok else "FAIL"
        print("Gate " + str(idx) + " - " + status + " - " + msg)
        if ok:
            passed += 1
    print("SUMMARY " + str(passed) + " " + str(total))
    if passed != total:
        sys.exit(1)
    print("ALL GATES PASSED: " + str(passed) + "/" + str(total) + " (source checks passed)")


if __name__ == "__main__":
    main()
