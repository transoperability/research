from fractions import Fraction
import sys


def eval_P(t, d, v, g):
    return d * t**3 - 3 * v * t**2 + (3 * d * v - g) * t + (d * g - v**2)


def eval_Pp(t, d, v, g):
    return 3 * d * t**2 - 6 * v * t + (3 * d * v - g)


def eval_H(t, d, v):
    return d * t**2 - 2 * v * t + d * v


def eval_Q1(t, d, v):
    return 9 * t**2 - 8 * d * t + v


def rational_sqrt_if_exact(r):
    # Integer-only exact square root check for positive Fraction r
    if r < 0:
        return None
    n, d = r.numerator, r.denominator
    sn = int_isqrt(n)
    sd = int_isqrt(d)
    if sn * sn == n and sd * sd == d:
        return Fraction(sn, sd)
    return None


def int_isqrt(n):
    if n <= 0:
        return 0
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    return x


def bisect_root_fraction(d, v, g, lo, hi, steps=80):
    flo = eval_P(lo, d, v, g)
    fhi = eval_P(hi, d, v, g)
    if not (flo > 0 and fhi < 0):
        return None
    for _ in range(steps):
        mid = (lo + hi) / 2
        fm = eval_P(mid, d, v, g)
        if fm == 0:
            return mid
        if fm > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    negative = "--negative" in sys.argv

    # 1. Exact two-point boundary family {-a, y} with y > a > 0
    bdry_pairs = [
        ("B1", Fraction(1), Fraction(3, 2)),
        ("B2", Fraction(1), Fraction(2)),
        ("B3", Fraction(1), Fraction(3)),  # Merger point: Q1(a) = 0, S^2 = 4/3
        ("B4", Fraction(1), Fraction(5)),
        ("B5", Fraction(2), Fraction(3)),
        ("B6", Fraction(3, 2), Fraction(7, 3)),
    ]

    if negative:
        # Deliberately test a point strictly on the boundary (gamma = gamma_bdry),
        # checking the false claim that P(a_bdry; gamma) > 0
        _, a_b, y_b = bdry_pairs[1]
        d_b = 2 * a_b * y_b / (a_b + y_b)
        v_b = a_b * y_b
        g_b = a_b * y_b * (y_b - a_b)
        val = eval_P(a_b, d_b, v_b, g_b)
        print(f"NEGATIVE_TEST_B2 P(a_bdry; g_bdry)={val} > 0? {val > 0}")
        if val <= 0:
            print("NEGATIVE_CONTROL_FAILED_AS_EXPECTED")
            return 1
        return 0

    bdry_ok = 0
    for bid, a, y in bdry_pairs:
        d = 2 * a * y / (a + y)
        v = a * y
        g = a * y * (y - a)
        if not (d / 2 < a < d < y):
            return 2
        if eval_H(a, d, v) != 0 or eval_H(y, d, v) != 0:
            return 2
        if eval_H(d, d, v) != -d * (v - d * d) or eval_H(d, d, v) >= 0:
            return 2
        if eval_P(a, d, v, g) != 0 or eval_Pp(a, d, v, g) != -g:
            return 2
        if eval_Q1(a, d, v) != a * (y - 3 * a) ** 2 / (a + y):
            return 2
        if g * g * d * d != 4 * v**3 * (v - d * d):
            return 2
        bdry_ok += 1

    # 2. Exact surjectivity witnesses: pick (a_b, y_b) on boundary, then shift g = g_b + delta > g_b
    # Note: we verify the exact bracketed root a in (a_b, d) using rational bisection,
    # and verify EVERY inequality in Steps 1-5 of the bijection proof!
    surj_cases = [
        ("S1", Fraction(1), Fraction(3, 2), Fraction(1, 2)),
        ("S2", Fraction(1), Fraction(2), Fraction(1)),
        ("S3", Fraction(1), Fraction(3), Fraction(1)),     # Right at the merger S^2 = 4/3!
        ("S4", Fraction(1), Fraction(3), Fraction(5)),
        ("S5", Fraction(1), Fraction(5), Fraction(2)),
        ("S6", Fraction(2), Fraction(3), Fraction(4)),
    ]

    surj_ok = 0
    surj_rows = []
    for sid, a_b, y_b, delta in surj_cases:
        d = 2 * a_b * y_b / (a_b + y_b)
        v = a_b * y_b
        g_b = a_b * y_b * (y_b - a_b)
        g = g_b + delta

        # Outer-cone condition
        if not (g * g * d * d > 4 * v**3 * (v - d * d)):
            return 2
        # Bracket sign change: P(a_b; g) = (d - a_b)*delta > 0, P(d; g) < 0
        p_ab = eval_P(a_b, d, v, g)
        p_d = eval_P(d, d, v, g)
        if p_ab != (d - a_b) * delta or p_ab <= 0:
            return 2
        if p_d != -(v - d * d) * (v + d * d) or p_d >= 0:
            return 2

        # Locate exact rational bracket [lo, hi] inside (a_b, d) of width < 10^-12
        lo, hi = a_b, d
        for _ in range(44):
            mid = (lo + hi) / 2
            if eval_P(mid, d, v, g) > 0:
                lo = mid
            else:
                hi = mid
        if not (a_b < lo < hi < d):
            return 2
        if not (eval_P(lo, d, v, g) > 0 and eval_P(hi, d, v, g) <= 0):
            return 2
        # Since Q1'(t) = 18t - 8d > d > 0 on [d/2, inf), Q1(lo) > Q1(a_b) >= 0 certifies Q1(a) > 0!
        q1_lo = eval_Q1(lo, d, v)
        if q1_lo <= 0:
            return 2
        # Since H(t) = dt^2 - 2vt + dv has roots a_b, y_b and lo, hi in (a_b, d) < y_b:
        if not (eval_H(lo, d, v) < 0 and eval_H(hi, d, v) < 0):
            return 2
        # Exact identity check at lo: (2lo-d)^2 * q(m) == 2*lo*H(lo) < 0
        s1_lo = (v - 2 * lo * d + 3 * lo * lo) / (d - lo)
        s2_lo = lo * (s1_lo + 3 * lo)
        m_lo = lo * d / (2 * lo - d)
        qm_lo = m_lo * m_lo - s1_lo * m_lo + s2_lo
        if (2 * lo - d) ** 2 * qm_lo != 2 * lo * eval_H(lo, d, v):
            return 2
        if not (qm_lo < 0 and s1_lo > 6 * lo):
            return 2
        # Quadratic sign checks at lo and 3*lo
        q_at_lo = lo * lo - s1_lo * lo + s2_lo
        q_at_3lo = 9 * lo * lo - 3 * s1_lo * lo + s2_lo
        if q_at_lo != 4 * lo * lo or q_at_lo <= 0:
            return 2
        if q_at_3lo != 2 * lo * (6 * lo - s1_lo) or q_at_3lo >= 0:
            return 2

        surj_ok += 1
        surj_rows.append((sid, d, v, g_b, g, lo, hi, q1_lo, eval_H(lo, d, v)))

    # 3. Exact rational round-trip check on H94/H95 witnesses W1-W6
    w_cases = [
        ("W1", Fraction(1), Fraction(3, 2), Fraction(1, 2)),
        ("W2", Fraction(1), Fraction(2), Fraction(1, 2)),
        ("W3", Fraction(1), Fraction(5, 2), Fraction(1, 2)),
        ("W4", Fraction(2), Fraction(3), Fraction(1, 2)),
        ("W5", Fraction(1), Fraction(2), Fraction(1, 4)),
        ("W6", Fraction(1), Fraction(2), Fraction(3, 4)),
    ]
    w_ok = 0
    for wid, a, b, th in w_cases:
        x = a * (3 * a + b) / (b - a)
        s1 = b + x
        s2 = b * x
        p2 = th * a / (a + b)
        p3 = (1 - th) * a / (a + x)
        p1 = 1 - p2 - p3
        d = 2 * a * p1
        v = p1 * a * a + p2 * b * b + p3 * x * x
        g = -p1 * a * a * a + p2 * b * b * b + p3 * x * x * x
        # Exact identity: (2a-d)^2 * q(m) == 2*a*H(a) < 0
        m = a * d / (2 * a - d)
        qm = m * m - s1 * m + s2
        if (2 * a - d) ** 2 * qm != 2 * a * eval_H(a, d, v):
            return 2
        if not (eval_H(a, d, v) < 0 and eval_Q1(a, d, v) > 0):
            return 2
        if not (g * g * d * d > 4 * v**3 * (v - d * d)):
            return 2
        if eval_P(a, d, v, g) != 0 or eval_Pp(a, d, v, g) >= 0:
            return 2
        w_ok += 1

    print(f"BOUNDARY_2PT_IDENTITIES={bdry_ok}/6")
    print(f"SURJECTIVITY_BRACKETS={surj_ok}/6")
    print(f"WITNESS_BIJECTION_CHECKS={w_ok}/6")
    for sid, d, v, gb, g, lo, hi, q1l, hl in surj_rows:
        print(f"SURJ {sid}: d={d} v={v} g_b={gb} g={g} width_exp=44 lo_gt_ab=True Q1_pos={q1l > 0} H_neg={hl < 0}")
    print("SUMMARY=3/3")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
