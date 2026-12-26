# VERIFIER_CLAIM: LIPSCOMB_BORANES_STYX_WADE_MINGOS_3C2E_HUCKEL | EXPECTED: PASS
from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def f_div(a, b):
    check(b != 0, "Zero denominator in exact rational division")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def enumerate_styx(p, q, c):
    if p < 2 or q < 0 or c < 0:
        return []
    if (q + c) % 2 != 0:
        return []
    s_low = max(0, (q - 3 * c) >> 1)
    s_high = min(p - c, q)
    if s_low > s_high:
        return []
    sols = []
    for s in range(s_low, s_high + 1):
        t = p - c - s
        y = s + ((3 * c - q) >> 1)
        x = q - s
        if s >= 0 and t >= 0 and y >= 0 and x >= 0:
            sols.append((s, t, y, x))
    return sols


def gate1_neutral_styx_polytope_and_count():
    # (p, q, expected_count, s_low, s_high, canonical_tuple)
    cases = [
        (2, 4, 1, 2, 2, (2, 0, 0, 2)),
        (4, 6, 2, 3, 4, (4, 0, 1, 2)),
        (5, 4, 3, 2, 4, (4, 1, 2, 0)),
        (6, 4, 3, 2, 4, (4, 2, 2, 0)),
        (10, 4, 3, 2, 4, (4, 6, 2, 0)),
    ]
    for p, q, exp_cnt, exp_low, exp_high, canonical in cases:
        k = q >> 1
        sols = enumerate_styx(p, q, 0)
        check(len(sols) == exp_cnt, "Neutral styx count mismatch")
        check(len(sols) == min(p - k, k) + 1, "Neutral styx closed-form count failed")
        check(sols[0][0] == exp_low and sols[-1][0] == exp_high, "Neutral endpoint s_low/s_high mismatch")
        check(canonical in sols, "Canonical borane styx missing")
        for s, t, y, x in sols:
            check(s + x == q, "H balance failed")
            check(s + t == p, "Orbital balance failed")
            check(t + y == p - k, "Skeletal balance failed")
            check(s + t + y + x == p + k, "Electron-pair balance failed")
            check(3 * (s + t) + 2 * (y + x) == 3 * p + q, "Total valence orbital balance failed")
    check(len(enumerate_styx(2, 6, 0)) == 0, "Infeasible B2H8 (k > p) should have 0 solutions")
    check(len(enumerate_styx(3, 8, 0)) == 0, "Infeasible B3H11 (k > p) should have 0 solutions")
    check(len(enumerate_styx(2, 8, 0)) == 0 and (min(2 - 4, 4) + 1) < 0, "Outside k <= p formula turns negative; true count is 0")
    check(len(enumerate_styx(5, 5, 0)) == 0, "Odd-electron B5H10 (q+c odd) should have 0 solutions")
    b5h9_sols = enumerate_styx(5, 4, 0)
    check(b5h9_sols == [(2, 3, 0, 2), (3, 2, 1, 1), (4, 1, 2, 0)], "B5H9 formal enumeration mismatch")


def gate2_charged_borane_styx_and_closo_b12h12():
    charged_cases = [
        (5, 0, 2, 1, 0, 0, (0, 3, 3, 0)),
        (6, 0, 2, 1, 0, 0, (0, 4, 3, 0)),
        (7, 0, 2, 1, 0, 0, (0, 5, 3, 0)),
        (8, 0, 2, 1, 0, 0, (0, 6, 3, 0)),
        (9, 0, 2, 1, 0, 0, (0, 7, 3, 0)),
        (10, 0, 2, 1, 0, 0, (0, 8, 3, 0)),
        (11, 0, 2, 1, 0, 0, (0, 9, 3, 0)),
        (12, 0, 2, 1, 0, 0, (0, 10, 3, 0)),
        (5, 3, 1, 4, 0, 3, (3, 1, 3, 0)),
    ]
    for p, q, c, exp_cnt, exp_low, exp_high, target in charged_cases:
        sols = enumerate_styx(p, q, c)
        check(len(sols) == exp_cnt, "Charged styx count mismatch")
        check(sols[0][0] == exp_low and sols[-1][0] == exp_high, "Charged endpoint s_low/s_high mismatch")
        check(target in sols, "Expected charged styx missing")
        for s, t, y, x in sols:
            check(s + x == q, "Charged H balance failed")
            check(s + t == p - c, "Charged orbital balance failed")
            check(t + y == p + Fraction(c - q, 2), "Charged skeletal balance failed")
            check(3 * (s + t) + 2 * (y + x) == 3 * p + q, "Charged 3c-2c orbital sum failed")
            check(s + t + y + x == p + Fraction(q + c, 2), "Charged electron-pair sum failed")
    check(len(enumerate_styx(4, 1, 2)) == 0, "Odd parity q+c=3 should have 0 solutions")
    check(len(enumerate_styx(2, 1, 3)) == 0, "Charge c > p should have 0 solutions")
    check(len(enumerate_styx(2, 8, 0)) == 0, "Interval inversion s_low > s_high should have 0 solutions")


