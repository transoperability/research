#!/usr/bin/env python3
"""Archived figure/table asset generator (provenance only; not a verifier)."""

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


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
    assert sum(ps) == 1
    assert all(p >= 0 for p in ps)
    assert all(0 <= z <= 1 for z in zs)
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
    assert sum(ps) == 1
    assert all(p >= 0 for p in ps)
    assert all(0 <= y <= 1 for y in ys)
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
    assert e_u1 == mu1 and e_g1 == mu1
    assert v_u1 == Fraction(1, 30) and v_g1 == Fraction(1, 30)
    assert d_u1 == Fraction(4, 25) and d_g1 == Fraction(4, 25)
    uni_bound_1 = d_u1 / (4 * (x1 - mu1))
    gen_bound_1 = d_g1 / (2 * (x1 - mu1))
    assert t_u1 == uni_bound_1 == Fraction(1, 5)
    assert t_g1 == gen_bound_1 == Fraction(2, 5)
    assert t_g1 == 2 * t_u1
    results["W1"] = {
        "mu": str(mu1), "m0": str(m0_1), "sigma2": str(v_u1), "d": str(d_u1), "x": str(x1),
        "uni_tail": str(t_u1), "gen_tail": str(t_g1), "ratio": str(t_g1 / t_u1),
    }

    # W2: High-tail Unimodal Regime x > (1+mu)/2, z* = 1
    mu2, m0_2, x2 = Fraction(1, 2), Fraction(2, 5), Fraction(4, 5)
    e_u2, v_u2, d_u2, t_u2 = verify_khinchine_law(
        m0_2, [Fraction(3, 10), Fraction(1)], [Fraction(4, 7), Fraction(3, 7)], mu2, x2
    )
    assert e_u2 == mu2 and v_u2 == Fraction(13, 300) and d_u2 == Fraction(5, 28)
    high_bound_2 = (1 - x2) * d_u2 / ((1 - mu2) ** 2)
    low_formula_2 = d_u2 / (4 * (x2 - mu2))
    assert t_u2 == high_bound_2 == Fraction(1, 7)
    assert low_formula_2 == Fraction(25, 168)
    assert t_u2 < low_formula_2
    results["W2"] = {
        "mu": str(mu2), "m0": str(m0_2), "sigma2": str(v_u2), "d": str(d_u2), "x": str(x2),
        "uni_tail": str(t_u2), "low_formula": str(low_formula_2),
    }

    # W3: Coupled MMV Non-Unimodal Tail Tightening (strictly below both MAD-Markov and Cantelli)
    mu3, d3, s2_3, x3 = Fraction(1, 2), Fraction(1, 5), Fraction(21, 500), Fraction(4, 5)
    Delta3 = x3 - mu3
    e_g3, v_g3, d_g3, t_g3 = verify_discrete_law(
        [Fraction(8, 25), Fraction(17, 25), Fraction(4, 5)],
        [Fraction(5, 9), Fraction(5, 18), Fraction(1, 6)],
        mu3,
        x3,
    )
    assert e_g3 == mu3 and v_g3 == s2_3 and d_g3 == d3
    coupled_bound_3 = (s2_3 - d3 ** 2) / (s2_3 + Delta3 ** 2 - 2 * d3 * Delta3)
    mad_markov_3 = d3 / (2 * Delta3)
    cantelli_3 = s2_3 / (s2_3 + Delta3 ** 2)
    assert t_g3 == coupled_bound_3 == Fraction(1, 6)
    assert mad_markov_3 == Fraction(1, 3)
    assert cantelli_3 == Fraction(7, 22)
    assert t_g3 < cantelli_3 < mad_markov_3
    results["W3"] = {
        "mu": str(mu3), "sigma2": str(s2_3), "d": str(d3), "x": str(x3),
        "coupled_tail": str(t_g3), "cantelli": str(cantelli_3), "mad_markov": str(mad_markov_3),
    }

    # NC1: Jensen violation (sigma2 < d^2)
    nc1_d, nc1_s2 = Fraction(1, 5), Fraction(1, 30)
    assert nc1_s2 < nc1_d ** 2

    # NC2: Non-unimodal witness W1 violates unimodal bound 1/5
    assert t_g1 > uni_bound_1

    # NC3: Low-tail unimodal formula is non-sharp for x > (1+mu)/2
    assert low_formula_2 > high_bound_2

    results["NC"] = {"NC1": "PASS_REJECTED", "NC2": "PASS_REJECTED", "NC3": "PASS_REJECTED"}
    return results


def write_generated_tables(out_path: Path, results: dict):
    w1 = results["W1"]
    w2 = results["W2"]
    w3 = results["W3"]
    tex = "\n".join([
        "% Auto-generated by verification/verify_release.py (do not edit manually)",
        r"\begin{table}[t]",
        r"\centering",
        r"\caption{Exact rational witnesses for the factor-of-two unimodality sharpening, high-tail boundary saturation, and coupled MMV tail tightening.}",
        r"\label{tab:witnesses}",
        r"\small",
        r"\setlength{\tabcolsep}{4.5pt}",
        r"\begin{tabular}{@{}llllll@{}}",
        r"\toprule",
        r"Case & $(\mu, d, \sigma^2, x)$ & Law / Regime & $P(Y \geq x)$ & Baseline(s) & Margin \\",
        r"\midrule",
        rf"W1-U & $(1/2, 4/25, 1/30, 7/10)$ & Unimodal ($m_0=2/5$) & ${w1['uni_tail']}$ & $\Pi_{{\max}}^{{\mathrm{{gen}}}} = {w1['gen_tail']}$ & $2\times$ \\",
        rf"W1-G & $(1/2, 4/25, 1/30, 7/10)$ & Non-unimodal 3-pt & ${w1['gen_tail']}$ & $\Pi_{{\max}}^{{\mathrm{{uni}}}} = {w1['uni_tail']}$ & $2\times$ \\",
        rf"W2 & $(1/2, 5/28, 13/300, 4/5)$ & High-tail ($z^\star=1$) & ${w2['uni_tail']}$ & $\frac{{d}}{{4(x-\mu)}} = {w2['low_formula']}$ & $-1/168$ \\",
        rf"W3 & $(1/2, 1/5, 21/500, 4/5)$ & Coupled MMV 3-pt & ${w3['coupled_tail']}$ & $\mathrm{{Cantelli}}={w3['cantelli']},\ \mathrm{{MM}}={w3['mad_markov']}$ & $-5/33,\ -1/6$ \\",
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
        "",
    ])
    print(tex, encoding="utf-8")


