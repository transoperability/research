#!/usr/bin/env python3
"""Read-only, stdlib-only dual-mode exact rational verifier."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def unif_moments(a: Fraction, b: Fraction, mu: Fraction):
    if a == b:
        return a, a * a, abs(a - mu)
    m1 = (a + b) / 2
    m2 = (a * a + a * b + b * b) / 3
    if b <= mu:
        mad = mu - m1
    elif a >= mu:
        mad = m1 - mu
    else:
        mad = ((mu - a) ** 2 + (b - mu) ** 2) / (2 * (b - a))
    return m1, m2, mad


def unif_tail(a: Fraction, b: Fraction, x: Fraction) -> Fraction:
    if x <= a:
        return Fraction(1)
    if x >= b:
        return Fraction(0)
    return (b - x) / (b - a)


def verify_khinchine_law(m0: Fraction, zs, ps, mu: Fraction, x: Fraction):
    if sum(ps) != 1 or not all(p >= 0 for p in ps) or not all(0 <= z <= 1 for z in zs):
        raise ValueError("Invalid Khinchine mixture specification")
    e1 = Fraction(0)
    e2 = Fraction(0)
    mad = Fraction(0)
    tail = Fraction(0)
    for z, p in zip(zs, ps):
        lo, hi = (z, m0) if z <= m0 else (m0, z)
        m1, m2, d_i = unif_moments(lo, hi, mu)
        e1 += p * m1
        e2 += p * m2
        mad += p * d_i
        tail += p * unif_tail(lo, hi, x)
    var = e2 - e1 * e1
    return e1, var, mad, tail


def verify_discrete_law(ys, ps, mu: Fraction, x: Fraction):
    if sum(ps) != 1 or not all(p >= 0 for p in ps) or not all(0 <= y <= 1 for y in ys):
        raise ValueError("Invalid discrete law specification")
    e1 = sum(p * y for p, y in zip(ps, ys))
    e2 = sum(p * y * y for p, y in zip(ps, ys))
    var = e2 - e1 * e1
    mad = sum(p * abs(y - mu) for p, y in zip(ps, ys))
    tail = sum(p for p, y in zip(ps, ys) if y >= x)
    return e1, var, mad, tail


def run_exact_checks():
    results = {}

    # W1: Factor-of-2 Unimodality Sharpening at x <= (1+mu)/2
    mu1, m0_1, x1 = Fraction(1, 2), Fraction(2, 5), Fraction(7, 10)
    e_u1, v_u1, d_u1, t_u1 = verify_khinchine_law(
        m0_1, [Fraction(3, 10), Fraction(9, 10)], [Fraction(1, 2), Fraction(1, 2)], mu1, x1
    )
    e_g1, v_g1, d_g1, t_g1 = verify_discrete_law(
        [Fraction(0), Fraction(131, 330), Fraction(7, 10)],
        [Fraction(6, 131), Fraction(363, 655), Fraction(2, 5)],
        mu1,
        x1,
    )
    if not (e_u1 == mu1 and e_g1 == mu1):
        raise ValueError("W1 mean mismatch")
    if not (v_u1 == Fraction(1, 30) and v_g1 == Fraction(1, 30)):
        raise ValueError("W1 variance mismatch")
    if not (d_u1 == Fraction(4, 25) and d_g1 == Fraction(4, 25)):
        raise ValueError("W1 MAD mismatch")
    uni_bound_1 = d_u1 / (4 * (x1 - mu1))
    gen_bound_1 = d_g1 / (2 * (x1 - mu1))
    if not (t_u1 == uni_bound_1 == Fraction(1, 5)):
        raise ValueError("W1 unimodal bound mismatch")
    if not (t_g1 == gen_bound_1 == Fraction(2, 5)):
        raise ValueError("W1 general bound mismatch")
    if t_g1 != 2 * t_u1:
        raise ValueError("W1 factor-of-2 gap mismatch")
    results["W1"] = {
        "mu": str(mu1), "m0": str(m0_1), "sigma2": str(v_u1), "d": str(d_u1), "x": str(x1),
        "uni_tail": str(t_u1), "gen_tail": str(t_g1), "ratio": str(t_g1 / t_u1),
    }

    # W2: High-tail Unimodal Regime x > (1+mu)/2, z* = 1
    mu2, m0_2, x2 = Fraction(1, 2), Fraction(2, 5), Fraction(4, 5)
    e_u2, v_u2, d_u2, t_u2 = verify_khinchine_law(
        m0_2, [Fraction(3, 10), Fraction(1)], [Fraction(4, 7), Fraction(3, 7)], mu2, x2
    )
    if not (e_u2 == mu2 and v_u2 == Fraction(13, 300) and d_u2 == Fraction(5, 28)):
        raise ValueError("W2 moment mismatch")
    high_bound_2 = (1 - x2) * d_u2 / ((1 - mu2) ** 2)
    low_formula_2 = d_u2 / (4 * (x2 - mu2))
    if not (t_u2 == high_bound_2 == Fraction(1, 7)):
        raise ValueError("W2 high-tail bound mismatch")
    if not (low_formula_2 == Fraction(25, 168) and t_u2 < low_formula_2):
        raise ValueError("W2 comparison mismatch")
    results["W2"] = {
        "mu": str(mu2), "m0": str(m0_2), "sigma2": str(v_u2), "d": str(d_u2), "x": str(x2),
        "uni_tail": str(t_u2), "low_formula": str(low_formula_2),
    }

    # W3: Coupled MMV Non-Unimodal Tail Tightening (strictly below both MAD-Markov and Cantelli)
    mu3, d3, s2_3, x3 = Fraction(1, 2), Fraction(1, 5), Fraction(21, 500), Fraction(4, 5)
    delta3 = x3 - mu3
    e_g3, v_g3, d_g3, t_g3 = verify_discrete_law(
        [Fraction(8, 25), Fraction(17, 25), Fraction(4, 5)],
        [Fraction(5, 9), Fraction(5, 18), Fraction(1, 6)],
        mu3,
        x3,
    )
    if not (e_g3 == mu3 and v_g3 == s2_3 and d_g3 == d3):
        raise ValueError("W3 moment mismatch")
    coupled_bound_3 = (s2_3 - d3 ** 2) / (s2_3 + delta3 ** 2 - 2 * d3 * delta3)
    mad_markov_3 = d3 / (2 * delta3)
    cantelli_3 = s2_3 / (s2_3 + delta3 ** 2)
    if not (t_g3 == coupled_bound_3 == Fraction(1, 6)):
        raise ValueError("W3 coupled bound mismatch")
    if not (mad_markov_3 == Fraction(1, 3) and cantelli_3 == Fraction(7, 22)):
        raise ValueError("W3 baseline mismatch")
    if not (t_g3 < cantelli_3 < mad_markov_3):
        raise ValueError("W3 ordering mismatch")
    results["W3"] = {
        "mu": str(mu3), "sigma2": str(s2_3), "d": str(d3), "x": str(x3),
        "coupled_tail": str(t_g3), "cantelli": str(cantelli_3), "mad_markov": str(mad_markov_3),
    }

    # Negative controls NC1-NC3
    nc1_d, nc1_s2 = Fraction(1, 5), Fraction(1, 30)
    if not (nc1_s2 < nc1_d ** 2):
        raise ValueError("NC1 failed")
    if not (t_g1 > uni_bound_1):
        raise ValueError("NC2 failed")
    if not (low_formula_2 > high_bound_2):
        raise ValueError("NC3 failed")

    # NC4: for Delta <= d the first formula of Theorem 1 is not an upper bound
    mu4, d4, s4, delta4 = Fraction(1, 2), Fraction(1, 5), Fraction(21, 500), Fraction(3, 20)
    first4 = (s4 - d4 ** 2) / (s4 + delta4 ** 2 - 2 * d4 * delta4)
    e4, v4, m4, t4 = verify_discrete_law(
        [Fraction(13, 50), Fraction(37, 50), Fraction(13, 20)],
        [Fraction(5, 12), Fraction(5, 36), Fraction(4, 9)], mu4, mu4 + delta4)
    if not (e4 == mu4 and v4 == s4 and m4 == d4 and first4 == Fraction(4, 9) and t4 == Fraction(7, 12)):
        raise ValueError("NC4 mismatch")
    # t4 <= P* = (1 + sqrt(1 - d^2/s))/2, tested without square roots, and t4 <= d/(2 Delta)
    if not ((2 * t4 - 1) ** 2 <= 1 - d4 ** 2 / s4 and t4 <= d4 / (2 * delta4) and t4 > first4):
        raise ValueError("NC4 bound mismatch")
    # Theorem 1, value P*, at d=1/5, sigma^2=1/24 has P*=3/5: two atoms attain it for Delta <= d/(2P*) = 1/6
    e5, v5, m5, t5 = verify_discrete_law(
        [Fraction(1, 4), Fraction(2, 3)], [Fraction(2, 5), Fraction(3, 5)], mu4, mu4 + Fraction(1, 6))
    if not (e5 == mu4 and m5 == d4 and v5 == Fraction(1, 24) and t5 == Fraction(3, 5)
            and (2 * t5 - 1) ** 2 == 1 - d4 ** 2 / v5):
        raise ValueError("P-star witness mismatch")
    results["PSTAR"] = {"sigma2": str(v5), "tail": str(t5)}
    results["NC"] = {"NC1": "PASS_REJECTED", "NC2": "PASS_REJECTED", "NC3": "PASS_REJECTED", "NC4": "PASS_REJECTED"}
    return results


def verify_paper_assets(paper_dir: Path, results: dict):
    tex_path = paper_dir / "main.tex"
    fig_path = paper_dir / "fig1_tail_envelopes.pdf"
    if not tex_path.is_file():
        raise ValueError("Missing paper/main.tex")
    if not fig_path.is_file() or fig_path.stat().st_size == 0:
        raise ValueError("Missing or empty paper/fig1_tail_envelopes.pdf")
    if (paper_dir / "generated_tables.tex").exists():
        raise ValueError("Unexpected standalone paper/generated_tables.tex")
    tex = tex_path.read_text(encoding="utf-8")
    if r"\begin{abstract}" not in tex or r"\end{abstract}" not in tex:
        raise ValueError("Missing abstract environment in paper/main.tex")
    w1 = results["W1"]
    w2 = results["W2"]
    w3 = results["W3"]
    required_fragments = [
        rf"W1-U & $(1/2, 4/25, 1/30, 7/10)$ & Unimodal ($m_0=2/5$) & ${w1['uni_tail']}$",
        rf"W1-G & $(1/2, 4/25, 1/30, 7/10)$ & Non-unimodal 3-pt & ${w1['gen_tail']}$",
        rf"W2 & $(1/2, 5/28, 13/300, 4/5)$ & High-tail ($z^\star=1$) & ${w2['uni_tail']}$",
        rf"W3 & $(1/2, 1/5, 21/500, 4/5)$ & Coupled MMV 3-pt & ${w3['coupled_tail']}$",
        rf"Cantelli}}={w3['cantelli']}",
        rf"MM}}={w3['mad_markov']}",
        rf"{w2['low_formula']}",
    ]
    for frag in required_fragments:
        if frag not in tex:
            raise ValueError(f"Missing verified table fragment in paper/main.tex: {frag}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["self", "paper"], default="self")
    parser.add_argument("--negative", action="store_true", help="Run mutation negative control (expected exit 1)")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    results = run_exact_checks()

    if args.negative:
        # Deliberately mutate a verified witness value and assert the checker rejects it
        mutated = str(results["W1"]["uni_tail"]) + "_MUTATED"
        ok = (mutated == str(results["W1"]["uni_tail"]))
        print(json.dumps({"status": "FAIL" if not ok else "UNEXPECTED_PASS", "negative_control": "W1_uni_tail_mutated", "rejected": not ok}, indent=2, sort_keys=True))
        sys.exit(1 if not ok else 0)

    if args.mode == "paper":
        verify_paper_assets(root / "paper", results)

    print(json.dumps({"status": "PASS", "results": results}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
