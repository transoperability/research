"""Exact pure-rational verifier for unbounded obstruction gaps and dimensional
collapse on the Lorentz cut-cone boundary.

Standard library only (fractions, sys). Zero floats, zero assertions,
read-and-print only. Supports --negative for deliberate falsification (exit 2).
"""

from fractions import Fraction
import sys


def exact_det(matrix):
    """Exact Gaussian-elimination determinant over Q (Fraction)."""
    n = len(matrix)
    a = [[Fraction(x) for x in row] for row in matrix]
    sign = 1
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if a[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            sign = -sign
        piv_val = a[i][i]
        for r in range(i + 1, n):
            if a[r][i] != 0:
                fac = a[r][i] / piv_val
                for c in range(i, n):
                    a[r][c] -= fac * a[i][c]
    det = Fraction(sign)
    for i in range(n):
        det *= a[i][i]
    return det


def exact_rank(matrix):
    """Exact row-echelon rank over Q (Fraction)."""
    if not matrix:
        return 0
    rows = len(matrix)
    cols = len(matrix[0])
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for c in range(cols):
        piv = -1
        for i in range(r, rows):
            if a[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        if piv != r:
            a[r], a[piv] = a[piv], a[r]
        piv_val = a[r][c]
        for i in range(r + 1, rows):
            if a[i][c] != 0:
                fac = a[i][c] / piv_val
                for j in range(c, cols):
                    a[i][j] -= fac * a[r][j]
        r += 1
        if r == rows:
            break
    return r


def psi_image(p, q, a, b):
    """Diagonal cut-orbit image psi(a; b) in Z_{>= 0}^{r+s}."""
    return [a[i] * (p[i] - a[i]) for i in range(len(p))] + [
        b[j] * (q[j] - b[j]) for j in range(len(q))
    ]


def is_globally_balanced(p, q, u, v):
    lhs = sum(p[i] * u[i] for i in range(len(p)))
    rhs = sum(q[j] * v[j] for j in range(len(q)))
    return lhs == rhs


def check_witness(p, q, u, v, orbits):
    """Verify global balance, orbit bounds, orbit balance, and exact det."""
    if not is_globally_balanced(p, q, u, v):
        return (False, Fraction(0), "global_balance_failed")
    for a, b in orbits:
        if len(a) != len(p) or len(b) != len(q):
            return (False, Fraction(0), "dimension_mismatch")
        for i in range(len(p)):
            if a[i] < 0 or a[i] > p[i]:
                return (False, Fraction(0), "a_out_of_bounds")
        for j in range(len(q)):
            if b[j] < 0 or b[j] > q[j]:
                return (False, Fraction(0), "b_out_of_bounds")
        lhs = sum(u[i] * a[i] for i in range(len(p)))
        rhs = sum(v[j] * b[j] for j in range(len(q)))
        if lhs != rhs:
            return (False, Fraction(0), "orbit_balance_failed")
    mat = [psi_image(p, q, a, b) for a, b in orbits]
    det = exact_det(mat)
    if det == 0:
        return (False, det, "singular_matrix")
    return (True, abs(det), "ok")


def all_balanced_orbits_2x2(p, q, u, v):
    """Enumerate all balanced cut-orbits for a (2, 2) partition."""
    p1, p2 = p
    q1, q2 = q
    u1, u2 = u
    v1, v2 = v
    orbits = []
    for a2 in range(p2 + 1):
        for b2 in range(q2 + 1):
            for a1 in range(p1 + 1):
                rem = u1 * a1 + u2 * a2 - v2 * b2
                if rem >= 0 and rem % v1 == 0:
                    b1 = rem // v1
                    if 0 <= b1 <= q1:
                        orbits.append(([a1, a2], [b1, b2]))
    return orbits


def is_open2x2(p, q, u, v):
    orbits = all_balanced_orbits_2x2(p, q, u, v)
    mat = [psi_image(p, q, a, b) for a, b in orbits]
    return exact_rank(mat) == 4


def verify_suite_1():
    """Theorem 1: Exact unbounded obstruction gap on (2k+1, 2; 2k+2, 2).

    Certifies:
    - H_bal = 2 via u = (2, 2), v = (2, 1) for k = 1..100.
    - Closed-form 4-orbit witness at H* = ceil((2k+4)/3) with exact
      |det M| = 4 * w * (w - 1) for k = 1..100.
    - Exhaustive non-openness over all balanced (u; v) with height < H*
      for k = 1..12.
    """
    certs = 0
    for k in range(1, 101):
        p = [2 * k + 1, 2]
        q = [2 * k + 2, 2]
        if not is_globally_balanced(p, q, [2, 2], [2, 1]):
            return (False, certs, "H_bal witness failed at k=" + str(k))
        t = (k + 2) // 3
        w = k + 2 - t
        h_expected = (2 * k + 4 + 2) // 3
        u = [2 * t, 1]
        v = [2 * t - 1, w]
        if max(u[0], u[1], v[0], v[1]) != h_expected:
            return (False, certs, "height mismatch at k=" + str(k))
        orbits = [
            ([2 * t - 1, 0], [2 * t, 0]),
            ([2 * t - 2, 1], [2 * t - 1, 0]),
            ([w, 0], [w, 1]),
            ([w - 1, 1], [w - 1, 1]),
        ]
        ok, adet, msg = check_witness(p, q, u, v, orbits)
        if not ok or adet != Fraction(4 * w * (w - 1)):
            return (False, certs, "det mismatch at k=" + str(k) + ": " + msg)
        certs += 1

    # Exhaustive lower-bound check for k = 1..12
    exhaustive_checks = 0
    for k in range(1, 13):
        p = [2 * k + 1, 2]
        q = [2 * k + 2, 2]
        h_star = (2 * k + 4 + 2) // 3
        h_lim = h_star - 1
        for u1 in range(1, h_lim + 1):
            for u2 in range(1, h_lim + 1):
                for v1 in range(1, h_lim + 1):
                    rem = (2 * k + 1) * u1 + 2 * u2 - (2 * k + 2) * v1
                    if rem >= 2 and rem % 2 == 0:
                        v2 = rem // 2
                        if 1 <= v2 <= h_lim:
                            exhaustive_checks += 1
                            if is_open2x2(p, q, [u1, u2], [v1, v2]):
                                return (
                                    False,
                                    certs,
                                    "unexpected open witness below H* at k=" + str(k),
                                )
        certs += 1
    return (True, certs, "exhaustive_balanced_vectors_ruled_out=" + str(exhaustive_checks))


def verify_suite_2():
    """Theorem 2: Dimensional gap collapse on (2k+1, 2^{r-1}; 2k+2, 2^{r-1})
    for r = s in {3, 4, 5, 6} and k = 1..30 at height H* = H_bal = 2,
    with exact closed-form determinant |det M| = 4 * (2k + 1).
    """
    certs = 0
    for r in range(3, 7):
        for k in range(1, 31):
            p = [2 * k + 1] + [2] * (r - 1)
            q = [2 * k + 2] + [2] * (r - 1)
            u = [2, 2] + [1] * (r - 2)
            v = [2] + [1] * (r - 1)
            orbits = []
            # Row 1: (e_1; e_1)
            a = [0] * r
            b = [0] * r
            a[0] = 1
            b[0] = 1
            orbits.append((a, b))
            # Row 2: (e_2; e_1)
            a = [0] * r
            b = [0] * r
            a[1] = 1
            b[0] = 1
            orbits.append((a, b))
            # Rows 3..r: (e_i; e_2) for i = 2..r-1 (0-indexed)
            for i in range(2, r):
                a = [0] * r
                b = [0] * r
                a[i] = 1
                b[1] = 1
                orbits.append((a, b))
            # Rows r+1..2r-2: (e_3; e_j) for j = 2..r-1 (0-indexed)
            for j in range(2, r):
                a = [0] * r
                b = [0] * r
                a[2] = 1
                b[j] = 1
                orbits.append((a, b))
            # Row 2r-1: (e_1; e_2 + e_3)
            a = [0] * r
            b = [0] * r
            a[0] = 1
            b[1] = 1
            b[2] = 1
            orbits.append((a, b))
            # Row 2r: (2 e_1; e_1 + e_2 + e_3)
            a = [0] * r
            b = [0] * r
            a[0] = 2
            b[0] = 1
            b[1] = 1
            b[2] = 1
            orbits.append((a, b))

            ok, adet, msg = check_witness(p, q, u, v, orbits)
            expected_det = Fraction(4 * (2 * k + 1))
            if not ok or adet != expected_det:
                return (
                    False,
                    certs,
                    "collapse failed at r=" + str(r) + ", k=" + str(k) + ": " + msg,
                )
            certs += 1
    return (True, certs, "r_range=3..6, k_range=1..30")


def verify_suite_3():
    """Theorem 3: Two-parameter odd-shift gap cascade on (2k+1, 2; 2k+2m, 2)
    for m = 1..6 and k = m..50.

    Certifies:
    - H_bal <= 2m via u = (2, 2m), v = (2, 1).
    - Closed-form 4-orbit witness with t = floor((k+m+1)/(2m+1)),
      w = k + m + 1 - (2m - 1)*t >= 2t, height w <= LB + 2m - 2, and exact
      |det M| = 4 * (w*(w - 1) + (m - 1)*(4*t^2 + (4*t - 1)*(w - 2*t))).
    """
    certs = 0
    for m in range(1, 7):
        for k in range(m, 51):
            p = [2 * k + 1, 2]
            q = [2 * k + 2 * m, 2]
            if not is_globally_balanced(p, q, [2, 2 * m], [2, 1]):
                return (False, certs, "H_bal upper witness failed")
            t = (k + m + 1) // (2 * m + 1)
            w = k + m + 1 - (2 * m - 1) * t
            lb = (2 * k + 2 * m + 2 + 2 * m) // (2 * m + 1)
            if w < 2 * t or w < lb or w > lb + 2 * m - 2:
                return (False, certs, "height bound violated at m=" + str(m) + ", k=" + str(k))
            u = [2 * t, 1]
            v = [2 * t - 1, w]
            orbits = [
                ([2 * t - 1, 0], [2 * t, 0]),
                ([2 * t - 2, 1], [2 * t - 1, 0]),
                ([w, 0], [w, 1]),
                ([w - 1, 1], [w - 1, 1]),
            ]
            ok, adet, msg = check_witness(p, q, u, v, orbits)
            expected_det = Fraction(
                4 * (w * (w - 1) + (m - 1) * (4 * t * t + (4 * t - 1) * (w - 2 * t)))
            )
            if not ok or adet != expected_det:
                return (
                    False,
                    certs,
                    "2-param det mismatch at m=" + str(m) + ", k=" + str(k) + ": " + msg,
                )
            certs += 1
    return (True, certs, "m_range=1..6, k_range=m..50")


def run_negative_control():
    """Deliberate falsification control: equal-anchor weight u_1 = v_1 = 4
    on (9, 2; 10, 2) with u = (4, 3), v = (4, 1) satisfies global balance
    (9*4 + 2*3 = 42 = 10*4 + 2*1) but forces both size-2 columns to vanish
    identically (rank = 2 < 4), confirming Theorem 1's parity obstruction.
    Returns exit code 2 on expected falsification.
    """
    p = [9, 2]
    q = [10, 2]
    u = [4, 3]
    v = [4, 1]
    bal = is_globally_balanced(p, q, u, v)
    orbits = all_balanced_orbits_2x2(p, q, u, v)
    mat = [psi_image(p, q, a, b) for a, b in orbits]
    rk = exact_rank(mat)
    col2_zero = all(row[1] == 0 for row in mat)
    col4_zero = all(row[3] == 0 for row in mat)
    print(
        "NEGATIVE_CONTROL_RESULT: partition=(9,2;10,2) u=(4,3) v=(4,1) "
        + "balanced="
        + str(bal)
        + " orbits="
        + str(len(orbits))
        + " rank="
        + str(rk)
        + " col2_zero="
        + str(col2_zero)
        + " col4_zero="
        + str(col4_zero)
    )
    if bal and rk == 2 and col2_zero and col4_zero:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: rank<4 confirmed (exit 2)")
        return 2
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        return run_negative_control()

    ok1, c1, info1 = verify_suite_1()
    ok2, c2, info2 = verify_suite_2()
    ok3, c3, info3 = verify_suite_3()
    total = c1 + c2 + c3

    print("SUITE_1_EXACT_GAP_M1:", "PASS" if ok1 else "FAIL", "certs=" + str(c1), info1)
    print("SUITE_2_DIM_COLLAPSE:", "PASS" if ok2 else "FAIL", "certs=" + str(c2), info2)
    print("SUITE_3_ODD_SHIFT_2P:", "PASS" if ok3 else "FAIL", "certs=" + str(c3), info3)
    print("TOTAL_CERTIFICATES:", total)
    if ok1 and ok2 and ok3:
        print("ALL_SUITES_PASS")
        return 0
    print("VERIFICATION_FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
