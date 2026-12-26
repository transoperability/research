#!/usr/bin/env python3
"""Exact rational verifier for the time-steady spherical free-fall
standing accretion shock model of Thompson, Coughlin & Raives,
"A Fundamental Limit on the Adiabatic Index in Standing Accretion Shocks
 and The Near-Critical Nature of Core-Collapse Supernovae", arXiv:2612.28961v1.

Scope: time-steady spherical pressureless free-fall model only; no claim of
actual supernova explosion; the source paper's "suggests/hypothesize" strength
is kept.

usage: python3 -I -B verify_shock_exact.py [--mutate 1|2|3|4] [--negative]
Standard library only (ast, fractions, hashlib, sys); exact Fraction arithmetic.
"""

import ast
from fractions import Fraction
import hashlib
import sys


ZERO = Fraction(0, 1)
ONE = Fraction(1, 1)
TWO = Fraction(2, 1)
THREE = Fraction(3, 1)
FOUR = Fraction(4, 1)
FIVE = Fraction(5, 1)
SEVEN = Fraction(7, 1)
EIGHT = Fraction(8, 1)
SIXTEEN = Fraction(16, 1)


def f_div(a, b):
    if b == ZERO:
        sys.stderr.write("FATAL: exact zero denominator in f_div\n")
        sys.exit(1)
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def f_pow(a, n):
    if n == 0:
        return ONE
    if n < 0:
        inv = f_div(ONE, a)
        return f_pow(inv, -n)
    res = ONE
    base = a
    exp = n
    while exp > 0:
        if exp & 1:
            res = res * base
        base = base * base
        exp = exp >> 1
    return res


def fail_gate(gate_name, detail):
    sys.stderr.write("FAIL " + gate_name + ": " + detail + "\n")
    sys.exit(1)


def check_eq(gate_name, label, lhs, rhs):
    if lhs != rhs:
        fail_gate(gate_name, label + " mismatch: " + str(lhs) + " != " + str(rhs))


def check_true(gate_name, label, cond):
    if not cond:
        fail_gate(gate_name, label + " failed")


