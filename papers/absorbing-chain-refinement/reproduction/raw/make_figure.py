#!/usr/bin/env python3
"""
Generate dual-panel publication figure for:
  "When does sequential self-correction beat independent retries?
   An absorbing-chain answer"

Outputs fig_absorbing_chain.pdf and fig_absorbing_chain.png in the parent
release directory (no os import; uses pathlib.Path).
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def absorbing_trajectory(p, alpha, beta, r01, r11, max_t):
    mc, mw, abs_c = p, 1.0 - p, 0.0
    xs, ys = [], []
    for t in range(1, max_t + 1):
        xs.append(t)
        ys.append(abs_c + mc)
        abs_c += alpha * mc
        cc = (1.0 - alpha) * mc
        cw = (1.0 - beta) * mw
        mc = cc * r11 + cw * r01
        mw = cc * (1.0 - r11) + cw * (1.0 - r01)
    return xs, ys


def main():
    out_dir = Path(__file__).resolve().parent.parent
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=200)

    # Panel (a): Finite-horizon accuracy trajectories A_T
    xs, y_br = absorbing_trajectory(0.5, 0.8, 0.2, 0.6, 0.9, 12)
    _, y_dip = absorbing_trajectory(0.75, 0.8, 0.2, 0.2, 0.5, 12)
    _, y_perm = absorbing_trajectory(0.75, 0.6, 0.4, 0.2, 0.5, 12)

    ax1.plot(xs, y_br, "-o", color="#1b5e20", lw=1.8, ms=4, label=r"Breakout: $(p,\alpha,\beta,r_{01},r_{11})=(\frac{1}{2},\frac{4}{5},\frac{1}{5},\frac{3}{5},\frac{9}{10})$")
    ax1.plot(xs, y_dip, "-s", color="#1565c0", lw=1.8, ms=3.8, label=r"Dip & recover: $(\frac{3}{4},\frac{4}{5},\frac{1}{5},\frac{1}{5},\frac{1}{2})$")
    ax1.plot(xs, y_perm, "-^", color="#b71c1c", lw=1.8, ms=3.8, label=r"Permanent drop: $(\frac{3}{4},\frac{3}{5},\frac{2}{5},\frac{1}{5},\frac{1}{2})$")

    ax1.axhline(0.80, color="#1b5e20", ls="--", lw=1.1, alpha=0.75)
    ax1.text(12.15, 0.80, r"$p_{\mathrm{ver}}=\frac{4}{5}$", color="#1b5e20", va="center", fontsize=8.0, bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))

    ax1.axhline(0.75, color="#555555", ls=":", lw=1.0, alpha=0.8)
    ax1.text(12.15, 0.75, r"$p=\frac{3}{4}$", color="#444444", va="center", fontsize=8.0, bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))

    ax1.annotate(
        r"$A_3=\frac{161}{200}>\frac{4}{5}$",
        xy=(3, y_br[2]),
        xytext=(3.6, 0.858),
        fontsize=7.8,
        color="#1b5e20",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.88),
        arrowprops=dict(arrowstyle="->", color="#1b5e20", lw=0.9),
    )
    ax1.annotate(
        r"$A_2=\frac{143}{200}<\frac{3}{4}$",
        xy=(2, y_dip[1]),
        xytext=(3.1, 0.692),
        fontsize=7.8,
        color="#1565c0",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.88),
        arrowprops=dict(arrowstyle="->", color="#1565c0", lw=0.9),
    )
    ax1.annotate(
        r"$A_\infty=\frac{9}{14}$",
        xy=(11, y_perm[10]),
        xytext=(8.6, 0.605),
        fontsize=7.8,
        color="#b71c1c",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.88),
        arrowprops=dict(arrowstyle="->", color="#b71c1c", lw=0.9),
    )

    ax1.set_title("(a) Sequential verify-then-refine trajectories")
    ax1.set_xlabel("Horizon $T$ (verification steps)")
    ax1.set_ylabel("Accuracy $A_T$")
    ax1.set_xlim(0.7, 13.7)
    ax1.set_ylim(0.47, 0.90)
    ax1.set_xticks([1, 2, 3, 4, 6, 8, 10, 12])
    ax1.grid(axis="y", ls=":", alpha=0.45)
    ax1.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#cccccc")

    # Panel (b): Repeated AND-verification collapse
    ks = list(range(1, 19))
    p0, rho0, avis0 = 0.5, 0.25, 0.2
    p_perf = [p0 / (p0 + (1.0 - p0) * (rho0 + (1.0 - rho0) * (avis0 ** k))) for k in ks]
    p_imp = [
        (p0 * (0.9 ** k)) / (p0 * (0.9 ** k) + (1.0 - p0) * (rho0 + (1.0 - rho0) * (avis0 ** k)))
        for k in ks
    ]

    ax2.plot(ks, p_perf, "-o", color="#2e7d32", lw=1.8, ms=3.8, label=r"Perfect TPR ($\alpha=1$)")
    ax2.plot(ks, p_imp, "-D", color="#c62828", lw=1.8, ms=3.8, label=r"Imperfect TPR ($\alpha=\frac{9}{10}$)")
    ax2.axhline(0.80, color="#2e7d32", ls="--", lw=1.0, alpha=0.75)
    ax2.text(18.2, 0.80, r"$p_\infty=\frac{4}{5}$", color="#2e7d32", va="center", fontsize=8.0, bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))
    ax2.axhline(0.50, color="#555555", ls=":", lw=1.0, alpha=0.8)
    ax2.text(18.2, 0.50, r"$p=\frac{1}{2}$", color="#444444", va="center", fontsize=8.0, bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))

    ax2.annotate(
        r"Peak $k=2$: $\frac{81}{109}$",
        xy=(2, p_imp[1]),
        xytext=(2.1, 0.618),
        fontsize=7.8,
        color="#c62828",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.88),
        arrowprops=dict(arrowstyle="->", color="#c62828", lw=0.9),
    )
    ax2.annotate(
        r"$k=14$: below $\frac{1}{2}$",
        xy=(14, p_imp[13]),
        xytext=(10.2, 0.39),
        fontsize=7.8,
        color="#c62828",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.88),
        arrowprops=dict(arrowstyle="->", color="#c62828", lw=0.9),
    )

    ax2.set_title(r"(b) Repeated AND-verification ($\rho=\frac{1}{4}$, $\alpha_{\mathrm{vis}}=\frac{1}{5}$)")
    ax2.set_xlabel("Number of verifiers $k$")
    ax2.set_ylabel(r"Conditional accuracy $P_{\mathrm{AND}}(k)$")
    ax2.set_xlim(0.6, 20.1)
    ax2.set_ylim(0.33, 0.87)
    ax2.set_xticks([1, 2, 4, 6, 8, 10, 12, 14, 16, 18])
    ax2.grid(axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#cccccc")

    fig.tight_layout(w_pad=2.2)
    fig.savefig(out_dir / "fig_absorbing_chain.pdf", bbox_inches="tight")
    fig.savefig(out_dir / "fig_absorbing_chain.png", dpi=220, bbox_inches="tight")
    print("WROTE", out_dir / "fig_absorbing_chain.pdf")
    print("WROTE", out_dir / "fig_absorbing_chain.png")


if __name__ == "__main__":
    main()
