"""Generate Figure 1 showing (a) h(u) on [0.05, 0.85] with unique zero
u_* ~ 0.645500 and (b) rapid convergence of c_n / (-u_*^{-(n-1)}) -> 1.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def h_func(u):
    return (-2.0 / u) * np.log1p(-u) - 1.0 / (1.0 - u) - u / (1.0 + u)


def main():
    u_star = 0.6455004670633846
    us = np.linspace(0.05, 0.82, 300)
    hs = h_func(us)

    # Exact values from pure-Fraction recurrence through n = 20
    n_vals = np.arange(4, 21)
    c_vals = np.array([
        -3.50000000, -3.62222222, -8.72222222, -11.64312169, -21.27037037,
        -31.04352734, -51.27055556, -77.50618620, -123.24205761, -188.99038152,
        -295.94083333, -456.52483307, -710.39411523, -1098.58333223, -1705.05612510,
        -2639.49428945, -4092.20877185,
    ])
    asym = -(u_star ** (-(n_vals - 1)))
    ratios = c_vals / asym
    even_mask = (n_vals % 2 == 0)
    odd_mask = ~even_mask

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): h(u) strictly decreasing with unique zero u_*
    ax1.axhline(0.0, color="#666666", lw=0.8, ls=":")
    ax1.plot(us, hs, color="#1f4e79", lw=2.0, label=r"$h(u)$")
    ax1.scatter([u_star], [0.0], color="#b84a14", s=34, zorder=6)
    ax1.annotate(r"$u_* \approx 0.645500$", xy=(u_star, 0.0), xytext=(0.30, -0.85),
                 fontsize=7.2, color="#b84a14", arrowprops=dict(arrowstyle="->", lw=0.8, color="#b84a14"))
    ax1.set_xlim(0.04, 0.84)
    ax1.set_ylim(-2.0, 1.12)
    ax1.set_xlabel(r"Expansion variable $u = m_0^{-1/2}$", fontsize=9)
    ax1.set_ylabel(r"$h(u)$", fontsize=9)
    ax1.set_title(r"(a) Strict decrease & unique zero $u_* \in (0,1)$", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="lower left", fontsize=7.2, frameon=True, framealpha=0.92)

    # Panel (b): Convergence of c_n / (-u_*^{-(n-1)}) -> 1
    ax2.axhline(1.0, color="#b84a14", lw=1.3, ls="--", label=r"Dominant-pole limit $1$")
    ax2.plot(n_vals[even_mask], ratios[even_mask], color="#1f4e79", lw=1.5, marker="o", ms=4.5, label=r"Even $n$")
    ax2.plot(n_vals[odd_mask], ratios[odd_mask], color="#5c8ab8", lw=1.5, marker="s", ms=4.2, ls="-", label=r"Odd $n$")
    ax2.set_xlim(3.5, 20.5)
    ax2.set_ylim(0.60, 1.03)
    ax2.set_xlabel(r"Order $n$", fontsize=9)
    ax2.set_ylabel(r"Ratio $c_n / (-u_*^{-(n-1)})$", fontsize=9)
    ax2.set_title(r"(b) Convergence to $c_n \sim -u_*^{-(n-1)}$", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="lower right", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_dominant_zero.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
