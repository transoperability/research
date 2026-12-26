"""Generate Figure 1 for the exact closed-form boundary-locking exponents
gamma_over(m0) and gamma_mono(m0) and the mixed-regime gap width.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def theta_star(m):
    lo, hi = 1e-12, 1.0 - 1e-12
    for _ in range(110):
        mid = 0.5 * (lo + hi)
        val = m * mid * mid + ((1.0 - mid) ** m) * (1.0 + m * mid) - 1.0
        if val < 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def c_and_cp(m):
    t = theta_star(m)
    c = m * t * t
    powm = (1.0 - t) ** m
    df_dm = t * t + powm * (np.log1p(-t) * (1.0 + m * t) + t)
    df_dt = 2.0 * m * t - m * (m + 1.0) * t * ((1.0 - t) ** (m - 1.0))
    dt_dm = -df_dm / df_dt
    return c, t * t + 2.0 * m * t * dt_dm


def main():
    m0s = np.linspace(2.0, 12.0, 160)
    g_over = np.empty_like(m0s)
    g_mono = np.empty_like(m0s)
    h = 1e-4

    for i, m0 in enumerate(m0s):
        c0, cp0 = c_and_cp(m0)
        cpp0 = (c_and_cp(m0 + h)[1] - c_and_cp(m0 - h)[1]) / (2.0 * h)
        g_over[i] = 2.0 * np.sqrt(m0) * cp0 / (c0 * (1.0 - c0))
        g_mono[i] = 2.0 * np.sqrt(m0) * (2.0 * cp0 / c0 - cpp0 / cp0 - 0.5 / m0)

    gap = g_mono - g_over
    ln2 = np.log(2.0)
    go2 = np.sqrt(2.0) * (16.0 * ln2 - 10.0)
    gm2 = np.sqrt(2.0) * (672.0 * ln2**2 - 840.0 * ln2 + 261.0) / (16.0 * ln2 - 10.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.27, left=0.07, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): gamma_over(m0) and gamma_mono(m0)
    ax1.fill_between(m0s, g_over, g_mono, color="#fff2cc", alpha=0.75, label="Mixed regime")
    ax1.plot(m0s, g_over, color="#1f4e79", lw=2.0, label=r"$\gamma_{\mathrm{over}}(m_0)$")
    ax1.plot(m0s, g_mono, color="#b84a14", lw=2.0, ls="--", label=r"$\gamma_{\mathrm{mono}}(m_0)$")
    ax1.scatter([2.0], [go2], color="#1f4e79", zorder=5, s=28)
    ax1.scatter([2.0], [gm2], color="#b84a14", zorder=5, s=28)
    ax1.annotate(r"$\gamma_{\mathrm{over},2}\approx 1.542$", xy=(2.0, go2), xytext=(3.1, 1.48),
                 fontsize=7.0, color="#1f4e79", arrowprops=dict(arrowstyle="->", lw=0.7, color="#1f4e79"))
    ax1.annotate(r"$\gamma_{\mathrm{mono},2}\approx 2.102204$", xy=(2.0, gm2), xytext=(3.3, 2.02),
                 fontsize=7.0, color="#b84a14", arrowprops=dict(arrowstyle="->", lw=0.7, color="#b84a14"))
    ax1.set_xlim(1.8, 12.0)
    ax1.set_ylim(0.95, 2.25)
    ax1.set_xlabel(r"Left boundary $m_0$", fontsize=9)
    ax1.set_ylabel(r"Boundary-locking exponent $\gamma$", fontsize=9)
    ax1.set_title(r"(a) Exact boundary-locking curves vs. $m_0$", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.92)

    # Panel (b): Mixed-regime gap gamma_mono(m0) - gamma_over(m0)
    ax2.plot(m0s, gap, color="#2e3b4e", lw=2.0, label=r"$\gamma_{\mathrm{mono}}(m_0) - \gamma_{\mathrm{over}}(m_0)$")
    ax2.scatter([2.0], [gm2 - go2], color="#b84a14", zorder=5, s=28)
    ax2.annotate(r"$m_0=2:\;0.560209$", xy=(2.0, gm2 - go2), xytext=(3.4, 0.52),
                 fontsize=7.0, color="#b84a14", arrowprops=dict(arrowstyle="->", lw=0.7, color="#b84a14"))
    ax2.set_xlim(1.8, 12.0)
    ax2.set_ylim(0.0, 0.62)
    ax2.set_xlabel(r"Left boundary $m_0$", fontsize=9)
    ax2.set_ylabel(r"Exponent gap width", fontsize=9)
    ax2.set_title(r"(b) Decay of the mixed-regime gap with $m_0$", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_exact_gamma_mono.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
