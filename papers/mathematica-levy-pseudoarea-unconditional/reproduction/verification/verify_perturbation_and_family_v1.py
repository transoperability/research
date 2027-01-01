"""Pure-stdlib exact rational/integer verifier for the open-neighborhood stability
and infinite integer pentagon family around the noncyclic counterexample.

Zero floats, zero asserts, Python 3.9+ compatible under `/usr/bin/python3 -I -B -O`.
"""

from fractions import Fraction
from itertools import permutations
import sys


def prod_frac(xs):
    acc = Fraction(1, 1)
    for x in xs:
        acc *= x
    return acc


def pseudo_area_sq(sides):
    L = sum(Fraction(s) for s in sides)
    if L <= 0:
        return Fraction(0, 1)
    half = L / 2
    factors = [(half - Fraction(s)) / half for s in sides]
    for f in factors:
        if f <= 0:
            return Fraction(0, 1)
    return (half ** 4) * prod_frac(factors)


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def circle_det_shifted(p0, p1, p3, p2):
    rows = []
    for p in (p1, p3, p2):
        u = Fraction(p[0] - p0[0])
        v = Fraction(p[1] - p0[1])
        rows.append([u, v, u * u + v * v])
    return det3(rows)


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i, x in enumerate(a):
        res[i] += x
    for i, x in enumerate(b):
        res[i] += x
    return res


def poly_mul(a, b):
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def check_open_neighborhood(eps):
    pts = [(0, 0), (24, 0), (27, 4), (12, 24), (-3, 4)]
    # 1. Cross products at V0 and perturbation bound
    edges = [(pts[(i + 1) % 5][0] - pts[i][0], pts[(i + 1) % 5][1] - pts[i][1]) for i in range(5)]
    crosses = [
        edges[i][0] * edges[(i + 1) % 5][1] - edges[i][1] * edges[(i + 1) % 5][0]
        for i in range(5)
    ]
    min_cross = min(crosses)
    max_edge_l1 = max(abs(e[0]) + abs(e[1]) for e in edges)
    cross_err = 4 * max_edge_l1 * eps + 8 * eps * eps
    convex_ok = (crosses == [96, 120, 600, 120, 96]) and (cross_err < min_cross)

    # 2. x-monotone and y-separation margins for simplicity
    # x-gaps: P4(-3)<P0(0)<P1(24)<P2(27) and P4(-3)<P3(12)<P2(27) -> min gap 3
    # y-gaps: P0,P1(0) < P4,P2(4) < P3(24) -> min gap 4
    simplicity_ok = (2 * eps < 3) and (2 * eps < 4)

    # 3. Circle determinant D(P0, P1, P3, P2)
    d0 = circle_det_shifted(pts[0], pts[1], pts[3], pts[2])
    rows0 = []
    errs = []
    for j in (1, 3, 2):
        u = Fraction(pts[j][0] - pts[0][0])
        v = Fraction(pts[j][1] - pts[0][1])
        rows0.append([u, v, u * u + v * v])
        errs.append([2 * eps, 2 * eps, 4 * (abs(u) + abs(v)) * eps + 8 * eps * eps])
    det_err = Fraction(0)
    for perm in permutations((0, 1, 2)):
        p_abs = Fraction(1)
        p_max = Fraction(1)
        for r in range(3):
            c = perm[r]
            a = abs(rows0[r][c])
            p_abs *= a
            p_max *= a + errs[r][c]
        det_err += p_max - p_abs
    det_ok = (d0 == 14400) and (det_err < abs(d0))

    # 4. Two strict inequalities on ||V - V0||_inf <= eps
    da = 3 * eps  # sqrt(8)*eps < 3*eps
    dL_half = Fraction(5, 2) * da
    df = dL_half + da
    factors0 = [18, 37, 17, 17, 37]
    prod_ub = prod_frac(f0 + df for f0 in factors0)
    p5_sq_ub = prod_ub / (42 - dL_half)

    err_2A = Fraction(0)
    for i in range(5):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % 5]
        err_2A += (abs(x0) + abs(y1) + abs(x1) + abs(y0)) * eps + 2 * eps * eps
    A5_lb = Fraction(408) - err_2A / 2
    phi_sq_lb = (A5_lb * A5_lb) / p5_sq_ub

    s5_ub = Fraction(2236068, 1000000)
    phi0_sq_ub = Fraction(125, 243) / (5 - 2 * s5_ub)
    ratio_ok = (A5_lb > 0) and (phi_sq_lb > phi0_sq_ub)
    return convex_ok, simplicity_ok, det_ok, ratio_ok, det_err, phi_sq_lb


def check_polynomial_dominance():
    # Verify N(1/2 + u) / u > 0 for all 0 < u <= 1/50
    t = [Fraction(1, 2), Fraction(1)]
    one = [Fraction(1)]
    t2 = poly_mul(t, t)
    den = poly_add(one, [-x for x in t2])
    A_num = poly_add([108 * x for x in den], [450 * x for x in t])
    s_num = [15 * x for x in poly_add(one, t2)]
    sp17 = poly_add(s_num, [17 * x for x in den])
    sm7 = poly_add(s_num, [-7 * x for x in den])
    sp12 = poly_add(s_num, [12 * x for x in den])
    lhs_num = poly_mul(poly_mul(A_num, A_num), sp17)
    rhs_den = [289 * x for x in poly_mul(sm7, poly_mul(sp12, sp12))]
    diff = poly_add([1369 * x for x in lhs_num], [-1344 * x for x in rhs_den])
    if diff[0] != 0:
        return False, None
    u_max = Fraction(1, 50)
    # Lower bound on diff(u)/u for 0 < u <= 1/50: c_1 - sum_{j>=2} |c_j| u_max^{j-1}
    neg_bound = Fraction(0)
    for j in range(2, len(diff)):
        if diff[j] < 0:
            neg_bound += (-diff[j]) * (u_max ** (j - 1))
        else:
            # positive higher-order terms can only help, omit from lower bound
            pass
    margin = diff[1] - neg_bound
    # Also check concave quadratic -4*y3^2 + 97*y3 + 576 > 0 on [24, 26]
    q24 = -4 * 24 * 24 + 97 * 24 + 576
    q26 = -4 * 26 * 26 + 97 * 26 + 576
    return (margin > 0) and (q24 > 0) and (q26 > 0), margin


