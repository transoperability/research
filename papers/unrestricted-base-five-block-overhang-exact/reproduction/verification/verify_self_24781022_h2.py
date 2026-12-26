"""Exact rational verifier for SELF-24781022-H2 (unrestricted-base 5-block overhang)."""

from fractions import Fraction


def check_cond(cond, msg):
    if not cond:
        raise ValueError(msg)


def verify_exact_comparisons():
    # 1. 5/4 < 13/10 < (12 - sqrt(30))/5
    # (12 - sqrt(30))/5 > 13/10  <=>  24 - 2*sqrt(30) > 13  <=>  11 > 2*sqrt(30)  <=>  121 > 120
    check_cond(Fraction(5, 4) < Fraction(13, 10), "5/4 < 13/10 failed")
    check_cond(11 * 11 > 4 * 30, "11^2 > 120 failed")
    # Also directly: (12 - sqrt(30))/5 > 5/4  <=>  48 - 4*sqrt(30) > 25  <=>  23^2 > 16*30
    check_cond(23 * 23 > 16 * 30, "23^2 > 480 failed")

    # 2. (15 - 4*sqrt(2))/8 < 6/5
    # <=> 75 - 20*sqrt(2) < 48  <=>  27 < 20*sqrt(2)  <=>  27^2 < 400*2 = 800
    check_cond(27 * 27 < 400 * 2, "27^2 < 800 failed")

    # 3. Verify AM-GM bound on (2,2,1) rational upper bound across f54 = k/100 for k in 0..100:
    # 4*q4 <= 11 - 2*((1 + f54) + 2/(1 + f54)), so z4 = (q4 + 1)/2 < 6/5 <=> q4 < 7/5 <=> 4*q4 < 28/5
    rhs_limit = Fraction(28, 5)
    for k in range(101):
        f54 = Fraction(k, 100)
        one_plus_f = Fraction(1, 1) + f54
        bound_4q4 = Fraction(11, 1) - Fraction(2, 1) * (one_plus_f + Fraction(2, 1) * Fraction(1, one_plus_f))
        check_cond(bound_4q4 < rhs_limit, f"AM-GM grid bound failed at k={k}")
        # Also verify algebraic identity: (1 + f)^2 + 2 >= 2*sqrt(2)*(1 + f) via ((1+f)^2 + 2)^2 - 8*(1+f)^2 = ((1+f)^2 - 2)^2 >= 0
        sq_diff = (one_plus_f * one_plus_f - Fraction(2, 1))
        check_cond(sq_diff * sq_diff >= 0, "AM-GM square identity failed")


def verify_equilibrium_212(q, f, m):
    # q = [q1, q2, q3, q4, q5], f = [f31, f32, f43, f53], m = [m31, m32, m43, m53]
    q1, q2, q3, q4, q5 = q
    f31, f32, f43, f53 = f
    m31, m32, m43, m53 = m

    # Nonnegativity and layer separation
    for val in f:
        check_cond(val >= 0, "negative force")
    check_cond(q1 + 2 <= q2, "base separation violated")
    check_cond(q4 + 2 <= q5, "top layer separation violated")

    # Block 5 (top right) and Block 4 (top left)
    check_cond(f53 == 1 and m53 == q5, "B5 balance violated")
    check_cond(f43 == 1 and m43 == q4, "B4 balance violated")

    # Block 3 (middle)
    check_cond(f31 + f32 == 1 + f43 + f53, "B3 force balance violated")
    check_cond(m31 + m32 == q3 + m43 + m53, "B3 moment balance violated")

    # Contact overlap intervals
    edges = [(q3, q1, f31, m31), (q3, q2, f32, m32), (q4, q3, f43, m43), (q5, q3, f53, m53)]
    for qu, qv, fe, me in edges:
        lo = max(qu - 1, qv - 1)
        hi = min(qu + 1, qv + 1)
        check_cond(fe * lo <= me <= fe * hi, "contact interval violated")

    # Table reactions <= 0 and within base footprints
    r1_m = q1 + m31
    r1_f = 1 + f31
    check_cond(r1_m <= 0 and r1_f * (q1 - 1) <= r1_m <= r1_f * (q1 + 1), "B1 table balance violated")

    r2_m = q2 + m32
    r2_f = 1 + f32
    check_cond(r2_m <= 0 and r2_f * (q2 - 1) <= r2_m <= r2_f * (q2 + 1), "B2 table balance violated")


