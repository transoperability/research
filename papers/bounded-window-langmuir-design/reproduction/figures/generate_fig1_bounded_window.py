#!/usr/bin/env python3
"""Generate Figure 1: Bounded-window budget-inversion crossover and variance ratio."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.15), dpi=300)

    S = np.linspace(0.02, 0.95, 500)
    S_hom_crit = 2.0 - np.sqrt(2.0)  # ~0.5858
    S_shot_crit = 0.75

    # Center weight mu2*(S)
    mu2_hom = np.where(
        S <= S_hom_crit,
        (1.0 - S) / (2.0 - S),
        1.0 - np.sqrt(2.0) / 2.0,
    )
    mu2_shot = np.where(
        S <= S_shot_crit,
        np.sqrt(1.0 - S) / (1.0 + np.sqrt(1.0 - S)),
        1.0 / 3.0,
    )

    ax1.plot(S, mu2_hom, color="#1f4e78", lw=2.2, label=r"Homoscedastic $\mu_{2,\mathrm{hom}}^*(S)$")
    ax1.plot(S, mu2_shot, color="#c0392b", lw=2.2, ls="--", label=r"Binomial shot noise $\mu_{2,\mathrm{shot}}^*(S)$")
    ax1.axhline(1.0 / 3.0, color="#555555", lw=0.9, ls=":")
    ax1.axvline(0.5, color="#1f4e78", lw=0.9, ls="-.", alpha=0.65)
    ax1.axvline(S_hom_crit, color="#1f4e78", lw=0.9, ls=":", alpha=0.65)
    ax1.axvline(S_shot_crit, color="#c0392b", lw=0.9, ls=":", alpha=0.65)
    ax1.scatter([0.5, S_shot_crit], [1.0 / 3.0, 1.0 / 3.0], color=["#1f4e78", "#c0392b"], zorder=5, s=32)

    ax1.annotate(r"Inversion $S=1/2$", xy=(0.5, 1.0 / 3.0), xytext=(0.24, 0.27),
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#1f4e78"), fontsize=8.0, color="#1f4e78")
    ax1.annotate(r"Freeze $S=3/4$", xy=(0.75, 1.0 / 3.0), xytext=(0.72, 0.40),
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#c0392b"), fontsize=8.0, color="#c0392b")

    ax1.set_xlabel(r"Squared window half-width $S = \gamma^2$")
    ax1.set_ylabel(r"Center-node weight $\mu_2^*(S)$")
    ax1.set_title(r"(a) Center Weight: Budget Inversion vs. Uniform Freeze ($h=2$)")
    ax1.set_ylim(0.24, 0.52)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax1.grid(True, alpha=0.25)

    # Panel B: Ratio V_hom*(S) / V_shot*(S)
    S2 = np.linspace(0.01, 0.95, 500)
    V_hom = np.where(
        S2 <= S_hom_crit,
        256.0 * (2.0 - S2) ** 2 / (S2 ** 2 * (1.0 - S2) ** 2),
        4352.0 + 3072.0 * np.sqrt(2.0),
    )
    V_shot = np.where(
        S2 <= S_shot_crit,
        64.0 * (1.0 + np.sqrt(1.0 - S2)) ** 2 / (S2 ** 2 * (1.0 - S2)),
        1024.0,
    )
    ratio = V_hom / V_shot

    ax2.plot(S2, ratio, color="#2c3e50", lw=2.2, label=r"Optimal variance ratio $V_{\mathrm{hom}}^*(S) / V_{\mathrm{shot}}^*(S)$")
    ax2.axhline(4.0, color="#2e7d32", lw=1.2, ls="--", label=r"Narrow-window limit $\lim_{S\to 0^+} = 4$")
    r_wit = (104.0 / 105.0)
    S_wit = 1.0 - r_wit ** 2
    rat_wit = (256.0 * (2.0 - S_wit) ** 2 / (S_wit ** 2 * (1.0 - S_wit) ** 2)) / (
        64.0 * (1.0 + r_wit) ** 2 / (S_wit ** 2 * (1.0 - S_wit))
    )
    ax2.scatter([S_wit], [rat_wit], color="#c0392b", zorder=5, s=36,
                label=r"Witness $r=104/105$ ($S=209/11025$, ratio $\approx 4.039$)")
    ax2.axvline(S_hom_crit, color="#1f4e78", lw=0.9, ls=":", alpha=0.65)
    ax2.axvline(S_shot_crit, color="#c0392b", lw=0.9, ls=":", alpha=0.65)

    ax2.set_xlabel(r"Squared window half-width $S = \gamma^2$")
    ax2.set_ylabel(r"Variance ratio $V_{\mathrm{hom}}^*(S) / V_{\mathrm{shot}}^*(S)$")
    ax2.set_title(r"(b) Variance Ratio Across Clamping Regimes ($h=2$)")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(True, alpha=0.25)

    plt.tight_layout()
    plt.savefig("figures/fig1_bounded_window.pdf", bbox_inches="tight")
    plt.savefig("figures/fig1_bounded_window.png", dpi=300, bbox_inches="tight")
    print("Figure 1 generated successfully.")


if __name__ == "__main__":
    main()
