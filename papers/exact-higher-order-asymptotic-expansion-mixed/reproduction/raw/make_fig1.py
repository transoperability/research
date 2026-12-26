"""Generate Figure 1 showing convergence of the extracted asymptotic
coefficients c_3(s) -> 1/3 and c_4(s) -> -7/2 vs. s = sqrt(m_0).
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    # Exact 250-digit Decimal values evaluated from analytic derivatives of f_m(theta) = 0
    s_vals = np.array([20.0, 50.0, 100.0, 200.0, 400.0])
    c3_est = np.array([0.150072, 0.261813, 0.297962, 0.315742, 0.324561])
    c4_est = np.array([-3.665221, -3.576030, -3.537106, -3.518331, -3.509110])

    s_dense = np.linspace(20.0, 400.0, 200)
    c3_pred = (1.0 / 3.0) - 3.5 / s_dense

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.86, bottom=0.17)

    # Panel (a): c_3(s) = s * (m_0 * Delta_gamma(m_0) + 1) -> 1/3
    ax1.axhline(1.0 / 3.0, color="#b84a14", lw=1.4, ls="--", label=r"Exact limit $c_3 = 1/3$")
    ax1.plot(s_dense, c3_pred, color="#5c8ab8", lw=1.3, ls="-", label=r"$1/3 - 7/(2s)$")
    ax1.scatter(s_vals, c3_est, color="#1f4e79", s=34, zorder=5, label=r"Exact 250-digit values")
    ax1.set_xlim(10.0, 415.0)
    ax1.set_ylim(0.12, 0.365)
    ax1.set_xlabel(r"Boundary scale $s = \sqrt{m_0}$", fontsize=9)
    ax1.set_ylabel(r"$s(m_0 \Delta\gamma(m_0) + 1)$", fontsize=9)
    ax1.set_title(r"(a) Convergence of $c_3(s)$ to $+1/3$", fontsize=9.5, pad=6)
    ax1.grid(True, alpha=0.28, lw=0.6)
    ax1.legend(loc="lower right", fontsize=7.0, frameon=True, framealpha=0.92)

    # Panel (b): c_4(s) = s^2 * (m_0 * Delta_gamma(m_0) + 1 - 1/(3s)) -> -7/2
    ax2.axhline(-3.5, color="#b84a14", lw=1.4, ls="--", label=r"Exact limit $c_4 = -7/2$")
    ax2.plot(s_vals, c4_est, color="#1f4e79", lw=1.6, marker="o", ms=5, label=r"Exact 250-digit values")
    ax2.set_xlim(10.0, 415.0)
    ax2.set_ylim(-3.70, -3.46)
    ax2.set_xlabel(r"Boundary scale $s = \sqrt{m_0}$", fontsize=9)
    ax2.set_ylabel(r"$s^2(m_0 \Delta\gamma(m_0) + 1 - 1/(3s))$", fontsize=9)
    ax2.set_title(r"(b) Convergence of $c_4(s)$ to $-7/2$", fontsize=9.5, pad=6)
    ax2.grid(True, alpha=0.28, lw=0.6)
    ax2.legend(loc="lower right", fontsize=7.0, frameon=True, framealpha=0.92)

    out_path = Path(__file__).resolve().parent / "fig1_higher_order_gap.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
