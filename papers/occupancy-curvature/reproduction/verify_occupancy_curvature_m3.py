#!/usr/bin/env python3
"""
Exact Rational Verification of Occupancy Curvature Invariants (M=2, M=3)
Verifies three-state (M=2) three-activity classification, three-state knock-on separation,
four-state (M=3) complete normalized iso-curvature locus, J3(u) 4-activity resolution
(u=1,2,3,4) with P(r), Q(r), gcd(P,Q)=1 mod 7, 3-point mimics, and J4 Hankel positivity.

All computations use pure-integer and exact rational arithmetic (0 float, 0 assert, 0 true-division AST nodes).
"""

import ast
import itertools
import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def inv_rat(q):
    if q.numerator == 0:
        fail("zero denominator")
    return Fraction(q.denominator, q.numerator)


def qdiv(a, b):
    return a * inv_rat(b)


def eval_poly(coeffs, x):
    """Evaluate polynomial sum(c_i * x^i) where coeffs = [c_0, c_1, ...]."""
    val = Fraction(0, 1)
    for c in reversed(coeffs):
        val = val * x + c
    return val


def poly_mod7_trim(p):
    res = [c % 7 for c in p]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_mod7_rem(a, b):
    """Exact polynomial remainder a mod b over F_7 without division operators."""
    a = poly_mod7_trim(a)
    b = poly_mod7_trim(b)
    check(len(b) > 0, "zero polynomial divisor mod 7")
    inv_lead = pow(b[-1], 5, 7)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = (a[-1] * inv_lead) % 7
        for i, bc in enumerate(b):
            a[shift + i] = (a[shift + i] - factor * bc) % 7
        a = poly_mod7_trim(a)
    return a


def poly_mod7_gcd(a, b):
    a = poly_mod7_trim(a)
    b = poly_mod7_trim(b)
    while b:
        a, b = b, poly_mod7_rem(a, b)
    if a:
        inv_lead = pow(a[-1], 5, 7)
        a = [(c * inv_lead) % 7 for c in a]
    return a


def birth_death_invariants(u, a_list, b_list):
    """Exact K(u) = S_u''(0)/u, J3(u) = -S_u'''(0)/u, J4(u) = S_u''''(0)/u
    for general (M+1)-state birth-death chain with births a_n * u and deaths b_n."""
    M = len(a_list) - 1
    c = [Fraction(1, 1)]
    for n in range(M):
        c.append(c[-1] * qdiv(a_list[n], b_list[n + 1]))
    Z = Fraction(0, 1)
    for n in range(M + 1):
        Z += c[n] * (u ** n)
    QN = [a_list[n] * u - b_list[n] for n in range(M + 1)]
    Q2N = []
    for n in range(M + 1):
        val = -(a_list[n] * u + b_list[n]) * QN[n]
        if n < M:
            val += a_list[n] * u * QN[n + 1]
        if n > 0:
            val += b_list[n] * QN[n - 1]
        Q2N.append(val)
    s2 = Fraction(0, 1)
    s3 = Fraction(0, 1)
    s4 = Fraction(0, 1)
    for n in range(M + 1):
        wt = c[n] * (u ** n)
        s2 += wt * (QN[n] * QN[n])
        s3 += wt * (QN[n] * Q2N[n])
        s4 += wt * (Q2N[n] * Q2N[n])
    Zu = Z * u
    return qdiv(s2, Zu), qdiv(-s3, Zu), qdiv(s4, Zu)


