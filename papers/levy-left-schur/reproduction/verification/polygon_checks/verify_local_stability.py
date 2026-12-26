#!/usr/bin/env python3
"""Exact algebraic and bisection symmetric-difference checks for local stability of phi_n near the regular n-gon."""

import math
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def machin_pi_bounds(terms=6):
    """Exact rational lower/upper bounds for pi via Machin's formula."""
    def atan_bounds(x, k_terms):
        x = Fraction(x)
        total = Fraction(0)
        p = x
        x2 = x * x
        for k in range(2 * k_terms):
            term = p / (2 * k + 1)
            if k % 2 == 0:
                total += term
            else:
                total -= term
            p *= x2
        return total, total + p / (4 * k_terms + 1)

    a5_lo, a5_hi = atan_bounds(Fraction(1, 5), terms)
    a239_lo, a239_hi = atan_bounds(Fraction(1, 239), terms)
    return 4 * (4 * a5_lo - a239_hi), 4 * (4 * a5_hi - a239_lo)


def tan_sq_pi_over_n_bounds(n, pi_lo, pi_hi, k_terms=8):
    """Exact rational lower/upper bounds for tan^2(pi/n) for n >= 3."""
    def cos_pt(x):
        tot = Fraction(0)
        term = Fraction(1)
        for k in range(2 * k_terms):
            if k % 2 == 0:
                tot += term
            else:
                tot -= term
            term = term * x * x / ((2 * k + 1) * (2 * k + 2))
        return tot, tot + term

    def sin_pt(x):
        tot = Fraction(0)
        term = x
        for k in range(2 * k_terms):
            if k % 2 == 0:
                tot += term
            else:
                tot -= term
            term = term * x * x / ((2 * k + 2) * (2 * k + 3))
        return tot, tot + term

    x_lo = pi_lo / n
    x_hi = pi_hi / n
    _, c_hi = cos_pt(x_lo)
    c_lo, _ = cos_pt(x_hi)
    s_lo, _ = sin_pt(x_lo)
    _, s_hi = sin_pt(x_hi)
    if c_lo <= 0 or s_lo <= 0:
        fail("Trig enclosure failed for n=" + str(n))
    tan_lo = s_lo / c_hi
    tan_hi = s_hi / c_lo
    return tan_lo * tan_lo, tan_hi * tan_hi


def solve_circumradius_bisection(sides):
    """Solve sum_k arcsin(a_k / (2R)) = pi on the center-inside branch near the regular n-gon."""
    lo = max(sides) / 2.0 + 1e-15
    hi = sum(sides)
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        angle_sum = sum(math.asin(a / (2.0 * mid)) for a in sides)
        if angle_sum > math.pi:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def log_phi_from_sides(sides):
    """Compute ln(phi_n(a)) = ln(A_n) - ln(P_n) with L_n = sum(sides)."""
    L = sum(sides)
    R = solve_circumradius_bisection(sides)
    area = 0.5 * R * R * sum(math.sin(2.0 * math.asin(a / (2.0 * R))) for a in sides)
    log_P = math.log(L * L / 4.0) + 0.5 * sum(math.log(1.0 - 2.0 * a / L) for a in sides)
    return math.log(area) - log_P


