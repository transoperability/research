"""Pure exact-rational verifier for the piecewise-quadratic dual certificate
phi_2pt(y) = c0 + c1*y + c2*|y| + c3*y^2 of the interior two-atom law
{mu - a, mu + b} on [0, 1] (0 < a < L, 0 < b < R, b > a, r_+ >= R).

Strict 5-ZERO conventions: pure fractions.Fraction, zero floats, zero division
operators (/ or //), zero math/numpy imports, zero assertions, identical stdout
under -I -B and -I -B -O.
"""

from fractions import Fraction
import sys


def F(num, den=1):
    return Fraction(num, den)


def inv(x):
    return x.__pow__(-1)


def check_2pt_case(name, mu, a, b, expect_edge=False):
    L = mu
    R = F(1) - mu
    if not (F(0) < a < L and F(0) < b < R and b > a):
        print(f"FAIL {name} support_out_of_range")
        return False

    t = b * inv(a)
    diff_ba = b - a
    r_plus = F(2) * a * a * inv(diff_ba)
    r_minus = F(2) * b * b * inv(diff_ba)
    a_edge = R * (t - F(1)) * F(1, 2)

    # Exact continuity of c0 and c3 at y = 0
    c0_p = b * b * r_plus
    c0_m = a * a * r_minus
    c3_p = r_plus + F(2) * b
    c3_m = r_minus - F(2) * a
    c0 = c0_p
    c3 = c3_p
    s_plus_lin = -(b * b + F(2) * b * r_plus)
    s_minus_lin = F(2) * a * r_minus - a * a
    c1 = (s_plus_lin + s_minus_lin) * F(1, 2)
    c2 = (s_plus_lin - s_minus_lin) * F(1, 2)

    # Primal moments of {-a, b}
    p_m = b * inv(a + b)
    p_p = a * inv(a + b)
    d = F(2) * a * b * inv(a + b)
    v = a * b
    mean_y = p_m * (-a) + p_p * b
    mad_y = p_m * a + p_p * b
    var_y = p_m * a * a + p_p * b * b
    mu3_y = p_m * (-a * a * a) + p_p * b * b * b
    mu3_closed = v * (b - a)
    dual_val = c0 + c2 * d + c3 * v

    # Slack exact factorization on a 21-point rational grid over [-L, R]
    grid_ok = True
    for k in range(21):
        y = -L + (L + R) * F(k, 20)
        ay = y if y >= F(0) else -y
        phi = c0 + c1 * y + c2 * ay + c3 * y * y
        s_val = phi - y * y * y
        if y >= F(0):
            s_fac = (y - b) * (y - b) * (r_plus - y)
        else:
            s_fac = (y + a) * (y + a) * (r_minus - y)
        if s_val != s_fac or s_val < F(0):
            grid_ok = False

    # Check exact join r_+ == R at edge
    edge_ok = (r_plus == R and a == a_edge) if expect_edge else (r_plus > R and a > a_edge)
    # Check strictly above Cauchy-Schwarz floor v > d^2
    cs_gap = v - d * d
    cs_fac = a * b * (a - b) * (a - b) * inv((a + b) * (a + b))
    # Check kink strict positivity S(0) = c0 > 0
    kink_ok = (c0 > F(0))
    # Check r_+ >= R iff a >= R*(t-1)/2
    r_ok = (r_plus >= R) and (a >= a_edge)
    # Check upper threshold v < v_2pt^R
    v2R = R * R * d * inv(F(2) * R - d)

    ok = (
        (c0_p == c0_m)
        and (c3_p == c3_m)
        and (p_m + p_p == F(1))
        and (mean_y == F(0))
        and (mad_y == d)
        and (var_y == v)
        and (mu3_y == mu3_closed)
        and (dual_val == mu3_y)
        and (cs_gap == cs_fac)
        and (cs_gap > F(0))
        and (v < v2R)
        and grid_ok
        and edge_ok
        and kink_ok
        and r_ok
    )
    print(
        f"{'PASS' if ok else 'FAIL'} {name} mu={mu} a={a} b={b} t={t} "
        f"d={d} v={v} v2R={v2R} r_+={r_plus} r_-={r_minus} mu3={mu3_y} "
        f"c0={c0} cs_gap={cs_gap}"
    )
    return ok


