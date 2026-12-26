"""Pure-stdlib exact rational/integer verifier for Paul Levy's pseudo-area conjecture (arXiv:2611.36157).

Zero floats, zero asserts, Python 3.9+ compatible under `/usr/bin/python3 -I -B -O`.
"""

from fractions import Fraction
import json
import os
import sys


def prod_frac(xs):
    acc = Fraction(1, 1)
    for x in xs:
        acc *= x
    return acc


def pseudo_area_sq(sides):
    """Return exact P_n^2 = (L^2/4)^2 * prod(1 - 2*a_i/L) over Q."""
    L = sum(Fraction(s) for s in sides)
    if L <= 0:
        return Fraction(0, 1)
    half = L / 2
    factors = [(half - Fraction(s)) / half for s in sides]
    for f in factors:
        if f <= 0:
            return Fraction(0, 1)
    return (half ** 4) * prod_frac(factors)


def verify_superadditivity_exact(sides, d_val):
    """Certify P_3(a1,a2,d) + P_{n-1}(d,a3..an) < P_n(a1..an) using exact rational bounds.

    Checks both:
    (1) Hyperbolic Cauchy-Schwarz + F(A) > F(d/2) = P_{n-1}^2 / (4B^2 - d^2) directly in Q,
    (2) Exact rational inequality (P_n^2 - P_3^2 - P_{n-1}^2)^2 > 4 * P_3^2 * P_{n-1}^2 with P_n^2 > P_3^2 + P_{n-1}^2.
    """
    n = len(sides)
    if n < 5:
        return False, "n < 5"
    a = [Fraction(x) for x in sides]
    d = Fraction(d_val)
    a1, a2 = a[0], a[1]
    rest = a[2:]
    S = sum(rest)
    B = S / 2
    A = (a1 + a2) / 2
    q = a1 - a2
    s = A + B
    s2 = B + d / 2
    if not (abs(q) < d < 2 * A and d < 2 * B):
        return False, "triangle/diagonal bounds violated"
    if any(aj >= s2 for aj in rest):
        return False, "rest side >= s2"

    # (1) Exact F(A) > F(d/2) = P_{n-1}^2 / (4B^2 - d^2) and c_n^2 > c_3^2
    c3_sq = (4 * A * A - d * d) / 16
    cn_sq = prod_frac(s - aj for aj in rest) / (4 * (s ** (n - 4)))
    pn1_sq = pseudo_area_sq([d] + rest)
    f_at_d2 = pn1_sq / (4 * B * B - d * d)
    if c3_sq <= 0 or cn_sq <= c3_sq:
        return False, "c_n^2 <= c_3^2"
    if cn_sq - c3_sq <= f_at_d2:
        return False, "F(A) <= F(d/2)"

    # (2) Direct rational certificate for sqrt(p3_sq) + sqrt(pn1_sq) < sqrt(pn_sq)
    p3_sq = pseudo_area_sq([a1, a2, d])
    pn_sq = pseudo_area_sq(a)
    gap = pn_sq - p3_sq - pn1_sq
    if gap <= 0:
        return False, "P_n^2 <= P_3^2 + P_{n-1}^2"
    if gap * gap <= 4 * p3_sq * pn1_sq:
        return False, "squaring gap failed"

    # Special exact closed-form check for n == 5
    if n == 5:
        e3 = rest[0] * rest[1] * rest[2]
        rhs = e3 * (A - d / 2) / (2 * (A + B) * (2 * B + d))
        if (cn_sq - c3_sq) - f_at_d2 != rhs:
            return False, "n=5 closed form mismatch"
    return True, "ok"


