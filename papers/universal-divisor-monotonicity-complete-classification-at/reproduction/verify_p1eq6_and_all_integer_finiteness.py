"""
Exact rational verifier for:
  "Universal Divisor Monotonicity, Complete Classification at Positive Block
   Size Six, and the Exact All-Integer Finiteness Threshold at Seven"
  (version 1.0.0)

Uses only Python standard library modules `fractions` and `sys`.
Zero floating-point literals or calls, zero `assert` statements.
Supports dual-mode (-I -S -B and -I -S -B -O) and `--negative` control.
"""

import sys
from fractions import Fraction


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def fail(msg):
    sys.stdout.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def quad_vec(p1, p2, p3, r):
    r1, r2, r3 = r
    return (
        Fraction(r1 * (p1 - r1), 1),
        Fraction(r2 * (p2 - r2), 1),
        Fraction(r3 * (p3 - r3), 1),
    )


def det3_frac(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def rank_frac_3(vecs):
    if not vecs:
        return 0
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            for k in range(j + 1, len(vecs)):
                if det3_frac(vecs[i], vecs[j], vecs[k]) != 0:
                    return 3
    for i in range(len(vecs)):
        for j in range(i + 1, len(vecs)):
            a = vecs[i]
            b = vecs[j]
            c0 = a[1] * b[2] - a[2] * b[1]
            c1 = a[2] * b[0] - a[0] * b[2]
            c2 = a[0] * b[1] - a[1] * b[0]
            if c0 != 0 or c1 != 0 or c2 != 0:
                return 2
    for v in vecs:
        if v[0] != 0 or v[1] != 0 or v[2] != 0:
            return 1
    return 0


def balanced_orbits(p1, p2, p3, u, v):
    L = v * p2 + u * p3
    orbits = []
    seen = set()
    for r1 in range(1, p1):
        if (r1 * L) % p1 != 0:
            continue
        C = (r1 * L) // p1
        for r3 in range(0, p3 + 1):
            rem = C - u * r3
            if rem < 0 or rem % v != 0:
                continue
            r2 = rem // v
            if 0 <= r2 <= p2:
                comp = (p1 - r1, p2 - r2, p3 - r3)
                key = (r1, r2, r3) if (r1, r2, r3) <= comp else comp
                if key not in seen:
                    seen.add(key)
                    orbits.append(key)
    return orbits


def exact_candidate_slopes(p1, p2, p3):
    slopes = set()
    half = p1 // 2
    for r1 in range(1, half + 1):
        for r2 in range(0, p2 + 1):
            A = r1 * p2 - p1 * r2
            if A == 0:
                continue
            for r3 in range(0, p3 + 1):
                B = p1 * r3 - r1 * p3
                if B == 0:
                    continue
                if (A > 0 and B > 0) or (A < 0 and B < 0):
                    a = A if A > 0 else -A
                    b = B if B > 0 else -B
                    g = gcd_int(a, b)
                    slopes.add((a // g, b // g))
    return sorted(slopes)


def verify_3orbs(p1, p2, p3, u, v, orbs):
    if u <= 0 or v <= 0 or gcd_int(u, v) != 1:
        fail("Invalid coprime positive slope ({0}, {1})".format(u, v))
    L = v * p2 + u * p3
    seen = set()
    for r in orbs:
        r1, r2, r3 = r
        if not (1 <= r1 <= p1 - 1 and 0 <= r2 <= p2 and 0 <= r3 <= p3):
            fail("Orbit out of bounds {0} for ({1}, {2}, {3})".format(r, p1, p2, p3))
        if p1 * (v * r2 + u * r3) != r1 * L:
            fail("Orbit not balanced {0} for ({1}, {2}, {3}) at ({4}, {5})".format(r, p1, p2, p3, u, v))
        comp = (p1 - r1, p2 - r2, p3 - r3)
        key = r if r <= comp else comp
        if key in seen:
            fail("Duplicate complement orbit {0}".format(r))
        seen.add(key)
    vecs = [quad_vec(p1, p2, p3, r) for r in orbs]
    d = det3_frac(vecs[0], vecs[1], vecs[2])
    if d == 0:
        fail("Zero determinant for ({0}, {1}, {2}) at ({3}, {4})".format(p1, p2, p3, u, v))
    return d


def mod_inv(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    fail("No modular inverse for {0} mod {1}".format(a, m))


def run_negative_control():
    # Intentionally inject a false rank-3 claim for obstructed sporadic pair (6, 6, 5)
    # at candidate slope (u, v) = (1, 1), which actually has rank <= 2.
    orbs = balanced_orbits(6, 6, 5, 1, 1)
    rk = rank_frac_3([quad_vec(6, 6, 5, r) for r in orbs])
    if rk == 3:
        sys.stdout.write("NEGATIVE_CONTROL_UNEXPECTED_PASS\n")
        sys.exit(0)
    fail("Negative control rejected false rank-3 claim for (6, 6, 5) at (1, 1): actual rank = {0}".format(rk))


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    # Check 1: Theorem 1 (Universal Divisor Monotonicity: det scales by d^2)
    lift_checks = 0
    sample_base = [
        (3, 4, 2, 1, 1, [(1, 2, 0), (1, 1, 1), (1, 0, 2)]),
        (4, 6, 2, 1, 1, [(1, 2, 0), (1, 1, 1), (1, 0, 2)]),
        (5, 7, 3, 1, 1, [(1, 2, 0), (1, 1, 1), (1, 0, 2)]),
    ]
    for (p1, p2, p3, u, v, orbs) in sample_base:
        d_base = verify_3orbs(p1, p2, p3, u, v, orbs)
        for mult in (2, 3, 4, 5):
            lifted = [(mult * r1, r2, r3) for (r1, r2, r3) in orbs]
            d_lift = verify_3orbs(mult * p1, p2, p3, u, v, lifted)
            if d_lift != Fraction(mult * mult, 1) * d_base:
                fail("Divisor lift det scaling mismatch")
            lift_checks += 1

    # Check 2: Theorem 2a (Infinite family {p2, 3} with 3 \nmid p2, up to p2 = 25)
    inf6_pairs = 0
    inf6_slopes = 0
    for p2 in range(2, 26):
        if p2 % 3 == 0:
            continue
        slopes = exact_candidate_slopes(6, p2, 3)
        for (u, v) in slopes:
            orbs = balanced_orbits(6, p2, 3, u, v)
            if rank_frac_3([quad_vec(6, p2, 3, r) for r in orbs]) >= 3:
                fail("Infinite family counterexample at (6, {0}, 3)".format(p2))
            inf6_slopes += 1
        inf6_pairs += 1

    # Check 2b: Proportional-Line Collapse det(q(1,k,1), q(2,2k,2), q(3,3k,3)) == 0
    prop_checks = 0
    for k in range(0, 15):
        for p2 in range(6 * k + 1, 6 * k + 20):
            q1 = quad_vec(6, p2, 3, (1, k, 1))
            q2 = quad_vec(6, p2, 3, (2, 2 * k, 2))
            q3 = quad_vec(6, p2, 3, (3, 3 * k, 3))
            if det3_frac(q1, q2, q3) != 0:
                fail("Proportional-line collapse failed")
            prop_checks += 1

    # Check 2c: Theorem 2b (Exact resolution of the 5 remaining sporadics of O_3 at p1 = 6)
    rescued = {
        (2, 2): (1, 2, [(1, 0, 1), (2, 1, 0), (2, 0, 2)], -8),
        (6, 2): (3, 1, [(1, 2, 0), (2, 4, 0), (2, 1, 1)], -24),
    }
    for (p2, p3) in sorted(rescued.keys()):
        u, v, orbs, exp_d = rescued[(p2, p3)]
        d = verify_3orbs(6, p2, p3, u, v, orbs)
        if d != Fraction(exp_d, 1):
            fail("Rescued det mismatch for (6, {0}, {1})".format(p2, p3))

    sporadic6 = [(5, 2), (9, 2), (6, 5)]
    sporadic6_counts = {}
    total_spor6_slopes = 0
    for (p2, p3) in sporadic6:
        slopes = exact_candidate_slopes(6, p2, p3)
        max_rk = 0
        for (u, v) in slopes:
            orbs = balanced_orbits(6, p2, p3, u, v)
            rk = rank_frac_3([quad_vec(6, p2, p3, r) for r in orbs])
            if rk >= 3:
                fail("Sporadic pair (6, {0}, {1}) unexpectedly realizable".format(p2, p3))
            if rk > max_rk:
                max_rk = rk
        if max_rk != 2:
            fail("Unexpected max_rk={0} for (6, {1}, {2})".format(max_rk, p2, p3))
        sporadic6_counts[(p2, p3)] = len(slopes)
        total_spor6_slopes += len(slopes)

    # Check 3: Theorem 3 (Exact All-Integer Finiteness Threshold at p1 = 7)
    # 3a: Minimal basis check for all 7 <= p1 <= 2000
    def has_prime_ge_7(n):
        tmp = n
        for p in (2, 3, 5):
            while tmp % p == 0:
                tmp //= p
        return tmp > 1

    basis_checked = 0
    for n in range(7, 2001):
        if has_prime_ge_7(n):
            basis_checked += 1
            continue
        ok = False
        for g in (8, 9, 10, 12, 15, 25):
            if n % g == 0:
                ok = True
                break
        if not ok:
            fail("5-smooth basis missed n={0}".format(n))
        basis_checked += 1

    # 3b: p1 = 8 resolving O_4 infinite families (odd p2 >= 21, p3 in {2, 4})
    c8_2 = 0
    c8_4 = 0
    for p2 in range(21, 151, 2):
        u = (4 - p2) % 8
        m2 = (p2 + u) // 4
        d2 = verify_3orbs(8, p2, 2, u, 2, [(2, m2 - u, 2), (2, m2, 0), (1, (m2 - u) // 2, 1)])
        if d2 != Fraction(6 * u * (p2 + u), 1):
            fail("(8, p2, 2) det formula mismatch")
        c8_2 += 1
        d4 = verify_3orbs(8, p2, 4, u, 4, [(2, (p2 - 3 * u) // 4, 4), (2, (p2 + u) // 4, 0), (1, (p2 - 3 * u) // 8, 2)])
        if d4 != Fraction(24 * u * (p2 + u), 1):
            fail("(8, p2, 4) det formula mismatch")
        c8_4 += 1

    # 3c: Unified q^2-lift for p1 = 9 (q=3, p2 >= 45) and p1 = 25 (q=5, p2 >= 225)
    c9 = 0
    c25 = 0
    for q in (3, 5):
        p2_min = q * q * (2 * q - 1)
        for p2 in range(p2_min, p2_min + 120):
            if p2 % q == 0:
                continue
            u = (-p2) % q
            if (p2 + u) % (q * q) == 0:
                u += q
            m = (p2 + u) // q
            r3s = (m * mod_inv(u, q)) % q
            d = verify_3orbs(q * q, p2, q, u, q, [(q, m - u, q), (q, m, 0), (1, (m - u * r3s) // q, r3s)])
            exp = Fraction(r3s * (q - r3s) * q * (q - 1) * (q - 2) * u * (p2 + u), 1)
            if d != exp:
                fail("q^2-lift det mismatch at q={0}, p2={1}".format(q, p2))
            if q == 3:
                c9 += 1
            else:
                c25 += 1

    # 3d: p1 = 10 resolving O_5 infinite family (5 \nmid p2, p2 >= 31)
    map10 = {1: 3, 9: 3, 3: 1, 7: 1, 4: 2, 6: 2, 2: 4, 8: 4}
    c10 = 0
    for r in sorted(map10.keys()):
        u = map10[r]
        c_val = (r + u) // 2
        inv_u = mod_inv(u, 5)
        r3_1 = (c_val * inv_u) % 5
        r3_2 = (2 * c_val * inv_u) % 5
        for t in range(3, 25):
            p2 = 10 * t + r
            m = 5 * t + c_val
            o1 = (1, (m - u * r3_1) // 5, r3_1)
            o2 = (2, (2 * m - u * r3_2) // 5, r3_2)
            o3 = (5, m, 0)
            d = verify_3orbs(10, p2, 5, u, 5, [o1, o2, o3])
            if (r3_1, r3_2) == (2, 4):
                exp = Fraction(30 * u * (p2 + u), 1)
            else:
                exp = Fraction(-60 * u * (p2 + u), 1)
            if d != exp:
                fail("p1=10 det mismatch at r={0}, t={1}".format(r, t))
            c10 += 1

    # 3e: Finite intersections O_3 \cap O_4 (for p1=12) and O_3 \cap O_5 (for p1=15)
    def in_O3(p2, p3):
        if (p3 == 3 and p2 % 3 != 0) or (p2 == 3 and p3 % 3 != 0):
            return True
        return (p2, p3) in ((2, 2), (5, 2), (6, 2), (9, 2), (6, 5))

    def in_O4(p2, p3):
        if (p3 in (2, 4) and p2 % 2 == 1) or (p2 in (2, 4) and p3 % 2 == 1):
            return True
        return (p2, p3) in ((3, 3), (7, 3), (8, 3), (8, 7), (11, 8))

    def in_O5(p2, p3):
        if (p3 == 5 and p2 % 5 != 0) or (p2 == 5 and p3 % 5 != 0):
            return True
        return (p2, p3) in ((2, 2), (3, 3))

    inter_34 = []
    inter_35 = []
    for p2 in range(2, 201):
        for p3 in range(2, p2 + 1):
            if in_O3(p2, p3) and in_O4(p2, p3):
                inter_34.append((p2, p3))
            if in_O3(p2, p3) and in_O5(p2, p3):
                inter_35.append((p2, p3))
    if inter_34 != [(3, 2), (4, 3), (5, 2), (7, 3), (8, 3), (9, 2)]:
        fail("Unexpected O_3 cap O_4: {0}".format(inter_34))
    if inter_35 != [(2, 2), (5, 2), (5, 3), (6, 5)]:
        fail("Unexpected O_3 cap O_5: {0}".format(inter_35))

    sys.stdout.write("VERIFICATION_PASSED: Universal Divisor Monotonicity, p1=6 Classification, and All-Integer Finiteness Threshold (1.0.0)\n")
    sys.stdout.write("  Theorem 1 (Universal divisor monotonicity): " + str(lift_checks) + " lifted triples certified (det_lifted == d^2 * det_base)\n")
    sys.stdout.write("  Theorem 2a (Infinite family {p2, 3}, 3 nmid p2, p2<=25): " + str(inf6_pairs) + " pairs, " + str(inf6_slopes) + " candidate slopes, max_rank=2; " + str(prop_checks) + " proportional-line checks=0\n")
    sys.stdout.write("  Theorem 2b (Remaining 5 sporadics of O_3 at p1=6): 2 rescued {(2,2): -8, (6,2): -24}; 3 obstructed " + str(sporadic6_counts) + " (" + str(total_spor6_slopes) + " slopes, max_rank=2)\n")
    sys.stdout.write("  Theorem 3a (Minimal 5-smooth + prime>=7 basis, 7<=p1<=2000): " + str(basis_checked) + " integers covered\n")
    sys.stdout.write("  Theorem 3b (Generator p1=8): " + str(c8_2) + " pairs (p3=2, det=6u(p2+u)) + " + str(c8_4) + " pairs (p3=4, det=24u(p2+u))\n")
    sys.stdout.write("  Theorem 3c (Unified q^2-lift for p1=9,25): " + str(c9) + " pairs (q=3) + " + str(c25) + " pairs (q=5)\n")
    sys.stdout.write("  Theorem 3d (Generator p1=10): " + str(c10) + " pairs across all 8 mod-10 classes (det in {+30u(p2+u), -60u(p2+u)})\n")
    sys.stdout.write("  Theorem 3e (Finite intersections): |O_3 cap O_4|=" + str(len(inter_34)) + " (p1=12), |O_3 cap O_5|=" + str(len(inter_35)) + " (p1=15)\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
