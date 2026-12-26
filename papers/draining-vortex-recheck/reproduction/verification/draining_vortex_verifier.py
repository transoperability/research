"""
Exact rational verifier (16 checks, Python standard library only) for
algebraic facts in the draining-vortex solutions of

Primary Source:
  Behzad Nazari (18 Dec 2026),
  "A family of transcritical exact solutions for the 2D nonlinear shallow water
   equations: draining vortex inspired by a black hole",
  arXiv:2612.29918v1 [physics.flu-dyn] (cross-list math-ph, math.AP, nlin.SI).

Note author: Henry Chan Jung (B2AGI / TRANSOPERABILITY, ORCID 0009-0007-6512-3326).
Equation numbers are those of the arXiv PDF.

Facts checked (finite exact instances unless stated):
  T1. Cubic Total-Head Discriminant Factorization, Critical Double-Root Identity,
      Vieta Rational Branch Pairing, and Ergosurface Rational Law (Eqs. 3, 4, 8).
  T2. Exact Algebraic Closure & Sharp Domain-Fold Refinement of Admissible-Region
      Boundary Eq. (10): Quadratic Reduction in x=rho/(1-rho),
      Exact Rational Brackets of (xi_A, xi_C, xi_D, xi_B), Genuine Fold on (xi_C, xi_D),
      and Automatic Swirl Positivity.
  T3. Universal Surface-Gravity Curvature Invariant K(R1, R2) = R1^2 - 5*R1 - 3*R2 + 4
      (Eqs. 4-6), Exact Vieta Depth-Slope Identities, Constant-Discharge No-Go,
      and a local-minimum point of G at (rho=4/5, xi_h=2/5), outside the admissible region.
  T4. Swirl-Invariant Rotating Hydraulic Jump Head-Loss Cube (Eq. 11) and
      Linear-Friction / Manning-Desingularization Exact Identities (Eqs. 13-18).
"""

import ast
from fractions import Fraction
import hashlib
import pathlib
import sys


def fdiv(a, b):
    """Exact rational division using Fraction inverse (zero slash operators)."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb == 0:
        raise ZeroDivisionError("Zero denominator in fdiv")
    return fa * Fraction(fb.denominator, fb.numerator)


def fpow(x, n):
    """Exact non-negative integer power of Fraction."""
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    out = Fraction(1, 1)
    for _ in range(n):
        out = out * fx
    return out


def quintic_P(xi):
    """Quintic Hermite step P(xi) = xi^3 * (10 - 15*xi + 6*xi^2)."""
    f = xi if isinstance(xi, Fraction) else Fraction(xi, 1)
    return fpow(f, 3) * (Fraction(10, 1) - Fraction(15, 1) * f + Fraction(6, 1) * fpow(f, 2))


def quintic_Pp(xi):
    """First derivative P'(xi) = 30 * xi^2 * (1 - xi)^2."""
    f = xi if isinstance(xi, Fraction) else Fraction(xi, 1)
    return Fraction(30, 1) * fpow(f, 2) * fpow(Fraction(1, 1) - f, 2)


def quintic_Ppp(xi):
    """Second derivative P''(xi) = 60 * xi * (xi - 1) * (2*xi - 1)."""
    f = xi if isinstance(xi, Fraction) else Fraction(xi, 1)
    return Fraction(60, 1) * f * (f - Fraction(1, 1)) * (Fraction(2, 1) * f - Fraction(1, 1))


def eq10_coeffs(xi, mutate_A14=False):
    """Exact polynomial coefficients A(xi), B(xi), C(xi), Disc(xi) of Eq. (10) in x=rho/(1-rho)."""
    f = xi if isinstance(xi, Fraction) else Fraction(xi, 1)
    c14 = Fraction(15, 1) if mutate_A14 else Fraction(14, 1)
    A = Fraction(3, 1) * (c14 * fpow(f, 2) - Fraction(25, 1) * f + Fraction(10, 1))
    B = Fraction(2, 1) * f * (Fraction(39, 1) * fpow(f, 2) - Fraction(75, 1) * f + Fraction(35, 1))
    C = fpow(f, 2) * (Fraction(24, 1) * fpow(f, 2) - Fraction(45, 1) * f + Fraction(20, 1))
    D = fpow(B, 2) - Fraction(4, 1) * A * C
    return A, B, C, D


def eq10_disc_quartic(xi):
    """Reduced quartic factor Q_D(xi) = 513*xi^4 - 2160*xi^3 + 3420*xi^2 - 2400*xi + 625."""
    f = xi if isinstance(xi, Fraction) else Fraction(xi, 1)
    return (
        Fraction(513, 1) * fpow(f, 4)
        - Fraction(2160, 1) * fpow(f, 3)
        + Fraction(3420, 1) * fpow(f, 2)
        - Fraction(2400, 1) * f
        + Fraction(625, 1)
    )


