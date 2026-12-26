#!/usr/bin/env python3
"""Generate paper/fig_wr0.png (300 DPI) directly from exact integer verifier outputs.

Uses pathlib.Path and imports slice_stats_wR0 from verification/verify_self_25469537_wr0.py.
"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "verification"))
from verify_self_25469537_wr0 import slice_stats_wR0  # noqa: E402


def main():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 3.2), dpi=300)

    # Panel (a): w_L = 2, p_L in {6, 7, 8}, 1 <= m <= 22
    colors_a = {6: "#0F766E", 7: "#1D4ED8", 8: "#B45309"}
    markers_a = {6: "o", 7: "s", 8: "^"}
    ms_a = list(range(1, 23))
    for pL in (6, 7, 8):
        ys = [slice_stats_wR0(2, pL, m)[0] for m in ms_a]
        ax1.plot(ms_a, ys, color=colors_a[pL], marker=markers_a[pL], markersize=4.2,
                 linewidth=1.5, label=f"$p_L={pL}$ (period ${pL}$)")
    ax1.set_title("(a) $w_L = 2$: exact period-$p_L$ sawtooth", fontsize=10, fontweight="bold", color="#0F172A")
    ax1.set_xlabel("$m$", fontsize=9.5)
    ax1.set_ylabel(r"$|\mathcal{G}_I(S)|$", fontsize=9.5)
    ax1.set_xticks(range(1, 23, 3))
    ax1.set_ylim(-0.7, 13.5)
    ax1.grid(True, linestyle=":", linewidth=0.6, alpha=0.7)
    ax1.legend(fontsize=8, frameon=True, loc="upper right")

    # Panel (b): w_L = 1, p_L in {6, 7}, 6 <= m <= 29
    colors_b = {6: "#0F766E", 7: "#1D4ED8"}
    ms_b = list(range(6, 30))
    for pL in (6, 7):
        ys = [slice_stats_wR0(1, pL, m)[0] for m in ms_b]
        ax2.plot(ms_b, ys, color=colors_b[pL], marker="o", markersize=3.8,
                 linewidth=1.3, label=f"$p_L={pL}$ ($T={pL+1}$)")
        res_ms = [m for m in ms_b if m % (pL + 1) == 0]
        res_ys = [slice_stats_wR0(1, pL, m)[0] for m in res_ms]
        ax2.plot(res_ms, res_ys, color=colors_b[pL], linestyle="--", linewidth=1.1,
                 marker="D", markersize=5.2, alpha=0.85,
                 label=f"$p_L={pL}$ spike envelope")
    ax2.annotate(
        "$(p_L, m) = (6, 14)$\n$|\mathcal{G}_I|=8$ ($k=2$ spike)",
        xy=(14, 8), xytext=(15.2, 14.5),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=0.9),
        fontsize=7.3, color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#CBD5E1", lw=0.7),
    )
    ax2.set_title("(b) $w_L = 1$: quasi-period $p_L+1$ & singleton spikes", fontsize=10, fontweight="bold", color="#0F172A")
    ax2.set_xlabel("$m$", fontsize=9.5)
    ax2.set_ylabel(r"$|\mathcal{G}_I(S)|$", fontsize=9.5)
    ax2.set_xticks(range(6, 30, 3))
    ax2.set_ylim(-0.7, 23.5)
    ax2.grid(True, linestyle=":", linewidth=0.6, alpha=0.7)
    ax2.legend(fontsize=7.2, frameon=True, loc="upper left")

    for ax in (ax1, ax2):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.tight_layout(pad=1.2)
    out_path = HERE / "fig_wr0.png"
    fig.savefig(out_path, dpi=300, pil_kwargs={"optimize": True, "compress_level": 9})
    plt.close(fig)
    print(f"WROTE {out_path.name} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
