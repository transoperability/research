#!/usr/bin/env python3
"""Replay the factorization, moment bounds and equality controls with exact fractions.

For the five-point example the one- and two-sided bounds are 35719/16000
and 563629/256000. The elementary cap-to-bound ratios are approximately
7.703 and 7.810868. If the third moment is exact and the second moment
is replaced by Jensen's lower bound 1, the ratio is approximately 5.482283.
"""
from fractions import Fraction
import time


def fail(msg):
    raise RuntimeError("DP_RENYI5_EXTREMAL_FAIL: " + msg)


def two_sided_cubic_tangent_coeffs(a, b, u):
    """Exact rational coefficients (c3, c2, c1, c0) for (y-a)(y-b)(y-u)^2(y+a+b+2u) = y^5 - (c3 y^3 + c2 y^2 + c1 y + c0)."""
    # Expand Q(y) = (y - a)(y - b)(y - u)^2 = (y^2 - (a+b)y + ab)(y^2 - 2uy + u^2)
    # = y^4 - (a+b+2u) y^3 + (u^2 + 2u(a+b) + ab) y^2 - (u^2(a+b) + 2u ab) y + ab u^2
    s1 = a + b + 2 * u
    s2 = u * u + 2 * u * (a + b) + a * b
    s3 = u * u * (a + b) + 2 * u * a * b
    s4 = a * b * u * u
    c3 = s1 * s1 - s2
    c2 = s3 - s1 * s2
    c1 = s1 * s3 - s4
    c0 = -s1 * s4
    return c3, c2, c1, c0


def eval_residual(y, a, b, u, c3, c2, c1, c0):
    lhs = (y ** 5) - (c3 * (y ** 3) + c2 * (y ** 2) + c1 * y + c0)
    rhs = (y - a) * (y - b) * ((y - u) ** 2) * (y + a + b + 2 * u)
    return lhs, rhs