def gate_c00_self_audit():
    script_path = __file__
    stream = open(script_path, "rb")
    raw_bytes = stream.read()
    stream.close()
    source_text = raw_bytes.decode("utf-8")
    tree = ast.parse(source_text, filename=script_path)

    allowed_imports = {"ast", "fractions", "hashlib", "sys"}
    forbidden_calls = {
        "fl" + "oat",
        "ro" + "und",
        "div" + "mod",
        "__im" + "port__",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
    }
    forbidden_attrs = {"bit_" + "count"}
    float_type_name = "fl" + "oat"

    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    hits.append("forbidden_import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            root = mod.split(".")[0]
            if root not in allowed_imports:
                hits.append("forbidden_from:" + mod)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("forbidden_op:" + type(node).__name__)
        elif isinstance(node, ast.Assert):
            hits.append("forbidden_stmt:Assert")
        elif isinstance(node, ast.Try):
            hits.append("forbidden_stmt:Try")
        elif type(node).__name__ == "TryStar":
            hits.append("forbidden_stmt:TryStar")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == float_type_name:
                hits.append("forbidden_float_literal")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                hits.append("forbidden_call:" + node.func.id)
            elif isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls:
                hits.append("forbidden_call_attr:" + node.func.attr)
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_attrs:
                hits.append("forbidden_attr:" + node.attr)

    check_eq("C00_SELF_AUDIT", "ast_hits", len(hits), 0)
    script_sha = hashlib.sha256(raw_bytes).hexdigest()
    return len(hits), script_sha


def xi_ante(g):
    return f_div(THREE * g, SIXTEEN)


def xi_sh(g):
    return f_div(TWO * g * (g - ONE), f_pow(g + ONE, 2))


def gate_c01_rankine_hugoniot_and_compression():
    gammas = [
        Fraction(7, 6),
        Fraction(6, 5),
        Fraction(5, 4),
        Fraction(4, 3),
        Fraction(7, 5),
        Fraction(3, 2),
        Fraction(5, 3),
        Fraction(2, 1),
        Fraction(7, 3),
        Fraction(3, 1),
        Fraction(5, 1),
        Fraction(7, 1),
    ]
    for g in gammas:
        # Exact shock compression identity: (g+1)^2 - (g-1)^2 = 4g
        lhs_comp = f_pow(g + ONE, 2) - f_pow(g - ONE, 2)
        check_eq("C01_RANKINE_HUGONIOT", "compression_" + str(g), lhs_comp, FOUR * g)

        # Eq. (39) strong-shock post-shock dimensionless state
        f0 = -f_div(g - ONE, g + ONE)
        g0 = f_div(g + ONE, g - ONE)
        h0 = f_div(TWO, g + ONE)

        # Mass flux f0 * g0 = -1
        check_eq("C01_RANKINE_HUGONIOT", "mass_flux_" + str(g), f0 * g0, -ONE)
        # Momentum flux h0 + g0 * f0^2 = 1
        check_eq("C01_RANKINE_HUGONIOT", "mom_flux_" + str(g), h0 + g0 * f_pow(f0, 2), ONE)
        # Bernoulli B = 0: (g * h0) / ((g - 1) * g0) + (1/2) * f0^2 = 1/2
        bern = f_div(g * h0, (g - ONE) * g0) + Fraction(1, 2) * f_pow(f0, 2)
        check_eq("C01_RANKINE_HUGONIOT", "bernoulli_" + str(g), bern, Fraction(1, 2))
        # Eq. (8) sound speed squared ratio: g * h0 / g0 == xi_sh(g)
        cs2 = f_div(g * h0, g0)
        check_eq("C01_RANKINE_HUGONIOT", "xi_sh_" + str(g), cs2, xi_sh(g))

    return len(gammas)


def gate_c02_antesonic_deficit(mutate_id, negative_mode):
    g_crit = Fraction(5, 3)
    if mutate_id == 1:
        g_crit = Fraction(16, 9)

    gammas = [
        Fraction(7, 6),
        Fraction(5, 4),
        Fraction(4, 3),
        Fraction(7, 5),
        Fraction(3, 2),
        Fraction(5, 3),
        Fraction(2, 1),
        Fraction(3, 1),
        Fraction(5, 1),
        Fraction(7, 1),
        Fraction(8, 1),
    ]
    for g in gammas:
        dxi = xi_ante(g) - xi_sh(g)
        factored = f_div(THREE * g * (g - SEVEN) * (g - g_crit), SIXTEEN * f_pow(g + ONE, 2))
        check_eq("C02_ANTESONIC_DEFICIT", "eq9_factor_" + str(g), dxi, factored)

    # Exact gamma = 4/3 supernova benchmarks (Eqs. 9, 10)
    g43 = Fraction(4, 3)
    dxi_43 = xi_ante(g43) - xi_sh(g43)
    ratio_43 = f_div(xi_sh(g43), xi_ante(g43))
    p_grav_deficit_43 = f_div(TWO * dxi_43, g43)
    check_eq("C02_ANTESONIC_DEFICIT", "xi_ante_4_3", xi_ante(g43), Fraction(1, 4))
    check_eq("C02_ANTESONIC_DEFICIT", "xi_sh_4_3", xi_sh(g43), Fraction(8, 49))
    check_eq("C02_ANTESONIC_DEFICIT", "dxi_4_3", dxi_43, Fraction(17, 196))
    check_eq("C02_ANTESONIC_DEFICIT", "ratio_4_3", ratio_43, Fraction(32, 49))
    check_eq("C02_ANTESONIC_DEFICIT", "p_grav_deficit_4_3", p_grav_deficit_43, Fraction(51, 392))

    # Exact rational square bracket: 0.808 < sqrt(32/49) < 0.809
    check_true("C02_ANTESONIC_DEFICIT", "sqrt_ratio_lo", f_pow(Fraction(808, 1000), 2) < ratio_43)
    check_true("C02_ANTESONIC_DEFICIT", "sqrt_ratio_hi", ratio_43 < f_pow(Fraction(809, 1000), 2))

    # Exact gamma = 5/3 crossing
    g53 = Fraction(5, 3)
    check_eq("C02_ANTESONIC_DEFICIT", "crossing_5_3", xi_ante(g53), Fraction(5, 16))
    check_eq("C02_ANTESONIC_DEFICIT", "dxi_5_3", xi_ante(g53) - xi_sh(g53), ZERO)

    # Sign structure: positive for 1 < g < 5/3, negative for 5/3 < g < 7, zero at 7
    check_true("C02_ANTESONIC_DEFICIT", "stable_4_3", dxi_43 > ZERO)
    check_true("C02_ANTESONIC_DEFICIT", "stable_3_2", (xi_ante(Fraction(3, 2)) - xi_sh(Fraction(3, 2))) > ZERO)
    dxi_2 = xi_ante(TWO) - xi_sh(TWO)
    check_eq("C02_ANTESONIC_DEFICIT", "dxi_2", dxi_2, Fraction(-5, 72))

    if negative_mode:
        # Semantic negative control: falsely assert supercritical gamma=2 is stable (dxi >= 0)
        check_true("C02_ANTESONIC_DEFICIT", "negative_supercritical_gamma2_stable", dxi_2 >= ZERO)

    check_true("C02_ANTESONIC_DEFICIT", "unstable_2", dxi_2 < ZERO)
    check_eq("C02_ANTESONIC_DEFICIT", "dxi_7", xi_ante(SEVEN) - xi_sh(SEVEN), ZERO)
    check_true("C02_ANTESONIC_DEFICIT", "above_7", (xi_ante(EIGHT) - xi_sh(EIGHT)) > ZERO)

    return dxi_43, ratio_43, p_grav_deficit_43


def gate_c03_dissociation_and_peak(mutate_id):
    pairs = [
        (Fraction(4, 3), Fraction(1, 1)),
        (Fraction(4, 3), Fraction(7, 6)),
        (Fraction(4, 3), Fraction(4, 3)),
        (Fraction(3, 2), Fraction(5, 4)),
        (Fraction(5, 3), Fraction(1, 1)),
        (Fraction(5, 3), Fraction(4, 3)),
        (Fraction(2, 1), Fraction(5, 4)),
        (Fraction(2, 1), Fraction(3, 2)),
        (Fraction(4, 1), Fraction(3, 2)),
        (Fraction(5, 1), Fraction(2, 1)),
        (Fraction(7, 1), Fraction(5, 2)),
    ]
    shift_const = -ONE
    if mutate_id == 2:
        shift_const = ONE

    for g, s_val in pairs:
        delta = f_div(f_pow(s_val, 2) - ONE, f_pow(g, 2) - ONE)
        x_sh = f_div(g * (g - s_val) * (ONE + s_val), f_pow(g + ONE, 2))
        x_an = xi_ante(g)

        # Eq. (13) equivalence
        eq13 = f_div(SIXTEEN * (g - ONE), THREE * (g + ONE)) * f_div(ONE + s_val, g + s_val) * (ONE - delta)
        check_eq("C03_DISSOCIATION", "eq13_" + str(g) + "_" + str(s_val), f_div(x_sh, x_an), eq13)

        # Cleared dissociation-antesonic factorization:
        # 16(g+1)^2 (xi_ante - xi_sh) = g(4S - (3g-1))(4S - (g-3))
        cleared_lhs = SIXTEEN * f_pow(g + ONE, 2) * (x_an - x_sh)
        cleared_rhs = g * (FOUR * s_val - (THREE * g + shift_const)) * (FOUR * s_val - (g - THREE))
        check_eq("C03_DISSOCIATION", "cleared_factor_" + str(g) + "_" + str(s_val), cleared_lhs, cleared_rhs)

    # Radical thresholds d_+ and d_-
    for g in [Fraction(4, 3), Fraction(5, 3), TWO, Fraction(4, 1), SEVEN]:
        s_plus = f_div(THREE * g - ONE, FOUR)
        s_minus = f_div(g - THREE, FOUR)
        d_plus = f_div(f_pow(s_plus, 2) - ONE, f_pow(g, 2) - ONE)
        d_minus = f_div(f_pow(s_minus, 2) - ONE, f_pow(g, 2) - ONE)
        check_eq("C03_DISSOCIATION", "d_plus_" + str(g), d_plus, f_div(THREE * (THREE * g - FIVE), SIXTEEN * (g - ONE)))
        check_eq("C03_DISSOCIATION", "d_minus_" + str(g), d_minus, f_div(g - SEVEN, SIXTEEN * (g - ONE)))

    # Peak law for g > 3: S_peak = (g - 1)/2, xi_peak = g/4 = (4/3) xi_ante
    for g in [Fraction(7, 2), FOUR, FIVE, SEVEN]:
        s_peak = f_div(g - ONE, TWO)
        d_peak = f_div(f_pow(s_peak, 2) - ONE, f_pow(g, 2) - ONE)
        check_eq("C03_DISSOCIATION", "d_peak_" + str(g), d_peak, f_div(g - THREE, FOUR * (g - ONE)))
        check_true("C03_DISSOCIATION", "d_peak_pos_" + str(g), d_peak > ZERO)
        x_peak = f_div(g * (g - s_peak) * (ONE + s_peak), f_pow(g + ONE, 2))
        check_eq("C03_DISSOCIATION", "xi_peak_g4_" + str(g), x_peak, f_div(g, FOUR))
        check_eq("C03_DISSOCIATION", "xi_peak_43_ante_" + str(g), x_peak, Fraction(4, 3) * xi_ante(g))

    # Eq. (14) supernova dissociation benchmark: g = 4/3, delta = 46/100
    g43 = Fraction(4, 3)
    d_sn = Fraction(46, 100)
    s_sq = ONE + (f_pow(g43, 2) - ONE) * d_sn
    check_eq("C03_DISSOCIATION", "s_sq_sn", s_sq, Fraction(611, 450))
    # Bracket 1.165 < S < 1.166
    s_lo = Fraction(1165, 1000)
    s_hi = Fraction(1166, 1000)
    check_true("C03_DISSOCIATION", "s_lo_sn", f_pow(s_lo, 2) < s_sq)
    check_true("C03_DISSOCIATION", "s_hi_sn", s_sq < f_pow(s_hi, 2))
    # Since xi_sh(4/3, S) is strictly decreasing for S >= 1, ratio lies between evaluations at s_hi and s_lo
    r_lo = f_div(f_div(g43 * (g43 - s_hi) * (ONE + s_hi), f_pow(g43 + ONE, 2)), xi_ante(g43))
    r_hi = f_div(f_div(g43 * (g43 - s_lo) * (ONE + s_lo), f_pow(g43 + ONE, 2)), xi_ante(g43))
    check_true("C03_DISSOCIATION", "sn_ratio_near_036_lo", Fraction(35, 100) < r_lo)
    check_true("C03_DISSOCIATION", "sn_ratio_near_036_hi", r_hi < Fraction(365, 1000))

    return s_sq


def gate_c04_gamma_5_3_jordan(mutate_id):
    g53 = Fraction(5, 3)
    # Test Eq. (41) at rational squares rho = q^2 (so rho^{1/2} = q is exact rational)
    qs = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), ONE]
    for q in qs:
        rho = f_pow(q, 2)
        f0 = -f_div(ONE, FOUR * q)
        g0 = f_div(FOUR, f_pow(q, 3))
        h0 = f_div(THREE, FOUR * f_pow(q, 5))

        # Exact derivatives w.r.t. rho: d/drho (rho^k) = k * rho^{k-1}
        df0 = f_div(ONE, EIGHT * f_pow(q, 3))
        dg0 = -f_div(Fraction(6, 1), f_pow(q, 5))
        dh0 = -f_div(Fraction(15, 1), EIGHT * f_pow(q, 7))

        # Eq. (36) mass flux: rho^2 * f0 * g0 == -1
        check_eq("C04_G53_FIRST_ORDER", "mass_" + str(q), f_pow(rho, 2) * f0 * g0, -ONE)
        # Eq. (37) momentum: f0 * df0 + dh0 / g0 == -1 / (2 * rho^2)
        mom = f0 * df0 + f_div(dh0, g0)
        check_eq("C04_G53_FIRST_ORDER", "mom_" + str(q), mom, -f_div(ONE, TWO * f_pow(rho, 2)))
        # Eq. (38) entropy: h0^3 / g0^5 == 27 / 65536 (constant)
        ent = f_div(f_pow(h0, 3), f_pow(g0, 5))
        check_eq("C04_G53_FIRST_ORDER", "ent_" + str(q), ent, Fraction(27, 65536))
        # Inner BC RHS (Eq. 52): (1/2) f0 + rho * df0 == 0
        check_eq("C04_G53_FIRST_ORDER", "bc_rhs_" + str(q), Fraction(1, 2) * f0 + rho * df0, ZERO)
        # Linearized continuity forcing (Eq. 42): (3/2) g0 + rho * dg0 == 0
        check_eq("C04_G53_FIRST_ORDER", "cont_force_" + str(q), Fraction(3, 2) * g0 + rho * dg0, ZERO)

    # Entropy forcing factor (5 - 3*gamma) == 0 at gamma = 5/3
    check_eq("C04_G53_FIRST_ORDER", "ent_force_5_3", FIVE - THREE * g53, ZERO)

    # gamma = 5/3 first-order response values at the shock (per unit dR_1/dtau)
    f1_1 = f_div(TWO, g53 + ONE)
    h1_1 = f_div(FOUR, g53 + ONE)
    g0_1 = f_div(g53 + ONE, g53 - ONE)
    h0_1 = f_div(TWO, g53 + ONE)

    first_order_mass_flux = g0_1 * f1_1
    first_order_entropy = f_div(h1_1, h0_1)

    target_mass_flux = THREE
    if mutate_id == 3:
        target_mass_flux = FOUR

    check_eq("C04_G53_FIRST_ORDER", "first_order_mass_flux", first_order_mass_flux, target_mass_flux)
    check_eq("C04_G53_FIRST_ORDER", "first_order_entropy", first_order_entropy, TWO)

    return first_order_mass_flux, first_order_entropy


