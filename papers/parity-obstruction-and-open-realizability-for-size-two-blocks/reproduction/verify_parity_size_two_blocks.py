#!/usr/bin/env python3
"""Exact rational and Q(sqrt(2)) verifier for size-two negative blocks on dLor_n^+ cap DCUT_n.

Verifies:
  1. Theorem 1 (Exact Parity Dichotomy for Block-Symmetric Realizability on (p_1, 2, 2)):
     (a) Odd p_1 >= 3 universal parity obstruction (verified across p_1 in {3,5,7,9,11},
         plus exact (3, 2, 2) exhaustive ratio check showing c_22 = 0 or c_33 = 0).
     (b) Even p_1 = 2k >= 4 universal closed-form 3-orbit open 2D realizability on
         (4, 2, 2), (6, 2, 2), (8, 2, 2), (10, 2, 2) in Fraction arithmetic, plus exact
         Q(sqrt(2)) irrational-ratio witnesses (eta_3 / eta_2 not in Q) on (6, 2, 2) and (8, 2, 2).
  2. Theorem 2 (Universal Necessary Bounds for Arbitrary Scalings at p_1 = 3):
     Exact Fraction verification of the unique A_1-orbit weight formula W_i, triangle
     inequality beta_1 <= beta_2 + beta_3, exact marginal formula q_{i,j}, and two-sided
     d_j-sandwich on the degenerate (3, 2, 2) non-block-symmetric witness (beta=(2,1,1))
     and on strictly interior (3, 2, 2, 2) realizations.
  3. Theorem 3 (Closed-Form C(m,2)-Orbit Open Realizability on (p_1, 2, ..., 2), m = p_1 + 1 >= 4):
     Exact Fraction verification of ALL m(m+1)/2 block orbits of D C D = M for p_1 in {3,4,5,6}
     (m in {4,5,6,7}, n in {9,12,15,18}) at centers (u_k = 1/(4(p_1-1)), v_{kl} = 1/(p_1-1))
     and distinct points, plus exact Q(sqrt(2)) irrational-ratio witnesses on (3,2,2,2) and
     (5,2,2,2,2,2).
  4. Corollary 1 (Universal Open-Cube Margin Certification):
     Exact Fraction certification of the universal radius delta(p_1) = 1/(40(p_1-1)) and
     strict positivity lower bounds u_k > 9/(80(p_1-1)), v_{kl} > 3/(20(p_1-1)) across
     p_1 in {3, 4, 5, 6, 10, 20}, plus all 8 corners of [1 - delta, 1 + delta]^3 on (3,2,2,2).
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


def q2_boundary_h1(p_list, eta_list):
    """Compute h1 in Q(sqrt(2)) from p1/h1 - sum_{k>=2} p_k/eta_k = -1."""
    p1 = QSqrt2(p_list[0])
    rhs = QSqrt2(-1)
    for pk, ek in zip(p_list[1:], eta_list):
        check(ek.is_positive() and (QSqrt2(pk) - ek).is_positive(), "eta_k out of (0, p_k)")
        rhs = rhs + QSqrt2(pk) / ek
    check(rhs.is_positive(), "h1 denominator must be positive")
    return p1 / rhs


def verify_block_orbits_q2(p_list, a_list, d_list, h_list, orbits):
    """Independently check cut balance and ALL m(m+1)/2 block orbits of D C D == M in Q(sqrt(2))."""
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


def verify_theorem1a_odd_obstruction():
    """Verify Theorem 1(a) parity obstruction algebra for odd p1 in {3,5,7,9,11}."""
    for p1 in [3, 5, 7, 9, 11]:
        check(p1 % 2 == 1, "p1 must be odd")
        # No integer r1 satisfies 2*r1 == p1
        for r1 in range(p1 + 1):
            check(2 * r1 != p1, "Odd p1 cannot equal 2*r1")
        # No positive integers r1, r1p satisfy 2*(r1 + r1p) == p1
        for r1 in range(1, p1):
            for r1p in range(1, p1):
                check(2 * (r1 + r1p) != p1, "Odd p1 cannot equal 2*(r1 + r1p)")

    # Explicit exhaustive check on (3, 2, 2): all nontrivial cuts with r1=1 have
    # (3*r2 - 2)*a2 + (3*r3 - 2)*a3 = 0, forcing a3/a2 in {2, 1/2}.
    valid_ratios = set()
    for r2 in range(3):
        for r3 in range(3):
            c2 = 3 * r2 - 2
            c3 = 3 * r3 - 2
            if c2 * c3 < 0:
                valid_ratios.add(Fraction(-c2, c3))
    check(valid_ratios == {Fraction(2, 1), Fraction(1, 2)}, "Unexpected ratio set on (3,2,2)")
    # For ratio a3/a2 = 2 (i.e. a = (2, 1, 2)), every nontrivial balanced cut has r2 in {0, 2}
    # hence zero within-A2 contribution c_22 = 0.
    a1, a2, a3 = 2, 1, 2
    for r1 in range(4):
        for r2 in range(3):
            for r3 in range(3):
                if (r1, r2, r3) in [(0, 0, 0), (3, 2, 2)]:
                    continue
                if r1 * a1 == r2 * a2 + r3 * a3:
                    check(r2 * (2 - r2) == 0, "Expected c_22 == 0 on (3,2,2) with a=(2,1,2)")


def verify_theorem1b_even_p1(k, r1, eta2, eta3):
    """Verify Theorem 1(b) closed-form 3-orbit realization on (2k, 2, 2) in Q(sqrt(2))."""
    check(k >= 2 and 1 <= r1 < k, "Invalid split (k, r1)")
    r1p = k - r1
    p1 = 2 * k
    p_list = [p1, 2, 2]
    eta_list = [eta2, eta3]
    h1 = q2_boundary_h1(p_list, eta_list)
    h_list = [h1, -eta2, -eta3]
    a_list = [(QSqrt2(pk) + hk) / QSqrt2(pk - 1) for pk, hk in zip(p_list, h_list)]
    d_list = [h1, QSqrt2(r1) * eta2, QSqrt2(r1p) * eta3]

    c22 = a_list[1] / (d_list[1] * d_list[1])
    c33 = a_list[2] / (d_list[2] * d_list[2])
    c23 = QSqrt2(1) / (d_list[1] * d_list[2])

    w1 = QSqrt2(2) * c23 - c33
    w2 = QSqrt2(2) * c23 - c22
    w3 = c22 + c33 - QSqrt2(2) * c23
    check(w1.is_positive() and w2.is_positive() and w3.is_positive(),
          "All 3 orbit weights on (2k,2,2) must be strictly positive")

    orbits = [
        ([r1, 1, 0], w1),
        ([r1p, 0, 1], w2),
        ([k, 1, 1], w3),
    ]
    verify_block_orbits_q2(p_list, a_list, d_list, h_list, orbits)
    return h1, (w1, w2, w3)


def verify_theorem2_instance(p_list, eta_list, beta, d_neg, cuts_by_type):
    """Verify Theorem 2 exact W_i, triangle inequality, exact q_{i,j}, and d_j-sandwich."""
    check(p_list[0] == 3 and len(beta) == 3, "Theorem 2 applies to p1 = 3")
    b1, b2, b3 = beta
    check(b1 >= b2 >= b3 > 0, "beta must be ordered positive")
    check(b1 <= b2 + b3, "Triangle inequality beta_1 <= beta_2 + beta_3 violated")

    h1 = Fraction(3) / (sum(Fraction(pk) / ek for pk, ek in zip(p_list[1:], eta_list)) - Fraction(1))
    a1 = (Fraction(3) + h1) / Fraction(2)
    lam = a1 / (h1 * h1 * b1 * b2 * b3)
    w_formula = [
        lam * (b2 + b3 - b1) / Fraction(2),
        lam * (b1 + b3 - b2) / Fraction(2),
        lam * (b1 + b2 - b3) / Fraction(2),
    ]
    w_actual = [sum(wt for _, wt in cuts_by_type[i]) for i in range(3)]
    check(w_formula == w_actual, "W_i formula mismatch")

    n_neg = sum(p_list[1:])
    check(len(d_neg) == n_neg, "d_neg length mismatch")
    for i in range(3):
        prod_other = (b1 * b2 * b3) / beta[i]
        sum_other = (b1 + b2 + b3) - beta[i]
        lo = (h1 / a1) * beta[i]
        hi = (h1 / a1) * sum_other
        for j in range(n_neg):
            dj = d_neg[j]
            q_formula = (sum_other / (h1 * dj) - a1 / (h1 * h1)) / (Fraction(2) * prod_other)
            q_actual = sum(wt for t_set, wt in cuts_by_type[i] if j in t_set)
            check(q_formula == q_actual, "q_{i,j} formula mismatch")
            check(Fraction(0) <= q_actual <= w_actual[i], "0 <= q_{i,j} <= W_i violated")
            check(lo <= dj <= hi, "Two-sided d_j-sandwich violated")
    return w_actual


def verify_theorem3_p1_all2s(p1, eta_list):
    """Verify Theorem 3 closed-form C(m,2)-orbit realization on (p1, 2, ..., 2) in Q(sqrt(2))."""
    check(p1 >= 3 and len(eta_list) == p1, "Need p1 >= 3 and len(eta_list) == p1")
    m_neg = p1
    m = m_neg + 1
    p_list = [p1] + [2] * m_neg
    h1 = q2_boundary_h1(p_list, eta_list)
    h_list = [h1] + [-ek for ek in eta_list]
    a_list = [(QSqrt2(pk) + hk) / QSqrt2(pk - 1) for pk, hk in zip(p_list, h_list)]
    d_list = [QSqrt2(2) * h1] + list(eta_list)

    c_diag = [(QSqrt2(2) - ek) / (ek * ek) for ek in eta_list]
    c_off = {}
    for i in range(m_neg):
        for j in range(i + 1, m_neg):
            c_off[(i, j)] = QSqrt2(1) / (eta_list[i] * eta_list[j])

    s_row = []
    for k in range(m_neg):
        sk = QSqrt2(0)
        for l in range(m_neg):
            if l != k:
                sk = sk + c_off[(min(k, l), max(k, l))]
        s_row.append(sk)

    c_diag_sum = QSqrt2(0)
    for ck in c_diag:
        c_diag_sum = c_diag_sum + ck
    s_tot = QSqrt2(0)
    for sk in s_row:
        s_tot = s_tot + sk

    u_tot = (QSqrt2(2) * s_tot - QSqrt2(2 * m - 5) * c_diag_sum) / QSqrt2(4 * (m - 2))
    u_list = []
    for k in range(m_neg):
        uk = (
            QSqrt2(2) * s_row[k]
            - QSqrt2(m - 4) * c_diag[k]
            - c_diag_sum
            - QSqrt2(2) * u_tot
        ) / QSqrt2(2 * (m - 3))
        check(uk.is_positive(), "Pure-pair orbit weight u_k must be strictly positive")
        u_list.append(uk)

    v_map = {}
    for i in range(m_neg):
        for j in range(i + 1, m_neg):
            vij = QSqrt2(2) * (u_list[i] + u_list[j]) + c_diag[i] + c_diag[j] - QSqrt2(2) * c_off[(i, j)]
            check(vij.is_positive(), "Cross-pair orbit weight v_{ij} must be strictly positive")
            v_map[(i, j)] = vij

    orbits = []
    for k in range(m_neg):
        r = [1] + [2 if j == k else 0 for j in range(m_neg)]
        orbits.append((r, u_list[k]))
    for (i, j), wij in v_map.items():
        r = [1] + [1 if (k == i or k == j) else 0 for k in range(m_neg)]
        orbits.append((r, wij))

    verify_block_orbits_q2(p_list, a_list, d_list, h_list, orbits)
    return h1, u_list, v_map


def verify_corollary1_margins():
    """Verify Corollary 1 universal open-cube radius delta(p1) = 1/(40(p1-1)) in pure Fraction."""
    for p1 in [3, 4, 5, 6, 10, 20]:
        m = p1 + 1
        d = Fraction(1, 40 * (p1 - 1))
        l_o = Fraction(1) / ((1 + d) * (1 + d))
        u_o = Fraction(1) / ((1 - d) * (1 - d))
        l_d = (1 - d) / ((1 + d) * (1 + d))
        u_d = (1 + d) / ((1 - d) * (1 - d))
        # Verify the 4 elementary polynomial bounds
        check(l_o >= 1 - 2 * d, "L_o elementary bound failed")
        check(u_o <= 1 + 3 * d, "U_o elementary bound failed")
        check(l_d >= 1 - 3 * d, "L_d elementary bound failed")
        check(u_d <= 1 + 4 * d, "U_d elementary bound failed")
        # Verify exact monotone lower bounds exceed closed-form floor
        u_lb = l_o - Fraction(1, 2) * u_o - Fraction(2 * m - 5, 4 * (m - 2)) * u_d
        v_lb = Fraction(4) * u_lb + Fraction(2) * l_d - Fraction(2) * u_o
        check(u_lb > Fraction(9, 80 * (p1 - 1)), "u_lb closed-form floor failed")
        check(v_lb > Fraction(3, 20 * (p1 - 1)), "v_lb closed-form floor failed")

    # Verify all 8 corners of [1 - 1/80, 1 + 1/80]^3 on (3, 2, 2, 2)
    d3 = Fraction(1, 80)
    vals = [Fraction(1) - d3, Fraction(1) + d3]
    for e2 in vals:
        for e3 in vals:
            for e4 in vals:
                verify_theorem3_p1_all2s(3, [QSqrt2(e2), QSqrt2(e3), QSqrt2(e4)])


def run_negative_control():
    """Perturb u_1 by +1/100 and u_2 by -1/100 on (3,2,2,2) irrational witness; expect exit 2."""
    etas = [QSqrt2(1), QSqrt2(0, Fraction(71, 100)), QSqrt2(Fraction(101, 100))]
    h1, u_list, v_map = verify_theorem3_p1_all2s(3, etas)
    p_list = [3, 2, 2, 2]
    h_list = [h1] + [-ek for ek in etas]
    a_list = [(QSqrt2(pk) + hk) / QSqrt2(pk - 1) for pk, hk in zip(p_list, h_list)]
    d_list = [QSqrt2(2) * h1] + list(etas)
    u_bad = [u_list[0] + QSqrt2(Fraction(1, 100)), u_list[1] - QSqrt2(Fraction(1, 100)), u_list[2]]
    orbits = []
    for k in range(3):
        orbits.append(([1] + [2 if j == k else 0 for j in range(3)], u_bad[k]))
    for (i, j), wij in v_map.items():
        orbits.append(([1] + [1 if (k == i or k == j) else 0 for k in range(3)], wij))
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

    print("=== PARITY OBSTRUCTION & SIZE-TWO NEGATIVE BLOCKS VERIFIER ===")

    print("\n[1] Theorem 1(a): Odd-p1 Universal Block-Symmetric Parity Obstruction on (p1, 2, 2)")
    verify_theorem1a_odd_obstruction()
    print("  PASS: odd p1 in {3,5,7,9,11} parity obstruction & (3,2,2) exact ratio exhaustion verified.")

    print("\n[2] Theorem 1(b): Even-p1 Closed-Form 3-Orbit Open 2D Realizability on (2k, 2, 2)")
    even_cases = [
        (2, 1, QSqrt2(Fraction(1, 2)), QSqrt2(Fraction(1, 2)), "center (4,2,2)"),
        (2, 1, QSqrt2(Fraction(9, 20)), QSqrt2(Fraction(11, 20)), "asymmetric (4,2,2)"),
        (3, 1, QSqrt2(Fraction(2, 3)), QSqrt2(Fraction(1, 3)), "center (6,2,2)"),
        (3, 1, QSqrt2(Fraction(2, 3)), QSqrt2(0, Fraction(1, 4)), "irrational (6,2,2) rho=(3/8)*sqrt(2)"),
        (4, 1, QSqrt2(Fraction(3, 4)), QSqrt2(Fraction(1, 4)), "center (8,2,2)"),
        (4, 1, QSqrt2(Fraction(3, 4)), QSqrt2(0, Fraction(1, 6)), "irrational (8,2,2) rho=(2/9)*sqrt(2)"),
        (5, 2, QSqrt2(Fraction(3, 5)), QSqrt2(Fraction(2, 5)), "center (10,2,2) split (2,3)"),
    ]
    for k, r1, e2, e3, label in even_cases:
        h1, (w1, w2, w3) = verify_theorem1b_even_p1(k, r1, e2, e3)
        rho = e3 / e2
        print("  PASS {}: p=({},2,2) a=(1,{},{}) rho={} w=({}, {}, {})".format(
            label, 2 * k, r1, k - r1, rho, w1, w2, w3
        ))

    print("\n[3] Theorem 2: Universal p1 = 3 Triangle Inequality & Two-Sided d_j-Sandwich")
    cuts_322 = [
        [],
        [({j}, Fraction(1, 4)) for j in range(4)],
        [({j}, Fraction(1, 4)) for j in range(4)],
    ]
    w_322 = verify_theorem2_instance(
        [3, 2, 2], [Fraction(1), Fraction(1)],
        [Fraction(2), Fraction(1), Fraction(1)], [Fraction(1)] * 4, cuts_322
    )
    check(w_322 == [Fraction(0), Fraction(1), Fraction(1)], "Expected W=(0,1,1) on (3,2,2)")
    print("  PASS: (3,2,2) degenerate beta=(2,1,1) witness W={} (W_1=0 boundary equality).".format(w_322))

    # Interior (3,2,2,2) at asymmetric rational eta = (99/100, 1, 101/100)
    etas_asym = [Fraction(99, 100), Fraction(1), Fraction(101, 100)]
    _, u_q2, v_q2 = verify_theorem3_p1_all2s(3, [QSqrt2(e) for e in etas_asym])
    u_fr = [x.a for x in u_q2]
    v_fr = {k: val.a for k, val in v_q2.items()}
    blocks = [[0, 1], [2, 3], [4, 5]]
    cuts_3222 = [[], [], []]
    for i in range(3):
        for bidx, blk in enumerate(blocks):
            cuts_3222[i].append((set(blk), u_fr[bidx] / Fraction(3)))
        for b1 in range(3):
            for b2 in range(b1 + 1, 3):
                for x in blocks[b1]:
                    for y in blocks[b2]:
                        cuts_3222[i].append(({x, y}, v_fr[(b1, b2)] / Fraction(12)))
    d_neg_asym = [etas_asym[0], etas_asym[0], etas_asym[1], etas_asym[1], etas_asym[2], etas_asym[2]]
    w_3222 = verify_theorem2_instance(
        [3, 2, 2, 2], etas_asym, [Fraction(2), Fraction(2), Fraction(2)], d_neg_asym, cuts_3222
    )
    print("  PASS: (3,2,2,2) asymmetric eta=(99/100,1,101/100) exact W={} & all 18 marginals q_{{i,j}}.".format(w_3222))

    print("\n[4] Theorem 3: Closed-Form C(m,2)-Orbit Open Realizability on (p1, 2, ..., 2)")
    for p1 in [3, 4, 5, 6]:
        # Center (1, ..., 1)
        _, uc, vc = verify_theorem3_p1_all2s(p1, [QSqrt2(1)] * p1)
        for uk in uc:
            check(uk == QSqrt2(Fraction(1, 4 * (p1 - 1))), "Center u_k mismatch")
        for vij in vc.values():
            check(vij == QSqrt2(Fraction(1, p1 - 1)), "Center v_{ij} mismatch")
        # Distinct rational point inside [1 - delta, 1 + delta]^{p1}
        d = Fraction(1, 40 * (p1 - 1))
        etas_d = [QSqrt2(Fraction(1) + Fraction(2 * k - (p1 - 1), p1) * d) for k in range(p1)]
        verify_theorem3_p1_all2s(p1, etas_d)
        print("  PASS: p1={} (m={}, n={}): center u_k=1/{}, v_kl=1/{} & distinct cube point verified.".format(
            p1, p1 + 1, 3 * p1, 4 * (p1 - 1), p1 - 1
        ))

    # Irrational-ratio Q(sqrt(2)) witnesses for odd p1 = 3 and p1 = 5
    irr_3 = [QSqrt2(1), QSqrt2(0, Fraction(71, 100)), QSqrt2(Fraction(101, 100))]
    _, u_irr3, v_irr3 = verify_theorem3_p1_all2s(3, irr_3)
    check(irr_3[1].b != 0, "Expected irrational eta_3")
    print("  PASS: (3,2,2,2) irrational witness eta_3/eta_2=(71/100)*sqrt(2) not in Q, all 6 orbits > 0.")

    irr_5 = [
        QSqrt2(1),
        QSqrt2(0, Fraction(71, 100)),
        QSqrt2(Fraction(1002, 1000)),
        QSqrt2(Fraction(998, 1000)),
        QSqrt2(Fraction(1001, 1000)),
    ]
    verify_theorem3_p1_all2s(5, irr_5)
    print("  PASS: (5,2,2,2,2,2) irrational witness eta_3/eta_2=(71/100)*sqrt(2) not in Q, all 15 orbits > 0.")

    print("\n[5] Corollary 1: Universal Open-Cube Margin Certification delta(p1) = 1/(40(p1-1))")
    verify_corollary1_margins()
    print("  PASS: universal cube margins verified for p1 in {3,4,5,6,10,20} & all 8 corners of (3,2,2,2).")

    print("\nALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
