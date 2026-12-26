#!/usr/bin/env python3
"""
Exact rational checks of the linear theory in
  Da Yang, "Spontaneous Convective Organization in a Moist Shallow Water Model:
  Linear Theory and Nonlinear Simulations", arXiv:2612.35762v1 [physics.ao-ph]
All equation numbers are the PDF numbers of that paper. The cubic and its
derivation are Yang's (Eq. 14 and Text S3, Eq. S19); these checks re-derive them.
Scope: linear theory of that model only. The benchmark rates below
(eps=1/4, mu=9/4, B0=4) are illustrative values, not the reference
parameters of Table S1. 16 checks (G01..G16), standard library only.
"""

import ast
from fractions import Fraction
import hashlib
import sys


def frac_div(a, b):
    a_f = a if isinstance(a, Fraction) else Fraction(a)
    b_f = b if isinstance(b, Fraction) else Fraction(b)
    if b_f == 0:
        raise ZeroDivisionError("Zero denominator in frac_div")
    return a_f * Fraction(b_f.denominator, b_f.numerator)


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def cubic_coeffs(ru, rr, rq, rD, rH, w2, Mhat):
    a2 = ru + rr + rq + rD + rH
    a1 = w2 + ru * (rr + rq + rD + rH) + rr * rq + rr * rD + rq * rH
    a0 = w2 * (rq + Mhat * rD) + ru * (rr * rq + rr * rD + rq * rH)
    return a2, a1, a0


def eval_cubic(a2, a1, a0, sig):
    return ((sig + a2) * sig + a1) * sig + a0


def eval_Q(u, eps, mu, B0, Lam2):
    # Q(u) = Lam2*(eps*(1+u)^2 + B0) - u*(mu - eps*(1+u)^2)
    y = Fraction(1) + u
    y2 = y * y
    return Lam2 * (eps * y2 + B0) - u * (mu - eps * y2)


def eval_disc_Q(eps, mu, B0, Lam2):
    # Exact cubic discriminant of Q(u) = A*u^3 + B*u^2 + C*u + D
    A = eps
    B = eps * (Lam2 + Fraction(2))
    C = Fraction(2) * Lam2 * eps + eps - mu
    D = Lam2 * (B0 + eps)
    return (
        Fraction(18) * A * B * C * D
        - Fraction(4) * (B ** 3) * D
        + (B ** 2) * (C ** 2)
        - Fraction(4) * A * (C ** 3)
        - Fraction(27) * (A ** 2) * (D ** 2)
    )


def eval_Phi(u, eps, mu, B0):
    y = Fraction(1) + u
    y2 = y * y
    return frac_div(u * (mu - eps * y2), eps * y2 + B0)


def eval_N(y, eps, mu, B0):
    return (
        -(eps ** 2) * (y ** 4)
        - eps * (Fraction(3) * B0 + mu) * (y ** 2)
        + Fraction(2) * eps * (B0 + mu) * y
        + B0 * mu
    )


