"""Exact rational verifier for reversible planar chemical limit cycle certificates.

Uses only Python standard library modules (fractions, sys). Performs no file
writes, reads no environment variables, and uses no floating-point arithmetic.
Run with:
    python3 -I -B verify_reversible_limit_cycles.py
    python3 -I -B -O verify_reversible_limit_cycles.py
    python3 -I -B verify_reversible_limit_cycles.py --negative
"""

import sys
from fractions import Fraction


def harnack_number(n):
    base = ((n - 1) * (n - 2)) // 2
    return base + 1 if (n % 2 == 0) else base


def pow2_fraction(exp):
    if exp >= 0:
        return Fraction(1 << exp, 1)
    return Fraction(1, 1 << (-exp))


def eval_buffered_dyadic(denom_scale, boundary, reps, u_scaled, v_scaled):
    total = Fraction(0, 1)
    for (i, j, nu) in boundary:
        total += pow2_fraction(i * u_scaled + j * v_scaled - denom_scale * nu)
    for (i, j, nu) in reps:
        total -= pow2_fraction(i * u_scaled + j * v_scaled - denom_scale * nu)
    return total


def eval_scaled_exponent(denom_scale, monom, pt):
    return monom[0] * pt[0] + monom[1] * pt[1] - denom_scale * monom[2]


CERTIFICATES = [
    {
        "name": "T4",
        "deg": 4,
        "denom_scale": 12,
        "min_cgap": 8,
        "min_egap": 3,
        "boundary": [
            (0, 0, 2), (0, 1, 3), (0, 2, 12), (0, 3, 21), (0, 4, 30),
            (1, 0, 0), (1, 3, 15), (2, 0, 6), (2, 2, 0), (3, 0, 12),
            (3, 1, 9), (4, 0, 18),
        ],
        "reps": [(1, 1, 0), (1, 2, 5), (2, 1, 2)],
        "centers": [(-24, 12), (-68, 104), (68, -32)],
        "polys": [
            [(-39, 42), (-39, 12), (-24, -3), (6, -3)],
            [(-57, 123), (-87, 108), (-57, 78)],
            [(87, -21), (42, -21), (72, -51)],
        ],
        "edge_doms": [[1, 0, 5, 8], [4, 1, 8], [8, 5, 11]],
        "seps": [(0, 1, 0, 1), (0, 2, 1, 0), (1, 2, 1, -1)],
    },
    {
        "name": "T5",
        "deg": 5,
        "denom_scale": 12,
        "min_cgap": 20,
        "min_egap": 9,
        "boundary": [
            (0, 0, 5), (0, 1, 28), (0, 2, 51), (0, 3, 98), (0, 4, 145),
            (0, 5, 192), (1, 0, 28), (1, 4, 96), (2, 0, 51), (2, 3, 0),
            (3, 0, 98), (3, 2, 0), (4, 0, 145), (4, 1, 96), (5, 0, 192),
        ],
        "reps": [(1, 1, 0), (1, 2, 11), (1, 3, 46), (2, 1, 11), (3, 1, 46)],
        "centers": [(-20, -20), (-432, 276), (-576, 552), (276, -432), (552, -576)],
        "polys": [
            [(-147, 78), (78, -147), (3, 3)],
            [(-489, 366), (-489, 276), (-309, 186)],
            [(-543, 609), (-633, 564), (-543, 474)],
            [(186, -309), (276, -489), (366, -489)],
            [(609, -543), (474, -543), (564, -633)],
        ],
        "edge_doms": [[0, 11, 9], [2, 0, 9], [5, 2, 9], [0, 8, 11], [11, 8, 14]],
        "seps": [
            (0, 1, 0, 1), (0, 2, 0, 1), (0, 3, 1, 0), (0, 4, 1, 0), (1, 2, 0, 1),
            (1, 3, 1, -1), (1, 4, 2, -1), (2, 3, 1, -2), (2, 4, 1, -1), (3, 4, 1, 0),
        ],
    },
    {
        "name": "T6",
        "deg": 6,
        "denom_scale": 24,
        "min_cgap": 40,
        "min_egap": 18,
        "boundary": [
            (0, 0, 45), (0, 1, 0), (0, 2, 51), (0, 3, 102), (0, 4, 177),
            (0, 5, 252), (0, 6, 327), (1, 0, 60), (1, 5, 186), (2, 0, 91),
            (2, 4, 45), (3, 0, 122), (3, 3, 0), (4, 0, 177), (4, 2, 15),
            (5, 0, 232), (5, 1, 151), (6, 0, 287),
        ],
        "reps": [
            (1, 1, 12), (1, 2, 6), (1, 3, 45), (1, 4, 108),
            (2, 2, 0), (3, 1, 50), (4, 1, 93),
        ],
        "centers": [
            (336, -1044), (-448, 632), (-1272, 1224), (-1560, 1776),
            (120, -180), (744, -1632), (1296, -1920),
        ],
        "polys": [
            [(270, -720), (270, -1080), (360, -1170), (420, -1170)],
            [(-702, 828), (-252, 378), (-402, 678)],
            [(-1386, 1404), (-1386, 1224), (-1026, 1044)],
            [(-1494, 1890), (-1674, 1800), (-1494, 1620)],
            [(-36, 54), (189, -396), (189, -171)],
            [(564, -1386), (744, -1746), (924, -1746)],
            [(1410, -1854), (1140, -1854), (1320, -2034)],
        ],
        "edge_doms": [
            [1, 0, 7, 14], [1, 12, 10], [3, 1, 10], [6, 3, 10],
            [1, 14, 12], [7, 11, 14], [14, 11, 17],
        ],
        "seps": [
            (0, 1, 0, 1), (0, 2, 0, 1), (0, 3, 0, 1), (0, 4, 1, 1), (0, 5, 1, 0),
            (0, 6, 1, 0), (1, 2, 0, 1), (1, 3, 0, 1), (1, 4, 1, 0), (1, 5, 2, -1),
            (1, 6, 3, -1), (2, 3, 0, 1), (2, 4, 1, -1), (2, 5, 1, -1), (2, 6, 3, -2),
            (3, 4, 1, -2), (3, 5, 2, -3), (3, 6, 1, -1), (4, 5, 1, -1), (4, 6, 2, -1),
            (5, 6, 1, 0),
        ],
    },
]


