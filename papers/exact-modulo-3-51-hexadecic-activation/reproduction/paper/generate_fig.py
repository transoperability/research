#!/usr/bin/env python3
"""Generate 2-panel vector PDF figure for MOD2153693963075557766310747-HEXADECIC (3^51)."""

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

# Panel A: Pentadecic-only ablation mismatches (ALL 29 have v3 = 47, ZERO at k ≡ 1)
cats = [r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"]
x = np.arange(len(cats))
w = 0.52

v47 = np.array([15, 0, 14])
bars = ax1.bar(x, v47, width=w, color="#1f4e79", label=r"$v_3 = 47$ (29 terms)")

for i in range(3):
    ax1.text(x[i], v47[i] + 0.6, f"{v47[i]}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")

ax1.set_xticks(x)
ax1.set_xticklabels(cats)
ax1.set_ylabel("Mismatch count ($k < 120$)")
ax1.set_ylim(0, 21)
ax1.set_title(r"(a) Pentadecic-only ablation ($29/120$)")
ax1.legend(frameon=False, loc="upper center")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", linestyle=":", alpha=0.5)

# Panel B: Support of Q_3^16 mod 3 (27 terms, balanced 9/9/9)
terms = [
    (32, 1), (33, 2), (34, 2), (35, 1), (36, 2), (37, 2), (38, 2), (39, 1),
    (40, 1), (41, 1), (42, 2), (43, 2), (47, 1), (48, 2), (49, 2), (53, 1),
    (54, 2), (55, 2), (56, 1), (57, 2), (58, 2), (59, 1), (60, 2), (61, 2),
    (62, 2), (63, 1), (64, 1),
]
ks = [t[0] for t in terms]
vals = [t[1] for t in terms]
colors = ["#1f4e79" if v == 1 else "#6baed6" for v in vals]

ax2.scatter(ks, vals, c=colors, s=36, zorder=3, edgecolors="#0e2a47", linewidths=0.45)
ax2.set_yticks([1, 2])
ax2.set_yticklabels(["1 (11)", "2 (16)"])
ax2.set_xlabel(r"Degree $k$ in $Q_{3}(\sigma)^{16} \,\mathrm{mod}\, 3$")
ax2.set_ylabel(r"Residue $\,\mathrm{mod}\, 3$ (count)")
ax2.set_xlim(30, 66)
ax2.set_ylim(0.5, 2.5)
ax2.set_title(r"(b) Support of $Q_{3}^{16} \,\mathrm{mod}\, 3$ (27 terms)")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(axis="both", linestyle=":", alpha=0.5)

plt.tight_layout(w_pad=2.0)
plt.savefig("fig1_hexadecic_3p51.pdf", bbox_inches="tight")
print("Saved fig1_hexadecic_3p51.pdf")