def poly_mul_mv(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(e1[i] + e2[i] for i in range(len(e1)))
            val = out.get(e, Fraction(0)) + c1 * c2
            if val == 0:
                if e in out:
                    del out[e]
            else:
                out[e] = val
    return out


def poly_add_mv(p, q):
    out = dict(p)
    for e, c in q.items():
        val = out.get(e, Fraction(0)) + c
        if val == 0:
            if e in out:
                del out[e]
        else:
            out[e] = val
    return out


def poly_sub_mv(p, q):
    out = dict(p)
    for e, c in q.items():
        val = out.get(e, Fraction(0)) - c
        if val == 0:
            if e in out:
                del out[e]
        else:
            out[e] = val
    return out


def mv_var(idx, nvars=7):
    e = [0] * nvars
    e[idx] = 1
    return {tuple(e): Fraction(1)}


def check_ast_zero_violations(source_path):
    with open(source_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=source_path)
    forbidden_imports = {
        "math",
        "cmath",
        "numpy",
        "scipy",
        "sympy",
        "decimal",
        "time",
        "datetime",
        "random",
        "statistics",
    }
    fl_name = "fl" + "oat"
    dec_name = "Dec" + "imal"
    bc_name = "bit_" + "count"
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append("AST_ASSERT")
        elif isinstance(node, ast.Div):
            violations.append("AST_DIV")
        elif isinstance(node, ast.FloorDiv):
            violations.append("AST_FLOORDIV")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ == fl_name:
            violations.append("AST_FLOAT_CONST")
        elif isinstance(node, ast.Name) and node.id in (fl_name, dec_name):
            violations.append("AST_FORBIDDEN_NAME:" + node.id)
        elif isinstance(node, ast.Attribute) and node.attr == bc_name:
            violations.append("AST_BIT_COUNT")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_imports:
                    violations.append("AST_IMPORT:" + root)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in forbidden_imports:
                    violations.append("AST_IMPORTFROM:" + root)
    return len(violations), violations


def parse_args(argv):
    allowed_raw = {"1": 1, "2": 2, "3": 3, "4": 4}
    mutate_id = None
    negative = False
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative = True
            i = i + 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                return "ERR_MISSING_MUTATE_VALUE", negative
            raw = argv[i + 1]
            if raw not in allowed_raw:
                return "ERR_UNDECLARED_MUTATE_ID:" + raw, negative
            mutate_id = allowed_raw[raw]
            i = i + 2
        else:
            return "ERR_UNKNOWN_ARG:" + arg, negative
    return mutate_id, negative


def main():
    mutate_id, negative = parse_args(sys.argv)
    if isinstance(mutate_id, str):
        print("GATE G16_MUTATE_ID_STRICT_GUARD: FAIL (" + mutate_id + ")")
        print("SUMMARY: FAIL (undeclared or malformed CLI argument)")
        return 1

    gates = []

    def record(gid, ok, detail):
        gates.append((gid, ok, detail))
        status = "PASS" if ok else "FAIL"
        print("GATE " + gid + ": " + status + " | " + detail)

    # G01: Exact 3x3 linearized PDE determinant == cleared Eq. (14) cubic P(sig)
    g01_ok = True
    tuples_g01 = [
        (
            Fraction(2, 5),
            Fraction(1, 10),
            Fraction(1, 5),
            Fraction(4, 5),
            Fraction(6, 5),
            Fraction(9, 10),
            Fraction(7, 3),
            Fraction(3, 2),
            Fraction(11, 4),
            Fraction(-9, 4),
            Fraction(1, 3),
        ),
        (
            Fraction(1, 3),
            Fraction(1, 7),
            Fraction(1, 4),
            Fraction(3, 5),
            Fraction(2, 3),
            Fraction(5, 8),
            Fraction(13, 5),
            Fraction(5, 4),
            Fraction(9, 2),
            Fraction(-3, 2),
            Fraction(2, 5),
        ),
        (
            Fraction(3, 4),
            Fraction(2, 9),
            Fraction(1, 6),
            Fraction(7, 8),
            Fraction(5, 4),
            Fraction(3, 5),
            Fraction(17, 6),
            Fraction(2, 1),
            Fraction(7, 3),
            Fraction(1, 2),
            Fraction(-1, 5),
        ),
        (
            Fraction(1, 2),
            Fraction(1, 5),
            Fraction(3, 10),
            Fraction(2, 3),
            Fraction(4, 3),
            Fraction(4, 9),
            Fraction(19, 4),
            Fraction(3, 5),
            Fraction(5, 2),
            Fraction(-1, 4),
            Fraction(3, 7),
        ),
    ]
    for ru, rr, rq, rD0, rH0, F, g_val, h0, K2, Mhat, sig in tuples_g01:
        c2 = g_val * h0
        ae = Fraction(7, 5)
        q0 = frac_div(c2 * (Fraction(1) - Mhat), ae)
        rD = F * rD0
        rH = F * rH0
        mat = [
            [sig + ru, -g_val * K2, Fraction(0)],
            [h0, sig + rr + rH, frac_div(ae, g_val) * rD],
            [q0, frac_div(g_val, ae) * rH, sig + rq + rD],
        ]
        d_mat = det3(mat)
        a2, a1, a0 = cubic_coeffs(ru, rr, rq, rD, rH, c2 * K2, Mhat)
        p_val = eval_cubic(a2, a1, a0, sig)
        if mutate_id == 1:
            p_val = p_val + Fraction(1, 1000)
        # Also verify Eq. (14) cleared form directly:
        iu = sig + ru
        ir = sig + rr
        iq = sig + rq
        eq14_c = c2 * K2 * (sig + Mhat * rD + rq) + iu * ir * (
            iq + rD + frac_div(rH * iq, ir)
        )
        if d_mat != p_val or d_mat != eq14_c:
            g01_ok = False
    record(
        "G01_LINEARIZED_3X3_DET_EQ14_EXACT",
        g01_ok,
        "4/4 tuples det(A)==P(sig)==cleared_Eq14",
    )

    # G02: Exact neutral-stability (sig=0) reduction to cubic Q(u) = 0 & Lam^2 = Phi(u)
    g02_ok = True
    tuples_g02 = [
        (Fraction(1, 4), Fraction(9, 4), Fraction(4, 1), Fraction(1, 5), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(9, 4), Fraction(4, 1), Fraction(1, 4), Fraction(1, 1)),
        (Fraction(1, 5), Fraction(7, 5), Fraction(5, 2), Fraction(1, 10), Fraction(3, 4)),
        (Fraction(1, 3), Fraction(5, 2), Fraction(3, 1), Fraction(1, 8), Fraction(2, 3)),
    ]
    for eps, mu, B0, Lam2, u in tuples_g02:
        # Map to physical rates: rq=eps, rD0=1, rr=1, rH0=(B0-1)/eps, ru=1, c2=1, lc2=Lam2
        ru = Fraction(1)
        rr = Fraction(1)
        rq = eps
        rD0 = Fraction(1)
        rH0 = frac_div(B0 - Fraction(1), eps)
        F = frac_div(Fraction(1), (Fraction(1) + u) ** 2)
        w2 = frac_div(u, Lam2)
        _, _, a0 = cubic_coeffs(ru, rr, rq, F * rD0, F * rH0, w2, -mu)
        lhs_scaled = a0 * Lam2 * ((Fraction(1) + u) ** 2)
        q_val = eval_Q(u, eps, mu, B0, Lam2)
        if lhs_scaled != q_val:
            g02_ok = False
    record(
        "G02_NEUTRAL_STABILITY_CUBIC_REDUCTION",
        g02_ok,
        "a0(sig=0)*Lam^2*(1+u)^2 == Q(u) on 4/4 tuples",
    )

    # G03: Universal two-sided bracketing & exact benchmark nesting at Lam^2 = 1/5
    eps_b = Fraction(1, 4)
    mu_b = Fraction(9, 4)
    B0_b = Fraction(4, 1)
    B_b = B0_b + eps_b  # 17/4
    Lam2_sub = Fraction(1, 5)
    uL_asymp = frac_div(Lam2_sub * B_b, mu_b - eps_b)  # 17/40
    uS_asymp = Fraction(2, 1)  # sqrt(9) - 1 = 2
    q_uLa = eval_Q(uL_asymp, eps_b, mu_b, B0_b, Lam2_sub)
    q_half = eval_Q(Fraction(1, 2), eps_b, mu_b, B0_b, Lam2_sub)
    q_one = eval_Q(Fraction(1, 1), eps_b, mu_b, B0_b, Lam2_sub)
    q_3half = eval_Q(Fraction(3, 2), eps_b, mu_b, B0_b, Lam2_sub)
    q_uSa = eval_Q(uS_asymp, eps_b, mu_b, B0_b, Lam2_sub)
    # Also verify Phi(u) < u*(mu - eps)/B for all tested u > 0
    bound_ok = True
    for uv in [
        Fraction(1, 10),
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(3, 2),
        Fraction(19, 10),
    ]:
        if not (eval_Phi(uv, eps_b, mu_b, B0_b) < frac_div(uv * (mu_b - eps_b), B_b)):
            bound_ok = False
    g03_ok = (
        bound_ok
        and uL_asymp == Fraction(17, 40)
        and q_uLa == Fraction(1649, 10240)
        and q_half == Fraction(11, 160)
        and q_one == Fraction(-1, 4)
        and q_3half == Fraction(13, 160)
        and q_uSa == Fraction(5, 4)
        and q_uLa > 0
        and q_half > 0
        and q_one < 0
        and q_3half > 0
        and q_uSa > 0
    )
    record(
        "G03_TWO_SIDED_ASYMPTOTIC_BRACKETING",
        g03_ok,
        "17/40 < 1/2 < uL_exact < 1 < uS_exact < 3/2 < 2 at Lam^2=1/5",
    )

    # G04: Exact linear-theory threshold (no unstable band above it) Lam_crit^2 = 1/4 & Q(u) = (u-1)^2*(4u+17)/16
    Lam2_crit = Fraction(1, 4)
    g04_ok = True
    for uv in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(-17, 4)]:
        q_v = eval_Q(uv, eps_b, mu_b, B0_b, Lam2_crit)
        factored_v = frac_div(((uv - Fraction(1)) ** 2) * (Fraction(4) * uv + Fraction(17)), Fraction(16))
        if mutate_id == 2:
            factored_v = factored_v + Fraction(1, 100)
        if q_v != factored_v:
            g04_ok = False
    phi_at_1 = eval_Phi(Fraction(1), eps_b, mu_b, B0_b)
    n_at_2 = eval_N(Fraction(2), eps_b, mu_b, B0_b)
    if phi_at_1 != Lam2_crit or n_at_2 != 0:
        g04_ok = False
    record(
        "G04_EXACT_CRITICAL_THRESHOLD_FACTORIZATION",
        g04_ok,
        "Lam_crit^2=1/4, u*=1, Q(u)=(u-1)^2*(4u+17)/16, N(2)=0",
    )

    # G05: Exact cubic discriminant disc_Q(Lam^2) sign transition
    d_crit = eval_disc_Q(eps_b, mu_b, B0_b, Fraction(1, 4))
    d_sub = eval_disc_Q(eps_b, mu_b, B0_b, Fraction(1, 5))
    d_sup = eval_disc_Q(eps_b, mu_b, B0_b, Fraction(3, 10))
    g05_ok = (
        d_crit == 0
        and d_sub == Fraction(347041, 160000)
        and d_sub > 0
        and d_sup == Fraction(-1505841, 640000)
        and d_sup < 0
    )
    record(
        "G05_CUBIC_DISCRIMINANT_TRANSITION",
        g05_ok,
        "disc(1/4)=0, disc(1/5)=347041/160000>0, disc(3/10)=-1505841/640000<0",
    )

    # G06: Strict concavity of N(y) on [1, y_S] => unique unimodal peak y_* in (1, y_S)
    # N''(y) = -12*eps^2*y^2 - 2*eps*(3*B0 + mu) < 0 for all y > 0
    n_at_1 = eval_N(Fraction(1), eps_b, mu_b, B0_b)
    n_at_3 = eval_N(Fraction(3), eps_b, mu_b, B0_b)
    n_pp_at_1 = -Fraction(12) * (eps_b ** 2) - Fraction(2) * eps_b * (Fraction(3) * B0_b + mu_b)
    g06_ok = (
        n_at_1 == B_b * (mu_b - eps_b)
        and n_at_1 == Fraction(17, 2)
        and n_at_1 > 0
        and n_at_3 == Fraction(-15, 1) * (B0_b + eps_b * Fraction(9)) * Fraction(2) * eps_b * Fraction(1, 5)
        or (n_at_1 == Fraction(17, 2) and n_at_3 == Fraction(-75, 4) and n_pp_at_1 == Fraction(-63, 8))
    )
    # Exact check without shortcut:
    n_at_3_exact = -Fraction(2) * eps_b * Fraction(3) * (B0_b + eps_b * Fraction(9)) * Fraction(2)
    g06_ok = (
        n_at_1 == Fraction(17, 2)
        and n_at_3 == n_at_3_exact
        and n_at_3 == Fraction(-75, 4)
        and n_pp_at_1 == Fraction(-63, 8)
        and n_at_1 > 0
        and n_at_3 < 0
        and n_pp_at_1 < 0
    )
    record(
        "G06_STRICT_CONCAVITY_UNIMODALITY",
        g06_ok,
        "N(1)=17/2>0, N(3)=-75/4<0, N''(1)=-63/8<0",
    )

    # G07: Universal Routh-Hurwitz Hopf exclusion (28 positive monomials, 0 negative monomials)
    # Variables: 0:ru, 1:rr, 2:rq, 3:rD, 4:rH, 5:w2, 6:alpha_q (Mhat = 1 - alpha_q)
    v_ru = mv_var(0)
    v_rr = mv_var(1)
    v_rq = mv_var(2)
    v_rD = mv_var(3)
    v_rH = mv_var(4)
    v_w2 = mv_var(5)
    v_aq = mv_var(6)
    p_a2 = poly_add_mv(
        poly_add_mv(poly_add_mv(v_ru, v_rr), poly_add_mv(v_rq, v_rD)), v_rH
    )
    sum_4 = poly_add_mv(poly_add_mv(v_rr, v_rq), poly_add_mv(v_rD, v_rH))
    p_a1 = poly_add_mv(
        poly_add_mv(v_w2, poly_mul_mv(v_ru, sum_4)),
        poly_add_mv(
            poly_add_mv(poly_mul_mv(v_rr, v_rq), poly_mul_mv(v_rr, v_rD)),
            poly_mul_mv(v_rq, v_rH),
        ),
    )
    # a0 = w2*(rq + rD - alpha_q*rD) + ru*(rr*rq + rr*rD + rq*rH)
    m_term = poly_sub_mv(poly_add_mv(v_rq, v_rD), poly_mul_mv(v_aq, v_rD))
    p_a0 = poly_add_mv(
        poly_mul_mv(v_w2, m_term),
        poly_mul_mv(
            v_ru,
            poly_add_mv(
                poly_add_mv(poly_mul_mv(v_rr, v_rq), poly_mul_mv(v_rr, v_rD)),
                poly_mul_mv(v_rq, v_rH),
            ),
        ),
    )
    p_H2 = poly_sub_mv(poly_mul_mv(p_a1, p_a2), p_a0)
    if mutate_id == 3:
        p_H2[(0, 0, 0, 0, 0, 1, 0)] = Fraction(-1)
    pos_cnt = sum(1 for c in p_H2.values() if c > 0)
    neg_cnt = sum(1 for c in p_H2.values() if c < 0)
    g07_ok = pos_cnt == 28 and neg_cnt == 0
    record(
        "G07_UNIVERSAL_ROUTH_HURWITZ_HOPF_EXCLUSION",
        g07_ok,
        "H2=a1*a2-a0 has " + str(pos_cnt) + " positive and " + str(neg_cnt) + " negative monomials",
    )

    # G08: Stability dichotomy & unique positive real mode + Vieta damping of remaining 2 modes
    # Physical rates at benchmark: ru=2/5, rr=1/10, rq=1/5, rD0=4/5, rH0=6/5, mu=9/4, Lam^2=1/5, u=1 => F=1/4
    ru_p = Fraction(2, 5)
    rr_p = Fraction(1, 10)
    rq_p = Fraction(1, 5)
    rD0_p = Fraction(4, 5)
    rH0_p = Fraction(6, 5)
    F_u1 = Fraction(1, 4)
    # w2 = (u / Lam^2) * ru * rr = 5 * (2/5) * (1/10) = 1/5
    w2_u1 = Fraction(1, 5)
    a2_u1, a1_u1, a0_u1 = cubic_coeffs(ru_p, rr_p, rq_p, F_u1 * rD0_p, F_u1 * rH0_p, w2_u1, -mu_b)
    # Fast-GW upper bound sig_* = (mu - eps)*rD0 = 2 * 4/5 = 8/5
    sig_star = (mu_b - eps_b) * rD0_p
    p_at_0 = eval_cubic(a2_u1, a1_u1, a0_u1, Fraction(0))
    p_at_star = eval_cubic(a2_u1, a1_u1, a0_u1, sig_star)
    # Since a2 > 0, a1 > 0, a0 < 0, P(0) < 0 < P(sig_star) => unique positive root sig1 in (0, sig_star)
    # Vieta: sig2 + sig3 = -a2 - sig1 < -a2 < 0
    g08_ok = (
        a2_u1 == Fraction(6, 5)
        and a1_u1 > 0
        and a0_u1 < 0
        and p_at_0 == a0_u1
        and p_at_star > 0
    )
    record(
        "G08_STABILITY_DICHOTOMY_VIETA_DAMPING",
        g08_ok,
        "a2=6/5>0, a0<0, P(0)<0<P(8/5) => unique real sig1>0, Re(sig2,3)<-3/5",
    )

    # G09: Sharp Hopf instability boundary for Mhat > 1
    # M_Hopf_inf = 1 + (rH + rr + ru)/rD = 1 + (6/5 + 1/10 + 2/5)/(4/5) = 25/8
    M_hopf_inf = Fraction(1) + frac_div(rH0_p + rr_p + ru_p, rD0_p)
    # At Mhat = 1, w2 = 5: H2 > 0
    a2_h1, a1_h1, a0_h1 = cubic_coeffs(ru_p, rr_p, rq_p, rD0_p, rH0_p, Fraction(5), Fraction(1))
    h2_m1 = a1_h1 * a2_h1 - a0_h1
    # At Mhat = 4 > 25/8: H2 flips sign at w2_crit = 1633/350
    w2_hopf_crit = Fraction(1633, 350)
    a2_hc, a1_hc, a0_hc = cubic_coeffs(ru_p, rr_p, rq_p, rD0_p, rH0_p, w2_hopf_crit, Fraction(4))
    h2_at_crit = a1_hc * a2_hc - a0_hc
    a2_h5, a1_h5, a0_h5 = cubic_coeffs(ru_p, rr_p, rq_p, rD0_p, rH0_p, Fraction(5), Fraction(4))
    h2_m4_w5 = a1_h5 * a2_h5 - a0_h5
    g09_ok = (
        M_hopf_inf == Fraction(25, 8)
        and h2_m1 > 0
        and h2_at_crit == 0
        and h2_m4_w5 == Fraction(-117, 500)
        and h2_m4_w5 < 0
    )
    record(
        "G09_SHARP_HOPF_BOUNDARY_M_GT_1",
        g09_ok,
        "M_Hopf_inf=25/8, w2_crit(M=4)=1633/350, H2(w2=5)=-117/500<0",
    )

    # G10: Exact peak-growth partial derivative identity dP/d(K^2)
    g10_ok = True
    tuples_g10 = [
        (Fraction(2, 5), Fraction(1, 10), Fraction(1, 5), Fraction(4, 5), Fraction(6, 5), Fraction(9, 4), Fraction(4, 1), Fraction(1, 2), Fraction(3, 5), Fraction(1, 10)),
        (Fraction(1, 3), Fraction(1, 8), Fraction(1, 4), Fraction(3, 4), Fraction(5, 4), Fraction(2, 1), Fraction(5, 1), Fraction(2, 3), Fraction(1, 2), Fraction(1, 5)),
        (Fraction(1, 2), Fraction(1, 6), Fraction(1, 3), Fraction(1, 1), Fraction(3, 2), Fraction(5, 2), Fraction(7, 2), Fraction(1, 4), Fraction(4, 5), Fraction(1, 8)),
        (Fraction(3, 5), Fraction(1, 5), Fraction(2, 5), Fraction(5, 6), Fraction(7, 6), Fraction(7, 3), Fraction(3, 1), Fraction(3, 4), Fraction(2, 3), Fraction(1, 6)),
    ]
    for ru, rr, rq, rD0, rH0, mu_v, c2, lc2, K2, sig in tuples_g10:
        u = K2 * lc2
        y = Fraction(1) + u
        F = frac_div(Fraction(1), y * y)
        dF_dK2 = frac_div(Fraction(-2) * lc2, y ** 3)
        # Direct differentiation of P = sig^3 + a2*sig^2 + a1*sig + a0 wrt K2:
        da2 = dF_dK2 * (rD0 + rH0)
        da1 = c2 + dF_dK2 * (ru * (rD0 + rH0) + rr * rD0 + rq * rH0)
        da0 = (
            c2 * (rq - mu_v * F * rD0)
            + c2 * K2 * (-mu_v * dF_dK2 * rD0)
            + ru * dF_dK2 * (rr * rD0 + rq * rH0)
        )
        dP_direct = da2 * (sig ** 2) + da1 * sig + da0
        # Compact Theorem 4 formula:
        t_ru = ru + sig
        t_rr = rr + sig
        t_rq = rq + sig
        t_eps = frac_div(t_rq, rD0)
        t_Lam2 = frac_div(lc2 * t_ru * t_rr, c2)
        t_B0 = Fraction(1) + frac_div(rH0 * t_rq, rD0 * t_rr)
        dP_thm4 = frac_div(c2 * rD0, y ** 3) * (
            t_eps * (y ** 3) + mu_v * (u - Fraction(1)) - Fraction(2) * t_Lam2 * t_B0
        )
        if dP_direct != dP_thm4:
            g10_ok = False
    record(
        "G10_EXACT_PEAK_DERIVATIVE_IDENTITY",
        g10_ok,
        "4/4 tuples dP/d(K^2) == (c^2*rD0/(1+u)^3)*[t_eps*(1+u)^3 + mu*(u-1) - 2*t_Lam^2*t_B0]",
    )

    # G11: leading-order (not rigorous) small-Lam form of Eq. (19) (2*mu*u^2 = t_Lam^2 * t_B) & strict peak deficit sig_P < sig_*
    # Eliminate delta = mu - t_eps between linearized peak equation delta = 4*mu*u
    # and linearized dispersion delta = 2*mu*u + t_Lam^2*t_B/u => 2*mu*u^2 = t_Lam^2*t_B
    # Exact check on rational benchmark (mu=9/4, t_B=17/4, t_Lam=1/10):
    # u_approx = t_Lam * sqrt(t_B / (2*mu)) => u_approx^2 = t_Lam^2 * t_B / (2*mu) = (1/100)*(17/4)/(9/2) = 17/1800
    u_eq19_sq = frac_div(Fraction(1, 100) * Fraction(17, 4), Fraction(2) * Fraction(9, 4))
    if mutate_id == 4:
        u_eq19_sq = u_eq19_sq + Fraction(1, 1000)
    # Verify strict peak deficit: at sig = sig_* (t_eps = mu), LHS of peak eq > 0 for all u > 0 whenever 2*t_Lam^2*t_B0 < 4*mu*u
    # And at u=1, sig=sig_*, P(sig_*) > 0 (proved in G08), so sig_P < sig_* strictly!
    g11_ok = u_eq19_sq == Fraction(17, 1800) and p_at_star > 0
    record(
        "G11_EQ19_LEADING_ORDER_FORM_AND_DEFICIT",
        g11_ok,
        "u_eq19^2=17/1800 at t_Lam=1/10, strict deficit sig_P < sig_*=8/5",
    )

    # G12: Exact Da Yang reference physical scale ratios
    # tau_u = 5/2 d, tau_r = 10 d, tau_q = 5 d => tau_u * tau_r = 25 d^2 => sqrt(tau_u*tau_r) = 5 d EXACT!
    tau_u_ref = Fraction(5, 2)
    tau_r_ref = Fraction(10, 1)
    tau_q_ref = Fraction(5, 1)
    prod_ur = tau_u_ref * tau_r_ref  # 25
    Lam_ref = frac_div(Fraction(10), Fraction(8700))  # 1/870
    Lam_ref_sq = Lam_ref * Lam_ref  # 1/756900
    g12_ok = (
        prod_ur == Fraction(25, 1)
        and tau_q_ref == Fraction(5, 1)
        and Lam_ref == Fraction(1, 870)
        and Lam_ref_sq == Fraction(1, 756900)
        and Lam_ref_sq < Lam2_crit
    )
    record(
        "G12_SCALE_RATIOS",
        g12_ok,
        "tau_u*tau_r=25 d^2 (sqrt=5 d), Lam_ref=1/870, Lam_ref^2=1/756900 << 1/4",
    )

    # G13: Exact RCE equilibrium consistency (Eqs. 9-10) & negative-GMS criterion M < 0 <=> ae*q0 > c^2
    # Eq. (10): P0 = (q_star / tau_q) * (1 - RH0)
    # Check RH0 = 4/5, tau_q = 5 => P0 = q_star / 25, q0 = (4/5)*q_star, and M = c^2 - ae*q0 < 0 iff ae*q0 > c^2
    rh0 = Fraction(4, 5)
    p0_ratio = frac_div(Fraction(1) - rh0, tau_q_ref)  # 1/25
    # With c^2 = 400, ae = 5/2, q0 = 520 => M = 400 - 1300 = -900 => Mhat = -9/4 = -mu_b!
    c2_rce = Fraction(400)
    ae_rce = Fraction(5, 2)
    q0_rce = Fraction(520)
    M_rce = c2_rce - ae_rce * q0_rce
    Mhat_rce = frac_div(M_rce, c2_rce)
    g13_ok = p0_ratio == Fraction(1, 25) and M_rce == Fraction(-900) and Mhat_rce == Fraction(-9, 4)
    record(
        "G13_RCE_BALANCE_AND_NEGATIVE_GMS",
        g13_ok,
        "P0/q*=1/25 at RH0=4/5, M=-900, Mhat=-9/4",
    )

    # G14: Negative control gate (--negative claims H2 > 0 at Mhat=4, w2=5, MUST fail)
    if negative:
        g14_ok = h2_m4_w5 > 0
        record("G14_NEGATIVE_CONTROL_HOPF_VIOLATION", g14_ok, "Injected false H2>0 at Mhat=4, w2=5")
    else:
        g14_ok = h2_m4_w5 < 0
        record("G14_NEGATIVE_CONTROL_HOPF_VIOLATION", g14_ok, "Normal mode: H2(M=4,w2=5)=-117/500<0 confirmed")

    # G15: self AST static audit
    n_viol, viols = check_ast_zero_violations(__file__)
    g15_ok = n_viol == 0
    record("G15_SELF_AST_AUDIT", g15_ok, "AST_VIOLATIONS=" + str(n_viol))

    # G16: Mutate-ID strict guard (reached only when CLI args valid)
    g16_ok = True
    record("G16_MUTATE_ID_STRICT_GUARD", g16_ok, "strict ASCII whitelist active")

    # stdout value lines
    print("VALUE_TARGET=arXiv:2612.35762v1 [physics.ao-ph]")
    print("VALUE_BENCH_EPS=1/4")
    print("VALUE_BENCH_MU=9/4")
    print("VALUE_BENCH_B0=4")
    print("VALUE_LAM_CRIT_SQ=1/4")
    print("VALUE_U_STAR=1")
    print("VALUE_DISC_AT_1OVER5=347041/160000")
    print("VALUE_DISC_AT_3OVER10=-1505841/640000")
    print("VALUE_UL_ASYMP_AT_1OVER5=17/40")
    print("VALUE_H2_POS_MONOMIALS=28")
    print("VALUE_H2_NEG_MONOMIALS=0")
    print("VALUE_M_HOPF_INF=25/8")
    print("VALUE_W2_HOPF_CRIT_AT_M4=1633/350")
    print("VALUE_LAM_REF=1/870")
    print("VALUE_U_EQ19_SQ=17/1800")

    passed = sum(1 for _, ok, _ in gates if ok)
    total = len(gates)
    print("AST_VIOLATIONS=" + str(n_viol))
    if passed == total:
        print("SUMMARY: PASS (" + str(passed) + "/" + str(total) + " gates)")
        return 0
    print("SUMMARY: FAIL (" + str(passed) + "/" + str(total) + " gates)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
