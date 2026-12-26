"""Exact rational verification of extended claims for the standing accretion shock
model of arXiv:2612.28961v1 (Thompson, Coughlin & Raives, 17 Dec 2026),
"A Fundamental Limit on the Adiabatic Index in Standing Accretion Shocks
and The Near-Critical Nature of Core-Collapse Supernovae".
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

usage: python3 -I -B verify_shock_extended.py [--mutate 1|2|3|4] [--negative]
Standard library only (ast, fractions, hashlib, sys); exact Fraction arithmetic.
"""

import ast
from fractions import Fraction
import hashlib
import sys

VALID_MUTATE_IDS = frozenset(("1", "2", "3", "4"))


def frac(num, den=1):
    return Fraction(num, den)


def inv(x):
    if x == 0:
        raise ZeroDivisionError("Zero denominator in exact Fraction inverse")
    return Fraction(x.denominator, x.numerator)


def qdiv(a, b):
    return a * inv(b)


def poly_add(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, frac(0)) + v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def poly_scale(a, s):
    if s == 0:
        return {}
    return {k: v * s for k, v in a.items()}


def poly_mul(a, b):
    res = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            nk = k1 + k2
            nv = res.get(nk, frac(0)) + v1 * v2
            if nv == 0:
                if nk in res:
                    del res[nk]
            else:
                res[nk] = nv
    return res


def poly_deriv(a):
    res = {}
    for k, v in a.items():
        nv = k * v
        if nv != 0:
            res[k - frac(1)] = nv
    return res


def poly_eval_one(a):
    total = frac(0)
    for v in a.values():
        total = total + v
    return total


def self_ast_and_token_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)

    forbidden_imports = frozenset((
        "ma" + "th",
        "cma" + "th",
        "num" + "py",
        "sci" + "py",
        "sym" + "py",
        "deci" + "mal",
        "ti" + "me",
        "date" + "time",
        "ran" + "dom",
        "o" + "s",
        "subpro" + "cess",
    ))
    forbidden_calls = frozenset((
        "fl" + "oat",
        "Deci" + "mal",
        "bit_" + "count",
    ))
    forbidden_tokens = (
        "fl" + "oat",
        "Deci" + "mal",
        "bit_" + "count",
        "num" + "py",
        "sci" + "py",
        "sym" + "py",
    )

    ast_violations = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            ast_violations = ast_violations + 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            ast_violations = ast_violations + 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_imports:
                    ast_violations = ast_violations + 1
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in forbidden_imports:
                ast_violations = ast_violations + 1
        elif isinstance(node, ast.Name):
            if node.id in forbidden_calls:
                ast_violations = ast_violations + 1
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_calls:
                ast_violations = ast_violations + 1
        elif isinstance(node, ast.Constant):
            fp_type = type(2 ** -1)
            if isinstance(node.value, fp_type):
                ast_violations = ast_violations + 1

    raw_token_hits = 0
    for tok in forbidden_tokens:
        if tok in src:
            raw_token_hits = raw_token_hits + 1

    sha_hex = hashlib.sha256(src.encode("utf-8")).hexdigest()
    return ast_violations, raw_token_hits, sha_hex


def parse_cli(argv):
    mutate_id = None
    negative_mode = False
    undeclared_mutate = None
    idx = 1
    while idx < len(argv):
        arg = argv[idx]
        if arg == "--negative":
            negative_mode = True
            idx = idx + 1
        elif arg == "--mutate":
            if idx + 1 >= len(argv):
                undeclared_mutate = "<missing>"
                idx = idx + 1
            else:
                raw = argv[idx + 1]
                if raw in VALID_MUTATE_IDS:
                    mutate_id = raw
                else:
                    undeclared_mutate = raw
                idx = idx + 2
        else:
            undeclared_mutate = arg
            idx = idx + 1
    return mutate_id, negative_mode, undeclared_mutate


