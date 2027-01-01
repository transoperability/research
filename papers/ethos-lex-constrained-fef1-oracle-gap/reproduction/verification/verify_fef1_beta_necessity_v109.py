#!/usr/bin/env python3
"""Pure-rational exact verifier for Proposition 6 (FEF1 failure below (1 - 1/(m-1))^2)."""

from fractions import Fraction


def check_fef1_failure_witness(m, beta, eta):
    # Requires m >= 3, 0 < beta < (1 - 1/(m-1))^2, and eta in (1/(m-1), 1 - beta/(1 - 1/(m-1)))
    p = beta.numerator
    q = beta.denominator
    a = eta.numerator
    d = eta.denominator

    crit_fef1 = Fraction(m - 2, m - 1)
    crit_beta_sq = crit_fef1 * crit_fef1
    if not (beta < crit_beta_sq):
        raise ValueError(f"b_target={beta} must be < {crit_beta_sq}")
    if not (eta > Fraction(1, m - 1)):
        raise ValueError(f"eta={eta} must be > 1/{m-1}")
    upper_eta = Fraction(1, 1) - beta * Fraction(m - 1, m - 2)
    if not (eta < upper_eta):
        raise ValueError(f"eta={eta} must be < {upper_eta}")

    b_num = p * d
    b_den = q * (d - a)
    theta = Fraction(b_num, b_den)

    # Pure-integer valuations:
    # v(g_r) = d*(m-1)*b_den for r = 1..m-1, so v(C) = d*(m-1)^2*b_den
    # v(g_0) = d*(m-1)*(m-2)*b_den - 1
    v_gr = d * (m - 1) * b_den
    v_c = (m - 1) * v_gr
    v_g0 = d * (m - 1) * (m - 2) * b_den - 1
    opt_m = v_c

    # Step 1: oracle on M returns {g_0}, valid iff v(g_0) >= (1 - eta)*opt_m
    if Fraction(v_g0, 1) < (Fraction(1, 1) - eta) * opt_m:
        raise ValueError("Oracle validity on M failed")
    u0 = v_g0

    # Step 2: C = M \ {g_0} is in F_0, so short-circuit forces O_0(C) = C
    # Halting check: theta * v(C) <= u0
    if theta * v_c > Fraction(u0, 1):
        raise ValueError("Algorithm did not halt at {g_0}")

    # FEF1 violation against C: v(C) - max_{g in C} v(g) - u0 == 1 > 0
    fef1_gap = v_c - v_gr - u0
    if fef1_gap != 1:
        raise ValueError(f"Unexpected FEF1 gap: {fef1_gap}")

    # Verify beta-FEFx holds at {g_0} against C (and all proper subsets)
    if Fraction(u0, 1) < beta * v_c:
        raise ValueError("target-FEFx failed at {g_0}")

    return fef1_gap


def check_boundary_controls():
    # Control 1: At beta = (1 - 1/(m-1))^2 (e.g., m=4, beta=4/9),
    # (1/(m-1), 1 - beta/(1 - 1/(m-1))) = (1/3, 1/3) is empty.
    m1 = 4
    beta1 = Fraction(4, 9)
    lower1 = Fraction(1, m1 - 1)
    upper1 = Fraction(1, 1) - beta1 * Fraction(m1 - 1, m1 - 2)
    if lower1 < upper1:
        raise ValueError("Control 1 failed: interval should be empty")

    # Control 2: At eta = 1 - beta/(1 - 1/(m-1)) (e.g., m=4, beta=1/3, eta=1/2),
    # theta * v(C) = (2/3) * v(C) > v(g_0) = (2/3)*v(C) - 1, so algorithm upgrades to C.
    m2 = 4
    beta2 = Fraction(1, 3)
    eta2 = Fraction(1, 2)
    b_num = beta2.numerator * eta2.denominator
    b_den = beta2.denominator * (eta2.denominator - eta2.numerator)
    v_c = eta2.denominator * (m2 - 1) * (m2 - 1) * b_den
    v_g0 = eta2.denominator * (m2 - 1) * (m2 - 2) * b_den - 1
    theta2 = Fraction(b_num, b_den)
    if theta2 * v_c <= Fraction(v_g0, 1):
        raise ValueError("Control 2 failed: expected upgrade at upper boundary")
    return 2


def main():
    test_cases = [
        (3, Fraction(1, 8), Fraction(5, 8)),
        (3, Fraction(1, 5), Fraction(11, 20)),
        (4, Fraction(1, 4), Fraction(1, 2)),
        (4, Fraction(1, 3), Fraction(5, 12)),
        (5, Fraction(1, 3), Fraction(2, 5)),
        (5, Fraction(1, 2), Fraction(7, 24)),
        (6, Fraction(1, 2), Fraction(3, 10)),
        (6, Fraction(3, 5), Fraction(6, 25)),
        (7, Fraction(3, 5), Fraction(1, 4)),
        (8, Fraction(2, 3), Fraction(1, 5)),
    ]
    total_gap = 0
    for m, beta, eta in test_cases:
        total_gap += check_fef1_failure_witness(m, beta, eta)
    ctrl_count = check_boundary_controls()
    print(f"FEF1_BETA_NECESSITY_PASS cases={len(test_cases)} total_gap={total_gap} controls={ctrl_count}")


if __name__ == "__main__":
    main()
