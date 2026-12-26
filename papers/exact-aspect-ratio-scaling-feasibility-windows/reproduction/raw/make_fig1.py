"""Deterministic 300 DPI PNG generator for Figure 1 of SELF-24961794-H104 (v1.0.0).

Uses only pathlib.Path, numpy, matplotlib.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    L, M, d = 1.0, 2.0, 1.0
    vL = L ** 2 * d / (2.0 * L - d)   # 1.0
    vR = M ** 2 * d / (2.0 * M - d)   # 4/3
    vh = 0.5 * (L + M) * d            # 1.5
    D = 2.0 * L * M - d * (L + M)     # 1.0

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.60), dpi=300)
    fig.subplots_adjust(wspace=0.28, left=0.075, right=0.985, top=0.87, bottom=0.20)

    # Panel (a): Universal aspect-ratio lock b(v) / a(v) = L / M = 1/2
    v_p = np.linspace(vL, vh, 200)
    v_m = np.linspace(vR, vh, 200)
    b_p = 2.0 * L * (vh - v_p) / D
    a_m = 2.0 * M * (vh - v_m) / D

    ax1.plot(v_p, b_p, color="#1d4ed8", lw=1.6, label=r"$b(v)$ in $\mu_+ = \{-L, b, M\}$")
    ax1.plot(v_m, a_m, color="#b91c1c", lw=1.6, ls="--", label=r"$a(v)$ in $\mu_- = \{-L, -a, M\}$")
    ax1.axvline(vR, color="#b45309", lw=0.85, ls=":", label=r"$v_R = 4/3$ ($\mu_-$ opens)")
    ax1.scatter([vL, vh], [1.0, 0.0], color="#1d4ed8", s=20, zorder=5)
    ax1.scatter([vR, vh], [2.0 / 3.0, 0.0], color="#b91c1c", s=20, zorder=5)
    ax1.text(1.06, 0.42, r"Exact ratio" "\n" r"$b/a = L/M = \frac{1}{2}$",
             fontsize=6.5, color="#0f172a",
             bbox=dict(boxstyle="round,pad=0.25", facecolor="#f8fafc", edgecolor="#cbd5e1", lw=0.6))

    ax1.set_xlim(1.0, 1.51)
    ax1.set_ylim(-0.04, 1.08)
    ax1.set_xlabel(r"Second moment $v$ (at $d=1,\,L=1,\,M=2$)", fontsize=7.5)
    ax1.set_ylabel(r"Interior atom magnitude", fontsize=7.5)
    ax1.set_title(r"(a) Linear interior atoms & ratio lock", fontsize=8.0, fontweight="bold", pad=5)
    ax1.tick_params(labelsize=6.8)
    ax1.legend(loc="upper right", fontsize=5.3, frameon=True, framealpha=0.92, borderpad=0.32, labelspacing=0.22)
    ax1.grid(True, lw=0.3, alpha=0.45)

    # Panel (b): Fourth moment E[X^4] comparison on joint window [v_R, v_hi]
    pL_p = d / (2.0 * L)
    pM_p = (0.5 * d - (1.0 - pL_p) * b_p) / (M - b_p)
    pb_p = 1.0 - pL_p - pM_p
    k4_p = pL_p * L ** 4 + pb_p * b_p ** 4 + pM_p * M ** 4

    v_joint = np.linspace(vR, vh, 200)
    b_j = 2.0 * L * (vh - v_joint) / D
    a_j = 2.0 * M * (vh - v_joint) / D
    pM_pj = (0.5 * d - (1.0 - pL_p) * b_j) / (M - b_j)
    pb_pj = 1.0 - pL_p - pM_pj
    k4_pj = pL_p * L ** 4 + pb_pj * b_j ** 4 + pM_pj * M ** 4

    pM_m = d / (2.0 * M)
    pL_m = (0.5 * d - (1.0 - pM_m) * a_j) / (L - a_j)
    pa_m = 1.0 - pM_m - pL_m
    k4_mj = pL_m * L ** 4 + pa_m * a_j ** 4 + pM_m * M ** 4

    ax2.fill_between(v_joint, k4_pj, k4_mj, color="#dcfce7", alpha=0.8, label=r"Gap $\mathbb{E}_-[X^4]-\mathbb{E}_+[X^4] > 0$")
    ax2.plot(v_p, k4_p, color="#1d4ed8", lw=1.6, label=r"$\mathbb{E}_{\mu_+}[X^4]$ (winner)")
    ax2.plot(v_joint, k4_mj, color="#b91c1c", lw=1.6, ls="--", label=r"$\mathbb{E}_{\mu_-}[X^4]$")
    ax2.axvline(vR, color="#b45309", lw=0.85, ls=":")
    ax2.scatter([7.0 / 5.0], [507.0 / 125.0], color="#1d4ed8", s=22, zorder=5)
    ax2.scatter([7.0 / 5.0], [543.0 / 125.0], color="#b91c1c", s=22, zorder=5)

    ax2.set_xlim(1.0, 1.51)
    ax2.set_xlabel(r"Second moment $v$ (at $d=1,\,L=1,\,M=2$)", fontsize=7.5)
    ax2.set_ylabel(r"Fourth moment $\mathbb{E}[X^4]$", fontsize=7.5)
    ax2.set_title(r"(b) Global dominance $\mathbb{E}_{\mu_+}[X^4] < \mathbb{E}_{\mu_-}[X^4]$", fontsize=8.0, fontweight="bold", pad=5)
    ax2.tick_params(labelsize=6.8)
    ax2.legend(loc="upper left", fontsize=5.3, frameon=True, framealpha=0.92, borderpad=0.32, labelspacing=0.22)
    ax2.grid(True, lw=0.3, alpha=0.45)

    out_path = Path(__file__).resolve().parent.parent / "fig1_double_pinned_asym.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"WROTE {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
