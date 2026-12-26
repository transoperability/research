"""Generate publication-grade 2-panel figure for height3half_1.0.0."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "figure.dpi": 200,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), constrained_layout=True)

    # Panel (a): Small-drop comparison d = 6..15
    ds = np.arange(6, 16)
    u_all = (ds - 1) * (ds - 2) // 2 - 1
    h3 = (ds * ds - 6 * ds + 8) // 2
    h4 = (ds * ds - 6 * ds + 6) // 2
    h2 = (ds * ds - 4 * ds + 1) // 3

    ax1.fill_between(ds[2:], h2[2:], h3[2:], color="#d1fae5", alpha=0.75,
                     label=r"Height-3 gain over height-2 ($d \geq 8$)")
    ax1.plot(ds, u_all, "-o", color="#1e4e79", lw=2.0, ms=4.5,
             label=r"Universal ceiling $\binom{d-1}{2}-1$")
    ax1.plot(ds, h3, "-s", color="#0f766e", lw=2.2, ms=5.0,
             label=r"Height-3 $\mathcal{H}_3$: $\lfloor(d^2-6d+8)/2\rfloor$")
    ax1.plot(ds, h4, ":D", color="#d97706", lw=1.5, ms=3.8,
             label=r"Height-4 $\mathcal{H}_4$: $\lfloor(d^2-6d+6)/2\rfloor$")
    ax1.plot(ds, h2, "--^", color="#7e22ce", lw=1.8, ms=4.5,
             label=r"Height-2 ceiling $\lfloor(d^2-4d+1)/3\rfloor$")

    ax1.annotate(
        "First break at $d=8$:\n$12 > 11$ ($\\mathcal{H}_3^{\\mathrm{even}}$)",
        xy=(8, 12), xytext=(6.2, 40),
        fontsize=8.0, color="#0f766e",
        bbox=dict(boxstyle="round,pad=0.3", fc="#ecfdf5", ec="#0f766e", lw=0.9),
        arrowprops=dict(arrowstyle="->", color="#0f766e", lw=1.1),
    )
    ax1.annotate(
        "Odd break at $d=9$:\n$17 > 16 > 15$ ($\\mathcal{H}_3^{\\mathrm{odd}}$)",
        xy=(9, 17), xytext=(10.3, 8),
        fontsize=8.0, color="#1e4e79",
        bbox=dict(boxstyle="round,pad=0.3", fc="#eff6ff", ec="#1e4e79", lw=0.9),
        arrowprops=dict(arrowstyle="->", color="#1e4e79", lw=1.1),
    )

    ax1.set_title(r"(a) Breaking Height-2 at $d=8$ and Beating Height-4 ($6 \leq d \leq 15$)")
    ax1.set_xlabel(r"Apéry drop $d = d_m(S)$")
    ax1.set_ylabel(r"Type-dimension excess $t(S) - e(S)$")
    ax1.set_xticks(ds)
    ax1.set_ylim(0, 96)
    ax1.grid(True, ls=":", alpha=0.5)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95)

    # Panel (b): Sharp Height Phase Transition (Height 1 -> 2 -> 3 -> 4+)
    heights = [1, 2, 3, 4]
    limits = [0.0, 1.0 / 3.0, 0.5, 0.5]
    colors = ["#94a3b8", "#7e22ce", "#0f766e", "#1e4e79"]
    labels = ["Height 1\n(limit 0)", "Height 2\n(exact 1/3)", "Height 3\n(exact 1/2)", "Height 4+\n(exact 1/2)"]

    bars = ax2.bar(heights, limits, width=0.52, color=colors, edgecolor="#1e293b", linewidth=0.9, zorder=3)
    ax2.axhline(0.5, color="#1e4e79", ls="--", lw=1.3, zorder=2)
    ax2.axhline(1.0 / 3.0, color="#7e22ce", ls=":", lw=1.3, zorder=2)

    for b, val, txt in zip(bars, limits, ["$0$", "$1/3$", "$1/2$", "$1/2$"]):
        ax2.text(b.get_x() + b.get_width() / 2.0, val + 0.018, txt,
                 ha="center", va="bottom", fontsize=9.5, fontweight="bold", color="#0f172a")

    ax2.annotate(
        "Sharp phase transition:\nheight 2 ($1/3$) $\\to$ height 3 ($1/2$)",
        xy=(2.5, 0.42), xytext=(1.15, 0.545),
        fontsize=8.3, color="#0f766e",
        bbox=dict(boxstyle="round,pad=0.3", fc="#ecfdf5", ec="#0f766e", lw=0.9),
        arrowprops=dict(arrowstyle="->", color="#0f766e", lw=1.1),
    )

    ax2.set_title(r"(b) Exact Asymptotic Constant $\lim_{d\to\infty} T_{\max}^{(h)}(d)/d^2$ by Height")
    ax2.set_xticks(heights)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel(r"Exact quadratic constant $\lim_{d\to\infty} T_{\max}^{(h)}(d)/d^2$")
    ax2.set_ylim(0, 0.64)
    ax2.grid(True, axis="y", ls=":", alpha=0.5, zorder=0)

    fig.savefig("fig_height3half.pdf")
    fig.savefig("fig_height3half.png", dpi=180)
    print("FIG_HEIGHT3HALF_OK")


if __name__ == "__main__":
    main()
