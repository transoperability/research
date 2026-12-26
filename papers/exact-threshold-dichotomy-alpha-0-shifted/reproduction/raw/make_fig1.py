"""Generate publication Figure 1 for the exact threshold dichotomy alpha* = 0.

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
    ms_a = np.linspace(2.0, 220.0, 320)
    A_vals = np.empty_like(ms_a)
    asym_vals = np.empty_like(ms_a)
    pref = 0.5 * np.exp(-0.5)
    for i, m in enumerate(ms_a):
        c, cp = c_and_cprime(m)
        A_vals[i] = (m * m * cp) / (c - m * cp)
        asym_vals[i] = pref * (m * m) * np.exp(-np.sqrt(m))

    ms_b = np.linspace(2.0, 220.0, 320)
    c_vals = np.array([c_and_cprime(m)[0] for m in ms_b])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.35), dpi=300)
    fig.subplots_adjust(left=0.075, right=0.985, top=0.84, bottom=0.20, wspace=0.25)

    # Panel (a): Critical curve A(m) vs exact asymptotic (e^{-1/2}/2) m^2 exp(-sqrt(m))
    ax1.semilogy(ms_a, A_vals, color="#1F4E79", linewidth=1.5, label=r"$A(m) = \frac{m^2 c'(m)}{c(m)-mc'(m)}$")
    ax1.semilogy(ms_a, asym_vals, color="#C0392B", linewidth=1.1, linestyle="--", label=r"$\frac{e^{-1/2}}{2} m^2 e^{-\sqrt{m}}$")
    ax1.axhline(1.0, color="#64748B", linewidth=0.7, linestyle=":")
    c36, cp36 = c_and_cprime(36.0)
    ax1.scatter([36.0], [cp36 * 36.0**2 / (c36 - 36.0 * cp36)], color="#1F4E79", s=16, zorder=5)
    ax1.set_title(r"(a) Critical curve $A(m) \to 0^+$", fontsize=7.8, fontweight="bold", pad=5)
    ax1.set_xlabel(r"Parameter $m$", fontsize=7.0)
    ax1.set_ylabel(r"Critical shift $\alpha = A(m)$", fontsize=7.0)
    ax1.set_xlim(2, 220)
    ax1.set_ylim(2e-3, 15)
    ax1.tick_params(labelsize=6.5)
    ax1.grid(True, which="major", alpha=0.25, linewidth=0.5)
    ax1.legend(fontsize=5.8, frameon=False, loc="upper right")

    # Panel (b): Dichotomy d_alpha(m) - 1
    curves = [
        (1.0, "#C0392B", "-", r"$\alpha = 1$ (peak $m \approx 36$)"),
        (0.5, "#D97706", "-", r"$\alpha = 0.5$ (peak $m \approx 57$)"),
        (0.1, "#7C3AED", "-", r"$\alpha = 0.1$ (peak $m \approx 110$)"),
        (0.0, "#1F4E79", "--", r"$\alpha = 0$ (strictly $\uparrow$)"),
        (-0.2, "#0F766E", "-.", r"$\alpha = -0.2$ (strictly $\uparrow$)"),
    ]
    for alpha, color, ls, lbl in curves:
        d_minus_1 = (1.0 + alpha / ms_b) * c_vals - 1.0
        ax2.plot(ms_b, d_minus_1, color=color, linestyle=ls, linewidth=1.25, label=lbl)
    ax2.axhline(0.0, color="#111827", linewidth=0.7, linestyle=":")
    ax2.set_title(r"(b) Threshold dichotomy at $\alpha^* = 0$", fontsize=7.8, fontweight="bold", pad=5)
    ax2.set_xlabel(r"Parameter $m$", fontsize=7.0)
    ax2.set_ylabel(r"$d_\alpha(m) - 1$", fontsize=7.0)
    ax2.set_xlim(2, 220)
    ax2.set_ylim(-0.08, 0.030)
    ax2.tick_params(labelsize=6.5)
    ax2.grid(True, alpha=0.25, linewidth=0.5)
    ax2.legend(fontsize=5.5, frameon=False, loc="lower right", ncol=1)

    out_path = Path(__file__).resolve().parent / "fig1_alpha_threshold_dichotomy.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"SAVED_FIG={out_path}")


if __name__ == "__main__":
    main()
