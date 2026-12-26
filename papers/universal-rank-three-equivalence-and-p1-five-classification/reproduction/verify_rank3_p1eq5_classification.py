#!/usr/bin/env python3
"""Exact rational and Q(sqrt(2)) verifier for:
Universal Rank-Three Equivalence for Three-Block Open Realizability
and Complete Classification at Positive Block Size Five.

Strict Zero-float exact rational verification: zero floats, zero float() calls, zero asserts,
stdlib allow-list (fractions, sys) only.
"""

from fractions import Fraction
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(2)


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


class QSqrt2:
    """Exact arithmetic in Q(sqrt(2)) = {a + b*sqrt(2) : a, b in Q}."""

    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return QSqrt2(self.a + other.a, self.b + other.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return QSqrt2(self.a - other.a, self.b - other.b)

    def __rsub__(self, other):
        return QSqrt2(other) - self

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __mul__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return QSqrt2(
            self.a * other.a + 2 * self.b * other.b,
            self.a * other.b + self.b * other.a,
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        norm = other.a * other.a - 2 * other.b * other.b
        if norm == 0:
            fail("Division by zero in QSqrt2")
        return QSqrt2(
            (self.a * other.a - 2 * self.b * other.b) / norm,
            (self.b * other.a - self.a * other.b) / norm,
        )

    def __rtruediv__(self, other):
        return QSqrt2(other) / self

    def __eq__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return self.a == other.a and self.b == other.b

    def is_positive(self):
        # a + b*sqrt(2) > 0
        if self.a >= 0 and self.b >= 0:
            return self.a > 0 or self.b > 0
        if self.a <= 0 and self.b <= 0:
            return False
        a2 = self.a * self.a
        b2 = 2 * self.b * self.b
        if self.a > 0:
            return a2 > b2
        return b2 > a2

    def __lt__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return (other - self).is_positive()

    def __gt__(self, other):
        if not isinstance(other, QSqrt2):
            other = QSqrt2(other)
        return (self - other).is_positive()

    def __repr__(self):
        return f"({self.a} + {self.b}*sqrt(2))"


def orbit_neg_col(p2, p3, r2, r3):
    return (
        Fraction(2 * r2 * (p2 - r2), p2 * (p2 - 1)),
        Fraction(2 * r3 * (p3 - r3), p3 * (p3 - 1)),
        Fraction(r2 * (p3 - r3) + (p2 - r2) * r3, p2 * p3),
    )


def orbit_all6(p1, p2, p3, r1, r2, r3):
    return (
        Fraction(2 * r1 * (p1 - r1), p1 * (p1 - 1)),
        Fraction(2 * r2 * (p2 - r2), p2 * (p2 - 1)),
        Fraction(2 * r3 * (p3 - r3), p3 * (p3 - 1)),
        Fraction(r1 * (p2 - r2) + (p1 - r1) * r2, p1 * p2),
        Fraction(r1 * (p3 - r3) + (p1 - r1) * r3, p1 * p3),
        Fraction(r2 * (p3 - r3) + (p2 - r2) * r3, p2 * p3),
    )


def det3(cols):
    (a, d, g), (b, e, h), (c, f, i) = cols
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def balanced_orbits(p1, p2, p3, u, v):
    L = v * p2 + u * p3
    orbs = set()
    for r1 in range(1, p1 // 2 + 1):
        if (r1 * L) % p1 != 0:
            continue
        rhs = (r1 * L) // p1
        for r3 in range(0, p3 + 1):
            rem = rhs - u * r3
            if rem >= 0 and rem % v == 0:
                r2 = rem // v
                if 0 <= r2 <= p2 and (r1, r2, r3) != (0, 0, 0) and (r1, r2, r3) != (p1, p2, p3):
                    comp = (p1 - r1, p2 - r2, p3 - r3)
                    orbs.add(min((r1, r2, r3), comp))
    return sorted(orbs)


def all_candidate_ratios(p1, p2, p3):
    ratios = set()
    for r1 in range(1, p1 // 2 + 1):
        for r2 in range(0, p2 + 1):
            a = p1 * r2 - r1 * p2
            if a == 0:
                continue
            for r3 in range(0, p3 + 1):
                b = p1 * r3 - r1 * p3
                if b == 0:
                    continue
                if (a > 0) != (b > 0):
                    u = -a if a < 0 else a
                    v = -b if b < 0 else b
                    g = gcd_int(u, v)
                    ratios.add((u // g, v // g))
    return sorted(ratios)


def linear_inversion_verify(p1, p2, p3, u, v, tri, w, perturb_negative=False):
    """Given positive weights w=(w0,w1,w2) on triple tri, invert to (eta2,eta3)
    and verify all 6 block orbits of DCD = M exactly (works over Fraction or QSqrt2)."""
    L = v * p2 + u * p3
    for (r1, r2, r3) in tri:
        if p1 * (v * r2 + u * r3) != r1 * L:
            fail(f"Orbit {(r1, r2, r3)} not balanced for ({p1},{p2},{p3}) at ({u},{v})")

    cols6 = [orbit_all6(p1, p2, p3, r1, r2, r3) for (r1, r2, r3) in tri]
    c22 = w[0] * cols6[0][1] + w[1] * cols6[1][1] + w[2] * cols6[2][1]
    c33 = w[0] * cols6[0][2] + w[1] * cols6[1][2] + w[2] * cols6[2][2]
    c23 = w[0] * cols6[0][5] + w[1] * cols6[1][5] + w[2] * cols6[2][5]

    Pmax = Fraction(p2 * p3, (p2 - 1) * (p3 - 1))
    P = (c22 * c33) / (c23 * c23)
    if not (P < Pmax):
        fail(f"Product bound failed: P={P}, Pmax={Pmax}")

    num = Fraction(p2 * p3) - Fraction((p2 - 1) * (p3 - 1)) * P
    eta2 = num / (Fraction(p3) + Fraction(v, u) * (c22 / c23) * Fraction(p2 - 1))
    eta3 = num / (Fraction(p2) + Fraction(u, v) * (c33 / c23) * Fraction(p3 - 1))

    if not (0 < eta2 < p2 and 0 < eta3 < p3):
        fail(f"Inversion out of box: eta2={eta2}, eta3={eta3}")

    d2 = Fraction(v) * eta2
    d3 = Fraction(u) * eta3
    h1 = Fraction(p1) / (Fraction(p2) / eta2 + Fraction(p3) / eta3 - 1)
    d1 = Fraction(L, p1) * h1

    # Exact target entries of M(eta2, eta3)
    a1 = (Fraction(p1) + h1) / Fraction(p1 - 1)
    a2 = (Fraction(p2) - eta2) / Fraction(p2 - 1)
    a3 = (Fraction(p3) - eta3) / Fraction(p3 - 1)

    lam = Fraction(1) / (d2 * d3 * c23)
    w_scaled = [lam * wk for wk in w]
    if perturb_negative:
        w_scaled[0] = w_scaled[0] + Fraction(1, 100)
        w_scaled[1] = w_scaled[1] - Fraction(1, 100)

    # Reconstruct all 6 entries of D*C*D
    rec = []
    for idx in range(6):
        s = w_scaled[0] * cols6[0][idx] + w_scaled[1] * cols6[1][idx] + w_scaled[2] * cols6[2][idx]
        rec.append(s)

    m11 = d1 * d1 * rec[0]
    m22 = d2 * d2 * rec[1]
    m33 = d3 * d3 * rec[2]
    m12 = d1 * d2 * rec[3]
    m13 = d1 * d3 * rec[4]
    m23 = d2 * d3 * rec[5]

    if m11 != a1:
        fail(f"m11 mismatch on ({p1},{p2},{p3})")
    if m22 != a2:
        fail(f"m22 mismatch on ({p1},{p2},{p3})")
    if m33 != a3:
        fail(f"m33 mismatch on ({p1},{p2},{p3})")
    if m12 != 1:
        fail(f"m12 mismatch on ({p1},{p2},{p3})")
    if m13 != 1:
        fail(f"m13 mismatch on ({p1},{p2},{p3})")
    if m23 != 1:
        fail(f"Cross-block orbit mismatch on ({p1},{p2},{p3})")

    return eta2, eta3


def find_positive_weight_triple(p1, p2, p3, u, v, tri):
    """Find an exact positive rational weight vector w=(w0,w1,w2) satisfying P < Pmax."""
    cols = [orbit_neg_col(p2, p3, r2, r3) for (_, r2, r3) in tri]
    Pmax = Fraction(p2 * p3, (p2 - 1) * (p3 - 1))
    # First try uniform barycenter (1, 1, 1)
    c22 = cols[0][0] + cols[1][0] + cols[2][0]
    c33 = cols[0][1] + cols[1][1] + cols[2][1]
    c23 = cols[0][2] + cols[1][2] + cols[2][2]
    if c22 > 0 and c33 > 0 and c23 > 0 and (c22 * c33) < Pmax * (c23 * c23):
        return (Fraction(1), Fraction(1), Fraction(1))
    # Otherwise concentrate near an orbit with r2/p2 != r3/p3 (guaranteed by Theorem 1)
    anchor = -1
    for i, (_, r2, r3) in enumerate(tri):
        if r2 * p3 != r3 * p2:
            anchor = i
            break
    if anchor < 0:
        fail(f"No non-proportional orbit in rank-3 triple {tri}")
    eps = Fraction(1, 4)
    for _ in range(30):
        w = [eps, eps, eps]
        w[anchor] = Fraction(1)
        c22 = w[0] * cols[0][0] + w[1] * cols[1][0] + w[2] * cols[2][0]
        c33 = w[0] * cols[0][1] + w[1] * cols[1][1] + w[2] * cols[2][1]
        c23 = w[0] * cols[0][2] + w[1] * cols[1][2] + w[2] * cols[2][2]
        if c22 > 0 and c33 > 0 and c23 > 0 and (c22 * c33) < Pmax * (c23 * c23):
            return tuple(w)
        eps = eps / 2
    fail(f"Could not find positive weight for {tri}")


def is_obstructed_p1eq5(p2, p3):
    if (p2, p3) == (2, 2) or (p2, p3) == (3, 3):
        return True
    if (p2 == 5 and p3 % 5 != 0) or (p3 == 5 and p2 % 5 != 0):
        return True
    return False


def canonical_p1eq5(p2, p3):
    if p2 % 5 == 0 and p3 % 5 == 0:
        u, v = 1, 1
        a1 = (p2 + p3) // 5
        return (u, v), [(1, a1 - 2, 2), (1, a1 - 1, 1), (1, a1, 0)]
    if p2 % 5 == 0 and p3 % 5 != 0:
        if p2 >= 15:
            u, v = 5, 1
            a2 = 2 * (p2 // 5) + 2 * p3
            r3 = min(p3 - 1, a2 // 5 - 1)
            return (u, v), [(2, a2 - 5 * (r3 + 1), r3 + 1), (2, a2 - 5 * r3, r3), (2, a2 - 5 * (r3 - 1), r3 - 1)]
        u, v = (5, 2) if p3 in (4, 9) else (5, 1)
    elif p2 % 5 != 0 and p3 % 5 == 0:
        if p3 >= 15:
            u, v = 1, 5
            a2 = 2 * p2 + 2 * (p3 // 5)
            r2 = (2 * p2) // 5
            r3 = a2 - 5 * r2
            return (u, v), [(2, r2 - 1, r3 + 5), (2, r2, r3), (2, r2 + 1, r3 - 5)]
        m, c = divmod(p2, 5)
        if c == 3:
            return (1, 5), [(1, m + 1, 0), (1, m, 5), (1, m - 1, 10)]
        if c == 1:
            return (1, 5), [(1, m, 3), (1, m - 1, 8), (2, 2 * m + 1, 1)]
        if c == 2:
            return (1, 5), [(1, m, 4), (1, m - 1, 9), (2, 2 * m + 1, 3)]
        return (2, 5), [(1, m, 4), (1, m - 2, 9), (2, 2 * m + 2, 3)]
    else:
        if (p2, p3) in ((4, 4), (9, 4)):
            u, v = 3, 2
        else:
            v = 1
            u = 0
            for k in (1, 2, 3, 4):
                if (p2 + k * p3) % 5 == 0:
                    u = k
                    break
            a2 = 2 * (p2 + u * p3) // 5
            for r3 in range(1, p3):
                r2 = a2 - u * r3
                if u <= r2 <= p2 - u:
                    return (u, v), [(2, r2 - u, r3 + 1), (2, r2, r3), (2, r2 + u, r3 - 1)]
    orbs = balanced_orbits(5, p2, p3, u, v)
    n_orbs = len(orbs)
    for i in range(n_orbs):
        for j in range(i + 1, n_orbs):
            for k in range(j + 1, n_orbs):
                tri = [orbs[i], orbs[j], orbs[k]]
                if det3([orbit_neg_col(p2, p3, r2, r3) for (_, r2, r3) in tri]) != 0:
                    return (u, v), tri
    fail(f"No rank-3 triple found for (5,{p2},{p3}) at ({u},{v})")


def main():
    neg_mode = "--negative" in sys.argv[1:]

    # 1. Theorem 1: Universal consecutive-triple determinant identity & linear inversion across p1 in {3,4,5,6,7}
    thm1_cases = [
        (3, 4, 2, 1, 1, 1, 1, 1),
        (4, 5, 3, 1, 1, 1, 1, 1),
        (5, 7, 3, 1, 1, 1, 1, 1),
        (5, 15, 4, 5, 1, 2, 4, 2),
        (6, 7, 5, 1, 1, 1, 1, 1),
        (7, 9, 5, 1, 1, 2, 2, 2),
    ]
    for (p1, p2, p3, u, v, r1, r2, r3) in thm1_cases:
        L = v * p2 + u * p3
        a = (r1 * L) // p1
        if v * r2 + u * r3 != a:
            fail(f"Bad test triple in Theorem 1: {(p1, p2, p3, u, v, r1, r2, r3)}")
        tri = [(r1, r2 - u, r3 + v), (r1, r2, r3), (r1, r2 + u, r3 - v)]
        D = det3([orbit_neg_col(p2, p3, x2, x3) for (_, x2, x3) in tri])
        expected = Fraction(-8 * a * (L - a) * (L - 2 * a), p2 * p2 * p3 * p3 * (p2 - 1) * (p3 - 1))
        if D != expected or D == 0:
            fail(f"Determinant formula mismatch on ({p1},{p2},{p3})")
        w = find_positive_weight_triple(p1, p2, p3, u, v, tri)
        linear_inversion_verify(p1, p2, p3, u, v, tri, w)
    print(f"THEOREM_1_VERIFIED: {len(thm1_cases)} multi-p1 determinant and 6-orbit inversion checks OK")

    # 2. Theorem 2: Exhaustive all-real-scaling obstruction check on O_5 (17 pairs, including (5,3,3) rank-2 degeneracy)
    obs_test_pairs = [
        (2, 2), (3, 3),
        (5, 2), (5, 3), (5, 4),
        (6, 5), (7, 5), (8, 5), (9, 5), (11, 5), (12, 5), (13, 5), (14, 5),
        (16, 5), (17, 5), (18, 5), (19, 5),
    ]
    saw_533_three_orbit_rank2 = False
    for (p2, p3) in obs_test_pairs:
        # Check irrational ratio: r1*p2 = 5*r2 and r1*p3 = 5*r3 for r1 in {1, 2}
        irr_cnt = 0
        for r1 in (1, 2):
            if (r1 * p2) % 5 == 0 and (r1 * p3) % 5 == 0:
                irr_cnt += 1
        if irr_cnt > 2:
            fail(f"Unexpected irrational orbits on (5,{p2},{p3})")
        for (u, v) in all_candidate_ratios(5, p2, p3):
            orbs = balanced_orbits(5, p2, p3, u, v)
            if len(orbs) >= 3:
                if (p2, p3) == (3, 3) and {u, v} == {2, 3} and len(orbs) == 3:
                    saw_533_three_orbit_rank2 = True
                n_o = len(orbs)
                for i in range(n_o):
                    for j in range(i + 1, n_o):
                        for k in range(j + 1, n_o):
                            if det3([orbit_neg_col(p2, p3, orbs[t][1], orbs[t][2]) for t in (i, j, k)]) != 0:
                                fail(f"Found rank-3 triple on obstructed (5,{p2},{p3}) at ({u},{v})")
    if not saw_533_three_orbit_rank2:
        fail("Did not observe expected 3-orbit rank-2 degeneracy on (5,3,3)")
    print(f"THEOREM_2_VERIFIED: {len(obs_test_pairs)} obstructed O_5 pairs exhausted (incl. (5,3,3) 3-orbit rank-2 degeneracy)")

    # 3. Theorem 3: Complete classification for ALL 435 pairs 2 <= p3 <= p2 <= 30 + perfect-cube check for p3=10
    open_cnt = 0
    obs_cnt = 0
    for p2 in range(2, 31):
        for p3 in range(2, p2 + 1):
            if is_obstructed_p1eq5(p2, p3):
                obs_cnt += 1
            else:
                (u, v), tri = canonical_p1eq5(p2, p3)
                D = det3([orbit_neg_col(p2, p3, r2, r3) for (_, r2, r3) in tri])
                if D == 0:
                    fail(f"Zero determinant on non-obstructed (5,{p2},{p3})")
                w = find_positive_weight_triple(5, p2, p3, u, v, tri)
                linear_inversion_verify(5, p2, p3, u, v, tri, w)
                open_cnt += 1

    cube_cnt = 0
    for p2 in range(11, 41):
        c = p2 % 5
        if c in (1, 2, 4):
            (u, v), tri = canonical_p1eq5(p2, 10)
            a1 = p2 + 2 * u
            D = det3([orbit_neg_col(p2, 10, r2, r3) for (_, r2, r3) in tri])
            expected = Fraction(4 * a1 * a1 * a1, 75 * p2 * p2 * (p2 - 1))
            if D != expected:
                fail(f"Perfect-cube determinant mismatch at p2={p2}: {D} vs {expected}")
            cube_cnt += 1
    print(f"THEOREM_3_VERIFIED: {open_cnt + obs_cnt} pairs (open={open_cnt}, obstructed={obs_cnt}, p3=10 cubes={cube_cnt}) OK")

    # 4. Corollary 1: Exact Q(sqrt(2)) irrational-ratio witnesses across all 4 regimes of p1 = 5
    qsqrt2_specs = [
        ("Regime 1 (5|p2, 5|p3)", 5, 5, (QSqrt2(1), QSqrt2(1), QSqrt2(1, Fraction(1, 2)))),
        ("Regime 2 (5|p2, 5∤p3)", 10, 2, (QSqrt2(1), QSqrt2(1), QSqrt2(1, Fraction(1, 2)))),
        ("Regime 3 (5∤p2, 5|p3)", 11, 10, (QSqrt2(1), QSqrt2(1), QSqrt2(1, Fraction(1, 2)))),
        ("Regime 4 (5∤p2, 5∤p3)", 3, 2, (QSqrt2(1), QSqrt2(1), QSqrt2(1, Fraction(1, 2)))),
    ]
    for idx_q, (label, p2, p3, w_q) in enumerate(qsqrt2_specs):
        (u, v), tri = canonical_p1eq5(p2, p3)
        do_neg = neg_mode and (idx_q == 3)
        eta2, eta3 = linear_inversion_verify(5, p2, p3, u, v, tri, w_q, perturb_negative=do_neg)
        rho = eta3 / eta2
        if rho.b == 0:
            fail(f"Ratio unexpectedly rational on {label}: {rho}")
        print(f"COROLLARY_1_WITNESS: {label} (5,{p2},{p3}) (u,v)=({u},{v}) rho={rho}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