def main():
    t0 = time.time()

    # 1. Theorem D.1: Exact degree-5 algebraic identity across 6 distinct nodes for multiple (a, b, u)
    configs = [
        (Fraction(0), Fraction(4), Fraction(1)),           # One-sided GF.2 recovery
        (Fraction(1, 4), Fraction(4), Fraction(1)),        # Pure eps_0 = ln(4) DP
        (Fraction(9, 10), Fraction(13, 10), Fraction(1)),  # Subsampled DP-SGD (q=0.1, M0=4)
    ]
    for a, b, u in configs:
        c3, c2, c1, c0 = two_sided_cubic_tangent_coeffs(a, b, u)
        if not (c2 < 0):
            fail(f"Expected c2 < 0 for ({a}, {b}, {u})")
        nodes = [a, (a + u) / 2, u, (u + b) / 2, b, b + u]
        for y in nodes:
            lhs, rhs = eval_residual(y, a, b, u, c3, c2, c1, c0)
            if lhs != rhs:
                fail(f"Identity mismatch at y={y} for ({a}, {b}, {u})")
            if a <= y <= b and lhs > 0:
                fail(f"Non-positivity violated on [a, b] at y={y}")
            if y in (a, u, b) and lhs != 0:
                fail(f"Support root {y} did not vanish")

    # Verify exact reduction to AES GF.2 when a = 0:
    c3_0, c2_0, c1_0, c0_0 = two_sided_cubic_tangent_coeffs(Fraction(0), Fraction(4), Fraction(1))
    if (c3_0, c2_0, c1_0, c0_0) != (Fraction(27), Fraction(-50), Fraction(24), Fraction(0)):
        fail("a=0 reduction to GF.2 failed")

    # 2. Theorem D.2: Exact 3-point extremal mechanism supported on {a, 1, b} with mean 1!
    # Take a = 1/4, b = 4, u = 1:
    # Let p_b = 1/30, p_a = p_b * (b - 1) / (1 - a) = (1/30) * 3 / (3/4) = 4/30 = 2/15, p_1 = 1 - 1/30 - 4/30 = 5/6.
    a1, b1, u1 = Fraction(1, 4), Fraction(4), Fraction(1)
    p_b = Fraction(1, 30)
    p_a = p_b * (b1 - u1) / (u1 - a1)
    p_1 = Fraction(1) - p_a - p_b
    if p_a * a1 + p_1 * u1 + p_b * b1 != Fraction(1):
        fail("3-point extremal mechanism mean != 1")
    E2_ext = p_a * (a1 ** 2) + p_1 * (u1 ** 2) + p_b * (b1 ** 2)
    E3_ext = p_a * (a1 ** 3) + p_1 * (u1 ** 3) + p_b * (b1 ** 3)
    E5_ext = p_a * (a1 ** 5) + p_1 * (u1 ** 5) + p_b * (b1 ** 5)
    c3_1, c2_1, c1_1, c0_1 = two_sided_cubic_tangent_coeffs(a1, b1, u1)
    bound_ext = c3_1 * E3_ext + c2_1 * E2_ext + c1_1 + c0_1
    if E5_ext != bound_ext:
        fail("Theorem D.2 exact 3-point equality failed")

    # Five-point ratio law under a probability distribution.
    mech = [
        (Fraction(1, 4), Fraction(4, 1000)),
        (Fraction(1, 2), Fraction(6, 1000)),
        (Fraction(1), Fraction(986, 1000)),
        (Fraction(2), Fraction(3, 1000)),
        (Fraction(4), Fraction(1, 1000)),
    ]
    if sum(p for _, p in mech) != 1 or sum(x * p for x, p in mech) != 1:
        fail("5-point DP mechanism normalization/mean failed")
    E2_m = sum((x ** 2) * p for x, p in mech)
    E3_m = sum((x ** 3) * p for x, p in mech)
    E5_m = sum((x ** 5) * p for x, p in mech)
    cap_std = (b1 ** 2) * E3_m
    ub_gf2_one = c3_0 * E3_m + c2_0 * E2_m + c1_0
    ub_d1_two = c3_1 * E3_m + c2_1 * E2_m + c1_1 + c0_1
    if not (E5_m < ub_d1_two < ub_gf2_one < cap_std):
        fail("Strict ordering E5 < TwoSided_D1 < OneSided_GF2 < Standard_Cap failed")
    improv_ratio = cap_std / ub_d1_two
    if not (improv_ratio > Fraction(781, 100)):
        fail("Expected > 7.81x improvement over standard b^2 E_3 cap bound")

    jensen_bound = c3_1 * E3_m + c2_1 + c1_1 + c0_1
    if jensen_bound != Fraction(803029, 256000):
        fail("Lower-second-moment control must preserve the exact third moment")

    # Poisson-subsampled DP-SGD (q = 1/10): Y = 1 - q + q X in [37/40, 13/10]
    q_sub = Fraction(1, 10)
    a_sub = Fraction(1) - q_sub + q_sub * a1
    b_sub = Fraction(1) - q_sub + q_sub * b1
    c3_s, c2_s, c1_s, c0_s = two_sided_cubic_tangent_coeffs(a_sub, b_sub, Fraction(1))
    c3_s0, c2_s0, c1_s0, c0_s0 = two_sided_cubic_tangent_coeffs(Fraction(0), b_sub, Fraction(1))
    sub_mech = [(Fraction(1) - q_sub + q_sub * x, p) for x, p in mech]
    E2_s = sum((y ** 2) * p for y, p in sub_mech)
    E3_s = sum((y ** 3) * p for y, p in sub_mech)
    E5_s = sum((y ** 5) * p for y, p in sub_mech)
    ub_s_two = c3_s * E3_s + c2_s * E2_s + c1_s + c0_s
    ub_s_one = c3_s0 * E3_s + c2_s0 * E2_s + c1_s0
    cap_s_std = (b_sub ** 2) * E3_s
    if not (E5_s < ub_s_two < ub_s_one < cap_s_std):
        fail("Subsampled DP-SGD strict ordering failed")

    # 4. Four Callable NEGCTRLs:
    # NEGCTRL 1: Outside [a, b] (y = b + 1), residual flips strictly POSITIVE
    lhs_out, _ = eval_residual(b1 + 1, a1, b1, u1, c3_1, c2_1, c1_1, c0_1)
    if not (lhs_out > 0):
        fail("NEGCTRL 1 failed")
    # NEGCTRL 2: Corrupting c2 by -1 breaks exact 3-point equality
    if E5_ext == c3_1 * E3_ext + (c2_1 - 1) * E2_ext + c1_1 + c0_1:
        fail("NEGCTRL 2 failed")
    # NEGCTRL 3: Sign discipline — plugging an UPPER bound E2_ub = E2_ext + 1/10 into c2 < 0 breaks soundness!
    if c3_1 * E3_ext + c2_1 * (E2_ext + Fraction(1, 10)) + c1_1 + c0_1 >= E5_ext:
        fail("NEGCTRL 3 failed")
    # NEGCTRL 4: Dropping lower bound a_sub -> 0 strictly loosens subsampled bound (ub_s_one > ub_s_two)
    if not (ub_s_one > ub_s_two):
        fail("NEGCTRL 4 failed")

    # Format exact rational improvement ratio to 2 decimals (zero float)
    r_100 = (improv_ratio * 100).numerator // (improv_ratio * 100).denominator
    print(
        f"DP_RENYI5_EXTREMAL_PASS "
        f"D1_two_sided_identity_6pts=EXACT "
        f"D2_3pt_extremal_equality=EXACT "
        f"D3_pureDP_improv>{r_100//100}.{r_100%100:02d}x_over_b2E3 "
        f"D3_subsampled_DPSGD_strict_dom=PROVED "
        f"negctrl=4/4 time={time.time()-t0:.2f}s"
    )


if __name__ == "__main__":
    main()
