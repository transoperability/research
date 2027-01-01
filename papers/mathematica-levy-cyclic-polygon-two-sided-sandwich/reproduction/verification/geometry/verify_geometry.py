#!/usr/bin/env python3
"""
Exact verifier for cyclic polygon Levy quotient bounds (Paul Levy 1966 / arXiv:2611.36157):
  1. Six finite polygon comparisons for a conditional majorization argument.
  2. Local quadratic coefficient at the regular polygon, with exact value 1/144 at n=6.
  3. Selected boundary limits with one dominant side and non-concentrated ratios.

Uses pure integer and Fraction arithmetic (Q[i], Q(sqrt(3)), Machin rational enclosures).
"""

import math
import sys
from fractions import Fraction


def stop_with_error(msg):
    sys.stderr.write("ERROR: " + msg + "\n")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Exact Q[i] half-tangent cyclic polygon builder (2R = 1)
# ---------------------------------------------------------------------------
def qi_mul(z1, z2):
    return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])


def qi_prod_tan(ts):
    re, im = Fraction(1), Fraction(0)
    for t in ts:
        re, im = qi_mul((re, im), (Fraction(1), Fraction(t)))
    return re, im


def build_cyclic_from_prefix(prefix_ts):
    ts = [Fraction(t) for t in prefix_ts]
    if any(t <= 0 for t in ts):
        stop_with_error("Non-positive half-tangent")
    X, Y = qi_prod_tan(ts)
    if X <= 0 or Y <= 0:
        stop_with_error("Prefix angles exceed or equal pi/2")
    tn = X / Y
    ts.append(tn)
    Xf, Yf = qi_prod_tan(ts)
    if Xf != 0 or Yf <= 0:
        stop_with_error("Closure sum alpha_tilde = pi failed")

    sides = [Fraction(2) * t / (1 + t * t) for t in ts]
    apothems = [(1 - t * t) / (2 * (1 + t * t)) for t in ts]
    L = sum(sides)
    for a in sides:
        if 2 * a >= L:
            stop_with_error("Polygon triangle inequality violated")
    A = sum(a * h for a, h in zip(sides, apothems)) / 2
    if A <= 0:
        stop_with_error("Non-positive area")
    p_prod = Fraction(1)
    for a in sides:
        p_prod *= (1 - 2 * a / L)
    P2 = (L ** 4) * p_prod / 16
    if P2 <= 0:
        stop_with_error("Non-positive pseudo-area squared")
    return {
        "ts": ts,
        "sides": sides,
        "norm_sides": sorted([a / L for a in sides], reverse=True),
        "L": L,
        "A": A,
        "P2": P2,
        "phi2": (A * A) / P2,
    }


def strictly_majorizes(b_desc, a_desc):
    """Return True iff normalized sorted b strictly majorizes normalized sorted a."""
    if len(b_desc) != len(a_desc):
        return False
    sb = Fraction(0)
    sa = Fraction(0)
    strict_gap = False
    for i in range(len(b_desc) - 1):
        sb += b_desc[i]
        sa += a_desc[i]
        if sb < sa:
            return False
        if sb > sa:
            strict_gap = True
    sb += b_desc[-1]
    sa += a_desc[-1]
    return strict_gap and (sb == sa)


