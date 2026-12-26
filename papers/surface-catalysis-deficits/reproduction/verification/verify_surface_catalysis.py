#!/usr/bin/env python3
"""Exact rational verifier for surface catalysis deficit and facet-bound theorems.

Pure Python 3.9+ standard library (fractions.Fraction, ast, sys):
zero floating-point literals, zero assert statements, zero ast.Div nodes.
Checks 11 conditions: 4 positive controls, 3 negative controls, 3 sharpness tests,
and 1 AST self-audit.
"""

import ast
import sys
from fractions import Fraction


def r_lh(xa, xb):
    """Normalized Langmuir-Hinshelwood bimolecular rate x_A*x_B / (1 + x_A + x_B)^2."""
    den = 1 + xa + xb
    return xa * xb * Fraction(1, den * den)


def tof_sabatier(k_val, a_val, b_val):
    """Normalized Sabatier turnover frequency a^2*K / ((1 + a^2*K)*(1 + b^2*K))."""
    a2 = a_val * a_val
    b2 = b_val * b_val
    return a2 * k_val * Fraction(1, (1 + a2 * k_val) * (1 + b2 * k_val))


def r_facet(z):
    """Local Langmuir facet activity r(z) = z / (5 + z)."""
    return z * Fraction(1, 5 + z)


def q_lower(z):
    """Exact quadratic Hermite lower certificate on [1, 4]."""
    return Fraction(3, 8) + 5 * (z - 3) * Fraction(1, 64) - 5 * (z - 3) * (z - 3) * Fraction(1, 384)


def q_upper(z):
    """Exact quadratic Hermite upper certificate on [1, 4]."""
    return Fraction(2, 7) + 5 * (z - 2) * Fraction(1, 49) - 5 * (z - 2) * (z - 2) * Fraction(1, 441)