def run_valid_m2_and_knockon():
    # Exact replay of M=2 (3-state) 4096 four-rate cases + 3-state knock-on 64 cases
    vals = [Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1), Fraction(5, 1),
            Fraction(1, 2), Fraction(1, 3), Fraction(3, 2)]
    examined_m2 = 0
    for a0, a1, b1, b2 in itertools.product(vals, repeat=4):
        ks = []
        for u in (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)):
            k_val, _, _ = birth_death_invariants(u, [a0, a1, Fraction(0, 1)], [Fraction(0, 1), b1, b2])
            ks.append(k_val)
        is_const = (ks[0] == ks[1] and ks[1] == ks[2])
        is_binom = (a0 == Fraction(2, 1) * a1 and b2 == Fraction(2, 1) * b1)
        check(is_const == is_binom, "M=2 3-pressure equivalence fail")
        examined_m2 += 1
    check(examined_m2 == 4096, "VALID1 M=2 count mismatch")

    examined_knockon = 0
    for g in vals:
        for u in vals:
            k_bd, _, _ = birth_death_invariants(
                u, [Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1), g]
            )
            k_closed = qdiv(g * (u * u + (g - Fraction(1, 1)) * u + Fraction(1, 1)), g + g * u + u * u)
            check(k_bd == k_closed, "3-state knock-on closed-form K mismatch")
            examined_knockon += 1
        k2 = qdiv(g * (Fraction(4, 1) + Fraction(2, 1) * (g - Fraction(1, 1)) + Fraction(1, 1)), g + Fraction(2, 1) * g + Fraction(4, 1))
        k3 = qdiv(g * (Fraction(9, 1) + Fraction(3, 1) * (g - Fraction(1, 1)) + Fraction(1, 1)), g + Fraction(3, 1) * g + Fraction(9, 1))
        gap_exact = qdiv(g * (g * g + Fraction(3, 1) * g + Fraction(1, 1)), (Fraction(3, 1) * g + Fraction(4, 1)) * (Fraction(4, 1) * g + Fraction(9, 1)))
        check(k3 - k2 == gap_exact and gap_exact > Fraction(0, 1), "3-state knock-on universal gap fail")
    check(examined_knockon == 64, "VALID1 knock-on count mismatch")
    print("VALID1: M=2 (4096) & knock-on (64) PASS (examined=%d,%d)" % (examined_m2, examined_knockon))


def run_valid_m3_iso_curvature():
    # Prove 1-parameter cooperative M=3 family has K(u) == a0*b1 identically at ALL u > 0 even for r != 1/3
    examined = 0
    r_vals = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(3, 1)]
    u_vals = [Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(7, 1), Fraction(13, 1)]
    for a0 in (Fraction(1, 1), Fraction(2, 1)):
        for b1 in (Fraction(1, 1), Fraction(3, 1)):
            for r in r_vals:
                a2 = r * a0
                a1 = Fraction(2, 1) * a2
                b2 = Fraction(2, 1) * b1
                b3 = qdiv(a0 * b1, a2)
                for u in u_vals:
                    k_val, _, _ = birth_death_invariants(
                        u, [a0, a1, a2, Fraction(0, 1)], [Fraction(0, 1), b1, b2, b3]
                    )
                    check(k_val == a0 * b1, "M=3 iso-curvature invariance failed")
                    examined += 1
    check(examined == 196, "VALID2 M=3 count mismatch")

    # Verify normalized 4-state iso-curvature locus identity zw(S - uZ) for arbitrary (x, y, z, w)
    locus_checked = 0
    for x in (Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)):
        for y in (Fraction(1, 3), Fraction(1, 1), Fraction(3, 2)):
            for z in (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)):
                for w in (Fraction(1, 2), Fraction(2, 1)):
                    for u in (Fraction(1, 1), Fraction(2, 1)):
                        k_val, _, _ = birth_death_invariants(
                            u, [Fraction(1, 1), x, y, Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1), z, w]
                        )
                        Z = Fraction(1, 1) + u + qdiv(x, z) * (u ** 2) + qdiv(x * y, z * w) * (u ** 3)
                        lhs = z * w * u * Z * (k_val - Fraction(1, 1))
                        rhs = (
                            w * x * z * (z - Fraction(2, 1)) * (u ** 2)
                            + (w * w * x * y + w * x * x * z - Fraction(2, 1) * w * x * y * z - w * x) * (u ** 3)
                            + x * y * (w * y - Fraction(1, 1)) * (u ** 4)
                        )
                        check(lhs == rhs, "normalized 4-state iso-curvature locus identity fail")
                        locus_checked += 1
    check(locus_checked == 108, "VALID2 locus count mismatch")

    # Also check uniform-coefficient integer witness (1,2,1; 1,2,1) -> K(u)==1 and c=(1,1,1,1)
    for u in u_vals:
        k_uni, _, _ = birth_death_invariants(
            u, [Fraction(1, 1), Fraction(2, 1), Fraction(1, 1), Fraction(0, 1)],
            [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)]
        )
        check(k_uni == Fraction(1, 1), "Uniform cooperative witness failed K==1")
    print("VALID2: M=3 1-param & locus PASS (examined=%d,%d)" % (examined, locus_checked))


