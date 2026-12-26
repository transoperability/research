"""Generate Figure 1 for the boundary-locking exponent phase diagram of
g_{beta,gamma}(m) = (1 + beta * exp(-gamma * sqrt(m))) * c(m).
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def theta_star(m):
    lo, hi = 1e-12, 1.0 - 1e-12
    for _ in range(100):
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
    ln1mt = np.log1p(-t)
    powm = (1.0 - t) ** m
    df_dm = t * t + powm * (ln1mt * (1.0 + m * t) + t)
    df_dt = 2.0 * m * t + powm * (m - m * (1.0 + m * t) / (1.0 - t))
    dt_dm = -df_dm / df_dt
    cp = t * t + 2.0 * m * t * dt_dm
    return c, cp


def main():
    g_over_2 = np.sqrt(2.0) * (16.0 * np.log(2.0) - 10.0)
    g_mono_2 = 2.1022039990

    ms = np.linspace(2.0, 20.0, 1200)
    cs = np.empty_like(ms)
    cps = np.empty_like(ms)
    for i, m in enumerate(ms):
        cs[i], cps[i] = c_and_cp(m)
    sqrtm = np.sqrt(ms)

    gammas = np.linspace(1.0, 4.5, 140)
    m_over = np.empty_like(gammas)
    m_mono = np.empty_like(gammas)
    b_over = np.empty_like(gammas)
    b_mono = np.empty_like(gammas)

    for j, g in enumerate(gammas):
        exp_g = np.exp(g * sqrtm)
        bo_arr = ((1.0 - cs) / cs) * exp_g
        denom = (g / (2.0 * sqrtm)) * cs - cps
        bm_arr = np.where(denom > 0.0, (cps / np.maximum(denom, 1e-18)) * exp_g, np.inf)
        io = int(np.argmin(bo_arr))
        im = int(np.argmin(bm_arr))
        m_over[j] = ms[io]
        b_over[j] = bo_arr[io]
        m_mono[j] = ms[im]
        b_mono[j] = bm_arr[im]

    ratio = b_mono / b_over
    g_tail = np.linspace(g_mono_2, 4.5, 120)
    ratio_exact = g_over_2 / (2.0 * g_tail - g_over_2)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.35), dpi=300)
    fig.subplots_adjust(wspace=0.27, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): Minimizer locations m_over*(gamma) and m_mono*(gamma)
    ax1.axvspan(1.0, g_over_2, color="#d9ecff", alpha=0.55, label="Interior regime")
    ax1.axvspan(g_over_2, g_mono_2, color="#fff2cc", alpha=0.70, label="Mixed regime")
    ax1.axvspan(g_mono_2, 4.5, color="#e6f5e6", alpha=0.65, label="Boundary-locked")
    ax1.plot(gammas, m_over, color="#1f4e79", lw=2.0, label=r"$m_{\mathrm{over}}^*(\gamma)$")
    ax1.plot(gammas, m_mono, color="#b84a14", lw=2.0, ls="--", label=r"$m_{\mathrm{mono}}^*(\gamma)$")
    ax1.axvline(g_over_2, color="#1f4e79", lw=1.0, ls=":")
    ax1.axvline(g_mono_2, color="#b84a14", lw=1.0, ls=":")
    ax1.set_xlim(1.0, 4.5)
    ax1.set_ylim(1.5, 14.0)
    ax1.set_xlabel(r"Exponent $\gamma$", fontsize=9)
    ax1.set_ylabel(r"Minimizer location $m^*(\gamma)$", fontsize=9)
    ax1.set_title(r"(a) Boundary locking of barrier minimizers", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.92, ncol=1)

    # Panel (b): Threshold ratio beta_mono*(gamma) / beta_over*(gamma)
    ax2.axvspan(1.0, g_over_2, color="#d9ecff", alpha=0.55)
    ax2.axvspan(g_over_2, g_mono_2, color="#fff2cc", alpha=0.70)
    ax2.axvspan(g_mono_2, 4.5, color="#e6f5e6", alpha=0.65)
    ax2.plot(gammas, ratio, color="#2e3b4e", lw=2.0, label=r"$\beta_{\mathrm{mono}}^*(\gamma)/\beta_{\mathrm{over}}^*(\gamma)$")
    ax2.plot(g_tail, ratio_exact, color="#b84a14", lw=1.6, ls="--",
             label=r"Exact: $\gamma_{\mathrm{over},2}/(2\gamma-\gamma_{\mathrm{over},2})$")
    ax2.axvline(g_over_2, color="#1f4e79", lw=1.0, ls=":")
    ax2.axvline(g_mono_2, color="#b84a14", lw=1.0, ls=":")
    ax2.text(g_over_2 + 0.04, 0.96, r"$\gamma_{\mathrm{over},2}\approx 1.542$", fontsize=6.7, color="#1f4e79", va="top")
    ax2.text(g_mono_2 + 0.04, 0.87, r"$\gamma_{\mathrm{mono},2}\approx 2.102$", fontsize=6.7, color="#b84a14", va="top")
    ax2.set_xlim(1.0, 4.5)
    ax2.set_ylim(0.15, 1.02)
    ax2.set_xlabel(r"Exponent $\gamma$", fontsize=9)
    ax2.set_ylabel(r"Threshold ratio", fontsize=9)
    ax2.set_title(r"(b) Exact closed-form decay of the threshold ratio", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="lower left", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_boundary_locking_exponent.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
