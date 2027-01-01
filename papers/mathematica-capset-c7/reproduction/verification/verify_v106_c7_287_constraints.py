import sys
from fractions import Fraction
from itertools import product


def fail(msg):
    sys.stderr.write(msg + "\n")
    sys.exit(1)


def div_exact(a, b):
    q, r = divmod(a, b)
    if r != 0:
        fail("Non-exact division: %d / %d" % (a, b))
    return q


def build_hill_cap():
    supports = (
        (0, 1, 4), (0, 1, 5), (0, 2, 3), (0, 2, 5), (0, 3, 4),
        (1, 2, 3), (1, 2, 4), (1, 3, 5), (2, 4, 5), (3, 4, 5),
    )
    cap = []
    for sup in supports:
        for signs in product((1, 2), repeat=3):
            vec = [0, 0, 0, 0, 0, 0]
            for idx, val in zip(sup, signs):
                vec[idx] = val
            cap.append(tuple(vec))
    for signs in product((1, 2), repeat=6):
        prod = 1
        for val in signs:
            prod = (prod * val) % 3
        if prod == 2:
            cap.append(signs)
    if len(cap) != 112 or len(set(cap)) != 112:
        fail("Hill cap size mismatch")
    return cap


def find_d45(cap):
    d45 = []
    for vec in product((0, 1, 2), repeat=6):
        if not any(vec):
            continue
        for entry in vec:
            if entry != 0:
                if entry == 1:
                    counts = [0, 0, 0]
                    for pt in cap:
                        dot = sum(a * b for a, b in zip(vec, pt)) % 3
                        counts[dot] += 1
                    if sorted(counts) == [22, 45, 45]:
                        d45.append(vec)
                break
    if len(d45) != 56:
        fail("Expected 56 directions in D_45")
    return d45


def verify_112_109_66_exclusion():
    rhs_div_27 = div_exact(108 * 109 * 66, 27)
    if rhs_div_27 != 28776:
        fail("Unexpected 112-109-66 Fourier threshold")

    # Exhaustive integer enumeration over feasible (u, v) for (112, 109, 66)
    u_triples = []
    for u0 in range(46):
        for u1 in range(46):
            u2 = 66 - u0 - u1
            if 0 <= u2 <= 45:
                u_triples.append((u0, u1, u2))

    v_triples = []
    for v0 in range(46):
        for v1 in range(46):
            v2 = 109 - v0 - v1
            if 0 <= v2 <= 45:
                v_triples.append((v0, v1, v2))

    feasible = 0
    max_p0 = -1
    max_td = -10**9
    maximizers = []

    for u0, u1, u2 in u_triples:
        for v0, v1, v2 in v_triples:
            if (
                u0 + v1 <= 67 and u0 + v2 <= 67 and
                u1 + v0 <= 67 and u1 + v1 <= 67 and
                u2 + v0 <= 67 and u2 + v2 <= 67
            ):
                feasible += 1
                p0 = u0 * v0 + u1 * v2 + u2 * v1
                td = 3 * p0 - 7194
                if p0 > max_p0:
                    max_p0 = p0
                    max_td = td
                    maximizers = [((u0, u1, u2), (v0, v1, v2))]
                elif p0 == max_p0:
                    maximizers.append(((u0, u1, u2), (v0, v1, v2)))

    if feasible != 41748:
        fail("Expected 41748 feasible arrays, got %d" % feasible)
    if max_p0 != 2567 or max_td != 507:
        fail("Expected max_p0=2567, max_td=507, got %d, %d" % (max_p0, max_td))
    if len(maximizers) != 42:
        fail("Expected 42 maximizers, got %d" % len(maximizers))

    # Algebraic bound verification: 4*(2567 - f(x)) - (135 - 3x)^2 for 37 <= x <= 44
    # 66x - (x-y)(y-1) - (y-z)(x+y-68) = f(x) + (135 - 3x)t - t^2
    # where 4*f(x) = 3x^2 - 166x + 11663
    min_disc = 10**9
    for x in range(37, 45):
        four_f = 3 * x * x - 166 * x + 11663
        expr = (4 * 2567 - four_f) - (135 - 3 * x) * (135 - 3 * x)
        # Note: 4*(2567 - f(x)) - (135 - 3x)^2 = -12x^2 + 976x - 19620
        val = -12 * x * x + 976 * x - 19620
        if expr != val:
            fail("Algebraic identity mismatch at x=%d" % x)
        if val < min_disc:
            min_disc = val
    if min_disc != 64:
        fail("Expected minimum discriminant 64, got %d" % min_disc)

    upper = 56 * max_td
    deficit = rhs_div_27 - upper
    if upper != 28392 or deficit != 384:
        fail("Expected upper=28392, deficit=384")

    return feasible, max_p0, max_td, len(maximizers), upper, deficit


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def lower_hull(pts):
    pts_sorted = sorted(pts)
    hull = []
    for p in pts_sorted:
        while len(hull) >= 2 and cross(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)
    return hull