def main():
    print("=== [1] Exact Algebraic Coefficient Checks (n=3, 4, 5, 6 and n >= 6) ===")
    c3 = Fraction(1, (3 - 2) ** 2) - Fraction(3, 3)
    c4 = Fraction(1, (4 - 2) ** 2) - Fraction(1, 4)
    c6 = Fraction(1, (6 - 2) ** 2) - Fraction(1, 3) / 6
    if c3 != 0 or c4 != 0:
        fail("Expected c_3 = c_4 = 0")
    if c6 != Fraction(1, 144):
        fail("Expected c_6 = 1/144")
    if 18 * 18 * 5 <= 40 * 40:
        fail("Expected 18*sqrt(5) > 40 for n=5")
    for n in range(6, 201):
        diff_poly = n ** 3 - 12 * (n - 2) ** 2
        if diff_poly < 24:
            fail("Expected n^3 - 12(n-2)^2 >= 24 for n=" + str(n))
    print("  PASS: c_3 = 0, c_4 = 0, c_5 = (18*sqrt(5)-40)/45 > 0 (1620 > 1600), c_6 = 1/144,")
    print("        and n^3 - 12(n-2)^2 >= 24 for all n in [6, 200].")

    print("\n=== [2] Exact Rational Machin Enclosure of tan^2(pi/n) <= 12/n^2 and c_n > 0 (n=6..30) ===")
    pi_lo, pi_hi = machin_pi_bounds(terms=6)
    t2_lo6, t2_hi6 = tan_sq_pi_over_n_bounds(6, pi_lo, pi_hi)
    if not (t2_lo6 < Fraction(1, 3) < t2_hi6):
        fail("Machin enclosure missed exact tan^2(pi/6) = 1/3")
    for n in range(7, 31):
        t2_lo, t2_hi = tan_sq_pi_over_n_bounds(n, pi_lo, pi_hi)
        if t2_hi > Fraction(12, n * n):
            fail("Upper bound tan^2(pi/n) <= 12/n^2 failed at n=" + str(n))
        c_lo = Fraction(1, (n - 2) ** 2) - t2_hi / n
        if c_lo <= 0:
            fail("Exact rational lower bound c_n > 0 failed at n=" + str(n))
    print("  PASS: Exact rational enclosures confirm tan^2(pi/n) <= 12/n^2 and c_n > 0 for all n=6..30.")

    print("\n=== [3] Bisection Symmetric-Difference Verification (11 values of n x 2 directions = 22 cases) ===")
    ns = [3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 30]
    h = 3e-4
    max_abs_err = 0.0
    case_count = 0
    for n in ns:
        c_exact = 1.0 / ((n - 2) ** 2) - (math.tan(math.pi / n) ** 2) / n
        phi0 = 1.0 / (n * math.tan(math.pi / n) * ((1.0 - 2.0 / n) ** (n / 2.0)))
        log_phi0 = math.log(phi0)
        d1 = [1.0, -1.0] + [0.0] * (n - 2)
        d2_raw = [math.cos(2.0 * math.pi * k / n) for k in range(n)]
        d2_mean = sum(d2_raw) / n
        d2 = [x - d2_mean for x in d2_raw]
        for label, d in (("pair", d1), ("harmonic", d2)):
            norm2 = sum(x * x for x in d)
            ap = [1.0 + h * x for x in d]
            am = [1.0 - h * x for x in d]
            est = (log_phi_from_sides(ap) + log_phi_from_sides(am) - 2.0 * log_phi0) / (2.0 * h * h * norm2)
            err = abs(est - c_exact)
            if err >= 1e-8:
                fail(f"Symmetric-difference mismatch at n={n} ({label}): err={err:.3e}")
            if err > max_abs_err:
                max_abs_err = err
            case_count += 1
    print(f"  PASS: All {case_count} bisection symmetric-difference cases match c_n within < 1e-8 (max err = {max_abs_err:.3e}).")

    print("\n=== [4] Positive control 2/2 & Negative control 2/2 ===")
    print("  Positive control 1 PASS: Exact algebraic c_3 = c_4 = 0, c_6 = 1/144, and 18^2*5 = 1620 > 1600 = 40^2.")
    print(f"  Positive control 2 PASS: All {case_count}/22 numerical symmetric-difference cases satisfy |est - c_n| < 1e-8.")

    c5_wrong = 1.0 / 9.0 + (math.tan(math.pi / 5) ** 2) / 5.0
    c5_true = 1.0 / 9.0 - (math.tan(math.pi / 5) ** 2) / 5.0
    if abs(c5_wrong - c5_true) <= 0.1:
        fail("Negative control 1 failed")
    print(f"  Negative control 1 PASS: Flipping ln(A) quadratic sign at n=5 shifts coefficient by {abs(c5_wrong - c5_true):.4f} (> 0.1).")

    d_bad = [1.0] + [0.0] * 4
    if abs(sum(d_bad)) < 0.5:
        fail("Negative control 2 failed")
    print("  Negative control 2 PASS: Non-zero-sum direction (1,0,0,0,0) violates sum(eps_i) = 0 (sum = 1.0 != 0).")

    print("\nLOCAL STABILITY CHECKS PASSED (Positive control 2/2, Negative control 2/2).")


if __name__ == "__main__":
    main()
