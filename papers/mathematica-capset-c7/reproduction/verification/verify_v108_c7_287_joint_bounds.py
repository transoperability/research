import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write(msg + "\n")
    sys.exit(1)


def div_exact(a, b):
    q, r = divmod(a, b)
    if r != 0:
        fail("Non-exact division: %d / %d" % (a, b))
    return q


def floor_div(a, b):
    q, _ = divmod(a, b)
    return q


def ceil_div(a, b):
    q, r = divmod(a, b)
    return q + (1 if r != 0 else 0)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def lower_hull(pts):
    pts_sorted = sorted(set(pts))
    hull = []
    for p in pts_sorted:
        while len(hull) >= 2 and cross(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)
    return hull


def build_t287():
    triples = []
    pts_map = {}
    for a in range(113):
        for b in range(a + 1):
            c = 287 - a - b
            if 0 <= c <= b:
                if (a, b) == (112, 112) and c > 34:
                    continue
                if a + b >= 222 and c > 55:
                    continue
                triples.append((a, b, c))
                x = a * a + b * b + c * c
                y = div_exact(
                    a * (a - 1) * (a - 2)
                    + b * (b - 1) * (b - 2)
                    + c * (c - 1) * (c - 2),
                    3,
                )
                pts_map[(a, b, c)] = (x, y)
    if len(triples) != 221:
        fail("Expected 221 triples in T_287, got %d" % len(triples))
    return triples, pts_map


def check_b_feasible(n1_val, n4_val, defs, xs2, slacks):
    rem_def = 965961 - n1_val * defs[0] - n4_val * defs[3]
    rem_x2 = 90519 - n1_val * xs2[0] - n4_val * xs2[3]
    rem_sl = 230967 - n4_val * slacks[3]
    if rem_x2 < 0 or rem_sl < 0:
        return False
    if rem_def <= 0:
        return True
    max_n2 = min(floor_div(rem_x2, xs2[1]), floor_div(rem_sl, slacks[1]))
    for n2 in range(max_n2 + 1):
        d2 = rem_def - n2 * defs[1]
        x2 = rem_x2 - n2 * xs2[1]
        s2 = rem_sl - n2 * slacks[1]
        if d2 <= 0:
            return True
        max_n3 = min(floor_div(x2, xs2[2]), floor_div(s2, slacks[2]))
        for n3 in range(max_n3 + 1):
            d3 = d2 - n3 * defs[2]
            x3 = x2 - n3 * xs2[2]
            s3 = s2 - n3 * slacks[2]
            if d3 <= 0:
                return True
            max_n5 = min(floor_div(x3, xs2[4]), floor_div(s3, slacks[4]))
            if max_n5 * defs[4] >= d3:
                return True
            for n5 in range(max_n5 + 1):
                d5 = d3 - n5 * defs[4]
                x5 = x3 - n5 * xs2[4]
                s5 = s3 - n5 * slacks[4]
                max_n6 = min(floor_div(x5, xs2[5]), floor_div(s5, slacks[5]))
                if max_n6 * defs[5] >= d5:
                    return True
    return False


