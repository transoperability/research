#!/usr/bin/env python3
"""Generate publication-grade 2-panel figure for Zero Non-Multiplicity Penalty (nmzero 1.0.0)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from verify_nmzero import SIDON_SETS, build_even_family


def main():
    plt.rcParams.update({
        "font.family": "serif",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "mathtext.fontset": "stix",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.0,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1), dpi=300)

    # Panel (a): Exact non-multiplicity optimum vs previous height-3 bound floor((d-6)^2/2)
    ds = np.arange(1, 15)
    exact_vals = [d - 2 if d <= 4 else (d * d - 4 * d + 2) // 2 for d in ds]
    ds_h3 = np.arange(6, 15)
    h3_vals = [((d - 6) ** 2) // 2 for d in ds_h3]

    odd_ds = [d for d in ds if d >= 5 and d % 2 == 1]
    odd_vals = [(d * d - 4 * d + 1) // 2 for d in odd_ds]
    even_ds = [d for d in ds if d >= 6 and d % 2 == 0]
    even_vals = [(d * d - 4 * d + 2) // 2 for d in even_ds]
    low_ds = [1, 2, 3, 4]
    low_vals = [d - 2 for d in low_ds]

    ax1.plot(ds, exact_vals, color="#1f4e79", lw=1.6, alpha=0.55, zorder=1,
             label=r"Universal sharp bound $T_{\max}^{\mathrm{mingen}}(d)$")
    ax1.scatter(odd_ds, odd_vals, color="#c0392b", marker="o", s=38, zorder=4,
                label=r"$\mathcal{N}_5^{\mathrm{odd}}$ (odd $d \geq 5$, $h=5$)")
    ax1.scatter(even_ds, even_vals, color="#1b7a43", marker="s", s=38, zorder=4,
                label=r"$\mathcal{N}_4^{\mathrm{even}}$ (even $d \geq 6$, $h=4$)")
    ax1.scatter(low_ds, low_vals, color="#7f8c8d", marker="^", s=34, zorder=3,
                label=r"Low drops $1 \leq d \leq 4$ (exact)")
    ax1.plot(ds_h3, h3_vals, color="#d35400", lw=1.6, ls="--", zorder=2,
             label=r"Prior height-3 non-mult $\lfloor(d-6)^2/2\rfloor$")

    ax1.fill_between(ds_h3, h3_vals, [(d * d - 4 * d + 2) // 2 for d in ds_h3],
                     color="#f5cba7", alpha=0.35, zorder=0)
    ax1.annotate(r"$+4d - 17$ penalty" + "\nclosed to $0$",
                 xy=(12, 32), xytext=(10.5, -1.5),
                 arrowprops=dict(arrowstyle="->", color="#a04000", lw=1.0),
                 fontsize=8.2, color="#7e3100", fontweight="bold")

    ax1.set_title(r"(a) Exact Non-Multiplicity Closure ($1 \leq d \leq 14$)")
    ax1.set_xlabel(r"Symmetry drop $d = d_m(S)$")
    ax1.set_ylabel(r"Excess $t(S) - e(S)$")
    ax1.set_xticks(range(1, 15))
    ax1.set_ylim(-4, 78)
    ax1.grid(True, ls=":", alpha=0.45)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#dddddd")

    # Panel (b): Height profile H(r) of N_4^{even}(B_2, 0) (m=124, d=6, t-e=7, C*=743)
    m, H, meta = build_even_family(SIDON_SETS[2], K=0)
    rs = np.arange(1, m)
    hs = [H[r] for r in rs]

    ax2.step(rs, hs, where="mid", color="#1f4e79", lw=1.4, label=r"Height profile $H(r)$")
    xl = meta["X_L"]
    xr = meta["X_R"]
    ax2.scatter(xl, [H[r] for r in xl], color="#c0392b", s=36, zorder=5,
                label=r"Left Sidon drops $X_L$ ($H=1$)")
    ax2.scatter(xr, [H[r] for r in xr], color="#1b7a43", marker="s", s=36, zorder=5,
                label=r"Right paired drops $X_R$ ($H=1$)")
    ax2.scatter([1, m - 1], [H[1], H[m - 1]], color="#8e44ad", marker="D", s=40, zorder=6,
                label=r"Boundary buffer ($r=1, m-1$)")

    ax2.axvline((m - 1) / 2.0, color="#95a5a6", ls="--", lw=1.0)
    ax2.text((m - 1) / 2.0 + 2, 3.65, r"$(m-1)/2$", fontsize=8.0, color="#555555")
    ax2.annotate(r"$\mu = m-1$" + "\n" + r"($H(m-1)=0$)",
                 xy=(m - 1, 0), xytext=(86, 0.35),
                 arrowprops=dict(arrowstyle="->", color="#8e44ad", lw=1.0),
                 fontsize=7.8, color="#6c3483")
    ax2.annotate(r"$H(1)=4$", xy=(1, 4), xytext=(12, 3.85),
                 arrowprops=dict(arrowstyle="->", color="#8e44ad", lw=1.0),
                 fontsize=7.8, color="#6c3483")

    ax2.set_title(r"(b) Step-Free Profile $\mathcal{N}_4^{\mathrm{even}}(B_2, 0)$ ($m=124, d=6$)")
    ax2.set_xlabel(r"Residue class $r \in \{1, \dots, m-1\}$")
    ax2.set_ylabel(r"Apéry height $H(r) = (w_r - r)/m$")
    ax2.set_xlim(0, m + 2)
    ax2.set_ylim(-0.35, 4.45)
    ax2.set_yticks([0, 1, 2, 3, 4])
    ax2.grid(True, ls=":", alpha=0.45)
    ax2.legend(loc="lower center", bbox_to_anchor=(0.45, 0.01), ncol=1,
               frameon=True, framealpha=0.92, edgecolor="#dddddd", fontsize=7.5)

    plt.tight_layout()
    plt.savefig("fig_nmzero.pdf", bbox_inches="tight")
    print("Saved fig_nmzero.pdf")


if __name__ == "__main__":
    main()
