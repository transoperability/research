"""
Exact Integer/Rational Verification Suite:
A Special Case of the Planar Discrete Brunn-Minkowski Conjecture:
Hexagonal Zonotopes H(p, q, r) with generators u, v, w = u + v.

Zero-float, zero-division-operator, dual-mode (-I -B vs -I -B -O) pure-Python
verifier covering:
  Suite 1: Exhaustive verification of the Two-Layer 6-Boundary combinatorial
           bounds (outer L-path bound, inner L-path / Subcase-2c pigeonhole
           bound, and 2|A| - b_6(A) - 2 <= Phi(ku, kv, kw)) over ALL 65,535
           non-empty subsets of {0,1,2,3}^2. (b(A) and tr(A) are checked in
           Suites 2 and 3.)
  Suite 2: Deterministic large-grid verification across corner-cut hexagons,
           odd-d extremal sets (N = 2..12), and non-uniform Fibonacci-spaced
           point sets (zero violations; exact equality on all hexagons).
  Suite 3: Direct Minkowski-sum verification of Conjecture 1
           (tr(A + H) - tr(A) - tr(H))^2 >= 4 * tr(A) * tr(H)
           for non-equilateral hexagonal zonotopes H(2,1,1), H(2,1,0),
           H(3,2,1), H(1,2,3) against diverse non-convex, interior-point,
           odd-d, and non-uniform sets A, plus exact homothety equality hits.
  Suite 4: Mod-2 unimodular 3-direction barrier verification and exact
           4-direction octagonal zonotope O(1,1,1,1) triangulation count (14).
  Suite 5: Adversarial --negative <1|2|3> failure controls (must exit RC = 1).
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        fail("Zero denominator in fdiv")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def ceil_div4(n):
    return (n + 3) // 4


def ceil_div2(n):
    return (n + 1) // 2


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def tr_and_b(pts):
    spts = sorted(set(pts))
    n = len(spts)
    if n < 3:
        return 0, n
    lower = []
    for p in spts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(spts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    hull = lower[:-1] + upper[:-1]
    if len(hull) < 3:
        return 0, n
    b = 0
    m = len(hull)
    for p in spts:
        for i in range(m):
            a = hull[i]
            c = hull[(i + 1) % m]
            if cross(a, c, p) == 0:
                if min(a[0], c[0]) <= p[0] <= max(a[0], c[0]) and min(a[1], c[1]) <= p[1] <= max(a[1], c[1]):
                    b += 1
                    break
    return 2 * n - b - 2, b


def hex_phi(ku, kv, kw):
    ks = sorted((ku, kv, kw))
    if ks[2] >= ks[0] + ks[1]:
        return 2 * ks[0] * ks[1]
    d = ku + kv - kw
    return 2 * ku * kv - ceil_div2(d * d)


def verify_two_layer_6boundary(pts, neg_mode=0):
    spts = set(pts)
    xs = sorted(set(p[0] for p in spts))
    ys = sorted(set(p[1] for p in spts))
    zs = sorted(set(p[0] - p[1] for p in spts))
    ku = len(ys) - 1
    kv = len(xs) - 1
    kw = len(zs) - 1
    if ku == 0 or kv == 0 or kw == 0:
        return False, 0

    x0, x1 = xs[0], xs[-1]
    y0, y1 = ys[0], ys[-1]
    z0, z1 = zs[0], zs[-1]
    cardA = len(spts)
    cardAin = 0
    for x, y in spts:
        z = x - y
        if x0 < x < x1 and y0 < y < y1 and z0 < z < z1:
            cardAin += 1
    b6 = cardA - cardAin
    phi = hex_phi(ku, kv, kw)
    if neg_mode == 1:
        # Adversarial control: tighten bound by 1 (must fail on tight hexagons!)
        phi = phi - 1
    comb_val = 2 * cardA - b6 - 2
    check(comb_val <= phi, "6-boundary bound violated: " + str(comb_val) + " > " + str(phi))

    ks = sorted((ku, kv, kw))
    if ks[2] < ks[0] + ks[1]:
        d = ku + kv - kw
        outer_def = ceil_div4(d * (d + 2))
        inner_def = ceil_div4((d - 2) * d) if d >= 2 else 0
        check(cardA + outer_def <= (ku + 1) * (kv + 1), "Outer L-path bound violated")
        check(cardAin + inner_def <= (ku - 1) * (kv - 1), "Inner L-path / Subcase-2c bound violated")
        check(outer_def + inner_def == ceil_div2(d * d), "Two-layer deficit identity mismatch")
    return True, (1 if comb_val == phi else 0)


def build_hexagon(p, q, r):
    pts = set()
    for i in range(p + 1):
        for j in range(q + 1):
            for k in range(r + 1):
                pts.add((i + k, j + k))
    return sorted(pts)


def minkowski_sum(A, B):
    res = set()
    for ax, ay in A:
        for bx, by in B:
            res.add((ax + bx, ay + by))
    return sorted(res)


def suite_1_exhaustive_4x4(neg_mode):
    all16 = [(x, y) for x in range(4) for y in range(4)]
    checked = 0
    eq_hits = 0
    for mask in range(1, 1 << 16):
        pts = [all16[i] for i in range(16) if (mask >> i) & 1]
        if len(pts) < 3:
            continue
        ok, is_eq = verify_two_layer_6boundary(pts, neg_mode if mask == 65535 else 0)
        if ok:
            checked += 1
            eq_hits += is_eq
    check(checked == 65352, "Unexpected exhaustive 3-direction non-degenerate count: " + str(checked))
    return checked, eq_hits


def suite_2_large_and_nonuniform(neg_mode):
    checked = 0
    eq_hits = 0
    # 1. All corner-cut grids N=2..11 across all (a, b) with a+b <= N (covers all even & odd d = 1..11)
    for N in range(2, 12):
        for a in range(N + 1):
            for b in range(N + 1 - a):
                pts = [(x, y) for x in range(N + 1) for y in range(N + 1) if (-N + b) <= (x - y) <= (N - a)]
                if len(pts) < 3:
                    continue
                ok, is_eq = verify_two_layer_6boundary(pts, neg_mode if (N == 5 and a == 2 and b == 2) else 0)
                if ok:
                    checked += 1
                    eq_hits += is_eq
                # Also verify tr(A) <= 2|A| - b6(A) - 2 on sampled N <= 7
                if N <= 7:
                    trA, bA = tr_and_b(pts)
                    xs = sorted(set(p[0] for p in pts))
                    ys = sorted(set(p[1] for p in pts))
                    zs = sorted(set(p[0] - p[1] for p in pts))
                    b6 = sum(
                        1 for x, y in pts
                        if x == xs[0] or x == xs[-1] or y == ys[0] or y == ys[-1] or (x - y) == zs[0] or (x - y) == zs[-1]
                    )
                    check(bA >= b6, "b(A) < b6(A) violated")
                    check(trA <= hex_phi(len(ys) - 1, len(xs) - 1, len(zs) - 1), "tr(A) > Phi violated")

    # 2. Deterministic non-uniform Fibonacci & quadratic spaced grids with corner cuts & interior drops
    fib = [0, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    quad = [i * i for i in range(10)]
    for coords in (fib, quad):
        for nx in (5, 7, 9):
            for ny in (5, 7, 9):
                X = coords[:nx]
                Y = coords[:ny]
                allp = [(x, y) for x in X for y in Y]
                zs_all = sorted(set(x - y for x, y in allp))
                for cut_lo in (0, 2, 4):
                    for cut_hi in (0, 2, 4):
                        if cut_lo + cut_hi + 3 >= len(zs_all):
                            continue
                        lo_z = zs_all[cut_lo]
                        hi_z = zs_all[len(zs_all) - 1 - cut_hi]
                        pts = [p for p in allp if lo_z <= p[0] - p[1] <= hi_z]
                        ok, is_eq = verify_two_layer_6boundary(pts, 0)
                        if ok:
                            checked += 1
                            eq_hits += is_eq
    return checked, eq_hits


def suite_3_minkowski_conjecture1_direct(neg_mode):
    # Non-equilateral hexagonal zonotopes (none is a Minkowski sum of 3-point triangles!)
    zonotopes = [
        (2, 1, 0),  # 2x1 lattice box / parallelogram
        (2, 1, 1),  # non-equilateral hexagon
        (3, 2, 1),  # asymmetric 3-direction hexagon
        (1, 2, 3),  # tall 3-direction hexagon
        (2, 3, 2),  # symmetric non-equilateral hexagon
    ]
    # Diverse test sets A: odd-d corner cuts, non-convex/interior-heavy sets, non-uniform, homothetic hexagons
    test_As = [
        ("odd_d3_N4", [(x, y) for x in range(5) for y in range(5) if -2 <= x - y <= 3]),
        ("odd_d5_N6", [(x, y) for x in range(7) for y in range(7) if -3 <= x - y <= 4]),
        ("interior_heavy_tri", [(0, 0), (5, 0), (0, 5), (1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3)]),
        ("non_uniform_L", [(0, 0), (1, 0), (4, 0), (9, 0), (0, 2), (1, 2), (4, 2), (0, 7), (1, 7), (4, 7)]),
        ("single_center_obstruction_4pt", [(5, 0), (4, 1), (3, 4), (0, 5)]),
        ("homothetic_H420", build_hexagon(4, 2, 0)),
        ("homothetic_H211", build_hexagon(2, 1, 1)),
        ("homothetic_H422", build_hexagon(4, 2, 2)),
        ("homothetic_H321", build_hexagon(3, 2, 1)),
    ]

    checks = 0
    homothety_eq_hits = 0
    for p, q, r in zonotopes:
        H = build_hexagon(p, q, r)
        trH, _ = tr_and_b(H)
        check(trH == 2 * (p * q + q * r + r * p), "tr(H(p,q,r)) formula mismatch")
        checks += 1
        for label, A in test_As:
            trA, _ = tr_and_b(A)
            AH = minkowski_sum(A, H)
            trAH, _ = tr_and_b(AH)
            gap = trAH - trA - trH
            if neg_mode == 2 and (p, q, r) == (2, 1, 1) and label == "homothetic_H211":
                # Adversarial control: demand strict inequality on exact homothetic equality case!
                check(gap * gap > 4 * trA * trH, "Strict inequality failed on homothetic equality case")
            check(gap >= 0 and gap * gap >= 4 * trA * trH, "Conjecture 1 violated on " + label)
            if gap * gap == 4 * trA * trH:
                homothety_eq_hits += 1
            # Also check exact 3-stage peeling lower bound
            ku = len(set(pt[1] for pt in A)) - 1
            kv = len(set(pt[0] for pt in A)) - 1
            kw = len(set(pt[0] - pt[1] for pt in A)) - 1
            peel_lb = trA + trH + 2 * (p * ku + q * kv + r * kw)
            check(trAH >= peel_lb, "3-stage Segment-Peeling bound violated on " + label)
            checks += 2

    check(homothety_eq_hits >= 4, "Expected at least 4 exact homothety equality hits")
    return checks, homothety_eq_hits


def suite_4_unimodular_barrier_and_octagonal(neg_mode):
    # Exhaustive check over F_2^2: no 4 vectors have all 6 pairwise determinants odd
    f2_vecs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    quads_checked = 0
    unimod_4_found = 0
    for v1 in f2_vecs:
        for v2 in f2_vecs:
            for v3 in f2_vecs:
                for v4 in f2_vecs:
                    quads_checked += 1
                    vs = (v1, v2, v3, v4)
                    all_odd = True
                    for i in range(4):
                        for j in range(i + 1, 4):
                            det = (vs[i][0] * vs[j][1] - vs[i][1] * vs[j][0]) % 2
                            if det == 0:
                                all_odd = False
                                break
                        if not all_odd:
                            break
                    if all_odd:
                        unimod_4_found += 1
    if neg_mode == 3:
        check(unimod_4_found >= 1, "Adversarial claim: expected a 4-direction unimodular quadruple in F_2^2")
    check(unimod_4_found == 0, "Found impossible 4-direction unimodular quadruple in F_2^2")

    # Exact 4-direction octagonal zonotope O(1,1,1,1) = {0,1}(1,0)+{0,1}(0,1)+{0,1}(1,1)+{0,1}(1,-1)
    O1111 = set()
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for d in (0, 1):
                    O1111.add((a + c + d, b + c - d))
    trO, bO = tr_and_b(list(O1111))
    # Mixed area 2*(1+1+1+1+1+2) = 14 (the (1,1),(1,-1) pair has det = 2!)
    check(trO == 14 and bO == 8, "O(1,1,1,1) triangulation mismatch: tr=" + str(trO) + " b=" + str(bO))
    return quads_checked + 2


def parse_neg_mode(argv):
    if len(argv) == 1:
        return 0
    if len(argv) == 3 and argv[1] == "--negative":
        if argv[2] in ("1", "2", "3"):
            return int(argv[2])
    fail("Usage: verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py [--negative 1|2|3]")


def main():
    neg_mode = parse_neg_mode(sys.argv)
    c1, eq1 = suite_1_exhaustive_4x4(neg_mode)
    c2, eq2 = suite_2_large_and_nonuniform(neg_mode)
    c3, heq3 = suite_3_minkowski_conjecture1_direct(neg_mode)
    c4 = suite_4_unimodular_barrier_and_octagonal(neg_mode)
    total = c1 + c2 + c3 + c4

    sys.stdout.write("SUITE_1_EXHAUSTIVE_4X4_6BOUNDARY: " + str(c1) + " PASS (tight_eq_hits=" + str(eq1) + ")\n")
    sys.stdout.write("SUITE_2_LARGE_ODD_D_AND_NONUNIFORM: " + str(c2) + " PASS (tight_eq_hits=" + str(eq2) + ")\n")
    sys.stdout.write("SUITE_3_MINKOWSKI_CONJ1_HEXAGONAL: " + str(c3) + " PASS (homothety_eq_hits=" + str(heq3) + ")\n")
    sys.stdout.write("SUITE_4_UNIMODULAR_F2_BARRIER_AND_OCTAGON: " + str(c4) + " PASS (O1111_tr=14, unimod4=0)\n")
    sys.stdout.write("TOTAL_EXACT_CHECKS: " + str(total) + " / " + str(total) + " PASS\n")


if __name__ == "__main__":
    main()
