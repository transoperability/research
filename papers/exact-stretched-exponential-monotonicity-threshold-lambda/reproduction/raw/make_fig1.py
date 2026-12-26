"""Generate publication Figure 1 for the exact stretched-exponential threshold lambda* = e^(-1/2).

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
    eih = np.exp(-0.5)
    ms_a = np.linspace(5.0, 260.0, 320)
    L_vals = np.empty_like(ms_a)
    asym_vals = np.empty_like(ms_a)
    for i, m in enumerate(ms_a):
        c, cp = c_and_cprime(m)
        sm = np.sqrt(m)
        phi = sm * np.exp(-sm)
        phip = ((1.0 - sm) / (2.0 * sm)) * np.exp(-sm)
        L_vals[i] = -cp / (phip * c + phi * cp)
        asym_vals[i] = eih * (1.0 + 2.0 / (3.0 * sm))

    ms_b = np.linspace(2.0, 120.0, 300)
    c_vals = np.array([c_and_cprime(m)[0] for m in ms_b])
    sm_b = np.sqrt(ms_b)
    phi_b = sm_b * np.exp(-sm_b)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.35), dpi=300)
    fig.subplots_adjust(left=0.075, right=0.985, top=0.84, bottom=0.20, wspace=0.25)

    # Panel (a): Critical curve L(m) vs asymptotic e^{-1/2}(1 + 2/(3 sqrt(m)))
    ax1.plot(ms_a, L_vals, color="#1F4E79", linewidth=1.5, label=r"$L(m)$ (exact critical curve)")
    ax1.plot(ms_a, asym_vals, color="#C0392B", linewidth=1.1, linestyle="--", label=r"$e^{-1/2}\!\left(1+\frac{2}{3\sqrt{m}}\right)$")
    ax1.axhline(eih, color="#0F766E", linewidth=0.9, linestyle=":", label=r"$\lambda^* = e^{-1/2} \approx 0.6065$")
    ax1.set_title(r"(a) Critical curve $L(m) \downarrow e^{-1/2}$", fontsize=7.8, fontweight="bold", pad=5)
    ax1.set_xlabel(r"Parameter $m$", fontsize=7.0)
    ax1.set_ylabel(r"Critical shift $\lambda = L(m)$", fontsize=7.0)
    ax1.set_xlim(5, 260)
    ax1.set_ylim(0.55, 2.2)
    ax1.tick_params(labelsize=6.5)
    ax1.grid(True, alpha=0.25, linewidth=0.5)
    ax1.legend(fontsize=5.7, frameon=False, loc="upper right")

    # Panel (b): Dichotomy h_lambda(m) - 1
    curves = [
        (1.0, "#C0392B", "-", r"$\lambda = 1.0$ (peak $m \approx 16$)"),
        (0.8, "#D97706", "-", r"$\lambda = 0.8$ (peak $m \approx 26$)"),
        (0.7, "#7C3AED", "-", r"$\lambda = 0.7$ (peak $m \approx 45$)"),
        (eih, "#1F4E79", "--", r"$\lambda = e^{-1/2}$ (strictly $\uparrow$)"),
        (0.4, "#0F766E", "-.", r"$\lambda = 0.4$ (strictly $\uparrow$)"),
    ]
    for lam, color, ls, lbl in curves:
        h_minus_1 = (1.0 + lam * phi_b) * c_vals - 1.0
        ax2.plot(ms_b, h_minus_1, color=color, linestyle=ls, linewidth=1.25, label=lbl)
    ax2.axhline(0.0, color="#111827", linewidth=0.7, linestyle=":")
    ax2.set_title(r"(b) Dichotomy at $\lambda^* = e^{-1/2}$", fontsize=7.8, fontweight="bold", pad=5)
    ax2.set_xlabel(r"Parameter $m$", fontsize=7.0)
    ax2.set_ylabel(r"$h_\lambda(m) - 1$", fontsize=7.0)
    ax2.set_xlim(2, 120)
    ax2.set_ylim(-0.06, 0.018)
    ax2.tick_params(labelsize=6.5)
    ax2.grid(True, alpha=0.25, linewidth=0.5)
    ax2.legend(fontsize=5.5, frameon=False, loc="lower right")

    out_path = Path(__file__).resolve().parent / "fig1_stretched_exp_threshold.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"SAVED_FIG={out_path}")


if __name__ == "__main__":
    main()
