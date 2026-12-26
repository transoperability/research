"""Generate Figure 1 for SELF-24961794-H102 (v1.0.0).

Strictly uses pathlib.Path (no os/shutil/subprocess/tempfile/runpy/socket/urllib/requests).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    out_dir = Path(__file__).resolve().parent.parent
    out_pdf = out_dir / "fig1_kurt_exact_fiber.pdf"

    d = np.linspace(0.01, 0.99, 500)
    v_lo = d * d
    v_hi = d
    v_2pt = d / (2.0 - d)
    v_half = np.maximum(0.0, (9.0 * d - 4.0) / 4.0)
    v_third = np.maximum(0.0, (8.0 * d - 3.0) / 3.0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65))

    # Panel (a): Dimensionless (d/M, v/M^2) phase diagram
    mask_pin = (d < 2.0 / 3.0) & (v_2pt > v_lo)
    ax1.fill_between(
        d,
        np.maximum(v_lo, v_half),
        v_2pt,
        where=(v_2pt > np.maximum(v_lo, v_half)),
        color="#aed6f1",
        alpha=0.60,
        label=r"Feasible $\theta > 0,\ a_{\max} < \frac{M}{2}$",
    )
    ax1.plot(d, v_lo, color="#555555", linewidth=1.2, linestyle="-", label=r"$v = d^2$ (lower bound)")
    ax1.plot(d, v_hi, color="#888888", linewidth=1.2, linestyle=":", label=r"$v = Md$ (upper bound)")
    ax1.plot(d, v_2pt, color="#1b4f72", linewidth=1.7, label=r"$v = v_{\mathrm{2pt}}(d;M) = \frac{M^2 d}{2M-d}$")
    d_h = d[v_half <= v_hi]
    ax1.plot(d_h, v_half[v_half <= v_hi], color="#c0392b", linewidth=1.3, linestyle="--", label=r"$a_{\max} = \frac{M}{2}$")
    d_t = d[v_third <= v_hi]
    ax1.plot(d_t, v_third[v_third <= v_hi], color="#7d6608", linewidth=1.3, linestyle="-.", label=r"$a_{\mathrm{cross}} = \frac{M}{3}$")
    ax1.scatter([0.5, 2.0 / 3.0], [0.5 / 1.5, (2.0 / 3.0) / (4.0 / 3.0)], color="#1b4f72", s=24, zorder=6)
    ax1.annotate(r"$(\frac{1}{2},\frac{1}{3})$", xy=(0.5, 1.0 / 3.0), xytext=(0.30, 0.44),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.6), fontsize=5.5, color="#1b4f72")
    ax1.annotate(r"$(\frac{2}{3},\frac{1}{2})$", xy=(2.0 / 3.0, 0.5), xytext=(0.48, 0.62),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=0.6), fontsize=5.5, color="#1b4f72")
    ax1.set_xlim(0.0, 1.0)
    ax1.set_ylim(0.0, 1.0)
    ax1.set_xlabel(r"Normalized MAD $d / M$", fontsize=7.5)
    ax1.set_ylabel(r"Normalized variance $v / M^2$", fontsize=7.5)
    ax1.set_title(r"(a) Exact $(d,v)$ fiber phase diagram", fontsize=7.5)
    ax1.legend(fontsize=5.1, loc="upper left", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.93)
    ax1.tick_params(labelsize=6.5)

    # Panel (b): Common evaluation Q_max(v/M) = Q_cross(v/M) vs v/M^2 at d/M = 7/20 = 0.35
    d0 = 7.0 / 20.0
    v2_0 = d0 / (2.0 - d0)
    vv = np.linspace(d0 * d0, d0, 300)
    q_vm = -(1.0 + vv) * (2.0 - d0) * (v2_0 - vv)
    ax2.plot(vv, q_vm, color="#1b4f72", linewidth=1.7, label=r"$Q_{\max}(v/M) = Q_{\mathrm{cross}}(v/M)$")
    ax2.axhline(0.0, color="#333333", linewidth=0.7)
    ax2.axvline(v2_0, color="#c0392b", linestyle="--", linewidth=1.0, label=r"$v_{\mathrm{2pt}}/M^2 = \frac{7}{33} \approx 0.212$")
    ax2.scatter([v2_0], [0.0], color="#c0392b", s=28, zorder=6)
    ax2.fill_between(vv, -0.30, 0.30, where=(vv < v2_0), color="#aed6f1", alpha=0.35)
    ax2.text(0.132, 0.14, r"$\theta > 0$" + "\n" + r"$a_{\mathrm{cross}} < a_{\max}$", fontsize=5.8, color="#1b4f72")
    ax2.text(0.235, -0.16, r"$\theta_{\max} < 0$" + "\n" + r"(infeasible)", fontsize=5.8, color="#c0392b")
    ax2.set_xlim(d0 * d0, d0)
    ax2.set_ylim(-0.28, 0.28)
    ax2.set_xlabel(r"Normalized variance $v / M^2$ (at $d/M = 0.35$)", fontsize=7.5)
    ax2.set_ylabel(r"Common value $Q_{\max}(v/M)/M^3$", fontsize=7.5)
    ax2.set_title(r"(b) Sign flip of $\theta > 0$ at $v = v_{\mathrm{2pt}}$", fontsize=7.5)
    ax2.legend(fontsize=5.5, loc="lower right", frameon=True, facecolor="white", edgecolor="#dddddd", framealpha=0.93)
    ax2.tick_params(labelsize=6.5)

    plt.tight_layout(pad=0.8)
    fig.savefig(out_pdf, format="pdf")
    plt.close(fig)
    print(f"WROTE={out_pdf} SIZE={out_pdf.stat().st_size}")


if __name__ == "__main__":
    main()
