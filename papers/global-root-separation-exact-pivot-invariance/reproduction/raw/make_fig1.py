"""Generate Figure 1 for SELF-24961794-H100 (v1.0.0).

Strictly uses pathlib.Path (no os/shutil/subprocess/tempfile/runpy/socket/urllib/requests).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def r_poly(a, d, v, g, M):
    return (
        -M * d * a ** 3
        + d * (2 * v - M * M) * a * a
        + (2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g) * a
        - M * d * (M * v - g)
    )


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = out_dir / "fig1_kurt_global_ivt.pdf"

    M = 4.0
    d = 7.0 / 5.0
    v = 11.0 / 4.0
    a_max = 1.0
    g_max = 51.0 / 8.0
    a_star = M * d / (2 * M - d)   # 28/33 ≈ 0.8485
    a1_wall = 2 * v / M - M - 2 * a_max  # -4.625

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65))

    # Panel (a): Global view showing pivot a_* and root separation
    a_grid = np.linspace(0.75, 1.25, 500)
    for dl, label, color, ls in [
        (0.0, r"$\gamma = \gamma_{\max}$ (wall)", "#1b4f72", "-"),
        (0.10, r"$\gamma = \gamma_{\max} - 0.10$", "#2e86c1", "--"),
        (0.25, r"$\gamma = \gamma_{\max} - 0.25$", "#5dade2", "-."),
        (-0.10, r"$\gamma = \gamma_{\max} + 0.10$", "#c0392b", ":"),
    ]:
        ax1.plot(a_grid, r_poly(a_grid, d, v, g_max - dl, M), color=color, linestyle=ls, linewidth=1.4, label=label)

    r_star = r_poly(a_star, d, v, g_max, M)
    ax1.axhline(0.0, color="#333333", linewidth=0.7)
    ax1.axvline(a_star, color="#7d6608", linestyle=":", linewidth=0.9, alpha=0.8)
    ax1.scatter([a_star], [r_star], color="#7d6608", s=30, zorder=6)
    ax1.annotate(
        r"Pivot $a_*=\frac{28}{33}$" + "\n" + r"($R$ indep. of $\gamma$)",
        xy=(a_star, r_star),
        xytext=(0.88, -0.82),
        arrowprops=dict(arrowstyle="->", color="#7d6608", lw=0.6),
        fontsize=5.6,
        color="#7d6608",
    )
    ax1.scatter([a_max], [0.0], color="#1b4f72", s=26, zorder=6)
    ax1.annotate(r"$a_{\max}=1$", xy=(a_max, 0.0), xytext=(1.02, 0.34),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.6),
                 fontsize=6.0, color="#1b4f72")
    ax1.set_xlim(0.75, 1.25)
    ax1.set_ylim(-0.98, 0.60)
    ax1.set_xlabel(r"Lower support parameter $a$", fontsize=7.5)
    ax1.set_ylabel(r"$R(a;\, d, v, \gamma, M)$", fontsize=7.5)
    ax1.set_title(r"(a) Exact $\gamma$-independent pivot $a_*$", fontsize=7.5)
    ax1.legend(fontsize=5.5, loc="upper left", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.92)
    ax1.tick_params(labelsize=6.5)

    # Panel (b): Three real roots as a function of delta = gamma_max - gamma
    dls = np.linspace(0.002, 0.35, 250)
    a2_list, a3_list, a1_list = [], [], []
    for dl in dls:
        g = g_max - dl
        coeffs = [-M * d, d * (2 * v - M * M), 2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g, -M * d * (M * v - g)]
        rts = np.sort(np.roots(coeffs).real)
        a1_list.append(rts[0])
        a2_list.append(rts[1])
        a3_list.append(rts[2])

    ax2.plot(dls, a2_list, color="#1b4f72", linewidth=1.6, label=r"Optimal root $a_2(\gamma) \in (a_*, a_{\max})$")
    ax2.plot(dls, a3_list, color="#c0392b", linestyle="--", linewidth=1.5, label=r"Wedge twin $a_3(\gamma) > a_{\max}$")
    ax2.axhline(a_max, color="#555555", linestyle="-.", linewidth=0.8, label=r"$a_{\max}=1$")
    ax2.axhline(a_star, color="#7d6608", linestyle=":", linewidth=1.0, label=r"$a_* = 28/33 \approx 0.848$")
    ax2.set_xlim(0.0, 0.35)
    ax2.set_ylim(0.82, 1.24)
    ax2.set_xlabel(r"Skewness gap $\delta = \gamma_{\max} - \gamma$", fontsize=7.5)
    ax2.set_ylabel(r"Positive roots of $R(a) = 0$", fontsize=7.5)
    ax2.set_title(r"(b) Monotone branch interlacing ($a_* < a_2 < a_{\max} < a_3$)", fontsize=7.5)
    ax2.legend(fontsize=5.5, loc="upper left", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.92)
    ax2.tick_params(labelsize=6.5)

    plt.tight_layout(pad=0.8)
    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"WROTE={out_pdf} SIZE={out_pdf.stat().st_size}")


if __name__ == "__main__":
    main()