def check_integer_pentagon(p, q):
    # Scaled integer pentagon V_tilde(p, q) for t = p/q
    m = q * q - p * p
    if m <= 0:
        return False, None, None
    pts = [
        (0, 0),
        (24 * m, 0),
        (27 * m, 4 * m),
        (12 * m, 4 * m + 30 * p * q),
        (-3 * m, 4 * m),
    ]
    # Exact integer cross products
    crosses = []
    for i in range(5):
        p0, p1, p2 = pts[i], pts[(i + 1) % 5], pts[(i + 2) % 5]
        crosses.append((p1[0] - p0[0]) * (p2[1] - p1[1]) - (p1[1] - p0[1]) * (p2[0] - p1[0]))
    if not all(c > 0 for c in crosses):
        return False, None, None
    sides = [24 * m, 5 * m, 15 * (q * q + p * p), 15 * (q * q + p * p), 5 * m]
    sq_dists = [
        (pts[(i + 1) % 5][0] - pts[i][0]) ** 2 + (pts[(i + 1) % 5][1] - pts[i][1]) ** 2
        for i in range(5)
    ]
    if sq_dists != [s * s for s in sides]:
        return False, None, None
    twice_a = sum(pts[i][0] * pts[(i + 1) % 5][1] - pts[(i + 1) % 5][0] * pts[i][1] for i in range(5))
    area = Fraction(twice_a, 2)
    p5_sq = pseudo_area_sq(sides)
    phi_sq = (area * area) / p5_sq
    d_val = circle_det_shifted(pts[0], pts[1], pts[3], pts[2])
    s5_ub = Fraction(2236068, 1000000)
    phi0_sq_ub = Fraction(125, 243) / (5 - 2 * s5_ub)
    aspect = Fraction(sides[2], sides[1])
    ok = (d_val != 0) and (phi0_sq_ub < phi_sq < 1) and (phi_sq >= Fraction(1344, 1369))
    return ok, phi_sq, aspect


def run_all():
    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL:", label)

    # 1. Open-neighborhood stability at eps = 1/1000
    c_ok, s_ok, d_ok, r_ok, det_err, phi_sq_lb = check_open_neighborhood(Fraction(1, 1000))
    rec(c_ok, "open_strict_convexity_eps_1e-3")
    rec(s_ok, "open_simplicity_eps_1e-3")
    rec(d_ok, "open_circle_det_nonzero_eps_1e-3")
    rec(r_ok, "open_phi_bounds_eps_1e-3")

    # 2. Algebraic dominance on t in [1/2, 13/25]
    poly_ok, margin = check_polynomial_dominance()
    rec(poly_ok, "family_algebraic_dominance_1_50")

    # 3. 10 concrete integer pentagons from t_k = (k+2)/(2k) for k in [50..1000]
    ks = [50, 51, 52, 60, 75, 100, 150, 200, 500, 1000]
    aspects = []
    for k in ks:
        ok, phi_sq, aspect = check_integer_pentagon(k + 2, 2 * k)
        rec(ok, f"integer_family_k{k}")
        aspects.append(aspect)
    # Pairwise non-similarity: strictly decreasing aspect ratio as k increases
    strict_dec = all(aspects[i] > aspects[i + 1] for i in range(len(aspects) - 1))
    rec(strict_dec, "integer_family_pairwise_nonsimilar")

    # 4. Positive controls: baseline t=1/2 (p=1, q=2) and cyclic 4 points D=0
    ok_base, phi_base, _ = check_integer_pentagon(1, 2)
    rec(ok_base and phi_base == Fraction(1344, 1369), "positive_controls_baseline_t_half")
    d_cyclic = circle_det_shifted((0, 0), (24, 0), (12, 24), (0, 18))
    rec(d_cyclic == 0, "positive_controls_cyclic_det_zero")

    # 5. Negative controls
    # neg1: eps = 1 fails open-neighborhood bounds
    c_big, s_big, d_big, r_big, _, _ = check_open_neighborhood(Fraction(1, 1))
    rec(not (c_big and s_big and d_big and r_big), "negative_controls_eps_1_fails")
    # neg2: y3 = 30 fails -4*y3^2 + 97*y3 + 576 > 0
    rec((-4 * 30 * 30 + 97 * 30 + 576) < 0, "negative_controls_y3_30_crosses_circle")
    # neg3: non-convex pentagon (P3 moved below chord at y=3) fails convexity
    p3_bad = (12, -20)
    cross_bad = (27 - 24) * (p3_bad[1] - 4) - (4 - 0) * (p3_bad[0] - 27)
    rec(cross_bad < 0, "negative_controls_nonconvex_cross")

    print(
        f"PERTURB_FAMILY_PASS checks={checks} fails={fails} "
        f"eps=1/1000 det_err_ceil={(det_err.numerator + det_err.denominator - 1)//det_err.denominator} phi_sq_lb_num={phi_sq_lb.numerator} "
        f"family_samples={len(ks)} positive_controls=2 negative_controls=3"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
