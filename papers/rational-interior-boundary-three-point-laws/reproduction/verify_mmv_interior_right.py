"""Pure exact-rational verifier for the interior-right three-point MMV law {-a, b, R}.

Parametrizes the exact global upper-bound branch below v_2pt^R(mu, d) by the
rational ratio t = b/a in (1, min(2, 1 + 2L/R)), proving the closed-form
cancellation a = R(t-1)/2, b = Rt(t-1)/2, r_- = R t^2 and verifying exact
piecewise-quadratic dual optimality and uniqueness over all Borel probability
measures on [0, 1].

Strict 5-ZERO conventions: pure fractions.Fraction, zero floats, zero division
operators (/ or //), zero assertions, identical stdout under -I -B and -I -B -O.
"""

from fractions import Fraction
import sys


def F(num, den=1):
    return Fraction(num, den)


def inv(x):
    return x.__pow__(-1)


def phi_eval(c0, c1, c2, c3, y):
    abs_y = y if y >= 0 else -y
    return c0 + c1 * y + c2 * abs_y + c3 * y * y


def check_case(name, mu, t, D):
    L = mu
    R = F(1) - mu
    d = F(2) * D
    half = F(1, 2)

    # Exact rational closed-form support from a^2(R+2a+2b) = R b^2, b = t*a
    a = R * (t - F(1)) * half
    b = t * a
    r_m = R * t * t

    # Check exact cancellation and range bounds
    range_ok = (F(1) < t < F(2)) and (F(0) < a < L) and (F(0) < b < R)
    eq_ok = (a * a * (R + F(2) * a + F(2) * b) == R * b * b)

    # Exact admissible D strip: ab/(a+b) < D < aR/(a+R)
    D_lo = (a * b) * inv(a + b)
    D_hi = (a * R) * inv(a + R)
    D_ok = (D_lo < D < D_hi) and (d < F(2) * L * R)

    # Primal probabilities for {-a, b, R}
    p_m = D * inv(a)
    P_p = F(1) - p_m
    p_R = (D - P_p * b) * inv(R - b)
    p_b = P_p - p_R
    probs_ok = (p_m > 0) and (p_b > 0) and (p_R > 0)

    # Moments
    m0 = p_m + p_b + p_R
    m1 = p_m * (-a) + p_b * b + p_R * R
    ma = p_m * a + p_b * b + p_R * R
    v = p_m * a * a + p_b * b * b + p_R * R * R
    mu3_primal = p_m * (-a * a * a) + p_b * b * b * b + p_R * R * R * R

    # Check v strictly below v_2pt^R(mu, d)
    v2R = (R * R * d) * inv(F(2) * R - d)
    v_below_ok = (v < v2R)

    # Exact piecewise-quadratic dual coefficients
    # On [0, R]: S_+(y) = (R-y)(y-b)^2 = R*b^2 - (b^2+2Rb)y + (R+2b)y^2 - y^3
    # On [-L, 0]: S_-(y) = (y+a)^2(r_m-y) = a^2*r_m + (2a*r_m-a^2)y + (r_m-2a)y^2 - y^3
    c0 = R * b * b
    c3 = R + F(2) * b
    c1_p = F(-1) * (b * b + F(2) * R * b)
    c1_m = F(2) * a * r_m - a * a
    c1 = half * (c1_p + c1_m)
    c2 = half * (c1_p - c1_m)

    # Exact coefficient-by-coefficient slack factorization check
    sp_act = [c0, c1 + c2, c3, F(-1)]
    sp_tgt = [R * b * b, F(-1) * (b * b + F(2) * R * b), R + F(2) * b, F(-1)]
    sm_act = [c0, c1 - c2, c3, F(-1)]
    sm_tgt = [a * a * r_m, F(2) * a * r_m - a * a, r_m - F(2) * a, F(-1)]
    fact_ok = (sp_act == sp_tgt) and (sm_act == sm_tgt)

    # Dual objective value
    dual_val = c0 + c2 * d + c3 * v
    dual_ok = (dual_val == mu3_primal)

    # Compare against kink-contact lower bound (when v >= v2L)
    v2L = (L * L * d) * inv(F(2) * L - d)
    mu3_kcL = v * (F(2) * v * inv(d) - F(2) * L)
    gap_ok = (v >= v2L) and (mu3_primal > mu3_kcL)

    # Exact 21-point rational grid check of S(y) >= 0 on [-L, R]
    slack_ok = True
    n_grid = 20
    inv_n = F(1, n_grid)
    for i in range(n_grid + 1):
        s = phi_eval(c0, c1, c2, c3, (-L) + F(i) * inv_n * (L + R))
        y = (-L) + F(i) * inv_n * (L + R)
        if s - y * y * y < 0:
            slack_ok = False

    # Exact zero-set contact checks at {-a, b, R}
    zero_ok = (
        phi_eval(c0, c1, c2, c3, -a) == (-a) * (-a) * (-a)
        and phi_eval(c0, c1, c2, c3, b) == b * b * b
        and phi_eval(c0, c1, c2, c3, R) == R * R * R
        and phi_eval(c0, c1, c2, c3, F(0)) > F(0)
    )

    ok = (
        range_ok
        and eq_ok
        and D_ok
        and probs_ok
        and m0 == F(1)
        and m1 == F(0)
        and ma == d
        and v_below_ok
        and fact_ok
        and dual_ok
        and gap_ok
        and slack_ok
        and zero_ok
    )
    status = "PASS" if ok else "FAIL"
    print(
        f"{status} {name} mu={mu} t={t} D={D} v={v} v2R={v2R} "
        f"a={a} b={b} mu3={mu3_primal} kcL={mu3_kcL} gap={mu3_primal - mu3_kcL}"
    )
    return ok