def verify_s287_diagram_and_bounds():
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
                y = (
                    a * (a - 1) * (a - 2) +
                    b * (b - 1) * (b - 2) +
                    c * (c - 1) * (c - 2)
                )
                y = div_exact(y, 3)
                pts_map[(a, b, c)] = (x, y)

    if len(triples) != 221:
        fail("Expected 221 triples at s=287, got %d" % len(triples))
    if (112, 109, 66) not in pts_map:
        fail("(112, 109, 66) missing from T_287")

    # H0=1093, H1=364, H2=121 for AG(7,3)
    h0 = 1093
    h1 = 364
    h2 = 121
    s = 287
    x_cr = Fraction(s * h0 + s * (s - 1) * h1, h0)
    y_cr = Fraction(s * (s - 1) * (s - 2) * h2, 3 * h0)
    if x_cr != Fraction(30191539, 1093) or y_cr != Fraction(943532590, 1093):
        fail("Unexpected P_Cr(7, 287)")

    # Remove excluded (112, 109, 66)
    rem_triples = [t for t in triples if t != (112, 109, 66)]
    rem_pts = sorted(set(pts_map[t] for t in rem_triples))
    hull = lower_hull(rem_pts)

    # Locate edge straddling x_cr
    edge = None
    for i in range(len(hull) - 1):
        if hull[i][0] <= x_cr <= hull[i + 1][0]:
            edge = (hull[i], hull[i + 1])
            break
    if edge is None:
        fail("No lower hull edge covers x_cr")

    p1 = pts_map[(96, 96, 95)]
    p2 = pts_map[(111, 110, 66)]
    if p1 != (27457, 848350) or p2 != (28777, 966790):
        fail("Endpoint coordinate mismatch")
    if edge != (p1, p2):
        fail("Unexpected supporting edge at s=287")

    slope = Fraction(p2[1] - p1[1], p2[0] - p1[0])
    if slope != Fraction(987, 11):
        fail("Expected slope 987/11, got %s" % str(slope))

    def l287(x_val):
        return p1[1] + slope * (x_val - p1[0])

    # Verify non-negativity of vertical slack on all remaining triples
    for t in rem_triples:
        px, py = pts_map[t]
        if py - l287(px) < 0:
            fail("Negative vertical slack on %s" % str(t))

    total_y_slack = h0 * (y_cr - l287(x_cr))
    total_x_excess = h0 * (x_cr - p1[0])
    if total_y_slack != Fraction(41994, 1):
        fail("Expected total_y_slack=41994, got %s" % str(total_y_slack))
    if total_x_excess != Fraction(181038, 1):
        fail("Expected total_x_excess=181038, got %s" % str(total_x_excess))

    # Specific upper bounds
    # 1) (112, 108, 67): y_slack = 3852/11 -> floor(41994 * 11 / 3852) = 119
    s_112_108_67 = pts_map[(112, 108, 67)][1] - l287(pts_map[(112, 108, 67)][0])
    if s_112_108_67 != Fraction(3852, 11):
        fail("Unexpected slack for (112, 108, 67)")
    max_112_108_67, _ = divmod(total_y_slack.numerator * s_112_108_67.denominator, total_y_slack.denominator * s_112_108_67.numerator)
    if max_112_108_67 != 119:
        fail("Expected max (112,108,67) = 119, got %d" % max_112_108_67)

    # 2) (112, 107, 68): y_slack = 6692/11 -> floor = 69
    s_112_107_68 = pts_map[(112, 107, 68)][1] - l287(pts_map[(112, 107, 68)][0])
    if s_112_107_68 != Fraction(6692, 11):
        fail("Unexpected slack for (112, 107, 68)")
    max_112_107_68, _ = divmod(total_y_slack.numerator * s_112_107_68.denominator, total_y_slack.denominator * s_112_107_68.numerator)
    if max_112_107_68 != 69:
        fail("Expected max (112,107,68) = 69, got %d" % max_112_107_68)

    # 3) (111, 110, 66): x_excess = 28777 - 27457 = 1320 -> floor(181038 / 1320) = 137
    x_ex_111_110_66 = p2[0] - p1[0]
    if x_ex_111_110_66 != 1320:
        fail("Expected x_excess 1320 for (111, 110, 66)")
    max_111_110_66, _ = divmod(int(total_x_excess), x_ex_111_110_66)
    if max_111_110_66 != 137:
        fail("Expected max (111,110,66) = 137, got %d" % max_111_110_66)

    # 4) All profiles with a >= 112 in rem_triples have y_slack >= 3852/11 -> total a=112 count <= 119
    # In fact, (112, 108, 67) is the minimum y-slack among all (112, b, c) in rem_triples!
    min_112_slack = min(
        pts_map[t][1] - l287(pts_map[t][0])
        for t in rem_triples if t[0] == 112
    )
    if min_112_slack != s_112_108_67:
        fail("Expected (112,108,67) to minimize y-slack among a=112 profiles")

    return len(triples), max_112_108_67, max_112_107_68, max_111_110_66


