from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

def main():
    out_dir = Path(__file__).resolve().parent
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 4.7), gridspec_kw={"height_ratios": [1.08, 1.12]})
    fig.subplots_adjust(hspace=0.49, left=0.09, right=0.97, top=0.91, bottom=0.11)

    # Panel (a): Q_9(sigma)^36 mod 9 on [72, 119] (10/48: 6 units + 4 new v3=1 terms)
    ks = list(range(72, 120))
    vals = {72: 1, 75: 6, 81: 2, 87: 6, 90: 2, 99: 8, 102: 3, 108: 7, 114: 3, 117: 1}
    heights = [vals.get(k, 0.22) for k in ks]
    colors = []
    for k in ks:
        v = vals.get(k, 0)
        if v == 0:
            colors.append("#e6e6e6")
        elif v % 3 == 0:
            colors.append("#2f855a")  # new v3 = 1 entries mod 9
        else:
            colors.append("#1f5a9e")  # existing unit entries (k == 0 mod 9)

    ax1.bar(ks, heights, color=colors, width=0.78, edgecolor="#333333", linewidth=0.35)
    ax1.set_xlim(71.2, 119.8)
    ax1.set_ylim(0, 9.5)
    ax1.set_yticks([0, 3, 6, 9])
    ax1.set_xticks([72, 75, 81, 87, 90, 99, 102, 108, 114, 117])
    ax1.tick_params(axis="x", labelsize=7.4)
    ax1.set_ylabel(r"Residue $\,\mathrm{mod}\; 9$", fontsize=9)
    ax1.set_title(r"(a) $Q_9(\sigma)^{36} \,\mathrm{mod}\; 9$ on $[72,119]$: 10/48 Support (All $k \equiv 0 \,\mathrm{mod}\; 3$)", fontsize=9.5, fontweight="bold")
    legend_handles = [
        Patch(facecolor="#1f5a9e", edgecolor="#333333", linewidth=0.4, label=r"Units ($v_3=0$, $k \equiv 0 \,\mathrm{mod}\; 9$): 6 terms"),
        Patch(facecolor="#2f855a", edgecolor="#333333", linewidth=0.4, label=r"New $v_3=1$ ($\{75,87,102,114\}$): 4 terms"),
        Patch(facecolor="#e6e6e6", edgecolor="#333333", linewidth=0.4, label="Zero gap (38 terms)"),
    ]
    ax1.legend(handles=legend_handles, loc="upper left", fontsize=7.3, frameon=True, framealpha=0.95)
    ax1.grid(axis="y", linestyle=":", alpha=0.4)

    # Panel (b): Truncation mismatch count on [0, 119] mod 3^108 (m_max = 28..36)
    ms = [28, 29, 30, 31, 32, 33, 34, 35, 36]
    mismatches = [62, 60, 58, 56, 54, 52, 50, 10, 0]
    bar_colors = ["#2b6cb0"] * 6 + ["#2f855a", "#d95f02", "#718096"]
    ax2.bar(ms, mismatches, color=bar_colors, width=0.66, edgecolor="#222222", linewidth=0.45)
    for m, mm in zip(ms, mismatches):
        ax2.text(m, mm + 1.5, f"{mm}/120", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
    ax2.set_xticks(ms)
    ax2.set_xticklabels([f"$m_{{\\max}}={m}$" for m in ms], fontsize=7.8)
    ax2.set_ylim(0, 74)
    ax2.set_ylabel("Mismatched terms", fontsize=9)
    ax2.set_title(r"(b) Truncation Mismatches on $[0,119]$ $\,\mathrm{mod}\; 3^{108}$ ($m_{\max}=28..36$)", fontsize=9.5, fontweight="bold")
    legend_b = [
        Patch(facecolor="#2b6cb0", edgecolor="#222222", linewidth=0.4, label=r"Frozen layers ($m_{\max}=28..33$)"),
        Patch(facecolor="#2f855a", edgecolor="#222222", linewidth=0.4, label=r"$Q_{81}^{35}$ direct entry ($m_{\max}=34$: 50/120)"),
        Patch(facecolor="#d95f02", edgecolor="#222222", linewidth=0.4, label=r"$Q_9^{36}$ active layer ($m_{\max}=35$: 10/120)"),
    ]
    ax2.legend(handles=legend_b, loc="upper right", fontsize=7.3, frameon=True, framealpha=0.95)
    ax2.grid(axis="y", linestyle=":", alpha=0.4)

    fig.savefig(out_dir / "fig1_hexatriacontic_3p111.pdf", format="pdf")
    fig.savefig(out_dir / "fig1_hexatriacontic_3p111.png", dpi=140)
    plt.close(fig)

if __name__ == "__main__":
    main()
