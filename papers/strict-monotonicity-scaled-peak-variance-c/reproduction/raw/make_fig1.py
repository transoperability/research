"""Generate Figure 1 (300 DPI PNG) for Scaled Peak Monotonicity."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def solve_theta(m):
    lo, hi = 1e-12, 1.0 - 1e-12
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if m * mid * mid + ((1.0 - mid) ** m) * (1.0 + m * mid) - 1.0 < 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main():
    ms = np.linspace(2.0, 60.0, 233)
    ths = np.array([solve_theta(float(m)) for m in ms])
    c_vals = ms * ths * ths
    d1_vals = (ms + 1.0) * ths * ths

    ms_odd = np.array([3, 5, 7, 9, 15, 17, 25, 35, 51], dtype=float)
    th_odd = np.array([solve_theta(float(m)) for m in ms_odd])
    c_odd = ms_odd * th_odd * th_odd
    d1_odd = (ms_odd + 1.0) * th_odd * th_odd

    plt.rcParams.update({
        "font.size": 8.0,
        "axes.labelsize": 8.0,
        "axes.titlesize": 8.5,
        "legend.fontsize": 6.8,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.35), dpi=300)

    ax1.plot(ms, c_vals, color="#1F4E79", lw=1.8, label=r"$c(m) = m(\theta_m^*)^2$ (strictly $\uparrow$)")
    ax1.scatter(ms_odd, c_odd, color="#1F4E79", s=16, zorder=4, label=r"Odd $m = 2k-1$")
    ax1.axhline(1.0, color="#666666", lw=0.9, ls="--", label="Asymptote $y = 1$")
    ax1.scatter([2.0], [0.5], color="#B22222", s=24, zorder=5, label=r"$c(2) = 1/2$")
    ax1.set_title(r"(a) Strict monotonicity of $c(m) = m(\theta_m^*)^2$")
    ax1.set_xlabel(r"Parameter $m$ ($m = 2k - 1$ for even moments)")
    ax1.set_ylabel(r"$c(m)$")
    ax1.set_xlim(1.5, 60.5)
    ax1.set_ylim(0.45, 1.05)
    ax1.grid(True, alpha=0.25, lw=0.5)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92)

    ax2.plot(ms, d1_vals, color="#B22222", lw=1.8, label=r"$d_1(m) = (m+1)(\theta_m^*)^2$")
    ax2.axhline(1.0, color="#666666", lw=0.9, ls="--", label="Level $y = 1$")
    ax2.scatter([15.0, 17.0], [16.0 * solve_theta(15.0)**2, 18.0 * solve_theta(17.0)**2],
                color="#2E6B3E", s=22, zorder=5, label=r"Crosses $1$: $m \in (15, 16)$")
    ax2.scatter([35.0, 51.0], [36.0 * solve_theta(35.0)**2, 52.0 * solve_theta(51.0)**2],
                color="#C87500", s=24, zorder=5, label=r"Descent: $d_1(35) > d_1(51)$")
    ax2.set_title(r"(b) Non-monotonicity of $d_1(m) = (m+1)(\theta_m^*)^2$")
    ax2.set_xlabel(r"Parameter $m$ ($m = 2k - 1$)")
    ax2.set_ylabel(r"$d_1(m)$")
    ax2.set_xlim(1.5, 60.5)
    ax2.set_ylim(0.72, 1.04)
    ax2.grid(True, alpha=0.25, lw=0.5)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.tight_layout(pad=0.9)
    out = Path(__file__).resolve().parent / "fig1.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print("WROTE", out.name, out.stat().st_size)


if __name__ == "__main__":
    main()
