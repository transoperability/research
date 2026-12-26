"""Generate Figure 1 for the 3^71 (first tricosic, mod 3) paper."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.linewidth": 0.7,
    "axes.edgecolor": "#333333",
})

q3_terms = [
    (46, 1), (47, 1), (48, 2), (49, 1), (51, 1), (53, 1), (54, 1), (55, 2),
    (57, 2), (58, 1), (60, 1), (62, 1), (63, 1), (65, 1), (66, 1), (67, 2),
    (69, 2), (71, 2), (72, 2), (73, 1), (75, 1), (76, 2), (78, 2), (80, 2),
    (81, 2), (83, 2), (84, 2), (85, 1), (87, 1), (89, 1), (90, 1), (91, 1),
    (92, 2),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), dpi=300)

ks = [k for k, _ in q3_terms]
vs = [v for _, v in q3_terms]
colors = ["#2B5B84" if v == 1 else "#B85D19" for v in vs]
ax1.bar(ks, vs, width=0.68, color=colors, edgecolor="none")
ax1.set_title(r"(a) $Q_3(\sigma)^{23}\;\mathrm{mod}\;3$ (33 terms, $46\leq k\leq 92$)", fontsize=8.5, pad=6)
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;3$")
ax1.set_xlim(44.5, 93.5)
ax1.set_ylim(0, 2.55)
ax1.set_yticks([0, 1, 2])
ax1.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

labels = [r"$k\equiv 0$", r"$k\equiv 1$", r"$k\equiv 2$"]
x = np.arange(3)
q3_split = np.array([15, 9, 9])
mm_split = np.array([18, 11, 13])
w = 0.36
b1 = ax2.bar(x - w / 2, q3_split, w, color="#2B5B84", label=r"$Q_3(\sigma)^{23}$ (33)")
b2 = ax2.bar(x + w / 2, mm_split, w, color="#B85D19", label=r"Docosic defects (42)")
for rect in list(b1) + list(b2):
    h = int(rect.get_height())
    ax2.text(rect.get_x() + rect.get_width() / 2, h + 0.4, str(h),
             ha="center", va="bottom", fontsize=7.5, fontweight="bold")
ax2.set_title(r"(b) Residue-class split ($\mathrm{mod}\;3$)", fontsize=8.5, pad=6)
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_ylim(0, 24.5)
ax2.legend(frameon=False, fontsize=7.0, loc="upper center", ncol=2, columnspacing=1.0)
ax2.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig("paper/fig1_tricosic_3p71.pdf", bbox_inches="tight")
print("Saved paper/fig1_tricosic_3p71.pdf")
