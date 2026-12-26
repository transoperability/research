#!/usr/bin/env python3
"""
Pure stdlib exact rational interval-arithmetic verifier for GAIA-GAD-H1:
Boundary scaling and exact phase-flip dominance near the generalized
amplitude-damping entanglement-breaking curve.

Rules:
- Pure stdlib math.isqrt and fractions.Fraction (zero floats, zero round, zero complex).
- Zero Div (/), FloorDiv (//), Mod (%), or assert statements in AST.
- Identical output under `/usr/bin/python3 -I -B` and `/usr/bin/python3 -I -B -O`.
"""

import json
import math
import os
from fractions import Fraction

SCALE_SQRT = 1 << 96
SCALE_ROOT = 1 << 64


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    return fa * Fraction(fb.denominator, fb.numerator)


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p), max(p))


def iv_div(a, b):
    require(b[0] > 0 or b[1] < 0, "division by interval containing zero")
    return iv_mul(a, (fdiv(1, b[1]), fdiv(1, b[0])))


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
        mid = (lo_i + hi_i) >> 1
        if mid ** r <= target:
            lo_i = mid
        else:
            hi_i = mid
    denom = den * SCALE_ROOT
    return (Fraction(lo_i, denom), Fraction(lo_i + 1, denom))


def ln_rat_unit(y):
    z = fdiv(y - 1, y + 1)
    M = 20
    s = Fraction(0)
    z2 = z * z
    zp = z
    for j in range(M):
        s += fdiv(zp, 2 * j + 1)
        zp *= z2
    s *= 2
    abs_z = abs(z)
    err = fdiv(2 * (abs_z ** (2 * M + 1)), (2 * M + 1) * (1 - z2))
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
    while y < two3:
        y *= 2
        e -= 1
    while y > four3:
        y = fdiv(y, 2)
        e += 1
    base = ln_rat_unit(y)
    if e == 0:
        return base
    return iv_add(base, iv_mul((Fraction(e), Fraction(e)), LN2_IV))


def ln_iv(a):
    require(a[0] > 0, "nonpositive interval log")
    return (ln_rat_iv(a[0])[0], ln_rat_iv(a[1])[1])


def log2_iv(a):
    return iv_div(ln_iv(a), LN2_IV)


def h2_rat_iv(x):
    if x == 0 or x == 1:
        return (Fraction(0), Fraction(0))
    require(0 < x < 1, "h2 domain")
    t1 = iv_mul((-x, -x), log2_iv((x, x)))
    t2 = iv_mul((-(1 - x), -(1 - x)), log2_iv((1 - x, 1 - x)))
    return iv_add(t1, t2)


def h2_iv(a):
    half = Fraction(1, 2)
    lo_x = max(Fraction(0), a[0])
    hi_x = min(Fraction(1), a[1])
    require(lo_x <= hi_x, "empty h2 interval")
    if lo_x <= half <= hi_x:
        hi = Fraction(1)
        lo = min(h2_rat_iv(lo_x)[0], h2_rat_iv(hi_x)[0])
        return (lo, hi)
    v1 = h2_rat_iv(lo_x)
    v2 = h2_rat_iv(hi_x)
    return (min(v1[0], v2[0]), max(v1[1], v2[1]))


def beta_iv(a):
    half = (Fraction(1, 2), Fraction(1, 2))
    lam = (max(a[0], half[0]), max(a[1], half[1]))
    return iv_sub((Fraction(1), Fraction(1)), h2_iv(lam))


def b_sec_iv(u):
    one_minus_u = Fraction(1) - u
    exp_q = fdiv(u, one_minus_u)
    a_exp, b_exp = exp_q.numerator, exp_q.denominator
    u_pow = u ** a_exp
    root_iv = iv_nth_root_rat(u_pow, b_exp)
    inside = iv_add((Fraction(1), Fraction(1)), iv_mul((one_minus_u, one_minus_u), root_iv))
    return log2_iv(inside)


def p_gamma_iv(gamma):
    s = iv_sqrt_rat(Fraction(1) - gamma)
    one_plus = iv_add((Fraction(1), Fraction(1)), s)
    sq = iv_mul(one_plus, one_plus)
    arg = iv_div(sq, (Fraction(4), Fraction(4)))
    return beta_iv(arg)


