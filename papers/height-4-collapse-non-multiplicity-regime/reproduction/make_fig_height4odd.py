#!/usr/bin/env python3
"""Generate publication-grade 2-panel figure for height4odd 1.0.0."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_height4odd import SIDON_SETS, build_height4_odd, exact_apery_invariants


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 7.8,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.1), dpi=300)

    # Panel (a): 8-interval height-4 profile of N_4^{odd}(B_2, 0) (m=197, d=7, t-e=11, C*=1181)
    m, H, meta = build_height4_odd(SIDON_SETS[2], K=0)
    rs = np.arange(1, m)
    hs = [H[r] for r in rs]
    r0 = meta["r0"]
    M1, M2 = meta["M1"], meta["M2"]

    ax1.axvspan(r0 - M2, r0 - M1, color="#fdebd0", alpha=0.65, zorder=0,
                label=r"Buffer $[r_0-M_2, r_0-M_1]$ ($H=3$)")
    ax1.axvspan(r0 + M1, r0 + M2, color="#d6eaf8", alpha=0.65, zorder=0,
                label=r"Buffer $[r_0+M_1, r_0+M_2]$ ($H=2$)")
    ax1.step(rs, hs, where="mid", color="#1f4e79", lw=1.35, zorder=2)

    xl, xr = meta["X_L"], meta["X_R"]
    ax1.scatter(xl, [H[r] for r in xl], color="#c0392b", s=34, zorder=5,
                label=r"Left Sidon drops $X_L$ ($H=1$)")
    ax1.scatter(xr, [H[r] for r in xr], color="#1b7a43", marker="s", s=34, zorder=5,
                label=r"Right paired drops $X_R$ ($H=1$)")
    ax1.scatter([r0], [H[r0]], color="#8e44ad", marker="*", s=85, zorder=6,
                label=r"Midpoint $r_0=(m-1)/2$ ($H=1$)")

    ax1.annotate(r"$H(1)=4$", xy=(1, 4), xytext=(16, 3.82),
                 arrowprops=dict(arrowstyle="->", color="#555555", lw=0.9),
                 fontsize=7.8, color="#333333")
    ax1.annotate(r"$\mu=m-1$" + "\n" + r"($H(m-1)=0$)", xy=(m - 1, 0), xytext=(136, 0.25),
                 arrowprops=dict(arrowstyle="->", color="#555555", lw=0.9),
                 fontsize=7.6, color="#333333")

    ax1.set_title(r"(a) Height-4 Profile $\mathcal{N}_4^{\mathrm{odd}}(B_2, 0)$ ($m=197, d=7$)")
    ax1.set_xlabel(r"Residue class $r \in \{1, \dots, m-1\}$")
    ax1.set_ylabel(r"Apéry height $H(r) = (w_r - r)/m$")
    ax1.set_xlim(0, m + 3)
    ax1.set_ylim(-0.35, 4.45)
    ax1.set_yticks([0, 1, 2, 3, 4])
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="lower left", bbox_to_anchor=(0.01, 0.01), frameon=True,
               framealpha=0.92, edgecolor="#dddddd", fontsize=7.0)

    # Panel (b): Triple-sum buffer effect: M2 = 2*max(X_L)+2 (gap=0) vs M2 = max(X_L)+2 (positive gap)
    qs = [1, 2, 3, 4, 5]
    ds = [2 * q + 3 for q in qs]
    te_exact = []
    te_short = []
    for q in qs:
        m_ex, H_ex, _ = build_height4_odd(SIDON_SETS[q], K=0, m2_scale=2)
        r_ex, _ = exact_apery_invariants(m_ex, H_ex)
        te_exact.append(r_ex["te"])

        m_sh, H_sh, _ = build_height4_odd(SIDON_SETS[q], K=0, m2_scale=1)
        r_sh, _ = exact_apery_invariants(m_sh, H_sh)
        te_short.append(r_sh["te"])

    ax2.plot(ds, te_exact, color="#1b7a43", marker="o", lw=1.8, ms=6, zorder=4,
             label=r"$M_2 = 2\max(X_L)+2$ (exact $T^*(d)$, gap $= 0$)")
    ax2.plot(ds, te_short, color="#c0392b", marker="x", lw=1.6, ls="--", ms=6, zorder=3,
             label=r"$M_2 = \max(X_L)+2$ (triple-sum collision)")
    ax2.fill_between(ds, te_short, te_exact, color="#f5b7b1", alpha=0.35, zorder=1)

    for d_val, y_ex, y_sh in zip(ds, te_exact, te_short):
        gap = y_ex - y_sh
        ax2.text(d_val, y_ex + 2.2, f"{y_ex}", ha="center", va="bottom",
                 fontsize=8.0, color="#145a32", fontweight="bold")
        ax2.text(d_val, y_sh - 3.6, f"-{gap}", ha="center", va="top",
                 fontsize=7.6, color="#922b21")

    ax2.set_title(r"(b) Triple-Sum Buffer Effect ($d = 5, 7, 9, 11, 13$)")
    ax2.set_xlabel(r"Odd symmetry drop $d = 2q + 3$")
    ax2.set_ylabel(r"Excess $t(S) - e(S)$")
    ax2.set_xticks(ds)
    ax2.set_ylim(-6, 68)
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#dddddd")

    plt.tight_layout()
    plt.savefig("fig_height4odd.pdf", bbox_inches="tight")
    print("Saved fig_height4odd.pdf")


if __name__ == "__main__":
    main()
