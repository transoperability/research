#!/usr/bin/env python3
"""
Generate Fig. 1 (2-panel vector PDF) for Version 1.0.1 of:
  "The All-Redundancy Coset-Floor Phase Transition for Binary Covering Codes
   of Radius 3: Universal +8 (r >= 13), +9 Exclusion (r >= 1, r != 6),
   Odd-Redundancy +7 Records, and the Exact +6 Barrier"

Panel A: Complete three-tier phase transition of certified parameter-space
  measure mu(Delta) across Delta in {6, 7, 8, 9}, comparing naive static,
  optimal static, and two-level t-adaptive parity cutoffs (0% -> 33.3% -> 100%).

Panel B: All-redundancy +7 fractional-part map f_r across r in {13, ..., 61},
  distinguishing the 12 newly certified odd-r records (including razor-sharp
  static-impossible r = 29 at f_29 = 0.4800 and r = 43 at f_43 = 0.4377, plus
  the 4-term and 6-term consecutive odd runs) and the 7 even-r records.
"""

from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    out_dir = Path(__file__).resolve().parent
    out_pdf = out_dir / "fig1_all_redundancy_phase_transition.pdf"

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.5,
        "axes.labelsize": 8.5,
        "axes.titlesize": 9.1,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "legend.fontsize": 7.1,
        "axes.linewidth": 0.75,
        "pdf.fonttype": 42,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 3.85), dpi=300)
    fig.subplots_adjust(left=0.068, right=0.985, bottom=0.145, top=0.875, wspace=0.22)

    # -----------------------------------------------------------------------
    # Panel A: Three-tier phase transition mu(Delta) across Delta in {6,7,8,9}
    # -----------------------------------------------------------------------
    deltas = np.array([6, 7, 8, 9])
    mu_naive = [0.0, 5.0 / 24.0 * 100.0, 75.0, 100.0]
    mu_static = [0.0, 25.0, 100.0, 100.0]
    mu_adapt = [0.0, 100.0 / 3.0, 100.0, 100.0]

    w = 0.25
    ax1.bar(deltas - w, mu_naive, width=w, color="#B0BEC5", edgecolor="#546E7A", linewidth=0.7,
            label=r"Naive static $\lfloor n/4\rfloor$")
    ax1.bar(deltas, mu_static, width=w, color="#64B5F6", edgecolor="#1565C0", linewidth=0.7,
            label=r"Optimal static $D$")
    ax1.bar(deltas + w, mu_adapt, width=w, color="#1B5E20", edgecolor="#0D3B12", linewidth=0.7,
            label=r"$t$-adaptive parity ($C_3=42$)")

    ax1.text(6.0, 4.0, r"$0\%$ (blocked)", ha="center", va="bottom", fontsize=7.4,
             color="#8B0000", fontweight="bold")
    ax1.text(7.0 + w, 36.2, r"$1/3$", ha="center", va="bottom", fontsize=7.8,
             color="#0D3B12", fontweight="bold")
    ax1.text(8.0 + w, 102.0, r"$100\%$" + "\n" + r"($r\geq 13$)", ha="center", va="bottom",
             fontsize=7.2, color="#0D3B12", fontweight="bold")
    ax1.text(9.0 + w, 102.0, r"$100\%$" + "\n" + r"($r\geq 1,\,r\neq 6$)", ha="center", va="bottom",
             fontsize=6.9, color="#0D3B12", fontweight="bold")

    ax1.set_xticks(deltas)
    ax1.set_xticklabels([r"$+6$", r"$+7$", r"$+8$", r"$+9$"])
    ax1.set_xlim(5.45, 9.65)
    ax1.set_ylim(0.0, 118.0)
    ax1.set_xlabel(r"Offset $\Delta = n - k_r$ (all redundancies $r$, odd & even)")
    ax1.set_ylabel(r"Certified parameter-space measure $\mu(\Delta)$ (\%)")
    ax1.set_title(r"(a) Three-Tier Phase Transition (Theorems 1.1 & 1.3)", pad=7)
    ax1.grid(True, axis="y", linestyle=":", alpha=0.45, linewidth=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.95, edgecolor="#CCCCCC")

    # -----------------------------------------------------------------------
    # Panel B: Fractional-part map f_r across r in {13, ..., 61}
    # -----------------------------------------------------------------------
    odd_hits_static = {17, 19, 21, 23, 51, 53, 55, 57, 59, 61}
    odd_hits_adapt = {29, 43}
    even_hits = {20, 28, 32, 42, 46, 54, 60}

    rs_miss, fs_miss = [], []
    rs_os, fs_os = [], []
    rs_oa, fs_oa = [], []
    rs_ev, fs_ev = [], []

    for r in range(13, 62):
        kr = math.isqrt((1 << r) // 3)
        fr = math.sqrt((1 << r) / 3.0) - kr
        if r in odd_hits_adapt:
            rs_oa.append(r); fs_oa.append(fr)
        elif r in odd_hits_static:
            rs_os.append(r); fs_os.append(fr)
        elif r in even_hits:
            rs_ev.append(r); fs_ev.append(fr)
        else:
            rs_miss.append(r); fs_miss.append(fr)

    ax2.axhspan(0.0, 0.5, color="#E8F5E9", alpha=0.45, zorder=0)
    ax2.axhline(0.5, color="#1B5E20", linestyle="--", linewidth=1.0, zorder=1,
                label=r"Max $+7$ ceiling $\theta_*(0)=1/2$")
    ax2.axhline(1.0 / 6.0, color="#1565C0", linestyle=":", linewidth=0.9, zorder=1)

    ax2.scatter(rs_miss, fs_miss, color="#BDBDBD", edgecolor="#757575", s=18, zorder=2,
                linewidth=0.5, label=r"Not $+7$ (certified $+8$)")
    ax2.scatter(rs_ev, fs_ev, color="#FFD54F", edgecolor="#5D4037", s=26, marker="s", zorder=4,
                linewidth=0.6, label=r"Even-$r$ $+7$ (7 records)")
    ax2.scatter(rs_os, fs_os, color="#2E7D32", edgecolor="#0D3B12", s=30, marker="o", zorder=5,
                linewidth=0.6, label=r"Odd-$r$ $+7$ static (10 records)")
    ax2.scatter(rs_oa, fs_oa, color="#D32F2F", edgecolor="#4A0000", s=42, marker="D", zorder=6,
                linewidth=0.7, label=r"Odd-$r$ $t$-adaptive only ($r=29,43$)")

    ax2.annotate(
        r"$r=29$: $f_{29}=0.4800$" + "\n" + r"($0.020$ below $1/2$)",
        xy=(29, 0.479982), xytext=(15.5, 0.72),
        fontsize=7.1, color="#8B0000", zorder=10, linespacing=1.25,
        bbox=dict(boxstyle="round,pad=0.30", facecolor="white", edgecolor="#D32F2F", alpha=0.96, lw=0.75),
        arrowprops=dict(arrowstyle="->", color="#D32F2F", lw=0.85, shrinkA=2, shrinkB=4),
    )

    ax2.set_xlim(11.5, 62.5)
    ax2.set_ylim(-0.03, 1.03)
    ax2.set_xlabel(r"Redundancy $r \in \{13, \dots, 61\}$ (odd & even)")
    ax2.set_ylabel(r"Fractional part $f_r = \sqrt{2^r/3} - k_r$")
    ax2.set_title(r"(b) Certified $+7$ Map: $12/25$ Odd, $19/49$ Total (Thm 1.2)", pad=7)
    ax2.grid(True, linestyle=":", alpha=0.45, linewidth=0.6)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.94, edgecolor="#CCCCCC", fontsize=6.5)

    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"FIGURE_SAVED={out_pdf}")


if __name__ == "__main__":
    main()
