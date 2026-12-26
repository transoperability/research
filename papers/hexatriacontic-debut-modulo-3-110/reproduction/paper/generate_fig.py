from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


def main():
    out_dir = Path(__file__).resolve().parent
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(7.0, 4.7), gridspec_kw={"height_ratios": [1.05, 1.15]}
    )
    fig.subplots_adjust(hspace=0.48, left=0.09, right=0.97, top=0.91, bottom=0.11)

    # Panel (a): Q_9(sigma)^36 mod 9 on [72, 119] (10/48, k == 0 mod 3)
    ks = list(range(72, 120))
    vals = {72: 1, 75: 6, 81: 2, 87: 6, 90: 2, 99: 8, 102: 3, 108: 7, 114: 3, 117: 1}
    heights = [vals.get(k, 0) for k in ks]
    colors = []
    for k in ks:
        v = vals.get(k, 0)
        if v == 0:
            colors.append("#e6e6e6")
        elif v % 3 == 0:
            colors.append("#2f855a")
        else:
            colors.append("#1f5a9e")
    heights_plot = [h if h > 0 else 0.35 for h in heights]

    ax1.bar(ks, heights_plot, color=colors, width=0.78, edgecolor="#333333", linewidth=0.35)
    ax1.set_xlim(71.2, 119.8)
    ax1.set_ylim(0, 9.6)
    ax1.set_yticks([0, 3, 6, 9])
    ax1.set_xticks([72, 75, 81, 87, 90, 99, 102, 108, 114, 117])
    ax1.set_ylabel(r"Residue $\,\mathrm{mod}\; 9$", fontsize=9)
    ax1.set_title(
        r"(a) $Q_9(\sigma)^{36} \,\mathrm{mod}\; 9$ on $[72,119]$: 10/48 Support ($k \equiv 0 \,\mathrm{mod}\; 3$)",
        fontsize=9.5,
        fontweight="bold",
    )
    legend_handles = [
        Patch(facecolor="#1f5a9e", edgecolor="#333333", linewidth=0.4, label=r"$v_3=0$ (6 terms, $k \equiv 0 \,\mathrm{mod}\; 9$)"),
        Patch(facecolor="#2f855a", edgecolor="#333333", linewidth=0.4, label=r"$v_3=1$ (4 terms: 75, 87, 102, 114)"),
        Patch(facecolor="#e6e6e6", edgecolor="#333333", linewidth=0.4, label="Zero gap (38 terms)"),
    ]
    ax1.legend(handles=legend_handles, loc="upper left", fontsize=7.5, frameon=True, framealpha=0.95)
    ax1.grid(axis="y", linestyle=":", alpha=0.4)

    # Panel (b): Octuple closure m = 28..35 (456/456) and active m = 36 (10/48 mod 9)
    ms = [28, 29, 30, 31, 32, 33, 34, 35, 36]
    totals = [64, 62, 60, 58, 56, 54, 52, 50, 48]
    active = [64, 62, 60, 58, 56, 54, 52, 50, 10]
    bar_colors = ["#2b6cb0"] * 7 + ["#2f855a", "#d95f02"]
    ax2.bar(ms, active, color=bar_colors, width=0.66, edgecolor="#222222", linewidth=0.45)
    for m, a, t in zip(ms, active, totals):
        ax2.text(m, a + 1.5, f"{a}/{t}", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
    ax2.set_xticks(ms)
    ax2.set_xticklabels([f"$m={m}$" for m in ms], fontsize=8.3)
    ax2.set_ylim(0, 75)
    ax2.set_ylabel("Support count", fontsize=9)
    ax2.set_title(
        r"(b) Frozen $m=28..34$ (406/406), $Q_{81}^{35}$ Closure (50/50), and $Q_9^{36} \,\mathrm{mod}\; 9$ (10/48)",
        fontsize=9.5,
        fontweight="bold",
    )
    legend_b = [
        Patch(facecolor="#2b6cb0", edgecolor="#222222", linewidth=0.4, label="Frozen full closure (406/406)"),
        Patch(facecolor="#2f855a", edgecolor="#222222", linewidth=0.4, label=r"$Q_{81}^{35} \,\mathrm{mod}\; 81$ closure (50/50)"),
        Patch(facecolor="#d95f02", edgecolor="#222222", linewidth=0.4, label=r"$Q_9^{36} \,\mathrm{mod}\; 9$ active (10/48)"),
    ]
    ax2.legend(handles=legend_b, loc="upper right", fontsize=7.5, frameon=True, framealpha=0.95)
    ax2.grid(axis="y", linestyle=":", alpha=0.4)

    fig.savefig(out_dir / "fig1_hexatriacontic_3p110.pdf", format="pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
