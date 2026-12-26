import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

terms = [
    (42, 1), (45, 2), (48, 2), (51, 1), (54, 2), (57, 2), (60, 2), (63, 1),
    (66, 1), (69, 2), (72, 1), (75, 1), (78, 1), (81, 2), (84, 2),
]
td = dict(terms)
ks = list(range(42, 85))
vals = [td.get(k, 0) for k in ks]
colors = ["#1f77b4" if v == 1 else ("#ff7f0e" if v == 2 else "#e6e6e6") for v in vals]

fig, ax = plt.subplots(figsize=(6.8, 2.5))
ax.bar(ks, [v if v > 0 else 0.08 for v in vals], color=colors, width=0.72, edgecolor="white", linewidth=0.4)

ax.set_xlim(41.1, 84.9)
ax.set_ylim(0, 2.7)
ax.set_xticks(range(42, 85, 3))
ax.set_yticks([0, 1, 2])
ax.set_xlabel(r"Degree $k$ in $Q_3(\sigma)^{21} \;\mathrm{mod}\; 3$", fontsize=9)
ax.set_ylabel(r"Residue $\;\mathrm{mod}\; 3$", fontsize=9)
ax.set_title(r"Freshman's Dream support of $Q_3(\sigma)^{21} \;\mathrm{mod}\; 3$ on $42 \leq k \leq 84$ ($15$ consecutive multiples of $3$)", fontsize=9.3, pad=8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    mpatches.Patch(color="#1f77b4", label=r"$1 \;\mathrm{mod}\; 3$ (7 terms)"),
    mpatches.Patch(color="#ff7f0e", label=r"$2 \;\mathrm{mod}\; 3$ (8 terms)"),
    mpatches.Patch(color="#e6e6e6", label=r"$0$ ($k \not\equiv 0 \;\mathrm{mod}\; 3$)"),
]
ax.legend(handles=handles, loc="upper right", fontsize=7.5, frameon=True, framealpha=0.9, ncol=3)

fig.tight_layout()
fig.savefig("/working_dir/c_ea8f14afb053dbf1/self_w2_e01_mod10301051460877537453973547267843_henicosic_rc1_pkg/paper/fig1_henicosic_3p65.pdf", bbox_inches="tight")
print("Saved fig1_henicosic_3p65.pdf")
