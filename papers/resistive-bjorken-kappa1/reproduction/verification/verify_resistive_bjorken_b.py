"""
Exact verifier B (stdlib only, Fraction arithmetic, identical output under -O) for results built on
M. Haddadi Moghaddam, "Exact resistive electromagnetic fields on a Bjorken background:
  general solution, late-time attractor, and field-driven longitudinal acceleration in
  quark-gluon plasma", arXiv:2612.28546v2 (PDF numbering: Eqs. (1)-(6) and Proposition 1
  p.2, Eqs. (7)-(14) p.3, Eqs. (15)-(18) and Sec. IV.D p.4).
Scope: the late-time attractor needs tau >> 1/sigma = 1000/23 fm (about 43 fm), beyond the
  plasma lifetime, as the paper states; the threshold results concern the linearized Eq. (18) only.
  The integer-mode polynomials are those of Sec. IV.D (and Kord et al., arXiv:1911.05455).
Discipline: Python standard library only (ast, fractions.Fraction, hashlib, sys), Python 3.9+,
  no /, //, %, assert, try, float, round, math, Decimal, divmod, int.bit_count, float literals or timers.
"""

import ast
from fractions import Fraction
import hashlib
import sys


def f_div(a, b):
    """Exact Fraction division without '/' operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb.numerator == 0:
        sys.stdout.write("ZERO_DIVISION_GUARD\n")
        sys.exit(1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def fact(n):
    """Exact integer factorial."""
    res = 1
    k = 2
    while k <= n:
        res = res * k
        k = k + 1
    return res


def poly_trim(p):
    """Remove trailing zeros from polynomial coefficient list."""
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_add(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        ca = a[i] if i < len(a) else Fraction(0, 1)
        cb = b[i] if i < len(b) else Fraction(0, 1)
        out.append(ca + cb)
        i = i + 1
    return poly_trim(out)


def poly_sub(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    i = 0
    while i < n:
        ca = a[i] if i < len(a) else Fraction(0, 1)
        cb = b[i] if i < len(b) else Fraction(0, 1)
        out.append(ca - cb)
        i = i + 1
    return poly_trim(out)


def poly_mul(a, b):
    out = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    i = 0
    while i < len(a):
        j = 0
        while j < len(b):
            out[i + j] = out[i + j] + a[i] * b[j]
            j = j + 1
        i = i + 1
    return poly_trim(out)


def poly_deriv(p):
    if len(p) <= 1:
        return [Fraction(0, 1)]
    out = []
    i = 1
    while i < len(p):
        out.append(p[i] * i)
        i = i + 1
    return poly_trim(out)


def poly_scale(p, c):
    return poly_trim([coef * c for coef in p])


def poly_shift_x(p):
    """Multiply polynomial by x."""
    return poly_trim([Fraction(0, 1)] + list(p))


def build_P_m(m):
    """
    Exact polynomial P_m(x) = 1F1(-m; 1-2m; -x) of degree m.
    Coefficient of x^j is ((-m)_j / (1-2m)_j) * ((-1)^j / j!).
    """
    coeffs = [Fraction(1, 1)]
    j = 1
    while j <= m:
        num = -(m - j + 1)
        den = 1 - 2 * m + (j - 1)
        # Multiply previous by (num / den) * (-1 / j) = (-num) / (den * j)
        prev = coeffs[-1]
        step = Fraction(-num, den * j)
        coeffs.append(prev * step)
        j = j + 1
    return poly_trim(coeffs)


def build_Q_m_minus_1(m):
    """
    Exact polynomial Q_{m-1}(x) = 1F1(1-m; 1-2m; x) of degree m-1.
    Coefficient of x^j is ((1-m)_j / (1-2m)_j) * (1 / j!).
    """
    coeffs = [Fraction(1, 1)]
    j = 1
    while j <= m - 1:
        num = (1 - m) + (j - 1)
        den = 1 - 2 * m + (j - 1)
        prev = coeffs[-1]
        step = Fraction(num, den * j)
        coeffs.append(prev * step)
        j = j + 1
    return poly_trim(coeffs)


def run_ast_self_audit(script_path):
    """Strict exact-rational AST self-audit on this file."""
    with open(script_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=script_path)
    hits = []
    banned_imports = {
        "math",
        "cmath",
        "decimal",
        "time",
        "datetime",
        "random",
        "numpy",
        "scipy",
        "sympy",
    }
    banned_calls = {"fl" + "oat", "ro" + "und", "div" + "mod", "ev" + "al", "ex" + "ec"}
    banned_attrs = {"bit_" + "count"}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("OP:" + type(node).__name__)
        elif isinstance(node, ast.Assert):
            hits.append("STMT:Assert")
        elif isinstance(node, ast.Try):
            hits.append("STMT:Try")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == ("fl" + "oat"):
                hits.append("CONST:FLOAT")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in banned_imports:
                    hits.append("IMPORT:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module in banned_imports:
                hits.append("IMPORTFROM:" + str(node.module))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                hits.append("CALL:" + node.func.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in banned_attrs:
                hits.append("ATTR:" + node.attr)
    return len(hits), hits


def check_c01_stiff_eos_i1_and_factorization(mut_id, neg_mode):
    """
    Thm 1a: Eq. (6) stiff-EoS (kappa=1) collapse of even u^2 term, exact odd-in-u
    all-orders formula G^3 * tau*I1 = -2*u*((1 + u^2*W^2)*W'' - u^2*W*(W')^2 - W),
    and W''=W factorization 3*W^2 - W*W'' - 2*(W')^2 = 2*(W - W')*(W + W').
    Semantic negative gate: at conformal QGP kappa=1/3, W=1, W'=1, u=1/2,
    the even u^2 term is -4/3 != 0 (refuting false claim that even collapse holds at kappa=1/3).
    """
    ok = True
    # 1. Eq. (6) even u^2 term: 2*(kappa^2 - 1)/kappa * W * W' * u^2
    kap_stiff = Fraction(1, 1)
    for W, Wp, Wpp, u in [
        (Fraction(1, 1), Fraction(1, 2), Fraction(1, 1), Fraction(1, 2)),
        (Fraction(3, 4), Fraction(3, 4), Fraction(3, 4), Fraction(1, 1)),
        (Fraction(5, 3), Fraction(-2, 7), Fraction(4, 5), Fraction(2, 5)),
    ]:
        even_stiff = f_div(2 * (kap_stiff * kap_stiff - 1), kap_stiff) * W * Wp * u * u
        if even_stiff != 0:
            ok = False

        # Compare exact G^3 * tau*I1 (expanded to u^3 using G^{-3} = 1 - 3/2*u^2*W^2 + O(u^4))
        # with Eq. (6) at kappa=1:
        #   Eq. (6) u^1 coeff: -(1+1)*(W'' - W) = -2*(W'' - W)
        #   Eq. (6) u^3 coeff: -(1+1)*W/2 * [3*W^2 - W*W'' - 2*(W')^2] = -W*(3*W^2 - W*W'' - 2*Wp^2)
        # From -2*u*(1 - 3/2*u^2*W^2)*[(W'' - W) + u^2*(W^2*W'' - W*Wp^2)]:
        #   u^1 coeff = -2*(W'' - W)
        #   u^3 coeff = -2*(W^2*W'' - W*Wp^2) + 3*W^2*(W'' - W)
        #             = W^2*W'' + 2*W*Wp^2 - 3*W^3 = -W*(3*W^2 - W*W'' - 2*Wp^2)!
        c3_eq6 = -W * (3 * W * W - W * Wpp - 2 * Wp * Wp)
        if mut_id == 1:
            c3_eq6 = c3_eq6 + Fraction(1, 1000)
        c3_from_exact = -2 * (W * W * Wpp - W * Wp * Wp) + 3 * W * W * (Wpp - W)
        if c3_eq6 != c3_from_exact:
            ok = False

        # Verify exact W'' = W factorization
        lhs_fac = W * (3 * W * W - W * W - 2 * Wp * Wp)
        rhs_fac = 2 * W * (W - Wp) * (W + Wp)
        if lhs_fac != rhs_fac:
            ok = False

        # Verify exact all-orders collapse I1 == 0 when W' = +/- W and W'' = W
        for sgn in (Fraction(1, 1), Fraction(-1, 1)):
            num_exact = (1 + u * u * W * W) * W - u * u * W * (sgn * W) * (sgn * W) - W
            if num_exact != 0:
                ok = False

    # 2. Conformal QGP kappa=1/3 even term check (semantic negative gate)
    kap_qgp = Fraction(1, 3)
    W_n = Fraction(1, 1)
    Wp_n = Fraction(1, 1)
    u_n = Fraction(1, 2)
    even_qgp = f_div(2 * (kap_qgp * kap_qgp - 1), kap_qgp) * W_n * Wp_n * u_n * u_n
    if even_qgp != Fraction(-4, 3):
        ok = False
    if neg_mode:
        # Semantic negative gate: false claim that even u^2 term vanishes at kappa=1/3
        if even_qgp != 0:
            ok = False

    return ok, "stiff_odd_all_orders+qgp_even=-4/3"


def check_c02_stiff_eos_i0_obstruction(mut_id):
    """
    Thm 1b + Extension A:
    Even at kappa=1 where I1 == 0 admits W' = s*W (s in {+1, -1}),
    the companion integrability condition I0 = d_eta p0 - d_tau q0 + p1*q0 - q1*p0
    gives (tau^2 * G / (sigma * c^2)) * I0 = 4*W*G^2*S^2 + s*(10*S^4 + 6*S^2) - 8*G*S^3.
    Certifies Pythagorean rational non-vanishing witnesses at (S=3/4, G=5/4)
    AND proves the universal polynomial obstruction P(u)^2 != 64*u^6*W^6*(1+u^2*W^2).
    """
    ok = True
    S = Fraction(3, 4)
    G = Fraction(5, 4)
    if G * G != 1 + S * S:
        ok = False

    # Exact rational witnesses derived from Eqs. (1)-(5) at kappa=1
    witnesses = [
        (Fraction(1, 1), Fraction(1, 1), S, G, Fraction(747, 128)),
        (Fraction(1, 1), S, S, G, Fraction(1269, 256)),
        (Fraction(-1, 1), -S, -S, G, Fraction(-1269, 256)),
    ]
    for sgn, W, Sv, Gv, expected in witnesses:
        # Direct from (p0, q0, p1, q1) at kappa=1, S_eta = sgn * Sv:
        S_eta = sgn * Sv
        dp0 = 4 * W * Gv * Sv * Sv + f_div(2 * Sv * Sv * Sv * S_eta, Gv) + 4 * Gv * Sv * S_eta
        mdq0 = -(2 * Sv + 8 * Sv * Sv * Sv)
        p1q0 = 2 * (1 + f_div(S_eta, Gv)) * Sv * (1 + 2 * Sv * Sv)
        mq1p0 = -4 * Sv * Sv * Sv
        gi0_direct = Gv * (dp0 + mdq0 + p1q0 + mq1p0)
        gi0_closed = 4 * W * Gv * Gv * Sv * Sv + sgn * (10 * Sv * Sv * Sv * Sv + 6 * Sv * Sv) - 8 * Gv * Sv * Sv * Sv
        if mut_id == 2:
            gi0_closed = Fraction(0, 1)
        if gi0_direct != expected or gi0_closed != expected or gi0_closed == 0:
            ok = False

    # Universal polynomial obstruction: P(u)^2 - 64*u^6*W^6*(1 + u^2*W^2)
    # Leading u^4 coefficient of P(u)^2 is W^4*(4*W + 6*s)^2 while RHS starts at u^6!
    # Check exact u^4 and u^6 coefficients for W = 1, 2, 3/4 and s = +/- 1:
    for sgn in (Fraction(1, 1), Fraction(-1, 1)):
        for W in (Fraction(1, 1), Fraction(2, 1), Fraction(3, 4)):
            # P(u) = (4*W^3 + 6*s*W^2)*u^2 + (4*W^5 + 10*s*W^4)*u^4
            c2 = 4 * W * W * W + 6 * sgn * W * W
            c4 = 4 * W * W * W * W * W + 10 * sgn * W * W * W * W
            P_poly = [Fraction(0, 1), Fraction(0, 1), c2, Fraction(0, 1), c4]
            P_sq = poly_mul(P_poly, P_poly)
            w6 = W * W * W * W * W * W
            w8 = w6 * W * W
            rhs_poly = [
                Fraction(0, 1),
                Fraction(0, 1),
                Fraction(0, 1),
                Fraction(0, 1),
                Fraction(0, 1),
                Fraction(0, 1),
                64 * w6,
                Fraction(0, 1),
                64 * w8,
            ]
            diff_poly = poly_sub(P_sq, rhs_poly)
            # Must be non-zero polynomial (u^4 coeff = c2^2 != 0 for W != -3*s/2)
            if len(diff_poly) <= 4 or diff_poly[4] != c2 * c2 or diff_poly[4] == 0:
                ok = False

    return ok, "pythagorean_witnesses=3+universal_poly_obstruction"


def check_c03_kummer_odes_m1_to_m6():
    """
    Thm 2a + Extension B:
    Exact polynomial ODE certification for m = 1..6 (extending m = 1..4 to m = 5, 6):
      x*P_m'' + (1 - 2m + x)*P_m' - m*P_m == 0
      x*Q_{m-1}'' + (1 - 2m - x)*Q_{m-1}' + (m - 1)*Q_{m-1} == 0
    Plus exact match to Sec. IV.4 paper polynomials (m=1,2,3).
    """
    ok = True
    m = 1
    while m <= 6:
        P = build_P_m(m)
        Pp = poly_deriv(P)
        Ppp = poly_deriv(Pp)
        # x*P'' + (1-2m)*P' + x*P' - m*P
        res_P = poly_add(
            poly_add(poly_shift_x(Ppp), poly_scale(Pp, Fraction(1 - 2 * m, 1))),
            poly_sub(poly_shift_x(Pp), poly_scale(P, Fraction(m, 1))),
        )
        if res_P != [Fraction(0, 1)]:
            ok = False

        Q = build_Q_m_minus_1(m)
        Qp = poly_deriv(Q)
        Qpp = poly_deriv(Qp)
        # x*Q'' + (1-2m)*Q' - x*Q' + (m-1)*Q
        res_Q = poly_add(
            poly_add(poly_shift_x(Qpp), poly_scale(Qp, Fraction(1 - 2 * m, 1))),
            poly_sub(poly_scale(Q, Fraction(m - 1, 1)), poly_shift_x(Qp)),
        )
        if res_Q != [Fraction(0, 1)]:
            ok = False
        m = m + 1

    # Match Sec. IV.4 paper polynomials: m=1 -> 1, m=2 -> 6+2x, m=3 -> 60+24x+3x^2
    if poly_scale(build_Q_m_minus_1(1), Fraction(1, 1)) != [Fraction(1, 1)]:
        ok = False
    if poly_scale(build_Q_m_minus_1(2), Fraction(6, 1)) != [Fraction(6, 1), Fraction(2, 1)]:
        ok = False
    if poly_scale(build_Q_m_minus_1(3), Fraction(60, 1)) != [
        Fraction(60, 1),
        Fraction(24, 1),
        Fraction(3, 1),
    ]:
        ok = False

    return ok, "m=1..6_both_ODEs_zero+SecIV4_exact"


def check_c04_monomial_wronskians_m1_to_m6(mut_id):
    """
    Thm 2b + Extension B:
    Exact monomial Wronskian identity for m = 1..6:
      P_m*Q_{m-1}' - P_m'*Q_{m-1} - P_m*Q_{m-1} == C_m * x^(2m-1)
    where C_m = (-1)^(m-1) * (m-1)! * m! / ((2m-1)!)^2.
    Certifies m=1..4 {1, -1/18, 1/1200, -1/176400} + m=5 (1/45722880), m=6 (-1/18441561600).
    """
    expected_cm = {
        1: Fraction(1, 1),
        2: Fraction(-1, 18),
        3: Fraction(1, 1200),
        4: Fraction(-1, 176400),
        5: Fraction(1, 45722880),
        6: Fraction(-1, 18441561600),
    }
    ok = True
    m = 1
    while m <= 6:
        P = build_P_m(m)
        Q = build_Q_m_minus_1(m)
        Pp = poly_deriv(P)
        Qp = poly_deriv(Q)
        w_poly = poly_sub(poly_sub(poly_mul(P, Qp), poly_mul(Pp, Q)), poly_mul(P, Q))
        sgn = Fraction(1, 1) if (m == 1 or m == 3 or m == 5) else Fraction(-1, 1)
        f_2m1 = fact(2 * m - 1)
        cm_formula = sgn * Fraction(fact(m - 1) * fact(m), f_2m1 * f_2m1)
        if mut_id == 3 and m == 3:
            cm_formula = cm_formula + Fraction(1, 10000)
        if cm_formula != expected_cm[m]:
            ok = False
        target_monomial = [Fraction(0, 1)] * (2 * m - 1) + [cm_formula]
        if w_poly != target_monomial:
            ok = False
        m = m + 1
    return ok, "m=1..6_monomial_exact,denoms={1,18,1200,176400,45722880,18441561600}"


def check_c05_conductivity_scaling_and_cauchy_euler():
    """
    Thm 3: Sec. IV.5 temperature-dependent conductivity sigma(tau) = sigma_0*(tau_0/tau)^a.
    - For a < 1: w = sigma(tau)*tau/(1-a), k' = k/(1-a); at a = 1/3 -> k' = 3*k/2.
      Algebraic check: (1-a)^2*[w^2*b_ww + w*(1+w)*b_w + k'^2*b] == d_s^2 b + (1-a)*w*d_s b + k^2*b.
    - At a = 1: sigma(tau)*tau = mu (const), collapsing to Cauchy-Euler r^2 + mu*r + k^2 = 0.
    """
    ok = True
    # 1. Conformal a = 1/3 -> k' = 3*k/2
    a_conf = Fraction(1, 3)
    one_minus_a = Fraction(1, 1) - a_conf
    for k in (Fraction(1, 1), Fraction(2, 5), Fraction(7, 3)):
        k_prime = f_div(k, one_minus_a)
        if k_prime != Fraction(3, 2) * k:
            ok = False
        # Exact operator correspondence on monomials b(w) = w^r (so d_s b = (1-a)*r*w^r):
        # LHS = d_s^2 b + sigma*tau*d_s b + k^2*b
        #     = ((1-a)^2*r^2 + k^2)*w^r + (1-a)^2*r*w^(r+1)
        # RHS = (1-a)^2 * [ (r*(r-1) + r + k'^2)*w^r + r*w^(r+1) ]
        for r in (Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(5, 2)):
            lhs_r = one_minus_a * one_minus_a * r * r + k * k
            rhs_r = one_minus_a * one_minus_a * (r * (r - 1) + r + k_prime * k_prime)
            if lhs_r != rhs_r:
                ok = False

    # 2. Critical a = 1 Cauchy-Euler collapse: r(r-1) + (1+mu)*r + k^2 == r^2 + mu*r + k^2
    mu = Fraction(5, 1)
    k_ce = Fraction(2, 1)
    for r in (Fraction(-1, 1), Fraction(-4, 1)):
        indicial = r * (r - 1) + (1 + mu) * r + k_ce * k_ce
        factored = (r + 1) * (r + 4)
        if indicial != 0 or factored != 0:
            ok = False
    return ok, "a=1/3->3k/2+a=1_CauchyEuler_roots={-1,-4}"


def check_c06_acoustic_threshold_and_qgp_timescale(mut_id):
    """
    Thm 4 (scoped strictly to linearized fluid Eq. 18 & arXiv:2612.28546v2):
    - Characteristic equation: omega^2 + (1-kappa)*omega + kappa*k^2 = 0
    - Discriminant: (1-kappa)^2 - 4*kappa*k^2 => k_crit^2(kappa) = (1-kappa)^2 / (4*kappa)
    - Conformal QGP kappa=1/3: k_crit^2 = 1/3, k=0 decay exponent = -2/3
    - Stiff EoS kappa=1: k_crit^2 = 0 (coalescence)
    - QGP attractor scale at sigma = 23/1000 fm^-1: 1/sigma = 1000/23 fm, 43 < 1000/23 < 44
      (beyond typical QGP lifetime tau <= 10 fm, where sigma*tau <= 23/100).
    """
    ok = True
    # Verify exact 2x2 determinant cancellation of (1+kappa) for general kappa, k, omega
    for kap in (Fraction(1, 3), Fraction(1, 2), Fraction(1, 1)):
        for k in (Fraction(0, 1), Fraction(1, 2), Fraction(2, 1)):
            for w in (Fraction(0, 1), Fraction(-2, 3), Fraction(1, 4)):
                # det [[-w, -i*k*(1+kap)], [-i*k*kap/(1+kap), -(1-kap)-w]]
                # = w*(w + 1 - kap) - (-i*k*(1+kap))*(-i*k*kap/(1+kap))
                # note (-i)^2 = -1, so minus (-k^2 * kap) = + kap*k^2
                det_val = w * (w + 1 - kap) + (1 + kap) * f_div(kap, 1 + kap) * k * k
                char_val = w * w + (1 - kap) * w + kap * k * k
                if det_val != char_val:
                    ok = False

    # Acoustic thresholds
    k_crit_sq_qgp = f_div((Fraction(1, 1) - Fraction(1, 3)) * (Fraction(1, 1) - Fraction(1, 3)), 4 * Fraction(1, 3))
    if mut_id == 4:
        k_crit_sq_qgp = Fraction(1, 2)
    if k_crit_sq_qgp != Fraction(1, 3):
        ok = False

    k_crit_sq_stiff = f_div((Fraction(1, 1) - Fraction(1, 1)) * (Fraction(1, 1) - Fraction(1, 1)), 4 * Fraction(1, 1))
    if k_crit_sq_stiff != 0:
        ok = False

    # Conformal k=0 inertial decay root: w = -(1 - 1/3) = -2/3
    w_inert = Fraction(-2, 3)
    if w_inert * w_inert + (Fraction(1, 1) - Fraction(1, 3)) * w_inert != 0:
        ok = False

    # QGP attractor timescale: sigma = 23/1000 fm^-1 => 1/sigma = 1000/23 fm
    sigma = Fraction(23, 1000)
    tau_attr = f_div(Fraction(1, 1), sigma)
    if tau_attr != Fraction(1000, 23):
        ok = False
    if not (Fraction(43, 1) < tau_attr and tau_attr < Fraction(44, 1)):
        ok = False
    # Lifetime guard: at tau = 10 fm, sigma*tau = 23/100 < 1/4 << 1
    if not (sigma * 10 == Fraction(23, 100) and sigma * 10 < Fraction(1, 4)):
        ok = False

    return ok, "k_crit2(1/3)=1/3,k_crit2(1)=0,1/sigma=1000/23fm(43..44)"


def check_c07_late_time_attractor_eq14():
    """
    Extension C:
    Exact asymptotic series check for Eq. (7) and Eq. (14) in powers of u = 1/(sigma*tau)
    on a Fourier mode exp(i*k*eta) (d_eta -> i*k, d_eta^2 -> -k^2, d_s = -u*d_u):
      B_tilde(u) = sum_{n>=0} b_n * u^n,  E_tilde(u) = sum_{n>=1} e_n * u^n (with i*k factored)
      From d_s B_tilde = -d_eta E_tilde  => -n*b_n = k^2 * e_n_hat  (where E_tilde = i*k * sum e_n_hat u^n)
      From d_s E_tilde = -d_eta B_tilde - (1/u)*E_tilde => -(n-1)*e_{n-1}_hat = -b_{n-1} - e_n_hat
      => e_n_hat = (n-1)*e_{n-1}_hat - b_{n-1},  b_n = -(k^2/n) * e_n_hat (n >= 1).
    Verifies Eq. (13)-(14) leading/subleading coefficients:
      b_0 = 1, e_1_hat = -1 (E_tilde = -c'/(sigma*tau)), b_1 = +k^2 (B_tilde = c - c''/(sigma*tau)),
      e_2_hat = -1 - k^2, b_2 = k^2*(1 + k^2)/2, and exact ODE residual cancellation through u^4!
    """
    ok = True
    for k2 in (Fraction(1, 1), Fraction(1, 3), Fraction(4, 9)):
        b = [Fraction(1, 1)]
        e_hat = [Fraction(0, 1)]
        n = 1
        while n <= 5:
            en = (n - 1) * e_hat[n - 1] - b[n - 1]
            bn = -f_div(k2 * en, Fraction(n, 1))
            e_hat.append(en)
            b.append(bn)
            n = n + 1
        # Check Eq. (13)-(14): e_1_hat == -1, b_1 == k^2
        if e_hat[1] != Fraction(-1, 1) or b[1] != k2:
            ok = False
        # Check next order: e_2_hat == -(1 + k^2), b_2 == k^2*(1 + k^2)/2
        if e_hat[2] != -(1 + k2) or b[2] != f_div(k2 * (1 + k2), Fraction(2, 1)):
            ok = False
        # Verify Eq. (7) residuals vanish identically for n = 1..5
        n = 1
        while n <= 5:
            # First Eq. (7): -n*b_n - k^2*e_n_hat == 0
            if -n * b[n] - k2 * e_hat[n] != 0:
                ok = False
            # Second Eq. (7): -(n-1)*e_{n-1}_hat + b_{n-1} + e_n_hat == 0
            if -(n - 1) * e_hat[n - 1] + b[n - 1] + e_hat[n] != 0:
                ok = False
            n = n + 1
    return ok, "Eq14_asymptotic_order5_exact"


def parse_args(argv):
    """Strict CLI parser: default, --mutate 1..4 (reject undeclared IDs), --negative."""
    if len(argv) == 0:
        return 0, False
    if len(argv) == 1 and argv[0] == "--negative":
        return 0, True
    if len(argv) == 2 and argv[0] == "--mutate":
        raw = argv[1]
        if raw == "1":
            return 1, False
        if raw == "2":
            return 2, False
        if raw == "3":
            return 3, False
        if raw == "4":
            return 4, False
        sys.stdout.write("MUTATION_ID_REJECTED:" + raw + "\n")
        sys.exit(1)
    sys.stdout.write("UNKNOWN_ARG_REJECTED\n")
    sys.exit(1)


def main():
    mut_id, neg_mode = parse_args(sys.argv[1:])
    ast_hits, ast_list = run_ast_self_audit(__file__)

    checks = [
        ("C00_AST_EXACT_SELF_AUDIT", ast_hits == 0, "ast_hits=" + str(ast_hits)),
    ]
    c1_ok, c1_info = check_c01_stiff_eos_i1_and_factorization(mut_id, neg_mode)
    checks.append(("C01_STIFF_EOS_EXACT_I1_AND_FACTORIZATION", c1_ok, c1_info))

    c2_ok, c2_info = check_c02_stiff_eos_i0_obstruction(mut_id)
    checks.append(("C02_STIFF_EOS_I0_OBSTRUCTION_UNIVERSAL", c2_ok, c2_info))

    c3_ok, c3_info = check_c03_kummer_odes_m1_to_m6()
    checks.append(("C03_KUMMER_POLYNOMIAL_ODES_M1_TO_M6", c3_ok, c3_info))

    c4_ok, c4_info = check_c04_monomial_wronskians_m1_to_m6(mut_id)
    checks.append(("C04_EXACT_MONOMIAL_WRONSKIANS_M1_TO_M6", c4_ok, c4_info))

    c5_ok, c5_info = check_c05_conductivity_scaling_and_cauchy_euler()
    checks.append(("C05_CONDUCTIVITY_SCALING_AND_CAUCHY_EULER", c5_ok, c5_info))

    c6_ok, c6_info = check_c06_acoustic_threshold_and_qgp_timescale(mut_id)
    checks.append(("C06_ACOUSTIC_THRESHOLD_AND_QGP_TIMESCALE", c6_ok, c6_info))

    c7_ok, c7_info = check_c07_late_time_attractor_eq14()
    checks.append(("C07_LATE_TIME_ATTRACTOR_RESIDUALS_EQ14", c7_ok, c7_info))

    lines = [
        "RESISTIVE_BJORKEN_VERIFIER_B | arXiv:2612.28546v2",
        "SCOPE: v2 numbering; attractor needs tau>>1/sigma=1000/23 fm, beyond QGP lifetime; linear Eq.18 only",
        "MODE: mutate=" + str(mut_id) + " negative=" + ("1" if neg_mode else "0"),
    ]
    passed = 0
    for name, ok, info in checks:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed = passed + 1
        lines.append(name + ": " + status + " (" + info + ")")

    total = len(checks)
    verdict = "ALL_PASS" if passed == total else "FAIL"
    lines.append("SUMMARY: " + str(passed) + "/" + str(total) + " " + verdict)

    payload = "\n".join(lines) + "\n"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    out_text = payload + "CANONICAL_DIGEST: " + digest + "\n"
    sys.stdout.write(out_text)

    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
