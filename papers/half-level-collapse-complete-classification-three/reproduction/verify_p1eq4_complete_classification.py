"""
Exact rational (5-ZERO) verifier for:
  "Half-Level Collapse and Complete Classification of Three-Block Open
   Realizability at Composite Positive Block Size Four"
  (SELF-25357858-P1EQ4COMPOSITE, version 1.0.0)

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


def is_infinite_family(p2, p3):
    s = (p2, p3)
    if (2 in s) and ((p2 >= 3 and p2 % 2 == 1) or (p3 >= 3 and p3 % 2 == 1)):
        return True
    if (4 in s) and ((p2 >= 3 and p2 % 2 == 1) or (p3 >= 3 and p3 % 2 == 1)):
        return True
    return False


def asymptotic_witness(p2, p3):
    # Family A: p2 + p3 = 0 (mod 4), p2 + p3 >= 8 -> (1, 1)
    if (p2 + p3) % 4 == 0 and p2 + p3 >= 8:
        m = (p2 + p3) // 4
        return ("A", 1, 1, [(1, m - r3, r3) for r3 in (0, 1, 2)])
    # Family B: p2 = p3 (mod 4), p2 + 3*p3 >= 24 -> (3, 1)
    if (p2 - p3) % 4 == 0 and p2 + 3 * p3 >= 24:
        m = (p2 + 3 * p3) // 4
        return ("B", 3, 1, [(1, m - 3 * r3, r3) for r3 in (0, 1, 2)])
    # Family C: (p2 = 2 mod 4, p3 odd) or (p2 = 0 mod 4, p3 = 2 mod 4), p2 + 2*p3 >= 16 -> (2, 1)
    if ((p2 % 4 == 2 and p3 % 2 == 1) or (p2 % 4 == 0 and p3 % 4 == 2)) and (p2 + 2 * p3 >= 16):
        m = (p2 + 2 * p3) // 4
        return ("C", 2, 1, [(1, m - 2 * r3, r3) for r3 in (0, 1, 2)])
    # Family D: (p2 odd, p3 = 2 mod 4, p3 >= 6) or (p2 = 2 mod 4, p3 = 0 mod 4, p2 >= 6) -> (1, 2)
    if (p2 % 2 == 1 and p3 % 4 == 2 and p3 >= 6) or (p2 % 4 == 2 and p3 % 4 == 0 and p2 >= 6):
        m = (2 * p2 + p3) // 4
        r3_0 = m % 2
        return ("D", 1, 2, [(1, (m - (r3_0 + 2 * k)) // 2, r3_0 + 2 * k) for k in (0, 1, 2)])
    # Family E: p2 = 0 mod 4, p3 odd >= 3, p2 >= 12, p2/4 + p3 >= 8 -> (4, 1)
    if p2 % 4 == 0 and p3 % 2 == 1 and p3 >= 3 and p2 >= 12 and (p2 // 4 + p3 >= 8):
        m = p2 // 4 + p3
        r3_0 = (m - p2 + 3) // 4 if m > p2 else 0
        return ("E", 4, 1, [(1, m - 4 * (r3_0 + k), r3_0 + k) for k in (0, 1, 2)])
    # Family F: p2 odd, p3 = 0 mod 4, p3 >= 12 -> (1, 4)
    if p2 % 2 == 1 and p3 % 4 == 0 and p3 >= 12:
        m = p2 + p3 // 4
        r3_0 = m % 4
        return ("F", 1, 4, [(1, (m - (r3_0 + 4 * k)) // 4, r3_0 + 4 * k) for k in (0, 1, 2)])
    # Family G1: p2 = 1 mod 4, p3 = 8, p2 >= 9 -> (1, 4)
    if p2 % 4 == 1 and p3 == 8 and p2 >= 9:
        return ("G1", 1, 4, [(1, (p2 - 1) // 4, 3), (1, (p2 - 5) // 4, 7), (2, (p2 + 1) // 2, 2)])
    # Family G2: p2 = 3 mod 4, p3 = 8, p2 >= 15 -> (3, 4)
    if p2 % 4 == 3 and p3 == 8 and p2 >= 15:
        return ("G2", 3, 4, [(1, (p2 - 3) // 4, 3), (1, (p2 - 15) // 4, 7), (2, (p2 + 3) // 2, 2)])
    return None


def verify_witness_triple(p1, p2, p3, u, v, orbs):
    if u <= 0 or v <= 0 or gcd_int(u, v) != 1:
        fail("Invalid coprime positive slope ({0}, {1})".format(u, v))
    L = v * p2 + u * p3
    if L % p1 != 0:
        fail("Slope ({0}, {1}) fails p1 | L for ({2}, {3}, {4})".format(u, v, p1, p2, p3))
    m = L // p1
    seen = set()
    for r in orbs:
        r1, r2, r3 = r
        if not (1 <= r1 <= p1 - 1 and 0 <= r2 <= p2 and 0 <= r3 <= p3):
            fail("Orbit out of bounds {0} for ({1}, {2}, {3})".format(r, p1, p2, p3))
        if v * r2 + u * r3 != r1 * m:
            fail("Orbit not balanced {0} for ({1}, {2}, {3}) at ({4}, {5})".format(r, p1, p2, p3, u, v))
        comp = (p1 - r1, p2 - r2, p3 - r3)
        key = r if r <= comp else comp
        if key in seen:
            fail("Duplicate complement orbit {0} for ({1}, {2}, {3})".format(r, p1, p2, p3))
        seen.add(key)
    vecs = [quad_vec(p1, p2, p3, r) for r in orbs]
    d = det3_frac(vecs[0], vecs[1], vecs[2])
    if d == 0:
        fail("Zero determinant for ({0}, {1}, {2}) at ({3}, {4})".format(p1, p2, p3, u, v))
    return d


FINITE_BOX_REALIZABLE = {
    (2, 2): (1, 1, [(1, 1, 0), (1, 0, 1), (2, 0, 2)]),
    (4, 2): (2, 1, [(1, 2, 0), (1, 0, 1), (2, 0, 2)]),
    (5, 5): (1, 3, [(1, 1, 2), (1, 0, 5), (2, 2, 4)]),
    (6, 3): (2, 1, [(1, 3, 0), (1, 1, 1), (2, 0, 3)]),
    (8, 2): (2, 1, [(1, 3, 0), (1, 1, 1), (2, 2, 2)]),
    (8, 5): (4, 1, [(1, 7, 0), (1, 3, 1), (2, 2, 3)]),
    (11, 3): (3, 1, [(1, 5, 0), (1, 2, 1), (2, 1, 3)]),
    (12, 3): (4, 1, [(1, 6, 0), (1, 2, 1), (2, 0, 3)]),
    (16, 3): (4, 1, [(1, 7, 0), (1, 3, 1), (2, 2, 3)]),
}

SPORADIC_OBSTRUCTIONS = [
    (3, 3),
    (7, 3),
    (8, 3),
    (8, 7),
    (11, 8),
]


def run_negative_control():
    # Intentionally inject a false claim: attempt to certify (4, 11, 8) as rank-3
    # via the slope (u, v) = (3, 4) which actually has rank <= 2.
    orbs = balanced_orbits(4, 11, 8, 3, 4)
    vecs = [quad_vec(4, 11, 8, r) for r in orbs]
    rk = rank_frac_3(vecs)
    if rk == 3:
        sys.stdout.write("NEGATIVE_CONTROL_UNEXPECTED_PASS\n")
        sys.exit(0)
    fail("Negative control rejected false rank-3 claim for (4, 11, 8) at (3, 4): actual rank = {0}".format(rk))


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    # Check 1: Proposition 1 (Half-Level Collapse) for even p1 in {4, 6, 8}
    half_level_checks = 0
    for p1 in (4, 6, 8):
        k = p1 // 2
        for p2 in range(2, 11):
            for p3 in range(2, p2 + 1):
                for u in range(1, 6):
                    for v in range(1, 6):
                        if gcd_int(u, v) != 1:
                            continue
                        L = v * p2 + u * p3
                        if L % 2 != 0:
                            continue
                        C = L // 2
                        # Normal vector n = ( -(v*p2)^2 + (u*p3)^2 ... ) wait:
                        # Directly check exact rank <= 2 on half-level r1 = k AND verify
                        # explicit orthogonal vector: v^2 * c22 - u^2 * c33 = (v^2*p2^2 - u^2*p3^2)/(4*k^2) * c11
                        # Wait: v*r2 + u*r3 = (v*p2 + u*p3)/2 => v*(p2 - 2*r2) = -u*(p3 - 2*r3).
                        # Squaring: v^2*(p2^2 - 4*c22) = u^2*(p3^2 - 4*c33),
                        # so 4*v^2*c22 - 4*u^2*c33 = v^2*p2^2 - u^2*p3^2 = ((v^2*p2^2 - u^2*p3^2)/k^2) * c11!
                        # Normal vector: n = (-(v^2*p2^2 - u^2*p3^2), 4*k^2*v^2, -4*k^2*u^2) != (0, 0, 0)!
                        n0 = Fraction(-(v * v * p2 * p2 - u * u * p3 * p3), 1)
                        n1 = Fraction(4 * k * k * v * v, 1)
                        n2 = Fraction(-4 * k * k * u * u, 1)
                        if n1 == 0:
                            fail("Degenerate half-level normal vector")
                        orbs = []
                        for r3 in range(0, p3 + 1):
                            rem = C - u * r3
                            if rem >= 0 and rem % v == 0:
                                r2 = rem // v
                                if 0 <= r2 <= p2:
                                    orbs.append((k, r2, r3))
                        vecs = [quad_vec(p1, p2, p3, r) for r in orbs]
                        for q in vecs:
                            dot = n0 * q[0] + n1 * q[1] + n2 * q[2]
                            if dot != 0:
                                fail("Half-level orthogonality failed")
                        if rank_frac_3(vecs) > 2:
                            fail("Half-level rank exceeded 2")
                        half_level_checks += 1

    # Check 2: Theorems 1 & 2 (Two Infinite Obstruction Families) checked exhaustively up to p2 = 25
    inf_fam1_slopes = 0
    inf_fam2_slopes = 0
    for p2 in range(3, 26, 2):
        # Family 1: (4, p2, 2)
        sl1 = exact_candidate_slopes(4, p2, 2)
        for (u, v) in sl1:
            orbs = balanced_orbits(4, p2, 2, u, v)
            if rank_frac_3([quad_vec(4, p2, 2, r) for r in orbs]) >= 3:
                fail("Infinite Family 1 counterexample at (4, {0}, 2)".format(p2))
            inf_fam1_slopes += 1
        # Family 2: (4, p2, 4)
        sl2 = exact_candidate_slopes(4, p2, 4)
        for (u, v) in sl2:
            orbs = balanced_orbits(4, p2, 4, u, v)
            if rank_frac_3([quad_vec(4, p2, 4, r) for r in orbs]) >= 3:
                fail("Infinite Family 2 counterexample at (4, {0}, 4)".format(p2))
            inf_fam2_slopes += 1

    # Check 3: Theorem 3 (8 Asymptotic Families) for all 2 <= p3 <= p2 <= 100 outside infinite families & 14-pair box
    asymp_count = 0
    fam_counts = {}
    uncovered = []
    for p2 in range(2, 101):
        for p3 in range(2, p2 + 1):
            if is_infinite_family(p2, p3):
                continue
            w = asymptotic_witness(p2, p3)
            if w is None:
                uncovered.append((p2, p3))
            else:
                fname, u, v, orbs = w
                d = verify_witness_triple(4, p2, p3, u, v, orbs)
                if fname == "G1":
                    if d != Fraction(16 * (p2 + 2), 1):
                        fail("G1 determinant formula mismatch at p2={0}".format(p2))
                elif fname == "G2":
                    if d != Fraction(48 * (p2 + 6), 1):
                        fail("G2 determinant formula mismatch at p2={0}".format(p2))
                asymp_count += 1
                fam_counts[fname] = fam_counts.get(fname, 0) + 1

    expected_uncovered = sorted(list(FINITE_BOX_REALIZABLE.keys()) + list(SPORADIC_OBSTRUCTIONS))
    if uncovered != expected_uncovered:
        fail("Uncovered finite box mismatch: got {0}".format(uncovered))

    # Check 4: Theorem 4 (Finite Box: 9 realizable witnesses + 5 sporadic obstructions via exhaustive candidate slopes)
    finite_real_dets = {}
    for pair in sorted(FINITE_BOX_REALIZABLE.keys()):
        p2, p3 = pair
        u, v, orbs = FINITE_BOX_REALIZABLE[pair]
        d = verify_witness_triple(4, p2, p3, u, v, orbs)
        finite_real_dets[pair] = int(d)

    sporadic_slope_counts = {}
    total_sporadic_slopes = 0
    for pair in SPORADIC_OBSTRUCTIONS:
        p2, p3 = pair
        slopes = exact_candidate_slopes(4, p2, p3)
        max_rk = 0
        for (u, v) in slopes:
            orbs = balanced_orbits(4, p2, p3, u, v)
            rk = rank_frac_3([quad_vec(4, p2, p3, r) for r in orbs])
            if rk >= 3:
                fail("Sporadic obstruction {0} unexpectedly achieved rank 3 at ({1}, {2})".format(pair, u, v))
            if rk > max_rk:
                max_rk = rk
        if max_rk != 2:
            fail("Unexpected max_rk={0} for sporadic obstruction {1}".format(max_rk, pair))
        sporadic_slope_counts[pair] = len(slopes)
        total_sporadic_slopes += len(slopes)

    sys.stdout.write("VERIFICATION_PASSED: SELF-25357858-P1EQ4COMPOSITE (1.0.0)\n")
    sys.stdout.write("  Proposition 1 (Half-level collapse, p1 in {4,6,8}): " + str(half_level_checks) + " slope-instances certified (orthogonality=0, rank<=2)\n")
    sys.stdout.write("  Theorem 1 (Infinite family {2, odd>=3}, odd p2<=25): 12 pairs, " + str(inf_fam1_slopes) + " candidate slopes, max_rank=2\n")
    sys.stdout.write("  Theorem 2 (Infinite family {4, odd>=3}, odd p2<=25): 12 pairs, " + str(inf_fam2_slopes) + " candidate slopes, max_rank=2\n")
    sys.stdout.write("  Theorem 3 (8 asymptotic families, 2<=p3<=p2<=100): " + str(asymp_count) + " pairs certified; G1 det=16(p2+2), G2 det=48(p2+6)\n")
    sys.stdout.write("  Theorem 4a (Finite-box realizable pairs): 9 pairs certified -> " + str(finite_real_dets) + "\n")
    sys.stdout.write("  Theorem 4b (Sporadic obstructions): 5 pairs, " + str(total_sporadic_slopes) + " exact candidate slopes, max_rank=2 -> " + str(sporadic_slope_counts) + "\n")
    sys.stdout.write("ALL_CHECKS_PASSED\n")


if __name__ == "__main__":
    main()