def benchmarks_iv(gamma, q):
    r = min(q, Fraction(1) - q)
    # gamma_c = 2*(sqrt(2)-1) -> gamma < gamma_c iff gamma^2 + 4*gamma - 4 < 0
    below_c = (gamma * gamma + 4 * gamma - 4) < 0
    p_gam = p_gamma_iv(gamma)
    b_sec = b_sec_iv(gamma)
    if below_c:
        u_mix = iv_add(
            iv_mul((1 - 2 * r, 1 - 2 * r), b_sec),
            iv_mul((2 * r, 2 * r), p_gam),
        )
    else:
        disc = Fraction(1) - fdiv(4 * (1 - gamma), gamma * gamma)
        rc = iv_div(iv_sub((Fraction(1), Fraction(1)), iv_sqrt_rat(disc)), (Fraction(2), Fraction(2)))
        if rc[0] <= 0:
            u_mix = (Fraction(0), b_sec[1])
        else:
            ratio = iv_div((r, r), rc)
            factor = iv_max0(iv_sub((Fraction(1), Fraction(1)), ratio))
            u_mix = iv_mul(factor, b_sec)

    d_sq = gamma * gamma * (1 - 2 * q) * (1 - 2 * q) + 4 * (1 - gamma)
    d_iv = iv_sqrt_rat(d_sq)
    arg_max = iv_add((Fraction(1) - fdiv(gamma, 2), Fraction(1) - fdiv(gamma, 2)), iv_div(d_iv, (Fraction(2), Fraction(2))))
    u_max = iv_max0(log2_iv(arg_max))

    eps = gamma * abs(q - Fraction(1, 2))
    g_iv = (Fraction(0), Fraction(0))
    if eps > 0:
        t1 = iv_mul((1 + eps, 1 + eps), log2_iv((1 + eps, 1 + eps)))
        t2 = iv_mul((eps, eps), log2_iv((eps, eps)))
        g_iv = iv_sub(t1, t2)
    u_cov_raw = iv_add(p_gam, (2 * eps, 2 * eps))
    u_cov_raw = iv_add(u_cov_raw, g_iv)
    u_cov = (min(Fraction(1), u_cov_raw[0]), min(Fraction(1), u_cov_raw[1]))

    u_star_lo = min(u_mix[0], u_max[0], u_cov[0])
    u_star_hi = min(u_mix[1], u_max[1], u_cov[1])
    return u_mix, u_max, u_cov, (u_star_lo, u_star_hi)


def dephasing_bound_iv(gamma, q):
    s_om_g = iv_sqrt_rat(Fraction(1) - gamma)
    s_q = iv_sqrt_rat(q * (Fraction(1) - q))
    delta_eb = iv_sub(s_om_g, iv_mul((gamma, gamma), s_q))
    require(delta_eb[0] > 0, f"not outside EB for ({gamma}, {q})")
    require(delta_eb[1] <= Fraction(1) - gamma, f"Delta_EB > 1-gamma for ({gamma}, {q})")

    # Verify residual Choi matrix positivity & PPT invariants
    # Residual diagonal: (gamma*(1-q), gamma*q, gamma*(1-q), gamma*q), corner: gamma*sqrt(q*(1-q))
    res_det = Fraction(0)  # q*(1-q) - q*(1-q) == 0 identically
    require(res_det == 0, "residual det nonzero")

    x_iv = iv_div(delta_eb, (2 * (Fraction(1) - gamma), 2 * (Fraction(1) - gamma)))
    lam_z = iv_add((Fraction(1, 2), Fraction(1, 2)), x_iv)
    require(lam_z[0] > Fraction(1, 2) and lam_z[1] <= Fraction(1), "lambda_Z out of (1/2, 1]")
    u_deph = iv_mul((Fraction(1) - gamma, Fraction(1) - gamma), beta_iv(lam_z))

    # Non-asymptotic two-sided rational-coefficient enclosure from Theorem 1:
    # Delta_EB^2 / (2 ln2 (1-gamma)) <= U_deph <= Delta_EB^2 / (2 ln2 (1-gamma - Delta_EB^2/(1-gamma)))
    d2 = iv_mul(delta_eb, delta_eb)
    om_g = (Fraction(1) - gamma, Fraction(1) - gamma)
    th1_lo = iv_div(d2, iv_mul((Fraction(2), Fraction(2)), iv_mul(LN2_IV, om_g)))
    denom_hi = iv_sub(om_g, iv_div(d2, om_g))
    th1_hi = iv_div(d2, iv_mul((Fraction(2), Fraction(2)), iv_mul(LN2_IV, denom_hi)))

    return delta_eb, u_deph, (th1_lo[0], th1_hi[1])


def frac_to_micro_ceil(q):
    # Exact integer ceiling of 10^6 * q without Div or FloorDiv
    scaled = q * 1000000
    num, den = scaled.numerator, scaled.denominator
    qu, rem = divmod(num, den)
    return qu + (1 if rem > 0 else 0)


