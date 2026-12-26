#!/usr/bin/env python3
"""Generate Fig. 1 for MOD127173474825648610542883299603-NONADECIC (3^61)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

terms27 = [
    (38, 10), (39, 2), (40, 11), (41, 18), (42, 15),
    (43, 6), (44, 18), (45, 18), (47, 10), (48, 20),
    (49, 2), (50, 3), (51, 21), (52, 21), (53, 21),
    (54, 15), (55, 6), (56, 23), (57, 1), (58, 10),
    (59, 9), (60, 12), (61, 3), (62, 6), (63, 21),
    (64, 12), (65, 8), (66, 7), (67, 7), (68, 3),
    (69, 18), (71, 24), (72, 12), (73, 12), (74, 1),
    (75, 2), (76, 20), (77, 24),
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.2), gridspec_kw={"width_ratios": [1.55, 1.0]})
fig.patch.set_facecolor("white")

# Panel (a): Q_27(sigma)^19 mod 27 stratified by 3-adic valuation
xs_v0 = [k for k, v in terms27 if v % 3 != 0]
ys_v0 = [v for k, v in terms27 if v % 3 != 0]
xs_v1 = [k for k, v in terms27 if v % 3 == 0 and v % 9 != 0]
ys_v1 = [v for k, v in terms27 if v % 3 == 0 and v % 9 != 0]
xs_v2 = [k for k, v in terms27 if v % 9 == 0]
ys_v2 = [v for k, v in terms27 if v % 9 == 0]

ax1.bar(xs_v0, ys_v0, width=0.72, color="#1f4e79", label=r"$v_3=0$ (15: 5,5,5)")
ax1.bar(xs_v1, ys_v1, width=0.72, color="#5b9bd5", label=r"$v_3=1$ (18: 6,6,6)")
ax1.bar(xs_v2, ys_v2, width=0.72, color="#c55a11", label=r"$v_3=2$ (5: 2,0,3)")
for mz in (46, 70):
    ax1.axvline(mz, color="#888888", linestyle="--", linewidth=0.9, alpha=0.8)
ax1.set_xlim(36.8, 78.2)
ax1.set_ylim(0, 27.5)
ax1.set_yticks([0, 9, 18, 27])
ax1.set_xlabel(r"Shift index $k$")
ax1.set_ylabel(r"Coefficient in $Q_{27}(\sigma)^{19} \;\mathrm{mod}\; 27$")
ax1.set_title(r"(a) Support of $Q_{27}(\sigma)^{19} \;\mathrm{mod}\; 27$ (38 terms; zeros at 46, 70)", fontsize=9.2, fontweight="bold")
ax1.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor="white", edgecolor="#cccccc")
ax1.grid(axis="y", linestyle=":", alpha=0.5)
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Panel (b): Octadecic-only mismatch stratification (66 terms)
layers = [r"$v_3=55$" + "\n(25)", r"$v_3=56$" + "\n(25)", r"$v_3=57$" + "\n(16)"]
r0 = np.array([12, 11, 1])
r1 = np.array([0, 6, 10])
r2 = np.array([13, 8, 5])
x = np.arange(len(layers))
w = 0.25

ax2.bar(x - w, r0, width=w, color="#1f4e79", label=r"$k \equiv 0\,(3)$")
ax2.bar(x, r1, width=w, color="#2e7d32", label=r"$k \equiv 1\,(3)$")
ax2.bar(x + w, r2, width=w, color="#c55a11", label=r"$k \equiv 2\,(3)$")
for i in range(len(layers)):
    ax2.text(x[i] - w, r0[i] + 0.35, str(r0[i]), ha="center", va="bottom", fontsize=7.5)
    ax2.text(x[i], r1[i] + 0.35, str(r1[i]), ha="center", va="bottom", fontsize=7.5)
    ax2.text(x[i] + w, r2[i] + 0.35, str(r2[i]), ha="center", va="bottom", fontsize=7.5)
ax2.set_xticks(x)
ax2.set_xticklabels(layers, fontsize=8.2)
ax2.set_ylim(0, 16)
ax2.set_ylabel("Mismatch count")
ax2.set_title(r"(b) Octadecic-only mismatch layers ($66/120$)", fontsize=9.2, fontweight="bold")
ax2.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor="white", edgecolor="#cccccc")
ax2.grid(axis="y", linestyle=":", alpha=0.5)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig("fig1_nonadecic_3p61.pdf", bbox_inches="tight")
print("SAVED fig1_nonadecic_3p61.pdf")
