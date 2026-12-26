#!/usr/bin/env python3
"""verify_diprotic_buffer_bifurcation.py
pure Python 3.9+ exact verifier for:
Diprotic Van Slyke Buffer-Capacity Bifurcation at K1/K2 = 16,
Pure-Rational SOS Peak Ceiling, C^1 Second-Order Transition,
Inward pKa Shift, and Midpoint Ampholyte Conservation Law.

Rules: 0 float, 0 assert, 0 ast.Div, 0 eval/exec, sys.exit(1) on failure.
"""
import ast
import sys
from fractions import Fraction


def fdiv(a, b):
    fa = Fraction(a)
    fb = Fraction(b)
    if fb.numerator == 0:
        raise ZeroDivisionError("Zero denominator in exact Fraction division")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def b_raw(h, k1, k2):
    num = k1 * h * (h * h + Fraction(4, 1) * k2 * h + k1 * k2)
    den = (h * h + k1 * h + k1 * k2) ** 2
    return fdiv(num, den)


def b_var(h, k1, k2):
    d = h * h + k1 * h + k1 * k2
    a1 = fdiv(k1 * h, d)
    a2 = fdiv(k1 * k2, d)
    mean = a1 + Fraction(2, 1) * a2
    m2 = a1 + Fraction(4, 1) * a2
    return m2 - mean * mean


def b_s(s, kappa):
    return fdiv(kappa * s + Fraction(4, 1), (s + kappa) ** 2)


def db_ds(s, kappa):
    return fdiv(kappa * kappa - Fraction(8, 1) - kappa * s, (s + kappa) ** 3)


