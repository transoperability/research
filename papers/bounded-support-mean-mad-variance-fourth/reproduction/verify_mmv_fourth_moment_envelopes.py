from fractions import Fraction


def fdiv(num, den):
    return Fraction(num, den)


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def verify_law(weights_pts, mu, d, v):
    total_w = Fraction(0, 1)
    mean_y = Fraction(0, 1)
    mad_y = Fraction(0, 1)
    var_y = Fraction(0, 1)
    m4_y = Fraction(0, 1)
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
        m4_y += w * (z ** 4)
    check(mad_y == d, "MAD mismatch")
    check(var_y == v, "variance mismatch")
    return m4_y


def verify_lower_cert(x0, L, R, d, v, expected_inf, grid_n):
    c = -2 * (x0 ** 3)
    e = 3 * (x0 ** 2)
    check(c * d + e * v == expected_inf, "lower dual value mismatch")
    for k in range(-grid_n, grid_n + 1):
        z = fdiv(k, grid_n)
        if -L <= z <= R:
            q_val = c * abs(z) + e * (z ** 2)
            check(q_val <= z ** 4, "lower certificate violated")


def verify_sym_upper_cert(R, d, v, expected_sup, grid_n):
    x = fdiv(R * d - v, R - d)
    check(Fraction(0, 1) <= x < R, "x out of range")
    a = R * (R + 2 * x) * (x ** 2)
    c = -2 * x * ((R + x) ** 2)
    e = 3 * (x ** 2) + (R ** 2) + 2 * R * x
    check(a + c * d + e * v == expected_sup, "upper dual value mismatch")
    for k in range(-grid_n, grid_n + 1):
        z = fdiv(k, grid_n)
        if -R <= z <= R:
            q_val = a + c * abs(z) + e * (z ** 2)
            check(q_val >= z ** 4, "upper certificate violated")
    return x


