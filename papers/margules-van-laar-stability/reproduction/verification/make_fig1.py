#!/usr/bin/env python3
"""Generate Figure 1: Margules vs Van Laar stability, biazeotropy, and c-scaling."""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9,
        "axes.titlesize": 9.5,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 7.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.5), constrained_layout=True)

    # Panel (a): Margules vs Van Laar excess free energy and concavity (A12=1, A21=3)
    x = np.linspace(0.001, 0.999, 500)
    A12, A21 = 1.0, 3.0
    gE_M = x * (1 - x) * (A21 * x + A12 * (1 - x))
    gE_VL = (A12 * A21 * x * (1 - x)) / (A12 * x + A21 * (1 - x))

    ax = axes[0]
    ax.plot(x, gE_M, color="#1f4e79", lw=1.8, label=r"$g^E_M(x)$ (Margules)")
    ax.plot(x, gE_VL, color="#c55a11", lw=1.8, ls="--", label=r"$g^E_{VL}(x)$ (Van Laar)")
    ax.axvline(1.0 / 6.0, color="#666666", lw=0.9, ls=":")
    ax.scatter([1.0 / 6.0], [(1.0/6.0)*(5.0/6.0)*(3.0/6.0 + 5.0/6.0)], color="#1f4e79", s=24, zorder=5)
    ax.annotate(r"$x_{\mathrm{ext}}=\frac{1}{6}$", xy=(1.0 / 6.0, 0.185), xytext=(0.24, 0.12),
                arrowprops=dict(arrowstyle="->", color="#444444", lw=0.8), fontsize=8)
    ax.set_title(r"(a) $g^E(x)$ for $(A_{12},A_{21})=(1,3)$")
    ax.set_xlabel(r"Mole fraction $x_1$")
    ax.set_ylabel(r"Dimensionless $g^E / RT$")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 0.72)
    ax.legend(frameon=False, loc="upper left")

    # Panel (b): Biazeotropy condition dgE_M/dx + lambda = 0 at (1, 3, -9/8)
    ax = axes[1]
    dgE_M = (1 - 2 * x) * (A21 * x + A12 * (1 - x)) + x * (1 - x) * (A21 - A12)
    lam = -9.0 / 8.0
    ax.plot(x, dgE_M + lam, color="#1f4e79", lw=1.8, label=r"$(g^E_M)'(x) + \lambda$")
    ax.axhline(0.0, color="#222222", lw=0.8)
    ax.scatter([1.0 / 12.0, 0.25], [0.0, 0.0], color="#c00000", s=28, zorder=5,
               label=r"Roots $x_{\mathrm{az}-}=\frac{1}{12},\; x_{\mathrm{az}+}=\frac{1}{4}$")
    ax.axvline(1.0 / 6.0, color="#666666", lw=0.9, ls=":")
    ax.set_title(r"(b) Algebraic Biazeotropy ($\lambda = -9/8$)")
    ax.set_xlabel(r"Mole fraction $x_1$")
    ax.set_ylabel(r"$(g^E_M)'(x) + \lambda$")
    ax.set_xlim(0, 0.45)
    ax.set_ylim(-0.6, 0.25)
    ax.legend(frameon=False, loc="lower left")

    # Panel (c): Phase stability separation under c-scaling (c=1 vs c=6)
    ax = axes[2]
    x_stab = np.linspace(0.03, 0.65, 400)
    d2_c1 = 1.0 / (x_stab * (1 - x_stab)) + 2 * (A21 - 2 * A12) + 6 * (A12 - A21) * x_stab
    c6 = 6.0
    d2_c6 = 1.0 / (x_stab * (1 - x_stab)) + c6 * (2 * (A21 - 2 * A12) + 6 * (A12 - A21) * x_stab)
    ax.plot(x_stab, d2_c1, color="#2e75b6", lw=1.8, label=r"$c=1$: $(1,3,-9/8)$")
    ax.plot(x_stab, d2_c6, color="#c00000", lw=1.8, label=r"$c=6$: $(6,18,-27/4)$")
    ax.axhline(0.0, color="#222222", lw=0.8)
    ax.scatter([1.0 / 12.0, 0.25], [210.0 / 11.0, -2.0 / 3.0], color="#c00000", s=28, zorder=5)
    ax.annotate(r"$(1/4,\,-2/3) < 0$", xy=(0.25, -2.0 / 3.0), xytext=(0.30, -5.5),
                arrowprops=dict(arrowstyle="->", color="#c00000", lw=0.8), fontsize=8, color="#c00000")
    ax.set_title(r"(c) $\Delta g_{\mathrm{mix}}''(x)$ Under $c$-Scaling")
    ax.set_xlabel(r"Mole fraction $x_1$")
    ax.set_ylabel(r"$\Delta g_{\mathrm{mix}}''(x)$")
    ax.set_xlim(0.02, 0.65)
    ax.set_ylim(-8, 28)
    ax.legend(frameon=False, loc="upper right")

    out_path = "fig1_margules_van_laar_stability_and_biazeotropy.pdf"
    fig.savefig(out_path, bbox_inches="tight", dpi=300)
    print(f"SAVED {out_path}")


if __name__ == "__main__":
    main()
