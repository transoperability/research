#!/usr/bin/env python3
"""Generate Figure 1 for MOD523347633027360537213511521-OCTADECIC (3^56)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.7, 2.7), dpi=300)

    # Panel (a): Heptadecic-only ablation (39/120), symmetric (13, 13, 13)
    cats = [r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"]
    vals = np.array([13, 13, 13])
    x = np.arange(len(cats))
    ax1.bar(x, vals, width=0.50, color="#1f4e79", edgecolor="white", linewidth=0.5, label=r"$v_3 = 52$ (39 terms)")
    for i, v in enumerate(vals):
        ax1.text(x[i], v + 0.5, str(v), ha="center", va="bottom", fontsize=8.8, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats)
    ax1.set_ylabel("Mismatch count ($k < 120$)")
    ax1.set_ylim(0, 18.5)
    ax1.set_title("(a) Heptadecic-only ablation (39/120)")
    ax1.legend(loc="upper center", frameon=False, fontsize=7.6, bbox_to_anchor=(0.5, 0.99))
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)

    # Panel (b): Frobenius-sparse support of Q_3(sigma)^18 mod 3 (5 terms at multiples of 9)
    terms = [(36, 1), (45, 1), (54, 2), (63, 2), (72, 1)]
    ks = [k for k, _ in terms]
    vs = [v for _, v in terms]
    colors = ["#1f4e79" if v == 1 else "#c0392b" for v in vs]
    ax2.vlines(ks, 0, vs, color=colors, linewidth=1.6, alpha=0.75)
    ax2.scatter(ks, vs, s=48, color=colors, edgecolors="black", linewidths=0.45, zorder=3)
    for k, v in terms:
        ax2.text(k, v + 0.14, f"$k={k}$", ha="center", va="bottom", fontsize=7.3)
    ax2.set_xticks([36, 45, 54, 63, 72])
    ax2.set_yticks([1, 2])
    ax2.set_yticklabels(["1 (3 terms)", "2 (2 terms)"])
    ax2.set_xlabel(r"Degree $k$ in $Q_3(\sigma)^{18}$ mod 3 (all $9 \mid k$)")
    ax2.set_ylabel("Residue mod 3")
    ax2.set_xlim(30, 78)
    ax2.set_ylim(0, 2.7)
    ax2.set_title(r"(b) Frobenius support of $Q_3(\sigma)^{18}$ mod 3")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(True, linestyle=":", linewidth=0.5, alpha=0.55)

    plt.tight_layout(w_pad=2.0)
    fig.savefig("fig1_octadecic_3p56.pdf", format="pdf", bbox_inches="tight")


if __name__ == "__main__":
    main()
