import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

terms = [
    (42, 1), (43, 6), (45, 8), (47, 6), (48, 5), (51, 7), (52, 6), (54, 2),
    (56, 6), (57, 5), (60, 5), (61, 3), (63, 1), (65, 3), (66, 4), (69, 5),
    (70, 3), (72, 7), (74, 3), (75, 7), (78, 4), (79, 6), (81, 8), (83, 6),
    (84, 8),
]
td = dict(terms)
ks = list(range(42, 85))
vals = [td.get(k, 0) for k in ks]
colors = ["#1f77b4" if v % 3 != 0 else ("#ff7f0e" if v > 0 else "#efefef") for v in vals]

fig, ax = plt.subplots(figsize=(6.8, 2.6))
ax.bar(ks, [v if v > 0 else 0.14 for v in vals], color=colors, width=0.72, edgecolor="white", linewidth=0.4)

ax.set_xlim(41.1, 84.9)
ax.set_ylim(0, 9.8)
ax.set_xticks(range(42, 85, 3))
ax.set_yticks([0, 3, 6, 9])
ax.set_xlabel(r"Degree $k$ in $Q_9(\sigma)^{21} \;\mathrm{mod}\; 9$", fontsize=9)
ax.set_ylabel(r"Residue $\;\mathrm{mod}\; 9$", fontsize=9)
ax.set_title(r"Bipartite support of $Q_9(\sigma)^{21} \;\mathrm{mod}\; 9$ on $42 \leq k \leq 84$ ($15$ units at $3\mathbb{Z}$, $10$ multiples of $3$ off $3\mathbb{Z}$)", fontsize=9.1, pad=8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    mpatches.Patch(color="#1f77b4", label=r"$v_3 = 0$ (15 terms, split $(15,0,0)$)"),
    mpatches.Patch(color="#ff7f0e", label=r"$v_3 = 1$ (10 terms, split $(0,5,5)$)"),
    mpatches.Patch(color="#efefef", label=r"$0 \;\mathrm{mod}\; 9$"),
]
ax.legend(handles=handles, loc="upper right", fontsize=7.2, frameon=True, framealpha=0.9, ncol=3)

fig.tight_layout()
fig.savefig("/working_dir/c_ea8f14afb053dbf1/self_w2_e01_mod30903154382632612361920641803529_henicosic_rc1_pkg/paper/fig1_henicosic_3p66.pdf", bbox_inches="tight")
print("Saved fig1_henicosic_3p66.pdf")