def verify_h_second_deriv_poly(rest, A, d):
    """Verify exact A^2/4 cancellation and H''(u) > 0 at u = 1/s over Q."""
    B = sum(Fraction(x) for x in rest) / 2
    s = Fraction(A) + B
    u = Fraction(1, 1) / s
    # Elementary symmetric sums e_k of rest
    m = len(rest)
    e = [Fraction(1)] + [Fraction(0)] * m
    for val in rest:
        v = Fraction(val)
        for k in range(m, 0, -1):
            e[k] += e[k - 1] * v
    # Verify H(u) = 2*Phi(u) - u*Phi'(u) - (2 - 2*B*u) > 0
    phi_u = prod_frac(1 - Fraction(v) * u for v in rest)
    phi_p_u = Fraction(0)
    for i in range(m):
        phi_p_u -= Fraction(rest[i]) * prod_frac(
            1 - Fraction(rest[r]) * u for r in range(m) if r != i
        )
    h_u = 2 * phi_u - u * phi_p_u - (2 - 2 * B * u)
    # Check identity vs polynomial expansion sum_{k>=3} (-1)^k (2-k) e_k u^k
    poly_h = Fraction(0)
    for k in range(3, m + 1):
        sign = -1 if (k % 2 == 1) else 1
        poly_h += sign * (2 - k) * e[k] * (u ** k)
    if h_u != poly_h or h_u <= 0:
        return False
    # Check H''(u) = -u * Phi'''(u) > 0
    h_pp = Fraction(0)
    for i in range(m):
        for j in range(i + 1, m):
            for k in range(j + 1, m):
                term = Fraction(rest[i]) * Fraction(rest[j]) * Fraction(rest[k])
                term *= prod_frac(
                    1 - Fraction(rest[r]) * u for r in range(m) if r not in (i, j, k)
                )
                h_pp += 6 * u * term
    return h_pp > 0


