"""Generate publication-quality vector PDF figures for the spanned-lines paper."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.0,
    "axes.titlesize": 9.5,
    "axes.labelsize": 9.0,
    "xtick.labelsize": 8.0,
    "ytick.labelsize": 8.0,
    "legend.fontsize": 7.4,
    "axes.linewidth": 0.7,
    "grid.linewidth": 0.4,
    "grid.alpha": 0.35,
})

OUT = Path(__file__).resolve().parent


def varlat_integral(p: float, R: float, ngrid: int = 4000) -> float:
    th = np.linspace(0.0, math.pi / 2.0, ngrid + 1)
    arg = np.maximum(0.0, R * R - (math.pi * np.sin(th) / p) ** 2)
    val = 1.0 / (R + np.sqrt(arg))
    return float(np.trapezoid(val, th) if hasattr(np, "trapezoid") else np.trapz(val, th))


def solve_R(p: float) -> float:
    target = 1.0 - p
    lo = math.pi / p * (1.0 + 1e-9)
    hi = 20.0
    if varlat_integral(p, lo) < target:
        return lo
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if varlat_integral(p, mid) > target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def make_fig1() -> None:
    ps = np.linspace(0.70, 0.80, 121)
    Rs = np.array([solve_R(float(p)) for p in ps])
    pip = math.pi / ps

    best_idx = int(np.argmin(Rs))
    p_star = float(ps[best_idx])
    R_star = float(Rs[best_idx])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.75), constrained_layout=True)

    # Panel (a): R(p) vs pi/p
    ax1.plot(ps, Rs, color="#1f4e79", lw=1.6, label=r"$R(p)$ (variable latitudes)")
    ax1.plot(ps, pip, color="#8c8c8c", lw=1.1, ls="--", label=r"Constraint $R > \pi / p$")
    ax1.scatter([p_star], [R_star], color="#b22222", s=26, zorder=5,
                label=rf"$R^* \approx {R_star:.4f}$ at $p \approx {p_star:.4f}$")
    ax1.scatter([0.75], [13.0 * math.pi / 9.0], color="#2a7f62", s=24, marker="s", zorder=5,
                label=rf"Uniform rows: $13\pi/9 \approx 4.538$")
    ax1.set_xlabel(r"Polar-band fraction $p$")
    ax1.set_ylabel(r"Asymptotic factor $R$")
    ax1.set_title(r"(a) Optimisation of $R(p)$ for $d=3,\, j=1$")
    ax1.set_xlim(0.70, 0.80)
    ax1.set_ylim(3.90, 4.75)
    ax1.grid(True)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")

    # Panel (b): finite-n convergence from exact verified values
    n_unif = np.array([100, 200, 400, 800])
    v_unif = np.array([4.5340, 4.5224, 4.5299, 4.5338])
    n_var = np.array([200, 400, 800, 1600])
    v_var = np.array([4.1497, 4.1499, 4.1500, 4.1500])
    n_ctrl = np.array([200, 400])
    v_ctrl = np.array([5.2336, 5.2354])

    ax2.axhline(13.0 * math.pi / 9.0, color="#2a7f62", lw=0.9, ls=":")
    ax2.axhline(4.15, color="#1f4e79", lw=0.9, ls=":")
    ax2.plot(n_ctrl, v_ctrl, "o--", color="#9b6b00", lw=1.2, ms=4.2,
             label=r"Even $n_A$ control (no stagger)")
    ax2.plot(n_unif, v_unif, "s-", color="#2a7f62", lw=1.4, ms=4.2,
             label=r"Uniform staggered ($p=3/4$, odd $n_A$)")
    ax2.plot(n_var, v_var, "^-", color="#1f4e79", lw=1.4, ms=4.5,
             label=r"Variable latitudes ($p=0.76,\, R=4.15$)")
    ax2.set_xscale("log", base=2)
    ax2.set_xticks([100, 200, 400, 800, 1600])
    ax2.get_xaxis().set_major_formatter(FormatStrFormatter("%d"))
    ax2.set_xlabel(r"Number of points $n$")
    ax2.set_ylabel(r"$n \sin \varphi^*$")
    ax2.set_title(r"(b) Finite-$n$ cluster covering factor")
    ax2.set_ylim(4.00, 5.45)
    ax2.grid(True)
    ax2.legend(loc="center right", frameon=True, framealpha=0.92, edgecolor="#cccccc")

    fig.savefig(OUT / "fig1_variable_latitudes.pdf")
    plt.close(fig)


def make_fig2() -> None:
    ks = np.arange(2, 13)
    eps = ks % 2
    rad_ratio = np.sqrt((2.0 * ks - eps) / (4.0 * ks))
    env = np.exp(1.0 / ks) / math.sqrt(2.0)
    sup_j = np.sqrt((2.0 * ks - eps) / (4.0 * ks)) * np.exp(1.0 / ks)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.75), constrained_layout=True)

    # Panel (a): covering radius ratio
    ax1.axhline(1.0 / math.sqrt(2.0), color="#8c8c8c", lw=1.0, ls="--",
                label=r"$1/\sqrt{2} \approx 0.7071$ (even $k$)")
    ax1.plot(ks, rad_ratio, "o-", color="#1f4e79", lw=1.5, ms=4.5,
             label=r"$r_{\mathrm{BCC}} / r_{\mathbb{Z}^k} = \sqrt{(2k-\varepsilon)/(4k)}$")
    ax1.set_xlabel(r"Codimension $k = d - j$")
    ax1.set_ylabel(r"Covering radius ratio")
    ax1.set_title(" (a) BCC vs. cubic covering radius")
    ax1.set_xticks(ks)
    ax1.set_ylim(0.625, 0.73)
    ax1.grid(True)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#cccccc")

    # Panel (b): U_BCC / U ratio
    ax2.axhline(1.0, color="#b22222", lw=1.0, ls="--", label=r"Break-even ratio $1.000$")
    ax2.plot(ks, env, "s--", color="#8c8c8c", lw=1.1, ms=3.8,
             label=r"Upper envelope $e^{1/k}/\sqrt{2}$")
    ax2.plot(ks, sup_j, "o-", color="#2a7f62", lw=1.5, ms=4.5,
             label=r"$\sup_{j\geq 1} U^{\mathrm{BCC}}_{k+j,j} / U_{k+j,j}$")
    ax2.annotate("no gain\n($k=2$)", xy=(2, sup_j[0]), xytext=(2.8, 1.12),
                 fontsize=7.0, color="#b22222",
                 arrowprops=dict(arrowstyle="->", color="#b22222", lw=0.7))
    ax2.annotate("worst $k\\geq 3$:\n0.9079 ($k=4$)", xy=(4, sup_j[2]), xytext=(5.3, 0.915),
                 fontsize=7.0, color="#1f4e79",
                 arrowprops=dict(arrowstyle="->", color="#1f4e79", lw=0.7))
    ax2.set_xlabel(r"Codimension $k = d - j$")
    ax2.set_ylabel(r"Asymptotic constant ratio")
    ax2.set_title("(b) Ratio to Appendix D cubic grid")
    ax2.set_xticks(ks)
    ax2.set_ylim(0.73, 1.21)
    ax2.grid(True)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, edgecolor="#cccccc")

    fig.savefig(OUT / "fig2_bcc_ratio.pdf")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print("Generated fig1_variable_latitudes.pdf and fig2_bcc_ratio.pdf")