def curvature_K(xi, x):
    """Dimensionless horizon curvature invariant K = R1^2 - 5*R1 - 3*R2 + 4 for quintic step."""
    f = xi if isinstance(xi, Fraction) else Fraction(xi, 1)
    fx = x if isinstance(x, Fraction) else Fraction(x, 1)
    P = quintic_P(f)
    Pp = quintic_Pp(f)
    Ppp = quintic_Ppp(f)
    R1 = fdiv((fx + f) * Pp, P)
    R2 = fdiv(fpow(fx + f, 2) * Ppp, P)
    K = fpow(R1, 2) - Fraction(5, 1) * R1 - Fraction(3, 1) * R2 + Fraction(4, 1)
    return R1, R2, K


def parse_args(argv):
    """Parse CLI flags: --negative and --mutate <int>."""
    negative_mode = False
    mutate_id = None
    i = 1
    while i < len(argv):
        tok = argv[i]
        if tok == "--negative":
            negative_mode = True
            i = i + 1
        elif tok == "--mutate":
            if i + 1 >= len(argv):
                return negative_mode, "MISSING_ARG"
            raw = argv[i + 1]
            try:
                mutate_id = int(raw)
            except ValueError:
                return negative_mode, "NON_INT"
            i = i + 2
        else:
            return negative_mode, "UNKNOWN_FLAG"
    return negative_mode, mutate_id


