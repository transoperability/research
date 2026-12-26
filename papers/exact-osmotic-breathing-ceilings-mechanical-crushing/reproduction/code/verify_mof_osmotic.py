# VERIFIER_CLAIM: Exact 4-theorem witness verification of flexible MOF osmotic breathing ceiling, mechanical crushing threshold v_crit, binary-mixture OFAST critical mole fraction, and closed-pore gate-opening bounds | EXPECTED: PASS
import sys
from fractions import Fraction


def fdiv(num, den):
    n = Fraction(num)
    d = Fraction(den)
    if d == 0:
        sys.exit(1)
    return n * Fraction(d.denominator, d.numerator)


def check(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)


def exp_breathing_ceiling(r, m_int):
    # Exact rational exp(B(r, m)) = (r over m)^m * ((m - 1) over (r - 1))^(m - 1) for integer m >= 2
    t1 = fdiv(r, Fraction(m_int)) ** m_int
    t2 = fdiv(Fraction(m_int - 1), r - Fraction(1)) ** (m_int - 1)
    return t1 * t2


def q_poly(x, v, r, m):
    A = v * r
    B = v * (Fraction(1) + r) - r * (m - Fraction(1))
    C = v + r - m
    return A * x * x + B * x + C


def run_negctrl():
    detected = 0
    # Negative control 1: ceiling perturbation (R(3, 2) = 9/8 must not fall below 6/5)
    if exp_breathing_ceiling(Fraction(3), 2) < Fraction(6, 5):
        detected += 1
    # Negative control 2: crushing perturbation at v = 2 > v_crit = 5/4 (Q(3/5) == 24/5 != 0)
    if q_poly(Fraction(3, 5), Fraction(2), Fraction(5), Fraction(4)) == Fraction(24, 5):
        detected += 1
    print(f"NEGCTRL detected={detected}/2")
    sys.exit(0 if detected == 2 else 1)


