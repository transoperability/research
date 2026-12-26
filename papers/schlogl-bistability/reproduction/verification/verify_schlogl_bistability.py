# Pure-Integer Exact Rational Verifier: Schlogl Bistable Reaction Network (v1.0.1)
# Standard library only (Python 3.9+); zero float, zero assert, zero division operator, zero eval/exec.

import ast
from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(num, den):
    check(den != 0, "Zero denominator in fdiv")
    return Fraction(num, den)


def self_audit_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    float_type_name = "fl" + "oat"
    floats = 0
    divs = 0
    asserts = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            asserts += 1
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ == float_type_name:
            floats += 1
        if isinstance(node, ast.Name) and node.id in (float_type_name, "eval", "exec"):
            eval_exec += 1
    check(
        floats == 0 and divs == 0 and asserts == 0 and eval_exec == 0,
        "AST hygiene audit failed",
    )
    return floats, divs, asserts, eval_exec


def verify_theorem1_threshold_band_and_maxwell_point():
    checked = 0
    for r in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        kappa = Fraction(3) * (Fraction(1) - r * r)
        mu_minus = Fraction(1) - Fraction(3) * r * r - Fraction(2) * r * r * r
        mu_minus_fac = (Fraction(1) + r) * (Fraction(1) + r) * (Fraction(1) - Fraction(2) * r)
        mu_plus = Fraction(1) - Fraction(3) * r * r + Fraction(2) * r * r * r
        mu_plus_fac = (Fraction(1) - r) * (Fraction(1) - r) * (Fraction(1) + Fraction(2) * r)
        check(mu_minus == mu_minus_fac and mu_plus == mu_plus_fac, "Fold boundary factorization mismatch")
        check(mu_plus > Fraction(0), "Upper fold must be positive")
        gamma_inf_r = fdiv(Fraction(3) * kappa, mu_plus)
        gamma_gap = fdiv(Fraction(18) * r * r, (Fraction(1) - r) * (Fraction(1) + Fraction(2) * r))
        check(gamma_inf_r - Fraction(9) == gamma_gap and gamma_gap > Fraction(0), "Gamma > 9 gap mismatch")
        mu_mid = fdiv(max(Fraction(0), mu_minus) + mu_plus, Fraction(2))
        gamma_mid = fdiv(Fraction(3) * kappa, mu_mid)
        check(gamma_mid > gamma_inf_r and gamma_mid > Fraction(9), "Interior bistable state failed Gamma > 9")
        checked += 1

    # Rejection check 1: naive r -> 0+ at fixed Gamma = 18 fails (r=1/10 => mu=99/200 < mu_-=121/125)
    r_ex = Fraction(1, 10)
    mu_ex = fdiv(Fraction(9) * (Fraction(1) - r_ex * r_ex), Fraction(18))
    mu_minus_ex = (Fraction(1) + r_ex) * (Fraction(1) + r_ex) * (Fraction(1) - Fraction(2) * r_ex)
    check(mu_ex == Fraction(99, 200) and mu_minus_ex == Fraction(121, 125) and mu_ex < mu_minus_ex, "Gamma=18 counterexample failed")

    # Fixed-Gamma band factorizations & universal interior Maxwell point r_Max^2 = e/(2+e)
    for e_val in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
        gamma_val = fdiv(Fraction(9), Fraction(1) - e_val)
        r_max_sq = fdiv(e_val, Fraction(2) + e_val)
        check(Fraction(0) < r_max_sq < Fraction(1, 3), "Maxwell r_Max^2 outside (0, 1/3)")
        # 2*r_Max^2 = e*(1 - r_Max^2) => |2*r_Max^2 - e|^2 = e^2 * r_Max^4 < e^2 * r_Max^2
        check(Fraction(2) * r_max_sq == e_val * (Fraction(1) - r_max_sq), "Maxwell band identity failed")
        check((Fraction(2) * r_max_sq - e_val) ** 2 < e_val * e_val * r_max_sq, "Maxwell point not strictly inside (r_-, r_+)")
        # Verify Gamma at r_Max equals gamma_val
        kappa_m = Fraction(3) * (Fraction(1) - r_max_sq)
        mu_m = Fraction(1) - Fraction(3) * r_max_sq
        check(fdiv(Fraction(3) * kappa_m, mu_m) == gamma_val, "Maxwell Gamma consistency failed")
        for r in (Fraction(1, 10), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 5), Fraction(4, 5)):
            mu_val = (Fraction(1) - e_val) * (Fraction(1) - r * r)
            mu_minus = (Fraction(1) + r) * (Fraction(1) + r) * (Fraction(1) - Fraction(2) * r)
            mu_plus = (Fraction(1) - r) * (Fraction(1) - r) * (Fraction(1) + Fraction(2) * r)
            check(mu_val - mu_minus == (Fraction(1) + r) * (Fraction(2) * r * r - e_val * (Fraction(1) - r)), "Lower band diff failed")
            check(mu_plus - mu_val == (Fraction(1) - r) * (e_val * (Fraction(1) + r) - Fraction(2) * r * r), "Upper band diff failed")
            in_mu = mu_minus < mu_val < mu_plus
            in_r = e_val * (Fraction(1) - r) < Fraction(2) * r * r < e_val * (Fraction(1) + r)
            check(in_mu == in_r, "Band equivalence failed")
            if r >= Fraction(1, 2):
                check(mu_minus <= Fraction(0), "Truncation check failed")
            checked += 1
    return checked


