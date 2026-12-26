"""Generate dual-panel publication figure for noise-queue partitioning."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

OUT_DIR = Path(__file__).resolve().parent.parent


def s12_block(b):
    return b * (b * b - 1)


def ratio_sse(sizes):
    f = sum(sizes)
    return sum(s12_block(b) for b in sizes) / (f * (f * f - 1))


def balanced_sizes(f, n):
    q, r = divmod(f, n)
    return [q + 1] * r + [q] * (n - r)


def tail_sizes(f, n):
    q, r = divmod(f, n)
    return [q] * (n - 1) + [q + r]


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.0,
        "axes.titlesize": 9.8,
        "axes.labelsize": 9.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.35), dpi=300)
    fig.subplots_adjust(wspace=0.29, left=0.085, right=0.975, bottom=0.17, top=0.84)

    # Panel A: n^2 * R(f, n) for balanced vs tail-dumping at n = 4
    fs = list(range(12, 29))
    bal_vals = [16.0 * ratio_sse(balanced_sizes(f, 4)) for f in fs]
    tail_vals = [16.0 * ratio_sse(tail_sizes(f, 4)) for f in fs]

    ax1.axhline(1.0, color="#374151", linestyle="--", linewidth=1.0, zorder=1)
    ax1.plot(fs, tail_vals, color="#B91C1C", marker="s", markersize=4.0,
             linewidth=1.3, label=r"Tail $(q,q,q,q+r)$", zorder=3)
    ax1.plot(fs, bal_vals, color="#1D4ED8", marker="o", markersize=4.0,
             linewidth=1.4, label=r"Balanced (unique opt.)", zorder=4)

    # Highlight key witnesses f=17, 18, 19 without overlapping curves
    ax1.annotate(r"$f=17$", xy=(17, 16 * 25 / 408), xytext=(14.9, 0.855),
                 fontsize=7.3, color="#1E3A8A",
                 arrowprops=dict(arrowstyle="->", color="#1E3A8A", lw=0.7))
    ax1.annotate(r"$f=18$: $65/969$", xy=(18, 16 * 65 / 969),
                 xytext=(19.7, 1.155), fontsize=7.0, color="#991B1B",
                 bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.85),
                 arrowprops=dict(arrowstyle="->", color="#991B1B", lw=0.7))
    ax1.annotate(r"$f=19$: $43/570$", xy=(19, 16 * 43 / 570),
                 xytext=(20.6, 1.285), fontsize=7.0, color="#991B1B",
                 bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.85),
                 arrowprops=dict(arrowstyle="->", color="#991B1B", lw=0.7))

    ax1.set_title(r"(a) Normalized SSE ratio $n^2 R(f,n)$ at $n=4$", pad=8)
    ax1.set_xlabel(r"Queue length $f$")
    ax1.set_ylabel(r"$n^2 \cdot \mathrm{SSE}/\mathrm{SSE}_{\mathrm{full}}$")
    ax1.set_xticks([12, 16, 20, 24, 28])
    ax1.set_ylim(0.82, 1.41)
    ax1.grid(axis="y", color="#E5E7EB", linewidth=0.6)
    ax1.legend(loc="lower right", fontsize=7.6)

    # Panel B: Sharp boundary n^2 * R_opt(f, n) for n = 2 vs n = 3 vs n = 4 (f >= n+1)
    fs2 = list(range(3, 18))
    fs3 = list(range(4, 18))
    fs4 = list(range(5, 18))
    n2_vals = [4.0 * ratio_sse(balanced_sizes(f, 2)) for f in fs2]
    n3_vals = [9.0 * ratio_sse(balanced_sizes(f, 3)) for f in fs3]
    n4_vals = [16.0 * ratio_sse(balanced_sizes(f, 4)) for f in fs4]

    ax2.axhline(1.0, color="#374151", linestyle="--", linewidth=1.0, zorder=1)
    ax2.plot(fs2, n2_vals, color="#D97706", marker="^", markersize=4.1,
             linewidth=1.35, zorder=4)
    ax2.plot(fs3, n3_vals, color="#047857", marker="o", markersize=3.8,
             linewidth=1.3, zorder=3)
    ax2.plot(fs4, n4_vals, color="#1D4ED8", marker="D", markersize=3.5,
             linewidth=1.25, zorder=2)

    ax2.set_title(r"(b) Sharp boundary of balanced $n^2 R_{\mathrm{opt}}(f,n)$", pad=8)
    ax2.set_xlabel(r"Queue length $f$")
    ax2.set_ylabel(r"$n^2 R_{\mathrm{opt}}(f,n)$")
    ax2.set_xticks([3, 6, 9, 12, 15, 17])
    ax2.set_ylim(0.71, 1.04)
    ax2.grid(axis="y", color="#E5E7EB", linewidth=0.6)
    handles = [
        Patch(facecolor="#D97706", label=r"$n=2$ (odd $f$: exact $=1$)"),
        Patch(facecolor="#047857", label=r"$n=3$ (all $f\geq 3$: $<1$)"),
        Patch(facecolor="#1D4ED8", label=r"$n=4$ (all $f\geq 4$: $<1$)"),
    ]
    ax2.legend(handles=handles, loc="lower right", fontsize=7.4)

    fig.savefig(OUT_DIR / "fig_queue_partition.pdf", bbox_inches="tight")
    fig.savefig(OUT_DIR / "fig_queue_partition.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