def main():
    passed = 0
    total = 7
    zero = Fraction(0, 1)
    one = Fraction(1, 1)
    two = Fraction(2, 1)
    four = Fraction(4, 1)

    def check(gate_name, cond, detail=""):
        nonlocal passed
        if cond:
            passed += 1
            print(f"[PASS] {gate_name}")
        else:
            print(f"[FAIL] {gate_name}: {detail}")
            sys.exit(1)

    with open(__file__, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source)
    bad_nodes = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            bad_nodes.append("ast.Div")
        elif isinstance(node, ast.Assert):
            bad_nodes.append("ast.Assert")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad_nodes.append("float_literal")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec"):
                bad_nodes.append(f"call:{node.func.id}")
    check("Gate 1: Source checks", len(bad_nodes) == 0, str(bad_nodes))

    g2_ok = True
    h0 = Fraction(3, 5)
    for kappa in (Fraction(1, 2), one, two, four, Fraction(7, 1)):
        k1 = kappa * h0
        k2 = fdiv(h0, kappa)
        for u in (Fraction(1, 5), Fraction(1, 2), one, Fraction(3, 1), Fraction(7, 1)):
            h = u * h0
            s = u + fdiv(one, u)
            v_raw = b_raw(h, k1, k2)
            v_var = b_var(h, k1, k2)
            v_s = b_s(s, kappa)
            if not (v_raw == v_var == v_s):
                g2_ok = False
    check("Gate 2: Exact Equivalence B(h) == Var(nu) == B(s; kappa)", g2_ok)

    g3_ok = True
    for kappa in (Fraction(1, 4), one, two, Fraction(3, 1), four):
        b_mid = fdiv(two, kappa + two)
        if b_s(two, kappa) != b_mid:
            g3_ok = False
        for s in (two, Fraction(5, 2), Fraction(4, 1), Fraction(10, 1)):
            gap = fdiv(
                (s - two) * (two * (s - two) + (four - kappa) * (kappa + two)),
                (kappa + two) * ((s + kappa) ** 2),
            )
            if b_mid - b_s(s, kappa) != gap or gap < zero:
                g3_ok = False
    for s in (Fraction(5, 2), Fraction(5, 1), Fraction(10, 1)):
        if fdiv(one, Fraction(3, 1)) - b_s(s, four) != fdiv(
            (s - two) ** 2, Fraction(3, 1) * ((s + four) ** 2)
        ):
            g3_ok = False
    check("Gate 3: Unimodal Regime (kappa <= 4) Exact Gap & Quartic Flat-Top at kappa=4", g3_ok)

    g4_ok = True
    for kappa in (Fraction(9, 2), Fraction(5, 1), Fraction(8, 1), Fraction(20, 1)):
        s_star = kappa - fdiv(Fraction(8, 1), kappa)
        b_max = fdiv(kappa * kappa, four * (kappa * kappa - four))
        if s_star <= two or db_ds(s_star, kappa) != zero or b_s(s_star, kappa) != b_max:
            g4_ok = False
        for s in (two, Fraction(3, 1), s_star, kappa + fdiv(one, kappa), Fraction(25, 1)):
            sos = fdiv(
                (kappa * s - (kappa * kappa - Fraction(8, 1))) ** 2,
                four * (kappa * kappa - four) * ((s + kappa) ** 2),
            )
            if b_max - b_s(s, kappa) != sos or sos < zero:
                g4_ok = False
    check("Gate 4: Bimodal Regime (kappa > 4) Pure-Rational SOS Peak Ceiling", g4_ok)

    g5_ok = True
    b_mid_4 = fdiv(two, four + two)
    b_max_4 = fdiv(four * four, four * (four * four - four))
    d1_left = fdiv(-two, (four + two) ** 2)
    d1_right = fdiv(-two * four, (four * four - four) ** 2)
    d2_left = fdiv(four, (four + two) ** 3)
    d2_right = fdiv(two * (Fraction(3, 1) * four * four + four), (four * four - four) ** 3)
    if not (b_mid_4 == b_max_4 == Fraction(1, 3)):
        g5_ok = False
    if not (d1_left == d1_right == Fraction(-1, 18)):
        g5_ok = False
    if not (
        d2_left == Fraction(1, 54)
        and d2_right == Fraction(13, 216)
        and d2_right - d2_left == Fraction(1, 24)
    ):
        g5_ok = False
    for s in (two, Fraction(3, 1), Fraction(7, 1)):
        if b_s(s, two) != fdiv(two, s + two):
            g5_ok = False
    if b_s(two, two) != Fraction(1, 2):
        g5_ok = False
    check("Gate 5: Exact C1 Second-Order Transition at kappa=4 & Statistical Site Law kappa=2", g5_ok)

    g6_ok = True
    for kappa in (Fraction(5, 1), Fraction(6, 1), Fraction(10, 1), Fraction(25, 1)):
        b_max = fdiv(kappa * kappa, four * (kappa * kappa - four))
        b_mid = fdiv(two, kappa + two)
        ratio = fdiv(b_max, b_mid)
        if ratio != fdiv(kappa * kappa, Fraction(8, 1) * (kappa - two)):
            g6_ok = False
        if ratio != one + fdiv((kappa - four) ** 2, Fraction(8, 1) * (kappa - two)):
            g6_ok = False
        s_pk = kappa + fdiv(one, kappa)
        s_star = kappa - fdiv(Fraction(8, 1), kappa)
        if s_pk - s_star != fdiv(Fraction(9, 1), kappa):
            g6_ok = False
        b_pk = b_s(s_pk, kappa)
        b_pk_cls = fdiv(
            kappa * kappa * (kappa * kappa + Fraction(5, 1)), (two * kappa * kappa + one) ** 2
        )
        exc_cls = fdiv(
            Fraction(81, 1) * kappa * kappa,
            four * (kappa * kappa - four) * ((two * kappa * kappa + one) ** 2),
        )
        if b_pk != b_pk_cls or b_max - b_pk != exc_cls or exc_cls <= zero:
            g6_ok = False
    check("Gate 6: Peak-to-Valley Contrast, Inward Shift 9/kappa & Excess Over pH=pKa", g6_ok)

    g7_ok = True
    for kappa in (Fraction(1, 10), Fraction(1, 2), one, two, four, Fraction(10, 1)):
        b_mid = fdiv(two, kappa + two)
        alpha1_mid = fdiv(kappa, kappa + two)
        if b_mid + alpha1_mid != one:
            g7_ok = False
        if not (zero < b_mid < one):
            g7_ok = False
    check("Gate 7: Exact Midpoint Ampholyte Conservation B_mid + alpha_1 == 1 & Popoviciu Bound", g7_ok)

    if passed == total:
        print(f"SUMMARY {passed} {total}")
        print(f"ALL GATES PASSED: {passed}/{total} (source checks passed)")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