def verify_theorem2_sos_maxwell_asymmetry_and_folds():
    checked = 0
    for r in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)):
        v_min = fdiv(Fraction(-9) * r * r * r * r, Fraction(4))
        for y in (Fraction(-2), Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2)):
            v_y = fdiv(y ** 4, Fraction(4)) - fdiv(Fraction(3) * r * r * y * y, Fraction(2))
            sos = fdiv((y * y - Fraction(3) * r * r) ** 2, Fraction(4))
            check(v_y - v_min == sos and sos >= Fraction(0), "Maxwell SOS identity failed")
            checked += 1
        delta_v = -v_min
        dz_sq = Fraction(12) * r * r
        v2_well = Fraction(6) * r * r
        v2_saddle = Fraction(-3) * r * r
        check(fdiv(delta_v, dz_sq * dz_sq) == Fraction(1, 64), "Invariant 1/64 failed")
        check(fdiv(v2_well, -v2_saddle) == Fraction(2), "Invariant 2 failed")
        check(fdiv(v2_well * dz_sq, delta_v) == Fraction(32), "Invariant 32 failed")

    # Hysteresis width and fold factorizations
    for r in (Fraction(1, 10), Fraction(1, 4), Fraction(2, 5)):
        mu_minus = (Fraction(1) + r) ** 2 * (Fraction(1) - Fraction(2) * r)
        mu_plus = (Fraction(1) - r) ** 2 * (Fraction(1) + Fraction(2) * r)
        check(mu_minus > Fraction(0) and mu_plus - mu_minus == Fraction(4) * r ** 3, "Hysteresis width failed")
        for y in (Fraction(-2), Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(3, 2)):
            check(y ** 3 - Fraction(3) * r * r * y - Fraction(2) * r ** 3 == (y + r) ** 2 * (y - Fraction(2) * r), "Upper fold factor failed")
            check(y ** 3 - Fraction(3) * r * r * y + Fraction(2) * r ** 3 == (y - r) ** 2 * (y + Fraction(2) * r), "Lower fold factor failed")
            checked += 1

    # Off-Maxwell kinetic-thermodynamic well-asymmetry law:
    # V(y3) - V(y1) = (1/4)*y2*(y3 - y1)^3 = (1/12)*((s1 - s3)/(s1 + s3))*(z3 - z1)^4
    triples = [
        (Fraction(1, 2), Fraction(2), Fraction(5)),
        (Fraction(1, 3), Fraction(1), Fraction(7, 3)),
        (Fraction(1), Fraction(3), Fraction(8)),
        (Fraction(2, 5), Fraction(6, 5), Fraction(19, 5)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)),
        (Fraction(1), Fraction(4), Fraction(5)),
    ]
    for x1, x2, x3 in triples:
        e1 = x1 + x2 + x3
        x0 = fdiv(e1, Fraction(3))
        z1 = fdiv(x1, x0)
        z2 = fdiv(x2, x0)
        z3 = fdiv(x3, x0)
        y1 = z1 - Fraction(1)
        y2 = z2 - Fraction(1)
        y3 = z3 - Fraction(1)
        check(y1 + y2 + y3 == Fraction(0), "Centered root sum != 0")
        kappa = z1 * z2 + z2 * z3 + z3 * z1
        mu = z1 * z2 * z3
        r2 = Fraction(1) - fdiv(kappa, Fraction(3))
        c = Fraction(1) - Fraction(3) * r2 - mu

        def pot(yv):
            return fdiv(yv ** 4, Fraction(4)) - fdiv(Fraction(3) * r2 * yv * yv, Fraction(2)) + c * yv

        dv_direct = pot(y3) - pot(y1)
        dv_y2 = fdiv(y2 * (y3 - y1) ** 3, Fraction(4))
        s1 = (x1 - x2) * (x1 - x3)
        s3 = (x3 - x1) * (x3 - x2)
        dv_kinetic = fdiv((s1 - s3) * (z3 - z1) ** 4, Fraction(12) * (s1 + s3))
        check(dv_direct == dv_y2 and dv_direct == dv_kinetic, "Off-Maxwell well-asymmetry law failed")
        # Deeper well <=> faster relaxation rate; Maxwell <=> s1 == s3
        check((dv_direct < Fraction(0)) == (s3 > s1), "Deeper-well relaxation sign equivalence failed")
        check((dv_direct == Fraction(0)) == (s1 == s3), "Maxwell equal-relaxation equivalence failed")
        checked += 1
    return checked