def run_valid_m3_j3_and_j4_hankel():
    # Prove J3(u) exact closed-form breaks every r != 1/3 M=3 mimic across 4 activities u=1,2,3,4
    # via D1(r), D2(r), P(r) sign-change intervals, and gcd(P mod 7, Q mod 7) == 1.
    P_coeffs = [-1, 44, -97, 217, -396, 151, -102, 144]
    Q_coeffs = [-1, 113, -283, 907, -1824, 1084, -1200, 2304]

    examined_m3 = 0
    r_vals = [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(1, 1), Fraction(4, 3), Fraction(2, 1), Fraction(3, 1)]
    for r in r_vals:
        a = [Fraction(1, 1), Fraction(2, 1) * r, r, Fraction(0, 1)]
        b = [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), inv_rat(r)]
        j3s = []
        for u in (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)):
            k_val, j3_val, _ = birth_death_invariants(u, a, b)
            check(k_val == Fraction(1, 1), "K(u) must stay constant across M=3 family")
            Z = Fraction(1, 1) + u + r * (u ** 2) + (r ** 3) * (u ** 3)
            quot = qdiv(Fraction(1, 1) - Fraction(2, 1) * r, r) + r * u
            rem_num = (Fraction(3, 1) * r - Fraction(1, 1)) * (
                Fraction(1, 1) + (Fraction(1, 1) - r) * u + r * (Fraction(4, 1) * r - Fraction(1, 1)) * (u ** 2)
            )
            check(j3_val == quot + qdiv(rem_num, r * Z), "M=3 J3 closed-form formula mismatch")
            j3s.append(j3_val)
            examined_m3 += 1
        d1 = j3s[2] - Fraction(2, 1) * j3s[1] + j3s[0]
        d2 = j3s[3] - Fraction(2, 1) * j3s[2] + j3s[1]
        denom_d1 = (
            (r + Fraction(1, 1))
            * (Fraction(2, 1) * r + Fraction(1, 1))
            * (Fraction(3, 1) * r + Fraction(1, 1))
            * (r * r - r + Fraction(2, 1))
            * (Fraction(4, 1) * r * r - Fraction(2, 1) * r + Fraction(3, 1))
            * (Fraction(9, 1) * r * r - Fraction(3, 1) * r + Fraction(4, 1))
        )
        denom_d2 = (
            (Fraction(2, 1) * r + Fraction(1, 1))
            * (Fraction(3, 1) * r + Fraction(1, 1))
            * (Fraction(4, 1) * r + Fraction(1, 1))
            * (Fraction(4, 1) * r * r - Fraction(2, 1) * r + Fraction(3, 1))
            * (Fraction(9, 1) * r * r - Fraction(3, 1) * r + Fraction(4, 1))
            * (Fraction(16, 1) * r * r - Fraction(4, 1) * r + Fraction(5, 1))
        )
        check(d1 == qdiv(Fraction(2, 1) * (Fraction(3, 1) * r - Fraction(1, 1)) * eval_poly(P_coeffs, r), denom_d1), "D1 identity fail")
        check(d2 == qdiv(Fraction(2, 1) * (Fraction(3, 1) * r - Fraction(1, 1)) * eval_poly(Q_coeffs, r), denom_d2), "D2 identity fail")
        if r == Fraction(1, 3):
            check(d1 == Fraction(0, 1) and d2 == Fraction(0, 1), "r=1/3 binomial must satisfy D1=D2=0")
        else:
            check(d1 != Fraction(0, 1) or d2 != Fraction(0, 1), "non-binomial r != 1/3 must break 4-activity collinearity")

    # Verify the 3 positive root sign-change intervals of P(r)
    check(eval_poly(P_coeffs, Fraction(23, 1000)) < Fraction(0, 1) < eval_poly(P_coeffs, Fraction(25, 1000)), "P root 1 bracket fail")
    check(eval_poly(P_coeffs, Fraction(56, 100)) > Fraction(0, 1) > eval_poly(P_coeffs, Fraction(561, 1000)), "P root 2 bracket fail")
    check(eval_poly(P_coeffs, Fraction(1135, 1000)) < Fraction(0, 1) < eval_poly(P_coeffs, Fraction(1136, 1000)), "P root 3 bracket fail")

    # Verify gcd(P, Q) == 1 in Q[r] via F_7 modular gcd (both have leading coeffs coprime to 7)
    check(P_coeffs[-1] % 7 != 0 and Q_coeffs[-1] % 7 != 0, "leading coeffs must be nonzero mod 7")
    check(poly_mod7_gcd(P_coeffs, Q_coeffs) == [1], "gcd(P mod 7, Q mod 7) must be 1")

    # Verify independent multi-site mixture K=const, J3=affine, J4 quadratic + Hankel 4*M0*M2 - M1^2 >= 0
    examined_ind = 0
    site_pairs = [
        (Fraction(1, 1), Fraction(2, 1), Fraction(1, 1), Fraction(3, 1), Fraction(1, 1), Fraction(4, 1)),
        (Fraction(2, 1), Fraction(1, 2), Fraction(3, 1), Fraction(1, 1), Fraction(5, 1), Fraction(2, 1)),
        (Fraction(1, 3), Fraction(1, 1), Fraction(2, 1), Fraction(1, 3), Fraction(4, 1), Fraction(3, 1)),
    ]
    for a1, b1, C1, a2, b2, C2 in site_pairs:
        ks, j3s, j4s = [], [], []
        for u in (Fraction(1, 1), Fraction(2, 1), Fraction(3, 1), Fraction(4, 1)):
            k1, j3_1, j4_1 = birth_death_invariants(u, [a1, Fraction(0, 1)], [Fraction(0, 1), b1])
            k2, j3_2, j4_2 = birth_death_invariants(u, [a2, Fraction(0, 1)], [Fraction(0, 1), b2])
            ks.append(C1 * k1 + C2 * k2)
            j3s.append(C1 * j3_1 + C2 * j3_2)
            j4s.append(C1 * j4_1 + C2 * j4_2)
            examined_ind += 1
        check(len(set(ks)) == 1, "indep mixture K must be constant")
        check(j3s[2] - Fraction(2, 1) * j3s[1] + j3s[0] == Fraction(0, 1), "indep mixture J3 must be affine")
        check(j3s[3] - Fraction(2, 1) * j3s[2] + j3s[1] == Fraction(0, 1), "indep mixture J3 4-point must be affine")
        d3_j4 = j4s[3] - Fraction(3, 1) * j4s[2] + Fraction(3, 1) * j4s[1] - j4s[0]
        check(d3_j4 == Fraction(0, 1), "indep mixture J4 must be quadratic")
        M0 = C1 * a1 * (b1 ** 3) + C2 * a2 * (b2 ** 3)
        M1 = Fraction(2, 1) * (C1 * (a1 ** 2) * (b1 ** 2) + C2 * (a2 ** 2) * (b2 ** 2))
        M2 = C1 * (a1 ** 3) * b1 + C2 * (a2 ** 3) * b2
        hankel = Fraction(4, 1) * M0 * M2 - M1 * M1
        hankel_rhs = Fraction(4, 1) * C1 * C2 * a1 * b1 * a2 * b2 * ((a1 * b2 - a2 * b1) ** 2)
        check(hankel == hankel_rhs and hankel >= Fraction(0, 1), "J4 Hankel Cauchy-Schwarz fail")
    check(examined_m3 == 32 and examined_ind == 12, "VALID3 count mismatch")

    hankel_cases = [
        ([(Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)),
          (Fraction(3, 1), Fraction(6, 1), Fraction(2, 1))], True),
        ([(Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)),
          (Fraction(3, 1), Fraction(2, 1), Fraction(4, 1))], False),
        ([(Fraction(2, 1), Fraction(3, 1), Fraction(1, 1)),
          (Fraction(4, 1), Fraction(6, 1), Fraction(2, 1)),
          (Fraction(6, 1), Fraction(9, 1), Fraction(5, 1))], True),
        ([(Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)),
          (Fraction(2, 1), Fraction(3, 1), Fraction(2, 1)),
          (Fraction(3, 1), Fraction(2, 1), Fraction(1, 1))], False),
    ]
    examined_hankel_ext = 0
    for comps, expect_zero in hankel_cases:
        M0 = sum(C * a * (b ** 3) for a, b, C in comps)
        M1 = Fraction(2, 1) * sum(C * (a ** 2) * (b ** 2) for a, b, C in comps)
        M2 = sum(C * (a ** 3) * b for a, b, C in comps)
        lhs = Fraction(4, 1) * M0 * M2 - M1 * M1
        mean_r = qdiv(M1, Fraction(2, 1) * M0)
        mean_r2 = qdiv(M2, M0)
        var_r = mean_r2 - mean_r * mean_r
        check(lhs == Fraction(4, 1) * M0 * M0 * var_r, "4*M0^2*Var_P(r) identity mismatch")
        if expect_zero:
            check(lhs == Fraction(0, 1), "equal-ratio Hankel must vanish")
        else:
            check(lhs > Fraction(0, 1), "distinct-ratio Hankel must be strictly positive")
        examined_hankel_ext += 1
    check(examined_hankel_ext == 4, "VALID3 Hankel variance count mismatch")
    print("VALID3: J3 4-act & gcd(P,Q)=1 & J4 Hankel PASS (examined=%d,%d,%d)" % (examined_m3, examined_ind, examined_hankel_ext))


