"""Generate Figure 1 showing exact values of h_n and c_n (n = 1..12) and
the alternating-vs-negative coefficient structure of the exponent gap series.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    n_h = np.arange(1, 13)
    h_vals = np.array([2.0 / (n + 1) - 1.0 + ((-1.0) ** n) for n in n_h])

    # Exact values computed from recurrence c_n = (n-1)*h_{n-1} - sum h_j*c_{n-j}
    n_c = np.arange(2, 11)
    c_vals = np.array([
        -1.0,
        1.0 / 3.0,
        -3.5,
        -163.0 / 45.0,
        -157.0 / 18.0,
        -44011.0 / 3780.0,
        -5743.0 / 270.0,
        -440042.0 / 14175.0,
        -92287.0 / 1800.0,
    ])
    ratios = np.abs(c_vals[3:] / c_vals[2:-1])  # |c_n / c_{n-1}| for n = 5..10

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): Alternating coefficients h_n of h(u)
    colors_h = ["#1f4e79" if v >= 0 else "#b84a14" for v in h_vals]
    ax1.axhline(0.0, color="#666666", lw=0.8, ls=":")
    ax1.bar(n_h, h_vals, color=colors_h, width=0.62, alpha=0.88)
    ax1.set_xticks(n_h)
    ax1.set_xlabel(r"Order $n$", fontsize=9)
    ax1.set_ylabel(r"Coefficient $h_n$", fontsize=9)
    ax1.set_title(r"(a) Alternating coefficients $h_n = 2/(n+1)-1+(-1)^n$", fontsize=9.5, pad=6)
    ax1.grid(True, axis="y", alpha=0.28, lw=0.6)

    # Panel (b): Strictly negative gap coefficients c_n (log |c_n|) and ratio |c_n/c_{n-1}|
    ax2.plot(n_c, np.abs(c_vals), color="#1f4e79", lw=1.8, marker="o", ms=5, label=r"$|c_n|$ (all $c_n<0$ for $n\geq 4$)")
    ax2.scatter([3], [abs(c_vals[1])], color="#b84a14", s=46, zorder=6, label=r"$c_3 = +1/3$ (sole positive term)")
    ax2.set_yscale("log")
    ax2.set_xticks(n_c)
    ax2.set_xlabel(r"Order $n$", fontsize=9)
    ax2.set_ylabel(r"Magnitude $|c_n|$ (log scale)", fontsize=9)
    ax2.set_title(r"(b) Geometric growth of $|c_n|$ ($n=2,\dots,10$)", fontsize=9.5, pad=6)
    ax2.grid(True, which="both", alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_gap_recurrence.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