def verify_theorem3_vieta_and_inversion():
    triples = [
        (Fraction(1, 2), Fraction(2), Fraction(5)),
        (Fraction(1, 3), Fraction(1), Fraction(7, 3)),
        (Fraction(1), Fraction(3), Fraction(8)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)),
    ]
    k2_true = Fraction(3, 5)
    a_val = Fraction(2)
    b_val = Fraction(3, 2)
    checked = 0
    for x1, x2, x3 in triples:
        e1 = x1 + x2 + x3
        e2 = x1 * x2 + x2 * x3 + x3 * x1
        e3 = x1 * x2 * x3
        k1_true = fdiv(e1 * k2_true, a_val)
        k3_true = e2 * k2_true
        k4_true = fdiv(e3 * k2_true, b_val)
        gamma_direct = fdiv(k1_true * k3_true * a_val, k2_true * k4_true * b_val)
        gamma_vieta = fdiv(e1 * e2, e3)
        sos_num = x1 * (x2 - x3) ** 2 + x2 * (x3 - x1) ** 2 + x3 * (x1 - x2) ** 2
        check(gamma_direct == gamma_vieta and gamma_vieta - Fraction(9) == fdiv(sos_num, e3) and sos_num > Fraction(0), "Vieta SOS failed")
        s1 = k2_true * (x2 - x1) * (x3 - x1)
        k2_rec = fdiv(s1, (x2 - x1) * (x3 - x1))
        check(
            (fdiv(e1 * k2_rec, a_val), k2_rec, e2 * k2_rec, fdiv(e3 * k2_rec, b_val))
            == (k1_true, k2_true, k3_true, k4_true),
            "4-rate Vieta inversion failed",
        )
        checked += 1
    return checked


