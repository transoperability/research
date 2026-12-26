#!/usr/bin/env python3
"""Generate 2-panel vector figure for MOD2954312706550833698643-TETRADECIC (3^45)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.35), dpi=300)

# Panel (a): Mismatches by residue class k mod 3 stratified by v_3(term_14)
classes = [r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"]
x = np.arange(len(classes))
v3_39 = np.array([21, 13, 13])
v3_40 = np.array([9, 10, 10])
v3_41 = np.array([0, 5, 6])
tet_all = np.array([0, 0, 0])

w = 0.34
ax1.bar(x - w / 2, v3_39, width=w, color="#1A365D", edgecolor="black", linewidth=0.55,
        label=r"$m \leq 13$, $v_3=39$ (47)")
ax1.bar(x - w / 2, v3_40, bottom=v3_39, width=w, color="#4299E1", edgecolor="black", linewidth=0.55,
        label=r"$m \leq 13$, $v_3=40$ (29)")
ax1.bar(x - w / 2, v3_41, bottom=v3_39 + v3_40, width=w, color="#F6AD55", edgecolor="black", linewidth=0.55,
        label=r"$m \leq 13$, $v_3=41$ (11)")
ax1.bar(x + w / 2, tet_all, width=w, color="#38A169", edgecolor="black", linewidth=0.55,
        label=r"Tetradecic $m \leq 14$ (0)")

totals = v3_39 + v3_40 + v3_41
for xi, a, b, c, tot in zip(x, v3_39, v3_40, v3_41, totals):
    ax1.text(xi - w / 2, tot + 0.7, f"{int(tot)}", ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax1.text(xi - w / 2, a / 2, f"{int(a)}", ha="center", va="center", fontsize=7.2, color="white", fontweight="bold")
    ax1.text(xi - w / 2, a + b / 2, f"{int(b)}", ha="center", va="center", fontsize=7.2, color="#1A365D", fontweight="bold")
    if c > 0:
        ax1.text(xi - w / 2, a + b + c / 2, f"{int(c)}", ha="center", va="center", fontsize=7, color="#744210", fontweight="bold")
    ax1.text(xi + w / 2, 0.7, "0", ha="center", va="bottom", fontsize=8, color="#276749")

ax1.set_xticks(x)
ax1.set_xticklabels(classes)
ax1.set_ylabel("Mismatches (out of 40 per class)")
ax1.set_ylim(0, 44)
ax1.set_title(r"(a) Truncation Mismatches mod $3^{45}$ ($k < 120$)")
ax1.legend(loc="upper center", ncol=2, frameon=True, framealpha=0.95, fontsize=6.8, edgecolor="#CBD5E0")
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.set_axisbelow(True)

# Panel (b): Q_27(sigma)^14 mod 27 nonzero coefficients (30 terms on [28..58], missing 52)
terms = [
    (28, 19), (29, 19), (30, 23), (31, 25), (32, 21), (33, 25), (34, 12),
    (35, 4), (36, 13), (37, 18), (38, 1), (39, 16), (40, 11), (41, 15),
    (42, 2), (43, 18), (44, 26), (45, 2), (46, 7), (47, 12), (48, 7),
    (49, 17), (50, 18), (51, 20), (53, 8), (54, 20), (55, 5), (56, 1),
    (57, 24), (58, 9),
]
term_dict = dict(terms)
shifts = np.arange(28, 59)
vals = np.array([term_dict.get(int(s), 0) for s in shifts])
colors = [
    "#C53030" if (v > 0 and v % 9 == 0) else
    "#D69E2E" if (v > 0 and v % 3 == 0) else
    "#2B6CB0" if v > 0 else
    "#E2E8F0"
    for v in vals
]

ax2.bar(shifts, vals, width=0.72, color=colors, edgecolor="black", linewidth=0.38)
ax2.set_xlim(27.2, 58.8)
ax2.set_ylim(0, 31.5)
ax2.set_yticks([0, 9, 18, 27])
ax2.set_xlabel(r"Shift index $s$")
ax2.set_ylabel(r"Coefficient ($\mathrm{mod}\ 27$)")
ax2.set_title(r"(b) $Q_{27}(\sigma)^{14}$ Support (30/31 terms, missing $s=52$)")
ax2.grid(axis="y", linestyle=":", alpha=0.5)
ax2.set_axisbelow(True)

leg_patches = [
    Patch(facecolor="#2B6CB0", edgecolor="black", linewidth=0.4, label=r"Unit (21)"),
    Patch(facecolor="#D69E2E", edgecolor="black", linewidth=0.4, label=r"Mult. 3 (5)"),
    Patch(facecolor="#C53030", edgecolor="black", linewidth=0.4, label=r"Mult. 9 (4)"),
]
ax2.legend(handles=leg_patches, loc="upper center", ncol=3, frameon=True, framealpha=0.95, fontsize=6.9, edgecolor="#CBD5E0")

fig.tight_layout(w_pad=2.0)
fig.savefig("paper/fig_tetradecic_3p45.pdf", format="pdf", bbox_inches="tight")
print("Saved paper/fig_tetradecic_3p45.pdf")
