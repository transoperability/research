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
    m3_y = Fraction(0, 1)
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
        m3_y += w * (z ** 3)
    check(mad_y == d, "MAD mismatch")
    check(var_y == v, "variance mismatch")
    return m3_y


def verify_quad_upper_cert(a, b, c, e, L, R, d, v, expected_bound, grid_n):
    check(a + c * d + e * v == expected_bound, "upper dual value mismatch")
    for k in range(-grid_n, grid_n + 1):
        z = fdiv(k, grid_n)
        if -L <= z <= R:
            q_val = a + b * z + c * abs(z) + e * (z ** 2)
            check(q_val >= z ** 3, "upper certificate violated")


def verify_quad_lower_cert(a, b, c, e, L, R, d, v, expected_bound, grid_n):
    check(a + c * d + e * v == expected_bound, "lower dual value mismatch")
    for k in range(-grid_n, grid_n + 1):
        z = fdiv(k, grid_n)
        if -L <= z <= R:
            q_val = a + b * z + c * abs(z) + e * (z ** 2)
            check(q_val <= z ** 3, "lower certificate violated")


def cert_two_point_upper(L, R, d, v):
    x_m = fdiv(2 * v, d) - R
    p_p = fdiv(d, 2 * R)
    p_m = fdiv(d, 2 * x_m)
    check(Fraction(0, 1) < x_m <= L, "x_m out of range")
    check(p_p + p_m == Fraction(1, 1), "not 2-point")
    e = R
    r = R + 2 * x_m
    a = r * (x_m ** 2)
    bmc = 2 * r * x_m - (x_m ** 2)
    bpc = -fdiv(a, R)
    b = fdiv(bpc + bmc, 2)
    c = fdiv(bpc - bmc, 2)
    return a, b, c, e


def cert_three_point_zero_upper(L, R, d, v):
    x_m = fdiv(2 * v, d) - R
    p_p = fdiv(d, 2 * R)
    p_m = fdiv(d, 2 * x_m)
    check(Fraction(0, 1) < x_m <= L, "x_m out of range")
    check(p_p + p_m < Fraction(1, 1), "not 3-point with zero")
    e = -2 * x_m
    bpc = (R ** 2) - e * R
    bmc = -(x_m ** 2)
    a = Fraction(0, 1)
    b = fdiv(bpc + bmc, 2)
    c = fdiv(bpc - bmc, 2)
    return a, b, c, e


def cert_three_point_pos_upper(L, R, x_m):
    x_p = x_m * fdiv(R + 2 * x_m, R)
    check(Fraction(0, 1) < x_m <= L, "x_m out of range")
    check(Fraction(0, 1) < x_p < R, "x_p out of range")
    a = R * (x_p ** 2)
    e = R + 2 * x_p
    bpc = -(2 * R * x_p + (x_p ** 2))
    bmc = 3 * (x_m ** 2) + 2 * e * x_m
    b = fdiv(bpc + bmc, 2)
    c = fdiv(bpc - bmc, 2)
    return a, b, c, e, x_p


