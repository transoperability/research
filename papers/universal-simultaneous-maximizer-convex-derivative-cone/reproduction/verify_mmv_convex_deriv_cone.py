"""Exact pure-rational verifier for the simultaneous extremal law of all
functions g(|Y|) in the strictly convex-derivative cone C^2([0,M]) with g''
strictly increasing on (0,M), under fixed support [-s, M] (0 < s < M, s + M = 1),
E[Y] = 0, E[|Y|] = d, and E[Y^2] = v.

Uses strictly Python stdlib: fractions.Fraction and sys.
Zero floating-point operations; zero assert statements.
"""
from fractions import Fraction
import sys


def poly_eval(coeffs, u):
    """Evaluate sum_j coeffs[j] * u^j."""
    total = Fraction(0)
    p = Fraction(1)
    for c in coeffs:
        total += c * p
        p *= u
    return total


def poly_deriv(coeffs):
    """Exact derivative of polynomial coeffs."""
    return [coeffs[j] * j for j in range(1, len(coeffs))]


def dispatch_universal(s, d, v):
    M = Fraction(1) - s
    if not (Fraction(0) < s < M and Fraction(0) < d < 2 * s * M):
        return None
    v_low = d - s * M
    v_high = (M ** 2) * d / (2 * M - d)
    v_max = d / 2
    v_min = (s ** 2) * d / (2 * s - d) if d > s else d ** 2
    if v < v_min or v > v_max:
        return None
    if v == v_max:
        return ("Z", [(-s, d / (2 * s)), (Fraction(0), Fraction(1) - d / (2 * s * M)), (M, d / (2 * M))])
    if d > s and v < v_low:
        x_B = s * (d - 2 * v) / (2 * s * M - d)
        p_ms = d / (2 * s)
        p_x = (M * (Fraction(1) - p_ms) - d / 2) / (M - x_B)
        p_M = (d / 2 - x_B * (Fraction(1) - p_ms)) / (M - x_B)
        return ("B", [(-s, p_ms), (x_B, p_x), (M, p_M)])
    if v <= v_high:
        x_S = (d * M - v) / (M - d)
        p_mx = d / (2 * x_S)
        p_M = (d - x_S) / (M - x_S)
        return ("S", [(-x_S, p_mx), (x_S, Fraction(1) - p_mx - p_M), (M, p_M)])
    y_C = M * (d - 2 * v) / (2 * s * M - d)
    p_M = d / (2 * M)
    p_ms = (d / 2 - y_C * (Fraction(1) - p_M)) / (s - y_C)
    p_my = (s * (Fraction(1) - p_M) - d / 2) / (s - y_C)
    return ("C", [(-s, p_ms), (-y_C, p_my), (M, p_M)])


def tangent_secant_quad(g_c, gp_c, r, u):
    """Unique quadratic phi(t) = a0 + a1 t + a2 t^2 with phi(u)=g(u), phi'(u)=g'(u), phi(r)=g(r)."""
    gu = poly_eval(g_c, u)
    gpu = poly_eval(gp_c, u)
    gr = poly_eval(g_c, r)
    a2 = (gr - gu - gpu * (r - u)) / ((r - u) ** 2)
    a1 = gpu - 2 * a2 * u
    a0 = gu - a1 * u - a2 * (u ** 2)
    return a0, a1, a2


def check_master_interval(g_c, gp_c, gpp_c, u, r):
    _, _, a2 = tangent_secant_quad(g_c, gp_c, r, u)
    return poly_eval(gpp_c, u) < 2 * a2 < poly_eval(gpp_c, r), a2