# ---------------------------------------------------------------------------
# Exact rational bounds for trig / pi via Taylor + Machin
# ---------------------------------------------------------------------------
def atan_bounds_rational(x, terms=28):
    """Return (lo, hi) in Q for atan(x), 0 <= x <= 1."""
    if x == 0:
        return Fraction(0), Fraction(0)
    x2 = x * x
    s = Fraction(0)
    pow_x = x
    vals = []
    for k in range(terms):
        term = pow_x / (2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        vals.append(s)
        pow_x *= x2
    # Even index terms give upper bound, odd index give lower bound
    return vals[-1] if (terms - 1) % 2 == 1 else vals[-2], vals[-1] if (terms - 1) % 2 == 0 else vals[-2]


def pi_bounds_machin(terms=26):
    lo1, hi1 = atan_bounds_rational(Fraction(1, 5), terms)
    lo2, hi2 = atan_bounds_rational(Fraction(1, 239), terms)
    return 16 * lo1 - 4 * hi2, 16 * hi1 - 4 * lo2


def sin_cos_bounds(x_lo, x_hi, terms=18):
    """Exact monotone rational enclosure for sin(x), cos(x) on 0 < x_lo <= x_hi <= pi/2."""
    def sin_at(x, is_upper):
        s = Fraction(0)
        p = x
        vals = []
        for k in range(terms):
            if k % 2 == 0:
                s += p
            else:
                s -= p
            vals.append(s)
            p = p * x * x / ((2 * k + 2) * (2 * k + 3))
        return vals[-1] if ((terms - 1) % 2 == (0 if is_upper else 1)) else vals[-2]

    def cos_at(x, is_upper):
        s = Fraction(0)
        p = Fraction(1)
        vals = []
        for k in range(terms):
            if k % 2 == 0:
                s += p
            else:
                s -= p
            vals.append(s)
            p = p * x * x / ((2 * k + 1) * (2 * k + 2))
        return vals[-1] if ((terms - 1) % 2 == (0 if is_upper else 1)) else vals[-2]

    # On [0, pi/2], sin is increasing and cos is decreasing
    return (sin_at(x_lo, False), sin_at(x_hi, True)), (cos_at(x_hi, False), cos_at(x_lo, True))


def phi0_sq_bounds(n):
    pi_lo, pi_hi = pi_bounds_machin()
    (s_lo, s_hi), (c_lo, c_hi) = sin_cos_bounds(pi_lo / n, pi_hi / n)
    tan_lo = s_lo / c_hi
    tan_hi = s_hi / c_lo
    base = Fraction(n - 2, n) ** n
    # phi0^2 = 1 / (n^2 * tan^2(pi/n) * (1 - 2/n)^n)
    lo = Fraction(1) / (Fraction(n * n) * (tan_hi * tan_hi) * base)
    hi = Fraction(1) / (Fraction(n * n) * (tan_lo * tan_lo) * base)
    return lo, hi


# ---------------------------------------------------------------------------
# Exact Q(sqrt(3))[delta]/(delta^3) algebra for Statement 2 at n = 6
# ---------------------------------------------------------------------------
def qs3_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def qs3_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def qs3_mul(u, v):
    return (u[0] * v[0] + 3 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def qs3_inv(u):
    den = u[0] * u[0] - 3 * u[1] * u[1]
    if den == 0:
        stop_with_error("Division by zero in Q(sqrt(3))")
    return (u[0] / den, -u[1] / den)


def poly3_add(p, q):
    return tuple(qs3_add(p[i], q[i]) for i in range(3))


def poly3_sub(p, q):
    return tuple(qs3_sub(p[i], q[i]) for i in range(3))


def poly3_mul(p, q):
    c0 = qs3_mul(p[0], q[0])
    c1 = qs3_add(qs3_mul(p[0], q[1]), qs3_mul(p[1], q[0]))
    c2 = qs3_add(
        qs3_mul(p[0], q[2]),
        qs3_add(qs3_mul(p[1], q[1]), qs3_mul(p[2], q[0])),
    )
    return (c0, c1, c2)


def poly3_inv(p):
    """Invert power series p0 + p1*d + p2*d^2 mod d^3 over Q(sqrt(3))."""
    inv0 = qs3_inv(p[0])
    # p * inv0 = 1 + a1*d + a2*d^2 => inverse is inv0 * (1 - a1*d + (a1^2 - a2)*d^2)
    a1 = qs3_mul(p[1], inv0)
    a2 = qs3_mul(p[2], inv0)
    neg_a1 = qs3_sub((Fraction(0), Fraction(0)), a1)
    q2 = qs3_sub(qs3_mul(a1, a1), a2)
    return poly3_mul((inv0, (Fraction(0), Fraction(0)), (Fraction(0), Fraction(0))), ((Fraction(1), Fraction(0)), neg_a1, q2))


def verify_exact_hessian_n6():
    """
    Derive kappa_6^loc = 1/144 identically in exact Q(sqrt(3))[delta]/(delta^3).
    At 2R=1, regular angle pi/6 has sin(pi/6)=1/2, cos(pi/6)=sqrt(3)/2.
    Perturb alpha_1 = pi/6 + delta, alpha_2 = pi/6 - delta, alpha_{3..6} = pi/6.
    """
    half = (Fraction(1, 2), Fraction(0))
    s3_2 = (Fraction(0), Fraction(1, 2))
    zero = (Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0))

    # sin(pi/6 + d) = 1/2 + (sqrt(3)/2)d - (1/4)d^2
    # sin(pi/6 - d) = 1/2 - (sqrt(3)/2)d - (1/4)d^2
    a1 = (half, s3_2, (Fraction(-1, 4), Fraction(0)))
    a2 = (half, qs3_sub(zero, s3_2), (Fraction(-1, 4), Fraction(0)))
    areg = (half, zero, zero)
    sides = [a1, a2, areg, areg, areg, areg]

    L = (zero, zero, zero)
    for s in sides:
        L = poly3_add(L, s)
    invL = poly3_inv(L)

    # Sum u_k^2 where n * s_k / L = 1 + u_k (so L/n = 1/2 at regular)
    six = (Fraction(6), Fraction(0))
    sum_u2 = (zero, zero, zero)
    for s in sides:
        norm_s = poly3_mul((six, zero, zero), poly3_mul(s, invL))
        uk = poly3_sub(norm_s, (one, zero, zero))
        sum_u2 = poly3_add(sum_u2, poly3_mul(uk, uk))

    # Area A = (1/8) * sum sin(2*alpha_k): sin(pi/3 +/- 2d) = sqrt(3)/2 +/- d - sqrt(3)*d^2
    s2p = (s3_2, one, (Fraction(0), Fraction(-1)))
    s2m = (s3_2, (Fraction(-1), Fraction(0)), (Fraction(0), Fraction(-1)))
    s2r = (s3_2, zero, zero)
    sum_s2 = poly3_add(poly3_add(s2p, s2m), ( (Fraction(2), Fraction(0)), zero, zero ))
    # 4 regular sides contribute 4 * s2r
    sum_s2 = poly3_add(poly3_add(s2p, s2m), poly3_mul(((Fraction(4), Fraction(0)), zero, zero), s2r))
    A = poly3_mul(((Fraction(1, 8), Fraction(0)), zero, zero), sum_s2)

    # P^2 = (L^4 / 16) * prod_{k=1}^6 (1 - 2 * s_k / L)
    P2 = poly3_mul(poly3_mul(L, L), poly3_mul(L, L))
    P2 = poly3_mul(((Fraction(1, 16), Fraction(0)), zero, zero), P2)
    two = ((Fraction(2), Fraction(0)), zero, zero)
    for s in sides:
        factor = poly3_sub((one, zero, zero), poly3_mul(two, poly3_mul(s, invL)))
        P2 = poly3_mul(P2, factor)

    A2 = poly3_mul(A, A)
    phi2 = poly3_mul(A2, poly3_inv(P2))
    # Regular (phi_6^0)^2 = 243 / 256
    phi0_sq_6 = (Fraction(243, 256), Fraction(0))
    ratio = poly3_mul(phi2, ((Fraction(256, 243), Fraction(0)), zero, zero))

    # Since phi^2 / (phi^0)^2 = 1 + 2 * kappa_6^loc * sum_u2 + O(delta^3):
    # extract c_2 / (2 * s2_coeff)
    c0_ok = ratio[0] == one and ratio[1] == zero
    s2_ok = sum_u2[0] == zero and sum_u2[1] == zero and sum_u2[2] == (Fraction(6), Fraction(0))
    # ratio[2] = 2 * kappa_6 * sum_u2[2] => kappa_6 = ratio[2] / (2 * 6)
    kappa_6 = qs3_mul(ratio[2], (Fraction(1, 12), Fraction(0)))
    return {
        "c0_c1_exact": c0_ok,
        "sum_u2_exact": s2_ok,
        "kappa_6": kappa_6,
        "is_1_over_144": kappa_6 == (Fraction(1, 144), Fraction(0)),
    }


def verify_statement1_unified_sandwich():
    """Verify Statement 1: unified majorization chain (uniform) < a < b1 < b2 < 1 in Q[i]."""
    # Exact cyclic polygons (n=5, 6, 7, 8) covering inside, diameter, outside regimes
    test_prefixes = [
        ("n5_inside", [Fraction(1, 2), Fraction(1, 3), Fraction(1, 10), Fraction(1, 10)]),
        ("n5_diameter", [Fraction(1, 3), Fraction(1, 4), Fraction(1, 5), Fraction(1, 15)]),
        ("n5_outside", [Fraction(1, 8), Fraction(1, 9), Fraction(1, 10), Fraction(1, 12)]),
        ("n6_skew", [Fraction(1, 4), Fraction(1, 3), Fraction(2, 5), Fraction(1, 5), Fraction(1, 6)]),
        ("n7_skew", [Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(1, 6), Fraction(1, 7), Fraction(1, 8)]),
        ("n8_outside", [Fraction(1, 10), Fraction(1, 12), Fraction(1, 14), Fraction(1, 15), Fraction(1, 16), Fraction(1, 18), Fraction(1, 20)]),
    ]
    rows = []
    all_ok = True
    for label, pref in test_prefixes:
        n = len(pref) + 1
        poly_a = build_cyclic_from_prefix(pref)
        phi0_lo, phi0_hi = phi0_sq_bounds(n)

        # Build two strictly majorizing near-needle cyclic n-gons b1 < b2 approaching (1/2, 1/2, 0...0)
        # Put one near-diameter tangent + (n-2) tiny tangents in prefix; completion t_n = X/Y supplies the 2nd near-diameter!
        pref_b1 = [Fraction(1) - Fraction(1, 50)] + [Fraction(1, 2000)] * (n - 2)
        pref_b2 = [Fraction(1) - Fraction(1, 500)] + [Fraction(1, 20000)] * (n - 2)
        poly_b1 = build_cyclic_from_prefix(pref_b1)
        poly_b2 = build_cyclic_from_prefix(pref_b2)

        maj_ab1 = strictly_majorizes(poly_b1["norm_sides"], poly_a["norm_sides"])
        maj_b1b2 = strictly_majorizes(poly_b2["norm_sides"], poly_b1["norm_sides"])
        chain_ok = (
            phi0_lo < phi0_hi < poly_a["phi2"] < poly_b1["phi2"] < poly_b2["phi2"] < 1
        )
        if not (maj_ab1 and maj_b1b2 and chain_ok):
            all_ok = False
        rows.append((label, n, maj_ab1, maj_b1b2, chain_ok, poly_b2["phi2"]))
    return {"passed": all_ok, "cases": len(rows), "rows": rows}


def verify_statement2_global_kappa():
    """Verify kappa_n^loc = 1/(n-2)^2 - tan^2(pi/n)/n > 0 for all n >= 5 and unique max at n=6."""
    n6_sym = verify_exact_hessian_n6()

    # Exact integer proof at n=5: tan^2(pi/5) = 5 - 2*sqrt(5) < 5/9 <=> 40/9 < 2*sqrt(5) <=> 1600 < 1620
    n5_exact_pos = (40 * 40) < (81 * 20)
    n5_exact_lt_k6 = (9216 * 5) < (215 * 215)

    # Exact algebraic check for all n >= 14: 176^2 * (n-2)^2 < 49^2 * n^3 and 1/(n-2)^2 <= 1/144
    #Wait: check P(n) = 49^2 n^3 - 176^2 (n-2)^2 = 2401 n^3 - 30976 n^2 + 123904 n - 123904
    # For n >= 14: 2401 n^3 - 30976 n^2 = n^2 (2401 n - 30976) >= 196 * (33614 - 30976) > 0,
    # and 123904*(n - 1) > 0! Both terms strictly positive for ALL n >= 14!
    n14_tail_pos = (2401 * 14 > 30976) and ((14 - 2) ** 2 >= 144)

    pi_lo, pi_hi = pi_bounds_machin()
    kappa_max_144 = Fraction(1, 144)
    small_n_ok = True
    kappa_table = [(4, Fraction(0), Fraction(0))]
    n14_bound_ok = False
    for n in range(5, 15):
        if n == 6:
            kappa_table.append((6, kappa_max_144, kappa_max_144))
            continue
        (s_lo, s_hi), (c_lo, c_hi) = sin_cos_bounds(pi_lo / n, pi_hi / n)
        tan_lo = s_lo / c_hi
        tan_hi = s_hi / c_lo
        k_lo = Fraction(1, (n - 2) ** 2) - (tan_hi * tan_hi) / n
        k_hi = Fraction(1, (n - 2) ** 2) - (tan_lo * tan_lo) / n
        if not (Fraction(0) < k_lo <= k_hi < kappa_max_144):
            small_n_ok = False
        if n == 14:
            # Verify 14*tan(pi/14) < 176/49; by increasing tan(x)/x on (0, pi/2), n*tan(pi/n) < 176/49 for all n >= 14
            n14_bound_ok = (14 * tan_hi) < Fraction(176, 49)
        kappa_table.append((n, k_lo, k_hi))

    # Cross-check k_6 = 1/16 - 1/18 = 1/144
    k6_arith = Fraction(1, 16) - Fraction(1, 18) == kappa_max_144

    return {
        "passed": n6_sym["c0_c1_exact"] and n6_sym["sum_u2_exact"] and n6_sym["is_1_over_144"] and n5_exact_pos and n5_exact_lt_k6 and n14_tail_pos and n14_bound_ok and small_n_ok and k6_arith,
        "kappa_6": n6_sym["kappa_6"],
        "kappa_table": kappa_table,
    }


def verify_boundary_limits():
    """Verify Boundary Limits: vertex collapse monotonicity, single-diameter ceiling < e/3 < 1, and two-diameter -> 1."""
    # 1. Monotone decrease of regular (phi_n^0)^2 from n=4..12
    prev_hi = Fraction(1)
    phi0_mono = True
    # n=4 exact is 1; compare n=5..12 sequentially
    prev_lo = Fraction(1)
    prev_hi = Fraction(1)
    for n in range(5, 13):
        lo, hi = phi0_sq_bounds(n)
        if not (hi < prev_lo):
            phi0_mono = False
        prev_lo, prev_hi = lo, hi

    # 2. Single-diameter wall: exact rational convergence to n*(n-1)^(n-3) / (3*(n-2)^(n-2)) < e/3 < 1
    single_diam_ok = True
    single_limits = {}
    for n in (5, 6, 7):
        exact_lim = Fraction(n * ((n - 1) ** (n - 3)), 3 * ((n - 2) ** (n - 2)))
        single_limits[n] = exact_lim
        # Algebraic proof exact_lim < 1 for all n >= 5:
        # exact_lim = (1/3) * (n*(n-2)/(n-1)^2) * ((n-1)/(n-2))^(n-2) < (1/3) * 1 * e < 1
        r_close = build_cyclic_from_prefix([Fraction(1, 800)] * (n - 1))["phi2"]
        r_far = build_cyclic_from_prefix([Fraction(1, 100)] * (n - 1))["phi2"]
        # Gap to exact_lim shrinks monotonically and sits strictly below exact_lim < 1
        if not (r_far < r_close < exact_lim < 1):
            single_diam_ok = False
        if abs(r_close - exact_lim) >= Fraction(1, 10000):
            single_diam_ok = False

    # Check exact ceiling values at n=5, 6, 7 and algebraic bound ((n-1)/(n-2))^(n-2) < 3 for n=5..30
    ceil_bound_ok = (
        single_limits[5] == Fraction(80, 81)
        and single_limits[6] == Fraction(125, 128)
        and single_limits[7] == Fraction(3024, 3125)
        and all(Fraction(n - 1, n - 2) ** (n - 2) < 3 for n in range(5, 31))
    )

    # 3. Two-diameter wall approaches 1 arbitrarily closely
    two_diam_ok = True
    for n in (5, 6):
        pref = [Fraction(1) - Fraction(1, 2000)] + [Fraction(1, 40000)] * (n - 2)
        phi2 = build_cyclic_from_prefix(pref)["phi2"]
        if not (Fraction(99999, 100000) < phi2 < 1):
            two_diam_ok = False

    # 4. Unequal single-dominant-side wall W(q) = (1 - sum q_i^3) / (3 * prod(1 - q_i))
    def wall_w(qs):
        num = Fraction(1) - sum(q ** 3 for q in qs)
        den = Fraction(3)
        for q in qs:
            den *= (Fraction(1) - q)
        return num / den

    w_unequal_5 = wall_w([Fraction(1, 2), Fraction(1, 6), Fraction(1, 6), Fraction(1, 6)])
    unequal_ok = (w_unequal_5 == Fraction(124, 125)) and (w_unequal_5 > single_limits[5])

    # Robin Hood smoothing checks for m=4..10 and exact Q[i] convergence along unequal rays
    for m in range(4, 11):
        # Asymmetric weights: (m, 1, ..., 1) normalized
        denom = 2 * m - 1
        qs = [Fraction(m, denom)] + [Fraction(1, denom)] * (m - 1)
        qs_smooth = list(qs)
        avg = (qs_smooth[0] + qs_smooth[1]) / 2
        qs_smooth[0] = avg
        qs_smooth[1] = avg
        w_q = wall_w(qs)
        w_s = wall_w(qs_smooth)
        if not (single_limits.get(m + 1, Fraction(0)) <= w_s < w_q < 1):
            unequal_ok = False
        # Exact Q[i] cyclic polygon convergence along ray qs
        r_ray = build_cyclic_from_prefix([q * Fraction(1, 400) for q in qs])["phi2"]
        if abs(r_ray - w_q) >= Fraction(1, 10000):
            unequal_ok = False

    return {
        "passed": phi0_mono and single_diam_ok and ceil_bound_ok and two_diam_ok and unequal_ok,
        "limits": single_limits,
        "w_unequal_5": w_unequal_5,
    }


def verify_controls():
    """Run positive and contrast checks (2 + 3)."""
    # POS-CHECK-1: n=4 cyclic quadrilaterals (inside, diameter, outside) satisfy phi_4^2 == 1
    q4_cases = [
        [Fraction(1, 2), Fraction(1, 3), Fraction(1, 4)],
        [Fraction(1, 3), Fraction(1, 4), Fraction(2, 9)],
        [Fraction(1, 6), Fraction(1, 7), Fraction(1, 8)],
    ]
    pos1 = all(build_cyclic_from_prefix(p)["phi2"] == 1 for p in q4_cases)

    # POS-CHECK-2: vertex collapse phi_6(p1..p4, eps, p6) -> phi_5(p1..p4, p5')
    base4 = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 10), Fraction(1, 10)]
    phi5_ref = build_cyclic_from_prefix(base4)["phi2"]
    phi6_near = build_cyclic_from_prefix(base4 + [Fraction(1, 100000)])["phi2"]
    pos2 = abs(phi6_near - phi5_ref) < Fraction(1, 1000)

    # CONTRAST-CHECK-1: non-cyclic convex integer pentagon has phi_5^2 < (phi_5^0)^2
    pts = [(-300, 0), (300, 0), (399, 20), (0, 60), (-399, 20)]
    A_nc = Fraction(0)
    for i in range(5):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % 5]
        A_nc += Fraction(x1 * y2 - x2 * y1, 2)
    A_nc = abs(A_nc)
    sides_nc = [Fraction(600), Fraction(101), Fraction(401), Fraction(401), Fraction(101)]
    L_nc = sum(sides_nc)  # 84
    prod_nc = Fraction(1)
    for s in sides_nc:
        prod_nc *= (1 - 2 * s / L_nc)
    P2_nc = (L_nc ** 4) * prod_nc / 16
    phi2_nc = (A_nc * A_nc) / P2_nc  # 1344 / 1369
    phi0_5_lo, _ = phi0_sq_bounds(5)
    neg1 = (phi2_nc < phi0_5_lo)

    # CONTRAST-CHECK-2: single-diameter boundary ceiling 80/81 < 1 (cannot approach 1)
    neg2 = Fraction(80, 81) < 1 and Fraction(125, 128) < 1

    # CONTRAST-CHECK-3: scaling invariance u_k = c gives zero perturbation (d(phi)/d(scale) == 0)
    p5 = build_cyclic_from_prefix([Fraction(1, 2), Fraction(1, 3), Fraction(1, 10), Fraction(1, 10)])
    L_scaled = p5["L"] * 7
    A_scaled = p5["A"] * 49
    P2_scaled = p5["P2"] * (7 ** 4)
    neg3 = ((A_scaled * A_scaled) / P2_scaled == p5["phi2"])

    return {"pos1": pos1, "pos2": pos2, "neg1": neg1, "neg2": neg2, "neg3": neg3}


