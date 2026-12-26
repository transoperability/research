#!/usr/bin/env python3
"""
Pure-rational five-condition verifier for van-de-vusse-reactors (Van de Vusse CSTR Reaction Network).
Zero float literals, zero float() calls, zero assert statements, zero ast.Div ('/'),
zero eval/exec. Uses exact fractions.Fraction arithmetic via fdiv(num, den).
"""

import ast
import sys
from fractions import Fraction


def fdiv(num, den):
    if den == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return Fraction(num, den)


def cstr_denom(u, alpha, beta):
    return alpha + (Fraction(1) - alpha) * u + beta * u * u


def cstr_yield(u, alpha, beta):
    return fdiv(u * (Fraction(1) - u), cstr_denom(u, alpha, beta))


def cstr_selectivity(u, alpha, beta):
    return fdiv(u, cstr_denom(u, alpha, beta))


def cstr_theta(u, beta):
    return fdiv(Fraction(1) - u, u * (Fraction(1) + beta * u))


def run_gate_1_peak_yield_and_sos():
    cases = [
        (Fraction(1), Fraction(2)),
        (Fraction(2), Fraction(3)),
        (Fraction(1, 2), Fraction(5, 4)),
        (Fraction(3, 2), Fraction(5, 2)),
        (Fraction(1, 3), Fraction(4, 3)),
    ]
    u_grid = [
        Fraction(1, 10),
        Fraction(1, 5),
        Fraction(1, 4),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(3, 4),
        Fraction(9, 10),
    ]
    checked = 0
    for p, q in cases:
        alpha = p * p
        beta = q * q - Fraction(1)
        u_star = fdiv(p, p + q)
        y_max = fdiv(Fraction(1), p * p + Fraction(2) * p * q + Fraction(1))
        theta_star = fdiv(p + q, p * (Fraction(1) + p * q))
        if cstr_yield(u_star, alpha, beta) != y_max:
            return False, "Peak yield mismatch"
        if cstr_theta(u_star, beta) != theta_star:
            return False, "Optimal residence time mismatch"
        for u in u_grid:
            lhs = y_max - cstr_yield(u, alpha, beta)
            diff_term = (p + q) * u - p
            rhs = fdiv(
                diff_term * diff_term,
                (p * p + Fraction(2) * p * q + Fraction(1)) * cstr_denom(u, alpha, beta),
            )
            if lhs != rhs or lhs < Fraction(0):
                return False, "SOS yield deficit mismatch"
            checked += 1
    return True, "Gate 1 passed (" + str(checked) + " SOS yield deficit checks)"


def run_gate_2_iso_yield_pairing():
    cases = [
        (Fraction(1), Fraction(2), Fraction(1, 4)),
        (Fraction(2), Fraction(3), Fraction(2, 5)),
        (Fraction(1, 2), Fraction(5, 4), Fraction(1, 5)),
        (Fraction(3, 4), Fraction(7, 4), Fraction(1, 3)),
    ]
    checked = 0
    for p, q, w1 in cases:
        alpha = p * p
        beta = q * q - Fraction(1)
        w2 = fdiv(p * p, q * q * w1)
        if w1 == w2:
            return False, "Degenerate odds pair"
        u1 = fdiv(w1, Fraction(1) + w1)
        u2 = fdiv(w2, Fraction(1) + w2)
        if cstr_yield(u1, alpha, beta) != cstr_yield(u2, alpha, beta):
            return False, "Iso-yield pairing mismatch"
        inv_y1 = fdiv(Fraction(1), cstr_yield(u1, alpha, beta))
        inv_formula = (Fraction(1) + alpha) + fdiv(alpha, w1) + (Fraction(1) + beta) * w1
        if inv_y1 != inv_formula:
            return False, "Reciprocal odds yield identity mismatch"
        checked += 1
    return True, "Gate 2 passed (" + str(checked) + " iso-yield pairs)"


def run_gate_3_selectivity_bifurcation():
    u_grid = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)]
    consec_cases = [
        (Fraction(2), Fraction(1)),
        (Fraction(3, 2), Fraction(3, 2)),
        (Fraction(5, 4), Fraction(5, 4)),
    ]
    checked = 0
    for alpha, beta in consec_cases:
        s_ceil = fdiv(Fraction(1), Fraction(1) + beta)
        for u in u_grid:
            lhs = s_ceil - cstr_selectivity(u, alpha, beta)
            rhs = fdiv(
                (Fraction(1) - u) * (alpha - beta * u),
                (Fraction(1) + beta) * cstr_denom(u, alpha, beta),
            )
            if lhs != rhs or lhs <= Fraction(0):
                return False, "Consecutive-dominated selectivity deficit mismatch"
            checked += 1
    dimer_cases = [
        (Fraction(1, 2), Fraction(3, 4)),
        (Fraction(1), Fraction(2)),
        (Fraction(2, 3), Fraction(5, 3)),
    ]
    for r, s in dimer_cases:
        alpha = r * r
        beta = s * s
        u_s_star = fdiv(r, s)
        denom_max = Fraction(1) - r * r + Fraction(2) * r * s
        s_max = fdiv(Fraction(1), denom_max)
        if denom_max <= Fraction(1):
            return False, "Selectivity peak denominator bound failed"
        if cstr_selectivity(u_s_star, alpha, beta) != s_max:
            return False, "Peak selectivity mismatch"
        if s_max <= fdiv(Fraction(1), Fraction(1) + beta):
            return False, "Interior peak did not exceed zero-conversion ceiling"
        for u in u_grid:
            lhs = s_max - cstr_selectivity(u, alpha, beta)
            diff_term = s * u - r
            rhs = fdiv(diff_term * diff_term, denom_max * cstr_denom(u, alpha, beta))
            if lhs != rhs or lhs < Fraction(0):
                return False, "SOS selectivity deficit mismatch"
            checked += 1
    return True, "Gate 3 passed (" + str(checked) + " selectivity regime checks)"