def check_negative_control():
    # Intentionally violate r_+ >= R by choosing a < a_edge:
    # mu = 2/5, R = 3/5, t = 3/2 => a_edge = 3/20. Pick a = 1/10, b = 3/20.
    L, R = F(2, 5), F(3, 5)
    a, b = F(1, 10), F(3, 20)
    r_plus = F(2) * a * a * inv(b - a)
    # At y = R = 3/5, S_+(R) = (R - b)^2 * (r_+ - R) must be strictly negative!
    s_at_R = (R - b) * (R - b) * (r_plus - R)
    ok = (r_plus < R) and (s_at_R < F(0))
    print(f"{'PASS' if ok else 'FAIL'} NEG_CTRL_BELOW_AEDGE r_+={r_plus} < R={R} S(R)={s_at_R}")
    return ok


def check_cs_floor():
    # At v = d^2, a = b = d, unique symmetric law {-d, +d} gives mu3 = 0.
    d = F(1, 4)
    v = d * d
    p_m = F(1, 2)
    p_p = F(1, 2)
    mean_y = p_m * (-d) + p_p * d
    mad_y = p_m * d + p_p * d
    var_y = p_m * d * d + p_p * d * d
    mu3_y = p_m * (-d * d * d) + p_p * d * d * d
    ok = (mean_y == F(0)) and (mad_y == d) and (var_y == v) and (mu3_y == F(0))
    print(f"{'PASS' if ok else 'FAIL'} CS_FLOOR_SYM d={d} v={v} mu3={mu3_y}")
    return ok


def check_direct_join_regime():
    # For mu > 1/3 and d >= (2/3)(1 - mu), r_+ >= R holds all the way to b = R.
    # At b = R: r_+ = 2a^2/(R-a) >= R <=> a >= R/2 <=> d = 2aR/(a+R) >= 2R/3.
    cases = [(F(2, 5), F(2, 5)), (F(1, 2), F(1, 3)), (F(1, 2), F(2, 5))]
    all_ok = True
    for mu, d in cases:
        R = F(1) - mu
        a = R * d * inv(F(2) * R - d)
        r_plus = F(2) * a * a * inv(R - a)
        ok = (r_plus >= R) and (d >= F(2, 3) * R)
        print(f"{'PASS' if ok else 'FAIL'} DIRECT_JOIN mu={mu} d={d} a_at_bR={a} r_+={r_plus} >= R={R}")
        if not ok:
            all_ok = False
    return all_ok


def main():
    ok = True
    # T1: interior 2-atom witness (mu=2/5, a=1/5, b=3/10, t=3/2, r_+=4/5 > R=3/5)
    if not check_2pt_case("T1_2_5_INT", F(2, 5), F(1, 5), F(3, 10), expect_edge=False):
        ok = False
    # T2: exact edge join to H51 phi_ir (mu=2/5, a=3/20, b=9/40, t=3/2, r_+=R=3/5)
    if not check_2pt_case("T2_2_5_EDGE", F(2, 5), F(3, 20), F(9, 40), expect_edge=True):
        ok = False
    # T3: mu=2/5, a=1/4, b=2/5 (t=8/5, r_+=5/6 > R=3/5)
    if not check_2pt_case("T3_2_5_MID", F(2, 5), F(1, 4), F(2, 5), expect_edge=False):
        ok = False
    # T4: mu=1/3, a=1/4, b=5/12 (t=5/3, r_+=3/4 > R=2/3)
    if not check_2pt_case("T4_1_3_INT", F(1, 3), F(1, 4), F(5, 12), expect_edge=False):
        ok = False
    if not check_negative_control():
        ok = False
    if not check_cs_floor():
        ok = False
    if not check_direct_join_regime():
        ok = False
    if ok:
        print("ALL_CHECKS_PASSED")
        return 0
    print("CHECK_FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