def verify_negative_controls(cap, d45):
    # Negative control 1: (111, 110, 66) is NOT excluded by two-point deletion alone
    # lb = 108 * 66 * 111 / 27 - 27 * 132 = 29304 - 3564 = 25740
    lb_111_110_66 = div_exact(108 * 66 * 111 - 729 * 132, 27)
    if lb_111_110_66 != 25740:
        fail("Expected lb_111_110_66 = 25740")

    u_66 = [t for t in product(range(46), repeat=3) if sum(t) == 66]
    v_111 = [t for t in product(range(46), repeat=3) if sum(t) == 111]

    slice_classes = (
        (45, 45, 20),
        (45, 44, 21),
        (44, 44, 22),
        (45, 43, 22),
    )
    max_td_66_111 = {}
    for m1, m2, m0 in slice_classes:
        m_map = {1: m1, 2: m2, 0: m0}
        best = -10**9
        for u0, u1, u2 in u_66:
            for v0, v1, v2 in v_111:
                if (
                    u0 + v1 <= 112 - m_map[2] and
                    u0 + v2 <= 112 - m_map[1] and
                    u1 + v0 <= 112 - m_map[2] and
                    u1 + v1 <= 112 - m_map[1] and
                    u2 + v0 <= 112 - m_map[1] and
                    u2 + v2 <= 112 - m_map[2]
                ):
                    p0 = u0 * v0 + u1 * v2 + u2 * v1
                    td = 3 * p0 - 7326
                    if td > best:
                        best = td
        max_td_66_111[(m1, m2, m0)] = best

    ub_antipodal = 11 * max_td_66_111[(45, 45, 20)] + 45 * max_td_66_111[(44, 44, 22)]
    ub_non_antipodal = (
        2 * max_td_66_111[(45, 45, 20)] +
        18 * max_td_66_111[(45, 44, 21)] +
        18 * max_td_66_111[(44, 44, 22)] +
        18 * max_td_66_111[(45, 43, 22)]
    )
    if ub_antipodal != 26082 or ub_non_antipodal != 26946:
        fail("Unexpected negative-control upper bounds for (111,110,66)")
    if not (lb_111_110_66 < ub_antipodal and lb_111_110_66 < ub_non_antipodal):
        fail("Negative control 1 failed: (111,110,66) should not be excluded")

    # Negative control 2: (112, 108, 67) is NOT excluded by uniform Hill-cap slice bound
    lb_112_108_67 = div_exact(108 * 108 * 67, 27)
    u_67 = [t for t in product(range(46), repeat=3) if sum(t) == 67]
    v_108 = [t for t in product(range(46), repeat=3) if sum(t) == 108]
    best_108_67 = -10**9
    for u0, u1, u2 in u_67:
        for v0, v1, v2 in v_108:
            if (
                u0 + v1 <= 67 and u0 + v2 <= 67 and
                u1 + v0 <= 67 and u1 + v1 <= 67 and
                u2 + v0 <= 67 and u2 + v2 <= 67
            ):
                p0 = u0 * v0 + u1 * v2 + u2 * v1
                td = 3 * p0 - 7236
                if td > best_108_67:
                    best_108_67 = td
    ub_112_108_67 = 56 * best_108_67
    if lb_112_108_67 != 28944 or best_108_67 != 531 or ub_112_108_67 != 29736:
        fail("Unexpected negative-control values for (112,108,67)")
    if not (lb_112_108_67 < ub_112_108_67):
        fail("Negative control 2 failed: (112,108,67) should not be excluded")

    return lb_111_110_66, ub_antipodal, ub_non_antipodal, lb_112_108_67, ub_112_108_67


def main():
    cap = build_hill_cap()
    d45 = find_d45(cap)
    feasible, max_p0, max_td, num_max, upper, deficit = verify_112_109_66_exclusion()
    n_triples, m_112_108, m_112_107, m_111_110 = verify_s287_diagram_and_bounds()
    lb_111, ub_anti, ub_nonanti, lb_112_108, ub_112_108 = verify_negative_controls(cap, d45)

    print(
        "V106_C7_287_CONSTRAINTS_VERIFIED feasible=%d max_p0=%d max_td=%d "
        "maximizers=%d upper=%d<28776 deficit=%d triples_287=%d "
        "max_112_108_67=%d max_112_107_68=%d max_111_110_66=%d "
        "neg_ctrl_111_110_66=%d<%d,%d neg_ctrl_112_108_67=%d<%d" % (
            feasible, max_p0, max_td, num_max, upper, deficit, n_triples,
            m_112_108, m_112_107, m_111_110,
            lb_111, ub_anti, ub_nonanti, lb_112_108, ub_112_108
        )
    )


if __name__ == "__main__":
    main()