def gate_c05_sonic_radii_and_riemann():
    # Sonic condition from Eq. (40): rho_s^{(3g-5)/2} = (2g/(g+1)) * ((g-1)/(g+1))^{(g-1)/2}
    # At g = 2: rho_s^{1/2} = (4/3)*(1/3)^{1/2} => rho_s = 16/27
    g2 = TWO
    rho_s_g2 = f_pow(f_div(TWO * g2, g2 + ONE), 2) * f_div(g2 - ONE, g2 + ONE)
    check_eq("C05_SONIC_RIEMANN", "sonic_g2", rho_s_g2, Fraction(16, 27))

    # At g = 3: rho_s^2 = (6/4)*(2/4) = 3/4
    g3 = THREE
    rho_s2_g3 = f_div(TWO * g3, g3 + ONE) * f_div(g3 - ONE, g3 + ONE)
    check_eq("C05_SONIC_RIEMANN", "sonic_g3_sq", rho_s2_g3, Fraction(3, 4))

    # At g = 5: rho_s^5 = (10/6)*(4/6)^2 = 20/27
    g5 = FIVE
    rho_s5_g5 = f_div(TWO * g5, g5 + ONE) * f_pow(f_div(g5 - ONE, g5 + ONE), 2)
    check_eq("C05_SONIC_RIEMANN", "sonic_g5_pow5", rho_s5_g5, Fraction(20, 27))

    # Riemann thresholds D_min(g) = (g + 1) / (g - 1) for g = 5/3, 4/3, 3/2 -> 4, 7, 5
    d_53 = f_div(Fraction(5, 3) + ONE, Fraction(5, 3) - ONE)
    d_43 = f_div(Fraction(4, 3) + ONE, Fraction(4, 3) - ONE)
    d_32 = f_div(Fraction(3, 2) + ONE, Fraction(3, 2) - ONE)
    check_eq("C05_SONIC_RIEMANN", "riemann_5_3", d_53, FOUR)
    check_eq("C05_SONIC_RIEMANN", "riemann_4_3", d_43, SEVEN)
    check_eq("C05_SONIC_RIEMANN", "riemann_3_2", d_32, FIVE)

    # Eq. (55) simulation benchmark: g = 3/2, r_in = 1/2, D = 10 -> R_sh = 2097152 / 1185921
    d_sim = Fraction(10, 1)
    r_in = Fraction(1, 2)
    r_sh_sim = r_in * f_pow(Fraction(24, 25), 4) * f_div(f_pow(f_div(d_sim, FIVE), 2), f_pow(ONE - f_pow(d_sim, -2), 4))
    check_eq("C05_SONIC_RIEMANN", "eq55_r_sh_sim", r_sh_sim, Fraction(2097152, 1185921))
    check_true("C05_SONIC_RIEMANN", "eq55_bracket_lo", Fraction(17683, 10000) < r_sh_sim)
    check_true("C05_SONIC_RIEMANN", "eq55_bracket_hi", r_sh_sim < Fraction(17684, 10000))

    return rho_s_g2, rho_s2_g3, rho_s5_g5, (d_53, d_43, d_32), r_sh_sim


