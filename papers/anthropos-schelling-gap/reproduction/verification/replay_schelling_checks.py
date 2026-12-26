"""Replay the symbolic and fixed-data investment checks."""
from fractions import Fraction
import json
from pathlib import Path

import sympy as sp


def check_identities_and_objectives(witnesses):
    S, tau, h, u = sp.symbols("S tau h u", positive=True)
    phi = (sp.sqrt(5) - 1) / 2
    coefficient = sp.simplify((1 + phi) / 2)
    if not (sp.simplify(coefficient - (1 + sp.sqrt(5)) / 4) == 0):
        raise RuntimeError("verification check failed")
    if not (sp.Float("0.80901699") < coefficient.evalf() < sp.Float("0.80901700")):
        raise RuntimeError("verification check failed")
    reduction = (coefficient - sp.Rational(5, 8)) / coefficient
    if not (sp.Float("0.22745") < reduction.evalf() < sp.Float("0.22746")):
        raise RuntimeError("verification check failed")

    difference = u * tau**2 / (2 * h) - (u * tau - u * h / 2)
    if not (sp.factor(difference) == u * (h - tau)**2 / (2 * h)):
        raise RuntimeError("verification check failed")
    difference = S + sp.Rational(5, 4) * (1 - S)**2 - sp.Rational(4, 5)
    if not (sp.factor(difference) == (5 * S - 3)**2 / 20):
        raise RuntimeError("verification check failed")

    data = witnesses["fixed_quadratic_objective_witness"]
    u = [Fraction(value) for value in data["u"]]
    h = [Fraction(value) for value in data["h"]]
    for ordering in (1, 2):
        floors = [Fraction(value)
                  for value in data[f"perm{ordering}_opt_tau"]]
        objective = sum(ui * ti**2 / hi
                        for ui, ti, hi in zip(u, floors, h)) / 2
        if not (objective == Fraction(data[f"perm{ordering}_cost_ratio"])):
            raise RuntimeError("verification check failed")
        if not (objective == Fraction(5, 8)):
            raise RuntimeError("verification check failed")
    if not (policy_cost_ratio(u, h) == Fraction(5, 8)):
        raise RuntimeError("verification check failed")


def policy_cost_ratio(u, h):
    """Evaluate the quadratic cost bound at the given peak data."""
    products = [ui * hi for ui, hi in zip(u, h)]
    largest = max(products)
    if largest >= Fraction(4, 5):
        return Fraction(1, 2) / largest

    S = Fraction(0)
    k = -1
    for i, product in enumerate(products):
        if S + product >= 1:
            k = i
            break
        S += product
    if not (k >= 1):
        raise RuntimeError("verification check failed")
    a = products[k]
    U = sum(u[:k])
    if not (U < 1):
        raise RuntimeError("verification check failed")
    if S + a <= Fraction(5, 4):
        return (S + a) / 2
    if S >= Fraction(4, 5):
        return Fraction(1, 2) / S
    r = min(a, (1 - U) * h[k])
    if not (r >= 1 - S):
        raise RuntimeError("verification check failed")
    D = S + r**2 / a
    if D <= 1:
        return Fraction(1, 2) / D
    return (S + a * ((1 - S) / r)**2) / 2


def check_fraction_grid():
    maximum = Fraction(0)
    count = 0
    U = Fraction(1, 200)
    for p in range(2, 100, 2):
        S = Fraction(p, 100)
        for q in range(2, 80, 2):
            a = Fraction(q, 100)
            if S + a < 1:
                continue
            for m in range(max(2, 100 - p), 120, 4):
                b = Fraction(m, 100)
                h3 = b / (1 - U)
                u3 = a / h3
                if u3 > 1 or S / U < h3:
                    continue
                heights = [S / U, S / U, h3]
                ratio = policy_cost_ratio([U / 2, U / 2, u3], heights)
                if not (ratio <= Fraction(5, 8)):
                    raise RuntimeError("verification check failed")
                maximum = max(maximum, ratio)
                count += 1
    if not (count > 1000 and Fraction(3, 5) < maximum <= Fraction(5, 8)):
        raise RuntimeError("verification check failed")


def check_fig6_witness(witnesses):
    data = witnesses["fig6_regularity_gap_witness"]
    eps = Fraction(data["eps"])
    opt = Fraction(data["opt"])
    delta = Fraction(data["delta"])
    eta = eps / 4
    plateau_cost = eta**2 / 2
    if not (plateau_cost == Fraction(data["gvz_cost"])):
        raise RuntimeError("verification check failed")
    if not (plateau_cost / (eps**2 * opt) == Fraction(1, 8)):
        raise RuntimeError("verification check failed")

    def g1(x):
        if x <= 1 - delta:
            return 1 - x
        return delta + (eta - delta) * (x - (1 - delta)) / delta

    if not (g1(1 - delta) == delta):
        raise RuntimeError("verification check failed")
    if not (g1(Fraction(1)) == eta):
        raise RuntimeError("verification check failed")
    samples = [Fraction(0), Fraction(1, 2), 1 - eta,
               1 - delta, 1 - delta / 2, Fraction(1)]
    for x in samples:
        if not (g1(x) > 0):
            raise RuntimeError("verification check failed")
    ramp_cost = delta * eta / 2
    if not (ramp_cost == Fraction(data["ramp_cost"]) == delta * eps / 8):
        raise RuntimeError("verification check failed")
    if not (ramp_cost < plateau_cost / 10000):
        raise RuntimeError("verification check failed")


if __name__ == "__main__":
    data_file = Path(__file__).with_name("quadratic_and_ramp_witnesses.json")
    witnesses = json.loads(data_file.read_text(encoding="utf-8"))
    check_identities_and_objectives(witnesses)
    check_fraction_grid()
    check_fig6_witness(witnesses)
    print("PASS")
