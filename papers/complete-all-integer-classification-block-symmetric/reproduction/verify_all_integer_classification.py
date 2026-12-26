"""Exact rational verification for:
Complete All-Integer Classification of Block-Symmetric Open Realizability
on the Rank-Three Lorentz Cut-Cone Boundary via Prime Boundary Collapse.

Uses only Python standard library modules `fractions` and `sys`
(zero floating-point operations, zero `assert` statements).
"""

from fractions import Fraction
import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def mod_inv(a, p):
    # Extended Euclidean algorithm for modular inverse (a mod p != 0)
    a = a % p
    t, newt = 0, 1
    r, newr = p, a
    while newr != 0:
        q = r // newr
        t, newt = newt, t - q * newt
        r, newr = newr, r - q * newr
    if r != 1:
        fail("modular inverse does not exist for %d mod %d" % (a, p))
    if t < 0:
        t += p
    return t


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def quad_vec(p1, p2, p3, r1, r2, r3):
    return (
        Fraction(r1 * (p1 - r1)),
        Fraction(r2 * (p2 - r2)),
        Fraction(r3 * (p3 - r3)),
    )


def det3(v1, v2, v3):
    return (
        v1[0] * (v2[1] * v3[2] - v2[2] * v3[1])
        - v1[1] * (v2[0] * v3[2] - v2[2] * v3[0])
        + v1[2] * (v2[0] * v3[1] - v2[1] * v3[0])
    )


def check_balanced_orbit(p1, p2, p3, u, v, r1, r2, r3):
    if u < 1 or v < 1:
        fail("non-positive slope (%d,%d)" % (u, v))
    if not (1 <= r1 <= p1 - 1):
        fail("r1 out of bounds for (%d,%d,%d): r1=%d" % (p1, p2, p3, r1))
    if not (0 <= r2 <= p2 and 0 <= r3 <= p3):
        fail("r2/r3 out of bounds for (%d,%d,%d): (%d,%d)" % (p1, p2, p3, r2, r3))
    if (r2 == 0 and r3 == 0) or (r2 == p2 and r3 == p3):
        fail("trivial boundary orbit for (%d,%d,%d)" % (p1, p2, p3))
    lhs = Fraction(p1) * (Fraction(v) * Fraction(r2) + Fraction(u) * Fraction(r3))
    rhs = Fraction(r1) * (Fraction(v) * Fraction(p2) + Fraction(u) * Fraction(p3))
    if lhs != rhs:
        fail("unbalanced orbit (%d,%d,%d) for (%d,%d,%d) at (%d,%d)" % (r1, r2, r3, p1, p2, p3, u, v))


def check_witness(p1, p2, p3, u, v, orbits, expected_det=None):
    if len(orbits) != 3:
        fail("expected 3 orbits")
    vecs = []
    for (r1, r2, r3) in orbits:
        check_balanced_orbit(p1, p2, p3, u, v, r1, r2, r3)
        vecs.append(quad_vec(p1, p2, p3, r1, r2, r3))
    d = det3(vecs[0], vecs[1], vecs[2])
    if d == 0:
        fail("zero determinant for (%d,%d,%d) at (%d,%d)" % (p1, p2, p3, u, v))
    if expected_det is not None and d != Fraction(expected_det):
        fail("determinant mismatch for (%d,%d,%d): got %s expected %s" % (p1, p2, p3, d, expected_det))
    return d


def check_lemma1_same_layer(p1, p2, p3, u, v, r1, r2, r3):
    if (v * p2 + u * p3) % p1 != 0:
        fail("Lemma 1 divisibility failed for (%d,%d,%d) at (%d,%d)" % (p1, p2, p3, u, v))
    m = (v * p2 + u * p3) // p1
    if 2 * r1 == p1:
        fail("Lemma 1 requires 2*r1 != p1")
    orbits = [
        (r1, r2, r3),
        (r1, r2 - u, r3 + v),
        (r1, r2 - 2 * u, r3 + 2 * v),
    ]
    expected = Fraction(2 * u * v * m * r1 * (p1 - r1) * (p1 - 2 * r1))
    return check_witness(p1, p2, p3, u, v, orbits, expected_det=expected)


def check_lemma2_border_ray(p1, p2, p3, u, v, o3, mirror=False):
    if (v * p2 + u * p3) % p1 != 0:
        fail("Lemma 2 divisibility failed for (%d,%d,%d) at (%d,%d)" % (p1, p2, p3, u, v))
    m = (v * p2 + u * p3) // p1
    if not mirror:
        if m % v != 0:
            fail("Lemma 2 requires v | m")
        x = m // v
        orbits = [(1, x, 0), (2, 2 * x, 0), o3]
        r3 = o3[2]
        expected = -Fraction(2 * u * m * p3 * r3 * (p3 - r3), v * v)
    else:
        if m % u != 0:
            fail("Lemma 2 mirror requires u | m")
        y = m // u
        orbits = [(1, 0, y), (2, 0, 2 * y), o3]
        r2 = o3[1]
        expected = Fraction(2 * v * m * p2 * r2 * (p2 - r2), u * u)
    return check_witness(p1, p2, p3, u, v, orbits, expected_det=expected)


