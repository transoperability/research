#!/usr/bin/env python3
"""Generate publication-quality 2-panel figure for conditional 7/2 scaling paper.

Shipped in raw/ for reproducibility; not invoked by the read-only verifier.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.35), constrained_layout=True)

    # Panel (a): Normalized torque vs length scale s (log-log)
    s = np.linspace(1.0, 6.5, 400)
    tau_g = s ** 4               # A = 1
    tau_peak = 4.0 * (s ** 3)    # P = 4
    tau_cont = s ** 3.5          # B = C = x = 1
    tau_legacy = s ** 2          # unjustified area-only assumption

    ax1.loglog(s, tau_g, color="#1f2937", lw=2.0, label=r"Gravity demand $\tau_g = s^4$")
    ax1.loglog(s, tau_peak, color="#b91c1c", lw=1.8, ls="-.", label=r"Peak shear limit $4s^3$")
    ax1.loglog(s, tau_cont, color="#1d4ed8", lw=2.0, label=r"Conditional $\tau_{\mathrm{cont}} = s^{7/2}$")
    ax1.loglog(s, tau_legacy, color="#6b7280", lw=1.5, ls="--", label=r"Unjustified $s^2$ law")

    # Shade peak-infeasible region s > 4
    ax1.axvspan(4.0, 6.5, color="#fee2e2", alpha=0.55, zorder=0)
    ax1.text(4.18, 2.2, "Peak\ninfeasible\n($s>4$)", fontsize=7.2, color="#991b1b", va="bottom")

    # Highlight worked case s = 4
    ax1.scatter([4.0], [256.0], color="#1f2937", s=34, zorder=5)
    ax1.scatter([4.0], [128.0], color="#1d4ed8", s=34, zorder=5)
    ax1.scatter([4.0], [16.0], color="#6b7280", s=28, zorder=5)
    ax1.annotate(r"$s=4$: $\tau_{\mathrm{cont}}=128$", xy=(4.0, 128.0),
                 xytext=(1.75, 420.0), fontsize=7.4, color="#1d4ed8",
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.8))

    ax1.set_xlim(1.0, 6.5)
    ax1.set_ylim(0.8, 2500.0)
    ax1.set_xticks([1, 2, 3, 4, 6])
    ax1.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
    ax1.set_xlabel(r"Length scale factor $s$")
    ax1.set_ylabel(r"Normalized torque ($A=B=C=1, x=1$)")
    ax1.set_title("(a) Scaling laws and peak feasibility")
    ax1.grid(True, which="both", alpha=0.25, lw=0.6)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#d1d5db")

    # Panel (b): Allowed duty cycle vs cooling factor x
    x = np.linspace(1.0, 6.0, 400)
    d_s1 = np.minimum(1.0, (1.0 / 1.0) * x)
    d_s2 = np.minimum(1.0, (1.0 / 2.0) * x)
    d_s4 = np.minimum(1.0, (1.0 / 4.0) * x)
    d_legacy = np.full_like(x, 1.0 / 256.0)

    ax2.plot(x, d_s1, color="#0f766e", lw=1.9, ls="-", label=r"$s=1$ ($\beta=1$)")
    ax2.plot(x, d_s2, color="#d97706", lw=1.9, ls="-", label=r"$s=2$ ($\beta=1/2$)")
    ax2.plot(x, d_s4, color="#1d4ed8", lw=2.1, ls="-", label=r"$s=4$ ($\beta=1/4$)")
    ax2.plot(x, d_legacy, color="#6b7280", lw=1.5, ls="--", label=r"$s=4$ unjustified ($1/256$)")

    ax2.scatter([1.0, 4.0], [0.25, 1.0], color="#1d4ed8", s=34, zorder=5)
    ax2.annotate(r"$\delta_{\max}=1/4$", xy=(1.0, 0.25), xytext=(1.35, 0.14),
                 fontsize=7.6, color="#1d4ed8",
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.8))
    ax2.annotate(r"Full duty ($x=4$)", xy=(4.0, 1.0), xytext=(3.05, 0.72),
                 fontsize=7.6, color="#1d4ed8",
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.8))

    ax2.set_xlim(1.0, 6.0)
    ax2.set_ylim(-0.03, 1.08)
    ax2.set_xlabel(r"Cooling multiplier $x \geq 1$")
    ax2.set_ylabel(r"Allowed duty cycle $\delta_{\max}(s,x)$")
    ax2.set_title("(b) Duty cycle and cooling saturation")
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="center right", bbox_to_anchor=(0.99, 0.42),
               frameon=True, framealpha=0.92, edgecolor="#d1d5db")

    from pathlib import Path
    fig_dir = Path(__file__).resolve().parent.parent / "figures"
    out_pdf = fig_dir / "scaling_and_duty.pdf"
    out_png = fig_dir / "scaling_and_duty.png"
    fig.savefig(out_pdf, dpi=300)
    fig.savefig(out_png, dpi=300)
    print(f"Wrote {out_pdf} and {out_png}")


if __name__ == "__main__":
    main()
