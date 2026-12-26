"""Deterministic 300 DPI PNG generator for Figure 1 of SELF-24961794-H105 (v1.0.0).

Uses only pathlib.Path, numpy, matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    L, M, d = 1.0, 2.0, 1.0
    v_demo = 1.4  # 7/5
    vL = L ** 2 * d / (2.0 * L - d)   # 1.0
    vh = 0.5 * (L + M) * d            # 1.5
    D = 2.0 * L * M - d * (L + M)     # 1.0
    b = 2.0 * L * (vh - v_demo) / D   # 1/5 = 0.2
    b3 = 2.0 * v_demo / d - L         # 9/5 = 1.8

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.60), dpi=300)
    fig.subplots_adjust(wspace=0.29, left=0.075, right=0.985, top=0.87, bottom=0.20)

    # Panel (a): Dual slack polynomials R_min(y) >= 0 and R_max(y) <= 0 on [0, M]
    y = np.linspace(0.0, M, 350)
    rm = y * ((y - b3) ** 2) * (y + 2.0 * b3)
    rx = ((y - b) ** 2) * (y - M) * (y + 2.0 * b + M)

    ax1.fill_between(y, 0.0, rm, color="#dbeafe", alpha=0.65, label=r"$R_{\min}(y) \geq 0$ (zeros $0, b_3$)")
    ax1.fill_between(y, rx, 0.0, color="#fee2e2", alpha=0.65, label=r"$R_{\max}(y) \leq 0$ (zeros $b, M$)")
    ax1.plot(y, rm, color="#1d4ed8", lw=1.5)
    ax1.plot(y, rx, color="#b91c1c", lw=1.5, ls="--")
    ax1.axhline(0.0, color="#334155", lw=0.7)
    ax1.scatter([0.0, b3], [0.0, 0.0], color="#1d4ed8", s=24, zorder=5)
    ax1.scatter([b, M], [0.0, 0.0], color="#b91c1c", s=24, zorder=5)

    ax1.set_xlim(-0.04, M + 0.04)
    ax1.set_xlabel(r"Positive support coordinate $y \in [0, M]$", fontsize=7.5)
    ax1.set_ylabel(r"Dual slack polynomial value", fontsize=7.5)
    ax1.set_title(r"(a) Exact dual slacks ($v=7/5,\,b=1/5,\,b_3=9/5$)", fontsize=7.9, fontweight="bold", pad=5)
    ax1.tick_params(labelsize=6.8)
    ax1.legend(loc="lower left", fontsize=5.3, frameon=True, framealpha=0.92, borderpad=0.30, labelspacing=0.22)
    ax1.grid(True, lw=0.3, alpha=0.45)

    # Panel (b): Full two-sided fourth-moment sandwich on [v_L, v_hi]
    vs = np.linspace(vL, vh, 250)
    b3s = 2.0 * vs / d - L
    k4_3L = 0.5 * d * (L ** 3 + b3s ** 3)
    bs = 2.0 * L * (vh - vs) / D
    pL = d / (2.0 * L)
    pM = (0.5 * d - (1.0 - pL) * bs) / (M - bs)
    pb = 1.0 - pL - pM
    k4_plus = pL * L ** 4 + pb * bs ** 4 + pM * M ** 4

    ax2.fill_between(vs, k4_3L, k4_plus, color="#dcfce7", alpha=0.80, label="Admissible 4th-moment band")
    ax2.plot(vs, k4_3L, color="#1d4ed8", lw=1.6, label=r"Lower bound $\mathbb{E}_{\mu_3^L}[X^4]$")
    ax2.plot(vs, k4_plus, color="#b91c1c", lw=1.6, ls="--", label=r"Upper bound $\mathbb{E}_{\mu_+}[X^4]$")
    ax2.scatter([vL, vh], [1.0, 4.5], color="#0f172a", s=22, zorder=5)
    ax2.scatter([v_demo], [427.0 / 125.0], color="#1d4ed8", s=20, zorder=5)
    ax2.scatter([v_demo], [507.0 / 125.0], color="#b91c1c", s=20, zorder=5)

    ax2.set_xlim(vL - 0.01, vh + 0.01)
    ax2.set_xlabel(r"Second moment $v \in [v_L, v_{\mathrm{hi}}]$ ($d=1,\,L=1,\,M=2$)", fontsize=7.5)
    ax2.set_ylabel(r"Fourth moment $\mathbb{E}[X^4]$", fontsize=7.5)
    ax2.set_title(r"(b) Exact two-sided sandwich $\mu_3^L \preceq \mu \preceq \mu_+$", fontsize=7.9, fontweight="bold", pad=5)
    ax2.tick_params(labelsize=6.8)
    ax2.legend(loc="upper left", fontsize=5.3, frameon=True, framealpha=0.92, borderpad=0.30, labelspacing=0.22)
    ax2.grid(True, lw=0.3, alpha=0.45)

    out_path = Path(__file__).resolve().parent.parent / "fig1_asym_sandwich.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"WROTE {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
