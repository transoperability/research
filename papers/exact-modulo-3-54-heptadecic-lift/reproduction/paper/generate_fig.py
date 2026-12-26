#!/usr/bin/env python3
"""Generate 2-panel vector PDF figure for MOD58149737003040059690390169-HEPTADECIC (3^54)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "legend.fontsize": 7.5,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9), dpi=300)

# Panel A: Hexadecic-only ablation mismatches (45/120, split (14, 17, 14))
cats = [r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"]
x = np.arange(len(cats))
w = 0.52
vals = np.array([14, 17, 14])

ax1.bar(x, vals, width=w, color="#1f4e79", label=r"$v_3 = 50$ (45 terms)")
for i in range(3):
    ax1.text(x[i], vals[i] + 0.5, f"{vals[i]}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")

ax1.set_xticks(x)
ax1.set_xticklabels(cats)
ax1.set_ylabel("Mismatch count ($k < 120$)")
ax1.set_ylim(0, 24)
ax1.set_title(r"(a) Hexadecic-only ablation ($45/120$)")
ax1.legend(frameon=False, loc="upper center")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", linestyle=":", alpha=0.5)

# Panel B: Support of Q_3^17 mod 3 (27 terms, max shift 68)
terms = [
    (34, 1), (35, 1), (36, 2), (38, 2), (39, 2), (40, 1), (42, 1), (43, 2), (45, 2),
    (46, 2), (47, 1), (49, 1), (50, 1), (51, 2), (52, 2), (53, 1), (55, 1), (56, 1),
    (57, 2), (59, 2), (60, 2), (62, 2), (63, 2), (64, 1), (66, 1), (67, 1), (68, 2),
]
ks = [t[0] for t in terms]
cs = [t[1] for t in terms]
colors = ["#1f4e79" if c == 1 else "#6baed6" for c in cs]

ax2.scatter(ks, cs, c=colors, s=36, zorder=3, edgecolors="#0e2a47", linewidths=0.45)
ax2.set_yticks([1, 2])
ax2.set_yticklabels(["1 (13)", "2 (14)"])
ax2.set_xlabel(r"Degree $k$ in $Q_{3}(\sigma)^{17} \,\mathrm{mod}\, 3$")
ax2.set_ylabel(r"Residue $\,\mathrm{mod}\, 3$ (count)")
ax2.set_xlim(32, 70)
ax2.set_ylim(0.5, 2.5)
ax2.set_title(r"(b) Support of $Q_{3}^{17} \,\mathrm{mod}\, 3$ (27 terms)")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(axis="both", linestyle=":", alpha=0.5)

plt.tight_layout(w_pad=2.0)
plt.savefig("fig1_heptadecic_3p54.pdf", bbox_inches="tight")
print("Saved fig1_heptadecic_3p54.pdf")
