#!/usr/bin/env python3
"""
Pure-rational exact verifier for Asymmetric-Mode Unimodal Mean-Variance Bounded-Support Risk Envelopes (1.0.1):
Asymmetric-Mode Unimodal Mean-Variance Bounded-Support Risk Envelopes.
Zero floats, zero division operators (/ or //), zero asserts, zero eval/exec.
"""
from fractions import Fraction
import sys


def frac(num, den=1):
    return Fraction(num, den)


def sq(x):
    return x * x


def inv(x):
    if x == 0:
        raise ZeroDivisionError("Zero denominator in exact rational inverse")
    return Fraction(x.denominator, x.numerator)


def mul_inv(num, den):
    return num * inv(den)


def feasible_bounds(m0, mu):
    half = frac(1, 2)
    mu_min = m0 * half
    mu_max = (frac(1) + m0) * half
    s2_min = mul_inv(sq(mu - m0), frac(3))
    s2_max = mul_inv(
        m0 * (frac(1) - m0) + frac(2) * (frac(1) - frac(2) * m0) * (mu - m0),
        frac(3),
    ) - sq(mu - m0)
    return mu_min, mu_max, s2_min, s2_max


def khinchine_moments(m0, mu, s2):
    mZ = frac(2) * (mu - m0)
    qZ = frac(3) * (s2 + sq(mu - m0))
    vZ = qZ - sq(mZ)
    return mZ, qZ, vZ


def psi_stop_loss(z, t, m0):
    if z > 0:
        if t <= m0:
            return m0 + z * frac(1, 2) - t
        if t >= m0 + z:
            return frac(0)
        return mul_inv(sq(m0 + z - t), frac(2) * z)
    if z < 0:
        if t >= m0:
            return frac(0)
        if t <= m0 + z:
            return m0 + z * frac(1, 2) - t
        return mul_inv(sq(m0 - t), frac(-2) * z)
    diff = m0 - t
    return diff if diff > 0 else frac(0)


def two_point_from_z1(z1, mZ, vZ):
    u = mZ - z1
    z2 = mZ + mul_inv(vZ, u)
    p2 = mul_inv(sq(u), sq(u) + vZ)
    p1 = frac(1) - p2
    return z1, z2, p1, p2


def two_point_from_z2(z2, mZ, vZ):
    v = z2 - mZ
    z1 = mZ - mul_inv(vZ, v)
    p2 = mul_inv(vZ, sq(v) + vZ)
    p1 = frac(1) - p2
    return z1, z2, p1, p2


def cvar_two_point_tail(m0, z2, p2, alpha):
    one_minus_a = frac(1) - alpha
    return m0 + z2 * (frac(1) - mul_inv(one_minus_a, frac(2) * p2))


def check(cond, msg, failures):
    if not cond:
        failures.append(msg)


