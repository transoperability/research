#!/usr/bin/env python3
"""
Pure stdlib exact rational interval-arithmetic verification for:
Depolarizing-Induced Entanglement-Breaking Thresholds, Coherence-Loss Ordering,
and Tightened Two-Way Bounds for Depolarized Generalized Amplitude-Damping Channels.

Exact rational compliance:
 - 0 float literals or float() calls
 - 0 `/` (ast.Div) and 0 `//` (ast.FloorDiv)
 - 0 assert statements (ast.Assert)
 - 0 eval / exec calls
 - 0 third-party dependencies (pure stdlib only)
Passes identically under `/usr/bin/python3 -I -B` and `-I -B -O`.
"""

import json
import math
from fractions import Fraction

SCALE_SQRT = 1 << 96


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def frac_inv(q):
    require(q != 0, "division by zero")
    if q.numerator > 0:
        return Fraction(q.denominator, q.numerator)
    return Fraction(-q.denominator, -q.numerator)


def frac_div(a, b):
    return a * frac_inv(b)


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
    return iv_mul(a, (frac_inv(b[1]), frac_inv(b[0])))


def iv_abs(a):
    if a[0] >= 0:
        return a
    if a[1] <= 0:
        return (-a[1], -a[0])
    return (Fraction(0), max(-a[0], a[1]))


def iv_max0(a):
    return (max(Fraction(0), a[0]), max(Fraction(0), a[1]))


def iv_sqrt_rat(q):
    require(q >= 0, f"negative sqrt {q}")
    if q == 0:
        return (Fraction(0), Fraction(0))
    num, den = q.numerator, q.denominator
    k = math.isqrt(num * den * SCALE_SQRT * SCALE_SQRT)
    denom = den * SCALE_SQRT
    return (Fraction(k, denom), Fraction(k + 1, denom))


def iv_sqrt(a):
    lo = iv_sqrt_rat(max(Fraction(0), a[0]))[0]
    hi = iv_sqrt_rat(max(Fraction(0), a[1]))[1]
    return (lo, hi)


def iv_max(a, b):
    return (max(a[0], b[0]), max(a[1], b[1]))


def ln_rat_unit(y):
    z = frac_div(y - 1, y + 1)
    M = 20
    s = Fraction(0)
    z2 = z * z
    zp = z
    for j in range(M):
        s += frac_div(zp, Fraction(2 * j + 1))
        zp *= z2
    s *= 2
    abs_z = abs(z)
    err = frac_div(2 * (abs_z ** (2 * M + 1)), Fraction(2 * M + 1) * (1 - z2))
    return (s - err, s + err)


LN2_IV = iv_add(
    iv_mul((Fraction(2), Fraction(2)), ln_rat_unit(Fraction(4, 3))),
    ln_rat_unit(Fraction(9, 8)),
)


def ln_rat_iv(q):
    require(q > 0, f"nonpositive log arg {q}")
    e = 0
    y = q
    two3 = Fraction(2, 3)
    four3 = Fraction(4, 3)
    while y > four3:
        y *= Fraction(1, 2)
        e += 1
    while y < two3:
        y *= 2
        e -= 1
    base = ln_rat_unit(y)
    shift = iv_mul((Fraction(e), Fraction(e)), LN2_IV)
    return iv_add(base, shift)


def iv_round(a, scale=SCALE_SQRT):
    lo_q, _ = divmod(a[0].numerator * scale, a[0].denominator)
    hi_q, hi_r = divmod(a[1].numerator * scale, a[1].denominator)
    return (Fraction(lo_q, scale), Fraction(hi_q + (1 if hi_r > 0 else 0), scale))


def log2_iv(a):
    require(a[0] > 0, "log2 interval nonpositive")
    a_r = iv_round(a)
    lo = iv_div(ln_rat_iv(a_r[0]), LN2_IV)[0]
    hi = iv_div(ln_rat_iv(a_r[1]), LN2_IV)[1]
    return iv_round((lo, hi))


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
    return (min(h2_rat_iv(lo_c)[0], h2_rat_iv(hi_c)[0]), Fraction(1))