def check_certificate(cert, mutate_negative=False):
    deg = cert["deg"]
    denom_scale = cert["denom_scale"]
    boundary = list(cert["boundary"])
    reps = list(cert["reps"])
    centers = cert["centers"]
    polys = cert["polys"]
    edge_doms = cert["edge_doms"]
    seps = cert["seps"]

    if mutate_negative:
        reps[0] = (reps[0][0], reps[0][1], reps[0][2] + 50)

    expected_b = set()
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            if i == 0 or j == 0 or i + j == deg:
                expected_b.add((i, j))
    got_b = set((i, j) for (i, j, _) in boundary)
    if got_b != expected_b or len(boundary) != 3 * deg:
        return (False, "boundary lattice mismatch")

    got_r = set((i, j) for (i, j, _) in reps)
    if len(got_r) != len(reps):
        return (False, "duplicate interior monomials")
    for (i, j, _) in reps:
        if not (i >= 1 and j >= 1 and i + j <= deg - 1):
            return (False, f"non-interior monomial {(i, j)}")

    all_pts = boundary + reps
    min_cgap = None
    for k, (r_mon, ctr) in enumerate(zip(reps, centers)):
        vr = eval_scaled_exponent(denom_scale, r_mon, ctr)
        for p_mon in all_pts:
            if p_mon[0] == r_mon[0] and p_mon[1] == r_mon[1]:
                continue
            gap = vr - eval_scaled_exponent(denom_scale, p_mon, ctr)
            if min_cgap is None or gap < min_cgap:
                min_cgap = gap
            if gap < cert["min_cgap"]:
                return (False, f"center {k} gap {gap} below {cert['min_cgap']}")
        val = eval_buffered_dyadic(denom_scale, boundary, reps, ctr[0], ctr[1])
        if not (val < 0):
            return (False, f"center {k} value non-negative")

    for k, poly in enumerate(polys):
        m = len(poly)
        if m < 3:
            return (False, f"polygon {k} has fewer than 3 vertices")
        turn_signs = set()
        for ei in range(m):
            a, b, c = poly[ei], poly[(ei + 1) % m], poly[(ei + 2) % m]
            cross = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
            if cross == 0:
                return (False, f"polygon {k} has a collinear turn")
            turn_signs.add(1 if cross > 0 else -1)
        if len(turn_signs) != 1:
            return (False, f"polygon {k} is not strictly convex")

    for k, (poly, ctr) in enumerate(zip(polys, centers)):
        signs = set()
        m = len(poly)
        for ei in range(m):
            a = poly[ei]
            b = poly[(ei + 1) % m]
            cross = (b[0] - a[0]) * (ctr[1] - a[1]) - (b[1] - a[1]) * (ctr[0] - a[0])
            if cross == 0:
                return (False, f"center {k} lies on edge {ei}")
            signs.add(1 if cross > 0 else -1)
        if len(signs) != 1:
            return (False, f"center {k} outside polygon")

    total_edges = 0
    min_egap = None
    for k, (poly, doms) in enumerate(zip(polys, edge_doms)):
        m = len(poly)
        if m != len(doms):
            return (False, f"edge dominance length mismatch on polygon {k}")
        for ei in range(m):
            total_edges += 1
            a = poly[ei]
            b = poly[(ei + 1) % m]
            dom_mon = boundary[doms[ei]]
            for r_mon in reps:
                g_a = eval_scaled_exponent(denom_scale, dom_mon, a) - eval_scaled_exponent(denom_scale, r_mon, a)
                g_b = eval_scaled_exponent(denom_scale, dom_mon, b) - eval_scaled_exponent(denom_scale, r_mon, b)
                gap = g_a if g_a < g_b else g_b
                if min_egap is None or gap < min_egap:
                    min_egap = gap
                if gap < cert["min_egap"]:
                    return (False, f"edge ({k},{ei}) gap {gap} below {cert['min_egap']}")
            va = eval_buffered_dyadic(denom_scale, boundary, reps, a[0], a[1])
            if not (va > 0):
                return (False, f"vertex ({k},{ei}) value non-positive")
            if (a[0] + b[0]) % 2 == 0 and (a[1] + b[1]) % 2 == 0:
                vm = eval_buffered_dyadic(denom_scale, boundary, reps, (a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
                if not (vm > 0):
                    return (False, f"midpoint ({k},{ei}) value non-positive")

    if not ((1 << min_cgap) > len(boundary) and (1 << min_egap) > len(reps)):
        return (False, "dyadic threshold inequality failed")

    k_count = len(reps)
    seen_pairs = set()
    for (i, j, wx, wy) in seps:
        if not (0 <= i < j < k_count):
            return (False, f"invalid separation pair {(i, j)}")
        seen_pairs.add((i, j))
        hi_i = max(wx * p[0] + wy * p[1] for p in polys[i])
        lo_j = min(wx * p[0] + wy * p[1] for p in polys[j])
        if not (hi_i < lo_j):
            return (False, f"polygons {i} and {j} not strictly separated")
    if len(seen_pairs) != (k_count * (k_count - 1)) // 2:
        return (False, "incomplete separation pair list")

    detail = (
        f"|B|={len(boundary)} K={k_count} EDGES={total_edges} "
        f"SEPS={len(seen_pairs)} MIN_CGAP={min_cgap} MIN_EGAP={min_egap}"
    )
    return (True, detail)


def check_harnack_jumps():
    for n in range(4, 41):
        m2 = harnack_number(n - 2)
        m3 = harnack_number(n - 3) if n >= 5 else 0
        if n >= 6 and not (m2 > m3):
            return (False, f"M({n-2}) <= M({n-3})")
        if n >= 5 and n % 2 == 1 and m2 != m3 + (n - 5):
            return (False, f"odd jump mismatch at n={n}")
        if n >= 6 and n % 2 == 0 and m2 != m3 + (n - 3):
            return (False, f"even jump mismatch at n={n}")
    return (True, "37/37 degrees n=4..40")


def check_superadditivity():
    for a in range(1, 31):
        for b in range(1, 31):
            lhs = ((a + b - 1) * (a + b - 2)) // 2
            rhs = ((a - 1) * (a - 2)) // 2 + ((b - 1) * (b - 2)) // 2
            if lhs - rhs != a * b - 1 or lhs < rhs:
                return (False, f"superadditivity mismatch at a={a}, b={b}")
    return (True, "900/900 pairs 1<=a,b<=30")


def check_cap_off_example():
    def H_fn(u, v):
        return (v * v - 4) ** 2 + 10 * u * u - 1 - Fraction(1, 20) * (u ** 3)

    def h_fn(x, y):
        return H_fn(x - 10 * (1 + y), y - 5)

    def p5_fn(x, y):
        s = Fraction(1, 1)
        for i in range(1, 6):
            s += x ** i + y ** i
        for i in range(1, 5):
            s += (x ** i) * (y ** (5 - i))
        return s

    eps = Fraction(1, 10 ** 10)

    def h_eps(x, y):
        return y * h_fn(x, y) + eps * p5_fn(x, y)

    expected_h0y = [Fraction(1490), Fraction(1730), Fraction(1292), Fraction(30), Fraction(1)]
    for y_int in range(6):
        yf = Fraction(y_int)
        if h_fn(Fraction(0), yf) != sum(expected_h0y[k] * (yf ** k) for k in range(5)):
            return (False, "h(0, y) polynomial identity mismatch")
    if not all(c > 0 for c in expected_h0y):
        return (False, "h(0, y) has non-positive coefficient")

    v1 = h_eps(Fraction(40), Fraction(3))
    v2 = h_eps(Fraction(80), Fraction(7))
    v3 = h_eps(Fraction(1000), Fraction(1))
    v_far = h_eps(Fraction(10 ** 7), Fraction(1))
    if not (v1 < 0 and v2 < 0 and v3 < 0 and v_far > 0):
        return (False, "cap-off witness sign pattern failed")

    for x_sep in (60, 200):
        for y_num in range(1, 61):
            if not (h_eps(Fraction(x_sep), Fraction(y_num, 2)) > 0):
                return (False, f"barrier failed at x={x_sep}, y={y_num}/2")

    return (True, "h(0,y)>0, 3 negative witnesses, v_far>0, 120 barrier grid points>0")


def main():
    neg_mode = "--negative" in sys.argv
    checks = []

    checks.append(("CHECK_HARNACK_JUMPS", check_harnack_jumps()))
    checks.append(("CHECK_SUPERADDITIVITY", check_superadditivity()))
    for idx, cert in enumerate(CERTIFICATES):
        checks.append((f"CHECK_{cert['name']}", check_certificate(cert, mutate_negative=(neg_mode and idx == 0))))
    checks.append(("CHECK_CAP_OFF_EXAMPLE", check_cap_off_example()))

    passed = 0
    failed = 0
    for name, (ok, detail) in checks:
        if ok:
            passed += 1
            print(f"{name}: PASS {detail}")
        else:
            failed += 1
            print(f"{name}: FAIL {detail}")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    if failed > 0:
        sys.exit(2)


if __name__ == "__main__":
    main()
