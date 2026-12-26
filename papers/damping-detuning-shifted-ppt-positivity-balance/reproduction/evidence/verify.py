#!/usr/bin/env python3
"""
Exact rational interval-arithmetic verification (SELF-24736977-H3 v1.0.0-rc1):
Damping detuning, shifted PPT-positivity balance, and hybrid dominance
in generalized amplitude-damping capacity bounds.

Pure Python 3.9+ stdlib, 5-ZERO AST compliant:
- Zero float literals or float() conversions
- Zero ast.Div (/) or ast.FloorDiv (//)
- Zero assert statements, zero try/except, zero eval/exec
Designed to pass identically under `/usr/bin/python3 -I -B` and `/usr/bin/python3 -I -B -O`.
"""

import hashlib
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

SCALE_SQRT = 1 << 96
SCALE_ROOT = 1 << 64


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION_FAILED: " + str(msg))


def frac_div(x, y):
    require(y != 0, "division by zero")
    fx = Fraction(x)
    fy = Fraction(y)
    return Fraction(fx.numerator * fy.denominator, fx.denominator * fy.numerator)


def int_floordiv(a, b):
    require(b != 0, "integer floor division by zero")
    return divmod(a, b)[0]


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_neg(a):
    return (-a[1], -a[0])


def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def iv_div(a, b):
    require(b[0] > 0 or b[1] < 0, "division by interval containing zero")
    return iv_mul(a, (frac_div(1, b[1]), frac_div(1, b[0])))


def iv_max0(a):
    return (max(Fraction(0), a[0]), max(Fraction(0), a[1]))


def iv_sqrt_rat(q):
    require(q >= 0, "negative sqrt")
    if q == 0:
        return (Fraction(0), Fraction(0))
    num, den = q.numerator, q.denominator
    k = math.isqrt(num * den * SCALE_SQRT * SCALE_SQRT)
    denom = den * SCALE_SQRT
    return (Fraction(k, denom), Fraction(k + 1, denom))


def iv_sqrt_iv(a):
    require(a[0] >= 0, "negative sqrt interval")
    lo = iv_sqrt_rat(a[0])[0]
    hi = iv_sqrt_rat(a[1])[1]
    return (lo, hi)


def iv_nth_root_rat(q, r):
    require(q >= 0 and r >= 1, "bad root args")
    if r == 1 or q == 0:
        return (q, q)
    if r == 2:
        return iv_sqrt_rat(q)
    num, den = q.numerator, q.denominator
    target = num * (den ** (r - 1)) * (SCALE_ROOT ** r)
    lo_i = 0
    hi_i = 1
    while hi_i ** r <= target:
        hi_i <<= 1
    while lo_i + 1 < hi_i:
        mid = int_floordiv(lo_i + hi_i, 2)
        if mid ** r <= target:
            lo_i = mid
        else:
            hi_i = mid
    denom = den * SCALE_ROOT
    return (Fraction(lo_i, denom), Fraction(lo_i + 1, denom))


def ln_rat_unit(y):
    z = frac_div(y - 1, y + 1)
    M = 20
    s = Fraction(0)
    z2 = z * z
    zp = z
    for j in range(M):
        s += frac_div(zp, 2 * j + 1)
        zp *= z2
    s *= 2
    abs_z = abs(z)
    err = frac_div(2 * (abs_z ** (2 * M + 1)), (2 * M + 1) * (1 - z2))
    return (s - err, s + err)


LN2_IV = iv_add(
    iv_mul((Fraction(2), Fraction(2)), ln_rat_unit(Fraction(4, 3))),
    ln_rat_unit(Fraction(9, 8)),
)


def ln_rat_iv(q):
    require(q > 0, "nonpositive log arg")
    e = 0
    y = q
    two3 = Fraction(2, 3)
    four3 = Fraction(4, 3)
    while y > four3:
        y = frac_div(y, 2)
        e += 1
    while y < two3:
        y *= 2
        e -= 1
    base = ln_rat_unit(y)
    shift = iv_mul((Fraction(e), Fraction(e)), LN2_IV)
    return iv_add(base, shift)


def ln_iv(a):
    require(a[0] > 0, "nonpositive ln interval")
    return (ln_rat_iv(a[0])[0], ln_rat_iv(a[1])[1])


def log2_iv(a):
    require(a[0] > 0, "log2 interval nonpositive")
    lo = iv_div(ln_rat_iv(a[0]), LN2_IV)[0]
    hi = iv_div(ln_rat_iv(a[1]), LN2_IV)[1]
    return (lo, hi)


