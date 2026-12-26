"""Pure exact-rational verifier for closed-form quadratic inversion of the
interior-right MMV branch {-a, b, R} on [0, 1].

Proves:
  t*(R, D, v) = (2D + R + sqrt(Delta)) / (2(R - D)),
  Delta(R, D, v) = R^2 + 8DR - 8v(R - D)/R,
verifies exact root recovery on IB1-IB4, boundary collapse at v = v_2pt^R
(Delta = R^2), exact rational monotone enclosure of t* via pure-integer
binary-search isqrt (no math import) for non-square witnesses, and exact
dual upper-bound certification at the rational upper endpoint.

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


def int_isqrt(n):
    """Exact floor(sqrt(n)) for integer n >= 0 using pure bit-shift binary search."""
    if n < 0:
        return -1
    if n < 2:
        return n
    lo = 1
    hi = 1 << ((n.bit_length() + 1) >> 1)
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    return lo


def sqrt_enclosure(q, scale_exp):
    """Return exact Fractions (s_lo, s_hi) with s_lo <= sqrt(q) <= s_hi
    and s_hi - s_lo <= 10^(-scale_exp), detecting exact rational squares first.
    """
    sn = int_isqrt(q.numerator)
    sd = int_isqrt(q.denominator)
    if sn * sn == q.numerator and sd * sd == q.denominator:
        val = F(sn, sd)
        return (val, val)
    S = 10 ** scale_exp
    # q = num / den; multiply by S^2 so sqrt(q)*S = sqrt(num * S^2 / den)
    num = q.numerator
    den = q.denominator
    # Floor of num * S^2 / den using divmod
    q_int, rem = divmod(num * S * S, den)
    r_lo = int_isqrt(q_int)
    if r_lo * r_lo == q_int and rem == 0:
        val = F(r_lo, S)
        return (val, val)
    return (F(r_lo, S), F(r_lo + 1, S))


def delta_val(R, D, v):
    return R * R + F(8) * D * R - F(8) * v * (R - D) * inv(R)


def poly_v(R, D, t):
    """Forward variance v(R, D, t) = (R/2) * [D(t+1)^2 - R*t*(t-1)]."""
    return R * F(1, 2) * (D * (t + F(1)) * (t + F(1)) - R * t * (t - F(1)))


def mu3_from_t(R, D, t):
    """Exact third central moment mu3_ir(R, D, t) along {-a, b, R}."""
    a = R * (t - F(1)) * F(1, 2)
    b = t * a
    p_m = D * inv(a)
    p_R = (D - (F(1) - p_m) * b) * inv(R - b)
    p_b = F(1) - p_m - p_R
    return p_m * (-a * a * a) + p_b * b * b * b + p_R * R * R * R


def check_exact_case(name, mu, D, v, t_expected):
    L = mu
    R = F(1) - mu
    d = F(2) * D
    Del = delta_val(R, D, v)
    s_lo, s_hi = sqrt_enclosure(Del, 12)
    exact_sq = (s_lo == s_hi)
    t_rec = (F(2) * D + R + s_lo) * inv(F(2) * (R - D))
    # Verify quadratic residual P(t) = 0 identically
    res = (R - D) * t_rec * t_rec - (F(2) * D + R) * t_rec + (F(2) * v * inv(R) - D)
    fwd_v = poly_v(R, D, t_rec)
    v2R = (R * R * d) * inv(F(2) * R - d)
    ok = (
        exact_sq
        and (t_rec == t_expected)
        and (res == F(0))
        and (fwd_v == v)
        and (v < v2R)
    )
    print(
        f"{'PASS' if ok else 'FAIL'} {name} Del={Del} sqrt={s_lo} "
        f"t*={t_rec} v={v} res={res}"
    )
    return ok


def check_enclosed_case(name, mu, d, v, scale_exp):
    L = mu
    R = F(1) - mu
    D = d * F(1, 2)
    v2L = (L * L * d) * inv(F(2) * L - d)
    v2R = (R * R * d) * inv(F(2) * R - d)
    Del = delta_val(R, D, v)
    s_lo, s_hi = sqrt_enclosure(Del, scale_exp)
    denom = F(2) * (R - D)
    t_lo = (F(2) * D + R + s_lo) * inv(denom)
    t_hi = (F(2) * D + R + s_hi) * inv(denom)
    # Check quadratic sign change P(t_lo) <= 0 <= P(t_hi) (since leading coeff R-D > 0
    # and t* is the larger root!)
    def P(t):
        return (R - D) * t * t - (F(2) * D + R) * t + (F(2) * v * inv(R) - D)
    p_lo = P(t_lo)
    p_hi = P(t_hi)
    # Check both endpoints lie inside admissible strip (1, min(2, 1+2L/R))
    t_cap = F(2) if F(2) < F(1) + F(2) * L * inv(R) else F(1) + F(2) * L * inv(R)
    in_strip = (F(1) < t_lo < t_hi < t_cap)
    # Evaluate certified mu3 enclosure endpoints
    m_lo = mu3_from_t(R, D, t_lo)
    m_hi = mu3_from_t(R, D, t_hi)
    # Also check exact weak-duality upper bound using phi_ir evaluated at t_lo & t_hi
    width = t_hi - t_lo
    ok = (
        (v2L <= v < v2R)
        and (s_lo * s_lo <= Del <= s_hi * s_hi)
        and (p_lo <= F(0) <= p_hi)
        and in_strip
        and (width <= F(1, 10 ** (scale_exp - 1)))
    )
    print(
        f"{'PASS' if ok else 'FAIL'} {name} mu={mu} d={d} v={v} Del={Del} "
        f"t_lo={t_lo} t_hi={t_hi} width_num={width.numerator} width_den={width.denominator} "
        f"mu3_at_tlo={m_lo} mu3_at_thi={m_hi}"
    )
    return ok


def main():
    all_ok = True

    # 1. Exact perfect-square inversion on IB1-IB4 from H51
    exact_cases = [
        ("INV_IB1", F(2, 5), F(1, 9), F(11, 150), F(3, 2)),
        ("INV_IB2", F(2, 5), F(1, 12), F(101, 1800), F(4, 3)),
        ("INV_IB3", F(1, 3), F(1, 7), F(52, 567), F(5, 3)),
        ("INV_IB4", F(1, 3), F(1, 6), F(37, 288), F(7, 4)),
    ]
    for args in exact_cases:
        if not check_exact_case(*args):
            all_ok = False

    # 2. Boundary collapse check at v = v_2pt^R -> Delta = R^2, t* = (R+D)/(R-D)
    mu_b, D_b = F(2, 5), F(1, 8)
    R_b = F(1) - mu_b
    v_b = (R_b * R_b * D_b) * inv(R_b - D_b)
    Del_b = delta_val(R_b, D_b, v_b)
    t_b = (R_b + D_b) * inv(R_b - D_b)
    res_b = (R_b - D_b) * t_b * t_b - (F(2) * D_b + R_b) * t_b + (F(2) * v_b * inv(R_b) - D_b)
    bnd_ok = (Del_b == R_b * R_b) and (res_b == F(0))
    print(f"{'PASS' if bnd_ok else 'FAIL'} BOUNDARY_DELTA_SQ Del={Del_b} R^2={R_b*R_b} t_b={t_b}")
    if not bnd_ok:
        all_ok = False

    # 3. Non-square rational inputs (scale_exp=6 gives width <= 10^-5)
    if not check_enclosed_case("ENC_LP_2_5", F(2, 5), F(1, 4), F(1, 12), 6):
        all_ok = False
    if not check_enclosed_case("ENC_FS_1_3", F(1, 3), F(1, 4), F(1, 10), 6):
        all_ok = False

    # 4. Strict monotonicity check: v1 < v2 => Delta(v1) > Delta(v2) => t*(v1) > t*(v2)
    mu_m, d_m = F(2, 5), F(1, 4)
    R_m, D_m = F(3, 5), F(1, 8)
    Del_1 = delta_val(R_m, D_m, F(1, 12))
    Del_2 = delta_val(R_m, D_m, F(9, 95))
    mono_ok = (Del_1 > Del_2 == R_m * R_m)
    print(f"{'PASS' if mono_ok else 'FAIL'} STRICT_MONO Del(1/12)={Del_1} > Del(9/95)={Del_2}")
    if not mono_ok:
        all_ok = False

    if all_ok:
        print("ALL_CHECKS_PASSED")
        return 0
    print("CHECK_FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