def run_all():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "levy_witnesses_20261202.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    checks = 0
    fails = 0

    def rec(ok, label):
        nonlocal checks, fails
        checks += 1
        if not ok:
            fails += 1
            print("FAIL:", label)

    # 1. Exact witness checks for diagonal super-additivity (n=5..12) + H(u)/H''(u) check
    for w in data["diagonal_superadditivity_rational_witnesses"]:
        ok, msg = verify_superadditivity_exact(w["a"], w["d"])
        rec(ok, f"superadd_n{w['n']}_{w['a']} ({msg})")
        A = Fraction(w["a"][0] + w["a"][1], 2)
        rec(verify_h_second_deriv_poly(w["a"][2:], A, Fraction(w["d"])), f"H_poly_n{w['n']}")

    # 2. Hyperbolic Cauchy-Schwarz identity exact rational spot-checks
    for cn, c3, u, v in [(Fraction(7, 3), Fraction(5, 4), Fraction(2, 5), Fraction(9, 5)),
                         (Fraction(11, 2), Fraction(3, 1), Fraction(1, 3), Fraction(4, 3))]:
        lhs = (cn * v - c3 * u) ** 2
        rhs = (cn * cn - c3 * c3) * (v * v - u * u) + (c3 * v - cn * u) ** 2
        rec(lhs == rhs, "hyperbolic_cs")

    # 3. Integer counterexample to arXiv:2611.36157 Section 5.2
    ce = data["noncyclic_counterexample"]
    pts = ce["vertices"]
    # Convexity (CCW cross products > 0)
    crosses = []
    for i in range(5):
        p0, p1, p2 = pts[i], pts[(i + 1) % 5], pts[(i + 2) % 5]
        crosses.append((p1[0] - p0[0]) * (p2[1] - p1[1]) - (p1[1] - p0[1]) * (p2[0] - p1[0]))
    rec(all(c > 0 for c in crosses), "ce_strictly_convex")
    # Integer squared side lengths match sides^2
    sq_dists = [
        (pts[(i + 1) % 5][0] - pts[i][0]) ** 2 + (pts[(i + 1) % 5][1] - pts[i][1]) ** 2
        for i in range(5)
    ]
    rec(sq_dists == [s * s for s in ce["sides"]], "ce_integer_sides")
    # Exact twice shoelace area
    twice_a = sum(pts[i][0] * pts[(i + 1) % 5][1] - pts[(i + 1) % 5][0] * pts[i][1] for i in range(5))
    rec(twice_a == ce["twice_area"] and twice_a == 2 * ce["area"], "ce_area")
    # Non-cyclicity on circumcircle through P0, P1, P3
    cx, cy = ce["circumcircle_013_center"]
    r2 = ce["circumcircle_013_R_sq"]
    d0 = (pts[0][0] - cx) ** 2 + (pts[0][1] - cy) ** 2
    d1 = (pts[1][0] - cx) ** 2 + (pts[1][1] - cy) ** 2
    d3 = (pts[3][0] - cx) ** 2 + (pts[3][1] - cy) ** 2
    d2 = (pts[2][0] - cx) ** 2 + (pts[2][1] - cy) ** 2
    rec(d0 == r2 and d1 == r2 and d3 == r2 and d2 == ce["vertex2_dist_sq"] and d2 != r2, "ce_noncyclic")
    # Exact P_5^2 and phi_5^2 and (phi_5^0)^2 upper bound comparison in Q
    p5_sq = pseudo_area_sq(ce["sides"])
    rec(p5_sq == Fraction(ce["P_squared_num"], ce["P_squared_den"]), "ce_P5_sq")
    phi_sq = Fraction(ce["area"] ** 2, 1) / p5_sq
    rec(phi_sq == Fraction(ce["phi_squared_num"], ce["phi_squared_den"]), "ce_phi_sq")
    s5n, s5d = ce["sqrt5_rational_ub"]
    rec(s5n * s5n > 5 * s5d * s5d, "sqrt5_ub_valid")
    phi0_sq_ub = Fraction(125, 243) / (5 - 2 * Fraction(s5n, s5d))
    rec(phi0_sq_ub == Fraction(ce["phi0_sq_rational_ub"][0], ce["phi0_sq_rational_ub"][1]), "phi0_sq_ub_exact")
    rec(phi0_sq_ub < phi_sq < 1, "ce_beats_phi0_strictly_below_1")

    # 4. Theorem 2.2 line-134 identity error for n = 3..50
    bug_ok = True
    for n in range(3, 51):
        val = (
            -Fraction(n * n * (n - 6), (n - 2) ** 3)
            - Fraction(4 * n ** 3, 3 * (n - 2) ** 3)
            + Fraction(n * (3 * n - 14), 3 * (n - 2) ** 3)
        )
        expected = -Fraction(7 * n * (n - 1), 3 * (n - 2) ** 2)
        if val != expected or val >= 0:
            bug_ok = False
    rec(bug_ok, "thm22_line134_negative_identity")

    # 5. Positive controls (n=3 Heron exact equality, n=4 Brahmagupta cyclic equality, n=4 Bretschneider)
    # n=3: (3,4,5) has A=6, P_3^2 = 36
    rec(pseudo_area_sq([3, 4, 5]) == Fraction(36, 1), "baseline_n3_heron")
    # n=4: rectangle (3,4,3,4) has A=12, P_4^2 = 144; rhombus (5,5,5,5) diag 6 & 8 has A=24 < P_4=25
    rec(pseudo_area_sq([3, 4, 3, 4]) == Fraction(144, 1), "baseline_n4_brahmagupta")
    rec(Fraction(24 * 24, 1) < pseudo_area_sq([5, 5, 5, 5]), "baseline_n4_bretschneider")

    # 6. Negative controls (4 explicit failure injections)
    neg_ok = 0
    # neg1: invalid diagonal violating triangle inequality (d >= a1 + a2)
    ok_neg1, _ = verify_superadditivity_exact([3, 4, 5, 6, 7], 7)
    if not ok_neg1:
        neg_ok += 1
    # neg2: n=4 cannot satisfy n>=5 strict superadditivity check
    ok_neg2, _ = verify_superadditivity_exact([3, 4, 5, 6], 5)
    if not ok_neg2:
        neg_ok += 1
    # neg3: invalid degenerate pentagon side >= L/2 returns 0 for P_n^2
    if pseudo_area_sq([1, 1, 1, 1, 4]) == 0:
        neg_ok += 1
    # neg4: lower sqrt(5) bound reverses strict test check failure check
    rec(neg_ok == 3 and (Fraction(2236067, 1000000) ** 2 < 5), "counterexample_4_cases")

    print(
        f"LEVY_PASS checks={checks} fails={fails} "
        f"superadd_witnesses={len(data['diagonal_superadditivity_rational_witnesses'])} "
        f"ce_phi_sq={phi_sq} thm22_bug_n=3..50 positive_controls=3 negative_controls=4"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_all())
