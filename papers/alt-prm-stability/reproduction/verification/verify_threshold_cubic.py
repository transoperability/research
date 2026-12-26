#!/usr/bin/env python3
"""Pure-rational verifier for the threshold cubic, root classification, and crossing direction
of alternating predictive regret matching+ (Theorem 2, lambda > 0).
"""

from fractions import Fraction
import sys


def inv_pos(x: Fraction) -> Fraction:
    """Exact reciprocal of a positive Fraction without using the division operator."""
    return Fraction(x.denominator, x.numerator)


def verify_rational_point(lam: Fraction) -> str:
    k = 1 + 2 * lam
    inv_k = inv_pos(k)
    inv_k2 = inv_k * inv_k
    inv_k4 = inv_k2 * inv_k2

    mu_star = 4 * inv_k2
    a2 = mu_star * ((1 + lam) * (1 + lam)) - 2
    a1 = 1 - 2 * mu_star * lam * (1 + lam)
    a0 = mu_star * (lam * lam)

    d = (1 - 4 * lam - 8 * lam * lam) * inv_k2

    # 1. Exact factorization P(z) = (z + 1)(z^2 + d*z + a0)
    if 1 + d != a2:
        raise ValueError("z^2 coefficient mismatch")
    if d + a0 != a1:
        raise ValueError("z coefficient mismatch")
    if a0 != 4 * lam * lam * inv_k2:
        raise ValueError("constant coefficient mismatch")
    if not (0 < a0 < 1):
        raise ValueError("a0 out of (0, 1)")

    # 2. Quadratic discriminant d^2 - 4*a0 == (1 - 8*lam - 16*lam^2) / k^4
    disc_direct = d * d - 4 * a0
    disc_formula = (1 - 8 * lam - 16 * lam * lam) * inv_k4
    if disc_direct != disc_formula:
        raise ValueError("discriminant formula mismatch")

    # 3. Simplicity at z = -1 and crossing direction dz/dmu = -k^3 / (8*lam)
    q_minus1 = 1 - d + a0
    pz_minus1 = 3 - 2 * a2 + a1
    expected_pz = 8 * lam * inv_k
    if q_minus1 != expected_pz or pz_minus1 != expected_pz or q_minus1 <= 0:
        raise ValueError("P_z(-1) != 8*lam/k > 0")

    pmu_minus1 = k * k
    dz_dmu = -pmu_minus1 * inv_pos(pz_minus1)
    expected_dz_dmu = -(k * k * k) * inv_pos(8 * lam)
    if dz_dmu != expected_dz_dmu or dz_dmu >= 0:
        raise ValueError("dz/dmu != -k^3/(8*lam) < 0")

    # 4. Real-parameter Schur identities at mu = mu_star and subthreshold mu = mu_star/2
    b0_plus_b2_at_star = (1 - a0 * a0) + (a1 - a0 * a2)
    b0_plus_b2_formula = (2 + 8 * lam) * inv_k4
    if b0_plus_b2_at_star != b0_plus_b2_formula or b0_plus_b2_at_star <= 0:
        raise ValueError("endpoint Jury sum mismatch")

    mu_sub = mu_star * Fraction(1, 2)
    a2s = mu_sub * ((1 + lam) * (1 + lam)) - 2
    a1s = 1 - 2 * mu_sub * lam * (1 + lam)
    a0s = mu_sub * (lam * lam)
    sum_sub = 2 - 2 * mu_sub * lam - mu_sub * mu_sub * lam * lam * (lam * lam + (1 + lam) * (1 + lam))
    if sum_sub != (1 - a0s * a0s) + (a1s - a0s * a2s):
        raise ValueError("b0+b2 polynomial mismatch")
    if sum_sub <= b0_plus_b2_at_star:
        raise ValueError("b0+b2 monotonicity mismatch")
    if (1 - a0s * a0s) - (a1s - a0s * a2s) <= 0:
        raise ValueError("b0-b2 positivity mismatch")

    # 5. Regime classification & open-unit-disk confinement
    if disc_formula > 0:
        # Both roots are negative real and lie in (-1, 0): d > 0, a0 > 0, Q(-1) > 0, 0 < d < 2
        if not (d > 0 and a0 > 0 and q_minus1 > 0 and 0 < d < 2):
            raise ValueError("real-root confinement failed")
        return "real"
    elif disc_formula < 0:
        # Complex conjugate pair of modulus sqrt(a0) < 1
        return "conjugate"
    else:
        raise ValueError("rational lambda cannot hit irrational (sqrt(2)-1)/4")


