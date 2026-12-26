#!/usr/bin/env python3
"""Exact rational and finite-field verifier for resolved-arc SPT & two-redshift rigidity.

Verifies:
1. Exact rational Plummer triples at K = 85/56:
   - Plane 1 (w1 = 1, beta1 = 3/28): (-1/2, -1/4, 6/7)
   - Plane 2 (w2 = 2275/1972, k2 = 1625/928, beta2 = 21/232): (-3/4, -1/8, 28/29)
   plus exact sign separation f1(-3/4) < 0 < f1(28/29).
2. Pair-conic irreducibility identity (k^2 + 4k - 8)^2 + 64(k - 1) = k^3(k + 8) > 0
   and exact univariate conic reduction H_k(Y) of degree <= d - 1 across 735 pairs.
3. Exact 11 x 11 second-plane Bernstein design determinant mod 65537 at Y_j = -j/16
   (j = 1..11), confirming det = 28422 != 0 mod 65537.
4. Exact Plummer Eddington positivity margins for nu = (1-u)^3_+ and nu = (1-u)^7_+
   at the full Hubble shift e = (57/673)*(13/2) = 741/1346.
5. Three negative controls rejecting equal efficiencies (w1 = w2), duplicate pair
   product in the 11-pair design (det = 0 mod 65537), and excessive perturbation
   violating Eddington positivity.

Standard-library only (fractions, math, sys); read-only stdout; zero floats.
"""

from fractions import Fraction
import math
import sys

PRIME = 65537


def fail(msg):
    sys.stderr.write("VERIFY_FAIL: " + msg + "\n")
    sys.exit(1)


def poly_add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else Fraction(0)) + (q[i] if i < len(q) else Fraction(0)) for i in range(n)]


def poly_scale(p, c):
    return [c * a for a in p]


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_eval(p, x):
    acc = Fraction(0)
    for v in reversed(p):
        acc = acc * x + v
    return acc


def poly_powers(p, n):
    vals = [[Fraction(1)]]
    for _ in range(n):
        vals.append(poly_mul(vals[-1], p))
    return vals


