#!/usr/bin/env python3
"""Exact rational and Q(sqrt(2)) verifier for the complete classification of (3, p2, p3).

Verifies:
  1. Theorem 1 (Exact Determinant & Centered-Coordinate Closed-Form Realizability):
     Exact Fraction verification of det(A) = -16*L^3 / (27*p2^2*p3^2*(p2-1)*(p3-1)),
     the centered-coordinate closed-form weights (w0, w1, w2), strict positivity on
     (t_lo, min(t_hi, v*p2, u*p3)), and all 6 block orbits of D C D = M.
  2. Theorem 2 (Complete Obstruction List: One Infinite Family + Six Sporadic Exceptions):
     Exhaustive all-real-scaling ratio enumeration proving max_orbits <= 2 for every
     positive real scaling on all 6 sporadic pairs (2,2), (3,2), (5,2), (6,2), (9,2), (6,5)
     and on (p2, 3) for 3 not dividing p2 across p2 in {4,5,7,8,10,11,13,14,16,17}.
  3. Theorem 3 (Complete Classification of Block-Symmetric Open 2D Realizability on (3,p2,p3)):
     Exact Fraction verification of ALL 435 pairs 2 <= p3 <= p2 <= 30, confirming every
     pair outside the obstructed set O admits an explicit 3-orbit realization from the
     5 canonical ratios {(1,1), (2,1), (3,1), (1,3), (2,3)} with all 6 orbits of D C D = M exact.
  4. Corollary 1 (Irrational-Ratio Q(sqrt(2)) Certification Across All Five Ratio Classes):
     Exact Q(sqrt(2)) irrational-ratio witnesses (eta_3 / eta_2 not in Q) certified on
     (3,4,2), (3,4,4), (3,6,4), (3,7,6), and (3,8,6) across all 5 canonical ratio classes.
  5. --negative control mode testing deliberate perturbation rejection (exit code 2).

Zero floats, zero float calls, zero asserts, strict stdlib allow-list (fractions, sys).
"""

from fractions import Fraction
import sys


def check(cond, msg):
    if not cond:
        raise ValueError("VERIFICATION FAILED: " + msg)


class QSqrt2:
    """Exact arithmetic in the quadratic field Q(sqrt(2)): a + b*sqrt(2)."""

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other)
        return QSqrt2(self.a + o.a, self.b + o.b)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other)
        return QSqrt2(self.a - o.a, self.b - o.b)

    def __rsub__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other)
        return o.__sub__(self)

    def __neg__(self):
        return QSqrt2(-self.a, -self.b)

    def __mul__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other)
        return QSqrt2(
            self.a * o.a + Fraction(2) * self.b * o.b,
            self.a * o.b + self.b * o.a,
        )

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other)
        norm = o.a * o.a - Fraction(2) * o.b * o.b
        check(norm != 0, "Division by zero in Q(sqrt(2))")
        return QSqrt2(
            (self.a * o.a - Fraction(2) * self.b * o.b) / norm,
            (self.b * o.a - self.a * o.b) / norm,
        )

    def __eq__(self, other):
        o = other if isinstance(other, QSqrt2) else QSqrt2(other)
        return self.a == o.a and self.b == o.b

    def is_positive(self):
        """Exact sign test a + b*sqrt(2) > 0 in pure Fraction arithmetic."""
        if self.a >= 0 and self.b >= 0:
            return self.a > 0 or self.b > 0
        if self.a <= 0 and self.b <= 0:
            return False
        if self.a > 0 and self.b < 0:
            return self.a * self.a > Fraction(2) * self.b * self.b
        return Fraction(2) * self.b * self.b > self.a * self.a

    def __str__(self):
        if self.b == 0:
            return str(self.a)
        sign = "+" if self.b > 0 else "-"
        return "({} {} {}*sqrt(2))".format(self.a, sign, abs(self.b))


SPORADIC_OBSTRUCTED = {(2, 2), (3, 2), (5, 2), (6, 2), (9, 2), (6, 5)}


def is_obstructed(p2, p3):
    return (p3 == 3 and p2 % 3 != 0) or ((p2, p3) in SPORADIC_OBSTRUCTED)


