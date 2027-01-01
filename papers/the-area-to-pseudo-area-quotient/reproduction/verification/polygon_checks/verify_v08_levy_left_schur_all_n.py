#!/usr/bin/env python3
"""Exact finite checks for the cyclic-polygon area quotient."""

import math
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def q_complex_mul(z1, z2):
    """Exact multiplication in Q[i]."""
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def q_complex_prod_tan(ts):
    """Return (X, Y) in Q^2 for prod_{t in ts} (1 + i*t)."""
    re, im = Fraction(1), Fraction(0)
    for t in ts:
        re, im = q_complex_mul((re, im), (Fraction(1), Fraction(t)))
    return re, im


def build_cyclic_from_prefix(prefix_ts):
    """
    Given t_1..t_{n-1} > 0 with X, Y > 0 in prod(1 + i*t_k) = X + i*Y,
    complete with t_n = X / Y > 0 so sum alpha_tilde_k = pi identically.
    Returns dict with ts, sides, apothems, L, A, P2, phi2.
    """
    ts = [Fraction(t) for t in prefix_ts]
    for t in ts:
        if t <= 0:
            fail("Non-positive half-tangent")
    X, Y = q_complex_prod_tan(ts)
    if X <= 0 or Y <= 0:
        fail("Prefix half-angles must sum strictly below pi/2")
    tn = X / Y
    ts.append(tn)
    # Verify prod_{k=1}^n (1 + i*t_k) has zero real part and positive imag part
    Xf, Yf = q_complex_prod_tan(ts)
    if Xf != 0 or Yf <= 0:
        fail("Closure condition sum alpha_tilde = pi failed")

    # On circle 2R = 1: a_k = 2t/(1+t^2), h_k = (1-t^2)/(2(1+t^2))
    sides = [Fraction(2) * t / (1 + t * t) for t in ts]
    apothems = [(1 - t * t) / (2 * (1 + t * t)) for t in ts]
    L = sum(sides)
    for a in sides:
        if 2 * a >= L:
            fail("Polygon feasibility violated")
    A = sum(a * h for a, h in zip(sides, apothems)) / 2
    if A <= 0:
        fail("Non-positive cyclic area")
    p_prod = Fraction(1)
    for a in sides:
        p_prod *= (1 - 2 * a / L)
    P2 = (L**4) * p_prod / 16
    if P2 <= 0:
        fail("Non-positive P^2")
    return {
        "ts": ts,
        "sides": sides,
        "apothems": apothems,
        "L": L,
        "A": A,
        "P2": P2,
        "phi2": (A * A) / P2,
    }


def eval_F_exact(t_list):
    """
    Exact Q evaluation of F(theta_1..theta_m) = sum sin(2*theta_k) + 2*sin(Theta) - 2*cot(Theta/2)*(sum sin(theta_k))^2
    using t_k = tan(theta_k / 2). Requires prod(1 + i*t_k) = U + i*V with V > 0 (so Theta in (0, 2*pi);
    here theta_1..theta_m sum to Theta in (0, pi), i.e., U > 0 and V > 0).
    """
    U, V = q_complex_prod_tan(t_list)
    if U <= 0 or V <= 0:
        fail("Remainder angle sum Theta not in (0, pi)")
    cot_half = U / V
    sin_Th = (2 * cot_half) / (1 + cot_half * cot_half)
    S = sum(Fraction(2) * t / (1 + t * t) for t in t_list)
    T = sum(Fraction(4) * t * (1 - t * t) / ((1 + t * t) ** 2) for t in t_list)
    return T + 2 * sin_Th - 2 * cot_half * S * S