def beta_iv(lam_iv):
    clamped = (max(Fraction(1, 2), lam_iv[0]), max(Fraction(1, 2), lam_iv[1]))
    return iv_sub((Fraction(1), Fraction(1)), h2_iv(clamped))


def exp_rat_iv(x):
    require(x <= 0, "exp_rat_iv requires x <= 0")
    if x == 0:
        return (Fraction(1), Fraction(1))
    M = 28
    s = Fraction(1)
    term = Fraction(1)
    for k in range(1, M + 1):
        term = frac_div(term * x, Fraction(k))
        s += term
    rem = frac_div(abs(x) ** (M + 1), Fraction(math.factorial(M + 1)))
    return (s - rem, s + rem)


def pow_rat_iv(u, exp_frac):
    require(0 < u < 1 and exp_frac > 0, "bad pow args")
    ln_u = ln_rat_iv(u)
    prod = iv_mul((exp_frac, exp_frac), ln_u)

    def exp_neg(z):
        require(z <= 0, "exp_neg requires z <= 0")
        k = 1
        scaled = z
        while scaled < Fraction(-1, 2):
            scaled *= Fraction(1, 2)
            k *= 2
        iv = exp_rat_iv(scaled)
        res = iv
        step = 1
        while step < k:
            res = iv_mul(res, res)
            step *= 2
        return res

    return (exp_neg(prod[0])[0], exp_neg(prod[1])[1])


def b_sec_iv(u):
    if u <= 0 or u >= 1:
        return (Fraction(0), Fraction(0))
    exp_f = frac_div(u, 1 - u)
    upow = pow_rat_iv(u, exp_f)
    inside = iv_add((Fraction(1), Fraction(1)), iv_mul((1 - u, 1 - u), upow))
    return log2_iv(inside)


def depolarized_choi_diag(g, q, lam):
    """Diagonal (a, b, c, d) of 2 * J(D_lam o G_{g,q})."""
    u = 1 - lam
    half_lam = lam * Fraction(1, 2)
    a = u * (1 - g * q) + half_lam
    b = u * (g * q) + half_lam
    c = u * (g * (1 - q)) + half_lam
    d = u * (1 - g * (1 - q)) + half_lam
    return (a, b, c, d)


def check_dep_eb_condition(g, q, lam):
    """Exact PPT check: (1-lam)^2*(1-g) <= b(lam)*c(lam)."""
    _, b, c, _ = depolarized_choi_diag(g, q, lam)
    lhs = ((1 - lam) ** 2) * (1 - g)
    rhs = b * c
    return (lhs <= rhs, lhs, rhs)


def lam_eb_iv(g, q):
    """Exact interval for lam_EB(g, q) = 1 - u_EB(g, q)."""
    if 1 - g <= (g ** 2) * q * (1 - q):
        return (Fraction(0), Fraction(0))
    A = 3 - 2 * g - 4 * (g ** 2) * q * (1 - q)
    disc = (2 - g) ** 2 - 4 * (g ** 2) * q * (1 - q)
    sqrt_disc = iv_sqrt_rat(disc)
    num_iv = iv_add((-(1 - g), -(1 - g)), sqrt_disc)
    u_iv = iv_div(num_iv, (A, A))
    return iv_sub((Fraction(1), Fraction(1)), u_iv)


def eta_eb_iv(g, q):
    """Exact interval for 2*eta_EB(g, q) = 1 - g*sqrt(q*(1-q))/sqrt(1-g)."""
    num_sq = (g ** 2) * q * (1 - q)
    den_sq = 1 - g
    ratio_iv = iv_sqrt_rat(frac_div(num_sq, den_sq))
    return iv_sub((Fraction(1), Fraction(1)), ratio_iv)


