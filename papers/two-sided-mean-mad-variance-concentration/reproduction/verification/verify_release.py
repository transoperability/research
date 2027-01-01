#!/usr/bin/env python3
"""Exact rational verifier for the witnesses of the paper (reads and writes no files)."""

from fractions import Fraction
import json


def verify_discrete_law(ys, ps, mu: Fraction, Delta: Fraction):
    assert sum(ps) == 1
    assert all(p >= 0 for p in ps)
    assert all(0 <= y <= 1 for y in ys)
    e1 = sum(p * y for p, y in zip(ps, ys))
    e2 = sum(p * y * y for p, y in zip(ps, ys))
    var = e2 - e1 * e1
    mad = sum(p * abs(y - mu) for p, y in zip(ps, ys))
    conc = sum(p for p, y in zip(ps, ys) if abs(y - mu) >= Delta)
    return e1, var, mad, conc


def verify_symmetric_khinchine(mu: Fraction, ws, ps, Delta: Fraction):
    assert sum(ps) == 1
    assert all(p >= 0 for p in ps)
    assert all(0 <= w <= min(mu, 1 - mu) for w in ws)
    # Y = mu + s * U * w, s in {-1, +1} symmetric, U ~ Unif(0, 1)
    ew = sum(p * w for p, w in zip(ps, ws))
    ew2 = sum(p * w * w for p, w in zip(ps, ws))
    mad = ew / 2
    var = ew2 / 3
    conc = sum(p * (w - Delta) / w for p, w in zip(ps, ws) if w > Delta)
    return mu, var, mad, conc


def run_exact_checks():
    results = {}

    # W1: Non-unimodal Two-Sided Coupled MMV Concentration
    mu1, d1, s2_1, Delta1 = Fraction(1, 2), Fraction(1, 5), Fraction(1, 20), Fraction(3, 10)
    u1 = Fraction(1, 10)
    e1, v1, m1, c1 = verify_discrete_law(
        [mu1 - Delta1, mu1 - u1, mu1 + u1, mu1 + Delta1],
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
        mu1,
        Delta1,
    )
    assert e1 == mu1 and v1 == s2_1 and m1 == d1
    coupled1 = (s2_1 - d1 ** 2) / (s2_1 + Delta1 ** 2 - 2 * d1 * Delta1)
    cheb1 = s2_1 / (Delta1 ** 2)
    mm1 = d1 / Delta1
    assert c1 == coupled1 == Fraction(1, 2)
    assert c1 < cheb1 == Fraction(5, 9) < mm1 == Fraction(2, 3)
    results["W1"] = {
        "mu": str(mu1), "d": str(d1), "sigma2": str(s2_1), "Delta": str(Delta1),
        "conc": str(c1), "chebyshev": str(cheb1), "mad_markov": str(mm1),
    }

    # W2: Unimodal Two-Sided MAD-Concentration (Factor-of-2 Sharpening)
    mu2, d2, s2_2, Delta2 = Fraction(1, 2), Fraction(1, 10), Fraction(2, 75), Fraction(1, 5)
    e2, v2, m2, c2 = verify_symmetric_khinchine(
        mu2, [Fraction(0), 2 * Delta2], [Fraction(1, 2), Fraction(1, 2)], Delta2
    )
    assert e2 == mu2 and v2 == s2_2 and m2 == d2
    uni_mad2 = d2 / (2 * Delta2)
    gw2 = 4 * s2_2 / (9 * Delta2 ** 2)
    gen_mm2 = d2 / Delta2
    assert c2 == uni_mad2 == Fraction(1, 4)
    assert c2 < gw2 == Fraction(8, 27) < gen_mm2 == Fraction(1, 2)
    results["W2"] = {
        "mu": str(mu2), "d": str(d2), "sigma2": str(s2_2), "Delta": str(Delta2),
        "uni_conc": str(c2), "gauss_winckler": str(gw2), "gen_mad_markov": str(gen_mm2),
    }

    # W3: Unimodal Gauss-Winckler Saturation (4*sigma^2 / (9*Delta^2))
    mu3, d3, s2_3, Delta3 = Fraction(1, 2), Fraction(1, 8), Fraction(1, 32), Fraction(1, 4)
    e3, v3, m3, c3 = verify_symmetric_khinchine(
        mu3, [Fraction(0), Fraction(3, 2) * Delta3], [Fraction(1, 3), Fraction(2, 3)], Delta3
    )
    assert e3 == mu3 and v3 == s2_3 and m3 == d3
    gw3 = 4 * s2_3 / (9 * Delta3 ** 2)
    uni_mad3 = d3 / (2 * Delta3)
    cheb3 = s2_3 / (Delta3 ** 2)
    assert c3 == gw3 == Fraction(2, 9)
    assert c3 < uni_mad3 == Fraction(1, 4) < cheb3 == Fraction(1, 2)
    results["W3"] = {
        "mu": str(mu3), "d": str(d3), "sigma2": str(s2_3), "Delta": str(Delta3),
        "uni_conc": str(c3), "uni_mad": str(uni_mad3), "chebyshev": str(cheb3),
    }

    # NC1: General Jensen violation (sigma2 < d^2)
    assert Fraction(1, 30) < Fraction(1, 5) ** 2
    # NC2: Unimodal Jensen violation (sigma2 < 4/3 * d^2)
    assert Fraction(1, 80) < Fraction(4, 3) * Fraction(1, 10) ** 2
    # NC3: Non-unimodal bound 1/2 exceeds unimodal bound 1/4 in W2
    assert gen_mm2 > uni_mad2

    # Equality cases of Theorem 2: w/(4D) - (w-D)/w = (w-2D)^2/(4Dw) and
    # 4w^2/(27D^2) - (w-D)/w = (2w-3D)^2 (w+3D)/(27 D^2 w), checked at rational points.
    D = Fraction(1, 5)
    for k in range(1, 60):
        w = Fraction(k, 37)
        if w >= D:
            assert w / (4 * D) - (w - D) / w == (w - 2 * D) ** 2 / (4 * D * w)
            assert 4 * w * w / (27 * D * D) - (w - D) / w == (2 * w - 3 * D) ** 2 * (w + 3 * D) / (27 * D * D * w)
    # NC4: off the equality lines the bound is not attained: at d=1/10, D=1/5, sigma2=3/100
    # attaining d/(2D) would need W in {0, 2D}, which forces sigma2 = 4dD/3 = 2/75 != 3/100.
    assert Fraction(4, 3) * Fraction(1, 10) * D != Fraction(3, 100)
    results["NC"] = {"NC1": "PASS_REJECTED", "NC2": "PASS_REJECTED", "NC3": "PASS_REJECTED", "NC4": "PASS_REJECTED"}
    return results


def main():
    results = run_exact_checks()
    print(json.dumps({"status": "PASS", "results": results}, indent=2))


if __name__ == "__main__":
    main()
