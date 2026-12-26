#!/usr/bin/env python3
"""Generate publication-grade 2-panel vector figure fig_smallratio.pdf."""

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
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "mathtext.fontset": "stix",
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.8,
        "ytick.labelsize": 8.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.1))
    fig.subplots_adjust(wspace=0.30, left=0.07, right=0.97, top=0.88, bottom=0.15)

    # Panel (a): t(S) - e(S) vs d for small multiplicity ratio mu/m < 1/k
    ds = np.arange(0, 15)
    tstar = np.array([T_star(int(d)) for d in ds])

    odd_ds = np.array([1, 5, 7, 9, 11, 13])
    odd_vals = np.array([T_star(int(d)) for d in odd_ds])

    even_ds = np.array([6, 8, 10, 12, 14])
    even_vals = np.array([T_star(int(d)) - 1 for d in even_ds])

    # Prior non-minimal k=2 doubled bound T*(d/2) for even d >= 10
    nm_ds = np.array([2, 4, 6, 8, 10, 12, 14])
    nm_vals = np.array([-1, 1, 1, 2, 3, 7, 11])

    ax1.plot(ds, tstar, "-", color="#1f4e79", lw=2.0, label=r"Universal ceiling $T^*(d) \sim d^2/2$")
    ax1.plot(odd_ds, odd_vals, "o", color="#c0392b", ms=6.0, zorder=5,
             label=r"$\mathcal{R}_5^{\mathrm{odd}}$ ($h=5$, $\mu/m < 1/k$, gap $= 0$)")
    ax1.plot(even_ds, even_vals, "s", color="#d97706", ms=5.5, zorder=5,
             label=r"$\mathcal{R}_5^{\mathrm{even}}$ ($h=5$, $\mu/m < 1/k$, gap $= 1$)")
    ax1.plot([0], [-1], "D", color="#2e7d32", ms=5.5, zorder=5,
             label=r"$\langle 3, 3k+1 \rangle$ ($d=0$, $\mu/m < 1/k$)")
    ax1.plot(nm_ds, nm_vals, "--^", color="#6b7280", lw=1.3, ms=4.5,
             label=r"Non-minimal $k=2$ bound $T^*(d/2) \sim d^2/8$")

    ax1.annotate(r"4x asymptotic gain" + "\n" + r"($d^2/2$ vs. $d^2/8$)",
                 xy=(12.2, 49), xytext=(4.6, 33),
                 arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=1.0),
                 fontsize=8.2, color="#1f4e79")

    ax1.set_title(r"(a) Constant-Height-5 Realization at $\mu(S)/m < 1/k$")
    ax1.set_xlabel(r"Symmetry drop $d = d_m(S)$")
    ax1.set_ylabel(r"Type-dimension excess $t(S) - e(S)$")
    ax1.set_xlim(-0.5, 14.6)
    ax1.set_ylim(-5, 76)
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): k-block invariance of (e, t, t-e) as mu/m -> 0
    ks = np.array([1, 3, 5, 7, 9, 11])
    ratios_d5 = np.array([441.0 / (k * 441 + 2) for k in ks])
    ratios_d6 = np.array([720.0 / (k * 720 + 2) for k in ks])
    e_d5 = np.full_like(ks, 379, dtype=float)
    t_d5 = np.full_like(ks, 382, dtype=float)
    e_d6 = np.array([516, 584, 584, 584, 584, 584], dtype=float)

    ax2_r = ax2.twinx()
    ax2_r.spines["top"].set_visible(False)

    l1, = ax2.plot(ks, ratios_d5, "-o", color="#1f4e79", lw=2.0, ms=5.5,
                   label=r"$\mu/m = \mu/(k\mu+2) < 1/k$ ($\mathcal{R}_5^{\mathrm{odd}}, d=5$)")
    l2, = ax2.plot(ks[1:], ratios_d6[1:], "--s", color="#0f766e", lw=1.6, ms=5.0,
                   label=r"$\mu/m < 1/k$ ($\mathcal{R}_5^{\mathrm{even}}, d=6$)")
    l3, = ax2_r.plot(ks, t_d5, "-^", color="#c0392b", lw=1.8, ms=5.0,
                     label=r"Invariant $t(S) = 382$, $e(S) = 379$ ($d=5$)")
    l4, = ax2_r.plot(ks[1:], e_d6[1:], ":D", color="#d97706", lw=1.8, ms=4.8,
                     label=r"Invariant $e(S) = 584$, $t(S) = 590$ ($d=6, k \geq 3$)")

    ax2.set_title(r"(b) $k$-Block Invariance as $\mu(S)/m \to 0$")
    ax2.set_xlabel(r"Odd block multiplier $k$ ($m = k\mu + 2$)")
    ax2.set_ylabel(r"Multiplicity ratio $\mu(S)/m$", color="#1f4e79")
    ax2_r.set_ylabel(r"Invariant $(e(S), t(S))$", color="#c0392b")
    ax2.set_xticks(ks)
    ax2.set_ylim(0.0, 1.15)
    ax2_r.set_ylim(250, 860)
    ax2.grid(True, linestyle=":", alpha=0.45)

    lines = [l1, l2, l3, l4]
    labels = [ln.get_label() for ln in lines]
    ax2.legend(lines, labels, loc="upper right", frameon=True, framealpha=0.92, fontsize=7.6)

    fig.savefig("fig_smallratio.pdf", bbox_inches="tight")
    plt.close(fig)
    print("Saved fig_smallratio.pdf")


if __name__ == "__main__":
    main()
