#!/usr/bin/env python3
"""Generate Figure 1 for MOD1144561273430837494885949696427-ICOSIC (3^63)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

TERMS = [
    (40, 1), (41, 4), (42, 8), (43, 5), (44, 4), (45, 3), (46, 6), (47, 3),
    (49, 1), (50, 4), (51, 8), (52, 8), (53, 7), (55, 6), (57, 6), (58, 2),
    (59, 5), (60, 4), (61, 7), (62, 2), (63, 6), (65, 3), (66, 3), (67, 2),
    (68, 2), (69, 1), (70, 7), (71, 8), (72, 3), (73, 6), (74, 6), (75, 3),
    (76, 4), (77, 1), (78, 8), (79, 2), (80, 1), (81, 6),
]
ZEROS = [48, 54, 56, 64]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.35), gridspec_kw={"width_ratios": [1.55, 1.0]})
plt.rcParams.update({"font.size": 8.5, "axes.linewidth": 0.7})

ks_u = [k for k, v in TERMS if v % 3 != 0]
vs_u = [v for k, v in TERMS if v % 3 != 0]
ks_m = [k for k, v in TERMS if v % 3 == 0]
vs_m = [v for k, v in TERMS if v % 3 == 0]

ax1.bar(ks_u, vs_u, width=0.72, color="#1f4e79", label="Unit terms (25)")
ax1.bar(ks_m, vs_m, width=0.72, color="#7aa6c2", label="Multiples of 3 (13)")
ax1.scatter(ZEROS, [0.18] * len(ZEROS), marker="x", s=34, color="#b22222", zorder=5, label="Interior zeros (4)")
ax1.set_xlim(38.8, 82.2)
ax1.set_ylim(0, 9.2)
ax1.set_yticks(range(0, 9, 2))
ax1.set_xlabel(r"Shift index $s$")
ax1.set_ylabel(r"Coefficient in $Q_9(\sigma)^{20} \;\mathrm{mod}\; 9$")
ax1.set_title(r"(a) Support of $Q_9(\sigma)^{20} \;\mathrm{mod}\; 9$ on $[40, 81]$", fontsize=9.2)
ax1.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax1.legend(loc="upper right", fontsize=7.2, frameon=True, edgecolor="#cccccc")

# Panel (b): Nonadecic-only truncation mismatch breakdown + B=3^13 ceiling
labels = [r"$v_3=58$" + "\n" + r"(core)", r"$v_3=59$" + "\n" + r"(lift)", "Total\nmismatches"]
c0 = np.array([12, 11, 23])
c1 = np.array([18, 5, 23])
c2 = np.array([12, 7, 19])
x = np.arange(len(labels))
w = 0.56
ax2.bar(x, c0, w, color="#1f4e79", label=r"$k \equiv 0 \;\mathrm{mod}\; 3$")
ax2.bar(x, c1, w, bottom=c0, color="#4f81bd", label=r"$k \equiv 1 \;\mathrm{mod}\; 3$")
ax2.bar(x, c2, w, bottom=c0 + c1, color="#a6bdd7", label=r"$k \equiv 2 \;\mathrm{mod}\; 3$")
totals = c0 + c1 + c2
for i, t in enumerate(totals):
    ax2.text(i, t + 1.4, str(t), ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#222222")
ax2.set_xticks(x)
ax2.set_xticklabels(labels)
ax2.set_ylim(0, 76)
ax2.set_ylabel(r"Count on $0 \leq k < 120$")
ax2.set_title(r"(b) Nonadecic truncation deficit ($\mathrm{mod}\; 3^{60}$)", fontsize=9.2)
ax2.grid(axis="y", linestyle=":", linewidth=0.5, alpha=0.6)
ax2.legend(loc="upper left", fontsize=7.2, frameon=True, edgecolor="#cccccc")

fig.tight_layout(w_pad=2.0)
fig.savefig("paper/fig1_icosic_3p63.pdf", bbox_inches="tight")
print("Saved paper/fig1_icosic_3p63.pdf")