def main():
    triples, pts_map = build_t287()
    rem = [t for t in triples if t != (112, 109, 66)]
    if len(rem) != 220:
        fail("Expected 220 remaining triples")

    h0 = 1093
    h1 = 364
    h2 = 121
    s = 287
    x_cr = Fraction(s * h0 + s * (s - 1) * h1, h0)
    y_cr = Fraction(s * (s - 1) * (s - 2) * h2, 3 * h0)
    p1 = pts_map[(96, 96, 95)]
    if p1 != (27457, 848350):
        fail("Unexpected P(96,96,95)")

    # Part 1: L_287 slack inequality and no-(111,110,66) supporting edge
    p_111 = pts_map[(111, 110, 66)]
    slope_287 = Fraction(p_111[1] - p1[1], p_111[0] - p1[0])

    def l287(x_val):
        return p1[1] + slope_287 * (x_val - p1[0])

    B = [
        (111, 110, 66),
        (110, 110, 67),
        (111, 109, 67),
        (112, 108, 67),
        (110, 109, 68),
        (111, 108, 68),
    ]
    defs = [13320, 8414, 7644, 5334, 3731, 2232]
    xs2 = [660, 616, 617, 620, 574, 576]

    slacks = []
    for t in B:
        px, py = pts_map[t]
        s11 = (py - l287(px)) * 11
        if s11.denominator != 1:
            fail("Non-integer 11*slack on B")
        slacks.append(div_exact(s11.numerator, 2))
    expected_slacks = [0, 1078, 1290, 1926, 2107, 2520]
    if slacks != expected_slacks:
        fail("Unexpected L_287 slack coefficients: %s" % str(slacks))

    tot_sl_11 = h0 * (y_cr - l287(x_cr)) * 11
    if tot_sl_11 != Fraction(461934, 1):
        fail("Unexpected total 11*slack_287")
    if div_exact(tot_sl_11.numerator, 2) != 230967:
        fail("Unexpected halved slack RHS")

    # Verify algebraic elimination of n2, n3, n5, n6 between L_109 and x-excess
    elim_c1 = div_exact(xs2[1] * defs[0] - defs[1] * xs2[0], 2 * 287)
    elim_c4 = div_exact(defs[1] * xs2[3] - xs2[1] * defs[3], 2 * 287)
    elim_rhs = div_exact(defs[1] * 90519 - xs2[1] * 965961, 2 * 287)
    if (elim_c1, elim_c4, elim_rhs) != (4620, 3364, 290235):
        fail("Unexpected trade-off coefficients")
    for idx in (1, 2, 4, 5):
        if xs2[1] * defs[idx] - defs[1] * xs2[idx] > 0:
            fail("Non-positive elimination check failed at idx=%d" % idx)

    # Supporting edge when (111,110,66) is absent (219 profiles)
    rem_no1 = [t for t in rem if t != (111, 110, 66)]
    if len(rem_no1) != 219:
        fail("Expected 219 profiles without (111,110,66)")
    hull_no1 = lower_hull([pts_map[t] for t in rem_no1])
    edge_no1 = None
    for i in range(len(hull_no1) - 1):
        if hull_no1[i][0] <= x_cr <= hull_no1[i + 1][0]:
            edge_no1 = (hull_no1[i], hull_no1[i + 1])
            break
    p_110 = pts_map[(110, 110, 67)]
    if p_110 != (28689, 959090) or edge_no1 != (p1, p_110):
        fail("Unexpected no-(111,110,66) supporting edge")
    slope_no1 = Fraction(p_110[1] - p1[1], p_110[0] - p1[0])
    if slope_no1 != Fraction(3955, 44):
        fail("Unexpected slope_no1 %s" % str(slope_no1))

    def lno1(x_val):
        return p1[1] + slope_no1 * (x_val - p1[0])

    for t in rem_no1:
        px, py = pts_map[t]
        if py - lno1(px) < 0:
            fail("Profile %s below L_{no-111}" % str(t))

    tot_sl_no1 = h0 * (y_cr - lno1(x_cr))
    if tot_sl_no1 != Fraction(26385, 2):
        fail("Unexpected tot_sl_no1 %s" % str(tot_sl_no1))

    sl_112_108 = pts_map[(112, 108, 67)][1] - lno1(pts_map[(112, 108, 67)][0])
    sl_112_107 = pts_map[(112, 107, 68)][1] - lno1(pts_map[(112, 107, 68)][0])
    if sl_112_108 != Fraction(1682, 11) or sl_112_107 != Fraction(4662, 11):
        fail("Unexpected a=112 slacks on L_{no-111}")

    max_n4_hull_no1 = floor_div(
        tot_sl_no1.numerator * sl_112_108.denominator,
        tot_sl_no1.denominator * sl_112_108.numerator,
    )
    max_112_107_no1 = floor_div(
        tot_sl_no1.numerator * sl_112_107.denominator,
        tot_sl_no1.denominator * sl_112_107.numerator,
    )
    if (max_n4_hull_no1, max_112_107_no1) != (86, 31):
        fail("Unexpected no-(111,110,66) hull bounds")

    # Exact integer feasibility at n1=0 and n4=119
    max_n4_int_no1 = -1
    for n4_val in range(86, -1, -1):
        if check_b_feasible(0, n4_val, defs, xs2, slacks):
            max_n4_int_no1 = n4_val
            break
    if max_n4_int_no1 != 85:
        fail("Expected exact integer max n4 = 85 at n1 = 0, got %d" % max_n4_int_no1)

    feas_n1_at_119 = [n1 for n1 in range(138) if check_b_feasible(n1, 119, defs, xs2, slacks)]
    if feas_n1_at_119 != [25]:
        fail("Expected unique n1=25 at n4=119, got %s" % str(feas_n1_at_119))

    # Negative control for n1=0, n4=86
    if check_b_feasible(0, 86, defs, xs2, slacks):
        fail("Negative control n1=0, n4=86 unexpectedly feasible")

    # Part 2: Restricting T_287 to a <= 108 (133 profiles)
    sub_108 = [t for t in rem if t[0] <= 108]
    if len(sub_108) != 133:
        fail("Expected 133 profiles with a <= 108")
    hull_108 = lower_hull([pts_map[t] for t in sub_108])
    edge_108 = None
    for i in range(len(hull_108) - 1):
        if hull_108[i][0] <= x_cr <= hull_108[i + 1][0]:
            edge_108 = (hull_108[i], hull_108[i + 1])
            break
    p_108 = pts_map[(108, 108, 71)]
    if p_108 != (28369, 930934) or edge_108 != (p1, p_108):
        fail("Unexpected L_108 supporting edge")
    slope_108 = Fraction(p_108[1] - p1[1], p_108[0] - p1[0])
    if slope_108 != Fraction(3441, 38):
        fail("Unexpected slope_108 %s" % str(slope_108))

    def l108(x_val):
        return p1[1] + slope_108 * (x_val - p1[0])

    for t in sub_108:
        px, py = pts_map[t]
        if py - l108(px) < 0:
            fail("Sub-108 profile %s below L_108" % str(t))

    ord_diff_108 = y_cr - l108(x_cr)
    if ord_diff_108 != Fraction(-2041119, 20767):
        fail("Unexpected ord_diff_108 %s" % str(ord_diff_108))
    tot_def_38 = h0 * (l108(x_cr) - y_cr) * 38
    if tot_def_38 != Fraction(4082238, 1):
        fail("Unexpected tot_def_38")

    below_108 = [t for t in rem if pts_map[t][1] < l108(pts_map[t][0])]
    if len(below_108) != 13:
        fail("Expected 13 profiles below L_108")
    for t in below_108:
        if t[0] < 109 or t[1] < 106:
            fail("Unexpected below_108 profile %s" % str(t))

    def_111_110_66_38 = (l108(p_111[0]) - p_111[1]) * 38
    def_110_110_67_38 = (l108(p_110[0]) - p_110[1]) * 38
    if def_111_110_66_38 != Fraction(41400, 1) or def_110_110_67_38 != Fraction(31192, 1):
        fail("Unexpected L_108 deficits")

    min_a_ge_109 = ceil_div(4082238, 41400)
    min_a_ge_109_no1 = ceil_div(4082238, 31192)
    if (min_a_ge_109, min_a_ge_109_no1) != (99, 131):
        fail("Unexpected forced a >= 109 bounds")

    # Negative control for L_108
    if not (98 * 41400 < 4082238 and 130 * 31192 < 4082238):
        fail("L_108 negative controls failed")

    print(
        "V108_C7_287_JOINT_BOUNDS_VERIFIED n1_0_hull_max_112_108_67=%d "
        "n1_0_hull_max_112_107_68=%d n1_0_int_max_112_108_67=%d "
        "n4_119_forced_n1=%d sub108=%d slope_108=%d/%d ord_diff_108=%d/%d "
        "below_108=%d min_a_ge_109=%d min_a_ge_109_no1=%d neg_ctrls=3"
        % (
            max_n4_hull_no1,
            max_112_107_no1,
            max_n4_int_no1,
            feas_n1_at_119[0],
            len(sub_108),
            slope_108.numerator,
            slope_108.denominator,
            ord_diff_108.numerator,
            ord_diff_108.denominator,
            len(below_108),
            min_a_ge_109,
            min_a_ge_109_no1,
        )
    )


if __name__ == "__main__":
    main()
