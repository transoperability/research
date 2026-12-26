#!/usr/bin/env python3
"""Generate Fig. 1 for MOD381520424476945831628649898809-ICOSIC (3^62)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

terms3 = [
    (40, 1), (41, 1), (42, 2), (43, 2), (44, 1),
    (49, 1), (50, 1), (51, 2), (52, 2), (53, 1),
    (58, 2), (59, 2), (60, 1), (61, 1), (62, 2),
    (67, 2), (68, 2), (69, 1), (70, 1), (71, 2),
    (76, 1), (77, 1), (78, 2), (79, 2), (80, 1),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), gridspec_kw={"width_ratios": [1.55, 1.0]})
fig.patch.set_facecolor("white")

xs1 = [k for k, v in terms3 if v == 1]
ys1 = [v for k, v in terms3 if v == 1]
xs2 = [k for k, v in terms3 if v == 2]
ys2 = [v for k, v in terms3 if v == 2]

ax1.bar(xs1, ys1, width=0.72, color="#1f4e79", label=r"residue $1\ (\mathrm{mod}\ 3)$ (13)")
ax1.bar(xs2, ys2, width=0.72, color="#c55a11", label=r"residue $2\ (\mathrm{mod}\ 3)$ (12)")
for b0 in (40, 49, 58, 67, 76):
    ax1.axvspan(b0 - 0.45, b0 + 4.45, color="#e8f0f8", zorder=0, alpha=0.7)
ax1.set_xlim(38.5, 81.5)
ax1.set_ylim(0, 2.7)
ax1.set_yticks([0, 1, 2])
ax1.set_xlabel(r"Shift index $k$")
ax1.set_ylabel(r"Coefficient in $Q_3(\sigma)^{20}\;\mathrm{mod}\;3$")
ax1.set_title(r"(a) Frobenius blocks of $Q_3(\sigma)^{20}\;\mathrm{mod}\;3$ ($5 \times 5 = 25$ terms)", fontsize=9.2, fontweight="bold")
ax1.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor="white", edgecolor="#cccccc")
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

labels = [r"$k \equiv 0\,(3)$", r"$k \equiv 1\,(3)$", r"$k \equiv 2\,(3)$"]
q_counts = np.array([5, 10, 10])
mm_counts = np.array([12, 18, 12])
x = np.arange(3)
w = 0.34

ax2.bar(x - w / 2, q_counts, width=w, color="#1f4e79", label=r"$Q_3(\sigma)^{20}\;\mathrm{mod}\;3$ (25)")
ax2.bar(x + w / 2, mm_counts, width=w, color="#2e7d32", label=r"nonadecic-only mm (42)")
for i in range(3):
    ax2.text(x[i] - w / 2, q_counts[i] + 0.35, str(q_counts[i]), ha="center", va="bottom", fontsize=7.8)
    ax2.text(x[i] + w / 2, mm_counts[i] + 0.35, str(mm_counts[i]), ha="center", va="bottom", fontsize=7.8)
ax2.set_xticks(x)
ax2.set_xticklabels(labels, fontsize=8.3)
ax2.set_ylim(0, 22)
ax2.set_ylabel("Term / mismatch count")
ax2.set_title(r"(b) Residue split modulo $3$", fontsize=9.2, fontweight="bold")
ax2.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor="white", edgecolor="#cccccc")
ax2.grid(axis="y", linestyle=":", alpha=0.5)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig("fig1_icosic_3p62.pdf", bbox_inches="tight")
print("SAVED fig1_icosic_3p62.pdf")