def gate3_lipscomb_wade_mingos_bridge():
    boranes = [(2, 4, 0, 2), (4, 6, 0, 3), (5, 4, 0, 2), (10, 4, 0, 2), (6, 0, 2, 1), (12, 0, 2, 1)]
    for p, q, c, exp_r in boranes:
        r = (q + c) >> 1
        check(r == exp_r, "Wade class index mismatch")
        for s, t, y, x in enumerate_styx(p, q, c):
            check(s + t + y + x == p + r, "SEP equivalence failed")
            check(y + x == r + c, "2c excess identity failed")
            check(t + y == p + c - r, "B-B framework bond identity failed")
            check(s + x == 2 * r - c, "Extra H-bond identity failed")
    # Sum-only vs valid styx tuple at p=5, q=4, c=0 (r=2, SEP=7)
    bad_s, bad_t, bad_y, bad_x = (0, 0, 7, 0)
    check(bad_s + bad_t + bad_y + bad_x == 5 + 2, "Sum-only tuple should match SEP=7")
    check((bad_s + bad_x != 4) and (bad_s + bad_t != 5), "Sum-only tuple must violate styx balance")
    check((bad_s, bad_t, bad_y, bad_x) not in enumerate_styx(5, 4, 0), "Sum-only tuple must not be in styx polytope")
    # Formal r=0 (q=0, c=0) gives (0, p, 0, 0) with SEP = p outside r in {1,2,3,4}
    check(enumerate_styx(6, 0, 0) == [(0, 6, 0, 0)], "Formal r=0 styx tuple mismatch")
    carboranes = [(2, 10, 0, 0, 1, 13), (2, 9, 0, 2, 2, 13), (0, 4, 6, 0, 3, 7)]
    for a, m, b, c, exp_r, exp_sep in carboranes:
        n = a + m
        r = (a + b + c) >> 1
        sep = Fraction(3 * a + 2 * m + b + c, 2)
        check(r == exp_r and sep == n + r and sep == exp_sep, "Carborane Wade-Mingos SEP failed")


def gate4_deltahedron_euler_gauss_bonnet_and_variance_sos():
    cages = [
        (6, 6, 0, 0, Fraction(0, 1)),
        (7, 5, 2, 0, Fraction(10, 7)),
        (8, 4, 4, 0, Fraction(2, 1)),
        (9, 3, 6, 0, Fraction(2, 1)),
        (10, 2, 8, 0, Fraction(8, 5)),
        (11, 2, 8, 1, Fraction(32, 11)),
        (12, 0, 12, 0, Fraction(0, 1)),
    ]
    for n, n4, n5, n6, exp_var in cages:
        check(n4 + n5 + n6 == n, "Vertex count mismatch")
        check(2 * n4 + n5 == 12, "Gauss-Bonnet 2*n4 + n5 = 12 failed")
        check(n6 == n - 12 + n4, "n6 conservation identity failed")
        sum_d = 4 * n4 + 5 * n5 + 6 * n6
        check(sum_d == 6 * n - 12, "Euler degree sum failed")
        d_bar = Fraction(6 * n - 12, n)
        dev5 = n4 * 1 + n5 * 0 + n6 * 1
        check(dev5 == n - 12 + 2 * n4, "Degree-5 SOS identity failed")
        direct_var = (
            n4 * (Fraction(4, 1) - d_bar) ** 2
            + n5 * (Fraction(5, 1) - d_bar) ** 2
            + n6 * (Fraction(6, 1) - d_bar) ** 2
        )
        formula_var = Fraction(2 * n4, 1) + Fraction(12 * (n - 12), n)
        check(direct_var == formula_var and direct_var == exp_var, "Degree-variance SOS mismatch")
        check(Fraction(n4, 1) >= Fraction(6 * (12 - n), n), "n4 lower bound violated")
        if dev5 == 0:
            check(n == 12 and n4 == 0 and n5 == 12 and n6 == 0, "Icosahedral uniqueness failed")


