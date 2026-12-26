"""Generate Figure 1 for the 3^109 pentatriacontic manuscript."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parent / "fig1_pentatriacontic_3p109.pdf"

v0_indices = {
    70, 71, 72, 74, 75, 76, 78, 80, 81, 82, 84, 85, 86,
    97, 98, 99, 101, 102, 103, 105, 107, 108, 109, 111, 112, 113,
}
v1_indices = {87, 89, 90, 91, 93, 94, 95, 106, 110, 114, 115, 116, 117, 119}
v2_indices = {73, 79, 83, 88, 92, 100, 104, 118}

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 4.2), gridspec_kw={"height_ratios": [1.05, 1.0]})
fig.subplots_adjust(hspace=0.52, left=0.09, right=0.98, top=0.89, bottom=0.14)

ks = list(range(70, 120))
heights, colors = [], []
for k in ks:
    if k in v0_indices:
        heights.append(1.0)
        colors.append("#1f4e79")
    elif k in v1_indices:
        heights.append(0.70)
        colors.append("#2e86ab")
    elif k in v2_indices:
        heights.append(0.42)
        colors.append("#c0392b")
    else:
        heights.append(0.10)
        colors.append("#d5d8dc")

ax1.bar(ks, heights, width=0.82, color=colors, edgecolor="none")
ax1.set_xlim(69.2, 119.8)
ax1.set_ylim(0, 1.28)
ax1.set_yticks([0.10, 0.42, 0.70, 1.0])
ax1.set_yticklabels(["gap", r"$v_3=2$", r"$v_3=1$", r"$v_3=0$"], fontsize=8)
ax1.set_xticks([70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 119])
ax1.tick_params(axis="x", labelsize=8)
ax1.set_title(r"(a) $Q_{27}(\sigma)^{35} \;\mathrm{mod}\; 27$ on $[70,119]$: $40/50 \to 48/50$ ($+8$ new, twin gap $\{77,96\}$)", fontsize=9.2, pad=6)
legend_handles = [
    Patch(facecolor="#1f4e79", label=r"$3^{107}$ ($v_3=0$, $26$)"),
    Patch(facecolor="#2e86ab", label=r"$3^{108}$ ($v_3=1$, $14$)"),
    Patch(facecolor="#c0392b", label=r"New $3^{109}$ ($v_3=2$, $8$)"),
    Patch(facecolor="#d5d8dc", label=r"Twin gap ($2$)"),
]
ax1.legend(handles=legend_handles, loc="upper center", bbox_to_anchor=(0.5, 1.02), ncol=4, fontsize=7.0, frameon=False)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

layers = [r"$m=28$", r"$m=29$", r"$m=30$", r"$m=31$", r"$m=32$", r"$m=33$", r"$m=34$", r"$m=35$"]
vals = [64, 62, 60, 58, 56, 54, 52, 48]
caps = [64, 62, 60, 58, 56, 54, 52, 50]
bar_cols = ["#2e86ab"] * 7 + ["#c0392b"]
x = list(range(len(layers)))
ax2.bar(x, caps, width=0.62, color="#ebedef", edgecolor="#aab7b8", linewidth=0.6)
ax2.bar(x, vals, width=0.62, color=bar_cols, edgecolor="none")
for xi, v, c in zip(x, vals, caps):
    ax2.text(xi, v + 1.3, f"{v}/{c}", ha="center", va="bottom", fontsize=7.5, color="#1b2631")
ax2.set_xticks(x)
ax2.set_xticklabels(layers, fontsize=8)
ax2.set_ylim(0, 76)
ax2.set_ylabel("Support count", fontsize=8)
ax2.tick_params(axis="y", labelsize=8)
ax2.set_title(r"(b) Frozen septuple closure ($406/406$, $28 \leq m \leq 34$) and active $m=35$ ($48/50$)", fontsize=9.2, pad=6)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.savefig(OUT, format="pdf")
print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")
