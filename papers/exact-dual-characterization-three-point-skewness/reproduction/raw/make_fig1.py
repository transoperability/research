#!/usr/bin/env python3
"""Generate Figure 1 (fig1_skew_ceiling.pdf) using pathlib only."""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def dual_gap(t, M=1.0, a=0.3):
    x = a + 2.0 * a * a / M
    r = M + 2.0 * x + 2.0 * a
    out = np.empty_like(t, dtype=float)
    pos = t >= 0
    tp = t[pos]
    un = -t[~pos]
    out[pos] = (tp - x) ** 2 * (M - tp)
    out[~pos] = (un - a) ** 2 * (un + r)
    return out


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_path = out_dir / "fig1_skew_ceiling.pdf"

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.titlesize": 9.2,
        "axes.labelsize": 8.5,
        "legend.fontsize": 7.4,
        "xtick.labelsize": 7.8,
        "ytick.labelsize": 7.8,
        "axes.linewidth": 0.7,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.85), constrained_layout=True)

    # Panel (a): dual gap phi(t) - t^3 at (M, a, x) = (1, 3/10, 12/25)
    t = np.linspace(-1.0, 1.0, 800)
    gap = dual_gap(t, M=1.0, a=0.3)
    ax1.plot(t, gap, color="#1f4e79", linewidth=1.6, label=r"$\phi(t) - t^3$ ($D=0$)")
    ax1.axhline(0.0, color="#666666", linewidth=0.6, linestyle="--")
    zeros = np.array([-0.3, 0.48, 1.0])
    ax1.scatter(zeros, np.zeros_like(zeros), color="#b22222", s=26, zorder=5,
                label=r"Contacts $\{-a, x, M\}$")
    ax1.annotate(r"$-a=-0.3$", (-0.3, 0.0), xytext=(-0.62, 0.34),
                 fontsize=7.2, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.annotate(r"$x=0.48$", (0.48, 0.0), xytext=(0.24, 0.34),
                 fontsize=7.2, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.annotate(r"$M=1$", (1.0, 0.0), xytext=(0.76, 0.25),
                 fontsize=7.2, arrowprops=dict(arrowstyle="->", lw=0.6, color="#555555"))
    ax1.set_title(r"(a) Exact dual gap at $(M,a,x)=(1, \frac{3}{10}, \frac{12}{25})$")
    ax1.set_xlabel(r"$t$")
    ax1.set_ylabel(r"$\phi(t) - t^3$")
    ax1.set_xlim(-1.03, 1.05)
    ax1.set_ylim(-0.08, 1.82)
    ax1.legend(loc="upper right", frameon=False)
    ax1.grid(True, linestyle=":", linewidth=0.45, alpha=0.6)

    # Panel (b): Feasible (d, v) domain and threshold v = (9/4)d - 1 for M = 1
    d = np.linspace(0.0, 1.0, 400)
    v_lo = d ** 2
    v_hi = d
    v_th = 2.25 * d - 1.0
    d_crit = (9.0 - np.sqrt(17.0)) / 8.0

    ax2.fill_between(d, np.maximum(v_lo, v_th), v_hi, where=(v_hi >= np.maximum(v_lo, v_th)),
                     color="#d6e6f2", alpha=0.85, label=r"$a_* < M/2$")
    mask_low = (d >= d_crit) & (v_th >= v_lo)
    ax2.fill_between(d[mask_low], v_lo[mask_low], v_th[mask_low],
                     color="#f6d6c9", alpha=0.85, label=r"$v \leq \frac{9}{4}Md - M^2$")
    ax2.plot(d, v_hi, color="#333333", linewidth=1.1, label=r"$v = Md$")
    ax2.plot(d, v_lo, color="#555555", linewidth=1.1, linestyle="--", label=r"$v = d^2$")
    ax2.plot(d[d >= 4.0/9.0], v_th[d >= 4.0/9.0], color="#b22222", linewidth=1.35,
             label=r"$v = \frac{9}{4}Md - M^2$")

    # Verified witnesses
    ax2.scatter([0.42, 0.39, 0.28, 8.0/15.0], [0.2298, 0.1791, 0.1232, 122.0/375.0],
                color="#1f4e79", s=20, zorder=5, label=r"Verified $D=0$ pts")
    ax2.scatter([0.414], [0.21863], color="#2ca02c", marker="^", s=34, zorder=6,
                label=r"$D<0$ witness")
    ax2.scatter([0.7, 0.7], [0.55, 0.60], color="#d95f02", marker="s", s=22, zorder=6,
                label=r"Split at $d=0.7$")
    ax2.scatter([0.5], [0.45], color="#7b3294", marker="x", s=28, linewidths=1.2, zorder=6,
                label=r"Outside $p_1$ window")

    ax2.set_title(r"(b) Feasible $(d, v)$ regions for $M=1$")
    ax2.set_xlabel(r"$d = \mathbb{E}[|X|]$")
    ax2.set_ylabel(r"$v = \mathbb{E}[X^2]$")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, 1.0)
    ax2.legend(loc="upper left", frameon=False, ncol=1, fontsize=6.3)
    ax2.grid(True, linestyle=":", linewidth=0.45, alpha=0.6)

    fig.savefig(out_path, format="pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