def det3(M):
    return (
        M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
        - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
        + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0])
    )


def gate5_3c2e_closed_and_open_huckel_spectra():
    lams = [
        Fraction(-2, 1),
        Fraction(-1, 1),
        Fraction(-1, 2),
        Fraction(0, 1),
        Fraction(1, 2),
        Fraction(1, 1),
        Fraction(2, 1),
        Fraction(3, 1),
    ]
    for lam in lams:
        m_closed = [
            [lam, Fraction(-1, 1), Fraction(-1, 1)],
            [Fraction(-1, 1), lam, Fraction(-1, 1)],
            [Fraction(-1, 1), Fraction(-1, 1), lam],
        ]
        m_open = [
            [lam, Fraction(-1, 1), Fraction(0, 1)],
            [Fraction(-1, 1), lam, Fraction(-1, 1)],
            [Fraction(0, 1), Fraction(-1, 1), lam],
        ]
        check(det3(m_closed) == (lam - Fraction(2, 1)) * (lam + Fraction(1, 1)) ** 2, "Closed 3c-2e char poly failed")
        check(det3(m_open) == lam * (lam * lam - Fraction(2, 1)), "Open 3c-2e char poly failed")
    e2_sq = Fraction(4, 1)
    e_open_sq = Fraction(8, 1)
    e_closed_sq = Fraction(16, 1)
    check(
        f_div(e_open_sq, e2_sq) == Fraction(2, 1) and f_div(e_closed_sq, e_open_sq) == Fraction(2, 1),
        "1:sqrt(2):2 progression failed",
    )


def gate6_weighted_3c2e_triangle_factorization_and_rational_bridge():
    alphas = [Fraction(0, 1), Fraction(1, 4), Fraction(7, 20), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)]
    lams = [Fraction(-5, 4), Fraction(-7, 20), Fraction(0, 1), Fraction(1, 1), Fraction(8, 5), Fraction(2, 1)]
    for a in alphas:
        for lam in lams:
            M = [
                [lam, Fraction(-1, 1), -a],
                [Fraction(-1, 1), lam, Fraction(-1, 1)],
                [-a, Fraction(-1, 1), lam],
            ]
            check(det3(M) == (lam + a) * (lam * lam - a * lam - Fraction(2, 1)), "Weighted 3c-2e factorization failed")
    a_rat = Fraction(7, 20)
    disc = a_rat * a_rat + Fraction(8, 1)
    check(disc == Fraction(57, 20) ** 2, "Rational discriminant check failed")
    l1 = Fraction(8, 5)
    l2 = Fraction(-7, 20)
    l3 = Fraction(-5, 4)
    check(l1 + l2 + l3 == Fraction(0, 1), "Rational 3c-2e trace != 0")
    check(l1 * l2 * l3 == 2 * a_rat, "Rational 3c-2e determinant mismatch")
    check((Fraction(2, 1) - l1) * (l1 + Fraction(1, 1)) == (Fraction(1, 1) - a_rat) * l1, "Stabilization identity failed")
    check((Fraction(1, 1) - a_rat) * l1 == Fraction(26, 25), "Stabilization value mismatch")