def eval_dep_mixture(g, q, lam, w1, g1, p, t):
    """Exact interval verification of a depolarized GAD Choi mixture."""
    a, b, c, d = depolarized_choi_diag(g, q, lam)
    wp = p + t
    we = 1 - w1 - wp
    require(w1 >= 0 and wp > 0 and we >= 0, "invalid mixture weights")
    ar = a - w1 - p
    br = b - t
    cr = c - w1 * g1 - t
    dr = d - w1 * (1 - g1) - p
    require(ar >= 0 and br >= 0 and cr >= 0 and dr >= 0, "negative residual diagonal")
    require(ar + br == we and cr + dr == we, "trace preservation failed")

    cstar_sq = min(ar * dr, br * cr)
    cstar_iv = iv_sqrt_rat(cstar_sq)

    s_g = iv_sqrt_rat(1 - g)
    e_g = iv_mul((1 - lam, 1 - lam), s_g)
    if w1 > 0:
        s_g1 = iv_sqrt_rat(1 - g1)
        e_1 = iv_mul((w1, w1), s_g1)
        e_iv = iv_sub(e_g, e_1)
    else:
        e_iv = e_g

    abs_e_iv = iv_abs(e_iv)
    ep_iv = iv_max0(iv_sub(abs_e_iv, cstar_iv))
    require(ep_iv[1] <= p, f"Pauli Bell probability positivity failed: |e_P|={ep_iv[1]} > p={p}")

    num_iv = iv_max(iv_add((p, p), ep_iv), (t, t))
    lam_iv = iv_div(num_iv, (2 * wp, 2 * wp))
    b_pauli = iv_mul((wp, wp), beta_iv(lam_iv))
    if w1 > 0:
        b_ad = iv_mul((w1, w1), b_sec_iv(g1))
        u_iv = iv_add(b_ad, b_pauli)
    else:
        u_iv = b_pauli
    return {
        "u_iv": u_iv,
        "cstar_sq": cstar_sq,
        "bc": b * c,
        "we": we,
    }


def ceil_micro(frac):
    num = frac.numerator * 1000000
    den = frac.denominator
    q, r = divmod(num, den)
    return q + (1 if r > 0 else 0)


def floor_micro(frac):
    num = frac.numerator * 1000000
    den = frac.denominator
    q, _ = divmod(num, den)
    return q


