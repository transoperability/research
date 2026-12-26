#!/usr/bin/env python3
"""Generate 2-panel vector figure for MOD984770902183611232881-TETRADECIC (3^44)."""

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

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.2, 3.3), dpi=300)

# Panel (a): Mismatches by residue class k mod 3 stratified by v_3(term_14)
classes = [r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"]
x = np.arange(len(classes))
v3_39 = np.array([21, 13, 13])
v3_40 = np.array([9, 10, 10])
tet_all = np.array([0, 0, 0])

w = 0.34
ax1.bar(x - w / 2, v3_39, width=w, color="#2C5282", edgecolor="black", linewidth=0.6,
        label=r"$m \leq 13$, $v_3=39$ (47)")
ax1.bar(x - w / 2, v3_40, bottom=v3_39, width=w, color="#63B3ED", edgecolor="black", linewidth=0.6,
        label=r"$m \leq 13$, $v_3=40$ (29)")
ax1.bar(x + w / 2, tet_all, width=w, color="#38A169", edgecolor="black", linewidth=0.6,
        label=r"Tetradecic $m \leq 14$ (0)")

totals = v3_39 + v3_40
for xi, tot, b_h in zip(x, totals, v3_39):
    ax1.text(xi - w / 2, tot + 0.7, f"{int(tot)}", ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax1.text(xi - w / 2, b_h / 2, f"{int(b_h)}", ha="center", va="center", fontsize=7.5, color="white", fontweight="bold")
    ax1.text(xi - w / 2, b_h + (tot - b_h) / 2, f"{int(tot - b_h)}", ha="center", va="center", fontsize=7.5, color="#1A365D", fontweight="bold")
    ax1.text(xi + w / 2, 0.7, "0", ha="center", va="bottom", fontsize=8, color="#276749")

ax1.set_xticks(x)
ax1.set_xticklabels(classes)
ax1.set_ylabel("Mismatches (out of 40 per class)")
ax1.set_ylim(0, 39)
ax1.set_title(r"(a) Truncation Mismatches mod $3^{44}$ ($k < 120$)")
ax1.legend(loc="upper center", frameon=True, framealpha=0.95, fontsize=7.2, edgecolor="#CBD5E0")
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.set_axisbelow(True)

# Panel (b): Q_9(sigma)^14 mod 9 nonzero coefficients (26 terms on [28..57])
terms = [
    (28, 1), (29, 1), (30, 5), (31, 7), (32, 3), (33, 7), (34, 3),
    (35, 4), (36, 4), (38, 1), (39, 7), (40, 2), (41, 6), (42, 2),
    (44, 8), (45, 2), (46, 7), (47, 3), (48, 7), (49, 8), (51, 2),
    (53, 8), (54, 2), (55, 5), (56, 1), (57, 6),
]
term_dict = dict(terms)
shifts = np.arange(28, 58)
vals = np.array([term_dict.get(int(s), 0) for s in shifts])
colors = ["#D69E2E" if (v > 0 and v % 3 == 0) else "#2B6CB0" if v > 0 else "#E2E8F0" for v in vals]

ax2.bar(shifts, vals, width=0.72, color=colors, edgecolor="black", linewidth=0.4)
ax2.set_xlim(27.2, 57.8)
ax2.set_ylim(0, 9.6)
ax2.set_yticks([0, 3, 6, 9])
ax2.set_xlabel(r"Shift index $s$")
ax2.set_ylabel(r"Coefficient ($\mathrm{mod}\ 9$)")
ax2.set_title(r"(b) $Q_9(\sigma)^{14}$ Support (26/30 terms, $s \in [28, 57]$)")
ax2.grid(axis="y", linestyle=":", alpha=0.5)
ax2.set_axisbelow(True)

leg_patches = [
    Patch(facecolor="#2B6CB0", edgecolor="black", linewidth=0.4, label=r"Unit mod 3 (21 terms)"),
    Patch(facecolor="#D69E2E", edgecolor="black", linewidth=0.4, label=r"Mult. of 3 (5 terms)"),
]
ax2.legend(handles=leg_patches, loc="upper left", ncol=2, frameon=True, framealpha=0.95, fontsize=7.2, edgecolor="#CBD5E0")

fig.tight_layout(w_pad=2.0)
fig.savefig("paper/fig_tetradecic_3p44.pdf", format="pdf", bbox_inches="tight")
print("Saved paper/fig_tetradecic_3p44.pdf")