def verify_sqrt2_boundary() -> None:
    """Exact verification in Z[sqrt(2)] (pairs (a, b) representing a + b*sqrt(2))
    at lambda = (sqrt(2) - 1) / 4, scaled by 4 to stay in Z[sqrt(2)]:
    4*lam = -1 + sqrt(2), 4*k = 2 + 2*sqrt(2).
    """
    def mul(x, y):
        return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    def scale(c, x):
        return (c * x[0], c * x[1])

    # 4*lam = (-1, 1)
    lam4 = (-1, 1)
    # 1 - 8*lam - 16*lam^2 = 1 - 2*(4*lam) - (4*lam)^2
    lam4_sq = mul(lam4, lam4)  # (3, -2)
    disc_num = sub((1, 0), add(scale(2, lam4), lam4_sq))
    if disc_num != (0, 0):
        raise ValueError("boundary discriminant != 0")

    # Double root z = -(3 - 2*sqrt(2)) = (-3, 2)
    z_dbl = (-3, 2)
    # Check d = 6 - 4*sqrt(2) and a0 = 17 - 12*sqrt(2)
    # Using k = (1 + sqrt(2))/2, k^2 = (3 + 2*sqrt(2))/4, 1/k^2 = 4*(3 - 2*sqrt(2))
    # d = (1 - 4*lam - 8*lam^2)/k^2: 16*(1 - 4*lam - 8*lam^2) = 16 - 4*lam4 - 8*lam4_sq = (16+4-24, -4+16) = (-4, 12)
    # d = (-4, 12) * (3 - 2*sqrt(2)) / 4 = (-1, 3) * (3, -2) = (-3 - 12, 2 + 9)? Wait: (-1, 3)*(3, -2) = (-3 - 12, 2 + 9) = (-15, 11)?
    # Careful: 1 - 4*lam - 8*lam^2 = 1 - (-1, 1) - (1/2)*(3, -2) = (2, -1) - (3/2, -1) = (1/2, 0)!
    # So d = (1/2) * 4 * (3, -2) = (6, -4).
    # And a0 = 4*lam^2 / k^2 = (1/4)*(3, -2) * 4*(3, -2) = (3, -2)^2 = (17, -12).
    d_exact = (6, -4)
    a0_exact = (17, -12)
    if add(add(mul(z_dbl, z_dbl), mul(d_exact, z_dbl)), a0_exact) != (0, 0):
        raise ValueError("double root check failed")
    if add(scale(2, z_dbl), d_exact) != (0, 0):
        raise ValueError("derivative at double root != 0")


def main() -> int:
    counts = {"real": 0, "conjugate": 0}
    test_lams = [Fraction(i, 200) for i in range(1, 1001)]
    test_lams.extend([
        Fraction(1, 10),
        Fraction(2071, 20000),
        Fraction(2072, 20000),
        Fraction(1, 9),
        Fraction(1, 100),
        Fraction(5, 1),
    ])
    for lam in test_lams:
        regime = verify_rational_point(lam)
        counts[regime] += 1
    verify_sqrt2_boundary()
    print(
        f"THRESHOLD_CUBIC_PASS rationals={len(test_lams)} "
        f"real_regime={counts['real']} conjugate_regime={counts['conjugate']} "
        f"sqrt2_double_root=1 schur_checks={len(test_lams)}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
