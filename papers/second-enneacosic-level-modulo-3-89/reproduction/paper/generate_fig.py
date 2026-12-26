"""Generate vector figure for the second enneacosic level modulo 3^89."""
import sys
sys.path.insert(0, "/working_dir/c_ea8f14afb053dbf1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from compute_3p89 import Q28_243, Q29_9, v3

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.2, 4.85), sharex=False, gridspec_kw={"hspace": 0.58})

# Panel A: Q_{243}(sigma)^28 mod 243 on [56, 116] (61/61 FULL CLOSURE)
ks28 = list(range(56, 117))
vs28 = [v3(Q28_243.get(k, 0)) if k in Q28_243 else -1 for k in ks28]
colors28 = []
for k, v in zip(ks28, vs28):
    if k in (62, 68):
        colors28.append("#d62728")  # closed prior gaps at v3=4
    elif k in (115, 116):
        colors28.append("#ff7f0e")  # newly opened v3=4 boundary entries
    elif v == 3:
        colors28.append("#2ca02c")
    else:
        colors28.append("#1f4e79")

ax1.bar(ks28, vs28, width=0.72, color=colors28, edgecolor="none", zorder=3)
ax1.set_xlim(55, 117)
ax1.set_ylim(0, 4.9)
ax1.set_yticks([0, 1, 2, 3, 4])
ax1.set_ylabel(r"$v_3([{\sigma^k}] Q_{243}(\sigma)^{28})$")
ax1.set_title(r"(A) $Q_{243}(\sigma)^{28}\ \mathrm{mod}\ 243$ on $[56,116]$: Full Closure $61/61$ ($\{62,68\}$ closed at $v_3=4$)", fontsize=9.3, pad=6)
ax1.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.5, zorder=0)
ax1.annotate("62 (162)", xy=(62, 4.02), xytext=(62, 4.42), ha="center", fontsize=7.2, color="#b01e1e")
ax1.annotate("68 (81)", xy=(68, 4.02), xytext=(68, 4.42), ha="center", fontsize=7.2, color="#b01e1e")
ax1.annotate("115,116", xy=(115.5, 4.02), xytext=(113.2, 4.42), ha="center", fontsize=7.2, color="#c25e00")

# Legend swatches
from matplotlib.patches import Patch
legend_elems = [
    Patch(facecolor="#1f4e79", label=r"$v_3 \in \{0,1,2\}$ (52)"),
    Patch(facecolor="#2ca02c", label=r"$v_3 = 3$ (5)"),
    Patch(facecolor="#d62728", label=r"Prior gaps closed, $v_3=4$ ($\{62,68\}$)"),
    Patch(facecolor="#ff7f0e", label=r"New boundary, $v_3=4$ ($\{115,116\}$)"),
]
ax1.legend(handles=legend_elems, loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=4, frameon=False, fontsize=7.1)

# Panel B: Q_9(sigma)^29 mod 9 on [58, 117] (28/60 nonzero, 32 interior gaps)
ks29 = list(range(58, 118))
xs_nz, ys_nz, c_nz = [], [], []
xs_gap = []
for k in ks29:
    if k in Q29_9:
        v = v3(Q29_9[k])
        xs_nz.append(k)
        ys_nz.append(v + 0.35)  # plot height: v3=0 -> 0.35, v3=1 -> 1.35 for clear visibility
        c_nz.append("#1f77b4" if v == 0 else "#9467bd")
    else:
        xs_gap.append(k)

ax2.bar(xs_nz, ys_nz, width=0.72, color=c_nz, edgecolor="none", zorder=3)
ax2.scatter(xs_gap, [0.06] * len(xs_gap), marker="x", s=16, color="#bbbbbb", linewidths=0.9, zorder=2, label="Zero mod 9 (32 gaps)")
ax2.set_xlim(57, 118)
ax2.set_ylim(0, 1.85)
ax2.set_yticks([0.35, 1.35])
ax2.set_yticklabels(["0", "1"])
ax2.set_xlabel(r"Degree $k$")
ax2.set_ylabel(r"$v_3([{\sigma^k}] Q_9(\sigma)^{29})$")
ax2.set_title(r"(B) $Q_9(\sigma)^{29}\ \mathrm{mod}\ 9$ on $[58,117]$: $28/60$ Nonzero ($15$ at $v_3=0$, $13$ at $v_3=1$, $32$ gaps)", fontsize=9.3, pad=6)
ax2.grid(axis="y", linestyle="--", linewidth=0.5, alpha=0.5, zorder=0)
leg2 = [
    Patch(facecolor="#1f77b4", label=r"$v_3 = 0$ (15)"),
    Patch(facecolor="#9467bd", label=r"$v_3 = 1$ (13)"),
    plt.Line2D([0], [0], marker="x", color="w", markeredgecolor="#888888", markersize=5, label="Zero mod 9 (32 gaps)"),
]
ax2.legend(handles=leg2, loc="upper center", bbox_to_anchor=(0.5, -0.26), ncol=3, frameon=False, fontsize=7.5)

fig.subplots_adjust(left=0.09, right=0.97, top=0.93, bottom=0.13)
out_pdf = "/working_dir/c_ea8f14afb053dbf1/enneacosic_3p89_pkg/paper/fig1_enneacosic_3p89.pdf"
out_png = "/working_dir/c_ea8f14afb053dbf1/enneacosic_3p89_pkg/paper/fig1_enneacosic_3p89_preview.png"
fig.savefig(out_pdf, format="pdf")
fig.savefig(out_png, dpi=180)
print(f"Saved {out_pdf} and {out_png}")
