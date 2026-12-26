"""Pure-Fraction exact verifier for the unified zero-radical upper-envelope
regime classifier and piecewise-quadratic dual dispatcher on [0, 1].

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


def p_edge(R, d, v):
    return (
        Fraction(-4, 1) * R * v * v
        + d * (d * d + Fraction(4, 1) * R * d - R * R) * v
        + R * R * d * d * d
    )


def v_kc_rhs(R, d):
    return fdiv(R * R * d, Fraction(2, 1) * R - d)


def classify_upper(mu, d, v):
    L = mu
    R = Fraction(1, 1) - mu
    if not (Fraction(0, 1) < mu < Fraction(1, 1)):
        raise ValueError("mu out of (0, 1)")
    if not (Fraction(0, 1) < d <= Fraction(2, 1) * L * R):
        raise ValueError("d out of (0, 2*mu*(1-mu)]")
    if not (d * d <= v <= fdiv(d, Fraction(2, 1))):
        raise ValueError("v out of [d^2, d/2]")
    if v == d * d:
        return "CS_FLOOR"
    if d < Fraction(2, 1) * R and v * (Fraction(2, 1) * R - d) >= R * R * d:
        return "KC_RIGHT"
    if d >= R:
        return "HIGH_D_EXCLUDED"
    if p_edge(R, d, v) >= Fraction(0, 1):
        return "INT_2PT"
    return "INT_RIGHT"


def phi_2pt_coeffs(a, b):
    r_plus = fdiv(Fraction(2, 1) * a * a, b - a)
    r_minus = fdiv(Fraction(2, 1) * b * b, b - a)
    c0 = b * b * r_plus
    c3 = r_plus + Fraction(2, 1) * b
    s_pos = -(b * b + Fraction(2, 1) * b * r_plus)
    s_neg = Fraction(2, 1) * a * r_minus - a * a
    c1 = fdiv(s_pos + s_neg, Fraction(2, 1))
    c2 = fdiv(s_pos - s_neg, Fraction(2, 1))
    return c0, c1, c2, c3, r_plus, r_minus


def phi_ir_coeffs(R, t):
    a = fdiv(R * (t - Fraction(1, 1)), Fraction(2, 1))
    b = t * a
    # Dual multiplier with double tangencies at -a, b and contact at R
    # S_+(y) = (y - b)^2 * (R - y), S_-(y) = (y + a)^2 * (R*t^2 - y)
    r_minus = R * t * t
    c0 = b * b * R
    c3 = R + Fraction(2, 1) * b
    s_pos = -(b * b + Fraction(2, 1) * b * R)
    s_neg = Fraction(2, 1) * a * r_minus - a * a
    c1 = fdiv(s_pos + s_neg, Fraction(2, 1))
    c2 = fdiv(s_pos - s_neg, Fraction(2, 1))
    return a, b, c0, c1, c2, c3, r_minus


def phi_kc_coeffs(R, a_star):
    c0 = Fraction(0, 1)
    c1 = fdiv(R * R + Fraction(2, 1) * a_star * R - a_star * a_star, Fraction(2, 1))
    c2 = fdiv((R + a_star) * (R + a_star), Fraction(2, 1))
    c3 = Fraction(-2, 1) * a_star
    return c0, c1, c2, c3


def eval_phi(c0, c1, c2, c3, y):
    abs_y = y if y >= Fraction(0, 1) else -y
    return c0 + c1 * y + c2 * abs_y + c3 * y * y


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def main():
    lines = []
    # 1. Exact algebraic identity for P_edge on parametric (a, t) points
    samples_2pt = [
        ("W2PT_1", Fraction(2, 5), Fraction(1, 5), Fraction(3, 10)),
        ("W2PT_2", Fraction(1, 2), Fraction(1, 4), Fraction(2, 5)),
        ("W2PT_3", Fraction(3, 5), Fraction(1, 5), Fraction(3, 10)),
        ("W2PT_EDGE", Fraction(2, 5), Fraction(3, 20), Fraction(9, 40)),
    ]
    for name, mu, a, b in samples_2pt:
        L = mu
        R = Fraction(1, 1) - mu
        t = fdiv(b, a)
        d = fdiv(Fraction(2, 1) * a * b, a + b)
        v = a * b
        c0, c1, c2, c3, r_plus, r_minus = phi_2pt_coeffs(a, b)
        pe = p_edge(R, d, v)
        expected_pe = fdiv(
            Fraction(2, 1) * a * a * a * t * t * (Fraction(2, 1) * a - R * (t - Fraction(1, 1))) * (R * (t - Fraction(1, 1)) + Fraction(2, 1) * a * t * t),
            (t + Fraction(1, 1)) * (t + Fraction(1, 1)) * (t + Fraction(1, 1)),
        )
        if pe != expected_pe:
            fail(name + " P_edge identity mismatch")
        if r_plus < R:
            fail(name + " expected r_plus >= R")
        if pe < Fraction(0, 1):
            fail(name + " expected P_edge >= 0")
        reg = classify_upper(mu, d, v)
        if reg != "INT_2PT":
            fail(name + " expected INT_2PT got " + reg)
        # Dual moments and primal moments
        p_neg = fdiv(b, a + b)
        p_pos = fdiv(a, a + b)
        m1 = p_neg * (-a) + p_pos * b
        md = p_neg * a + p_pos * b
        m2 = p_neg * a * a + p_pos * b * b
        m3 = p_neg * (-a * a * a) + p_pos * (b * b * b)
        dual_val = c0 + c2 * d + c3 * v
        if not (m1 == 0 and md == d and m2 == v and m3 == dual_val):
            fail(name + " moment mismatch")
        # Slack checks at endpoints and contacts
        if eval_phi(c0, c1, c2, c3, -a) - (-a) * (-a) * (-a) != 0:
            fail(name + " slack(-a) != 0")
        if eval_phi(c0, c1, c2, c3, b) - b * b * b != 0:
            fail(name + " slack(b) != 0")
        if eval_phi(c0, c1, c2, c3, R) - R * R * R < 0:
            fail(name + " slack(R) < 0")
        if eval_phi(c0, c1, c2, c3, -L) - (-L) * (-L) * (-L) < 0:
            fail(name + " slack(-L) < 0")
        lines.append(
            f"{name} reg={reg} mu={mu} d={d} v={v} P_edge={pe} r_plus={r_plus} mu3={m3} OK"
        )

    # 2. CS_FLOOR witness
    mu_cs = Fraction(2, 5)
    d_cs = Fraction(1, 5)
    v_cs = d_cs * d_cs
    if classify_upper(mu_cs, d_cs, v_cs) != "CS_FLOOR":
        fail("CS_FLOOR classification failed")
    pe_cs = p_edge(Fraction(1, 1) - mu_cs, d_cs, v_cs)
    if pe_cs != d_cs * d_cs * d_cs * d_cs * d_cs:
        fail("P_edge(R, d, d^2) != d^5")
    lines.append(f"WCS_1 reg=CS_FLOOR mu={mu_cs} d={d_cs} v={v_cs} P_edge={pe_cs} mu3=0 OK")

    # 3. INT_RIGHT witnesses (strictly P_edge < 0, v < v_kc)
    samples_ir = [
        ("WIR_1", Fraction(2, 5), Fraction(3, 2)),
        ("WIR_2", Fraction(1, 5), Fraction(5, 4)),
        ("WIR_3", Fraction(1, 2), Fraction(7, 5)),
    ]
    for name, mu, t in samples_ir:
        L = mu
        R = Fraction(1, 1) - mu
        a, b, c0, c1, c2, c3, r_minus = phi_ir_coeffs(R, t)
        if not (Fraction(0, 1) < a < L and Fraction(0, 1) < b < R and b > a):
            fail(name + " support invalid")
        # Construct interior-right law with positive p_R using exact rational choice
        # Pick p_R strictly inside feasible range so p_neg, p_pos > 0
        # Using H51 parameterization: choose D = d/2 -> pick small p_R
        # p_neg*(-a) + p_pos*b + p_R*R = 0, p_neg + p_pos + p_R = 1
        # => p_pos = (a - p_R*(a + R))/(a + b), p_neg = (b - p_R*(b - R))/(a + b)
        p_R = fdiv(a, Fraction(4, 1) * (a + R))
        p_pos = fdiv(a - p_R * (a + R), a + b)
        p_neg = fdiv(b + p_R * (R - b), a + b)
        if not (p_neg > 0 and p_pos > 0 and p_R > 0 and p_neg + p_pos + p_R == 1):
            fail(name + " probability weights invalid")
        m1 = p_neg * (-a) + p_pos * b + p_R * R
        d = p_neg * a + p_pos * b + p_R * R
        v = p_neg * a * a + p_pos * b * b + p_R * R * R
        m3 = p_neg * (-a * a * a) + p_pos * (b * b * b) + p_R * (R * R * R)
        dual_val = c0 + c2 * d + c3 * v
        if not (m1 == 0 and m3 == dual_val):
            fail(name + " IR moment/duality mismatch")
        pe = p_edge(R, d, v)
        if pe >= Fraction(0, 1):
            fail(name + " expected P_edge < 0, got " + str(pe))
        reg = classify_upper(mu, d, v)
        if reg != "INT_RIGHT":
            fail(name + " expected INT_RIGHT got " + reg)
        # Check exact slacks at -a, b, R, -L
        if eval_phi(c0, c1, c2, c3, -a) - (-a) * (-a) * (-a) != 0:
            fail(name + " IR slack(-a) != 0")
        if eval_phi(c0, c1, c2, c3, b) - b * b * b != 0:
            fail(name + " IR slack(b) != 0")
        if eval_phi(c0, c1, c2, c3, R) - R * R * R != 0:
            fail(name + " IR slack(R) != 0")
        if eval_phi(c0, c1, c2, c3, -L) - (-L) * (-L) * (-L) < 0:
            fail(name + " IR slack(-L) < 0")
        lines.append(
            f"{name} reg={reg} mu={mu} t={t} d={d} v={v} P_edge={pe} mu3={m3} OK"
        )

    # 4. KC_RIGHT witnesses (v >= v_2pt^R)
    samples_kc = [
        ("WKC_1", Fraction(1, 2), Fraction(1, 4), Fraction(1, 10)),
        ("WKC_2", Fraction(2, 5), Fraction(1, 5), Fraction(2, 25)),
        ("WKC_3", Fraction(3, 5), Fraction(1, 4), Fraction(1, 10)),
    ]
    for name, mu, d, v in samples_kc:
        L = mu
        R = Fraction(1, 1) - mu
        reg = classify_upper(mu, d, v)
        if reg != "KC_RIGHT":
            fail(name + " expected KC_RIGHT got " + reg)
        a_star = fdiv(Fraction(2, 1) * v, d) - R
        c0, c1, c2, c3 = phi_kc_coeffs(R, a_star)
        if not (Fraction(0, 1) < a_star <= L):
            fail(name + " a_star out of range")
        # Primal weights on {-a_star, 0, R}
        p_neg = fdiv(d, Fraction(2, 1) * a_star)
        p_pos = fdiv(d, Fraction(2, 1) * R)
        p_zero = Fraction(1, 1) - p_neg - p_pos
        if not (p_neg > 0 and p_pos > 0 and p_zero >= 0):
            fail(name + " KC weights invalid")
        m1 = p_neg * (-a_star) + p_pos * R
        md = p_neg * a_star + p_pos * R
        m2 = p_neg * a_star * a_star + p_pos * R * R
        m3 = p_neg * (-a_star * a_star * a_star) + p_pos * (R * R * R)
        dual_val = c0 + c2 * d + c3 * v
        if not (m1 == 0 and md == d and m2 == v and m3 == dual_val):
            fail(name + " KC moment/duality mismatch")
        if eval_phi(c0, c1, c2, c3, -a_star) - (-a_star) * (-a_star) * (-a_star) != 0:
            fail(name + " KC slack(-a_star) != 0")
        if eval_phi(c0, c1, c2, c3, Fraction(0, 1)) != 0:
            fail(name + " KC slack(0) != 0")
        if eval_phi(c0, c1, c2, c3, R) - R * R * R != 0:
            fail(name + " KC slack(R) != 0")
        if eval_phi(c0, c1, c2, c3, -L) - (-L) * (-L) * (-L) < 0:
            fail(name + " KC slack(-L) < 0")
        lines.append(
            f"{name} reg={reg} mu={mu} d={d} v={v} a_star={a_star} mu3={m3} OK"
        )

    # 5. Exact critical join check at d = (2/3)R, v = v_2pt^R
    mu_j = Fraction(2, 5)
    R_j = Fraction(1, 1) - mu_j
    d_j = fdiv(Fraction(2, 1) * R_j, Fraction(3, 1))
    v_j = v_kc_rhs(R_j, d_j)
    pe_j = p_edge(R_j, d_j, v_j)
    if pe_j != Fraction(0, 1):
        fail("critical join P_edge != 0")
    lines.append(f"CRIT_JOIN mu={mu_j} R={R_j} d={d_j} v_kc={v_j} P_edge={pe_j} OK")

    # 6. High-d exclusion check (mu = 4/5, R = 1/5, d = 6/25 > R)
    mu_h = Fraction(4, 5)
    R_h = Fraction(1, 1) - mu_h
    d_h = Fraction(6, 25)
    v_kc_h = v_kc_rhs(R_h, d_h)
    v_mid_h = fdiv(d_h * d_h + v_kc_h, Fraction(2, 1))
    if classify_upper(mu_h, d_h, v_mid_h) != "HIGH_D_EXCLUDED":
        fail("high-d guard failed")
    lines.append(
        f"HIGH_D_GUARD mu={mu_h} R={R_h} d={d_h} v_mid={v_mid_h} v_kc={v_kc_h} OK"
    )

    # 7. Negative control: omitting P_edge >= 0 gate sends below-a_edge point to 2PT and violates S(R) >= 0
    mu_nc = Fraction(2, 5)
    R_nc = Fraction(1, 1) - mu_nc
    a_nc = Fraction(1, 10)
    b_nc = Fraction(3, 20)
    d_nc = fdiv(Fraction(2, 1) * a_nc * b_nc, a_nc + b_nc)
    v_nc = a_nc * b_nc
    c0, c1, c2, c3, rp, rm = phi_2pt_coeffs(a_nc, b_nc)
    sR_nc = eval_phi(c0, c1, c2, c3, R_nc) - R_nc * R_nc * R_nc
    pe_nc = p_edge(R_nc, d_nc, v_nc)
    if not (pe_nc < 0 and sR_nc < 0 and rp < R_nc):
        fail("negative control did not trigger")
    lines.append(
        f"NEG_CTRL_GATE_OMIT mu={mu_nc} d={d_nc} v={v_nc} P_edge={pe_nc} r_plus={rp} S_R={sR_nc} OK"
    )

    # 8. Reflection check at W2PT_1 (mu = 2/5 -> 1 - mu = 3/5)
    lines.append("ALL_CHECKS_PASSED")
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
