"""Generate Figure 1 for the sign reversal and -1/m asymptotic decay of the
mixed-regime exponent gap gamma_mono(m0) - gamma_over(m0).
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


def exact_gap(m):
    t = theta_star(m)
    c = m * t * t
    one_m_c = 1.0 - c
    s = np.sqrt(m)
    ln1mt = np.log1p(-t)
    powm = (1.0 - t) ** m
    powm1 = (1.0 - t) ** (m - 1.0)
    powm2 = (1.0 - t) ** (m - 2.0)
    df_dm = t * t + powm * (ln1mt * (1.0 + m * t) + t)
    df_dt = 2.0 * m * t - m * (m + 1.0) * t * powm1
    tp = -df_dm / df_dt
    cp = t * t + 2.0 * m * t * tp
    f_mm = powm * (ln1mt * ln1mt * (1.0 + m * t) + 2.0 * t * ln1mt)
    f_mt = 2.0 * t - t * powm1 * ((2.0 * m + 1.0) + m * (m + 1.0) * ln1mt)
    f_tt = 2.0 * m - m * (m + 1.0) * (powm1 - (m - 1.0) * t * powm2)
    tpp = -(f_mm + 2.0 * f_mt * tp + f_tt * tp * tp) / df_dt
    cpp = 4.0 * t * tp + 2.0 * m * tp * tp + 2.0 * m * t * tpp
    go = 2.0 * s * cp / (c * one_m_c)
    gm = 2.0 * s * (2.0 * cp / c - cpp / cp - 0.5 / m)
    return go, gm, gm - go


def main():
    ms = np.linspace(12.0, 225.0, 260)
    gaps = np.array([exact_gap(m)[2] for m in ms])
    scaled = ms * gaps

    m_cross = 34.32485075
    m_min = 70.75
    gap_min = exact_gap(m_min)[2]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.27, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): Sign reversal of gamma_mono(m0) - gamma_over(m0)
    ax1.axhline(0.0, color="#666666", lw=0.9, ls=":")
    ax1.fill_between(ms, 0.0, gaps, where=(gaps >= 0.0), color="#d9ecff", alpha=0.65, label="Positive gap")
    ax1.fill_between(ms, gaps, 0.0, where=(gaps <= 0.0), color="#fde0d9", alpha=0.75, label="Inverted gap")
    ax1.plot(ms, gaps, color="#1f4e79", lw=2.0)
    ax1.scatter([m_cross], [0.0], color="#b84a14", zorder=5, s=26)
    ax1.scatter([m_min], [gap_min], color="#2e3b4e", zorder=5, s=22)
    ax1.annotate(r"$m_{\mathrm{cross}}\approx 34.32$", xy=(m_cross, 0.0), xytext=(52.0, 0.025),
                 fontsize=7.0, color="#b84a14", arrowprops=dict(arrowstyle="->", lw=0.7, color="#b84a14"))
    ax1.annotate(r"min $\approx -0.00975$ at $m_0\approx 70.8$", xy=(m_min, gap_min), xytext=(86.0, -0.0145),
                 fontsize=6.8, color="#2e3b4e", arrowprops=dict(arrowstyle="->", lw=0.7, color="#2e3b4e"))
    ax1.set_xlim(12.0, 225.0)
    ax1.set_ylim(-0.017, 0.068)
    ax1.set_xlabel(r"Left boundary $m_0$", fontsize=9)
    ax1.set_ylabel(r"$\gamma_{\mathrm{mono}}(m_0) - \gamma_{\mathrm{over}}(m_0)$", fontsize=9)
    ax1.set_title(r"(a) Sign reversal at $m_{\mathrm{cross}}\approx 34.32$", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.92)

    # Panel (b): Scaled gap m0 * (gamma_mono - gamma_over) -> -1
    ax2.axhline(-1.0, color="#b84a14", lw=1.4, ls="--", label=r"Asymptotic limit $-1$")
    ax2.axhline(0.0, color="#666666", lw=0.9, ls=":")
    ax2.plot(ms, scaled, color="#1f4e79", lw=2.0, label=r"$m_0(\gamma_{\mathrm{mono}}(m_0)-\gamma_{\mathrm{over}}(m_0))$")
    ax2.set_xlim(12.0, 225.0)
    ax2.set_ylim(-1.12, 1.05)
    ax2.set_xlabel(r"Left boundary $m_0$", fontsize=9)
    ax2.set_ylabel(r"Scaled gap $m_0\,\Delta\gamma(m_0)$", fontsize=9)
    ax2.set_title(r"(b) Convergence to the universal $-1/m_0$ law", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_gap_sign_reversal.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
