#!/usr/bin/env python3
"""Generate Figure 1 (fig1_complete_classification.pdf) for H90 using pathlib only."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def phi_R_gap(t, a=0.3, x=0.4):
    R = 2.0 * a * a / (x - a)
    r = R + 2.0 * x + 2.0 * a
    out = np.empty_like(t, dtype=float)
    pos = t >= 0
    tp = t[pos]
    un = -t[~pos]
    out[pos] = (tp - x) ** 2 * (R - tp)
    out[~pos] = (un - a) ** 2 * (un + r)
    return out


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_path = out_dir / "fig1_complete_classification.pdf"

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.titlesize": 9.1,
        "axes.labelsize": 8.4,
        "legend.fontsize": 6.8,
        "xtick.labelsize": 7.7,
        "ytick.labelsize": 7.7,
        "axes.linewidth": 0.7,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.85), constrained_layout=True)

    # Panel (a): dual gap phi_R(t) - t^3 at (M, a, x) = (1, 3/10, 2/5), R = 9/5 > 1
    t = np.linspace(-1.0, 1.0, 800)
    gap = phi_R_gap(t, a=0.3, x=0.4)
    ax1.plot(t, gap, color="#2e7d32", linewidth=1.6, label=r"$\phi_R(t)-t^3$ ($R=\frac{9}{5}$)")
    ax1.axhline(0.0, color="#666666", linewidth=0.6, linestyle="--")
    zeros = np.array([-0.3, 0.4])
    ax1.scatter(zeros, np.zeros_like(zeros), color="#b22222", s=26, zorder=5,
                label=r"Contacts $\{-a, x\}$")
    ax1.scatter([1.0], [phi_R_gap(np.array([1.0]), 0.3, 0.4)[0]], color="#1f4e79",
                s=22, zorder=5, label=r"Gap at $M=1$")
    ax1.annotate(r"$-a=-0.3$", (-0.3, 0.0), xytext=(-0.74, 0.42),
                 fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.annotate(r"$x=0.4$", (0.4, 0.0), xytext=(0.24, 0.42),
                 fontsize=7.0, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.set_title(r"(a) Region I dual gap at $(M,a,x)=(1,\frac{3}{10},\frac{2}{5})$")
    ax1.set_xlabel(r"$t$")
    ax1.set_ylabel(r"$\phi_R(t) - t^3$")
    ax1.set_xlim(-1.03, 1.05)
    ax1.set_ylim(-0.08, 2.35)
    ax1.legend(loc="upper left", frameon=False)
    ax1.grid(True, linestyle=":", linewidth=0.45, alpha=0.6)

    # Panel (b): Complete 3-region global phase diagram (M = 1)
    d = np.linspace(0.0, 1.0, 500)
    v_cs = d ** 2
    v_top = d
    v0 = d / (2.0 - d)

    # Parametric lower seam D = 0 on a in [0, 0.5]
    a_s = np.linspace(0.0, 0.5, 300)
    d_low = a_s * (1.0 + 2.0 * a_s) / (1.0 + a_s)
    v_low = a_s ** 2 * (1.0 + 2.0 * a_s)
    # Interpolate v_low on d <= 2/3
    v_low_grid = np.interp(d, d_low, v_low)
    v_I_top = np.where(d <= 2.0 / 3.0, v_low_grid, v0)

    ax2.fill_between(d, v_cs, v_I_top, color="#cfe8cf", alpha=0.92,
                     label=r"I: $\{-a,x\}$ ($D\geq 0$)")
    m2 = d <= 2.0 / 3.0
    ax2.fill_between(d[m2], v_low_grid[m2], v0[m2], color="#f8e3a3", alpha=0.92,
                     label=r"II: $\{-a,x,M\}$ ($D=0$)")
    ax2.fill_between(d, v0, v_top, color="#cfe0f2", alpha=0.92,
                     label=r"III: $\{-a,0,M\}$ ($v\geq v_0$)")

    ax2.plot(d, v_top, color="#333333", linewidth=1.0)
    ax2.plot(d, v_cs, color="#555555", linewidth=1.0, linestyle="--")
    ax2.plot(d, v0, color="#1f4e79", linewidth=1.35)
    ax2.plot(d_low, v_low, color="#2e7d32", linewidth=1.35)
    ax2.scatter([2.0 / 3.0], [0.5], color="#b22222", marker="*", s=70, zorder=7,
                label=r"Junction $(\frac{2}{3},\frac{1}{2})$")
    # Verified witnesses across all three regions
    ax2.scatter([12.0/35.0, 9.0/25.0, 24.0/35.0], [3.0/25.0, 27.0/200.0, 12.0/25.0],
                color="#2e7d32", s=16, zorder=6)
    ax2.scatter([21.0/50.0], [1149.0/5000.0], color="#b8860b", s=18, zorder=6)
    ax2.scatter([0.7], [0.55], color="#1f4e79", s=16, zorder=6)

    ax2.set_title(r"(b) Complete 3-region partition ($M=1$)")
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