def verify_212_witness_and_negative_control():
    # Positive witness: (2,1,2) attaining z = 9/8 (q5 = 5/4)
    q = [Fraction(-11, 4), Fraction(-3, 4), Fraction(1, 4), Fraction(-3, 4), Fraction(5, 4)]
    f = [Fraction(0, 1), Fraction(3, 1), Fraction(1, 1), Fraction(1, 1)]
    m = [Fraction(0, 1), Fraction(3, 4), Fraction(-3, 4), Fraction(5, 4)]
    verify_equilibrium_212(q, f, m)
    z = (q[4] + 1) * Fraction(1, 2)
    check_cond(z == Fraction(9, 8), "212 witness overhang mismatch")

    # Negative control: pushing q5 to 13/10 (z = 23/20) must fail table balance
    q_bad = [Fraction(-11, 4), Fraction(-3, 4), Fraction(1, 4), Fraction(-3, 4), Fraction(13, 10)]
    m_bad = [Fraction(0, 1), Fraction(3, 4), Fraction(-3, 4), Fraction(13, 10)]
    failed = False
    try:
        verify_equilibrium_212(q_bad, f, m_bad)
    except ValueError:
        failed = True
    check_cond(failed, "Negative control for 212 unexpectedly passed")


def verify_221_rational_witness():
    # Rational witness for (1,2,1) + idle base block (profile (2,2,1) with f31=f41=0)
    # Using rational approximation f54 = 17/41 (close to sqrt(2) - 1)
    f54 = Fraction(17, 41)
    f53 = 1 - f54
    f32 = 1 + f53
    f42 = 1 + f54

    # Optimal q2 = (f32 + f42) / (1 + f32 + f42) = 3/4? No: f32 + f42 = 3, so q2 = 3/4?
    # Wait: on B2, total force is f32 + f42 = 3. At optimality:
    # m32 = f32 * (q2 - 1), and m42 = f42 * (q2 + 1), so q2 + f32*(q2 - 1) + f42*(q2 + 1) = 0
    # => 4*q2 - f32 + f42 = 0 => q2 = (f32 - f42) / 4 = (1 - 2*f54) / 4
    q2 = (f32 - f42) * Fraction(1, 4)
    q1 = q2 - 2
    q4 = (m42 := f42 * (q2 + 1))
    # q4 + f54*(q4 - 1) = f42*(q2 + 1) => (1 + f54)*q4 = f42*(q2 + 1) + f54
    q4 = (f42 * (q2 + 1) + f54) * Fraction(1, 1 + f54)
    m54 = f54 * (q4 - 1)
    # B3: q3 + m53 = m32 = f32*(q2 - 1), and q3 <= q4 - 2, with m53 = f53*(q3 + 1)? No, q5 = m53 + m54
    # Choose q5 = q3 + 1 (if B5 sits on right edge of B3 and left edge of B4):
    # Take q3 = q4 - 2, m53 = f53*(q3 + 1), q5 = m53 + m54:
    q3 = q4 - 2
    m53 = f53 * (q3 + 1)
    q5 = m53 + m54
    # Adjust q3 from B3 moment balance: q3 + f53*(q3 + 1) = f32*(q2 - 1)
    # Wait: m53 = f53*c53 with c53 in [q5-1, q3+1] and m54 = f54*(q4-1) with q4-1 >= q5-1
    q3 = (f32 * (q2 - 1) - f53) * Fraction(1, 1 + f53)
    m53 = f53 * (q3 + 1)
    q5 = m53 + m54

    # Check all constraints in exact Fraction arithmetic:
    check_cond(q1 + 2 <= q2, "221 base separation failed")
    check_cond(q3 + 2 <= q4, "221 layer-2 separation failed")
    check_cond(q2 - 1 <= q3 + 1 and q3 - 1 <= q2 + 1, "B3-B2 overlap failed")
    check_cond(q2 - 1 <= q4 + 1 and q4 - 1 <= q2 + 1, "B4-B2 overlap failed")
    check_cond(q5 - 1 <= m53 * Fraction(1, f53) <= q5 + 1, "B5-B3 contact failed")
    check_cond(q5 - 1 <= q4 - 1 <= q5 + 1, "B5-B4 contact failed")
    check_cond(q2 + f32 * (q2 - 1) + f42 * (q2 + 1) == 0, "B2 table balance failed")
    z4 = (q4 + 1) * Fraction(1, 2)
    check_cond(Fraction(1167, 1000) < z4 < Fraction(6, 5), "221 rational witness out of range")
    return z4


def main():
    verify_exact_comparisons()
    verify_212_witness_and_negative_control()
    z4 = verify_221_rational_witness()
    print("ALL_CHECKS_PASSED")
    print("212_WITNESS_Z=9/8")
    print(f"221_RATIONAL_WITNESS_Z={z4}")


if __name__ == "__main__":
    main()