def gate_c06_asymptotic_ratio_and_taylor(mutate_id):
    # Eq. (21): antesonic shock compression rho_1/rho_2 = 4 (independent of gamma)
    for g in [Fraction(4, 3), Fraction(3, 2), Fraction(5, 3), TWO]:
        x_a = xi_ante(g)
        # g*(g - 4*x_a) = g*(g/4) = (g/2)^2 => sqrt = g/2
        comp_ante = f_div(g + f_div(g, TWO), TWO * x_a)
        check_eq("C06_ASYMPTOTIC_TAYLOR", "eq21_comp_" + str(g), comp_ante, FOUR)

    # Eq. (23): B_ante / (GM / R_ante) = 3(5 - 3g) / (16(g - 1))
    b_43 = f_div(THREE * (FIVE - THREE * Fraction(4, 3)), SIXTEEN * (Fraction(4, 3) - ONE))
    b_53 = f_div(THREE * (FIVE - THREE * Fraction(5, 3)), SIXTEEN * (Fraction(5, 3) - ONE))
    check_eq("C06_ASYMPTOTIC_TAYLOR", "eq23_b_4_3", b_43, Fraction(9, 16))
    check_eq("C06_ASYMPTOTIC_TAYLOR", "eq23_b_5_3", b_53, ZERO)

    # Asymptotic radius ratio L(g) = [ (3/2) * ((g+1)/4)^{g+1} * (g-1)^{-g} ]^{2/(5-3g)}
    # At g = 4/3: L(4/3)^3 = 7^14 / 2^34
    l43_cubed = f_pow(
        f_pow(Fraction(3, 2), 3) * f_pow(Fraction(7, 12), 7) * f_pow(Fraction(1, 3), -4),
        2,
    )
    expected_l43_cubed = f_div(f_pow(SEVEN, 14), f_pow(TWO, 34))
    check_eq("C06_ASYMPTOTIC_TAYLOR", "L_4_3_cubed", l43_cubed, expected_l43_cubed)
    check_true("C06_ASYMPTOTIC_TAYLOR", "L_4_3_lo", f_pow(Fraction(3405, 1000), 3) < l43_cubed)
    check_true("C06_ASYMPTOTIC_TAYLOR", "L_4_3_hi", l43_cubed < f_pow(Fraction(3406, 1000), 3))

    # At g = 3/2: L(3/2) = 791015625 / 268435456
    l32 = f_pow(Fraction(3, 2), 4) * f_pow(Fraction(5, 8), 10) * f_pow(Fraction(1, 2), -6)
    check_eq("C06_ASYMPTOTIC_TAYLOR", "L_3_2", l32, Fraction(791015625, 268435456))

    # Exact Taylor series of ln L(5/3 - eps) = (2 / (3 eps)) * ln Q(5/3 - eps)
    # Q(5/3) = (3/2) * (2/3)^{8/3} * (2/3)^{-5/3} = (3/2) * (2/3) = 1
    q_53 = Fraction(3, 2) * Fraction(2, 3)
    check_eq("C06_ASYMPTOTIC_TAYLOR", "Q_5_3", q_53, ONE)

    # (ln Q)'(5/3) = ln(1) - 1/(g - 1) = -3/2
    g53 = Fraction(5, 3)
    d1_lnq = -f_div(ONE, g53 - ONE)
    check_eq("C06_ASYMPTOTIC_TAYLOR", "d1_lnQ_5_3", d1_lnq, Fraction(-3, 2))

    # (ln Q)''(5/3) = 1/(g + 1) + (2 - g)/(g - 1)^2 = 3/8 + 3/4 = 9/8
    d2_lnq = f_div(ONE, g53 + ONE) + f_div(TWO - g53, f_pow(g53 - ONE, 2))
    check_eq("C06_ASYMPTOTIC_TAYLOR", "d2_lnQ_5_3", d2_lnq, Fraction(9, 8))

    # ln L(5/3 - eps) = (2/3)*(-d1_lnq) + (2/3)*(1/2 * d2_lnq) * eps + O(eps^2)
    c0_taylor = Fraction(2, 3) * (-d1_lnq)
    c1_taylor = Fraction(2, 3) * Fraction(1, 2) * d2_lnq

    expected_c1 = Fraction(3, 8)
    if mutate_id == 4:
        expected_c1 = Fraction(1, 2)

    check_eq("C06_ASYMPTOTIC_TAYLOR", "taylor_c0", c0_taylor, ONE)
    check_eq("C06_ASYMPTOTIC_TAYLOR", "taylor_c1", c1_taylor, expected_c1)

    return l43_cubed, l32, c0_taylor, c1_taylor


