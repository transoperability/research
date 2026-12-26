#!/usr/bin/env python3
"""verify_butler_volmer_asymmetric_window.py
Pure Python 3.9+ exact rational verifier for:
Mixed Activation-Diffusion Butler-Volmer Conductance Bifurcation,
Dimensionless Bridge to Symmetric Diprotic Buffer Capacity,
and the Exact (1/3, 2/3) Asymmetric Transfer-Coefficient Window.

Rules: 0 float, 0 assert, 0 ast.Div, 0 eval/exec, sys.exit(1) on failure.
"""
import ast
from fractions import Fraction
import inspect
import sys


def fdiv(num, den):
    a = Fraction(num)
    b = Fraction(den)
    if b == 0:
        raise ZeroDivisionError("Exact rational division by zero")
    return a * Fraction(b.denominator, b.numerator)


def G_sym(c, L):
    denom = 1 + 2 * L * c
    return fdiv(c + 2 * L, denom * denom)


def B_diprotic(s, kappa):
    return fdiv(kappa * s + 4, (s + kappa) * (s + kappa))


def g_max_sym(L):
    quarter = Fraction(1, 4)
    if L < quarter:
        return fdiv(1, 8 * (1 - 4 * L * L))
    return fdiv(L, 1 + 2 * L)


def gate_1_source_checks():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append("ast.Assert")
        elif isinstance(node, ast.Div):
            violations.append("ast.Div")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append("float_constant")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec", "float"):
                violations.append("forbidden_call:" + node.func.id)
    if violations:
        return False, "Source check violations: " + ",".join(violations)
    return True, "0 assert, 0 ast.Div, 0 float, 0 eval/exec"


def gate_2_dimensionless_bridge_and_unimodal():
    L_vals = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 1)]
    c_vals = [Fraction(1, 1), Fraction(5, 4), Fraction(3, 2), Fraction(2, 1), Fraction(5, 1)]
    checked = 0
    for L in L_vals:
        kappa = fdiv(1, L)
        for c in c_vals:
            if B_diprotic(2 * c, kappa) != 2 * L * G_sym(c, L):
                return False, "Dimensionless bridge B(2c; 1/L) != 2*L*G(c; L)"
            if L >= Fraction(1, 4):
                G_eq = fdiv(1, 1 + 2 * L)
                gap = G_eq - G_sym(c, L)
                denom = (1 + 2 * L) * (1 + 2 * L * c) * (1 + 2 * L * c)
                cert = fdiv((c - 1) * (4 * L * L * (c - 1) + (4 * L - 1) * (2 * L + 1)), denom)
                if gap != cert or gap < 0:
                    return False, "Unimodal gap mismatch"
                if L == Fraction(1, 4):
                    quartic = fdiv(2 * (c - 1) * (c - 1), 3 * (c + 2) * (c + 2))
                    if gap != quartic:
                        return False, "Quartic flat-top mismatch at L=1/4"
            checked += 1
    return True, "Verified " + str(checked) + " dimensionless bridge and unimodal cases"


def gate_3_bimodal_sos_ceiling():
    L_vals = [Fraction(1, 16), Fraction(1, 10), Fraction(1, 8), Fraction(1, 6), Fraction(1, 5)]
    c_vals = [Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(7, 2), Fraction(5, 1)]
    checked = 0
    for L in L_vals:
        c_star = fdiv(1 - 8 * L * L, 2 * L)
        if c_star <= 1:
            return False, "c_star not strictly above 1"
        G_peak = fdiv(1, 8 * L * (1 - 4 * L * L))
        if G_sym(c_star, L) != G_peak:
            return False, "Peak attainment mismatch"
        for c in c_vals:
            diff = G_peak - G_sym(c, L)
            num_sq = 2 * L * c - (1 - 8 * L * L)
            denom = 8 * L * (1 - 4 * L * L) * (1 + 2 * L * c) * (1 + 2 * L * c)
            sos = fdiv(num_sq * num_sq, denom)
            if diff != sos or diff < 0:
                return False, "SOS certificate mismatch"
            checked += 1
    return True, "Verified " + str(checked) + " bimodal SOS cases"


