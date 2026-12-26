#!/usr/bin/env python3
"""Generate Figure 1 (vector PDF) for SELF-24961794-H84."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = Path(out_dir) / "fig1_cone_minimizer.pdf"

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.0,
        "axes.labelsize": 8.5,
        "axes.titlesize": 8.5,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "legend.fontsize": 6.8,
        "axes.linewidth": 0.7,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.55), dpi=300)
    plt.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.86, bottom=0.19)

    # Panel (a): Feasible domain and two-regime partition for s = 1, M = 5
    s, M = 1.0, 5.0
    d_max = 2.0 * s * M / (s + M)
    d1 = np.linspace(0.0, s, 200)
    d2 = np.linspace(s, d_max, 200)
    d_all = np.linspace(0.0, d_max, 300)

    v_min1 = d1**2
    v_min2 = d2 * (s**2) / (2.0 * s - d2)
    v_max = 0.5 * (s + M) * d_all
    v_seam1 = s * d1

    ax1.fill_between(d1, v_min1, v_seam1, color="#dbeafe", alpha=0.85, label=r"$\mathcal{R}_{\mathrm{sym}}$ ($v \leq sd$)")
    ax1.fill_between(d1, v_seam1, 0.5 * (s + M) * d1, color="#fde68a", alpha=0.72, label=r"$\mathcal{R}_{\mathrm{pin}}$ ($v > sd$)")
    ax1.fill_between(d2, v_min2, 0.5 * (s + M) * d2, color="#fde68a", alpha=0.72)

    ax1.plot(d_all, v_max, color="#1f2937", lw=1.2, label=r"$v_{\max} = \frac{s+M}{2}d$")
    ax1.plot(d1, v_min1, color="#1d4ed8", lw=1.1, ls="-", label=r"$v_{\min}$ ($d^2$ or $\frac{ds^2}{2s-d}$)")
    ax1.plot(d2, v_min2, color="#1d4ed8", lw=1.1, ls="-")
    ax1.plot(d1, v_seam1, color="#b45309", lw=1.0, ls="--", label=r"Seam $v = sd$")

    ax1.scatter([1.0], [2.0], color="#b91c1c", s=22, zorder=5)
    ax1.annotate("W2 (1, 2)", xy=(1.0, 2.0), xytext=(1.05, 1.62), fontsize=6.7, color="#991b1b")
    ax1.scatter([1.0], [1.0], color="#1e3a8a", s=16, zorder=5)
    ax1.annotate(r"$(s, s^2)$", xy=(1.0, 1.0), xytext=(0.58, 0.58), fontsize=6.4, color="#1e3a8a")

    ax1.set_xlim(0.0, d_max + 0.08)
    ax1.set_ylim(0.0, 0.5 * (s + M) * d_max + 0.25)
    ax1.set_xlabel(r"Mean absolute deviation $d = \mathbb{E}[|Y|]$")
    ax1.set_ylabel(r"Variance $v = \mathbb{E}[Y^2]$")
    ax1.set_title(r"(a) Exact feasible domain ($s=1,\,M=5$)")
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.88, edgecolor="#cbd5e1", borderpad=0.35)
    ax1.grid(True, linestyle=":", linewidth=0.45, color="#cbd5e1")

    # Panel (b): Dual minorant gap h(t) = |t|^3 - psi(t) for Witness 2 (s=1, M=5, d=1, v=2)
    # x_- = 1, x_+ = 3 => a2 = 2*3 = 6, a1 = -9, b1 = 1 - 6 = -5
    t_neg = np.linspace(-1.0, 0.0, 150)
    t_pos = np.linspace(0.0, 5.0, 400)
    h_neg = np.abs(t_neg)**3 - ((-5.0) * (-t_neg) + 6.0 * t_neg**2)
    h_pos = np.abs(t_pos)**3 - ((-9.0) * t_pos + 6.0 * t_pos**2)

    ax2.plot(t_neg, h_neg, color="#1d4ed8", lw=1.35, label=r"$h_-(|t|)$ on $[-1, 0]$")
    ax2.plot(t_pos, h_pos, color="#b45309", lw=1.35, label=r"$h_+(t)$ on $[0, 5]$")
    ax2.axhline(0.0, color="#64748b", lw=0.75, ls="--")
    ax2.scatter([-1.0, 0.0, 3.0], [0.0, 0.0, 0.0], color="#b91c1c", s=24, zorder=5, label=r"Contact $\{-1, 0, 3\}$")

    ax2.set_xlim(-1.15, 5.15)
    ax2.set_ylim(-1.2, 22.0)
    ax2.set_xlabel(r"Support coordinate $t \in [-s, M]$")
    ax2.set_ylabel(r"Dual gap $h(t) = |t|^3 - \psi(t)$")
    ax2.set_title(r"(b) Minorant gap at W2 ($p=3,\,a_2=6$)")
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.88, edgecolor="#cbd5e1", borderpad=0.35)
    ax2.grid(True, linestyle=":", linewidth=0.45, color="#cbd5e1")

    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"Saved {out_pdf} ({Path(out_pdf).stat().st_size} bytes)")

if __name__ == "__main__":
    main()
