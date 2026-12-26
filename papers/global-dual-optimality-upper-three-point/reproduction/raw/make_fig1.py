#!/usr/bin/env python3
"""Generate Figure 1 (fig1_global_upper_ceiling.pdf) for H89 using pathlib only."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def psi_gap(t, M=1.0, a=4.0 / 7.0):
    out = np.empty_like(t, dtype=float)
    pos = t >= 0
    tp = t[pos]
    un = -t[~pos]
    out[pos] = tp * (M - tp) * (tp + M + 2.0 * a)
    out[~pos] = un * (un - a) ** 2
    return out


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_path = out_dir / "fig1_global_upper_ceiling.pdf"

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.titlesize": 9.1,
        "axes.labelsize": 8.4,
        "legend.fontsize": 7.0,
        "xtick.labelsize": 7.7,
        "ytick.labelsize": 7.7,
        "axes.linewidth": 0.7,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.82), constrained_layout=True)

    # Panel (a): dual gap psi_a(t) - t^3 at (M, d, v) = (1, 7/10, 11/20), a = 4/7
    t = np.linspace(-1.0, 1.0, 800)
    a0 = 4.0 / 7.0
    gap = psi_gap(t, M=1.0, a=a0)
    ax1.plot(t, gap, color="#1f4e79", linewidth=1.6, label=r"$\psi_a(t) - t^3$")
    ax1.axhline(0.0, color="#666666", linewidth=0.6, linestyle="--")
    zeros = np.array([-a0, 0.0, 1.0])
    ax1.scatter(zeros, np.zeros_like(zeros), color="#b22222", s=26, zorder=5,
                label=r"Contacts $\{-a, 0, M\}$")
    ax1.annotate(r"$-a=-\frac{4}{7}$", (-a0, 0.0), xytext=(-0.86, 0.28),
                 fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.annotate(r"$0$", (0.0, 0.0), xytext=(0.06, 0.26),
                 fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.annotate(r"$M=1$", (1.0, 0.0), xytext=(0.74, 0.28),
                 fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.set_title(r"(a) Exact dual gap at $(M,d,v)=(1,\frac{7}{10},\frac{11}{20})$")
    ax1.set_xlabel(r"$t$")
    ax1.set_ylabel(r"$\psi_a(t) - t^3$")
    ax1.set_xlim(-1.03, 1.05)
    ax1.set_ylim(-0.06, 1.15)
    ax1.legend(loc="upper left", frameon=False)
    ax1.grid(True, linestyle=":", linewidth=0.45, alpha=0.6)

    # Panel (b): Global phase diagram (d, v) for M = 1
    d = np.linspace(0.0, 1.0, 400)
    v_lo = d ** 2
    v_hi = d
    v0 = d / (2.0 - d)
    v_th = 2.25 * d - 1.0

    # Lower seam curve parameterized by a in [0, 0.5]
    a_s = np.linspace(0.0, 0.5, 200)
    d_low = a_s * (1.0 + 2.0 * a_s) / (1.0 + a_s)
    v_low = a_s ** 2 * (1.0 + 2.0 * a_s)

    ax2.fill_between(d, v0, v_hi, where=(v_hi >= v0), color="#d6e6f2", alpha=0.9,
                     label=r"Global $\{-a,0,M\}$ ($v\geq v_0$)")
    ax2.plot(d, v_hi, color="#333333", linewidth=1.0)
    ax2.plot(d, v_lo, color="#555555", linewidth=1.0, linestyle="--")
    ax2.plot(d, v0, color="#1f4e79", linewidth=1.45, label=r"$v_0 = \frac{M^2 d}{2M-d}$")
    ax2.plot(d_low, v_low, color="#2ca02c", linewidth=1.35, label=r"Lower seam $p_3=0$")
    mask_th = (d >= 0.48) & (d <= 0.85)
    ax2.plot(d[mask_th], v_th[mask_th], color="#b22222", linewidth=1.1, linestyle=":",
             label=r"$v=\frac{9}{4}Md-M^2$")

    # Triple intersection (2/3, 1/2)
    ax2.scatter([2.0/3.0], [0.5], color="#b22222", marker="*", s=65, zorder=7,
                label=r"Junction $(\frac{2}{3},\frac{1}{2})$")
    # Verified upper points
    ax2.scatter([0.7, 0.7, 0.7, 0.5, 0.4], [0.55, 0.56, 0.57, 0.4, 0.3],
                color="#1f4e79", s=16, zorder=6)

    ax2.set_title(r"(b) Exact global ceiling regions ($M=1$)")
    ax2.set_xlabel(r"$d = \mathbb{E}[|X|]$")
    ax2.set_ylabel(r"$v = \mathbb{E}[X^2]$")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 1.0)
    ax2.legend(loc="upper left", frameon=False, fontsize=6.4)
    ax2.grid(True, linestyle=":", linewidth=0.45, alpha=0.6)

    fig.savefig(out_path, format="pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
