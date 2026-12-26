#!/usr/bin/env python3
"""
Second exact rational replay: optimal design and resistance uncertainty in multilayer slabs.

Primary source:
  Andrii Siasiev (2026-12-21, Oles Honchar Dnipro National University),
  "Identifiability of integrated internal heat generation and optimal
   experimental design in multilayer slabs", arXiv:2612.34611v1.

Scope:
  - Strictly scoped to the steady 1D multilayer slab & thickness-averaged
    observation model; experimental design optimality holds strictly under
    the stated model assumptions.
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
# Pure-Fraction Sparse Multivariate Polynomial Ring Q[x_0, ..., x_{k-1}]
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


# ---------------------------------------------------------------------------
# Pure-Fraction Exact Polynomial Integration on [a, b]
# p = [c0, c1, ..., cd] represents sum c_k * x^k
# ---------------------------------------------------------------------------

def poly_add(a, b):
    n = len(a) if len(a) >= len(b) else len(b)
    out = []
    for i in range(n):
        ca = a[i] if i < len(a) else ZERO
        cb = b[i] if i < len(b) else ZERO
        out.append(ca + cb)
    return out


def poly_mul(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            out[i + j] = out[i + j] + ca * cb
    return out


def poly_eval(p, x):
    acc = ZERO
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_integrate(p, a, b):
    total = ZERO
    pow_a = a
    pow_b = b
    for k, c in enumerate(p):
        if c != ZERO:
            total = total + c * frac_div(pow_b - pow_a, Fraction(k + 1, 1))
        pow_a = pow_a * a
        pow_b = pow_b * b
    return total


# ---------------------------------------------------------------------------
# Gate C00: AST self-audit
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
# Gate C01: 3-Point Lagrange Noise Amplification Collapse & Rational SOS Opt
# ---------------------------------------------------------------------------

def check_c01_lambda3_collapse_and_sos_opt(mutate_id, negative_flag):
    # Part A: Cleared Eq. (25) noise amplification sum for 0 < z1 < z2 < z3:
    #   (|c1| + |c2| + |c3|) * (z2-z1)*(z3-z2)*(z3-z1)
    #   = (2*z1+S)*(z3-z2) + (2*z2+S)*(z3-z1) + (2*z3+S)*(z2-z1)
    #   == 2*(2*z2+S)*(z3-z1)
    # Variables: 0:z1, 1:z2, 2:z3, 3:S
    nv = 4
    z1 = mpoly_var(0, nv)
    z2 = mpoly_var(1, nv)
    z3 = mpoly_var(2, nv)
    S = mpoly_var(3, nv)

    p = mpoly_add(mpoly_scale(z1, TWO), S)
    w = mpoly_add(mpoly_scale(z2, TWO), S)
    q = mpoly_add(mpoly_scale(z3, TWO), S)

    mid_sign = Fraction(-1, 1) if negative_flag else ONE
    lhs = mpoly_add(
        mpoly_add(
            mpoly_mul(p, mpoly_sub(z3, z2)),
            mpoly_scale(mpoly_mul(w, mpoly_sub(z3, z1)), mid_sign),
        ),
        mpoly_mul(q, mpoly_sub(z2, z1)),
    )
    target_factor = TWO if mutate_id != 1 else THREE
    rhs = mpoly_scale(mpoly_mul(w, mpoly_sub(z3, z1)), target_factor)
    ok_collapse = (len(mpoly_sub(lhs, rhs)) == 0)

    # Part B: Pure-rational SOS optimality in (p, w, q):
    #   4*(z2-z1)*(z3-z2) = (w-p)*(q-w) == w*(p+q) - (w^2 + p*q)
    #   (w^2 + p*q)^2 - 4*p*q*w^2 == (w^2 - p*q)^2 >= 0
    lhs_4 = mpoly_scale(mpoly_mul(mpoly_sub(z2, z1), mpoly_sub(z3, z2)), FOUR)
    w2 = mpoly_mul(w, w)
    pq = mpoly_mul(p, q)
    rhs_4 = mpoly_sub(mpoly_mul(w, mpoly_add(p, q)), mpoly_add(w2, pq))
    ok_4 = (len(mpoly_sub(lhs_4, rhs_4)) == 0)

    w2_plus_pq = mpoly_add(w2, pq)
    w2_minus_pq = mpoly_sub(w2, pq)
    sos_lhs = mpoly_sub(
        mpoly_mul(w2_plus_pq, w2_plus_pq),
        mpoly_scale(mpoly_mul(pq, w2), FOUR),
    )
    sos_rhs = mpoly_mul(w2_minus_pq, w2_minus_pq)
    ok_sos = (len(mpoly_sub(sos_lhs, sos_rhs)) == 0)

    ok = ok_collapse and ok_4 and ok_sos
    return (ok, "Lambda3_collapse==2*(2z2+S)*(z3-z1)+SOS_(w^2-pq)^2")


# ---------------------------------------------------------------------------
# Gate C02: Exact Perfect-Square Witness & Siasiev Sec. 4.3 Optimal Benchmark
# ---------------------------------------------------------------------------

def lambda3_exact(z1, z2, z3, S):
    num = TWO * (TWO * z2 + S)
    den = (z2 - z1) * (z3 - z2)
    return frac_div(num, den)


def check_c02_witness_and_siasiev_sec43(mutate_id):
    # 1. Perfect-square witness: S=1/2, z1=1/4, z3=7/4 => p=1, q=4, w*=2 => z2*=3/4
    S_w = Fraction(1, 2)
    z1_w = Fraction(1, 4)
    z3_w = Fraction(7, 4)
    z2_opt = Fraction(3, 4)
    z2_mid = ONE
    lam_opt = lambda3_exact(z1_w, z2_opt, z3_w, S_w)
    lam_mid = lambda3_exact(z1_w, z2_mid, z3_w, S_w)
    ratio = frac_div(lam_mid, lam_opt)
    ok_w = (lam_opt == Fraction(8, 1)) and (lam_mid == Fraction(80, 9)) and (ratio == Fraction(10, 9))

    # 2. Siasiev Sec. 4.3 benchmark: S=87/100, A=566/1000, z_L, z_R in [1/20, 1]
    S = Fraction(87, 100)
    A = Fraction(566, 1000)
    z_min = Fraction(1, 20)
    z_max = ONE
    Xm = z_min + S - A
    Xp = z_max + S - A
    Vm = z_min + A
    Vp = z_max + A
    rX = frac_div(Xm, Xp)
    rV = frac_div(Vm, Vp)
    tau_star = rV if rV >= rX else rX
    zL1_nom = tau_star * Vp - A
    zR1_nom = tau_star * Xp - (S - A)
    K_star = frac_div(Xp * Vp, Xp + Vp) * (ONE - tau_star)

    expected_K = Fraction(3097, 7175) if mutate_id != 2 else Fraction(3098, 7175)
    ok_bench = (
        tau_star == Fraction(308, 783)
        and zL1_nom == Fraction(1, 20)
        and zR1_nom == Fraction(818, 3915)
        and K_star == expected_K
    )

    # 3. 3-point optimal node bracket on [1/20, 1] with S = 87/100:
    #    z2* in (399/1000, 400/1000) and > 6.5% gain over midpoint
    p_b = TWO * z_min + S
    q_b = TWO * z_max + S
    w_lo = TWO * Fraction(399, 1000) + S
    w_hi = TWO * Fraction(400, 1000) + S
    ok_z2 = (w_lo * w_lo < p_b * q_b) and (w_hi * w_hi > p_b * q_b)

    # Gain = 1 - Lambda3_opt / Lambda3_mid = (p+q - 2*sqrt(pq)) / (2*(p+q)) > 65/1000
    # <=> (87/100)*(p+q) > 2*sqrt(pq) <=> ((87/100)*(p+q))^2 > 4*p*q
    lhs_g = (Fraction(87, 100) * (p_b + q_b)) * (Fraction(87, 100) * (p_b + q_b))
    rhs_g = FOUR * p_b * q_b
    ok_gain = (lhs_g > rhs_g)

    ok = ok_w and ok_bench and ok_z2 and ok_gain
    return (ok, "Lam3_opt=8,ratio=10/9+tau*=308/783,zR1=818/3915,K*=3097/7175,gain>6.5%")


# ---------------------------------------------------------------------------
# Gate C03: Opposite-Corner Breakdown & Sec. 5.2 Interval Bounds
# ---------------------------------------------------------------------------

def f_obs_exact(zL, zR, mu, S, A):
    return frac_div((zL + A) * (zR + mu), zL + zR + S)


def check_c03_corner_breakdown_and_sec52(mutate_id):
    # 1. Opposite-corner breakdown identity:
    #    At eps_crit = (z+ - z-) / (z+ + z-), (1 - eps_crit)*z+ == (1 + eps_crit)*z-
    #    Cleared polynomial identity in (zm, zp):
    #    ((zp + zm) - (zp - zm)) * zp == ((zp + zm) + (zp - zm)) * zm
    nv = 2
    zm = mpoly_var(0, nv)
    zp = mpoly_var(1, nv)
    sum_z = mpoly_add(zp, zm)
    dif_z = mpoly_sub(zp, zm)
    lhs_c = mpoly_mul(mpoly_sub(sum_z, dif_z), zp)
    rhs_c = mpoly_mul(mpoly_add(sum_z, dif_z), zm)
    ok_univ = (len(mpoly_sub(lhs_c, rhs_c)) == 0)

    # 2. Benchmark eps_crit = (1 - 1/20) / (1 + 1/20) = 19/21
    z_min = Fraction(1, 20)
    z_max = ONE
    eps_crit = frac_div(z_max - z_min, z_max + z_min)
    ok_ec = (eps_crit == Fraction(19, 21))

    # 3. NOM matched design breakdown in (70/100, 71/100) + > 19/100 margin
    S = Fraction(87, 100)
    A = Fraction(566, 1000)
    zL1 = Fraction(1, 20)
    zR1 = Fraction(818, 3915)
    zL2 = ONE
    zR2 = ONE

    def k_min_max(eps):
        c0_lo = f_obs_exact((ONE - eps) * zL2, (ONE - eps) * zR2, ZERO, S, A) - f_obs_exact((ONE + eps) * zL1, (ONE + eps) * zR1, ZERO, S, A)
        cS_lo = f_obs_exact((ONE - eps) * zL2, (ONE - eps) * zR2, S, S, A) - f_obs_exact((ONE + eps) * zL1, (ONE + eps) * zR1, S, S, A)
        c0_hi = f_obs_exact((ONE + eps) * zL2, (ONE + eps) * zR2, ZERO, S, A) - f_obs_exact((ONE - eps) * zL1, (ONE - eps) * zR1, ZERO, S, A)
        cS_hi = f_obs_exact((ONE + eps) * zL2, (ONE + eps) * zR2, S, S, A) - f_obs_exact((ONE - eps) * zL1, (ONE - eps) * zR1, S, S, A)
        km = c0_lo if c0_lo <= cS_lo else cS_lo
        kp = c0_hi if c0_hi >= cS_hi else cS_hi
        return (km, kp)

    km70, _ = k_min_max(Fraction(70, 100))
    km71, _ = k_min_max(Fraction(71, 100))
    margin_req = Fraction(19, 100) if mutate_id != 3 else Fraction(20, 100)
    ok_nom = (km70 > ZERO) and (km71 < ZERO) and ((eps_crit - Fraction(71, 100)) > margin_req)

    # 4. Siasiev Sec. 5.2 (+/- 2% resistance uncertainty, eta = 2/10, P = 32/5):
    km02, kp02 = k_min_max(Fraction(2, 100))
    K_star = Fraction(3097, 7175)
    P_ref = Fraction(32, 5)
    dY_nom = P_ref * K_star
    eta = Fraction(1, 5)
    P_lo = frac_div(dY_nom - eta, kp02)
    P_hi = frac_div(dY_nom + eta, km02)
    ok_sec52 = (
        km02 > Fraction(4194199, 10000000)
        and km02 < Fraction(4194200, 10000000)
        and kp02 > Fraction(4438580, 10000000)
        and kp02 < Fraction(4438581, 10000000)
        and P_lo > Fraction(57731, 10000)
        and P_lo < P_ref
        and P_ref < P_hi
        and P_hi < Fraction(70633, 10000)
    )

    ok = ok_univ and ok_ec and ok_nom and ok_sec52
    return (ok, "eps_crit=19/21,NOM_in_(70/100,71/100),margin>19/100+Sec52_P_in_[5.7731,7.0633]")


# ---------------------------------------------------------------------------
# Gate C04: Exact S-Monotonicity & Eq. (42) zL/zR-Monotonicity Identities
# ---------------------------------------------------------------------------

def check_c04_f_obs_monotonicity():
    # Variables: 0:zL, 1:zR, 2:A, 3:S1, 4:S2
    nv = 5
    zL = mpoly_var(0, nv)
    zR = mpoly_var(1, nv)
    A = mpoly_var(2, nv)
    S1 = mpoly_var(3, nv)
    S2 = mpoly_var(4, nv)

    zLA = mpoly_add(zL, A)
    D1 = mpoly_add(mpoly_add(zL, zR), S1)
    D2 = mpoly_add(mpoly_add(zL, zR), S2)
    dS = mpoly_sub(S2, S1)

    # 1. mu = 0: D1*D2*[f(S2,0) - f(S1,0)] == -(zL+A)*zR*(S2 - S1) < 0 for S2 > S1
    num0_lhs = mpoly_sub(mpoly_mul(mpoly_mul(zLA, zR), D1), mpoly_mul(mpoly_mul(zLA, zR), D2))
    num0_rhs = mpoly_scale(mpoly_mul(mpoly_mul(zLA, zR), dS), Fraction(-1, 1))
    ok_mu0 = (len(mpoly_sub(num0_lhs, num0_rhs)) == 0)

    # 2. mu = S: D1*D2*[f(S2,S2) - f(S1,S1)] == +(zL+A)*zL*(S2 - S1) > 0 for S2 > S1
    numS_lhs = mpoly_sub(
        mpoly_mul(mpoly_mul(zLA, mpoly_add(zR, S2)), D1),
        mpoly_mul(mpoly_mul(zLA, mpoly_add(zR, S1)), D2),
    )
    numS_rhs = mpoly_mul(mpoly_mul(zLA, zL), dS)
    ok_muS = (len(mpoly_sub(numS_lhs, numS_rhs)) == 0)

    # 3. Eq. (42) zL-monotonicity numerator:
    #    (zL2+A)*(zR+mu)*(zL1+zR+S) - (zL1+A)*(zR+mu)*(zL2+zR+S)
    #    == (zL2-zL1)*(zR+mu)*(zR+S-A)
    # Reuse 5 vars: 0:zL1, 1:zL2, 2:zR, 3:A, 4:S (factor (zR+mu) is common)
    zL1 = mpoly_var(0, nv)
    zL2 = mpoly_var(1, nv)
    zRv = mpoly_var(2, nv)
    Av = mpoly_var(3, nv)
    Sv = mpoly_var(4, nv)
    dL_lhs = mpoly_sub(
        mpoly_mul(mpoly_add(zL2, Av), mpoly_add(mpoly_add(zL1, zRv), Sv)),
        mpoly_mul(mpoly_add(zL1, Av), mpoly_add(mpoly_add(zL2, zRv), Sv)),
    )
    dL_rhs = mpoly_mul(mpoly_sub(zL2, zL1), mpoly_sub(mpoly_add(zRv, Sv), Av))
    ok_zL = (len(mpoly_sub(dL_lhs, dL_rhs)) == 0)

    ok = ok_mu0 and ok_muS and ok_zL
    return (ok, "S_mono_mu=0_dec+mu=S_inc+Eq42_zL_inc_exact")


# ---------------------------------------------------------------------------
# Gate C05: 2-Layer Symmetry Criterion (Siasiev Eq. (29)) A = S/2 & Exact Witnesses
# ---------------------------------------------------------------------------

def check_c05_2layer_symmetry_criterion(mutate_id):
    # Variables: 0:d1, 1:d2, 2:lam1, 3:lam2, 4:R1
    # S = d1/lam1 + R1 + d2/lam2
    # A = (1/(d1+d2)) * [ d1^2/(2*lam1) + d2*(d1/lam1 + R1) + d2^2/(2*lam2) ]
    # Multiply (A - S/2) by 2*(d1+d2)*lam1*lam2:
    #   2*(d1+d2)*lam1*lam2*A = d1^2*lam2 + 2*d1*d2*lam2 + 2*d2*R1*lam1*lam2 + d2^2*lam1
    #   (d1+d2)*lam1*lam2*S   = (d1+d2)*(d1*lam2 + R1*lam1*lam2 + d2*lam1)
    #   Difference == (d2 - d1)*R1*lam1*lam2 - d1*d2*(lam1 - lam2)
    nv = 5
    d1 = mpoly_var(0, nv)
    d2 = mpoly_var(1, nv)
    l1 = mpoly_var(2, nv)
    l2 = mpoly_var(3, nv)
    R1 = mpoly_var(4, nv)

    d_tot = mpoly_add(d1, d2)
    l12 = mpoly_mul(l1, l2)
    A_cleared = mpoly_add(
        mpoly_add(
            mpoly_mul(mpoly_mul(d1, d1), l2),
            mpoly_scale(mpoly_mul(mpoly_mul(d1, d2), l2), TWO),
        ),
        mpoly_add(
            mpoly_scale(mpoly_mul(mpoly_mul(d2, R1), l12), TWO),
            mpoly_mul(mpoly_mul(d2, d2), l1),
        ),
    )
    S_cleared = mpoly_mul(
        d_tot,
        mpoly_add(
            mpoly_add(mpoly_mul(d1, l2), mpoly_mul(R1, l12)),
            mpoly_mul(d2, l1),
        ),
    )
    lhs = mpoly_sub(A_cleared, S_cleared)

    sign_rhs = Fraction(-1, 1) if mutate_id != 4 else ONE
    rhs = mpoly_add(
        mpoly_mul(mpoly_mul(mpoly_sub(d2, d1), R1), l12),
        mpoly_scale(mpoly_mul(mpoly_mul(d1, d2), mpoly_sub(l1, l2)), sign_rhs),
    )
    ok_univ = (len(mpoly_sub(lhs, rhs)) == 0)

    # Exact witness with S = 23/15, A = 23/30 (unequal conductivities compensated by R1):
    # Choose d1=1/3, d2=2/3, lam1=1, lam2=1/2? Note: lam1 > lam2 needed for d2 > d1 & R1 > 0.
    # Try d1=1/3, d2=2/3, lam1=3/2, lam2=1:
    #   R1 = d1*d2*(l1-l2)/((d2-d1)*l1*l2) = (2/9)*(1/2)/((1/3)*(3/2)) = (1/9)/(1/2) = 2/9
    # Try d1=2/5, d2=3/5, lam1=3, lam2=1/2 -> check clean witness giving S=23/15, A=23/30:
    # Let d1=1/3, d2=2/3, lam1=5/3, lam2=5/6? Let's verify exact witness:
    # d1=2/5, d2=3/5, lam1=3, lam2=1 => R1 = (6/25)*(2)/((1/5)*3) = (12/25)/(3/5) = 4/5.
    # S = (2/5)/3 + 4/5 + (3/5)/1 = 2/15 + 12/15 + 9/15 = 23/15.
    # A = (2/5)^2/(6) + (3/5)*(2/15 + 4/5) + (3/5)^2/2
    #   = 4/150 + (3/5)*(14/15) + 9/50 = 2/75 + 42/75 + 27/150 = 44/75 + 27/150 = 115/150 = 23/30 = S/2.
    wd1 = Fraction(2, 5)
    wd2 = Fraction(3, 5)
    wl1 = THREE
    wl2 = ONE
    wR1 = Fraction(4, 5)
    wS = frac_div(wd1, wl1) + wR1 + frac_div(wd2, wl2)
    wA = frac_div(wd1 * wd1, TWO * wl1) + wd2 * (frac_div(wd1, wl1) + wR1) + frac_div(wd2 * wd2, TWO * wl2)
    ok_w = (wS == Fraction(23, 15)) and (wA == Fraction(23, 30)) and (TWO * wA == wS)

    # Also verify Siasiev Table 1 Geometry I (3-layer symmetric slab) satisfies A = S/2:
    # widths=(1/4, 1/2, 1/4), lams=(9/5, 7/10, 9/5), R=(1/10, 1/10)
    g1_d = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)]
    g1_l = [Fraction(9, 5), Fraction(7, 10), Fraction(9, 5)]
    g1_R = [Fraction(1, 10), Fraction(1, 10)]
    S_g1 = ZERO
    A_g1 = ZERO
    r_prev = ZERO
    for idx in range(3):
        dr = frac_div(g1_d[idx], g1_l[idx])
        A_g1 = A_g1 + g1_d[idx] * (r_prev + frac_div(dr, TWO))
        r_prev = r_prev + dr
        if idx < 2:
            r_prev = r_prev + g1_R[idx]
    S_g1 = r_prev
    ok_g1 = (TWO * A_g1 == S_g1)

    ok = ok_univ and ok_w and ok_g1
    return (ok, "2layer_A=S/2_equiv_eq29+witness(S=23/15,A=23/30)+GeomI_balanced")


# ---------------------------------------------------------------------------
# Gate C06: Exact Sec. 3.3 Nonuniqueness Counterexample Integration
# ---------------------------------------------------------------------------

def slab2_functionals(q_layer1, q_layer2, a, lam1, lam2, R1):
    # Two-layer slab on [0, 1] with interface at x=a.
    # r(x) = x/lam1 on [0, a]; r(x) = a/lam1 + R1 + (x-a)/lam2 on [a, 1].
    S = frac_div(a, lam1) + R1 + frac_div(ONE - a, lam2)
    A = frac_div(a * a, TWO * lam1) + (ONE - a) * (frac_div(a, lam1) + R1) + frac_div((ONE - a) * (ONE - a), TWO * lam2)

    # P = int_0^a q1 + int_a^1 q2
    P = poly_integrate(q_layer1, ZERO, a) + poly_integrate(q_layer2, a, ONE)

    # Phi = int_0^1 (S - r(s)) Q(s) ds
    # On [0, a]: S - r(s) = S - (1/lam1)*s
    w_phi_1 = [S, -frac_inv(lam1)]
    # On [a, 1]: S - r(s) = (1 - s)/lam2
    w_phi_2 = [frac_inv(lam2), -frac_inv(lam2)]
    Phi = poly_integrate(poly_mul(w_phi_1, q_layer1), ZERO, a) + poly_integrate(poly_mul(w_phi_2, q_layer2), a, ONE)

    # b(s) = int_s^1 (r(x) - r(s)) dx:
    # On [a, 1]: r(x) - r(s) = (x - s)/lam2 => b(s) = (1 - s)^2 / (2*lam2)
    inv_2l2 = frac_inv(TWO * lam2)
    b2 = [inv_2l2, -TWO * inv_2l2, inv_2l2]
    # On [0, a]: b(s) = int_s^a (x-s)/lam1 dx + int_a^1 [a/lam1 + R1 + (x-a)/lam2 - s/lam1] dx
    #   = (a - s)^2 / (2*lam1) + (1 - a)*(a/lam1 + R1 - s/lam1) + (1 - a)^2 / (2*lam2)
    inv_2l1 = frac_inv(TWO * lam1)
    b1_c0 = a * a * inv_2l1 + (ONE - a) * (frac_div(a, lam1) + R1) + (ONE - a) * (ONE - a) * inv_2l2
    b1_c1 = -frac_div(a, lam1) - frac_div(ONE - a, lam1)  # = -1/lam1
    b1_c2 = inv_2l1
    b1 = [b1_c0, b1_c1, b1_c2]
    B = poly_integrate(poly_mul(b1, q_layer1), ZERO, a) + poly_integrate(poly_mul(b2, q_layer2), a, ONE)
    return (S, A, P, Phi, B)


def check_c06_sec33_exact_counterexample():
    # Siasiev Sec. 3.3: d=1, a=2/5, lam1=1, lam2=5, R=7/20, z1=1/3, z2=1/20
    a = Fraction(2, 5)
    lam1 = ONE
    lam2 = Fraction(5, 1)
    R1 = Fraction(7, 20)
    den = 5178454591
    p_ex = [THREE, Fraction(-60787558760, den), Fraction(46100088000, den)]

    # Verify -1 < p_ex(x) <= 3 on [0, 1] (endpoints and vertex):
    v0 = poly_eval(p_ex, ZERO)
    v1 = poly_eval(p_ex, ONE)
    x_vert = frac_div(-p_ex[1], TWO * p_ex[2])
    vv = poly_eval(p_ex, x_vert)
    ok_pos = (
        ZERO < x_vert < ONE
        and v0 == THREE
        and v1 > Fraction(-1, 1)
        and v1 <= THREE
        and vv > Fraction(-1, 1)
        and vv <= THREE
    )

    # Difference source Q+ - Q- = 2 * p_ex(x) on both layers:
    q_diff = [TWO * c for c in p_ex]
    S, A, P_d, Phi_d, B_d = slab2_functionals(q_diff, q_diff, a, lam1, lam2, R1)
    # Eq. (24): G(z) = (2z+S)*Y(z) = P*z^2 + (A*P + Phi - 2*B)*z + (A*Phi - S*B)
    a1_d = A * P_d + Phi_d - TWO * B_d
    a0_d = A * Phi_d - S * B_d

    # Expected: P_d * (z - 1/3) * (z - 1/20) = P_d * (z^2 - 23/60 z + 1/60)
    expected_P = Fraction(1016560786, den)
    ok_id = (
        S == Fraction(87, 100)
        and A == Fraction(566, 1000)
        and P_d == expected_P
        and a1_d == expected_P * Fraction(-23, 60)
        and a0_d == expected_P * Fraction(1, 60)
    )
    # Verify nonzero separation at z3 = 1/8:
    z3 = Fraction(1, 8)
    G_z3 = P_d * z3 * z3 + a1_d * z3 + a0_d
    ok_z3 = (G_z3 < ZERO)

    ok = ok_pos and ok_id and ok_z3
    return (ok, "Sec33_Q+-_strictly_pos+G_diff==1016560786/5178454591*(z-1/3)*(z-1/20)")


# ---------------------------------------------------------------------------
# Gate C07: Theorem 1/2 Exact Recovery & Eq. (30) Bias Law on Table 2 Tests
# ---------------------------------------------------------------------------

def check_c07_recovery_and_bias_law():
    # Test 2 & Test 3 in Geometry II (a=2/5, lam1=1, lam2=5, R=7/20):
    #   Test 2: q1=16, q2=0 => P = 32/5
    #   Test 3: q1=0, q2=32/3 => P = 32/5
    a = Fraction(2, 5)
    lam1 = ONE
    lam2 = Fraction(5, 1)
    R1 = Fraction(7, 20)
    z1 = Fraction(1, 3)
    z2 = Fraction(1, 20)
    z3 = Fraction(1, 8)

    # Matched optimal nominal pair from Sec. 4.3:
    zL1 = Fraction(1, 20)
    zR1 = Fraction(818, 3915)
    zL2 = ONE
    zR2 = ONE

    ok_all = True
    biases = []
    for (q1, q2) in (([Fraction(16, 1)], [ZERO]), ([ZERO], [Fraction(32, 3)])):
        S, A, P, Phi, B = slab2_functionals(q1, q2, a, lam1, lam2, R1)
        if P != Fraction(32, 5):
            ok_all = False

        # Symmetric observations Y(z) via Eq. (19) and Eq. (20)-(21)
        C = frac_div(P * A, TWO) + frac_div(Phi - frac_div(P * S, TWO), TWO) - B
        D = (Phi - frac_div(P * S, TWO)) * (A - frac_div(S, TWO))

        def Y_sym(z):
            return frac_div((z + A) * (z * P + Phi), TWO * z + S) - B

        Y1, Y2, Y3 = Y_sym(z1), Y_sym(z2), Y_sym(z3)
        # Check Eq. (20) canonical form matches Eq. (19) at all 3 points:
        for zv, Yv in ((z1, Y1), (z2, Y2), (z3, Y3)):
            canon = frac_div(P * zv, TWO) + C + frac_div(D, TWO * zv + S)
            if Yv != canon:
                ok_all = False

        # 2-point symmetric estimate & Eq. (30) exact bias law:
        P_hat2 = TWO * frac_div(Y2 - Y1, z2 - z1)
        bias_expected = frac_div(-FOUR * D, (TWO * z1 + S) * (TWO * z2 + S))
        if (P_hat2 - P) != bias_expected:
            ok_all = False
        biases.append(P_hat2 - P)

        # 3-point symmetric Eq. (25) exact recovery:
        P_c3 = (
            frac_div((TWO * z1 + S) * Y1, (z1 - z2) * (z1 - z3))
            + frac_div((TWO * z2 + S) * Y2, (z2 - z1) * (z2 - z3))
            + frac_div((TWO * z3 + S) * Y3, (z3 - z1) * (z3 - z2))
        )
        if P_c3 != P:
            ok_all = False

        # 2-point matched Eq. (33) exact recovery:
        gam1 = frac_div(zL1 + A, zL1 + zR1 + S)
        gam2 = frac_div(zL2 + A, zL2 + zR2 + S)
        if gam1 != gam2:
            ok_all = False
        Ym1 = gam1 * zR1 * P + gam1 * Phi - B
        Ym2 = gam2 * zR2 * P + gam2 * Phi - B
        P_a2 = frac_div(Ym2 - Ym1, gam1 * (zR2 - zR1))
        if P_a2 != P:
            ok_all = False

    # Verify opposite-sign biases on Test 2 (< 0) and Test 3 (> 0):
    ok_signs = (biases[0] < ZERO) and (biases[1] > ZERO)
    ok = ok_all and ok_signs
    return (ok, "Eq20_canon+Eq30_bias_opposite_signs+Eq25_Pc3==Eq33_Pa2==32/5")


# ---------------------------------------------------------------------------
# CLI & Main Runner
# ---------------------------------------------------------------------------

def parse_args(argv):
    mutate_id = 0
    negative_flag = 0
    i = 1
    while i < len(argv):
        arg = argv[i]
        if arg == "--negative":
            negative_flag = 1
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
    return (mutate_id, negative_flag)


def main():
    mutate_id, negative_flag = parse_args(sys.argv)
    script_path = __file__

    gates = [
        ("C00_AST_SELF_AUDIT", check_c00_ast_self_audit(script_path)),
        ("C01_LAMBDA3_COLLAPSE_AND_SOS_OPT", check_c01_lambda3_collapse_and_sos_opt(mutate_id, negative_flag)),
        ("C02_EXACT_WITNESS_AND_SEC43_BENCHMARK", check_c02_witness_and_siasiev_sec43(mutate_id)),
        ("C03_CORNER_BREAKDOWN_AND_SEC52_BOUNDS", check_c03_corner_breakdown_and_sec52(mutate_id)),
        ("C04_F_OBS_S_AND_ZL_MONOTONICITY", check_c04_f_obs_monotonicity()),
        ("C05_2LAYER_SYMMETRY_CRITERION_AND_WITNESS", check_c05_2layer_symmetry_criterion(mutate_id)),
        ("C06_SEC33_EXACT_NONUNIQUENESS_COUNTEREX", check_c06_sec33_exact_counterexample()),
        ("C07_THM1_THM2_RECOVERY_AND_EQ30_BIAS", check_c07_recovery_and_bias_law()),
    ]

    lines = [
        "HEAT_SLAB_DESIGN_REPLAY | arXiv:2612.34611v1",
        "SCOPE: (steady multilayer & thickness-averaged observation model ONLY; design optimality under model assumptions)",
        "MODE: mutate=" + str(mutate_id) + " negative=" + str(negative_flag),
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