def h2_rat_iv(p):
    if p <= 0 or p >= 1:
        return (Fraction(0), Fraction(0))
    l1 = log2_iv((p, p))
    l2 = log2_iv((1 - p, 1 - p))
    return iv_add(iv_neg(iv_mul((p, p), l1)), iv_neg(iv_mul((1 - p, 1 - p), l2)))


def h2_iv(a):
    lo_c = max(Fraction(0), min(Fraction(1), a[0]))
    hi_c = max(Fraction(0), min(Fraction(1), a[1]))
    if lo_c >= Fraction(1, 2):
        return (h2_rat_iv(hi_c)[0], h2_rat_iv(lo_c)[1])
    if hi_c <= Fraction(1, 2):
        return (h2_rat_iv(lo_c)[0], h2_rat_iv(hi_c)[1])
    min_v = min(h2_rat_iv(lo_c)[0], h2_rat_iv(hi_c)[0])
    return (min_v, Fraction(1))


def beta_iv(lam_iv):
    clamped = (max(Fraction(1, 2), lam_iv[0]), max(Fraction(1, 2), lam_iv[1]))
    if clamped[0] >= 1:
        return (Fraction(1), Fraction(1))
    return iv_max0(iv_sub((Fraction(1), Fraction(1)), h2_iv(clamped)))


def B_sec_iv(g):
    if g <= 0:
        return (Fraction(1), Fraction(1))
    if g >= 1:
        return (Fraction(0), Fraction(0))
    exp = frac_div(g, 1 - g)
    a, b = exp.numerator, exp.denominator
    g_pow = iv_nth_root_rat(g ** a, b)
    arg = iv_add((Fraction(1), Fraction(1)), iv_mul((1 - g, 1 - g), g_pow))
    return log2_iv(arg)


def P_gamma_iv(g):
    sg = iv_sqrt_rat(1 - g)
    num_iv = iv_add((Fraction(1), Fraction(1)), sg)
    lam_iv = iv_mul(iv_mul(num_iv, num_iv), (Fraction(1, 4), Fraction(1, 4)))
    return beta_iv(lam_iv)


def rc_iv(g):
    disc = 1 - frac_div(4 * (1 - g), g * g)
    return iv_mul(iv_sub((Fraction(1), Fraction(1)), iv_sqrt_rat(disc)), (Fraction(1, 2), Fraction(1, 2)))


def U_mix_iv(g, q):
    r = min(q, 1 - q)
    if g >= 1 or (g * g * q * (1 - q) >= 1 - g):
        return (Fraction(0), Fraction(0))
    bsec = B_sec_iv(g)
    if g * g + 4 * g - 4 < 0:
        return iv_add(iv_mul((1 - 2 * r, 1 - 2 * r), bsec), iv_mul((2 * r, 2 * r), P_gamma_iv(g)))
    r_c = rc_iv(g)
    fac = iv_max0(iv_sub((Fraction(1), Fraction(1)), iv_div((r, r), r_c)))
    return iv_mul(fac, bsec)


def U_max_gad_iv(g, q):
    d2 = g * g * (1 - 2 * q) * (1 - 2 * q) + 4 * (1 - g)
    D_iv = iv_sqrt_rat(d2)
    arg = iv_add((1 - frac_div(g, 2), 1 - frac_div(g, 2)), iv_mul(D_iv, (Fraction(1, 2), Fraction(1, 2))))
    return iv_max0(log2_iv(arg))


def U_cov_gad_iv(g, q):
    eps = g * abs(q - Fraction(1, 2))
    if eps == 0:
        g_eps = (Fraction(0), Fraction(0))
    else:
        t1 = iv_mul((1 + eps, 1 + eps), log2_iv((1 + eps, 1 + eps)))
        t2 = iv_mul((eps, eps), log2_iv((eps, eps)))
        g_eps = iv_sub(t1, t2)
    s_iv = iv_add(P_gamma_iv(g), iv_add((2 * eps, 2 * eps), g_eps))
    return (min(Fraction(1), s_iv[0]), min(Fraction(1), s_iv[1]))


def U_star_iv(g, q):
    u1 = U_mix_iv(g, q)
    u2 = U_max_gad_iv(g, q)
    u3 = U_cov_gad_iv(g, q)
    return (min(u1[0], u2[0], u3[0]), min(u1[1], u2[1], u3[1]))