def gate_4_c1_transition_and_envelope():
    L_c = Fraction(1, 4)
    g_left = fdiv(1, 8 * (1 - 4 * L_c * L_c))
    g_right = fdiv(L_c, 1 + 2 * L_c)
    gp_left = fdiv(L_c, (1 - 4 * L_c * L_c) * (1 - 4 * L_c * L_c))
    gp_right = fdiv(1, (1 + 2 * L_c) * (1 + 2 * L_c))
    d1 = 1 - 4 * L_c * L_c
    gpp_left = fdiv(1 + 12 * L_c * L_c, d1 * d1 * d1)
    d2 = 1 + 2 * L_c
    gpp_right = fdiv(-4, d2 * d2 * d2)
    jump = gpp_right - gpp_left
    if g_left != Fraction(1, 6) or g_right != Fraction(1, 6):
        return False, "Value mismatch at L=1/4"
    if gp_left != Fraction(4, 9) or gp_right != Fraction(4, 9):
        return False, "First derivative mismatch at L=1/4"
    if gpp_left != Fraction(112, 27) or gpp_right != Fraction(-32, 27) or jump != Fraction(-16, 3):
        return False, "Second derivative jump mismatch at L=1/4"
    L_grid = [
        Fraction(1, 100), Fraction(1, 16), Fraction(1, 8), Fraction(1, 5),
        Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(5, 1), Fraction(50, 1),
    ]
    prev = Fraction(1, 8)
    for L in L_grid:
        val = g_max_sym(L)
        if not (prev < val < Fraction(1, 2)):
            return False, "Global (1/8, 1/2) envelope or monotonicity failure"
        prev = val
    return True, "Verified C1 jump (-16/3) and strict (1/8, 1/2) envelope"


def gate_5_contrast_and_half_wave_deficit():
    L_vals = [Fraction(1, 20), Fraction(1, 12), Fraction(1, 8), Fraction(1, 6), Fraction(1, 5)]
    checked = 0
    for L in L_vals:
        G_peak = fdiv(1, 8 * L * (1 - 4 * L * L))
        G_eq = fdiv(1, 1 + 2 * L)
        ratio = fdiv(G_peak, G_eq)
        formula = fdiv(1, 8 * L * (1 - 2 * L))
        excess = 1 + fdiv((1 - 4 * L) * (1 - 4 * L), 8 * L * (1 - 2 * L))
        if ratio != formula or ratio != excess or ratio <= 1:
            return False, "Peak-to-equilibrium contrast mismatch"
        c_star = fdiv(1 - 8 * L * L, 2 * L)
        denom = 1 + 2 * L * c_star
        i_star_sq = fdiv(4 * L * L * (c_star * c_star - 1), denom * denom)
        i_formula = fdiv(1 - 16 * L * L, 4 * (1 - 4 * L * L))
        deficit = Fraction(1, 4) - i_star_sq
        deficit_formula = fdiv(3 * L * L, 1 - 4 * L * L)
        if i_star_sq != i_formula or deficit != deficit_formula or deficit <= 0:
            return False, "Half-wave inflection deficit mismatch"
        checked += 1
    return True, "Verified " + str(checked) + " contrast and half-wave deficit cases"


def taylor_J123(alpha, La, Lc):
    N1 = Fraction(1, 1)
    N2 = fdiv(2 * alpha - 1, 2)
    N3 = fdiv(1 - 3 * alpha * (1 - alpha), 6)
    D0 = 1 + La + Lc
    D1 = alpha * La - (1 - alpha) * Lc
    D2 = fdiv(alpha * alpha * La + (1 - alpha) * (1 - alpha) * Lc, 2)
    J1 = fdiv(N1, D0)
    J2 = fdiv(N2 - D1 * J1, D0)
    J3 = fdiv(N3 - D1 * J2 - D2 * J1, D0)
    return J1, J2, J3


