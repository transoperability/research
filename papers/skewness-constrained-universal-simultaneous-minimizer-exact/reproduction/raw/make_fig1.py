#!/usr/bin/env python3
"""Generate Figure 1 (vector PDF) for SELF-24961794-H85."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def dual_coeffs(a, b, phi_a, phi_b):
    a3 = (phi_b - phi_a) / (4.0 * (a + b))
    a2 = (a * phi_b + b * phi_a) / (2.0 * (a + b))
    return a2, a3

def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = Path(out_dir) / "fig1_skew_cone_minimizer.pdf"

    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 8.0,
        "axes.labelsize": 8.3,
        "axes.titlesize": 8.4,
        "xtick.labelsize": 7.4,
        "ytick.labelsize": 7.4,
        "legend.fontsize": 6.6,
        "axes.linewidth": 0.7,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.52), dpi=300)
    plt.subplots_adjust(wspace=0.27, left=0.075, right=0.985, top=0.86, bottom=0.19)

    a, b = 0.25, 2.0
    t_neg = np.linspace(-0.5, 0.0, 200)
    t_pos = np.linspace(0.0, 2.5, 450)

    # Panel (a): g(u) = u^4 in G_conv2 (strictly nonnegative everywhere)
    phi4 = lambda x: 6.0 * x**2  # 2/x^2 * int_0^x 12 u^3 du = 6 x^2
    a2, a3 = dual_coeffs(a, b, phi4(a), phi4(b))
    a1 = 4.0 * b**3 - 2.0 * a2 * b - 3.0 * a3 * b**2
    b1 = 4.0 * a**3 - 2.0 * a2 * a + 3.0 * a3 * a**2
    hn4 = np.abs(t_neg)**4 - (b1 * (-t_neg) + a2 * t_neg**2 - a3 * (-t_neg)**3)
    hp4 = np.abs(t_pos)**4 - (a1 * t_pos + a2 * t_pos**2 + a3 * t_pos**3)

    ax1.plot(t_neg, hn4, color="#1d4ed8", lw=1.3, label=r"$h_-(|t|)$ on $[-\frac{1}{2}, 0]$")
    ax1.plot(t_pos, hp4, color="#b45309", lw=1.3, label=r"$h_+(t)$ on $[0, \frac{5}{2}]$")
    ax1.axhline(0.0, color="#64748b", lw=0.75, ls="--")
    ax1.scatter([-a, 0.0, b], [0.0, 0.0, 0.0], color="#15803d", s=22, zorder=5, label=r"Contact $\{-\frac{1}{4}, 0, 2\}$")
    ax1.set_xlim(-0.55, 2.55)
    ax1.set_ylim(-0.6, 12.0)
    ax1.set_xlabel(r"Support coordinate $t$")
    ax1.set_ylabel(r"Dual gap $h(t) = g(|t|) - \psi(t)$")
    ax1.set_title(r"(a) $g(u)=u^4 \in \mathcal{G}_{\mathrm{conv2}}$ ($h \geq 0$ everywhere)")
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cbd5e1", borderpad=0.35)
    ax1.grid(True, linestyle=":", linewidth=0.45, color="#cbd5e1")

    # Panel (b): g(u) = u^3 - 0.1 u^4 in G_inc \ G_conv2 (dips strictly negative!)
    c = 0.1
    g_ce = lambda u: u**3 - c * u**4
    gp_ce = lambda u: 3.0 * u**2 - 4.0 * c * u**3
    # Phi_g(x) = 2/x^2 * int_0^x u(6u - 12 c u^2) du = 4x - 6 c x^2
    phi_ce = lambda x: 4.0 * x - 6.0 * c * x**2
    a2c, a3c = dual_coeffs(a, b, phi_ce(a), phi_ce(b))
    a1c = gp_ce(b) - 2.0 * a2c * b - 3.0 * a3c * b**2
    b1c = gp_ce(a) - 2.0 * a2c * a + 3.0 * a3c * a**2
    hnc = g_ce(-t_neg) - (b1c * (-t_neg) + a2c * t_neg**2 - a3c * (-t_neg)**3)
    hpc = g_ce(t_pos) - (a1c * t_pos + a2c * t_pos**2 + a3c * t_pos**3)

    ax2.plot(t_neg, hnc, color="#1d4ed8", lw=1.3, label=r"$h_-(|t|)$")
    ax2.plot(t_pos, hpc, color="#b45309", lw=1.3, label=r"$h_+(t)$")
    ax2.fill_between(t_pos, hpc, 0.0, where=(hpc < 0.0), color="#fecaca", alpha=0.85, label=r"$h_+(t) < 0$ violation")
    ax2.axhline(0.0, color="#64748b", lw=0.75, ls="--")
    ax2.scatter([-a, 0.0, b], [0.0, 0.0, 0.0], color="#b91c1c", s=22, zorder=5, label=r"Contact $\{-\frac{1}{4}, 0, 2\}$")
    ax2.set_xlim(-0.55, 2.55)
    ax2.set_ylim(-0.07, 0.14)
    ax2.set_xlabel(r"Support coordinate $t$")
    ax2.set_ylabel(r"Dual gap $h(t) = g(|t|) - \psi(t)$")
    ax2.set_title(r"(b) $g(u)=u^3-\frac{1}{10}u^4 \in \mathcal{G}_{\mathrm{inc}}\!\setminus\!\mathcal{G}_{\mathrm{conv2}}$")
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cbd5e1", borderpad=0.35)
    ax2.grid(True, linestyle=":", linewidth=0.45, color="#cbd5e1")

    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"Saved {out_pdf} ({Path(out_pdf).stat().st_size} bytes)")

if __name__ == "__main__":
    main()
