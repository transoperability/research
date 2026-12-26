"""Generate Figure 1 showing (a) gamma_over(m0) and gamma_mono(m0) crossing
exactly at the global minimum of gamma_over(m0) (m_cross ~ 34.324851), and
(b) Delta_gamma(m0) = -2*sqrt(m0)*gamma_over'(m0)/gamma_over(m0) with its
inflection trough at m_min ~ 70.800161.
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


def go_gm(m):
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
    ms = np.linspace(14.0, 140.0, 260)
    vals = np.array([go_gm(m) for m in ms])
    gos, gms, gaps = vals[:, 0], vals[:, 1], vals[:, 2]

    m_cross = 34.324850791982
    g_cross = go_gm(m_cross)[0]
    m_min = 70.800161431822
    gap_min = go_gm(m_min)[2]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): gamma_over and gamma_mono intersecting at minimum of gamma_over
    ax1.plot(ms, gos, color="#1f4e79", lw=2.0, label=r"$\gamma_{\mathrm{over}}(m_0)$")
    ax1.plot(ms, gms, color="#b84a14", lw=1.8, ls="--", label=r"$\gamma_{\mathrm{mono}}(m_0)$")
    ax1.scatter([m_cross], [g_cross], color="#2e3b4e", s=34, zorder=6)
    ax1.axvline(m_cross, color="#888888", lw=0.8, ls=":")
    ax1.annotate(r"Numerical global min of $\gamma_{\mathrm{over}}$" + "\n" + r"$m_{\mathrm{cross}}\approx 34.325$",
                 xy=(m_cross, g_cross), xytext=(52.0, 0.945),
                 fontsize=6.8, color="#2e3b4e", arrowprops=dict(arrowstyle="->", lw=0.8, color="#2e3b4e"))
    ax1.set_xlim(14.0, 140.0)
    ax1.set_ylim(0.868, 0.975)
    ax1.set_xlabel(r"Left boundary $m_0$", fontsize=9)
    ax1.set_ylabel(r"Boundary-locking exponent", fontsize=9)
    ax1.set_title(r"(a) Exact intersection at $\gamma_{\mathrm{over}}'(m_{\mathrm{cross}})=0$", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="lower right", fontsize=7.0, frameon=True, framealpha=0.92)

    # Panel (b): Delta_gamma(m0) and inflection trough at m_min ~ 70.80
    ax2.axhline(0.0, color="#666666", lw=0.8, ls=":")
    ax2.axvline(m_cross, color="#888888", lw=0.8, ls=":")
    ax2.fill_between(ms, 0.0, gaps, where=(gaps >= 0.0), color="#d9ecff", alpha=0.65)
    ax2.fill_between(ms, gaps, 0.0, where=(gaps <= 0.0), color="#fde0d9", alpha=0.75)
    ax2.plot(ms, gaps, color="#1f4e79", lw=2.0, label=r"$\Delta\gamma(m_0) = -\frac{d}{ds}\ln\gamma_{\mathrm{over}}(s^2)$")
    ax2.scatter([m_cross], [0.0], color="#b84a14", s=26, zorder=6)
    ax2.scatter([m_min], [gap_min], color="#2e3b4e", s=26, zorder=6)
    ax2.annotate(r"Trough $\approx -0.009751$" + "\n" + r"$m_{\min}\approx 70.800$",
                 xy=(m_min, gap_min), xytext=(80.0, 0.025),
                 fontsize=6.8, color="#2e3b4e", arrowprops=dict(arrowstyle="->", lw=0.8, color="#2e3b4e"))
    ax2.set_xlim(14.0, 140.0)
    ax2.set_ylim(-0.015, 0.062)
    ax2.set_xlabel(r"Left boundary $m_0$", fontsize=9)
    ax2.set_ylabel(r"Exponent gap $\Delta\gamma(m_0)$", fontsize=9)
    ax2.set_title(r"(b) Sign change and trough at $m_{\min}\approx 70.800$", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="upper right", fontsize=6.9, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_exact_gap_identity.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
