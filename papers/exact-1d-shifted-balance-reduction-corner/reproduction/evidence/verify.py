#!/usr/bin/env python3
"""
Exact rational interval-arithmetic verification:
1D shifted-balance reduction, corner exclusion, and upward-detuned hybrid
dominance in generalized amplitude-damping capacity bounds.

Pure Python 3.9+ stdlib, exact integer/rational AST compliant:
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


def eval_w0_bal_1d_lower(g, q, t_lo, t_hi):
    p_lo = t_lo + (1 - g)
    p_hi = t_hi + (1 - g)
    br_lo = g * q - t_hi
    br_hi = g * q - t_lo
    cr_lo = g * (1 - q) - t_hi
    cr_hi = g * (1 - q) - t_lo
    if br_hi < 0 or cr_hi < 0 or p_hi > 1 - g * (1 - q):
        return None
    br_hi_c = max(Fraction(0), br_hi)
    cr_hi_c = max(Fraction(0), cr_hi)
    c_hi = iv_sqrt_rat(br_hi_c * cr_hi_c)[1]
    e_iv = iv_sqrt_rat(1 - g)
    eP_lo = max(Fraction(0), e_iv[0] - c_hi)
    if eP_lo > p_hi:
        return None
    wP_lo = p_lo + t_lo
    wP_hi = p_hi + t_hi
    lam_lo = frac_div(max(p_lo + eP_lo, t_lo), 2 * wP_hi)
    lam_hi = frac_div(max(p_hi + e_iv[1], t_hi), 2 * wP_lo)
    b_lo = beta_iv((lam_lo, min(Fraction(1), lam_hi)))[0]
    return wP_lo * b_lo


def ceil_1e6(q):
    num = q.numerator * 1000000
    den = q.denominator
    return int_floordiv(num + den - 1, den)


def floor_1e6(q):
    num = q.numerator * 1000000
    den = q.denominator
    return int_floordiv(num, den)


def run_all():
    results = {}

    # 1. Theorem 1: Exact 1D Shifted-Balance Reduction Identities
    # Verify p_max - t_max == Delta_1 in both regimes gamma(1-2q) >= w1*gamma1 and < w1*gamma1
    id_cases = [
        (Fraction(1, 2), Fraction(1, 5), Fraction(27, 50), Fraction(11, 20)),   # gamma(1-2q)=3/10 > w1*g1=297/1000
        (Fraction(13, 20), Fraction(1, 4), Fraction(2, 5), Fraction(31, 40)),    # gamma(1-2q)=13/40 > w1*g1=31/100
        (Fraction(3, 5), Fraction(2, 5), Fraction(1, 2), Fraction(1, 2)),      # gamma(1-2q)=3/25 < w1*g1=1/4
    ]
    for g, q, w1, g1 in id_cases:
        delta1 = 1 - g - w1 * (1 - g1)
        t_max = min(g * q, g * (1 - q) - w1 * g1)
        p_max = min(1 - g * q - w1, 1 - g * (1 - q) - w1 * (1 - g1))
        require(p_max - t_max == delta1, "p_max - t_max != Delta_1")
    results["theorem1_identity_cases"] = len(id_cases)

    # Verify below-balance monotonicity witness: at (7/10, 3/20), w1=0, t=1/200,
    # increasing p below Delta_1 = 3/10 strictly decreases U_cvx while c_star is constant.
    g_m, q_m = Fraction(3, 4), Fraction(1, 5)
    t_m = Fraction(1, 20)
    u_below1, c_b1, _ = eval_cvx_iv(g_m, q_m, Fraction(0), Fraction(1, 2), Fraction(27, 100), t_m)
    u_below2, c_b2, _ = eval_cvx_iv(g_m, q_m, Fraction(0), Fraction(1, 2), Fraction(29, 100), t_m)
    u_bal_m, c_bm, _ = eval_cvx_iv(g_m, q_m, Fraction(0), Fraction(1, 2), Fraction(30, 100), t_m)
    require(c_b1 == c_b2 and c_b2 == c_bm, "below-balance c_star not constant")
    require(u_bal_m[1] < u_below2[0] and u_below2[1] < u_below1[0], "below-balance strict decrease failed")

    # 2. Theorem 2: Exact 1D Interval Lower Bounds on U_{w1=0,min} (N=256 subintervals)
    # Sharpening the three hybrid dominance points from -H3
    w0_1d_cases = [
        (Fraction(7, 10), Fraction(3, 20), Fraction(16, 25), Fraction(19, 25), Fraction(1, 4), 162934),
        (Fraction(18, 25), Fraction(3, 20), Fraction(16, 25), Fraction(39, 50), Fraction(61, 250), 139956),
        (Fraction(3, 4), Fraction(1, 5), Fraction(11, 25), Fraction(41, 50), Fraction(29, 100), 76639),
    ]
    N_1D = 256
    w0_1d_rows = []
    for g, q, w1, g1, p, prev_lb in w0_1d_cases:
        t_bal = p - (1 - g - w1 * (1 - g1))
        u_hyb, _, _ = eval_cvx_iv(g, q, w1, g1, p, t_bal)
        u_st = U_star_iv(g, q)
        require(u_hyb[1] < u_st[0], "hybrid failed to beat U_star")

        w0_min_lb = Fraction(1)
        valid_sub = 0
        t_cap = g * q
        for k in range(N_1D):
            t0 = frac_div(t_cap * k, N_1D)
            t1 = frac_div(t_cap * (k + 1), N_1D)
            lb = eval_w0_bal_1d_lower(g, q, t0, t1)
            if lb is not None:
                valid_sub += 1
                if lb < w0_min_lb:
                    w0_min_lb = lb
        require(valid_sub > 0, "no valid 1D subintervals")
        lb_1e6 = floor_1e6(w0_min_lb)
        require(lb_1e6 > prev_lb, "1D bound failed to sharpen 2D box bound")
        require(u_hyb[1] < w0_min_lb, "hybrid failed to beat 1D w1=0 lower bound")
        w0_1d_rows.append({
            "g": str(g), "q": str(q),
            "U_hyb_upper_1e6": ceil_1e6(u_hyb[1]),
            "U_w0_1d_lower_1e6": lb_1e6,
            "U_w0_prev_2d_1e6": prev_lb,
            "U_star_lower_1e6": floor_1e6(u_st[0]),
        })
    results["theorem2_1d_sharpening"] = w0_1d_rows

    # 3. Theorem 3: Upward-Detuned (g1 > g) Hybrid Dominance in Intermediate Damping (g <= gamma_c)
    upward_cases = [
        (Fraction(1, 2), Fraction(1, 5), Fraction(27, 50), Fraction(11, 20), Fraction(1, 10), False),
        (Fraction(1, 2), Fraction(3, 10), Fraction(8, 25), Fraction(5, 8), Fraction(3, 20), True),
        (Fraction(3, 5), Fraction(3, 10), Fraction(33, 100), Fraction(29, 40), Fraction(9, 50), True),
        (Fraction(7, 10), Fraction(1, 4), Fraction(39, 100), Fraction(4, 5), Fraction(83, 500), True),
        (Fraction(13, 20), Fraction(1, 4), Fraction(2, 5), Fraction(31, 40), Fraction(4, 25), True),
    ]
    upward_rows = []
    for g, q, w1, g1, t, w0_expected in upward_cases:
        require(g * g + 4 * g - 4 < 0, "point not in intermediate-damping regime gamma < gamma_c")
        require(g1 > g, "upward detuning requires g1 > g")
        p = t + (1 - g) - w1 * (1 - g1)
        u_hyb, _, _ = eval_cvx_iv(g, q, w1, g1, p, t)
        u_st = U_star_iv(g, q)
        require(u_hyb[1] < u_st[0], "upward-detuned hybrid failed to beat U_star")

        sg = iv_sqrt_rat(1 - g)
        rhs_thr = iv_sub(sg, (1 - g, 1 - g))
        rhs_sq = iv_mul(rhs_thr, rhs_thr)
        lhs_sq = g * g * q * (1 - q)
        if w0_expected:
            require(lhs_sq > rhs_sq[1], "expected w1=0 feasible above gamma_P")
            w0_lb = Fraction(1)
            for k in range(N_1D):
                t0 = frac_div(g * q * k, N_1D)
                t1 = frac_div(g * q * (k + 1), N_1D)
                lb = eval_w0_bal_1d_lower(g, q, t0, t1)
                if lb is not None and lb < w0_lb:
                    w0_lb = lb
            require(u_hyb[1] < w0_lb, "upward-detuned hybrid failed to beat w1=0 1D lower bound")
            w0_lb_1e6 = floor_1e6(w0_lb)
        else:
            require(lhs_sq < rhs_sq[0], "expected w1=0 infeasible below gamma_P")
            w0_lb_1e6 = -1

        upward_rows.append({
            "g": str(g), "q": str(q), "w1": str(w1), "g1": str(g1), "p": str(p), "t": str(t),
            "U_hyb_upper_1e6": ceil_1e6(u_hyb[1]),
            "U_w0_1d_lower_1e6": w0_lb_1e6,
            "U_star_lower_1e6": floor_1e6(u_st[0]),
        })
    results["theorem3_upward_hybrid"] = upward_rows

    # 4. POSITIVE_CONTROL (>= 3)
    # POSITIVE_CONTROL 1: Symmetric point (1/2, 1/2) on balance line t = gamma/2 = 1/4 gives P_gamma(1/2)
    u_sym, _, _ = eval_cvx_iv(Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(3, 4), Fraction(1, 4))
    p_sym = P_gamma_iv(Fraction(1, 2))
    require(u_sym[0] <= p_sym[1] and p_sym[0] <= u_sym[1], "POSITIVE_CONTROL 1 symmetric P_gamma mismatch")

    # POSITIVE_CONTROL 2: p_max - t_max == Delta_1 in Case B (gamma(1-2q) < w1*gamma1)
    g_p2, q_p2, w1_p2, g1_p2 = Fraction(3, 5), Fraction(2, 5), Fraction(1, 2), Fraction(1, 2)
    require(g_p2 * (1 - 2 * q_p2) < w1_p2 * g1_p2, "POSITIVE_CONTROL 2 not in Case B")
    require(
        min(1 - g_p2 * q_p2 - w1_p2, 1 - g_p2 * (1 - q_p2) - w1_p2 * (1 - g1_p2))
        - min(g_p2 * q_p2, g_p2 * (1 - q_p2) - w1_p2 * g1_p2)
        == 1 - g_p2 - w1_p2 * (1 - g1_p2),
        "POSITIVE_CONTROL 2 Case B identity failed",
    )

    # POSITIVE_CONTROL 3: Below-balance partial derivative witness at (3/4, 1/5)
    u_b3a, c_b3a, _ = eval_cvx_iv(Fraction(3, 4), Fraction(1, 5), Fraction(0), Fraction(1, 2), Fraction(345, 1000), Fraction(1, 10))
    u_b3b, c_b3b, _ = eval_cvx_iv(Fraction(3, 4), Fraction(1, 5), Fraction(0), Fraction(1, 2), Fraction(348, 1000), Fraction(1, 10))
    require(c_b3a == c_b3b and u_b3b[1] < u_b3a[0], "POSITIVE_CONTROL 3 below-balance monotonicity failed")
    results["pos_ctrl_count"] = 3

    # 5. NEGATIVE_CONTROL (>= 3)
    # NEGATIVE_CONTROL 1: At (1/2, 1/5), w1=0 is strictly infeasible (gamma < gamma_P)
    sg_n1 = iv_sqrt_rat(Fraction(1, 2))
    rhs_n1 = iv_sub(sg_n1, (Fraction(1, 2), Fraction(1, 2)))
    require(Fraction(1, 4) * Fraction(4, 25) < iv_mul(rhs_n1, rhs_n1)[0], "NEGATIVE_CONTROL 1 failed")

    # NEGATIVE_CONTROL 2: At (1/2, 1/5) with w1=27/50, g1=11/20, p=357/1000, overshooting t_bal=1/10 to 101/1000 violates br >= 0
    require(Fraction(1, 2) * Fraction(1, 5) - Fraction(101, 1000) < 0, "NEGATIVE_CONTROL 2 failed")

    # NEGATIVE_CONTROL 3: At (3/5, 2/5) w1=0, corner t = gamma*q = 6/25, p = 16/25 gives strictly higher U_cvx than interior balance point
    u_corner, _, _ = eval_cvx_iv(Fraction(3, 5), Fraction(2, 5), Fraction(0), Fraction(1, 2), Fraction(16, 25), Fraction(6, 25))
    u_int_opt, _, _ = eval_cvx_iv(Fraction(3, 5), Fraction(2, 5), Fraction(0), Fraction(1, 2), Fraction(617, 1000), Fraction(217, 1000))
    require(u_int_opt[1] < u_corner[0], "NEGATIVE_CONTROL 3 corner exclusion failed")
    results["neg_ctrl_count"] = 3

    # 6. SHARPNESS (>= 2)
    # SHARPNESS 1: At (3/4, 1/5), 1D reduction widens certified gap over w1=0 from 0.000063 to > 0.020 bits/use (> 300x)
    gap_old = 76639 - w0_1d_rows[2]["U_hyb_upper_1e6"]
    gap_new = w0_1d_rows[2]["U_w0_1d_lower_1e6"] - w0_1d_rows[2]["U_hyb_upper_1e6"]
    require(gap_new > 300 * gap_old, "SHARPNESS 1 >300x gap widening failed")

    # SHARPNESS 2: At (1/2, 3/10), hybrid (0.218738) strictly beats both U_star (0.222652) and U_w0_1d_lower (0.273+)
    require(upward_rows[1]["U_hyb_upper_1e6"] < upward_rows[1]["U_star_lower_1e6"], "SHARPNESS 2 U_star failed")
    require(upward_rows[1]["U_w0_1d_lower_1e6"] - upward_rows[1]["U_hyb_upper_1e6"] > 50000, "SHARPNESS 2 w0 gap failed")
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
