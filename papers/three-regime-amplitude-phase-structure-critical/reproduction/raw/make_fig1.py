"""Generate publication Figure 1 for the three-regime phase structure of g_beta(m).

Uses only pathlib.Path, numpy, and matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def solve_theta(m):
    lo, hi = 1e-12, 1.0 - 1e-12
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        val = m * mid * mid + ((1.0 - mid) ** m) * (1.0 + m * mid) - 1.0
        if val < 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def c_and_cprime(m):
    th = solve_theta(m)
    q = (1.0 - th) ** m
    u = m * th
    F_th = m * th * (2.0 - (m + 1.0) * ((1.0 - th) ** (m - 1.0)))
    F_m = th * th + q * ((1.0 + u) * np.log(1.0 - th) + th)
    dth_dm = -F_m / F_th
    c = m * th * th
    cp = th * th + 2.0 * m * th * dth_dm
    return c, cp


def main():
    ms_a = np.linspace(3.0, 50.0, 320)
    B_vals = np.empty_like(ms_a)
    Bd_vals = np.empty_like(ms_a)
    for i, m in enumerate(ms_a):
        c, cp = c_and_cprime(m)
        sm = np.sqrt(m)
        psi = np.exp(-sm)
        psip = -0.5 / sm * psi
        B_vals[i] = (1.0 - c) / (c * psi)
        Bd_vals[i] = -cp / (psip * c + psi * cp)

    ms_b = np.linspace(4.0, 60.0, 320)
    c_vals = np.array([c_and_cprime(m)[0] for m in ms_b])
    psi_b = np.exp(-np.sqrt(ms_b))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.35), dpi=300)
    fig.subplots_adjust(left=0.075, right=0.985, top=0.84, bottom=0.20, wspace=0.25)

    # Panel (a): B(m) vs Bd(m) showing separated minima beta_mono* < beta_over*
    ax1.plot(ms_a, B_vals, color="#C0392B", linewidth=1.45, label=r"$B(m)$ (overshoot, min $\approx 3.108$)")
    ax1.plot(ms_a, Bd_vals, color="#1F4E79", linewidth=1.45, label=r"$B_d(m)$ (monotonicity, min $\approx 2.954$)")
    ax1.axhspan(2.9535, 3.1077, color="#D97706", alpha=0.18, label=r"Regime II gap $(\beta_{\mathrm{mono}}^*, \beta_{\mathrm{over}}^*)$")
    ax1.set_title(r"(a) Separated thresholds $\beta_{\mathrm{mono}}^* < \beta_{\mathrm{over}}^*$", fontsize=7.8, fontweight="bold", pad=5)
    ax1.set_xlabel(r"Parameter $m$", fontsize=7.0)
    ax1.set_ylabel(r"Amplitude $\beta$", fontsize=7.0)
    ax1.set_xlim(3, 50)
    ax1.set_ylim(2.7, 5.2)
    ax1.tick_params(labelsize=6.5)
    ax1.grid(True, alpha=0.25, linewidth=0.5)
    ax1.legend(fontsize=5.4, frameon=False, loc="upper right")

    # Panel (b): Three regimes of g_beta(m) - 1
    curves = [
        (3.5, "#C0392B", "-", r"$\beta = 3.5$ (Regime III: overshoot $>1$)"),
        (3.0, "#D97706", "-", r"$\beta = 3.0$ (Regime II: dip, all $<1$)"),
        (2.9, "#1F4E79", "--", r"$\beta = 2.9$ (Regime I: strictly $\uparrow$)"),
    ]
    for beta, color, ls, lbl in curves:
        g_minus_1 = (1.0 + beta * psi_b) * c_vals - 1.0
        ax2.plot(ms_b, g_minus_1, color=color, linestyle=ls, linewidth=1.35, label=lbl)
    ax2.axhline(0.0, color="#111827", linewidth=0.7, linestyle=":")
    ax2.set_title(r"(b) Three-regime behavior of $g_\beta(m) - 1$", fontsize=7.8, fontweight="bold", pad=5)
    ax2.set_xlabel(r"Parameter $m$", fontsize=7.0)
    ax2.set_ylabel(r"$g_\beta(m) - 1$", fontsize=7.0)
    ax2.set_xlim(4, 60)
    ax2.set_ylim(-0.015, 0.022)
    ax2.tick_params(labelsize=6.5)
    ax2.grid(True, alpha=0.25, linewidth=0.5)
    ax2.legend(fontsize=5.4, frameon=False, loc="upper right")

    out_path = Path(__file__).resolve().parent / "fig1_three_regime_threshold.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"SAVED_FIG={out_path}")


if __name__ == "__main__":
    main()
