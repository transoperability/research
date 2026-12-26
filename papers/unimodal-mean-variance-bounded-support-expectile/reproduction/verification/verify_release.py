#!/usr/bin/env python3
"""
Pure-rational 5-ZERO verifier for Unimodal Mean-Variance Bounded-Support Expectile Envelopes (1.0.0-rc2):
Unimodal Mean-Variance Bounded-Support Expectile Envelopes.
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


def psi_pos(z, k):
    if z <= k:
        return frac(0)
    return mul_inv(sq(z - k), frac(2) * z)


def two_point_centered(z1, z2, vZ):
    p2 = mul_inv(-z1, z2 - z1)
    p1 = frac(1) - p2
    return p1, p2


def expectile_tau_from_stop_loss(S, k):
    # (2*tau - 1)*S = (1 - tau)*k  =>  tau = (S + k) / (2*S + k)
    return mul_inv(S + k, frac(2) * S + k)


def check(cond, msg, failures):
    if not cond:
        failures.append(msg)


def run_verification():
    failures = []

    # Witness 1: Interior tangency expectile at mu = 1/2, s2 = 4/375, tau = 19/22
    mu1 = frac(1, 2)
    s2_1 = frac(4, 375)
    vZ1 = frac(3) * s2_1
    check(vZ1 == frac(4, 125), "W1 vZ1 mismatch", failures)
    check(s2_1 < mul_inv(mu1 * (frac(1) - mu1), frac(3)), "W1 s2_1 exceeds unimodal ceiling", failures)

    k1 = frac(1, 10)
    z2_1 = frac(2, 5)
    z1_1 = mul_inv(z2_1 * (frac(3) * k1 - z2_1), z2_1 + k1)
    check(z1_1 == frac(-2, 25), "W1 z1_1 != -2/25", failures)
    check(-z1_1 * z2_1 == vZ1, "W1 moment product mismatch", failures)
    check(-mu1 < z1_1 and z2_1 < frac(1) - mu1, "W1 support not strictly interior", failures)

    p1_1, p2_1 = two_point_centered(z1_1, z2_1, vZ1)
    check(p1_1 == frac(5, 6) and p2_1 == frac(1, 6), "W1 weights mismatch", failures)
    S1 = p2_1 * psi_pos(z2_1, k1)
    check(S1 == frac(3, 160), "W1 stop-loss S1 != 3/160", failures)
    tau1 = expectile_tau_from_stop_loss(S1, k1)
    check(tau1 == frac(19, 22), "W1 tau1 != 19/22", failures)
    e1 = mu1 + k1
    check(e1 == frac(3, 5), "W1 expectile e1 != 3/5", failures)

    # Verify quadratic majorant Q(z) = c*(z - z1_1)^2 dominates psi_pos(z, k1) on [-1/2, 1/2]
    c1 = mul_inv(sq(z2_1 - k1), frac(2) * z2_1 * sq(z2_1 - z1_1))
    for gi in range(-5, 6):
        zg = frac(gi, 10)
        check(c1 * sq(zg - z1_1) >= psi_pos(zg, k1), f"W1 majorant failed at {zg}", failures)

    # Witness 2: Right-anchored expectile at mu = 1/2, s2 = 1/30, tau = 15/16
    mu2 = frac(1, 2)
    s2_2 = frac(1, 30)
    vZ2 = frac(3) * s2_2
    R2 = frac(1) - mu2
    z2_2 = R2
    z1_2 = mul_inv(-vZ2, R2)
    check(z1_2 == frac(-1, 5), "W2 z1_2 != -1/5", failures)
    p1_2, p2_2 = two_point_centered(z1_2, z2_2, vZ2)
    check(p2_2 == frac(2, 7), "W2 p2_2 != 2/7", failures)
    k2 = frac(1, 4)
    # Check right-anchored threshold k >= R*(R^2 - vZ)/(3*R^2 + vZ) = 3/34
    k2_crit = mul_inv(R2 * (sq(R2) - vZ2), frac(3) * sq(R2) + vZ2)
    check(k2_crit == frac(3, 34) and k2 >= k2_crit, "W2 not in right-anchored regime", failures)
    S2 = p2_2 * psi_pos(z2_2, k2)
    check(S2 == frac(1, 56), "W2 stop-loss S2 != 1/56", failures)
    tau2 = expectile_tau_from_stop_loss(S2, k2)
    check(tau2 == frac(15, 16), "W2 tau2 != 15/16", failures)
    e2_uni = mu2 + k2
    check(e2_uni == frac(3, 4), "W2 e2_uni != 3/4", failures)

    # General bounded-support H10 right-anchored bound at (mu2, s2_2, tau2)
    p2_gen = mul_inv(s2_2, sq(R2) + s2_2)
    check(p2_gen == frac(2, 17), "W2 p2_gen != 2/17", failures)
    # p2_gen*(R2 - k_gen) = (1-tau2)/(2*tau2-1) * k_gen = (1/14)*k_gen
    ratio2 = mul_inv(frac(1) - tau2, frac(2) * tau2 - frac(1))
    k2_gen = mul_inv(p2_gen * R2, p2_gen + ratio2)
    check(k2_gen == frac(14, 45), "W2 k2_gen != 14/45", failures)
    e2_gen = mu2 + k2_gen
    check(e2_gen == frac(73, 90), "W2 e2_gen != 73/90", failures)

    # Witness 3: Left-anchored expectile at mu = 1/4, s2 = 1/30, tau = 57/62
    mu3 = frac(1, 4)
    s2_3 = frac(1, 30)
    vZ3 = frac(3) * s2_3
    L3 = -mu3
    z1_3 = L3
    z2_3 = mul_inv(vZ3, mu3)
    check(z2_3 == frac(2, 5), "W3 z2_3 != 2/5", failures)
    check(z2_3 <= frac(1) - mu3, "W3 z2_3 exceeds R3", failures)
    p1_3, p2_3 = two_point_centered(z1_3, z2_3, vZ3)
    check(p2_3 == frac(5, 13), "W3 p2_3 != 5/13", failures)
    k3 = frac(1, 5)
    # Check left-anchored condition g(z2_3) <= 0
    g3 = z2_3 * sq(z2_3) - frac(3) * k3 * sq(z2_3) - vZ3 * z2_3 - vZ3 * k3
    check(g3 <= 0, "W3 not in left-anchored regime", failures)
    S3 = p2_3 * psi_pos(z2_3, k3)
    check(S3 == frac(1, 52), "W3 stop-loss S3 != 1/52", failures)
    tau3 = expectile_tau_from_stop_loss(S3, k3)
    check(tau3 == frac(57, 62), "W3 tau3 != 57/62", failures)
    e3_uni = mu3 + k3
    check(e3_uni == frac(9, 20), "W3 e3_uni != 9/20", failures)

    # Negative Control 1: Variance above unimodal ceiling mu(1-mu)/3
    s2_nc1 = frac(1, 10)
    s2_ceil1 = mul_inv(mu1 * (frac(1) - mu1), frac(3))
    check(s2_nc1 > s2_ceil1, "NC1 failed: s2 not above unimodal ceiling", failures)
    check(frac(3) * s2_nc1 > mu1 * (frac(1) - mu1), "NC1 failed: vZ inside [-mu, 1-mu] box", failures)

    # Negative Control 2: Suboptimal right-anchored law strictly beaten by W1 at k1 = 1/10
    R1 = frac(1) - mu1
    z1_R1 = mul_inv(-vZ1, R1)
    _, p2_R1 = two_point_centered(z1_R1, R1, vZ1)
    S1_sub = p2_R1 * psi_pos(R1, k1)
    check(S1_sub < S1, "NC2 failed: right-anchored not strictly below W1", failures)

    # Negative Control 3: Strict unimodal compression e2_uni < e2_gen
    check(e2_uni < e2_gen, "NC3 failed: unimodal expectile not strictly below general", failures)

    if failures:
        sys.stderr.write("VERIFICATION FAILED:\n" + "\n".join(failures) + "\n")
        return 1
    sys.stdout.write(
        "ALL CHECKS PASSED: W1_EXP=3/5 W2_EXP=3/4_LT_73/90 W3_EXP=9/20 NC1_NC2_NC3=OK\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run_verification())
