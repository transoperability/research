import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

terms = [
    (44, 1), (45, 2), (46, 2), (47, 2), (48, 1), (49, 1), (50, 2), (51, 1),
    (52, 1), (53, 1), (54, 2), (55, 2), (56, 2), (57, 1), (58, 1), (59, 2),
    (60, 1), (61, 1), (62, 2), (63, 1), (64, 1), (65, 1), (66, 2), (67, 2),
    (68, 1), (69, 2), (70, 2), (71, 2), (72, 1), (73, 1), (74, 1), (75, 2),
    (76, 2), (77, 1), (78, 2), (79, 2), (80, 1), (81, 2), (82, 2), (83, 2),
    (84, 1), (85, 1), (86, 2), (87, 1), (88, 1),
]
ks = [k for k, _ in terms]
vals = [v for _, v in terms]
palette = {0: "#1f77b4", 1: "#d62728", 2: "#2ca02c"}
colors = [palette[k % 3] for k in ks]

fig, ax = plt.subplots(figsize=(6.8, 2.6))
ax.bar(ks, vals, color=colors, width=0.74, edgecolor="white", linewidth=0.35)

ax.set_xlim(43.1, 88.9)
ax.set_ylim(0, 2.85)
ax.set_xticks(range(44, 89, 3))
ax.set_yticks([0, 1, 2])
ax.set_xlabel(r"Degree $k$ in $Q_3(\sigma)^{22} \;\mathrm{mod}\; 3$", fontsize=9)
ax.set_ylabel(r"Residue $\;\mathrm{mod}\; 3$", fontsize=9)
ax.set_title(r"Full $45/45$ support of $Q_3(\sigma)^{22} \;\mathrm{mod}\; 3$ on $44 \leq k \leq 88$ (uniform split $(15,15,15)$)", fontsize=8.9, pad=8)
ax.grid(axis="y", linestyle="--", alpha=0.35)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

handles = [
    mpatches.Patch(color="#1f77b4", label=r"$k \equiv 0 \;\mathrm{mod}\; 3$ (15 terms)"),
    mpatches.Patch(color="#d62728", label=r"$k \equiv 1 \;\mathrm{mod}\; 3$ (15 terms)"),
    mpatches.Patch(color="#2ca02c", label=r"$k \equiv 2 \;\mathrm{mod}\; 3$ (15 terms)"),
]
ax.legend(handles=handles, loc="upper right", fontsize=7.1, frameon=True, framealpha=0.92, ncol=3)

fig.tight_layout()
fig.savefig("fig1_docosic_3p68.pdf", bbox_inches="tight")
print("Saved fig1_docosic_3p68.pdf")
