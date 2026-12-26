#!/usr/bin/env python3
"""
Second, separately written exact replay of the linear theory in
  Da Yang, "Spontaneous Convective Organization in a Moist Shallow Water Model:
  Linear Theory and Nonlinear Simulations", arXiv:2612.35762v1 [physics.ao-ph]
Equation numbers are PDF numbers. Scope: linear theory of the model only.
The time scales in check C07 (tau_r=10, tau_CD=5/4, tau_CH=5/6, M=-900) are
illustrative; only tau_u=2.5 d, tau_q=5 d, l_c=10 km and l_grav=8.7e3 km are
stated in the main text. Standard library only.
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


def frac_inv(x):
    if x == ZERO:
        sys.stderr.write("ERROR: zero inverse\n")
        sys.exit(2)
    return Fraction(x.denominator, x.numerator)


def frac_div(a, b):
    return a * frac_inv(b)


# ---------------------------------------------------------------------------
# Pure-Fraction Univariate Polynomial Ring Q[x] (list of coeffs low->high)
# ---------------------------------------------------------------------------

def upoly_trim(p):
    res = list(p)
    while len(res) > 1 and res[-1] == ZERO:
        res.pop()
    if not res:
        return [ZERO]
    return res


def upoly_add(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        ca = a[i] if i < len(a) else ZERO
        cb = b[i] if i < len(b) else ZERO
        out.append(ca + cb)
    return upoly_trim(out)


def upoly_sub(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        ca = a[i] if i < len(a) else ZERO
        cb = b[i] if i < len(b) else ZERO
        out.append(ca - cb)
    return upoly_trim(out)


def upoly_mul(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == ZERO:
            continue
        for j, cb in enumerate(b):
            if cb == ZERO:
                continue
            out[i + j] = out[i + j] + ca * cb
    return upoly_trim(out)


def upoly_scale(a, s):
    return upoly_trim([c * s for c in a])


def upoly_eval(p, x):
    acc = ZERO
    for c in reversed(p):
        acc = acc * x + c
    return acc


def upoly_deriv(p):
    if len(p) <= 1:
        return [ZERO]
    out = []
    for i in range(1, len(p)):
        out.append(p[i] * Fraction(i, 1))
    return upoly_trim(out)


def cubic_discriminant(p):
    # p = [d, c, b, a] for a*x^3 + b*x^2 + c*x + d
    p = upoly_trim(p)
    d = p[0] if len(p) > 0 else ZERO
    c = p[1] if len(p) > 1 else ZERO
    b = p[2] if len(p) > 2 else ZERO
    a = p[3] if len(p) > 3 else ZERO
    t1 = b * b * c * c
    t2 = Fraction(4, 1) * a * c * c * c
    t3 = Fraction(4, 1) * b * b * b * d
    t4 = Fraction(27, 1) * a * a * d * d
    t5 = Fraction(18, 1) * a * b * c * d
    return t1 - t2 - t3 - t4 + t5


# ---------------------------------------------------------------------------
# Pure-Fraction Sparse Multivariate Polynomial Ring Q[x_0, ..., x_{k-1}]
# Representation: dict mapping exponent-tuple -> nonzero Fraction
# ---------------------------------------------------------------------------

def mpoly_const(val, nvars):
    if val == ZERO:
        return {}
    return {(0,) * nvars: val}


def mpoly_var(idx, nvars):
    exp = [0] * nvars
    exp[idx] = 1
    return {tuple(exp): ONE}


def mpoly_add(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, ZERO) + v
        if nv == ZERO:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mpoly_sub(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, ZERO) - v
        if nv == ZERO:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def mpoly_mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(ka[i] + kb[i] for i in range(len(ka)))
            nv = out.get(k, ZERO) + va * vb
            if nv == ZERO:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
    return out


def mpoly_scale(a, s):
    if s == ZERO:
        return {}
    return {k: v * s for k, v in a.items()}


def mpoly_deriv(a, idx):
    out = {}
    for k, v in a.items():
        e = k[idx]
        if e > 0:
            nk = list(k)
            nk[idx] = e - 1
            out[tuple(nk)] = v * Fraction(e, 1)
    return out


def mpoly_eval(a, vals):
    total = ZERO
    for k, v in a.items():
        term = v
        for idx, e in enumerate(k):
            for _ in range(e):
                term = term * vals[idx]
        total = total + term
    return total


# ---------------------------------------------------------------------------
# Gate C00: strict AST self-audit
# ---------------------------------------------------------------------------

def check_c00_ast_self_audit(script_path):
    with open(script_path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=script_path)
    allowed_imports = {"ast", "fractions", "hashlib", "sys"}
    forbidden_names = {
        "float", "round", "math", "Decimal", "decimal", "divmod",
        "time", "datetime", "perf_counter", "monotonic", "random",
        "numpy", "scipy", "sympy", "mpmath",
    }
    forbidden_attrs = {"bit_count"}
    hits = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    hits.append("import:" + alias.name)
        elif isinstance(node, ast.ImportFrom):
            mod = node.module if node.module is not None else ""
            if mod not in allowed_imports:
                hits.append("importfrom:" + mod)
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            hits.append("op:" + type(node).__name__)
        elif isinstance(node, ast.Assert):
            hits.append("assert")
        elif isinstance(node, ast.Try):
            hits.append("try")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ == "float":
                hits.append("float_literal")
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                hits.append("name:" + node.id)
        elif isinstance(node, ast.Attribute):
            if node.attr in forbidden_attrs:
                hits.append("attr:" + node.attr)
    return (len(hits) == 0, "ast_hits=" + str(len(hits)))


# ---------------------------------------------------------------------------
# Gate C01: Linearized 3x3 Moist Shallow Water Determinant == Eq. (14) Cubic
# ---------------------------------------------------------------------------

def check_c01_linearized_3x3_det(mutate_id, negative_mode):
    # Variables: 0:sig, 1:u, 2:r, 3:q, 4:d, 5:H, 6:w2, 7:Mhat
    nv = 8
    sig = mpoly_var(0, nv)
    u = mpoly_var(1, nv)
    r = mpoly_var(2, nv)
    q = mpoly_var(3, nv)
    d = mpoly_var(4, nv)
    H = mpoly_var(5, nv)
    w2 = mpoly_var(6, nv)
    Mhat = mpoly_var(7, nv)
    one_m = mpoly_const(ONE, nv)

    # Similarity-normalized 3x3 matrix in (delta', g*h', alpha_e*q')
    # with w2 = c^2 * K^2, alpha_e * q0 = c^2 * (1 - Mhat).
    # Rescaling row 1 by c^2 cancels c^2 identically into w2 = c^2 * K^2:
    #   A = [[sig + u,     -w2,          0        ],
    #        [1,           sig + r + H,  d        ],
    #        [1 - Mhat,    H,            sig+q+d  ]]
    a00 = mpoly_add(sig, u)
    a01 = mpoly_scale(w2, Fraction(-1, 1))
    a10 = one_m
    a11 = mpoly_add(mpoly_add(sig, r), H)
    a12 = d
    a20 = mpoly_sub(one_m, Mhat)
    a21 = H
    a22 = mpoly_add(mpoly_add(sig, q), d)

    # Explicit 3x3 determinant expansion along row 0:
    minor00 = mpoly_sub(mpoly_mul(a11, a22), mpoly_mul(a12, a21))
    minor01 = mpoly_sub(mpoly_mul(a10, a22), mpoly_mul(a12, a20))
    det_A = mpoly_sub(mpoly_mul(a00, minor00), mpoly_mul(a01, minor01))

    # Eq. (14) cleared cubic P(sig) = sig^3 + a2*sig^2 + a1*sig + a0
    M_eff = mpoly_scale(Mhat, Fraction(-1, 1)) if negative_mode else Mhat
    if mutate_id == 1:
        M_eff = mpoly_add(M_eff, one_m)

    rq_rd_qH = mpoly_add(
        mpoly_add(mpoly_mul(r, q), mpoly_mul(r, d)),
        mpoly_mul(q, H),
    )
    sum_rqdH = mpoly_add(mpoly_add(r, q), mpoly_add(d, H))
    a2 = mpoly_add(u, sum_rqdH)
    a1 = mpoly_add(mpoly_add(mpoly_mul(u, sum_rqdH), rq_rd_qH), w2)
    a0 = mpoly_add(
        mpoly_mul(u, rq_rd_qH),
        mpoly_mul(w2, mpoly_add(q, mpoly_mul(M_eff, d))),
    )
    sig2 = mpoly_mul(sig, sig)
    sig3 = mpoly_mul(sig2, sig)
    P_cubic = mpoly_add(
        mpoly_add(sig3, mpoly_mul(a2, sig2)),
        mpoly_add(mpoly_mul(a1, sig), a0),
    )

    # Also verify exact equivalence to cleared Eq. (14):
    # (sig+u)*[(sig+r)*(sig+q) + (sig+r)*d + (sig+q)*H] + w2*(sig + q + M_eff*d)
    eq14_cleared = mpoly_add(
        mpoly_mul(
            mpoly_add(sig, u),
            mpoly_add(
                mpoly_add(
                    mpoly_mul(mpoly_add(sig, r), mpoly_add(sig, q)),
                    mpoly_mul(mpoly_add(sig, r), d),
                ),
                mpoly_mul(mpoly_add(sig, q), H),
            ),
        ),
        mpoly_mul(w2, mpoly_add(mpoly_add(sig, q), mpoly_mul(M_eff, d))),
    )

    diff1 = mpoly_sub(det_A, P_cubic)
    diff2 = mpoly_sub(det_A, eq14_cleared)
    ok = (len(diff1) == 0) and (len(diff2) == 0)
    return (ok, "symbolic_3x3_det==P_cubic==Eq14_cleared")


# ---------------------------------------------------------------------------
# Gate C02: Routh-Hurwitz H2 = a1*a2 - a0 (28 Positive Monomials, 0 Negative)
#           + Sharp Hopf Boundary for Hypothetical Mhat > 1
# ---------------------------------------------------------------------------

def check_c02_hopf_exclusion_and_sharp_boundary(mutate_id):
    # Variables: 0:u, 1:r, 2:q, 3:d, 4:H, 5:w2, 6:aq  (where Mhat = 1 - aq)
    nv = 7
    u = mpoly_var(0, nv)
    r = mpoly_var(1, nv)
    q = mpoly_var(2, nv)
    d = mpoly_var(3, nv)
    H = mpoly_var(4, nv)
    w2 = mpoly_var(5, nv)
    aq = mpoly_var(6, nv)
    one_m = mpoly_const(ONE, nv)
    Mhat = mpoly_sub(one_m, aq)

    rq_rd_qH = mpoly_add(
        mpoly_add(mpoly_mul(r, q), mpoly_mul(r, d)),
        mpoly_mul(q, H),
    )
    sum_rqdH = mpoly_add(mpoly_add(r, q), mpoly_add(d, H))
    a2 = mpoly_add(u, sum_rqdH)
    a1 = mpoly_add(mpoly_add(mpoly_mul(u, sum_rqdH), rq_rd_qH), w2)
    a0 = mpoly_add(
        mpoly_mul(u, rq_rd_qH),
        mpoly_mul(w2, mpoly_add(q, mpoly_mul(Mhat, d))),
    )
    H2 = mpoly_sub(mpoly_mul(a1, a2), a0)

    pos_cnt = 0
    neg_cnt = 0
    for val in H2.values():
        if val > ZERO:
            pos_cnt = pos_cnt + 1
        elif val < ZERO:
            neg_cnt = neg_cnt + 1

    expected_pos = 28 if mutate_id != 2 else 27
    ok_mono = (pos_cnt == expected_pos) and (neg_cnt == 0)

    # Sharp Hopf boundary for hypothetical Mhat > 1 (aq = 1 - Mhat < 0):
    # M_Hopf_inf = 1 + (u + r + H) / d
    # w2_Hopf(M) = H2(w2=0) / (d * (M - M_Hopf_inf))
    witnesses = [
        (Fraction(2, 5), Fraction(1, 10), Fraction(1, 5), Fraction(4, 5), Fraction(6, 5), Fraction(5, 1)),
        (Fraction(2, 5), Fraction(1, 10), Fraction(1, 5), Fraction(8, 25), Fraction(9, 50), Fraction(4, 1)),
        (Fraction(1, 1), Fraction(1, 2), Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(10, 1)),
    ]
    ok_hopf = True
    for (uv, rv, qv, dv, Hv, Mv) in witnesses:
        M_inf = ONE + frac_div(uv + rv + Hv, dv)
        if Mv <= M_inf:
            ok_hopf = False
        aq_v = ONE - Mv
        h2_zero = mpoly_eval(H2, [uv, rv, qv, dv, Hv, ZERO, aq_v])
        w2_hopf = frac_div(h2_zero, dv * (Mv - M_inf))
        val_at_hopf = mpoly_eval(H2, [uv, rv, qv, dv, Hv, w2_hopf, aq_v])
        val_below = mpoly_eval(H2, [uv, rv, qv, dv, Hv, w2_hopf - Fraction(1, 10), aq_v])
        val_above = mpoly_eval(H2, [uv, rv, qv, dv, Hv, w2_hopf + Fraction(1, 10), aq_v])
        if not (val_at_hopf == ZERO and val_below > ZERO and val_above < ZERO):
            ok_hopf = False

    # Verify exact M_Hopf_inf = 25/8 at (u=2/5, r=1/10, q=1/5, d=8/25, H=9/50)
    m_inf_ref = ONE + frac_div(Fraction(2, 5) + Fraction(1, 10) + Fraction(9, 50), Fraction(8, 25))
    ok_ref = (m_inf_ref == Fraction(25, 8))

    ok = ok_mono and ok_hopf and ok_ref
    return (ok, "H2_pos=" + str(pos_cnt) + ",neg=" + str(neg_cnt) + ",M_Hopf_inf=25/8+sharp_crossings=3")


# ---------------------------------------------------------------------------
# Gate C03: Neutral Stability Cubic Q(y), Lam_crit^2=1/4, Bracketing & Disc
# ---------------------------------------------------------------------------

def build_neutral_cubic_Q(eps, mu, B0, Lam2):
    # Q(y) = Lam2*B0 + (eps - mu + 2*Lam2*eps)*y + (2*eps + Lam2*eps)*y^2 + eps*y^3
    return [
        Lam2 * B0,
        eps - mu + TWO * Lam2 * eps,
        TWO * eps + Lam2 * eps,
        eps,
    ]


def check_c03_critical_threshold_and_discriminant(mutate_id):
    eps = Fraction(1, 4)
    mu = Fraction(9, 4)
    B0 = Fraction(17, 4)

    # 1. Exact critical threshold Lam_crit^2 = 1/4:
    #    16 * Q(y) == (y - 1)^2 * (4*y + 17)
    Lam2_crit = Fraction(1, 4) if mutate_id != 3 else Fraction(1, 5)
    Q_crit = build_neutral_cubic_Q(eps, mu, B0, Lam2_crit)
    lhs = upoly_scale(Q_crit, Fraction(16, 1))
    # (y - 1)^2 * (4*y + 17)
    ym1 = [Fraction(-1, 1), ONE]
    rhs = upoly_mul(upoly_mul(ym1, ym1), [Fraction(17, 1), FOUR])
    ok_fac = (lhs == rhs)
    disc_crit = cubic_discriminant(Q_crit)
    ok_disc_crit = (disc_crit == ZERO)

    # 2. Subcritical Lam^2 = 1/5 < 1/4:
    #    disc = 347041/160000 > 0, and strict bracketing
    #    17/40 < 1/2 < y_L < 1 < y_S < 3/2 < 2
    Q_sub = build_neutral_cubic_Q(eps, mu, B0, Fraction(1, 5))
    disc_sub = cubic_discriminant(Q_sub)
    ok_disc_sub = (disc_sub == Fraction(347041, 160000)) and (disc_sub > ZERO)
    ok_bracket = (
        upoly_eval(Q_sub, ZERO) > ZERO
        and upoly_eval(Q_sub, Fraction(17, 40)) > ZERO
        and upoly_eval(Q_sub, Fraction(1, 2)) > ZERO
        and upoly_eval(Q_sub, ONE) < ZERO
        and upoly_eval(Q_sub, Fraction(3, 2)) > ZERO
        and upoly_eval(Q_sub, TWO) > ZERO
    )

    # 3. Supercritical Lam^2 = 3/10 > 1/4:
    #    disc = -1505841/640000 < 0 and Q_sup(y) > 0 for all y >= 0
    #    Verify Q_sup'(y) = 3/4 y^2 + 23/20 y - 37/20 has unique positive root
    #    in (9/10, 1) and Q_sup(y) > 0 everywhere via exact shifted expansion at y = 19/20.
    Q_sup = build_neutral_cubic_Q(eps, mu, B0, Fraction(3, 10))
    disc_sup = cubic_discriminant(Q_sup)
    ok_disc_sup = (disc_sup == Fraction(-1505841, 640000)) and (disc_sup < ZERO)
    # Check Q_sup(y) > 0 for all y >= 0 by completing the square on Q_sup(y):
    # Q_sup(y) = (1/4)*y^3 + (23/40)*y^2 - (37/20)*y + 51/40
    #          = (1/4)*y*(y - 1)^2 + (43/40)*(y - 1)^2 + (1/20)*(y - 1) + 9/40 ... let's check exact sum-of-squares!
    # At y = 1: Q_sup(1) = 1/4 + 23/40 - 37/20 + 51/40 = (10+23-74+51)/40 = 10/40 = 1/4 > 0!
    # Shift Q_sup(1 + t) = c0 + c1*t + c2*t^2 + c3*t^3:
    # c0 = 1/4, c1 = Q'(1) = 3/4 + 23/20 - 37/20 = 1/20, c2 = Q''(1)/2 = 3/4 + 23/40 = 53/40, c3 = 1/4.
    # For t >= 0 (y >= 1): all coeffs c0, c1, c2, c3 > 0 => Q_sup(y) > 0!
    # For -1 <= t < 0 (0 <= y < 1):
    #   Q_sup(1 + t) = (1/4)*(1 + t)*t^2 + (43/40)*t^2 + (1/20)*t + 1/4
    #   Note (43/40)*t^2 + (1/20)*t + 1/4 has discriminant (1/20)^2 - 4*(43/40)*(1/4) = 1/400 - 43/40 < 0!
    #   And (1/4)*(1 + t)*t^2 >= 0 for all t >= -1 (y >= 0)!
    #   Verify this exact algebraic identity in Q[y]!
    t_poly = [Fraction(-1, 1), ONE]
    t2 = upoly_mul(t_poly, t_poly)
    y_poly = [ZERO, ONE]
    quad_t = [Fraction(1, 4), Fraction(1, 20), Fraction(43, 40)]
    # Substitute t = y - 1 into quad_t:
    quad_y = upoly_add(
        upoly_add([Fraction(1, 4)], upoly_scale(t_poly, Fraction(1, 20))),
        upoly_scale(t2, Fraction(43, 40)),
    )
    decomp_sup = upoly_add(upoly_scale(upoly_mul(y_poly, t2), Fraction(1, 4)), quad_y)
    disc_quad_t = Fraction(1, 20) * Fraction(1, 20) - FOUR * Fraction(43, 40) * Fraction(1, 4)
    ok_pos_sup = (decomp_sup == Q_sup) and (disc_quad_t < ZERO)

    ok = ok_fac and ok_disc_crit and ok_disc_sub and ok_bracket and ok_disc_sup and ok_pos_sup
    return (ok, "Lam_crit2=1/4+disc(1/5)=347041/160000+disc(3/10)=-1505841/640000+SOS_pos")


# ---------------------------------------------------------------------------
# Gate C04: Universal Strict Concavity N''(u) = -12*eps^2*u^2 - 2*eps*(3*B0t+mu)
# ---------------------------------------------------------------------------

def check_c04_universal_strict_concavity():
    # Let u = 1 + y >= 1, B0 = B0t + eps (where B0t = 1 + eps*(tau_r/tau_CH) > 0).
    # Lam2(u) = (u - 1) * (mu - eps * u^2) / (B0t + eps * u^2)
    # Numerator of d(Lam2)/du is:
    #   N(u) = P'(u)*D(u) - P(u)*D'(u)
    # where P(u) = (u - 1)*(mu - eps*u^2), D(u) = B0t + eps*u^2.
    # Variables: 0:u, 1:eps, 2:mu, 3:B0t
    nv = 4
    u = mpoly_var(0, nv)
    eps = mpoly_var(1, nv)
    mu = mpoly_var(2, nv)
    B0t = mpoly_var(3, nv)
    one_m = mpoly_const(ONE, nv)

    u2 = mpoly_mul(u, u)
    P_u = mpoly_mul(mpoly_sub(u, one_m), mpoly_sub(mu, mpoly_mul(eps, u2)))
    D_u = mpoly_add(B0t, mpoly_mul(eps, u2))
    dP = mpoly_deriv(P_u, 0)
    dD = mpoly_deriv(D_u, 0)
    N_u = mpoly_sub(mpoly_mul(dP, D_u), mpoly_mul(P_u, dD))
    N_pp = mpoly_deriv(mpoly_deriv(N_u, 0), 0)

    # Target universal identity: N''(u) == -12*eps^2*u^2 - 2*eps*(3*B0t + mu)
    eps2 = mpoly_mul(eps, eps)
    target_pp = mpoly_sub(
        mpoly_scale(mpoly_mul(eps2, u2), Fraction(-12, 1)),
        mpoly_scale(mpoly_mul(eps, mpoly_add(mpoly_scale(B0t, THREE), mu)), TWO),
    )
    ok_id = (len(mpoly_sub(N_pp, target_pp)) == 0)

    # Verify every monomial in N''(u) has strictly negative coefficient!
    ok_neg = (len(N_pp) == 3) and all(v < ZERO for v in N_pp.values())

    # Benchmark values at eps=1/4, mu=9/4, B0t=4 (B0=17/4):
    ev = Fraction(1, 4)
    mv = Fraction(9, 4)
    bv = FOUR
    n1 = Fraction(16, 1) * mpoly_eval(N_u, [ONE, ev, mv, bv])
    n2 = Fraction(16, 1) * mpoly_eval(N_u, [TWO, ev, mv, bv])
    n3 = Fraction(16, 1) * mpoly_eval(N_u, [THREE, ev, mv, bv])
    npp1 = Fraction(8, 1) * mpoly_eval(N_pp, [ONE, ev, mv, bv])
    npp2 = Fraction(8, 1) * mpoly_eval(N_pp, [TWO, ev, mv, bv])
    npp3 = Fraction(8, 1) * mpoly_eval(N_pp, [THREE, ev, mv, bv])
    ok_bench = (
        n1 == Fraction(136, 1)
        and n2 == ZERO
        and n3 == Fraction(-300, 1)
        and npp1 == Fraction(-63, 1)
        and npp2 == Fraction(-81, 1)
        and npp3 == Fraction(-111, 1)
    )

    ok = ok_id and ok_neg and ok_bench
    return (ok, "N''(u)=-12*eps^2*u^2-2*eps*(3*B0t+mu)<0+16N(1,2,3)=(136,0,-300)")


# ---------------------------------------------------------------------------
# Gate C05: Exact Peak-Growth Derivative Identity (1+u)^3 * dP/d(K^2)
# ---------------------------------------------------------------------------

def check_c05_peak_growth_derivative_identity(mutate_id):
    # P(sig, K^2) with u = lc^2 * K^2, F_K = (1 + u)^(-2).
    # Multiply P by (1 + u)^2:
    #   S(u) = (1 + u)^2 * P
    #        = (sig+u_r)*[(sig+r)*(sig+q)*(1+u)^2 + (sig+r)*gD + (sig+q)*gH]
    #          + (c2/lc2)*u*[(sig+q)*(1+u)^2 + Mhat*gD]
    # Since P = S(u)/(1+u)^2 and d/d(K^2) = lc^2 * d/du:
    #   (1 + u)^3 * dP/d(K^2) = lc^2 * [ (1 + u)*S'(u) - 2*S(u) ]
    # Multiply S by lc^2 to keep everything purely polynomial!
    # Let T(u) = lc^2 * S(u). Then (1+u)^3 * dP/d(K^2) = (1+u)*T'(u) - 2*T(u).
    # Variables: 0:uk, 1:sig, 2:ur, 3:r, 4:q, 5:gD, 6:gH, 7:c2, 8:lc2, 9:Mhat
    nv = 10
    uk = mpoly_var(0, nv)
    sig = mpoly_var(1, nv)
    ur = mpoly_var(2, nv)
    r = mpoly_var(3, nv)
    q = mpoly_var(4, nv)
    gD = mpoly_var(5, nv)
    gH = mpoly_var(6, nv)
    c2 = mpoly_var(7, nv)
    lc2 = mpoly_var(8, nv)
    Mhat = mpoly_var(9, nv)
    one_m = mpoly_const(ONE, nv)

    op = mpoly_add(one_m, uk)
    op2 = mpoly_mul(op, op)
    op3 = mpoly_mul(op2, op)

    su = mpoly_add(sig, ur)
    sr = mpoly_add(sig, r)
    sq = mpoly_add(sig, q)

    part1 = mpoly_mul(
        mpoly_mul(lc2, su),
        mpoly_add(
            mpoly_mul(mpoly_mul(sr, sq), op2),
            mpoly_add(mpoly_mul(sr, gD), mpoly_mul(sq, gH)),
        ),
    )
    part2 = mpoly_mul(
        mpoly_mul(c2, uk),
        mpoly_add(mpoly_mul(sq, op2), mpoly_mul(Mhat, gD)),
    )
    T_u = mpoly_add(part1, part2)
    dT = mpoly_deriv(T_u, 0)
    lhs = mpoly_sub(mpoly_mul(op, dT), mpoly_scale(T_u, TWO))

    # Closed-form identity:
    # c2 * [ (sig+q)*(1+uk)^3 + Mhat*gD*(1-uk) ]
    #   - 2*lc2*(sig+ur)*[ gD*(sig+r) + gH*(sig+q) ]
    coeff_lc = TWO if mutate_id != 4 else THREE
    rhs = mpoly_sub(
        mpoly_mul(
            c2,
            mpoly_add(
                mpoly_mul(sq, op3),
                mpoly_mul(mpoly_mul(Mhat, gD), mpoly_sub(one_m, uk)),
            ),
        ),
        mpoly_scale(
            mpoly_mul(
                mpoly_mul(lc2, su),
                mpoly_add(mpoly_mul(gD, sr), mpoly_mul(gH, sq)),
            ),
            coeff_lc,
        ),
    )

    ok = (len(mpoly_sub(lhs, rhs)) == 0)
    return (ok, "symbolic_10var_(1+u)^3*dP/dK2_exact")


# ---------------------------------------------------------------------------
# Gate C06: Stability Dichotomy & Slow-Mode Bracketing 0 < sig_slow < sig_*
# ---------------------------------------------------------------------------

def check_c06_stability_dichotomy_and_slow_mode():
    # Reference rates: tau_u=5/2, tau_r=10, tau_q=5, tau_CD=5/4, tau_CH=5/6, Mhat=-9/4
    u = Fraction(2, 5)
    r = Fraction(1, 10)
    q = Fraction(1, 5)
    gD = Fraction(4, 5)
    gH = Fraction(6, 5)
    Mhat = Fraction(-9, 4)
    mu = Fraction(9, 4)
    eps = Fraction(1, 4)
    sig_star = frac_div(mu - eps, Fraction(5, 4))  # 8/5

    # Test across 3 wavenumbers in the unstable band using Lam_ref = 1/870:
    # w2 = c^2 * K^2 = (u * r / Lam_ref^2) * y = (1/25) * 756900 * y = 30276 * y
    w2_scale = u * r * Fraction(870 * 870, 1)
    ok_all = (sig_star == Fraction(8, 5))
    y_tests = [Fraction(1, 10000), Fraction(1, 100), Fraction(1, 2)]
    for yv in y_tests:
        denom_fk = (ONE + yv) * (ONE + yv)
        fk = frac_inv(denom_fk)
        d = fk * gD
        H = fk * gH
        w2 = w2_scale * yv
        a2 = u + r + q + d + H
        a1 = u * (r + q + d + H) + (r * q + r * d + q * H) + w2
        a0 = u * (r * q + r * d + q * H) + w2 * (q + Mhat * d)
        H2 = a1 * a2 - a0
        P = [a0, a1, a2, ONE]
        p0 = upoly_eval(P, ZERO)
        p_star = upoly_eval(P, sig_star)
        # Strict dichotomy: a2 > 0, H2 > 0, P(0) = a0 < 0 < P(sig_star),
        # and P'(sig) = 3*sig^2 + 2*a2*sig + a1 > 0 for all sig >= 0 (since a1, a2 > 0)
        # => UNIQUE positive root in (0, sig_star)!
        if not (a2 > ZERO and a1 > ZERO and H2 > ZERO and p0 < ZERO and p_star > ZERO):
            ok_all = False

    return (ok_all, "unique_slow_root_in_(0,8/5)_across_3_band_wavenumbers")


# ---------------------------------------------------------------------------
# Gate C07: Eq. (10), (15), (16), (17), (19), (20) at illustrative time scales
# ---------------------------------------------------------------------------

def check_c07_reference_scales_and_rce():
    tau_u = Fraction(5, 2)
    tau_r = Fraction(10, 1)
    tau_q = Fraction(5, 1)
    tau_CD = Fraction(5, 4)
    tau_CH = Fraction(5, 6)
    RH0 = Fraction(4, 5)
    c2 = Fraction(400, 1)
    M_dim = Fraction(-900, 1)
    l_c = Fraction(10, 1)
    l_grav = Fraction(8700, 1)

    Mhat = frac_div(M_dim, c2)
    mu = -Mhat
    eps = frac_div(tau_CD, tau_q)
    B0 = ONE + eps * (ONE + frac_div(tau_r, tau_CH))
    P0_over_qstar = frac_div(ONE - RH0, tau_q)
    Lam_ref = frac_div(l_c, l_grav)
    Lam_ref2 = Lam_ref * Lam_ref

    # Eq. (15) short-wave cutoff: (K_S * l_c)^2 = sqrt(mu/eps) - 1; here mu/eps = 9 = 3^2
    ratio_mu_eps = frac_div(mu, eps)
    ks_lc_sq = THREE - ONE  # since 3^2 == 9

    # Eq. (16) long-wave cutoff: (K_L * l_grav)^2 = B0 / (mu - eps)
    kl_lgrav_sq = frac_div(B0, mu - eps)

    # Eq. (17)-(19) tilded scales at sig_star = (mu - eps) / tau_CD
    sig_star = frac_div(mu - eps, tau_CD)
    inv_tu_t = frac_inv(tau_u) + sig_star
    inv_tr_t = frac_inv(tau_r) + sig_star
    inv_tq_t = frac_inv(tau_q) + sig_star
    tr_t = frac_inv(inv_tr_t)
    B_tilde = ONE + mu * (ONE + frac_div(tr_t, tau_CH))
    eq19_rhs_4th = frac_div(B_tilde, TWO * mu)

    # Also verify benchmark u_eq19^2 = (1/100) * (B0 / (2*mu)) = 17/1800
    # when Lam^2 = 1/100 at sigma=0 (fast-limit Eq. 19 ratio):
    u_eq19_sq_bench = Fraction(1, 100) * frac_div(B0, TWO * mu)

    ok = (
        tau_u * tau_r == Fraction(25, 1)
        and P0_over_qstar == Fraction(1, 25)
        and Mhat == Fraction(-9, 4)
        and eps == Fraction(1, 4)
        and B0 == Fraction(17, 4)
        and Lam_ref == Fraction(1, 870)
        and Lam_ref2 == Fraction(1, 756900)
        and Lam_ref2 < Fraction(1, 4)
        and ratio_mu_eps == Fraction(9, 1)
        and THREE * THREE == ratio_mu_eps
        and ks_lc_sq == TWO
        and kl_lgrav_sq == Fraction(17, 8)
        and sig_star == Fraction(8, 5)
        and inv_tu_t == TWO
        and inv_tr_t == Fraction(17, 10)
        and inv_tq_t == Fraction(9, 5)
        and B_tilde == Fraction(329, 68)
        and eq19_rhs_4th == Fraction(329, 306)
        and u_eq19_sq_bench == Fraction(17, 1800)
    )
    return (
        ok,
        "Lam_ref=1/870,KS2*lc2=2,KL2*lg2=17/8,B_tilde/(2mu)=329/306,u_eq19_bench2=17/1800",
    )


# ---------------------------------------------------------------------------
# CLI & Main Runner
# ---------------------------------------------------------------------------

def parse_args(argv):
    mutate_id = 0
    negative_mode = 0
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative_mode = 1
            i = i + 1
        elif arg == "--mutate":
            if i + 1 >= len(argv):
                sys.stderr.write("ERROR: --mutate requires an integer ID in {1,2,3,4}\n")
                sys.exit(1)
            raw = argv[i + 1]
            if raw not in ("1", "2", "3", "4"):
                sys.stderr.write("ERROR: undeclared --mutate ID: " + raw + "\n")
                sys.exit(1)
            mutate_id = int(raw)
            i = i + 2
        else:
            sys.stderr.write("ERROR: unrecognized argument: " + arg + "\n")
            sys.exit(1)
    return (mutate_id, negative_mode)


def main():
    mutate_id, negative_mode = parse_args(sys.argv)
    script_path = __file__

    gates = [
        ("C00_AST_SELF_AUDIT", check_c00_ast_self_audit(script_path)),
        ("C01_LINEARIZED_3X3_DET_AND_EQ14_CUBIC", check_c01_linearized_3x3_det(mutate_id, negative_mode)),
        ("C02_ROUTH_HURWITZ_H2_28_MONOMIALS_AND_HOPF", check_c02_hopf_exclusion_and_sharp_boundary(mutate_id)),
        ("C03_CRITICAL_THRESHOLD_AND_DISCRIMINANT", check_c03_critical_threshold_and_discriminant(mutate_id)),
        ("C04_UNIVERSAL_STRICT_CONCAVITY_N_PP", check_c04_universal_strict_concavity()),
        ("C05_EXACT_PEAK_GROWTH_DERIVATIVE_IDENTITY", check_c05_peak_growth_derivative_identity(mutate_id)),
        ("C06_STABILITY_DICHOTOMY_AND_SLOW_MODE", check_c06_stability_dichotomy_and_slow_mode()),
        ("C07_EQ15_EQ16_EQ19_ILLUSTRATIVE_SCALES_RCE", check_c07_reference_scales_and_rce()),
    ]

    lines = [
        "MOIST_SHALLOW_WATER_REPLAY_CHECKS | arXiv:2612.35762v1",
        "SCOPE: moist shallow-water model linear theory only",
        "MODE: mutate=" + str(mutate_id) + " negative=" + str(negative_mode),
    ]
    passed = 0
    for name, (ok, detail) in gates:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed = passed + 1
        lines.append(name + ": " + status + " (" + detail + ")")

    total = len(gates)
    summary_tag = "ALL_PASS" if passed == total else "FAIL"
    lines.append("SUMMARY: " + str(passed) + "/" + str(total) + " " + summary_tag)

    payload = "\n".join(lines) + "\n"
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    sys.stdout.write(payload)
    sys.stdout.write("CANONICAL_DIGEST: " + digest + "\n")

    if passed != total:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
