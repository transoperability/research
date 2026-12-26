"""Exact rational verification for:
Exact Obstruction Collapse for All 7-Smooth Integers p_1 >= 11,
Universal Master Realization Lemma, and Sharp Prime Reduction.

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
    if not (1 <= r1 <= p1 - 1):
        fail("r1 out of bounds for (%d,%d,%d): r1=%d" % (p1, p2, p3, r1))
    if not (0 <= r2 <= p2 and 0 <= r3 <= p3):
        fail("r2/r3 out of bounds for (%d,%d,%d)" % (p1, p2, p3))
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


def apply_master_lemma(p1, p2, p3, u, v, m):
    if u < 1 or v < 1 or m < 1:
        fail("master lemma requires positive u,v,m")
    if v * p2 + u * p3 != m * p1:
        fail("master lemma equation failed: %d*%d + %d*%d != %d*%d" % (v, p2, u, p3, m, p1))
    if 2 * v > p1 - 1:
        fail("master lemma 2v <= p1-1 failed")
    if 2 * m > p2:
        fail("master lemma 2m <= p2 failed")
    g = igcd(v, m)
    g1 = igcd(g, u)
    g2 = g // g1
    if g2 % p3 == 0:
        fail("master lemma p3 | g2 failed")
    if not (1 <= g2 <= p3 - 1):
        fail("master lemma g2 range failed")
    # Find unique r2 in [0, m//g - 1] with v*r2 + u*g2 == 0 (mod m)
    r2_found = None
    limit = m // g
    for r2 in range(limit):
        if (v * r2 + u * g2) % m == 0:
            r2_found = r2
            break
    if r2_found is None:
        fail("master lemma congruence had no solution")
    r1_found = (v * r2_found + u * g2) // m
    o1 = (v, m, 0)
    o2 = (2 * v, 2 * m, 0)
    o3 = (r1_found, r2_found, g2)
    expected_det = -2 * v * m * u * p3 * g2 * (p3 - g2)
    check_witness(p1, p2, p3, u, v, [o1, o2, o3], expected_det=expected_det)
    return expected_det


def exact_rank_at_slope(p1, p2, p3, u, v):
    L = v * p2 + u * p3
    vecs = []
    seen = set()
    for r2 in range(p2 + 1):
        for r3 in range(p3 + 1):
            if (r2 == 0 and r3 == 0) or (r2 == p2 and r3 == p3):
                continue
            num = p1 * (v * r2 + u * r3)
            if num % L == 0:
                r1 = num // L
                if 1 <= r1 <= p1 - 1:
                    q = quad_vec(p1, p2, p3, r1, r2, r3)
                    if q not in seen:
                        seen.add(q)
                        vecs.append(q)
    n = len(vecs)
    if n == 0:
        return 0
    # Check rank 3
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if det3(vecs[i], vecs[j], vecs[k]) != 0:
                    return 3
    # Check rank 2
    for i in range(n):
        a = vecs[i]
        for j in range(i + 1, n):
            b = vecs[j]
            if (
                a[1] * b[2] - a[2] * b[1] != 0
                or a[2] * b[0] - a[0] * b[2] != 0
                or a[0] * b[1] - a[1] * b[0] != 0
            ):
                return 2
    return 1


def verify_universal_3k_3_3():
    count = 0
    for k in range(2, 51):
        p1 = 3 * k
        u = k - 1
        v = 1
        orbits = [(1, 1, 0), (2, 2, 0), (u, 0, 1)]
        check_witness(p1, 3, 3, u, v, orbits, expected_det=4 * (3 - p1))
        count += 1
    print("CHECK_1_UNIVERSAL_3K_3_3: PASS (k=2..50, %d values, exact det=4(3-3k))" % count)


def verify_smooth7_generators():
    # 13 explicit witnesses for minimal 7-smooth generators
    explicit = [
        (16, 5, 2, 3, 2, [(2, 1, 0), (3, 0, 1), (4, 2, 0)], 24),
        (20, 5, 2, 5, 2, [(2, 1, 0), (4, 2, 0), (5, 0, 1)], -40),
        (21, 3, 3, 1, 1, [(7, 0, 2), (7, 1, 1), (7, 2, 0)], -392),
        (21, 7, 3, 7, 3, [(3, 2, 0), (5, 1, 1), (6, 4, 0)], 504),
        (21, 7, 5, 1, 1, [(7, 0, 4), (7, 1, 3), (7, 2, 2)], -784),
        (25, 5, 2, 5, 3, [(3, 1, 0), (5, 0, 1), (6, 2, 0)], 60),
        (25, 5, 3, 5, 2, [(2, 1, 0), (4, 2, 0), (5, 0, 1)], -120),
        (25, 5, 4, 5, 1, [(1, 1, 0), (2, 2, 0), (5, 0, 1)], -120),
        (25, 6, 5, 4, 5, [(2, 0, 1), (4, 0, 2), (5, 2, 0)], 480),
        (27, 7, 3, 2, 3, [(2, 0, 1), (3, 1, 0), (4, 0, 2)], -504),
        (35, 7, 5, 7, 5, [(5, 2, 0), (6, 1, 1), (7, 0, 2)], 2800),
        (49, 7, 3, 7, 4, [(4, 1, 0), (7, 0, 1), (8, 2, 0)], 336),
        (49, 7, 5, 7, 2, [(2, 1, 0), (4, 2, 0), (7, 0, 1)], -560),
    ]
    for (p1, p2, p3, u, v, orbs, edet) in explicit:
        check_witness(p1, p2, p3, u, v, orbs, expected_det=edet)

    # Infinite family (25, p2, 5) for p2 >= 7, 5 nmid p2 via Master Lemma at v=5
    fam_count = 0
    for p2 in range(7, 201):
        if p2 % 5 == 0:
            continue
        m = (p2 // 5) + 1
        if m % 5 == 0:
            m += 1
        u = 5 * m - p2
        d = apply_master_lemma(25, p2, 5, u, 5, m)
        if d != -200 * m * u:
            fail("expected det -200*m*u for (25,%d,5)" % p2)
        fam_count += 1

    # Exhaustive 7-smooth lattice coverage check for 11 <= n <= 10000
    smooth_count = 0
    for n in range(11, 10001):
        tmp = n
        for q in (2, 3, 5, 7):
            while tmp % q == 0:
                tmp //= q
        if tmp != 1:
            continue
        smooth_count += 1
        if n % 6 == 0:
            covered = (n >= 12)
        elif n % 2 == 0:
            covered = (n % 14 == 0) or (n % 16 == 0) or (n % 20 == 0) or (n % 50 == 0)
        elif n % 3 == 0:
            covered = (n % 15 == 0) or (n % 21 == 0) or (n % 27 == 0)
        else:
            covered = (n % 25 == 0) or (n % 35 == 0) or (n % 49 == 0)
        if not covered:
            fail("7-smooth integer n=%d not covered by minimal generators" % n)

    print(
        "CHECK_2_SMOOTH7_COLLAPSE: PASS (13 explicit witnesses, %d pairs for (25,p2,5) det=-200mu, %d 7-smooth integers in [11,10000] covered)"
        % (fam_count, smooth_count)
    )


def verify_prime_reduction():
    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
    outer_count = 0
    inner_generic_count = 0
    boundary_count = 0

    for p in primes:
        # Part (a): outer region p2 >= 3*p3, p nmid p3, via v=1
        for p3 in range(2, 13):
            if p3 % p == 0:
                continue
            for p2 in range(3 * p3, 3 * p3 + 16):
                # find m in (p2//p, p2//2] with m*p == p2 (mod p3)
                m_found = None
                for m in range(p2 // p + 1, p2 // 2 + 1):
                    if (m * p - p2) % p3 == 0:
                        m_found = m
                        break
                if m_found is None:
                    fail("Part (a) no m for (%d,%d,%d)" % (p, p2, p3))
                u = (m_found * p - p2) // p3
                apply_master_lemma(p, p2, p3, u, 1, m_found)
                outer_count += 1

        # Parts (b) and (c): inner strip p3 <= p2 < 3*p3, p nmid p2, p3
        for p3 in range(2, 26):
            if p3 % p == 0:
                continue
            inv_p3 = pow(p3, p - 2, p)
            for p2 in range(p3, 3 * p3):
                if p2 % p == 0:
                    continue
                c = (-p2 * inv_p3) % p
                if 1 <= c <= (p - 3) // 2:
                    v = 1
                    u = c
                    m = (v * p2 + u * p3) // p
                    apply_master_lemma(p, p2, p3, u, v, m)
                    inner_generic_count += 1
                elif (p + 1) // 2 <= c <= p - 3:
                    d = p - c
                    v = p // d
                    u = p - v * d
                    m = (v * p2 + u * p3) // p
                    if not (m < p3):
                        fail("miracle bound m < p3 violated at (%d,%d,%d)" % (p, p2, p3))
                    apply_master_lemma(p, p2, p3, u, v, m)
                    inner_generic_count += 1
                elif c == p - 2 and p2 >= 2 * p3:
                    v = 1
                    u = p - 2
                    m = (v * p2 + u * p3) // p
                    apply_master_lemma(p, p2, p3, u, v, m)
                    boundary_count += 1
                elif c == (p - 1) // 2 and (p - 2) * p2 >= (p - 1) * p3:
                    v = 1
                    u = (p - 1) // 2
                    m = (v * p2 + u * p3) // p
                    apply_master_lemma(p, p2, p3, u, v, m)
                    boundary_count += 1

    print(
        "CHECK_3_PRIME_REDUCTION: PASS (12 primes 11..53; outer=%d, inner_generic=%d with m<p3, half_boundaries=%d)"
        % (outer_count, inner_generic_count, boundary_count)
    )


def main():
    if "--negative" in sys.argv:
        # Inject a false rank-3 claim for (25, 2, 2) at slope (1, 1) (actual rank <= 2)
        rk = exact_rank_at_slope(25, 2, 2, 1, 1)
        if rk < 3:
            fail("negative control rejected false rank-3 claim for (25,2,2) at (1,1): actual rank=%d" % rk)
        fail("negative control unexpected rank 3")

    verify_universal_3k_3_3()
    verify_smooth7_generators()
    verify_prime_reduction()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
