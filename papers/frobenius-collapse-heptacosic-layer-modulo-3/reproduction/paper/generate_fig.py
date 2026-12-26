"""Generate Figure 1 for the 3^82 heptacosic paper (run from package root)."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.3), gridspec_kw={"width_ratios": [1.3, 1.3]})

# Panel (a): Frobenius collapse of Q_3(sigma)^27 mod 3
ks3 = np.arange(54, 109)
vals3 = np.array([1.0 if k == 54 else (2.0 if k in (81, 108) else 0.0) for k in ks3])
cols3 = ["#1f5f8b" if k == 54 else ("#e67e22" if k in (81, 108) else "#eeeeee") for k in ks3]
ax1.bar(ks3, np.where(vals3 == 0, 0.08, vals3), width=0.9, color=cols3, edgecolor="none")
for k, v, lbl in [(54, 1.0, "54\n(1)"), (81, 2.0, "81\n(2)"), (108, 2.0, "108\n(2)")]:
    ax1.text(k, v + 0.08, lbl, ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#222222")
ax1.set_xlim(51, 111)
ax1.set_ylim(0, 2.65)
ax1.set_yticks([0, 1, 2])
ax1.set_xlabel(r"Exponent $k$ in $Q_3(\sigma)^{27} \ \mathrm{mod}\ 3$", fontsize=9)
ax1.set_ylabel("Residue mod 3", fontsize=8.5)
ax1.set_title(r"(a) Frobenius Collapse: $3/55$ Nonzero Terms", fontsize=9.5, fontweight="bold")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.grid(axis="y", linestyle=":", alpha=0.45)

# Panel (b): Q_9(sigma)^26 mod 9 on [52, 105]
ks9 = np.arange(52, 106)
v1_9 = {55, 59, 63, 67, 71, 75, 97, 101, 105}
gaps9 = {81, 85, 89, 93}
heights = []
cols9 = []
for k in ks9:
    if k in gaps9:
        heights.append(0.32)
        cols9.append("#d9d9d9")
    elif k in v1_9:
        heights.append(2.0)
        cols9.append("#e67e22")
    else:
        heights.append(1.0)
        cols9.append("#1f5f8b")
ax2.bar(ks9, heights, width=0.82, color=cols9, edgecolor="none")
for k in sorted(gaps9):
    ax2.text(k, 0.38, str(k), ha="center", va="bottom", fontsize=6.5, color="#444444")
ax2.set_xlim(51, 106)
ax2.set_ylim(0, 2.5)
ax2.set_yticks([1, 2])
ax2.set_yticklabels([r"$v_3=0$" + "\n(41)", r"$v_3=1$" + "\n(9)"], fontsize=8)
ax2.set_xlabel(r"Exponent $k$ in $Q_9(\sigma)^{26} \ \mathrm{mod}\ 9$", fontsize=9)
ax2.set_title(r"(b) $Q_9(\sigma)^{26} \ \mathrm{mod}\ 9$: $50/54$ (4 gaps)", fontsize=9.5, fontweight="bold")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.grid(axis="y", linestyle=":", alpha=0.45)

plt.tight_layout(pad=1.2)
plt.savefig("paper/fig1_heptacosic_3p82.pdf", bbox_inches="tight")
print("Saved paper/fig1_heptacosic_3p82.pdf")