def run_gate_4_peak_ordering_and_pfr_ode_identities():
    p = Fraction(1, 2)
    s = Fraction(3, 4)
    q = Fraction(5, 4)
    alpha = p * p
    beta = s * s
    if q * q - beta != Fraction(1):
        return False, "Pythagorean rational test point invalid"
    u_star = fdiv(p, p + q)
    u_s_star = fdiv(p, s)
    if not (Fraction(0) < u_star < u_s_star < Fraction(1)):
        return False, "Peak ordering u* < u_S* < 1 failed"

    # Global CSTR-vs-PFR differential identities:
    # X = 1 - u, D = alpha*X + u + beta*u^2, C = u/D, F = X*C.
    # Verify (u - alpha*F)/(u*(1 + beta*u)) == C and dC/dX == (beta*u^2 - alpha)/D^2.
    param_pairs = [
        (Fraction(1, 4), Fraction(9, 16)),
        (Fraction(2), Fraction(1)),
        (Fraction(1), Fraction(1)),
        (Fraction(3, 2), Fraction(3, 2)),
        (Fraction(1, 3), Fraction(4, 3)),
    ]
    u_grid = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]
    checked = 0
    for a_val, b_val in param_pairs:
        c2_cstr = fdiv(b_val - a_val, (Fraction(1) + b_val) * (Fraction(1) + b_val))
        c2_pfr = fdiv(b_val - a_val, Fraction(2) * (Fraction(1) + b_val) * (Fraction(1) + b_val))
        if c2_cstr - c2_pfr != c2_pfr:
            return False, "CSTR-vs-PFR quadratic separation coefficient mismatch"
        for u in u_grid:
            x_val = Fraction(1) - u
            d_val = a_val * x_val + u + b_val * u * u
            c_val = fdiv(u, d_val)
            f_val = x_val * c_val
            lhs_ode = fdiv(u - a_val * f_val, u * (Fraction(1) + b_val * u))
            if lhs_ode != c_val:
                return False, "PFR-operator identity (u - alpha*F)/(u*(1+beta*u)) == C failed"
            # Exact dD/dX = alpha - 1 - 2*beta*u, du/dX = -1, so dC/dX = (-D - u*(alpha - 1 - 2*beta*u))/D^2
            dD_dX = a_val - Fraction(1) - Fraction(2) * b_val * u
            dC_dX_direct = fdiv(-d_val - u * dD_dX, d_val * d_val)
            dC_dX_formula = fdiv(b_val * u * u - a_val, d_val * d_val)
            if dC_dX_direct != dC_dX_formula:
                return False, "Exact derivative C'(X) = (beta*u^2 - alpha)/D^2 failed"
            if b_val <= a_val and dC_dX_formula >= Fraction(0):
                return False, "Expected C'(X) < 0 for beta <= alpha on (0, 1)"
            checked += 1
    return True, "Gate 4 passed (" + str(checked) + " global ODE & crossover checks)"


def run_gate_5_rational_kinetic_inversion():
    k1_true = Fraction(3, 2)
    k2_true = Fraction(9, 8)
    k3_true = Fraction(27, 32)
    ca0 = Fraction(2)
    alpha_true = fdiv(k2_true, k1_true)
    beta_true = fdiv(Fraction(2) * k3_true * ca0, k1_true)
    u1, u2, u3 = Fraction(1, 4), Fraction(3, 5), Fraction(4, 5)
    y1 = cstr_yield(u1, alpha_true, beta_true)
    y2 = cstr_yield(u2, alpha_true, beta_true)
    y3 = cstr_yield(u3, alpha_true, beta_true)
    tau1 = fdiv(cstr_theta(u1, beta_true), k1_true)
    r1 = fdiv(u1 * (Fraction(1) - u1), y1) - u1
    r2 = fdiv(u2 * (Fraction(1) - u2), y2) - u2
    r3 = fdiv(u3 * (Fraction(1) - u3), y3) - u3
    delta12 = (Fraction(1) - u1) * u2 * u2 - (Fraction(1) - u2) * u1 * u1
    delta12_factored = (u2 - u1) * (u1 + u2 - u1 * u2)
    if delta12 != delta12_factored or delta12 <= Fraction(0):
        return False, "Inversion determinant factorization or sign failed"
    alpha_rec = fdiv(u2 * u2 * r1 - u1 * u1 * r2, delta12)
    beta_rec = fdiv((Fraction(1) - u1) * r2 - (Fraction(1) - u2) * r1, delta12)
    k1_rec = fdiv(Fraction(1) - u1, tau1 * u1 * (Fraction(1) + beta_rec * u1))
    k2_rec = alpha_rec * k1_rec
    k3_rec = fdiv(beta_rec * k1_rec, Fraction(2) * ca0)
    e3 = r3 - (alpha_rec * (Fraction(1) - u3) + beta_rec * u3 * u3)
    if (alpha_rec, beta_rec, k1_rec, k2_rec, k3_rec, e3) != (
        alpha_true,
        beta_true,
        k1_true,
        k2_true,
        k3_true,
        Fraction(0),
    ):
        return False, "Pure-rational kinetic inversion mismatch"
    return True, "Gate 5 passed (exact 2-point inversion + 3-point residual E3=0)"


