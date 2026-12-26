#!/usr/bin/env python3
"""Pure-rational 8-gate verifier for Haldane 1:1 level-set roots and general-t inversion."""

from fractions import Fraction
import hashlib
import json
import sys


def u_rate(x: Fraction, q: Fraction) -> Fraction:
    """Dimensionless 1:1 Haldane rate u(x; 1/q^2) = q^2*x / (q^2 + q^2*x + x^2)."""
    q2 = q * q
    return (q2 * x) / (q2 + q2 * x + x * x)


def u_max(q: Fraction) -> Fraction:
    return q / (q + 2)


def run_gates():
    results = []

    # Gate 1: Exact SOS ceiling identity u_max(q) - u(x; 1/q^2) >= 0
    for q in [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(6, 5), Fraction(3)]:
        for x in [Fraction(1, 16), Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(6)]:
            gap = u_max(q) - u_rate(x, q)
            sos = (q * (x - q) ** 2) / ((q + 2) * (q * q + q * q * x + x * x))
            assert gap == sos and gap >= 0
            assert (x == q) == (gap == 0)
    results.append({"gate": 1, "name": "Haldane SOS ceiling identity", "passed": True})

    # Gate 2: General relative height t = (q + 2) / (q + rho + 1/rho) and root pairing
    for rho in [Fraction(3, 2), Fraction(2), Fraction(4), Fraction(5)]:
        for q in [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(6, 5), Fraction(3)]:
            t = (q + 2) / (q + rho + Fraction(1, 1) / rho)
            assert Fraction(0) < t < Fraction(1)
            xm, xp = q / rho, q * rho
            assert xm * xp == q * q
            assert xp / xm == rho * rho
            assert u_rate(xm, q) == t * u_max(q)
            assert u_rate(xp, q) == t * u_max(q)
    results.append({"gate": 2, "name": "General-t level-set root pairing", "passed": True})

    # Gate 3: Exact rational inversion q = [t*(rho + 1/rho) - 2] / (1 - t)
    for rho in [Fraction(3, 2), Fraction(2), Fraction(3), Fraction(4), Fraction(5)]:
        s_rho = rho + Fraction(1, 1) / rho
        for t in [Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)]:
            if t * s_rho > 2:
                q_rec = (t * s_rho - 2) / (1 - t)
                assert q_rec > 0
                t_check = (q_rec + 2) / (q_rec + s_rho)
                assert t_check == t
                xm, xp = q_rec / rho, q_rec * rho
                assert u_rate(xm, q_rec) == t * u_max(q_rec)
                assert u_rate(xp, q_rec) == t * u_max(q_rec)
    results.append({"gate": 3, "name": "General-t exact rational inversion", "passed": True})

    # Gate 4: Half-height specialization (t = 1/2) and universal 7 + 4*sqrt(3) floor
    for rho in [Fraction(4), Fraction(5), Fraction(9, 2), Fraction(10)]:
        q = rho + Fraction(1, 1) / rho - 4
        assert q > 0
        xm, xp = q / rho, q * rho
        assert (xp - xm) ** 2 == q ** 2 * (q + 2) * (q + 6)
        assert u_rate(xm, q) == u_max(q) / 2
        assert u_rate(xp, q) == u_max(q) / 2
    # Witness 1: rho = 4 -> q = 1/4, u_max = 1/9
    assert Fraction(4) + Fraction(1, 4) - 4 == Fraction(1, 4)
    assert u_max(Fraction(1, 4)) == Fraction(1, 9)
    # Witness 2: rho = 5 -> q = 6/5, u_max = 3/8
    assert Fraction(5) + Fraction(1, 5) - 4 == Fraction(6, 5)
    assert u_max(Fraction(6, 5)) == Fraction(3, 8)
    results.append({"gate": 4, "name": "Half-height specialization and witnesses", "passed": True})

    # Gate 5: InvalidCase boundary — refutation when t*(rho + 1/rho) <= 2 or R_{1/2} <= 7 + 4*sqrt(3)
    rho_bad = Fraction(7, 2)  # R_{1/2} = 49/4 = 12.25 < 7 + 4*sqrt(3)
    q_bad = (Fraction(1, 2) * (rho_bad + Fraction(1, 1) / rho_bad) - 2) / (1 - Fraction(1, 2))
    assert q_bad == Fraction(-3, 14) and q_bad < 0
    # General-t InvalidCase: rho = 2 (rho + 1/rho = 5/2), t = 4/5 gives boundary t*(rho+1/rho) = 2 -> q = 0
    q_zero = (Fraction(4, 5) * (Fraction(2) + Fraction(1, 2)) - 2) / (1 - Fraction(4, 5))
    assert q_zero == 0
    # Integer bracket for 7 + 4*sqrt(3) in (13, 14): 6^2 = 36 < 48 < 49 = 7^2
    assert (13 - 7) ** 2 < 48 < (14 - 7) ** 2
    results.append({"gate": 5, "name": "InvalidCase realizability boundary", "passed": True})

    # Gate 6: Vieta sum & product invariance across 0 < u_0 < u_max
    q_v = Fraction(6, 5)
    for t in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
        u0 = t * u_max(q_v)
        # Solve quadratic x^2 - q^2*(1/u0 - 1)*x + q^2 = 0 via exact rho where rational, or check Vieta form
        assert (q_v ** 2) * (Fraction(1, 1) / u0 - 1) == q_v * (q_v + 2 - t * q_v) / t
    # Exact Vieta check at witness (rho=4, q=1/4, t=1/2)
    xm_w, xp_w = Fraction(1, 16), Fraction(1)
    u0_w = Fraction(1, 18)
    assert xm_w * xp_w == Fraction(1, 16)
    assert xm_w + xp_w == Fraction(1, 16) * (Fraction(1, 1) / u0_w - 1)
    results.append({"gate": 6, "name": "Vieta product and sum invariance", "passed": True})

    # Gate 7: Symmetry x <-> q^2 / x invariance of u(x; 1/q^2)
    for q in [Fraction(1, 4), Fraction(6, 5), Fraction(2)]:
        for x in [Fraction(1, 8), Fraction(1, 3), Fraction(3, 2), Fraction(5)]:
            x_dual = (q * q) / x
            assert u_rate(x, q) == u_rate(x_dual, q)
    results.append({"gate": 7, "name": "Geometric inversion symmetry x <-> q^2/x", "passed": True})

    # Gate 8: Large rational grid check (4,096 pairs) for t = (q+2)/(q + rho + 1/rho) inversion
    count = 0
    for i in range(1, 65):
        rho = Fraction(i + 64, 64)  # rho in (1, 2]
        s_rho = rho + Fraction(1, 1) / rho
        for j in range(1, 65):
            q = Fraction(j, 16)  # q in (0, 4]
            t = (q + 2) / (q + s_rho)
            assert Fraction(0) < t < Fraction(1)
            assert t * s_rho > 2
            q_rec = (t * s_rho - 2) / (1 - t)
            assert q_rec == q
            count += 1
    assert count == 4096
    results.append({"gate": 8, "name": "4096-pair rational grid inversion", "passed": True})

    return results


def main() -> int:
    results = run_gates()
    passed = sum(1 for r in results if r["passed"])
    total = len(results)
    payload = {"summary": f"{passed}/{total}", "gates": results}
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"SUMMARY {passed} {total}")
    print(f"CANONICAL_SHA256 {digest}")
    if passed == total:
        print(f"ALL GATES PASSED: {passed}/{total} (source checks passed)")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
