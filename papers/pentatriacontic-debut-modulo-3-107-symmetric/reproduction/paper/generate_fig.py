from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "verification"))
import verify_mod1127130637840908780976740490797413723399509150616187_pentatriacontic as v

S = v.hensel_S_mod(v.N_SERIES, v.MOD_Y)
q = [0] * (v.N_SERIES + 1)
for k in range(2, v.N_SERIES + 1):
    Tk = (pow(3, k - 1, v.MOD_Y) * S[k] * v.INV2) % v.MOD_Y
    q[k] = ((Tk // 27) * v.INV2_D) % v.MOD_D
Q_dict = {k: q[k] for k in range(2, v.N_SERIES) if q[k] != 0}

panels = [
    (35, 3, None, 70, r"(A) $Q_{3}(\sigma)^{35}\,\mathrm{mod}\;3$ — DEBUT 26/50 (2×13 blocks)"),
    (34, 81, 27, 68, r"(B) $Q_{81}(\sigma)^{34}\,\mathrm{mod}\;81$ — frozen 52/52"),
    (33, 2187, 729, 66, r"(C) $Q_{2187}(\sigma)^{33}\,\mathrm{mod}\;2187$ — frozen 54/54"),
    (32, 177147, 59049, 64, r"(D) $Q_{177147}(\sigma)^{32}\,\mathrm{mod}\;177147$ — frozen 56/56"),
]

fig, axes = plt.subplots(2, 2, figsize=(8.8, 4.9), sharex=True)
plt.subplots_adjust(left=0.075, right=0.985, top=0.91, bottom=0.145, wspace=0.19, hspace=0.33)

C_OLD = "#2b4f81"
C_NEW = "#d13f31"
C_GAP = "#cfd8e3"

for ax, (m, mn, mp, lo, title) in zip(axes.flat, panels):
    pn = v.poly_pow_dict(Q_dict, m, mn)
    pp = v.poly_pow_dict(Q_dict, m, mp) if mp is not None else {}
    ks = list(range(lo, 120))
    heights = []
    colors = []
    for k in ks:
        if k in pn:
            heights.append(v.v3(pn[k]) + 0.35)
            colors.append(C_NEW if (mp is None or k not in pp) else C_OLD)
        else:
            heights.append(0.12)
            colors.append(C_GAP)
    ax.bar(ks, heights, width=0.82, color=colors, edgecolor="#1c2430", linewidth=0.25)
    ax.set_title(title, fontsize=8.0, fontweight="bold", pad=4)
    ax.set_xlim(63, 120.2)
    ax.set_ylim(0, max(heights) + 0.65)
    ax.grid(axis="y", color="#d9dfe8", linewidth=0.45, linestyle="-")
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=6.8)
    if m in (35, 33):
        ax.set_ylabel(r"$v_3 + 0.35$", fontsize=7.2)
    if m in (33, 32):
        ax.set_xlabel("Degree $k$", fontsize=7.2)

legend_handles = [
    Patch(facecolor=C_OLD, edgecolor="#1c2430", linewidth=0.3, label="Prior frozen active entry"),
    Patch(facecolor=C_NEW, edgecolor="#1c2430", linewidth=0.3, label=r"Debut entry at $3^{107}$"),
    Patch(facecolor=C_GAP, edgecolor="#1c2430", linewidth=0.3, label="Zero gap"),
]
fig.legend(handles=legend_handles, loc="lower center", ncol=3, frameon=False, fontsize=7.3, bbox_to_anchor=(0.52, 0.015))

out = root / "paper" / "fig1_pentatriacontic_3p107.pdf"
fig.savefig(out, format="pdf")
print(f"Saved {out} {out.stat().st_size} bytes")
