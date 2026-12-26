from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "verification"))
import verify_mod375710212613636260325580163599137907799836383538729_tetratriacontic as v

S = v.hensel_S_mod(v.N_SERIES, v.MOD_Y)
q = [0] * (v.N_SERIES + 1)
for k in range(2, v.N_SERIES + 1):
    Tk = (pow(3, k - 1, v.MOD_Y) * S[k] * v.INV2) % v.MOD_Y
    q[k] = ((Tk // 27) * v.INV2_D) % v.MOD_D
Q_dict = {k: q[k] for k in range(2, v.N_SERIES) if q[k] != 0}

panels = [
    (34, 27, 9, 68, r"(A) $Q_{27}(\sigma)^{34}\,\mathrm{mod}\;27$ — FULL 52/52 (+6 new)"),
    (33, 729, 243, 66, r"(B) $Q_{729}(\sigma)^{33}\,\mathrm{mod}\;729$ — FULL 54/54 (+2 twin)"),
    (32, 59049, 19683, 64, r"(C) $Q_{59049}(\sigma)^{32}\,\mathrm{mod}\;59049$ — frozen 56/56"),
    (31, 1594323, 531441, 62, r"(D) $Q_{1594323}(\sigma)^{31}\,\mathrm{mod}\;1594323$ — frozen 58/58"),
]

fig, axes = plt.subplots(2, 2, figsize=(8.8, 4.9), sharex=True)
plt.subplots_adjust(left=0.075, right=0.985, top=0.91, bottom=0.145, wspace=0.19, hspace=0.33)

C_OLD = "#2b4f81"
C_NEW = "#d13f31"

for ax, (m, mn, mp, lo, title) in zip(axes.flat, panels):
    pn = v.poly_pow_dict(Q_dict, m, mn)
    pp = v.poly_pow_dict(Q_dict, m, mp)
    ks = list(range(lo, 120))
    heights = []
    colors = []
    for k in ks:
        if k in pn:
            heights.append(v.v3(pn[k]) + 0.35)
            colors.append(C_NEW if k not in pp else C_OLD)
        else:
            heights.append(0.0)
            colors.append(C_OLD)
    ax.bar(ks, heights, width=0.82, color=colors, edgecolor="#1c2430", linewidth=0.25)
    ax.set_title(title, fontsize=8.0, fontweight="bold", pad=4)
    ax.set_xlim(61, 120.2)
    ax.set_ylim(0, max(heights) + 0.65)
    ax.grid(axis="y", color="#d9dfe8", linewidth=0.45, linestyle="-")
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=6.8)
    if m in (34, 32):
        ax.set_ylabel(r"$v_3 + 0.35$", fontsize=7.2)
    if m in (32, 31):
        ax.set_xlabel("Degree $k$", fontsize=7.2)

legend_handles = [
    Patch(facecolor=C_OLD, edgecolor="#1c2430", linewidth=0.3, label="Prior active entry (all closed)"),
    Patch(facecolor=C_NEW, edgecolor="#1c2430", linewidth=0.3, label=r"New entry closing gap at $3^{106}$"),
]
fig.legend(handles=legend_handles, loc="lower center", ncol=2, frameon=False, fontsize=7.3, bbox_to_anchor=(0.52, 0.015))

out = root / "paper" / "fig1_tetratriacontic_3p106.pdf"
fig.savefig(out, format="pdf")
print(f"Saved {out} {out.stat().st_size} bytes")
