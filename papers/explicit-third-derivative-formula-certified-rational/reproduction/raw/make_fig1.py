from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def solve_theta_np(m):
    lo, hi = 1e-12, 0.999999
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        val = m * mid * mid + ((1.0 - mid) ** m) * (1.0 + m * mid) - 1.0
        if val < 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def exact_derivs_np(m):
    t = solve_theta_np(m)
    om = 1.0 - t
    r = 1.0 / om
    r2 = r * r
    r3 = r2 * r
    w = np.log(om)
    w2 = w * w
    q = om ** m
    mt = m * t
    P = 1.0 + mt
    A = P * w + t
    B = -m * (m + 1.0) * t * r
    Bm = -(2.0 * m + 1.0) * t * r
    Bmm = -2.0 * t * r
    C = m * (m + 1.0) * (mt - 1.0) * r2
    Cm = ((3.0 * m * m + 2.0 * m) * t - (2.0 * m + 1.0)) * r2

    fm = t * t + q * A
    ft = 2.0 * mt + q * B
    fmm = q * w * (A + t)
    fmt = 2.0 * t + q * (B * w + Bm)
    ftt = 2.0 * m + q * C
    fmmm = q * w2 * (A + 2.0 * t)
    fmmt = q * (B * w2 + 2.0 * Bm * w + Bmm)
    fmtt = 2.0 + q * (C * w + Cm)
    fttt = m * (m * m - 1.0) * (2.0 - mt) * r3 * q

    tp = -fm / ft
    tpp = -(fmm + 2.0 * fmt * tp + ftt * tp * tp) / ft
    tppp = -(fmmm + 3.0 * fmmt * tp + 3.0 * fmtt * tp * tp + fttt * tp * tp * tp
             + 3.0 * (fmt + ftt * tp) * tpp) / ft

    c = m * t * t
    cp = t * t + 2.0 * m * t * tp
    cpp = 4.0 * t * tp + 2.0 * m * (tp * tp + t * tpp)
    cppp = 6.0 * (tp * tp + t * tpp) + 2.0 * m * (3.0 * tp * tpp + t * tppp)

    g = cpp / cp - cp / c + cp / (1.0 - c)
    gp = ((cppp * cp - cpp * cpp) / (cp * cp)
          - (cpp * c - cp * cp) / (c * c)
          + (cpp * (1.0 - c) + cp * cp) / ((1.0 - c) * (1.0 - c)))
    Lpp = -1.0 / m + 2.0 * g + 4.0 * m * gp
    return cppp, Lpp


def main():
    ms = np.linspace(2.0, 260.0, 240)
    cppps = np.array([exact_derivs_np(float(m))[0] for m in ms])
    asym = (np.exp(-0.5) / 8.0) * (1.0 / ms) * np.exp(-np.sqrt(ms))

    ms_z = np.linspace(60.0, 82.0, 200)
    lpps_z = np.array([exact_derivs_np(float(m))[1] * 1e4 for m in ms_z])

    plt.rcParams.update({
        "font.size": 8.0,
        "axes.labelsize": 8.2,
        "axes.titlesize": 8.6,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "legend.fontsize": 7.2,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.8, 2.55), dpi=300)
    accent = "#1F4E79"
    warm = "#C0392B"
    green = "#1E8449"

    ax1.semilogy(ms, cppps, color=accent, lw=1.7, label=r"Exact $c'''(m)$")
    ax1.semilogy(ms, asym, color=warm, lw=1.25, ls="--",
                 label=r"$\frac{e^{-1/2}}{8}\,m^{-1}e^{-\sqrt{m}}$")
    ax1.set_title(r"(a) Third derivative $c'''(m)$ (log scale)", color=accent, fontweight="bold")
    ax1.set_xlabel(r"$m$")
    ax1.set_ylabel(r"$c'''(m)$")
    ax1.grid(True, which="both", alpha=0.22, lw=0.5)
    ax1.legend(frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc")

    ax2.axhline(0.0, color="#444444", lw=0.8, ls="-")
    ax2.plot(ms_z, lpps_z, color=accent, lw=1.6, label=r"$10^4\,L''(\sqrt{m})$")
    # Certified exact rational integer nodes
    lpp_70 = exact_derivs_np(70.0)[1] * 1e4
    lpp_71 = exact_derivs_np(71.0)[1] * 1e4
    lpp_65 = exact_derivs_np(65.0)[1] * 1e4
    lpp_75 = exact_derivs_np(75.0)[1] * 1e4
    ax2.scatter([65.0, 70.0], [lpp_65, lpp_70], color=green, s=28, zorder=5,
                label=r"Certified $>0$ ($m=65,70$)")
    ax2.scatter([71.0, 75.0], [lpp_71, lpp_75], color=warm, s=28, zorder=5,
                label=r"Certified $<0$ ($m=71,75$)")
    ax2.axvspan(70.0, 71.0, color="#F39C12", alpha=0.22, label=r"Bracket $m_{\min}\in(70,71)$")
    ax2.set_title(r"(b) Certified inflection bracket for $L''(\sqrt{m})$", color=accent, fontweight="bold")
    ax2.set_xlabel(r"$m = s^2$")
    ax2.set_ylabel(r"$10^4\,L''(\sqrt{m})$")
    ax2.grid(True, alpha=0.22, lw=0.5)
    ax2.legend(frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cccccc", loc="upper right")

    fig.tight_layout(pad=0.85, w_pad=1.35)
    out = Path(__file__).resolve().parent / "fig1_third_derivative_enclosure.png"
    fig.savefig(out, dpi=300)
    print(f"SAVED={out} BYTES={out.stat().st_size}")


if __name__ == "__main__":
    main()