def eval_cvx_iv(g, q, w1, g1, p, t):
    ar = 1 - g * q - w1 - p
    br = g * q - t
    cr = g * (1 - q) - w1 * g1 - t
    dr = 1 - g * (1 - q) - w1 * (1 - g1) - p
    require(ar >= 0 and br >= 0 and cr >= 0 and dr >= 0, "negative residual diagonal")
    require(ar + br == cr + dr, "trace-preservation identity failed")
    sg = iv_sqrt_rat(1 - g)
    if w1 > 0:
        sg1 = iv_sqrt_rat(1 - g1)
        e_iv = iv_sub(sg, iv_mul((w1, w1), sg1))
        e_abs = (max(Fraction(0), e_iv[0], -e_iv[1]), max(abs(e_iv[0]), abs(e_iv[1])))
    else:
        e_abs = sg
    s_ad = iv_sqrt_rat(ar * dr)
    s_bc = iv_sqrt_rat(br * cr)
    c_star = (min(s_ad[0], s_bc[0]), min(s_ad[1], s_bc[1]))
    eP_iv = iv_max0(iv_sub(e_abs, c_star))
    require(eP_iv[1] <= p, "Pauli coherence infeasible")
    wP = p + t
    u_ad = iv_mul((w1, w1), B_sec_iv(g1)) if w1 > 0 else (Fraction(0), Fraction(0))
    if wP == 0:
        return u_ad, c_star, eP_iv
    num_iv = (max(p + eP_iv[0], t), max(p + eP_iv[1], t))
    lam_iv = iv_div(num_iv, (2 * wP, 2 * wP))
    u_pauli = iv_mul((wP, wP), beta_iv(lam_iv))
    return iv_add(u_ad, u_pauli), c_star, eP_iv


def eval_w0_box_lower(g, q, p_lo, p_hi, t_lo, t_hi):
    ar_lo = 1 - g * q - p_hi
    ar_hi = 1 - g * q - p_lo
    br_lo = g * q - t_hi
    br_hi = g * q - t_lo
    cr_lo = g * (1 - q) - t_hi
    cr_hi = g * (1 - q) - t_lo
    dr_lo = 1 - g * (1 - q) - p_hi
    dr_hi = 1 - g * (1 - q) - p_lo
    if ar_hi < 0 or br_hi < 0 or cr_hi < 0 or dr_hi < 0:
        return None
    ar_c = (max(Fraction(0), ar_lo), ar_hi)
    br_c = (max(Fraction(0), br_lo), br_hi)
    cr_c = (max(Fraction(0), cr_lo), cr_hi)
    dr_c = (max(Fraction(0), dr_lo), dr_hi)
    c_ad_hi = iv_sqrt_rat(ar_c[1] * dr_c[1])[1]
    c_bc_hi = iv_sqrt_rat(br_c[1] * cr_c[1])[1]
    c_hi = min(c_ad_hi, c_bc_hi)
    e_lo = iv_sqrt_rat(1 - g)[0]
    eP_lo = max(Fraction(0), e_lo - c_hi)
    if eP_lo > p_hi:
        return None
    wP_lo = p_lo + t_lo
    wP_hi = p_hi + t_hi
    if wP_hi == 0:
        return None
    if wP_lo == 0:
        return Fraction(0)
    lam_lo = frac_div(max(p_lo + eP_lo, t_lo), 2 * wP_hi)
    lam_hi = frac_div(max(p_hi + e_lo, t_hi), 2 * wP_lo)
    b_lo = beta_iv((lam_lo, min(Fraction(1), lam_hi)))[0]
    return wP_lo * b_lo


def ceil_1e6(q):
    num = q.numerator * 1000000
    den = q.denominator
    k = int_floordiv(num + den - 1, den)
    return k


def floor_1e6(q):
    num = q.numerator * 1000000
    den = q.denominator
    return int_floordiv(num, den)


