"""Exact rational verifier for the left-clipped third central moment envelope
under fixed mean, mean absolute deviation (MAD), and variance on [0, 1].
Pure fractions.Fraction arithmetic; zero floating-point operations.
"""

from fractions import Fraction


def F(n, d=1):
    return Fraction(n, d)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    if fb == 0:
        raise ZeroDivisionError("zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def require(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


def dual_eval(z, a, b, c, e):
    az = z if z >= 0 else -z
    return a + b * z + c * az + e * z * z


def check_witness(name, L, x_pos, p0, expect_boundary=False):
    one = F(1, 1)
    two = F(2, 1)
    R = one - L
    require(L > 0 and R > 0, name + ": invalid L, R")
    require(R > two * L, name + ": requires mu = L < 1/3")

    x_crit = L + fdiv(two * L * L, R)
    require(x_crit < R, name + ": x_crit must be strictly below R")
    require(x_pos >= x_crit and x_pos < R, name + ": x_pos out of [x_crit, R)")

    p0_lo = fdiv(x_pos, L + x_pos)
    p0_hi = R
    require(p0 > p0_lo and p0 < p0_hi, name + ": p0 not strictly inside (x+/(L+x+), R)")

    pR = fdiv((L + x_pos) * p0 - x_pos, R - x_pos)
    p_pos = fdiv(R - p0, R - x_pos)
    require(p0 > 0 and p_pos > 0 and pR > 0, name + ": non-positive probability")
    require(p0 + p_pos + pR == one, name + ": probability sum != 1")

    mean_z = (-L) * p0 + x_pos * p_pos + R * pR
    require(mean_z == 0, name + ": mean_z != 0")

    d = L * p0 + x_pos * p_pos + R * pR
    require(d == two * L * p0, name + ": MAD formula mismatch")

    v = L * L * p0 + x_pos * x_pos * p_pos + R * R * pR
    v_formula = fdiv(d, two) - x_pos * (R - p0)
    require(v == v_formula, name + ": variance formula mismatch")

    x_rec = fdiv(fdiv(d, two) - v, R - fdiv(d, two * L))
    require(x_rec == x_pos, name + ": linear recovery of x_pos failed")

    mu3 = (-L) * (-L) * (-L) * p0 + x_pos * x_pos * x_pos * p_pos + R * R * R * pR
    skew_sq = fdiv(mu3 * mu3, v * v * v)

    a = R * x_pos * x_pos
    e = R + two * x_pos
    bc_plus = -(two * R * x_pos + x_pos * x_pos)
    bc_minus = fdiv(a, L) + e * L + L * L
    b = fdiv(bc_plus + bc_minus, two)
    c = fdiv(bc_plus - bc_minus, two)

    dual_val = a + c * d + e * v
    require(dual_val == mu3, name + ": duality gap != 0")

    qL = L * L + (e + L) * L - fdiv(a, L)
    qL_factored = -fdiv((x_pos + L) * (R * (x_pos - L) - two * L * L), L)
    require(qL == qL_factored, name + ": q(L) factorization mismatch")
    if expect_boundary:
        require(qL == 0, name + ": expected q(L) == 0 at boundary")
        require(x_pos == x_crit, name + ": expected x_pos == x_crit at boundary")
    else:
        require(qL < 0, name + ": expected q(L) < 0 in strict interior")

    # Contact conditions
    require(dual_eval(-L, a, b, c, e) == (-L) * (-L) * (-L), name + ": contact at -L failed")
    require(dual_eval(x_pos, a, b, c, e) == x_pos * x_pos * x_pos, name + ": contact at x+ failed")
    require(dual_eval(R, a, b, c, e) == R * R * R, name + ": contact at R failed")
    require(dual_eval(F(0, 1), a, b, c, e) == a and a > 0, name + ": strict gap at 0 failed")

    # Exact rational grid dominance check on [-L, R] (N=24 subintervals on each side)
    N = 24
    for k in range(N + 1):
        z_left = -L + fdiv(k * L, N)
        gap_left = dual_eval(z_left, a, b, c, e) - z_left * z_left * z_left
        require(gap_left >= 0, name + ": dual violation on [-L, 0]")
        if z_left == -L:
            require(gap_left == 0, name + ": missing zero at -L")
        else:
            require(gap_left > 0, name + ": unexpected interior zero on (-L, 0]")

        z_right = fdiv(k * R, N)
        gap_right = dual_eval(z_right, a, b, c, e) - z_right * z_right * z_right
        factored_right = (R - z_right) * (z_right - x_pos) * (z_right - x_pos)
        require(gap_right == factored_right, name + ": right-side factorization mismatch")
        require(gap_right >= 0, name + ": dual violation on [0, R]")

    print(
        "PASS", name,
        "L=" + str(L),
        "R=" + str(R),
        "x_crit=" + str(x_crit),
        "x+=" + str(x_pos),
        "p0=" + str(p0),
        "p+=" + str(p_pos),
        "pR=" + str(pR),
        "d=" + str(d),
        "v=" + str(v),
        "mu3=" + str(mu3),
        "skew_sq=" + str(skew_sq),
        "qL=" + str(qL),
        "a=" + str(a),
        "b=" + str(b),
        "c=" + str(c),
        "e=" + str(e),
    )


def check_negative_controls():
    two = F(2, 1)

    # NC1: x_pos below x_crit violates q(L) <= 0 and creates explicit dual violation on (-L, 0)
    L1 = F(1, 4)
    R1 = F(3, 4)
    x1 = F(1, 3)
    x_crit1 = L1 + fdiv(two * L1 * L1, R1)
    require(x1 < x_crit1, "NC1: expected x1 < x_crit1")
    a1 = R1 * x1 * x1
    e1 = R1 + two * x1
    bc_plus1 = -(two * R1 * x1 + x1 * x1)
    bc_minus1 = fdiv(a1, L1) + e1 * L1 + L1 * L1
    b1 = fdiv(bc_plus1 + bc_minus1, two)
    c1 = fdiv(bc_plus1 - bc_minus1, two)
    qL1 = L1 * L1 + (e1 + L1) * L1 - fdiv(a1, L1)
    z_viol = F(-1, 5)
    gap_viol = dual_eval(z_viol, a1, b1, c1, e1) - z_viol * z_viol * z_viol
    require(qL1 > 0 and gap_viol < 0, "NC1: expected positive q(L) and negative dual gap")
    print("PASS NC1 x_crit=" + str(x_crit1), "x+=" + str(x1), "qL=" + str(qL1), "z_viol=" + str(z_viol), "gap=" + str(gap_viol))

    # NC2: mu >= 1/3 has empty strict left-clipped regime (x_crit >= R)
    L2a = F(1, 3)
    R2a = F(2, 3)
    xc2a = L2a + fdiv(two * L2a * L2a, R2a)
    L2b = F(2, 5)
    R2b = F(3, 5)
    xc2b = L2b + fdiv(two * L2b * L2b, R2b)
    require(xc2a == R2a and xc2b > R2b, "NC2: expected empty left-clipped regime for L >= 1/3")
    print("PASS NC2 L=1/3:x_crit=" + str(xc2a) + "==R=" + str(R2a), "L=2/5:x_crit=" + str(xc2b) + ">R=" + str(R2b))

    # NC3: boundary probabilities p0 = R (p+ = 0) and p0 = x+/(L+x+) (pR = 0)
    L3 = F(1, 4)
    R3 = F(3, 4)
    x3 = F(1, 2)
    p0_hi = R3
    p_pos_hi = fdiv(R3 - p0_hi, R3 - x3)
    p0_lo = fdiv(x3, L3 + x3)
    pR_lo = fdiv((L3 + x3) * p0_lo - x3, R3 - x3)
    require(p_pos_hi == 0 and pR_lo == 0, "NC3: expected boundary degeneracies")
    print("PASS NC3 p0_hi=" + str(p0_hi) + "=>p+=" + str(p_pos_hi), "p0_lo=" + str(p0_lo) + "=>pR=" + str(pR_lo))


def main():
    check_witness("W1_interior", F(1, 4), F(1, 2), F(7, 10), expect_boundary=False)
    check_witness("W2_boundary", F(1, 4), F(5, 12), F(2, 3), expect_boundary=True)
    check_witness("W3_interior", F(1, 5), F(1, 2), F(3, 4), expect_boundary=False)
    check_witness("W4_interior", F(1, 6), F(1, 2), F(4, 5), expect_boundary=False)
    check_negative_controls()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