def main():
    # Baseline 7 channels with lam_sub, lam_sup, and baseline U_cvx^+(0)
    rows = [
        ("R1", Fraction(1, 2), Fraction(1, 4), Fraction(1, 5), Fraction(1, 2), 235979, 239197),
        ("R2", Fraction(3, 4), Fraction(7, 20), Fraction(1, 10), Fraction(1, 4), 31059, 51307),
        ("R3", Fraction(4, 5), Fraction(1, 4), Fraction(1, 10), Fraction(1, 5), 27979, 57601),
        ("R4", Fraction(4, 5), Fraction(9, 20), Fraction(1, 20), Fraction(1, 10), 2791, 12807),
        ("R5", Fraction(17, 20), Fraction(1, 4), Fraction(1, 50), Fraction(1, 25), 1785, 12552),
        ("R6", Fraction(6, 7), Fraction(1, 4), Fraction(1, 200), Fraction(1, 50), 235, 4300),
        ("R7", Fraction(9, 10), Fraction(13, 100), Fraction(1, 100), Fraction(1, 50), 1330, 5424),
    ]

    results = []
    for name, g, q, lam_sub, lam_sup, u0_pub, l0_pub in rows:
        leb = lam_eb_iv(g, q)
        two_eta = eta_eb_iv(g, q)
        # Theorem 2: strict ordering lam_EB < 2*eta_EB
        require(leb[1] < two_eta[0], f"{name} ordering lam_EB < 2*eta_EB failed")

        # Theorem 1: sub-threshold non-EB and super-threshold EB
        eb_sub, _, _ = check_dep_eb_condition(g, q, lam_sub)
        eb_sup, _, _ = check_dep_eb_condition(g, q, lam_sup)
        require((not eb_sub) and eb_sup, f"{name} sub/sup EB check failed")

        # Theorem 3: canonical boundary point w1=0, p=(1-lam)*(1-g), t=0
        p_canon = (1 - lam_sub) * (1 - g)
        res_canon = eval_dep_mixture(g, q, lam_sub, Fraction(0), Fraction(0), p_canon, Fraction(0))
        require(res_canon["cstar_sq"] == res_canon["bc"], f"{name} canonical c_*^2 != b*c")
        u_sub_hi = ceil_micro(res_canon["u_iv"][1])
        require(u_sub_hi < u0_pub < l0_pub, f"{name} strict tightening failed: {u_sub_hi} vs {u0_pub}")

        results.append({
            "row": name,
            "lam_eb_lo_1e6": floor_micro(leb[0]),
            "lam_eb_hi_1e6": ceil_micro(leb[1]),
            "two_eta_eb_lo_1e6": floor_micro(two_eta[0]),
            "two_eta_eb_hi_1e6": ceil_micro(two_eta[1]),
            "lam_sub": str(lam_sub),
            "lam_sup": str(lam_sup),
            "u_dep_hi_1e6": u_sub_hi,
            "u0_hi_1e6": u0_pub,
        })

    # Positive Controls (3/3)
    pos_ctrl = 0
    # PC1: Maximum depolarization lam = 1 makes any (g, q) EB
    require(check_dep_eb_condition(Fraction(1, 100), Fraction(1, 100), Fraction(1))[0], "PC1 failed")
    pos_ctrl += 1
    # PC2: Symmetric bath q = 1/2, g = 1/2 -> u_EB = (2*sqrt(2)-1)*2/7 -> check bracket
    leb_sym = lam_eb_iv(Fraction(1, 2), Fraction(1, 2))
    require(floor_micro(leb_sym[0]) == 477592 and ceil_micro(leb_sym[1]) == 477593, f"PC2 failed: {leb_sym}")
    pos_ctrl += 1
    # PC3: At lam = 0, p_canon = 1 - g gives c_*^2 = g^2*q*(1-q)
    res_lam0 = eval_dep_mixture(Fraction(6, 7), Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0), Fraction(1, 7), Fraction(0))
    require(res_lam0["cstar_sq"] == Fraction(36, 49) * Fraction(3, 16), "PC3 failed")
    pos_ctrl += 1

    # Negative Controls (3/3) — pure boolean checks without try/except
    neg_ctrl = 0
    # NC1: sub-threshold (6/7, 1/4, 1/200) must fail EB condition
    if not check_dep_eb_condition(Fraction(6, 7), Fraction(1, 4), Fraction(1, 200))[0]:
        neg_ctrl += 1
    # NC2: excess p=1/2 at (6/7, 1/4, 1/200) violates residual nonnegativity (a_r < 0)
    a_nc2, _, _, d_nc2 = depolarized_choi_diag(Fraction(6, 7), Fraction(1, 4), Fraction(1, 200))
    if min(a_nc2, d_nc2) - Fraction(1, 2) < 0:
        neg_ctrl += 1
    # NC3: insufficient p=1/100 at (1/2, 1/4, 0) violates |e_P| <= p
    res_nc3_cstar = iv_sqrt_rat(min(
        (Fraction(7, 8) - Fraction(1, 100)) * (Fraction(5, 8) - Fraction(1, 100)),
        Fraction(1, 8) * Fraction(3, 8)
    ))
    ep_nc3 = iv_sub(iv_sqrt_rat(Fraction(1, 2)), res_nc3_cstar)
    if ep_nc3[0] > Fraction(1, 100):
        neg_ctrl += 1
    require(neg_ctrl == 3, f"Negative controls failed: {neg_ctrl}/3")

    # Sharpness Controls (2/2) around lam_EB(6/7, 1/4) ~ 0.011685
    sharpness = 0
    eb_lo, _, _ = check_dep_eb_condition(Fraction(6, 7), Fraction(1, 4), Fraction(116, 10000))
    eb_hi, _, _ = check_dep_eb_condition(Fraction(6, 7), Fraction(1, 4), Fraction(117, 10000))
    require((not eb_lo) and eb_hi, "Sharpness S1 failed")
    sharpness += 1
    # S2: R6 tightening ratio > 2x at lam_sub = 1/200
    require(results[5]["u_dep_hi_1e6"] * 2 < results[5]["u0_hi_1e6"], "Sharpness S2 failed")
    sharpness += 1

    report = {
        "status": "PASS",
        "pos_ctrl": pos_ctrl,
        "neg_ctrl": neg_ctrl,
        "sharpness": sharpness,
        "rows": results,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
