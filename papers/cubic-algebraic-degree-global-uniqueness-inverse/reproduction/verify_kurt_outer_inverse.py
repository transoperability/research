from fractions import Fraction
import sys


def forward_witness(wid, a, b, theta):
    x = a * (3 * a + b) / (b - a)
    s1 = b + x
    s2 = b * x
    p2 = theta * a / (a + b)
    p3 = (1 - theta) * a / (a + x)
    p1 = 1 - p2 - p3
    d = 2 * a * p1
    v = p1 * a * a + p2 * b * b + p3 * x * x
    g = -p1 * a * a * a + p2 * b * b * b + p3 * x * x * x
    return {
        "id": wid,
        "a": a,
        "b": b,
        "x": x,
        "theta": theta,
        "s1": s1,
        "s2": s2,
        "p1": p1,
        "p2": p2,
        "p3": p3,
        "d": d,
        "v": v,
        "g": g,
    }


def eval_P(t, d, v, g):
    return d * t**3 - 3 * v * t**2 + (3 * d * v - g) * t + (d * g - v**2)


def eval_Pp(t, d, v, g):
    return 3 * d * t**2 - 6 * v * t + (3 * d * v - g)


def eval_Ppp(t, d, v):
    return 6 * (d * t - v)


def f_of_d(d, a, s1):
    v = s1 * (d - a) + 2 * a * d - 3 * a * a
    g = s1 * (v - a * d) - 2 * a * a * d
    return -(3 * d * a * a - 6 * v * a + 3 * d * v - g)


