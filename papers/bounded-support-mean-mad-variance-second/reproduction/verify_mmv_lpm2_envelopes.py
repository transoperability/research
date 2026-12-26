from fractions import Fraction


def fdiv(num, den):
    return Fraction(num, den)


FAILS = 0


def check(cond, msg):
    global FAILS
    if not cond:
        FAILS += 1
        print("FAIL:", msg)


def verify_law_lpm2(weights_pts, mu, d, v, delta):
    total_w = Fraction(0, 1)
    mean_y = Fraction(0, 1)
    mad_y = Fraction(0, 1)
    var_y = Fraction(0, 1)
    lpm2_y = Fraction(0, 1)
    for w, y in weights_pts:
        check(w >= 0, "negative weight")
        check(Fraction(0, 1) <= y <= Fraction(1, 1), "point outside [0,1]")
        total_w += w
        mean_y += w * y
    check(total_w == Fraction(1, 1), "weights do not sum to 1")
    check(mean_y == mu, "mean mismatch")
    for w, y in weights_pts:
        z = y - mu
        mad_y += w * abs(z)
        var_y += w * (z ** 2)
        gap = -z - delta
        if gap > 0:
            lpm2_y += w * (gap ** 2)
    check(mad_y == d, "MAD mismatch")
    check(var_y == v, "variance mismatch")
    return lpm2_y


def verify_quad_upper_lpm2(a, b, c, e, L, R, d, v, delta, expected_bound, grid_n):
    check(a + c * d + e * v == expected_bound, "upper dual value mismatch")
    for k in range(-grid_n, grid_n + 1):
        z = fdiv(k, grid_n)
        if -L <= z <= R:
            q_val = a + b * z + c * abs(z) + e * (z ** 2)
            gap = -z - delta
            f_val = gap ** 2 if gap > 0 else Fraction(0, 1)
            check(q_val >= f_val, "upper certificate violated")


def verify_khintchine_lpm2(weights_pts, mu, d_x, v_x, delta):
    total_w = Fraction(0, 1)
    mean_x = Fraction(0, 1)
    mad_x = Fraction(0, 1)
    var_x = Fraction(0, 1)
    lpm2_uni = Fraction(0, 1)
    for w, x in weights_pts:
        check(w >= 0, "negative weight")
        check(-mu <= x <= Fraction(1, 1) - mu, "X outside [-L, R]")
        total_w += w
        mean_x += w * x
        mad_x += w * abs(x)
        var_x += w * (x ** 2)
        if x < -delta:
            xm = -x
            lpm2_uni += w * fdiv((xm - delta) ** 3, 3 * xm)
    check(total_w == Fraction(1, 1), "weights do not sum to 1")
    check(mean_x == Fraction(0, 1), "X mean mismatch")
    check(mad_x == d_x, "X MAD mismatch")
    check(var_x == v_x, "X variance mismatch")
    return lpm2_uni


def run_all():
    grid_n = 240

    # Case 1: (1/2, 1/5, 1/16), delta = 2/5 -> 15/2x unimodal separation
    mu1, d1, v1, del1 = fdiv(1, 2), fdiv(1, 5), fdiv(1, 16), fdiv(2, 5)
    L1, R1 = mu1, Fraction(1, 1) - mu1
    law1_sup = [(fdiv(1, 5), Fraction(0, 1)), (fdiv(4, 5), fdiv(5, 8))]
    sup1 = verify_law_lpm2(law1_sup, mu1, d1, v1, del1)
    check(sup1 == fdiv(1, 500), "Case 1 sup mismatch")

    law1_x = [
        (fdiv(2, 5), -fdiv(1, 2)),
        (fdiv(1, 7), Fraction(0, 1)),
        (fdiv(16, 35), fdiv(7, 16)),
    ]
    uni1 = verify_khintchine_lpm2(law1_x, mu1, 2 * d1, 3 * v1, del1)
    check(uni1 == fdiv(1, 3750), "Case 1 unimodal mismatch")
    check(fdiv(sup1, uni1) == fdiv(15, 2), "Case 1 15/2x separation mismatch")

    # Case 2: (1/2, 1/4, 1/12), delta = 1/6 -> 9/4x unimodal separation vs Unif[0,1]
    mu2, d2, v2, del2 = fdiv(1, 2), fdiv(1, 4), fdiv(1, 12), fdiv(1, 6)
    law2_sup = [(fdiv(1, 4), Fraction(0, 1)), (fdiv(3, 4), fdiv(2, 3))]
    law2_inf = [(fdiv(3, 4), fdiv(1, 3)), (fdiv(1, 4), Fraction(1, 1))]
    sup2 = verify_law_lpm2(law2_sup, mu2, d2, v2, del2)
    inf2 = verify_law_lpm2(law2_inf, mu2, d2, v2, del2)
    check(sup2 == fdiv(1, 36) and inf2 == Fraction(0, 1), "Case 2 bounds mismatch")

    law2_x = [(fdiv(1, 2), -fdiv(1, 2)), (fdiv(1, 2), fdiv(1, 2))]
    uni2 = verify_khintchine_lpm2(law2_x, mu2, 2 * d2, 3 * v2, del2)
    check(uni2 == fdiv(1, 81), "Case 2 Unif[0,1] mismatch")
    check(fdiv(sup2, uni2) == fdiv(9, 4), "Case 2 9/4x separation mismatch")

    # Case 3: (2/3, 1/5, 1/16), delta = 1/10 -> exact quadratic cert 4/125
    mu3, d3, v3, del3 = fdiv(2, 3), fdiv(1, 5), fdiv(1, 16), fdiv(1, 10)
    L3, R3 = mu3, Fraction(1, 1) - mu3
    law3_sup = [(fdiv(1, 5), fdiv(1, 6)), (fdiv(4, 5), fdiv(19, 24))]
    sup3 = verify_law_lpm2(law3_sup, mu3, d3, v3, del3)
    check(sup3 == fdiv(4, 125), "Case 3 sup mismatch")
    verify_quad_upper_lpm2(
        fdiv(2, 125), -fdiv(2, 125), -fdiv(6, 25), fdiv(128, 125),
        L3, R3, d3, v3, del3, sup3, grid_n
    )

    # Case 4: (1/2, 1/5, 1/16), delta = 1/10 -> exact quadratic cert 4/125
    del4 = fdiv(1, 10)
    sup4 = verify_law_lpm2(law1_sup, mu1, d1, v1, del4)
    check(sup4 == fdiv(4, 125), "Case 4 sup mismatch")
    verify_quad_upper_lpm2(
        fdiv(2, 125), -fdiv(2, 125), -fdiv(6, 25), fdiv(128, 125),
        L1, R1, d1, v1, del4, sup4, grid_n
    )

    if FAILS == 0:
        print("ALL_CHECKS_PASSED")
    print("CASE1_SUP_1_500 CASE1_UNI_1_3750 CASE1_SEP_15_2X")
    print("CASE2_SUP_1_36 CASE2_UNI_1_81 CASE2_SEP_9_4X")
    print("CASE3_SUP_4_125 CASE4_SUP_4_125")


import sys
if __name__ == "__main__":
    run_all()
    sys.exit(0 if FAILS == 0 else 1)