def witness_ppq(p, q):
    """Closed-form witness for (p, p, q) with prime p >= 11, q >= 2, p not| q."""
    a, s = divmod(q + 1, p)
    if s == 1:
        fail("p divides q in witness_ppq: p=%d q=%d" % (p, q))
    if 3 <= s <= (p - 1) // 2:
        k = p // s + 1
        orbs = [(1, s, a), (2, 2 * s, 2 * a), (k, k * s - p, k * a + 1)]
        exp = Fraction(-2 * p * (s - 2) * (s - 1) * (a * p + s))
        return check_witness(p, p, q, p, 1, orbs, expected_det=exp)
    if (p + 3) // 2 <= s <= (2 * p - 1) // 3:
        orbs = [(1, s, a), (2, 2 * s - p, 2 * a + 1), (3, 3 * s - p, 3 * a + 1)]
        exp = Fraction(-2 * p * (s - 2) * (a * p + s) * (p - 2 * s + 1))
        return check_witness(p, p, q, p, 1, orbs, expected_det=exp)
    if (2 * p + 1) // 3 <= s <= p - 3:
        sp = p - s
        k = p // sp + 1
        t = k * sp - p
        d1 = p - 3 * sp - 1
        u_shift = sp - 1 - t
        s3 = sp - 3
        if d1 < 0 or u_shift < 0 or s3 < 0:
            fail("shifted non-negativity failed for p=%d q=%d" % (p, q))
        q_num = (
            d1 * d1 * s3 + 2 * d1 * d1 + 3 * d1 * s3 * s3 + 15 * d1 * s3
            + 2 * d1 * u_shift + 18 * d1 + 2 * s3 * s3 * s3 + s3 * s3 * u_shift
            + 16 * s3 * s3 + s3 * u_shift * u_shift + 7 * s3 * u_shift
            + 42 * s3 + 2 * u_shift * u_shift + 12 * u_shift + 36
        )
        orbs = [(1, p - sp, a), (2, p - 2 * sp, 2 * a + 1), (k, 2 * p - k * sp, k * a + k - 2)]
        exp = Fraction(p * (a * p + p - sp) * q_num, sp)
        return check_witness(p, p, q, p, 1, orbs, expected_det=exp)
    if s == 2:
        orbs = [(1, (p + 3) // 2, a - 1), (2, 3, 2 * a), (3, (p + 9) // 2, 3 * a - 1)]
        exp = Fraction(4 * p * (p - 1) * (a * p + 3))
        return check_witness(p, p, q, p, 2, orbs, expected_det=exp)
    if s == (p + 1) // 2:
        if p % 4 == 1:
            orbs = [(1, (p + 3) // 4, a), (2, (p + 3) // 2, 2 * a), (4, 3, 4 * a + 2)]
            exp = -Fraction(p * (p - 5) * (p - 1) * (2 * a * p + p + 3), 8)
            return check_witness(p, p, q, p, 2, orbs, expected_det=exp)
        else:
            orbs = [(2, (p + 3) // 2, 2 * a), (3, (p + 9) // 4, 3 * a + 1), (4, 3, 4 * a + 2)]
            exp = Fraction(p * (p - 7) * (p - 3) * (2 * a * p + p + 3), 8)
            return check_witness(p, p, q, p, 2, orbs, expected_det=exp)
    if s == p - 2:
        orbs = [(1, (p - 1) // 2, a), (2, p - 1, 2 * a), (3, (p - 3) // 2, 3 * a + 2)]
        exp = Fraction(-p * (p - 5) * (p - 3) * (a * p + p - 1))
        return check_witness(p, p, q, p, 2, orbs, expected_det=exp)
    if s == p - 1:
        if p % 3 == 2:
            orbs = [(1, (p + 1) // 3, a), (3, 1, 3 * a + 3), (6, 2, 6 * a + 6)]
        else:
            orbs = [(2, (p + 2) // 3, 2 * a + 1), (3, 1, 3 * a + 3), (6, 2, 6 * a + 6)]
        exp = Fraction(12 * p * (a * p + p + 1))
        return check_witness(p, p, q, p, 3, orbs, expected_det=exp)
    if s == 0:
        if p % 3 == 1:
            orbs = [(1, (p + 2) // 3, a - 1), (2, (2 * p + 4) // 3, 2 * a - 2), (3, 2, 3 * a)]
            exp = -Fraction(2 * p * (p - 4) * (p - 1) * (a * p + 2), 3)
        else:
            orbs = [(2, (p + 4) // 3, 2 * a - 1), (3, 2, 3 * a), (4, (2 * p + 8) // 3, 4 * a - 2)]
            exp = Fraction(2 * p * (p - 5) * (p - 2) * (a * p + 2), 3)
        return check_witness(p, p, q, p, 3, orbs, expected_det=exp)
    fail("unhandled s=%d for p=%d q=%d" % (s, p, q))


def verify_boundary_I(primes):
    count_Ia = 0
    count_Ib = 0
    count_Ic = 0
    for p in primes:
        # I(a): p | p2 and p | p3
        for b in range(1, 5):
            for a in range(b, 6):
                check_lemma1_same_layer(p, a * p, b * p, 1, 1, 1, a + b, 0)
                count_Ia += 1
        # I(b): p | p2, p not| p3, 2 <= p3 < p2
        for a in range(1, 5):
            p2 = a * p
            for p3 in range(2, p2):
                if p3 % p == 0:
                    continue
                if a >= 3:
                    m = a + p3
                    r1 = (2 * p + m - 1) // m
                    r3 = min(p3 - 2, (m * r1 - 2 * p) // p)
                    r2 = m * r1 - p * r3
                    check_lemma1_same_layer(p, p2, p3, p, 1, r1, r2, r3)
                elif a == 2:
                    if p3 <= p - 2:
                        r1 = p // (2 + p3) + 1
                        r2 = r1 * (2 + p3) - p
                        check_lemma2_border_ray(p, p2, p3, p, 1, (r1, r2, 1), mirror=False)
                    else:
                        v = (-p3 * mod_inv(2, p)) % p
                        y = (2 * v + p3) // p
                        r1 = (v + y - 1) // y
                        r3 = r1 * y - v
                        check_lemma2_border_ray(p, p2, p3, p, v, (r1, p, r3), mirror=True)
                else:
                    witness_ppq(p, p3)
                count_Ib += 1
        # I(c): p not| p2, p | p3, p2 > p3
        for b in range(1, 5):
            p3 = b * p
            for p2 in range(p3 + 1, p3 + 3 * p):
                if p2 % p == 0:
                    continue
                if b >= 3:
                    m = p2 + b
                    check_lemma1_same_layer(p, p2, p3, 1, p, 1, m // p, m % p)
                elif b == 2:
                    u = (-p2 * mod_inv(2, p)) % p
                    x = (p2 + 2 * u) // p
                    r1 = (u + x - 1) // x
                    r2 = r1 * x - u
                    check_lemma2_border_ray(p, p2, p3, u, p, (r1, r2, p), mirror=False)
                else:
                    # By (p2, p3)-symmetry, (p, p2, p) is equivalent to (p, p, p2)
                    witness_ppq(p, p2)
                count_Ic += 1
    return count_Ia, count_Ib, count_Ic


def verify_boundary_II(primes):
    count = 0
    for p in primes:
        for p3 in range(2, 3 * p):
            if p3 % p == 0:
                continue
            for p2 in range(p3, 3 * p3):
                if (p2 - p3) % p != 0:
                    continue
                if (p2, p3) == (2, 2) or (p2, p3) == (3, 3):
                    continue
                if p3 >= 2 * p - 2:
                    # II(a): single-line Lemma 1
                    m = ((p - 1) * p2 + p3) // p
                    check_lemma1_same_layer(p, p2, p3, 1, p - 1, p - 1, m, 0)
                elif p2 > p3:
                    c = (p2 - p3) // p
                    if c >= 2:
                        # II(b) c >= 2: Lemma 1 at (p-1, 1) with r1 = 2
                        m = p3 + c
                        r3 = 0 if 2 * m <= p2 else 1
                        r2 = 2 * m - (p - 1) * r3
                        check_lemma1_same_layer(p, p2, p3, p - 1, 1, 2, r2, r3)
                    else:
                        # c == 1: p2 = p3 + p
                        if p3 >= p + 1:
                            orbs = [(1, p3 + 1, 0), (1, p3 + 2 - p, 1), (2, 2 * p3 + 3 - p, 1)]
                            exp = Fraction(2 * (p - 1) * (p3 - 1) * (p3 + 1) * (p3 + 1 - p))
                            check_witness(p, p2, p3, p - 1, 1, orbs, expected_det=exp)
                        elif p3 == p - 1:
                            check_lemma2_border_ray(p, p2, p3, p - 2, 2, (2, 3, 2), mirror=False)
                        else:
                            # (p+1)/2 <= p3 <= p - 2
                            check_lemma2_border_ray(p, p2, p3, p - 1, 1, (2, 2 * p3 + 3 - p, 1), mirror=False)
                else:
                    # II(d): diagonal p2 = p3 = k, 4 <= k <= 2p - 3, p not| k
                    k = p2
                    if (p - 1) % k == 0:
                        d = (p - 1) // k
                        orbs = [(k - 1, 0, k), (d + 1, 1, 2), (2 * d + 2, 2, 4)]
                        exp = Fraction(-4 * k * (k - 1) * (d * k - k + 2))
                        check_witness(p, k, k, k - 1, p - k + 1, orbs, expected_det=exp)
                    elif (p - 2) % k == 0:
                        d = (p - 2) // k
                        if k >= 6:
                            orbs = [(k - 1, 0, k), (d + 2, 1, 3), (2 * d + 4, 2, 6)]
                            exp = Fraction(-12 * k * (k - 1) * (d * k - k + 3))
                            check_witness(p, k, k, k - 1, p - k + 1, orbs, expected_det=exp)
                        else:
                            # k == 5 (k == 4 impossible since p is odd)
                            orbs = [(4, 0, 5), (d + 2, 1, 3), (2 * d, 2, 1)]
                            exp = Fraction(-80 * (5 * d - 2))
                            check_witness(p, 5, 5, 4, p - 4, orbs, expected_det=exp)
                    else:
                        r1a = (p - 1) // k + 1
                        r3a = k * r1a - (p - 1)
                        r1b = (2 * (p - 1)) // k + 1
                        r3b = k * r1b - 2 * (p - 1)
                        if 2 * r3a <= k:
                            exp = Fraction(2 * (p - 1) * r3a * k * (1 - r3a))
                        else:
                            s_rem = k - r3a
                            exp = Fraction(2 * (p - 1) * s_rem * k * (1 - s_rem))
                        check_witness(p, k, k, 1, p - 1, [(1, 0, k), (r1a, 1, r3a), (r1b, 2, r3b)], expected_det=exp)
                count += 1
    return count


def verify_boundary_III(primes):
    count = 0
    for p in primes:
        v = (p - 1) // 2
        for p3 in range(2, 4 * p):
            if p3 % p == 0:
                continue
            for p2 in range(p3 + 1, 2 * p3):
                if (p2 - 2 * p3) % p != 0:
                    continue
                if p3 < p + 1:
                    fail("Boundary III automatic lower bound p3 >= p+1 violated")
                m = (v * p2 + p3) // p
                check_lemma1_same_layer(p, p2, p3, 1, v, v, m, 0)
                count += 1
    return count


def verify_boundary_IV(primes):
    count = 0
    for p in primes:
        u = (p - 1) // 2
        for p3 in range(2, 5 * p):
            if p3 % p == 0:
                continue
            max_p2 = ((p - 1) * p3 - 1) // (p - 2)
            for p2 in range(p3 + 1, max_p2 + 1):
                if (2 * p2 - p3) % p != 0:
                    continue
                if p2 < p + 1:
                    fail("Boundary IV automatic lower bound p2 >= p+1 violated")
                m = (p2 + u * p3) // p
                check_lemma1_same_layer(p, p2, p3, u, 1, u, p - 1, m - 2)
                count += 1
    return count


def run_negative_controls():
    # Negative control: degenerate zero-determinant triple at (11, 21, 10) on slope (10, 1)
    # [(1, 11, 0), (1, 1, 1), (2, 12, 1)] is balanced but has rank 2 (det == 0).
    check_witness(11, 21, 10, 10, 1, [(1, 11, 0), (1, 1, 1), (2, 12, 1)])
    fail("negative control unexpectedly passed")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        run_negative_controls()
        sys.exit(0)

    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    c_Ia, c_Ib, c_Ic = verify_boundary_I(primes)
    c_II = verify_boundary_II(primes)
    c_III = verify_boundary_III(primes)
    c_IV = verify_boundary_IV(primes)
    total = c_Ia + c_Ib + c_Ic + c_II + c_III + c_IV

    sys.stdout.write("PRIMES_TESTED: %d (p in {11..47})\n" % len(primes))
    sys.stdout.write("BOUNDARY_I_CERTIFIED: %d (Ia=%d, Ib=%d, Ic=%d)\n" % (c_Ia + c_Ib + c_Ic, c_Ia, c_Ib, c_Ic))
    sys.stdout.write("BOUNDARY_II_CERTIFIED: %d\n" % c_II)
    sys.stdout.write("BOUNDARY_III_CERTIFIED: %d\n" % c_III)
    sys.stdout.write("BOUNDARY_IV_CERTIFIED: %d\n" % c_IV)
    sys.stdout.write("TOTAL_BOUNDARY_WITNESSES_EXACT_DET: %d\n" % total)
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