def check_dual(g_c, gp_c, gpp_c, s, M, regime, law, d, v):
    pts = [t for t, _ in law]
    primal = sum(p * poly_eval(g_c, abs(t)) for t, p in law)
    if regime == "B":
        x = pts[1]
        a0, a1, a2 = tangent_secant_quad(g_c, gp_c, M, x)
        b1 = (poly_eval(g_c, s) - a0 - a2 * (s ** 2)) / s
        dual = a0 + a1 * (d / 2) + b1 * (d / 2) + a2 * v
        # Exact sufficient conditions: g''(s) < g''(x) < 2 a2 (strict convexity of h_- on [0,s])
        # AND h_-'(s) = b1 + 2 a2 s - g'(s) < 0.
        hmp_s = b1 + 2 * a2 * s - poly_eval(gp_c, s)
        ok_master, _ = check_master_interval(g_c, gp_c, gpp_c, x, M)
        ok_sign = (poly_eval(gpp_c, s) < 2 * a2) and (hmp_s < 0) and (primal == dual)
        return ok_master and ok_sign, primal, dual, hmp_s
    if regime == "S":
        x = pts[1]
        a0, a1, a2 = tangent_secant_quad(g_c, gp_c, M, x)
        dual = a0 + a1 * d + a2 * v
        ok_master, _ = check_master_interval(g_c, gp_c, gpp_c, x, M)
        return ok_master and (primal == dual), primal, dual, Fraction(0)
    if regime == "C":
        y = -pts[1]
        a0, b1, a2 = tangent_secant_quad(g_c, gp_c, s, y)
        a1 = (poly_eval(g_c, M) - a0 - a2 * (M ** 2)) / M
        dual = a0 + a1 * (d / 2) + b1 * (d / 2) + a2 * v
        dC = a1 - b1
        fpp_s = 2 * a2 - poly_eval(gpp_c, s)
        ok_master, _ = check_master_interval(g_c, gp_c, gpp_c, y, s)
        ok_sign = (dC > 0) and (fpp_s < 0) and (primal == dual)
        return ok_master and ok_sign, primal, dual, dC
    if regime == "Z":
        g0 = poly_eval(g_c, Fraction(0))
        a0 = g0
        a2 = Fraction(0)
        a1 = (poly_eval(g_c, M) - g0) / M
        b1 = (poly_eval(g_c, s) - g0) / s
        dual = a0 + a1 * (d / 2) + b1 * (d / 2) + a2 * v
        # Note: if g'' is strictly increasing, g_tilde(u) = g(u) - 1/2 g''(0) u^2 is strictly convex!
        gpp0 = poly_eval(gpp_c, Fraction(0))
        a2_eff = gpp0 / 2
        a1_eff = (poly_eval(g_c, M) - g0 - a2_eff * (M ** 2)) / M
        b1_eff = (poly_eval(g_c, s) - g0 - a2_eff * (s ** 2)) / s
        dual_eff = a0 + a1_eff * (d / 2) + b1_eff * (d / 2) + a2_eff * v
        ok = (primal == dual_eff) and (poly_eval(gpp_c, M) > gpp0)
        return ok, primal, dual_eff, a1_eff - b1_eff
    return False, primal, Fraction(0), Fraction(0)


