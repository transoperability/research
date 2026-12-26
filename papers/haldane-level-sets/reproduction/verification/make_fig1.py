#!/usr/bin/env python3
"""Generate Figure 1: Haldane 1:1 SOS ceiling, general-t level-set roots, and realizability boundary."""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9,
        "axes.titlesize": 9.5,
        "axes.labelsize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 7.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.5), constrained_layout=True)

    # Panel (a): Haldane curve u(x; 1/q^2) for q = 6/5 and level-set root pairs at t=1/2, t=3/4
    ax = axes[0]
    q = 1.2
    x = np.logspace(-1.2, 1.3, 400)
    u = (q**2 * x) / (q**2 + q**2 * x + x**2)
    umax = q / (q + 2.0)
    ax.semilogx(x, u, color="#1f4e79", lw=1.9, label=r"$u(x; 1/q^2)$, $q=6/5$")
    ax.axhline(umax, color="#444444", lw=0.9, ls="--", label=r"$u_{\max} = \frac{q}{q+2} = \frac{3}{8}$")
    ax.axhline(0.5 * umax, color="#c00000", lw=1.0, ls=":")
    ax.scatter([6.0/25.0, 6.0], [0.5*umax, 0.5*umax], color="#c00000", s=26, zorder=5,
               label=r"$t=\frac{1}{2}$: $x_-=\frac{6}{25},\; x_+=6$")
    ax.scatter([q], [umax], color="#1f4e79", s=28, zorder=5)
    ax.set_title(r"(a) Level-Set Roots $x_\pm(t) = q\rho^{\pm 1}$")
    ax.set_xlabel(r"Reduced substrate $x = s/K_m$ (log)")
    ax.set_ylabel(r"Dimensionless rate $u$")
    ax.set_ylim(0, 0.44)
    ax.legend(frameon=False, loc="lower center")

    # Panel (b): Half-height (t = 1/2) rational inversion q(rho) and 7 + 4*sqrt(3) threshold
    ax = axes[1]
    rho = np.linspace(1.01, 6.0, 400)
    q_half = rho + 1.0 / rho - 4.0
    rho_crit = 2.0 + np.sqrt(3.0)
    ax.plot(rho, q_half, color="#1f4e79", lw=1.9, label=r"$q(\rho) = \rho + \rho^{-1} - 4$")
    ax.axhline(0.0, color="#222222", lw=0.8)
    ax.axvline(rho_crit, color="#c00000", lw=1.0, ls="--",
               label=r"$\rho_{\mathrm{crit}} = 2+\sqrt{3}$ ($R_{1/2} \approx 13.93$)")
    ax.fill_between(rho[rho <= rho_crit], -2.2, 0.0, color="#f4cccc", alpha=0.5, label=r"Unrealizable ($q \leq 0$)")
    ax.scatter([4.0, 5.0], [0.25, 1.2], color="#1f4e79", s=26, zorder=5)
    ax.set_title(r"(b) Half-Height Inversion ($t = 1/2$)")
    ax.set_xlabel(r"Root half-ratio $\rho = \sqrt{R_{1/2}}$")
    ax.set_ylabel(r"$q = \sqrt{K_{si}/K_m}$")
    ax.set_xlim(1.0, 6.0)
    ax.set_ylim(-2.1, 2.3)
    ax.legend(frameon=False, loc="upper left")

    # Panel (c): General-t realizability boundary t*(rho + 1/rho) > 2
    ax = axes[2]
    rho_g = np.linspace(1.01, 5.5, 400)
    t_bound = 2.0 / (rho_g + 1.0 / rho_g)
    ax.plot(rho_g, t_bound, color="#c00000", lw=1.9, label=r"$t_{\min}(\rho) = \frac{2}{\rho + \rho^{-1}}$")
    ax.fill_between(rho_g, t_bound, 1.0, color="#d9ead3", alpha=0.6, label=r"Realizable ($q > 0$)")
    ax.fill_between(rho_g, 0.0, t_bound, color="#f4cccc", alpha=0.45, label=r"Forbidden ($q \leq 0$)")
    ax.axhline(0.5, color="#444444", lw=0.8, ls=":")
    ax.scatter([rho_crit], [0.5], color="#c00000", s=28, zorder=5)
    ax.set_title(r"(c) General-$t$ Realizability Cone")
    ax.set_xlabel(r"Root half-ratio $\rho = \sqrt{x_+/x_-}$")
    ax.set_ylabel(r"Relative height $t$")
    ax.set_xlim(1.0, 5.5)
    ax.set_ylim(0.0, 1.0)
    ax.legend(frameon=False, loc="upper right")

    out_path = "fig1_haldane_levelset_roots_and_threshold.pdf"
    fig.savefig(out_path, bbox_inches="tight", dpi=300)
    print(f"SAVED {out_path}")


if __name__ == "__main__":
    main()