def cos_sin_pi_over_n_bounds(n, terms=4):
    """
    Exact rational Taylor upper/lower enclosures for pi, cos(pi/n), sin(pi/n), and tan(pi/n)
    using Machin's formula pi/4 = 4*arctan(1/5) - arctan(1/239).
    Returns exact Fraction lower/upper pairs for tan^2(pi/n) and (phi_n^0)^2.
    """
    # Exact alternating series for arctan(x) with 0 < x <= 1/5: error bounded by next term
    def atan_bounds(x, k_terms):
        x = Fraction(x)
        s_lo = Fraction(0)
        s_hi = Fraction(0)
        # Choose even number of positive/negative pairs so partial sums bracket arctan(x)
        total = Fraction(0)
        p = x
        x2 = x * x
        for k in range(2 * k_terms):
            term = p / (2 * k + 1)
            if k % 2 == 0:
                total += term
            else:
                total -= term
            p *= x2
        # After 2*k_terms terms (last term subtracted, index 2*k_terms is positive),
        # true value > total and < total + p / (2*(2*k_terms)+1)
        return total, total + p / (4 * k_terms + 1)

    a5_lo, a5_hi = atan_bounds(Fraction(1, 5), terms)
    a239_lo, a239_hi = atan_bounds(Fraction(1, 239), terms)
    pi_lo = 4 * (4 * a5_lo - a239_hi)
    pi_hi = 4 * (4 * a5_hi - a239_lo)

    def cos_sin_bounds(x_lo, x_hi, k_terms):
        # For 0 < x < pi/2, cos decreases and sin increases; evaluate Taylor at endpoints
        def cos_pt(x):
            # Alternating series, evaluate 2*k_terms terms (last subtracted) -> lower bound;
            # add next positive term -> upper bound
            tot = Fraction(0)
            term = Fraction(1)
            for k in range(2 * k_terms):
                if k % 2 == 0:
                    tot += term
                else:
                    tot -= term
                term = term * x * x / ((2 * k + 1) * (2 * k + 2))
            return tot, tot + term

        def sin_pt(x):
            tot = Fraction(0)
            term = x
            for k in range(2 * k_terms):
                if k % 2 == 0:
                    tot += term
                else:
                    tot -= term
                term = term * x * x / ((2 * k + 2) * (2 * k + 3))
            return tot, tot + term

        _, c_hi = cos_pt(x_lo)
        c_lo, _ = cos_pt(x_hi)
        s_lo, _ = sin_pt(x_lo)
        _, s_hi = sin_pt(x_hi)
        return c_lo, c_hi, s_lo, s_hi

    c_lo, c_hi, s_lo, s_hi = cos_sin_bounds(pi_lo / n, pi_hi / n, 8)
    tan_lo = s_lo / c_hi
    tan_hi = s_hi / c_lo
    # phi_n^0 = 1 / (n * tan(pi/n) * (1 - 2/n)^(n/2)) => (phi_n^0)^2 = 1 / (n^2 * tan^2(pi/n) * (1 - 2/n)^n)
    base = Fraction(n - 2, n) ** n
    phi0_sq_lo = Fraction(1) / (n * n * tan_hi * tan_hi * base)
    phi0_sq_hi = Fraction(1) / (n * n * tan_lo * tan_lo * base)
    return phi0_sq_lo, phi0_sq_hi