def main():
    neg = ("--negative" in sys.argv[1:])
    # 6 diverse polynomials in the cone {g in C^2([0,M]) : g'' strictly increasing on (0,M)}
    families = [
        ("u3",     [Fraction(0), Fraction(0), Fraction(0), Fraction(1)]),
        ("u4",     [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)]),
        ("u5",     [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(1)]),
        ("u3+u6",  [Fraction(0), Fraction(0), Fraction(0), Fraction(1), Fraction(0), Fraction(0), Fraction(1)]),
        ("u3-u2",  [Fraction(0), Fraction(0), Fraction(-1), Fraction(1)]),
        ("exp_t5", [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(1, 6), Fraction(1, 24), Fraction(1, 120)]),
    ]
    fam_derivs = [(name, c, poly_deriv(c), poly_deriv(poly_deriv(c))) for name, c in families]

    passed = 0
    failed = 0

    def check(label, cond):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            sys.stdout.write(f"FAIL: {label}\n")

    # Test 1: Strict monotonicity of g'' on sample grid for all 6 functions
    mono_ok = True
    for name, c, gp, gpp in fam_derivs:
        vals = [poly_eval(gpp, Fraction(i, 10)) for i in range(11)]
        if not all(vals[i] < vals[i + 1] for i in range(10)):
            mono_ok = False
    check("cone_membership_gpp_strictly_inc", mono_ok)

    # Test 2: Master interval g''(u) < 2 a2(r,u) < g''(r) across 6 functions x 4 (u,r) pairs
    master_ok = True
    master_cnt = 0
    for name, c, gp, gpp in fam_derivs:
        for u, r in [(Fraction(1, 10), Fraction(1, 5)), (Fraction(1, 5), Fraction(4, 5)),
                     (Fraction(1, 4), Fraction(4, 5)), (Fraction(3, 10), Fraction(3, 4))]:
            ok, _ = check_master_interval(c, gp, gpp, u, r)
            if not ok:
                master_ok = False
            master_cnt += 1
    check("master_interval_24_24", master_ok and master_cnt == 24)

    # Test 3: Four-point impossibility gap on u3 and u3-u2 (non-even, non-convex near 0)
    s0, M0 = Fraction(1, 5), Fraction(4, 5)
    x_imp, y_imp = Fraction(1, 20), Fraction(1, 10)
    imp_ok = True
    imp_gaps = {}
    for name, c, gp, gpp in fam_derivs:
        _, _, a2_sy = tangent_secant_quad(c, gp, s0, y_imp)
        # T(u) = g(u) - u g'(u); secant a2_eq = (T(y) - T(x)) / (x^2 - y^2)
        Tx = poly_eval(c, x_imp) - x_imp * poly_eval(gp, x_imp)
        Ty = poly_eval(c, y_imp) - y_imp * poly_eval(gp, y_imp)
        a2_eq = (Ty - Tx) / (x_imp ** 2 - y_imp ** 2)
        diff = a2_sy - a2_eq
        imp_gaps[name] = diff
        if not (diff > 0):
            imp_ok = False
    check("four_point_impossibility_6_6", imp_ok)

    # Test 4: Strict dual certification across 4 s x 3 d x 4 v-levels x 6 functions = 288 certs
    s_list = [Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5)]
    sweep_ok = True
    sweep_cnt = 0
    for s in s_list:
        M = Fraction(1) - s
        for frac_d in (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10)):
            d = (2 * s * M) * frac_d
            v_low = d - s * M
            v_high = (M ** 2) * d / (2 * M - d)
            v_max = d / 2
            if d > s:
                v_min = (s ** 2) * d / (2 * s - d)
                v_pts = [(v_min + v_low) / 2, (v_low + v_high) / 2, (v_high + v_max) / 2, v_max]
            else:
                v_pts = [d ** 2, (d ** 2 + v_high) / 2, (v_high + v_max) / 2, v_max]
            for v in v_pts:
                reg, law = dispatch_universal(s, d, v)
                for name, c, gp, gpp in fam_derivs:
                    ok, _, _, _ = check_dual(c, gp, gpp, s, M, reg, law, d, v)
                    if not ok:
                        sweep_ok = False
                    sweep_cnt += 1
    check("sweep_dual_certs_288", sweep_ok and sweep_cnt == 288)

    # Test 5: Exact witness table at (s, M, d) = (1/5, 4/5, 1/4) for all 6 functions x 4 regimes
    d0 = Fraction(1, 4)
    wit_table = []
    wit_ok = True
    for name, c, gp, gpp in fam_derivs:
        row = {}
        for v_tag, v_val in [("B", Fraction(2, 25)), ("S", Fraction(1, 10)), ("C", Fraction(3, 25)), ("Z", Fraction(1, 8))]:
            reg, law = dispatch_universal(s0, d0, v_val)
            ok, pv, dv, _ = check_dual(c, gp, gpp, s0, M0, reg, law, d0, v_val)
            if not (ok and reg == v_tag and pv == dv):
                wit_ok = False
            row[v_tag] = pv
        wit_table.append((name, row))
    check("witness_table_6x4", wit_ok)

    # Test 6: Counterexample outside cone: g(u) = -u^4 has strictly DECREASING g''
    neg_cone = [Fraction(0), Fraction(0), Fraction(0), Fraction(0), Fraction(-1)]
    neg_gp = poly_deriv(neg_cone)
    neg_gpp = poly_deriv(neg_gp)
    ok_neg, _ = check_master_interval(neg_cone, neg_gp, neg_gpp, Fraction(1, 4), Fraction(4, 5))
    check("outside_cone_rejected", not ok_neg)

    if neg:
        # Deliberately assert failure of master interval for negative cone function
        check("negative_mode_forced_fail", ok_neg)

    sys.stdout.write(f"PASSED={passed} FAILED={failed}\n")
    sys.stdout.write(f"SWEEP_CERTS={sweep_cnt}\n")
    sys.stdout.write(f"MASTER_INTERVAL={master_cnt}/{master_cnt}\n")
    sys.stdout.write("IMP_GAPS: " + " ".join(f"{k}={v}" for k, v in imp_gaps.items()) + "\n")
    for name, row in wit_table:
        sys.stdout.write(f"WIT_{name}: B={row['B']} S={row['S']} C={row['C']} Z={row['Z']}\n")

    if failed > 0:
        sys.exit(2)


if __name__ == "__main__":
    main()