def parse_args(argv):
    mutate_id = None
    negative_mode = False
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--mutate":
            if i + 1 >= len(argv):
                sys.stderr.write("ERROR: --mutate requires an integer ID in {1, 2, 3, 4}\n")
                sys.exit(1)
            raw_id = argv[i + 1]
            if raw_id not in ("1", "2", "3", "4"):
                sys.stderr.write("ERROR: undeclared --mutate ID rejected: " + raw_id + "\n")
                sys.exit(1)
            mutate_id = int(raw_id)
            i = i + 2
        elif arg == "--negative":
            negative_mode = True
            i = i + 1
        else:
            sys.stderr.write("ERROR: unrecognized argument: " + arg + "\n")
            sys.exit(1)
    return mutate_id, negative_mode


def main():
    mutate_id, negative_mode = parse_args(sys.argv)

    ast_hits, script_sha = gate_c00_self_audit()
    n_c01 = gate_c01_rankine_hugoniot_and_compression()
    dxi_43, ratio_43, p_grav_43 = gate_c02_antesonic_deficit(mutate_id, negative_mode)
    s_sq_sn = gate_c03_dissociation_and_peak(mutate_id)
    j_mass, j_ent = gate_c04_gamma_5_3_jordan(mutate_id)
    rs2, rs3, rs5, riemann_tuple, r_sh_sim = gate_c05_sonic_radii_and_riemann()
    l43_3, l32, tc0, tc1 = gate_c06_asymptotic_ratio_and_taylor(mutate_id)

    lines = [
        "VERIFIER: standing accretion shock exact checks (arXiv:2612.28961v1)",
        "SCOPE_GUARD: Time-steady spherical free-fall model only; no claim of actual supernova explosion confirmation; retain source \"suggests/hypothesize\" strength.",
        "C00_SELF_AUDIT: PASS (AST_HITS=" + str(ast_hits) + ", SCRIPT_SHA256=" + script_sha + ")",
        "C01_RANKINE_HUGONIOT: PASS (grid_points=" + str(n_c01) + ", compression_4g=EXACT, B=0=EXACT)",
        "C02_ANTESONIC_DEFICIT: PASS (dxi_4_3=" + str(dxi_43) + ", ratio_4_3=" + str(ratio_43) + ", p_grav_deficit_4_3=" + str(p_grav_43) + ", crossing=5/3)",
        "C03_DISSOCIATION_FACTOR: PASS (cleared_factor=EXACT, peak_law=g/4=(4/3)xi_ante, sn_S_sq=" + str(s_sq_sn) + ")",
        "C04_G53_FIRST_ORDER: PASS (first_order_mass_flux=" + str(j_mass) + ", first_order_entropy=" + str(j_ent) + ", bc_rhs=0)",
        "C05_SONIC_RIEMANN: PASS (sonic_radii=" + str(rs2) + "," + str(rs3) + "," + str(rs5) + ", riemann_Dmin=" + str(riemann_tuple[0]) + "," + str(riemann_tuple[1]) + "," + str(riemann_tuple[2]) + ", R_sh_sim=" + str(r_sh_sim) + ")",
        "C06_ASYMPTOTIC_TAYLOR: PASS (L_4_3_cubed=" + str(l43_3) + ", L_3_2=" + str(l32) + ", taylor_lnL=" + str(tc0) + "+" + str(tc1) + "*eps)",
        "C07_ALL_GATES: PASS (8/8 gates, exact fractions)",
    ]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
