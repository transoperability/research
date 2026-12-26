"""Generate Figure 1 for the 3^70 (final docosic, mod 27) paper."""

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

# Exact Q_27(sigma)^22 mod 27 coefficients on [44, 89]
q27_terms = [
    (44, 10), (45, 8), (46, 14), (47, 26), (48, 16), (49, 4), (50, 2), (51, 22),
    (52, 10), (53, 19), (54, 2), (55, 26), (56, 20), (57, 4), (58, 10), (59, 20),
    (60, 22), (61, 19), (62, 26), (63, 22), (64, 25), (65, 10), (66, 20), (67, 5),
    (68, 7), (69, 14), (70, 17), (71, 2), (72, 4), (73, 16), (74, 16), (75, 23),
    (76, 8), (77, 1), (78, 11), (79, 23), (80, 19), (81, 23), (82, 11), (83, 8),
    (84, 16), (85, 22), (86, 14), (87, 10), (88, 7), (89, 12),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.75), dpi=300)

# Panel (a): Q_27(sigma)^22 mod 27 coefficients
ks = [k for k, _ in q27_terms]
vs = [v for _, v in q27_terms]
colors = ["#B85D19" if (v % 3 == 0) else "#2B5B84" for v in vs]
ax1.bar(ks, vs, width=0.72, color=colors, edgecolor="none")
ax1.annotate(r"$12\sigma^{89}$ ($v_3=1$)", xy=(89, 12), xytext=(74, 25.5),
             fontsize=7.5, color="#B85D19",
             arrowprops=dict(arrowstyle="->", color="#B85D19", lw=0.8))
ax1.set_title(r"(a) $Q_{27}(\sigma)^{22}\;\mathrm{mod}\;27$ (46 terms, $44\leq k\leq 89$)", fontsize=8.5, pad=6)
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;27$")
ax1.set_xlim(42.5, 90.8)
ax1.set_ylim(0, 29.5)
ax1.set_yticks([0, 9, 18, 27])
ax1.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Panel (b): hen_only_mm = 68/120 residue-class split by 3-adic valuation
labels = [r"$k\equiv 0$", r"$k\equiv 1$", r"$k\equiv 2$"]
x = np.arange(3)
v64 = np.array([18, 0, 13])
v65 = np.array([4, 12, 8])
v66 = np.array([2, 6, 5])
w = 0.56
ax2.bar(x, v64, w, color="#2B5B84", label=r"$v_3 = 64$ (31)")
ax2.bar(x, v65, w, bottom=v64, color="#4E8FA8", label=r"$v_3 = 65$ (24)")
ax2.bar(x, v66, w, bottom=v64 + v65, color="#B85D19", label=r"$v_3 = 66$ (13)")
for i in range(3):
    tot = v64[i] + v65[i] + v66[i]
    ax2.text(x[i], tot + 0.7, str(tot), ha="center", va="bottom", fontsize=7.5, fontweight="bold")
ax2.set_title(r"(b) Henicosic truncation defects ($68/120$)", fontsize=8.5, pad=6)
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_ylim(0, 36)
ax2.legend(frameon=False, fontsize=6.8, loc="upper center", ncol=3, columnspacing=0.9, handletextpad=0.4)
ax2.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig("paper/fig1_docosic_3p70.pdf", bbox_inches="tight")
print("Saved paper/fig1_docosic_3p70.pdf")