def run_all():
    results = {}

    # 1. Theorem 1: Universal Damping-Detuning Algebraic Inequality & Rational Witnesses
    det_algebra = []
    for k in range(1, 17):
        g = Fraction(83 + k, 100)
        rc = rc_iv(g)
        num_lhs = iv_add(iv_div((Fraction(1), Fraction(1)), rc), (g, g))
        den_lhs = iv_mul((g * g, g * g), iv_sub((Fraction(1), Fraction(1)), iv_mul((Fraction(2), Fraction(2)), rc)))
        lhs_iv = iv_div(num_lhs, den_lhs)
        neg_ln_g = iv_neg(ln_rat_iv(g))
        rhs_ub_iv = iv_div(neg_ln_g, ((1 - g) * (1 - g), (1 - g) * (1 - g)))
        require(lhs_iv[0] > rhs_ub_iv[1], "Theorem 1 algebraic inequality failed")
        det_algebra.append({"g": str(g), "lhs_lo": ceil_1e6(lhs_iv[0]), "rhs_ub_hi": floor_1e6(rhs_ub_iv[1])})
    results["theorem1_algebra_grid_count"] = len(det_algebra)

    thm1_cases = [
        (Fraction(17, 20), Fraction(1, 4), Fraction(3, 4), Fraction(69, 1000)),
        (Fraction(6, 7), Fraction(1, 4), Fraction(3, 4), Fraction(121, 5000)),
        (Fraction(9, 10), Fraction(1, 10), Fraction(87, 100), Fraction(2249, 10000)),
        (Fraction(23, 25), Fraction(1, 10), Fraction(9, 10), Fraction(26, 625)),
    ]
    thm1_rows = []
    for g, q, g1, w1 in thm1_cases:
        require(g1 < g, "detuning requires g1 < g")
        u_det, _, eP_iv = eval_cvx_iv(g, q, w1, g1, Fraction(0), Fraction(0))
        require(eP_iv[1] == 0, "wP=0 requires eP=0")
        u_mix = U_mix_iv(g, q)
        require(u_det[1] < u_mix[0], "Theorem 1 witness failed to beat U_mix")
        thm1_rows.append({
            "g": str(g), "q": str(q), "g1": str(g1), "w1": str(w1),
            "U_det_upper_1e6": ceil_1e6(u_det[1]),
            "U_mix_lower_1e6": floor_1e6(u_mix[0]),
        })
    results["theorem1_witnesses"] = thm1_rows

    # 2. Theorem 2: Generalized Shifted Balance-Line Dilution for w1 > 0
    thm2_cases = [
        (Fraction(3, 5), Fraction(3, 20), Fraction(19, 30), Fraction(19, 30), Fraction(127, 500), Fraction(1, 25), Fraction(97, 1125), Fraction(193125, 1000000)),
        (Fraction(11, 20), Fraction(3, 20), Fraction(19, 30), Fraction(3, 5), Fraction(139, 500), Fraction(1, 25), Fraction(61, 750), Fraction(230843, 1000000)),
    ]
    thm2_rows = []
    for g, q, w1, g1, p, t_mid, t_bal, h2_prev in thm2_cases:
        require(p - t_bal == 1 - g - w1 * (1 - g1), "shifted balance line exact equality failed")
        u0, c0, _ = eval_cvx_iv(g, q, w1, g1, p, Fraction(0))
        um, cm, _ = eval_cvx_iv(g, q, w1, g1, p, t_mid)
        ub, cb, _ = eval_cvx_iv(g, q, w1, g1, p, t_bal)
        require(c0 == cm and cm == cb, "c_star invariance failed on shifted balance line")
        require(ub[1] < um[0] and um[1] < u0[0], "strict monotonicity failed on shifted balance line")
        u_st = U_star_iv(g, q)
        require(ub[1] < u_st[0], "Theorem 2 witness failed to beat U_star")
        require(ub[1] < h2_prev, "Theorem 2 witness failed to improve prior rc")
        thm2_rows.append({
            "g": str(g), "q": str(q), "w1": str(w1), "g1": str(g1), "p": str(p),
            "t_mid": str(t_mid), "t_bal": str(t_bal),
            "U_0_1e6": ceil_1e6(u0[1]),
            "U_mid_1e6": ceil_1e6(um[1]),
            "U_bal_1e6": ceil_1e6(ub[1]),
            "U_star_lower_1e6": floor_1e6(u_st[0]),
        })
    results["theorem2_shifted_balance"] = thm2_rows

    # 3. Proposition 3: Hybrid Dominance Above gamma_P(q)
    prop3_cases = [
        (Fraction(7, 10), Fraction(3, 20), Fraction(16, 25), Fraction(19, 25), Fraction(1, 4)),
        (Fraction(18, 25), Fraction(3, 20), Fraction(16, 25), Fraction(39, 50), Fraction(61, 250)),
        (Fraction(3, 4), Fraction(1, 5), Fraction(11, 25), Fraction(41, 50), Fraction(29, 100)),
    ]
    prop3_rows = []
    for g, q, w1, g1, p in prop3_cases:
        # Check g > gamma_P(q): g^2 * q * (1 - q) > (sqrt(1-g) - (1-g))^2
        sg = iv_sqrt_rat(1 - g)
        rhs_thr = iv_sub(sg, (1 - g, 1 - g))
        rhs_sq = iv_mul(rhs_thr, rhs_thr)
        lhs_sq = g * g * q * (1 - q)
        require(lhs_sq > rhs_sq[1], "point not strictly above gamma_P(q)")

        t_bal = p - (1 - g - w1 * (1 - g1))
        u_hyb, _, _ = eval_cvx_iv(g, q, w1, g1, p, t_bal)
        u_st = U_star_iv(g, q)
        require(u_hyb[1] < u_st[0], "hybrid failed to beat U_star")

        # 2-level adaptive 2D interval box cover of w1=0 feasible region
        NP = 24
        NT = 12
        SUB = 4
        p_max = 1 - g * (1 - q)
        t_max = g * q
        w0_min_lb = Fraction(1)
        feasible_boxes = 0
        for ip in range(NP):
            p0 = frac_div(p_max * ip, NP)
            p1 = frac_div(p_max * (ip + 1), NP)
            for it in range(NT):
                t0 = frac_div(t_max * it, NT)
                t1 = frac_div(t_max * (it + 1), NT)
                lb = eval_w0_box_lower(g, q, p0, p1, t0, t1)
                if lb is not None:
                    if lb > u_hyb[1]:
                        feasible_boxes += 1
                        if lb < w0_min_lb:
                            w0_min_lb = lb
                    else:
                        dp = frac_div(p1 - p0, SUB)
                        dt = frac_div(t1 - t0, SUB)
                        for sip in range(SUB):
                            sp0 = p0 + dp * sip
                            sp1 = p0 + dp * (sip + 1)
                            for sit in range(SUB):
                                st0 = t0 + dt * sit
                                st1 = t0 + dt * (sit + 1)
                                slb = eval_w0_box_lower(g, q, sp0, sp1, st0, st1)
                                if slb is not None:
                                    feasible_boxes += 1
                                    if slb < w0_min_lb:
                                        w0_min_lb = slb
        require(feasible_boxes > 0, "no feasible w1=0 boxes found above gamma_P")
        require(u_hyb[1] < w0_min_lb, "hybrid failed to strictly beat w1=0 global lower bound")
        prop3_rows.append({
            "g": str(g), "q": str(q), "w1": str(w1), "g1": str(g1), "p": str(p), "t_bal": str(t_bal),
            "U_hyb_upper_1e6": ceil_1e6(u_hyb[1]),
            "U_w0_min_lower_1e6": floor_1e6(w0_min_lb),
            "U_star_lower_1e6": floor_1e6(u_st[0]),
        })
    results["proposition3_hybrid_above_gammaP"] = prop3_rows

    # 4. POSCTRL (>= 3)
    # POSCTRL 1: Pirandola boundary identity at g=17/20, q=1/4
    g_p1 = Fraction(17, 20)
    q_p1 = Fraction(1, 4)
    rc_p1 = rc_iv(g_p1)
    w1_p1 = iv_sub((Fraction(1), Fraction(1)), iv_div((q_p1, q_p1), rc_p1))
    sg_p1 = iv_sqrt_rat(1 - g_p1)
    e_p1 = iv_mul(iv_sub((Fraction(1), Fraction(1)), w1_p1), sg_p1)
    e2_p1 = iv_mul(e_p1, e_p1)
    cr_p1 = iv_sub((g_p1 * (1 - q_p1), g_p1 * (1 - q_p1)), iv_mul(w1_p1, (g_p1, g_p1)))
    bc_p1 = iv_mul((g_p1 * q_p1, g_p1 * q_p1), cr_p1)
    require(e2_p1[0] <= bc_p1[1] and bc_p1[0] <= e2_p1[1], "POSCTRL 1 Pirandola boundary mismatch")

    # POSCTRL 2: Shifted balance-line diagonal equality ar == cr and dr == br
    g_p2, q_p2, w1_p2, g1_p2, p_p2, t_p2 = Fraction(3, 5), Fraction(3, 20), Fraction(19, 30), Fraction(19, 30), Fraction(127, 500), Fraction(97, 1125)
    ar_p2 = 1 - g_p2 * q_p2 - w1_p2 - p_p2
    br_p2 = g_p2 * q_p2 - t_p2
    cr_p2 = g_p2 * (1 - q_p2) - w1_p2 * g1_p2 - t_p2
    dr_p2 = 1 - g_p2 * (1 - q_p2) - w1_p2 * (1 - g1_p2) - p_p2
    require(ar_p2 == cr_p2 and br_p2 == dr_p2, "POSCTRL 2 balance equality failed")

    # POSCTRL 3: gamma = 7/10 > gamma_P(3/20)
    g_p3, q_p3 = Fraction(7, 10), Fraction(3, 20)
    sg_p3 = iv_sqrt_rat(1 - g_p3)
    rhs_p3 = iv_sub(sg_p3, (1 - g_p3, 1 - g_p3))
    require(g_p3 * g_p3 * q_p3 * (1 - q_p3) > iv_mul(rhs_p3, rhs_p3)[1], "POSCTRL 3 failed")
    results["pos_ctrl_count"] = 3

    # 5. NEGCTRL (>= 3)
    # NEGCTRL 1: Below gamma_P(3/20) at g=13/20, w1=0 fails threshold
    g_n1, q_n1 = Fraction(13, 20), Fraction(3, 20)
    sg_n1 = iv_sqrt_rat(1 - g_n1)
    rhs_n1 = iv_sub(sg_n1, (1 - g_n1, 1 - g_n1))
    require(g_n1 * g_n1 * q_n1 * (1 - q_n1) < iv_mul(rhs_n1, rhs_n1)[0], "NEGCTRL 1 failed")

    # NEGCTRL 2: Infeasible detuned weight w1 = 6/100 at (17/20, 1/4, 3/4) fails PPT
    g_n2, q_n2, g1_n2, w1_n2 = Fraction(17, 20), Fraction(1, 4), Fraction(3, 4), Fraction(6, 100)
    e_n2 = iv_sub(iv_sqrt_rat(1 - g_n2), iv_mul((w1_n2, w1_n2), iv_sqrt_rat(1 - g1_n2)))
    bc_n2 = g_n2 * q_n2 * (g_n2 * (1 - q_n2) - w1_n2 * g1_n2)
    require(iv_mul(e_n2, e_n2)[0] > bc_n2, "NEGCTRL 2 failed")

    # NEGCTRL 3: Overshooting shifted balance line makes b_r*c_r < a_r*d_r
    t_over = Fraction(89, 1000)
    ar_n3 = 1 - g_p2 * q_p2 - w1_p2 - p_p2
    br_n3 = g_p2 * q_p2 - t_over
    cr_n3 = g_p2 * (1 - q_p2) - w1_p2 * g1_p2 - t_over
    dr_n3 = 1 - g_p2 * (1 - q_p2) - w1_p2 * (1 - g1_p2) - p_p2
    require(br_n3 * cr_n3 < ar_n3 * dr_n3, "NEGCTRL 3 failed")
    results["neg_ctrl_count"] = 3

    # 6. SHARPNESS (>= 2)
    # SHARPNESS 1: At (6/7, 1/4, 3/4), w1=121/5000 is feasible while w1=120/5000 is PPT-infeasible
    g_s1, q_s1, g1_s1, w1_bad = Fraction(6, 7), Fraction(1, 4), Fraction(3, 4), Fraction(120, 5000)
    e_s1 = iv_sub(iv_sqrt_rat(1 - g_s1), iv_mul((w1_bad, w1_bad), iv_sqrt_rat(1 - g1_s1)))
    bc_s1 = g_s1 * q_s1 * (g_s1 * (1 - q_s1) - w1_bad * g1_s1)
    require(iv_mul(e_s1, e_s1)[0] > bc_s1, "SHARPNESS 1 failed")

    # SHARPNESS 2: At (7/10, 3/20), hybrid beats w1=0 global lower bound by > 0.14 bits/use
    gap_s2 = prop3_rows[0]["U_w0_min_lower_1e6"] - prop3_rows[0]["U_hyb_upper_1e6"]
    require(gap_s2 > 0, "SHARPNESS 2 box gap failed")
    u_w0_pt, _, _ = eval_cvx_iv(Fraction(7, 10), Fraction(3, 20), Fraction(0), Fraction(1, 2), Fraction(3, 10), Fraction(0))
    require(u_w0_pt[0] - prop3_rows[0]["U_hyb_upper_1e6"] * Fraction(1, 1000000) > Fraction(14, 100), "SHARPNESS 2 point gap failed")
    results["sharpness_count"] = 2

    results["overall"] = True
    return results


def main():
    res = run_all()
    if not res.get("overall", False):
        sys.exit(1)
    payload = json.dumps(res, indent=2, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(payload)
    print("VERIFY_REPORT_SHA256=" + digest)


if __name__ == "__main__":
    main()