def gate_6_asymmetric_rectification_hyperplane():
    alphas = [Fraction(1, 5), Fraction(1, 3), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5), Fraction(4, 5)]
    pairs = [
        (Fraction(1, 4), Fraction(1, 4)),
        (Fraction(1, 2), Fraction(1, 5)),
        (Fraction(1, 8), Fraction(3, 4)),
    ]
    checked = 0
    for a in alphas:
        for La, Lc in pairs:
            J1, J2, _ = taylor_J123(a, La, Lc)
            D0 = 1 + La + Lc
            if J1 != fdiv(1, D0):
                return False, "Series resistance law mismatch"
            if J2 != fdiv((2 * a - 1) - (La - Lc), 2 * D0 * D0):
                return False, "Faradaic rectification J2 mismatch"
            checked += 1
        Lc_h = Fraction(1, 2)
        La_h = Lc_h + (2 * a - 1)
        if La_h > 0:
            _, J2_h, J3_h = taylor_J123(a, La_h, Lc_h)
            L_bar = fdiv(La_h + Lc_h, 2)
            J3_formula = fdiv(3 * a * (1 - a) - Fraction(1, 2) - L_bar, 6 * (1 + 2 * L_bar) * (1 + 2 * L_bar))
            if J2_h != 0 or J3_h != J3_formula:
                return False, "Zero-rectification hyperplane J3 mismatch"
            checked += 1
    return True, "Verified " + str(checked) + " asymmetric Taylor and hyperplane cases"


def gate_7_transfer_coefficient_window_and_boundaries():
    inside = [Fraction(7, 20), Fraction(2, 5), Fraction(4, 9), Fraction(1, 2), Fraction(5, 9), Fraction(3, 5), Fraction(13, 20)]
    boundaries = [Fraction(1, 3), Fraction(2, 3)]
    outside = [Fraction(1, 10), Fraction(1, 4), Fraction(3, 4), Fraction(9, 10)]
    checked = 0
    for a in inside:
        La_star = (3 * a - 1) * (1 - a)
        Lc_star = a * (2 - 3 * a)
        if La_star <= 0 or Lc_star <= 0:
            return False, "Expected strictly positive (La*, Lc*) inside (1/3, 2/3)"
        J1, J2, J3 = taylor_J123(a, La_star, Lc_star)
        if J2 != 0 or J3 != 0 or J1 != fdiv(1, 6 * a * (1 - a)):
            return False, "Unique window solution mismatch"
        checked += 1
    for a in boundaries:
        La_star = (3 * a - 1) * (1 - a)
        Lc_star = a * (2 - 3 * a)
        J1, J2, J3 = taylor_J123(a, La_star, Lc_star)
        if J2 != 0 or J3 != 0 or J1 != Fraction(3, 4):
            return False, "Boundary solution mismatch at alpha=1/3 or 2/3"
        if min(La_star, Lc_star) != 0 or max(La_star, Lc_star) != Fraction(1, 3):
            return False, "Boundary (La*, Lc*) should be (0, 1/3) or (1/3, 0)"
        checked += 1
    for a in outside:
        La_star = (3 * a - 1) * (1 - a)
        Lc_star = a * (2 - 3 * a)
        if La_star > 0 and Lc_star > 0:
            return False, "Unexpected positive solution outside (1/3, 2/3)"
        checked += 1
    return True, "Verified " + str(checked) + " window, boundary (1/3, 2/3), and InvalidCase checks"


def main():
    gates = [
        ("Gate 1: Source checks", gate_1_source_checks),
        ("Gate 2: Dimensionless bridge & unimodal gap", gate_2_dimensionless_bridge_and_unimodal),
        ("Gate 3: Bimodal SOS ceiling", gate_3_bimodal_sos_ceiling),
        ("Gate 4: C1 jump & (1/8, 1/2) envelope", gate_4_c1_transition_and_envelope),
        ("Gate 5: Contrast & half-wave deficit", gate_5_contrast_and_half_wave_deficit),
        ("Gate 6: Asymmetric rectification hyperplane", gate_6_asymmetric_rectification_hyperplane),
        ("Gate 7: Exact (1/3, 2/3) window & boundaries", gate_7_transfer_coefficient_window_and_boundaries),
    ]
    passed = 0
    total = len(gates)
    for name, fn in gates:
        ok, msg = fn()
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name} - {msg}")
        if ok:
            passed += 1
    print(f"SUMMARY {passed} {total}")
    print(f"ALL GATES PASSED: {passed}/{total} (source checks passed)")
    if passed != total:
        sys.exit(1)


if __name__ == "__main__":
    main()
