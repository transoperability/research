from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parent / "fig1_hexatriacontic_3p112.pdf"

entries_mod81 = [
    (72, 1), (73, 72), (75, 6), (76, 72), (77, 18), (78, 18), (79, 9), (80, 72),
    (81, 56), (82, 36), (83, 63), (84, 45), (85, 18), (86, 9), (87, 33), (88, 54),
    (89, 18), (90, 65), (91, 27), (92, 54), (94, 27), (95, 54), (96, 36), (98, 27),
    (99, 8), (100, 36), (102, 57), (103, 36), (104, 9), (105, 36), (106, 45),
    (107, 36), (108, 52), (109, 45), (110, 72), (111, 45), (112, 36), (113, 72),
    (114, 30), (116, 36), (117, 19), (118, 54),
]
val_map = dict(entries_mod81)

def v3(x):
    if x == 0:
        return 4
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c

ks = list(range(72, 120))
heights = []
colors = []
for k in ks:
    v = val_map.get(k, 0)
    if v == 0:
        heights.append(0.0)
        colors.append("#d1d5db")
    else:
        vv = v3(v)
        heights.append(v)
        if vv == 0:
            colors.append("#1d4ed8")
        elif vv == 1:
            colors.append("#d97706")
        elif vv == 2:
            colors.append("#059669")
        else:
            colors.append("#7c3aed")

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.6, 2.75), gridspec_kw={"width_ratios": [2.25, 1.0]}
)
fig.subplots_adjust(wspace=0.28, bottom=0.20, top=0.84, left=0.075, right=0.985)

ax1.bar(ks, heights, width=0.78, color=colors, edgecolor="none")
ax1.set_xlim(71.2, 119.8)
ax1.set_ylim(0, 84)
ax1.set_xticks([72, 78, 84, 90, 96, 102, 108, 114, 119])
ax1.set_yticks([0, 27, 54, 81])
ax1.set_xlabel("Series index $k$ (range $72 \\leq k \\leq 119$)", fontsize=8.5)
ax1.set_ylabel("Residue $\\,\\mathrm{mod}\\;81$", fontsize=8.5)
ax1.set_title(r"$Q_{81}(\sigma)^{36}\,\,\mathrm{mod}\;81$: $42/48$ support (6 gaps remaining)", fontsize=9, fontweight="bold")
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.tick_params(labelsize=7.8)
legend_handles = [
    Patch(facecolor="#1d4ed8", label="$v_3=0$ (6)"),
    Patch(facecolor="#d97706", label="$v_3=1$ (4)"),
    Patch(facecolor="#059669", label="$v_3=2$ (25)"),
    Patch(facecolor="#7c3aed", label="$v_3=3$ (7)"),
]
ax1.legend(handles=legend_handles, loc="upper left", fontsize=6.4, frameon=True, ncol=4, handlelength=1.0, columnspacing=0.6)

# Right panel: corrected truncation mismatches at M_D = 3^109 (m_max = 33..37)
mvals = [33, 34, 35, 36, 37]
mm_vals = [52, 50, 46, 16, 0]
bar_cols = ["#64748b", "#64748b", "#0f766e", "#7c3aed", "#94a3b8"]
x = list(range(len(mvals)))
bars = ax2.bar(x, mm_vals, width=0.58, color=bar_cols, edgecolor="none")
for b, v in zip(bars, mm_vals):
    if v > 0:
        ax2.text(b.get_x() + b.get_width() / 2, v + 1.2, str(v), ha="center", va="bottom", fontsize=7.0, color="#1f2937")
ax2.set_xticks(x)
ax2.set_xticklabels([f"{m}" for m in mvals])
ax2.set_ylim(0, 62)
ax2.set_xlabel("Truncation $m_{\\max}$", fontsize=8.5)
ax2.set_ylabel("Nonzero mismatches", fontsize=8.5)
ax2.set_title("Truncations at $M_D=3^{109}$", fontsize=9, fontweight="bold")
ax2.grid(axis="y", linestyle=":", alpha=0.5)
ax2.tick_params(labelsize=7.8)

fig.savefig(OUT, format="pdf")
print("WROTE", OUT, OUT.stat().st_size)
