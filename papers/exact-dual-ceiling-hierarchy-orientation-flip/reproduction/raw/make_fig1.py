"""Deterministic 300 DPI PNG generator for Figure 1 of SELF-24961794-H103 (v1.0.0).

Uses only pathlib.Path, numpy, matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    L, M = 1.0, 2.0
    d_harm = 2.0 * L * M / (L + M)  # 4/3

    d = np.linspace(0.0, d_harm, 400)
    v_lo = d ** 2
    v_L = (L ** 2 * d) / (2.0 * L - d)
    v_R = (M ** 2 * d) / (2.0 * M - d)
    v_hi = 0.5 * (L + M) * d

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.65), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.88, bottom=0.19)

    # Panel (a): Dual-ceiling hierarchy phase diagram for (L, M) = (1, 2)
    ax1.fill_between(d, v_lo, v_L, color="#dbeafe", alpha=0.85, label="Both 2-pt feasible")
    ax1.fill_between(d, v_L, v_R, color="#fef3c7", alpha=0.85, label="Only right-heavy 2-pt")
    ax1.fill_between(d, v_R, v_hi, color="#fee2e2", alpha=0.85, label="No 2-pt; 3-pt pinned")

    ax1.plot(d, v_lo, color="#475569", lw=1.1, ls="--", label=r"$v = d^2$")
    ax1.plot(d, v_L, color="#1d4ed8", lw=1.5, label=r"$v_L(d;L)$")
    ax1.plot(d, v_R, color="#b45309", lw=1.5, label=r"$v_R(d;M)$")
    ax1.plot(d, v_hi, color="#b91c1c", lw=1.3, ls=":", label=r"$v_{\mathrm{hi}} = \frac{L+M}{2}d$")

    # Mark touchpoint d = L and triple coalescence d = d_harm
    ax1.scatter([L], [L ** 2], color="#1d4ed8", s=24, zorder=5)
    ax1.annotate(r"$(L, L^2)$", xy=(L, L ** 2), xytext=(0.98, 0.56),
                 fontsize=6.5, color="#1e3a8a",
                 arrowprops=dict(arrowstyle="->", lw=0.6, color="#1e3a8a"))
    ax1.scatter([d_harm], [L * M], color="#0f172a", s=28, zorder=6)
    ax1.annotate(r"$(d_{\mathrm{harm}}, LM)$", xy=(d_harm, L * M), xytext=(0.74, 1.92),
                 fontsize=6.5, color="#0f172a",
                 arrowprops=dict(arrowstyle="->", lw=0.6, color="#0f172a"))

    ax1.set_xlim(0.0, d_harm * 1.03)
    ax1.set_ylim(0.0, L * M * 1.08)
    ax1.set_xlabel(r"Mean absolute deviation $d$", fontsize=7.5)
    ax1.set_ylabel(r"Second moment $v = \mathbb{E}[X^2]$", fontsize=7.5)
    ax1.set_title(r"(a) Dual-ceiling phase diagram ($L=1,\,M=2$)", fontsize=8.0, fontweight="bold", pad=5)
    ax1.tick_params(labelsize=6.8)
    ax1.legend(loc="upper left", fontsize=5.3, frameon=True, framealpha=0.92, ncol=1, borderpad=0.35, labelspacing=0.22)
    ax1.grid(True, lw=0.3, alpha=0.45)

    # Panel (b): Fourth-moment gap slice at d = 1, L = 1, M = 2
    d0 = 1.0
    v_slice = np.linspace(1.0, 1.5, 250)
    gU = (v_slice ** 2) * (4.0 * v_slice / (d0 ** 2) - 3.0)
    gL3 = 0.5 * d0 * (L ** 3 + (2.0 * v_slice / d0 - L) ** 3)
    gR3 = 0.5 * d0 * (M ** 3 + (2.0 * v_slice / d0 - M) ** 3)

    ax2.plot(v_slice, gR3 - gU, color="#b45309", lw=1.4, label=r"$\gamma_3^R - \gamma_{\mathrm{2pt}}^{\mathrm{unpin}}$")
    ax2.plot(v_slice, gL3 - gU, color="#1d4ed8", lw=1.4, label=r"$\gamma_3^L - \gamma_{\mathrm{2pt}}^{\mathrm{unpin}}$")
    ax2.plot(v_slice, gR3 - gL3, color="#b91c1c", lw=1.4, ls="--", label=r"$\gamma_3^R - \gamma_3^L$ (shorter wins)")
    ax2.axhline(0.0, color="#334155", lw=0.7, ls="-")
    ax2.axvline(4.0 / 3.0, color="#b45309", lw=0.75, ls=":", label=r"$v_R = 4/3$")

    ax2.scatter([1.0, 4.0 / 3.0, 1.5], [0.0, 0.0, 0.0], color="#0f172a", s=18, zorder=5)
    ax2.set_xlim(1.0, 1.5)
    ax2.set_xlabel(r"Second moment $v$ (at $d=1,\,L=1,\,M=2$)", fontsize=7.5)
    ax2.set_ylabel(r"Fourth-moment gap $\Delta\gamma$", fontsize=7.5)
    ax2.set_title(r"(b) Exact fourth-moment gaps along $d=1$", fontsize=8.0, fontweight="bold", pad=5)
    ax2.tick_params(labelsize=6.8)
    ax2.legend(loc="lower left", fontsize=5.3, frameon=True, framealpha=0.92, borderpad=0.35, labelspacing=0.22)
    ax2.grid(True, lw=0.3, alpha=0.45)

    out_path = Path(__file__).resolve().parent.parent / "fig1_asym_dual_ceiling.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"WROTE {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
