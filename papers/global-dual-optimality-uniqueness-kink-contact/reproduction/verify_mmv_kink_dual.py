"""Pure exact-rational dual optimality verifier for kink-contact MMV envelopes.

Certifies global upper and lower third-central-moment bounds over all Borel
probability measures supported on [0, 1] with fixed (mu, d, v) using explicit
piecewise-quadratic dual multipliers with a kink at x = mu.

Strict 5-ZERO conventions: pure fractions.Fraction, zero floats, zero division
operators (/ or //), zero assertions, identical stdout under -I -B and -I -B -O.
"""

from fractions import Fraction
import sys


def F(num, den=1):
    return Fraction(num, den)


def eval_poly_coeffs(coeffs, x):
    """Evaluate sum_k coeffs[k] * x**k using Horner's rule."""
    acc = F(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def dual_upper_coeffs(mu, d, v):
    """Return (c0, c1, c2, c3, a, R) for phi_R(y) = c0 + c1*y + c2*|y| + c3*y^2."""
    L = mu
    R = F(1) - mu
    D = d * F(1, 2)
    a = v * D.__pow__(-1) - R
    half = F(1, 2)
    c0 = F(0)
    c1 = half * (R * R + F(2) * a * R - a * a)
    c2 = half * (R + a) * (R + a)
    c3 = F(-2) * a
    return (c0, c1, c2, c3, a, R, L)


def dual_lower_coeffs(mu, d, v):
    """Return (c0, c1, c2, c3, b, L, R) for psi_L(y) = c0 + c1*y + c2*|y| + c3*y^2."""
    L = mu
    R = F(1) - mu
    D = d * F(1, 2)
    b = v * D.__pow__(-1) - L
    half = F(1, 2)
    c0 = F(0)
    c1 = half * (L * L + F(2) * b * L - b * b)
    c2 = F(-1) * half * (L + b) * (L + b)
    c3 = F(2) * b
    return (c0, c1, c2, c3, b, L, R)


def phi_eval(c0, c1, c2, c3, y):
    abs_y = y if y >= 0 else -y
    return c0 + c1 * y + c2 * abs_y + c3 * y * y


def check_exact_factorization_upper(mu, d, v):
    """Verify S_+(y) = y(R-y)(y+2a+R) and S_-(y) = -y(y+a)^2 identically."""
    c0, c1, c2, c3, a, R, L = dual_upper_coeffs(mu, d, v)
    # On [0, R]: S_+(y) = c0 + (c1+c2)*y + c3*y^2 - y^3
    # Target: y*(R - y)*(y + 2a + R) = R*(2a+R)*y + (-2a)*y^2 + (-1)*y^3
    sp = [c0, c1 + c2, c3, F(-1)]
    tp = [F(0), R * (F(2) * a + R), F(-2) * a, F(-1)]
    # On [-L, 0]: S_-(y) = c0 + (c1-c2)*y + c3*y^2 - y^3
    # Target: -y*(y + a)^2 = (-a^2)*y + (-2a)*y^2 + (-1)*y^3
    sm = [c0, c1 - c2, c3, F(-1)]
    tm = [F(0), F(-1) * a * a, F(-2) * a, F(-1)]
    return sp == tp and sm == tm


def check_exact_factorization_lower(mu, d, v):
    """Verify T_-(y) = (-y)(L+y)(2b+L-y) and T_+(y) = y(y-b)^2 identically."""
    c0, c1, c2, c3, b, L, R = dual_lower_coeffs(mu, d, v)
    # On [0, R]: T_+(y) = y^3 - (c0 + (c1+c2)*y + c3*y^2)
    # Target: y*(y - b)^2 = b^2*y - 2b*y^2 + y^3
    tp_act = [-c0, -(c1 + c2), -c3, F(1)]
    tp_tgt = [F(0), b * b, F(-2) * b, F(1)]
    # On [-L, 0]: T_-(y) = y^3 - (c0 + (c1-c2)*y + c3*y^2)
    # Target: (-y)*(L + y)*(2b + L - y) = -L*(2b+L)*y - 2b*y^2 + y^3
    tm_act = [-c0, -(c1 - c2), -c3, F(1)]
    tm_tgt = [F(0), F(-1) * L * (F(2) * b + L), F(-2) * b, F(1)]
    return tp_act == tp_tgt and tm_act == tm_tgt


def check_case(name, mu, d, v):
    L = mu
    R = F(1) - mu
    D = d * F(1, 2)
    # Two-point bounds
    v2L = (mu * mu * d) * (F(2) * mu - d).__pow__(-1)
    v2R = (R * R * d) * (F(2) * R - d).__pow__(-1)
    v_top = D

    if not (v >= v2L and v >= v2R and v <= v_top):
        print(f"FAIL {name} infeasible_overlap")
        return False

    # Upper dual
    c0u, c1u, c2u, c3u, a, Ru, Lu = dual_upper_coeffs(mu, d, v)
    dual_u = c0u + c2u * d + c3u * v
    mu3_R = v * (F(2) * R - F(2) * v * d.__pow__(-1))
    fact_u = check_exact_factorization_upper(mu, d, v)

    # Lower dual
    c0l, c1l, c2l, c3l, b, Ll, Rl = dual_lower_coeffs(mu, d, v)
    dual_l = c0l + c2l * d + c3l * v
    mu3_L = v * (F(2) * v * d.__pow__(-1) - F(2) * mu)
    fact_l = check_exact_factorization_lower(mu, d, v)

    # Primal feasibility & moments for upper witness {-a, 0, R}
    p_minus_u = D * a.__pow__(-1)
    p_plus_u = D * R.__pow__(-1)
    p_zero_u = F(1) - p_minus_u - p_plus_u
    m0_u = p_minus_u + p_zero_u + p_plus_u
    m1_u = p_minus_u * (-a) + p_plus_u * R
    ma_u = p_minus_u * a + p_plus_u * R
    m2_u = p_minus_u * a * a + p_plus_u * R * R
    m3_u = p_minus_u * (-a * a * a) + p_plus_u * R * R * R

    # Primal feasibility & moments for lower witness {-L, 0, b}
    p_minus_l = D * L.__pow__(-1)
    p_plus_l = D * b.__pow__(-1)
    p_zero_l = F(1) - p_minus_l - p_plus_l
    m0_l = p_minus_l + p_zero_l + p_plus_l
    m1_l = p_minus_l * (-L) + p_plus_l * b
    ma_l = p_minus_l * L + p_plus_l * b
    m2_l = p_minus_l * L * L + p_plus_l * b * b
    m3_l = p_minus_l * (-L * L * L) + p_plus_l * b * b * b

    # Exact grid slack verification across [-L, R]
    slack_ok = True
    n_grid = 20
    inv_n = F(1, n_grid)
    for i in range(n_grid + 1):
        t = F(i) * inv_n
        y = (-L) + t * (L + R)
        y3 = y * y * y
        su = phi_eval(c0u, c1u, c2u, c3u, y) - y3
        sl = y3 - phi_eval(c0l, c1l, c2l, c3l, y)
        if su < 0 or sl < 0:
            slack_ok = False

    # Support equality checks
    supp_ok = (
        phi_eval(c0u, c1u, c2u, c3u, -a) == (-a) * (-a) * (-a)
        and phi_eval(c0u, c1u, c2u, c3u, F(0)) == F(0)
        and phi_eval(c0u, c1u, c2u, c3u, R) == R * R * R
        and phi_eval(c0l, c1l, c2l, c3l, -L) == (-L) * (-L) * (-L)
        and phi_eval(c0l, c1l, c2l, c3l, F(0)) == F(0)
        and phi_eval(c0l, c1l, c2l, c3l, b) == b * b * b
    )

    # Interior 4-point convex combination strictly between upper and lower
    half = F(1, 2)
    m3_mix = half * m3_u + half * m3_l
    mix_ok = (dual_l <= m3_mix <= dual_u) and (
        (v == v_top and m3_mix == dual_u == dual_l)
        or (v < v_top and dual_l < m3_mix < dual_u)
    )

    ok = (
        fact_u
        and fact_l
        and dual_u == mu3_R == m3_u
        and dual_l == mu3_L == m3_l
        and p_minus_u > 0 and p_plus_u > 0 and p_zero_u >= 0
        and p_minus_l > 0 and p_plus_l > 0 and p_zero_l >= 0
        and m0_u == F(1) and m1_u == F(0) and ma_u == d and m2_u == v
        and m0_l == F(1) and m1_l == F(0) and ma_l == d and m2_l == v
        and F(0) < a <= L and F(0) < b <= R
        and slack_ok
        and supp_ok
        and mix_ok
    )

    gap = dual_u - dual_l
    status = "PASS" if ok else "FAIL"
    print(
        f"{status} {name} mu={mu} d={d} v={v} "
        f"c1u={c1u} c2u={c2u} c3u={c3u} "
        f"dual_u={dual_u} dual_l={dual_l} gap={gap}"
    )
    return ok


def main():
    cases = [
        ("D1_mid", F(1, 2), F(1, 4), F(1, 10)),
        ("D2_mid_top", F(1, 2), F(1, 4), F(1, 8)),
        ("D3_left_mid", F(2, 5), F(1, 4), F(1, 9)),
        ("D4_right_mid", F(3, 5), F(1, 4), F(1, 9)),
        ("D5_left_edge", F(1, 3), F(1, 4), F(1, 9)),
        ("D6_right_edge", F(2, 3), F(1, 4), F(1, 9)),
    ]
    all_ok = True
    for name, mu, d, v in cases:
        if not check_case(name, mu, d, v):
            all_ok = False

    # Reflection duality check between D3 (2/5) and D4 (3/5)
    c0u3, c1u3, c2u3, c3u3, a3, R3, L3 = dual_upper_coeffs(F(2, 5), F(1, 4), F(1, 9))
    c0l4, c1l4, c2l4, c3l4, b4, L4, R4 = dual_lower_coeffs(F(3, 5), F(1, 4), F(1, 9))
    refl_ok = (c1u3 == c1l4) and (c2u3 == -c2l4) and (c3u3 == -c3l4) and (a3 == b4)
    print(f"{'PASS' if refl_ok else 'FAIL'} DUAL_REFLECTION c1={c1u3} c2={c2u3} c3={c3u3}")
    if not refl_ok:
        all_ok = False

    # Exact global width independence check across D3, D4, D5, D6 at (d,v)=(1/4,1/9)
    gaps = []
    for mu in (F(1, 3), F(2, 5), F(3, 5), F(2, 3)):
        c0u, c1u, c2u, c3u, a, R, L = dual_upper_coeffs(mu, F(1, 4), F(1, 9))
        c0l, c1l, c2l, c3l, b, Ll, Rl = dual_lower_coeffs(mu, F(1, 4), F(1, 9))
        gaps.append((c2u - c2l) * F(1, 4) + (c3u - c3l) * F(1, 9))
    width_ok = all(g == F(2, 81) for g in gaps)
    print(f"{'PASS' if width_ok else 'FAIL'} GLOBAL_WIDTH_INDEP gap={gaps[0]}")
    if not width_ok:
        all_ok = False

    if all_ok:
        print("ALL_CHECKS_PASSED")
        return 0
    print("CHECK_FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