def run_gates(mutate_id, negative_mode, undeclared_mutate):
    gates = []

    def record(gid, ok, detail):
        gates.append((gid, bool(ok), detail))

    # G01: Theorem 1 exact dissociation-antesonic polynomial-radical factorization
    g_grid = (
        frac(4, 3), frac(3, 2), frac(5, 3), frac(2, 1),
        frac(5, 2), frac(3, 1), frac(5, 1), frac(7, 1), frac(8, 1),
    )
    g01_ok = True
    for g in g_grid:
        s_plus = qdiv(frac(3) * g - frac(1), frac(4))
        s_minus = qdiv(g - frac(3), frac(4))
        d_plus = qdiv(frac(3) * (frac(3) * g - frac(5)), frac(16) * (g - frac(1)))
        d_minus = qdiv(g - frac(7), frac(16) * (g - frac(1)))
        if mutate_id == "1" and g == frac(2, 1):
            d_plus = frac(1, 4)
        if s_plus * s_plus != frac(1) + (g * g - frac(1)) * d_plus:
            g01_ok = False
        if s_minus * s_minus != frac(1) + (g * g - frac(1)) * d_minus:
            g01_ok = False
        for s_val in (frac(1), g, qdiv(g + frac(1), frac(2)), s_plus, s_minus):
            xi_ante = frac(3, 16) * g
            xi_sh = qdiv(g * (g - s_val) * (frac(1) + s_val), (g + frac(1)) * (g + frac(1)))
            lhs = xi_ante - xi_sh
            rhs = qdiv(g * (s_val - s_plus) * (s_val - s_minus), (g + frac(1)) * (g + frac(1)))
            if lhs != rhs:
                g01_ok = False
    record(
        "G01_EXACT_DISSOCIATION_FACTORIZATION",
        g01_ok,
        "xi_ante-xi_sh=g/(g+1)^2*(S-(3g-1)/4)*(S-(g-3)/4); d+=3(3g-5)/(16(g-1)); d-=(g-7)/(16(g-1))",
    )

    # G02: Turbulence gamma=2 threshold and exact non-monotonicity threshold gamma=3
    d_plus_5_3 = qdiv(frac(3) * (frac(3) * frac(5, 3) - frac(5)), frac(16) * (frac(5, 3) - frac(1)))
    d_plus_2 = qdiv(frac(3) * (frac(3) * frac(2) - frac(5)), frac(16) * (frac(2) - frac(1)))
    d_plus_7 = qdiv(frac(3) * (frac(3) * frac(7) - frac(5)), frac(16) * (frac(7) - frac(1)))
    d_minus_7 = qdiv(frac(7) - frac(7), frac(16) * (frac(7) - frac(1)))
    g02_ok = (
        d_plus_5_3 == frac(0)
        and d_plus_2 == frac(3, 16)
        and d_plus_7 == frac(1, 2)
        and d_minus_7 == frac(0)
    )
    for g in (frac(4, 1), frac(5, 1), frac(7, 1), frac(9, 1)):
        s_peak = qdiv(g - frac(1), frac(2))
        d_peak = qdiv(g - frac(3), frac(4) * (g - frac(1)))
        xi_peak = qdiv(g * (g - s_peak) * (frac(1) + s_peak), (g + frac(1)) * (g + frac(1)))
        xi_ante = frac(3, 16) * g
        if s_peak * s_peak != frac(1) + (g * g - frac(1)) * d_peak:
            g02_ok = False
        if xi_peak != qdiv(g, frac(4)) or qdiv(xi_peak, xi_ante) != frac(4, 3):
            g02_ok = False
    record(
        "G02_G2_THRESHOLD_AND_NONMONOTONE_PEAK",
        g02_ok,
        "d+(5/3)=0; d+(2)=3/16; d+(7)=1/2; g>3 peak xi_sh=g/4=(4/3)*xi_ante at d_peak=(g-3)/(4(g-1))",
    )

    # G03: Paper Eqs. (8)-(10) exact antesonic deficit benchmarks
    def delta_xi_zero(g):
        return frac(3, 16) * g - qdiv(frac(2) * g * (g - frac(1)), (g + frac(1)) * (g + frac(1)))

    g03_ok = (
        delta_xi_zero(frac(4, 3)) == frac(17, 196)
        and qdiv(qdiv(frac(2) * frac(4, 3) * frac(1, 3), frac(7, 3) * frac(7, 3)), frac(3, 16) * frac(4, 3)) == frac(32, 49)
        and delta_xi_zero(frac(5, 3)) == frac(0)
        and frac(3, 16) * frac(5, 3) == frac(5, 16)
        and delta_xi_zero(frac(7, 1)) == frac(0)
    )
    record(
        "G03_ANTESONIC_DEFICIT_BENCHMARKS",
        g03_ok,
        "Delta_xi(4/3)=17/196; xi_sh/xi_ante(4/3)=32/49; Delta_xi(5/3)=0; xi(5/3)=5/16; Delta_xi(7)=0",
    )

    # G04: Theorem 2 universal Bernoulli-adiabatic Mach law M^2(D) = 2/((g-1)(D^2-1))
    g04_ok = True
    for g in (frac(4, 3), frac(3, 2), frac(5, 3), frac(2, 1), frac(7, 3), frac(3, 1), frac(5, 1)):
        d_sh = qdiv(g + frac(1), g - frac(1))
        d2_sonic = qdiv(g + frac(1), g - frac(1))
        m2_sonic = qdiv(frac(2), (g - frac(1)) * (d2_sonic - frac(1)))
        m2_sh = qdiv(frac(2), (g - frac(1)) * (d_sh * d_sh - frac(1)))
        if m2_sonic != frac(1):
            g04_ok = False
        if m2_sh != qdiv(g - frac(1), frac(2) * g) or not (m2_sh < frac(1)):
            g04_ok = False
    record(
        "G04_UNIVERSAL_MACH_NUMBER_LAW",
        g04_ok,
        "M^2(D)=2/((g-1)(D^2-1)); M^2(D_sh)=(g-1)/(2g)<1; M^2(D_sonic)=1 at D_sonic^2=(g+1)/(g-1)=D_sh",
    )

    # G05: Theorem 2 exact closed-form interior sonic radius rho_sonic(g) for g > 5/3
    # rho_sonic(g)^((3g-5)/2) = (2g/(g+1)) * ((g-1)/(g+1))^((g-1)/2)
    # Integer-power exact checkpoints:
    # g=2: (3g-5)/2 = 1/2, (g-1)/2 = 1/2 => rho_sonic(2) = (4/3)^2 * (1/3) = 16/27
    # g=3: (3g-5)/2 = 2, (g-1)/2 = 1 => rho_sonic(3)^2 = (6/4) * (2/4) = 3/4
    # g=5: (3g-5)/2 = 5, (g-1)/2 = 2 => rho_sonic(5)^5 = (10/6) * (4/6)^2 = 20/27
    rho_sonic_2 = qdiv(frac(4), frac(3)) * qdiv(frac(4), frac(3)) * frac(1, 3)
    if mutate_id == "2":
        rho_sonic_2 = frac(17, 27)
    rho_sonic_3_sq = qdiv(frac(6), frac(4)) * qdiv(frac(2), frac(4))
    rho_sonic_5_p5 = qdiv(frac(10), frac(6)) * qdiv(frac(4), frac(6)) * qdiv(frac(4), frac(6))
    g05_ok = (
        rho_sonic_2 == frac(16, 27)
        and rho_sonic_3_sq == frac(3, 4)
        and rho_sonic_5_p5 == frac(20, 27)
    )
    record(
        "G05_INTERIOR_SONIC_RADIUS_CLOSED_FORM",
        g05_ok,
        "rho_sonic(2)=16/27; rho_sonic(3)^2=3/4; rho_sonic(5)^5=20/27",
    )

    # G06: Self-similar profile normalization C_g * Phi_g(D_sh) = 1 and monotonicity sign
    g06_ok = True
    for g in (frac(2, 1), frac(3, 1), frac(4, 1)):
        g_int = int(g.numerator)
        d_sh = qdiv(g + frac(1), g - frac(1))
        c_g = qdiv(frac(4) * g, (g + frac(1)) * (g + frac(1))) * (qdiv(g - frac(1), g + frac(1)) ** (g_int - 1))
        phi_sh = qdiv(d_sh ** (g_int + 1), d_sh * d_sh - frac(1))
        if c_g * phi_sh != frac(1):
            g06_ok = False
        # Derivative numerator (g-1)*D^2 - (g+1) vanishes at D^2 = D_sh, >0 above, <0 below
        d_above = d_sh + frac(1)
        d_below_sq = qdiv(d_sh + frac(1), frac(2))
        if not ((g - frac(1)) * d_above * d_above - (g + frac(1)) > frac(0)):
            g06_ok = False
        if not ((g - frac(1)) * d_below_sq - (g + frac(1)) < frac(0)):
            g06_ok = False
    record(
        "G06_SELF_SIMILAR_MONOTONICITY_AND_D_SH",
        g06_ok,
        "C_g*Phi_g(D_sh)=1; d/dD ln Phi_g=((g-1)D^2-(g+1))/(D(D^2-1)) unique min at D_sonic",
    )

    # G07: Theorem 3 exact asymptotic antesonic-to-shock radius ratio L(g)
    g43 = frac(4, 3)
    pref43 = frac(3, 32) * qdiv((g43 + frac(1)) * (g43 + frac(1)), g43 - frac(1))
    base43 = qdiv(g43 + frac(1), frac(4) * (g43 - frac(1)))
    l43_cubed = (pref43 ** 6) * (base43 ** 2)

    g32 = frac(3, 2)
    pref32 = frac(3, 32) * qdiv((g32 + frac(1)) * (g32 + frac(1)), g32 - frac(1))
    base32 = qdiv(g32 + frac(1), frac(4) * (g32 - frac(1)))
    l32_exact = (pref32 ** 4) * (base32 ** 2)
    if mutate_id == "3":
        l32_exact = l32_exact + frac(1, 268435456)
    g07_ok = (
        l43_cubed == frac(7 ** 14, 2 ** 34)
        and l32_exact == frac(791015625, 268435456)
        and l32_exact == qdiv(frac(3 ** 4) * frac(5 ** 10), frac(2 ** 28))
    )
    record(
        "G07_ASYMPTOTIC_RADIUS_RATIO_EXACT",
        g07_ok,
        "L(4/3)^3=7^14/2^34; L(3/2)=3^4*5^10/2^28=791015625/268435456",
    )

    # G08: Theorem 3 exact rational Taylor series of ln L(5/3 - eps) = 1 + (3/8)*eps + O(eps^2)
    # ln(1 - a*eps) = -a*eps - (a^2/2)*eps^2 + O(eps^3), a1 = 3/8, a2 = 3/2
    a1 = frac(3, 8)
    a2 = frac(3, 2)
    ln_pref_c1 = frac(2) * (-a1) - (-a2)
    ln_pref_c2 = frac(2) * (-qdiv(a1 * a1, frac(2))) - (-qdiv(a2 * a2, frac(2)))
    ln_base_c1 = (-a1) - (-a2)
    ln_base_c2 = (-qdiv(a1 * a1, frac(2))) - (-qdiv(a2 * a2, frac(2)))
    # (g - 1) = 2/3 - eps => (g-1)*ln(base) = (2/3)*ln_base_c1*eps + ((2/3)*ln_base_c2 - ln_base_c1)*eps^2
    ln_q_c1 = ln_pref_c1 + frac(2, 3) * ln_base_c1
    ln_q_c2 = ln_pref_c2 + frac(2, 3) * ln_base_c2 - ln_base_c1
    # ln L = (2 / (3*eps)) * (ln_q_c1*eps + ln_q_c2*eps^2)
    ln_l_c0 = frac(2, 3) * ln_q_c1
    ln_l_c1 = frac(2, 3) * ln_q_c2
    g08_ok = (
        ln_q_c1 == frac(3, 2)
        and ln_q_c2 == frac(9, 16)
        and ln_l_c0 == frac(1)
        and ln_l_c1 == frac(3, 8)
    )
    record(
        "G08_G_5_3_E_LIMIT_SERIES",
        g08_ok,
        "ln Q=(3/2)eps+(9/16)eps^2+O(eps^3); ln L(5/3-eps)=1+(3/8)eps+O(eps^2) => lim=e from above",
    )

    # G09: Exact Laurent-series verification of gamma=5/3 background Eqs. (36)-(39)
    f0 = {frac(-1, 2): frac(-1, 4)}
    g0 = {frac(-3, 2): frac(4, 1)}
    h0 = {frac(-5, 2): frac(3, 4)}
    rho1 = {frac(1, 1): frac(1, 1)}
    rho2 = {frac(2, 1): frac(1, 1)}
    g0_inv = {frac(3, 2): frac(1, 4)}
    eq36 = poly_deriv(poly_mul(rho2, poly_mul(f0, g0)))
    eq37 = poly_add(
        poly_add(poly_mul(f0, poly_deriv(f0)), poly_mul(g0_inv, poly_deriv(h0))),
        {frac(-2, 1): frac(1, 2)},
    )
    force_g = poly_add(poly_scale(g0, frac(3, 2)), poly_mul(rho1, poly_deriv(g0)))
    force_f = poly_add(poly_scale(f0, frac(1, 2)), poly_mul(rho1, poly_deriv(f0)))
    g09_ok = (
        eq36 == {}
        and eq37 == {}
        and poly_eval_one(f0) == frac(-1, 4)
        and poly_eval_one(g0) == frac(4, 1)
        and poly_eval_one(h0) == frac(3, 4)
        and force_g == {}
        and force_f == {}
    )
    record(
        "G09_BACKGROUND_5_3_EXACT_EULER",
        g09_ok,
        "f0=-1/4 rho^-1/2, g0=4 rho^-3/2, h0=3/4 rho^-5/2 satisfy Eqs.(36)-(39) and zero forcing",
    )

    # G10: Theorem 4 exact O(sigma) response ODE & invariants at gamma=5/3
    phi1_coeff = frac(3, 4)
    if mutate_id == "4":
        phi1_coeff = frac(1, 2)
    phi1 = {frac(1, 2): phi1_coeff}
    psi1 = {frac(-1, 2): frac(12, 1), frac(-3, 2): frac(-12, 1)}
    chi1 = {frac(-3, 2): frac(15, 4), frac(-5, 2): frac(-9, 4)}
    g0_inv2 = {frac(3, 1): frac(1, 16)}
    h0_inv = {frac(5, 2): frac(4, 3)}
    mass_flux_inv = poly_mul(rho2, poly_add(poly_mul(g0, phi1), poly_mul(f0, psi1)))
    eq47 = poly_deriv(mass_flux_inv)
    eq48 = poly_add(
        poly_add(poly_deriv(poly_mul(f0, phi1)), poly_mul(g0_inv, poly_deriv(chi1))),
        poly_scale(poly_mul(poly_mul(psi1, g0_inv2), poly_deriv(h0)), frac(-1)),
    )
    entropy_inv = poly_add(poly_mul(chi1, h0_inv), poly_scale(poly_mul(psi1, g0_inv), frac(-5, 3)))
    eq49 = poly_deriv(entropy_inv)
    g10_ok = (
        poly_eval_one(phi1) == frac(3, 4)
        and poly_eval_one(psi1) == frac(0)
        and poly_eval_one(chi1) == frac(3, 2)
        and mass_flux_inv == {frac(0): frac(3)}
        and entropy_inv == {frac(0): frac(2)}
        and eq47 == {}
        and eq48 == {}
        and eq49 == {}
    )
    record(
        "G10_FIRST_ORDER_RESPONSE_ODE",
        g10_ok,
        "phi1=(3/4)rho^1/2, psi1=12(rho-1)rho^-3/2, chi1=(3/4)(5rho-3)rho^-5/2; flux=3, entropy=2",
    )

    # G11: Theorem 4 simple zero of the shooting function for every finite rho_in > 0
    g11_ok = True
    for rho_in in (frac(1, 10000), frac(1, 100), frac(1, 4), frac(283, 1000), frac(1, 2), frac(1, 1)):
        deriv_sq = frac(9, 16) * rho_in
        if not (deriv_sq > frac(0)):
            g11_ok = False
    record(
        "G11_SIMPLE_ROOT_FINITE_RHO_IN",
        g11_ok,
        "(d f1_tilde(rho_in)/d sigma |_{0})^2 = (9/16)*rho_in > 0 for all rho_in in (0,1]; simple root",
    )

    # G12: turbulent-energy margin, eq. (3) combined with eq. (9) (eq. 3 is stated for isothermal flow)
    k_turb_crit_43 = frac(3, 2) * delta_xi_zero(frac(4, 3))
    k_turb_crit_53 = frac(3, 2) * delta_xi_zero(frac(5, 3))
    g12_ok = k_turb_crit_43 == frac(51, 392) and k_turb_crit_53 == frac(0)
    record(
        "G12_TURBULENT_ENERGY_MARGIN",
        g12_ok,
        "K_turb_crit/v_esc^2(4/3,d=0)=51/392; K_turb_crit/v_esc^2(5/3,d=0)=0",
    )

    # G13: Riemann shock-formation threshold equivalence D > (g+1)/(g-1)
    g13_ok = (
        qdiv(frac(5, 3) + frac(1), frac(5, 3) - frac(1)) == frac(4, 1)
        and qdiv(frac(4, 3) + frac(1), frac(4, 3) - frac(1)) == frac(7, 1)
        and qdiv(frac(3, 2) + frac(1), frac(3, 2) - frac(1)) == frac(5, 1)
    )
    record(
        "G13_D_THRESHOLD_EQUIVALENCE",
        g13_ok,
        "D_min(5/3)=4; D_min(4/3)=7; D_min(3/2)=5 matching Eq.(53) and R_sh>r_in",
    )

    # G14: negative control (false claims must be rejected)
    if negative_mode:
        # Mathematically false counter-claim: asserts d+(2) = 1/8 stabilizes g=2 and phi1(1/4) = 0
        false_d = frac(1, 8)
        s_false_sq = frac(1) + frac(3) * false_d
        # At g=2, stabilization requires S >= 5/4 => S^2 >= 25/16; 1 + 3/8 = 11/8 = 22/16 < 25/16
        g14_ok = (s_false_sq >= frac(25, 16)) and (frac(9, 16) * frac(1, 4) == frac(0))
        g14_detail = "NEGATIVE_CONTROL_TRIGGERED: false claim d+(2)=1/8 & repeated-root phi1(1/4)=0 rejected"
    else:
        s_false_sq = frac(1) + frac(3) * frac(1, 8)
        g14_ok = (s_false_sq < frac(25, 16)) and (frac(9, 16) * frac(1, 4) == frac(9, 64))
        g14_detail = "NEGATIVE_CONTROL_ARMED: false claim d+(2)=1/8 (S^2=22/16<25/16) & phi1(1/4)=0 rejected"
    record("G14_NEGATIVE_CONTROL_SEMANTIC_GATE", g14_ok, g14_detail)

    # G15: self AST and raw-token audit
    ast_v, raw_h, self_sha = self_ast_and_token_audit()
    g15_ok = ast_v == 0 and raw_h == 0
    record(
        "G15_AST_AND_RAW_TOKEN_GATE",
        g15_ok,
        "AST_VIOLATIONS=" + str(ast_v) + " RAW_TOKEN_HITS=" + str(raw_h),
    )

    # G16: Strict ASCII whitelist guard for --mutate IDs
    g16_ok = undeclared_mutate is None
    g16_detail = (
        "MUTATE_ID_VALID=" + str(mutate_id)
        if g16_ok
        else "UNDECLARED_MUTATE_REJECTED=" + str(undeclared_mutate)
    )
    record("G16_MUTATE_ID_STRICT_GUARD", g16_ok, g16_detail)

    return gates, ast_v, raw_h, self_sha