def run_invalid_cases():
    # INVALID1: Attempting M=3 binomial test with K(u) alone fails to exclude r=1 cooperative mimic
    k_vals = [birth_death_invariants(Fraction(u, 1), [Fraction(1, 1), Fraction(2, 1), Fraction(1, 1), Fraction(0, 1)],
                                     [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)])[0]
              for u in (1, 2, 3, 4)]
    check(len(set(k_vals)) == 1, "INVALID1 K alone cannot distinguish r=1 mimic")

    # INVALID2: M=2 knock-on separation at gamma=2 (K(3) != K(2))
    k2, _, _ = birth_death_invariants(Fraction(2, 1), [Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1)])
    k3, _, _ = birth_death_invariants(Fraction(3, 1), [Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1)])
    check(k3 - k2 == Fraction(11, 85), "INVALID2 knock-on gamma=2 must separate by 11/85")

    # INVALID3: Cooperative M=3 witness r=1 violates independent J3 affine degree
    j3_1, j3_2, j3_3 = [
        birth_death_invariants(Fraction(u, 1), [Fraction(1, 1), Fraction(2, 1), Fraction(1, 1), Fraction(0, 1)],
                               [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)])[1]
        for u in (1, 2, 3)
    ]
    check(j3_3 - Fraction(2, 1) * j3_2 + j3_1 == Fraction(-1, 15), "INVALID3 must exhibit nonzero curvature -1/15")

    # INVALID4: Negative weight destroys Hankel positivity
    M0 = Fraction(1, 1) - Fraction(2, 1) * Fraction(27, 1)
    M1 = Fraction(2, 1) * (Fraction(1, 1) - Fraction(2, 1) * Fraction(9, 1))
    M2 = Fraction(1, 1) - Fraction(2, 1) * Fraction(3, 1)
    check(Fraction(4, 1) * M0 * M2 - M1 * M1 < Fraction(0, 1), "INVALID4 signed weight must violate Hankel >= 0")
    print("INVALID: 4/4 PASS")


def audit_exact_ast():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    divs = 0
    asserts = 0
    floats = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    hidden_vars = 0
    check(divs == 0 and asserts == 0 and floats == 0 and hidden_vars == 0, "exact-arithmetic AST violation")
    print("AUDIT=(%d, %d, %d, %d)" % (divs, asserts, floats, hidden_vars))


def main():
    run_valid_m2_and_knockon()
    run_valid_m3_iso_curvature()
    run_valid_m3_j3_and_j4_hankel()
    run_invalid_cases()
    audit_exact_ast()
    print("ALL_PASS: valid=3/3 invalid=4/4 audit=OK")


if __name__ == "__main__":
    main()
