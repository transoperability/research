"""Pure-Fraction exact verifier for the piecewise-quadratic Farkas certificate
closing the high-MAD regime d in [R, 2*mu*(1-mu)] on [0, 1].

Strict hygiene:
- Standard library only: fractions, sys
- Zero floating-point literals or calls, zero math imports, zero /, //, round, assert
- Dual-mode deterministic output (-I -S -B vs -I -S -B -O)
"""
from fractions import Fraction
import sys


def fdiv(a, b):
    if b == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return a * Fraction(b.denominator, b.numerator)


def farkas_coeffs(R, d):
    denom = Fraction(2, 1) * R - d
    a_star = fdiv(R * d, denom)
    r0 = fdiv(a_star * a_star, R)
    c0 = a_star * a_star
    c1 = fdiv(Fraction(-2, 1) * R * (d - R) * (d - R), denom * denom)
    c2 = fdiv(Fraction(-2, 1) * R * R * R, denom * denom)
    c3 = Fraction(1, 1)
    v_kc = fdiv(R * R * d, denom)
    return a_star, r0, c0, c1, c2, c3, v_kc


def eval_eta(c0, c1, c2, c3, y):
    abs_y = y if y >= Fraction(0, 1) else -y
    return c0 + c1 * y + c2 * abs_y + c3 * y * y


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def main():
    lines = []
    # 1. Exact Farkas certificates for high-d witnesses (mu > 1/2, d in (R, 2*mu*(1-mu)])
    cases = [
        ("F1", Fraction(4, 5), Fraction(6, 25)),
        ("F2", Fraction(7, 10), Fraction(9, 25)),
        ("F3", Fraction(3, 5), Fraction(11, 25)),
        ("F_BERN", Fraction(4, 5), Fraction(8, 25)),  # d = 2*L*R -> {-L, R} Bernoulli
        ("F_JOIN", Fraction(4, 5), Fraction(1, 5)),   # d = R -> a* = R, r0 = R
    ]
    for name, mu, d in cases:
        L = mu
        R = Fraction(1, 1) - mu
        if not (d >= R and d <= Fraction(2, 1) * L * R):
            fail(name + " d out of [R, 2LR]")
        a_star, r0, c0, c1, c2, c3, v_kc = farkas_coeffs(R, d)
        if not (a_star >= R and a_star <= L and r0 >= R):
            fail(name + " support/root ordering failed")
        # Check exact factorization at -L, -a_star, 0, R/2, R
        pts = [-L, -a_star, Fraction(0, 1), fdiv(R, Fraction(2, 1)), R]
        for y in pts:
            val = eval_eta(c0, c1, c2, c3, y)
            if y <= Fraction(0, 1):
                fac = (y + a_star) * (y + a_star)
            else:
                fac = (R - y) * (r0 - y)
            if val != fac:
                fail(name + " factorization mismatch at y=" + str(y))
            if val < Fraction(0, 1):
                fail(name + " negative eta at y=" + str(y))
        # Check expectation identity E[eta(Y)] = v - v_kc on v = v_kc and v = d/2
        if c0 + c2 * d + c3 * v_kc != Fraction(0, 1):
            fail(name + " E[eta] != 0 at v = v_kc")
        v_top = fdiv(d, Fraction(2, 1))
        if c0 + c2 * d + c3 * v_top != v_top - v_kc:
            fail(name + " E[eta] != v - v_kc at v = d/2")
        # Check unique boundary law {-a_star, R}
        p_pos = fdiv(d, Fraction(2, 1) * R)
        p_neg = Fraction(1, 1) - p_pos
        m1 = p_neg * (-a_star) + p_pos * R
        md = p_neg * a_star + p_pos * R
        m2 = p_neg * a_star * a_star + p_pos * R * R
        m3 = p_neg * (-a_star * a_star * a_star) + p_pos * (R * R * R)
        expected_m3 = fdiv(Fraction(2, 1) * R * R * R * d * (R - d), (Fraction(2, 1) * R - d) * (Fraction(2, 1) * R - d))
        if not (m1 == 0 and md == d and m2 == v_kc and m3 == expected_m3):
            fail(name + " boundary law moment mismatch")
        # Check strict infeasibility certificate at v_bad = (d^2 + v_kc)/2 when d > R
        if d > R:
            v_bad = fdiv(d * d + v_kc, Fraction(2, 1))
            e_bad = c0 + c2 * d + c3 * v_bad
            if not (e_bad < Fraction(0, 1) and e_bad == v_bad - v_kc):
                fail(name + " infeasibility certificate failed")
        lines.append(
            f"{name} mu={mu} d={d} a_star={a_star} r0={r0} v_kc={v_kc} mu3={m3} OK"
        )

    # 2. Reflected left-high-d witness (mu = 1/5, L = 1/5, R = 4/5, d = 6/25 > L)
    mu_r = Fraction(1, 5)
    L_r = mu_r
    d_r = Fraction(6, 25)
    a_r, r0_r, c0_r, c1_r, c2_r, c3_r, v_kc_r = farkas_coeffs(L_r, d_r)
    v_bad_r = fdiv(d_r * d_r + v_kc_r, Fraction(2, 1))
    if not (c0_r + c2_r * d_r + c3_r * v_bad_r == v_bad_r - v_kc_r < 0):
        fail("REFLECT_L failed")
    lines.append(
        f"REFLECT_L mu={mu_r} L={L_r} d={d_r} v_kc_L={v_kc_r} E_eta_mid={v_bad_r - v_kc_r} OK"
    )

    # 3. Sharp complete variance floor check across (d < min(L,R), d > R, d > L)
    # Also verify exact algebraic gap v_kc - d^2 = d(R-d)^2/(2R-d)
    for tag, mu, d in [
        ("FLOOR_LOW", Fraction(2, 5), Fraction(1, 5)),
        ("FLOOR_R", Fraction(4, 5), Fraction(6, 25)),
        ("FLOOR_L", Fraction(1, 5), Fraction(6, 25)),
    ]:
        L = mu
        R = Fraction(1, 1) - mu
        if d > R:
            v_min = fdiv(R * R * d, Fraction(2, 1) * R - d)
            gap = v_min - d * d
            expected_gap = fdiv(d * (R - d) * (R - d), Fraction(2, 1) * R - d)
            if gap != expected_gap or gap <= 0:
                fail(tag + " R-gap mismatch")
        elif d > L:
            v_min = fdiv(L * L * d, Fraction(2, 1) * L - d)
            gap = v_min - d * d
            expected_gap = fdiv(d * (L - d) * (L - d), Fraction(2, 1) * L - d)
            if gap != expected_gap or gap <= 0:
                fail(tag + " L-gap mismatch")
        else:
            v_min = d * d
            gap = Fraction(0, 1)
        lines.append(f"{tag} mu={mu} d={d} v_min={v_min} gap_over_cs={gap} OK")

    # 4. Negative control: applying eta_R when d < R (mu = 2/5, R = 3/5, d = 1/5 < R)
    # Here a* = R*d/(2R-d) = 3/25 < 3/5 = R, so r0 = 3/125 < R and eta_+(y) turns negative on (r0, R)!
    R_nc = Fraction(3, 5)
    d_nc = Fraction(1, 5)
    a_nc, r0_nc, c0_nc, c1_nc, c2_nc, c3_nc, v_kc_nc = farkas_coeffs(R_nc, d_nc)
    y_mid_nc = fdiv(r0_nc + R_nc, Fraction(2, 1))
    val_nc = eval_eta(c0_nc, c1_nc, c2_nc, c3_nc, y_mid_nc)
    if not (r0_nc < R_nc and val_nc < Fraction(0, 1)):
        fail("NEG_CTRL_LOW_D did not trigger")
    lines.append(
        f"NEG_CTRL_LOW_D R={R_nc} d={d_nc} r0={r0_nc} y_mid={y_mid_nc} eta_y_mid={val_nc} OK"
    )

    lines.append("ALL_CHECKS_PASSED")
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