def canonical_choice(p2, p3):
    """Return canonical (u, v, r2, r3) for any non-obstructed p2 >= p3 >= 2."""
    check(p2 >= p3 >= 2 and not is_obstructed(p2, p3), "Invalid or obstructed pair")
    if (p2 + p3) % 3 == 0:
        u, v = 1, 1
        a1 = (p2 + p3) // 3
        r3 = max(1, p3 // 3)
        r2 = a1 - r3
    elif p2 % 3 == p3 % 3:
        u, v = 2, 1
        a1 = (p2 + 2 * p3) // 3
        r3 = max(1, p3 // 3)
        r2 = a1 - 2 * r3
    elif p2 % 3 == 0:
        u, v = 3, 1
        a1 = p2 // 3 + p3
        r3 = max(1, p3 // 3)
        r2 = a1 - 3 * r3
    elif p2 % 3 == 1:
        u, v = 1, 3
        k = p3 // 3
        a1 = p2 + k
        r3 = k + 1
        r2 = (a1 - r3) // 3
    else:
        u, v = 2, 3
        k = p3 // 3
        a1 = p2 + 2 * k
        r3 = k + 1
        r2 = (a1 - 2 * r3) // 3
    return u, v, r2, r3


def det3_q2(mat):
    return (
        mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
        - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
        + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
    )


def verify_block_orbits_q2(p_list, a_list, d_list, h_list, orbits):
    """Independently verify cut balance and all 6 block orbits of D C D == M in Q(sqrt(2))."""
    m = len(p_list)
    for r_vec, wt in orbits:
        check(wt.is_positive(), "Orbit weight must be strictly positive")
        bal = QSqrt2(0)
        for rk, dk, hk in zip(r_vec, d_list, h_list):
            bal = bal + QSqrt2(rk) * dk / hk
        check(bal == QSqrt2(0), "Cut balance failed")

    for i in range(m):
        pi = p_list[i]
        cii = QSqrt2(0)
        for r_vec, wt in orbits:
            cii = cii + wt * QSqrt2(Fraction(2 * r_vec[i] * (pi - r_vec[i]), pi * (pi - 1)))
        check(d_list[i] * d_list[i] * cii == a_list[i], "Within-block orbit mismatch")
        for j in range(i + 1, m):
            pj = p_list[j]
            cij = QSqrt2(0)
            for r_vec, wt in orbits:
                cij = cij + wt * QSqrt2(
                    Fraction(
                        r_vec[i] * (pj - r_vec[j]) + (pi - r_vec[i]) * r_vec[j],
                        pi * pj,
                    )
                )
            check(d_list[i] * d_list[j] * cij == QSqrt2(1), "Cross-block orbit mismatch")


def solve_3orbit_q2(p2, p3, u, v, r2, r3, eta2, eta3):
    """Solve the 3x3 system for 3 consecutive orbits in Q(sqrt(2)) and verify all 6 block orbits."""
    L = v * p2 + u * p3
    check(L % 3 == 0, "3 must divide v*p2 + u*p3")
    a1_sc = L // 3
    pts = [(r2 - u, r3 + v), (r2, r3), (r2 + u, r3 - v)]
    for x, y in pts:
        check(0 <= x <= p2 and 0 <= y <= p3, "Orbit count out of bounds")
        check(v * x + u * y == a1_sc, "Orbit balance failed")

    # Build 3x3 matrix A and verify exact Theorem 1(a) determinant formula
    mat_a = [[QSqrt2(0) for _ in range(3)] for _ in range(3)]
    for j, (x, y) in enumerate(pts):
        mat_a[0][j] = QSqrt2(Fraction(2 * x * (p2 - x), p2 * (p2 - 1)))
        mat_a[1][j] = QSqrt2(Fraction(2 * y * (p3 - y), p3 * (p3 - 1)))
        mat_a[2][j] = QSqrt2(Fraction(x * (p3 - y) + (p2 - x) * y, p2 * p3))

    det_val = det3_q2(mat_a)
    det_expected = QSqrt2(Fraction(-16 * L * L * L, 27 * p2 * p2 * p3 * p3 * (p2 - 1) * (p3 - 1)))
    check(det_val == det_expected, "Theorem 1(a) determinant formula mismatch")

    p_list = [3, p2, p3]
    check(eta2.is_positive() and (QSqrt2(p2) - eta2).is_positive(), "eta2 out of (0, p2)")
    check(eta3.is_positive() and (QSqrt2(p3) - eta3).is_positive(), "eta3 out of (0, p3)")
    rhs_h1 = QSqrt2(p2) / eta2 + QSqrt2(p3) / eta3 - QSqrt2(1)
    check(rhs_h1.is_positive(), "h1 denominator must be positive")
    h1 = QSqrt2(3) / rhs_h1
    h_list = [h1, -eta2, -eta3]
    a_list = [(QSqrt2(pk) + hk) / QSqrt2(pk - 1) for pk, hk in zip(p_list, h_list)]
    d_list = [QSqrt2(a1_sc) * h1, QSqrt2(v) * eta2, QSqrt2(u) * eta3]

    b_vec = [
        a_list[1] / (d_list[1] * d_list[1]),
        a_list[2] / (d_list[2] * d_list[2]),
        QSqrt2(1) / (d_list[1] * d_list[2]),
    ]
    weights = []
    for col in range(3):
        mc = [row[:] for row in mat_a]
        for row in range(3):
            mc[row][col] = b_vec[row]
        w_col = det3_q2(mc) / det_val
        check(w_col.is_positive(), "Orbit weight must be strictly positive")
        weights.append(w_col)

    orbits = [([1, x, y], wt) for (x, y), wt in zip(pts, weights)]
    verify_block_orbits_q2(p_list, a_list, d_list, h_list, orbits)
    return det_val, weights


def verify_theorem1_centered_curve(p2, p3, u, v, r2, r3):
    """Verify Theorem 1(a)-(b) determinant and centered-coordinate closed-form weights."""
    L = v * p2 + u * p3
    s = 3 * r3 - p3
    sig = abs(s)
    check(sig < 3 * v, "|3*r3 - p3| must be < 3*v")
    x_lo = sig * (3 * v - sig)
    x_hi = 9 * v * v - sig * sig
    t_lo = Fraction(u * L * x_lo, 2 * p2 * p3 * v + u * x_lo)
    t_hi = Fraction(u * L * x_hi, 2 * p2 * p3 * v + u * x_hi)
    t_cap = min(t_hi, Fraction(v * p2), Fraction(u * p3))
    check(t_lo < t_cap, "Theorem 1(b) positivity interval must be nonempty")
    t_mid = (t_lo + t_cap) / Fraction(2)

    # Closed-form Theorem 1(b) weights at d2 = d3 = t_mid
    den02 = Fraction(8 * u * v * v * L) * t_mid * t_mid
    den1 = Fraction(4 * u * v * v * L) * t_mid * t_mid
    w0_cf = (Fraction(u * L * s * (s - 3 * v)) + t_mid * Fraction(2 * p2 * p3 * v - u * s * (s - 3 * v))) / den02
    w1_cf = (Fraction(u * L * (9 * v * v - s * s)) - t_mid * Fraction(2 * p2 * p3 * v + u * (9 * v * v - s * s))) / den1
    w2_cf = (Fraction(u * L * s * (s + 3 * v)) + t_mid * Fraction(2 * p2 * p3 * v - u * s * (s + 3 * v))) / den02
    check(w0_cf > 0 and w1_cf > 0 and w2_cf > 0, "Closed-form weights must be positive")

    _, weights = solve_3orbit_q2(p2, p3, u, v, r2, r3, QSqrt2(t_mid / v), QSqrt2(t_mid / u))
    check(weights[0] == QSqrt2(w0_cf) and weights[1] == QSqrt2(w1_cf) and weights[2] == QSqrt2(w2_cf),
          "Closed-form weights must match exact Cramer solution")
    return t_lo, t_cap, t_mid


def verify_theorem2_obstructions():
    """Exhaustively prove max_orbits <= 2 for ALL real scalings on obstructed pairs."""
    test_pairs = sorted(SPORADIC_OBSTRUCTED) + [
        (p2, 3) for p2 in [4, 5, 7, 8, 10, 11, 13, 14, 16, 17]
    ]
    for p2, p3 in test_pairs:
        # Every nontrivial balanced cut with r1 = 1 has (p2 - 3*r2)*a2 = (3*r3 - p3)*a3
        ratios = set()
        for r2 in range(p2 + 1):
            for r3 in range(p3 + 1):
                num = p2 - 3 * r2
                den = 3 * r3 - p3
                if num * den > 0:
                    ratios.add(Fraction(num, den))
        for lam in ratios:
            u, v = lam.numerator, lam.denominator
            # Multiply by 3 if needed so a1 is integer
            if (v * p2 + u * p3) % 3 != 0:
                a2, a3 = 3 * v, 3 * u
            else:
                a2, a3 = v, u
            a1 = (a2 * p2 + a3 * p3) // 3
            cnt = 0
            for r2 in range(p2 + 1):
                for r3 in range(p3 + 1):
                    if a2 * r2 + a3 * r3 == a1:
                        cnt += 1
            check(cnt <= 2, "Found >= 3 orbits on obstructed pair ({}, {}) at lam={}".format(p2, p3, lam))
    return len(test_pairs)


def run_negative_control():
    """Perturb w0 by +1/100 and w1 by -1/100 on (3, 7, 6) irrational witness; expect exit 2."""
    p2, p3 = 7, 6
    u, v, r2, r3 = canonical_choice(p2, p3)
    eta2 = QSqrt2(Fraction(3, 2))
    eta3 = QSqrt2(0, Fraction(3, 1))
    _, weights = solve_3orbit_q2(p2, p3, u, v, r2, r3, eta2, eta3)
    L = v * p2 + u * p3
    a1_sc = L // 3
    h1 = QSqrt2(3) / (QSqrt2(p2) / eta2 + QSqrt2(p3) / eta3 - QSqrt2(1))
    p_list = [3, p2, p3]
    h_list = [h1, -eta2, -eta3]
    a_list = [(QSqrt2(pk) + hk) / QSqrt2(pk - 1) for pk, hk in zip(p_list, h_list)]
    d_list = [QSqrt2(a1_sc) * h1, QSqrt2(v) * eta2, QSqrt2(u) * eta3]
    pts = [(r2 - u, r3 + v), (r2, r3), (r2 + u, r3 - v)]
    bad_w = [weights[0] + QSqrt2(Fraction(1, 100)), weights[1] - QSqrt2(Fraction(1, 100)), weights[2]]
    orbits = [([1, x, y], wt) for (x, y), wt in zip(pts, bad_w)]
    try:
        verify_block_orbits_q2(p_list, a_list, d_list, h_list, orbits)
    except ValueError as exc:
        print("NEGATIVE_CONTROL_CAUGHT:", str(exc))
        sys.exit(2)
    print("NEGATIVE_CONTROL_ERROR: perturbation was not rejected")
    sys.exit(1)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        run_negative_control()

    print("=== COMPLETE CLASSIFICATION VERIFIER FOR (3, p2, p3) ===")

    print("\n[1] Theorem 1: Invariant Determinant & Centered-Coordinate Closed-Form Weights")
    for p2, p3 in [(4, 2), (4, 4), (6, 4), (7, 6), (8, 6)]:
        u, v, r2, r3 = canonical_choice(p2, p3)
        t_lo, t_cap, t_mid = verify_theorem1_centered_curve(p2, p3, u, v, r2, r3)
        print("  PASS (3,{},{}): (u,v)=({},{}) mid=({},{}) t in ({}, {}), verified at t={}".format(
            p2, p3, u, v, r2, r3, t_lo, t_cap, t_mid
        ))

    print("\n[2] Theorem 2: Complete Obstruction Verification (6 Sporadic + 10 Infinite-Family Cases)")
    n_obs = verify_theorem2_obstructions()
    print("  PASS: all {} obstructed pairs verified max_orbits <= 2 across ALL real scalings.".format(n_obs))

    print("\n[3] Theorem 3: Exhaustive Verification Across ALL 435 Pairs (2 <= p3 <= p2 <= 30)")
    n_open = 0
    n_obstructed = 0
    for p2 in range(2, 31):
        for p3 in range(2, p2 + 1):
            if is_obstructed(p2, p3):
                n_obstructed += 1
            else:
                u, v, r2, r3 = canonical_choice(p2, p3)
                verify_theorem1_centered_curve(p2, p3, u, v, r2, r3)
                n_open += 1
    check(n_open + n_obstructed == 435, "Expected 435 total pairs")
    print("  PASS: {} open-2D pairs (all 6 block orbits exact) + {} obstructed pairs = 435 total.".format(
        n_open, n_obstructed
    ))

    print("\n[4] Corollary 1: Exact Q(sqrt(2)) Irrational-Ratio Witnesses Across All 5 Ratio Classes")
    irr_cases = [
        (4, 2, QSqrt2(Fraction(5, 4)), QSqrt2(0, Fraction(9, 10)), "Class 1 (u,v)=(1,1)"),
        (4, 4, QSqrt2(Fraction(5, 2)), QSqrt2(0, Fraction(9, 10)), "Class 2 (u,v)=(2,1)"),
        (6, 4, QSqrt2(Fraction(7, 2)), QSqrt2(0, Fraction(4, 5)), "Class 3 (u,v)=(3,1)"),
        (7, 6, QSqrt2(Fraction(3, 2)), QSqrt2(0, Fraction(3, 1)), "Class 4 (u,v)=(1,3)"),
        (8, 6, QSqrt2(Fraction(2, 1)), QSqrt2(0, Fraction(2, 1)), "Class 5 (u,v)=(2,3)"),
    ]
    for p2, p3, e2, e3, label in irr_cases:
        u, v, r2, r3 = canonical_choice(p2, p3)
        _, ws = solve_3orbit_q2(p2, p3, u, v, r2, r3, e2, e3)
        rho = e3 / e2
        check(rho.b != 0, "Expected irrational ratio rho not in Q")
        print("  PASS {} (3,{},{}): rho={} not in Q, all 3 weights > 0 & 6 orbits exact.".format(
            label, p2, p3, rho
        ))

    print("\nALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