def main():
    args = sys.argv[1:]
    if args == ["--negctrl"]:
        run_negctrl()
    if args != []:
        sys.stderr.write("Usage: python3 code/verify_mof_osmotic.py [--negctrl]\n")
        sys.exit(2)

    # Gate 1: Theorem 1 (dimensionless breathing ceiling and exact rational transition pressures at m=2, r=3)
    m1 = 2
    r1 = Fraction(3)
    x_star = fdiv(r1 - Fraction(m1), r1 * Fraction(m1 - 1))
    check(x_star == Fraction(1, 3), "x_star = 1 over 3")
    R_ceil = exp_breathing_ceiling(r1, m1)
    check(R_ceil == Fraction(9, 8), "R(3, 2) = 9 over 8")

    val_star = fdiv(Fraction(1) + r1 * x_star, (Fraction(1) + x_star) ** 2)
    check(val_star == Fraction(9, 8), "direct max ratio")

    exp_neg_phi = Fraction(10, 9)
    check(Fraction(1) < exp_neg_phi < R_ceil, "breathing window active")
    x_lo = Fraction(1, 5)
    x_hi = Fraction(1, 2)
    check(fdiv(Fraction(1) + r1 * x_lo, (Fraction(1) + x_lo) ** 2) == exp_neg_phi, "x1 = 1 over 5 exact root")
    check(fdiv(Fraction(1) + r1 * x_hi, (Fraction(1) + x_hi) ** 2) == exp_neg_phi, "x2 = 1 over 2 exact root")
    check(x_lo < x_star < x_hi, "ordering x1 < x_star < x2")
    check(q_poly(x_lo, Fraction(0), r1, Fraction(m1)) > Fraction(0), "rising at x1")
    check(q_poly(x_star, Fraction(0), r1, Fraction(m1)) == Fraction(0), "zero derivative at x_star")
    check(q_poly(x_hi, Fraction(0), r1, Fraction(m1)) < Fraction(0), "falling at x2")

    # Gate 2: Theorem 2 (exact discriminant factorization, v_crit = 5 over 4, and v = 9 over 8 witness)
    m2 = Fraction(4)
    sqrt_m2 = Fraction(2)
    r2 = Fraction(5)
    v_crit = fdiv(r2, r2 - Fraction(1)) * ((sqrt_m2 - Fraction(1)) ** 2)
    check(v_crit == Fraction(5, 4), "v_crit(5, 4) = 5 over 4")
    x_c = fdiv(r2 - sqrt_m2, r2 * (sqrt_m2 - Fraction(1)))
    check(x_c == Fraction(3, 5), "double root x_c = 3 over 5")
    for k in range(0, 11):
        xk = Fraction(k, 5)
        check(q_poly(xk, v_crit, r2, m2) == fdiv((Fraction(5) * xk - Fraction(3)) ** 2, Fraction(4)), "exact square at v_crit")

    for v_test in (Fraction(1, 2), Fraction(9, 8), Fraction(5, 4), Fraction(2)):
        A = v_test * r2
        B = v_test * (Fraction(1) + r2) - r2 * (m2 - Fraction(1))
        C = v_test + r2 - m2
        disc_direct = B * B - Fraction(4) * A * C
        disc_fact = (r2 - Fraction(1)) ** 2 * v_test * v_test - Fraction(2) * r2 * (r2 - Fraction(1)) * (m2 + Fraction(1)) * v_test + r2 * r2 * (m2 - Fraction(1)) ** 2
        check(disc_direct == disc_fact, "discriminant factorization identity")

    v_sub = Fraction(9, 8)
    x_max = Fraction(1, 3)
    x_min = Fraction(17, 15)
    check(q_poly(x_max, v_sub, r2, m2) == Fraction(0), "exact x_max = 1 over 3")
    check(q_poly(x_min, v_sub, r2, m2) == Fraction(0), "exact x_min = 17 over 15")
    check(x_max < x_c < x_min, "extrema bracket x_c")
    check(q_poly(Fraction(0), v_sub, r2, m2) > Fraction(0), "rising at 0")
    check(q_poly(x_c, v_sub, r2, m2) < Fraction(0), "falling between x_max and x_min")
    check(q_poly(Fraction(2), v_sub, r2, m2) > Fraction(0), "rising at high pressure")

    # Gate 3: Theorem 3 (binary-mixture OFAST critical mole fraction y_crit = 2 over 3)
    k_a_lp, k_a_np = Fraction(1), Fraction(5)
    k_b_lp, k_b_np = Fraction(2), Fraction(2)
    r_star = Fraction(3)
    num_y = r_star * k_b_lp - k_b_np
    den_y = (k_a_np - r_star * k_a_lp) + num_y
    y_crit = fdiv(num_y, den_y)
    check(y_crit == Fraction(2, 3), "y_crit = 2 over 3")

    def r_eff(y):
        return fdiv(y * k_a_np + (Fraction(1) - y) * k_b_np, y * k_a_lp + (Fraction(1) - y) * k_b_lp)

    check(r_eff(y_crit) == r_star, "r_eff(y_crit) == r_star")
    r_lo = r_eff(Fraction(1, 2))
    r_hi = r_eff(Fraction(5, 6))
    check(r_lo == Fraction(7, 3) and r_hi == Fraction(27, 7), "r_eff witness values")
    check(exp_breathing_ceiling(r_lo, 2) == Fraction(49, 48) and Fraction(49, 48) < Fraction(9, 8), "y < y_crit suppressed")
    check(exp_breathing_ceiling(r_hi, 2) == Fraction(729, 560) and Fraction(729, 560) > Fraction(9, 8), "y > y_crit breathes")

    # Gate 4: Theorem 4 (closed-pore gate-opening threshold and mandatory re-closing)
    v_lp = Fraction(1, 2)
    x_go_min = fdiv(Fraction(1) - v_lp, v_lp)
    check(x_go_min == Fraction(1), "x_min = 1 at v_lp = 1 over 2")
    psi_go_prime = v_lp - fdiv(Fraction(1), Fraction(1) + x_go_min)
    check(psi_go_prime == Fraction(0), "exact minimum at x_min = 1")
    ln2_lower = fdiv(Fraction(1), Fraction(1) + Fraction(1, 2))
    check(ln2_lower == Fraction(2, 3) and ln2_lower - (Fraction(1) - v_lp) == Fraction(1, 6) > Fraction(0), "strict positive gate-opening ceiling")
    for k in range(0, 10):
        xk = Fraction(k, 3)
        check(Fraction(1) - fdiv(Fraction(1), Fraction(1) + xk) >= Fraction(0), "no gate opening when v_lp = 1")

    print("ALL 4 GATES PASSED: FLEXIBLE MOF OSMOTIC BREATHING AND OFAST VERIFIED")


if __name__ == "__main__":
    main()
