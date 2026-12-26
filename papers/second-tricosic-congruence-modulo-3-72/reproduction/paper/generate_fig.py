"""Generate Figure 1 for the 3^72 (second tricosic, mod 9) paper."""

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

q9_terms = [
    (46, 1), (47, 1), (48, 5), (49, 4), (51, 1), (53, 4), (54, 1), (55, 5),
    (56, 3), (57, 2), (58, 1), (60, 7), (61, 6), (62, 7), (63, 1), (64, 3),
    (65, 1), (66, 1), (67, 8), (68, 6), (69, 8), (71, 5), (72, 8), (73, 7),
    (75, 4), (76, 5), (77, 3), (78, 2), (79, 6), (80, 5), (81, 5), (82, 3),
    (83, 2), (84, 8), (85, 1), (86, 3), (87, 1), (88, 3), (89, 7), (90, 7),
    (91, 4), (92, 8), (93, 3),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), dpi=300)

ks = [k for k, _ in q9_terms]
vs = [v for _, v in q9_terms]
colors = ["#B85D19" if v % 3 == 0 else "#2B5B84" for v in vs]
ax1.bar(ks, vs, width=0.72, color=colors, edgecolor="none")
ax1.set_title(r"(a) $Q_9(\sigma)^{23}\;\mathrm{mod}\;9$ (43 terms: 33 units, 10 at $v_3=1$)", fontsize=8.1, pad=6)
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;9$")
ax1.set_xlim(44.5, 94.5)
ax1.set_ylim(0, 9.5)
ax1.set_yticks([0, 3, 6, 9])
ax1.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

labels = [r"$k\equiv 0$", r"$k\equiv 1$", r"$k\equiv 2$"]
x = np.arange(3)
v67 = np.array([18, 11, 13])
v68 = np.array([3, 7, 5])
w = 0.56
ax2.bar(x, v67, w, color="#2B5B84", label=r"$v_3 = 67$ (42)")
ax2.bar(x, v68, w, bottom=v67, color="#B85D19", label=r"$v_3 = 68$ (15)")
for i in range(3):
    tot = v67[i] + v68[i]
    ax2.text(x[i], tot + 0.5, str(tot), ha="center", va="bottom", fontsize=7.5, fontweight="bold")
ax2.set_title(r"(b) Docosic truncation defects ($57/120$)", fontsize=8.3, pad=6)
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_ylim(0, 29)
ax2.legend(frameon=False, fontsize=7.0, loc="upper center", ncol=2, columnspacing=1.0)
ax2.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig("paper/fig1_tricosic_3p72.pdf", bbox_inches="tight")
print("Saved paper/fig1_tricosic_3p72.pdf")
