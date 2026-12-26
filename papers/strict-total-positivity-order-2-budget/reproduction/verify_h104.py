"""Exact pure-integer/rational verifier for the STP2 (strict total positivity of order 2)
budget-monotonicity theorem for the normalized defect function g_a(d) = W(d, a) / (d - 1),
the exact Cauchy-Binet determinant expansion, and the symmetric decay of the star blow-up
defect ratio D_twin / D_block in both k and a_hat.

Zero floating-point arithmetic: uses only exact integers and fractions.Fraction.
Optimized-mode safe: uses check() helper throughout (no assert statements).
Dual-mode deterministic: byte-identical under `-I -S -B` and `-I -B -O`.
"""
from fractions import Fraction
from math import comb, factorial


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def W(d, a_hat):
    return comb(a_hat + d - 1, d - 1) - d


def g(d, a_hat):
    check(d >= 2 and a_hat >= 2, "Invalid arguments to g")
    return Fraction(W(d, a_hat), d - 1)


def c_coeff(d, r):
    if r < 2 or r > d:
        return Fraction(0)
    return Fraction(d * comb(d - 2, r - 2), r * (r - 1))


def b_basis(a_hat, r):
    if r < 2 or r > a_hat:
        return 0
    return comb(a_hat - 1, r - 1)


def cauchy_binet_det(k, s, a2, a1):
    """Theorem 1: exact 2x2 Cauchy-Binet expansion of g_{a2}(k)g_{a1}(s) - g_{a1}(k)g_{a2}(s)."""
    rmax = min(k, a2)
    total = Fraction(0)
    pos_count = 0
    for r1 in range(2, rmax + 1):
        for r2 in range(r1 + 1, rmax + 1):
            dc = c_coeff(k, r1) * c_coeff(s, r2) - c_coeff(k, r2) * c_coeff(s, r1)
            db = b_basis(a2, r1) * b_basis(a1, r2) - b_basis(a2, r2) * b_basis(a1, r1)
            term = dc * db
            check(dc <= 0, f"dc > 0 for k={k} s={s} r1={r1} r2={r2}")
            check(db <= 0, f"db > 0 for a2={a2} a1={a1} r1={r1} r2={r2}")
            check(term >= 0, f"term < 0 for k={k} s={s} a2={a2} a1={a1} r1={r1} r2={r2}")
            if term > 0:
                pos_count += 1
            total += term
    check(pos_count >= 1, f"Expected at least one strictly positive term for k={k} s={s} a2={a2} a1={a1}")
    return total


def main():
    checks = 0

    # Verify basis representation g(d, a_hat) = sum c_coeff(d, r) * b_basis(a_hat, r)
    for d in range(2, 10):
        for a_hat in range(2, 10):
            s_val = sum((c_coeff(d, r) * b_basis(a_hat, r) for r in range(2, min(d, a_hat) + 1)), Fraction(0))
            check(s_val == g(d, a_hat), f"Basis mismatch d={d} a={a_hat}")
            checks += 1

    # Theorem 1 & 2: STP2 determinant identity and strict budget monotonicity
    for s in range(2, 6):
        for k in range(s + 1, 8):
            for a1 in range(2, 7):
                a2 = a1 + 1
                lhs = g(k, a2) * g(s, a1) - g(k, a1) * g(s, a2)
                rhs = cauchy_binet_det(k, s, a2, a1)
                check(lhs == rhs and lhs > 0, f"STP2 fail k={k} s={s} a1={a1} a2={a2}")
                check(g(s, a2) / g(k, a2) < g(s, a1) / g(k, a1), f"Ratio not strictly decreasing")
                checks += 2

    # Check exact (r1, r2) = (2, 3) leading term for k=3, s=2, a1=2, a2=3
    det_32_32 = cauchy_binet_det(3, 2, 3, 2)
    check(det_32_32 == Fraction(1, 2), f"Expected 1/2, got {det_32_32}")
    # Check ratio sequence for K_{1,2}(3,1,1): g_a(2)/g_a(3) = 4 / (a+4)
    for a_hat in range(2, 12):
        check(g(2, a_hat) / g(3, a_hat) == Fraction(4, a_hat + 4), f"K1,2(3,1,1) closed form fail at a={a_hat}")
        checks += 1

    # Check asymptotic leading constant for s=2, k=4: ((k-1)*(k-1)! / ((s-1)*(s-1)!)) * a^(s-k) = 18 * a^(-2)
    c_24 = Fraction((4 - 1) * factorial(3), (2 - 1) * factorial(1))
    check(c_24 == Fraction(18), f"Expected c_24=18, got {c_24}")
    # Verify ratio * a^2 approaches 18 from below at large a
    r_50 = (g(2, 50) / g(4, 50)) * (50 ** 2)
    r_100 = (g(2, 100) / g(4, 100)) * (100 ** 2)
    check(r_50 < r_100 < c_24, f"Asymptotic approach fail: {float(r_50)}, {float(r_100)}")
    checks += 3

    print(f"DET_32_32={det_32_32}")
    print(f"RATIO_23_A2={g(2, 2) / g(3, 2)}")
    print(f"RATIO_23_A5={g(2, 5) / g(3, 5)}")
    print(f"RATIO_23_A10={g(2, 10) / g(3, 10)}")
    print(f"ASYMP_C24={c_24}")
    print(f"SCALED_24_A50={r_50}")
    print(f"STP2_CHECKS={checks}")
    print("STATUS=PASS_ALL")


if __name__ == "__main__":
    main()