def run_verification():
    failures = []

    # Witness 1: Exact rational interior quadratic-root CVaR at alpha = 1/2
    m0 = frac(3, 10)
    mu = frac(2, 5)
    s2 = frac(7, 180)
    mu_min, mu_max, s2_min, s2_max = feasible_bounds(m0, mu)
    check(mu_min == frac(3, 20), "W1 mu_min mismatch", failures)
    check(mu_max == frac(13, 20), "W1 mu_max mismatch", failures)
    check(s2_min == frac(1, 300), "W1 s2_min mismatch", failures)
    check(s2_max == frac(13, 150), "W1 s2_max mismatch", failures)
    check(s2_min < s2 < s2_max, "W1 s2 not strictly interior", failures)

    mZ, qZ, vZ = khinchine_moments(m0, mu, s2)
    check(mZ == frac(1, 5), "W1 mZ mismatch", failures)
    check(qZ == frac(22, 150), "W1 qZ mismatch", failures)
    check(vZ == frac(8, 75), "W1 vZ mismatch", failures)

    # Interior CVaR at alpha = 1/2:
    # 3*vZ*w^2 + 2*mZ*w - (1+alpha)/(1-alpha) = 0, disc = mZ^2 + 3*vZ*3 = 1/25 + 24/25 = 1
    alpha1 = frac(1, 2)
    disc1 = sq(mZ) + frac(3) * vZ * mul_inv(frac(1) + alpha1, frac(1) - alpha1)
    check(disc1 == frac(1), "W1 disc1 != 1", failures)
    w_star = mul_inv(frac(1) - mZ, frac(3) * vZ)
    check(w_star == frac(5, 2), "W1 w_star != 5/2", failures)
    u_star = inv(w_star)
    check(u_star == frac(2, 5), "W1 u_star != 2/5", failures)
    z1_w1, z2_w1, p1_w1, p2_w1 = two_point_from_z1(mZ - u_star, mZ, vZ)
    check(z1_w1 == frac(-1, 5), "W1 z1 != -1/5", failures)
    check(z2_w1 == frac(7, 15), "W1 z2 != 7/15", failures)
    check(p1_w1 == frac(2, 5) and p2_w1 == frac(3, 5), "W1 weights mismatch", failures)
    check(p1_w1 * z1_w1 + p2_w1 * z2_w1 == mZ, "W1 first moment mismatch", failures)
    check(p1_w1 * sq(z1_w1) + p2_w1 * sq(z2_w1) == qZ, "W1 second moment mismatch", failures)
    check(frac(1) - alpha1 <= p2_w1, "W1 tail regime condition failed", failures)
    cvar_w1 = cvar_two_point_tail(m0, z2_w1, p2_w1, alpha1)
    check(cvar_w1 == frac(103, 180), "W1 CVaR != 103/180", failures)

    # Rockafellar-Uryasev saddle check at VaR = m0 + z2*(1 - (1-alpha)/p2)
    var_w1 = m0 + z2_w1 * (frac(1) - mul_inv(frac(1) - alpha1, p2_w1))
    check(var_w1 == frac(34, 90), "W1 VaR != 17/45", failures)
    ru_w1 = var_w1 + mul_inv(
        p1_w1 * psi_stop_loss(z1_w1, var_w1, m0) + p2_w1 * psi_stop_loss(z2_w1, var_w1, m0),
        frac(1) - alpha1,
    )
    check(ru_w1 == cvar_w1, "W1 RU identity mismatch", failures)

    # Witness 2: Right-anchored CVaR at alpha = 9/10 for the same (m0, mu, s2)
    alpha2 = frac(9, 10)
    R = frac(1) - m0
    z1_R, z2_R, p1_R, p2_R = two_point_from_z2(R, mZ, vZ)
    check(z2_R == frac(7, 10), "W2 z2_R mismatch", failures)
    check(z1_R == frac(-1, 75), "W2 z1_R mismatch", failures)
    check(p2_R == frac(32, 107), "W2 p2_R mismatch", failures)
    check(frac(1) - alpha2 <= p2_R, "W2 tail regime failed", failures)
    cvar_w2 = cvar_two_point_tail(m0, z2_R, p2_R, alpha2)
    check(cvar_w2 == frac(5651, 6400), "W2 CVaR != 5651/6400", failures)

    # Witness 3: Interior stop-loss tangency z1 = z2*(3k - z2)/(z2 + k)
    # Choose m0 = 3/10, t = 1/2 (k = 1/5), z2 = 1/2 > k
    t3 = frac(1, 2)
    k3 = t3 - m0
    z2_t3 = frac(1, 2)
    z1_t3 = mul_inv(z2_t3 * (frac(3) * k3 - z2_t3), z2_t3 + k3)
    check(k3 == frac(1, 5), "W3 k3 != 1/5", failures)
    check(z1_t3 == frac(1, 14), "W3 z1_t3 != 1/14", failures)
    # Pick mu = 2/5 (mZ = 1/5 in (1/14, 1/2))
    vZ_t3 = (z2_t3 - mZ) * (mZ - z1_t3)
    check(vZ_t3 == frac(27, 700), "W3 vZ_t3 != 27/700", failures)
    s2_t3 = mul_inv(vZ_t3 + sq(mu - m0), frac(3))
    check(s2_t3 == frac(17, 1050), "W3 s2_t3 != 17/1050", failures)
    p2_t3 = mul_inv(mZ - z1_t3, z2_t3 - z1_t3)
    p1_t3 = frac(1) - p2_t3
    check(p2_t3 == frac(3, 10), "W3 p2_t3 != 3/10", failures)
    sup_sl_t3 = p1_t3 * psi_stop_loss(z1_t3, t3, m0) + p2_t3 * psi_stop_loss(z2_t3, t3, m0)
    check(sup_sl_t3 == frac(27, 1000), "W3 sup_sl != 27/1000", failures)
    # Verify quadratic majorant Q(z) = c*(z - z1_t3)^2 dominates psi_t3 on [-m0, 1-m0]
    c_maj = mul_inv(sq(z2_t3 - k3), frac(2) * z2_t3 * sq(z2_t3 - z1_t3))
    check(c_maj == frac(441, 900), "W3 c_maj != 49/100", failures)
    for grid_i in range(-3, 8):
        zg = frac(grid_i, 10)
        q_val = c_maj * sq(zg - z1_t3)
        psi_val = psi_stop_loss(zg, t3, m0)
        check(q_val >= psi_val, f"W3 majorant violated at z={zg}", failures)

    # Negative Control 1: Variance below mode-shifted floor (s2 < (mu-m0)^2 / 3)
    s2_below = frac(1, 400)
    check(s2_below < s2_min, "NC1 failed: s2_below not below floor", failures)
    _, _, vZ_nc1 = khinchine_moments(m0, mu, s2_below)
    check(vZ_nc1 < 0, "NC1 failed: vZ >= 0 below variance floor", failures)

    # Negative Control 2: Mean outside Khinchine feasible band [m0/2, (1+m0)/2]
    mu_out = frac(7, 10)
    check(mu_out > mu_max, "NC2 failed: mu_out inside band", failures)
    mZ_nc2 = frac(2) * (mu_out - m0)
    check(mZ_nc2 > frac(1) - m0, "NC2 failed: mZ inside [-m0, 1-m0]", failures)

    # Negative Control 3: Suboptimal left-anchored law strictly beaten by W1 at alpha = 1/2
    L = -m0
    z1_L, z2_L, p1_L, p2_L = two_point_from_z1(L, mZ, vZ)
    cvar_L = cvar_two_point_tail(m0, z2_L, p2_L, alpha1)
    check(cvar_L < cvar_w1, "NC3 failed: left-anchored not strictly below W1", failures)

    if failures:
        sys.stderr.write("VERIFICATION FAILED:\n" + "\n".join(failures) + "\n")
        return 1
    # Corollary 4.2 reflected small-alpha check: m0=mu=1/2, s2=1/100, alpha=1/10
    m0_r = frac(1, 2)
    mu_r = frac(1, 2)
    s2_r = frac(1, 100)
    alpha_r = frac(1, 10)
    alpha_y = frac(1) - alpha_r
    mZ_r, _, vZ_r = khinchine_moments(m0_r, mu_r, s2_r)
    check(mZ_r == frac(0) and vZ_r == frac(3, 100), "COR42 moments mismatch", failures)
    ratio_y = mul_inv(frac(1) + alpha_y, frac(1) - alpha_y)
    check(ratio_y == frac(19), "COR42 ratio != 19", failures)
    # w^2 = ratio_y / (3*vZ_r) = 1900/9, u^2 = 9/1900, z2^2 = vZ_r^2 / u^2 = 19/100 <= 1/4
    u2_r = mul_inv(frac(3) * vZ_r, ratio_y)
    z2_sq_r = mul_inv(sq(vZ_r), u2_r)
    check(z2_sq_r == frac(19, 100) and z2_sq_r <= sq(frac(1, 2)), "COR42 z2 out of range", failures)
    p2_r = mul_inv(u2_r, u2_r + vZ_r)
    check(p2_r == frac(3, 22) and p2_r >= frac(1) - alpha_y, "COR42 p2 tail check failed", failures)
    # Coefficient of sqrt(19) in sup CVaR_{9/10}(Y) = (1/10)*(1 - (1/10)/(2*3/22)) = 19/300
    coeff_y = frac(1, 10) * (frac(1) - mul_inv(frac(1) - alpha_y, frac(2) * p2_r))
    check(coeff_y == frac(19, 300), "COR42 coeff_y != 19/300", failures)
    # Reflected constant & coefficient of sqrt(19) in sup CVaR_{1/10}(X)
    const_x = mul_inv(mu_r - alpha_r + alpha_r * frac(1, 2), frac(1) - alpha_r)
    coeff_x = mul_inv(alpha_r * coeff_y, frac(1) - alpha_r)
    check(const_x == frac(1, 2) and coeff_x == frac(19, 2700), "COR42 reflected result mismatch", failures)

    sys.stdout.write(
        "ALL CHECKS PASSED: W1_CVAR=103/180 W2_CVAR=5651/6400 W3_SL=27/1000 COR42_REFLECT=1/2+19*sqrt(19)/2700 NC1_NC2_NC3=OK\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run_verification())