def main():
    checks = []

    # 1. Exact LH poisoning optimum x_A* = 1 + x_B and perfect-square deficit
    p1 = True
    for xb in (Fraction(1, 2), Fraction(2, 1), Fraction(5, 1)):
        rmax = xb * Fraction(1, 4 * (1 + xb))
        for xa in (Fraction(1, 4), Fraction(1, 1), 1 + xb, Fraction(10, 1)):
            lhs = rmax - r_lh(xa, xb)
            diff = xa - 1 - xb
            den = 1 + xa + xb
            rhs = xb * diff * diff * Fraction(1, 4 * (1 + xb) * den * den)
            if lhs != rhs or lhs < 0:
                p1 = False
    checks.append(("POSITIVE_CONTROL_1_lh_poisoning_deficit", p1))

    # 2. Exact quarter-surface ceiling 1/4 - theta_A*theta_B and equimolar feed deficit
    p2 = True
    for (xa, xb) in (
        (Fraction(1, 1), Fraction(1, 1)),
        (Fraction(1, 2), Fraction(5, 2)),
        (Fraction(3, 1), Fraction(7, 1)),
        (Fraction(10, 1), Fraction(10, 1)),
    ):
        s_val = xa + xb
        den = 1 + s_val
        lhs1 = Fraction(1, 4) - r_lh(xa, xb)
        rhs1 = ((xa - xb) * (xa - xb) + 2 * s_val + 1) * Fraction(1, 4 * den * den)
        lhs2 = s_val * s_val * Fraction(1, 4 * den * den) - r_lh(xa, xb)
        rhs2 = (xa - xb) * (xa - xb) * Fraction(1, 4 * den * den)
        if lhs1 != rhs1 or not (lhs1 > 0) or lhs2 != rhs2 or lhs2 < 0:
            p2 = False
    checks.append(("POSITIVE_CONTROL_2_quarter_surface_and_equimolar_deficit", p2))

    # 3. Exact Sabatier volcano peak K* = 1/(a*b) and perfect-square deficit
    p3 = True
    a_val, b_val = Fraction(2, 1), Fraction(3, 1)
    tof_max = a_val * a_val * Fraction(1, (a_val + b_val) * (a_val + b_val))
    for k_val in (Fraction(1, 20), Fraction(1, 6), Fraction(1, 2), Fraction(3, 1)):
        lhs = tof_max - tof_sabatier(k_val, a_val, b_val)
        abk = a_val * b_val * k_val - 1
        rhs = (
            a_val
            * a_val
            * abk
            * abk
            * Fraction(
                1,
                (a_val + b_val) * (a_val + b_val) * (1 + a_val * a_val * k_val) * (1 + b_val * b_val * k_val),
            )
        )
        if lhs != rhs or lhs < 0:
            p3 = False
    checks.append(("POSITIVE_CONTROL_3_sabatier_volcano_deficit", p3))

    # 4. Exact rational Hermite bounds for catalyst facet r(z) = z/(5+z) on [1, 4]
    p4 = True
    for num in range(10, 41):
        zv = Fraction(num, 10)
        rem_l = r_facet(zv) - q_lower(zv)
        ex_l = 5 * (zv - 1) * (zv - 3) * (zv - 3) * Fraction(1, 384 * (5 + zv))
        rem_u = q_upper(zv) - r_facet(zv)
        ex_u = 5 * (4 - zv) * (zv - 2) * (zv - 2) * Fraction(1, 441 * (5 + zv))
        if rem_l != ex_l or rem_l < 0 or rem_u != ex_u or rem_u < 0:
            p4 = False
    z_grid = [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)]
    r_vals = [r_facet(z) for z in z_grid]
    w_p = [Fraction(1, 4), Fraction(0, 1), Fraction(3, 4), Fraction(0, 1)]
    w_q = [Fraction(0, 1), Fraction(3, 4), Fraction(0, 1), Fraction(1, 4)]
    mp = sum(w * z for w, z in zip(w_p, z_grid))
    mq = sum(w * z for w, z in zip(w_q, z_grid))
    vp = sum(w * z * z for w, z in zip(w_p, z_grid)) - mp * mp
    vq = sum(w * z * z for w, z in zip(w_q, z_grid)) - mq * mq
    ep = sum(w * rv for w, rv in zip(w_p, r_vals))
    eq = sum(w * rv for w, rv in zip(w_q, r_vals))
    r_hom = r_facet(Fraction(5, 2))
    if not (
        mp == Fraction(5, 2)
        and mq == Fraction(5, 2)
        and vp == Fraction(3, 4)
        and vq == Fraction(3, 4)
        and ep == Fraction(31, 96)
        and eq == Fraction(41, 126)
        and r_hom == Fraction(1, 3)
        and ep < eq < r_hom
        and (eq - ep) == Fraction(5, 2016)
    ):
        p4 = False
    checks.append(("POSITIVE_CONTROL_4_facet_hermite_bounds", p4))

    # 5. Negative control 1: Excess A poisoning strictly depresses rate
    n1 = r_lh(Fraction(6, 1), Fraction(2, 1)) < r_lh(Fraction(3, 1), Fraction(2, 1))
    checks.append(("NEGATIVE_CONTROL_1_excess_poisoning", n1))

    # 6. Negative control 2: Bimolecular coverage product strictly < 1/4
    n2 = r_lh(Fraction(1000, 1), Fraction(1000, 1)) < Fraction(1, 4)
    checks.append(("NEGATIVE_CONTROL_2_strict_quarter_ceiling", n2))

    # 7. Negative control 3: Non-equimolar feed strictly underperforms equimolar feed
    n3 = r_lh(Fraction(1, 1), Fraction(5, 1)) < r_lh(Fraction(3, 1), Fraction(3, 1))
    checks.append(("NEGATIVE_CONTROL_3_non_equimolar_suboptimal", n3))

    # 8. Sharpness 1: +/- eps drop around LH optimum x_A* = 3 (for x_B = 2)
    eps = Fraction(1, 1000000)
    r_opt = r_lh(Fraction(3, 1), Fraction(2, 1))
    s1 = (
        r_opt == Fraction(1, 6)
        and r_lh(Fraction(3, 1) - eps, Fraction(2, 1)) < r_opt
        and r_lh(Fraction(3, 1) + eps, Fraction(2, 1)) < r_opt
    )
    checks.append(("SHARPNESS_1_lh_optimum_peak", s1))

    # 9. Sharpness 2: +/- eps drop around Sabatier peak K* = 1/6 (a=2, b=3)
    k_star = Fraction(1, 6)
    t_opt = tof_sabatier(k_star, a_val, b_val)
    s2 = (
        t_opt == tof_max
        and tof_sabatier(k_star - eps, a_val, b_val) < t_opt
        and tof_sabatier(k_star + eps, a_val, b_val) < t_opt
    )
    checks.append(("SHARPNESS_2_sabatier_peak", s2))

    # 10. Sharpness 3: Exact Hermite node contact and strict gap +/- eps away
    s3 = (
        r_facet(Fraction(1, 1)) == q_lower(Fraction(1, 1))
        and r_facet(Fraction(3, 1)) == q_lower(Fraction(3, 1))
        and r_facet(Fraction(3, 1) - eps) > q_lower(Fraction(3, 1) - eps)
        and r_facet(Fraction(3, 1) + eps) > q_lower(Fraction(3, 1) + eps)
        and r_facet(Fraction(2, 1)) == q_upper(Fraction(2, 1))
        and r_facet(Fraction(4, 1)) == q_upper(Fraction(4, 1))
        and q_upper(Fraction(2, 1) - eps) > r_facet(Fraction(2, 1) - eps)
        and q_upper(Fraction(2, 1) + eps) > r_facet(Fraction(2, 1) + eps)
    )
    checks.append(("SHARPNESS_3_hermite_contact", s3))

    # 11. AST self-audit: 0 float, 0 assert, 0 ast.Div
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    n_div = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    n_assert = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Assert))
    n_float = sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    )
    hygiene = (n_div == 0) and (n_assert == 0) and (n_float == 0)
    checks.append(("HYGIENE_AST_AUDIT", hygiene))

    overall = True
    for name, ok in checks:
        print(name, "PASS" if ok else "FAIL")
        if not ok:
            overall = False
    print("SURFACE_CATALYSIS_PASS" if overall else "SURFACE_CATALYSIS_FAIL", f"checks={len(checks)}")
    if not overall:
        sys.exit(1)


if __name__ == "__main__":
    main()
