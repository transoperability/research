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
THREE = f_int(3)

def fail(msg):
    print("FAIL " + msg)
    sys.exit(1)

def check_eq(a, b, msg):
    if a != b:
        fail(f"{msg}: {a} != {b}")

def check_gt(a, b, msg):
    if not (a > b):
        fail(f"{msg}: expected {a} > {b}")

def check_lt(a, b, msg):
    if not (a < b):
        fail(f"{msg}: expected {a} < {b}")

def check_le(a, b, msg):
    if not (a <= b):
        fail(f"{msg}: expected {a} <= {b}")

def d_max(mu):
    return f_mul(TWO, f_mul(mu, f_sub(ONE, mu)))

def d_lc(mu):
    return f_mul(mu, f_add(ONE, mu))

def d_rc(mu):
    R = f_sub(ONE, mu)
    return f_mul(R, f_sub(TWO, mu))

def v_clip_L(mu, d):
    R = f_sub(ONE, mu)
    return f_sub(f_div(d, R), d_lc(mu))

def v_2pt_L(mu, d):
    return f_div(f_mul(f_mul(mu, mu), d), f_sub(f_mul(TWO, mu), d))

def gap_L(mu, d):
    R = f_sub(ONE, mu)
    num = f_mul(f_sub(d, d_lc(mu)), f_sub(d_max(mu), d))
    den = f_mul(R, f_sub(f_mul(TWO, mu), d))
    return f_div(num, den)

def v_clip_R(mu, d):
    return f_sub(f_div(d, mu), d_rc(mu))

def v_2pt_R(mu, d):
    R = f_sub(ONE, mu)
    return f_div(f_mul(f_mul(R, R), d), f_sub(f_mul(TWO, R), d))

def gap_R(mu, d):
    R = f_sub(ONE, mu)
    num = f_mul(f_sub(d, d_rc(mu)), f_sub(d_max(mu), d))
    den = f_mul(mu, f_sub(f_mul(TWO, R), d))
    return f_div(num, den)

def x_minus_max(mu, d):
    R = f_sub(ONE, mu)
    return f_div(f_mul(R, d), f_sub(f_mul(TWO, R), d))

def x_minus_crit(mu):
    R = f_sub(ONE, mu)
    return f_div(f_mul(R, f_sub(TWO, mu)), mu)

def recover_xm(mu, d, v):
    R = f_sub(ONE, mu)
    half_d = f_div(d, TWO)
    p1 = f_div(d, f_mul(TWO, R))
    return f_div(f_sub(half_d, v), f_sub(mu, p1))

def check_right_3pt_law(mu, d, xm, v, label):
    L = mu
    R = f_sub(ONE, mu)
    p1 = f_div(d, f_mul(TWO, R))
    den = f_sub(L, xm)
    pm = f_div(f_sub(L, p1), den)
    p0 = f_div(f_sub(f_mul(f_add(R, xm), p1), xm), den)
    check_gt(p1, f_int(0), f"{label} p1>0")
    check_gt(pm, f_int(0), f"{label} pm>0")
    check_gt(p0, f_int(0), f"{label} p0>0")
    check_eq(f_add(f_add(p0, pm), p1), ONE, f"{label} sum=1")
    ey = f_add(f_add(f_mul(p0, -L), f_mul(pm, -xm)), f_mul(p1, R))
    check_eq(ey, f_int(0), f"{label} E[Y]=0")
    emad = f_add(f_add(f_mul(p0, L), f_mul(pm, xm)), f_mul(p1, R))
    check_eq(emad, d, f"{label} E|Y|=d")
    ev = f_add(f_add(f_mul(p0, f_mul(L, L)), f_mul(pm, f_mul(xm, xm))), f_mul(p1, f_mul(R, R)))
    check_eq(ev, v, f"{label} E[Y^2]=v")
    check_eq(recover_xm(mu, d, v), xm, f"{label} recover_xm")
    mu3_R = f_add(f_add(f_mul(p0, f_mul(-L, f_mul(L, L))), f_mul(pm, f_mul(-xm, f_mul(xm, xm)))), f_mul(p1, f_mul(R, f_mul(R, R))))
    return mu3_R

def check_left_3pt_mu3(mu, d, xp):
    L = mu
    R = f_sub(ONE, mu)
    p0 = f_div(d, f_mul(TWO, L))
    den = f_sub(R, xp)
    pp = f_div(f_sub(R, p0), den)
    pR = f_div(f_sub(f_mul(f_add(L, xp), p0), xp), den)
    return f_add(f_add(f_mul(p0, f_mul(-L, f_mul(L, L))), f_mul(pp, f_mul(xp, f_mul(xp, xp)))), f_mul(pR, f_mul(R, f_mul(R, R))))