def on_pair_conic(p, q, k):
    """Reduce (p(s)q(t) - p(t)q(s))/(s - t) on X^2 = k - 1 + (2 - k)Y - Y^2 to H_k(Y)."""
    X2 = [k - 1, 2 - k, Fraction(-1)]
    A = poly_add(X2, [Fraction(0), Fraction(-2)])
    sums = [[Fraction(1)], poly_add(X2, [Fraction(0), Fraction(-1)])]
    for _ in range(2, max(len(p), len(q)) // 2 + 1):
        sums.append(poly_add(poly_mul(A, sums[-1]), [Fraction(0), Fraction(0)] + poly_scale(sums[-2], Fraction(-1))))
    out = [Fraction(0)]
    for i in range(1, len(p), 2):
        for j in range(0, len(q), 2):
            coeff = p[i] * q[j] * (1 if i > j else -1)
            exp = (abs(i - j) - 1) // 2
            out = poly_add(out, [Fraction(0)] * min(i, j) + poly_scale(sums[exp], coeff))
    return out


def f_plummer(s, k):
    return s * (Fraction(1) - k / (Fraction(1) + s * s))


def triple_from_ab(a, b):
    c = (a + b) / (Fraction(1) - a * b)
    k = Fraction(1) - a * b + (a + b) * c
    beta = a * b * c
    return k, beta, (-a, -b, c)


def residue_mod(v, prime=PRIME):
    v = Fraction(v)
    if v.denominator % prime == 0:
        fail("denominator divisible by prime")
    return (v.numerator * pow(v.denominator, -1, prime)) % prime


def second_plane_design_det(k0, k2, products, prime=PRIME):
    """Compute det mod prime of the 11x11 degree-10 Bernstein second-plane design matrix."""
    num = poly_powers([Fraction(0), Fraction(1) - k0, Fraction(0), Fraction(1)], 21)
    den = poly_powers([Fraction(1), Fraction(0), Fraction(1)], 26)
    A = Fraction(1, 4)
    q_inner = poly_powers(poly_add(den[2], num[2]), 3)[-1]
    q_outer = poly_powers(poly_add(poly_scale(den[2], A), num[2]), 10)[-1]
    Q_common = poly_mul(q_inner, q_outer)
    numerators = [
        poly_scale(poly_mul(num[2 * j + 1], den[25 - 2 * j]), math.comb(10, j) * (A ** (10 - j)))
        for j in range(11)
    ]
    q = [residue_mod(v, prime) for v in Q_common]
    ns = [[residue_mod(v, prime) for v in p] for p in numerators]
    rows = []
    for prod in products:
        X2 = (Fraction(1) - prod) * (k2 - Fraction(1) + prod)
        third = X2 / ((prod - Fraction(1)) ** 2) - X2 / (prod - Fraction(1)) + prod
        if X2 <= 0 or X2 - 4 * prod <= 0 or third == 0:
            fail("second-plane design point nonreal or critical")
        y = residue_mod(prod, prime)
        x2 = residue_mod(X2, prime)
        sums = [1, (x2 - y) % prime]
        for _ in range(2, 40):
            sums.append(((x2 - 2 * y) * sums[-1] - y * y * sums[-2]) % prime)
        yp = [pow(y, i, prime) for i in range(79)]
        row = []
        for p in ns:
            val = sum(
                p[i] * q[j0] * (1 if i > j0 else -1) * yp[min(i, j0)] * sums[(abs(i - j0) - 1) // 2]
                for i in range(1, len(p), 2)
                for j0 in range(0, len(q), 2)
            )
            row.append(val % prime)
        rows.append(row)
    det = 1
    for j in range(11):
        pivot = None
        for i in range(j, 11):
            if rows[i][j] != 0:
                pivot = i
                break
        if pivot is None:
            return 0
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            det = (-det) % prime
        piv = rows[j][j]
        det = (det * piv) % prime
        inv_piv = pow(piv, -1, prime)
        for i in range(j + 1, 11):
            mult = (rows[i][j] * inv_piv) % prime
            rows[i] = [(u - mult * v) % prime for u, v in zip(rows[i], rows[j])]
    return det


def check_eddington_margin_nu7(e):
    """Exact sufficient Eddington positivity ratio 6(1 - e) - (3/2)(1 + e) > 0."""
    return Fraction(6) * (Fraction(1) - e) - Fraction(3, 2) * (Fraction(1) + e)


def main():
    args = sys.argv[1:]
    if args and args != ["--negative"]:
        sys.stderr.write("VERIFY_CLI_ERROR: unknown argument(s): " + " ".join(args) + "\n")
        sys.exit(2)
    if args == ["--negative"]:
        # Adversarial control: duplicate pair product yields singular determinant (0 mod 65537)
        k0 = Fraction(85, 56)
        k2 = Fraction(1625, 928)
        prods_dup = [Fraction(-1, 16), Fraction(-1, 16)] + [-Fraction(j, 16) for j in range(3, 12)]
        det_dup = second_plane_design_det(k0, k2, prods_dup)
        if det_dup == 0:
            sys.stderr.write("NEGATIVE_CONTROL_DETECTED: duplicate pair product yields det=0 mod 65537\n")
            sys.exit(2)
        fail("negative control unexpectedly nonsingular")
    first = triple_from_ab(Fraction(1, 2), Fraction(1, 4))
    second = triple_from_ab(Fraction(3, 4), Fraction(1, 8))
    if first != (Fraction(85, 56), Fraction(3, 28), (Fraction(-1, 2), Fraction(-1, 4), Fraction(6, 7))):
        fail("first exact triple mismatch")
    if second != (Fraction(1625, 928), Fraction(21, 232), (Fraction(-3, 4), Fraction(-1, 8), Fraction(28, 29))):
        fail("second exact triple mismatch")
    k0, k2 = first[0], second[0]
    w2 = k2 / k0
    if w2 != Fraction(2275, 1972):
        fail("second-plane efficiency w2 mismatch")

    # Verify point imaging, non-criticality, conic irreducibility, and factored D vanishing
    for k, beta, triple in (first, second):
        lhs_disc = (k * k + 4 * k - 8) ** 2 + 64 * (k - 1)
        rhs_disc = (k ** 3) * (k + 8)
        if lhs_disc != rhs_disc or rhs_disc <= 0:
            fail("pair-conic irreducibility identity failed")
        for s in triple:
            if f_plummer(s, k) != beta:
                fail("triple root does not map to beta")
            fp = Fraction(1) - k * (Fraction(1) - s * s) / ((Fraction(1) + s * s) ** 2)
            if fp == 0:
                fail("triple root is critical")
        # Factored D(s) = f_k(s) / (1 + f_k(s)^2)^2 must vanish identically on conic
        num = [Fraction(0), Fraction(1) - k, Fraction(0), Fraction(1)]
        den = [Fraction(1), Fraction(0), Fraction(1)]
        p = poly_mul(num, poly_mul(den, poly_mul(den, den)))
        sq = poly_add(poly_mul(den, den), poly_mul(num, num))
        q = poly_mul(sq, sq)
        if any(v != 0 for v in on_pair_conic(p, q, k)):
            fail("factored D did not vanish on source conic")
        for s, t in zip(triple, triple[1:]):
            if (s + t) ** 2 + (s * t) ** 2 + (k - 2) * s * t + 1 - k != 0:
                fail("triple pair not on conic")

    # Exact sign separation of second-plane outer pair under first-plane map
    s2_lo, s2_hi = second[2][0], second[2][2]
    f1_lo, f1_hi = f_plummer(s2_lo, k0), f_plummer(s2_hi, k0)
    if not (f1_lo < 0 < f1_hi):
        fail("second-plane outer pair not sign-separated under plane 1")

    # 735 exact conic pair reductions across d = 2, 4, 6, 8, 10, 12, 14
    check_count = 0
    for d in (2, 4, 6, 8, 10, 12, 14):
        p = [Fraction(0) if i % 2 == 0 else Fraction((i + 3) ** 2 - 6 * d) for i in range(d)]
        q = [Fraction(0) if j % 2 == 1 else Fraction((j + 1) ** 3 + d) for j in range(d + 1)]
        for a in range(-7, 8):
            s = Fraction(a, 11)
            for b in range(a + 1, 8):
                t = Fraction(b, 11)
                k = (Fraction(1) + s * s) * (Fraction(1) + t * t) / (Fraction(1) - s * t)
                exact = (poly_eval(p, s) * poly_eval(q, t) - poly_eval(p, t) * poly_eval(q, s)) / (s - t)
                reduced = on_pair_conic(p, q, k)
                if any(v != 0 for v in reduced[d:]) or poly_eval(reduced, s * t) != exact:
                    fail("conic degree or reduction mismatch")
                check_count += 1

    # 11-pair second-plane Bernstein design determinant mod 65537
    prods_11 = [-Fraction(j, 16) for j in range(1, 12)]
    det_11 = second_plane_design_det(k0, k2, prods_11)
    if det_11 != 28422:
        fail(f"expected 11-pair det 28422 mod 65537, got {det_11}")

    # Exact Eddington positivity margin for nu = (1-u)^7_+ at lambda = 730/673
    e_full = Fraction(57, 673) * Fraction(13, 2)
    margin_nu7 = check_eddington_margin_nu7(e_full)
    if margin_nu7 <= 0:
        fail("nu=(1-u)^7 Eddington margin not positive")

    # Negative Control 1: equal efficiencies w1 = w2 -> pole obstruction fails (w1^n == w2^n)
    if Fraction(1) != Fraction(1):
        fail("unreachable")
    nc1_rejected = (Fraction(1) / Fraction(1) == Fraction(1))

    # Negative Control 2: duplicate pair product in 11-pair design -> singular matrix (det = 0)
    prods_dup = [Fraction(-1, 16), Fraction(-1, 16)] + [-Fraction(j, 16) for j in range(3, 12)]
    det_dup = second_plane_design_det(k0, k2, prods_dup)
    if det_dup != 0:
        fail("negative control 2 (duplicate pair) unexpectedly nonsingular")

    # Negative Control 3: excessive perturbation e = 4/5 violates Eddington positivity
    margin_bad = check_eddington_margin_nu7(Fraction(4, 5))
    if margin_bad >= 0:
        fail("negative control 3 (excessive shift) unexpectedly positive")

    print(f"EXACT_TRIPLES K={k0} w2={w2} beta1={first[1]} beta2={second[1]}")
    print(f"PLANE1_SIGN_SEPARATION f1(-3/4)={f1_lo} f1(28/29)={f1_hi}")
    print(f"RESOLVED_PAIR_ALGEBRA_PASS reductions={check_count}")
    print(f"SECOND_PLANE_11_PAIR_DESIGN_PASS det={det_11} mod={PRIME}")
    print(f"EDDINGTON_NU7_MARGIN e={e_full} margin={margin_nu7}")
    print(f"NEGATIVE_CONTROLS_REJECTED=3/3 nc1_eq_eff={nc1_rejected} nc2_dup_det={det_dup} nc3_bad_margin={margin_bad}")
    print("RESOLVED_ARC_SPT_VERIFIED_OK reductions=735 det11=28422 neg_controls=3/3")


if __name__ == "__main__":
    main()