def gate7_n11_obstruction_and_variance_minimum():
    # Formal (n4, n5, n6) = (1, 10, 0) satisfies Gauss-Bonnet 2*1+10=12 and n=11,
    # yet no 3-connected spherical triangulation with (1, 10, 0) exists.
    var_unrealized = Fraction(2 * 1, 1) + Fraction(12 * (11 - 12), 11)
    var_min_realized = Fraction(2 * 2, 1) + Fraction(12 * (11 - 12), 11)
    check(var_unrealized == Fraction(10, 11), "Unrealized n=11 variance mismatch")
    check(var_min_realized == Fraction(32, 11), "Minimum n=11 variance mismatch")
    check(var_min_realized - var_unrealized == Fraction(2, 1), "n=11 exact variance jump != 2")


def gate8_benchmark_tables_consistency():
    check(enumerate_styx(2, 4, 0) == [(2, 0, 0, 2)], "Table 1 B2H6 mismatch")
    check(enumerate_styx(12, 0, 2) == [(0, 10, 3, 0)], "Table 1 B12H12^2- mismatch")
    check(Fraction(6 * 12 - 12, 12) == Fraction(5, 1), "Table 2 icosahedron mean degree mismatch")
    check(Fraction(6 * 11 - 12, 11) == Fraction(54, 11), "Table 2 octadecahedron mean degree mismatch")


