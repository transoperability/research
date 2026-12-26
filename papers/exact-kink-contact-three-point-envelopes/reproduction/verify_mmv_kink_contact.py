from fractions import Fraction
import sys

def f_int(n):
    return Fraction(n, 1)

def f_mul(a, b):
    return a * b

def f_sub(a, b):
    return a - b

def f_add(a, b):
    return a + b

def f_inv(a):
    return Fraction(a.denominator, a.numerator)

def f_div(a, b):
    return f_mul(a, f_inv(b))

ONE = f_int(1)
TWO = f_int(2)

def fail(msg):
    print("FAIL " + msg)
    sys.exit(1)

def check_eq(a, b, msg):
    if a != b:
        fail(f"{msg}: {a} != {b}")

def check_gt(a, b, msg):
    if not (a > b):
        fail(f"{msg}: expected {a} > {b}")

def check_ge(a, b, msg):
    if not (a >= b):
        fail(f"{msg}: expected {a} >= {b}")

def check_le(a, b, msg):
    if not (a <= b):
        fail(f"{msg}: expected {a} <= {b}")

def v_2pt_L(mu, d):
    return f_div(f_mul(f_mul(mu, mu), d), f_sub(f_mul(TWO, mu), d))

def v_2pt_R(mu, d):
    R = f_sub(ONE, mu)
    return f_div(f_mul(f_mul(R, R), d), f_sub(f_mul(TWO, R), d))

def check_kc_right(mu, d, v, label):
    # Support {mu - a*, mu, 1} centered at {-a*, 0, R}
    L = mu
    R = f_sub(ONE, mu)
    D = f_div(d, TWO)
    a = f_sub(f_div(v, D), R)
    check_gt(a, f_int(0), f"{label} a*>0")
    check_le(a, L, f"{label} a*<=L")
    p1 = f_div(D, R)
    pm_neg = f_div(D, a)
    p0 = f_sub(ONE, f_add(p1, pm_neg))
    check_ge(p0, f_int(0), f"{label} p0>=0")
    check_gt(p1, f_int(0), f"{label} p1>0")
    check_gt(pm_neg, f_int(0), f"{label} p_->0")
    check_eq(f_add(f_add(pm_neg, p0), p1), ONE, f"{label} mass_sum")
    check_eq(f_add(f_mul(pm_neg, -a), f_mul(p1, R)), f_int(0), f"{label} E[Y]=0")
    check_eq(f_add(f_mul(pm_neg, a), f_mul(p1, R)), d, f"{label} E|Y|=d")
    ev = f_add(f_mul(pm_neg, f_mul(a, a)), f_mul(p1, f_mul(R, R)))
    check_eq(ev, v, f"{label} E[Y^2]=v")
    mu3 = f_add(f_mul(pm_neg, f_mul(-a, f_mul(a, a))), f_mul(p1, f_mul(R, f_mul(R, R))))
    formula = f_mul(v, f_sub(f_mul(TWO, R), f_div(f_mul(TWO, v), d)))
    check_eq(mu3, formula, f"{label} mu3_R formula")
    return a, mu3, (pm_neg, p0, p1)

def check_kc_left(mu, d, v, label):
    # Support {0, mu, mu + b*} centered at {-L, 0, b*}
    L = mu
    R = f_sub(ONE, mu)
    D = f_div(d, TWO)
    b = f_sub(f_div(v, D), L)
    check_gt(b, f_int(0), f"{label} b*>0")
    check_le(b, R, f"{label} b*<=R")
    p_neg = f_div(D, L)
    p_pos = f_div(D, b)
    p0 = f_sub(ONE, f_add(p_neg, p_pos))
    check_ge(p0, f_int(0), f"{label} p0>=0")
    check_gt(p_neg, f_int(0), f"{label} p_->0")
    check_gt(p_pos, f_int(0), f"{label} p_+>0")
    check_eq(f_add(f_add(p_neg, p0), p_pos), ONE, f"{label} mass_sum")
    check_eq(f_add(f_mul(p_neg, -L), f_mul(p_pos, b)), f_int(0), f"{label} E[Y]=0")
    check_eq(f_add(f_mul(p_neg, L), f_mul(p_pos, b)), d, f"{label} E|Y|=d")
    ev = f_add(f_mul(p_neg, f_mul(L, L)), f_mul(p_pos, f_mul(b, b)))
    check_eq(ev, v, f"{label} E[Y^2]=v")
    mu3 = f_add(f_mul(p_neg, f_mul(-L, f_mul(L, L))), f_mul(p_pos, f_mul(b, f_mul(b, b))))
    formula = f_mul(v, f_sub(f_div(f_mul(TWO, v), d), f_mul(TWO, L)))
    check_eq(mu3, formula, f"{label} mu3_L formula")
    return b, mu3, (p_neg, p0, p_pos)

