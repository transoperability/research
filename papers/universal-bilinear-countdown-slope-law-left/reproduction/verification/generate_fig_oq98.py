#!/usr/bin/env python3
"""Regenerate Figure 1 (paper/fig_oq98.png) from exact integer slope data."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def sigma(k: int, pL: int) -> int:
    return 2 * (k - 2) * pL + 2

def main() -> None:
    plt.rcParams.update({"font.size": 9.5, "axes.linewidth": 0.8})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8), dpi=240)

    # Panel (a): Certified bilinear slope law (k <= 6)
    ks = [2, 3, 4, 5, 6]
    colors = {6: "#0f766e", 7: "#1d4ed8", 8: "#7c3aed", 9: "#b45309"}
    for pL in [6, 7, 8, 9]:
        vals = [sigma(k, pL) for k in ks]
        ax1.plot(ks, vals, marker="o", linewidth=1.8, markersize=5,
                 color=colors[pL], label=rf"$p_L = {pL}$")

    ax1.scatter([3, 4], [sigma(3, 8), sigma(4, 8)],
                s=130, facecolors="none", edgecolors="#dc2626", linewidths=1.8,
                zorder=5, label=r"$w_L = 3, 4\ (p_L = 8)$")
    ax1.set_title(r"(a) Certified Slope Law $\sigma(k, p_L) = 2(k - 2)p_L + 2\ (k \leq 6)$")
    ax1.set_xlabel(r"$k$")
    ax1.set_ylabel(r"$\sigma(k, p_L)$")
    ax1.set_xticks(ks)
    ax1.grid(True, linestyle="--", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, fontsize=8.5)

    # Panel (b): w_L-independent collapse at p_L = 7
    js = [0, 1, 2, 3]
    pL = 7
    ax2.plot(js, [j * sigma(4, pL) for j in js], marker="o", color="#1d4ed8",
             linewidth=1.7, label=r"$k = 4, w_L = 1$")
    ax2.plot(js, [j * sigma(4, pL) for j in js], marker="s", color="#0f766e",
             linewidth=1.4, linestyle="--", label=r"$k = 4, w_L = 2$")
    ax2.plot([0, 1, 2], [j * sigma(4, pL) for j in [0, 1, 2]], marker="D",
             color="#dc2626", linestyle="None", markersize=5.5,
             label=r"$k = 4, w_L = 3\ (j \leq 2\text{ gated})$")
    ax2.plot([3], [3 * sigma(4, pL)], marker="D", markerfacecolor="none",
             markeredgecolor="#dc2626", markeredgewidth=1.4, markersize=8,
             linestyle="None", label=r"$w_L = 3, 4\ j = 3\ (\text{uncert.})$")

    ax2.plot(js, [j * sigma(3, pL) for j in js], marker="^", color="#7c3aed",
             linewidth=1.7, label=r"$k = 3, w_L = 1, 2$")
    ax2.plot([0, 1, 2], [j * sigma(3, pL) for j in [0, 1, 2]], marker="v",
             color="#ea580c", linestyle="None", markersize=5.5,
             label=r"$k = 3, w_L = 4\ (j \leq 2\text{ gated})$")
    ax2.plot([3], [3 * sigma(3, pL)], marker="v", markerfacecolor="none",
             markeredgecolor="#ea580c", markeredgewidth=1.4, markersize=8,
             linestyle="None")

    ax2.plot(js, [j * sigma(2, pL) for j in js], marker="o", color="#475569",
             linewidth=1.6, markersize=5, label=r"$k = 2, w_L = 1, 2$")

    ax2.set_title(r"(b) $w_L$-Independent Collapse at $p_L = 7$")
    ax2.set_xlabel(r"$j$")
    ax2.set_ylabel(r"$\Delta_I(S_{m_k - j})$")
    ax2.set_xticks(js)
    ax2.grid(True, linestyle="--", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, fontsize=7.6, ncol=2)

    out_path = Path(__file__).resolve().parent.parent / "paper" / "fig_oq98.png"
    fig.tight_layout(pad=1.3)
    fig.savefig(out_path, dpi=240)
    print(f"Saved {out_path} ({out_path.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