def run_all():
    grid_n = 240

    # Case 1: (1/2, 1/5, 1/16) -- 27/20x lower & 65/47x upper unimodal separation
    mu1, d1, v1 = fdiv(1, 2), fdiv(1, 5), fdiv(1, 16)
    L1, R1 = mu1, Fraction(1, 1) - mu1
    x0_1 = fdiv(v1, d1)
    law1_inf = [(fdiv(8, 25), mu1 - x0_1), (fdiv(9, 25), mu1), (fdiv(8, 25), mu1 + x0_1)]
    inf1 = verify_law(law1_inf, mu1, d1, v1)
    check(inf1 == fdiv(25, 4096), "Case 1 inf mismatch")
    verify_lower_cert(x0_1, L1, R1, d1, v1, inf1, grid_n)

    law1_sup = [
        (fdiv(1, 10), Fraction(0, 1)),
        (fdiv(2, 5), fdiv(3, 8)),
        (fdiv(2, 5), fdiv(5, 8)),
        (fdiv(1, 10), Fraction(1, 1)),
    ]
    sup1 = verify_law(law1_sup, mu1, d1, v1)
    check(sup1 == fdiv(13, 1024), "Case 1 sup mismatch")
    x_s1 = verify_sym_upper_cert(R1, d1, v1, sup1, grid_n)
    check(x_s1 == fdiv(1, 8), "Case 1 x_s mismatch")

    # Khintchine unimodal at (1/2, 1/5, 1/16): X has (0, 2/5, 3/16), mu_4(Y) = E[X^4]/5
    d1_x = 2 * d1
    v1_x = 3 * v1
    x0_1x = fdiv(v1_x, d1_x)
    law1_x_inf = [(fdiv(32, 75), mu1 - x0_1x), (fdiv(11, 75), mu1), (fdiv(32, 75), mu1 + x0_1x)]
    ex4_inf = verify_law(law1_x_inf, mu1, d1_x, v1_x)
    uni_inf1 = fdiv(ex4_inf, 5)
    check(uni_inf1 == fdiv(135, 16384), "Case 1 uni_inf mismatch")
    check(fdiv(uni_inf1, inf1) == fdiv(27, 20), "Case 1 27/20 ratio mismatch")
    verify_lower_cert(x0_1x, L1, R1, d1_x, v1_x, ex4_inf, grid_n)

    law1_x_sup = [
        (fdiv(11, 30), Fraction(0, 1)),
        (fdiv(2, 15), fdiv(3, 8)),
        (fdiv(2, 15), fdiv(5, 8)),
        (fdiv(11, 30), Fraction(1, 1)),
    ]
    ex4_sup = verify_law(law1_x_sup, mu1, d1_x, v1_x)
    uni_sup1 = fdiv(ex4_sup, 5)
    check(uni_sup1 == fdiv(47, 5120), "Case 1 uni_sup mismatch")
    check(fdiv(sup1, uni_sup1) == fdiv(65, 47), "Case 1 65/47 ratio mismatch")
    verify_sym_upper_cert(R1, d1_x, v1_x, ex4_sup, grid_n)

    # Case 2: (1/2, 1/4, 1/12) -- Unimodal collapse to Unif[0,1] (1/80)
    mu2, d2, v2 = fdiv(1, 2), fdiv(1, 4), fdiv(1, 12)
    L2, R2 = mu2, Fraction(1, 1) - mu2
    x0_2 = fdiv(v2, d2)
    law2_inf = [(fdiv(3, 8), mu2 - x0_2), (fdiv(1, 4), mu2), (fdiv(3, 8), mu2 + x0_2)]
    inf2 = verify_law(law2_inf, mu2, d2, v2)
    check(inf2 == fdiv(1, 108), "Case 2 inf mismatch")
    verify_lower_cert(x0_2, L2, R2, d2, v2, inf2, grid_n)

    law2_sup = [
        (fdiv(1, 8), Fraction(0, 1)),
        (fdiv(3, 8), fdiv(1, 3)),
        (fdiv(3, 8), fdiv(2, 3)),
        (fdiv(1, 8), Fraction(1, 1)),
    ]
    sup2 = verify_law(law2_sup, mu2, d2, v2)
    check(sup2 == fdiv(7, 432), "Case 2 sup mismatch")
    verify_sym_upper_cert(R2, d2, v2, sup2, grid_n)

    uni2 = fdiv(1, 80)
    check(fdiv(uni2, inf2) == fdiv(27, 20), "Case 2 uni/inf mismatch")
    check(fdiv(sup2, uni2) == fdiv(35, 27), "Case 2 sup/uni mismatch")

    # Case 3: (1/3, 1/5, 1/15) -- Asymmetric boundary floor v/d = 1/3 = L
    mu3, d3, v3 = fdiv(1, 3), fdiv(1, 5), fdiv(1, 15)
    L3, R3 = mu3, Fraction(1, 1) - mu3
    x0_3 = fdiv(v3, d3)
    check(x0_3 == L3, "Case 3 boundary mismatch")
    law3_inf = [(fdiv(3, 10), Fraction(0, 1)), (fdiv(2, 5), fdiv(1, 3)), (fdiv(3, 10), fdiv(2, 3))]
    inf3 = verify_law(law3_inf, mu3, d3, v3)
    check(inf3 == fdiv(1, 135), "Case 3 inf mismatch")
    verify_lower_cert(x0_3, L3, R3, d3, v3, inf3, grid_n)

    # Case 4: (1/4, 1/5, 1/20) -- Asymmetric boundary floor v/d = 1/4 = L
    mu4, d4, v4 = fdiv(1, 4), fdiv(1, 5), fdiv(1, 20)
    L4, R4 = mu4, Fraction(1, 1) - mu4
    x0_4 = fdiv(v4, d4)
    check(x0_4 == L4, "Case 4 boundary mismatch")
    law4_inf = [(fdiv(2, 5), Fraction(0, 1)), (fdiv(1, 5), fdiv(1, 4)), (fdiv(2, 5), fdiv(1, 2))]
    inf4 = verify_law(law4_inf, mu4, d4, v4)
    check(inf4 == fdiv(1, 320), "Case 4 inf mismatch")
    verify_lower_cert(x0_4, L4, R4, d4, v4, inf4, grid_n)

    print("ALL_CHECKS_PASSED")
    print("CASE1_INF_25_4096 CASE1_SUP_13_1024 CASE1_UNI_135_16384_TO_47_5120")
    print("CASE2_INF_1_108 CASE2_SUP_7_432 CASE2_UNI_1_80")
    print("CASE3_INF_1_135 CASE4_INF_1_320")


if __name__ == "__main__":
    run_all()
