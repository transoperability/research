"""Generate Figure 1 for SELF-24961794-H101 (v1.0.0).

Strictly uses pathlib.Path (no os/shutil/subprocess/tempfile/runpy/socket/urllib/requests).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = out_dir / "fig1_kurt_cross_bound.pdf"

    M = 4.0
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.60))

    # Panel (a): Admissible domain D_M^pin in the (a, b) plane
    a1 = np.linspace(0.01, M / 3.0, 250)
    a2 = np.linspace(M / 3.0, M / 2.0, 150)
    a_all = np.linspace(0.01, M / 2.0, 400)
    bmin_all = a_all + 2.0 * a_all * a_all / M
    bcross_1 = a1 * (M + 3.0 * a1) / (M - a1)

    ax1.fill_between(a1, a1 + 2.0 * a1 * a1 / M, bcross_1, color="#aed6f1", alpha=0.55, label=r"$\mathcal{D}_M^{\mathrm{pin}}$")
    ax1.fill_between(a2, a2 + 2.0 * a2 * a2 / M, M, color="#aed6f1", alpha=0.55)
    ax1.plot(a_all, bmin_all, color="#1b4f72", linewidth=1.6, label=r"$b_{\min}(a,M) = a + \frac{2a^2}{M}$ ($\mathcal{B}_M^{\max}$)")
    ax1.plot(a1, bcross_1, color="#c0392b", linestyle="--", linewidth=1.6, label=r"$b_{\mathrm{cross}}(a,M) = \frac{a(M+3a)}{M-a}$ ($\mathcal{B}_M^{\mathrm{cross}}$)")
    ax1.plot(a2, np.full_like(a2, M), color="#7d6608", linestyle="-.", linewidth=1.5, label=r"$b = M$ (2-pt merger)")
    ax1.scatter([M / 3.0, M / 2.0], [M, M], color="#222222", s=24, zorder=6)
    ax1.annotate(r"$(\frac{M}{3}, M)$", xy=(M / 3.0, M), xytext=(1.02, 3.52),
                 arrowprops=dict(arrowstyle="->", color="#222222", lw=0.6), fontsize=5.8)
    ax1.annotate(r"$(\frac{M}{2}, M)$", xy=(M / 2.0, M), xytext=(1.70, 3.30),
                 arrowprops=dict(arrowstyle="->", color="#222222", lw=0.6), fontsize=5.8)
    ax1.set_xlim(0.0, 2.15)
    ax1.set_ylim(0.0, 4.35)
    ax1.set_xlabel(r"Lower support parameter $a$", fontsize=7.5)
    ax1.set_ylabel(r"Middle support parameter $b$", fontsize=7.5)
    ax1.set_title(r"(a) Exact boundary anatomy of $\mathcal{D}_M^{\mathrm{pin}}$ ($M=4$)", fontsize=7.5)
    ax1.legend(fontsize=5.3, loc="lower right", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.93)
    ax1.tick_params(labelsize=6.5)

    # Panel (b): Q_cross(a) vs Q_max(a) showing Q_cross(a_max) > 0 => a_cross < a_max
    d = 7.0 / 5.0
    v = 11.0 / 4.0
    a_max = 1.0
    disc_c = (M * M - 2 * M * d - v) ** 2 + 4 * M * (3 * M - d) * (M * d - v)
    a_cross = (-(M * M - 2 * M * d - v) + np.sqrt(disc_c)) / (2 * (3 * M - d))

    ag = np.linspace(0.55, 1.15, 300)
    qc_vals = (3 * M - d) * ag * ag + (M * M - 2 * M * d - v) * ag + M * (v - M * d)
    qm_vals = (2 * M - d) * ag * ag + M * (M - 2 * d) * ag + M * (v - M * d)

    ax2.plot(ag, qc_vals, color="#c0392b", linestyle="--", linewidth=1.6, label=r"$Q_{\mathrm{cross}}(a; d,v,M)$")
    ax2.plot(ag, qm_vals, color="#1b4f72", linewidth=1.6, label=r"$Q_{\max}(a; d,v,M)$")
    ax2.axhline(0.0, color="#333333", linewidth=0.7)
    ax2.scatter([a_cross, a_max], [0.0, 0.0], color=["#c0392b", "#1b4f72"], s=28, zorder=6)
    ax2.annotate(r"$a_{\mathrm{cross}} \approx 0.945$", xy=(a_cross, 0.0), xytext=(0.60, 2.2),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.6), fontsize=5.8, color="#c0392b")
    ax2.annotate(r"$a_{\max} = 1$", xy=(a_max, 0.0), xytext=(0.95, -3.5),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.6), fontsize=5.8, color="#1b4f72")
    ax2.set_xlim(0.55, 1.15)
    ax2.set_xlabel(r"Lower support parameter $a$", fontsize=7.5)
    ax2.set_ylabel(r"Boundary quadratic value", fontsize=7.5)
    ax2.set_title(r"(b) Exact root ordering $a_{\mathrm{cross}} < a_{\max}$ ($d=\frac{7}{5}, v=\frac{11}{4}$)", fontsize=7.5)
    ax2.legend(fontsize=5.8, loc="upper left", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.93)
    ax2.tick_params(labelsize=6.5)

    plt.tight_layout(pad=0.8)
    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"WROTE={out_pdf} SIZE={out_pdf.stat().st_size}")


if __name__ == "__main__":
    main()
