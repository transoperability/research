"""Generate publication-quality two-panel figure for LOWDROPEXACT."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np


def exact_ceiling(d):
    return d - 2 if d <= 5 else (d * d - 4 * d + 2) // 2


def height2_ceiling(d):
    return d - 2 if d <= 6 else (d * d - 4 * d + 1) // 3


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.8,
        "ytick.labelsize": 8.8,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.2), dpi=300)

    # Panel A: Complete all-d classification for d = 1..12
    ds = np.arange(1, 13)
    ceil_all = [exact_ceiling(int(d)) for d in ds]
    ceil_h2 = [height2_ceiling(int(d)) for d in ds]
    lin_line = [int(d) - 2 for d in ds]

    ax1.plot(ds, ceil_all, "-o", color="#1b4f72", lw=2.0, ms=5.5,
             label=r"Exact $T_{\max}^{\mathrm{mult}}(d) = T_{\max}^{\mathrm{mingen}}(d)$")
    ax1.plot(ds, ceil_h2, "--s", color="#b03a2e", lw=1.5, ms=4.5,
             label=r"Height-2 ceiling $\max(d-2, \lfloor(d^2-4d+1)/3\rfloor)$")
    ax1.plot(ds, lin_line, ":^", color="#616a6b", lw=1.3, ms=4.0,
             label=r"Linear threshold $d - 2$")

    ax1.scatter([3, 4], [1, 2], s=115, facecolors="none", edgecolors="#1e8449",
                linewidths=2.0, zorder=6,
                label=r"Newly settled $d=3,4$ ($\mathcal{L}_3, \mathcal{L}_4, \mathcal{L}_d^{\mathrm{nm}}$)")
    ax1.annotate(r"$(3, 1)$", xy=(3, 1), xytext=(2.0, 9.5),
                 arrowprops=dict(arrowstyle="->", color="#1e8449", lw=1.0),
                 fontsize=8.5, color="#1e8449", fontweight="bold")
    ax1.annotate(r"$(4, 2)$", xy=(4, 2), xytext=(4.2, 11.5),
                 arrowprops=dict(arrowstyle="->", color="#1e8449", lw=1.0),
                 fontsize=8.5, color="#1e8449", fontweight="bold")

    ax1.axvline(5.5, color="#7f8c8d", ls="-.", lw=0.9, alpha=0.7)
    ax1.text(3.1, 24, "Linear regime\n$1 \\leq d \\leq 5$", fontsize=8.0, color="#34495e", ha="center")
    ax1.text(9.5, 2.0, "Quadratic regime\n$d \\geq 6$ (super-linear)", fontsize=8.0, color="#34495e", ha="center")

    ax1.set_xlabel("Apéry drop $d$")
    ax1.set_ylabel("Maximal excess $t(S) - e(S)$")
    ax1.set_title("(a) Complete All-$d$ Classification ($1 \\leq d \\leq 12$)")
    ax1.set_xticks(ds)
    ax1.set_ylim(-3, 52)
    ax1.grid(True, linestyle=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel B: Kunz height profile of L_4^{nm}(0) (m = 14, mu = 13, d = 4, t - e = 2)
    m = 14
    H = [0, 3, 2, 1, 1, 1, 2, 2, 2, 2, 2, 2, 1, 0]
    rs = np.arange(m)
    colors = []
    for r in rs:
        if r == 0:
            colors.append("#7f8c8d")
        elif r in (6, 7, 8):
            colors.append("#c0392b")
        elif r in (1, 13):
            colors.append("#1e8449")
        elif r in (2, 12):
            colors.append("#d68910")
        else:
            colors.append("#2874a6")

    ax2.bar(rs, H, color=colors, edgecolor="#2c3e50", linewidth=0.7, width=0.72)
    ax2.set_xlabel(r"Residue $r \in \mathbb{Z}/14\mathbb{Z}$")
    ax2.set_ylabel(r"Kunz height $H(r)$")
    ax2.set_title(r"(b) Height-3 Profile of $\mathcal{L}_4^{\mathrm{nm}}(0)$ ($m=14, \mu=13, d=4$)")
    ax2.set_xticks(rs)
    ax2.set_yticks([0, 1, 2, 3])
    ax2.set_ylim(0, 3.85)
    ax2.grid(True, axis="y", linestyle=":", alpha=0.45)

    legend_handles = [
        Patch(facecolor="#1e8449", edgecolor="#2c3e50", label=r"$\{1, 13\}$: $H=(3,0)$ ($\mu=13$)"),
        Patch(facecolor="#d68910", edgecolor="#2c3e50", label=r"$\{2, 12\}$: $H=(2,1)$ buffer"),
        Patch(facecolor="#2874a6", edgecolor="#2c3e50", label=r"Bulk $\{1,2\}$ matched at $4m$"),
        Patch(facecolor="#c0392b", edgecolor="#2c3e50", label=r"$U \setminus \{0\} = \{6,7,8\}$ ($H=2$)"),
    ]
    ax2.legend(handles=legend_handles, loc="upper right", frameon=True, framealpha=0.92)

    plt.tight_layout()
    plt.savefig("fig_lowdropexact.pdf", bbox_inches="tight")
    plt.savefig("fig_lowdropexact.png", bbox_inches="tight", dpi=200)
    print("Saved fig_lowdropexact.pdf and fig_lowdropexact.png")


if __name__ == "__main__":
    main()