def run_all():
    grid_n = 240

    # Case 1: (1/2, 1/5, 1/16) -- 8x unimodal separation
    mu1, d1, v1 = fdiv(1, 2), fdiv(1, 5), fdiv(1, 16)
    L1, R1 = mu1, Fraction(1, 1) - mu1
    law1_sup = [(fdiv(4, 5), fdiv(3, 8)), (fdiv(1, 5), Fraction(1, 1))]
    law1_inf = [(fdiv(1, 5), Fraction(0, 1)), (fdiv(4, 5), fdiv(5, 8))]
    sup1 = verify_law(law1_sup, mu1, d1, v1)
    inf1 = verify_law(law1_inf, mu1, d1, v1)
    check(sup1 == fdiv(3, 128) and inf1 == -fdiv(3, 128), "Case 1 bounds mismatch")

    a, b, c, e = cert_two_point_upper(L1, R1, d1, v1)
    verify_quad_upper_cert(a, b, c, e, L1, R1, d1, v1, sup1, grid_n)
    verify_quad_lower_cert(-a, b, -c, -e, L1, R1, d1, v1, inf1, grid_n)

    # Khintchine unimodal bound at (1/2, 1/5, 1/16): X has (0, 2/5, 3/16)
    d1_x = 2 * d1
    v1_x = 3 * v1
    law1_x = [
        (fdiv(16, 35), Fraction(1, 2) - fdiv(7, 16)),
        (fdiv(1, 7), Fraction(1, 2)),
        (fdiv(2, 5), Fraction(1, 2) + fdiv(1, 2)),
    ]
    ex3 = verify_law(law1_x, Fraction(1, 2), d1_x, v1_x)
    uni_sup1 = fdiv(ex3, 4)
    check(uni_sup1 == fdiv(3, 1024), "Case 1 unimodal sup mismatch")
    check(fdiv(sup1, uni_sup1) == Fraction(8, 1), "Case 1 8x separation mismatch")
    ax, bx, cx, ex = cert_three_point_zero_upper(L1, R1, d1_x, v1_x)
    verify_quad_upper_cert(ax, bx, cx, ex, L1, R1, d1_x, v1_x, ex3, grid_n)

    # Case 2: (1/2, 1/4, 1/12) -- Unimodal uniqueness (mu_3 = 0) vs +-1/36
    mu2, d2, v2 = fdiv(1, 2), fdiv(1, 4), fdiv(1, 12)
    L2, R2 = mu2, Fraction(1, 1) - mu2
    law2_sup = [(fdiv(3, 4), fdiv(1, 3)), (fdiv(1, 4), Fraction(1, 1))]
    law2_inf = [(fdiv(1, 4), Fraction(0, 1)), (fdiv(3, 4), fdiv(2, 3))]
    sup2 = verify_law(law2_sup, mu2, d2, v2)
    inf2 = verify_law(law2_inf, mu2, d2, v2)
    check(sup2 == fdiv(1, 36) and inf2 == -fdiv(1, 36), "Case 2 bounds mismatch")
    a, b, c, e = cert_two_point_upper(L2, R2, d2, v2)
    verify_quad_upper_cert(a, b, c, e, L2, R2, d2, v2, sup2, grid_n)
    verify_quad_lower_cert(-a, b, -c, -e, L2, R2, d2, v2, inf2, grid_n)
    check(3 * v2 == R2 * (2 * d2), "Case 2 Khintchine uniqueness condition mismatch")

    # Case 3: (1/3, 2/9, 7/108) -- Asymmetric 3-point upper & lower
    mu3, d3, v3 = fdiv(1, 3), fdiv(2, 9), fdiv(7, 108)
    L3, R3 = mu3, Fraction(1, 1) - mu3
    a, b, c, e, x_p3 = cert_three_point_pos_upper(L3, R3, fdiv(1, 6))
    law3_sup = [(fdiv(2, 3), fdiv(1, 6)), (fdiv(4, 15), mu3 + x_p3), (fdiv(1, 15), Fraction(1, 1))]
    sup3 = verify_law(law3_sup, mu3, d3, v3)
    check(sup3 == fdiv(1, 48), "Case 3 sup mismatch")
    verify_quad_upper_cert(a, b, c, e, L3, R3, d3, v3, sup3, grid_n)

    law3_inf = [(fdiv(1, 3), Fraction(0, 1)), (fdiv(2, 9), fdiv(1, 3)), (fdiv(4, 9), fdiv(7, 12))]
    inf3 = verify_law(law3_inf, mu3, d3, v3)
    check(inf3 == -fdiv(7, 1296), "Case 3 inf mismatch")
    al, bl, cl, el = cert_three_point_zero_upper(R3, L3, d3, v3)
    verify_quad_lower_cert(-al, bl, -cl, -el, L3, R3, d3, v3, inf3, grid_n)

    # Case 4: (1/3, 1/4, 3/32) -- Strictly positive floor inf = 1/128 > 0
    mu4, d4, v4 = fdiv(1, 3), fdiv(1, 4), fdiv(3, 32)
    L4, R4 = mu4, Fraction(1, 1) - mu4
    x_m4 = fdiv(1, 6)
    a4, b4, c4, e4, x_p4 = cert_three_point_pos_upper(L4, R4, x_m4)
    check(x_p4 == fdiv(1, 4), "Case 4 x_p mismatch")
    law4_sup = [(fdiv(3, 4), mu4 - x_m4), (fdiv(1, 10), mu4 + x_p4), (fdiv(3, 20), Fraction(1, 1))]
    sup4 = verify_law(law4_sup, mu4, d4, v4)
    check(sup4 == fdiv(49, 1152), "Case 4 sup mismatch")
    verify_quad_upper_cert(a4, b4, c4, e4, L4, R4, d4, v4, sup4, grid_n)

    law4_inf = [(fdiv(3, 8), Fraction(0, 1)), (fdiv(13, 40), fdiv(1, 3)), (fdiv(3, 10), fdiv(3, 4))]
    inf4 = verify_law(law4_inf, mu4, d4, v4)
    check(inf4 == fdiv(1, 128), "Case 4 inf mismatch")
    al4, bl4, cl4, el4 = cert_three_point_zero_upper(R4, L4, d4, v4)
    verify_quad_lower_cert(-al4, bl4, -cl4, -el4, L4, R4, d4, v4, inf4, grid_n)

    print("ALL_CHECKS_PASSED")
    print("CASE1_SUP_3_128 CASE1_UNI_3_1024 CASE1_SEP_8X")
    print("CASE2_SUP_1_36 CASE2_UNI_0")
    print("CASE3_INF_NEG_7_1296 CASE3_SUP_1_48")
    print("CASE4_INF_1_128 CASE4_SUP_49_1152")


if __name__ == "__main__":
    run_all()
