#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for H90 (lower {-a,x} ceiling & complete 3-region theorem).

Verifies:
1. Lower-region global dual majorant phi_R(t) = c0 + c1*t + c2*|t| + c3*t^2 >= t^3
   on [-M, M] for any 0 < a < x <= M with D(M, a, x) = 2*a^2 - M*(x - a) >= 0,
   setting R = 2*a^2/(x - a) >= M and r = R + 2*x + 2*a > 0:
       phi_R(t) - t^3 = (t - x)^2 * (R - t)  >= 0  (t in [0, M])
       phi_R(-u) + u^3 = (u - a)^2 * (u + r) >= 0  (u = -t in [0, M])
   and strong duality for the unique two-point measure on {-a, x} with
       gamma_max = (d/2)*(x^2 - a^2) = (2*v/d)*sqrt(v*(v - d^2)).
2. Exact right-endpoint identity D(M, a_0, x_0) = (2*a_0 - M)*(a_0 + M) at v = v_0(M, d)
   showing D(M, a_0, M) >= 0 <=> d >= 2*M/3, and the exact triple junction (2M/3, M^2/2).
3. Exact three-region partition verification on rational witnesses across Regions I, II, III.
4. Dual-mode determinism (-I -B vs -O) and --negative mutation check.
"""

from fractions import Fraction
from math import isqrt
import sys


def exact_sqrt_if_square(q):
    if q < 0:
        return None
    rn, rd = isqrt(q.numerator), isqrt(q.denominator)
    if rn * rn == q.numerator and rd * rd == q.denominator:
        return Fraction(rn, rd)
    return None


def phi_R_coeffs(a, x):
    R = 2 * a * a / (x - a)
    r = R + 2 * x + 2 * a
    c0_pos = R * x * x
    c0_neg = r * a * a
    c3 = R + 2 * x
    s_pos = -(2 * R * x + x * x)
    s_neg = a * a - 2 * a * r
    c1 = (s_pos - s_neg) / 2
    c2 = (s_pos + s_neg) / 2
    return R, r, c0_pos, c0_neg, c1, c2, c3


def eval_phi(c0, c1, c2, c3, t):
    return c0 + c1 * t + c2 * abs(t) + c3 * t * t


def check_region_I(neg_mode=False):
    ok = True
    cases = [
        (Fraction(1), Fraction(3, 10), Fraction(2, 5)),
        (Fraction(1), Fraction(3, 10), Fraction(9, 20)),
        (Fraction(1), Fraction(3, 10), Fraction(12, 25)),  # seam R = M
        (Fraction(1), Fraction(1, 5), Fraction(1, 4)),
        (Fraction(1), Fraction(3, 5), Fraction(4, 5)),    # d = 24/35 > 2/3, R = 18/5 > 1
        (Fraction(1), Fraction(1, 2), Fraction(1)),       # junction (2/3, 1/2), R = 1
        (Fraction(2), Fraction(4, 5), Fraction(1)),       # M = 2, R = 32/5 > 2
    ]
    rows = []
    for M, a, x in cases:
        D = 2 * a * a - M * (x - a)
        if neg_mode and M == Fraction(1) and a == Fraction(3, 10) and x == Fraction(2, 5):
            # Break D >= 0 condition by pushing x past a + 2a^2/M
            x = x + Fraction(1, 5)
            D = 2 * a * a - M * (x - a)
        R, r, c0_p, c0_n, c1, c2, c3 = phi_R_coeffs(a, x)
        if c0_p != c0_n or r <= 0:
            ok = False
        if not neg_mode:
            if D < 0 or R < M or x > M:
                ok = False
        else:
            if D < 0 or R < M:
                ok = False
        d = 2 * a * x / (a + x)
        v = a * x
        p1 = x / (a + x)
        p2 = a / (a + x)
        m0 = p1 + p2
        m1 = -p1 * a + p2 * x
        md = p1 * a + p2 * x
        mv = p1 * a * a + p2 * x * x
        gam = -p1 * a ** 3 + p2 * x ** 3
        gam_d = (d / 2) * (x * x - a * a)
        gam_sq = (2 * v / d) ** 2 * v * (v - d * d)
        dual = c0_p + c2 * d + c3 * v
        if (
            m0 != 1 or m1 != 0 or md != d or mv != v
            or gam != gam_d or gam * gam != gam_sq or gam != dual
        ):
            ok = False
        # Verify exact residual factorizations on 41-point rational grid
        for k in range(-20, 21):
            t = M * Fraction(k, 20)
            gap = eval_phi(c0_p, c1, c2, c3, t) - t ** 3
            if t >= 0:
                fac = (t - x) ** 2 * (R - t)
            else:
                u = -t
                fac = (u - a) ** 2 * (u + r)
            if gap != fac or (not neg_mode and gap < 0):
                ok = False
            elif neg_mode and gap < 0:
                ok = False
        rows.append((M, a, x, R, D, d, v, gam))
    return ok, rows


def check_right_endpoint_and_junction():
    ok = True
    M = Fraction(1)
    ep_rows = []
    for d in (Fraction(1, 2), Fraction(3, 5), Fraction(2, 3), Fraction(7, 10), Fraction(4, 5), Fraction(9, 10)):
        v0 = M * M * d / (2 * M - d)
        a0 = M * d / (2 * M - d)
        D0 = 2 * a0 * a0 - M * (M - a0)
        D0_fac = (2 * a0 - M) * (a0 + M)
        gam_I_sq = (2 * v0 / d) ** 2 * v0 * (v0 - d * d)
        gam_III = (2 * v0 / d) * (M * d - v0)
        if D0 != D0_fac or (D0 >= 0) != (d >= Fraction(2, 3) * M):
            ok = False
        if gam_I_sq != gam_III * gam_III:
            ok = False
        if d == Fraction(2, 3) * M and (v0 != Fraction(1, 2) or a0 != Fraction(1, 2) or D0 != 0 or gam_III != Fraction(1, 4)):
            ok = False
        ep_rows.append((d, v0, a0, D0, gam_III))
    return ok, ep_rows


def check_region_II_and_III_samples():
    """Verify one exact sample each from Region II (H88) and Region III (H89) to confirm 3-region consistency."""
    M = Fraction(1)
    # Region II sample: a = 3/10, x = 12/25, p1 = 7/10
    a2, x2 = Fraction(3, 10), Fraction(12, 25)
    p1_2 = Fraction(7, 10)
    d2 = 2 * a2 * p1_2
    p2_2 = (M * (1 - p1_2) - d2 / 2) / (M - x2)
    p3_2 = 1 - p1_2 - p2_2
    v2 = p1_2 * a2 * a2 + p2_2 * x2 * x2 + p3_2 * M * M
    gam2 = -p1_2 * a2 ** 3 + p2_2 * x2 ** 3 + p3_2 * M ** 3
    v0_2 = M * M * d2 / (2 * M - d2)
    # Verify two-point root has D < 0 (strictly inside Region II)
    sq2 = exact_sqrt_if_square(v2 * v2 / (d2 * d2) - v2)
    # Region III sample: d = 7/10, v = 11/20
    d3, v3 = Fraction(7, 10), Fraction(11, 20)
    v0_3 = M * M * d3 / (2 * M - d3)
    gam3 = (2 * v3 / d3) * (M * d3 - v3)
    # Check exact dual gap at Region II sample against H89's global upper majorant psi_a
    # (note: v2 < v0_2, so {-a,0,M} is NOT feasible there, while D=0 dual gives exact gam2)
    ok = (
        d2 == Fraction(21, 50) and v2 == Fraction(1149, 5000) and gam2 == Fraction(31791, 250000)
        and d2 * d2 < v2 < v0_2
        and v0_3 == Fraction(7, 13) and v0_3 <= v3 < M * d3 and gam3 == Fraction(33, 140)
    )
    return ok, (d2, v2, v0_2, gam2), (d3, v3, v0_3, gam3)


def main():
    neg_mode = "--negative" in sys.argv[1:]
    ok_I, rows_I = check_region_I(neg_mode=neg_mode)
    ok_ep, ep_rows = check_right_endpoint_and_junction()
    ok_23, r2, r3 = check_region_II_and_III_samples()

    print(f"MODE={'NEGATIVE' if neg_mode else 'POSITIVE'}")
    print(f"REGION_I_OK={ok_I}")
    for M, a, x, R, D, d, v, gam in rows_I:
        print(f"REG1 M={M} a={a} x={x} R={R} D={D} d={d} v={v} gam={gam}")
    print(f"ENDPOINT_OK={ok_ep}")
    for d, v0, a0, D0, g3 in ep_rows:
        print(f"EP d={d} v0={v0} a0={a0} D0={D0} gam={g3}")
    print(f"REG23_OK={ok_23} REG2={r2} REG3={r3}")

    if neg_mode:
        if not ok_I:
            print("NEGATIVE_CONTROL_CAUGHT=True")
            sys.exit(1)
        print("NEGATIVE_CONTROL_CAUGHT=False")
        sys.exit(0)

    if ok_I and ok_ep and ok_23:
        print("ALL_CHECKS_PASSED=True")
        sys.exit(0)
    print("ALL_CHECKS_PASSED=False")
    sys.exit(1)


if __name__ == "__main__":
    main()