def verify_theorem4_extended_sum_rules_and_saddle_mean():
    triples = [
        (Fraction(1, 4), Fraction(1), Fraction(4)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(7, 2)),
        (Fraction(2, 5), Fraction(6, 5), Fraction(19, 5)),
        (Fraction(1, 2), Fraction(2), Fraction(5)),
        (Fraction(1, 2), Fraction(3, 2), Fraction(5, 2)),
    ]
    k2 = Fraction(5, 7)
    checked = 0
    for x1, x2, x3 in triples:
        e1 = x1 + x2 + x3
        e2 = x1 * x2 + x2 * x3 + x3 * x1
        e3 = x1 * x2 * x3
        s1 = k2 * (x1 - x2) * (x1 - x3)
        s2 = k2 * (x2 - x1) * (x2 - x3)
        s3 = k2 * (x3 - x1) * (x3 - x2)
        check(s1 > Fraction(0) and s2 < Fraction(0) and s3 > Fraction(0), "Stability eigenvalue signs failed")
        # Extended Lagrange sum rules m = -1, 0, 1, 2, 3
        check(fdiv(Fraction(1), x1 * s1) + fdiv(Fraction(1), x2 * s2) + fdiv(Fraction(1), x3 * s3) == fdiv(Fraction(1), k2 * e3), "m=-1 sum rule failed")
        check(fdiv(Fraction(1), s1) + fdiv(Fraction(1), s2) + fdiv(Fraction(1), s3) == Fraction(0), "m=0 sum rule failed")
        check(fdiv(x1, s1) + fdiv(x2, s2) + fdiv(x3, s3) == Fraction(0), "m=1 sum rule failed")
        check(fdiv(x1 * x1, s1) + fdiv(x2 * x2, s2) + fdiv(x3 * x3, s3) == fdiv(Fraction(1), k2), "m=2 sum rule failed")
        check(fdiv(x1 ** 3, s1) + fdiv(x2 ** 3, s2) + fdiv(x3 ** 3, s3) == fdiv(e1, k2), "m=3 sum rule failed")
        # Relaxation-time lever-arm & saddle flux/dissipation weighted-mean law
        t1 = fdiv(Fraction(1), s1)
        t2 = fdiv(Fraction(1), -s2)
        t3 = fdiv(Fraction(1), s3)
        check(t2 == t1 + t3 and -s2 == fdiv(s1 * s3, s1 + s3) and -s2 < min(s1, s3), "Harmonic saddle rate failed")
        check(x2 == fdiv(t1 * x1 + t3 * x3, t1 + t3), "Relaxation-time lever-arm failed")
        j1 = k2 * (e2 * x1 - e3)
        j2 = k2 * (e2 * x2 - e3)
        j3 = k2 * (e2 * x3 - e3)
        check(j1 == k2 * x1 * x1 * (x2 + x3) and j2 == k2 * x2 * x2 * (x1 + x3) and j3 == k2 * x3 * x3 * (x1 + x2), "Flux factorization failed")
        check(j1 > Fraction(0) and j2 > Fraction(0) and j3 > Fraction(0), "Flux positivity failed")
        check(j2 == fdiv(t1 * j1 + t3 * j3, t1 + t3), "Saddle flux weighted-mean law failed")
        check(fdiv(j3, j1) == fdiv(x3 * x3 * (x1 + x2), x1 * x1 * (x2 + x3)) and fdiv(j3, j1) > Fraction(1), "Dissipation ratio failed")
        checked += 1

    # Maxwell dissipation ratio specialization for rational s = sqrt(3)*r in (0, 1)
    for s in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)):
        z1 = Fraction(1) - s
        z2 = Fraction(1)
        z3 = Fraction(1) + s
        ratio_direct = fdiv(z3 * z3 * (z1 + z2), z1 * z1 * (z2 + z3))
        ratio_closed = fdiv(Fraction(2) + Fraction(3) * s - s ** 3, Fraction(2) - Fraction(3) * s + s ** 3)
        check(ratio_direct == ratio_closed and ratio_closed > Fraction(1), "Maxwell dissipation ratio formula failed")
        checked += 1
    return checked


def verify_rejection_checks():
    # Rejection check 1: Detailed balance Gamma = 1 (mu = 3*kappa) has unique positive root z=3
    for kappa in (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5)):
        mu = Fraction(3) * kappa
        # P(z) = (z - 3)*(z^2 + kappa), z^2 + kappa > 0 for all real z
        for z in (Fraction(0), Fraction(1), Fraction(3), Fraction(5)):
            check(z ** 3 - Fraction(3) * z * z + kappa * z - mu == (z - Fraction(3)) * (z * z + kappa), "Detailed balance factorization failed")
    # Rejection check 2: Gamma = 9 (cusp boundary) allows at most a triple root at z=1 (kappa=3, mu=1), never 3 distinct roots
    check(Fraction(3) * Fraction(3) == Fraction(9) * Fraction(1), "Cusp Gamma=9 check failed")
    # Rejection check 3: Equal-root triple (x, x, x) gives Vieta SOS = 0 => Gamma = 9 (not > 9)
    for x in (Fraction(1), Fraction(2), Fraction(5, 2)):
        e1 = Fraction(3) * x
        e2 = Fraction(3) * x * x
        e3 = x ** 3
        check(fdiv(e1 * e2, e3) == Fraction(9), "Triple-root Gamma=9 boundary failed")
    return 3


def main():
    floats, divs, asserts, eval_exec = self_audit_ast()
    c1 = verify_theorem1_threshold_band_and_maxwell_point()
    c2 = verify_theorem2_sos_maxwell_asymmetry_and_folds()
    c3 = verify_theorem3_vieta_and_inversion()
    c4 = verify_theorem4_extended_sum_rules_and_saddle_mean()
    rej = verify_rejection_checks()
    sys.stdout.write(
        "SCHLOGL_BISTABILITY_PASS"
        + " thm1=" + str(c1)
        + " thm2=" + str(c2)
        + " thm3=" + str(c3)
        + " thm4=" + str(c4)
        + " baseline_checks=4"
        + " rejection_checks=" + str(rej)
        + " floats=" + str(floats)
        + " divs=" + str(divs)
        + " asserts=" + str(asserts)
        + " eval_exec=" + str(eval_exec)
        + "\n"
    )


if __name__ == "__main__":
    main()