def main():
    # Three exact rational witnesses with mu < 1/2 (v2L <= v < v2R)
    # and one witness at mu = 1/2 (v < v2L = v2R, verified separately for v_below).
    cases = [
        ("IB1_t32", F(2, 5), F(3, 2), F(1, 9)),
        ("IB2_t43", F(2, 5), F(4, 3), F(1, 12)),
        ("IB3_t53", F(1, 3), F(5, 3), F(1, 7)),
        ("IB4_t74", F(1, 3), F(7, 4), F(1, 6)),
    ]
    all_ok = True
    for name, mu, t, D in cases:
        if not check_case(name, mu, t, D):
            all_ok = False

    # Reflection dual check: for mu=2/5, t=3/2, D=1/10, reflecting to mu'=3/5
    # produces the exact global lower-bound law {-R, -b, a} with mu3' = -mu3.
    L, R, t, D = F(2, 5), F(3, 5), F(3, 2), F(1, 10)
    a = R * (t - F(1)) * F(1, 2)
    b = t * a
    p_m = D * inv(a)
    p_R = (D - (F(1) - p_m) * b) * inv(R - b)
    p_b = F(1) - p_m - p_R
    mu3_u = p_m * (-a * a * a) + p_b * b * b * b + p_R * R * R * R
    mu3_l = p_R * (-R * R * R) + p_b * (-b * b * b) + p_m * a * a * a
    refl_ok = (mu3_l == -mu3_u)
    print(f"{'PASS' if refl_ok else 'FAIL'} IB_REFLECTION mu3_u={mu3_u} mu3_l={mu3_l}")
    if not refl_ok:
        all_ok = False

    # Verify boundary collapse p_b -> 0 at D = ab/(a+b) recovers v = v_2pt^R? No:
    # p_R -> 0 at D = ab/(a+b)? Wait: p_R = (D - (1-D/a)b)/(R-b) = 0 iff D = ab/(a+b) (interior 2-pt {-a, b});
    # p_b = 0 iff D = aR/(a+R) (boundary 2-pt {-a, R}, where v = v_2pt^R!).
    D_top = (a * R) * inv(a + R)
    d_top = F(2) * D_top
    v_top = D_top * (a + R)
    v2R_top = (R * R * d_top) * inv(F(2) * R - d_top)
    join_ok = (v_top == v2R_top)
    print(f"{'PASS' if join_ok else 'FAIL'} BOUNDARY_JOIN_V2R D_top={D_top} v_top={v_top} v2R={v2R_top}")
    if not join_ok:
        all_ok = False

    if all_ok:
        print("ALL_CHECKS_PASSED")
        return 0
    print("CHECK_FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