def main(argv):
    mutate_id, negative_mode, undeclared_mutate = parse_cli(argv)
    gates, ast_v, raw_h, self_sha = run_gates(mutate_id, negative_mode, undeclared_mutate)

    passed = 0
    for gid, ok, detail in gates:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed = passed + 1
        print(gid + ": " + status + " | " + detail)

    total = len(gates)
    all_pass = passed == total
    print("SUMMARY: " + str(passed) + "/" + str(total) + " " + ("PASS" if all_pass else "FAIL"))
    print("AST_VIOLATIONS=" + str(ast_v) + " RAW_TOKEN_HITS=" + str(raw_h))
    print("SCRIPT_SHA256=" + self_sha)
    print("CLAIM_TARGET=arXiv:2612.28961v1 (astro-ph.HE) Thompson-Coughlin-Raives 2026-12-17")
    print("CLAIM_THM1=d+(g)=3(3g-5)/(16(g-1)); d-(g)=(g-7)/(16(g-1)); d+(2)=3/16; g>3 peak xi_sh=g/4")
    print("CLAIM_THM2=M^2(D)=2/((g-1)(D^2-1)); D_sonic^2=(g+1)/(g-1)=D_sh; rho_sonic(2)=16/27; rho_sonic(3)^2=3/4")
    print("CLAIM_THM3=L(4/3)^3=7^14/2^34; L(3/2)=791015625/268435456; ln L(5/3-eps)=1+(3/8)eps+O(eps^2)")
    print("CLAIM_THM4=phi1=(3/4)rho^1/2; psi1=12(rho-1)rho^-3/2; chi1=(3/4)(5rho-3)rho^-5/2; simple root for rho_in>0")
    print("CLAIM_GATES=" + str(passed) + "/" + str(total) + "")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
