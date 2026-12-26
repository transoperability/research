"""Pure-rational exact verifier for:
The Coupled Positive-Negative Second-Difference Lemma, Exact Congruence-Mirror
Collisions, and Complementary Two-Block Strict-Floor Bounds for Diagonal
Partitions on the Lorentz Cut-Cone Boundary.

Standard library only: fractions.Fraction and sys.
Zero floating-point arithmetic, zero assert statements.
"""

from fractions import Fraction
import sys


def igcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def exact_rank_and_mirror(d, q1, q2, u1, u2, c):
    """Exact Gaussian elimination over Q (Fraction) on all balanced orbits,
    also checking whether col1 == col3 identically across all orbits."""
    pos = {}
    for a1 in range(d + 1):
        for a2 in range(d + 1):
            pos.setdefault(u1 * a1 + u2 * a2, []).append((a1, a2))

    basis = {}
    orbits = 0
    col1_eq_col3 = True
    for b1 in range(q1 + 1):
        for b2 in range(q2 + 1):
            alist = pos.get(b1 + c * b2)
            if alist is None:
                continue
            c3 = b1 * (q1 - b1)
            c4 = b2 * (q2 - b2)
            for a1, a2 in alist:
                orbits += 1
                c1 = a1 * (d - a1)
                c2 = a2 * (d - a2)
                if c1 != c3:
                    col1_eq_col3 = False
                if len(basis) < 4:
                    row = [Fraction(c1), Fraction(c2), Fraction(c3), Fraction(c4)]
                    for col, prow in basis.items():
                        if row[col] != 0:
                            fac = row[col]
                            row = [row[k] - fac * prow[k] for k in range(4)]
                    for k in range(4):
                        if row[k] != 0:
                            inv = Fraction(1, row[k])
                            basis[k] = [x * inv for x in row]
                            break
    return len(basis), orbits, col1_eq_col3


def has_three_noncollinear_coupled_pts(d, q2, u1, u2, c):
    """Check existence of 3 non-collinear coupled starting points (a1, a2) in
    [0..d-2] x [2..d] at b1 = 2*(u2 - u1) with 0 <= b2 <= q2."""
    du = u2 - u1
    b1 = 2 * du
    pts = []
    for a1 in range(0, d - 1):
        for a2 in range(2, d + 1):
            w = u1 * a1 + u2 * a2
            if w >= b1 and (w - b1) % c == 0:
                b2 = (w - b1) // c
                if 0 <= b2 <= q2:
                    pts.append((a1, a2))
    if len(pts) < 3:
        return False
    x0, y0 = pts[0]
    for i in range(1, len(pts)):
        dx1 = pts[i][0] - x0
        dy1 = pts[i][1] - y0
        for j in range(i + 1, len(pts)):
            dx2 = pts[j][0] - x0
            dy2 = pts[j][1] - y0
            if dx1 * dy2 - dy1 * dx2 != 0:
                return True
    return False


def suite_1_coupled_diff_identity():
    """Verify Theorem 1 (Coupled Positive-Negative Second-Difference Identity)
    across delta_u in [1..4] and 9 (d, q1, a1, a2, a1p, a2p) configurations."""
    checked = 0
    for du in range(1, 5):
        for d in (4, 6, 9):
            q1 = 2 * du + 3
            b1 = 2 * du
            for (a1, a2, a1p, a2p) in ((0, 2, 1, 3), (1, 3, 2, 2), (0, 3, 2, 4)):
                if a1p > d - 2 or a2p > d:
                    a1p, a2p = 1, 2
                # Second differences along (a1+t, a2-t, b1-t*du) for t=0,1,2
                c1 = [(a1 + t) * (d - a1 - t) for t in (0, 1, 2)]
                c2 = [(a2 - t) * (d - a2 + t) for t in (0, 1, 2)]
                c3 = [(b1 - t * du) * (q1 - b1 + t * du) for t in (0, 1, 2)]
                d2_1 = c1[0] - 2 * c1[1] + c1[2]
                d2_2 = c2[0] - 2 * c2[1] + c2[2]
                d2_3 = c3[0] - 2 * c3[1] + c3[2]
                if d2_1 != -2 or d2_2 != -2 or d2_3 != -2 * du * du:
                    return False, f"d2 mismatch du={du} d={d}"
                # First differences for (a1, a2) and (a1p, a2p) sharing b1
                d1_1 = c1[1] - c1[0]
                d1_2 = c2[1] - c2[0]
                d1_3 = c3[1] - c3[0]
                c1p = [(a1p + t) * (d - a1p - t) for t in (0, 1)]
                c2p = [(a2p - t) * (d - a2p + t) for t in (0, 1)]
                d1_1p = c1p[1] - c1p[0]
                d1_2p = c2p[1] - c2p[0]
                # Difference of first-diff equations cancels b1 identically:
                # (d1_1p - d1_1)*alpha1 + (d1_2p - d1_2)*alpha2 = 0
                if (d1_1p - d1_1) != -2 * (a1p - a1) or (d1_2p - d1_2) != 2 * (a2p - a2):
                    return False, f"d1 diff mismatch du={du} d={d}"
                if d1_3 != -du * (q1 - 2 * b1 + du):
                    return False, f"d1_3 mismatch du={du}"
                checked += 1
    return True, f"identities={checked}"