def write_figure(out_path: Path):
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
    })
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), dpi=300)

    # Panel A: Tail bounds vs threshold x at mu=0.5, d=0.16
    mu, d = 0.5, 0.16
    xs = np.linspace(0.58, 0.98, 200)
    mad_markov = np.minimum(1.0, d / (2.0 * (xs - mu)))
    uni_mad = np.where(
        xs <= (1.0 + mu) / 2.0,
        d / (4.0 * (xs - mu)),
        (1.0 - xs) * d / ((1.0 - mu) ** 2),
    )
    ax1.plot(xs, mad_markov, lw=1.8, color="#1f4e79", label=r"Non-unimodal $\frac{d}{2(x-\mu)}$")
    ax1.plot(xs, uni_mad, lw=1.8, color="#c0392b", label=r"Unimodal $\Pi_{\max}^{\mathrm{uni,MAD}}(x)$")
    ax1.axvline(0.75, ls="--", lw=1.0, color="#555555", label=r"Split $x=(1+\mu)/2$")
    ax1.scatter([0.70, 0.70], [0.40, 0.20], color=["#1f4e79", "#c0392b"], zorder=5, s=28)
    ax1.annotate("W1: 2/5 vs 1/5", xy=(0.70, 0.40), xytext=(0.74, 0.48),
                 arrowprops=dict(arrowstyle="->", lw=0.7, color="#333333"), fontsize=7.5)
    ax1.set_title(r"(a) Unimodality sharpening ($d=4/25$)", fontsize=9)
    ax1.set_xlabel(r"Threshold $x$")
    ax1.set_ylabel(r"Upper bound on $P(Y \geq x)$")
    ax1.set_ylim(0, 1.05)
    ax1.grid(alpha=0.25, lw=0.5)
    ax1.legend(frameon=True, loc="upper right")

    # Panel B: Coupled MMV regime vs sigma^2 at mu=0.5, d=0.2, x=0.8
    mu_b, d_b, x_b = 0.5, 0.2, 0.8
    Delta_b = x_b - mu_b
    s2_crit = (d_b * Delta_b ** 2) / (2.0 * Delta_b - d_b)  # 0.045
    s2s = np.linspace(d_b ** 2, 0.060, 200)
    coupled = np.where(
        s2s <= s2_crit,
        (s2s - d_b ** 2) / (s2s + Delta_b ** 2 - 2.0 * d_b * Delta_b),
        d_b / (2.0 * Delta_b),
    )
    cantelli = s2s / (s2s + Delta_b ** 2)
    mm_line = np.full_like(s2s, d_b / (2.0 * Delta_b))
    ax2.plot(s2s, coupled, lw=1.8, color="#1b7837", label=r"Exact coupled MMV $\Pi_{\max}^{\mathrm{gen}}$")
    ax2.plot(s2s, cantelli, lw=1.3, ls="--", color="#762a83", label=r"Cantelli $\frac{\sigma^2}{\sigma^2+\Delta^2}$")
    ax2.plot(s2s, mm_line, lw=1.2, ls=":", color="#1f4e79", label=r"MAD-Markov $\frac{d}{2\Delta}$")
    ax2.scatter([0.042], [1.0 / 6.0], color="#1b7837", zorder=5, s=30)
    ax2.annotate("W3 (1/6)", xy=(0.042, 1.0 / 6.0), xytext=(0.0405, 0.25),
                 arrowprops=dict(arrowstyle="->", lw=0.7, color="#333333"), fontsize=7.5)
    ax2.set_title(r"(b) Coupled MMV tightening ($d=1/5$)", fontsize=9)
    ax2.set_xlabel(r"Variance $\sigma^2$")
    ax2.set_ylabel(r"Upper bound on $P(Y \geq x)$")
    ax2.set_ylim(0, 0.45)
    ax2.grid(alpha=0.25, lw=0.5)
    ax2.legend(frameon=True, loc="lower right")

    fig.tight_layout(w_pad=2.0)
    fig.savefig(out_path, format="pdf", bbox_inches="tight")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["self", "paper"], default="self")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    results = run_exact_checks()

    if args.mode == "paper":
        paper_dir = root / "paper"
        write_generated_tables(paper_dir / "generated_tables.tex", results)
        write_figure(paper_dir / "fig1_tail_envelopes.pdf")
        print(json.dumps({"mode": "paper", "status": "PASS", "results": results}, indent=2))
    else:
        print(json.dumps({"mode": "self", "status": "PASS", "results": results}, indent=2))


if __name__ == "__main__":
    main()
