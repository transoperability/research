#!/usr/bin/env python3
"""Generate Figure 1 for the 3^102 tritriacontic second-level manuscript."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG / "verification"))
import verify_mod4638397686588101979328150167890591454318967698009_tritriacontic as ver

def main():
    MOD_Y = ver.MOD_Y
    MOD_D = ver.MOD_D
    N_SERIES = ver.N_SERIES
    S = ver.hensel_S_mod(N_SERIES, MOD_Y)
    q = [0] * (N_SERIES + 1)
    for k in range(2, N_SERIES + 1):
        tk = (pow(3, k - 1, MOD_Y) * S[k] * ver.INV2) % MOD_Y
        q[k] = ((tk // 27) * ver.INV2_D) % MOD_D
    Q_dict = {k: q[k] for k in range(2, N_SERIES) if q[k] != 0}

    panels = [
        (33, 9, 3, 66, r"(A) $Q_{9}(\sigma)^{33} \,\mathrm{mod}\; 9$ on $[66,119]$ — 28/54 (+18, split 6,6,6)"),
        (32, 729, 243, 64, r"(B) $Q_{729}(\sigma)^{32} \,\mathrm{mod}\; 729$ — frozen 56/56"),
        (31, 19683, 6561, 62, r"(C) $Q_{19683}(\sigma)^{31} \,\mathrm{mod}\; 19683$ — frozen 58/58"),
        (30, 531441, 177147, 60, r"(D) $Q_{531441}(\sigma)^{30} \,\mathrm{mod}\; 531441$ — frozen 60/60"),
    ]

    plt.rcParams.update({
        "font.size": 8.0,
        "axes.titlesize": 8.4,
        "axes.labelsize": 8.0,
        "xtick.labelsize": 7.4,
        "ytick.labelsize": 7.4,
    })

    fig, axes = plt.subplots(2, 2, figsize=(9.4, 5.2), dpi=200)
    prior_color = "#2C5E92"
    new_color = "#D64545"
    gap_color = "#E8ECF1"

    for ax, (m, mn, mp, lo, title) in zip(axes.flat, panels):
        pn = ver.poly_pow_dict(Q_dict, m, mn)
        pp = ver.poly_pow_dict(Q_dict, m, mp)
        ks = list(range(lo, 120))
        heights, colors, edges = [], [], []
        for k in ks:
            if k not in pn:
                heights.append(0.18)
                colors.append(gap_color)
                edges.append("#8A96A6")
            else:
                e = ver.v3(pn[k])
                heights.append(e + 0.35)
                if k not in pp:
                    colors.append(new_color)
                    edges.append("#7A1E1E")
                else:
                    colors.append(prior_color)
                    edges.append("#1B3B5C")
        ax.bar(ks, heights, width=0.84, color=colors, edgecolor=edges, linewidth=0.45)
        ax.set_title(title, fontweight="bold", pad=4)
        ax.set_xlim(lo - 1.2, 120.2)
        ax.set_ylabel(r"$v_3 + 0.35$")
        ax.grid(axis="y", linestyle="--", linewidth=0.35, alpha=0.55)
        ax.set_axisbelow(True)
        ax.set_ylim(0, max(heights) + 0.65)
        if ax in (axes[1, 0], axes[1, 1]):
            ax.set_xlabel(r"Degree $k$")

    legend_handles = [
        Patch(facecolor=prior_color, edgecolor="#1B3B5C", linewidth=0.6, label="Prior active entry"),
        Patch(facecolor=new_color, edgecolor="#7A1E1E", linewidth=0.6, label=r"New entry at $3^{102}$"),
        Patch(facecolor=gap_color, edgecolor="#8A96A6", linewidth=0.6, label="Zero gap"),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=3, frameon=False, fontsize=8.2, bbox_to_anchor=(0.5, 0.01))
    fig.subplots_adjust(left=0.07, right=0.985, top=0.93, bottom=0.14, wspace=0.16, hspace=0.30)
    out = Path(__file__).resolve().parent / "fig1_tritriacontic_3p102.pdf"
    fig.savefig(out, format="pdf")
    print("Saved", out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