def main():
    # Interior middle-third witnesses K1-K4 where both kink-contact families coexist
    cases = [
        ("K1_mid", Fraction(1, 2), Fraction(1, 4), Fraction(1, 10)),
        ("K2_mid_hi", Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)),
        ("K3_left_mid", Fraction(2, 5), Fraction(1, 4), Fraction(1, 9)),
        ("K4_right_mid", Fraction(3, 5), Fraction(1, 4), Fraction(1, 9)),
        ("K5_left_edge", Fraction(1, 3), Fraction(1, 4), Fraction(1, 9)),
        ("K6_right_edge", Fraction(2, 3), Fraction(1, 4), Fraction(1, 9)),
    ]
    for label, mu, d, v in cases:
        v2L = v_2pt_L(mu, d)
        v2R = v_2pt_R(mu, d)
        check_ge(v, v2L, f"{label} v>=v2L")
        check_ge(v, v2R, f"{label} v>=v2R")
        a, mu3_R, mR = check_kc_right(mu, d, v, label + "_R")
        b, mu3_L, mL = check_kc_left(mu, d, v, label + "_L")
        diff = f_sub(mu3_R, mu3_L)
        expected_diff = f_mul(f_mul(TWO, v), f_sub(ONE, f_div(f_mul(TWO, v), d)))
        check_eq(diff, expected_diff, f"{label} exact diff identity")
        if v == f_div(d, TWO):
            check_eq(diff, f_int(0), f"{label} zero diff at v=d/2")
        else:
            check_gt(diff, f_int(0), f"{label} strict gap mu3_R > mu3_L")
        print(f"PASS {label} mu={mu} d={d} v={v} a*={a} b*={b} mu3_R={mu3_R} mu3_L={mu3_L} diff={diff}")

    # Reflection anti-symmetry check between K3 (mu=2/5) and K4 (mu=3/5)
    _, m3R_a, _ = check_kc_right(Fraction(2, 5), Fraction(1, 4), Fraction(1, 9), "REF_A")
    _, m3L_b, _ = check_kc_left(Fraction(3, 5), Fraction(1, 4), Fraction(1, 9), "REF_B")
    check_eq(m3R_a, -m3L_b, "reflection mu3_R(2/5) == -mu3_L(3/5)")
    print(f"PASS REFLECTION mu3_R(2/5)={m3R_a} == -mu3_L(3/5)={-m3L_b}")

    # Separation check: ordering v2L < v2R iff mu < 1/2
    check_gt(v_2pt_R(Fraction(2, 5), Fraction(1, 4)), v_2pt_L(Fraction(2, 5), Fraction(1, 4)), "mu<1/2 v2L<v2R")
    check_gt(v_2pt_L(Fraction(3, 5), Fraction(1, 4)), v_2pt_R(Fraction(3, 5), Fraction(1, 4)), "mu>1/2 v2R<v2L")
    check_eq(v_2pt_L(Fraction(1, 2), Fraction(1, 4)), v_2pt_R(Fraction(1, 2), Fraction(1, 4)), "mu=1/2 v2L==v2R")
    print("PASS ORDERING v2L<v2R iff mu<1/2")
    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
