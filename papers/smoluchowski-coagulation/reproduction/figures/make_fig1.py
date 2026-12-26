"""Generate Figure 1: Smoluchowski oligomer peak ceilings and 3/2 polydispersity law."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10.5,
        "axes.labelsize": 11,
        "axes.titlesize": 11.5,
        "legend.fontsize": 9.5,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.3), dpi=300)

    tau = np.linspace(0.0, 4.0, 500)
    colors = ["#1b4f72", "#b03a2e", "#1e8449", "#7d3c98"]
    labels = [
        r"$n=1$ (monomer)",
        r"$n=2$ (dimer, peak $4/27$ at $\tau=1/2$)",
        r"$n=3$ (trimer, peak $1/16$ at $\tau=1$)",
        r"$n=4$ (tetramer, peak $108/3125$ at $\tau=3/2$)",
    ]

    for n, col, lab in zip([1, 2, 3, 4], colors, labels):
        fn = (tau ** (n - 1)) / ((1.0 + tau) ** (n + 1))
        ax1.plot(tau, fn, color=col, linewidth=2.1, label=lab)
        if n >= 2:
            t_star = 0.5 * (n - 1)
            f_star = (t_star ** (n - 1)) / ((1.0 + t_star) ** (n + 1))
            ax1.scatter([t_star], [f_star], color=col, s=38, zorder=5)
            ax1.vlines(t_star, 0.0, f_star, color=col, linestyle="--", linewidth=1.0, alpha=0.65)

    ax1.set_xlim(0.0, 4.0)
    ax1.set_ylim(0.0, 0.35)
    ax1.set_xlabel(r"Dimensionless time $\tau = \frac{1}{2} k N_0 t$")
    ax1.set_ylabel(r"Cluster fraction $f_n(\tau) = c_n(\tau)/N_0$")
    ax1.set_title(r"(a) Exact oligomer peak ceilings ($\tau > 0$ hierarchy)")
    ax1.legend(loc="upper right", frameon=False)
    ax1.grid(True, linestyle=":", alpha=0.35)

    tau2 = np.linspace(0.0, 6.0, 500)
    pdi = 2.0 - 1.0 / (1.0 + tau2)
    nz_nw = 1.5 - 1.0 / (2.0 * (1.0 + 2.0 * tau2) ** 2)

    ax2.plot(tau2, pdi, color="#1b4f72", linewidth=2.1, label=r"$\mathrm{PDI}(\tau) = 2 - \frac{1}{1+\tau}$")
    ax2.plot(tau2, nz_nw, color="#b03a2e", linewidth=2.1, label=r"$n_Z/n_W = \frac{3}{2} - \frac{1}{2(1+2\tau)^2}$")
    ax2.axhline(2.0, color="#1b4f72", linestyle="--", linewidth=1.0, alpha=0.6)
    ax2.axhline(1.5, color="#b03a2e", linestyle="--", linewidth=1.0, alpha=0.6)
    ax2.text(5.85, 2.02, r"asymptote $2$", color="#1b4f72", ha="right", va="bottom", fontsize=9.5)
    ax2.text(5.85, 1.52, r"asymptote $3/2$", color="#b03a2e", ha="right", va="bottom", fontsize=9.5)

    ax2.set_xlim(0.0, 6.0)
    ax2.set_ylim(0.95, 2.15)
    ax2.set_xlabel(r"Dimensionless time $\tau = \frac{1}{2} k N_0 t$")
    ax2.set_ylabel("Polydispersity ratio")
    ax2.set_title(r"(b) Constant-numerator $3/2$ law and $\mathrm{PDI}$")
    ax2.legend(loc="lower right", frameon=False)
    ax2.grid(True, linestyle=":", alpha=0.35)

    plt.tight_layout(w_pad=2.2)
    os.makedirs("figures", exist_ok=True)
    fig.savefig("figures/fig1_smoluchowski_coagulation.pdf", bbox_inches="tight")
    fig.savefig("figures/fig1_smoluchowski_coagulation.png", bbox_inches="tight")
    plt.close(fig)
    print("Generated figures/fig1_smoluchowski_coagulation.pdf and .png")


if __name__ == "__main__":
    main()