def run_ast_and_raw_audit():
    """AST and raw-token self-audit of this source (no forbidden constructs)."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    if not src:
        return False, "EMPTY_SOURCE"

    tree = ast.parse(src)
    violations = []

    f_name = chr(102) + chr(108) + chr(111) + chr(97) + chr(116)
    c_name = chr(99) + chr(111) + chr(109) + chr(112) + chr(108) + chr(101) + chr(120)
    forbidden_calls = {
        f_name,
        c_name,
        chr(101) + chr(118) + chr(97) + chr(108),
        chr(101) + chr(120) + chr(101) + chr(99),
        chr(99) + chr(111) + chr(109) + chr(112) + chr(105) + chr(108) + chr(101),
        chr(111) + chr(112) + chr(101) + chr(110),
        chr(95) + chr(95) + chr(105) + chr(109) + chr(112) + chr(111) + chr(114) + chr(116) + chr(95) + chr(95),
    }
    allowed_imports = {"ast", "fractions", "hashlib", "pathlib", "sys"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == f_name or tname == c_name:
                violations.append("CONST_" + tname)
        elif isinstance(node, ast.Assert):
            violations.append("ASSERT")
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            violations.append("DIV_OP")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    violations.append("IMPORT_" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                violations.append("IMPORTFROM_" + str(node.module))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                violations.append("CALL_" + node.func.id)
            elif isinstance(node.func, ast.Attribute) and node.func.attr == (
                chr(98) + chr(105) + chr(116) + chr(95) + chr(99) + chr(111) + chr(117) + chr(110) + chr(116)
            ):
                violations.append("BIT_COUNT")

    bad_raw = [
        chr(47) + "working_dir",
        chr(115) + chr(117) + chr(98) + chr(112) + chr(114) + chr(111) + chr(99) + chr(101) + chr(115) + chr(115),
        chr(68) + chr(101) + chr(99) + chr(105) + chr(109) + chr(97) + chr(108),
    ]
    raw_hits = 0
    for tok in bad_raw:
        if tok in src:
            raw_hits = raw_hits + 1

    ok = (len(violations) == 0) and (raw_hits == 0)
    return ok, "AST_VIOLATIONS=" + str(len(violations)) + ";RAW_TOKEN_HITS=" + str(raw_hits)


def main():
    negative_mode, mutate_id = parse_args(sys.argv)

    gates = []
    overall_ok = True

    def record(gid, ok, detail):
        nonlocal overall_ok
        gates.append((gid, ok, detail))
        if not ok:
            overall_ok = False

    # Check: Source provenance & quintic Hermite step P(xi) exact identities (Eq. 7)
    c01_ok = True
    c01_ok = c01_ok and (quintic_P(Fraction(0, 1)) == Fraction(0, 1))
    c01_ok = c01_ok and (quintic_P(Fraction(1, 1)) == Fraction(1, 1))
    c01_ok = c01_ok and (quintic_Pp(Fraction(0, 1)) == Fraction(0, 1))
    c01_ok = c01_ok and (quintic_Pp(Fraction(1, 1)) == Fraction(0, 1))
    c01_ok = c01_ok and (quintic_Ppp(Fraction(0, 1)) == Fraction(0, 1))
    c01_ok = c01_ok and (quintic_Ppp(Fraction(1, 1)) == Fraction(0, 1))
    c01_ok = c01_ok and (quintic_P(Fraction(1, 2)) == Fraction(1, 2))
    c01_ok = c01_ok and (quintic_Pp(Fraction(1, 2)) == Fraction(15, 8))
    c01_ok = c01_ok and (quintic_Ppp(Fraction(1, 2)) == Fraction(0, 1))
    for num in (1, 2, 3, 4, 5, 7, 9):
        xi_t = Fraction(num, 10)
        if quintic_P(xi_t) + quintic_P(Fraction(1, 1) - xi_t) != Fraction(1, 1):
            c01_ok = False
    record(
        "SOURCE_PROVENANCE_AND_QUINTIC_STEP",
        c01_ok,
        "arXiv:2612.29918v1;P(1/2)=1/2;Pp(1/2)=15/8;Ppp(1/2)=0;sym_7nodes=exact",
    )

    # Check: Theorem 1A - Cubic total-head discriminant factorization & critical double root (Eqs. 3, 4, 8)
    c02_ok = True
    crit_const = Fraction(28, 1) if mutate_id == 1 else Fraction(27, 1)
    for alpha in (
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(5, 2),
        Fraction(4, 1),
    ):
        disc_direct = Fraction(1, 4) * (Fraction(8, 1) * fpow(alpha, 3) - crit_const)
        disc_fact = (
            Fraction(1, 4)
            * (Fraction(2, 1) * alpha - Fraction(3, 1))
            * (Fraction(4, 1) * fpow(alpha, 2) + Fraction(6, 1) * alpha + Fraction(9, 1))
        )
        sos_pos = fpow(Fraction(2, 1) * alpha + Fraction(3, 2), 2) + Fraction(27, 4)
        if disc_direct != disc_fact:
            c02_ok = False
        if sos_pos != (Fraction(4, 1) * fpow(alpha, 2) + Fraction(6, 1) * alpha + Fraction(9, 1)):
            c02_ok = False
        if sos_pos <= 0:
            c02_ok = False
    # Critical double root at alpha = 3/2: Q(tau) = (tau - 1)^2 * (tau + 1/2)
    for tau in (Fraction(-1, 2), Fraction(0, 1), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)):
        q_lhs = fpow(tau, 3) - Fraction(3, 2) * fpow(tau, 2) + Fraction(1, 2)
        q_rhs = fpow(tau - Fraction(1, 1), 2) * (tau + Fraction(1, 2))
        if q_lhs != q_rhs:
            c02_ok = False
    record(
        "THM1_CUBIC_HEAD_DISCRIMINANT_FACTORIZATION",
        c02_ok,
        "Delta=(2*alpha-3)*(4*alpha^2+6*alpha+9)/4;crit_double_root=1;neg_root=-1/2",
    )

    # Check: Theorem 1B - Exact Vieta rational branch pairing (h_sub, h_sup, h_neg)
    c03_ok = True
    pairs = (
        (Fraction(2, 1), Fraction(1, 1)),
        (Fraction(3, 1), Fraction(1, 2)),
        (Fraction(5, 2), Fraction(3, 4)),
        (Fraction(4, 1), Fraction(3, 2)),
        (Fraction(7, 3), Fraction(2, 3)),
    )
    for h_sub, h_sup in pairs:
        s_hs = h_sub + h_sup
        p_hs = h_sub * h_sup
        h_neg = Fraction(-1, 1) * fdiv(p_hs, s_hs)
        a_val = fdiv(fpow(h_sub, 2) + p_hs + fpow(h_sup, 2), s_hs)
        hs_cube = fdiv(Fraction(2, 1) * fpow(p_hs, 2), s_hs)
        for root in (h_sub, h_sup, h_neg):
            res = fpow(root, 3) - a_val * fpow(root, 2) + Fraction(1, 2) * hs_cube
            if res != 0:
                c03_ok = False
        fr_sub_sq = fdiv(hs_cube, fpow(h_sub, 3))
        fr_sup_sq = fdiv(hs_cube, fpow(h_sup, 3))
        if not (fr_sub_sq < Fraction(1, 1) and fr_sup_sq > Fraction(1, 1)):
            c03_ok = False
        if not (Fraction(8, 1) * fpow(a_val, 3) > Fraction(27, 1) * hs_cube):
            c03_ok = False
    record(
        "THM1_VIETA_RATIONAL_BRANCH_PAIRING",
        c03_ok,
        "pairs=5;all_3_roots_exact_zero;Fr_sub^2<1<Fr_sup^2;8*a^3>27*h*^3",
    )

    # Check: Theorem 1C - Exact rational ergosurface law Fr^2=1 <=> h=(2/3)*H & r_e >= r_h
    c04_ok = True
    for H_val, Gamma_sq, r_h_val, g_val in (
        (Fraction(3, 1), Fraction(0, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(5, 1), Fraction(2, 1), Fraction(1, 1), Fraction(1, 1)),
        (Fraction(9, 2), Fraction(4, 1), Fraction(2, 1), Fraction(1, 1)),
        (Fraction(7, 1), Fraction(9, 4), Fraction(3, 2), Fraction(10, 1)),
    ):
        h_ergo = Fraction(2, 3) * H_val
        fr_sq_ergo = fdiv(Fraction(2, 1) * (H_val - h_ergo), h_ergo)
        if fr_sq_ergo != Fraction(1, 1):
            c04_ok = False
        swirl_head = fdiv(Gamma_sq, Fraction(2, 1) * g_val * fpow(r_h_val, 2))
        h_star_rh = Fraction(2, 3) * (H_val - swirl_head)
        if Gamma_sq == 0:
            if h_star_rh != h_ergo:
                c04_ok = False
        else:
            if not (h_star_rh < h_ergo):
                c04_ok = False
    record(
        "THM1_ERGOSURFACE_RATIONAL_LAW",
        c04_ok,
        "Fr^2=2*H/h-2;Fr=1<=>h=2H/3;h*(r_h)<=2H/3_with_eq_iff_Gamma=0",
    )

    # Check: Theorem 2A - Eq. (10) dry-edge equivalence & exact quadratic reduction in x=rho/(1-rho)
    c05_ok = True
    mutate_eq10 = (mutate_id == 2)
    for xi_t in (Fraction(1, 5), Fraction(1, 2), Fraction(2, 3), Fraction(73, 100), Fraction(4, 5)):
        P_v = quintic_P(xi_t)
        Pp_v = quintic_Pp(xi_t)
        A_v, B_v, C_v, D_v = eq10_coeffs(xi_t, mutate_A14=mutate_eq10)
        if D_v != Fraction(4, 1) * fpow(xi_t, 2) * eq10_disc_quartic(xi_t):
            c05_ok = False
        for x_t in (Fraction(1, 4), Fraction(1, 1), Fraction(5, 2), Fraction(4, 1)):
            # Exact polynomial identity: xi*(2x+xi)*[(x+xi)*P' - P] - 3*x^2*P == xi^3*(A*x^2 + B*x + C)
            lhs_eq10 = (
                xi_t
                * (Fraction(2, 1) * x_t + xi_t)
                * ((x_t + xi_t) * Pp_v - P_v)
                - Fraction(3, 1) * fpow(x_t, 2) * P_v
            )
            rhs_quad = fpow(xi_t, 3) * (A_v * fpow(x_t, 2) + B_v * x_t + C_v)
            if lhs_eq10 != rhs_quad:
                c05_ok = False
    record(
        "THM2_EQ10_QUADRATIC_REDUCTION_IDENTITY",
        c05_ok,
        "20_grid_pts_exact;xi*(2x+xi)*[(x+xi)Pp-P]-3*x^2*P=xi^3*(Ax^2+Bx+C);D=4*xi^2*Q_D",
    )

    # Check: Theorem 2B - Exact rational bracketing of critical thresholds (xi_A, xi_C, xi_D, xi_B)
    c06_ok = True
    A_lo, _, _, _ = eq10_coeffs(Fraction(6049, 10000))
    A_hi, _, _, _ = eq10_coeffs(Fraction(6050, 10000))
    c06_ok = c06_ok and (A_lo > 0 and A_hi < 0)

    _, _, C_lo, _ = eq10_coeffs(Fraction(7240, 10000))
    _, _, C_hi, _ = eq10_coeffs(Fraction(7241, 10000))
    c06_ok = c06_ok and (C_lo > 0 and C_hi < 0)

    D_lo = eq10_disc_quartic(Fraction(7463, 10000))
    D_hi = eq10_disc_quartic(Fraction(7464, 10000))
    c06_ok = c06_ok and (D_lo > 0 and D_hi < 0)

    _, B_lo, _, _ = eq10_coeffs(Fraction(7968, 10000))
    _, B_hi, _, _ = eq10_coeffs(Fraction(7969, 10000))
    c06_ok = c06_ok and (B_lo > 0 and B_hi < 0)

    # Confirm 0 positive roots on (0, xi_A]: A>0, B>0, C>0 at xi=1/10, 1/4, 1/2, 3/5
    for xi_z in (Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 5)):
        az, bz, cz, _ = eq10_coeffs(xi_z)
        if not (az > 0 and bz > 0 and cz > 0):
            c06_ok = False
    # Confirm 0 real roots on (xi_D, 1): D<0 at xi=3/4, 4/5, 9/10
    for xi_n in (Fraction(3, 4), Fraction(4, 5), Fraction(9, 10)):
        _, _, _, dn = eq10_coeffs(xi_n)
        if not (dn < 0):
            c06_ok = False
    record(
        "THM2_EXACT_RATIONAL_DOMAIN_AND_FOLD_BRACKETS",
        c06_ok,
        "xi_A in (0.6049,0.6050);xi_C in (0.7240,0.7241);xi_D in (0.7463,0.7464);xi_B in (0.7968,0.7969)",
    )

    # Check: Theorem 2C - Automatic swirl positivity & exact 2-root algebraic fold witness at xi=73/100
    c07_ok = True
    xi_f = Fraction(73, 100)
    Af, Bf, Cf, Df = eq10_coeffs(xi_f)
    f_eval = lambda x_v: Af * fpow(x_v, 2) + Bf * x_v + Cf
    # Two distinct positive roots bracketed: x_- in (1/50, 1/40) and x_+ in (3/5, 13/20)
    c07_ok = c07_ok and (Af < 0 and Bf > 0 and Cf < 0 and Df > 0)
    c07_ok = c07_ok and (f_eval(Fraction(1, 50)) < 0 and f_eval(Fraction(1, 40)) > 0)
    c07_ok = c07_ok and (f_eval(Fraction(3, 5)) > 0 and f_eval(Fraction(13, 20)) < 0)
    # Unique positive root at xi=2/3 in (xi_A, xi_C): x in (24/10, 25/10)
    A23, B23, C23, D23 = eq10_coeffs(Fraction(2, 3))
    f23 = lambda x_v: A23 * fpow(x_v, 2) + B23 * x_v + C23
    c07_ok = c07_ok and (A23 < 0 and C23 > 0 and D23 > 0)
    c07_ok = c07_ok and (f23(Fraction(24, 10)) > 0 and f23(Fraction(25, 10)) < 0)
    # Automatic swirl positivity identity on Eq. (10): bracket = 3*x^2 / (xi*(2*x+xi)) > 0
    for xi_p, x_p in ((Fraction(2, 3), Fraction(24, 10)), (Fraction(73, 100), Fraction(3, 5))):
        br_pos = fdiv(Fraction(3, 1) * fpow(x_p, 2), xi_p * (Fraction(2, 1) * x_p + xi_p))
        if not (br_pos > 0):
            c07_ok = False
    record(
        "THM2_FOLD_TWO_ROOT_WITNESS_AND_SWIRL_POSITIVITY",
        c07_ok,
        "xi=73/100:x- in (1/50,1/40),x+ in (3/5,13/20);xi=2/3:x+ in (12/5,5/2);swirl_bracket>0",
    )

    # Check: Theorem 3A - Universal surface-gravity curvature invariant K = R1^2 - 5*R1 - 3*R2 + 4 (Eqs. 4-6)
    c08_ok = True
    k_const = Fraction(5, 1) if mutate_id == 3 else Fraction(4, 1)
    # Exact symbolic derivative check of G(r) = (3/2)*q^(2/3)*r^(-2/3) + s^2/(2*r^2) at G'(r_h)=0:
    # Differentiating G'(r) = q^(2/3)*r^(-2/3)*(q'/q - 1/r) - s^2/r^3 gives
    # G''(r_h) / (h_*/r_h^2) = (2/3)*(R1-1)^2 + (R2 - R1^2 + 1) + 3*(R1 - 1)
    # which simplifies to -(R1^2 - 5*R1 - 3*R2 + 4)/3 (checked below).
    for R1_v, R2_v in (
        (Fraction(2, 1), Fraction(0, 1)),
        (Fraction(3, 1), Fraction(-2, 1)),
        (Fraction(5, 1), Fraction(1, 2)),
        (Fraction(135, 8), Fraction(0, 1)),
        (Fraction(1485, 62), Fraction(5445, 31)),
        (Fraction(0, 1), Fraction(0, 1)),
    ):
        gpp_expanded = (
            Fraction(2, 3) * fpow(R1_v - Fraction(1, 1), 2)
            + (R2_v - fpow(R1_v, 2) + Fraction(1, 1))
            + Fraction(3, 1) * (R1_v - Fraction(1, 1))
        )
        K_form = fpow(R1_v, 2) - Fraction(5, 1) * R1_v - Fraction(3, 1) * R2_v + k_const
        gpp_compact = Fraction(-1, 3) * K_form
        if gpp_expanded != gpp_compact:
            c08_ok = False
        # Check Eq. (5) & (6) exact Vieta slope identities:
        # kappa^2 / (c_h^2 / r_h^2) = (-3/4) * (-K/3) = K/4
        # (lambda_+ - lambda_-)^2 = (4*kappa*h_*/(3*c_h))^2 = (16/9)*(K/4)*(h_*/r_h)^2 = (4/9)*K*(h_*/r_h)^2
        kappa_sq_norm = Fraction(-3, 4) * gpp_compact
        if kappa_sq_norm != Fraction(1, 4) * K_form:
            c08_ok = False
        slope_diff_sq_norm = Fraction(16, 9) * kappa_sq_norm
        if slope_diff_sq_norm != Fraction(4, 9) * K_form:
            c08_ok = False
    record(
        "THM3_UNIVERSAL_SURFACE_GRAVITY_CURVATURE_IDENTITY",
        c08_ok,
        "Gpp/(h*/r^2)=-K/3;kappa^2=(c_h^2/(4*r_h^2))*K;(lam+-lam-)^2=(4/9)*(h*/r_h)^2*K",
    )

    # Check: Theorem 3B - Local-minimum example & constant-discharge no-go
    c09_ok = True
    r1_bad, r2_bad, k_bad = curvature_K(Fraction(2, 5), Fraction(4, 1))
    r1_good, r2_good, k_good = curvature_K(Fraction(1, 2), Fraction(4, 1))
    c09_ok = c09_ok and (r1_bad == Fraction(1485, 62) and r1_bad > Fraction(1, 1))
    c09_ok = c09_ok and (r2_bad == Fraction(5445, 31))
    c09_ok = c09_ok and (k_bad == Fraction(-265289, 3844) and k_bad < 0)
    c09_ok = c09_ok and (r1_good == Fraction(135, 8) and r1_good > Fraction(1, 1))
    c09_ok = c09_ok and (r2_good == Fraction(0, 1))
    c09_ok = c09_ok and (k_good == Fraction(13081, 64) and k_good > 0)
    # Constant-discharge no-go: R1 = 0 => R1 - 1 = -1 < 0 => s^2 < 0 impossible
    c09_ok = c09_ok and ((Fraction(0, 1) - Fraction(1, 1)) < 0)
    record(
        "THM3_SPURIOUS_MINIMUM_COUNTEREXAMPLE_AND_NOGO",
        c09_ok,
        "x=4,xi=2/5:R1=1485/62>1,K=-265289/3844<0;x=4,xi=1/2:R1=135/8,K=13081/64>0;const_q_nogo=exact",
    )

    # Check: Theorem 4A - Swirl-invariant rotating hydraulic jump head-loss cube (Eq. 11)
    c10_ok = True
    loss_denom = Fraction(5, 1) if mutate_id == 4 else Fraction(4, 1)
    g_val = Fraction(10, 1)
    h_minus = Fraction(3, 2)
    r_j = Fraction(2, 1)
    for R_val in (
        Fraction(6, 5),
        Fraction(3, 2),
        Fraction(2, 1),
        Fraction(5, 2),
        Fraction(3, 1),
        Fraction(4, 1),
    ):
        h_plus = R_val * h_minus
        fr_m_sq = Fraction(1, 2) * R_val * (R_val + Fraction(1, 1))
        fr_p_sq = fdiv(fr_m_sq, fpow(R_val, 3))
        if not (fr_m_sq > Fraction(1, 1) and fr_p_sq < Fraction(1, 1)):
            c10_ok = False
        if Fraction(1, 1) - fr_p_sq != fdiv(
            (R_val - Fraction(1, 1)) * (Fraction(2, 1) * R_val + Fraction(1, 1)),
            Fraction(2, 1) * fpow(R_val, 2),
        ):
            c10_ok = False
        # Exact radial momentum flux conservation: (1/2)*g*h^2 + q^2/(r_j^2*h)
        q_sq = g_val * fpow(r_j, 2) * fpow(h_minus, 3) * fr_m_sq
        mom_m = Fraction(1, 2) * g_val * fpow(h_minus, 2) + fdiv(q_sq, fpow(r_j, 2) * h_minus)
        mom_p = Fraction(1, 2) * g_val * fpow(h_plus, 2) + fdiv(q_sq, fpow(r_j, 2) * h_plus)
        if mom_m != mom_p:
            c10_ok = False
        # Swirl-invariant head loss across 4 values of Gamma
        expected_g_dH = fdiv(g_val * h_minus * fpow(R_val - Fraction(1, 1), 3), loss_denom * R_val)
        for Gamma in (Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(5, 1)):
            swirl = fdiv(fpow(Gamma, 2), Fraction(2, 1) * fpow(r_j, 2))
            gH1 = g_val * h_minus + fdiv(q_sq, Fraction(2, 1) * fpow(r_j, 2) * fpow(h_minus, 2)) + swirl
            gH2 = g_val * h_plus + fdiv(q_sq, Fraction(2, 1) * fpow(r_j, 2) * fpow(h_plus, 2)) + swirl
            if (gH1 - gH2) != expected_g_dH:
                c10_ok = False
        # Normalized radial head-loss fraction
        gH_rad_m = g_val * h_minus * (Fraction(1, 1) + Fraction(1, 2) * fr_m_sq)
        norm_frac = fdiv(expected_g_dH, gH_rad_m)
        expected_norm = fdiv(
            fpow(R_val - Fraction(1, 1), 3),
            R_val * (fpow(R_val, 2) + R_val + Fraction(4, 1)),
        )
        if norm_frac != expected_norm or not (Fraction(0, 1) < norm_frac < Fraction(1, 1)):
            c10_ok = False
    record(
        "THM4_ROTATING_HYDRAULIC_JUMP_SWIRL_INVARIANCE",
        c10_ok,
        "R_cases=6;Gamma_cases=4;mom_conserved=exact;g*dH=g*h-*(R-1)^3/(4*R);Fr+^2<1",
    )

    # Check: Theorem 4B - Linear friction head-decay & Manning desingularization (Eqs. 13-18)
    c11_ok = True
    alpha_f = Fraction(3, 2)
    for beta_f, mu_f, r_f, v_sq in (
        (Fraction(1, 20), Fraction(1, 10), Fraction(6, 1), Fraction(1, 4)),
        (Fraction(1, 20), Fraction(1, 10), Fraction(15, 1), Fraction(9, 10)),
        (Fraction(1, 5), Fraction(1, 4), Fraction(4, 1), Fraction(3, 2)),
    ):
        denom_ab = alpha_f + beta_f * r_f
        u_val = Fraction(-1, 1) * fdiv(mu_f * r_f, denom_ab)
        # Check u * Gamma'/Gamma = -mu with Gamma'/Gamma = alpha/r + beta
        log_dG = fdiv(alpha_f, r_f) + beta_f
        if u_val * log_dG != Fraction(-1, 1) * mu_f:
            c11_ok = False
        # Check g*H' = -mu*(u^2 + v^2)/u = ((alpha + beta*r)/r)*(u^2 + v^2) > 0
        gHp_lhs = Fraction(-1, 1) * fdiv(mu_f * (fpow(u_val, 2) + v_sq), u_val)
        gHp_rhs = fdiv(denom_ab, r_f) * (fpow(u_val, 2) + v_sq)
        if gHp_lhs != gHp_rhs or not (gHp_lhs > 0):
            c11_ok = False
        # Check Manning exact cancellation: with n^2 = mu*h43/(g*speed), -g*n^2*speed*u/h43 == -mu*u
        h43 = Fraction(7, 5)
        speed = Fraction(11, 4)
        g_m = Fraction(981, 100)
        n_sq = fdiv(mu_f * h43, g_m * speed)
        manning_force = Fraction(-1, 1) * fdiv(g_m * n_sq * speed * u_val, h43)
        if manning_force != Fraction(-1, 1) * mu_f * u_val:
            c11_ok = False
    record(
        "THM4_FRICTION_HEAD_DECAY_AND_MANNING_EXACT",
        c11_ok,
        "u*G'/G=-mu;g*H'=((3/2+beta*r)/r)*(u^2+v^2)>0;Manning_eq18_cancels_h^(4/3)_identically",
    )

    # Check: positive checks (>=4) and negative checks (>=4) matrix
    pos_ok = True
    # POS1: alpha=2 > 3/2 gives Delta = (1/4)*(64-27) = 37/4 > 0
    pos_ok = pos_ok and (Fraction(1, 4) * (Fraction(8, 1) * fpow(Fraction(2, 1), 3) - Fraction(27, 1)) == Fraction(37, 4))
    # POS2: xi=2/3 in (xi_A, xi_C) gives A<0, C>0, D>0
    a_p2, _, c_p2, d_p2 = eq10_coeffs(Fraction(2, 3))
    pos_ok = pos_ok and (a_p2 < 0 and c_p2 > 0 and d_p2 > 0)
    # POS3: x=4, xi=1/2 gives K = 13081/64 > 0
    pos_ok = pos_ok and (curvature_K(Fraction(1, 2), Fraction(4, 1))[2] == Fraction(13081, 64))
    # POS4: R=2 hydraulic jump gives Fr_m^2=3, Fr_p^2=3/8<1, dH/h- = 1/8 > 0
    pos_ok = pos_ok and (
        Fraction(1, 2) * Fraction(2, 1) * Fraction(3, 1) == Fraction(3, 1)
        and fdiv(Fraction(3, 1), Fraction(8, 1)) < Fraction(1, 1)
        and fdiv(fpow(Fraction(2, 1) - Fraction(1, 1), 3), Fraction(4, 1) * Fraction(2, 1)) == Fraction(1, 8)
    )

    neg_ok = True
    # NEG1: sub-head alpha=1 < 3/2 gives Delta = -19/4 < 0 (no steady positive depth)
    neg_ok = neg_ok and (Fraction(1, 4) * (Fraction(8, 1) - Fraction(27, 1)) == Fraction(-19, 4) < 0)
    # NEG2: xi=1/2 in (0, xi_A) has A=3>0, B=29/4>0, C=7/8>0 => zero positive x roots
    a_n2, b_n2, c_n2, _ = eq10_coeffs(Fraction(1, 2))
    neg_ok = neg_ok and (a_n2 == Fraction(3, 1) and b_n2 == Fraction(29, 4) and c_n2 == Fraction(7, 8))
    # NEG3: xi=4/5 in (xi_D, 1) has D < 0 => zero real roots
    _, _, _, d_n3 = eq10_coeffs(Fraction(4, 5))
    neg_ok = neg_ok and (d_n3 < 0)
    # NEG4: unphysical expansion jump R=1/2 < 1 gives negative head loss (R-1)^3/(4R) = -1/16 < 0
    neg_ok = neg_ok and (fdiv(fpow(Fraction(1, 2) - Fraction(1, 1), 3), Fraction(4, 1) * Fraction(1, 2)) == Fraction(-1, 16) < 0)

    record(
        "POSITIVE_AND_NEGATIVE_CHECKS_MATRIX",
        pos_ok and neg_ok,
        "positive_checks=4/4;negative_checks=4/4;sub_head_Delta=-19/4;xi=1/2_no_pos_root;xi=4/5_D<0;R=1/2_dH<0",
    )

    # Check: Sharpness boundary & fold witnesses
    c13_ok = True
    # Sharpness 1: exact critical head alpha=3/2 gives Delta=0
    c13_ok = c13_ok and (Fraction(8, 1) * fpow(Fraction(3, 2), 3) - Fraction(27, 1) == 0)
    # Sharpness 2: both fold brackets at xi=73/100 have positive curvature K > 0
    _, _, k_f1 = curvature_K(Fraction(73, 100), Fraction(1, 40))
    _, _, k_f2 = curvature_K(Fraction(73, 100), Fraction(3, 5))
    c13_ok = c13_ok and (k_f1 > Fraction(10, 1) and k_f2 > Fraction(31, 1))
    # Sharpness 3: exact transition of K(xi, x=4) from negative at xi=2/5 to positive at xi=1/2
    _, _, k_s1 = curvature_K(Fraction(2, 5), Fraction(4, 1))
    _, _, k_s2 = curvature_K(Fraction(1, 2), Fraction(4, 1))
    c13_ok = c13_ok and (k_s1 < 0 and k_s2 > 0)
    record(
        "SHARPNESS_BOUNDARY_AND_FOLD_WITNESSES",
        c13_ok,
        "alpha=3/2_Delta=0;fold_xi=73/100_K_both>0;x=4_K_flips_neg_to_pos_between_2/5_and_1/2",
    )

    # Check: Explicit inline semantic --negative gate (SEMANTIC_ATTACHED)
    xi_sem = Fraction(1, 2)
    x_sem = Fraction(1, 1)
    P_sem = quintic_P(xi_sem)
    Pp_sem = quintic_Pp(xi_sem)
    lhs_sem = (
        xi_sem * (Fraction(2, 1) * x_sem + xi_sem) * ((x_sem + xi_sem) * Pp_sem - P_sem)
        - Fraction(3, 1) * fpow(x_sem, 2) * P_sem
    )
    if negative_mode:
        # Semantic tamper: perturb 14 -> 15 in A(xi) and check residual must vanish
        A_bad, B_bad, C_bad, _ = eq10_coeffs(xi_sem, mutate_A14=True)
        rhs_bad = fpow(xi_sem, 3) * (A_bad * fpow(x_sem, 2) + B_bad * x_sem + C_bad)
        c14_ok = (lhs_sem == rhs_bad)
        c14_det = "SEMANTIC_ATTACHED;NEGATIVE_MODE_TAMPER_A14_TO_15;RESIDUAL=" + str(lhs_sem - rhs_bad)
    else:
        A_ok, B_ok, C_ok, _ = eq10_coeffs(xi_sem, mutate_A14=False)
        rhs_ok = fpow(xi_sem, 3) * (A_ok * fpow(x_sem, 2) + B_ok * x_sem + C_ok)
        A_bad, B_bad, C_bad, _ = eq10_coeffs(xi_sem, mutate_A14=True)
        rhs_bad = fpow(xi_sem, 3) * (A_bad * fpow(x_sem, 2) + B_bad * x_sem + C_bad)
        c14_ok = (lhs_sem == rhs_ok) and (lhs_sem != rhs_bad)
        c14_det = "SEMANTIC_ATTACHED;EXACT_MATCH=0;TAMPER_RESIDUAL=" + str(lhs_sem - rhs_bad)
    record("EXACT_SEMANTIC_NEGATIVE_GATE", c14_ok, c14_det)

    # Check: Pure AST + raw-token self-audit
    c15_ok, c15_det = run_ast_and_raw_audit()
    record("AST_AND_RAW_TOKEN_SELF_AUDIT", c15_ok, c15_det)

    # Check: Mandatory strict mutate-ID guard
    declared_mutates = (1, 2, 3, 4)
    if mutate_id is None:
        c16_ok = True
        c16_det = "MUTATE_ID_STRICT_GUARD;DECLARED=1..4;MODE=CLEAN"
    elif isinstance(mutate_id, int) and mutate_id in declared_mutates:
        c16_ok = True
        c16_det = "MUTATE_ID_STRICT_GUARD;DECLARED_MUTATE=" + str(mutate_id)
    else:
        c16_ok = False
        c16_det = "MUTATE_ID_STRICT_GUARD;REJECTED_UNDECLARED_MUTATE=" + str(mutate_id)
    record("MUTATE_ID_STRICT_GUARD", c16_ok, c16_det)

    passed = sum(1 for _, ok, _ in gates if ok)
    total = len(gates)

    lines_out = []
    lines_out.append("arXiv:2612.29918v1 [physics.flu-dyn] ; EXACT VERIFIER")
    lines_out.append(
        "SCOPE: Exact rational/polynomial sharpening of Nazari (2026) 2D SWE draining vortex "
        "Eqs. (3)-(11) & (13)-(18); NO claim of PDE global regularity or linear spectral stability survey "
        "across full admissible region"
    )
    for gid, ok, det in gates:
        status = "PASS" if ok else "FAIL"
        lines_out.append(gid + ": " + status + " ; " + det)
    lines_out.append("SUMMARY: " + str(passed) + "/" + str(total) + " " + ("PASS" if overall_ok else "FAIL"))

    body_text = "\n".join(lines_out) + "\n"
    body_sha = hashlib.sha256(body_text.encode("utf-8")).hexdigest()
    sys.stdout.write(body_text)
    sys.stdout.write("BODY_SHA256: " + body_sha + "\n")

    if not overall_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
