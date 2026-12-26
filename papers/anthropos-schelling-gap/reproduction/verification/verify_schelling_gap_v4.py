"""Standalone exact symbolic and Fraction verification for SCHELLING_GAP.

Verifies:
1. Sharpened Theorem 1 constant 5/8 = 0.625 < (1+phi)/2 ≈ 0.809017 (all eps in (0, 1]),
   including the unconditional Lemma 1 extension for tau_i > h_i.
2. Tightness witness (n=2, u=(1/2, 1), h=(6/5, 4/5), N=1, opt=1) achieving exact QP min 5/8.
3. Exact Figure 6 admissibility gap witness g_1^(delta) on arXiv:2601.08642v1 Sec. 6.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys
import sympy as sp


def check_symbolic_proof(wit):
    S, tau, h, u = sp.symbols("S tau h u", positive=True)
    # Explicit GVZ golden-ratio conjugate phi = (sqrt(5) - 1)/2 ≈ 0.618034:
    phi = (sp.sqrt(5) - 1) / 2
    gvz_const = sp.simplify((1 + phi) / 2)
    if not (sp.simplify(gvz_const - (1 + sp.sqrt(5)) / 4) == 0):
        raise RuntimeError("verification check failed")
    if not (sp.Float("0.80901699") < gvz_const.evalf() < sp.Float("0.80901700")):
        raise RuntimeError("verification check failed")
    rel_impr = (gvz_const - sp.Rational(5, 8)) / gvz_const
    if not (sp.Float("0.22745") < rel_impr.evalf() < sp.Float("0.22746")):
        raise RuntimeError("verification check failed")

    # Lemma 1 extension for tau > h: integral of nonnegative concave f >= 1/2 u h
    ext_diff = sp.factor(u * tau**2 / (2 * h) - (u * tau - sp.Rational(1, 2) * u * h))
    if not (ext_diff == u * (h - tau) ** 2 / (2 * h)):
        raise RuntimeError("verification check failed")

    # Regime 2D Cauchy-Schwarz lower bound on S + (1-S)^2 / a_k when a_k < 4/5:
    cs_diff = sp.factor(S + sp.Rational(5, 4) * (1 - S) ** 2 - sp.Rational(4, 5))
    if not (cs_diff == (5 * S - 3) ** 2 / 20):
        raise RuntimeError("verification check failed")

    # Tightness witness exact KKT check in Fraction against witnesses JSON:
    tw = wit["tight_rudimentary_witness"]
    u_w = [Fraction(x) for x in tw["u"]]
    h_w = [Fraction(x) for x in tw["h"]]
    t_p1 = [Fraction(x) for x in tw["perm1_opt_tau"]]
    t_p2 = [Fraction(x) for x in tw["perm2_opt_tau"]]
    w1, w2 = u_w[0] / h_w[0], u_w[1] / h_w[1]
    c_p1 = Fraction(1, 2) * (w1 * t_p1[0] ** 2 + w2 * t_p1[1] ** 2)
    c_p2 = Fraction(1, 2) * (w1 * t_p2[0] ** 2 + w2 * t_p2[1] ** 2)
    if not (c_p1 == Fraction(tw["perm1_cost_ratio"]) == Fraction(5, 8)):
        raise RuntimeError("verification check failed")
    if not (c_p2 == Fraction(tw["perm2_cost_ratio"]) == Fraction(5, 8)):
        raise RuntimeError("verification check failed")
    if not (policy_cost_ratio_exact(u_w, h_w) == Fraction(5, 8)):
        raise RuntimeError("verification check failed")


def policy_cost_ratio_exact(u, h):
    """Exact constructive 3-regime policy bound (N=1, opt=1 normalized, h sorted desc)."""
    a = [ui * hi for ui, hi in zip(u, h)]
    a_max = max(a)
    if a_max >= Fraction(4, 5):
        return Fraction(1, 2) / a_max
    s_acc = Fraction(0)
    k_idx = -1
    for i, ai in enumerate(a):
        if s_acc + ai >= 1:
            k_idx = i
            break
        s_acc += ai
    if not (k_idx >= 1):
        raise RuntimeError("verification check failed")
    S, ak = s_acc, a[k_idx]
    U = sum(u[:k_idx])
    if not (U < 1):
        raise RuntimeError("verification check failed")
    if S + ak <= Fraction(5, 4):
        return (S + ak) / 2
    if S >= Fraction(4, 5):
        return Fraction(1, 2) / S
    b = (1 - U) * h[k_idx]
    r = min(ak, b)
    if not (r >= 1 - S):
        raise RuntimeError("verification check failed")
    denom = S + (r * r) / ak
    if denom <= 1:
        return Fraction(1, 2) / denom
    return (S + ak * ((1 - S) / r) ** 2) / 2


def check_fraction_grid():
    max_ratio = Fraction(0)
    count = 0
    for nS in range(2, 100, 2):
        S = Fraction(nS, 100)
        for nak in range(2, 80, 2):
            ak = Fraction(nak, 100)
            if S + ak < 1:
                continue
            for nb in range(max(2, 100 - nS), 120, 4):
                b = Fraction(nb, 100)
                U = Fraction(1, 200)
                h3 = b / (1 - U)
                u3 = ak / h3
                if u3 > 1:
                    continue
                h1 = h2 = S / U
                if h2 < h3:
                    continue
                val = policy_cost_ratio_exact([U / 2, U / 2, u3], [h1, h2, h3])
                if not (val <= Fraction(5, 8)):
                    raise RuntimeError("verification check failed")
                if val > max_ratio:
                    max_ratio = val
                count += 1
    if not (count > 1000 and Fraction(3, 5) < max_ratio <= Fraction(5, 8)):
        raise RuntimeError("verification check failed")


def check_fig6_witness(wit):
    fw = wit["fig6_regularity_gap_witness"]
    eps = Fraction(fw["eps"])
    opt = Fraction(fw["opt"])
    gvz_cost = Fraction(1, 2) * (eps / 4) ** 2
    if not (gvz_cost == Fraction(fw["gvz_cost"])):
        raise RuntimeError("verification check failed")
    if not (gvz_cost / (eps**2 * opt) == Fraction(1, 8)):
        raise RuntimeError("verification check failed")

    delta = Fraction(fw["delta"])
    def g1(x):
        if x <= 1 - delta:
            return 1 - x
        return delta + ((eps / 4) - delta) * (x - (1 - delta)) / delta

    if not (g1(1 - delta) == delta and g1(Fraction(1)) == eps / 4):
        raise RuntimeError("verification check failed")
    for x in [Fraction(0), Fraction(1, 2), 1 - eps / 4, 1 - delta, 1 - delta / 2, Fraction(1)]:
        if not (g1(x) > 0):
            raise RuntimeError("verification check failed")
    ramp_cost = Fraction(1, 2) * delta * (eps / 4)
    if not (ramp_cost == Fraction(fw["ramp_cost"]) == delta * eps / 8 < gvz_cost / 10000):
        raise RuntimeError("verification check failed")


if __name__ == "__main__":
    wit_path = Path(__file__).resolve().parents[1] / "witnesses/schelling_witnesses.json"
    wit = json.loads(wit_path.read_text())
    mode = sys.argv[1] if len(sys.argv) > 1 else "--all"
    check_symbolic_proof(wit)
    if mode in ("--all", "--theorem1"):
        check_fraction_grid()
    if mode in ("--all", "--fig6"):
        check_fig6_witness(wit)
    print("SCHELLING_GAP_PASS")
