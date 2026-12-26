#!/usr/bin/env python3
"""Generate publication figure fig_evenzero.pdf for evenzero 1.0.0."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def T_star(d):
    if d == 0:
        return -1
    if 1 <= d <= 4:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=220)
    fig.subplots_adjust(wspace=0.28, bottom=0.15, top=0.86, left=0.07, right=0.98)

    # Panel (a): Exact zero-gap realization across d = 0..12 at mu/m < 1/3
    ds = np.arange(0, 13)
    ts = np.array([T_star(int(d)) for d in ds])

    # Universal ceiling curve
    ax1.plot(ds, ts, "-", color="#2c3e50", lw=1.6, alpha=0.75, label=r"Universal ceiling $T^*(d)$")

    # Previous even-drop gap-1 curve (d = 6, 8, 10, 12)
    d_even_prev = np.array([6, 8, 10, 12])
    t_even_prev = np.array([T_star(int(d)) - 1 for d in d_even_prev])
    ax1.scatter(
        d_even_prev, t_even_prev, marker="x", s=52, color="#7f8c8d", linewidths=1.6,
        zorder=4, label=r"Prior $m=k\mu+2$ even ($T^*(d)-1$)"
    )

    # New zero-gap even drops Z_5^even (d = 6, 8, 10, 12)
    t_even_new = np.array([T_star(int(d)) for d in d_even_prev])
    ax1.scatter(
        d_even_prev, t_even_new, marker="o", s=58, color="#c0392b", edgecolor="white",
        linewidth=0.8, zorder=6, label=r"New $\mathcal{Z}_5^{\mathrm{even}}$ ($d \geq 6$ even, gap $0$)"
    )

    # New d = 3 height-2 family S_3(k)
    ax1.scatter(
        [3], [T_star(3)], marker="D", s=56, color="#16a085", edgecolor="white",
        linewidth=0.8, zorder=6, label=r"New $S_3(k)$ ($d=3$, $h=2$, gap $0$)"
    )

    # Earlier odd drops & d in {0,1}
    d_prior_zero = np.array([0, 1, 5, 7, 9, 11])
    t_prior_zero = np.array([T_star(int(d)) for d in d_prior_zero])
    ax1.scatter(
        d_prior_zero, t_prior_zero, marker="s", s=38, color="#2980b9", edgecolor="white",
        linewidth=0.7, zorder=5, label=r"Prior $d \in \{0,1\}$ & odd $d \geq 5$"
    )

    # Open low drops d in {2, 4}
    ax1.scatter(
        [2, 4], [T_star(2), T_star(4)], marker="o", s=50, facecolors="none",
        edgecolors="#e67e22", linewidths=1.5, zorder=5, label=r"Open low drops $d \in \{2, 4\}$"
    )

    ax1.set_title(r"(a) Exact Zero-Gap Closure at $\mu(S)/m < 1/3$")
    ax1.set_xlabel(r"Symmetry drop $d$")
    ax1.set_ylabel(r"Type--dimension excess $t(S) - e(S)$")
    ax1.set_xticks(ds)
    ax1.set_ylim(-4, 54)
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.94, edgecolor="#cccccc")

    # Panel (b): Multiplicity ratio collapse mu(S)/m < 1/k with invariant zero-gap excess
    ks_even = np.array([1, 3, 5, 7])
    mu_q2 = 641
    ratios_even = np.array([mu_q2 / (k * mu_q2 + 3) for k in ks_even])

    ks_s3 = np.array([2, 3, 4, 5, 6, 8, 10])
    ratios_s3 = np.array([9 / (9 * k + 1) for k in ks_s3])

    k_curve = np.linspace(1.0, 10.2, 200)
    ax2.plot(k_curve, 1.0 / k_curve, "--", color="#95a5a6", lw=1.2, label=r"Strict upper bound $1/k$")
    ax2.scatter(
        ks_even, ratios_even, color="#c0392b", s=46, zorder=6,
        edgecolor="white", linewidth=0.8,
        label=r"$\mathcal{Z}_5^{\mathrm{even}}(k, B_2, 0)$ ($d=6$, $t-e=7$, $e=550$ for $k \geq 3$)"
    )
    ax2.scatter(
        ks_s3, ratios_s3, marker="D", color="#16a085", s=34, zorder=5,
        edgecolor="white", linewidth=0.7,
        label=r"$S_3(k)$ ($d=3$, $t-e=1$, $e=4$, $t=5$, $h=2$)"
    )

    ax2.set_title(r"(b) Ratio Collapse $\mu(S)/m < 1/k$ at Fixed Zero Gap")
    ax2.set_xlabel(r"Block-lift parameter $k$")
    ax2.set_ylabel(r"Multiplicity ratio $\mu(S)/m$")
    ax2.set_xlim(0.6, 10.5)
    ax2.set_ylim(0.0, 1.08)
    ax2.set_xticks([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ax2.grid(True, linestyle=":", alpha=0.45)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, edgecolor="#cccccc")

    plt.savefig("fig_evenzero.pdf")
    plt.close(fig)
    print("Saved fig_evenzero.pdf")


if __name__ == "__main__":
    main()