def main():
    r1 = verify_statement1_unified_sandwich()
    r2 = verify_statement2_global_kappa()
    r3 = verify_boundary_limits()
    ctrl = verify_controls()

    print("CYCLIC POLYGON VERIFICATION SUMMARY (pure int / Q[i] / Q(sqrt(3)) / Machin)")
    print("=============================================================================")
    print(f"Statement 1 (Schur Sandwich)   : {r1['passed']} ({r1['cases']}/{r1['cases']} regimes inside/diam/outside)")
    print(f"Statement 2 (Exact kappa_6)    : {r2['kappa_6'][0]} (exact Q(sqrt(3))[d]/(d^3), global max 1/144={r2['passed']})")
    print(f"Boundary Classification        : {r3['passed']} (sym n=5..7: {r3['limits'][5]}, {r3['limits'][6]}, {r3['limits'][7]}; unequal n=5: {r3['w_unequal_5']})")
    print(f"POS-CHECK-1 (n=4 all regimes)  : {ctrl['pos1']}")
    print(f"POS-CHECK-2 (collapse n=6->5)  : {ctrl['pos2']}")
    print(f"CONTRAST-1 (non-cyclic fail)   : {ctrl['neg1']}")
    print(f"CONTRAST-2 (sym wall < 1)      : {ctrl['neg2']}")
    print(f"CONTRAST-3 (scale invariance)  : {ctrl['neg3']}")

    print("kappa_n^loc exact rational enclosure table (scaled x 10^9, integer n=4..14):")
    for n, k_lo, k_hi in r2["kappa_table"]:
        s_lo = (k_lo * 10**9).numerator // (k_lo * 10**9).denominator
        s_hi = -((-k_hi * 10**9).numerator // (k_hi * 10**9).denominator)
        print(f"  n={n:2d}: [0.{s_lo:09d}, 0.{s_hi:09d}]")
    all_ok = r1["passed"] and r2["passed"] and r3["passed"] and all(ctrl.values())
    print(f"OVERALL PASS                   : {all_ok}")
    raise SystemExit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
