"""Exact rational/integer verifier for SELF-24763403-H126.

Pure standard library (fractions.Fraction, math). Read and print only.
Zero floats, zero asserts, zero dynamic execution, zero file writes.
"""

from fractions import Fraction
import math


def check(cond, errors, label):
    if not cond:
        errors.append(label)
    return 1


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_add(p, q):
    n = max(len(p), len(q))
    res = [Fraction(0)] * n
    for i, a in enumerate(p):
        res[i] += a
    for i, b in enumerate(q):
        res[i] += b
    return res


def poly_sub(p, q):
    return poly_add(p, [-x for x in q])


def poly_trim(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_shift(p, a):
    res = [Fraction(0)] * len(p)
    cur = [Fraction(1)]
    for coeff in p:
        for i, v in enumerate(cur):
            res[i] += coeff * v
        cur = poly_mul(cur, [Fraction(a), Fraction(1)])
    return poly_trim(res)


def r_poly_s(c_poly, is_r2=False):
    h = [Fraction(0), Fraction(0), Fraction(1)]
    t1 = poly_mul(h, poly_sub(h, [Fraction(1)]))
    t2 = poly_sub(h, c_poly)
    t3 = poly_add(
        poly_add(poly_mul(c_poly, h), [Fraction(4) * x for x in poly_add(h, c_poly)]),
        [Fraction(10)],
    )
    part1 = poly_mul(poly_mul(t1, t2), t3)
    cp1 = poly_add(c_poly, [Fraction(1)])
    cq = poly_add(
        poly_add(poly_mul(c_poly, c_poly), [Fraction(9) * x for x in c_poly]),
        [Fraction(14)],
    )
    part2 = poly_mul(poly_mul(c_poly, cp1), cq)
    res = poly_add(part1, part2)
    if is_r2:
        diff = poly_mul(
            poly_mul([Fraction(12)], poly_sub([Fraction(2)], c_poly)),
            poly_add(c_poly, [Fraction(3)]),
        )
        res = poly_add(res, diff)
    return poly_trim(res)


def r1_int(h, c):
    return h * (h - 1) * (h - c) * (c * h + 4 * (h + c) + 10) + c * (c + 1) * (c * c + 9 * c + 14)


def r2_int(h, c):
    return r1_int(h, c) + 12 * (2 - c) * (c + 3)


def eval_poly_int(coeffs, x):
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def find_upper_gap_edge(fn, h):
    lo = h + 2
    hi = h * h - 2 * h - 3
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if fn(h, mid) <= 0:
            lo = mid
        else:
            hi = mid - 1
    return lo


def main():
    checks = 0
    errors = []

    # 1. Theorem 1: Uniqueness of the positive root in (h+2, inf) via Descartes' Rule
    u_polys = {
        "u0_r1": [216, 294, 91, 0, -1],
        "u1_r1": [258, 240, 40, -7, -1],
        "u2_r1": [107, 58, 3, -1],
        "u0_r2": [216, 234, 79, 0, -1],
        "u1_r2": [198, 216, 40, -7, -1],
        "u2_r2": [95, 58, 3, -1],
    }
    expected_shifts = {
        "u0_r1": [-180, -3028, -635, -44, -1],
        "u1_r1": [-16220, -6745, -917, -51, -1],
        "u2_r1": [-223, -239, -30, -1],
        "u0_r2": [-2292, -3352, -647, -44, -1],
        "u1_r2": [-16544, -6769, -917, -51, -1],
        "u2_r2": [-235, -239, -30, -1],
    }
    for name, coeffs in u_polys.items():
        sh = [int(x) for x in poly_shift([Fraction(v) for v in coeffs], 11)]
        checks += check(sh == expected_shifts[name], errors, f"shift_{name}")
        checks += check(all(v < 0 for v in sh), errors, f"neg_{name}")

    # Direct verification of coefficient values against r_i(u + h + 2) for h = 11..40
    for h in range(11, 41):
        for u in range(0, 5):
            lhs1 = r1_int(h, u + h + 2)
            rhs1 = (
                eval_poly_int(u_polys["u0_r1"], h)
                + eval_poly_int(u_polys["u1_r1"], h) * u
                + eval_poly_int(u_polys["u2_r1"], h) * u * u
                + (4 * h + 18) * u**3
                + u**4
            )
            lhs2 = r2_int(h, u + h + 2)
            rhs2 = (
                eval_poly_int(u_polys["u0_r2"], h)
                + eval_poly_int(u_polys["u1_r2"], h) * u
                + eval_poly_int(u_polys["u2_r2"], h) * u * u
                + (4 * h + 18) * u**3
                + u**4
            )
            checks += check(lhs1 == rhs1 and lhs2 == rhs2, errors, f"expand_{h}_{u}")

    # 2. Theorem 2: Exact Puiseux expansion cancellation (s^11, s^10, s^9)
    c_puis = [Fraction(-7, 2), Fraction(9, 8), Fraction(-1, 2), Fraction(1)]
    p1_puis = r_poly_s(c_puis, False)
    p2_puis = r_poly_s(c_puis, True)
    checks += check(len(p1_puis) - 1 == 8 and p1_puis[8] == Fraction(625, 64), errors, "puis1_lead")
    checks += check(len(p2_puis) - 1 == 8 and p2_puis[8] == Fraction(625, 64), errors, "puis2_lead")
    checks += check(p1_puis[7] == Fraction(-241, 32) and p2_puis[7] == Fraction(-241, 32), errors, "puis_s7")
    checks += check(p1_puis[6] - p2_puis[6] == Fraction(12), errors, "puis_s6_diff")

    # 3. Theorem 2: Unconditional two-sided shifted-polynomial brackets
    # Upper bound c_U(s) = s^3 - (1/2)s^2 + (9/8)s - 7/2 holds for all s >= 3 (h >= 9)
    for idx, is_r2 in ((1, False), (2, True)):
        sp_u = poly_shift(r_poly_s(c_puis, is_r2), 3)
        checks += check(all(v > 0 for v in sp_u), errors, f"bracket_U_{idx}")

    # Lower bound c_L(s) = s^3 - (1/2)s^2 + s - 4 holds for all s >= 6 (h >= 36)
    c_low2 = [Fraction(-4), Fraction(1), Fraction(-1, 2), Fraction(1)]
    for idx, is_r2 in ((1, False), (2, True)):
        sp_l = poly_shift(r_poly_s(c_low2, is_r2), 6)
        checks += check(all(v < 0 for v in sp_l), errors, f"bracket_L2_{idx}")

    # Simple bracket s^3 - (1/2)s^2 < c_*^(i)(h) < s^3 holds for all s >= 5 (h >= 25)
    c_low1 = [Fraction(0), Fraction(0), Fraction(-1, 2), Fraction(1)]
    c_up1 = [Fraction(0), Fraction(0), Fraction(0), Fraction(1)]
    for idx, is_r2 in ((1, False), (2, True)):
        sp_l1 = poly_shift(r_poly_s(c_low1, is_r2), 5)
        sp_u1 = poly_shift(r_poly_s(c_up1, is_r2), 3)
        checks += check(all(v < 0 for v in sp_l1), errors, f"simple_L1_{idx}")
        checks += check(all(v > 0 for v in sp_u1), errors, f"simple_U1_{idx}")

    # 4. Theorem 3: Exact split-gap census h = 8..2000 & upper-edge tie check h = 11..2000
    splits = []
    ties1_upper = []
    ties2_upper = []
    for h in range(8, 2001):
        c1 = find_upper_gap_edge(r1_int, h)
        c2 = find_upper_gap_edge(r2_int, h)
        checks += check(r1_int(h, c1) <= 0 and r1_int(h, c1 + 1) > 0, errors, f"edge1_{h}")
        checks += check(r2_int(h, c2) <= 0 and r2_int(h, c2 + 1) > 0, errors, f"edge2_{h}")
        checks += check(c1 <= c2, errors, f"order_{h}")
        if c1 != c2:
            splits.append((h, c1, c2))
        if h >= 11:
            if r1_int(h, c1) == 0:
                ties1_upper.append((h, c1))
            if r2_int(h, c2) == 0:
                ties2_upper.append((h, c2))

    expected_splits = [
        (8, 14, 15),
        (11, 28, 29),
        (12, 33, 34),
        (13, 38, 39),
        (27, 127, 128),
        (1027, 32430, 32431),
    ]
    checks += check(splits == expected_splits, errors, "splits_census")
    checks += check(ties1_upper == [] and ties2_upper == [], errors, "upper_ties")
    checks += check(r1_int(8, 14) == 0, errors, "tie_8_14")

    # 5. Selected Table 1 exact evaluations (integer endpoints)
    table_expected = [
        (11, 28, 29),
        (12, 33, 34),
        (13, 38, 39),
        (20, 79, 79),
        (27, 127, 128),
        (50, 332, 332),
        (100, 957, 957),
        (200, 2740, 2740),
        (1027, 32430, 32431),
    ]
    for h, e1, e2 in table_expected:
        checks += check(find_upper_gap_edge(r1_int, h) == e1, errors, f"tab1_{h}")
        checks += check(find_upper_gap_edge(r2_int, h) == e2, errors, f"tab2_{h}")

    # Verify strict integer bound c_L(h) < c1 <= c2 < c_U(h) directly at h = 100, 200, 1027
    for h, s_exact_check in ((100, 10), (400, 20), (900, 30)):
        s = Fraction(s_exact_check)
        cl = s**3 - Fraction(1, 2) * s**2 + s - 4
        cu = s**3 - Fraction(1, 2) * s**2 + Fraction(9, 8) * s - Fraction(7, 2)
        c1 = find_upper_gap_edge(r1_int, h)
        c2 = find_upper_gap_edge(r2_int, h)
        checks += check(cl < c1 <= c2 < cu, errors, f"sq_bracket_{h}")

    status = "PASS" if not errors else "FAIL"
    print(f"puis_lead={p1_puis[8]} puis_s7={p1_puis[7]} s6_diff={p1_puis[6]-p2_puis[6]}")
    print(f"splits_8_2000={splits}")
    print(f"upper_ties_11_2000=({ties1_upper},{ties2_upper})")
    print(f"checks={checks} errors={len(errors)} STATUS={status}")
    if errors:
        print("ERRORS:", errors[:10])


if __name__ == "__main__":
    main()