def run_gate_6_gain_flip_and_ceiling_gaps():
    p = Fraction(1)
    q = Fraction(2)
    alpha = p * p
    beta = q * q - Fraction(1)
    u_star = fdiv(p, p + q)
    checked = 0
    for u in [Fraction(1, 5), u_star, Fraction(2, 3)]:
        d_val = cstr_denom(u, alpha, beta)
        dy_du = fdiv(alpha * (Fraction(1) - u) * (Fraction(1) - u) - (Fraction(1) + beta) * u * u, d_val * d_val)
        dtheta_du = fdiv(-(Fraction(1) + beta * u * (Fraction(2) - u)), u * u * (Fraction(1) + beta * u) * (Fraction(1) + beta * u))
        gain_direct = fdiv(dy_du, dtheta_du)
        gain_factored = fdiv(
            u * u * (Fraction(1) + beta * u) * (Fraction(1) + beta * u) * ((p + q) * u - p) * (p * (Fraction(1) - u) + q * u),
            d_val * d_val * (Fraction(1) + beta * u * (Fraction(2) - u)),
        )
        if gain_direct != gain_factored:
            return False, "Gain factorization mismatch"
        if u < u_star and gain_direct >= Fraction(0):
            return False, "Expected negative gain below u*"
        if u == u_star and gain_direct != Fraction(0):
            return False, "Expected zero gain at u*"
        if u > u_star and gain_direct <= Fraction(0):
            return False, "Expected positive gain above u*"
        y_c = cstr_yield(u, alpha, beta)
        y_cons = fdiv(u * (Fraction(1) - u), alpha + (Fraction(1) - alpha) * u)
        y_par = fdiv(Fraction(1) - u, Fraction(1) + beta * u)
        gap_cons = fdiv(beta * u * u * u * (Fraction(1) - u), (alpha + (Fraction(1) - alpha) * u) * d_val)
        gap_par = fdiv(alpha * (Fraction(1) - u) * (Fraction(1) - u), (Fraction(1) + beta * u) * d_val)
        diff_ceil = fdiv((Fraction(1) - u) * (beta * u * u - alpha * (Fraction(1) - u)), (alpha + (Fraction(1) - alpha) * u) * (Fraction(1) + beta * u))
        if y_cons - y_c != gap_cons or gap_cons <= Fraction(0):
            return False, "Pure-consecutive ceiling gap mismatch"
        if y_par - y_c != gap_par or gap_par <= Fraction(0):
            return False, "Pure-parallel ceiling gap mismatch"
        if y_cons - y_par != diff_ceil:
            return False, "Ceiling crossover identity mismatch"
        checked += 1
    m = Fraction(1, 2)
    alpha_x = Fraction(1, 2)
    beta_x = Fraction(1)
    y_cons_x = fdiv(m * (Fraction(1) - m), alpha_x + (Fraction(1) - alpha_x) * m)
    y_par_x = fdiv(Fraction(1) - m, Fraction(1) + beta_x * m)
    if y_cons_x != y_par_x:
        return False, "Rational ceiling crossover point failed"
    return True, "Gate 6 passed (" + str(checked) + " gain-flip and ceiling checks)"


def run_gate_7_ast_5zero_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            return False, "Forbidden assert found"
        if isinstance(node, ast.Div):
            return False, "Forbidden ast.Div '/' found"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            return False, "Forbidden float literal found"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                return False, "Forbidden call found: " + node.func.id
    return True, "Gate 7 passed (five-condition AST audit clean)"


def main():
    gates = [
        run_gate_1_peak_yield_and_sos,
        run_gate_2_iso_yield_pairing,
        run_gate_3_selectivity_bifurcation,
        run_gate_4_peak_ordering_and_pfr_ode_identities,
        run_gate_5_rational_kinetic_inversion,
        run_gate_6_gain_flip_and_ceiling_gaps,
        run_gate_7_ast_5zero_audit,
    ]
    passed = 0
    total = len(gates)
    for idx, gate_fn in enumerate(gates, 1):
        ok, msg = gate_fn()
        print("GATE", idx, "OK" if ok else "FAIL", "-", msg)
        if ok:
            passed += 1
    print("SUMMARY:", passed, "of", total, "gates passed")
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
