"""Generate Figure 1 (300 DPI PNG) for Universal Gap Peak Scaling."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def solve_theta_star(m):
    lo, hi = 1e-12, 1.0 - 1e-12
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        val = m * mid * mid + ((1.0 - mid) ** m) * (1.0 + m * mid) - 1.0
        if val < 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def phi_m(m, x):
    return x * (m - (1.0 - x ** m) / (1.0 - x))


def main():
    ks = np.arange(2, 61)
    ms = 2 * ks - 1
    th_stars = np.array([solve_theta_star(int(m)) for m in ms])
    inv_sqrt_m = 1.0 / np.sqrt(ms)
    err = inv_sqrt_m - th_stars
    env_th = 0.5 * np.exp(-np.sqrt(ms))

    # Peak value excess over (sqrt(m) - 1)^2
    ks_b = np.arange(2, 41)
    ms_b = 2 * ks_b - 1
    th_b = np.array([solve_theta_star(int(m)) for m in ms_b])
    g_peaks = np.array([phi_m(int(m), 1.0 - th) for m, th in zip(ms_b, th_b)])
    baseline = (np.sqrt(ms_b) - 1.0) ** 2
    excess = g_peaks - baseline
    upper_amgm = np.sqrt(ms_b + 2.0) * np.exp(-(ms_b + 1.0) / np.sqrt(ms_b + 2.0))

    plt.rcParams.update({
        "font.size": 8.0,
        "axes.labelsize": 8.0,
        "axes.titlesize": 8.5,
        "legend.fontsize": 7.0,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.35), dpi=300)

    ax1.semilogy(ks, err, color="#1F4E79", lw=1.8, label=r"$1/\sqrt{2k-1} - \theta_k^*$")
    ax1.semilogy(ks, env_th, color="#B22222", lw=1.3, ls="--", label=r"$\frac{1}{2}\,e^{-\sqrt{2k-1}}$")
    ax1.set_title(r"(a) Exponential convergence of $\theta_k^*$ to $1/\sqrt{2k-1}$")
    ax1.set_xlabel(r"Moment half-order $k$ ($n = 2k$)")
    ax1.set_ylabel("Deficit (log scale)")
    ax1.set_xlim(2, 60)
    ax1.grid(True, which="both", alpha=0.25, lw=0.5)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.9)

    ax2.semilogy(ks_b, excess, color="#2E6B3E", lw=1.8, label=r"$G_{2k}(\theta_k^*) - (\sqrt{m}-1)^2$")
    ax2.semilogy(ks_b, upper_amgm, color="#C87500", lw=1.3, ls="--", label=r"$\sqrt{m+2}\,e^{-(m+1)/\sqrt{m+2}}$")
    ax2.set_title(r"(b) Exponentially tight peak-value sandwich ($m = 2k - 1$)")
    ax2.set_xlabel(r"Moment half-order $k$ ($m = 2k - 1$)")
    ax2.set_ylabel("Excess over $(\sqrt{m}-1)^2$")
    ax2.set_xlim(2, 40)
    ax2.grid(True, which="both", alpha=0.25, lw=0.5)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.9)

    fig.tight_layout(pad=0.9)
    out = Path(__file__).resolve().parent / "fig1.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    print("WROTE", out.name, out.stat().st_size)


if __name__ == "__main__":
    main()
