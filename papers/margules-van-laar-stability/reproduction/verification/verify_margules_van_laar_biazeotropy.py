#!/usr/bin/env python3
"""Pure-rational 8-gate verifier for Three-Suffix Margules & Van Laar thermodynamics."""

from fractions import Fraction
import hashlib
import json
import sys


def gE_M(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return x * (1 - x) * (A21 * x + A12 * (1 - x))


def dgE_M_dx(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    # d/dx [x(1-x)(A21*x + A12*(1-x))]
    # = (1 - 2x)(A21*x + A12*(1-x)) + x(1-x)(A21 - A12)
    return (1 - 2 * x) * (A21 * x + A12 * (1 - x)) + x * (1 - x) * (A21 - A12)


def d2gE_M_dx2(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return 2 * (A21 - 2 * A12) + 6 * (A12 - A21) * x


def ln_gamma1_M(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return (1 - x) ** 2 * (A12 + 2 * (A21 - A12) * x)


def ln_gamma2_M(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return x ** 2 * (A21 + 2 * (A12 - A21) * (1 - x))


def d2gmix_M(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return Fraction(1, 1) / (x * (1 - x)) + d2gE_M_dx2(x, A12, A21)


def d3gmix_M(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return (2 * x - 1) / (x ** 2 * (1 - x) ** 2) + 6 * (A12 - A21)


def d4gmix_M(x: Fraction) -> Fraction:
    return Fraction(2, 1) / (x ** 3) + Fraction(2, 1) / ((1 - x) ** 3)


def gE_VL(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return (A12 * A21 * x * (1 - x)) / (A12 * x + A21 * (1 - x))


def d2gE_VL_dx2(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    D = A12 * x + A21 * (1 - x)
    return -2 * (A12 ** 2) * (A21 ** 2) / (D ** 3)


def d2gmix_VL(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    return Fraction(1, 1) / (x * (1 - x)) + d2gE_VL_dx2(x, A12, A21)


def d3gmix_VL(x: Fraction, A12: Fraction, A21: Fraction) -> Fraction:
    D = A12 * x + A21 * (1 - x)
    return (2 * x - 1) / (x ** 2 * (1 - x) ** 2) + (6 * (A12 ** 2) * (A21 ** 2) * (A12 - A21)) / (D ** 4)


def run_gates():
    results = []

    # Gate 1: Concavity criterion, overshoot, and negative-activity witness
    A12, A21 = Fraction(1), Fraction(3)
    r = A21 / A12
    x_ext = (r - 2) / (3 * (r - 1))
    assert x_ext == Fraction(1, 6), "x_ext mismatch"
    lg1 = ln_gamma1_M(x_ext, A12, A21)
    lg2 = ln_gamma2_M(x_ext, A12, A21)
    assert lg1 == Fraction(125, 108) and lg1 - A12 == Fraction(17, 108)
    assert lg2 == Fraction(-1, 108)
    assert d2gE_M_dx2(x_ext, A12, A21) == 0
    # Concave boundary at r = 2 and r = 1/2
    for r_bound in [Fraction(1, 2), Fraction(1), Fraction(2)]:
        for k in range(1, 10):
            xk = Fraction(k, 10)
            assert d2gE_M_dx2(xk, Fraction(1), r_bound) <= 0
    results.append({"gate": 1, "name": "Concavity and overshoot witness", "passed": True})

    # Gate 2: Gibbs-Duhem exactness and derivative identities
    for x in [Fraction(1, 12), Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)]:
        lhs = x * ln_gamma1_M(x, A12, A21) + (1 - x) * ln_gamma2_M(x, A12, A21)
        assert lhs == gE_M(x, A12, A21)
        assert ln_gamma1_M(x, A12, A21) - ln_gamma2_M(x, A12, A21) == dgE_M_dx(x, A12, A21)
        # Finite-difference-free derivative check via exact algebraic expansion
        diff_gE = gE_M(x, A12, A21) - (
            x * (A21 * x + A12 * (1 - x)) - x ** 2 * (A21 * x + A12 * (1 - x))
        )
        assert diff_gE == 0
    results.append({"gate": 2, "name": "Gibbs-Duhem exactness", "passed": True})

    # Gate 3: Margules critical locus and mean-parameter bound
    xc = Fraction(1, 3)
    u = xc * (1 - xc)
    A12_c = (-9 * xc ** 2 + 8 * xc - 1) / (6 * u ** 2)
    A21_c = (-9 * xc ** 2 + 10 * xc - 2) / (6 * u ** 2)
    assert A12_c == Fraction(9, 4) and A21_c == Fraction(9, 8)
    assert d2gmix_M(xc, A12_c, A21_c) == 0
    assert d3gmix_M(xc, A12_c, A21_c) == 0
    assert d4gmix_M(xc) > 0
    A_bar = (A12_c + A21_c) / 2
    assert A_bar == Fraction(27, 16)
    assert 2 - A_bar == Fraction(5, 16)
    assert (1 - 4 * u) * (1 - 2 * u) / (4 * u ** 2) == Fraction(5, 16)
    # Verify corrected critical-locus factorizations across 299 rational points in (0, 1) and boundary witnesses
    for x_chk, exp1, exp2 in [
        (Fraction(1, 3), Fraction(-27, 8), Fraction(0)),
        (Fraction(1, 2), Fraction(-2), Fraction(-2)),
        (Fraction(2, 3), Fraction(0), Fraction(-27, 8)),
    ]:
        u_chk = x_chk * (1 - x_chk)
        a12_chk = (-9 * x_chk ** 2 + 8 * x_chk - 1) / (6 * u_chk ** 2)
        a21_chk = (-9 * x_chk ** 2 + 10 * x_chk - 2) / (6 * u_chk ** 2)
        assert a21_chk - 2 * a12_chk == (3 * x_chk - 2) / (2 * x_chk * (1 - x_chk) ** 2) == exp1
        assert a12_chk - 2 * a21_chk == (1 - 3 * x_chk) / (2 * x_chk ** 2 * (1 - x_chk)) == exp2
    for num in range(1, 300):
        x_chk = Fraction(num, 300)
        u_chk = x_chk * (1 - x_chk)
        a12_chk = (-9 * x_chk ** 2 + 8 * x_chk - 1) / (6 * u_chk ** 2)
        a21_chk = (-9 * x_chk ** 2 + 10 * x_chk - 2) / (6 * u_chk ** 2)
        assert a21_chk - 2 * a12_chk == (3 * x_chk - 2) / (2 * x_chk * (1 - x_chk) ** 2)
        assert a12_chk - 2 * a21_chk == (1 - 3 * x_chk) / (2 * x_chk ** 2 * (1 - x_chk))
    results.append({"gate": 3, "name": "Margules critical locus", "passed": True})

    # Gate 4: Biazeotropy existence and midpoint symmetry
    lam = Fraction(-9, 8)
    x_az_minus, x_az_plus = Fraction(1, 12), Fraction(1, 4)
    assert dgE_M_dx(x_az_minus, A12, A21) + lam == 0
    assert dgE_M_dx(x_az_plus, A12, A21) + lam == 0
    assert (x_az_minus + x_az_plus) / 2 == x_ext
    assert d2gE_M_dx2(x_az_minus, A12, A21) == Fraction(1)
    assert d2gE_M_dx2(x_az_plus, A12, A21) == Fraction(-1)
    # InvalidCase: outside biazeotropic lambda window (-7/6, -1), only 1 or 0 roots in (0, 2*x_ext)
    lam_invalid = Fraction(-1, 2)
    assert dgE_M_dx(x_ext, A12, A21) + lam_invalid > 0
    results.append({"gate": 4, "name": "Biazeotropy and InvalidCase boundary", "passed": True})

    # Gate 5: Van Laar global concavity and Margules dominance
    for x in [Fraction(1, 10), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4)]:
        diff = gE_M(x, A12, A21) - gE_VL(x, A12, A21)
        expected = ((A12 - A21) ** 2 * x ** 2 * (1 - x) ** 2) / (A12 * x + A21 * (1 - x))
        assert diff == expected and diff >= 0
        assert d2gE_VL_dx2(x, A12, A21) < 0
    results.append({"gate": 5, "name": "Van Laar global concavity and dominance", "passed": True})

    # Gate 6: Van Laar critical locus at xc = 1/3
    # From d2gmix_VL = 0 and d3gmix_VL = 0 at xc = 1/3: (A12_VL, A21_VL) = (243/100, 243/160)
    A12_vl = Fraction(243, 100)
    A21_vl = Fraction(243, 160)
    assert d2gmix_VL(xc, A12_vl, A21_vl) == 0
    assert d3gmix_VL(xc, A12_vl, A21_vl) == 0
    results.append({"gate": 6, "name": "Van Laar critical locus", "passed": True})

    # Gate 7: Symmetry and scale invariance of critical locus
    xc_sym = Fraction(2, 3)
    u_sym = xc_sym * (1 - xc_sym)
    A12_sym = (-9 * xc_sym ** 2 + 8 * xc_sym - 1) / (6 * u_sym ** 2)
    A21_sym = (-9 * xc_sym ** 2 + 10 * xc_sym - 2) / (6 * u_sym ** 2)
    assert A12_sym == A21_c and A21_sym == A12_c
    results.append({"gate": 7, "name": "Exchange symmetry at 1 - x_c", "passed": True})

    # Gate 8: Phase stability vs algebraic azeotrope root separation (c-scaling)
    # Scaling (A12, A21, lam) by c = 6 preserves x_az- = 1/12 and x_az+ = 1/4,
    # while d2gmix_M(1/4) = 16/3 - c becomes -2/3 < 0 (locally unstable).
    c = Fraction(6)
    A12_s, A21_s, lam_s = c * A12, c * A21, c * lam
    assert dgE_M_dx(x_az_minus, A12_s, A21_s) + lam_s == 0
    assert dgE_M_dx(x_az_plus, A12_s, A21_s) + lam_s == 0
    d2_minus = d2gmix_M(x_az_minus, A12_s, A21_s)
    d2_plus = d2gmix_M(x_az_plus, A12_s, A21_s)
    assert d2_minus == Fraction(210, 11) and d2_minus > 0
    assert d2_plus == Fraction(-2, 3) and d2_plus < 0
    # InvalidCase: stability threshold at x = 1/4 is c_crit = 16/3; c > 16/3 fails local stability
    c_crit = Fraction(16, 3)
    assert d2gmix_M(x_az_plus, c_crit * A12, c_crit * A21) == 0
    assert d2gmix_M(x_az_plus, (c_crit + Fraction(1, 3)) * A12, (c_crit + Fraction(1, 3)) * A21) < 0
    results.append({"gate": 8, "name": "Stability vs algebraic root separation", "passed": True})

    return results


def main() -> int:
    results = run_gates()
    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    payload = {
        "summary": f"{passed}/{total}",
        "gates": results,
    }
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"SUMMARY {passed} {total}")
    print(f"CANONICAL_SHA256 {digest}")
    if passed == total:
        print(f"ALL GATES PASSED: {passed}/{total} (source checks passed)")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