def gate9_n11_362_triangulation_counterexample():
    faces = [
        (0, 2, 3), (0, 2, 6), (0, 3, 4), (0, 4, 5), (0, 5, 10), (0, 6, 10),
        (2, 3, 7), (2, 6, 11), (2, 7, 11), (3, 4, 8), (3, 7, 8), (4, 5, 9),
        (4, 8, 9), (5, 9, 10), (6, 10, 11), (7, 8, 11), (8, 9, 11), (9, 10, 11),
    ]
    verts = sorted({v for f in faces for v in f})
    edges = sorted({tuple(sorted((f[i], f[(i + 1) % 3]))) for f in faces for i in range(3)})
    check(len(verts) == 11, "Counterexample vertex count != 11")
    check(len(faces) == 18, "Counterexample face count != 18")
    check(len(edges) == 27, "Counterexample edge count != 27")
    check(len(verts) - len(edges) + len(faces) == 2, "Euler characteristic != 2")

    adj = {v: set() for v in verts}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    n4 = 0
    n5 = 0
    n6 = 0
    for v in verts:
        d = len(adj[v])
        if d == 4:
            n4 += 1
        elif d == 5:
            n5 += 1
        elif d == 6:
            n6 += 1
        else:
            fail("Unexpected vertex degree outside {4,5,6}")
    check((n4, n5, n6) == (3, 6, 2), "Counterexample degree histogram != (3,6,2)")

    # Verify every vertex link is a single simple cycle
    for v in verts:
        ladj = {}
        for f in faces:
            if v in f:
                pair = [x for x in f if x != v]
                a, b = pair[0], pair[1]
                ladj.setdefault(a, []).append(b)
                ladj.setdefault(b, []).append(a)
        check(len(ladj) == len(adj[v]), "Vertex link size mismatch")
        for x in ladj:
            check(len(ladj[x]) == 2, "Vertex link not 2-regular")
        start = next(iter(ladj))
        seen = {start}
        stack = [start]
        while stack:
            cur = stack.pop()
            for nxt in ladj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        check(len(seen) == len(ladj), "Vertex link not connected")

    # Verify 3-connectedness: all 55 two-vertex deletions remain connected
    pair_count = 0
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            pair_count += 1
            banned = {verts[i], verts[j]}
            rem = [v for v in verts if v not in banned]
            start = rem[0]
            seen = {start}
            stack = [start]
            while stack:
                cur = stack.pop()
                for nxt in adj[cur]:
                    if nxt not in banned and nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            check(len(seen) == len(rem), "Graph disconnected after 2-vertex deletion")
    check(pair_count == 55, "2-vertex deletion pair count != 55")

    d_bar = Fraction(54, 11)
    var_362 = (
        3 * (Fraction(4, 1) - d_bar) ** 2
        + 6 * (Fraction(5, 1) - d_bar) ** 2
        + 2 * (Fraction(6, 1) - d_bar) ** 2
    )
    check(var_362 == Fraction(54, 11), "Counterexample variance != 54/11")
    check(var_362 > Fraction(32, 11), "Counterexample variance should exceed 32/11")

    # Reverse flip: replace (2,6,11),(2,7,11) by (2,6,7),(6,7,11) to attain (2,8,1)
    check((6, 7) not in edges, "Edge (6,7) must be absent from F_11 before flip")
    faces_min = [
        (2, 6, 7) if f == (2, 6, 11) else ((6, 7, 11) if f == (2, 7, 11) else f)
        for f in faces
    ]
    verts_m = sorted({v for f in faces_min for v in f})
    edges_m = sorted({tuple(sorted((f[i], f[(i + 1) % 3]))) for f in faces_min for i in range(3)})
    check(len(verts_m) == 11 and len(faces_min) == 18 and len(edges_m) == 27, "Min triangulation counts mismatch")
    check(len(verts_m) - len(edges_m) + len(faces_min) == 2, "Min triangulation Euler != 2")
    adj_m = {v: set() for v in verts_m}
    for u, v in edges_m:
        adj_m[u].add(v)
        adj_m[v].add(u)
    deg4_m = sorted(v for v in verts_m if len(adj_m[v]) == 4)
    deg5_m = sorted(v for v in verts_m if len(adj_m[v]) == 5)
    deg6_m = sorted(v for v in verts_m if len(adj_m[v]) == 6)
    check(deg4_m == [2, 5] and len(deg5_m) == 8 and deg6_m == [0], "Flipped triangulation degree histogram != (2,8,1)")
    for v in verts_m:
        ladj = {}
        for f in faces_min:
            if v in f:
                pair = [x for x in f if x != v]
                a, b = pair[0], pair[1]
                ladj.setdefault(a, []).append(b)
                ladj.setdefault(b, []).append(a)
        check(len(ladj) == len(adj_m[v]), "Flipped vertex link size mismatch")
        for x in ladj:
            check(len(ladj[x]) == 2, "Flipped vertex link not 2-regular")
        start = next(iter(ladj))
        seen = {start}
        stack = [start]
        while stack:
            cur = stack.pop()
            for nxt in ladj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        check(len(seen) == len(ladj), "Flipped vertex link not connected")
    for i in range(len(verts_m)):
        for j in range(i + 1, len(verts_m)):
            banned = {verts_m[i], verts_m[j]}
            rem = [v for v in verts_m if v not in banned]
            start = rem[0]
            seen = {start}
            stack = [start]
            while stack:
                cur = stack.pop()
                for nxt in adj_m[cur]:
                    if nxt not in banned and nxt not in seen:
                        seen.add(nxt)
                        stack.append(nxt)
            check(len(seen) == len(rem), "Flipped graph disconnected after 2-vertex deletion")
    var_281 = (
        2 * (Fraction(4, 1) - d_bar) ** 2
        + 8 * (Fraction(5, 1) - d_bar) ** 2
        + 1 * (Fraction(6, 1) - d_bar) ** 2
    )
    check(var_281 == Fraction(32, 11), "Flipped triangulation variance != 32/11")


def main():
    gate1_neutral_styx_polytope_and_count()
    gate2_charged_borane_styx_and_closo_b12h12()
    gate3_lipscomb_wade_mingos_bridge()
    gate4_deltahedron_euler_gauss_bonnet_and_variance_sos()
    gate5_3c2e_closed_and_open_huckel_spectra()
    gate6_weighted_3c2e_triangle_factorization_and_rational_bridge()
    gate7_n11_obstruction_and_variance_minimum()
    gate8_benchmark_tables_consistency()
    gate9_n11_362_triangulation_counterexample()
    sys.stdout.write("ALL 9 GATES PASSED: LIPSCOMB BORANES STYX WADE-MINGOS DELTAHEDRA AND 3C-2E HUCKEL VERIFIED\n")


if __name__ == "__main__":
    main()
