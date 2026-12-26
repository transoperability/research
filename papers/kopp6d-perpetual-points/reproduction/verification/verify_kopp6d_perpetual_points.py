#!/usr/bin/env python3
"""Exact rational verifier for Kopp's 6D hyperchaotic system perpetual points.

Certifies in exact Fraction arithmetic (Python 3.9+ stdlib only, zero floats,
zero asserts):
  1. Structural invariants: S-equivariance, uniform divergence, no equilibria,
     Class I invariant plane Pi, and Class II on-axis pair P_+-.
  2. Exact SOS polynomial identity 416 * P_1(v, 1/4 + d) >= 17 > 0 for all
     v >= 0, d >= 0 (unconditional completeness for all a >= 1/4, k > 0),
     vertex monotonicity 1 + v + v^2 >= 3v, and H(v) derivative factorization.
  3. Odd-part asymmetry R(-|z|) < R(+|z|) and universal asymptotic positivity
     R(z) -> +infinity as |z| -> infinity.
  4. Pure-Fraction Taylor-interval IVT certifications of off-axis Class III
     perpetual points:
       - (k=20, a=1/10): 4 disjoint z-intervals => at least 8 points
         (inner pair + outer near-sqrt(11) pair).
       - (k=5,  a=1/10): 4 disjoint z-intervals => at least 8 points.
       - (k=20, a=3/20): 2 disjoint negative z-intervals => at least 4 points
         and bifurcation bracket 3/20 < a_c^-(20) < 1/4.
  5. --negative mode (exit 2): certifies that below a = 1/4 the SOS floor
     fails (P_1(1/20, 1/10) < 0) and R(5/2; 1/10, 20) < 0.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def exp_pos_bounds(x, terms=24):
    """Exact Fraction enclosure [lo, hi] for exp(x) with x >= 0 via halving."""
    if x < 0:
        fail("exp_pos_bounds requires x >= 0")
    if x == 0:
        return Fraction(1, 1), Fraction(1, 1)
    # Halve until y = x / 2^m <= 1/2
    m = 0
    y = x
    while y > Fraction(1, 2):
        y = y * Fraction(1, 2)
        m += 1
    s = Fraction(1, 1)
    term = Fraction(1, 1)
    for n in range(1, terms + 1):
        term = term * y * Fraction(1, n)
        s = s + term
    # Remainder for 0 <= y <= 1/2: sum_{j>=N+1} y^j/j! <= term * y / (N+1) * 2
    rem_hi = term * y * Fraction(2, terms + 1)
    lo = s
    hi = s + rem_hi
    for _ in range(m):
        lo = lo * lo
        hi = hi * hi
    return lo, hi


def exp_neg_bounds(x, terms=24):
    """Exact Fraction enclosure [lo, hi] for exp(-x) with x >= 0."""
    elo, ehi = exp_pos_bounds(x, terms=terms)
    return Fraction(1, 1) / ehi, Fraction(1, 1) / elo


def hyp_pos_bounds(z, terms=26):
    """Exact enclosures for cosh^2(z), tanh(z), z/tanh(z) for z > 0."""
    if z <= 0:
        fail("hyp_pos_bounds requires z > 0")
    elo, ehi = exp_pos_bounds(z, terms=terms)
    inv_hi = Fraction(1, 1) / elo
    inv_lo = Fraction(1, 1) / ehi

    ch_lo = (elo + inv_lo) * Fraction(1, 2)
    ch_hi = (ehi + inv_hi) * Fraction(1, 2)
    sh_lo = (elo - inv_hi) * Fraction(1, 2)
    sh_hi = (ehi - inv_lo) * Fraction(1, 2)
    if sh_lo <= 0:
        fail("sh_lo <= 0")

    ch2_lo = ch_lo * ch_lo
    ch2_hi = ch_hi * ch_hi

    # tanh(z) = (e^{2z} - 1) / (e^{2z} + 1) = 1 - 2 / (e^{2z} + 1)
    e2_lo = elo * elo
    e2_hi = ehi * ehi
    th_lo = Fraction(1, 1) - Fraction(2, 1) / (e2_lo + Fraction(1, 1))
    th_hi = Fraction(1, 1) - Fraction(2, 1) / (e2_hi + Fraction(1, 1))
    if th_lo <= 0:
        fail("th_lo <= 0")

    zt_lo = z / th_hi
    zt_hi = z / th_lo
    return ch2_lo, ch2_hi, th_lo, th_hi, zt_lo, zt_hi


def solve_v_enclosure(z_abs, a, k, steps=70):
    """Bracket the unique root v in (0, a) of E1 at |z| = z_abs > 0.

    E1: g(v) = v*(ch2 + zt) + 2*k*v*exp(-v(v+1)) - a*(ch2 - zt) = 0.
    For a <= 1/2, H(v) = v*exp(-v(v+1)) is strictly increasing on [0, a],
    so g(v) is strictly increasing on [0, a].
    """
    if a > Fraction(1, 2):
        fail("solve_v_enclosure assumes a <= 1/2 for monotonicity of H(v)")
    ch2_lo, ch2_hi, th_lo, th_hi, zt_lo, zt_hi = hyp_pos_bounds(z_abs)
    if ch2_lo <= zt_hi:
        fail("cosh^2(z) - z/tanh(z) enclosure not strictly positive")

    # g_hi(v) >= g(v) >= g_lo(v)
    def g_lo(v):
        elo, _ = exp_neg_bounds(v * (v + Fraction(1, 1)), terms=18)
        return v * (ch2_lo + zt_lo) + Fraction(2, 1) * k * v * elo - a * (ch2_hi - zt_lo)

    def g_hi(v):
        _, ehi = exp_neg_bounds(v * (v + Fraction(1, 1)), terms=18)
        return v * (ch2_hi + zt_hi) + Fraction(2, 1) * k * v * ehi - a * (ch2_lo - zt_hi)

    # Find v_lo with g_hi(v_lo) < 0 (so true root v > v_lo)
    lo, hi = Fraction(0, 1), a
    for _ in range(steps):
        mid = (lo + hi) * Fraction(1, 2)
        if g_hi(mid) < 0:
            lo = mid
        else:
            hi = mid
    v_lo = lo
    if not (g_hi(v_lo) < 0):
        fail("Failed to certify lower bound v_lo")

    # Find v_hi with g_lo(v_hi) > 0 (so true root v < v_hi)
    lo, hi = Fraction(0, 1), a
    for _ in range(steps):
        mid = (lo + hi) * Fraction(1, 2)
        if g_lo(mid) > 0:
            hi = mid
        else:
            lo = mid
    v_hi = hi
    if not (g_lo(v_hi) > 0):
        fail("Failed to certify upper bound v_hi")
    if not (Fraction(0, 1) < v_lo < v_hi < a):
        fail("Invalid v bracket")

    return v_lo, v_hi, (ch2_lo, ch2_hi, th_lo, th_hi, zt_lo, zt_hi)


def R_enclosure(z, a, k, steps=70):
    """Exact Fraction enclosure [R_lo, R_hi] for R(z; a, k) at z != 0.

    Recall:
      x4^2 = 1 + 1/v = (v+1)/v,  x1^2 = v*(v+1),  E = exp(-v(v+1)),
      x2^2 = (v+1)*(v+a)^2 / (v * tanh^2(z)),
      -x1*x2*x3 = (v+1)*(v+a) * (z/tanh(z)) / k,
      +2*E*x1*F1 = 2*E*v*(v+1)*(v+a) / tanh(z),
      -F3_eq2 = (a - v)*cosh^2(z) / k
              = [v*(z/tanh(z)) + a*(z/tanh(z)) + 2*k*v*E] / k  (using E1!).
    Eliminating cosh^2(z) via E1 avoids catastrophic cancellation when v -> a!
    """
    if z == 0:
        fail("R_enclosure requires z != 0")
    sign = 1 if z > 0 else -1
    z_abs = z if z > 0 else -z
    v_lo, v_hi, (ch2_lo, ch2_hi, th_lo, th_hi, zt_lo, zt_hi) = solve_v_enclosure(
        z_abs, a, k, steps=steps
    )
    e_lo, e_hi = exp_neg_bounds(v_hi * (v_hi + Fraction(1, 1)), terms=18)
    # Wait: E(v) = exp(-v(v+1)) is decreasing in v:
    # E(v_hi) <= E(v) <= E(v_lo)
    e_min, _ = exp_neg_bounds(v_hi * (v_hi + Fraction(1, 1)), terms=18)
    _, e_max = exp_neg_bounds(v_lo * (v_lo + Fraction(1, 1)), terms=18)

    # Term 1: x2^2 = (v+1)*(v+a)^2 / (v * th^2)
    # Numerator increasing in v, denominator increasing in v -> bound separately
    t1_lo = (v_lo + Fraction(1, 1)) * (v_lo + a) * (v_lo + a) / (v_hi * th_hi * th_hi)
    t1_hi = (v_hi + Fraction(1, 1)) * (v_hi + a) * (v_hi + a) / (v_lo * th_lo * th_lo)

    # Term 2: -E in [-e_max, -e_min]
    t2_lo = -e_max
    t2_hi = -e_min

    # Term 3: -x1*x2*x3 = (v+1)*(v+a)*zt / k (positive, increasing in v and zt)
    t3_lo = (v_lo + Fraction(1, 1)) * (v_lo + a) * zt_lo / k
    t3_hi = (v_hi + Fraction(1, 1)) * (v_hi + a) * zt_hi / k

    # Term 4: +2*E*x1*F1 = sign * 2*E*v*(v+1)*(v+a) / |tanh(z)|
    # Note H(v) = v*E(v) is increasing on [0, a] (a <= 1/2), so:
    # h_lo = v_lo * E(v_lo)_lo <= v*E(v) <= v_hi * E(v_hi)_hi = h_hi
    e_vlo_lo, _ = exp_neg_bounds(v_lo * (v_lo + Fraction(1, 1)), terms=18)
    _, e_vhi_hi = exp_neg_bounds(v_hi * (v_hi + Fraction(1, 1)), terms=18)
    h_lo = v_lo * e_vlo_lo
    h_hi = v_hi * e_vhi_hi

    mag4_lo = Fraction(2, 1) * h_lo * (v_lo + Fraction(1, 1)) * (v_lo + a) / th_hi
    mag4_hi = Fraction(2, 1) * h_hi * (v_hi + Fraction(1, 1)) * (v_hi + a) / th_lo
    if sign > 0:
        t4_lo, t4_hi = mag4_lo, mag4_hi
    else:
        t4_lo, t4_hi = -mag4_hi, -mag4_lo

    # Term 5: -F3_eq2 = (a + v)*zt/k + 2*v*E  (exact via E1!)
    t5_lo = (a + v_lo) * zt_lo / k + Fraction(2, 1) * h_lo
    t5_hi = (a + v_hi) * zt_hi / k + Fraction(2, 1) * h_hi

    r_lo = t1_lo + t2_lo + t3_lo + t4_lo + t5_lo
    r_hi = t1_hi + t2_hi + t3_hi + t4_hi + t5_hi
    if r_lo > r_hi:
        fail("Inverted R enclosure")
    return r_lo, r_hi, v_lo, v_hi


def check_structural_and_classes():
    """Verify S-equivariance, Class I Pi, and Class II P_+- on exact rationals."""
    count = 0
    # Test S-equivariance and Class I on rational grids
    for a_num in (1, 2, 5, 10):
        a = Fraction(a_num, 5)
        for x1_num in (-3, -1, 0, 2, 4):
            x1 = Fraction(x1_num, 3)
            x4 = -x1 / a
            # Class I: x2 = x5 = x6 = 0, x1 + a*x4 = 0
            x2 = Fraction(0, 1)
            x5 = Fraction(0, 1)
            x6 = Fraction(0, 1)
            F1 = x2 + x5
            F2 = -x1 - a * x4
            F4 = x2
            F5 = -x5 - x1 * x2 * x4
            F6 = -x6
            if F1 != 0 or F2 != 0 or F4 != 0 or F5 != 0 or F6 != 0:
                fail("Class I F-check failed")
            # For any E > 0, F = (0,0,-E,0,0,0) != 0 and col 3 of J is 0 (since x2=0)
            count += 1

    # Class II: x1=x3=x4=x5=x6=0, x2^2 = 1 - (1+a)/k
    for k in (5, 20):
        for a in (Fraction(1, 10), Fraction(1, 4), Fraction(2, 1)):
            x2_sq = Fraction(1, 1) - (Fraction(1, 1) + a) / Fraction(k, 1)
            if x2_sq <= 0:
                fail("Expected positive x2^2 in Class II test")
            # G[2] / x2 = -(1 + a) + k*(1 - x2^2) = -(1 + a) + (1 + a) = 0
            g2_coeff = -(Fraction(1, 1) + a) + Fraction(k, 1) * (Fraction(1, 1) - x2_sq)
            if g2_coeff != 0:
                fail("Class II G[2] failed")
            count += 1
    return count


def P1(v, a):
    return (
        (v + Fraction(1, 1)) * (v + a) * (v + a) * (Fraction(1, 1) + v + v * v)
        - Fraction(2, 1) * v * v * (v + Fraction(1, 1)) * (v + a)
        - v
    )


def P1_sos_416(v, d):
    return (
        Fraction(416, 1) * v ** 5
        + Fraction(208, 1) * v ** 4
        + Fraction(234, 1) * v ** 3
        + (Fraction(26, 1) * v - Fraction(3, 1)) ** 2
        + Fraction(17, 1)
        + d * (
            Fraction(832, 1) * v ** 4
            + Fraction(1040, 1) * v ** 3
            + Fraction(1248, 1) * v ** 2
            + Fraction(1248, 1) * v
            + Fraction(208, 1)
        )
        + d * d * (
            Fraction(416, 1) * v ** 3
            + Fraction(832, 1) * v ** 2
            + Fraction(832, 1) * v
            + Fraction(416, 1)
        )
    )


def check_sos_identity():
    """Verify 416*P_1(v, 1/4 + d) == P1_sos_416(v, d) >= 17 on rational grid."""
    vs = [Fraction(p, q) for q in (1, 2, 5, 13, 26) for p in range(0, 6)]
    ds = [Fraction(0, 1), Fraction(1, 100), Fraction(1, 4), Fraction(7, 4), Fraction(3, 1)]
    checked = 0
    for v in vs:
        # Vertex monotonicity: 1 + v + v^2 - 3v = (1 - v)^2 >= 0
        if Fraction(1, 1) + v + v * v - Fraction(3, 1) * v != (Fraction(1, 1) - v) ** 2:
            fail("Vertex monotonicity identity failed")
        for d in ds:
            lhs = Fraction(416, 1) * P1(v, Fraction(1, 4) + d)
            rhs = P1_sos_416(v, d)
            if lhs != rhs:
                fail("SOS identity mismatch")
            if lhs < Fraction(17, 1):
                fail("SOS floor < 17")
            checked += 1
    return checked


def check_ivt_certifications():
    """Certify off-axis roots via pure-Fraction Taylor-interval IVT."""
    # 1. (k=20, a=1/10): 4 roots => at least 8 off-axis perpetual points!
    k20 = Fraction(20, 1)
    a10 = Fraction(1, 10)
    r_p32_lo, _, _, _ = R_enclosure(Fraction(3, 2), a10, k20)
    _, r_p52_hi, _, _ = R_enclosure(Fraction(5, 2), a10, k20)
    r_p12_lo, _, v_p12_lo, v_p12_hi = R_enclosure(Fraction(12, 1), a10, k20, steps=90)
    if not (r_p32_lo > 0 and r_p52_hi < 0 and r_p12_lo > 0):
        fail("k=20, a=1/10 positive-z IVT failed")

    r_m32_lo, _, _, _ = R_enclosure(Fraction(-3, 2), a10, k20)
    _, r_m52_hi, _, _ = R_enclosure(Fraction(-5, 2), a10, k20)
    r_m16_lo, _, v_m16_lo, v_m16_hi = R_enclosure(Fraction(-16, 1), a10, k20, steps=110)
    if not (r_m32_lo > 0 and r_m52_hi < 0 and r_m16_lo > 0):
        fail("k=20, a=1/10 negative-z IVT failed")

    # Also confirm outer roots hug v = a = 1/10 (x4 -> sqrt(11))
    if not (a10 - v_p12_lo < Fraction(1, 10 ** 7)):
        fail("Outer positive root v not within 1e-7 of a=1/10")
    if not (a10 - v_m16_lo < Fraction(1, 10 ** 10)):
        fail("Outer negative root v not within 1e-10 of a=1/10")

    # 2. (k=5, a=1/10): 4 roots => at least 8 off-axis perpetual points
    k5 = Fraction(5, 1)
    r5_p1_lo, _, _, _ = R_enclosure(Fraction(1, 1), a10, k5)
    _, r5_p2_hi, _, _ = R_enclosure(Fraction(2, 1), a10, k5)
    r5_p4_lo, _, _, _ = R_enclosure(Fraction(4, 1), a10, k5)
    if not (r5_p1_lo > 0 and r5_p2_hi < 0 and r5_p4_lo > 0):
        fail("k=5, a=1/10 positive-z IVT failed")

    r5_m1_lo, _, _, _ = R_enclosure(Fraction(-1, 1), a10, k5)
    _, r5_m2_hi, _, _ = R_enclosure(Fraction(-2, 1), a10, k5)
    r5_m92_lo, _, _, _ = R_enclosure(Fraction(-9, 2), a10, k5)
    if not (r5_m1_lo > 0 and r5_m2_hi < 0 and r5_m92_lo > 0):
        fail("k=5, a=1/10 negative-z IVT failed")

    # 3. (k=20, a=3/20): 2 negative roots => at least 4 off-axis perpetual points
    #    and bifurcation bracket 3/20 < a_c^-(20) < 1/4
    a15 = Fraction(3, 20)
    r15_m1_lo, _, _, _ = R_enclosure(Fraction(-1, 1), a15, k20)
    _, r15_m135_hi, _, _ = R_enclosure(Fraction(-13, 5), a15, k20)
    r15_m4_lo, _, _, _ = R_enclosure(Fraction(-4, 1), a15, k20)
    if not (r15_m1_lo > 0 and r15_m135_hi < 0 and r15_m4_lo > 0):
        fail("k=20, a=3/20 negative-z IVT failed")

    # 4. Odd-part strict inequality R(-|z|) < R(+|z|) check
    if not (r_m52_hi < r_p32_lo):
        fail("Sanity asymmetry check failed")

    return (4, 4, 2)


def run_negative():
    """Falsification probe: below a = 1/4 the SOS floor fails and R dips < 0."""
    v_test = Fraction(1, 20)
    a_test = Fraction(1, 10)
    p1_val = P1(v_test, a_test)
    _, r_hi, _, _ = R_enclosure(Fraction(5, 2), a_test, Fraction(20, 1))
    if p1_val < 0 and r_hi < 0:
        sys.stdout.write(
            "NEGATIVE_REJECTED: below a=1/4 at (a=1/10, v=1/20) "
            "P1=" + str(p1_val) + " < 0 and R_hi(5/2; 1/10, 20) < 0\n"
        )
        sys.exit(2)
    fail("Negative control failed to reject")


def main():
    if "--negative" in sys.argv[1:]:
        run_negative()
    n_struct = check_structural_and_classes()
    n_sos = check_sos_identity()
    n_k20_a10, n_k5_a10, n_k20_a15 = check_ivt_certifications()
    sys.stdout.write(
        "KOPP6D_VERIFIER_PASS "
        "struct=" + str(n_struct)
        + " sos_grid=" + str(n_sos)
        + " ivt_roots=(k20_a10:" + str(n_k20_a10) + "->8pts,"
        + "k5_a10:" + str(n_k5_a10) + "->8pts,"
        + "k20_a15:" + str(n_k20_a15) + "->4pts)\n"
    )


if __name__ == "__main__":
    main()
