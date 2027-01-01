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
                    a * (a - 1) * (a - 2) +
                    b * (b - 1) * (b - 2) +
                    c * (c - 1) * (c - 2),
                    3,
                )
                pts_map[(a, b, c)] = (x, y)
    if len(triples) != 221:
        fail("Expected 221 triples in T_287, got %d" % len(triples))
    return triples, pts_map


def solve_exact_int_min(A, dA, defs, xs):
    ub = min(
        (1093 - 73) - ((181038 - 73 * 1320) // dA),
        (1093 - 73) - ((181038 - (72 * 1320 + 1232)) // dA),
    )
    max_excess_sum = (ub + 1 - 1093) * dA + 181038
    best_val = ub + 1
    c2 = 1232 - dA

    for n1 in range(138):
        rem_cost = max_excess_sum - n1 * (1320 - dA)
        if rem_cost <= 0:
            break
        rem_def = max(0, 965961 - 13320 * n1)
        if rem_def * c2 >= rem_cost * 8414:
            continue
        cur_tuple = [n1, 0, 0, 0, 0, 0]

        def dfs(idx, cur_def, cur_x, cur_n, cur_cost):
            nonlocal best_val
            if cur_cost >= max_excess_sum or cur_x > 181038:
                return
            if cur_def >= 965961:
                val = (1093 - cur_n) - ((181038 - cur_x) // dA)
                if val < best_val:
                    best_val = val
                return
            if idx == 6:
                return
            best_rem_ratio = min(Fraction(xs[j] - dA, defs[j]) for j in range(idx, 6))
            if (965961 - cur_def) * best_rem_ratio >= (max_excess_sum - cur_cost):
                return
            step_cost = xs[idx] - dA
            max_k = min((max_excess_sum - 1 - cur_cost) // step_cost, (181038 - cur_x) // xs[idx])
            for k in range(max_k + 1):
                cur_tuple[idx] = k
                dfs(
                    idx + 1,
                    cur_def + k * defs[idx],
                    cur_x + k * xs[idx],
                    cur_n + k,
                    cur_cost + k * step_cost,
                )
            cur_tuple[idx] = 0

        dfs(1, n1 * 13320, n1 * 1320, n1, n1 * (1320 - dA))

    return best_val


def main():
    triples, pts_map = build_t287()
    rem = [t for t in triples if t != (112, 109, 66)]
    if len(rem) != 220:
        fail("Expected 220 remaining triples")

    sub_109 = [t for t in rem if t[0] <= 109]
    n_sub_109 = len(sub_109)

    h0 = 1093
    h1 = 364
    h2 = 121
    s = 287
    x_cr = Fraction(s * h0 + s * (s - 1) * h1, h0)
    y_cr = Fraction(s * (s - 1) * (s - 2) * h2, 3 * h0)

    hull_109 = lower_hull([pts_map[t] for t in sub_109])
    edge = None
    for i in range(len(hull_109) - 1):
        if hull_109[i][0] <= x_cr <= hull_109[i + 1][0]:
            edge = (hull_109[i], hull_109[i + 1])
            break
    if edge is None:
        fail("No lower hull edge covers x_cr for a <= 109")

    p1 = pts_map[(96, 96, 95)]
    p_109 = pts_map[(109, 109, 69)]
    if p1 != (27457, 848350) or p_109 != (28523, 944524):
        fail("Unexpected endpoint coordinates")
    if edge != (p1, p_109):
        fail("Unexpected L_109 supporting edge")

    slope_109 = Fraction(p_109[1] - p1[1], p_109[0] - p1[0])
    if slope_109 != Fraction(3699, 41):
        fail("Expected slope 3699/41, got %s" % str(slope_109))

    def l109(x_val):
        return p1[1] + slope_109 * (x_val - p1[0])

    for t in sub_109:
        px, py = pts_map[t]
        if py - l109(px) < 0:
            fail("Sub-109 profile %s lies below L_109" % str(t))

    ord_diff = y_cr - l109(x_cr)
    if ord_diff != Fraction(-1931922, 44813):
        fail("Unexpected ordinate difference %s" % str(ord_diff))
    tot_def_41 = h0 * (l109(x_cr) - y_cr) * 41
    if tot_def_41 != Fraction(1931922, 1):
        fail("Unexpected cleared deficit %s" % str(tot_def_41))

    expected_below = [
        (111, 110, 66),
        (110, 110, 67),
        (111, 109, 67),
        (112, 108, 67),
        (110, 109, 68),
        (111, 108, 68),
    ]
    actual_below = [t for t in rem if pts_map[t][1] < l109(pts_map[t][0])]
    if set(actual_below) != set(expected_below):
        fail("Mismatch in below-L_109 profile set")

    defs = []
    xs = []
    for t in expected_below:
        px, py = pts_map[t]
        d41 = (l109(px) - py) * 41
        if d41.denominator != 1:
            fail("Non-integer 41*deficit")
        defs.append(div_exact(d41.numerator, 2))
        xs.append(px - p1[0])

    expected_defs = [13320, 8414, 7644, 5334, 3731, 2232]
    expected_xs = [1320, 1232, 1234, 1240, 1148, 1152]
    if defs != expected_defs or xs != expected_xs:
        fail("Mismatch in B deficits or x-excesses")

    rhs_def = div_exact(1931922, 2)
    if rhs_def != 965961:
        fail("Expected rhs_def=965961")

    nb_min = ceil_div(rhs_def, defs[0])
    nb_max = 181038 // min(xs)
    nb_min_no_111_110_66 = ceil_div(rhs_def, defs[1])
    rem_def_after_119 = rhs_def - 119 * defs[3]
    min_110_111_when_112_max = ceil_div(rem_def_after_119, defs[0])

    if (nb_min, nb_max, nb_min_no_111_110_66, rem_def_after_119, min_110_111_when_112_max) != (
        73, 157, 115, 331215, 25
    ):
        fail("Unexpected forced-110 bounds")

    deltas = {}
    for A in range(104, 112):
        deltas[A] = min(pts_map[t][0] - p1[0] for t in rem if t[0] >= A)

    expected_deltas = {
        104: 104, 105: 130, 106: 160, 107: 192,
        108: 228, 109: 266, 110: 308, 111: 352,
    }
    if deltas != expected_deltas:
        fail("Unexpected delta_A values")

    lp_bounds = {}
    int_bounds = {}
    for A in range(104, 112):
        dA = deltas[A]
        best_ratio = min(Fraction(xs[i] - dA, dA * defs[i]) for i in range(6))
        if best_ratio != Fraction(xs[0] - dA, dA * defs[0]):
            fail("Expected (111,110,66) to minimize ratio for A=%d" % A)
        lp_val = 1093 - Fraction(181038, dA) + Fraction(rhs_def, 1) * best_ratio
        lp_bounds[A] = ceil_div(lp_val.numerator, lp_val.denominator)
        int_bounds[A] = solve_exact_int_min(A, dA, defs, xs)

    expected_lp = {104: 201, 105: 365, 106: 488, 107: 577, 108: 647, 109: 700, 110: 744, 111: 779}
    expected_int = {104: 205, 105: 368, 106: 491, 107: 579, 108: 649, 109: 702, 110: 745, 111: 780}
    if lp_bounds != expected_lp or int_bounds != expected_int:
        fail("Mismatch in near-balanced bounds")

    # Negative controls
    neg1 = 72 * defs[0]
    neg2 = 119 * defs[3]
    if not (neg1 < rhs_def and neg2 < rhs_def):
        fail("Negative controls failed")

    print(
        "V107_C7_287_FORCED_110_VERIFIED sub109=%d slope=%d/%d ord_diff=%d/%d "
        "below=%d nb_range=[%d,%d] nb_no111_110_66=%d min_110_111_at_112max=%d "
        "int_a_le_103=%d lp_a_le_103=%d int_bounds=%s neg_ctrls=2" % (
            n_sub_109, slope_109.numerator, slope_109.denominator,
            ord_diff.numerator, ord_diff.denominator, len(actual_below),
            nb_min, nb_max, nb_min_no_111_110_66, min_110_111_when_112_max,
            int_bounds[104], lp_bounds[104],
            ",".join(str(int_bounds[A]) for A in range(104, 112)),
        )
    )


if __name__ == "__main__":
    main()
