import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

Q3_24 = {
    48: 1, 51: 1, 54: 2, 60: 2, 63: 2, 66: 1,
    72: 1, 78: 1, 81: 1, 84: 2, 90: 2, 93: 2, 96: 1,
}
ks_v1 = sorted(k for k, v in Q3_24.items() if v == 1)
ks_v2 = sorted(k for k, v in Q3_24.items() if v == 2)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.65), gridspec_kw={"width_ratios": [1.35, 1.0]})

# Panel (a): Q_3(sigma)^24 = Q_3(sigma^3)^8 mod 3 (13/49 Frobenius-compressed support)
ax1.bar(ks_v1, [1] * len(ks_v1), color="#1f4e79", width=1.6, label=r"residue $1$ (7)")
ax1.bar(ks_v2, [2] * len(ks_v2), color="#c45c1b", width=1.6, label=r"residue $2$ (6)")
ax1.set_xlim(45, 99)
ax1.set_ylim(0, 2.75)
ax1.set_yticks([0, 1, 2])
ax1.set_xlabel(r"Degree $k$")
ax1.set_ylabel(r"Residue $\mathrm{mod}\;3$")
ax1.set_title(r"(a) $Q_3(\sigma)^{24} \equiv Q_3(\sigma^3)^8\;\mathrm{mod}\;3$ (13/49 support)", fontsize=8.4, fontweight="bold")
ax1.legend(frameon=False, fontsize=6.8, ncol=2, loc="upper center")

# Panel (b): Symmetric tricosic truncation defects (48/120, all v3=71)
x = np.arange(3)
counts = np.array([16, 16, 16])
ax2.bar(x, counts, color="#2d7d46", width=0.55, label=r"$v_3 = 71$ (48 total)")
for i, c in enumerate(counts):
    ax2.text(i, c + 0.6, str(int(c)), ha="center", va="bottom", fontsize=8.2, fontweight="bold")
ax2.set_xticks(x)
ax2.set_xticklabels([r"$k \equiv 0$", r"$k \equiv 1$", r"$k \equiv 2$"])
ax2.set_ylim(0, 23)
ax2.set_yticks([0, 5, 10, 15, 20])
ax2.set_xlabel(r"Residue class ($\mathrm{mod}\;3$)")
ax2.set_ylabel("Term count")
ax2.set_title(r"(b) Tricosic truncation defects (48/120)", fontsize=8.4, fontweight="bold")
ax2.legend(frameon=False, fontsize=6.8, loc="upper center", bbox_to_anchor=(0.5, 0.99))

fig.tight_layout(pad=0.9)
fig.savefig("paper/fig1_tetracosic_3p75.pdf", bbox_inches="tight")
print("Saved paper/fig1_tetracosic_3p75.pdf")