def main():
    negative = "--negative" in sys.argv
    witnesses = [
        ("W1", Fraction(1), Fraction(3, 2), Fraction(1, 2)),
        ("W2", Fraction(1), Fraction(2), Fraction(1, 2)),
        ("W3", Fraction(1), Fraction(5, 2), Fraction(1, 2)),
        ("W4", Fraction(2), Fraction(3), Fraction(1, 2)),
        ("W5", Fraction(1), Fraction(2), Fraction(1, 4)),
        ("W6", Fraction(1), Fraction(2), Fraction(3, 4)),
    ]

    if negative:
        w = forward_witness(*witnesses[0])
        # Deliberately test the false claim P'(a) > 0 at W1
        pp = eval_Pp(w["a"], w["d"], w["v"], w["g"])
        print(f"NEGATIVE_TEST_W1 P'(a)={pp} > 0? {pp > 0}")
        if pp <= 0:
            print("NEGATIVE_CONTROL_FAILED_AS_EXPECTED")
            return 1
        return 0

    ok_cubic = 0
    ok_concav = 0
    ok_endpoint_f = 0
    ok_invert = 0
    rows = []

    for wid, a, b, th in witnesses:
        w = forward_witness(wid, a, b, th)
        d, v, g, s1, s2, x = w["d"], w["v"], w["g"], w["s1"], w["s2"], w["x"]

        # 1. Domain & ordering
        if not (0 < a < b < 3 * a < x):
            return 2
        if not (d / 2 < a < d):
            return 2
        if not (s1 > 6 * a and s2 == a * (s1 + 3 * a)):
            return 2

        # 2. Linear identities & exact cubic root P(a) = 0
        s1_rec = (v - 2 * a * d + 3 * a * a) / (d - a)
        g_rec = s1 * (v - a * d) - 2 * a * a * d
        if s1_rec != s1 or g_rec != g:
            return 2
        if eval_P(a, d, v, g) != 0:
            return 2
        if eval_P(d, d, v, g) != -(v - d * d) * (v + d * d):
            return 2
        ok_cubic += 1

        # 3. Strict concavity on [0, d]
        if not (eval_Ppp(Fraction(0), d, v) < 0 and eval_Ppp(d, d, v) < 0):
            return 2
        ok_concav += 1

        # 4. Exact endpoint concavity certificate for -P'(a) > 0
        d1 = 2 * a * b / (a + b)
        d0 = 2 * a * x / (a + x)
        f1 = f_of_d(d1, a, s1)
        f0 = f_of_d(d0, a, s1)
        fd = f_of_d(d, a, s1)
        pp = eval_Pp(a, d, v, g)
        if not (d1 < d < d0):
            return 2
        if f1 != a * b * (b - a) or f0 != a * x * (x - a):
            return 2
        if not (fd == -pp and fd > min(f1, f0) and f1 > 0 and f0 > 0):
            return 2
        # Check exact quadratic second difference of f(d) = -6*(s1 + 2a)
        h = (d0 - d1) / 2
        d2_diff = (f_of_d(d1 + 2 * h, a, s1) - 2 * f_of_d(d1 + h, a, s1) + f_of_d(d1, a, s1)) / (h * h)
        if d2_diff != -6 * (s1 + 2 * a):
            return 2
        ok_endpoint_f += 1

        # 5. Exact recovery of (b, x, p1, p2, p3, theta) given unique root a
        s2_rec = a * (s1_rec + 3 * a)
        disc = s1_rec * s1_rec - 4 * s2_rec
        if disc != (x - b) * (x - b):
            return 2
        p1_rec = d / (2 * a)
        p2_rec = (x * (1 - p1_rec) - d / 2) / (x - b)
        p3_rec = (d / 2 - b * (1 - p1_rec)) / (x - b)
        th_rec = p2_rec * (a + b) / a
        if (p1_rec, p2_rec, p3_rec, th_rec) != (w["p1"], w["p2"], w["p3"], th):
            return 2
        ok_invert += 1

        rows.append((wid, a, b, x, th, d, v, g, -pp, f1, f0, disc))

    # 6. Check two-point merger boundary at (a, b, x) = (1, 3, 3)
    a_m, b_m = Fraction(1), Fraction(3)
    d_m = Fraction(3, 2)
    v_m = Fraction(3)
    g_m = Fraction(6)
    s1_m = (v_m - 2 * a_m * d_m + 3 * a_m * a_m) / (d_m - a_m)
    if s1_m != 6 * a_m or eval_P(a_m, d_m, v_m, g_m) != 0:
        return 2
    if -eval_Pp(a_m, d_m, v_m, g_m) != a_m * b_m * (b_m - a_m):
        return 2

    # 7. Check leading coefficient homogeneity / 12-point grid across (b, theta)
    grid_ok = 0
    for b_num in [11, 15, 20, 25, 29]:
        b_g = Fraction(b_num, 10)
        for th_num in [1, 5, 9]:
            th_g = Fraction(th_num, 10)
            wg = forward_witness("G", Fraction(1), b_g, th_g)
            dg, vg, gg, s1g, xg = wg["d"], wg["v"], wg["g"], wg["s1"], wg["x"]
            d1g = 2 * b_g / (1 + b_g)
            d0g = 2 * xg / (1 + xg)
            if eval_P(Fraction(1), dg, vg, gg) != 0:
                return 2
            if eval_Ppp(dg, dg, vg) >= 0:
                return 2
            if f_of_d(dg, Fraction(1), s1g) <= min(b_g * (b_g - 1), xg * (xg - 1)):
                return 2
            if d1g >= dg or dg >= d0g:
                return 2
            grid_ok += 1

    print(f"CUBIC_AND_LINEAR_IDENTITIES={ok_cubic}/6")
    print(f"STRICT_CONCAVITY_ON_0_D={ok_concav}/6")
    print(f"ENDPOINT_DERIV_CERTIFICATES={ok_endpoint_f}/6")
    print(f"EXACT_RECOVERY_ROUNDTRIP={ok_invert}/6")
    print(f"MERGER_BOUNDARY_2PT=s1:{s1_m}_negPp:{-eval_Pp(a_m, d_m, v_m, g_m)}")
    print(f"GRID_CONCAVITY_CERTS={grid_ok}/15")
    for wid, a, b, x, th, d, v, g, negpp, f1, f0, disc in rows:
        print(f"ROW {wid}: a={a} b={b} x={x} th={th} d={d} v={v} g={g} negPp={negpp} f1={f1} f0={f0} disc={disc}")
    print("SUMMARY=4/4")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
