"""Generate Figure 1 for SELF-24961794-H99 (v1.0.0).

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
        + d * (2 * v - M * M) * a ** 2
        + (2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g) * a
        - M * d * (M * v - g)
    )


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = out_dir / "fig1_kurt_fold_inv.pdf"

    M = 4.0
    d = 7.0 / 5.0
    v = 11.0 / 4.0
    a_max = 1.0
    g_max = 51.0 / 8.0

    a_grid = np.linspace(0.65, 1.35, 500)
    deltas = [0.0, 0.08, 0.20, -0.08]
    labels = [
        r"$\gamma = \gamma_{\max} = 6.375$ (fold)",
        r"$\gamma = \gamma_{\max} - 0.08$",
        r"$\gamma = \gamma_{\max} - 0.20$",
        r"$\gamma = \gamma_{\max} + 0.08$",
    ]
    colors = ["#1b4f72", "#2e86c1", "#5dade2", "#c0392b"]
    styles = ["-", "--", "-.", ":"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65))

    for delta, label, color, ls in zip(deltas, labels, colors, styles):
        g = g_max - delta
        vals = r_poly(a_grid, d, v, g, M)
        ax1.plot(a_grid, vals, color=color, linestyle=ls, linewidth=1.4, label=label)

    ax1.axhline(0.0, color="#333333", linewidth=0.7)
    ax1.scatter([a_max], [0.0], color="#1b4f72", s=26, zorder=5)
    ax1.annotate(
        r"$a_{\max}=1$",
        xy=(a_max, 0.0),
        xytext=(1.04, 0.14),
        arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.6),
        fontsize=6.2,
        color="#1b4f72",
    )
    ax1.set_xlim(0.65, 1.35)
    ax1.set_ylim(-0.65, 0.65)
    ax1.set_xlabel(r"Lower support parameter $a$", fontsize=7.5)
    ax1.set_ylabel(r"$R(a;\, d, v, \gamma, M)$", fontsize=7.5)
    ax1.set_title(r"(a) Fold bifurcation of $R(a)=0$ ($M=4, d=\frac{7}{5}, v=\frac{11}{4}$)", fontsize=7.5)
    ax1.legend(fontsize=5.6, loc="upper left", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.92)
    ax1.tick_params(labelsize=6.5)

    # Panel (b): smooth fold peak neighborhood (avoiding the pole where (M+a)d = 2Ma)
    a_vals = np.linspace(0.90, 1.12, 400)
    b_vals = a_vals * (2 * v - (M + a_vals) * d) / ((M + a_vals) * d - 2 * M * a_vals)
    th_vals = (a_vals * M - v) / (a_vals * (M - b_vals))
    g_vals = a_vals * (
        -M * M * th_vals + M * M + M * a_vals * th_vals - M * a_vals - a_vals * b_vals * th_vals + b_vals * b_vals * th_vals
    )
    bmin_vals = a_vals + 2.0 * a_vals * a_vals / M
    opt_mask = b_vals >= bmin_vals
    sub_mask = b_vals < bmin_vals

    ax2.plot(a_vals[opt_mask], g_vals[opt_mask], color="#1b4f72", linewidth=1.6, label=r"Optimal branch ($b > b_{\min}$)")
    ax2.plot(a_vals[sub_mask], g_vals[sub_mask], color="#c0392b", linestyle="--", linewidth=1.5, label=r"Wedge branch ($a < b < b_{\min}$)")
    ax2.scatter([a_max], [g_max], color="#1b4f72", s=28, zorder=5)
    ax2.annotate(
        r"$(a_{\max}, \gamma_{\max})=(1, \frac{51}{8})$",
        xy=(a_max, g_max),
        xytext=(0.945, 6.425),
        arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.6),
        fontsize=6.2,
        color="#1b4f72",
    )
    ax2.set_xlim(0.90, 1.12)
    ax2.set_ylim(6.05, 6.49)
    ax2.set_xlabel(r"Lower support parameter $a$", fontsize=7.5)
    ax2.set_ylabel(r"Third moment $\gamma = \mathbb{E}[X^3]$", fontsize=7.5)
    ax2.set_title(r"(b) Upper-skewness wall as fold peak", fontsize=7.5)
    ax2.legend(fontsize=5.8, loc="lower center", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.92)
    ax2.tick_params(labelsize=6.5)

    plt.tight_layout(pad=0.8)
    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"WROTE={out_pdf} SIZE={out_pdf.stat().st_size}")


if __name__ == "__main__":
    main()
