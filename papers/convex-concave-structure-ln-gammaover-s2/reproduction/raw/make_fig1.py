"""Generate Figure 1 showing (a) L'(s) = d/ds ln gamma_over(s^2) = -Delta_gamma(s^2)
with its unique zero at s_cross ~ 5.859 and unique global peak at s_min ~ 8.414,
and (b) L''(s) changing sign strictly once from positive (convex) to negative
(concave) at s_min ~ 8.414, confirming global unimodality of gamma_over(m_0).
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


def eval_Lp(s):
    m = s * s
    t = theta_star(m)
    c = m * t * t
    one_m_c = 1.0 - c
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
    return (1.0 / s) + 2.0 * s * (cpp / cp - cp / c + cp / one_m_c)


def eval_Lpp(s, h=1e-4):
    return (eval_Lp(s + h) - eval_Lp(s - h)) / (2.0 * h)


def main():
    ss = np.linspace(3.0, 18.0, 260)
    lps = np.array([eval_Lp(s) for s in ss])
    lpps = np.array([eval_Lpp(s) for s in ss])

    s_cross = 5.858741399992
    s_min = 8.414283179916
    lp_min = eval_Lp(s_min)
    lpp_cross = eval_Lpp(s_cross)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): L'(s) = -Delta_gamma(s^2)
    ax1.axhline(0.0, color="#666666", lw=0.8, ls=":")
    ax1.axvline(s_cross, color="#b84a14", lw=0.8, ls=":")
    ax1.axvline(s_min, color="#2e3b4e", lw=0.8, ls=":")
    ax1.axvspan(3.0, s_min, color="#e8f1fa", alpha=0.55, label=r"Convex ($L''>0$)")
    ax1.axvspan(s_min, 18.0, color="#fdf0ec", alpha=0.55, label=r"Concave ($L''<0$)")
    ax1.plot(ss, lps, color="#1f4e79", lw=2.0, label=r"$L'(s) = -\Delta\gamma(s^2)$")
    ax1.scatter([s_cross], [0.0], color="#b84a14", s=30, zorder=6)
    ax1.scatter([s_min], [lp_min], color="#2e3b4e", s=30, zorder=6)
    ax1.annotate(r"$s_{\mathrm{cross}}\approx 5.859$" + "\n" + r"($L'=0$)",
                 xy=(s_cross, 0.0), xytext=(3.55, -0.006),
                 fontsize=6.7, color="#b84a14", arrowprops=dict(arrowstyle="->", lw=0.8, color="#b84a14"))
    ax1.annotate(r"Peak $L'\approx 0.00975$" + "\n" + r"$s_{\min}\approx 8.414$",
                 xy=(s_min, lp_min), xytext=(10.2, -0.045),
                 fontsize=6.7, color="#2e3b4e", arrowprops=dict(arrowstyle="->", lw=0.8, color="#2e3b4e"))
    ax1.set_xlim(3.0, 18.0)
    ax1.set_ylim(-0.135, 0.025)
    ax1.set_xlabel(r"Square-root boundary $s = \sqrt{m_0}$", fontsize=9)
    ax1.set_ylabel(r"$L'(s)$", fontsize=9)
    ax1.set_title(r"(a) Unique zero and global peak of $L'(s)$", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="lower right", fontsize=6.6, frameon=True, framealpha=0.92)

    # Panel (b): L''(s) sign transition from + to - at s_min
    ax2.axhline(0.0, color="#666666", lw=0.8, ls=":")
    ax2.axvline(s_min, color="#2e3b4e", lw=0.8, ls=":")
    ax2.fill_between(ss, 0.0, lpps, where=(lpps >= 0.0), color="#d9ecff", alpha=0.70)
    ax2.fill_between(ss, lpps, 0.0, where=(lpps <= 0.0), color="#fde0d9", alpha=0.80)
    ax2.plot(ss, lpps, color="#1f4e79", lw=2.0, label=r"$L''(s)$")
    ax2.scatter([s_cross], [lpp_cross], color="#b84a14", s=26, zorder=6)
    ax2.scatter([s_min], [0.0], color="#2e3b4e", s=30, zorder=6)
    ax2.annotate(r"Inflection $s_{\min}\approx 8.414$" + "\n" + r"($L''=0$)",
                 xy=(s_min, 0.0), xytext=(9.4, 0.048),
                 fontsize=6.7, color="#2e3b4e", arrowprops=dict(arrowstyle="->", lw=0.8, color="#2e3b4e"))
    ax2.set_xlim(3.0, 18.0)
    ax2.set_ylim(-0.008, 0.118)
    ax2.set_xlabel(r"Square-root boundary $s = \sqrt{m_0}$", fontsize=9)
    ax2.set_ylabel(r"$L''(s)$", fontsize=9)
    ax2.set_title(r"(b) Convex-to-concave transition of $L(s)$", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="upper right", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_unimodality_convexity.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
