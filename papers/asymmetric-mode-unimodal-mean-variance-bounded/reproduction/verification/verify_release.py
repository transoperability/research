#!/usr/bin/env python3
"""
Pure-rational exact verifier for Asymmetric-Mode Unimodal Mean-Variance Expectile Envelopes (v1.0.3).
Zero floats, zero division operators, zero asserts, zero eval or exec.
No subprocesses and no filesystem writes.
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


def psi_above(z, k):
    if z <= k:
        return frac(0)
    return mul_inv(sq(z - k), frac(2) * z)


def psi_above_prime(z, k):
    if z <= k:
        return frac(0)
    return mul_inv(sq(z) - sq(k), frac(2) * sq(z))


def two_point_shifted(z1, z2, mZ):
    p2 = mul_inv(mZ - z1, z2 - z1)
    p1 = frac(1) - p2
    return p1, p2


def expectile_tau_above_mode(S, t, mu):
    diff = t - mu
    return mul_inv(S + diff, frac(2) * S + diff)


def expectile_tau_below_mode(S_reflected, t, mu):
    diff = t - mu
    return mul_inv(S_reflected, frac(2) * S_reflected - diff)


def mode_shifted_cubic(z, k, mZ, qZ):
    return z * sq(z) - frac(3) * k * sq(z) - (qZ - frac(4) * mZ * k) * z - qZ * k


def check(cond, msg, failures):
    if not cond:
        failures.append(msg)


def verify_feasible(m0, mu, s2, label, failures):
    L = -m0
    R = frac(1) - m0
    mZ = frac(2) * (mu - m0)
    vZ = frac(3) * s2 - sq(mu - m0)
    qZ = vZ + sq(mZ)
    s2_min = mul_inv(sq(mu - m0), frac(3))
    s2_max = mul_inv(m0 * (frac(1) - m0) + frac(2) * (frac(1) - frac(2) * m0) * (mu - m0), frac(3)) - sq(mu - m0)
    check(mul_inv(m0, frac(2)) <= mu <= mul_inv(frac(1) + m0, frac(2)), f"{label} mu out of band", failures)
    check(s2_min <= s2 <= s2_max, f"{label} s2 out of band", failures)
    check(vZ > 0, f"{label} vZ <= 0", failures)
    check(L < mZ < R, f"{label} mZ not strictly in (L, R)", failures)
    return L, R, mZ, vZ, qZ


def run_verification():
    failures = []

    # Witness 1: Interior cubic tangency (t* > m0, asymmetric m0 != mu)
    m0_1 = frac(1, 10)
    mu_1 = frac(1, 5)
    s2_1 = frac(1, 250)
    L1, R1, mZ1, vZ1, qZ1 = verify_feasible(m0_1, mu_1, s2_1, "W1", failures)
    check(mZ1 == frac(1, 5) and vZ1 == frac(1, 500) and qZ1 == frac(21, 500), "W1 moments mismatch", failures)

    k1 = frac(1, 5)
    t1 = m0_1 + k1
    zL_1 = mZ1 + mul_inv(vZ1, mZ1 - L1)
    check(zL_1 == frac(31, 150), "W1 zL != 31/150", failures)
    check(mode_shifted_cubic(zL_1, k1, mZ1, qZ1) == frac(-343, 421875), "W1 g_k(zL) mismatch", failures)
    check(mode_shifted_cubic(zL_1, k1, mZ1, qZ1) < 0, "W1 g_k(zL) not negative", failures)
    check(mode_shifted_cubic(R1, k1, mZ1, qZ1) == frac(213, 625), "W1 g_k(R) mismatch", failures)
    check(mode_shifted_cubic(R1, k1, mZ1, qZ1) > 0, "W1 g_k(R) not positive", failures)

    z2_1 = frac(3, 10)
    z1_1 = mul_inv(z2_1 * (frac(3) * k1 - z2_1), z2_1 + k1)
    check(z1_1 == frac(9, 50), "W1 z1 != 9/50", failures)
    check(L1 < z1_1 < mZ1 < z2_1 < R1 and z2_1 > zL_1, "W1 support not strictly interior", failures)
    check((z2_1 - mZ1) * (mZ1 - z1_1) == vZ1, "W1 variance product mismatch", failures)
    check(mode_shifted_cubic(z2_1, k1, mZ1, qZ1) == 0, "W1 cubic root != 0", failures)

    p1_1, p2_1 = two_point_shifted(z1_1, z2_1, mZ1)
    check(p1_1 == frac(5, 6) and p2_1 == frac(1, 6), "W1 weights mismatch", failures)
    S1 = p2_1 * psi_above(z2_1, k1)
    check(S1 == frac(1, 360), "W1 stop-loss != 1/360", failures)
    tau1 = expectile_tau_above_mode(S1, t1, mu_1)
    check(tau1 == frac(37, 38), "W1 tau != 37/38", failures)
    check(t1 == frac(3, 10), "W1 expectile != 3/10", failures)

    c1 = mul_inv(sq(z2_1 - k1), frac(2) * z2_1 * sq(z2_1 - z1_1))
    for gi in range(-1, 10):
        zg = frac(gi, 10)
        check(c1 * sq(zg - z1_1) >= psi_above(zg, k1), f"W1 majorant failed at {zg}", failures)

    # Witness 2: Right-anchored + strict compression vs general class P(mu_2, s2_2)
    m0_2 = frac(3, 10)
    mu_2 = frac(2, 5)
    s2_2 = frac(1, 20)
    L2, R2, mZ2, vZ2, qZ2 = verify_feasible(m0_2, mu_2, s2_2, "W2", failures)
    z2_2 = R2
    z1_2 = mZ2 - mul_inv(vZ2, R2 - mZ2)
    check(z1_2 == frac(-2, 25), "W2 z1 != -2/25", failures)
    check(L2 < z1_2 < mZ2, "W2 z1 out of bounds", failures)
    p1_2, p2_2 = two_point_shifted(z1_2, z2_2, mZ2)
    check(p2_2 == frac(14, 39), "W2 p2 != 14/39", failures)
    k2 = frac(1, 4)
    t2 = m0_2 + k2
    gR_2 = mode_shifted_cubic(R2, k2, mZ2, qZ2)
    check(gR_2 == frac(-111, 2000) and gR_2 <= 0, "W2 g_k(R) mismatch", failures)
    # Check eq. (r_factor): psip(R) - Q'(R) == -(R - k)*g_k(R) / (2*R^2*(vZ + (R - mZ)^2))
    Qp_R2 = mul_inv(frac(2) * psi_above(R2, k2), R2 - z1_2)
    rhs_R2 = mul_inv(-(R2 - k2) * gR_2, frac(2) * sq(R2) * (vZ2 + sq(R2 - mZ2)))
    check(psi_above_prime(R2, k2) - Qp_R2 == rhs_R2, "W2 r_factor identity mismatch", failures)
    check(Qp_R2 <= psi_above_prime(R2, k2), "W2 slope inequality failed", failures)
    S2 = p2_2 * psi_above(z2_2, k2)
    check(S2 == frac(27, 520), "W2 stop-loss != 27/520", failures)
    tau2 = expectile_tau_above_mode(S2, t2, mu_2)
    check(tau2 == frac(35, 44), "W2 tau != 35/44", failures)

    # Explicit general-class witness {19/60, 1} with weights (36/41, 5/41)
    x1_g, x2_g = frac(19, 60), frac(1)
    p1_g, p2_g = frac(36, 41), frac(5, 41)
    check(p1_g + p2_g == frac(1), "W2 gen weights sum != 1", failures)
    check(p1_g * x1_g + p2_g * x2_g == mu_2, "W2 gen mean mismatch", failures)
    check(p1_g * sq(x1_g - mu_2) + p2_g * sq(x2_g - mu_2) == s2_2, "W2 gen var mismatch", failures)
    S2_gen_lb = p2_g * (x2_g - t2)
    check(S2_gen_lb == frac(9, 164) and S2_gen_lb - S2 == frac(63, 21320), "W2 gen gap mismatch", failures)
    check(S2_gen_lb > S2, "W2 general stop-loss not strictly above asymmetric unimodal", failures)

    # Witness 3: Left-anchored (z1 = L = -m0, z2 = z_L > k, g_k(z_L) >= 0)
    m0_3 = frac(1, 10)
    mu_3 = frac(3, 20)
    s2_3 = frac(3, 80)
    L3, R3, mZ3, vZ3, qZ3 = verify_feasible(m0_3, mu_3, s2_3, "W3", failures)
    z1_3 = L3
    zL_3 = mZ3 + mul_inv(vZ3, mZ3 - L3)
    check(zL_3 == frac(13, 20) and zL_3 < R3, "W3 zL mismatch", failures)
    p1_3, p2_3 = two_point_shifted(z1_3, zL_3, mZ3)
    check(p2_3 == frac(4, 15), "W3 p2 != 4/15", failures)
    k3 = frac(3, 20)
    t3 = m0_3 + k3
    gL_3 = mode_shifted_cubic(zL_3, k3, mZ3, qZ3)
    check(zL_3 > k3 and gL_3 == frac(11, 400) and gL_3 >= 0, "W3 g_k(zL) mismatch", failures)
    S3 = p2_3 * psi_above(zL_3, k3)
    check(S3 == frac(2, 39), "W3 stop-loss != 2/39", failures)
    tau3 = expectile_tau_above_mode(S3, t3, mu_3)
    check(tau3 == frac(59, 79), "W3 tau != 59/79", failures)

    # Check exact left-anchored factorization identities (eq:b_factor)
    d3 = zL_3 - L3
    psi3 = psi_above(zL_3, k3)
    psip3 = psi_above_prime(zL_3, k3)
    a3 = mul_inv(psip3 * d3 - psi3, sq(d3))
    b3 = mul_inv(frac(2) * psi3 - psip3 * d3, d3)
    fac_a3 = mul_inv((zL_3 - k3) * (frac(2) * k3 * zL_3 - L3 * (k3 + zL_3)), frac(2) * sq(zL_3))
    quad_fac3 = sq(zL_3) - frac(3) * k3 * zL_3 + L3 * k3 + L3 * zL_3
    check(psip3 * d3 - psi3 == fac_a3, "W3 a_factor identity mismatch", failures)
    check(frac(2) * psi3 - psip3 * d3 == mul_inv((zL_3 - k3) * quad_fac3, frac(2) * sq(zL_3)), "W3 b_factor identity mismatch", failures)
    check(gL_3 == (zL_3 - mZ3) * quad_fac3, "W3 g_k(zL) factorization mismatch", failures)
    check(a3 == frac(440, 1521) and b3 == frac(20, 507), "W3 majorant coeffs mismatch", failures)
    check(a3 > 0 and b3 >= 0, "W3 majorant sign failure", failures)
    for gi in range(-10, 91):
        zg = frac(gi, 100)
        Q3 = a3 * sq(zg - L3) + b3 * (zg - L3)
        check(Q3 >= 0 and Q3 >= psi_above(zg, k3), f"W3 majorant failed at {zg}", failures)

    # Witness 4: Below-mode reflection regime (mu < m0, t* in (mu, m0))
    m0_4 = frac(4, 5)
    mu_4 = frac(1, 2)
    s2_4 = frac(1, 12)
    verify_feasible(m0_4, mu_4, s2_4, "W4", failures)
    m0_4r = frac(1) - m0_4
    mu_4r = frac(1) - mu_4
    L4r, R4r, mZ4r, vZ4r, qZ4r = verify_feasible(m0_4r, mu_4r, s2_4, "W4r", failures)
    t4 = frac(3, 5)
    check(mu_4 < t4 < m0_4, "W4 t not strictly between mu and m0", failures)
    k4r = (frac(1) - t4) - m0_4r
    z2_4r = R4r
    z1_4r = mZ4r - mul_inv(vZ4r, R4r - mZ4r)
    check(z1_4r == frac(-1, 5) and z2_4r == frac(4, 5), "W4 reflected support mismatch", failures)
    check(mode_shifted_cubic(R4r, k4r, mZ4r, qZ4r) == frac(-1, 125) and mode_shifted_cubic(R4r, k4r, mZ4r, qZ4r) <= 0, "W4r g_k(R) mismatch", failures)
    _, p2_4r = two_point_shifted(z1_4r, z2_4r, mZ4r)
    check(p2_4r == frac(4, 5), "W4r p2 != 4/5", failures)
    S4r = p2_4r * psi_above(z2_4r, k4r)
    check(S4r == frac(9, 50), "W4r stop-loss != 9/50", failures)
    S4 = (mu_4 - t4) + S4r
    check(S4 == frac(2, 25), "W4 original stop-loss != 2/25", failures)
    tau4 = expectile_tau_below_mode(S4r, t4, mu_4)
    check(tau4 == frac(9, 13), "W4 tau != 9/13", failures)
    check((frac(2) * tau4 - frac(1)) * S4 == (frac(1) - tau4) * (t4 - mu_4), "W4 expectile identity failed", failures)

    # Three-positive-root witness for g_k(z) on (0, inf)
    m0_r = frac(1, 5)
    mu_r = frac(3, 10)
    s2_r = frac(101, 30000)
    _, _, mZr, vZr, qZr = verify_feasible(m0_r, mu_r, s2_r, "3ROOT", failures)
    kr = frac(3, 10)
    check(mode_shifted_cubic(frac(0), kr, mZr, qZr) == frac(-1203, 100000) < 0, "3ROOT g(0) mismatch", failures)
    check(mode_shifted_cubic(frac(3, 20), kr, mZr, qZr) == frac(27, 25000) > 0, "3ROOT g(3/20) mismatch", failures)
    check(mode_shifted_cubic(frac(1, 4), kr, mZr, qZr) == frac(-67, 25000) < 0, "3ROOT g(1/4) mismatch", failures)
    check(mode_shifted_cubic(frac(4, 5), kr, mZr, qZr) == frac(8389, 100000) > 0, "3ROOT g(4/5) mismatch", failures)

    # Variance-gap and Bhatia-Davis identities (16 exact rational pairs incl. m0 in {0, 1})
    gap_count = 0
    for m0_g in [frac(0), frac(1, 10), frac(1, 2), frac(1)]:
        for t_g in [frac(1, 8), frac(1, 3), frac(5, 8), frac(7, 8)]:
            mu_g = mul_inv(m0_g, frac(2)) + t_g * mul_inv(frac(1), frac(2))
            s2_max_g = mul_inv(m0_g * (frac(1) - m0_g) + frac(2) * (frac(1) - frac(2) * m0_g) * (mu_g - m0_g), frac(3)) - sq(mu_g - m0_g)
            lhs_g = mu_g * (frac(1) - mu_g) - s2_max_g
            rhs_g = mul_inv(mu_g * (frac(1) - m0_g) + m0_g * (frac(1) - mu_g), frac(3))
            check(lhs_g == rhs_g and rhs_g > 0, f"VARGAP failed at m0={m0_g}, mu={mu_g}", failures)
            mZ_g = frac(2) * (mu_g - m0_g)
            bd_lhs = (frac(1) - m0_g - mZ_g) * (mZ_g + m0_g)
            bd_rhs = frac(3) * s2_max_g - sq(mu_g - m0_g)
            check(bd_lhs == bd_rhs, f"BD failed at m0={m0_g}, mu={mu_g}", failures)
            gap_count += 1

    # Negative Control 1: Variance below mode-shifted floor (mu - m0)^2 / 3
    s2_nc1 = frac(1, 400)
    s2_floor_2 = mul_inv(sq(mu_2 - m0_2), frac(3))
    check(s2_nc1 < s2_floor_2 and frac(3) * s2_nc1 - sq(mu_2 - m0_2) < 0, "NC1 failed", failures)

    # Negative Control 2: Mean outside [m0/2, (1+m0)/2]
    mu_nc2 = frac(7, 10)
    check(mu_nc2 > mul_inv(frac(1) + m0_2, frac(2)), "NC2 failed", failures)

    # Negative Control 3: Suboptimal right-anchored law at W1 strictly beaten by interior cubic law
    z1_1R = mZ1 - mul_inv(vZ1, R1 - mZ1)
    _, p2_1R = two_point_shifted(z1_1R, R1, mZ1)
    S1_sub = p2_1R * psi_above(R1, k1)
    check(S1_sub < S1, "NC3 failed", failures)

    if failures:
        sys.stderr.write("VERIFICATION FAILED:\n" + "\n".join(failures) + "\n")
        return 1
    sys.stdout.write(
        f"ALL CHECKS PASSED: W1_EXP=3/10 W2_EXP=11/20 W3_EXP=1/4 W4_EXP=3/5 "
        f"FACTORS=OK GEN_W2=9/164 VARGAP_BD={gap_count}/16 THREE_ROOT=OK NC1_NC2_NC3=OK\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run_verification())