def verify_v08_schur_and_levy_left():
    print("=== [1] Theorem V08-A1: Exact Q Unified Gradient Identity & n=4 Vanishing ===")
    # Test n=4 across center-inside, center-on-edge (t_1=1), and center-outside (t_1 > 1)
    n4_cases = [
        ("inside_rect", [Fraction(1, 2), Fraction(1, 3), Fraction(1, 2)]),
        ("inside_skew", [Fraction(1, 4), Fraction(2, 5), Fraction(3, 7)]),
        ("on_diameter", [Fraction(1, 1), Fraction(1, 4), Fraction(1, 5)]),
        ("outside_obtuse", [Fraction(6, 5), Fraction(1, 7), Fraction(1, 8)]),
    ]
    for label, pref in n4_cases:
        poly = build_cyclic_from_prefix(pref)
        if poly["phi2"] != 1:
            fail("Brahmagupta phi_4^2 != 1 on " + label)
        sides = poly["sides"]
        hs = poly["apothems"]
        L = poly["L"]
        A2 = 2 * poly["A"]
        for i in range(4):
            for j in range(i + 1, 4):
                rem = [poly["ts"][k] for k in range(4) if k not in (i, j)]
                Fval = eval_F_exact(rem)
                if Fval != 0:
                    fail("F(theta_1, theta_2) != 0 on n=4 " + label)
                delta = (sides[i] - sides[j]) * A2 - (L - 2 * sides[i]) * (L - 2 * sides[j]) * (hs[j] - hs[i])
                if delta != 0:
                    fail("Delta_4 != 0 on " + label)
                if delta != (sides[i] - sides[j]) * Fval / 4:
                    fail("Unified identity mismatch on n=4")
    print("  PASS: All 4 regimes (inside/skew/diameter/outside) at n=4 give phi_4^2=1, F=0, Delta_4=0.")

    print("\n=== [2] Theorem V08-A1 & V08-A2: Exact Identity & Merge Positivity for n=5..10 ===")
    test_polygons = [
        ("n5_inside", [Fraction(1, 5), Fraction(1, 4), Fraction(2, 7), Fraction(1, 3)]),
        ("n5_diameter", [Fraction(1, 1), Fraction(1, 6), Fraction(1, 5), Fraction(1, 7)]),
        ("n5_outside", [Fraction(7, 5), Fraction(1, 8), Fraction(1, 9), Fraction(1, 10)]),
        ("n5_near_reg", [Fraction(1, 6), Fraction(1, 6), Fraction(1, 6), Fraction(1, 7)]),
        ("n6_inside", [Fraction(1, 7), Fraction(1, 6), Fraction(1, 5), Fraction(1, 4), Fraction(2, 9)]),
        ("n6_outside", [Fraction(8, 5), Fraction(1, 10), Fraction(1, 11), Fraction(1, 12), Fraction(1, 13)]),
        ("n7_skew", [Fraction(1, 3), Fraction(1, 4), Fraction(1, 8), Fraction(1, 9), Fraction(1, 10), Fraction(1, 11)]),
        ("n8_mixed", [Fraction(1, 8), Fraction(1, 7), Fraction(1, 6), Fraction(1, 5), Fraction(1, 5), Fraction(1, 9), Fraction(1, 10)]),
        ("n10_mixed", [Fraction(1, 9)] * 4 + [Fraction(1, 12)] * 5),
    ]
    checked_pairs = 0
    checked_merges = 0
    for label, pref in test_polygons:
        poly = build_cyclic_from_prefix(pref)
        n = len(poly["ts"])
        sides, hs, L, A2 = poly["sides"], poly["apothems"], poly["L"], 2 * poly["A"]
        for i in range(n):
            for j in range(i + 1, n):
                rem = [poly["ts"][k] for k in range(n) if k not in (i, j)]
                Fval = eval_F_exact(rem)
                if Fval <= 0:
                    fail("F <= 0 on n=" + str(n) + " " + label)
                delta = (sides[i] - sides[j]) * A2 - (L - 2 * sides[i]) * (L - 2 * sides[j]) * (hs[j] - hs[i])
                if delta != (sides[i] - sides[j]) * Fval / 4:
                    fail("Exact identity Delta_n == (a_i-a_j)*F/4 failed on " + label)
                if sides[i] > sides[j] and delta <= 0:
                    fail("Schur derivative <= 0 when a_i > a_j on " + label)
                if sides[i] < sides[j] and delta >= 0:
                    fail("Schur derivative >= 0 when a_i < a_j on " + label)
                checked_pairs += 1
                # Also verify step-by-step angle-merge descent of F on this remainder tuple!
                cur = list(rem)
                prev_F = Fval
                while len(cur) > 2:
                    t1, t2 = cur[0], cur[1]
                    if t1 * t2 >= 1:
                        # Guarantee t1 + t2 < pi: pick smallest two positive angles instead
                        cur.sort()
                        t1, t2 = cur[0], cur[1]
                    if t1 * t2 >= 1:
                        fail("Smallest two angles exceed pi")
                    merged = (t1 + t2) / (1 - t1 * t2)
                    cur = [merged] + cur[2:]
                    next_F = eval_F_exact(cur)
                    if next_F >= prev_F:
                        fail("Angle merge did not strictly decrease F on " + label)
                    if len(cur) > 2 and next_F <= 0:
                        fail("Intermediate F <= 0")
                    if len(cur) == 2 and next_F != 0:
                        fail("Terminal m=2 F != 0")
                    prev_F = next_F
                    checked_merges += 1
    print("  PASS: Exact Delta_n == (a_i-a_j)*F/4 & strict sign across", checked_pairs, "pairs and",
          checked_merges, "merge steps.")

    print("\n=== [3] Theorem V08-A2 Endpoint Algebraic Derivative Identity & V08-A3 Levy Left Bound ===")
    # Check x = cos u, y = cos(Theta/2) with 0 < p < q < 1 (p = tan(u/2), q = tan(Theta/4))
    endpoint_checks = 0
    for q_den in range(3, 12):
        for q_num in range(2, q_den):
            q = Fraction(q_num, q_den)
            for p_num in range(1, q_num):
                p = Fraction(p_num, q_den)
                x = (1 - p * p) / (1 + p * p)
                y = (1 - q * q) / (1 + q * q)
                g0_prime = x * x / (y * y) - 1
                g1_prime = x * (1 + x) / (2 * y * y) - 1
                if g0_prime <= 0 or g1_prime <= g0_prime:
                    fail("Endpoint derivative positivity failed")
                endpoint_checks += 1
    print("  PASS: Endpoint derivatives g1'(Theta) > g0'(Theta) > 0 across", endpoint_checks, "exact (p,q) pairs.")

    # Verify phi_n^2 > (phi_n^0)^2_upper on all n>=5 polygons above
    phi0_bounds = {n: cos_sin_pi_over_n_bounds(n) for n in (5, 6, 7, 8, 10)}
    for label, pref in test_polygons:
        poly = build_cyclic_from_prefix(pref)
        n = len(poly["ts"])
        _, phi0_hi = phi0_bounds[n]
        if poly["phi2"] <= phi0_hi:
            fail("Cyclic phi_n^2 did not strictly exceed (phi_n^0)^2 upper bound on " + label)
    print("  PASS: All 9 non-regular cyclic polygons (n=5..10, inside/diameter/outside) satisfy phi_n^2 > (phi_n^0)^2.")

    # Positive control 1 & 2
    print("\n=== [4] Positive control 2/2 ===")
    # Positive control 1: Exact cyclic 4-gon (3, 4, 5) rectangle (sides 4/5, 3/5, 4/5, 3/5)
    rect = build_cyclic_from_prefix([Fraction(1, 2), Fraction(1, 3), Fraction(1, 2)])
    if rect["phi2"] != 1:
        fail("Positive control 1 failed")
    print("  Positive control 1 PASS: Exact rational 3-4-5 cyclic rectangle has phi_4^2 =", rect["phi2"])

    # Positive control 2: Exact value of (phi_6^0)^2 = 243/256 (tan^2(pi/6)=1/3), check enclosure and near-regular 6-gon
    exact_phi6_0_sq = Fraction(243, 256)
    lo6, hi6 = phi0_bounds[6]
    if not (lo6 < exact_phi6_0_sq < hi6):
        fail("Positive control 2 Machin enclosure missed exact 243/256")
    # Near-regular rational 6-gon (approx tan(pi/12) ~ 2679/10000)
    near_reg6 = build_cyclic_from_prefix([Fraction(2679, 10000)] * 4 + [Fraction(2680, 10000)])
    if near_reg6["phi2"] <= exact_phi6_0_sq:
        fail("Positive control 2 near-regular 6-gon violated Levy lower bound")
    print("  Positive control 2 PASS: Exact (phi_6^0)^2 = 243/256 bracketed by Machin enclosure; near-regular 6-gon exceeds it.")

    # Negative control 3/3
    print("\n=== [5] Negative control 3/3 ===")
    # Negative control 1: Non-cyclic deformation breaks Levy left bound phi_n >= phi_n^0!
    # Take rational convex non-cyclic kite/pentagon: vertices (0,0), (10,0), (10,1), (5,2), (0,1)?
    # Even simpler: squashed pentagon (0,0), (10,0), (11,1), (5,2), (-1,1) -> wait check rational side lengths!
    # Use Pythagorean 3-4-5 triangles/segments:
    # (0,0) -> (6,0) [len 6] -> (9,4) [len 5] -> (4,4) [len 5] -> (-1,4)? No, keep convex and thin!
    # P = [(0,0), (10,0), (13,4), (5,5), (-3,4)]: check side lengths & convexity!
    # (0,0)->(10,0)=10; (10,0)->(13,4)=5; (13,4)->(5,5): 8^2+1^2=65 non-int.
    # Use (0,0) -> (10,0) [10] -> (14,3) [5] -> (9,3)? Non-convex!
    # Flat convex pentagon with rational side lengths:
    # Vertices: (-12, 0), (12, 0), (15, 4), (0, 5), (-15, 4) -> wait check slopes!
    # (-15,4)->(-12,0): dx=3,dy=-4 => len=5.
    # (-12,0)->(12,0): len=24.
    # (12,0)->(15,4): dx=3,dy=4 => len=5.
    # (15,4)->(0,5): dx=-15,dy=1 => wait (12,4) vs (0,5)? Better: (15,4)->(3,9)->(-15,4)?
    # Even simpler: make height scale epsilon = 1/10 with Pythagorean (3,4,5) -> rescale y by 1, x by big int?
    # Choose Pythagorean triple (1-t^2, 2t, 1+t^2) with small t = 1/10: (99, 20, 101)!
    # Wait: t = 1/20 => (399, 40, 401) -> dy = 40, dx = 399, len = 401!
    # Vertices: V0=(-400, 0), V1=(400, 0), V2=(799, 40), V3=(0, 80)? Wait check (799,40)->(0,80): dx=-799,dy=40 => non-int!
    # Make symmetric roof with SAME t=1/20: V3=(0, 40 + 80) if V2=(798, 40) -> no, put V2=(799,40), V3=(400, 80)? Look: (799,40)->(400,80) has dx=-399, dy=40 => len=401!!
    # Check V3=(400,80) -> (-400,80) is flat horizontal top of length 800, not vertex, make 5 vertices:
    # V0=(-399, 0), V1=(399, 0), V2=(798, 40), V3=(0, 120)? Wait slope (399,0)->(798,40) is 40/399.
    # Choose roof slope smaller than 40/399 so it's strictly convex: t = 1/40 => (1599, 80, 1601) -> scale by 1/2: (1599/2, 40)... or keep int:
    # Base dy=80: slope1 = 80/1599 (too flat? No, make V0->V1 flat len 3200, V1->V2 = (1599, 80, 1601), V2->V3 = (-3199? wait t=1/80 => (6399, 160, 6401), halve dx/dy => ...)).
    # Simplest: use t1 = 1/10 -> (99, 20, 101)*40 = (3960, 800, 4040)? Wait (99,20,101) has slope 20/99; roof t2 = 1/20 -> (399, 40, 401): slope 40/399 < 20/99!!
    # Look!! Take V2 = (399 + 99, 20) = (498, 20)? Wait:
    # Let V0 = (-399, 0), V1 = (399, 0) [len 798], V2 = (498, 20) [len 101, dy=20, dx=99],
    # V3 = (0, 60) -> from V2=(498,20) to (0,60) has dx=-498,dy=40; adjust V1=(x0, 0) so dx=399 -> x0 = 498 - 99 = 399; instead set V0=(-300,0), V1=(300,0) [len 600], V2=(399, 20) [len 101, dx=99, dy=20], V3=(0, 60)! Wait from V2 to V3 we want dx = -399, dy = 40 => len = 401!!
    # Check convexity of V0=(-300,0), V1=(300,0), V2=(399,20), V3=(0,60), V4=(-399,20):
    # Slopes in CCW order: V0->V1: 0; V1->V2: 20/99 > 0; V2->V3: -40/399 (cross prod (99,20)x(-399,40) = 3960 + 7980 > 0);
    # V3->V4: (-399,-40) [len 401], cross prod (-399,40)x(-399,-40) = 31920 > 0;
    # V4->V0: (99,-20) [len 101], cross prod (-399,-40)x(99,-20) = 7980 + 3960 > 0;
    # V4->V0 to V0->V1: cross prod (99,-20)x(600,0) = 12000 > 0!
    # ALL CROSS PRODUCTS STRICTLY POSITIVE (strictly convex pentagon), ALL 5 SIDES INTEGER (600, 101, 401, 401, 101), L = 1604!
    pts_nc = [(-300, 0), (300, 0), (399, 20), (0, 60), (-399, 20)]
    sides_nc = [600, 101, 401, 401, 101]
    L_nc = sum(sides_nc)
    area2_nc = 0
    for idx_v in range(5):
        x1v, y1v = pts_nc[idx_v]
        x2v, y2v = pts_nc[(idx_v + 1) % 5]
        x3v, y3v = pts_nc[(idx_v + 2) % 5]
        cross = (x2v - x1v) * (y3v - y2v) - (y2v - y1v) * (x3v - x2v)
        if cross <= 0:
            fail("Negative control 1 pentagon not strictly convex")
        area2_nc += x1v * y2v - y1v * x2v
    A_nc = Fraction(abs(area2_nc), 2)
    p_nc = Fraction(1)
    for s_nc in sides_nc:
        p_nc *= Fraction(L_nc - 2 * s_nc, L_nc)
    P2_nc = Fraction(L_nc**4, 16) * p_nc
    phi2_nc = (A_nc * A_nc) / P2_nc
    lo5, _ = phi0_bounds[5]
    if phi2_nc >= lo5 or phi2_nc >= Fraction(1, 20) or Fraction(1, 20) >= lo5:
        fail("Negative control 1 expected non-cyclic flat pentagon to violate Levy lower bound")
    print("  Negative control 1 PASS: Strictly convex non-cyclic integer pentagon (600,101,401,401,101) has phi_5^2 =",
          phi2_nc, "< 1/20 < (phi_5^0)^2_lo (all exact Q).")

    # Negative control 2: Dropping sign flip on outside circumcenter breaks Delta_4 = 0
    poly_out = build_cyclic_from_prefix([Fraction(6, 5), Fraction(1, 7), Fraction(1, 8)])
    s_o = poly_out["sides"]
    h_wrong = [-poly_out["apothems"][0]] + poly_out["apothems"][1:]  # wrong sign on longest side!
    A2_wrong = sum(a * h for a, h in zip(s_o, h_wrong))
    delta_wrong = (s_o[0] - s_o[1]) * A2_wrong - (poly_out["L"] - 2 * s_o[0]) * (poly_out["L"] - 2 * s_o[1]) * (h_wrong[1] - h_wrong[0])
    if delta_wrong == 0:
        fail("Negative control 2 expected sign error to break Delta_4 = 0")
    print("  Negative control 2 PASS: Flipping circumcenter sign on outside n=4 breaks Delta_4 = 0 (Delta_wrong =", delta_wrong, "!= 0).")

    # Negative control 3: Side exceeding L/2 breaks P^2 > 0
    bad_sides = [Fraction(6, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)]
    bad_L = sum(bad_sides)
    bad_p = Fraction(1)
    for s_b in bad_sides:
        bad_p *= (1 - 2 * s_b / bad_L)
    if bad_p >= 0:
        fail("Negative control 3 expected P^2 < 0 when a_1 > L/2")
    print("  Negative control 3 PASS: Polygon inequality breach (a_1 = 6/10 > L/2) gives P^2 factor =", bad_p, "< 0.")

    print("\nFINITE CHECKS PASSED (Positive control 2/2, Negative control 3/3).")


if __name__ == "__main__":
    verify_v08_schur_and_levy_left()