def suite_2_even_coprime_positive_flip():
    """Verify Theorem 2 (Unconditional Even-Sum Coprime Positive-Flip Theorem)
    across all s=2, q1 < 2c, S even, gcd(S/2, c)=1 for d in [4..12], 2d < Q <= 2d+15."""
    certs = 0
    for d in range(4, 13):
        for Q in range(2 * d + 1, 2 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q2 in range(2, Q - 1):
                if igcd(q2, d) != 1:
                    continue
                q1 = Q - q2
                dl = None
                for x in range(1, d):
                    if (Q + x * q2) % d == 0:
                        dl = x
                        break
                c = 1 + dl
                if q1 >= 2 * c:
                    continue
                W = q1 + c * q2
                S = W // d
                if S % 2 != 0:
                    continue
                u1 = S // 2
                if igcd(u1, c) != 1:
                    continue
                h = max(u1, c)
                if h > Q // 2:
                    return False, f"height fail d={d} q=({q1},{q2})"
                rk, _, _ = exact_rank_and_mirror(d, q1, q2, u1, u1, c)
                if rk != 4:
                    return False, f"rank fail d={d} q=({q1},{q2}) u=({u1},{u1}) c={c}"
                certs += 1
    return True, f"certs={certs} exceptions=0"


def suite_3_complementary_shift_and_noncollinear():
    """Verify Theorem 3(b) and the minimal t in {0, 1} shift rule across ALL
    s=2, q1 < 2c partitions for d in [4..12], 2d < Q <= 2d+15."""
    total = 0
    odd_noncollinear = 0
    shifted = 0
    for d in range(4, 13):
        for Q in range(2 * d + 1, 2 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q2 in range(2, Q - 1):
                if igcd(q2, d) != 1:
                    continue
                q1 = Q - q2
                dl = None
                for x in range(1, d):
                    if (Q + x * q2) % d == 0:
                        dl = x
                        break
                c = 1 + dl
                if q1 >= 2 * c:
                    continue
                W = q1 + c * q2
                S = W // d
                u1, u2 = S // 2, (S + 1) // 2
                did_shift = False
                if S % 2 == 0:
                    if igcd(u1, c) > 1:
                        u1 -= 1
                        u2 += 1
                        did_shift = True
                else:
                    if u1 % c == 0 or u2 % c == 0:
                        u1 -= 1
                        u2 += 1
                        did_shift = True
                    else:
                        if not has_three_noncollinear_coupled_pts(d, q2, u1, u2, c):
                            return False, f"collinear fail d={d} q=({q1},{q2})"
                        odd_noncollinear += 1
                if u1 < 1 or max(u1, u2, c) > Q // 2:
                    return False, f"height fail d={d} q=({q1},{q2})"
                rk, _, _ = exact_rank_and_mirror(d, q1, q2, u1, u2, c)
                if rk != 4:
                    return False, f"rank fail d={d} q=({q1},{q2}) u=({u1},{u2}) c={c}"
                total += 1
                if did_shift:
                    shifted += 1
    return True, f"total={total} odd_noncollinear={odd_noncollinear} shifted={shifted} exceptions=0"


def run_negative_control():
    """Falsification control: Theorem 3(a) odd-sum congruence-mirror collision on
    p=(5,5), q=(5,8), u=(4,5), v=(1,5) where b1 = 5 - a1 forces col1 == col3 identically."""
    rk, orbits, mirror = exact_rank_and_mirror(5, 5, 8, 4, 5, 5)
    print(
        f"NEGATIVE_CONTROL_RESULT: partition=(5,5;5,8) u=(4, 5) v=(1, 5) "
        f"orbits={orbits} col1_eq_col3={mirror} rank={rk} expected_full_rank=4"
    )
    if mirror and rk == 3:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: odd-sum congruence-mirror collision confirmed (exit 2)")
        return 2
    print("NEGATIVE_CONTROL_UNEXPECTED_RESULT")
    return 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        return run_negative_control()

    ok1, msg1 = suite_1_coupled_diff_identity()
    if not ok1:
        print(f"SUITE_1_COUPLED_DIFF_IDENTITY: FAIL {msg1}")
        return 1
    print(f"SUITE_1_COUPLED_DIFF_IDENTITY: PASS {msg1}")

    ok2, msg2 = suite_2_even_coprime_positive_flip()
    if not ok2:
        print(f"SUITE_2_EVEN_COPRIME_POSITIVE_FLIP: FAIL {msg2}")
        return 1
    print(f"SUITE_2_EVEN_COPRIME_POSITIVE_FLIP: PASS {msg2}")

    ok3, msg3 = suite_3_complementary_shift_and_noncollinear()
    if not ok3:
        print(f"SUITE_3_COMPLEMENTARY_SHIFT_ALL: FAIL {msg3}")
        return 1
    print(f"SUITE_3_COMPLEMENTARY_SHIFT_ALL: PASS {msg3}")

    print("ALL_SUITES_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