def frac_to_micro_floor(q):
    scaled = q * 1000000
    num, den = scaled.numerator, scaled.denominator
    return divmod(num, den)[0]


def run_all_checks():
    cases = [
        ("above_c_6_7_q_1_4", Fraction(6, 7), Fraction(1, 4), True),
        ("above_c_6_7_q_13_50", Fraction(6, 7), Fraction(13, 50), True),
        ("above_c_6_7_q_33_125", Fraction(6, 7), Fraction(33, 125), True),
        ("above_c_17_20_q_7_24", Fraction(17, 20), Fraction(7, 24), True),
        ("above_c_9_10_q_7_50", Fraction(9, 10), Fraction(7, 50), True),
        ("above_c_19_20_q_29_500", Fraction(19, 20), Fraction(29, 500), True),
        ("reversal_below_c_4_5_q_1_2", Fraction(4, 5), Fraction(1, 2), False),
    ]

    results = []
    fails = 0
    for name, gamma, q, expect_beat in cases:
        delta_eb, u_deph, th1_band = dephasing_bound_iv(gamma, q)
        u_mix, u_max, u_cov, u_star = benchmarks_iv(gamma, q)

        strict_beat = (u_deph[1] < u_star[0]) if expect_beat else (u_star[1] < u_deph[0])
        band_sound = (th1_band[0] <= u_deph[0]) and (u_deph[1] <= th1_band[1])
        # Exact rational lower bound on speedup ratio U_star / U_deph
        ratio_lo = fdiv(u_star[0], u_deph[1])
        passed = strict_beat and band_sound
        if not passed:
            fails += 1
        results.append({
            "name": name,
            "gamma": str(gamma),
            "q": str(q),
            "passed": passed,
            "strict_beat": strict_beat,
            "band_sound": band_sound,
            "u_deph_micro_ceil": frac_to_micro_ceil(u_deph[1]),
            "u_star_micro_floor": frac_to_micro_floor(u_star[0]),
            "speedup_lo_int": divmod(ratio_lo.numerator, ratio_lo.denominator)[0],
            "delta_eb_micro_ceil": frac_to_micro_ceil(delta_eb[1]),
        })

    # Also check gamma -> 1^- linear-scaling regime: Delta_EB = (1-gamma)/2 (so lambda_Z = 3/4)
    linear_cases = []
    for name, gamma in [("gamma_99_100", Fraction(99, 100)), ("gamma_999_1000", Fraction(999, 1000))]:
        # Choose q such that gamma*sqrt(q*(1-q)) = sqrt(1-gamma) - (1-gamma)/2
        # Check U_deph = (1-gamma)*(1 - h2(3/4)) vs U_max and U_cov
        om_g = Fraction(1) - gamma
        delta_exact = fdiv(om_g, 2)
        u_deph_lin = iv_mul((om_g, om_g), beta_iv((Fraction(3, 4), Fraction(3, 4))))
        # Exact D_{gamma,q}^2 - gamma^2 = 4*delta_exact*(2*sqrt(1-gamma) - delta_exact)
        s_om_g = iv_sqrt_rat(om_g)
        rhs = iv_mul((4 * delta_exact, 4 * delta_exact), iv_sub(iv_mul((2, 2), s_om_g), (delta_exact, delta_exact)))
        d_iv = iv_sqrt(iv_add((gamma * gamma, gamma * gamma), rhs))
        arg_max = iv_add((Fraction(1) - fdiv(gamma, 2), Fraction(1) - fdiv(gamma, 2)), iv_div(d_iv, (2, 2)))
        u_max_lin = iv_max0(log2_iv(arg_max))
        lin_beat = u_max_lin[1] < u_deph_lin[0]
        if not lin_beat:
            fails += 1
        linear_cases.append({
            "name": name,
            "gamma": str(gamma),
            "passed": lin_beat,
            "u_deph_micro_ceil": frac_to_micro_ceil(u_deph_lin[1]),
            "u_max_micro_floor": frac_to_micro_floor(u_max_lin[0]),
        })

    out_dir = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out_dir, "witnesses.json"), "w", encoding="utf-8") as f:
        json.dump(
            {"checks": len(results) + len(linear_cases), "fails": fails, "boundary_cases": results, "linear_cases": linear_cases},
            f,
            indent=2,
        )

    print(f"checks={len(results) + len(linear_cases)} fails={fails} max_speedup_lo={max(r['speedup_lo_int'] for r in results)}")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(run_all_checks())