def main():
    # Dual right-clipped pocket witnesses R1-R4 (reflections of P1-P4)
    pairs = [
        ("R1", Fraction(3, 4)),
        ("R2", Fraction(4, 5)),
        ("R3", Fraction(5, 6)),
        ("R4", Fraction(7, 8)),
    ]
    for label, mu in pairs:
        mu_ref = f_sub(ONE, mu)
        drc = d_rc(mu)
        dmx = d_max(mu)
        check_eq(drc, d_lc(mu_ref), f"{label} d_rc reflection")
        check_eq(dmx, d_max(mu_ref), f"{label} d_max reflection")
        w = f_sub(dmx, drc)
        check_eq(w, f_mul(mu_ref, f_sub(f_mul(THREE, mu), TWO)), f"{label} width")
        check_gt(w, f_int(0), f"{label} width>0")

        d_mid = f_div(f_add(drc, dmx), TWO)
        check_eq(v_clip_R(mu, d_mid), v_clip_L(mu_ref, d_mid), f"{label} v_clip reflection")
        check_eq(v_2pt_R(mu, d_mid), v_2pt_L(mu_ref, d_mid), f"{label} v_2pt reflection")
        g = f_sub(v_clip_R(mu, d_mid), v_2pt_R(mu, d_mid))
        check_eq(g, gap_R(mu, d_mid), f"{label} gap_R factor")
        check_eq(g, gap_L(mu_ref, d_mid), f"{label} gap reflection")

        v_mid = f_div(f_add(v_clip_R(mu, d_mid), v_2pt_R(mu, d_mid)), TWO)
        xm = recover_xm(mu, d_mid, v_mid)
        check_gt(xm, x_minus_crit(mu), f"{label} xm>x_minus_crit")
        check_lt(xm, x_minus_max(mu, d_mid), f"{label} xm<x_minus_max")
        mu3_R = check_right_3pt_law(mu, d_mid, xm, v_mid, label)
        mu3_L = check_left_3pt_mu3(mu_ref, d_mid, xm)
        check_eq(mu3_R, -mu3_L, f"{label} mu3 anti-symmetry")
        print(f"PASS {label} mu={mu} d_rc={drc} d_max={dmx} width={w} d_mid={d_mid} gap={g} xm={xm} mu3_R={mu3_R}")

    # Middle-third exclusion zone: mu in [1/3, 2/3]
    for label, mu in [("M1", Fraction(1, 3)), ("M2", Fraction(2, 5)), ("M3", Fraction(1, 2)), ("M4", Fraction(3, 5)), ("M5", Fraction(2, 3))]:
        wl = f_sub(d_max(mu), d_lc(mu))
        wr = f_sub(d_max(mu), d_rc(mu))
        check_le(wl, f_int(0), f"{label} wl<=0")
        check_le(wr, f_int(0), f"{label} wr<=0")
        print(f"PASS {label}_excl mu={mu} wL={wl} wR={wr}")

    # Exact top-boundary law v = d/2: mu3_top = (d/2)*(1 - 2*mu)
    for label, mu, d in [
        ("T1_left", Fraction(1, 4), Fraction(1, 4)),
        ("T2_sym", Fraction(1, 2), Fraction(1, 4)),
        ("T3_right", Fraction(3, 5), Fraction(6, 25)),
    ]:
        L = mu
        R = f_sub(ONE, mu)
        D = f_div(d, TWO)
        w0 = f_div(D, L)
        wm = f_sub(ONE, f_div(D, f_mul(L, R)))
        w1 = f_div(D, R)
        check_eq(f_add(f_add(w0, wm), w1), ONE, f"{label} sum=1")
        check_eq(f_add(f_mul(w0, -L), f_mul(w1, R)), f_int(0), f"{label} E[Y]=0")
        check_eq(f_add(f_mul(w0, L), f_mul(w1, R)), d, f"{label} E|Y|=d")
        check_eq(f_add(f_mul(w0, f_mul(L, L)), f_mul(w1, f_mul(R, R))), D, f"{label} E[Y^2]=d/2")
        mu3_top = f_add(f_mul(w0, f_mul(-L, f_mul(L, L))), f_mul(w1, f_mul(R, f_mul(R, R))))
        expected = f_mul(D, f_sub(ONE, f_mul(TWO, mu)))
        check_eq(mu3_top, expected, f"{label} mu3_top")
        print(f"PASS {label} mu={mu} d={d} v={D} mu3_top={mu3_top}")

    print("ALL_CHECKS_PASSED")

if __name__ == "__main__":
    main()
